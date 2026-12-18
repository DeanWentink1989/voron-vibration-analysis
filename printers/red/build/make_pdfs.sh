#!/usr/bin/env bash
# Builds cut-list.pdf and assembly-manual.pdf from the markdown files next to this script.
# Needs pandoc and either Chrome or Chromium (page numbers included) or wkhtmltopdf (no page numbers).
# Run from anywhere:  bash make_pdfs.sh
set -euo pipefail
cd "$(dirname "$0")"

chrome=""
for c in google-chrome chromium chromium-browser; do
  if command -v "$c" >/dev/null 2>&1; then chrome="$c"; break; fi
done

build() {
  local name="$1" title="$2"
  local tmp=".${name}.tmp.html" head=".${name}.tmp-head.html"
  trap 'rm -f "$tmp" "$head"; [ -n "${profile:-}" ] && rm -rf "$profile"' RETURN
  printf '<style>@page { @bottom-center { content: "%s    " counter(page) " / " counter(pages); font-size: 8pt; color: #666; } }</style>\n' "$title" > "$head"
  pandoc "$name.md" -f gfm -t html5 --standalone \
    --metadata pagetitle="$title" -c print.css -H "$head" -o "$tmp"
  if [ -n "$chrome" ]; then
    profile="$(mktemp -d)"
    "$chrome" --headless=new --no-sandbox --disable-gpu --user-data-dir="$profile" \
      --no-pdf-header-footer --print-to-pdf="$PWD/$name.pdf" "file://$PWD/$tmp" >/dev/null 2>&1
  else
    wkhtmltopdf --quiet --enable-local-file-access --page-size A4 \
      -T 14mm -B 16mm -L 14mm -R 14mm --title "$title" "$tmp" "$name.pdf" 2>/dev/null
  fi
  echo "Wrote $name.pdf"
}

build cut-list "Cut list and machining sheet: Red frame"
build assembly-manual "Assembly manual: Red frame"
