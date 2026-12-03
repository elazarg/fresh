#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
  L2:
  x = g(x);
  o1 = p;
  o1 = p;
  o0.reset();
  if (c(x)) goto L2;
  if (c(x)) goto L1;
  if (c(x)) {
L3:
    switch (g(x)) {
      case 0: {
        o1 = 1;
        break;
      }
      case 1: {
        if (o1) use(*o1); // A1
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
        o1.reset();
        return 0;
      }
      default: {
        x = g(x);
        if (o0) use(*o0); // A2
        goto L3;
      }
    }
  } else {
    for (;;) { if (c(x)) {
      x = g(x);
      use(*o1); // A3
      if (o1) use(*o1); // A4
    } else break; }
    for (;;) { if (c(x)) {
      x = g(x);
      if (ok0) use(*o0); // A5
    } else break; }
  }
  use(*o1); // A6
  do {
  if (o1) use(*o1); // A7
  for (int i1 = 0; c(i1); ++i1) {
  o0 = 1;
  }
  } while (c(x));
  if (ok0) use(*o0); // A8
  if (ok1) use(*o1); // A9
  use(*o0); // A10
  return 0;
}
