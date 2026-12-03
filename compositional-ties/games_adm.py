"""Admissible SPE (SPE in normal-form weakly undominated strategies), K=3:
reduced statistic = for each outcome w the antichain of maximal U (sound because the
composition is monotone in U), plus the leaf set L.  Closure + Nerode."""
import sys, time
from games import admissible_algebra
from alg import close, Blowup

def reduce_state(s):
    Om, L = s
    keep = frozenset((w, U) for (w, U) in Om if not any(w == w2 and U < U2 for (w2, U2) in Om))
    return (keep, L)

def algebra(K):
    consts, ops, obs = admissible_algebra(K)
    ops2 = {n: (2, (lambda f: (lambda x, y: reduce_state(f(x, y))))(f)) for n, (ar, f) in ops.items()}
    return consts, ops2, obs

def nerode_tables(states, ops, obs):
    """Moore refinement with precomputed integer op tables."""
    idx = {s: i for i, s in enumerate(states)}
    n = len(states)
    tabs = []
    for name, (ar, f) in ops.items():
        tabs.append([[idx[f(a, b)] for b in states] for a in states])
    ids = {}
    cls = [ids.setdefault(obs(s), len(ids)) for s in states]
    k = len(ids)
    while True:
        ids = {}
        new = []
        for i in range(n):
            sig = [cls[i]]
            for T in tabs:
                row = T[i]
                sig.append(tuple(cls[row[j]] for j in range(n)))
                sig.append(tuple(cls[T[j][i]] for j in range(n)))
            new.append(ids.setdefault(tuple(sig), len(ids)))
        cls = new
        if len(ids) == k:
            return cls
        k = len(ids)

if __name__ == "__main__":
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    cap = int(sys.argv[2]) if len(sys.argv) > 2 else 6000
    consts, ops, obs = algebra(K)
    t0 = time.time()
    try:
        states, wit = close(consts, ops, cap)
    except Blowup:
        print(f"K={K}: more than {cap} reachable reduced states"); sys.exit()
    print(f"K={K}: reachable reduced (Omega,L) states: {len(states)}; observations: {len({obs(s) for s in states})}; {time.time()-t0:.1f}s", flush=True)
    cls = nerode_tables(states, ops, obs)
    nc = len(set(cls))
    print(f"K={K}: syntactic classes of 'outcomes of SPE in undominated strategies': {nc}; {time.time()-t0:.1f}s", flush=True)
    # how much does one need beyond (obs, SPE set, L)?
    from collections import defaultdict
    coarse = defaultdict(set)
    for s, c in zip(states, cls):
        spe = frozenset(w for w, U in s[0])
        coarse[(obs(s), spe, s[1])].add(c)
    print("   distinct (admissible set, SPE set, leaf set) triples:", len(coarse),
          "; max classes inside one triple:", max(len(v) for v in coarse.values()))
    # smallest witness that the bare observation does not compose
    from alg import kernel_is_congruence
    ok, w = kernel_is_congruence(states, ops, obs)
    print("   bare observation composes:", ok)
    if not ok:
        nm, x, y, t, side = w
        f = ops[nm][1]
        print("   witness:", wit[x], "and", wit[y], "both have admissible set", sorted(obs(x)), "; after", nm, "with", wit[t], ":",
              sorted(obs(f(x, t) if side == 0 else f(t, x))), "vs", sorted(obs(f(y, t) if side == 0 else f(t, y))))
