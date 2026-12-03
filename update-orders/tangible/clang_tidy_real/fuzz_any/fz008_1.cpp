#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  o0 = 1;
  if (!c(x)) {
    use(*o1); // A5
  } else {
    do {
    if (o1) use(*o1); // A1
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
    use(*o0); // A2
    } while (c(x));
    if (!c(x)) {
      if (o1) use(*o1); // A3
      o0.reset();
      o1.reset();
    } else {
      o1 = p;
    }
L1:
    switch (g(x)) {
      default: {
        x = g(x);
        ok1 = o1.has_value();
        goto L1;
      }
      case 1: {
        ok0 = false;
        o0 = p;
        return 0;
      }
      case 0: {
        if (o0) use(*o0); // A4
        o0.reset();
        break;
      }
    }
  }
L2:
  switch (g(x)) {
    default: {
      x = g(x);
      if (!c(x)) {
        o1 = p;
        use(*o1); // A10
        ok0 = o0.has_value();
      } else {
        if (ok1) use(*o1); // A9
        ok0 = false;
      }
      x = g(x);
      goto L2;
    }
    case 1: {
L4:
      switch (g(x)) {
        default: {
          x = g(x);
          if (!o0) return 0;
          goto L4;
        }
        case 1: {
          o0 = o1;
          use(*o0); // A7
          if (o1) use(*o1); // A8
          return 0;
        }
        case 0: {
          o0 = p;
          if (!o0) return 0;
          x = g(x);
          break;
        }
      }
      return 0;
    }
    case 0: {
      L3:
      x = g(x);
      if (!o1) return 0;
      if (ok0) use(*o0); // A6
      x = g(x);
      if (c(x)) goto L3;
      break;
    }
  }
  if (ok0) use(*o0); // A11
  if (ok1) use(*o1); // A12
  use(*o0); // A13
  return 0;
}
