#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  o0 = o1;
  ok1 = o1.has_value();
  for (int i1 = 0; c(i1); ++i1) {
  o1 = o0;
  for (int i2 = 0; c(i2); ++i2) {
  x = g(x);
  }
  }
  if (ok0) use(*o0); // A1
  if (ok1) use(*o1); // A2
  use(*o0); // A3
  return 0;
}
