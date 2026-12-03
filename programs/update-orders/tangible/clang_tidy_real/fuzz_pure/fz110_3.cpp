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
      if (o0) use(*o0); // A1
      L2:
      x = g(x);
      x = g(x);
      x = g(x);
      if (c(x)) goto L2;
      break;
    }
    case 1: {
      for (;;) { if (c(x)) {
        use(*o0); // A2
        ok0 = false;
        o1 = p;
      } else break; }
      o0.reset();
      return 0;
    }
    default: {
      x = g(x);
      for (int i1 = 0; c(i1); ++i1) {
      if (!o1) return 0;
      if (!o1) return 0;
      }
      goto L1;
    }
  }
  o0 = 1;
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
