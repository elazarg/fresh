#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (ok1) use(*o1); // A1
L1:
  switch (g(x)) {
    case 0: {
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
      if (c(x)) {
        x = g(x);
      } else {
        o0.reset();
        ok0 = o0.has_value();
        o0 = 1;
      }
      if (c(x)) {
        o1 = 1;
      } else {
        if (c(x)) { o1 = p; ok1 = p.has_value(); }
        if (!o1) return 0;
      }
      break;
    }
    case 1: {
      if (c(x)) {
        o1 = p;
      } else {
        if (ok0) use(*o0); // A2
        ok1 = false;
        o0 = p;
      }
      return 0;
    }
    default: {
      x = g(x);
      o1 = p;
      o0.reset();
      goto L1;
    }
  }
  if (c(x)) {
    for (;;) { if (c(x)) {
      o0 = 1;
      if (ok1) use(*o1); // A3
      use(*o0); // A4
    } else break; }
    x = g(x);
  } else {
    for (;;) { if (c(x)) {
      use(*o0); // A5
    } else break; }
  }
  if (ok0) use(*o0); // A6
  if (ok1) use(*o1); // A7
  use(*o0); // A8
  return 0;
}
