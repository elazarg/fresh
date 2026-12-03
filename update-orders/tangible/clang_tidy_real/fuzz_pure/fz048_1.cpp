#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  o0 = p;
  if (!c(x)) {
    o0 = o1;
L1:
    switch (g(x)) {
      default: {
        x = g(x);
        use(*o0); // A2
        if (!o1) return 0;
        goto L1;
      }
      case 1: {
        x = g(x);
        return 0;
      }
      case 0: {
        if (!o0) return 0;
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
        use(*o0); // A1
        break;
      }
    }
  } else {
    ok1 = o1.has_value();
  }
  ok0 = o0.has_value();
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
