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
  for (;;) { if (c(x)) {
    use(*o1); // A2
    use(*o0); // A3
    if (!o0) return 0;
  } else break; }
  do {
  if (!o1) return 0;
  if (!o1) return 0;
  use(*o1); // A4
  } while (c(x));
  if (c(x)) goto L1;
L2:
  switch (g(x)) {
    case 0: {
      for (;;) { if (c(x)) {
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
      } else break; }
      x = g(x);
      o1 = o0;
      break;
    }
    case 1: {
      o1 = o0;
      return 0;
    }
    default: {
      x = g(x);
L3:
      switch (g(x)) {
        case 0: {
          x = g(x);
          x = g(x);
          break;
        }
        case 1: {
          if (o1) use(*o1); // A5
          if (o0) use(*o0); // A6
          return 0;
        }
        default: {
          x = g(x);
          if (o0) use(*o0); // A7
          x = g(x);
          goto L3;
        }
      }
      goto L2;
    }
  }
  x = g(x);
  if (ok0) use(*o0); // A8
  if (ok1) use(*o1); // A9
  use(*o0); // A10
  return 0;
}
