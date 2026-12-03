"""Width-generic equivalence of MBA expressions by finite automata (carry automata).

Known tool, recorded here because it completes the picture: +, -, multiplication by constants,
shifts by constants and bitwise operators are all computed least-significant-bit first by a
finite-state machine (the state is the tuple of carries), so two such expressions agree at every
width iff the product machine never emits different bits.  This is Buechi's automata for
(N, +, bitwise) / Presburger arithmetic; it is exact and handles arbitrary nesting such as
((x+y)&z) ^ (x-z), which the minterm calculus of mbatool cannot express.

Two machines live here.

NormalMachine (the default) runs on the OUTPUT of nested.py, not on the syntax.  nested.py
leaves a remainder d = N(e1) - N(e2), a polynomial in the AND-monomials a_W of the atoms, together
with the definitions u = E_u of the opaque atoms.  The machine has
  * one input stream per variable that matters,
  * one adder ("lin node": constant + integer combination of bit streams, state = carry) per
    opaque atom in the cone of influence of d, computing the bits of u from E_u,
  * one adder for d, whose output must be 0 at every position.
The linear part of every polynomial is computed exactly.  The nonlinear parts (products of
variables) are not automatic; they are abstracted soundly: take the lattice spanned by the
nonlinear parts of all polynomials in the cone, pass to a basis of its saturation, and make every
basis vector one free input stream; each nonlinear part is an exact integer combination of them.
So all linear dependencies between the products are kept and nothing else is assumed.
Optionally the first K bits of the product streams are made exact (prefix=K): the low K bits
of everything are determined by the low K bits of the variables, so the K-step prefix is replaced
by exhaustive exact evaluation, and the automaton starts from the set of carry states so reached.

Machine (the first implementation, kept as a fallback) compiles the syntax directly; products
of variables are abstracted by one stream per maximal polynomial subexpression.

  check(e1, e2, vars) -> ("equal", None)            proof for every width
                         ("different", witness)      genuine counterexample
                                                     (dict of inputs, and the width at which they differ)
                         ("unknown", reason)         differs only under the abstraction, or too large
"""
import ast, copy, random
from fractions import Fraction
from math import gcd
from mbatool import MBA, NotBitwise
from nested import Nested, TooLarge

class Machine:
    def __init__(self, variables):
        self.vars = list(variables)
        self.mba = MBA(self.vars)
        self.streams = {}                 # key -> input index (after the variables)
        self.nodes = []                   # ('in', i) ('minterm', c) ('not', a) ('and'|'or'|'xor', a, b) ('lin', init, ((coef, node),...))
        self.memo = {}

    def _add(self, node):
        if node not in self.memo:
            self.memo[node] = len(self.nodes); self.nodes.append(node)
        return self.memo[node]

    def _stream(self, key):
        if key not in self.streams:
            self.streams[key] = len(self.vars) + len(self.streams)
        return self._add(('in', self.streams[key]))

    def _from_poly(self, p):
        nv = self.mba.nv
        const = p.get((0,) * nv, 0)
        terms = []
        nonlin = {m: c for m, c in p.items() if sum(m) >= 2}
        for m, c in p.items():
            if sum(m) == 1:
                terms.append((c, self._add(('minterm', m.index(1) + 1))))
        if nonlin:
            g = 0
            for c in nonlin.values(): g = gcd(g, abs(c))
            lead = nonlin[min(nonlin)]
            if lead < 0: g = -g
            prim = frozenset((m, c // g) for m, c in nonlin.items())
            terms.append((g, self._stream(('poly', prim))))
        if const == 0 and len(terms) == 1 and terms[0][0] == 1:
            return terms[0][1]
        return self._add(('lin', const, tuple(sorted(terms))))

    def compile(self, n):
        if isinstance(n, ast.Expression):
            return self.compile(n.body)
        try:
            return self._from_poly(self.mba._poly(self.mba._walk(n)))
        except NotBitwise:
            pass
        if isinstance(n, ast.UnaryOp):
            a = self.compile(n.operand)
            if isinstance(n.op, ast.Invert): return self._add(('not', a))
            if isinstance(n.op, ast.USub): return self._add(('lin', 0, ((-1, a),)))
            if isinstance(n.op, ast.UAdd): return a
        if isinstance(n, ast.BinOp):
            t = type(n.op)
            if t in (ast.BitAnd, ast.BitOr, ast.BitXor):
                a, b = sorted((self.compile(n.left), self.compile(n.right)))
                return self._add(({ast.BitAnd: 'and', ast.BitOr: 'or', ast.BitXor: 'xor'}[t], a, b))
            if t is ast.Add:
                return self._add(('lin', 0, tuple(sorted(((1, self.compile(n.left)), (1, self.compile(n.right)))))))
            if t is ast.Sub:
                return self._add(('lin', 0, tuple(sorted(((1, self.compile(n.left)), (-1, self.compile(n.right)))))))
            if t in (ast.Mult, ast.LShift):
                for side, other in ((n.left, n.right), (n.right, n.left)):
                    if t is ast.LShift and side is n.left: continue
                    c = self._const(side)
                    if c is not None:
                        return self._add(('lin', 0, ((c if t is ast.Mult else 1 << c, self.compile(other)),)))
                if t is ast.Mult:                                   # product of two non-polynomial things
                    a, b = sorted((self.compile(n.left), self.compile(n.right)))
                    return self._stream(('prod', a, b))
        raise ValueError("unsupported syntax: " + type(n).__name__)

    def _const(self, n):
        try:
            p = self.mba._poly(self.mba._walk(n))
        except ValueError:
            return None
        zero = (0,) * self.mba.nv
        return p.get(zero, 0) if all(m == zero for m in p) else None

    # ---- simulation
    def prepare(self):
        self.lin_ids = [i for i, nd in enumerate(self.nodes) if nd[0] == 'lin']
        self.init = tuple(self.nodes[i][1] for i in self.lin_ids)
        self.ninputs = len(self.vars) + len(self.streams)
        k = len(self.vars)
        self.colour = [sum(((x >> i) & 1) << i for i in range(k)) for x in range(1 << self.ninputs)]

    def step(self, state, x):
        """x = bitmask of input bits; returns (list of node bits, new state)"""
        bits = [0] * len(self.nodes); new = []; si = 0
        col = self.colour[x]
        for i, nd in enumerate(self.nodes):
            op = nd[0]
            if op == 'in': bits[i] = (x >> nd[1]) & 1
            elif op == 'minterm': bits[i] = int(col == nd[1])
            elif op == 'not': bits[i] = 1 - bits[nd[1]]
            elif op == 'and': bits[i] = bits[nd[1]] & bits[nd[2]]
            elif op == 'or': bits[i] = bits[nd[1]] | bits[nd[2]]
            elif op == 'xor': bits[i] = bits[nd[1]] ^ bits[nd[2]]
            else:
                s = state[si]; si += 1
                for c, a in nd[2]:
                    if bits[a]: s += c
                bits[i] = s & 1; new.append(s >> 1)
        return bits, tuple(new)


def check_syntax(e1, e2, variables, max_states=200000, max_inputs=10):
    """the first implementation: automaton compiled from the syntax"""
    M = Machine(variables)
    try:
        r1 = M.compile(ast.parse(e1.strip(), mode="eval"))
        r2 = M.compile(ast.parse(e2.strip(), mode="eval"))
    except ValueError as err:
        return "unknown", str(err)
    if r1 == r2:
        return "equal", None
    M.prepare()
    if M.ninputs > max_inputs:
        return "unknown", f"{M.ninputs} input streams"
    seen = {M.init: None}
    frontier = [M.init]
    while frontier:
        nxt = []
        for st in frontier:
            for x in range(1 << M.ninputs):
                bits, st2 = M.step(st, x)
                if bits[r1] != bits[r2]:
                    if M.streams:
                        return "unknown", "differs when the nonlinear parts are treated as free inputs"
                    path = [x]; cur = st
                    while seen[cur] is not None:
                        cur, px = seen[cur]; path.append(px)
                    path.reverse()
                    wit = {v: sum(((px >> i) & 1) << pos for pos, px in enumerate(path)) for i, v in enumerate(M.vars)}
                    return "different", (wit, len(path))
                if st2 not in seen:
                    seen[st2] = (st, x); nxt.append(st2)
                    if len(seen) > max_states:
                        return "unknown", "state space too large"
        frontier = nxt
    return "equal", None



# ================================================================ automaton over nested.py's normal forms

def saturated_basis(vectors, max_columns=400):
    """vectors: list of sparse integer vectors (dict key -> int).  Returns (basis, coeffs) with
    basis a list of sparse integer vectors spanning the SATURATION of the lattice generated by the
    input (all integer points of its rational span) and coeffs[i] a sparse dict j -> int with
    vectors[i] = sum_j coeffs[i][j] * basis[j].  Column reduction A = [L | 0] * W with W
    unimodular; the basis is the first rank(A) rows of W."""
    cols = sorted({m for v in vectors for m in v})
    if len(cols) > max_columns:
        raise TooLarge("too many distinct products")
    M = len(cols)
    A = [[v.get(m, 0) for m in cols] for v in vectors]
    W = [[int(i == j) for j in range(M)] for i in range(M)]
    piv = 0
    for i in range(len(A)):
        row = A[i]
        while True:
            nz = [b for b in range(piv, M) if row[b]]
            if len(nz) <= 1:
                break
            a = min(nz, key=lambda b: abs(row[b]))
            for b in nz:
                if b == a: continue
                t = row[b] // row[a]
                if t:
                    for r in A:
                        if r[a]: r[b] -= t * r[a]
                    Wa, Wb = W[a], W[b]
                    for j in range(M):
                        if Wb[j]: Wa[j] += t * Wb[j]
        if nz:
            a = nz[0]
            if a != piv:
                for r in A:
                    r[a], r[piv] = r[piv], r[a]
                W[a], W[piv] = W[piv], W[a]
            piv += 1
    basis = [{cols[j]: c for j, c in enumerate(W[i]) if c} for i in range(piv)]
    coeffs = [{j: c for j, c in enumerate(r[:piv]) if c} for r in A]
    return basis, coeffs


class NormalMachine:
    """carry automaton for "d == 0" given the atom definitions of a nested.Nested instance"""

    def __init__(self, N, d):
        self.N, self.d = N, d
        k0 = self.k0 = N.k0
        # cone of influence through the LINEAR parts (products are streams, their factors do not matter)
        cone = set()
        def visit(p):
            for m in p:
                if len(m) == 1:
                    W = m[0]
                    for a in range(W.bit_length()):
                        if (W >> a) & 1 and a not in cone:
                            cone.add(a)
                            if a >= k0: visit(N.defs[a - k0])
        visit(d)
        self.base_used = sorted(a for a in cone if a < k0)
        self.opaque_used = sorted(a for a in cone if a >= k0)
        self.polys = [N.defs[a - k0] for a in self.opaque_used] + [d]     # one adder each, d last
        nonlin = [{m: c for m, c in p.items() if len(m) > 1} for p in self.polys]
        idx = [i for i, v in enumerate(nonlin) if v]
        self.basis, co = saturated_basis([nonlin[i] for i in idx]) if idx else ([], [])
        self.stream_coeffs = [{} for _ in self.polys]
        for i, c in zip(idx, co):
            self.stream_coeffs[i] = c
        self.nstreams = len(self.basis)
        self.ninputs = len(self.base_used) + self.nstreams

    # ---- exact evaluation of the low K bits (used for the prefix and for witnesses)
    def exact_closure(self):
        """all atoms whose value is needed to evaluate d and the cone exactly"""
        N, k0 = self.N, self.k0
        need = set()
        def visit(p):
            for m in p:
                for W in m:
                    for a in range(W.bit_length()):
                        if (W >> a) & 1 and a not in need:
                            need.add(a)
                            if a >= k0: visit(N.defs[a - k0])
        visit(self.d)
        for p in self.polys: visit(p)
        return sorted(need)

    def prefix_states(self, K, closure):
        """Exhaust the low K bits of the variables.  Returns ("different", witness) if d is nonzero
        mod 2^K somewhere (exact, a genuine counterexample), else ("ok", set of carry states after K
        steps).  Sound: for a true input the first K bits of every stream are the bits computed here."""
        N, k0 = self.N, self.k0
        base = [a for a in closure if a < k0]
        opq = [a for a in closure if a >= k0]
        mask = (1 << K) - 1
        states = {}
        def ev_mono(m, val):
            t = 1
            for W in m:
                x = mask
                for a in range(W.bit_length()):
                    if (W >> a) & 1: x &= val[a]
                t = t * x & mask
            return t
        for code in range(1 << (K * len(base))):
            val = {a: (code >> (K * i)) & mask for i, a in enumerate(base)}
            for a in opq:
                val[a] = sum(c * ev_mono(m, val) for m, c in N.defs[a - k0].items()) & mask
            sv = [sum(c * ev_mono(m, val) for m, c in b.items()) & mask for b in self.basis]
            st = []
            for p, sc in zip(self.polys, self.stream_coeffs):
                tot = sum(c * ev_mono(m, val) for m, c in p.items() if len(m) <= 1)
                tot += sum(c * sv[j] for j, c in sc.items())
                st.append((tot & mask, tot >> K))
            low = st[-1][0]
            if low:
                width = (low & -low).bit_length()
                return "different", ({N.base[a]: val.get(a, 0) & ((1 << width) - 1) for a in range(k0)}, width)
            states.setdefault(tuple(c for _, c in st), code)
        return "ok", states

    # ---- bit-sliced simulation: every node bit is a truth table over the 2^ninputs input letters
    def prepare(self):
        m = self.ninputs
        size = 1 << m
        self.full = (1 << size) - 1
        pat = []
        for i in range(m):
            block = (1 << (1 << i)) - 1
            v = 0
            for start in range(1 << i, size, 2 << i):
                v |= block << start
            pat.append(v)
        self.pat = pat
        self.in_of = {a: pat[i] for i, a in enumerate(self.base_used)}
        self.plan = []                       # per adder: (const, [(coef, ('W', W) | ('S', j))], planes)
        for p, sc in zip(self.polys, self.stream_coeffs):
            terms = [(c, ('W', mo[0])) for mo, c in sorted(p.items()) if len(mo) == 1]
            terms += [(c, ('S', j)) for j, c in sorted(sc.items())]
            const = p.get((), 0)
            S = sum(abs(c) for c, _ in terms)
            planes = (max(abs(const), S) + S).bit_length() + 2
            self.plan.append((const, terms, planes))
        self.init = tuple(pl[0] for pl in self.plan)

    def step(self, state):
        """returns (truth table of the output bit of d, list of (successor state, input letter))"""
        full, k0 = self.full, self.k0
        bit = dict(self.in_of)
        andc = {}
        def and_of(W):
            v = andc.get(W)
            if v is None:
                v = full
                for a in range(W.bit_length()):
                    if (W >> a) & 1: v &= bit[a]
                andc[W] = v
            return v
        carries = []
        nb = len(self.base_used)
        for idx, (const, terms, P) in enumerate(self.plan):
            c0 = state[idx] & ((1 << P) - 1)
            acc = [full if (c0 >> t) & 1 else 0 for t in range(P)]
            for coef, (kind, ref) in terms:
                vec = and_of(ref) if kind == 'W' else self.pat[nb + ref]
                if not vec: continue
                c = coef & ((1 << P) - 1)
                carry = 0
                for t in range((c & -c).bit_length() - 1, P):
                    a = acc[t]
                    if (c >> t) & 1:
                        x = a ^ vec
                        acc[t] = x ^ carry
                        carry = (a & vec) | (carry & x)
                    else:
                        if not carry: continue
                        acc[t] = a ^ carry
                        carry = a & carry
            if idx < len(self.opaque_used):
                bit[self.opaque_used[idx]] = acc[0]
            carries.append(acc[1:])
        out = acc[0]
        groups = [full]
        for planes in carries:
            for v in planes:
                if v == 0 or v == full: continue
                new = []
                for g in groups:
                    a = g & v
                    if a and a != g:
                        new.append(a); new.append(g ^ a)
                    else:
                        new.append(g)
                groups = new
        succ = []
        for g in groups:
            x = (g & -g).bit_length() - 1
            st = []
            for planes in carries:
                c = 0
                for t, v in enumerate(planes):
                    if (v >> x) & 1: c |= 1 << t
                if c >> (len(planes) - 1): c -= 1 << len(planes)        # top plane is the sign
                st.append(c)
            succ.append((tuple(st), x))
        return out, succ

    def run(self, max_states=200000, max_inputs=12, prefix=0, max_prefix_bits=12):
        if self.ninputs > max_inputs:
            return "unknown", f"{self.ninputs} input streams"
        self.prepare()
        if prefix and self.nstreams:
            closure = self.exact_closure()
            if prefix * sum(1 for a in closure if a < self.k0) > max_prefix_bits:
                return "unknown", "prefix too large"
            verdict, info = self.prefix_states(prefix, closure)
            if verdict == "different":
                return verdict, info
            seen = {st: None for st in info}
        else:
            seen = {self.init: None}
        frontier = list(seen)
        nb = len(self.base_used)
        while frontier:
            nxt = []
            for st in frontier:
                out, succ = self.step(st)
                if out:
                    if self.nstreams:
                        return "unknown", "differs when the products of variables are treated as free inputs"
                    path = [(out & -out).bit_length() - 1]; cur = st
                    while seen[cur] is not None:
                        cur, px = seen[cur]; path.append(px)
                    path.reverse()
                    wit = {v: 0 for v in self.N.base}
                    for i, a in enumerate(self.base_used):
                        wit[self.N.base[a]] = sum(((px >> i) & 1) << pos for pos, px in enumerate(path))
                    return "different", (wit, len(path))
                for st2, x in succ:
                    if st2 not in seen:
                        seen[st2] = (st, x); nxt.append(st2)
                        if len(seen) > max_states:
                            return "unknown", "state space too large"
            frontier = nxt
        return "equal", None


def refute(N, d, tries=40, seed=0):
    """A genuine counterexample to d == 0 from exact evaluation over Z (Nested.exact) at random
    integers of growing size, or None.  If d evaluates to D != 0, then at width n = v_2(D) + 1 the
    two sides differ on the inputs reduced mod 2^n."""
    rng = random.Random(seed)
    best = None
    for t in range(tries):
        mag = (2, 3, 4, 6, 9, 16, 33)[t * 7 // tries]
        env = {v: rng.randrange(-(1 << mag), 1 << mag) for v in N.base}
        D = N.exact(env)[1](d)
        if D:
            n = (D & -D).bit_length()
            if best is None or n < best[1]:
                best = ({v: x & ((1 << n) - 1) for v, x in env.items()}, n)
            if t >= tries // 2:
                break
    return best


def linear_relations(N, variables, extra=10, seed=0):
    """Candidate Z-linear relations  sum_W r_W a_W + r_0 = 0  between the given AND-monomials: the
    rational null space of their exact values at random integer inputs (columns: constant first,
    then the variables; each returned relation is  den * a_F + (combination of earlier columns),
    F its own 'free' variable).  Candidates only - the caller must verify them."""
    rng = random.Random(seed)
    rows = []
    for t in range(len(variables) + extra):
        mag = (2, 4, 7, 12, 20)[t % 5]
        a_of, _ = N.exact({v: rng.randrange(-(1 << mag), 1 << mag) for v in N.base})
        rows.append([Fraction(1)] + [Fraction(a_of(W)) for W in variables])
    ncols = len(variables) + 1
    piv = []; r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        inv = 1 / rows[r][c]
        rows[r] = [x * inv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        piv.append(c); r += 1
    out = []
    for F in range(1, ncols):
        if F in piv: continue
        v = {0: Fraction(0)}
        for i, c in enumerate(piv):
            if rows[i][F]: v[c] = -rows[i][F]
        den = 1
        for x in v.values(): den = den * x.denominator // gcd(den, x.denominator)
        out.append((variables[F - 1], den, {(variables[c - 1] if c else None): int(x * den) for c, x in v.items() if x}))
    return out


def reduce_by_relations(N, d, max_states, max_inputs, max_prefix, max_variables=60):
    """Rewrite the remainder d, and the definitions of the opaque atoms it depends on, modulo
    automaton-verified linear relations between the AND-monomials that occur in them.

    A relation is only used after the automaton has proved it at every width (an 'equal' of
    check_remainder, which is sound also when product streams are present).  Substituting a
    proved relation into d gives d' with  D*d == d'  at every width for a nonzero integer D, and
    substituting it into a definition E_u gives another polynomial with the same value, which may
    replace E_u (done only when the result has integer coefficients).

    Returns (N', d', number of relations used); N' is a copy of N with the rewritten definitions."""
    k0 = N.k0
    seen = set()
    variables = set()
    def visit(p):
        for m in p:
            for W in m:
                variables.add(W)
                for a in range(k0, W.bit_length()):
                    if (W >> a) & 1 and a not in seen:
                        seen.add(a); visit(N.defs[a - k0])
    visit(d)
    variables = sorted(variables)
    if not variables or len(variables) > max_variables:
        return N, d, 0
    subst = {}
    for F, den, comb in linear_relations(N, variables):
        L = {(F,): den}
        for W, c in comb.items():
            L[(W,) if W else ()] = c
        verdict, _ = check_remainder(N, L, min(max_states, 20000), max_inputs, min(max_prefix, 2), closure=False)
        if verdict == "equal":
            subst[F] = (den, comb)                           # den * a_F = - sum comb
    if not subst:
        return N, d, 0
    def rewrite(p):
        """(integer polynomial q, positive integer D) with D * p == q modulo the relations"""
        out = {}
        for m, c in p.items():
            terms = {(): Fraction(c)}
            for W in m:
                if W in subst:
                    den, comb = subst[W]
                    factor = {((V,) if V else ()): Fraction(-x, den) for V, x in comb.items()}
                else:
                    factor = {(W,): Fraction(1)}
                new = {}
                for m1, c1 in terms.items():
                    for m2, c2 in factor.items():
                        mm = tuple(sorted(m1 + m2))
                        new[mm] = new.get(mm, 0) + c1 * c2
                terms = new
                if len(terms) > 20000:
                    raise TooLarge("reduction too large")
            for mm, cc in terms.items():
                out[mm] = out.get(mm, 0) + cc
        out = {m: c for m, c in out.items() if c}
        D = 1
        for c in out.values(): D = D * c.denominator // gcd(D, c.denominator)
        return {m: int(c * D) for m, c in out.items()}, D
    N2 = copy.copy(N)
    N2.defs = list(N.defs)
    for a in seen:
        q, D = rewrite(N.defs[a - k0])
        if D == 1:
            N2.defs[a - k0] = q
    return N2, rewrite(d)[0], len(subst)


def run_machine(N, d, max_states, max_inputs, max_prefix):
    M = NormalMachine(N, d)
    verdict, info = M.run(max_states, max_inputs)
    k = 1
    while verdict == "unknown" and M.nstreams and str(info).startswith("differs") and k <= max_prefix:
        v2, i2 = M.run(max_states, max_inputs, prefix=k)
        if v2 == "unknown" and not str(i2).startswith("differs"):
            break
        verdict, info = v2, i2
        k += 1
    return verdict, info


def check_remainder(N, d, max_states=200000, max_inputs=12, max_prefix=4, closure=True):
    """Is the remainder d (an N-form of the Nested instance N) zero at every width?
      1. the automaton with free product streams, then with exact prefixes K = 1 .. max_prefix for as
         long as the answer is "differs only under the abstraction of the products";
      2. exact evaluation at random integers: a nonzero value is a genuine counterexample;
      3. (closure) rewrite d and the atom definitions it depends on modulo automaton-verified linear
         relations between their AND-monomials, and run the automaton on what is left.
    "equal" and "different" are both certain; everything else is "unknown"."""
    if not d:
        return "equal", None
    try:
        verdict, info = run_machine(N, d, max_states, max_inputs, max_prefix)
    except TooLarge as err:
        verdict, info = "unknown", str(err)
    if verdict != "unknown":
        return verdict, info
    wit = refute(N, d)
    if wit is not None:
        return "different", wit
    if closure:
        try:
            N2, d2, used = reduce_by_relations(N, d, max_states, max_inputs, max_prefix)
            if used:
                if not d2:
                    return "equal", None
                v2, _ = run_machine(N2, d2, max_states, max_inputs, max_prefix)
                if v2 == "equal":
                    return "equal", None
        except TooLarge:
            pass
    return verdict, info


def check_normal(e1, e2, variables, max_states=200000, max_inputs=12, max_prefix=4):
    """nested.py's normal form, then the automaton on the remainder"""
    N = Nested(variables)
    d = N.difference(e1, e2)                 # ValueError on unsupported syntax / size caps
    return check_remainder(N, d, max_states, max_inputs, max_prefix)


def check(e1, e2, variables, max_states=200000, max_inputs=10, xor_linear=True):
    """xor_linear: first try xorlin.prove (XOR-sets + Goubin's affine rule, polynomial time); it only
    ever answers "equal", and only with a proof (see xorlin.py)."""
    if xor_linear:
        try:
            import xorlin
            if xorlin.prove(e1, e2):
                return "equal", None
        except (ValueError, RecursionError):
            pass
    try:
        verdict, info = check_normal(e1, e2, variables, max_states, max(max_inputs, 12))
    except ValueError as err:
        verdict, info = "unknown", str(err)
    if verdict != "unknown":
        return verdict, info
    v2, i2 = check_syntax(e1, e2, variables, max_states, max_inputs)
    return (v2, i2) if v2 != "unknown" else (verdict, info)


if __name__ == "__main__":
    V = ["x", "y", "z"]
    tests = [("(x+y)&z", "(y+x)&z"), ("((x+y)&z) + ((x+y)|z)", "x+y+z"), ("(x+y)&z", "x&z"),
             ("((x+y) ^ (x|y)) & 1", "0"), ("(x&1)+(x|1)", "x+1"), ("(x - y) ^ x", "(x + ~y + 1) ^ x"),
             ("((x^y)+2*(x&y)) << 3", "8*(x+y)"), ("(x*y + z) & x", "((x&y)*(x|y)+(x&~y)*(~x&y) + z) & x"),
             ("-(x ^ -x)", "(x | -x) << 1"), ("(x+y)>>1" if False else "((x+y)|(x-y)) & 1", "(x^y)&1")]
    for a, b in tests:
        print(f"{check(a, b, V)!s:60}  {a}   vs   {b}")
