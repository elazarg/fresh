#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  do {
  use(*o1); // A1
  if (!c(x)) {
    if (!o1) return 0;
  } else {
    if (o1) use(*o1); // A2
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
  }
  for (int i1 = 0; c(i1); ++i1) {
  if (!o1) return 0;
  }
  } while (c(x));
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      while (c(x)) {
        use(*o1); // A3
        if (!o1) return 0;
      }
      if (!c(x)) {
        if (ok0) use(*o0); // A6
        if (!o1) return 0;
      } else {
        if (!o0) return 0;
        use(*o1); // A4
        use(*o0); // A5
      }
      goto L1;
    }
    case 1: {
      x = g(x);
      do {
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
      } while (c(x));
      return 0;
    }
    case 0: {
      o1 = o0;
      break;
    }
  }
L2:
  switch (g(x)) {
    default: {
      x = g(x);
      if (!o1) return 0;
      use(*o1); // A13
      if (!o1) return 0;
      goto L2;
    }
    case 1: {
      while (c(x)) {
        o0.reset();
        if (ok0) use(*o0); // A8
      }
L3:
      switch (g(x)) {
        default: {
          x = g(x);
          if (ok0) use(*o0); // A11
          if (ok1) use(*o1); // A12
          goto L3;
        }
        case 1: {
          x = g(x);
          return 0;
        }
        case 0: {
          o1 = p;
          if (ok1) use(*o1); // A9
          if (ok1) use(*o1); // A10
          break;
        }
      }
      o0 = o1;
      return 0;
    }
    case 0: {
      use(*o0); // A7
      break;
    }
  }
  while (c(x)) {
    if (!c(x)) {
      if (ok1) use(*o1); // A14
      ok1 = o1.has_value();
    } else {
      ok1 = false;
      x = g(x);
    }
    do {
    x = g(x);
    o1 = 1;
    } while (c(x));
    o0.reset();
  }
  if (ok0) use(*o0); // A15
  if (ok1) use(*o1); // A16
  use(*o0); // A17
  return 0;
}
