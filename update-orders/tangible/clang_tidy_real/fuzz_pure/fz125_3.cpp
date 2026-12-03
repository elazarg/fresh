#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  o1 = 1;
  if (c(x)) {
    if (ok1) use(*o1); // A1
    do {
    o0 = p;
    } while (c(x));
  } else {
    for (;;) { if (c(x)) {
      ok1 = false;
    } else break; }
  }
  use(*o0); // A2
  for (int i1 = 0; c(i1); ++i1) {
  do {
  if (c(x)) { o0 = p; ok0 = p.has_value(); }
  } while (c(x));
  if (c(x)) {
    o0 = p;
    o1.reset();
  } else {
    ok1 = o1.has_value();
    if (!o0) return 0;
  }
  if (c(x)) {
    if (o1) use(*o1); // A3
    o0 = 1;
    ok1 = o1.has_value();
  } else {
    if (!o1) return 0;
    ok0 = false;
  }
  }
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
