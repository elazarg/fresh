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
          o1.reset();
          ok0 = false;
          break;
        }
        case 1: {
          use(*o1); // A1
          return 0;
        }
        default: {
          x = g(x);
          x = g(x);
          if (o0) use(*o0); // A2
          if (o0) use(*o0); // A3
          goto L2;
        }
      }
      o1 = p;
      o0 = p;
      break;
    }
    case 1: {
      for (int i1 = 0; c(i1); ++i1) {
      if (o1) use(*o1); // A4
      ok0 = false;
      }
      L3:
      x = g(x);
      if (o1) use(*o1); // A5
      if (!o1) return 0;
      if (c(x)) goto L3;
      for (int i2 = 0; c(i2); ++i2) {
      use(*o1); // A6
      o1 = p;
      use(*o1); // A7
      }
      return 0;
    }
    default: {
      x = g(x);
      if (c(x)) {
        x = g(x);
      } else {
        if (!o1) return 0;
        if (!o0) return 0;
        if (ok1) use(*o1); // A8
      }
      goto L1;
    }
  }
  L4:
  x = g(x);
  for (;;) { if (c(x)) {
    if (o0) use(*o0); // A9
    use(*o0); // A10
    x = g(x);
  } else break; }
  if (c(x)) goto L4;
  for (int i3 = 0; c(i3); ++i3) {
  x = g(x);
  for (int i4 = 0; c(i4); ++i4) {
  use(*o1); // A11
  o0 = 1;
  if (o0) use(*o0); // A12
  }
  }
  for (;;) { if (c(x)) {
    for (int i5 = 0; c(i5); ++i5) {
    o1 = o0;
    }
    do {
    o1 = o0;
    if (o0) use(*o0); // A13
    use(*o1); // A14
    } while (c(x));
    use(*o1); // A15
  } else break; }
  if (ok0) use(*o0); // A16
  if (ok1) use(*o1); // A17
  use(*o0); // A18
  return 0;
}
