#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  ok1 = false;
  use(*o1); // A1
L1:
  switch (g(x)) {
    default: {
      x = g(x);
      do {
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      o0 = 1;
      } while (c(x));
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      if (!o1) return 0;
      goto L1;
    }
    case 1: {
      for (int i1 = 0; c(i1); ++i1) {
      o1.reset();
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      ok0 = o0.has_value();
      }
      return 0;
    }
    case 0: {
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      if (!o0) return 0;
      break;
    }
  }
  if (ok0) use(*o0); // A2
  if (ok1) use(*o1); // A3
  use(*o0); // A4
  return 0;
}
