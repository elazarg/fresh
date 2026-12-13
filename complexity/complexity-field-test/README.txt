Start with primer/what-must-an-algorithm-remember.pdf (2 pages).
field-notes.pdf has the full field report, proofs and limits (5 pages).
promise/tradeoff.pdf gives the exploratory result on incompatible local optima (3 pages).
The follow-up starts at promise/timing.md and continues in promise/fractional.md
and promise/private.md. Run promise/check_timing.py with the repository's Python
environment for the additional checks.

The original commitments and numerical forecasts are plain files:
  protocol.txt              bf2a34febf58d04a999f3596d3bc67ac3df3e9583ee17c2f18a4e1b6121aed41
  contest/draw.json         615c35b2585a5c31247080b3adb867de72fab53d385f569acb10c7e59ea02f7d
  contest-predictions.txt   670b9fa9bb21c1e16f6cab8139e55e081b38fd2fdb3ec29f559321465d19a7b9
  numeric-lock.json         aade102bb5b0ff5543422f727e2a6fea4698de23c5ccaa10dd1910f3d02c5b0f
  split-coverage-lock.txt   4e5f278cae300b836a1aeccfe8214d12261a1312cbb7ef2ba4e547fc34e109c8
  blind/commitment.json     digests of the seed, independently generated fixtures, targets and oracle

Commands from this directory (Python 3.10+ and a C++17 compiler):
  python3 predict.py > /tmp/replayed-complexity-forecast.json
  cmp /tmp/replayed-complexity-forecast.json numeric-lock.json
  python3 blind/replay.py
  python3 blind/audit.py
  python3 contest/check_gravity_seats.py
  python3 contest/check_simple_stones.py
  c++ -std=c++17 -O2 contest/stone_comparison.cpp -o /tmp/replay-stone-comparison
  /tmp/replay-stone-comparison
  python3 contest/split_coverage.py
  python3 primer/check_example.py
  python3 promise/check.py

The 36 generated instances were selected within families specified by the researchers. The four external
tasks were randomly selected from the 20-slot frame in contest/draw.json. The illustrative 12-bag speed
comparison and promise tradeoff are exploratory. The 256-input coverage test has a separate prediction
lock. No wall-clock speedup is inferred from counting leaves of a search.
