# Build then launch the DesktopGL client. ASCII-only (PowerShell encoding-safe).
$ErrorActionPreference = 'Stop'
$aura = $PSScriptRoot
Set-Location -LiteralPath $aura

& "$aura\dev-build.ps1"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

$exeDir = Join-Path $aura 'AuraEngine.DesktopGL\bin\Release\net10.0'
$exe = Join-Path $exeDir 'AuraEngine.DesktopGL.exe'
if (-not (Test-Path -LiteralPath $exe)) {
    Write-Error "Executable not found: $exe"
    exit 1
}

# Content hygiene: MSBuild PreserveNewest keeps newer store leftovers in bin, and
# never deletes orphans. Unnumbered Foo.png + Foo0.png steals SpriteSet index 0.
$srcTex = Join-Path $aura 'AuraEngine\Content\Textures'
$binTex = Join-Path $exeDir 'Content\Textures'
if (Test-Path -LiteralPath $srcTex) {
    New-Item -ItemType Directory -Force -Path $binTex | Out-Null
    $srcNames = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
    $srcBases = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
    Get-ChildItem -LiteralPath $srcTex -File | ForEach-Object {
        [void]$srcNames.Add($_.Name)
        [void]$srcBases.Add($_.BaseName)
        Copy-Item -LiteralPath $_.FullName -Destination (Join-Path $binTex $_.Name) -Force
    }
    Get-ChildItem -LiteralPath $binTex -File -ErrorAction SilentlyContinue | ForEach-Object {
        $keep = $srcNames.Contains($_.Name) -or $srcBases.Contains($_.BaseName)
        if (-not $keep) {
            Write-Host "Purge orphan Content: $($_.Name)"
            Remove-Item -LiteralPath $_.FullName -Force
        }
    }
    # Drop stale .xnb companions so runtime loads the forced source PNGs.
    Get-ChildItem -LiteralPath $binTex -Filter '*.xnb' -ErrorAction SilentlyContinue | ForEach-Object {
        $srcPng = Join-Path $srcTex ($_.BaseName + '.png')
        if (Test-Path -LiteralPath $srcPng) {
            Write-Host "Purge stale texture XNB: $($_.Name)"
            Remove-Item -LiteralPath $_.FullName -Force
        }
    }
}

# Restore local mgfxc 3.8.4 (must match MonoGame.Framework 3.8.4)
$toolsDir = Join-Path $aura 'AuraEngine'
Push-Location $toolsDir
try {
    dotnet tool restore --tool-manifest (Join-Path $toolsDir '.config\dotnet-tools.json') | Out-Host
} finally {
    Pop-Location
}

$shaderDir = Join-Path $exeDir 'Content\Shaders'
$shaderTmp = Join-Path $shaderDir 'Tmp'
New-Item -ItemType Directory -Force -Path $shaderTmp | Out-Null
# Drop incompatible cache then precompile boot shaders
Get-ChildItem -LiteralPath $shaderTmp -Filter '*.mfgxo' -ErrorAction SilentlyContinue | Remove-Item -Force -ErrorAction SilentlyContinue
Get-ChildItem -LiteralPath $shaderTmp -Filter '*.hash' -ErrorAction SilentlyContinue | Remove-Item -Force -ErrorAction SilentlyContinue

$bootShaders = @('anim_init.fx', 'anim_break_magic.fx', 'anim_initbg.fx', 'eff_transparent.fx')
Push-Location $toolsDir
try {
    foreach ($name in $bootShaders) {
        $fx = Join-Path $shaderDir $name
        if (-not (Test-Path -LiteralPath $fx)) { continue }
        $base = $name -replace '\.fx$', ''
        $out = Join-Path $shaderTmp ($base + '.mfgxo')
        Write-Host "Compiling shader $name ..."
        & dotnet tool run mgfxc -- $fx $out /Profile:OpenGL
        if ($LASTEXITCODE -ne 0) {
            Write-Warning "Shader compile failed: $name (game may still boot without it)"
            continue
        }
        # Match LoadingUtil.GetFileHash (strip CR/LF) so runtime accepts the cache
        $bytes = [System.IO.File]::ReadAllBytes($fx) | Where-Object { $_ -ne 13 -and $_ -ne 10 }
        $sha = [System.Security.Cryptography.SHA256]::Create()
        $hash = ($sha.ComputeHash([byte[]]$bytes) | ForEach-Object { $_.ToString('X2') }) -join ''
        Set-Content -LiteralPath (Join-Path $shaderTmp ($base + '.hash')) -Value $hash -NoNewline
    }
} finally {
    Pop-Location
}

Write-Host "Starting: $exe"
Write-Host "WorkingDirectory: $exeDir"
$proc = Start-Process -FilePath $exe -WorkingDirectory $exeDir -PassThru
Write-Host "Process started. PID=$($proc.Id)"
Start-Sleep -Seconds 2
if ($proc.HasExited) {
    Write-Host "ERROR: game exited immediately. ExitCode=$($proc.ExitCode)"
    Write-Host "Try running with console capture:"
    Write-Host "  cd `"$exeDir`""
    Write-Host "  .\AuraEngine.DesktopGL.exe"
    exit 1
}
Write-Host "Game is running."
