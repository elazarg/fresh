// t10 in everyday form: a cached value refreshed in one loop, an unrelated loop after it.
#include <optional>
std::optional<int> lookup(int key);
bool more();
int compute();
void log(int);
int f(int key, int n) {
  std::optional<int> cached = lookup(key);
  bool have = cached.has_value();
  while (more()) cached = compute();
  for (int i = 0; i < n; ++i) log(i);
  if (have) return *cached;          // line 12: safe
  return 0;
}
