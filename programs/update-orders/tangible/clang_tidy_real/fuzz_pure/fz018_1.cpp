#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (int i1 = 0; c(i1); ++i1) {
  if (o1) use(*o1); // A1
  L1:
  x = g(x);
  if (o1) use(*o1); // A2
  if (c(x)) goto L1;
  if (!c(x)) {
    if (o0) use(*o0); // A3
  } else {
    o1 = p;
    x = g(x);
  }
  }
  for (int i2 = 0; c(i2); ++i2) {
  if (!c(x)) {
    o0 = p;
    use(*o1); // A5
  } else {
    if (o1) use(*o1); // A4
    ok1 = o1.has_value();
    o0.reset();
  }
  if (!c(x)) {
    o1 = o0;
    use(*o0); // A7
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
  } else {
    use(*o0); // A6
  }
  do {
  o0 = p;
  } while (c(x));
  }
  ok1 = o1.has_value();
  if (!c(x)) {
    if (!c(x)) {
      o0.reset();
      if (ok1) use(*o1); // A8
    } else {
      o0 = p;
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
    }
  } else {
    do {
    o0.reset();
    } while (c(x));
    ok0 = o0.has_value();
  }
  if (ok0) use(*o0); // A9
  if (ok1) use(*o1); // A10
  use(*o0); // A11
  return 0;
}
