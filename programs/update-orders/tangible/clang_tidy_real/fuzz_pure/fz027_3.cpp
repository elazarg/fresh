#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) {
    for (int i1 = 0; c(i1); ++i1) {
    x = g(x);
    }
    o0 = 1;
    L1:
    x = g(x);
    if (ok0) use(*o0); // A1
    if (c(x)) goto L1;
  } else {
L2:
    switch (g(x)) {
      case 0: {
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
        o1.reset();
        o0 = 1;
        break;
      }
      case 1: {
        o1 = 1;
        if (!o1) return 0;
        return 0;
      }
      default: {
        x = g(x);
        x = g(x);
        if (o1) use(*o1); // A2
        goto L2;
      }
    }
    do {
    ok1 = false;
    o1 = 1;
    } while (c(x));
    o0.reset();
  }
  for (int i2 = 0; c(i2); ++i2) {
  o1.reset();
  for (;;) { if (c(x)) {
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
  } else break; }
  }
  if (c(x)) {
L3:
    switch (g(x)) {
      case 0: {
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
        if (!o1) return 0;
        break;
      }
      case 1: {
        o0 = 1;
        return 0;
      }
      default: {
        x = g(x);
        use(*o1); // A3
        goto L3;
      }
    }
  } else {
    ok1 = false;
    if (ok0) use(*o0); // A4
  }
  o0 = 1;
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
