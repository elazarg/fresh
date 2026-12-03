#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  x = g(x);
  ok0 = false;
  if (c(x)) {
    for (;;) { if (c(x)) {
      x = g(x);
      use(*o1); // A1
    } else break; }
    if (ok0) use(*o0); // A2
  } else {
    do {
    x = g(x);
    } while (c(x));
    if (c(x)) {
      ok1 = false;
      o1.reset();
    } else {
      x = g(x);
    }
  }
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
