#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  o0 = p;
  if (!c(x)) {
    o0.reset();
    if (ok1) use(*o1); // A1
    if (!c(x)) {
      if (!o1) return 0;
      if (ok0) use(*o0); // A2
      if (ok0) use(*o0); // A3
    } else {
      ok1 = o1.has_value();
      x = g(x);
      if (!o0) return 0;
    }
  } else {
    for (int i1 = 0; c(i1); ++i1) {
    o0.reset();
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
    o0.reset();
    }
    for (int i2 = 0; c(i2); ++i2) {
    if (!o0) return 0;
    o1 = p;
    o0.reset();
    }
  }
  o1 = 1;
  if (c(x)) { o0 = p; ok0 = p.has_value(); }
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
