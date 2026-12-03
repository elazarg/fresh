#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  do {
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  o0.reset();
  } while (c(x));
  L1:
  x = g(x);
  for (int i1 = 0; c(i1); ++i1) {
  if (ok0) use(*o0); // A1
  if (ok1) use(*o1); // A2
  }
  L2:
  x = g(x);
  if (ok1) use(*o1); // A3
  if (o1) use(*o1); // A4
  if (ok1) use(*o1); // A5
  if (c(x)) goto L2;
  if (c(x)) goto L1;
  if (ok0) use(*o0); // A6
  if (ok1) use(*o1); // A7
  use(*o0); // A8
  return 0;
}
