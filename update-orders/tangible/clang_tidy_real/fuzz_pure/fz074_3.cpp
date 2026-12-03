#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  do {
  use(*o1); // A1
  if (c(x)) {
    if (o1) use(*o1); // A2
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
  } else {
    if (!o1) return 0;
  }
  for (int i1 = 0; c(i1); ++i1) {
  if (!o1) return 0;
  }
  } while (c(x));
L1:
  switch (g(x)) {
    case 0: {
      o1 = o0;
      break;
    }
    case 1: {
      x = g(x);
      do {
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
      } while (c(x));
      return 0;
    }
    default: {
      x = g(x);
      for (;;) { if (c(x)) {
        use(*o1); // A3
        if (!o1) return 0;
      } else break; }
      if (c(x)) {
        if (!o0) return 0;
        use(*o1); // A4
        use(*o0); // A5
      } else {
        if (ok0) use(*o0); // A6
        if (!o1) return 0;
      }
      goto L1;
    }
  }
L2:
  switch (g(x)) {
    case 0: {
      use(*o0); // A7
      break;
    }
    case 1: {
      for (;;) { if (c(x)) {
        o0.reset();
        if (ok0) use(*o0); // A8
      } else break; }
L3:
      switch (g(x)) {
        case 0: {
          o1 = p;
          if (ok1) use(*o1); // A9
          if (ok1) use(*o1); // A10
          break;
        }
        case 1: {
          x = g(x);
          return 0;
        }
        default: {
          x = g(x);
          if (ok0) use(*o0); // A11
          if (ok1) use(*o1); // A12
          goto L3;
        }
      }
      o0 = o1;
      return 0;
    }
    default: {
      x = g(x);
      if (!o1) return 0;
      use(*o1); // A13
      if (!o1) return 0;
      goto L2;
    }
  }
  for (;;) { if (c(x)) {
    if (c(x)) {
      ok1 = false;
      x = g(x);
    } else {
      if (ok1) use(*o1); // A14
      ok1 = o1.has_value();
    }
    do {
    x = g(x);
    o1 = 1;
    } while (c(x));
    o0.reset();
  } else break; }
  if (ok0) use(*o0); // A15
  if (ok1) use(*o1); // A16
  use(*o0); // A17
  return 0;
}
