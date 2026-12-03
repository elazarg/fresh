#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  ok1 = false;
  for (int i1 = 0; c(i1); ++i1) {
  do {
  if (ok1) use(*o1); // A1
  } while (c(x));
  do {
  if (!o0) return 0;
  } while (c(x));
  }
L1:
  switch (g(x)) {
    case 0: {
      o1 = o0;
L2:
      switch (g(x)) {
        case 0: {
          if (!o1) return 0;
          ok0 = false;
          break;
        }
        case 1: {
          if (!o0) return 0;
          o0.reset();
          ok0 = o0.has_value();
          return 0;
        }
        default: {
          x = g(x);
          x = g(x);
          x = g(x);
          goto L2;
        }
      }
      if (c(x)) {
        o1.reset();
      } else {
        use(*o0); // A2
        ok0 = false;
        if (!o0) return 0;
      }
      break;
    }
    case 1: {
      o1.reset();
      for (;;) { if (c(x)) {
        use(*o0); // A3
        o0 = p;
        o0.reset();
      } else break; }
      if (ok1) use(*o1); // A4
      return 0;
    }
    default: {
      x = g(x);
      if (ok1) use(*o1); // A5
      do {
      if (o1) use(*o1); // A6
      if (!o1) return 0;
      } while (c(x));
      goto L1;
    }
  }
  for (int i2 = 0; c(i2); ++i2) {
  L3:
  x = g(x);
  if (ok1) use(*o1); // A7
  if (!o0) return 0;
  if (c(x)) goto L3;
  L4:
  x = g(x);
  x = g(x);
  if (c(x)) goto L4;
  }
  if (ok0) use(*o0); // A8
  if (ok1) use(*o1); // A9
  use(*o0); // A10
  return 0;
}
