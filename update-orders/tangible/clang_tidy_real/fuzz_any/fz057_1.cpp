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
  ok0 = false;
  if (c(x)) goto L1;
  if (!o1) return 0;
  if (c(x)) { o0 = p; ok0 = p.has_value(); }
  if (!c(x)) {
    do {
    if (ok1) use(*o1); // A2
    } while (c(x));
  } else {
    if (!c(x)) {
      o0 = 1;
    } else {
      ok1 = false;
      ok0 = false;
      o1 = 1;
    }
  }
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
