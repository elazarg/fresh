// t3 with the goto-loop body as the FIRST switch successor.
#include <optional>
int g(int);
bool c(int);
int f(int k, std::optional<int> o) {
  std::optional<int> s; (void)*s;   // sentinel
  bool ok = o.has_value();
  int n = 0;
retry:
  switch (k) {
    default: k = g(k); goto retry;
    case 1: n += 1; break;
    case 0: return ok ? *o : 0;
  }
  for (int i = 0; i < n; ++i) {
    if (c(i)) { o = 3; ok = true; }
    if (c(i + 1)) { o.reset(); ok = false; }
  }
  if (ok) return *o;
  return *o;   // genuinely unchecked
}
