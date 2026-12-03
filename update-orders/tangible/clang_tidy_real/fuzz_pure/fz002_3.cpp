#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (;;) { if (c(x)) {
    use(*o0); // A1
    L1:
    x = g(x);
    x = g(x);
    if (o1) use(*o1); // A2
    if (c(x)) goto L1;
  } else break; }
  if (c(x)) {
L2:
    switch (g(x)) {
      case 0: {
        if (ok0) use(*o0); // A3
        o1 = 1;
        ok0 = false;
        break;
      }
      case 1: {
        if (c(x)) { o0 = p; ok0 = p.has_value(); }
        return 0;
      }
      default: {
        x = g(x);
        use(*o0); // A4
        x = g(x);
        if (ok0) use(*o0); // A5
        goto L2;
      }
    }
    if (!o1) return 0;
  } else {
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
    for (int i1 = 0; c(i1); ++i1) {
    o0 = o1;
    if (ok0) use(*o0); // A6
    }
  }
  if (ok0) use(*o0); // A7
  if (ok1) use(*o1); // A8
  use(*o0); // A9
  return 0;
}
