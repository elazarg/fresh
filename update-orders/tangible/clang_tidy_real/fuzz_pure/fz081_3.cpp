#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  do {
  x = g(x);
  x = g(x);
  use(*o0); // A1
  } while (c(x));
  for (int i1 = 0; c(i1); ++i1) {
  for (;;) { if (c(x)) {
    use(*o1); // A2
    ok1 = o1.has_value();
  } else break; }
  if (ok1) use(*o1); // A3
  if (c(x)) {
    if (!o1) return 0;
    o0 = o1;
    if (o1) use(*o1); // A4
  } else {
    if (o0) use(*o0); // A5
    x = g(x);
    if (ok1) use(*o1); // A6
  }
  }
  o1.reset();
  if (ok0) use(*o0); // A7
  if (ok1) use(*o1); // A8
  use(*o0); // A9
  return 0;
}
