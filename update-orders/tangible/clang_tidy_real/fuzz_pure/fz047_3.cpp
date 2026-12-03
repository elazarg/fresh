#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) { o0 = p; ok0 = p.has_value(); }
  o0 = p;
  if (c(x)) {
    if (c(x)) {
      use(*o0); // A1
      o0 = o1;
    } else {
      ok1 = false;
    }
    o1 = 1;
    for (;;) { if (c(x)) {
      ok0 = o0.has_value();
      if (ok0) use(*o0); // A2
      use(*o1); // A3
    } else break; }
  } else {
L1:
    switch (g(x)) {
      case 0: {
        o1 = o0;
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
        break;
      }
      case 1: {
        if (!o1) return 0;
        if (!o1) return 0;
        return 0;
      }
      default: {
        x = g(x);
        if (o1) use(*o1); // A4
        use(*o0); // A5
        if (!o0) return 0;
        goto L1;
      }
    }
    for (;;) { if (c(x)) {
      o1.reset();
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      if (o0) use(*o0); // A6
    } else break; }
    o0 = o1;
  }
  if (c(x)) {
    for (;;) { if (c(x)) {
      if (o1) use(*o1); // A7
      x = g(x);
      if (o0) use(*o0); // A8
    } else break; }
    L2:
    x = g(x);
    if (o0) use(*o0); // A9
    if (c(x)) goto L2;
  } else {
    ok1 = o1.has_value();
L3:
    switch (g(x)) {
      case 0: {
        x = g(x);
        if (ok0) use(*o0); // A10
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
        break;
      }
      case 1: {
        if (!o1) return 0;
        return 0;
      }
      default: {
        x = g(x);
        use(*o0); // A11
        goto L3;
      }
    }
    o1 = o0;
  }
  if (ok0) use(*o0); // A12
  if (ok1) use(*o1); // A13
  use(*o0); // A14
  return 0;
}
