#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (!c(x)) {
    o0 = 1;
    if (!c(x)) {
      x = g(x);
    } else {
      x = g(x);
    }
  } else {
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
    do {
    o1 = 1;
    ok1 = o1.has_value();
    ok0 = false;
    } while (c(x));
    o0 = p;
  }
  for (int i1 = 0; c(i1); ++i1) {
  if (o0) use(*o0); // A1
  ok1 = o1.has_value();
  }
  L1:
  x = g(x);
  for (int i2 = 0; c(i2); ++i2) {
  if (!o0) return 0;
  }
  if (o1) use(*o1); // A2
  if (ok1) use(*o1); // A3
  if (c(x)) goto L1;
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
