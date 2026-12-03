#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) {
    o1 = o0;
  } else {
    do {
    ok0 = o0.has_value();
    } while (c(x));
    if (c(x)) {
      use(*o1); // A1
      o0 = p;
      x = g(x);
    } else {
      o1.reset();
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      o0 = o1;
    }
    o1 = 1;
  }
  if (c(x)) {
    for (int i1 = 0; c(i1); ++i1) {
    ok0 = false;
    }
    if (c(x)) {
      if (ok0) use(*o0); // A2
      if (!o1) return 0;
    } else {
      o1.reset();
      o0 = 1;
    }
  } else {
    for (;;) { if (c(x)) {
      o1.reset();
    } else break; }
    if (!o1) return 0;
  }
  use(*o0); // A3
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
