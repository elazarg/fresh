#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) {
    if (ok0) use(*o0); // A1
  } else {
    L1:
    x = g(x);
    if (!o0) return 0;
    o1 = p;
    if (c(x)) goto L1;
    for (int i1 = 0; c(i1); ++i1) {
    x = g(x);
    use(*o1); // A2
    }
    o0 = o1;
  }
  if (c(x)) {
    o0 = 1;
    if (c(x)) {
      if (!o0) return 0;
    } else {
      ok0 = false;
      use(*o1); // A3
      o0 = p;
    }
  } else {
    o0.reset();
    if (c(x)) {
      ok1 = o1.has_value();
    } else {
      o1.reset();
    }
  }
L2:
  switch (g(x)) {
    case 0: {
      x = g(x);
      for (;;) { if (c(x)) {
        o1.reset();
        if (!o1) return 0;
        o1 = 1;
      } else break; }
      break;
    }
    case 1: {
      do {
      if (ok1) use(*o1); // A4
      if (!o0) return 0;
      if (ok1) use(*o1); // A5
      } while (c(x));
      return 0;
    }
    default: {
      x = g(x);
      x = g(x);
      do {
      if (o0) use(*o0); // A6
      if (ok0) use(*o0); // A7
      if (ok1) use(*o1); // A8
      } while (c(x));
      goto L2;
    }
  }
L3:
  switch (g(x)) {
    case 0: {
L4:
      switch (g(x)) {
        case 0: {
          if (ok1) use(*o1); // A9
          break;
        }
        case 1: {
          ok0 = o0.has_value();
          ok0 = o0.has_value();
          return 0;
        }
        default: {
          x = g(x);
          x = g(x);
          goto L4;
        }
      }
      o1.reset();
      use(*o1); // A10
      break;
    }
    case 1: {
      do {
      o1.reset();
      x = g(x);
      } while (c(x));
      x = g(x);
      for (int i2 = 0; c(i2); ++i2) {
      o1.reset();
      }
      return 0;
    }
    default: {
      x = g(x);
      for (int i3 = 0; c(i3); ++i3) {
      ok1 = o1.has_value();
      o1 = p;
      use(*o1); // A11
      }
      if (c(x)) {
        x = g(x);
        if (!o0) return 0;
      } else {
        use(*o1); // A12
        o0 = p;
      }
L5:
      switch (g(x)) {
        case 0: {
          x = g(x);
          break;
        }
        case 1: {
          if (ok0) use(*o0); // A13
          ok0 = false;
          return 0;
        }
        default: {
          x = g(x);
          use(*o0); // A14
          if (o1) use(*o1); // A15
          o0 = p;
          goto L5;
        }
      }
      goto L3;
    }
  }
  if (ok0) use(*o0); // A16
  if (ok1) use(*o1); // A17
  use(*o0); // A18
  return 0;
}
