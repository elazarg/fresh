#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      if (!c(x)) {
        o1 = o0;
        o0 = o1;
      } else {
        use(*o0); // A9
        o1 = o0;
        ok1 = o1.has_value();
      }
      if (!o0) return 0;
      L2:
      x = g(x);
      use(*o1); // A10
      x = g(x);
      if (c(x)) goto L2;
      goto L1;
    }
    case 1: {
      for (int i1 = 0; c(i1); ++i1) {
      use(*o0); // A5
      o1 = o0;
      }
      for (int i2 = 0; c(i2); ++i2) {
      if (!o1) return 0;
      if (o1) use(*o1); // A6
      if (o1) use(*o1); // A7
      }
      if (ok1) use(*o1); // A8
      return 0;
    }
    case 0: {
      if (!c(x)) {
        if (o0) use(*o0); // A3
        x = g(x);
        ok1 = o1.has_value();
      } else {
        use(*o1); // A1
        if (ok1) use(*o1); // A2
      }
      if (o1) use(*o1); // A4
      break;
    }
  }
  if (!c(x)) {
L3:
    switch (g(x)) {
      default: {
        x = g(x);
        if (o1) use(*o1); // A12
        if (o1) use(*o1); // A13
        goto L3;
      }
      case 1: {
        o1 = p;
        o0 = p;
        return 0;
      }
      case 0: {
        if (ok1) use(*o1); // A11
        break;
      }
    }
    if (o1) use(*o1); // A14
    ok0 = false;
  } else {
    ok0 = false;
    x = g(x);
  }
  if (ok1) use(*o1); // A15
  ok1 = false;
  if (ok0) use(*o0); // A16
  if (ok1) use(*o1); // A17
  use(*o0); // A18
  return 0;
}
