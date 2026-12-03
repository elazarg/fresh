#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (int i1 = 0; c(i1); ++i1) {
  if (c(x)) { o0 = p; ok0 = p.has_value(); }
  }
  for (int i2 = 0; c(i2); ++i2) {
  ok0 = o0.has_value();
  if (o1) use(*o1); // A1
  }
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      if (!c(x)) {
        o0.reset();
        o1 = 1;
        if (o1) use(*o1); // A8
      } else {
        if (!o1) return 0;
      }
      do {
      if (o0) use(*o0); // A9
      } while (c(x));
      while (c(x)) {
        o1 = o0;
        ok0 = o0.has_value();
      }
      goto L1;
    }
    case 1: {
      if (!o0) return 0;
      return 0;
    }
    case 0: {
      for (int i3 = 0; c(i3); ++i3) {
      ok1 = o1.has_value();
      if (o1) use(*o1); // A2
      }
      use(*o0); // A3
L2:
      switch (g(x)) {
        default: {
          x = g(x);
          if (o1) use(*o1); // A7
          if (c(x)) { o1 = p; ok1 = p.has_value(); }
          goto L2;
        }
        case 1: {
          if (o0) use(*o0); // A4
          if (ok0) use(*o0); // A5
          if (ok0) use(*o0); // A6
          return 0;
        }
        case 0: {
          o0 = 1;
          break;
        }
      }
      break;
    }
  }
  do {
  while (c(x)) {
    if (!o1) return 0;
    if (o0) use(*o0); // A10
    o0 = p;
  }
  } while (c(x));
  if (ok0) use(*o0); // A11
  if (ok1) use(*o1); // A12
  use(*o0); // A13
  return 0;
}
