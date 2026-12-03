#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  use(*o0); // A1
  if (c(x)) {
    if (o1) use(*o1); // A2
  } else {
    if (o1) use(*o1); // A3
    for (;;) { if (c(x)) {
      if (ok0) use(*o0); // A4
      o1 = p;
      if (c(x)) { o1 = p; ok1 = p.has_value(); }
    } else break; }
    o1 = p;
  }
  do {
  o0.reset();
  o0 = p;
  } while (c(x));
  o1 = 1;
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
