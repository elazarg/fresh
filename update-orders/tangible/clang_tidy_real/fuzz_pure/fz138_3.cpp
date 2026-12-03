#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
  use(*o0); // A1
L2:
  switch (g(x)) {
    case 0: {
      if (o1) use(*o1); // A2
      use(*o0); // A3
      if (ok1) use(*o1); // A4
      break;
    }
    case 1: {
      if (o0) use(*o0); // A5
      if (o0) use(*o0); // A6
      if (ok1) use(*o1); // A7
      return 0;
    }
    default: {
      x = g(x);
      x = g(x);
      goto L2;
    }
  }
  for (int i1 = 0; c(i1); ++i1) {
  if (o1) use(*o1); // A8
  if (o1) use(*o1); // A9
  }
  if (c(x)) goto L1;
  for (;;) { if (c(x)) {
    L3:
    x = g(x);
    if (!o1) return 0;
    if (o0) use(*o0); // A10
    if (c(x)) goto L3;
    use(*o0); // A11
  } else break; }
  x = g(x);
  ok0 = false;
  if (ok0) use(*o0); // A12
  if (ok1) use(*o1); // A13
  use(*o0); // A14
  return 0;
}
