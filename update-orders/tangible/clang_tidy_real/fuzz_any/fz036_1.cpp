#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (o0) use(*o0); // A1
  do {
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      o1 = 1;
      goto L1;
    }
    case 1: {
      o0 = p;
      return 0;
    }
    case 0: {
      o0 = o1;
      if (ok0) use(*o0); // A2
      break;
    }
  }
  } while (c(x));
  L2:
  x = g(x);
L3:
  switch (g(x)) {
    default: {
      x = g(x);
      ok0 = false;
      goto L3;
    }
    case 1: {
      o1 = o0;
      if (o1) use(*o1); // A3
      return 0;
    }
    case 0: {
      ok0 = false;
      o1.reset();
      break;
    }
  }
  o0 = o1;
  if (!c(x)) {
    o1 = p;
    ok1 = o1.has_value();
    o0 = p;
  } else {
    if (o1) use(*o1); // A4
  }
  if (c(x)) goto L2;
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
