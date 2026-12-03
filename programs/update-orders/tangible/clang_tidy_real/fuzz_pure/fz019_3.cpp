#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  ok0 = o0.has_value();
  for (;;) { if (c(x)) {
    do {
    x = g(x);
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
    } while (c(x));
    L1:
    x = g(x);
    use(*o0); // A1
    if (c(x)) goto L1;
    do {
    ok0 = o0.has_value();
    x = g(x);
    use(*o0); // A2
    } while (c(x));
  } else break; }
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
