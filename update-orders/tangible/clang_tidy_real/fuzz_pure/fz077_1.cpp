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
        if (ok0) use(*o0); // A6
        goto L2;
      }
      case 1: {
        if (ok1) use(*o1); // A4
        use(*o1); // A5
        return 0;
      }
      case 0: {
        if (o0) use(*o0); // A3
        ok0 = false;
        break;
      }
    }
    if (!o1) return 0;
  } else {
L1:
    switch (g(x)) {
      default: {
        x = g(x);
        x = g(x);
        if (o0) use(*o0); // A2
        if (!o0) return 0;
        goto L1;
      }
      case 1: {
        if (c(x)) { o0 = p; ok0 = p.has_value(); }
        o0 = o1;
        return 0;
      }
      case 0: {
        ok1 = o1.has_value();
        if (ok1) use(*o1); // A1
        o1 = 1;
        break;
      }
    }
  }
  o1 = o0;
  if (!o0) return 0;
  if (ok0) use(*o0); // A7
  if (ok1) use(*o1); // A8
  use(*o0); // A9
  return 0;
}
