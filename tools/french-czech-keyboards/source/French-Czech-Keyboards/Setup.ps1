param(
    [ValidateSet('Install','Uninstall')][string]$Action='Install',
    [ValidateSet('Both','FCY','FCZ')][string]$Layout='Both',
    [switch]$SystemStep,
    [switch]$ConfigureOnly,
    [switch]$Check
)
$ErrorActionPreference='Stop'
Set-StrictMode -Version 2
$package=Split-Path -Parent $MyInvocation.MyCommand.Path
$layoutRoot='HKLM:\SYSTEM\CurrentControlSet\Control\Keyboard Layouts'
$definitions=@(
    [pscustomobject]@{Code='FCY';File='fcy.dll';Klid='afc10405';Id='0fc1';Name='FCY French Czech QWERTY'},
    [pscustomobject]@{Code='FCZ';File='fcz.dll';Klid='afc20405';Id='0fc2';Name='FCZ French Czech QWERTZ'}
)
$selected=@($definitions | Where-Object { $Layout -eq 'Both' -or $_.Code -eq $Layout })
$is64=[Environment]::Is64BitOperatingSystem
$architecture=if($env:PROCESSOR_ARCHITEW6432){$env:PROCESSOR_ARCHITEW6432}else{$env:PROCESSOR_ARCHITECTURE}
if($architecture -notin @('AMD64','x86')){throw 'This package supports Intel/AMD Windows x64/x86 only, not ARM64.'}
if($is64 -and -not [Environment]::Is64BitProcess){throw 'Use 64-bit Windows PowerShell to run this installer.'}
$hashes=Get-Content -LiteralPath (Join-Path $package 'DLL-SHA256.json') -Raw | ConvertFrom-Json

function Get-FilePlan($definition) {
    $native=if($is64){'x64'}else{'x86'}
    $relative=$definition.Code+'/'+$native+'/'+$definition.File
    [pscustomobject]@{Source=(Join-Path $package $relative);Target=(Join-Path ([Environment]::SystemDirectory) $definition.File);Hash=$hashes.PSObject.Properties[$relative].Value}
    if($is64){
        $relative=$definition.Code+'/wow64/'+$definition.File
        [pscustomobject]@{Source=(Join-Path $package $relative);Target=(Join-Path $env:windir ('SysWOW64/'+$definition.File));Hash=$hashes.PSObject.Properties[$relative].Value}
    }
}
function Assert-OwnedKey($definition) {
    $key=Join-Path $layoutRoot $definition.Klid
    if(Test-Path -LiteralPath $key){
        $p=Get-ItemProperty -LiteralPath $key
        if($p.'Layout File' -ne $definition.File -or $p.'Layout Id' -ne $definition.Id -or $p.'Layout Text' -ne $definition.Name){
            throw ('Registry ID belongs to another layout: '+$definition.Klid)
        }
    }
}
function Assert-Plan {
    foreach($d in $selected){
        Assert-OwnedKey $d
        if($Action -eq 'Install'){
            foreach($key in Get-ChildItem -LiteralPath $layoutRoot){
                if($key.PSChildName -eq $d.Klid){continue}
                $p=Get-ItemProperty -LiteralPath $key.PSPath
                if(($p.PSObject.Properties['Layout Id'] -and $p.'Layout Id' -eq $d.Id) -or
                   ($p.PSObject.Properties['Layout File'] -and $p.'Layout File' -eq $d.File)){
                    throw ('Layout ID or file is already used by another keyboard: '+$d.Name)
                }
            }
        }
        foreach($f in @(Get-FilePlan $d)){
            if((Get-FileHash -LiteralPath $f.Source -Algorithm SHA256).Hash -ne $f.Hash){throw ('Package checksum mismatch: '+$f.Source)}
            if((Test-Path -LiteralPath $f.Target) -and (Get-FileHash -LiteralPath $f.Target -Algorithm SHA256).Hash -ne $f.Hash){
                throw ('Different file already exists; it will not be overwritten or removed: '+$f.Target)
            }
        }
    }
}
function Set-UserLayouts([bool]$Add) {
    # Called by the original, unelevated process: even an alternate admin account
    # supplied to UAC must not receive the user's keyboard preferences.
    $languages=Get-WinUserLanguageList
    $changed=$false
    if($Add){
        # Use the language already hosting the Czech keyboard; it can be en-US.
        $hostLanguage=@($languages | Where-Object { @($_.InputMethodTips | Where-Object {$_ -match ':(00000405|00010405|00020405|afc10405|afc20405)$'}).Count -gt 0 })
        if($hostLanguage.Count -eq 0){$hostLanguage=@($languages | Where-Object {$_.LanguageTag -in @('cs','cs-CZ')})}
        if($hostLanguage.Count -eq 0){$hostLanguage=@($languages[0])}
        $target=$hostLanguage[0]
        $prefix=if($target.InputMethodTips.Count -gt 0){$target.InputMethodTips[0].Split(':')[0]}else{'{0:x4}' -f ([Globalization.CultureInfo]::GetCultureInfo($target.LanguageTag).KeyboardLayoutId -band 65535)}
        foreach($d in $selected){
            $already=@($languages | ForEach-Object {$_.InputMethodTips} | Where-Object {$_ -match (':'+$d.Klid+'$')}).Count -gt 0
            $tip=$prefix+':'+$d.Klid
            if(-not $already){$target.InputMethodTips.Add($tip);$changed=$true}
        }
    }else{
        foreach($language in $languages){
            foreach($d in $selected){
                foreach($tip in @($language.InputMethodTips)){
                    if($tip -match (':'+$d.Klid+'$')){[void]$language.InputMethodTips.Remove($tip);$changed=$true}
                }
            }
            if($language.LanguageTag -in @('cs','cs-CZ') -and $language.InputMethodTips.Count -eq 0){
                $language.InputMethodTips.Add('0405:00010405');$changed=$true
            }
        }
    }
    if($changed){Set-WinUserLanguageList -LanguageList $languages -Force}
    $after=Get-WinUserLanguageList
    foreach($d in $selected){
        $found=@($after | ForEach-Object {$_.InputMethodTips} | Where-Object {$_ -match (':'+$d.Klid+'$')}).Count -gt 0
        if($found -ne $Add){throw ('Could not verify the user keyboard list for '+$d.Code)}
    }
}
function Invoke-SystemChange {
    $identity=[Security.Principal.WindowsIdentity]::GetCurrent()
    if(-not ([Security.Principal.WindowsPrincipal]$identity).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)){
        throw 'The system step requires administrator privileges.'
    }
    Assert-Plan
    if($Action -eq 'Install'){
        $createdFiles=New-Object 'System.Collections.Generic.List[string]'
        $createdKeys=New-Object 'System.Collections.Generic.List[string]'
        try{
            foreach($d in $selected){
                foreach($f in @(Get-FilePlan $d)){
                    if(-not (Test-Path -LiteralPath $f.Target)){
                        Copy-Item -LiteralPath $f.Source -Destination $f.Target
                        $createdFiles.Add($f.Target)
                    }
                    if((Get-FileHash -LiteralPath $f.Target -Algorithm SHA256).Hash -ne $f.Hash){throw 'Installed file checksum mismatch.'}
                }
                $key=Join-Path $layoutRoot $d.Klid
                if(-not (Test-Path -LiteralPath $key)){
                    New-Item -Path $key | Out-Null
                    $createdKeys.Add($key)
                    New-ItemProperty -LiteralPath $key -Name 'Layout File' -Value $d.File -PropertyType String | Out-Null
                    New-ItemProperty -LiteralPath $key -Name 'Layout Text' -Value $d.Name -PropertyType String | Out-Null
                    New-ItemProperty -LiteralPath $key -Name 'Layout Id' -Value $d.Id -PropertyType String | Out-Null
                }
                Assert-OwnedKey $d
            }
        }catch{
            foreach($key in $createdKeys){Remove-Item -LiteralPath $key -Force -ErrorAction Continue}
            foreach($file in $createdFiles){Remove-Item -LiteralPath $file -Force -ErrorAction Continue}
            throw
        }
    }else{
        foreach($d in $selected){
            $key=Join-Path $layoutRoot $d.Klid
            if(Test-Path -LiteralPath $key){Remove-Item -LiteralPath $key -Force}
            foreach($f in @(Get-FilePlan $d)){
                if(Test-Path -LiteralPath $f.Target){
                    try{Remove-Item -LiteralPath $f.Target -Force}
                    catch{
                        # Do not schedule deletion: a reinstall before reboot would
                        # otherwise have its new DLL deleted. Unregister now and
                        # allow a second uninstall after reboot to remove the file.
                        $script:filesInUse=$true
                        Write-Warning ('File is still in use: '+$f.Target+'. Restart Windows, then run uninstall again to remove it.')
                    }
                }
            }
        }
    }
}

try{
    Assert-Plan
    if($Check){Write-Host 'PASS: package files, architecture and registry conflicts checked. No changes made.';exit 0}
    if($ConfigureOnly){
        if($Action -ne 'Install'){throw 'ConfigureOnly is for enabling installed layouts.'}
        foreach($d in $selected){
            if(-not (Test-Path -LiteralPath (Join-Path $layoutRoot $d.Klid))){throw ('Not installed: '+$d.Code)}
            foreach($f in @(Get-FilePlan $d)){if(-not (Test-Path -LiteralPath $f.Target)){throw ('Missing installed file: '+$f.Target)}}
        }
        Set-UserLayouts $true
        Get-WinUserLanguageList | Format-List LanguageTag,InputMethodTips
        Write-Host 'DONE: enabled for the current user.'
        exit 0
    }
    if($SystemStep){$script:filesInUse=$false;Invoke-SystemChange;if($script:filesInUse){exit 3010};exit 0}
    Write-Host ('French Czech Keyboards: '+$Action+' '+$Layout)
    Write-Host 'Existing keyboard layouts and language order will be preserved.'
    Write-Host 'Windows will ask for administrator permission for the system files.'
    if($Action -eq 'Uninstall'){
        Write-Host 'Switch to an original keyboard (Win+Space) and close other applications first.'
        Set-UserLayouts $false
    }
    $powershell=Join-Path ([Environment]::SystemDirectory) 'WindowsPowerShell/v1.0/powershell.exe'
    $arguments='-NoProfile -ExecutionPolicy Bypass -File "'+$MyInvocation.MyCommand.Path+'" -Action '+$Action+' -Layout '+$Layout+' -SystemStep'
    $child=Start-Process -FilePath $powershell -ArgumentList $arguments -Verb RunAs -WindowStyle Hidden -Wait -PassThru
    if($child.ExitCode -notin @(0,3010)){throw ('The administrator step failed (exit '+$child.ExitCode+'). Check setup-error.txt in this folder for details, then retry.')}
    if($Action -eq 'Install'){Set-UserLayouts $true}
    Write-Host ''
    Write-Host 'DONE. Sign out and sign in again (or restart Windows).'
    if($child.ExitCode -eq 3010){Write-Host 'Some DLL files were still in use. The keyboards are unregistered; restart Windows and run uninstall again to remove the remaining files.'}
    if($Action -eq 'Install'){Write-Host 'Then select FCY / FCZ with Win+Space. The original Czech layout remains available.'}
    exit 0
}catch{
    if($SystemStep){try{$_ | Out-String | Set-Content -LiteralPath (Join-Path $package 'setup-error.txt') -Encoding UTF8}catch{}}
    Write-Error -ErrorAction Continue $_
    exit 1
}
