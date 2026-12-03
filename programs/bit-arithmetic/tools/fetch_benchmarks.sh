#!/usr/bin/env bash
# Fetch the public MBA benchmark corpora (untrusted text: the tools only parse it, never evaluate it)
# at the commits used in NOTES.md section 8, into programs/bit-arithmetic/benchmarks/ (ignored by the notes).
#   tools/fetch_benchmarks.sh            then e.g.
#   ../../.venv/bin/python -I lib/datasets_run.py benchmarks/gamba/experiments/datasets/qsynth_ea.txt
set -eu
HERE="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$HERE/benchmarks" && cd "$HERE/benchmarks"
fetch() {   # fetch <dir> <url> <commit>
  [ -d "$1" ] || git clone -q https://github.com/"$2".git "$1"
  git -C "$1" checkout -q "$3" 2>/dev/null || { git -C "$1" fetch -q --unshallow 2>/dev/null || true; git -C "$1" checkout -q "$3"; }
  echo "$1 at $(git -C "$1" rev-parse --short HEAD)"
}
fetch mbablast softsec-unh/MBA-Blast ceb12c2
fetch gamba DenuvoSoftwareSolutions/GAMBA 96691c0
