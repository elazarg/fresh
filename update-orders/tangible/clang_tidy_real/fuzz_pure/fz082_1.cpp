#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
  x = g(x);
  L2:
  x = g(x);
  if (ok1) use(*o1); // A1
  if (ok0) use(*o0); // A2
  use(*o0); // A3
  if (c(x)) goto L2;
  if (c(x)) goto L1;
  o1 = o0;
  for (int i1 = 0; c(i1); ++i1) {
  if (!o1) return 0;
  }
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
