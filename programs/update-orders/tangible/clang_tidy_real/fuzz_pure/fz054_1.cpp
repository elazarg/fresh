#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (!c(x)) {
    for (int i1 = 0; c(i1); ++i1) {
    x = g(x);
    }
  } else {
L1:
    switch (g(x)) {
      default: {
        x = g(x);
        x = g(x);
        goto L1;
      }
      case 1: {
        if (c(x)) { o0 = p; ok0 = p.has_value(); }
        ok1 = o1.has_value();
        return 0;
      }
      case 0: {
        if (c(x)) { o0 = p; ok0 = p.has_value(); }
        if (!o0) return 0;
        break;
      }
    }
    x = g(x);
  }
  if (!o0) return 0;
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  ok1 = o1.has_value();
  if (ok0) use(*o0); // A1
  if (ok1) use(*o1); // A2
  use(*o0); // A3
  return 0;
}
