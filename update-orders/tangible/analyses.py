"""Random abstract interpretations on a CFG, to feed the solver model.

Interval domain over NV integer variables.  A block applies, per variable, one of
  keep | x := c | x := x + c | x := y | x := [c, c+d]   (c, d small random integers);
an edge out of a two-way branch refines one variable (true edge x <= c, false edge x >= c+1).
All transfers are monotone.  `widen` is the standard interval widening (non-monotone in its
first argument); with `clip=K` values are clamped to [-K, K] so the lattice has finite height.
"""
import random

INF = float('inf')
BOT = None            # bottom of one variable's interval
UNREACH = 'unreachable'   # bottom of a whole state (infeasible input); distinct from "not yet visited"


def _join1(a, b):
    if a is BOT: return b
    if b is BOT: return a
    return (min(a[0], b[0]), max(a[1], b[1]))

class Intervals:
    def __init__(self, cfg, seed, nv=2, clip=None, init=None):
        self.nv, self.clip = nv, clip
        rnd = random.Random(seed)
        self.tf = {}; self.guard = {}
        for b, ss in cfg.succ.items():
            ops = []
            for v in range(nv):
                k = rnd.random()
                if k < 0.35: ops.append(('keep',))
                elif k < 0.55: ops.append(('add', rnd.randint(-2, 3)))
                elif k < 0.70: ops.append(('set', rnd.randint(-5, 5)))
                elif k < 0.85: ops.append(('copy', rnd.randrange(nv)))
                else:
                    c = rnd.randint(-5, 5); ops.append(('range', c, c + rnd.randint(0, 4)))
            self.tf[b] = ops
            real = [s for s in ss if s is not None]
            if len(ss) == 2 and len(real) == 2 and rnd.random() < 0.8:
                v = rnd.randrange(nv); c = rnd.randint(-4, 8)
                self.guard[(b, ss[0])] = (v, -INF, c)
                self.guard[(b, ss[1])] = (v, c + 1, INF)
        self._init = tuple((0, 0) for _ in range(nv)) if init is None else init

    def _cl(self, iv):
        if iv is BOT or self.clip is None: return iv
        K = self.clip
        lo, hi = max(iv[0], -K), min(iv[1], K)
        if lo > hi:                    # clamp keeps non-empty intervals non-empty
            lo = hi = (K if iv[0] > K else -K)
        return (lo, hi)

    def init(self): return self._init

    def edge(self, p, b, st):
        g = self.guard.get((p, b))
        if g is None or st == UNREACH: return st
        v, lo, hi = g
        iv = st[v]
        if iv is BOT: return st
        nlo, nhi = max(iv[0], lo), min(iv[1], hi)
        if nlo > nhi: return UNREACH   # infeasible edge: contributes nothing
        s = list(st); s[v] = (nlo, nhi); return tuple(s)

    def join(self, states):
        states = [s for s in states if s != UNREACH]
        if not states: return UNREACH
        out = list(states[0])
        for s in states[1:]:
            out = [_join1(a, b) for a, b in zip(out, s)]
        return tuple(out)

    def transfer(self, b, st):
        if st == UNREACH: return UNREACH
        out = []
        for v, op in enumerate(self.tf[b]):
            x = st[v]
            if op[0] == 'keep': y = x
            elif op[0] == 'add': y = BOT if x is BOT else (x[0] + op[1], x[1] + op[1])
            elif op[0] == 'set': y = (op[1], op[1])
            elif op[0] == 'copy': y = st[op[1]]
            else: y = (op[1], op[2])
            out.append(self._cl(y))
        return tuple(out)

    def widen(self, old, new):
        if old == UNREACH: return new
        if new == UNREACH: return old
        out = []
        for a, b in zip(old, new):
            if a is BOT: out.append(b); continue
            if b is BOT: out.append(a); continue
            lo = a[0] if b[0] >= a[0] else -INF
            hi = a[1] if b[1] <= a[1] else INF
            out.append((lo, hi))
        return tuple(out)


class Wild:
    """Arbitrary (non-monotone) transfers on a small domain: per variable a random lookup table of
    (own value, other value) -> {0..4}; join = per-variable max; widening at a widening node sends
    every variable whose value changed to TOP = 5 (so runs terminate)."""
    TOP = 5
    def __init__(self, cfg, seed, nv=2):
        rnd = random.Random(seed); self.nv = nv
        self.tab = {b: [[[rnd.randrange(5) for _ in range(6)] for _ in range(6)] for v in range(nv)]
                    for b in cfg.succ}
        self.other = {b: [rnd.randrange(nv) for v in range(nv)] for b in cfg.succ}
    def init(self): return tuple(0 for _ in range(self.nv))
    def edge(self, p, b, st): return st
    def join(self, states): return tuple(max(c) for c in zip(*states))
    def transfer(self, b, st):
        return tuple(self.tab[b][v][st[v]][st[self.other[b][v]]] for v in range(self.nv))
    def widen(self, old, new):
        return tuple(o if o == n else self.TOP for o, n in zip(old, new))
