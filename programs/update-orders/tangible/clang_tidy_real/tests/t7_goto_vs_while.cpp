// mechanism probe: a loop whose body changes a bool.  Structured loops are widened at the
// loop-target block (bool -> Top), goto loops are not (no LoopTarget before #179546, LLVM 23),
// so the goto version never converges and hits the block-visit limit: the sentinel disappears.
#include <optional>
bool c(int);
void use(int);
void w(int x, bool b) {
  std::optional<int> s; use(*s);   // sentinel
  while (c(x)) { if (c(x + 1)) b = !b; }
}
void gt(int x, bool b) {
  std::optional<int> s; use(*s);   // sentinel
again:
  if (c(x + 1)) b = !b;
  if (c(x)) goto again;
}
void gt_int(int x, int n) {
  std::optional<int> s; use(*s);   // sentinel: ints compare equal when unknown, so this converges
again:
  if (c(x + 1)) n = n + 1;
  if (c(x)) goto again;
}
