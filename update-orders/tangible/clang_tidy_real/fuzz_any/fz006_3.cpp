#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) {
    for (;;) { if (c(x)) {
      if (c(x)) { o0 = p; ok0 = p.has_value(); }
    } else break; }
  } else {
    if (o0) use(*o0); // A1
  }
  o1 = p;
  for (;;) { if (c(x)) {
    for (int i1 = 0; c(i1); ++i1) {
    if (c(x)) { o0 = p; ok0 = p.has_value(); }
    }
    o1.reset();
  } else break; }
  if (ok0) use(*o0); // A2
  if (ok1) use(*o1); // A3
  use(*o0); // A4
  return 0;
}
