#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  for (;;) { if (c(x)) {
L1:
    switch (g(x)) {
      case 0: {
        o1 = p;
        use(*o1); // A1
        break;
      }
      case 1: {
        use(*o0); // A2
        if (o0) use(*o0); // A3
        o1 = p;
        return 0;
      }
      default: {
        x = g(x);
        if (ok0) use(*o0); // A4
        x = g(x);
        goto L1;
      }
    }
    if (c(x)) {
      ok1 = false;
      if (o0) use(*o0); // A5
      if (!o1) return 0;
    } else {
      if (o0) use(*o0); // A6
    }
  } else break; }
  if (ok0) use(*o0); // A7
  if (ok1) use(*o1); // A8
  use(*o0); // A9
  return 0;
}
