#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (int i1 = 0; c(i1); ++i1) {
  x = g(x);
  do {
  ok0 = false;
  } while (c(x));
  }
  use(*o1); // A1
  for (;;) { if (c(x)) {
    ok0 = o0.has_value();
    o0 = 1;
  } else break; }
  for (int i2 = 0; c(i2); ++i2) {
L1:
  switch (g(x)) {
    case 0: {
      o0 = p;
      o1 = o0;
      o0.reset();
      break;
    }
    case 1: {
      if (!o0) return 0;
      o0 = 1;
      return 0;
    }
    default: {
      x = g(x);
      use(*o1); // A2
      goto L1;
    }
  }
  use(*o1); // A3
  }
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
