# Fullscreen cinematic Demo playthrough + encode MP4 for fullscreen viewing.
$ErrorActionPreference = 'Stop'
$aura = $PSScriptRoot
Set-Location -LiteralPath $aura

& "$aura\dev-build.ps1"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

$exeDir = Join-Path $aura 'AuraEngine.DesktopGL\bin\Release\net10.0'
$exe = Join-Path $exeDir 'AuraEngine.DesktopGL.exe'
$projectRoot = [System.IO.Directory]::GetParent($aura).FullName
$outDir = Join-Path $projectRoot "秋招Demo\05_验收"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

# shaders
$toolsDir = Join-Path $aura 'AuraEngine'
Push-Location $toolsDir
try { dotnet tool restore --tool-manifest (Join-Path $toolsDir '.config\dotnet-tools.json') | Out-Host } finally { Pop-Location }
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
        & dotnet tool run mgfxc -- $fx $out /Profile:OpenGL | Out-Null
        if ($LASTEXITCODE -ne 0) { continue }
        $bytes = [System.IO.File]::ReadAllBytes($fx) | Where-Object { $_ -ne 13 -and $_ -ne 10 }
        $sha = [System.Security.Cryptography.SHA256]::Create()
        $hash = ($sha.ComputeHash([byte[]]$bytes) | ForEach-Object { $_.ToString('X2') }) -join ''
        Set-Content -LiteralPath (Join-Path $shaderTmp ($base + '.hash')) -Value $hash -NoNewline
    }
} finally { Pop-Location }

function Find-Ffmpeg {
    try {
        $w = & where.exe ffmpeg 2>$null
        if ($LASTEXITCODE -eq 0 -and $w) { return ($w | Select-Object -First 1) }
    } catch { }
    $root = Join-Path $env:LOCALAPPDATA 'Microsoft\WinGet\Packages'
    if (Test-Path $root) {
        $hit = Get-ChildItem -Path $root -Filter ffmpeg.exe -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($hit) { return $hit.FullName }
    }
    $localFf = Join-Path $env:LOCALAPPDATA 'ffmpeg-cinema'
    if (Test-Path $localFf) {
        $hit = Get-ChildItem -Path $localFf -Filter ffmpeg.exe -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($hit) { return $hit.FullName }
    }
    foreach ($c in @('C:\ffmpeg\bin\ffmpeg.exe', (Join-Path ${env:ProgramFiles} 'ffmpeg\bin\ffmpeg.exe'))) {
        if (Test-Path $c) { return $c }
    }
    return $null
}

$ffmpeg = Find-Ffmpeg
if (-not $ffmpeg) {
    Write-Warning "ffmpeg not found yet; will rely on in-game encoder search / frame dump."
} else {
    Write-Host "ffmpeg: $ffmpeg"
}

Write-Host "Starting CINEMA fullscreen playthrough..."
Write-Host "Do not minimize — watch fullscreen. Expected ~3-8 minutes."
$stdout = Join-Path $exeDir 'cinema_stdout.log'
$stderr = Join-Path $exeDir 'cinema_stderr.log'
$proc = Start-Process -FilePath $exe -ArgumentList '--demo-cinema' -WorkingDirectory $exeDir -PassThru -RedirectStandardOutput $stdout -RedirectStandardError $stderr
Write-Host "PID=$($proc.Id)"

# Up to 15 minutes
$ok = $proc.WaitForExit(900000)
if (-not $ok) {
    Write-Warning "Cinema timed out; killing."
    try { $proc.Kill() } catch {}
    exit 3
}
Write-Host "Game ExitCode=$($proc.ExitCode)"
if (Test-Path $stdout) {
    Write-Host "---- tail stdout ----"
    Get-Content $stdout -Encoding UTF8 -Tail 40
}

# If game didn't encode, encode here
$videos = Get-ChildItem -LiteralPath $outDir -Filter 'Demo游玩体验_*.mp4' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending
$frameDir = Join-Path $outDir 'cinema_frames'
if ((-not $videos -or $videos.Count -eq 0) -and (Test-Path $frameDir) -and $ffmpeg) {
    $mp4 = Join-Path $outDir ("Demo游玩体验_" + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.mp4')
    $pattern = Join-Path $frameDir 'f_%06d.png'
    Write-Host "Encoding frames -> $mp4"
    & $ffmpeg -y -framerate 5 -i $pattern -c:v libx264 -pix_fmt yuv420p -crf 20 -movflags +faststart $mp4
    if ($LASTEXITCODE -eq 0) { Write-Host "VIDEO: $mp4" }
}

$videos = Get-ChildItem -LiteralPath $outDir -Filter 'Demo游玩体验_*.mp4' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending
if ($videos -and $videos.Count -gt 0) {
    Write-Host ""
    Write-Host "========================================"
    Write-Host "FULLSCREEN VIDEO:"
    Write-Host $videos[0].FullName
    Write-Host "========================================"
    # Open with default player so user can watch fullscreen immediately
    Start-Process $videos[0].FullName
} else {
    Write-Warning "No MP4 produced. Check frames at $frameDir and logs."
}

$report = Join-Path $outDir 'Demo影院游玩报告.md'
if (Test-Path -LiteralPath $report) {
    Write-Host "Report: $report"
}

exit $(if ($null -eq $proc.ExitCode) { 1 } else { $proc.ExitCode })
