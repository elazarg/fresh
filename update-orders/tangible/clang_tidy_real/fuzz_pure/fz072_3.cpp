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
      o1.reset();
      o1 = 1;
      break;
    }
    case 1: {
      if (ok1) use(*o1); // A1
      return 0;
    }
    default: {
      x = g(x);
      use(*o1); // A2
      goto L1;
    }
  }
  if (ok0) use(*o0); // A3
L2:
  switch (g(x)) {
    case 0: {
      o0 = o1;
      break;
    }
    case 1: {
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
      use(*o1); // A4
      return 0;
    }
    default: {
      x = g(x);
      if (ok0) use(*o0); // A5
      goto L2;
    }
  }
  } while (c(x));
  do {
L3:
  switch (g(x)) {
    case 0: {
      use(*o0); // A6
      break;
    }
    case 1: {
      if (ok0) use(*o0); // A7
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      return 0;
    }
    default: {
      x = g(x);
      x = g(x);
      if (!o1) return 0;
      goto L3;
    }
  }
  ok0 = false;
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  } while (c(x));
  o1 = p;
  for (;;) { if (c(x)) {
    o1 = o0;
  } else break; }
  if (ok0) use(*o0); // A8
  if (ok1) use(*o1); // A9
  use(*o0); // A10
  return 0;
}
