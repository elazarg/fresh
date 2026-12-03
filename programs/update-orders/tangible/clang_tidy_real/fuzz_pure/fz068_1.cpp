#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  x = g(x);
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      do {
      use(*o0); // A1
      } while (c(x));
      if (!c(x)) {
        use(*o0); // A4
        if (o1) use(*o1); // A5
      } else {
        use(*o0); // A2
        if (!o1) return 0;
        use(*o0); // A3
      }
      goto L1;
    }
    case 1: {
      ok0 = o0.has_value();
      return 0;
    }
    case 0: {
      o1.reset();
      break;
    }
  }
  if (!o0) return 0;
  ok0 = false;
  if (ok0) use(*o0); // A6
  if (ok1) use(*o1); // A7
  use(*o0); // A8
  return 0;
}
