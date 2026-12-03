// t10_seq_while with each loop rewritten so that the exit is the FIRST successor of the
// loop test (same semantics, reversed successor order).
#include <optional>
bool c(int);
void use(int);
void f(int x, std::optional<int> o0) {
  bool ok0 = o0.has_value();
  for (;;) { if (!c(x)) break; o0 = 1; }
  for (;;) { if (!c(x)) break; x = x + 1; }
  if (ok0) use(*o0);                 // line 10
}
