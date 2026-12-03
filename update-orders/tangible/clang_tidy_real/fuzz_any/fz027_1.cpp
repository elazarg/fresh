#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (int i1 = 0; c(i1); ++i1) {
  if (!c(x)) {
    ok1 = o1.has_value();
  } else {
    o1 = p;
    o0 = o1;
    if (ok1) use(*o1); // A1
  }
  o1 = o0;
  o1 = p;
  }
  if (o1) use(*o1); // A2
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
