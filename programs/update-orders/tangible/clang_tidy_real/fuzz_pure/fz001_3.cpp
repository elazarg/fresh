#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  ok1 = false;
  for (;;) { if (c(x)) {
    if (c(x)) {
      if (ok1) use(*o1); // A1
    } else {
      if (o0) use(*o0); // A2
    }
    L1:
    x = g(x);
    if (o0) use(*o0); // A3
    x = g(x);
    if (c(x)) goto L1;
  } else break; }
  ok0 = false;
  o0 = o1;
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
