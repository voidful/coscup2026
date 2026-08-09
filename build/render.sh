#!/usr/bin/env bash
# 重建投影片。需要先取得 Slider：https://github.com/voidful/Slider
set -euo pipefail
SLIDER="${SLIDER:-$HOME/.claude/skills/slider}"
cd "$(dirname "$0")/.."

python3 build/build_slides.py
python3 "$SLIDER/scripts/render_slideshow_artifact.py" \
  --slide-data slide_data.json --mode html \
  --theme dark-terminal \
  --title "從 Claude Code、Gemini CLI 與 Codex 認識 Harness" \
  --output index.html
python3 build/patch_theme.py index.html
echo "✓ index.html"
