#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (o0) use(*o0); // A1
  if (!c(x)) {
    do {
    if (o0) use(*o0); // A3
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
    } while (c(x));
  } else {
    o1 = 1;
    if (!o1) return 0;
    L1:
    x = g(x);
    use(*o0); // A2
    if (c(x)) goto L1;
  }
  o0.reset();
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
