#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  for (;;) { if (c(x)) {
    use(*o0); // A1
  } else break; }
  o0 = p;
  do {
  x = g(x);
  for (;;) { if (c(x)) {
    if (ok0) use(*o0); // A2
    use(*o1); // A3
    o1 = p;
  } else break; }
  } while (c(x));
  if (ok0) use(*o0); // A4
  if (ok1) use(*o1); // A5
  use(*o0); // A6
  return 0;
}
