#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  do {
  use(*o1); // A1
  } while (c(x));
  do {
  o1 = p;
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  for (int i1 = 0; c(i1); ++i1) {
  if (ok0) use(*o0); // A2
  if (!o0) return 0;
  o0.reset();
  }
  } while (c(x));
  for (;;) { if (c(x)) {
    ok0 = o0.has_value();
  } else break; }
  if (ok0) use(*o0); // A3
  if (ok1) use(*o1); // A4
  use(*o0); // A5
  return 0;
}
