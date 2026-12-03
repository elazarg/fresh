#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (ok1) use(*o1); // A1
  for (;;) { if (c(x)) {
    if (c(x)) {
      o1 = 1;
    } else {
      if (!o0) return 0;
      if (ok1) use(*o1); // A2
      if (ok0) use(*o0); // A3
    }
    do {
    ok0 = false;
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
    } while (c(x));
  } else break; }
  L1:
  x = g(x);
  if (ok1) use(*o1); // A4
  if (c(x)) goto L1;
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
