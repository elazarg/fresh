// attribution probe: does `o1 = o0` keep o0/o1 has_value linked, with and without a loop?
#include <optional>
bool c(int);
void use(int);
void a(std::optional<int> o0, std::optional<int> o1) {
  o1 = o0;
  if (!o1) return;
  use(*o0);          // safe
}
void b(int x, std::optional<int> o0, std::optional<int> o1) {
  o1 = o0;
  while (c(x)) { x++; }
  if (!o1) return;
  use(*o0);          // safe
}
void d(int x, std::optional<int> o0, std::optional<int> o1) {
  o1 = o0;
  do { if (!o1) return; } while (c(x));
  use(*o0);          // safe
}
