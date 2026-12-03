#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (;;) { if (c(x)) {
    if (c(x)) {
      o1.reset();
    } else {
      use(*o1); // A1
      use(*o0); // A2
      o0 = 1;
    }
    L1:
    x = g(x);
    if (o0) use(*o0); // A3
    if (c(x)) goto L1;
    if (ok0) use(*o0); // A4
  } else break; }
  if (c(x)) {
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
  } else {
    if (c(x)) {
      if (o0) use(*o0); // A5
      o0 = p;
    } else {
      ok0 = o0.has_value();
    }
    for (int i1 = 0; c(i1); ++i1) {
    x = g(x);
    }
  }
  if (ok0) use(*o0); // A6
  if (ok1) use(*o1); // A7
  use(*o0); // A8
  return 0;
}
