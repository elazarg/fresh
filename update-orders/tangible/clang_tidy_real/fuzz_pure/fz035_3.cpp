#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  if (c(x)) {
    do {
    o0 = 1;
    ok1 = false;
    } while (c(x));
    L1:
    x = g(x);
    use(*o1); // A1
    if (c(x)) goto L1;
  } else {
    L2:
    x = g(x);
    if (!o1) return 0;
    if (o1) use(*o1); // A2
    if (!o0) return 0;
    if (c(x)) goto L2;
  }
  if (c(x)) {
    if (o1) use(*o1); // A3
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
    for (;;) { if (c(x)) {
      o0.reset();
    } else break; }
  } else {
    o1 = 1;
    for (;;) { if (c(x)) {
      if (ok0) use(*o0); // A4
      if (o0) use(*o0); // A5
    } else break; }
  }
  if (c(x)) {
    for (;;) { if (c(x)) {
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
    } else break; }
L3:
    switch (g(x)) {
      case 0: {
        ok0 = o0.has_value();
        if (o0) use(*o0); // A6
        if (o1) use(*o1); // A7
        break;
      }
      case 1: {
        o0.reset();
        ok1 = o1.has_value();
        if (ok1) use(*o1); // A8
        return 0;
      }
      default: {
        x = g(x);
        if (!o0) return 0;
        if (!o0) return 0;
        x = g(x);
        goto L3;
      }
    }
    o0 = 1;
  } else {
    for (int i1 = 0; c(i1); ++i1) {
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
    if (!o0) return 0;
    }
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
  }
  if (ok0) use(*o0); // A9
  if (ok1) use(*o1); // A10
  use(*o0); // A11
  return 0;
}
