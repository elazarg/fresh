#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  x = g(x);
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      do {
      x = g(x);
      x = g(x);
      use(*o0); // A3
      } while (c(x));
L3:
      switch (g(x)) {
        default: {
          x = g(x);
          x = g(x);
          goto L3;
        }
        case 1: {
          if (o1) use(*o1); // A5
          if (!o1) return 0;
          if (o0) use(*o0); // A6
          return 0;
        }
        case 0: {
          if (!o0) return 0;
          if (ok0) use(*o0); // A4
          if (!o0) return 0;
          break;
        }
      }
L4:
      switch (g(x)) {
        default: {
          x = g(x);
          if (ok1) use(*o1); // A10
          use(*o1); // A11
          goto L4;
        }
        case 1: {
          if (o1) use(*o1); // A8
          use(*o1); // A9
          return 0;
        }
        case 0: {
          if (o1) use(*o1); // A7
          x = g(x);
          break;
        }
      }
      goto L1;
    }
    case 1: {
      o1 = p;
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
      return 0;
    }
    case 0: {
      do {
      o1 = p;
      if (!o0) return 0;
      if (ok0) use(*o0); // A1
      } while (c(x));
      x = g(x);
      L2:
      x = g(x);
      if (o0) use(*o0); // A2
      x = g(x);
      if (c(x)) goto L2;
      break;
    }
  }
  if (ok0) use(*o0); // A12
  if (ok1) use(*o1); // A13
  use(*o0); // A14
  return 0;
}
