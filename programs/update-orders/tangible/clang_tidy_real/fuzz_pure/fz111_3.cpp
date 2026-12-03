#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) {
    for (;;) { if (c(x)) {
      if (ok0) use(*o0); // A1
      o0 = 1;
      o1 = p;
    } else break; }
  } else {
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
    o1 = p;
    do {
    o1.reset();
    o1.reset();
    if (ok1) use(*o1); // A2
    } while (c(x));
  }
  if (!o1) return 0;
  for (;;) { if (c(x)) {
    if (c(x)) {
      o0 = o1;
    } else {
      o0 = p;
    }
    o0 = 1;
    if (ok1) use(*o1); // A3
  } else break; }
  L1:
  x = g(x);
  do {
  if (o1) use(*o1); // A4
  if (!o1) return 0;
  } while (c(x));
  if (o1) use(*o1); // A5
  use(*o0); // A6
  if (c(x)) goto L1;
  if (ok0) use(*o0); // A7
  if (ok1) use(*o1); // A8
  use(*o0); // A9
  return 0;
}
