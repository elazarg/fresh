#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (int i1 = 0; c(i1); ++i1) {
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      if (o1) use(*o1); // A3
      goto L1;
    }
    case 1: {
      o0 = 1;
      if (!o1) return 0;
      return 0;
    }
    case 0: {
      if (ok1) use(*o1); // A1
      if (o0) use(*o0); // A2
      ok0 = false;
      break;
    }
  }
  do {
  if (o0) use(*o0); // A4
  } while (c(x));
L2:
  switch (g(x)) {
    default: {
      x = g(x);
      use(*o0); // A6
      if (ok1) use(*o1); // A7
      goto L2;
    }
    case 1: {
      o0 = o1;
      x = g(x);
      o1 = 1;
      return 0;
    }
    case 0: {
      use(*o0); // A5
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
      o0 = p;
      break;
    }
  }
  }
  for (int i2 = 0; c(i2); ++i2) {
  L3:
  x = g(x);
  if (ok0) use(*o0); // A8
  if (c(x)) goto L3;
  }
  o1 = o0;
  if (ok0) use(*o0); // A9
  if (ok1) use(*o1); // A10
  use(*o0); // A11
  return 0;
}
