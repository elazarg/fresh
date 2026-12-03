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
      x = g(x);
      x = g(x);
      if (!o1) return 0;
      x = g(x);
      if (c(x)) goto L2;
      do {
      ok0 = o0.has_value();
      } while (c(x));
      break;
    }
    case 1: {
L3:
      switch (g(x)) {
        case 0: {
          ok1 = o1.has_value();
          if (c(x)) { o0 = p; ok0 = p.has_value(); }
          if (o1) use(*o1); // A1
          break;
        }
        case 1: {
          if (ok0) use(*o0); // A2
          if (ok0) use(*o0); // A3
          o1.reset();
          return 0;
        }
        default: {
          x = g(x);
          if (ok1) use(*o1); // A4
          goto L3;
        }
      }
      do {
      ok0 = o0.has_value();
      o1 = p;
      } while (c(x));
      if (c(x)) {
        ok1 = o1.has_value();
        ok0 = o0.has_value();
        if (o0) use(*o0); // A5
      } else {
        if (o0) use(*o0); // A6
        o0 = 1;
      }
      return 0;
    }
    default: {
      x = g(x);
      for (;;) { if (c(x)) {
        if (o0) use(*o0); // A7
      } else break; }
      if (!o0) return 0;
      for (int i1 = 0; c(i1); ++i1) {
      x = g(x);
      if (!o0) return 0;
      }
      goto L1;
    }
  }
  for (;;) { if (c(x)) {
    if (!o0) return 0;
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
    do {
    x = g(x);
    if (ok1) use(*o1); // A8
    ok0 = o0.has_value();
    } while (c(x));
  } else break; }
  if (c(x)) {
L4:
    switch (g(x)) {
      case 0: {
        o1 = 1;
        break;
      }
      case 1: {
        o1 = p;
        if (!o0) return 0;
        return 0;
      }
      default: {
        x = g(x);
        use(*o1); // A9
        if (ok1) use(*o1); // A10
        use(*o1); // A11
        goto L4;
      }
    }
    for (;;) { if (c(x)) {
      if (ok1) use(*o1); // A12
    } else break; }
  } else {
    for (int i2 = 0; c(i2); ++i2) {
    if (!o0) return 0;
    ok0 = o0.has_value();
    }
    if (o1) use(*o1); // A13
    L5:
    x = g(x);
    x = g(x);
    if (c(x)) goto L5;
  }
  if (ok0) use(*o0); // A14
  if (ok1) use(*o1); // A15
  use(*o0); // A16
  return 0;
}
