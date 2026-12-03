// Same as t1, but the goto-loop body is the FIRST switch successor.
#include <optional>
int g(int);
bool c(int);
int f(int k, std::optional<int> o, std::optional<int> p) {
  std::optional<int> s; (void)*s;   // sentinel
  bool ok = o.has_value();
  int n = 0;
retry:
  switch (k) {
    default:
      if (c(k)) { o = p; ok = p.has_value(); }
      k = g(k);
      goto retry;
    case 1: n += 1; break;
    case 0: return ok ? *o : 0;
  }
  for (int i = 0; i < n; ++i) {
    if (c(i)) { o = 3; ok = true; }
  }
  if (ok) return *o;
  return 0;
}
