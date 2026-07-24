# MonoGame 内容管线不支持中文路径，通过虚拟盘符 X: 编译。
# 另：内嵌 MGCB 任务在部分环境下会失败，故默认 EnableMGCBItems=false，
# 需要重建 xnb 时用 X: 下 `dotnet exec mgcb.dll ...`（见注释）。
$ErrorActionPreference = 'Stop'
$aura = $PSScriptRoot
subst X: /D 2>$null | Out-Null
subst X: $aura
try {
    Set-Location X:\
    dotnet tool restore --tool-manifest AuraEngine/.config/dotnet-tools.json
    # 跳过内嵌 MGCB（贴图多为运行时 PNG；音效等 xnb 已有则直接用）
    dotnet build AuraEngine.sln -c Release -p:EnableMGCBItems=false @args
    exit $LASTEXITCODE
}
finally {
    Set-Location $aura
    subst X: /D 2>$null | Out-Null
}
