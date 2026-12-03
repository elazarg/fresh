#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (!c(x)) {
    for (int i1 = 0; c(i1); ++i1) {
    ok0 = false;
    }
  } else {
    if (!o1) return 0;
    o1.reset();
  }
  if (!c(x)) {
    do {
    ok1 = o1.has_value();
    x = g(x);
    } while (c(x));
  } else {
    while (c(x)) {
      o1 = 1;
      x = g(x);
      ok0 = o0.has_value();
    }
    if (!c(x)) {
      use(*o1); // A2
      o1.reset();
    } else {
      o0 = p;
      if (!o1) return 0;
      if (ok0) use(*o0); // A1
    }
  }
  if (ok1) use(*o1); // A3
  ok1 = o1.has_value();
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
