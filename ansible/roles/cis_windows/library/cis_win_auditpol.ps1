#!powershell
# Copyright: CIS-Server-Hardening contributors. MIT.
# Advanced audit policy by subcategory GUID (language independent):
# reads all settings with `auditpol /backup` (numeric "Setting Value":
# 1 success, 2 failure, 3 both) and sets the missing flags with
# `auditpol /set /subcategory:{GUID}`. Items: id, guid, success, failure,
# include (keep flags that are already on).

#AnsibleRequires -CSharpUtil Ansible.Basic

$spec = @{
    options = @{
        items = @{ type = 'list'; elements = 'dict'; required = $true }
    }
    supports_check_mode = $true
}
$module = [Ansible.Basic.AnsibleModule]::Create($args, $spec)
$check = $module.CheckMode

$tmp = Join-Path ([System.IO.Path]::GetTempPath()) ("cis-auditpol-" + [guid]::NewGuid().ToString() + ".csv")
try {
    $null = & auditpol.exe /backup /file:$tmp
    if ($LASTEXITCODE -ne 0) { throw "auditpol /backup failed ($LASTEXITCODE)" }
    $current = @{}
    foreach ($row in (Import-Csv -LiteralPath $tmp)) {
        $g = "$($row.'Subcategory GUID')".ToLower()
        if ($g) { $current[$g] = [int]"0$($row.'Setting Value')" }
    }
    $results = New-Object System.Collections.Generic.List[object]
    foreach ($it in $module.Params.items) {
        $guid = "$($it.guid)".ToLower()
        if (-not $guid.StartsWith('{')) { $guid = '{' + $guid + '}' }
        $want = 0
        if ($it.success) { $want += 1 }
        if ($it.failure) { $want += 2 }
        $cur = 0
        if ($current.ContainsKey($guid)) { $cur = $current[$guid] }
        if ($want -eq 0) { $ok = ($cur -eq 0) } else { $ok = (($cur -band $want) -eq $want) }
        $r = @{ id = $it.id; guid = $guid; before = $cur; want = $want; ok = $ok; changed = (-not $ok); error = $null }
        if (-not $ok -and -not $check) {
            $new = $want
            if ($it.include -and $want -ne 0) { $new = $cur -bor $want }
            $s = 'disable'; if ($new -band 1) { $s = 'enable' }
            $f = 'disable'; if ($new -band 2) { $f = 'enable' }
            $out = & auditpol.exe /set /subcategory:"$guid" /success:$s /failure:$f 2>&1
            if ($LASTEXITCODE -ne 0) { $r.error = "auditpol /set failed: $out" }
            $r.after = $new
        }
        $results.Add($r)
    }
    $module.Result.results = $results
    $module.Result.changed = @($results | Where-Object { $_.changed }).Count -gt 0
}
catch {
    $module.FailJson("audit policy failed: $($_.Exception.Message)", $_)
}
finally {
    Remove-Item -LiteralPath $tmp -Force -ErrorAction SilentlyContinue
}
$module.ExitJson()
