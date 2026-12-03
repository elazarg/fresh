#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (;;) { if (c(x)) {
    L1:
    x = g(x);
    if (!o0) return 0;
    x = g(x);
    if (c(x)) goto L1;
    L2:
    x = g(x);
    if (o1) use(*o1); // A1
    if (c(x)) goto L2;
  } else break; }
  for (int i1 = 0; c(i1); ++i1) {
  if (c(x)) {
    if (o1) use(*o1); // A2
    if (!o0) return 0;
  } else {
    x = g(x);
    o0 = 1;
  }
  }
  if (c(x)) {
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
    do {
    if (o1) use(*o1); // A3
    } while (c(x));
    for (;;) { if (c(x)) {
      o0 = o1;
      use(*o1); // A4
    } else break; }
  } else {
    o0.reset();
  }
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
