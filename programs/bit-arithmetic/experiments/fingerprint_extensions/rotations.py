"""Exact probes for quadratic rotation-equivariant words; exercise pinned Ascon C round headers."""
import argparse
import ast
import ctypes
from itertools import combinations
import json
from math import comb
from pathlib import Path
import re
import statistics
import subprocess
from time import perf_counter
import z3

REV = "446347f21b209f3921c65ece70027c366cbe1693"
HERE = Path(__file__).resolve().parent
DEFAULT = HERE.parents[1] / "external/mba-extensions"


def probes(k, w, local=False):
    """Orbit representatives of empty, one-bit and two-bit supports."""
    yield (0,) * k
    for i in range(k):
        a = [0] * k
        a[i] = 1
        yield tuple(a)
        for j in range(i, k):
            if i == j:
                offsets = () if local else range(1, w//2 + 1)
            else:
                offsets = (0,) if local else range(w)
            for offset in offsets:
                pair = a.copy()
                pair[j] |= 1 << offset
                yield tuple(pair)


def coverage(k, w):
    pts = list(probes(k, w))
    mask = (1 << w)-1
    orbit = {tuple(((v<<r) | (v>>(w-r))) & mask for v in p) for p in pts for r in range(w)}
    assert len(orbit) == 1+k*w+comb(k*w,2)
    return [len(pts), len(orbit)]


def all_four_bit_functions():
    """Enumerate every equivariant quadratic unary map, given by its bit-zero polynomial."""
    w = 4
    monomials = [sum(1<<i for i in subset) for d in range(3) for subset in combinations(range(w),d)]
    rows = [sum(1<<i for i,m in enumerate(monomials) if x&m==m) for x in range(1<<w)]
    inputs = [x for x, in probes(1,w)]
    signatures = set()
    for coeffs in range(1<<len(monomials)):
        scalar = [(coeffs & row).bit_count() % 2 for row in rows]
        def word(x):
            return sum(scalar[((x>>i)|(x<<(w-i))) & 15]<<i for i in range(w))
        signatures.add(tuple(word(x) for x in inputs))
    assert len(signatures)==1<<len(monomials)
    return len(signatures)


def native(src, output):
    wrapper = r'''
#include <string.h>
#include "permutations.h"
void evaluate(const uint64_t *in, uint64_t *out, size_t n, uint8_t c) {
    for (size_t i = 0; i < n; ++i) {
        ascon_state_t s;
        memcpy(s.x, in + 5*i, sizeof(s.x));
        ROUND(&s, c);
        memcpy(out + 5*i, s.x, sizeof(s.x));
    }
}
'''
    subprocess.run(["cc","-std=c99","-O2","-fPIC","-shared","-I",src,"-x","c","-","-o",output],
                   input=wrapper,text=True,check=True)
    lib = ctypes.CDLL(str(output))
    word = ctypes.c_uint64
    fn = lib.evaluate
    fn.argtypes = [ctypes.POINTER(word), ctypes.POINTER(word), ctypes.c_size_t, ctypes.c_uint8]
    fn.restype = None
    return fn


def arguments(pts):
    flat = [v for p in pts for v in p]
    array = ctypes.c_uint64 * len(flat)
    return array(*flat), array(), len(pts)


def symbolic(src):
    # Fail closed on new statements, operators or a changed rotate definition.
    code = (src / "round.h").read_text()
    rotate = code if src.name == "ref" else (src/"word.h").read_text()
    assert re.search(r'ROR\(uint64_t x, int n\)\s*\{\s*return x >> n \| x << \(-n & 63\);\s*\}', rotate)
    body = re.search(r'void ROUND\(ascon_state_t\* s, uint8_t C\)\s*\{(.*?)\n\}', code, re.S)[1]
    body = re.sub(r'/\*.*?\*/', '', body, flags=re.S)
    stmts = [s.strip() for s in body.split(";") if s.strip()]
    assert stmts[:2] == ["ascon_state_t t", "s->x[2] ^= C"]
    assert stmts[-1] == 'printstate(" round output", s)'
    # Tuple components are the symbolic value, Boolean degree bound, and whether
    # each output bit still depends only on input bits from its own column.
    env = {f"s{i}": (z3.BitVec(f"x{i}",64),1,True) for i in range(5)}
    def expr(t):
        if isinstance(t, ast.Name): return env[t.id]
        if isinstance(t, ast.UnaryOp) and isinstance(t.op, ast.Invert):
            a,d,local = expr(t.operand)
            return ~a,d,local
        if isinstance(t, ast.Call) and isinstance(t.func, ast.Name) and t.func.id == "ROR":
            a,d,_ = expr(t.args[0])
            amt = t.args[1]
            if isinstance(amt,ast.Constant):
                n = amt.value
            else:
                assert isinstance(amt,ast.BinOp) and isinstance(amt.op,ast.Sub)
                n = amt.left.value - amt.right.value
            assert 0 < n < 64
            return z3.RotateRight(a,n),d,False
        assert isinstance(t,ast.BinOp)
        a,da,la = expr(t.left)
        b,db,lb = expr(t.right)
        if isinstance(t.op,ast.BitAnd):
            assert la and lb, "AND mixes rotated columns"
            return a & b, da+db, True
        assert isinstance(t.op,ast.BitXor)
        return a ^ b, max(da,db), la and lb

    for statement in stmts[2:-1]:
        s = re.sub(r'(s->|t\.)x\[(\d)\]',lambda m:m[1][0]+m[2],statement)
        name, op, rhs = re.fullmatch(r'([st][0-4]) (\^?=) (.+)', s).groups()
        if op == "^=": rhs = f"{name} ^ ({rhs})"
        env[name] = expr(ast.parse(rhs,mode="eval").body)
    outs = [env[f"s{i}"] for i in range(5)]
    assert all(d<=2 for _,d,_ in outs)
    return [e for e,_,_ in outs]


def schedule(src, kind):
    code = (src/"permutations.h").read_text()
    constants = dict(re.findall(r'^#define (RC[0-9ab]) (0x[0-9a-f]+)$',(src/"constants.h").read_text(),re.M))
    result = {}
    for n in (6,8,12):
        name = f"P{n}" + ("ROUNDS" if kind == "opt64" else "")
        body = re.search(r'void '+name+r'\(ascon_state_t\* s\)\s*\{(.*?)\}',code,re.S)[1]
        steps = [re.fullmatch(r'ROUND\(s, (\w+)\);', l.strip())[1] for l in body.strip().splitlines()]
        result[n] = [int(constants.get(c,c),16) for c in steps]
        assert len(steps)==n
    return result


def run(cache):
    src = cache / "ascon"
    if not src.exists():
        subprocess.run(["git","init","-q",src],check=True)
        subprocess.run(["git","-C",src,"fetch","--depth=1","https://github.com/ascon/ascon-c.git",REV],check=True)
        subprocess.run(["git","-C",src,"checkout","-q","--detach","FETCH_HEAD"],check=True)
    assert subprocess.check_output(["git","-C",src,"rev-parse","HEAD"],text=True).strip()==REV
    kinds = ["ref","opt64"]
    paths = [src/"crypto_aead/asconaead128"/k for k in kinds]
    schedules = [schedule(p,k) for k,p in zip(kinds,paths)]
    assert schedules[0] == schedules[1]
    funcs = [native(p,cache/(k+".so")) for k,p in zip(kinds,paths)]
    algebra = [symbolic(p) for p in paths]
    solver = z3.Solver()
    solver.set(timeout=10000)
    solver.add(z3.Or([a!=b for a,b in zip(*algebra)]))
    start = perf_counter()
    verdict = str(solver.check())
    solve_seconds = perf_counter()-start
    assert verdict == "unsat"

    timings = {}
    for local in (False,True):
        pts = list(probes(5,64,local))
        a,b = [arguments(pts) for _ in kinds]
        durations = []
        for _ in range(21):
            start = perf_counter()
            funcs[0](*a,0)
            funcs[1](*b,0)
            assert bytes(a[1])==bytes(b[1])
            durations.append(perf_counter()-start)
        timings[len(pts)] = dict(median_seconds=statistics.median(durations), repetitions=len(durations))
    pts = list(probes(5,64,True))
    base = arguments(pts)
    funcs[0](*base,0)
    for c in range(256):
        shifted = [(a,b,v^c,d,e) for a,b,v,d,e in pts]
        args = arguments(shifted)
        for f in funcs:
            f(*args,c)
            assert bytes(args[1])==bytes(base[1])
    # A cross-column quadratic escapes the local probes; a cubic escapes all degree-two probes.
    hidden = lambda p: p[0] & ((p[1] >> 1) | ((p[1] & 1)<<63))
    assert not any(map(hidden, pts))
    witness = next(p for p in probes(5,64) if hidden(p))
    cubic = lambda p: p[0]&p[1]&p[2]
    assert not any(map(cubic, probes(5,64))) and cubic((1,1,1,0,0)) == 1
    return dict(upstream=REV, orbit_checks={f"{k}x{w}":coverage(k,w) for k,w in [(1,8),(1,64),(2,64),(5,64)]},
                ascon_probes=timings, round_constants_checked=256, unrolled_schedules=schedules[0],
                bitvector_miter=dict(z3=z3.get_version_string(),result=verdict,seconds=solve_seconds),
                local_negative_control=witness, exhaustive_four_bit_functions=all_four_bit_functions())


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache",type=Path,default=DEFAULT)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    args.cache.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(run(args.cache.resolve()),indent=2)+"\n")

