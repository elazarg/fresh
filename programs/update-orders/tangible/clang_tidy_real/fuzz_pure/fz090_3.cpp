#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) {
    ok0 = o0.has_value();
    L1:
    x = g(x);
    x = g(x);
    use(*o1); // A1
    if (ok1) use(*o1); // A2
    if (c(x)) goto L1;
    if (c(x)) {
      use(*o1); // A3
    } else {
      ok0 = false;
      o0 = o1;
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
    }
  } else {
    L2:
    x = g(x);
    if (ok0) use(*o0); // A4
    if (c(x)) goto L2;
  }
L3:
  switch (g(x)) {
    case 0: {
L4:
      switch (g(x)) {
        case 0: {
          ok1 = o1.has_value();
          ok1 = o1.has_value();
          break;
        }
        case 1: {
          use(*o1); // A5
          o1 = p;
          return 0;
        }
        default: {
          x = g(x);
          use(*o1); // A6
          goto L4;
        }
      }
      L5:
      x = g(x);
      x = g(x);
      if (c(x)) goto L5;
      break;
    }
    case 1: {
      for (int i1 = 0; c(i1); ++i1) {
      if (o1) use(*o1); // A7
      }
      for (int i2 = 0; c(i2); ++i2) {
      ok0 = o0.has_value();
      o1 = o0;
      ok0 = o0.has_value();
      }
      if (c(x)) {
        if (ok0) use(*o0); // A8
      } else {
        if (c(x)) { o0 = p; ok0 = p.has_value(); }
      }
      return 0;
    }
    default: {
      x = g(x);
L6:
      switch (g(x)) {
        case 0: {
          use(*o0); // A9
          x = g(x);
          break;
        }
        case 1: {
          if (!o0) return 0;
          if (!o0) return 0;
          if (ok0) use(*o0); // A10
          return 0;
        }
        default: {
          x = g(x);
          if (!o0) return 0;
          goto L6;
        }
      }
      goto L3;
    }
  }
  use(*o1); // A11
L7:
  switch (g(x)) {
    case 0: {
      o1 = o0;
      break;
    }
    case 1: {
      o1 = o0;
      x = g(x);
      return 0;
    }
    default: {
      x = g(x);
      for (;;) { if (c(x)) {
        use(*o1); // A12
        if (o0) use(*o0); // A13
      } else break; }
      do {
      use(*o0); // A14
      x = g(x);
      } while (c(x));
      goto L7;
    }
  }
  if (ok0) use(*o0); // A15
  if (ok1) use(*o1); // A16
  use(*o0); // A17
  return 0;
}
