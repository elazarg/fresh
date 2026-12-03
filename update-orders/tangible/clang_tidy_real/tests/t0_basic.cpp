#include <optional>
int f(std::optional<int> o) {
  std::optional<int> s; (void)*s;   // sentinel: always warned if analysis completes
  int r = *o;                        // warn
  if (o) r += *o;                    // ok
  return r;
}
