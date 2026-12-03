#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) {
    L1:
    x = g(x);
    if (ok0) use(*o0); // A1
    if (!o1) return 0;
    if (ok0) use(*o0); // A2
    if (c(x)) goto L1;
  } else {
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
    if (!o0) return 0;
  }
  x = g(x);
  L2:
  x = g(x);
  for (int i1 = 0; c(i1); ++i1) {
  if (!o0) return 0;
  if (!o1) return 0;
  }
  if (ok0) use(*o0); // A3
  if (c(x)) goto L2;
  for (;;) { if (c(x)) {
    if (ok0) use(*o0); // A4
L3:
    switch (g(x)) {
      case 0: {
        x = g(x);
        ok1 = false;
        break;
      }
      case 1: {
        if (ok1) use(*o1); // A5
        if (o1) use(*o1); // A6
        use(*o0); // A7
        return 0;
      }
      default: {
        x = g(x);
        if (o1) use(*o1); // A8
        goto L3;
      }
    }
    for (;;) { if (c(x)) {
      o0 = 1;
      ok1 = false;
      o1 = o0;
    } else break; }
  } else break; }
  if (ok0) use(*o0); // A9
  if (ok1) use(*o1); // A10
  use(*o0); // A11
  return 0;
}
