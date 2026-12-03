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
  for (;;) { if (c(x)) {
    use(*o1); // A2
    use(*o0); // A3
    x = g(x);
  } else break; }
  if (ok0) use(*o0); // A4
  if (c(x)) goto L1;
  ok0 = false;
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
