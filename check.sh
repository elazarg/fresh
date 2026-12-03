#!/usr/bin/env bash
# Checks for Claude's folders (see README.md).  Every script locates its own imports and data
# relative to its file, so all commands below are run from the workspace root.
#   ./check.sh          fast set (about 2.5 minutes)
#   ./check.sh --slow   also the multi-minute checks
# Codex's folders have their own check scripts; see RESEARCH.md.
set -u
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"
PY="$ROOT/.venv/bin/python"
export PYTHONDONTWRITEBYTECODE=1 PYTHONWARNINGS=ignore
SLOW=0; [ "${1:-}" = "--slow" ] && SLOW=1
pass=0; fail=0; failed=()
LOG="$(mktemp)"

report() {                    # report <status> <start> <label>
  printf '  %-4s  %4ss  %s\n' "$1" "$(( $(date +%s) - $2 ))" "$3"
  if [ "$1" = ok ]; then pass=$((pass+1)); else fail=$((fail+1)); failed+=("$3"); tail -5 "$LOG" | sed 's/^/          /'; fi
}
py() {                        # py <timeout-seconds> <script> [args...]
  local limit="$1"; shift; local start=$(date +%s)
  if timeout "$limit" "$PY" "$@" > "$LOG" 2>&1; then report ok "$start" "$*"; else report FAIL "$start" "$*"; fi
}
lean() {                      # lean <project folder>   (lake must run inside the project)
  local start=$(date +%s)
  if (cd "$1" && timeout 900 lake build > "$LOG" 2>&1); then report ok "$start" "lake build in $1"; else report FAIL "$start" "lake build in $1"; fi
}

echo "bit-and-arithmetic expressions"
py 60  bit-arithmetic/tests/test_mbatool.py
py 120 bit-arithmetic/tests/test_bitserial.py
py 120 bit-arithmetic/tests/test_xorlin.py
py 120 bit-arithmetic/tests/test_hygiene.py
py 180 bit-arithmetic/tests/test_simplify.py
py 60  bit-arithmetic/lib/universal.py
py 60  bit-arithmetic/structure/lexgreedy.py 12
py 60  bit-arithmetic/structure/mba_digit_certificate.py 2 8 --table
lean   bit-arithmetic/lean

echo "update orders (Hecke-Kiselman)"
py 120 update-orders/lib/hk_terms.py 4 20
py 60  update-orders/conjecture/independent_check.py
py 60  update-orders/conjecture/collide.py
py 60  update-orders/conjecture/family.py
py 60  update-orders/conjecture/certify.py
py 60  update-orders/multitubes/accumulate.py edge
lean   update-orders/multitubes/lean-sketch

echo "smallest-number constructions"
py 30  greedy/nim.py

echo "second wave"
py 60  compositional-ties/orchestrator_check.py
py 120 parsimony-algebra/topfree.py 3 4 20000
py 60  test-set-principles/saturating_widths.py
py 60  test-set-principles/self_injective.py
py 60  splitting-grammars/bio-chem/orchestrator_check.py
py 60  splitting-grammars/bio-chem/testset.py
py 30  near-symmetry/tests/check_fast.py

echo "looped numerals"
py 60  looped-numerals/tests/test_looped.py
py 60  looped-numerals/experiments/pictures.py 4
py 120 looped-numerals/experiments/primes.py 200000
py 60  looped-numerals/experiments/census.py 4
py 60  looped-numerals/experiments/base_b.py
py 60  looped-numerals/experiments/hypersets.py 4

echo "galactic hints"
py 60  galactic-hints/tests/test_crossing_identity.py
py 60  galactic-hints/experiments/amplification.py
py 60  galactic-hints/experiments/crack.py
py 60  galactic-hints/experiments/survey_probes.py
py 120 galactic-hints/followups/zeta-transfer/verify.py
py 60  galactic-hints/followups/c7-ptolemy/verify_graph_results.py
py 60  galactic-hints/followups/growing-parameters/check.py
py 120 galactic-hints/followups/external-memory-transforms/check.py
py 120 galactic-hints/followups/two-direction-width/check.py
py 120 galactic-hints/followups/coding-price-set/check.py
py 120 galactic-hints/followups/function-computation-prices/check.py
py 120 galactic-hints/followups/memory-over-time/check.py
py 120 galactic-hints/followups/price-geometry-six-points/check.py
py 120 galactic-hints/followups/locc-spectrum-wires/check.py
py 120 galactic-hints/followups/architecture-cuts/check.py

echo "complexity written as what produces it"
py 60  complexity-generators/tests/test_laws.py
py 60  complexity-generators/experiments/readings.py
py 60  complexity-generators/experiments/spectrum.py
py 60  complexity-generators/experiments/copies.py
py 60  complexity-generators/tools/read.py --selftest
py 120 complexity-generators/experiments/maintain_use.py

if [ $SLOW = 1 ]; then
  echo "slow checks"
  py 900 looped-numerals/experiments/census.py 5
  py 600 bit-arithmetic/tests/test_nested.py
  py 300 parsimony-algebra/verify.py
  py 300 parsimony-algebra/certify.py
  py 600 test-set-principles/orchestrator_check.py
  py 120 splitting-grammars/bio-chem/census.py 4 10
  py 300 splitting-grammars/entanglement/langstates.py
fi

rm -f "$LOG"
find "$ROOT" -name __pycache__ -not -path "$ROOT/.venv/*" -prune -exec rm -rf {} + 2>/dev/null
echo
echo "$pass passed, $fail failed"
[ $fail = 0 ] || { printf '  %s\n' "${failed[@]}"; exit 1; }
