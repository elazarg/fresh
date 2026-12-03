#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
  for (;;) { if (c(x)) {
    x = g(x);
  } else break; }
  if (c(x)) goto L1;
  for (int i1 = 0; c(i1); ++i1) {
L2:
  switch (g(x)) {
    case 0: {
      use(*o0); // A1
      ok0 = false;
      o1 = o0;
      break;
    }
    case 1: {
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      if (o0) use(*o0); // A2
      return 0;
    }
    default: {
      x = g(x);
      if (!o1) return 0;
      goto L2;
    }
  }
  for (int i2 = 0; c(i2); ++i2) {
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  }
  ok0 = o0.has_value();
  }
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
