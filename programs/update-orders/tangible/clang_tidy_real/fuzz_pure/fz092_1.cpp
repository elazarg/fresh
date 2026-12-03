#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (int i1 = 0; c(i1); ++i1) {
  do {
  use(*o1); // A1
  x = g(x);
  } while (c(x));
  for (int i2 = 0; c(i2); ++i2) {
  if (c(x)) { o0 = p; ok0 = p.has_value(); }
  use(*o0); // A2
  }
  o1 = p;
  }
  for (int i3 = 0; c(i3); ++i3) {
  if (ok0) use(*o0); // A3
  o1.reset();
  }
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
