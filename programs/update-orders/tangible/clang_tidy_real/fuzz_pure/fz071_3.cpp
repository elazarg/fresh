#include <optional>
int g(int);
bool c(int);
void use(int);
int f0(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {
  std::optional<int> s; use(*s); // S
  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();
  do {
  L1:
  x = g(x);
  use(*o0); // A1
  if (!o1) return 0;
  if (c(x)) goto L1;
  do {
  if (c(x)) { o1 = p; ok1 = p.has_value(); }
  ok1 = false;
  } while (c(x));
  } while (c(x));
  for (;;) { if (c(x)) {
    if (ok1) use(*o1); // A2
L2:
    switch (g(x)) {
      case 0: {
        if (o0) use(*o0); // A3
        o1 = p;
        break;
      }
      case 1: {
        x = g(x);
        return 0;
      }
      default: {
        x = g(x);
        if (ok0) use(*o0); // A4
        goto L2;
      }
    }
  } else break; }
  if (ok0) use(*o0); // A5
  if (ok1) use(*o1); // A6
  use(*o0); // A7
  return 0;
}
