#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (!c(x)) {
    L2:
    x = g(x);
    o0.reset();
    x = g(x);
    if (c(x)) goto L2;
  } else {
    o0.reset();
L1:
    switch (g(x)) {
      default: {
        x = g(x);
        if (!o1) return 0;
        if (ok1) use(*o1); // A3
        goto L1;
      }
      case 1: {
        use(*o0); // A2
        return 0;
      }
      case 0: {
        if (o1) use(*o1); // A1
        break;
      }
    }
  }
  if (ok0) use(*o0); // A4
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
