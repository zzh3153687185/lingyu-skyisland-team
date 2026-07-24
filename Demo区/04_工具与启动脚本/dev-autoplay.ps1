# Build + launch full Demo autoplay (B1-B6). Writes report under 秋招Demo/05_验收.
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

# Precompile boot shaders (same as dev-run)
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
            Write-Warning "Shader compile failed: $name"
            continue
        }
        $bytes = [System.IO.File]::ReadAllBytes($fx) | Where-Object { $_ -ne 13 -and $_ -ne 10 }
        $sha = [System.Security.Cryptography.SHA256]::Create()
        $hash = ($sha.ComputeHash([byte[]]$bytes) | ForEach-Object { $_.ToString('X2') }) -join ''
        Set-Content -LiteralPath (Join-Path $shaderTmp ($base + '.hash')) -Value $hash -NoNewline
    }
} finally {
    Pop-Location
}

Write-Host "Starting autoplay: $exe --demo-autoplay"
Write-Host "WorkingDirectory: $exeDir"
$proc = Start-Process -FilePath $exe -ArgumentList '--demo-autoplay' -WorkingDirectory $exeDir -PassThru -NoNewWindow -RedirectStandardOutput (Join-Path $exeDir 'autoplay_stdout.log') -RedirectStandardError (Join-Path $exeDir 'autoplay_stderr.log')
Write-Host "PID=$($proc.Id)"

# Wait up to 8 minutes for full flow (loading + B1-B6)
$ok = $proc.WaitForExit(480000)
if (-not $ok) {
    Write-Warning "Autoplay timed out after 8 min; killing."
    try { $proc.Kill() } catch {}
    exit 3
}

Write-Host "ExitCode=$($proc.ExitCode)"
$reportCandidates = @(
    (Join-Path ([System.IO.Directory]::GetParent($aura).FullName) "秋招Demo\05_验收\Demo自动游玩报告.md"),
    (Join-Path $exeDir "Demo自动游玩报告.md")
)
foreach ($r in $reportCandidates) {
    if (Test-Path -LiteralPath $r) {
        Write-Host "Report: $r"
        Get-Content -LiteralPath $r -Encoding UTF8 | Select-Object -First 50
        break
    }
}

exit $proc.ExitCode
