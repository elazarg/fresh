#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
L1:
  switch (g(x)) {
    case 0: {
      L2:
      x = g(x);
      x = g(x);
      if (c(x)) goto L2;
      for (int i1 = 0; c(i1); ++i1) {
      if (o0) use(*o0); // A1
      ok1 = false;
      }
      o1.reset();
      break;
    }
    case 1: {
      if (ok1) use(*o1); // A2
      for (;;) { if (c(x)) {
        if (!o0) return 0;
      } else break; }
      x = g(x);
      return 0;
    }
    default: {
      x = g(x);
      x = g(x);
      goto L1;
    }
  }
  for (int i2 = 0; c(i2); ++i2) {
L3:
  switch (g(x)) {
    case 0: {
      if (!o0) return 0;
      break;
    }
    case 1: {
      if (o1) use(*o1); // A3
      x = g(x);
      return 0;
    }
    default: {
      x = g(x);
      o0 = p;
      goto L3;
    }
  }
  }
  ok1 = o1.has_value();
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
