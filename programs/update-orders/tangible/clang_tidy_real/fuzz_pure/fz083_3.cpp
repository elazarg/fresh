#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) {
    x = g(x);
    for (;;) { if (c(x)) {
      if (o1) use(*o1); // A1
      ok0 = false;
    } else break; }
  } else {
    if (o1) use(*o1); // A2
  }
  if (ok1) use(*o1); // A3
  o1 = p;
  if (c(x)) {
    for (int i1 = 0; c(i1); ++i1) {
    if (ok1) use(*o1); // A4
    o0 = o1;
    }
    use(*o0); // A5
  } else {
    ok0 = false;
    for (;;) { if (c(x)) {
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
      o1 = o0;
      ok0 = false;
    } else break; }
    L1:
    x = g(x);
    if (o0) use(*o0); // A6
    if (c(x)) goto L1;
  }
  if (ok0) use(*o0); // A7
  if (ok1) use(*o1); // A8
  use(*o0); // A9
  return 0;
}
