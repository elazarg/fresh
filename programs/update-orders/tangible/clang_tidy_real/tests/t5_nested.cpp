// control: nested loops (luaS_init shape).
#include <optional>
bool c(int);
int f(std::optional<int> o, std::optional<int> p) {
  std::optional<int> s; (void)*s;   // sentinel
  bool ok = o.has_value();
  for (int i = 0; c(i); ++i) {
    if (c(i)) { o = p; ok = p.has_value(); }
    for (int j = 0; c(j); ++j) { if (c(j + i)) { o.reset(); ok = false; } }
  }
  if (ok) return *o;
  return 0;
}
