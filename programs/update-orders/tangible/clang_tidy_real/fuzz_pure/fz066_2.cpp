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
      switch (g(x)) {
        case 0: {
          ok1 = o1.has_value();
          o0.reset();
          if (o1) use(*o1); // A1
          break;
        }
        case 1: {
          o0.reset();
          if (ok0) use(*o0); // A2
          return 0;
        }
        default: {
          x = g(x);
          if (!o1) return 0;
          goto L2;
        }
      }
      x = g(x);
      ok1 = o1.has_value();
      break;
    }
    case 1: {
      L3:
      x = g(x);
      if (!o0) return 0;
      if (!o0) return 0;
      if (!o0) return 0;
      if (c(x)) goto L3;
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
      o0.reset();
      return 0;
    }
    default: {
      x = g(x);
      use(*o1); // A3
      do {
      if (o0) use(*o0); // A4
      } while (c(x));
      goto L1;
    }
  }
  ok0 = o0.has_value();
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
