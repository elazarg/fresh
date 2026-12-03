#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (!c(x)) {
    for (int i1 = 0; c(i1); ++i1) {
    x = g(x);
    o1 = p;
    }
  } else {
    o0 = p;
    x = g(x);
  }
  if (ok1) use(*o1); // A1
  o0 = p;
  for (int i2 = 0; c(i2); ++i2) {
  L1:
  x = g(x);
  x = g(x);
  if (!o0) return 0;
  if (ok0) use(*o0); // A2
  if (c(x)) goto L1;
  }
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
