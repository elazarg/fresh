#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (!c(x)) {
    L1:
    x = g(x);
    if (ok0) use(*o0); // A1
    use(*o1); // A2
    if (o0) use(*o0); // A3
    if (c(x)) goto L1;
    do {
    if (ok1) use(*o1); // A4
    use(*o1); // A5
    o0 = o1;
    } while (c(x));
  } else {
    do {
    if (!o1) return 0;
    o1 = 1;
    if (!o0) return 0;
    } while (c(x));
    while (c(x)) {
      o0 = p;
      o0 = p;
    }
  }
  if (!c(x)) {
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
  } else {
    do {
    if (!o0) return 0;
    } while (c(x));
    if (!c(x)) {
      x = g(x);
      o0 = 1;
      if (o0) use(*o0); // A6
    } else {
      o1.reset();
      o0 = o1;
    }
    if (o1) use(*o1); // A7
  }
L2:
  switch (g(x)) {
    default: {
      x = g(x);
      if (!c(x)) {
        use(*o1); // A14
        use(*o0); // A15
      } else {
        if (o1) use(*o1); // A13
      }
      if (o0) use(*o0); // A16
L4:
      switch (g(x)) {
        default: {
          x = g(x);
          if (ok1) use(*o1); // A20
          if (o1) use(*o1); // A21
          x = g(x);
          goto L4;
        }
        case 1: {
          use(*o0); // A19
          return 0;
        }
        case 0: {
          x = g(x);
          if (ok0) use(*o0); // A17
          if (ok0) use(*o0); // A18
          break;
        }
      }
      goto L2;
    }
    case 1: {
      o1.reset();
      use(*o1); // A11
      if (o1) use(*o1); // A12
      return 0;
    }
    case 0: {
      ok0 = o0.has_value();
L3:
      switch (g(x)) {
        default: {
          x = g(x);
          if (!o1) return 0;
          use(*o1); // A10
          if (!o1) return 0;
          goto L3;
        }
        case 1: {
          if (c(x)) { o1 = p; ok1 = p.has_value(); }
          x = g(x);
          use(*o1); // A9
          return 0;
        }
        case 0: {
          if (o1) use(*o1); // A8
          if (c(x)) { o0 = p; ok0 = p.has_value(); }
          break;
        }
      }
      break;
    }
  }
  if (ok0) use(*o0); // A22
  if (ok1) use(*o1); // A23
  use(*o0); // A24
  return 0;
}
