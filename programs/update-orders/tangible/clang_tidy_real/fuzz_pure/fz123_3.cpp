#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (o1) use(*o1); // A1
  L1:
  x = g(x);
  if (o0) use(*o0); // A2
  do {
  if (ok0) use(*o0); // A3
  if (!o1) return 0;
  } while (c(x));
  if (c(x)) goto L1;
  for (;;) { if (c(x)) {
    if (ok1) use(*o1); // A4
    ok0 = false;
    for (;;) { if (c(x)) {
      use(*o1); // A5
      if (!o0) return 0;
    } else break; }
  } else break; }
  if (ok0) use(*o0); // A6
  if (ok1) use(*o1); // A7
  use(*o0); // A8
  return 0;
}
