# Hand reduction of fuzz case fz118: which parts are needed for the 18/19 swap?
# Writes r.cpp in the current directory; prints WWhile18 WWhile19 WExit18 WExit19 (W = TARGET warned).
import subprocess, itertools, sys
M='/home/ubuntu/workspace/fresh/programs/update-orders/tangible/clang_tidy_real/mock'
def body(form, inner, third, o1set, lead):
    O,E = {'while':('while (c(x)) {','}'),'exit':('for (;;) { if (!c(x)) break;','}')}[form]
    L=['#include <optional>','bool c(int);','void use(int);',
       'void f(int x, std::optional<int> o0, std::optional<int> o1, std::optional<int> p) {',
       '  bool ok0 = o0.has_value(); bool ok1 = o1.has_value();', O, '  o0 = 1;']
    if inner=='loop': L += [O, '  if (c(x)) { o1 = p; ok1 = p.has_value(); }', E]
    elif inner=='loop_o1only': L += [O, '  if (c(x)) { o1 = p; }', E]
    elif inner=='loop_ok1only': L += [O, '  if (c(x)) { ok1 = !ok1; }', E]
    L += [E]
    if third=='use': L += [O,'  use(*o1);',E]
    elif third=='empty': L += [O,'  x = x + 1;',E]
    if o1set: L += ['o1 = 1;']
    L += ['if (ok0) use(*o0); // TARGET', '}']
    return L
def warns(v, L):
    open('r.cpp','w').write('\n'.join(L)+'\n')
    t=L.index('if (ok0) use(*o0); // TARGET')+1
    out=subprocess.run([f'clang-tidy-{v}','-checks=-*,bugprone-unchecked-optional-access','r.cpp','--','-std=c++17','-isystem',M],capture_output=True,text=True).stdout
    return f'r.cpp:{t}:' in out
for inner in ['loop','loop_o1only','loop_ok1only','none']:
  for third in ['use','empty','none']:
    for o1set in [True, False]:
      r={(f,v):warns(v,body(f,inner,third,o1set,None)) for f in ['while','exit'] for v in [18,19]}
      sig=''.join('W' if r[k] else '.' for k in [('while',18),('while',19),('exit',18),('exit',19)])
      print(inner,third,o1set,sig)
