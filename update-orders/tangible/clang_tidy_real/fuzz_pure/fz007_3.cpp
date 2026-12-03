#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  o1 = 1;
  if (c(x)) {
    ok1 = o1.has_value();
    L1:
    x = g(x);
    if (!o1) return 0;
    if (o0) use(*o0); // A1
    if (c(x)) goto L1;
  } else {
    ok1 = o1.has_value();
    for (;;) { if (c(x)) {
      if (!o1) return 0;
      o1 = 1;
    } else break; }
    L2:
    x = g(x);
    if (ok1) use(*o1); // A2
    x = g(x);
    if (c(x)) goto L2;
  }
  if (c(x)) {
L3:
    switch (g(x)) {
      case 0: {
        o0 = 1;
        break;
      }
      case 1: {
        use(*o0); // A3
        o1.reset();
        return 0;
      }
      default: {
        x = g(x);
        x = g(x);
        if (o0) use(*o0); // A4
        goto L3;
      }
    }
    o1.reset();
    if (c(x)) {
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
      if (!o1) return 0;
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
    } else {
      o1 = p;
      x = g(x);
      x = g(x);
    }
  } else {
    do {
    ok1 = o1.has_value();
    x = g(x);
    } while (c(x));
    do {
    o0 = 1;
    ok0 = o0.has_value();
    if (o0) use(*o0); // A5
    } while (c(x));
    L4:
    x = g(x);
    if (o0) use(*o0); // A6
    if (ok1) use(*o1); // A7
    if (c(x)) goto L4;
  }
  if (ok0) use(*o0); // A8
  if (ok1) use(*o1); // A9
  use(*o0); // A10
  return 0;
}
