#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (int i1 = 0; c(i1); ++i1) {
  if (ok1) use(*o1); // A1
  for (;;) { if (c(x)) {
    o0.reset();
    o1 = p;
    o1 = p;
  } else break; }
  }
  for (;;) { if (c(x)) {
    for (;;) { if (c(x)) {
      if (!o0) return 0;
      use(*o1); // A2
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
    } else break; }
    x = g(x);
  } else break; }
  for (;;) { if (c(x)) {
    o0.reset();
  } else break; }
  if (ok1) use(*o1); // A3
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
