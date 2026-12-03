// t10_seq_exitfirst with the body as the FIRST successor of the loop test (same CFG shape
// as t10_seq_exitfirst except for successor order).
#include <optional>
bool c(int);
void use(int);
void f(int x, std::optional<int> o0) {
  bool ok0 = o0.has_value();
  for (;;) { if (c(x)) { o0 = 1; } else break; }
  for (;;) { if (c(x)) { x = x + 1; } else break; }
  if (ok0) use(*o0);                 // line 10
}
