# Build + run Demo play-flow smoke tests; write report under 秋招Demo/05_验收.
$ErrorActionPreference = 'Stop'
$aura = $PSScriptRoot
$projectRoot = [System.IO.Directory]::GetParent($aura).FullName
$reportDir = Join-Path $projectRoot "秋招Demo\05_验收"
if (-not (Test-Path -LiteralPath $reportDir)) {
    New-Item -ItemType Directory -Force -Path $reportDir | Out-Null
}
$report = Join-Path $reportDir "Demo烟雾测试报告.md"
$env:DEMO_SMOKE_REPORT = $report

Set-Location -LiteralPath $aura
& "$aura\dev-build.ps1"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

subst X: /D 2>$null | Out-Null
subst X: $aura
try {
    Set-Location X:\
    $env:DEMO_SMOKE_REPORT = $report
    # 与 dev-build 一致：跳过 MGCB，避免中文路径/内容管线二次失败
    dotnet test AuraEngine.Test\AuraEngine.Test.csproj -c Release -p:EnableMGCBItems=false --filter "FullyQualifiedName~DemoPlayFlowSmokeTests" -v n --no-restore
    $code = $LASTEXITCODE
}
finally {
    Set-Location $aura
    subst X: /D 2>$null | Out-Null
}

if (Test-Path -LiteralPath $report) {
    Write-Host "Report: $report"
    Get-Content -LiteralPath $report -Encoding UTF8 | Select-Object -First 40
} else {
    Write-Warning "Report not found at $report"
}

exit $code
