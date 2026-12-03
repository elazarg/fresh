#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) {
    if (!o1) return 0;
    o1.reset();
  } else {
    for (int i1 = 0; c(i1); ++i1) {
    ok0 = false;
    }
  }
  if (c(x)) {
    for (;;) { if (c(x)) {
      o1 = 1;
      x = g(x);
      ok0 = o0.has_value();
    } else break; }
    if (c(x)) {
      o0 = p;
      if (!o1) return 0;
      if (ok0) use(*o0); // A1
    } else {
      use(*o1); // A2
      o1.reset();
    }
  } else {
    do {
    ok1 = o1.has_value();
    x = g(x);
    } while (c(x));
  }
  if (ok1) use(*o1); // A3
  ok1 = o1.has_value();
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
