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
  use(*o0); // A1
  if (c(x)) goto L2;
  for (;;) { if (c(x)) {
    x = g(x);
    if (o0) use(*o0); // A2
  } else break; }
  for (int i1 = 0; c(i1); ++i1) {
  o0.reset();
  if (o0) use(*o0); // A3
  }
  if (c(x)) goto L1;
  if (!o0) return 0;
  for (;;) { if (c(x)) {
    use(*o0); // A4
    ok0 = false;
  } else break; }
  if (c(x)) {
    do {
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
    } while (c(x));
  } else {
L3:
    switch (g(x)) {
      case 0: {
        o0 = p;
        o1 = p;
        break;
      }
      case 1: {
        o0 = p;
        if (!o1) return 0;
        o0 = o1;
        return 0;
      }
      default: {
        x = g(x);
        x = g(x);
        if (o0) use(*o0); // A5
        if (!o1) return 0;
        goto L3;
      }
    }
    for (;;) { if (c(x)) {
      if (ok1) use(*o1); // A6
      ok1 = o1.has_value();
    } else break; }
    ok1 = o1.has_value();
  }
  if (ok0) use(*o0); // A7
  if (ok1) use(*o1); // A8
  use(*o0); // A9
  return 0;
}
