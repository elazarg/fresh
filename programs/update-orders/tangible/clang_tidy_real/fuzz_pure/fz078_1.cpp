#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (!c(x)) {
    L1:
    x = g(x);
    x = g(x);
    if (c(x)) goto L1;
    if (!c(x)) {
      o0 = o1;
      use(*o0); // A3
    } else {
      use(*o1); // A2
    }
    if (o1) use(*o1); // A4
  } else {
    if (!c(x)) {
      o0.reset();
      if (!o1) return 0;
      if (o1) use(*o1); // A1
    } else {
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
      x = g(x);
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
    }
    if (!o0) return 0;
  }
  if (o0) use(*o0); // A5
  if (ok0) use(*o0); // A6
  if (ok1) use(*o1); // A7
  use(*o0); // A8
  return 0;
}
