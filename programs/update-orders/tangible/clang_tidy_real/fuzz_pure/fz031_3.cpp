#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  do {
  for (int i1 = 0; c(i1); ++i1) {
  o1 = 1;
  if (c(x)) { o0 = p; ok0 = p.has_value(); }
  o1.reset();
  }
  } while (c(x));
  if (c(x)) {
    L1:
    x = g(x);
    if (!o1) return 0;
    x = g(x);
    if (c(x)) goto L1;
  } else {
L2:
    switch (g(x)) {
      case 0: {
        x = g(x);
        o1 = o0;
        break;
      }
      case 1: {
        if (c(x)) { o0 = p; ok0 = p.has_value(); }
        if (!o1) return 0;
        return 0;
      }
      default: {
        x = g(x);
        x = g(x);
        use(*o1); // A1
        goto L2;
      }
    }
    x = g(x);
  }
  do {
  use(*o0); // A2
  for (;;) { if (c(x)) {
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
  } else break; }
  } while (c(x));
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
