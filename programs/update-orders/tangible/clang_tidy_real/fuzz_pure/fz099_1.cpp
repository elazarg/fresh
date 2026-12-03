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
  x = g(x);
  if (ok0) use(*o0); // A1
  if (c(x)) goto L2;
  if (o0) use(*o0); // A2
  if (!c(x)) {
    x = g(x);
    x = g(x);
  } else {
    if (o1) use(*o1); // A3
  }
  if (c(x)) goto L1;
  x = g(x);
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
