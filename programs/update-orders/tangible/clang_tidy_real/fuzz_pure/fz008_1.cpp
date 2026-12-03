#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  while (c(x)) {
    o0.reset();
    while (c(x)) {
      o1 = 1;
    }
    if (!o0) return 0;
  }
  do {
  for (int i1 = 0; c(i1); ++i1) {
  ok1 = false;
  }
  use(*o1); // A1
  if (!c(x)) {
    o0 = o1;
  } else {
    o1 = p;
  }
  } while (c(x));
  o0 = o1;
  if (!o0) return 0;
  if (ok0) use(*o0); // A2
  if (ok1) use(*o1); // A3
  use(*o0); // A4
  return 0;
}
