#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
  use(*o0); // A1
  if (c(x)) goto L1;
  o1.reset();
  if (!c(x)) {
    ok1 = o1.has_value();
  } else {
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
    L2:
    x = g(x);
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
    ok1 = o1.has_value();
    if (c(x)) goto L2;
    o1 = o0;
  }
  if (ok0) use(*o0); // A2
  if (ok1) use(*o1); // A3
  use(*o0); // A4
  return 0;
}
