#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  do {
  o1.reset();
  L1:
  x = g(x);
  if (!o0) return 0;
  if (c(x)) goto L1;
  } while (c(x));
  if (!o0) return 0;
  for (;;) { if (c(x)) {
    for (int i1 = 0; c(i1); ++i1) {
    use(*o1); // A1
    o0 = o1;
    }
  } else break; }
  if (c(x)) {
    o1 = 1;
    ok1 = false;
  } else {
    o0 = o1;
    for (int i2 = 0; c(i2); ++i2) {
    if (o0) use(*o0); // A2
    }
  }
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
