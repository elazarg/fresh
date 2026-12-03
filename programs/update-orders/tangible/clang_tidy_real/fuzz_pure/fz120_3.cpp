#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
L1:
  switch (g(x)) {
    case 0: {
      if (o0) use(*o0); // A1
      break;
    }
    case 1: {
      if (c(x)) {
        if (o0) use(*o0); // A2
        if (!o0) return 0;
      } else {
        if (!o1) return 0;
        if (o1) use(*o1); // A3
        o1 = 1;
      }
      L2:
      x = g(x);
      if (ok1) use(*o1); // A4
      if (c(x)) goto L2;
      for (;;) { if (c(x)) {
        o1 = p;
        if (!o1) return 0;
      } else break; }
      return 0;
    }
    default: {
      x = g(x);
      L3:
      x = g(x);
      use(*o0); // A5
      if (c(x)) goto L3;
      if (o0) use(*o0); // A6
      goto L1;
    }
  }
  for (;;) { if (c(x)) {
    for (int i1 = 0; c(i1); ++i1) {
    if (ok1) use(*o1); // A7
    if (!o0) return 0;
    }
  } else break; }
  o1 = p;
  if (ok0) use(*o0); // A8
  if (ok1) use(*o1); // A9
  use(*o0); // A10
  return 0;
}
