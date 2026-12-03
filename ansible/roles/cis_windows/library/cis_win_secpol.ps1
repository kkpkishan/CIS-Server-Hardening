#!powershell
# Copyright: CIS-Server-Hardening contributors. MIT.
# Local security policy (secedit) in one export / one import.
# Items: id, section ("System Access", "Event Audit", "Kerberos Policy"),
# key, value, cmp (eq, ge, le, le_nonzero, range:N, bits, text).

#AnsibleRequires -CSharpUtil Ansible.Basic

$spec = @{
    options = @{
        items = @{ type = 'list'; elements = 'dict'; required = $true }
    }
    supports_check_mode = $true
}
$module = [Ansible.Basic.AnsibleModule]::Create($args, $spec)
$check = $module.CheckMode

$tmp = Join-Path ([System.IO.Path]::GetTempPath()) ("cis-secpol-" + [guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $tmp | Out-Null

function Read-Policy {
    param([string]$Path)
    $null = & secedit.exe /export /cfg $Path /areas SECURITYPOLICY /quiet
    if ($LASTEXITCODE -ne 0) { throw "secedit /export failed ($LASTEXITCODE)" }
    $ini = @{}
    $section = ''
    foreach ($line in (Get-Content -LiteralPath $Path -Encoding Unicode)) {
        if ($line -match '^\s*\[(.+)\]\s*$') { $section = $Matches[1]; if (-not $ini.ContainsKey($section)) { $ini[$section] = @{} }; continue }
        if ($section -and $line -match '^\s*([^=]+?)\s*=\s*(.*?)\s*$') { $ini[$section][$Matches[1]] = $Matches[2] }
    }
    return $ini
}

function Test-Item {
    param($Current, $Want, [string]$Cmp)
    if ($null -eq $Current -or "$Current" -eq '') { return $false }
    $c = "$Current".Trim('"')
    if ($Cmp -eq 'text') { return ($c -eq "$Want") }
    try { $ci = [int64]$c; $wi = [int64]"$Want" } catch { return ($c -eq "$Want") }
    switch -regex ($Cmp) {
        '^ge$' { return ($ci -ge $wi) }
        '^le$' { return ($ci -le $wi) }
        '^le_nonzero$' { return ($ci -gt 0 -and $ci -le $wi) }
        '^range:(\d+)$' { return ($ci -ge [int64]$Matches[1] -and $ci -le $wi) }
        '^bits$' { return (($ci -band $wi) -eq $wi) }
        default { return ($ci -eq $wi) }
    }
}

try {
    $ini = Read-Policy -Path (Join-Path $tmp 'before.inf')
    $results = New-Object System.Collections.Generic.List[object]
    $changes = [ordered]@{}
    foreach ($it in $module.Params.items) {
        $cur = $null
        if ($ini.ContainsKey($it.section) -and $ini[$it.section].ContainsKey($it.key)) { $cur = $ini[$it.section][$it.key] }
        $ok = Test-Item -Current $cur -Want $it.value -Cmp "$($it.cmp)"
        $r = @{ id = $it.id; section = $it.section; key = $it.key; before = $cur; ok = $ok; changed = (-not $ok); error = $null }
        if (-not $ok) {
            $v = "$($it.value)"
            if ($it.cmp -eq 'bits' -and $null -ne $cur -and "$cur" -match '^\d+$') { $v = "$([int64]$cur -bor [int64]$it.value)" }
            if ($it.cmp -eq 'text') { $v = '"' + $v + '"' }
            if (-not $changes.Contains($it.section)) { $changes[$it.section] = [ordered]@{} }
            $changes[$it.section][$it.key] = $v
        }
        $results.Add($r)
    }
    if ($changes.Count -gt 0 -and -not $check) {
        $lines = @('[Unicode]', 'Unicode=yes', '[Version]', 'signature="$CHICAGO$"', 'Revision=1')
        foreach ($s in $changes.Keys) {
            $lines += "[$s]"
            foreach ($k in $changes[$s].Keys) { $lines += "$k = $($changes[$s][$k])" }
        }
        $inf = Join-Path $tmp 'cis.inf'
        Set-Content -LiteralPath $inf -Value $lines -Encoding Unicode
        $null = & secedit.exe /configure /db (Join-Path $tmp 'cis.sdb') /cfg $inf /areas SECURITYPOLICY /quiet
        $rc = $LASTEXITCODE
        $after = Read-Policy -Path (Join-Path $tmp 'after.inf')
        foreach ($r in $results) {
            if ($r.changed) {
                $now = $null
                if ($after.ContainsKey($r.section) -and $after[$r.section].ContainsKey($r.key)) { $now = $after[$r.section][$r.key] }
                $r.after = $now
                $want = ($module.Params.items | Where-Object { $_.id -eq $r.id -and $_.key -eq $r.key } | Select-Object -First 1)
                if (-not (Test-Item -Current $now -Want $want.value -Cmp "$($want.cmp)")) {
                    $r.error = "secedit exit $rc; value is still '$now' (a domain GPO may override local policy)"
                }
            }
        }
    }
    $module.Result.results = $results
    $module.Result.changed = $changes.Count -gt 0
}
catch {
    $module.FailJson("security policy failed: $($_.Exception.Message)", $_)
}
finally {
    Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue
}
$module.ExitJson()
