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
      do {
      if (o0) use(*o0); // A4
      if (ok0) use(*o0); // A5
      } while (c(x));
      for (int i1 = 0; c(i1); ++i1) {
      if (!o1) return 0;
      if (ok0) use(*o0); // A6
      }
      if (ok0) use(*o0); // A7
      goto L1;
    }
    case 1: {
      if (ok0) use(*o0); // A1
L2:
      switch (g(x)) {
        default: {
          x = g(x);
          if (ok1) use(*o1); // A3
          if (!o0) return 0;
          goto L2;
        }
        case 1: {
          o1 = o0;
          if (c(x)) { o1 = p; ok1 = p.has_value(); }
          return 0;
        }
        case 0: {
          x = g(x);
          if (ok0) use(*o0); // A2
          break;
        }
      }
      return 0;
    }
    case 0: {
      x = g(x);
      if (!c(x)) {
        o0 = p;
      } else {
        o0 = p;
      }
      break;
    }
  }
  x = g(x);
  if (ok0) use(*o0); // A8
  if (ok1) use(*o1); // A9
  use(*o0); // A10
  return 0;
}
