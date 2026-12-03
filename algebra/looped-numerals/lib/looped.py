"""Looped numerals: binary numerals whose bit positions may refer back to themselves.

A *system* is a finite list of nodes.  Node i carries a natural constant const[i] and a
multiset of children ch[i] = {j: multiplicity}.  It stands for the equations

        x_i  =  const[i]  +  sum_j  ch[i][j] * 2 ** x_j .

Nodes from which no cycle can be reached ("grounded") get ordinary natural numbers.  Every
other node gets a nonstandard profinite number: an element of Z-hat known through its
residue modulo every m (NOTES.md, Theorem 1).  This module computes

  * residues(m)        the residue of every node modulo m           (Theorem 1)
  * blocks()           which nodes differ by an ordinary integer     (Theorem 3)
  * equal(a, b)        exact equality of two nodes                   (Theorem 3)
  * canonical(a)       the membership graph of the number            (Theorem 2)
  * add / mul / exp2   arithmetic, by adding nodes to the system

Nothing here is floating point; all answers are exact.
"""
from __future__ import annotations

from functools import lru_cache
from math import gcd

from sympy import factorint

EXACT_BITS = 1 << 16          # grounded values are kept exactly while their exponents stay below this


class TooBig(Exception):
    """A grounded value is too large to be written down (e.g. 2**2**65536)."""


# ----------------------------------------------------------------------------- order of 2
@lru_cache(maxsize=None)
def ord2(m: int) -> int:
    """Multiplicative order of 2 modulo the odd number m (ord2(1) = 1)."""
    assert m % 2 == 1 and m >= 1
    if m == 1:
        return 1
    if (m + 1) & m == 0:                      # m = 2**n - 1
        return m.bit_length()
    order = 1
    for p, k in factorint(m).items():
        e = p - 1                             # order modulo p divides p - 1
        for q in factorint(e):
            while e % q == 0 and pow(2, e // q, p) == 1:
                e //= q
        pk, t = p, e                          # lift to p**k
        for _ in range(k - 1):
            pk *= p
            if pow(2, t, pk) != 1:
                t *= p
        order = order * t // gcd(order, t)
    return order


def order_chain(m: int) -> list[int]:
    """m, then the order of 2 modulo the odd part, and so on down to 1."""
    chain = [m]
    while chain[-1] > 1:
        odd = chain[-1]
        while odd % 2 == 0:
            odd //= 2
        chain.append(ord2(odd))
    return chain


def normalize(counts: dict[int, int]) -> tuple[int, ...]:
    """Binary carry: turn sum_e counts[e] * 2**e into its set of exponents (sorted tuple)."""
    counts = {e: c for e, c in counts.items() if c}
    out = []
    while counts:
        e = min(counts)
        c = counts.pop(e)
        if c & 1:
            out.append(e)
        if c >> 1:
            counts[e + 1] = counts.get(e + 1, 0) + (c >> 1)
    return tuple(out)


def bits(n: int) -> tuple[int, ...]:
    return tuple(i for i in range(n.bit_length()) if n >> i & 1)


# ----------------------------------------------------------------------------- systems
class System:
    def __init__(self, ch=None, const=None):
        self.ch: list[dict[int, int]] = [dict(c) for c in (ch or [])]
        self.const: list[int] = list(const) if const is not None else [0] * len(self.ch)
        assert len(self.const) == len(self.ch)
        self._dirty()

    # -- construction ---------------------------------------------------------
    @classmethod
    def from_sets(cls, sets):
        """sets[i] = iterable of children of node i (each with multiplicity one)."""
        return cls([{j: 1 for j in s} for s in sets])

    def node(self, children=(), const=0) -> int:
        """Add a node; children is an iterable of node indices (repeats allowed) or a dict."""
        d: dict[int, int] = {}
        if isinstance(children, dict):
            d = dict(children)
        else:
            for j in children:
                d[j] = d.get(j, 0) + 1
        self.ch.append(d)
        self.const.append(const)
        self._dirty()
        return len(self.ch) - 1

    def natural(self, n: int) -> int:
        """A node whose value is the ordinary number n."""
        return self.node((), n)

    def _dirty(self):
        self._grounded = None
        self._val = None
        self._res: dict[int, list[int]] = {}
        self._blocks = None

    def __len__(self):
        return len(self.ch)

    # -- grounded part --------------------------------------------------------
    def grounded(self) -> list[bool]:
        """grounded[i]: no cycle is reachable from i, so x_i is an ordinary natural number."""
        if self._grounded is None:
            g = [False] * len(self)
            changed = True
            while changed:
                changed = False
                for i, c in enumerate(self.ch):
                    if not g[i] and all(g[j] for j, mu in c.items() if mu):
                        g[i] = changed = True
            self._grounded = g
        return self._grounded

    def values(self) -> list:
        """Exact value of each grounded node (None if not grounded, or 'big' if too large)."""
        if self._val is None:
            g = self.grounded()
            val: list = [None] * len(self)
            done = [not gi for gi in g]
            while not all(done):
                for i, c in enumerate(self.ch):
                    if done[i] or not all(done[j] for j, mu in c.items() if mu):
                        continue
                    kids = [(j, mu) for j, mu in c.items() if mu]
                    if any(val[j] == "big" or val[j] >= EXACT_BITS for j, _ in kids):
                        val[i] = "big"
                    else:
                        val[i] = self.const[i] + sum(mu << val[j] for j, mu in kids)
                    done[i] = True
            self._val = val
        return self._val

    def st(self, i: int) -> int:
        """Standard part of node i: its constant plus the contribution of grounded children.
        For a nonstandard node this is its 2-adic component (an ordinary natural number)."""
        val = self.values()
        g = self.grounded()
        total = self.const[i]
        for j, mu in self.ch[i].items():
            if mu and g[j]:
                if val[j] == "big" or val[j] >= EXACT_BITS:
                    raise TooBig(f"standard part of node {i}")
                total += mu << val[j]
        return total

    # -- residues (Theorem 1) -------------------------------------------------
    def residues(self, m: int) -> list[int]:
        """x_i modulo m for every node i."""
        if m in self._res:
            return self._res[m]
        g, val = self.grounded(), self.values()
        a = (m & -m).bit_length() - 1                 # m = 2**a * odd
        odd = m >> a
        # 2-adic side: 2**x_j vanishes modulo 2**a unless x_j is an ordinary number below a
        two = []
        for i, c in enumerate(self.ch):
            t = self.const[i]
            for j, mu in c.items():
                if mu and g[j] and val[j] != "big" and val[j] < a:
                    t += mu << val[j]
            two.append(t % (1 << a))
        if odd == 1:
            out = two
        else:
            e = ord2(odd)
            r = self.residues(e)                     # exponents are only needed modulo e < odd
            out = []
            inv = pow(1 << a, -1, odd) if a else 1
            for i, c in enumerate(self.ch):
                t = self.const[i]
                for j, mu in c.items():
                    if mu:
                        t += mu * pow(2, r[j], odd)
                t %= odd
                # Chinese remainder: value = two[i] mod 2**a, = t mod odd
                k = ((t - two[i]) * inv) % odd
                out.append(two[i] + (k << a))
        self._res[m] = out
        return out

    def residue(self, i: int, m: int) -> int:
        return self.residues(m)[i]

    # -- equality (Theorem 3) -------------------------------------------------
    def weight(self, a: int, block: frozenset) -> tuple[int, ...]:
        """sum over nonstandard children j of a inside `block` of mult * 2**st(j), as exponents."""
        g = self.grounded()
        counts: dict[int, int] = {}
        for j, mu in self.ch[a].items():
            if mu and not g[j] and j in block:
                e = self.st(j)
                counts[e] = counts.get(e, 0) + mu
        return normalize(counts)

    def blocks(self) -> list[frozenset]:
        """Coarsest partition of the nonstandard nodes such that nodes of one block send the
        same weight into every block.  Two nonstandard nodes differ by an ordinary integer
        exactly when they share a block, and then x_a - x_b = st(a) - st(b)."""
        if self._blocks is None:
            g = self.grounded()
            part = [frozenset(i for i in range(len(self)) if not g[i])]
            part = [b for b in part if b]
            while True:
                new = []
                for b in part:
                    groups: dict[tuple, list[int]] = {}
                    for a in b:
                        sig = tuple(self.weight(a, c) for c in part)
                        groups.setdefault(sig, []).append(a)
                    new.extend(frozenset(v) for v in groups.values())
                if len(new) == len(part):
                    break
                part = sorted(new, key=min)
            self._blocks = sorted(part, key=min)
        return self._blocks

    def block_of(self, a: int) -> int:
        for k, b in enumerate(self.blocks()):
            if a in b:
                return k
        raise ValueError("grounded node has no block")

    def equal(self, a: int, b: int) -> bool:
        g, val = self.grounded(), self.values()
        if g[a] != g[b]:
            return False
        if g[a]:
            if val[a] == "big" or val[b] == "big":
                raise TooBig("comparison of very large ordinary numbers")
            return val[a] == val[b]
        return self.block_of(a) == self.block_of(b) and self.st(a) == self.st(b)

    def difference(self, a: int, b: int):
        """x_a - x_b if it is an ordinary integer, else None (nonstandard nodes only)."""
        if self.block_of(a) != self.block_of(b):
            return None
        return self.st(a) - self.st(b)

    # -- canonical membership graph (Theorem 2) -------------------------------
    def canonical(self, a: int):
        """The membership graph of x_a: a dict  element -> sorted tuple of its elements,
        closed under membership, together with the name of x_a itself.

        Names: an ordinary number n is the int n; a nonstandard number is ("Y", k, s),
        meaning  Y_k + s  where Y_k is the infinite part of block k and s is ordinary.
        Distinct names are distinct numbers, and every number is the sum of 2**(element)
        over its listed elements, each used once."""
        g, val = self.grounded(), self.values()
        blocks = self.blocks() if not all(g) else []
        rep = [min(b) for b in blocks]
        wmat = [[self.weight(r, c) for c in blocks] for r in rep]

        def elements(name):
            if isinstance(name, int):
                return tuple(bits(name))
            _, k, s = name
            out = list(bits(s))
            for k2, exps in enumerate(wmat[k]):
                out.extend(("Y", k2, e) for e in exps)
            return tuple(out)

        if g[a]:
            if val[a] == "big":
                raise TooBig("canonical form of a very large ordinary number")
            root = val[a]
        else:
            root = ("Y", self.block_of(a), self.st(a))
        graph, todo = {}, [root]
        while todo:
            x = todo.pop()
            if x in graph:
                continue
            graph[x] = elements(x)
            todo.extend(graph[x])
        return root, graph

    # -- matrix form (Theorem 4) ----------------------------------------------
    def matrix_form(self, a: int):
        """(s, W, names) for a nonstandard node a:  x_a = s + Y_0,  Y_k = sum_l W[k][l] * 2**Y_l.
        W is a square matrix of natural numbers without zero rows, minimal (no two rows can be
        lumped) and reachable from row 0; it is unique up to renumbering rows 1.. ."""
        blocks = self.blocks()
        rep = [min(b) for b in blocks]

        def row(k):
            return [sum(1 << e for e in self.weight(rep[k], c)) for c in blocks]

        order, rows, todo = {self.block_of(a): 0}, {}, [self.block_of(a)]
        while todo:
            k = todo.pop(0)
            rows[k] = row(k)
            for l, w in enumerate(rows[k]):
                if w and l not in order:
                    order[l] = len(order)
                    todo.append(l)
        n = len(order)
        W = [[0] * n for _ in range(n)]
        for k, r in rows.items():
            for l, w in enumerate(r):
                if w:
                    W[order[k]][order[l]] = w
        return self.st(a), W, order

    @classmethod
    def from_matrix(cls, W, s: int = 0):
        """Nodes 0..n-1 are the Y_k of the matrix W; node n is s + Y_0."""
        sys_ = cls([{l: w for l, w in enumerate(r) if w} for r in W])
        sys_.node(dict(sys_.ch[0]), s)
        return sys_, len(W)

    # -- arithmetic -----------------------------------------------------------
    def exp2(self, a: int) -> int:
        return self.node([a])

    def add(self, a: int, b: int) -> int:
        d = dict(self.ch[a])
        for j, mu in self.ch[b].items():
            d[j] = d.get(j, 0) + mu
        return self.node(d, self.const[a] + self.const[b])

    def scale(self, n: int, a: int) -> int:
        return self.node({j: n * mu for j, mu in self.ch[a].items()}, n * self.const[a])

    def mul(self, a: int, b: int) -> int:
        """(c + sum mu 2**x_j)(c' + sum nu 2**x_l) = cc' + c' sum.. + c sum.. + sum mu nu 2**(x_j + x_l)."""
        ca, cb = self.const[a], self.const[b]
        d: dict[int, int] = {}
        for j, mu in list(self.ch[a].items()):
            d[j] = d.get(j, 0) + mu * cb
        for l, nu in list(self.ch[b].items()):
            d[l] = d.get(l, 0) + nu * ca
        pairs = [(j, mu, l, nu) for j, mu in self.ch[a].items() if mu
                 for l, nu in self.ch[b].items() if nu]
        for j, mu, l, nu in pairs:
            s = self.add(j, l)
            d[s] = d.get(s, 0) + mu * nu
        return self.node(d, ca * cb)

    def copy(self) -> "System":
        return System(self.ch, self.const)

    def merged(self, other: "System"):
        """Disjoint union; returns (system, offset of other's nodes)."""
        off = len(self)
        ch = [dict(c) for c in self.ch] + [{j + off: mu for j, mu in c.items()} for c in other.ch]
        return System(ch, self.const + other.const), off


# ----------------------------------------------------------------------------- named examples
def tower() -> tuple[System, int]:
    """T = 2**T: the number with a single 1 bit, at its own position."""
    s = System()
    t = s.node([0])
    return s, t


def one_plus() -> tuple[System, int]:
    """M = 1 + 2**M: bits at position 0 and at its own position."""
    s = System()
    m = s.node([0], const=1)
    return s, m


def collision() -> tuple[System, dict[str, int]]:
    """u = {u, v}, v = {w}, w = {0, u, v}: different pictures, and yet u = v as numbers."""
    s = System()
    zero = s.node([])
    u, v, w = 1, 2, 3
    s.node([u, v])
    s.node([w])
    s.node([zero, u, v])
    return s, {"0": zero, "u": u, "v": v, "w": w}


def digits(n: int, base: int, k: int) -> str:
    """The last k base-`base` digits of the residue n."""
    alphabet = "0123456789abcdefghijklmnopqrstuvwxyz"
    out = []
    for _ in range(k):
        out.append(alphabet[n % base])
        n //= base
    return "".join(reversed(out))


if __name__ == "__main__":
    s, t = tower()
    print("T = 2^T            ...", digits(s.residue(t, 10 ** 30), 10, 30))
    s, m = one_plus()
    print("M = 1 + 2^M        ...", digits(s.residue(m, 10 ** 30), 10, 30))
    s, n = collision()
    print("collision: blocks  ", [sorted(b) for b in s.blocks()],
          " u = v:", s.equal(n["u"], n["v"]), " w - u =", s.difference(n["w"], n["u"]))
    print("u mod 10^30        ...", digits(s.residue(n["u"], 10 ** 30), 10, 30))
    print("v mod 10^30        ...", digits(s.residue(n["v"], 10 ** 30), 10, 30))
