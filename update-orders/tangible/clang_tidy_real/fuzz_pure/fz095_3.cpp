#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) {
L1:
    switch (g(x)) {
      case 0: {
        o1 = 1;
        if (o0) use(*o0); // A1
        break;
      }
      case 1: {
        o1 = 1;
        return 0;
      }
      default: {
        x = g(x);
        if (ok1) use(*o1); // A2
        goto L1;
      }
    }
    for (;;) { if (c(x)) {
      if (!o1) return 0;
    } else break; }
  } else {
    if (c(x)) {
      ok1 = false;
      use(*o1); // A3
    } else {
      ok0 = false;
    }
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
  }
  do {
  o1.reset();
  o1.reset();
  use(*o1); // A4
  } while (c(x));
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
