#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (!o0) return 0;
  L1:
  x = g(x);
  for (;;) { if (c(x)) {
    if (!o1) return 0;
    x = g(x);
    x = g(x);
  } else break; }
  use(*o0); // A1
  if (c(x)) goto L1;
  if (ok0) use(*o0); // A2
  if (ok1) use(*o1); // A3
  use(*o0); // A4
  return 0;
}
