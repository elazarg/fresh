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
L3:
      switch (g(x)) {
        default: {
          x = g(x);
          if (!o1) return 0;
          x = g(x);
          goto L3;
        }
        case 1: {
          if (o0) use(*o0); // A6
          x = g(x);
          return 0;
        }
        case 0: {
          x = g(x);
          x = g(x);
          break;
        }
      }
      goto L1;
    }
    case 1: {
      use(*o0); // A1
      L2:
      x = g(x);
      use(*o0); // A2
      if (o1) use(*o1); // A3
      use(*o0); // A4
      if (c(x)) goto L2;
      if (o0) use(*o0); // A5
      return 0;
    }
    case 0: {
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
      x = g(x);
      break;
    }
  }
  do {
  do {
  o0 = o1;
  x = g(x);
  } while (c(x));
  if (ok0) use(*o0); // A7
  } while (c(x));
  if (o1) use(*o1); // A8
  x = g(x);
  if (ok0) use(*o0); // A9
  if (ok1) use(*o1); // A10
  use(*o0); // A11
  return 0;
}
