#!/usr/bin/env bash
# Render a deck to PDF and one PNG per slide.
# Usage: render.sh deck.html [output-folder]
# Needs Chrome or Chromium, and pdftoppm (poppler) for the PNGs.
set -euo pipefail
in=$(realpath "$1"); out=${2:-out}; mkdir -p "$out"
chrome=${CHROME:-}
if [ -z "$chrome" ]; then
  for c in google-chrome chromium chromium-browser "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; do
    if command -v "$c" >/dev/null 2>&1; then chrome=$c; break; fi
  done
fi
[ -n "$chrome" ] || { echo "Chrome not found. Set CHROME=/path/to/chrome" >&2; exit 1; }
"$chrome" --headless --disable-gpu ${CHROME_FLAGS:-} --allow-file-access-from-files \
  --virtual-time-budget=10000 --no-pdf-header-footer --print-to-pdf="$out/deck.pdf" "file://$in"
rm -f "$out"/slide-*.png
pdftoppm -r 96 -png "$out/deck.pdf" "$out/slide"
echo "Wrote $out/deck.pdf and $(ls "$out"/slide-*.png | wc -l | tr -d ' ') slide images"
