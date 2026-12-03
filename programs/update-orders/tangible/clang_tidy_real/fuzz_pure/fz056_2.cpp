#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  do {
L1:
  switch (g(x)) {
    case 0: {
      o1 = p;
      break;
    }
    case 1: {
      if (o1) use(*o1); // A1
      return 0;
    }
    default: {
      x = g(x);
      use(*o1); // A2
      x = g(x);
      goto L1;
    }
  }
  o1 = o0;
  o1.reset();
  } while (c(x));
  for (int i1 = 0; c(i1); ++i1) {
  use(*o1); // A3
  L2:
  x = g(x);
  if (ok0) use(*o0); // A4
  if (c(x)) goto L2;
  }
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
