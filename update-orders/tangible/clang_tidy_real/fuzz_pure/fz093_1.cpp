#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  use(*o1); // A1
  L1:
  x = g(x);
L2:
  switch (g(x)) {
    default: {
      x = g(x);
      if (!o0) return 0;
      x = g(x);
      goto L2;
    }
    case 1: {
      if (ok1) use(*o1); // A3
      return 0;
    }
    case 0: {
      use(*o0); // A2
      break;
    }
  }
  use(*o1); // A4
  do {
  use(*o0); // A5
  } while (c(x));
  if (c(x)) goto L1;
  o1 = 1;
  if (ok0) use(*o0); // A6
  if (ok1) use(*o1); // A7
  use(*o0); // A8
  return 0;
}
