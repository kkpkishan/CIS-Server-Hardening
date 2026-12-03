#!powershell
# Copyright: CIS-Server-Hardening contributors. MIT.
# Read, compare and (unless check mode / read_only) set many registry values
# in one call. Each item: id, path (HKLM:\...), name, type (dword, qword,
# string, expandstring, multistring, binary), data, cmp (eq, ge, le,
# le_nonzero, range:N).

#AnsibleRequires -CSharpUtil Ansible.Basic

$spec = @{
    options = @{
        items = @{ type = 'list'; elements = 'dict'; required = $true }
        read_only = @{ type = 'bool'; default = $false }
    }
    supports_check_mode = $true
}
$module = [Ansible.Basic.AnsibleModule]::Create($args, $spec)
$check = $module.CheckMode -or $module.Params.read_only

$kinds = @{
    dword = 'DWord'; qword = 'QWord'; string = 'String'; expandstring = 'ExpandString'
    multistring = 'MultiString'; binary = 'Binary'
}

function Test-CisValue {
    param($Current, $Want, [string]$Type, [string]$Cmp)
    if ($null -eq $Current) { return $false }
    if ($Type -eq 'multistring') {
        $a = @(@($Current) | Where-Object { "$_" -ne '' })
        $b = @(@($Want) | Where-Object { "$_" -ne '' })
        if ($a.Count -ne $b.Count) { return $false }
        for ($i = 0; $i -lt $a.Count; $i++) { if ("$($a[$i])" -ne "$($b[$i])") { return $false } }
        return $true
    }
    $numeric = ($Type -in @('dword', 'qword')) -or (("$Current" -match '^-?\d+$') -and ("$Want" -match '^-?\d+$') -and $Cmp -ne 'eq')
    if ($numeric) {
        try { $c = [int64]"$Current"; $w = [int64]"$Want" } catch { return $false }
        if ($Type -eq 'dword' -and $c -lt 0) { $c = $c + 4294967296 }
        switch -regex ($Cmp) {
            '^ge$' { return ($c -ge $w) }
            '^le$' { return ($c -le $w) }
            '^le_nonzero$' { return ($c -gt 0 -and $c -le $w) }
            '^range:(\d+)$' { return ($c -ge [int64]$Matches[1] -and $c -le $w) }
            default { return ($c -eq $w) }
        }
    }
    return ("$Current" -eq "$Want")
}

$results = New-Object System.Collections.Generic.List[object]
foreach ($it in $module.Params.items) {
    $type = "$($it.type)".ToLower()
    if (-not $type) { $type = 'dword' }
    $cmp = "$($it.cmp)"
    if (-not $cmp) { $cmp = 'eq' }
    $r = @{ id = $it.id; path = $it.path; name = $it.name; changed = $false; ok = $false; before = $null; error = $null }
    try {
        $current = $null
        $currentKind = $null
        if (Test-Path -LiteralPath $it.path) {
            $key = Get-Item -LiteralPath $it.path
            if (@($key.GetValueNames()) -contains $it.name) {
                $current = $key.GetValue($it.name, $null, 'DoNotExpandEnvironmentNames')
                $currentKind = $key.GetValueKind($it.name).ToString()
            }
            $key.Close()
        }
        if ($current -is [array]) { $r.before = @($current | ForEach-Object { "$_" }) } else { $r.before = $current }
        if ($module.Params.read_only) {
            $r.ok = $true
        }
        elseif ((Test-CisValue -Current $current -Want $it.data -Type $type -Cmp $cmp) -and ($null -eq $currentKind -or $currentKind -eq $kinds[$type] -or ($type -eq 'string' -and $currentKind -eq 'ExpandString'))) {
            $r.ok = $true
        }
        else {
            $r.changed = $true
            if (-not $check) {
                if (-not (Test-Path -LiteralPath $it.path)) { New-Item -Path $it.path -Force | Out-Null }
                $value = $it.data
                switch ($type) {
                    'multistring' { $value = [string[]]@(@($it.data) | ForEach-Object { "$_" }) }
                    'dword' { $v = [int64]"$($it.data)"; if ($v -gt [int32]::MaxValue) { $v = $v - 4294967296 }; $value = [int32]$v }
                    'qword' { $value = [int64]"$($it.data)" }
                    'binary' { $value = [byte[]]@($it.data) }
                    default { $value = "$($it.data)" }
                }
                if ($null -ne $currentKind -and $currentKind -ne $kinds[$type]) {
                    Remove-ItemProperty -LiteralPath $it.path -Name $it.name -Force
                }
                New-ItemProperty -LiteralPath $it.path -Name $it.name -PropertyType $kinds[$type] -Value $value -Force | Out-Null
            }
        }
    }
    catch {
        $r.error = $_.Exception.Message
    }
    $results.Add($r)
}
$module.Result.results = $results
$module.Result.changed = (@($results | Where-Object { $_.changed }).Count -gt 0) -and -not $module.Params.read_only
$module.ExitJson()
