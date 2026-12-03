#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (;;) { if (c(x)) {
    for (int i1 = 0; c(i1); ++i1) {
    if (!o1) return 0;
    }
  } else break; }
L1:
  switch (g(x)) {
    case 0: {
      if (c(x)) {
        use(*o1); // A1
        o1.reset();
      } else {
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
        ok0 = false;
        if (c(x)) { o0 = p; ok0 = p.has_value(); }
      }
      do {
      o1 = 1;
      } while (c(x));
      if (!o0) return 0;
      break;
    }
    case 1: {
      o0 = o1;
      L2:
      x = g(x);
      if (ok0) use(*o0); // A2
      if (c(x)) goto L2;
      o1 = o0;
      return 0;
    }
    default: {
      x = g(x);
      if (!o0) return 0;
      for (;;) { if (c(x)) {
        if (o1) use(*o1); // A3
        x = g(x);
        if (o0) use(*o0); // A4
      } else break; }
      if (ok1) use(*o1); // A5
      goto L1;
    }
  }
  if (ok0) use(*o0); // A6
  if (ok1) use(*o1); // A7
  use(*o0); // A8
  return 0;
}
