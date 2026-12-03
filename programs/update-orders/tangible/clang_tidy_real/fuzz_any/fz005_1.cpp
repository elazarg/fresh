#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (ok1) use(*o1); // A1
  L1:
  x = g(x);
  if (ok1) use(*o1); // A2
  if (!c(x)) {
    o1 = p;
    o1 = o0;
  } else {
    if (ok1) use(*o1); // A3
    if (!o0) return 0;
  }
  ok0 = o0.has_value();
  if (c(x)) goto L1;
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
