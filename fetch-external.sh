#!/usr/bin/env bash
# Recreate the third-party source trees that some notes read (as data, never executed).
# They are cache: nothing in check.sh needs them, and any of them may be deleted to save disk.
# Each is a shallow, sparse checkout pinned to the commit the notes used.
#   ./fetch-external.sh            fetch all
#   ./fetch-external.sh llvm-tsp   fetch only the named ones (names below)
set -eu
ROOT="$(cd "$(dirname "$0")" && pwd)"
ONLY="$*"
fetch() {   # fetch <name> <dir> <url> <commit> [sparse pattern...]
  local name="$1" rel="$2" url="$3" rev="$4"; local dir="$ROOT/$rel"; shift 4
  if [ -n "$ONLY" ]; then case " $ONLY " in *" $name "*) ;; *) return 0;; esac; fi
  if [ -d "$dir/.git" ]; then echo "$name: present at $(git -C "$dir" rev-parse --short HEAD)"; return 0; fi
  mkdir -p "$dir" && git -C "$dir" init -q && git -C "$dir" remote add origin "$url"
  if [ $# -gt 0 ]; then git -C "$dir" sparse-checkout set --no-cone "$@"; fi
  git -C "$dir" fetch -q --depth 1 --filter=blob:none origin "$rev"
  git -C "$dir" -c advice.detachedHead=false checkout -q FETCH_HEAD
  echo "$name: $rel at $(git -C "$dir" rev-parse --short HEAD)"
}

fetch bitwuzla programs/bit-arithmetic/external/bitwuzla https://github.com/bitwuzla/bitwuzla.git 376c6c0d9bb93ba1084bf29f166b171ba49c3099 \
  '/src/rewrite/' \
  '/src/preprocess/'

fetch alive programs/bit-arithmetic/external/alive https://github.com/nunoplopes/alive.git d32f848ef2117be301a3a3f17cf0bf1cbc056e1c \
  '/tests/instcombine/' \
  '/tests/unit/*.opt' \
  '/tests/skip/' \
  '/llvm-pass/suite.opt' \
  '/tests/announcement_examples/'

fetch z3 programs/bit-arithmetic/external/z3 https://github.com/Z3Prover/z3.git a2cc0c789289300da6c5296b71de245c0b6dffec \
  '/src/ast/rewriter/bv*' \
  '/src/tactic/bv/' \
  '/src/ast/simplifiers/'

fetch cvc5 programs/bit-arithmetic/external/cvc5 https://github.com/cvc5/cvc5.git 23caf9a43114822ead2e59b7aba2b7f0a0d83119 \
  '/src/theory/bv/'

fetch ruler programs/bit-arithmetic/external/ruler https://github.com/uwplse/ruler.git 7ed456de94df26fdddc0c15417a987d101dc57b5 \
  '/baseline/' \
  '/tests/*.rs' \
  '/tests/recipes/' \
  '/src/bv.rs' \
  'scripts/oopsla21/cvc4-eval/' \
  'scripts/oopsla21/ablation/submitted-data/' \
  '/src/logger.rs' \
  '/src/enumo/ruleset.rs' \
  '/src/recipe_utils.rs' \
  '/src/lib.rs' \
  '/src/enumo/rule.rs'

fetch llvm-uo programs/update-orders/external/llvm https://github.com/llvm/llvm-project.git d3b54ce43f8c887787e977ffb5e406b90829c9e0 \
  '/clang/include/clang/Analysis/FlowSensitive/DataflowWorklist.h' \
  '/clang/include/clang/Analysis/FlowSensitive/*.h' \
  '/clang/lib/Analysis/FlowSensitive/TypeErasedDataflowAnalysis.cpp' \
  '/llvm/test/Transforms/FixIrreducible/*.ll' \
  '/llvm/test/Analysis/CycleInfo/*.ll' \
  '/llvm/test/Transforms/LoopSimplify/*.ll' \
  '/llvm/test/Analysis/BlockFrequencyInfo/*.ll' \
  '/llvm/test/Transforms/StructurizeCFG/*.ll' \
  '/mlir/lib/Analysis/DataFlowFramework.cpp' \
  '/clang/include/clang/Analysis/Analyses/*.h' \
  '/clang/lib/Analysis/LiveVariables.cpp' \
  '/clang/lib/Analysis/*.cpp' \
  '/clang/include/clang/Analysis/*.h' \
  '/clang/unittests/Analysis/*'

fetch zlib programs/update-orders/external/zlib https://github.com/madler/zlib.git 617e19a81f38c15ff04de9f86882f42ad8a8ffd1

fetch lua programs/update-orders/external/lua https://github.com/lua/lua.git c42d820bc0c3bc4f2ad536e19d2f05405af10387

fetch llvm-tsp programs/test-set-principles/external/llvm https://github.com/llvm/llvm-project.git a64589166b566f3d5ce0b064664ee55341c0e67c \
  '/llvm/lib/Transforms/InstCombine/InstCombineCalls.cpp' \
  '/llvm/lib/Transforms/InstCombine/InstCombineAddSub.cpp' \
  '/llvm/lib/Analysis/InstructionSimplify.cpp' \
  '/llvm/test/Transforms/InstCombine/saturating-add-sub*.ll' \
  '/llvm/test/Transforms/InstCombine/*minmax*.ll' \
  '/llvm/test/Transforms/InstCombine/*min*max*.ll' \
  '/llvm/test/Transforms/InstCombine/*sat*.ll' \
  '/llvm/test/Transforms/InstSimplify/*sat*.ll' \
  '/llvm/test/Transforms/InstSimplify/*minmax*.ll' \
  '/llvm/lib/Transforms/InstCombine/*.cpp' \
  '/llvm/lib/Analysis/ValueTracking.cpp' \
  '/llvm/test/Transforms/InstSimplify/*max*' \
  '/llvm/test/Transforms/InstSimplify/*min*'

# The two MBA benchmark corpora have their own script (unshallow history is needed for the pins).
if [ -z "$ONLY" ] || case " $ONLY " in *" benchmarks "*) true;; *) false;; esac; then "$ROOT/bit-arithmetic/tools/fetch_benchmarks.sh"; fi
