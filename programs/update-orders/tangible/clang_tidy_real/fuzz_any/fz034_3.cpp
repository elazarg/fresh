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
      if (ok0) use(*o0); // A1
      if (c(x)) goto L2;
      if (o1) use(*o1); // A2
      break;
    }
    case 1: {
      ok1 = o1.has_value();
      if (c(x)) {
        if (c(x)) { o0 = p; ok0 = p.has_value(); }
        ok1 = o1.has_value();
      } else {
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
        if (!o0) return 0;
        x = g(x);
      }
      do {
      if (ok0) use(*o0); // A3
      x = g(x);
      } while (c(x));
      return 0;
    }
    default: {
      x = g(x);
L3:
      switch (g(x)) {
        case 0: {
          o0 = 1;
          break;
        }
        case 1: {
          if (o1) use(*o1); // A4
          o1 = o0;
          o1 = o0;
          return 0;
        }
        default: {
          x = g(x);
          if (o0) use(*o0); // A5
          goto L3;
        }
      }
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      goto L1;
    }
  }
  do {
  for (int i1 = 0; c(i1); ++i1) {
  x = g(x);
  if (o0) use(*o0); // A6
  }
  o0 = p;
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  } while (c(x));
  if (c(x)) {
    if (c(x)) {
      o0 = 1;
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      if (ok0) use(*o0); // A7
    } else {
      use(*o0); // A8
    }
    if (c(x)) {
      o1 = 1;
    } else {
      if (o0) use(*o0); // A9
      o1.reset();
    }
    o0 = 1;
  } else {
    o0 = 1;
    for (;;) { if (c(x)) {
      if (ok0) use(*o0); // A10
    } else break; }
  }
  if (c(x)) {
    L4:
    x = g(x);
    o1 = 1;
    if (c(x)) goto L4;
    L5:
    x = g(x);
    o0 = p;
    if (ok0) use(*o0); // A11
    if (c(x)) goto L5;
  } else {
    for (int i2 = 0; c(i2); ++i2) {
    o1.reset();
    if (o1) use(*o1); // A12
    }
    for (int i3 = 0; c(i3); ++i3) {
    ok1 = o1.has_value();
    if (o0) use(*o0); // A13
    }
  }
  if (ok0) use(*o0); // A14
  if (ok1) use(*o1); // A15
  use(*o0); // A16
  return 0;
}
