#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) {
    use(*o1); // A1
    if (o0) use(*o0); // A2
    for (int i1 = 0; c(i1); ++i1) {
    o0.reset();
    if (ok1) use(*o1); // A3
    }
  } else {
    for (;;) { if (c(x)) {
      ok0 = o0.has_value();
    } else break; }
    if (c(x)) {
      x = g(x);
      if (o0) use(*o0); // A4
      if (ok0) use(*o0); // A5
    } else {
      o1 = o0;
    }
    do {
    o1.reset();
    o1.reset();
    o1.reset();
    } while (c(x));
  }
L1:
  switch (g(x)) {
    case 0: {
      for (int i2 = 0; c(i2); ++i2) {
      if (ok1) use(*o1); // A6
      o1.reset();
      }
      break;
    }
    case 1: {
      ok1 = false;
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      return 0;
    }
    default: {
      x = g(x);
      if (!o1) return 0;
      L2:
      x = g(x);
      if (ok0) use(*o0); // A7
      if (!o0) return 0;
      if (ok0) use(*o0); // A8
      if (c(x)) goto L2;
      goto L1;
    }
  }
  do {
  do {
  use(*o0); // A9
  if (o0) use(*o0); // A10
  } while (c(x));
  if (ok1) use(*o1); // A11
  } while (c(x));
  L3:
  x = g(x);
  if (!o1) return 0;
  if (c(x)) {
    if (o0) use(*o0); // A12
    x = g(x);
  } else {
    if (!o1) return 0;
  }
  if (c(x)) goto L3;
  if (ok0) use(*o0); // A13
  if (ok1) use(*o1); // A14
  use(*o0); // A15
  return 0;
}
