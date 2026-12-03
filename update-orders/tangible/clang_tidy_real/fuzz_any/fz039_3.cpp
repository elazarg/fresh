#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) { o0 = p; ok0 = p.has_value(); }
  for (int i1 = 0; c(i1); ++i1) {
L1:
  switch (g(x)) {
    case 0: {
      if (ok0) use(*o0); // A1
      break;
    }
    case 1: {
      o0 = 1;
      return 0;
    }
    default: {
      x = g(x);
      use(*o1); // A2
      o0 = 1;
      o1.reset();
      goto L1;
    }
  }
L2:
  switch (g(x)) {
    case 0: {
      o1 = o0;
      break;
    }
    case 1: {
      x = g(x);
      return 0;
    }
    default: {
      x = g(x);
      if (ok1) use(*o1); // A3
      goto L2;
    }
  }
  if (c(x)) { o0 = p; ok0 = p.has_value(); }
  }
  for (int i2 = 0; c(i2); ++i2) {
  do {
  x = g(x);
  } while (c(x));
  if (!o1) return 0;
  }
  o0.reset();
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
