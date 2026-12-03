#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (;;) { if (c(x)) {
    if (c(x)) {
      ok0 = o0.has_value();
    } else {
      o1 = p;
      o0 = 1;
    }
  } else break; }
  o1.reset();
L1:
  switch (g(x)) {
    case 0: {
      do {
      o1 = 1;
      if (o1) use(*o1); // A1
      use(*o1); // A2
      } while (c(x));
      break;
    }
    case 1: {
      ok1 = o1.has_value();
      return 0;
    }
    default: {
      x = g(x);
      L2:
      x = g(x);
      use(*o1); // A3
      if (o0) use(*o0); // A4
      if (o1) use(*o1); // A5
      if (c(x)) goto L2;
      if (c(x)) {
        use(*o0); // A6
      } else {
        if (o1) use(*o1); // A7
        if (!o0) return 0;
      }
      goto L1;
    }
  }
  if (ok0) use(*o0); // A8
  if (ok1) use(*o1); // A9
  use(*o0); // A10
  return 0;
}
