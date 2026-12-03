#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  x = g(x);
  for (int i1 = 0; c(i1); ++i1) {
  ok0 = o0.has_value();
  }
  if (c(x)) {
    for (;;) { if (c(x)) {
      o0 = 1;
    } else break; }
    L1:
    x = g(x);
    if (!o0) return 0;
    if (c(x)) goto L1;
    if (!o1) return 0;
  } else {
L2:
    switch (g(x)) {
      case 0: {
        o0 = o1;
        x = g(x);
        o1 = o0;
        break;
      }
      case 1: {
        ok1 = o1.has_value();
        o0 = o1;
        x = g(x);
        return 0;
      }
      default: {
        x = g(x);
        x = g(x);
        goto L2;
      }
    }
    for (int i2 = 0; c(i2); ++i2) {
    use(*o1); // A1
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
    if (ok1) use(*o1); // A2
    }
  }
  ok0 = false;
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
