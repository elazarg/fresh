#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (int i1 = 0; c(i1); ++i1) {
  for (int i2 = 0; c(i2); ++i2) {
  if (o1) use(*o1); // A1
  o0 = 1;
  }
  }
  o1 = o0;
  L1:
  x = g(x);
  for (int i3 = 0; c(i3); ++i3) {
  if (ok0) use(*o0); // A2
  }
  do {
  use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o1); // A5
  } while (c(x));
  L2:
  x = g(x);
  if (o1) use(*o1); // A6
  if (ok1) use(*o1); // A7
  if (c(x)) goto L2;
  if (c(x)) goto L1;
  o1 = o0;
  if (ok0) use(*o0); // A8
  if (ok1) use(*o1); // A9
  use(*o0); // A10
  return 0;
}
