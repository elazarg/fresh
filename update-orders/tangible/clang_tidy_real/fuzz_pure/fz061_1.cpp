#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  do {
  use(*o1); // A1
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      if (o0) use(*o0); // A2
      if (o0) use(*o0); // A3
      goto L1;
    }
    case 1: {
      o1 = p;
      o1 = p;
      return 0;
    }
    case 0: {
      x = g(x);
      o1 = o0;
      break;
    }
  }
  } while (c(x));
  o1 = 1;
  if (o0) use(*o0); // A4
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
