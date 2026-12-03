#!/usr/bin/env bash
# Build PDFs from their LaTeX sources. PDFs are cache (see README.md, "Conventions"): they are not
# stored, and this rebuilds them beside their .tex files.
#   ./build-pdfs.sh                 build every PDF that is missing
#   ./build-pdfs.sh --force         rebuild all of them
#   ./build-pdfs.sh a/b.tex ...     build the named sources
# A source is any tracked .tex with \documentclass (files it \input's are built with it).
# crystalline/ is left out: Overleaf builds it.
set -u
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"
FORCE=0; [ "${1:-}" = "--force" ] && { FORCE=1; shift; }
if [ $# -gt 0 ]; then srcs=("$@"); else
  mapfile -t srcs < <(git ls-files '*.tex' | grep -v '/crystalline/' | while read -r t; do
    grep -q '\\documentclass' "$t" && echo "$t"; done)
fi
ok=0; bad=0
for t in "${srcs[@]}"; do
  pdf="${t%.tex}.pdf"
  [ $FORCE = 0 ] && [ -f "$pdf" ] && continue
  d="$(dirname "$t")"; f="$(basename "$t")"
  if (cd "$d" && latexmk -pdf -interaction=nonstopmode -halt-on-error -quiet "$f" > /dev/null 2>&1); then
    ok=$((ok+1)); echo "  built  $pdf"
  else
    bad=$((bad+1)); echo "  FAILED $t (see ${t%.tex}.log)"; continue
  fi
  (cd "$d" && latexmk -c -quiet "$f" > /dev/null 2>&1)
done
echo "$ok built, $bad failed"
[ $bad = 0 ]
