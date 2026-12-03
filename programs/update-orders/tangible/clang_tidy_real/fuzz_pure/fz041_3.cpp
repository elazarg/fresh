#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (;;) { if (c(x)) {
    for (int i1 = 0; c(i1); ++i1) {
    use(*o0); // A1
    o0 = p;
    }
    ok1 = o1.has_value();
    for (;;) { if (c(x)) {
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
    } else break; }
  } else break; }
  do {
  L1:
  x = g(x);
  if (o1) use(*o1); // A2
  use(*o1); // A3
  if (c(x)) goto L1;
  if (c(x)) {
    o0 = 1;
    if (ok0) use(*o0); // A4
    o0.reset();
  } else {
    o1 = 1;
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
  }
  L2:
  x = g(x);
  if (o0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  if (c(x)) goto L2;
  } while (c(x));
  if (c(x)) {
    if (o0) use(*o0); // A7
    for (;;) { if (c(x)) {
      o1 = p;
      ok0 = false;
    } else break; }
  } else {
    do {
    if (o0) use(*o0); // A8
    x = g(x);
    } while (c(x));
  }
  if (ok0) use(*o0); // A9
  if (ok1) use(*o1); // A10
  use(*o0); // A11
  return 0;
}
