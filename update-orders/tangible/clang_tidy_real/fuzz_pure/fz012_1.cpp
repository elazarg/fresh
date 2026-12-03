#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  ok0 = false;
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      if (ok0) use(*o0); // A4
      goto L1;
    }
    case 1: {
L2:
      switch (g(x)) {
        default: {
          x = g(x);
          if (!o1) return 0;
          if (!o1) return 0;
          if (!o1) return 0;
          goto L2;
        }
        case 1: {
          o1 = p;
          return 0;
        }
        case 0: {
          use(*o0); // A1
          if (ok0) use(*o0); // A2
          o1 = o0;
          break;
        }
      }
      if (!c(x)) {
        ok1 = false;
        o1.reset();
      } else {
        o0.reset();
        if (o1) use(*o1); // A3
      }
      return 0;
    }
    case 0: {
      do {
      ok0 = o0.has_value();
      o0 = o1;
      x = g(x);
      } while (c(x));
      x = g(x);
      o1 = 1;
      break;
    }
  }
  for (int i1 = 0; c(i1); ++i1) {
  do {
  if (ok1) use(*o1); // A5
  } while (c(x));
  ok1 = o1.has_value();
  o1 = o0;
  }
  if (ok1) use(*o1); // A6
  if (ok0) use(*o0); // A7
  if (ok1) use(*o1); // A8
  use(*o0); // A9
  return 0;
}
