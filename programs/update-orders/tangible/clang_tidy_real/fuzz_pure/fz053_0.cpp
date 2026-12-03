#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  do {
  if (c(x)) {
    ok1 = o1.has_value();
    ok0 = false;
  } else {
    ok1 = o1.has_value();
  }
  if (c(x)) {
    ok0 = false;
    x = g(x);
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
  } else {
    if (!o0) return 0;
    if (o0) use(*o0); // A1
  }
  L1:
  x = g(x);
  x = g(x);
  use(*o0); // A2
  if (c(x)) goto L1;
  } while (c(x));
  for (int i1 = 0; c(i1); ++i1) {
  if (c(x)) {
    o1 = p;
    ok1 = o1.has_value();
    if (o1) use(*o1); // A3
  } else {
    if (!o1) return 0;
    o0 = 1;
    o0.reset();
  }
  if (ok0) use(*o0); // A4
  o1 = p;
  }
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
