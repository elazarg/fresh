"""Generic Myhill-Nerode machinery for finitely generated (finite) tree algebras.

An algebra is given by
  consts : dict name -> state            (nullary constructors)
  ops    : dict name -> (arity, function on states)
  obs    : function state -> hashable    (the observation)
States must be hashable.  `close` computes the reachable subalgebra (every state
carries a witness term), `nerode` computes the coarsest congruence on the reachable
subalgebra refining the kernel of obs (Moore partition refinement).  Because the
reachable algebra is a homomorphic image of the term algebra, the classes of
`nerode` are exactly the classes of the syntactic congruence of obs on terms.
"""
import itertools


class Blowup(Exception):
    pass


def close(consts, ops, cap=200000):
    """Reachable subalgebra.  Returns (states list, witness dict state->term)."""
    wit = {}
    order = []
    for name, s in consts.items():
        if s not in wit:
            wit[s] = name
            order.append(s)
    done = 0  # states with index < done have been combined with all earlier ones
    while done < len(order):
        new = order[done]
        idx = done
        done += 1
        for name, (ar, f) in ops.items():
            if ar == 1:
                r = f(new)
                if r not in wit:
                    wit[r] = f"{name}({wit[new]})"
                    order.append(r)
            elif ar == 2:
                for j in range(idx + 1):
                    old = order[j]
                    for a, b in ((new, old), (old, new)) if old is not new else ((new, new),):
                        r = f(a, b)
                        if r not in wit:
                            wit[r] = f"{name}({wit[a]},{wit[b]})"
                            order.append(r)
                            if len(order) > cap:
                                raise Blowup(len(order))
            else:
                raise NotImplementedError
    return order, wit


def nerode(states, ops, obs):
    """Coarsest congruence refining ker(obs).  Returns dict state -> class id."""
    cls = {}
    ids = {}
    for s in states:
        cls[s] = ids.setdefault(obs(s), len(ids))
    n = len(ids)
    while True:
        sig = {}
        ids = {}
        for s in states:
            parts = [cls[s]]
            for name, (ar, f) in ops.items():
                if ar == 1:
                    parts.append(cls[f(s)])
                else:
                    parts.append(tuple(cls[f(s, t)] for t in states))
                    parts.append(tuple(cls[f(t, s)] for t in states))
            sig[s] = ids.setdefault(tuple(parts), len(ids))
        cls = sig
        if len(ids) == n:
            return cls
        n = len(ids)


def kernel_is_congruence(states, ops, obs, wit=None):
    """Is ker(obs) itself a congruence on the reachable algebra?  Returns (True, None)
    or (False, witness) where witness = (op, x, y, t, side) with obs(x)=obs(y) but
    obs(op(x,t)) != obs(op(y,t))."""
    by = {}
    for s in states:
        by.setdefault(obs(s), []).append(s)
    for name, (ar, f) in ops.items():
        for group in by.values():
            x = group[0]
            for y in group[1:]:
                if ar == 1:
                    if obs(f(x)) != obs(f(y)):
                        return False, (name, x, y, None, 0)
                else:
                    for t in states:
                        if obs(f(x, t)) != obs(f(y, t)):
                            return False, (name, x, y, t, 0)
                        if obs(f(t, x)) != obs(f(t, y)):
                            return False, (name, x, y, t, 1)
    return True, None


def summary(consts, ops, obs, cap=200000):
    states, wit = close(consts, ops, cap)
    cls = nerode(states, ops, obs)
    nobs = len({obs(s) for s in states})
    ok, w = kernel_is_congruence(states, ops, obs)
    return dict(states=states, wit=wit, cls=cls, n_states=len(states),
                n_classes=len(set(cls.values())), n_obs=nobs, bare=ok, witness=w)
