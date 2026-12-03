#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (;;) { if (c(x)) {
    if (o0) use(*o0); // A1
    ok0 = false;
    for (int i1 = 0; c(i1); ++i1) {
    use(*o1); // A2
    }
  } else break; }
  o0 = p;
  if (o0) use(*o0); // A3
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
