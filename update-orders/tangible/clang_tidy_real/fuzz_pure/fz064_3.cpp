#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (int i1 = 0; c(i1); ++i1) {
  L1:
  x = g(x);
  use(*o0); // A1
  if (c(x)) goto L1;
  if (ok0) use(*o0); // A2
  }
  for (;;) { if (c(x)) {
    for (int i2 = 0; c(i2); ++i2) {
    o0.reset();
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
    }
  } else break; }
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
