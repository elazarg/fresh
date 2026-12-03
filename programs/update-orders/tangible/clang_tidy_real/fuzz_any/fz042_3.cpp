#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
  for (;;) { if (c(x)) {
    use(*o1); // A1
  } else break; }
  if (c(x)) goto L1;
  L2:
  x = g(x);
  use(*o1); // A2
  if (ok0) use(*o0); // A3
  if (c(x)) goto L2;
  if (c(x)) {
    o0.reset();
    if (ok0) use(*o0); // A4
  } else {
L3:
    switch (g(x)) {
      case 0: {
        x = g(x);
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
        break;
      }
      case 1: {
        x = g(x);
        use(*o0); // A5
        if (o1) use(*o1); // A6
        return 0;
      }
      default: {
        x = g(x);
        if (!o0) return 0;
        o0.reset();
        x = g(x);
        goto L3;
      }
    }
    L4:
    x = g(x);
    if (ok1) use(*o1); // A7
    o1 = 1;
    o0 = 1;
    if (c(x)) goto L4;
    L5:
    x = g(x);
    if (ok1) use(*o1); // A8
    if (c(x)) goto L5;
  }
  if (ok0) use(*o0); // A9
  if (ok1) use(*o1); // A10
  use(*o0); // A11
  return 0;
}
