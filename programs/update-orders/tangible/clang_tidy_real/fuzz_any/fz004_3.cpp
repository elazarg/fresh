#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  x = g(x);
  o0 = p;
  for (;;) { if (c(x)) {
    ok0 = o0.has_value();
L1:
    switch (g(x)) {
      case 0: {
        use(*o1); // A1
        break;
      }
      case 1: {
        o0 = p;
        use(*o0); // A2
        x = g(x);
        return 0;
      }
      default: {
        x = g(x);
        ok0 = o0.has_value();
        if (o1) use(*o1); // A3
        o0 = p;
        goto L1;
      }
    }
    if (!o1) return 0;
  } else break; }
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
