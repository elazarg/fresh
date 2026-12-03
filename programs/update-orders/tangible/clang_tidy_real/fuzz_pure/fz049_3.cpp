#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (int i1 = 0; c(i1); ++i1) {
  for (int i2 = 0; c(i2); ++i2) {
  if (o0) use(*o0); // A1
  x = g(x);
  o0 = o1;
  }
  for (;;) { if (c(x)) {
    o0 = p;
  } else break; }
  }
  if (c(x)) { o0 = p; ok0 = p.has_value(); }
  if (ok0) use(*o0); // A2
  if (ok1) use(*o1); // A3
  use(*o0); // A4
  return 0;
}
