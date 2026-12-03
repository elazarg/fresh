#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  do {
  if (c(x)) {
    x = g(x);
    ok1 = false;
  } else {
    x = g(x);
    ok0 = false;
  }
  if (c(x)) {
    o0 = 1;
    o1 = p;
    if (o1) use(*o1); // A1
  } else {
    if (!o1) return 0;
    if (o0) use(*o0); // A2
  }
  } while (c(x));
  for (;;) { if (c(x)) {
    if (ok0) use(*o0); // A3
L1:
    switch (g(x)) {
      case 0: {
        ok1 = o1.has_value();
        if (o1) use(*o1); // A4
        ok0 = o0.has_value();
        break;
      }
      case 1: {
        o0 = 1;
        return 0;
      }
      default: {
        x = g(x);
        if (!o1) return 0;
        x = g(x);
        goto L1;
      }
    }
  } else break; }
  if (ok1) use(*o1); // A5
  if (ok0) use(*o0); // A6
  if (ok1) use(*o1); // A7
  use(*o0); // A8
  return 0;
}
