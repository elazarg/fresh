#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
  do {
  use(*o0); // A1
  use(*o1); // A2
  } while (c(x));
  if (c(x)) goto L1;
L2:
  switch (g(x)) {
    case 0: {
      for (;;) { if (c(x)) {
        o1.reset();
        o1.reset();
      } else break; }
      break;
    }
    case 1: {
      o0 = p;
      return 0;
    }
    default: {
      x = g(x);
      if (c(x)) {
        use(*o0); // A3
        if (ok1) use(*o1); // A4
      } else {
        if (ok0) use(*o0); // A5
        if (o0) use(*o0); // A6
      }
      do {
      if (!o1) return 0;
      x = g(x);
      x = g(x);
      } while (c(x));
      goto L2;
    }
  }
  for (;;) { if (c(x)) {
    if (!o0) return 0;
L3:
    switch (g(x)) {
      case 0: {
        o0 = o1;
        break;
      }
      case 1: {
        ok1 = o1.has_value();
        return 0;
      }
      default: {
        x = g(x);
        if (o1) use(*o1); // A7
        x = g(x);
        goto L3;
      }
    }
L4:
    switch (g(x)) {
      case 0: {
        ok1 = false;
        break;
      }
      case 1: {
        use(*o1); // A8
        return 0;
      }
      default: {
        x = g(x);
        if (ok1) use(*o1); // A9
        goto L4;
      }
    }
  } else break; }
  o1 = o0;
  if (ok0) use(*o0); // A10
  if (ok1) use(*o1); // A11
  use(*o0); // A12
  return 0;
}
