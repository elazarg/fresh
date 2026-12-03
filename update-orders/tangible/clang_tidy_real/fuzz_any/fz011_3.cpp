#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  o1 = o0;
  if (o0) use(*o0); // A1
  for (int i1 = 0; c(i1); ++i1) {
  o1.reset();
  }
  if (!o1) return 0;
  if (ok0) use(*o0); // A2
  if (ok1) use(*o1); // A3
  use(*o0); // A4
  return 0;
}
