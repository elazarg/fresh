#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
  if (o0) use(*o0); // A1
  if (ok1) use(*o1); // A2
  if (c(x)) goto L1;
L2:
  switch (g(x)) {
    case 0: {
L3:
      switch (g(x)) {
        case 0: {
          x = g(x);
          o1 = 1;
          if (c(x)) { o0 = p; ok0 = p.has_value(); }
          break;
        }
        case 1: {
          o1 = 1;
          o1 = p;
          if (!o0) return 0;
          return 0;
        }
        default: {
          x = g(x);
          if (!o0) return 0;
          use(*o0); // A3
          use(*o0); // A4
          goto L3;
        }
      }
      break;
    }
    case 1: {
      o1 = o0;
      if (o0) use(*o0); // A5
      o0.reset();
      return 0;
    }
    default: {
      x = g(x);
      do {
      x = g(x);
      } while (c(x));
      use(*o0); // A6
      goto L2;
    }
  }
  if (ok0) use(*o0); // A7
  if (ok1) use(*o1); // A8
  use(*o0); // A9
  return 0;
}
