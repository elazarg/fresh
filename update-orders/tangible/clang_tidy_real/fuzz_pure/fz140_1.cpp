#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  o1 = 1;
  if (!c(x)) {
L1:
    switch (g(x)) {
      default: {
        x = g(x);
        if (o0) use(*o0); // A2
        if (o0) use(*o0); // A3
        x = g(x);
        goto L1;
      }
      case 1: {
        ok0 = false;
        return 0;
      }
      case 0: {
        o0 = o1;
        o1.reset();
        break;
      }
    }
  } else {
    for (int i1 = 0; c(i1); ++i1) {
    o1 = 1;
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
    }
    if (ok1) use(*o1); // A1
  }
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
