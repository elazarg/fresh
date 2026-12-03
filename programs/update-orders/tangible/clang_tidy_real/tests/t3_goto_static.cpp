// goto loop that does not touch the optional state; the second loop does.
#include <optional>
int g(int);
bool c(int);
int f(int k, std::optional<int> o) {
  std::optional<int> s; (void)*s;   // sentinel
  bool ok = o.has_value();
  int n = 0;
retry:
  switch (k) {
    case 0: return ok ? *o : 0;
    case 1: n += 1; break;
    default: k = g(k); goto retry;
  }
  for (int i = 0; i < n; ++i) {
    if (c(i)) { o = 3; ok = true; }
    if (c(i + 1)) { o.reset(); ok = false; }
  }
  if (ok) return *o;
  return *o;   // genuinely unchecked
}
