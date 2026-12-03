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
  x = g(x);
  ok1 = o1.has_value();
  if (!o1) return 0;
  use(*o1); // A1
  if (c(x)) goto L2;
  if (ok1) use(*o1); // A2
  if (c(x)) goto L1;
  if (!c(x)) {
    if (!o1) return 0;
    for (int i2 = 0; c(i2); ++i2) {
    use(*o1); // A4
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
    if (ok1) use(*o1); // A5
    }
    do {
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
    } while (c(x));
  } else {
    L3:
    x = g(x);
    if (!o1) return 0;
    if (c(x)) goto L3;
    for (int i1 = 0; c(i1); ++i1) {
    if (!o0) return 0;
    ok1 = false;
    }
    do {
    if (o0) use(*o0); // A3
    x = g(x);
    } while (c(x));
  }
  do {
  o1.reset();
  } while (c(x));
  if (ok0) use(*o0); // A6
  if (ok1) use(*o1); // A7
  use(*o0); // A8
  return 0;
}
