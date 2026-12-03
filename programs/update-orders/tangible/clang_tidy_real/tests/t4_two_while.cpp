// control: no goto; two sequential while loops modifying the optional and a flag.
#include <optional>
bool c(int);
int f(std::optional<int> o, std::optional<int> p) {
  std::optional<int> s; (void)*s;   // sentinel
  bool ok = o.has_value();
  int i = 0;
  while (c(i)) { if (c(i + 1)) { o = p; ok = p.has_value(); } ++i; }
  while (c(i)) { if (c(i + 2)) { o = 3; ok = true; } ++i; }
  if (ok) return *o;
  return 0;
}
