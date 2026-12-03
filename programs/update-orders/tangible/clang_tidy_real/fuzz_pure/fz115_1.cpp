#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (!c(x)) {
    L1:
    x = g(x);
    if (!o1) return 0;
    if (!o1) return 0;
    if (o0) use(*o0); // A2
    if (c(x)) goto L1;
    do {
    ok1 = o1.has_value();
    o1.reset();
    ok0 = false;
    } while (c(x));
    L2:
    x = g(x);
    if (ok1) use(*o1); // A3
    if (c(x)) goto L2;
  } else {
    use(*o0); // A1
    o1.reset();
  }
  if (o1) use(*o1); // A4
  do {
  for (int i1 = 0; c(i1); ++i1) {
  if (ok0) use(*o0); // A5
  }
  for (int i2 = 0; c(i2); ++i2) {
  if (ok0) use(*o0); // A6
  x = g(x);
  }
  for (int i3 = 0; c(i3); ++i3) {
  o1 = p;
  ok1 = false;
  if (ok0) use(*o0); // A7
  }
  } while (c(x));
  if (ok0) use(*o0); // A8
  if (ok1) use(*o1); // A9
  use(*o0); // A10
  return 0;
}
