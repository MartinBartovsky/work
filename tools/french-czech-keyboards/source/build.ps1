$ErrorActionPreference='Stop'
Push-Location $PSScriptRoot
try {
    Compress-Archive -Path French-Czech-Keyboards -DestinationPath package.zip -Force
    $compiler=Join-Path $env:windir 'Microsoft.NET/Framework/v4.0.30319/csc.exe'
    & $compiler /nologo /target:winexe /platform:anycpu /out:../FCY-FCZ-Setup-1.1.2.exe /win32manifest:ClickSetup.manifest /reference:System.Windows.Forms.dll /reference:System.Drawing.dll /reference:System.IO.Compression.FileSystem.dll /resource:package.zip,package.zip ClickSetup.cs
    if($LASTEXITCODE -ne 0){throw 'Compilation failed'}
    $hash=(Get-FileHash ../FCY-FCZ-Setup-1.1.2.exe -Algorithm SHA256).Hash.ToLowerInvariant()
    "$hash  FCY-FCZ-Setup-1.1.2.exe" | Set-Content ../SHA256SUMS.txt -Encoding ASCII
} finally {Pop-Location}
