#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
  if (ok1) use(*o1); // A1
  do {
  x = g(x);
  } while (c(x));
  if (c(x)) goto L1;
  ok1 = false;
  o0 = 1;
  if (ok0) use(*o0); // A2
  if (ok1) use(*o1); // A3
  use(*o0); // A4
  return 0;
}
