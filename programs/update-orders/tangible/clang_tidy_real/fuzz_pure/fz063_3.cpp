#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (;;) { if (c(x)) {
    L1:
    x = g(x);
    if (o1) use(*o1); // A1
    if (!o0) return 0;
    if (c(x)) goto L1;
    L2:
    x = g(x);
    if (ok0) use(*o0); // A2
    if (c(x)) goto L2;
    o1 = o0;
  } else break; }
  o1.reset();
  L3:
  x = g(x);
  do {
  if (o0) use(*o0); // A3
  if (ok0) use(*o0); // A4
  } while (c(x));
L4:
  switch (g(x)) {
    case 0: {
      x = g(x);
      break;
    }
    case 1: {
      if (o1) use(*o1); // A5
      if (!o1) return 0;
      if (ok1) use(*o1); // A6
      return 0;
    }
    default: {
      x = g(x);
      if (ok0) use(*o0); // A7
      goto L4;
    }
  }
  if (c(x)) goto L3;
  for (;;) { if (c(x)) {
    if (!o1) return 0;
  } else break; }
  if (ok0) use(*o0); // A8
  if (ok1) use(*o1); // A9
  use(*o0); // A10
  return 0;
}
