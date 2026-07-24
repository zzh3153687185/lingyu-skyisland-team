# Generates a fullscreen HTML playback page for cinema_frames after a run.
param(
    [string]$OutDir = ""
)
$ErrorActionPreference = 'Stop'
if (-not $OutDir) {
    $OutDir = Join-Path (Split-Path $PSScriptRoot -Parent) "秋招Demo\05_验收"
}
$frameDir = Join-Path $OutDir "cinema_frames"
if (-not (Test-Path -LiteralPath $frameDir)) { throw "No frames at $frameDir" }
$frames = Get-ChildItem -LiteralPath $frameDir -Filter "f_*.png" | Sort-Object Name
if ($frames.Count -lt 5) { throw "Too few frames: $($frames.Count)" }

$htmlPath = Join-Path $OutDir "Demo游玩体验_全屏观看.html"
# Relative paths from HTML location
$rel = "cinema_frames"
$n = $frames.Count
$html = @"
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<title>Demo 游玩体验 · 全屏观看</title>
<style>
  html, body { margin:0; height:100%; background:#000; color:#ddd; font-family: system-ui, sans-serif; overflow:hidden; }
  #stage { position:fixed; inset:0; display:flex; align-items:center; justify-content:center; }
  #frame { max-width:100vw; max-height:100vh; width:auto; height:auto; object-fit:contain; image-rendering: pixelated; }
  #hud { position:fixed; left:16px; bottom:16px; background:rgba(0,0,0,.55); padding:10px 14px; border-radius:8px; font-size:14px; }
  #hud button { margin-right:8px; padding:6px 12px; cursor:pointer; }
  kbd { background:#222; padding:2px 6px; border-radius:4px; }
</style>
</head>
<body>
<div id="stage"><img id="frame" alt="frame" /></div>
<div id="hud">
  <button id="fs">全屏 (F)</button>
  <button id="play">暂停/继续 (Space)</button>
  <span id="info"></span>
  <div style="margin-top:6px;opacity:.75">B站式回放 · 共 $n 帧 · 5 FPS · 点击画面也可全屏</div>
</div>
<script>
const N = $n;
const FPS = 5;
const img = document.getElementById('frame');
const info = document.getElementById('info');
let i = 0, playing = true, acc = 0, last = performance.now();
function src(i){ return '$rel/f_' + String(i).padStart(6,'0') + '.png'; }
img.src = src(0);
function tick(now){
  const dt = (now - last) / 1000; last = now;
  if (playing) {
    acc += dt;
    while (acc >= 1/FPS) {
      acc -= 1/FPS;
      i++;
      if (i >= N) { i = N-1; playing = false; }
      img.src = src(i);
    }
  }
  info.textContent = ' ' + (i+1) + '/' + N + '  ·  ' + (i/FPS).toFixed(1) + 's';
  requestAnimationFrame(tick);
}
requestAnimationFrame(tick);
function toggleFs(){
  if (!document.fullscreenElement) document.documentElement.requestFullscreen();
  else document.exitFullscreen();
}
document.getElementById('fs').onclick = toggleFs;
document.getElementById('play').onclick = () => { playing = !playing; };
document.getElementById('stage').onclick = toggleFs;
window.addEventListener('keydown', e => {
  if (e.code === 'Space') { playing = !playing; e.preventDefault(); }
  if (e.key === 'f' || e.key === 'F') toggleFs();
  if (e.key === 'ArrowRight') { i = Math.min(N-1, i+5); img.src = src(i); }
  if (e.key === 'ArrowLeft') { i = Math.max(0, i-5); img.src = src(i); }
});
</script>
</body>
</html>
"@
Set-Content -LiteralPath $htmlPath -Value $html -Encoding UTF8
Write-Host "HTML player: $htmlPath"
Start-Process $htmlPath
return $htmlPath
