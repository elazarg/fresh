#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
L1:
  switch (g(x)) {
    case 0: {
      L2:
      x = g(x);
      o1 = o0;
      o0 = o1;
      if (c(x)) goto L2;
      o0.reset();
      break;
    }
    case 1: {
      do {
      ok0 = false;
      } while (c(x));
      o1 = o0;
      for (int i1 = 0; c(i1); ++i1) {
      o1 = p;
      }
      return 0;
    }
    default: {
      x = g(x);
      if (!o1) return 0;
      o1 = o0;
      goto L1;
    }
  }
  for (;;) { if (c(x)) {
    for (int i2 = 0; c(i2); ++i2) {
    if (!o1) return 0;
    o0 = 1;
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
    }
    for (int i3 = 0; c(i3); ++i3) {
    o0.reset();
    x = g(x);
    }
  } else break; }
  if (ok0) use(*o0); // A1
  if (ok1) use(*o1); // A2
  use(*o0); // A3
  return 0;
}
