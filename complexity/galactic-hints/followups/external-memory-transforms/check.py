#!/usr/bin/env python3
"""Finite checks for README.md (external-memory transforms with divisible records).

Run from the workspace root:
    .venv/bin/python -B complexity/galactic-hints/followups/external-memory-transforms/check.py

Nothing here verifies the cited preprints.  The script checks the finite and
arithmetical statements that the note itself adds:

  1. every invertible linear address map over F_2 is  L * S_rho * R  with L, R
     "one-pass" maps and S_rho one interchange of two address fields of width
     rho = cross-rank; rho cannot be made smaller in this form;
  2. the three-pass execution on an actual array, with block-level accounting;
  3. cross-rank of transposition, bit reversal and field rotation;
  4. (D F)^3 = |G|^3 * SWAP for G = Z_2^u (integers) and G = Z_s (mod p);
  5. the FFT digraph and the Benes network run in rounds of memory loads, every
     butterfly / switch having both operands inside one load;
  6. the recurrence behind the Walsh-Hadamard bound;
  7. Aggarwal-Vitter's count of outcomes, with and without indivisible records;
  8. the inequality "new bound <= 4 * (old log-ratio)^alpha" on a grid, and the
     parameter window in which moving records one at a time is beaten.
"""
import itertools
import math
import random

import numpy as np

RNG = random.Random(20261203)


# ----------------------------------------------------------------- F_2 algebra
def mul(*ms):
    out = ms[0]
    for m in ms[1:]:
        out = (out.astype(np.int64) @ m.astype(np.int64)) % 2
    return out.astype(np.uint8)


def eye(k):
    return np.eye(k, dtype=np.uint8)


def smith(m):
    """P, Q, r with P m Q = [[I_r, 0], [0, 0]] over F_2."""
    m = m.copy() % 2
    rows, cols = m.shape
    p, q = eye(rows), eye(cols)
    r = 0
    while r < min(rows, cols):
        nz = np.argwhere(m[r:, r:])
        if len(nz) == 0:
            break
        i, j = nz[0][0] + r, nz[0][1] + r
        m[[r, i]], p[[r, i]] = m[[i, r]], p[[i, r]]
        m[:, [r, j]], q[:, [r, j]] = m[:, [j, r]], q[:, [j, r]]
        for i2 in range(rows):
            if i2 != r and m[i2, r]:
                m[i2] ^= m[r]
                p[i2] ^= p[r]
        for j2 in range(cols):
            if j2 != r and m[r, j2]:
                m[:, j2] ^= m[:, r]
                q[:, j2] ^= q[:, r]
        r += 1
    return p, q, r


def rank(m):
    return smith(m)[2] if m.size else 0


def inv(m):
    k = m.shape[0]
    p, q, r = smith(m)
    assert r == k, "singular"
    return mul(q, p)


def blockdiag(a, b):
    out = np.zeros((a.shape[0] + b.shape[0], a.shape[1] + b.shape[1]), dtype=np.uint8)
    out[: a.shape[0], : a.shape[1]] = a
    out[a.shape[0]:, a.shape[1]:] = b
    return out


def random_invertible(n):
    while True:
        m = np.array([[RNG.getrandbits(1) for _ in range(n)] for _ in range(n)], dtype=np.uint8)
        if rank(m) == n:
            return m


# Address vectors list the n address bits most significant first.  The first
# ni = n - b coordinates are the block index, the last b are the offset in the
# block.  For y = A x the "cross block" is A[:ni, ni:]: offset bits of the
# source that reach the block index of the target.
def cross(a, b):
    ni = a.shape[0] - b
    return a[:ni, ni:]


def swap_matrix(n, b, rho):
    """Interchange the rho lowest index bits with the rho highest offset bits."""
    ni = n - b
    s = eye(n)
    for i in range(rho):
        u, v = ni - rho + i, ni + i
        s[[u, v]] = s[[v, u]]
    return s


def factor(a, b):
    """A = L S_rho R with cross(L) = cross(R) = 0 and rho = rank cross(A)."""
    n = a.shape[0]
    ni = n - b
    p0, r0, rho = smith(cross(a, b))
    # move the identity block from the first rho rows to the last rho index rows
    perm = list(range(rho, ni)) + list(range(rho))
    pi = np.zeros((ni, ni), dtype=np.uint8)
    for new, old in enumerate(perm):
        pi[new, old] = 1
    p = mul(pi, p0)
    a1 = mul(blockdiag(p, eye(b)), a, blockdiag(eye(ni), r0))
    qp = np.zeros((b, ni), dtype=np.uint8)
    qp[:rho] = a1[ni - rho: ni, :ni]
    shear = eye(n)
    shear[ni:, :ni] = qp
    a2 = mul(a1, shear)
    assert not a2[ni - rho: ni, :ni].any()
    top = a2[: ni - rho, :ni]
    # smith gives pr * top * pc = [I 0]; fold pr into the column map:
    # top * pc = pr^{-1} [I 0]  ->  top * pc * blockdiag(pr, I) = [I 0]
    pr, pc, rk = smith(top)
    assert rk == ni - rho
    pcol = mul(pc, blockdiag(pr, eye(rho))) if rho else mul(pc, pr)
    assert (mul(top, pcol) == np.hstack([eye(ni - rho), np.zeros((ni - rho, rho), dtype=np.uint8)])).all()
    a3 = mul(a2, blockdiag(pcol, eye(b)))
    s = swap_matrix(n, b, rho)
    lprime = mul(a3, s)
    left = mul(blockdiag(inv(p), eye(b)), lprime)
    right = mul(blockdiag(inv(pcol), eye(b)), shear, blockdiag(eye(ni), inv(r0)))
    return left, s, right, rho


def check_factorisation():
    count = 0

    def one(a, b):
        nonlocal count
        left, s, right, rho = factor(a, b)
        assert (mul(left, s, right) == a).all()
        assert not cross(left, b).any() and not cross(right, b).any()
        assert rho == rank(cross(a, b))
        count += 1

    # exhaustive for n = 3
    for bits in itertools.product((0, 1), repeat=9):
        a = np.array(bits, dtype=np.uint8).reshape(3, 3)
        if rank(a) == 3:
            for b in (1, 2):
                one(a, b)
    assert count == 168 * 2
    for n in (4, 5, 6, 8, 11, 14):
        for _ in range(60):
            one(random_invertible(n), RNG.randrange(1, n))
    # one-pass maps do not change the rank of the cross block, so no narrower
    # interchange can replace S_rho
    for _ in range(200):
        n = RNG.randrange(3, 10)
        b = RNG.randrange(1, n)
        ni = n - b

        def one_pass():
            m = blockdiag(random_invertible(ni), random_invertible(b))
            m[ni:, :ni] = np.array([[RNG.getrandbits(1) for _ in range(ni)] for _ in range(b)], dtype=np.uint8)
            return m

        k = RNG.randrange(0, min(b, ni) + 1)
        prod = mul(one_pass(), swap_matrix(n, b, k), one_pass())
        assert rank(cross(prod, b)) == k
    return count


# ------------------------------------------------- 2. execution on real blocks
def vec(x, n):
    return np.array([(x >> (n - 1 - i)) & 1 for i in range(n)], dtype=np.uint8)


def num(v):
    out = 0
    for bit in v:
        out = (out << 1) | int(bit)
    return out


def apply_map(a, c, n):
    """Table x -> A x xor c on n-bit addresses."""
    return [num((mul(a, vec(x, n).reshape(n, 1)).ravel() ^ c)) for x in range(1 << n)]


def check_execution():
    cases = 0
    for n, b in ((6, 2), (7, 3), (8, 4), (8, 2), (9, 6)):
        blk = 1 << b
        nblocks = 1 << (n - b)
        for _ in range(4):
            a = random_invertible(n)
            c = np.array([RNG.getrandbits(1) for _ in range(n)], dtype=np.uint8)
            left, s, right, rho = factor(a, b)
            data = list(range(1 << n))
            want = [None] * (1 << n)
            for x, y in enumerate(apply_map(a, c, n)):
                want[y] = data[x]
            ios = 0
            zero = np.zeros(n, dtype=np.uint8)
            # the complement vector c is applied with the last one-pass map
            for mat, comp, one_pass in ((right, zero, True), (s, zero, False), (left, c, True)):
                table = apply_map(mat, comp, n)
                new = [None] * (1 << n)
                if one_pass:
                    for k in range(nblocks):
                        src = range(k * blk, (k + 1) * blk)       # one read
                        targets = {table[x] >> b for x in src}
                        assert len(targets) == 1                  # one write
                        ios += 2
                for x in range(1 << n):
                    new[table[x]] = data[x]
                data = new
            assert data == want
            assert ios == 4 * nblocks
            cases += 1
    return cases


# ---------------------------------------------------------- 3. cross-ranks
def bit_permutation_matrix(n, target_of_source):
    """Address bit at significance j (0 = least) moves to target_of_source[j]."""
    a = np.zeros((n, n), dtype=np.uint8)
    for j, t in enumerate(target_of_source):
        a[n - 1 - t, n - 1 - j] = 1
    return a


def check_cross_ranks():
    cases = 0
    for r in range(1, 7):
        for c in range(1, 7):
            n = r + c
            # row-major 2^r x 2^c: address (t, d), d in the low c bits -> (d, t)
            tgt = [j + r for j in range(c)] + [j - c for j in range(c, n)]
            a = bit_permutation_matrix(n, tgt)
            for b in range(1, n):
                assert rank(cross(a, b)) == min(b, r, c, n - b)
                cases += 1
    for n in range(2, 13):
        rev = bit_permutation_matrix(n, [n - 1 - j for j in range(n)])
        for b in range(1, n):
            assert rank(cross(rev, b)) == min(b, n - b)
            cases += 1
            for k in range(1, n):
                rot = bit_permutation_matrix(n, [(j - k) % n for j in range(n)])
                assert rank(cross(rot, b)) == min(b, n - b, k, n - k)
                cases += 1
    return cases


# ----------------------------------------------- 4. three transforms = a swap
def check_swap_identity():
    cases = 0
    h = np.array([[1, 1], [1, -1]], dtype=object)
    for u in (1, 2, 3):
        size = 1 << (2 * u)
        w = np.array([[1]], dtype=object)
        for _ in range(2 * u):
            w = np.kron(w, h)
        mask = (1 << u) - 1
        d = np.zeros((size, size), dtype=object)
        swap = np.zeros((size, size), dtype=object)
        for x in range(size):
            t, dd = x >> u, x & mask
            d[x, x] = (-1) ** bin(t & dd).count("1")
            swap[(dd << u) | t, x] = 1
        dw = d.dot(w)
        assert (dw.dot(dw).dot(dw) == (8 ** u) * swap).all()
        cases += 1
    # cyclic groups, exactly, in a prime field containing an s-th root of unity
    for s in (2, 3, 4, 5, 6, 7, 8, 9, 12):
        p = next(q for q in range(s + 1, 10 ** 5, s) if all(q % f for f in range(2, int(q ** 0.5) + 1)))
        g = next(g for g in range(2, p)
                 if all(pow(g, (p - 1) // f, p) != 1 for f in range(2, p) if (p - 1) % f == 0))
        om = pow(g, (p - 1) // s, p)
        idx = [(t, dd) for t in range(s) for dd in range(s)]
        f = np.array([[pow(om, (t * t2 + dd * d2) % s, p) for (t2, d2) in idx] for (t, dd) in idx], dtype=np.int64)
        d = np.diag([pow(om, (t * dd) % s, p) for (t, dd) in idx]).astype(np.int64)
        swap = np.zeros((s * s, s * s), dtype=np.int64)
        for col, (t, dd) in enumerate(idx):
            swap[dd * s + t, col] = 1
        df = (d @ f) % p
        cube = (((df @ df) % p) @ df) % p
        assert (cube == (pow(s, 3, p) * swap) % p).all()
        cases += 1
    return cases


# ------------------------------------------------ 5. rounds of memory loads
def layout_for(bits_low, n):
    """Bit permutation putting the address bits in bits_low at the low positions."""
    rest = [j for j in range(n - 1, -1, -1) if j not in bits_low]
    order = sorted(bits_low) + rest[::-1]          # order[k] = wire bit stored at physical bit k
    return order


def phys_to_wire(pos, order):
    wire = 0
    for k, j in enumerate(order):
        wire |= ((pos >> k) & 1) << j
    return wire


def bpc_cross_rank(order_from, order_to, n, b):
    # physical bit k holds wire bit order[k]; the move sends physical bit k of
    # the old layout to the position of the same wire bit in the new layout
    pos_new = {j: k for k, j in enumerate(order_to)}
    a = bit_permutation_matrix(n, [pos_new[order_from[k]] for k in range(n)])
    return rank(cross(a, b))


def run_in_rounds(n, hh, b, stages, apply_stage):
    """stages: list of wire bits, one per stage.  Memory load = 2^hh records.

    Returns (number of rounds, largest cross-rank of a change of layout).
    apply_stage(stage_number, chunk_wires) must act inside one chunk.
    """
    order = list(range(n))
    rounds, worst, done = 0, 0, 0
    while done < len(stages):
        bits = []
        end = done
        while end < len(stages) and len(set(bits + [stages[end]])) <= hh:
            bits.append(stages[end])
            end += 1
        new_order = layout_for(set(bits), n)
        worst = max(worst, bpc_cross_rank(order, new_order, n, b))
        order = new_order
        width = len(set(bits))
        for start in range(0, 1 << n, 1 << width):
            chunk = [phys_to_wire(pos, order) for pos in range(start, start + (1 << width))]
            for st in range(done, end):
                apply_stage(st, chunk)
        done = end
        rounds += 1
    worst = max(worst, bpc_cross_rank(order, list(range(n)), n, b))
    return rounds, worst


def benes_route(perm):
    """Switch settings of a Benes network realising i -> perm[i].

    Stages act on bits m-1, ..., 1, 0, 1, ..., m-1.  Returns a list of arrays
    sw with sw[x] = 1 when the pair {x, x ^ bit} is exchanged at that stage.
    """
    size = len(perm)
    m = size.bit_length() - 1
    if m == 1:
        return [[perm[0], perm[0]]]
    top = size >> 1
    inv_perm = [0] * size
    for i, y in enumerate(perm):
        inv_perm[y] = i
    colour = [None] * size
    for start in range(size):
        i = start
        while colour[i] is None:
            colour[i] = 0
            j = i ^ top
            colour[j] = 1
            i = inv_perm[perm[j] ^ top]
    first = [0] * size
    last = [0] * size
    sub = [[0] * top, [0] * top]
    for i in range(size):
        c = colour[i]
        if (i >= top) != bool(c):
            first[i] = first[i ^ top] = 1
        y = perm[i]
        sub[c][i % top] = y % top
        if (y >= top) != bool(c):
            last[y] = last[y ^ top] = 1
    up, down = benes_route(sub[0]), benes_route(sub[1])
    middle = [u + d for u, d in zip(up, down)]
    return [first] + middle + [last]


def check_rounds():
    cases = 0
    # FFT digraph, with the Walsh-Hadamard transform as the function computed
    for n, hh, b in ((8, 3, 2), (9, 4, 3), (10, 3, 5), (10, 5, 2), (7, 7, 3)):
        x = [RNG.randrange(-50, 50) for _ in range(1 << n)]
        want = list(x)
        for j in range(n):
            for i in range(1 << n):
                if not i >> j & 1:
                    u, v = want[i], want[i | 1 << j]
                    want[i], want[i | 1 << j] = u + v, u - v
        val = list(x)

        def butterfly(st, chunk, val=val, stages=list(range(n))):
            j = stages[st]
            inside = set(chunk)
            for i in chunk:
                if not i >> j & 1:
                    assert (i | 1 << j) in inside          # both operands in memory
                    u, v = val[i], val[i | 1 << j]
                    val[i], val[i | 1 << j] = u + v, u - v

        rounds, worst = run_in_rounds(n, hh, b, list(range(n)), butterfly)
        assert val == want
        assert rounds == -(-n // hh)
        assert worst <= min(b, n - b)
        cases += 1
    # Benes network: every permutation by one fixed sequence of loads
    for n, hh, b in ((6, 2, 2), (7, 3, 3), (8, 4, 2), (8, 3, 5), (9, 4, 4)):
        stages = list(range(n - 1, 0, -1)) + [0] + list(range(1, n))
        shape = None
        for _ in range(3):
            perm = list(range(1 << n))
            RNG.shuffle(perm)
            sw = benes_route(perm)
            assert len(sw) == 2 * n - 1
            val = list(range(1 << n))

            def switch(st, chunk, val=val, sw=sw, stages=stages):
                j = stages[st]
                inside = set(chunk)
                for i in chunk:
                    if not i >> j & 1 and sw[st][i]:
                        assert (i | 1 << j) in inside
                        val[i], val[i | 1 << j] = val[i | 1 << j], val[i]

            got = run_in_rounds(n, hh, b, stages, switch)
            assert all(val[perm[i]] == i for i in range(1 << n))
            assert got[0] <= -(-(2 * n - 1) // hh) and got[1] <= min(b, n - b)
            assert shape in (None, got)       # the schedule does not depend on perm
            shape = got
            cases += 1
    return cases


# -------------------------------------------------------- 6. the recurrence
def check_recurrence():
    cases = 0
    for arity, theta, slack, r in ((8, 0.6, 0.9, 3), (64, 0.55, 0.97, 5), (1000, 0.51, 0.99, 10), (4, 0.75, 0.8, 1)):
        beta = slack * arity ** theta                    # volume multiplier < A^theta
        bound = (1 + beta) / (1 - beta / arity ** theta)
        for h in (1, 4, 20, 64):
            memo = {}

            def t(k):
                if k <= h:
                    return 1.0
                if k not in memo:
                    memo[k] = 1.0 + beta * t(max((k - r) // arity, 0))
                return memo[k]

            for k in itertools.chain(range(1, 3000), (10 ** e for e in range(4, 16))):
                assert t(k) <= bound * max(1.0, k / h) ** theta * (1 + 1e-12)
                cases += 1
    return cases


# ------------------------------------------------- 7. the count of outcomes
def lg_fact(x):
    return math.lgamma(x + 1) / math.log(2)


def lg_binom(m, k):
    return lg_fact(m) - lg_fact(k) - lg_fact(m - k)


def check_counting():
    rows = []
    for lg_n, lg_b, lg_m in ((20, 10, 11), (30, 15, 16), (40, 10, 11), (40, 20, 21), (30, 10, 20)):
        n, b, m = 2 ** lg_n, 2 ** lg_b, 2 ** lg_m
        w = lg_n                                         # bits per record
        # Aggarwal-Vitter (4.9): (B!)^(N/B) * binom(M, B)^T >= N!
        t_ind = (lg_fact(n) - (n / b) * lg_fact(b)) / lg_binom(m, b)
        # the same count when a block may hold any of 2^(B w) contents
        t_div = lg_fact(n) / (b * w)
        scan = n / b
        av = scan * math.log2(1 + n / b) / math.log2(1 + m / b)
        assert t_div <= scan                             # nothing beyond reading the input
        assert 0.2 * av <= t_ind <= 1.5 * av             # the indivisible count is the AV bound
        rows.append((lg_n, lg_b, lg_m, t_ind / scan, t_div / scan))
    return rows


# --------------------------------------------- 8. shapes of the new bounds
def walsh_factor(n, h, b, alpha):
    """Passes (cost / (N/B)) of the Walsh-Hadamard algorithm of section 4, constants dropped."""
    a = h - b
    if n <= h:
        return 1.0
    if n <= 2 * h:
        return 1.0 + (min(b, n - h) / a) ** alpha
    return (1.0 + (b / a) ** alpha) * (n / h) ** alpha


def check_shapes():
    cases = 0
    for alpha in (0.51, 0.6, 0.75, 0.99):
        for h in range(2, 40):
            for b in range(1, h):
                a = h - b
                for n in itertools.chain(range(h, 6 * h), (50 * h, 1000 * h)):
                    old = 1.0 + (n - b) / a                 # log(N/B) / log(M/B), plus the scan
                    new = walsh_factor(n, h, b, alpha)
                    assert new <= 4 * (1.0 + ((n - b) / a) ** alpha)
                    assert new <= 4 * old
                    # address maps: 1 + (rho/a)^alpha against 1 + rho/a
                    rho = min(b, n - b)
                    assert 1 + (rho / a) ** alpha <= 2 * (1 + rho / a)
                    cases += 1
    # window in which one record per transfer (N transfers) is no longer optimal:
    # M = 2B, B = log N.  AV's permuting bound is N; the sorting route costs
    # (N/B) * log N / (log M)^eps = N / (log 2B)^eps.
    eps = 0.49
    for lg_n in (2 ** 10, 2 ** 20, 2 ** 40):
        b_rec = lg_n                                      # B = log N records
        av = min(1.0, (lg_n - math.log2(b_rec)) / b_rec)  # units of N, log(M/B) = 1
        new = (1.0 / b_rec) * (1 + lg_n / (1 + math.log2(b_rec)) ** eps)
        assert av > 0.9 and new < av
        cases += 1
    return cases


def main():
    print("1. A = L S_rho R over F_2:", check_factorisation(), "matrices, plus 200 rank-invariance cases")
    print("2. three-pass execution on arrays:", check_execution(), "cases, 4 N/B transfers outside the interchange")
    print("3. cross-ranks (transpose, bit reversal, rotation):", check_cross_ranks(), "cases")
    print("4. (D F)^3 = |G|^3 SWAP:", check_swap_identity(), "groups")
    print("5. FFT digraph and Benes network in rounds:", check_rounds(), "runs")
    print("6. recurrence T(k) <= c + beta T(k/A):", check_recurrence(), "values")
    print("7. count of outcomes, transfers / (N/B):")
    for lg_n, lg_b, lg_m, ind, div in check_counting():
        print(f"     N=2^{lg_n} B=2^{lg_b} M=2^{lg_m}: indivisible {ind:7.2f}   divisible {div:5.2f}")
    print("8. shapes of the bounds:", check_shapes(), "parameter points")
    print("ALL PASS")


if __name__ == "__main__":
    main()
