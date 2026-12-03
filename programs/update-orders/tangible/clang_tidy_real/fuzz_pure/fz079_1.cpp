#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (int i1 = 0; c(i1); ++i1) {
  if (!c(x)) {
    ok0 = false;
    if (!o1) return 0;
    ok1 = false;
  } else {
    if (ok0) use(*o0); // A1
  }
  if (ok0) use(*o0); // A2
  o0 = o1;
  }
  for (int i2 = 0; c(i2); ++i2) {
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      use(*o0); // A5
      goto L1;
    }
    case 1: {
      if (!o0) return 0;
      if (ok1) use(*o1); // A4
      o1 = o0;
      return 0;
    }
    case 0: {
      if (o1) use(*o1); // A3
      break;
    }
  }
  ok0 = false;
  for (int i3 = 0; c(i3); ++i3) {
  if (!o0) return 0;
  if (o0) use(*o0); // A6
  o1 = 1;
  }
  }
  if (ok0) use(*o0); // A7
  if (ok1) use(*o1); // A8
  use(*o0); // A9
  return 0;
}
