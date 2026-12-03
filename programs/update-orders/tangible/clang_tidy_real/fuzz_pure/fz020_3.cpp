#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  o1.reset();
  use(*o1); // A1
  if (o1) use(*o1); // A2
  for (;;) { if (c(x)) {
    if (c(x)) {
      ok1 = false;
    } else {
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      x = g(x);
      x = g(x);
    }
    for (;;) { if (c(x)) {
      o0 = 1;
    } else break; }
  } else break; }
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
