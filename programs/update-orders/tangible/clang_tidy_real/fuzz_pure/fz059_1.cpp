#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  o0.reset();
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      for (int i1 = 0; c(i1); ++i1) {
      if (o0) use(*o0); // A1
      x = g(x);
      if (o0) use(*o0); // A2
      }
      goto L1;
    }
    case 1: {
      ok1 = o1.has_value();
      return 0;
    }
    case 0: {
      o0 = 1;
      ok1 = false;
      break;
    }
  }
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
