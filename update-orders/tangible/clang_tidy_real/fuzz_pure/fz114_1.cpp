#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  ok0 = false;
  for (int i1 = 0; c(i1); ++i1) {
  do {
  o1 = p;
  } while (c(x));
  }
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      if (!c(x)) {
        if (ok0) use(*o0); // A2
        if (!o0) return 0;
      } else {
        x = g(x);
        if (!o0) return 0;
        if (!o0) return 0;
      }
L3:
      switch (g(x)) {
        default: {
          x = g(x);
          x = g(x);
          goto L3;
        }
        case 1: {
          if (o0) use(*o0); // A4
          if (ok1) use(*o1); // A5
          return 0;
        }
        case 0: {
          if (ok0) use(*o0); // A3
          x = g(x);
          x = g(x);
          break;
        }
      }
      goto L1;
    }
    case 1: {
      L2:
      x = g(x);
      if (!o0) return 0;
      if (!o0) return 0;
      if (ok0) use(*o0); // A1
      if (c(x)) goto L2;
      o0 = o1;
      return 0;
    }
    case 0: {
      x = g(x);
      ok0 = o0.has_value();
      if (!o0) return 0;
      break;
    }
  }
  ok0 = o0.has_value();
  if (ok0) use(*o0); // A6
  if (ok1) use(*o1); // A7
  use(*o0); // A8
  return 0;
}
