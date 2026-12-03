#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) { o0 = p; ok0 = p.has_value(); }
  if (ok1) use(*o1); // A1
  do {
  if (!c(x)) {
    ok0 = o0.has_value();
  } else {
    o1 = 1;
    if (o0) use(*o0); // A2
    if (!o0) return 0;
  }
  o0 = o1;
  } while (c(x));
  do {
  for (int i1 = 0; c(i1); ++i1) {
  if (!o1) return 0;
  if (o1) use(*o1); // A3
  if (o0) use(*o0); // A4
  }
  } while (c(x));
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
