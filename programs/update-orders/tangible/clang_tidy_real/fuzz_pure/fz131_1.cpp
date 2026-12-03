#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (!c(x)) {
    if (c(x)) { o1 = p; ok1 = p.has_value(); }
    do {
    if (!o1) return 0;
    if (!o0) return 0;
    } while (c(x));
  } else {
    use(*o1); // A1
    do {
    o1 = 1;
    o0 = o1;
    } while (c(x));
  }
  o1 = 1;
  if (ok1) use(*o1); // A2
  x = g(x);
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
