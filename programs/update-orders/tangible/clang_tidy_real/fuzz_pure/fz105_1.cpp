#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      if (ok1) use(*o1); // A1
      goto L1;
    }
    case 1: {
      o0.reset();
      return 0;
    }
    case 0: {
      o1 = 1;
      break;
    }
  }
  ok0 = o0.has_value();
  if (ok0) use(*o0); // A2
  if (ok1) use(*o1); // A3
  use(*o0); // A4
  return 0;
}
