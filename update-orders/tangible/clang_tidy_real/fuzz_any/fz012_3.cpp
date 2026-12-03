#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
L2:
  switch (g(x)) {
    case 0: {
      ok0 = false;
      if (ok1) use(*o1); // A1
      ok1 = o1.has_value();
      break;
    }
    case 1: {
      o0.reset();
      return 0;
    }
    default: {
      x = g(x);
      o1 = 1;
      if (!o1) return 0;
      goto L2;
    }
  }
  if (c(x)) { o0 = p; ok0 = p.has_value(); }
  if (c(x)) goto L1;
  for (;;) { if (c(x)) {
    do {
    o0 = 1;
    o1.reset();
    } while (c(x));
    if (!o0) return 0;
  } else break; }
  if (ok0) use(*o0); // A2
  if (ok1) use(*o1); // A3
  use(*o0); // A4
  return 0;
}
