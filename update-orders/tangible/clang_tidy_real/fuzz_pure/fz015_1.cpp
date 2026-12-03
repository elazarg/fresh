#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  do {
  do {
  x = g(x);
  use(*o0); // A1
  } while (c(x));
  } while (c(x));
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      if (!c(x)) {
        if (o0) use(*o0); // A5
        if (ok1) use(*o1); // A6
      } else {
        if (!o0) return 0;
        if (ok1) use(*o1); // A4
        x = g(x);
      }
      if (!o0) return 0;
      goto L1;
    }
    case 1: {
      ok0 = false;
      o0 = p;
      return 0;
    }
    case 0: {
      do {
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      o0.reset();
      o1 = 1;
      } while (c(x));
      L2:
      x = g(x);
      if (ok0) use(*o0); // A2
      use(*o1); // A3
      if (c(x)) goto L2;
      break;
    }
  }
  x = g(x);
  if (!o1) return 0;
  if (ok0) use(*o0); // A7
  if (ok1) use(*o1); // A8
  use(*o0); // A9
  return 0;
}
