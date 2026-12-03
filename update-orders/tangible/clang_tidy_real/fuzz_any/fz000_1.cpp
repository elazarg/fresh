#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  do {
  x = g(x);
  o0 = 1;
  use(*o1); // A1
  } while (c(x));
  L1:
  x = g(x);
  if (!c(x)) {
    ok0 = false;
  } else {
    use(*o1); // A2
    ok0 = o0.has_value();
    if (ok0) use(*o0); // A3
  }
  ok0 = o0.has_value();
  if (!o1) return 0;
  if (c(x)) goto L1;
  if (ok0) use(*o0); // A4
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
