#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      use(*o0); // A7
      goto L1;
    }
    case 1: {
      o1.reset();
      L2:
      x = g(x);
      if (!o0) return 0;
      if (o0) use(*o0); // A4
      if (c(x)) goto L2;
L3:
      switch (g(x)) {
        default: {
          x = g(x);
          x = g(x);
          goto L3;
        }
        case 1: {
          x = g(x);
          if (o0) use(*o0); // A6
          return 0;
        }
        case 0: {
          ok0 = o0.has_value();
          use(*o1); // A5
          if (c(x)) { o0 = p; ok0 = p.has_value(); }
          break;
        }
      }
      return 0;
    }
    case 0: {
      do {
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
      } while (c(x));
      use(*o0); // A1
      if (!c(x)) {
        o1 = o0;
        use(*o0); // A3
      } else {
        if (o1) use(*o1); // A2
        o1.reset();
      }
      break;
    }
  }
  o0 = p;
  o1 = 1;
  if (ok0) use(*o0); // A8
  if (ok1) use(*o1); // A9
  use(*o0); // A10
  return 0;
}
