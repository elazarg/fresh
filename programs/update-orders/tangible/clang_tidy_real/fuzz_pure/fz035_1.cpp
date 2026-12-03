#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  if (!c(x)) {
    L2:
    x = g(x);
    if (!o1) return 0;
    if (o1) use(*o1); // A2
    if (!o0) return 0;
    if (c(x)) goto L2;
  } else {
    do {
    o0 = 1;
    ok1 = false;
    } while (c(x));
    L1:
    x = g(x);
    use(*o1); // A1
    if (c(x)) goto L1;
  }
  if (!c(x)) {
    o1 = 1;
    while (c(x)) {
      if (ok0) use(*o0); // A4
      if (o0) use(*o0); // A5
    }
  } else {
    if (o1) use(*o1); // A3
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
    while (c(x)) {
      o0.reset();
    }
  }
  if (!c(x)) {
    for (int i1 = 0; c(i1); ++i1) {
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
    if (!o0) return 0;
    }
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
  } else {
    while (c(x)) {
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
    }
L3:
    switch (g(x)) {
      default: {
        x = g(x);
        if (!o0) return 0;
        if (!o0) return 0;
        x = g(x);
        goto L3;
      }
      case 1: {
        o0.reset();
        ok1 = o1.has_value();
        if (ok1) use(*o1); // A8
        return 0;
      }
      case 0: {
        ok0 = o0.has_value();
        if (o0) use(*o0); // A6
        if (o1) use(*o1); // A7
        break;
      }
    }
    o0 = 1;
  }
  if (ok0) use(*o0); // A9
  if (ok1) use(*o1); // A10
  use(*o0); // A11
  return 0;
}
