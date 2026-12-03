#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (o1) use(*o1); // A1
  if (!o0) return 0;
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      do {
      ok0 = false;
      } while (c(x));
      goto L1;
    }
    case 1: {
      o0 = o1;
L3:
      switch (g(x)) {
        default: {
          x = g(x);
          ok0 = false;
          o0.reset();
          x = g(x);
          goto L3;
        }
        case 1: {
          if (ok0) use(*o0); // A3
          return 0;
        }
        case 0: {
          if (!o0) return 0;
          break;
        }
      }
L4:
      switch (g(x)) {
        default: {
          x = g(x);
          o1 = p;
          if (!o1) return 0;
          if (!o0) return 0;
          goto L4;
        }
        case 1: {
          o0 = 1;
          return 0;
        }
        case 0: {
          o1 = p;
          o0 = o1;
          if (c(x)) { o0 = p; ok0 = p.has_value(); }
          break;
        }
      }
      return 0;
    }
    case 0: {
      if (!c(x)) {
        use(*o0); // A2
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
      } else {
        o1.reset();
        o0 = p;
      }
      L2:
      x = g(x);
      o0.reset();
      o1 = p;
      if (c(x)) goto L2;
      o0 = p;
      break;
    }
  }
  if (o1) use(*o1); // A4
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
