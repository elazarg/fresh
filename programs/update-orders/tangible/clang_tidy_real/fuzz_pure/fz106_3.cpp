#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  o1 = o0;
  do {
  for (;;) { if (c(x)) {
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
    use(*o1); // A1
  } else break; }
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  } while (c(x));
  x = g(x);
  if (ok0) use(*o0); // A2
  if (ok1) use(*o1); // A3
  use(*o0); // A4
  return 0;
}
