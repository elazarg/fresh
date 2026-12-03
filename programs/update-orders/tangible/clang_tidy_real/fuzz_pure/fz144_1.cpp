#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
  if (!c(x)) {
    x = g(x);
  } else {
    use(*o1); // A1
  }
  if (c(x)) goto L1;
  if (!c(x)) {
    if (!o1) return 0;
    ok1 = o1.has_value();
    use(*o0); // A2
  } else {
    x = g(x);
    ok1 = false;
  }
  if (o1) use(*o1); // A3
  if (!o1) return 0;
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
