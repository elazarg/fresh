#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  o1.reset();
  if (c(x)) { o0 = p; ok0 = p.has_value(); }
  for (int i1 = 0; c(i1); ++i1) {
L1:
  switch (g(x)) {
    case 0: {
      if (o0) use(*o0); // A1
      if (ok0) use(*o0); // A2
      break;
    }
    case 1: {
      ok0 = o0.has_value();
      o1 = p;
      o0 = o1;
      return 0;
    }
    default: {
      x = g(x);
      x = g(x);
      ok0 = false;
      o1 = 1;
      goto L1;
    }
  }
  do {
  if (ok0) use(*o0); // A3
  } while (c(x));
L2:
  switch (g(x)) {
    case 0: {
      o1 = p;
      ok1 = false;
      use(*o0); // A4
      break;
    }
    case 1: {
      o1 = p;
      return 0;
    }
    default: {
      x = g(x);
      o1 = o0;
      if (ok0) use(*o0); // A5
      o0 = p;
      goto L2;
    }
  }
  }
  if (c(x)) {
    o0.reset();
  } else {
    do {
    ok0 = false;
    ok0 = o0.has_value();
    if (o1) use(*o1); // A6
    } while (c(x));
    if (c(x)) {
      ok0 = false;
      ok0 = false;
      if (o0) use(*o0); // A7
    } else {
      if (ok1) use(*o1); // A8
      if (ok0) use(*o0); // A9
    }
    do {
    x = g(x);
    ok1 = o1.has_value();
    } while (c(x));
  }
  if (ok0) use(*o0); // A10
  if (ok1) use(*o1); // A11
  use(*o0); // A12
  return 0;
}
