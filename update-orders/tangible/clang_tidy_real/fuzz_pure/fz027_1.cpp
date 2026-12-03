#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (!c(x)) {
L2:
    switch (g(x)) {
      default: {
        x = g(x);
        x = g(x);
        if (o1) use(*o1); // A2
        goto L2;
      }
      case 1: {
        o1 = 1;
        if (!o1) return 0;
        return 0;
      }
      case 0: {
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
        o1.reset();
        o0 = 1;
        break;
      }
    }
    do {
    ok1 = false;
    o1 = 1;
    } while (c(x));
    o0.reset();
  } else {
    for (int i1 = 0; c(i1); ++i1) {
    x = g(x);
    }
    o0 = 1;
    L1:
    x = g(x);
    if (ok0) use(*o0); // A1
    if (c(x)) goto L1;
  }
  for (int i2 = 0; c(i2); ++i2) {
  o1.reset();
  while (c(x)) {
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
  }
  }
  if (!c(x)) {
    ok1 = false;
    if (ok0) use(*o0); // A4
  } else {
L3:
    switch (g(x)) {
      default: {
        x = g(x);
        use(*o1); // A3
        goto L3;
      }
      case 1: {
        o0 = 1;
        return 0;
      }
      case 0: {
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
        if (!o1) return 0;
        break;
      }
    }
  }
  o0 = 1;
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
