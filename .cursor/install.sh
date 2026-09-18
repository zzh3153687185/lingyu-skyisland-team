#!/usr/bin/env bash
# 灵域天空岛 · 团队协调仓 —— Cloud Agent 安装脚本（幂等）
#
# 本仓库是「游戏开发团队协调仓」：主要内容是策划文档（Markdown / Word / 图片 /
# 音频 / Axure 原型）。仓库内唯一可跨平台运行的代码是一套 Python 文档生成工具链
# （python-docx + matplotlib + CJK 字体），用于把 Markdown 策划稿渲染为 Word 文档
# 与示意图。本脚本负责准备该工具链所需的 Python 虚拟环境与依赖。
#
# 注：真正的游戏引擎 AuraEngine（.NET 10 / MonoGame）位于独立的私有仓库，不在本仓
# 库内，也无法在此环境匿名拉取；构建/运行游戏本体需另行获取该仓库访问权限与 .NET SDK。
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

VENV_DIR="$REPO_ROOT/.venv"
PYTHON_BIN="${PYTHON_BIN:-python3}"

echo "==> Python: $($PYTHON_BIN --version)"

# 幂等地确保系统级依赖：python venv 模块 + CJK 字体（若缺失且可用 sudo 则安装）
ensure_system_deps() {
  local need_apt=0
  if ! "$PYTHON_BIN" -c 'import ensurepip' >/dev/null 2>&1; then
    echo "==> python venv/ensurepip module missing"
    need_apt=1
  fi
  if command -v fc-list >/dev/null 2>&1; then
    # 注意：避免 `fc-list | grep -q` 因 SIGPIPE 在 pipefail 下误报，先落到变量
    local font_list
    font_list="$(fc-list 2>/dev/null || true)"
    if ! grep -qiE 'cjk|wenquanyi|micro hei' <<<"$font_list"; then
      echo "==> no CJK font detected"
      need_apt=1
    fi
  fi
  if [ "$need_apt" -eq 1 ]; then
    if command -v sudo >/dev/null 2>&1 && sudo -n true >/dev/null 2>&1; then
      echo "==> Installing system deps via apt (python3.12-venv, fonts-noto-cjk)"
      sudo apt-get update -qq || true
      sudo apt-get install -y python3.12-venv fonts-noto-cjk || \
        echo "WARNING: apt install failed; continuing (snapshot may already provide these)"
    else
      echo "WARNING: system deps missing and passwordless sudo unavailable; " \
           "install python3-venv and a CJK font manually if needed."
    fi
  fi
}
ensure_system_deps

# 幂等地创建虚拟环境
if [ ! -x "$VENV_DIR/bin/python" ]; then
  echo "==> Creating virtualenv at $VENV_DIR"
  "$PYTHON_BIN" -m venv "$VENV_DIR"
else
  echo "==> Reusing existing virtualenv at $VENV_DIR"
fi

# shellcheck disable=SC1091
source "$VENV_DIR/bin/activate"

echo "==> Upgrading pip"
python -m pip install --quiet --upgrade pip

echo "==> Installing doc-generation dependencies"
python -m pip install --quiet -r "$REPO_ROOT/.cursor/requirements.txt"

# 校验工具链可用（含 CJK 字体探测）
echo "==> Verifying toolchain imports and CJK font availability"
python - <<'PY'
import docx  # python-docx
import matplotlib
from matplotlib import font_manager

print("python-docx:", docx.__version__ if hasattr(docx, "__version__") else "ok")
print("matplotlib :", matplotlib.__version__)

# 仅匹配真正覆盖中日韩的字体族，避免误配 Noto Kufi Arabic 等同为 "noto" 的字体
cjk_markers = ("cjk", "wenquanyi", "micro hei", "heiti", "songti", "simhei", "simsun")
fonts = {f.name: f.fname for f in font_manager.fontManager.ttflist}
cjk = {n: p for n, p in fonts.items()
       if any(k in n.lower() for k in cjk_markers)}
if cjk:
    name, path = sorted(cjk.items())[0]
    print(f"CJK font   : {name} -> {path}")
else:
    print("CJK font   : WARNING - no CJK font detected (diagram text may render as boxes)")
PY

echo "==> Install complete. Activate with: source .venv/bin/activate"
