#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (;;) { if (c(x)) {
    if (c(x)) {
      if (!o0) return 0;
      ok1 = o1.has_value();
    } else {
      if (!o0) return 0;
    }
L1:
    switch (g(x)) {
      case 0: {
        o0 = p;
        break;
      }
      case 1: {
        if (o1) use(*o1); // A1
        use(*o0); // A2
        return 0;
      }
      default: {
        x = g(x);
        x = g(x);
        if (!o1) return 0;
        goto L1;
      }
    }
  } else break; }
  o1 = o0;
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
