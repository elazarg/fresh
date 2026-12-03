#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
  if (!o0) return 0;
L2:
  switch (g(x)) {
    case 0: {
      use(*o0); // A1
      if (o0) use(*o0); // A2
      use(*o1); // A3
      break;
    }
    case 1: {
      if (o0) use(*o0); // A4
      if (o1) use(*o1); // A5
      if (ok0) use(*o0); // A6
      return 0;
    }
    default: {
      x = g(x);
      if (!o0) return 0;
      x = g(x);
      if (o0) use(*o0); // A7
      goto L2;
    }
  }
  for (;;) { if (c(x)) {
    if (o0) use(*o0); // A8
  } else break; }
  if (c(x)) goto L1;
  ok1 = o1.has_value();
  if (ok0) use(*o0); // A9
  if (ok1) use(*o1); // A10
  use(*o0); // A11
  return 0;
}
