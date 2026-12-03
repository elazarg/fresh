#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (;;) { if (c(x)) {
    for (int i1 = 0; c(i1); ++i1) {
    ok1 = o1.has_value();
    }
    L1:
    x = g(x);
    if (!o1) return 0;
    if (!o0) return 0;
    if (c(x)) goto L1;
    for (int i2 = 0; c(i2); ++i2) {
    use(*o1); // A1
    ok0 = false;
    use(*o1); // A2
    }
  } else break; }
  L2:
  x = g(x);
  L3:
  x = g(x);
  if (ok1) use(*o1); // A3
  if (c(x)) goto L3;
  use(*o0); // A4
  use(*o1); // A5
  if (c(x)) goto L2;
  for (;;) { if (c(x)) {
L4:
    switch (g(x)) {
      case 0: {
        if (!o1) return 0;
        o1 = o0;
        break;
      }
      case 1: {
        ok1 = false;
        if (ok0) use(*o0); // A6
        return 0;
      }
      default: {
        x = g(x);
        if (!o1) return 0;
        if (o0) use(*o0); // A7
        goto L4;
      }
    }
    use(*o1); // A8
    if (c(x)) {
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
    } else {
      o1 = o0;
    }
  } else break; }
  if (ok0) use(*o0); // A9
  if (ok1) use(*o1); // A10
  use(*o0); // A11
  return 0;
}
