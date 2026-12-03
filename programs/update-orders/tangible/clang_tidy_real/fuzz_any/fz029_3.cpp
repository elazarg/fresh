#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  do {
L1:
  switch (g(x)) {
    case 0: {
      ok1 = o1.has_value();
      o0 = 1;
      break;
    }
    case 1: {
      if (o0) use(*o0); // A1
      o0 = 1;
      ok1 = o1.has_value();
      return 0;
    }
    default: {
      x = g(x);
      ok0 = false;
      if (!o0) return 0;
      o0 = p;
      goto L1;
    }
  }
  use(*o0); // A2
  use(*o0); // A3
  } while (c(x));
  x = g(x);
  if (c(x)) {
    if (c(x)) {
      o0 = p;
    } else {
      o0 = 1;
      o0.reset();
      o1.reset();
    }
    if (c(x)) {
      x = g(x);
      use(*o1); // A4
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
    } else {
      x = g(x);
    }
    L2:
    x = g(x);
    ok1 = o1.has_value();
    if (c(x)) goto L2;
  } else {
    o0 = p;
  }
  for (;;) { if (c(x)) {
L3:
    switch (g(x)) {
      case 0: {
        if (ok0) use(*o0); // A5
        ok1 = false;
        break;
      }
      case 1: {
        if (o1) use(*o1); // A6
        return 0;
      }
      default: {
        x = g(x);
        use(*o1); // A7
        goto L3;
      }
    }
    o0.reset();
  } else break; }
  if (ok0) use(*o0); // A8
  if (ok1) use(*o1); // A9
  use(*o0); // A10
  return 0;
}
