#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) {
    L1:
    x = g(x);
    if (!o1) return 0;
    use(*o1); // A1
    if (!o0) return 0;
    if (c(x)) goto L1;
    for (;;) { if (c(x)) {
      ok1 = false;
      if (!o0) return 0;
      o1.reset();
    } else break; }
    o1 = o0;
  } else {
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
  }
  ok1 = false;
  for (;;) { if (c(x)) {
    do {
    o1 = 1;
    if (o0) use(*o0); // A2
    o0.reset();
    } while (c(x));
    for (;;) { if (c(x)) {
      if (!o1) return 0;
      if (!o1) return 0;
    } else break; }
  } else break; }
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
