"""Plain evaluator for Fitch terms (used by verify.py and reduction.py).
Sets are bitmasks 1..2^k-1.  Terms are strings: variables are single letters, product is juxtaposition
with full parentheses, e.g. "((xy)(z(y(xz))))"; internally nested pairs."""
import itertools
def fitch(S, T): return (S & T) or (S | T)

def parse(s):
    """-> nested tuples / variable letters"""
    pos = 0
    def rec():
        nonlocal pos
        if s[pos] == "(":
            pos += 1; a = rec(); b = rec(); assert s[pos] == ")"; pos += 1; return (a, b)
        c = s[pos]; pos += 1; return c
    t = rec(); assert pos == len(s); return t
def ev(t, env):
    return env[t] if isinstance(t, str) else fitch(ev(t[0], env), ev(t[1], env))
def variables(t):
    return {t} if isinstance(t, str) else variables(t[0]) | variables(t[1])
def leaves(t): return 1 if isinstance(t, str) else leaves(t[0]) + leaves(t[1])
def card(S): return bin(S).count("1")
def valuations(vs, k, maxcard=None, exclude_top=False):
    vals = [S for S in range(1, 1 << k) if (maxcard is None or card(S) <= maxcard) and not (exclude_top and S == (1 << k) - 1)]
    for tup in itertools.product(vals, repeat=len(vs)): yield dict(zip(vs, tup))
def holds(s, t, k, **kw):
    s, t = (parse(s) if isinstance(s, str) and len(s) > 1 else s), (parse(t) if isinstance(t, str) and len(t) > 1 else t)
    vs = sorted(variables(s) | variables(t))
    return all(ev(s, e) == ev(t, e) for e in valuations(vs, k, **kw))

def generic_valuations(vs):
    """one valuation per covering family of types (NOTES, Prop. 3): states = the types of the family"""
    n = len(vs); types = list(range(1, 1 << n))
    for r in range(1, len(types) + 1):
        for fam in itertools.combinations(types, r):
            if all(any((T >> i) & 1 for T in fam) for i in range(n)):
                yield {v: sum(1 << j for j, T in enumerate(fam) if (T >> i) & 1) for i, v in enumerate(vs)}
def holds_everywhere(s, t):
    """validity in every F_k, by Prop. 3"""
    s, t = (parse(s) if isinstance(s, str) and len(s) > 1 else s), (parse(t) if isinstance(t, str) and len(t) > 1 else t)
    vs = sorted(variables(s) | variables(t))
    return all(ev(s, e) == ev(t, e) for e in generic_valuations(vs))
