#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  L1:
  x = g(x);
  if (o0) use(*o0); // A1
  if (ok0) use(*o0); // A2
  for (int i1 = 0; c(i1); ++i1) {
  if (ok0) use(*o0); // A3
  }
  if (c(x)) goto L1;
  L2:
  x = g(x);
  if (c(x)) {
    o1 = 1;
    use(*o0); // A4
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
  } else {
    if (!o1) return 0;
  }
  for (;;) { if (c(x)) {
    ok1 = o1.has_value();
    if (!o0) return 0;
    if (o1) use(*o1); // A5
  } else break; }
  use(*o0); // A6
  if (c(x)) goto L2;
  use(*o0); // A7
  do {
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  } while (c(x));
  if (ok0) use(*o0); // A8
  if (ok1) use(*o1); // A9
  use(*o0); // A10
  return 0;
}
