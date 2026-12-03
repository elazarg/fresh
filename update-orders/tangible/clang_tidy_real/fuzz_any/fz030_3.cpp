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
      ok0 = o0.has_value();
      break;
    }
    case 1: {
      L2:
      x = g(x);
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
      if (c(x)) goto L2;
      L3:
      x = g(x);
      ok1 = false;
      o1 = o0;
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      if (c(x)) goto L3;
L4:
      switch (g(x)) {
        case 0: {
          x = g(x);
          break;
        }
        case 1: {
          o1 = 1;
          ok1 = false;
          o0 = 1;
          return 0;
        }
        default: {
          x = g(x);
          o1 = p;
          o0 = o1;
          goto L4;
        }
      }
      return 0;
    }
    default: {
      x = g(x);
      x = g(x);
      for (int i1 = 0; c(i1); ++i1) {
      ok0 = false;
      if (!o1) return 0;
      }
      goto L1;
    }
  }
L5:
  switch (g(x)) {
    case 0: {
      for (;;) { if (c(x)) {
        if (!o0) return 0;
        ok1 = false;
        o0 = o1;
      } else break; }
      L6:
      x = g(x);
      o1 = p;
      if (c(x)) goto L6;
      do {
      if (!o0) return 0;
      ok1 = o1.has_value();
      if (ok0) use(*o0); // A1
      } while (c(x));
      break;
    }
    case 1: {
      x = g(x);
      o1 = o0;
      o0 = p;
      return 0;
    }
    default: {
      x = g(x);
      for (int i2 = 0; c(i2); ++i2) {
      o0 = o1;
      o0 = o1;
      o1.reset();
      }
L7:
      switch (g(x)) {
        case 0: {
          o1 = 1;
          break;
        }
        case 1: {
          if (ok0) use(*o0); // A2
          return 0;
        }
        default: {
          x = g(x);
          o1.reset();
          goto L7;
        }
      }
      L8:
      x = g(x);
      if (ok1) use(*o1); // A3
      if (c(x)) goto L8;
      goto L5;
    }
  }
  if (ok1) use(*o1); // A4
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
