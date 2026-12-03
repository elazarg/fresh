#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
L2:
  switch (g(x)) {
    default: {
      x = g(x);
      if (o1) use(*o1); // A4
      if (!o0) return 0;
      if (ok0) use(*o0); // A5
      goto L2;
    }
    case 1: {
      use(*o0); // A3
      return 0;
    }
    case 0: {
      if (o1) use(*o1); // A1
      x = g(x);
      if (ok1) use(*o1); // A2
      break;
    }
  }
  if (c(x)) goto L1;
  o0 = p;
  if (ok0) use(*o0); // A6
  if (ok1) use(*o1); // A7
  use(*o0); // A8
  return 0;
}
