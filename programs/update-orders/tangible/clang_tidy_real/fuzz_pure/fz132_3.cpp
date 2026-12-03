#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
  for (;;) { if (c(x)) {
    if (!o1) return 0;
    if (ok1) use(*o1); // A1
  } else break; }
  for (;;) { if (c(x)) {
    use(*o0); // A2
  } else break; }
  if (c(x)) goto L1;
  o1 = 1;
  x = g(x);
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
