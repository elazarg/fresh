#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  o0 = o1;
  o0 = p;
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      if (o0) use(*o0); // A4
      goto L1;
    }
    case 1: {
      L3:
      x = g(x);
      x = g(x);
      if (!o0) return 0;
      if (!o0) return 0;
      if (c(x)) goto L3;
      return 0;
    }
    case 0: {
      if (!c(x)) {
        x = g(x);
        x = g(x);
        if (ok0) use(*o0); // A1
      } else {
        x = g(x);
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
      }
L2:
      switch (g(x)) {
        default: {
          x = g(x);
          use(*o1); // A3
          goto L2;
        }
        case 1: {
          o1 = p;
          o1.reset();
          return 0;
        }
        case 0: {
          use(*o1); // A2
          break;
        }
      }
      break;
    }
  }
  o1.reset();
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
