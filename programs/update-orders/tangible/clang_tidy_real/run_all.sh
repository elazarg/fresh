#!/bin/bash
# usage: run_all.sh file.cpp [more.cpp...]  -> one line per (file, version): sorted warning line:col list
# Runs bugprone-unchecked-optional-access under clang-tidy 17..22 with the mock <optional>.
D=$(cd "$(dirname "$0")" && pwd)
for f in "$@"; do
  for v in 17 18 19 20 21 22; do
    w=$(clang-tidy-$v -checks='-*,bugprone-unchecked-optional-access' "$f" -- -std=c++17 -isystem "$D/mock" 2>&1 \
        | grep -E "warning: unchecked|error:" | sed -E 's/^[^:]*:([0-9]+):([0-9]+): (warning|error).*/\1:\2\3/; s/warning//' | sort -t: -n -k1,1 -k2,2 | tr '\n' ' ')
    echo "$(basename $f) v$v: $w"
  done
done
