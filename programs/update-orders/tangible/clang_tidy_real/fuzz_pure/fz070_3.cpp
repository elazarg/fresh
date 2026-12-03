#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (;;) { if (c(x)) {
    if (ok0) use(*o0); // A1
    if (o1) use(*o1); // A2
    L1:
    x = g(x);
    if (ok0) use(*o0); // A3
    if (o1) use(*o1); // A4
    if (c(x)) goto L1;
  } else break; }
  do {
  do {
  o0 = p;
  o1 = o0;
  if (ok1) use(*o1); // A5
  } while (c(x));
  if (!o1) return 0;
  if (o0) use(*o0); // A6
  } while (c(x));
  use(*o0); // A7
  if (c(x)) {
    ok1 = false;
    L2:
    x = g(x);
    if (o0) use(*o0); // A8
    if (c(x)) goto L2;
  } else {
    ok1 = false;
L3:
    switch (g(x)) {
      case 0: {
        o0 = 1;
        x = g(x);
        break;
      }
      case 1: {
        x = g(x);
        return 0;
      }
      default: {
        x = g(x);
        if (ok1) use(*o1); // A9
        goto L3;
      }
    }
L4:
    switch (g(x)) {
      case 0: {
        if (ok1) use(*o1); // A10
        ok1 = false;
        break;
      }
      case 1: {
        if (o1) use(*o1); // A11
        return 0;
      }
      default: {
        x = g(x);
        use(*o1); // A12
        if (o1) use(*o1); // A13
        goto L4;
      }
    }
  }
  if (ok0) use(*o0); // A14
  if (ok1) use(*o1); // A15
  use(*o0); // A16
  return 0;
}
