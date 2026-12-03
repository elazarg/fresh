#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) { o0 = p; ok0 = p.has_value(); }
  if (ok1) use(*o1); // A1
  if (!o1) return 0;
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      for (int i1 = 0; c(i1); ++i1) {
      o1.reset();
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
      }
      goto L1;
    }
    case 1: {
      if (o1) use(*o1); // A2
      do {
      use(*o0); // A3
      if (!o0) return 0;
      o0 = o1;
      } while (c(x));
      L2:
      x = g(x);
      o0 = p;
      if (c(x)) goto L2;
      return 0;
    }
    case 0: {
      o1 = o0;
      break;
    }
  }
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
