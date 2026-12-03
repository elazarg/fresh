// Minimal witness (reduced from fuzz case fz118 with red.py). Two sequential loops; the
// access is safe: ok0 == o0.has_value() on entry and loop 1 only ever assigns o0 = 1.
#include <optional>
bool c(int);
void use(int);
void f(int x, std::optional<int> o0) {
  bool ok0 = o0.has_value();
  while (c(x)) { o0 = 1; }
  while (c(x)) { x = x + 1; }
  if (ok0) use(*o0);                 // line 10
}
