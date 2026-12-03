#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (;;) { if (c(x)) {
    x = g(x);
  } else break; }
  L1:
  x = g(x);
  for (int i1 = 0; c(i1); ++i1) {
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  if (o0) use(*o0); // A1
  }
  use(*o1); // A2
  ok0 = false;
  if (c(x)) goto L1;
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
