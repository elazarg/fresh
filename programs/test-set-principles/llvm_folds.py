"""llvm_folds.py -- LLVM saturating-arithmetic and min/max folds, decided at every bit width.

Rules are transcribed by hand from llvm-project commit a64589166b566f3d5ce0b064664ee55341c0e67c
(files under external/llvm/, read only).  Symbolic constants (C, C0, C1, ...) are variables; a
constant computed by the fold (C1+C2 saturated, ~C, ...) is written as a term in them; side
conditions on constants are preconditions.  Refinement semantics: wherever the precondition holds
and the source is not poison, the target is not poison and equal.

For every rule:
  * fragment: U (Theorem W), S / K (Theorem O.3), U+ring (Proposition W+), or out (+ reasons);
  * U:  Theorem W bound w_W, exhaustive check at w_W (if <= 2^22 inputs), LRA decision on [0,1];
    S/K: exhaustive check at 2 bits (and 1 bit, which Theorem O does not cover);
    U+ring: LRA decision of the real identity (sufficient for all widths);
  * every rule: symbolic-width LIA decision (all h >= 1), then h in {2^0..2^63} if that fails,
    z3 bit-vector checks at widths 1..16, 24, 32, 48, 64, exhaustive at widths 1..6 (small n);
  * every counterexample is re-evaluated by direct evaluation (python ints) at its width.

Run:  ../../.venv/bin/python llvm_folds.py  > out/llvm_folds.out     (about 1-2 minutes)
"""
import itertools
import sys
import time
import json
import numpy as np
import z3
from foldcheck import (P, show, variables, classify, out_reasons, theorem_w_bound, exhaustive,
                       direct_check, bv_check, lia_check, lra_check, evn, bv_ops, lia_ops, _enc,
                       CMP)

CALLS = "InstCombineCalls.cpp"
SIMP = "InstructionSimplify.cpp"
ADDSUB = "InstCombineAddSub.cpp"
SEL = "InstCombineSelect.cpp"

RULES = []


def R(rid, src, lhs, rhs, pre=None, note=""):
    RULES.append(dict(id=rid, src=src, lhs=P(lhs), rhs=P(rhs), pre=P(pre) if pre else None, note=note))


# ---------------------------------------------------------------- InstSimplify
for m, sat, other in [("umax", "M1", "Z"), ("umin", "Z", "M1"), ("smax", "SMAX", "SMIN"), ("smin", "SMIN", "SMAX")]:
    R(f"simp.{m}.satpoint", f"{SIMP}:7199", f"{m}(x, {sat})", sat)
    R(f"simp.{m}.identity", f"{SIMP}:7205", f"{m}(x, {other})", "x")
for m, cmp in [("umax", "uge"), ("umin", "ule"), ("smax", "sge"), ("smin", "sle")]:
    R(f"simp.{m}.nestedconst", f"{SIMP}:7211", f"{m}({m}(x, C0), C1)", f"{m}(x, C0)", f"{cmp}(C0, C1)")
INV = {"umax": "umin", "umin": "umax", "smax": "smin", "smin": "smax"}
for m in INV:
    R(f"simp.{m}.shared.same", f"{SIMP}:6861", f"{m}({m}(x, y), x)", f"{m}(x, y)")
    R(f"simp.{m}.shared.inv", f"{SIMP}:6864", f"{m}({INV[m]}(x, y), x)", "x")
    for k in INV:   # m_c_MaxOrMin(X, Y) accepts any of the four flavours
        R(f"simp.{m}.shared2.same.{k}", f"{SIMP}:6859", f"{m}({m}(x, y), {k}(x, y))", f"{m}(x, y)")
        R(f"simp.{m}.shared2.inv.{k}", f"{SIMP}:6859", f"{m}({INV[m]}(x, y), {k}(x, y))", f"{k}(x, y)")
R("simp.uadds.max", f"{SIMP}:7303", "uadds(x, M1)", "M1")
R("simp.uadds.zero", f"{SIMP}:7314", "uadds(x, Z)", "x")
R("simp.sadds.zero", f"{SIMP}:7314", "sadds(x, Z)", "x")
R("simp.usubs.zero_lhs", f"{SIMP}:7324", "usubs(Z, x)", "Z")
R("simp.usubs.max_rhs", f"{SIMP}:7324", "usubs(x, M1)", "Z")
R("simp.usubs.self", f"{SIMP}:7329", "usubs(x, x)", "Z")
R("simp.ssubs.self", f"{SIMP}:7329", "ssubs(x, x)", "Z")
R("simp.usubs.zero", f"{SIMP}:7333", "usubs(x, Z)", "x")
R("simp.ssubs.zero", f"{SIMP}:7333", "ssubs(x, Z)", "x")

# ---------------------------------------------------------------- InstCombineCalls: saturating
R("calls.usubs.nuwsub", f"{CALLS}:3003", "usubs(subnuw(C, a), C1)", "usubs(usubs(C, C1), a)")
R("calls.usubs.nuwsub/subst", f"{CALLS}:3003", "usubs(usubs(C, umin(a, C)), C1)",
  "usubs(usubs(C, C1), umin(a, C))", note="precondition a <= C (nuw) eliminated by a := umin(a, C)")
R("calls.ssubs.to_sadds", f"{CALLS}:3018", "ssubs(x, C)", "sadds(x, neg(C))", "ne(C, SMIN)")
R("calls.ssubs.to_sadds/noprec", f"{CALLS}:3018", "ssubs(x, C)", "sadds(x, neg(C))",
  note="control: without the C != MIN guard")
R("calls.uadds.combine", f"{CALLS}:3027", "uadds(uadds(x, C2), C)", "uadds(x, uadds(C, C2))")
R("calls.usubs.combine", f"{CALLS}:3028", "usubs(usubs(x, C2), C)", "usubs(x, uadds(C, C2))")
SAME_SIGN = "lor(land(land(sge(C, Z), sge(C2, Z)), sge(add(C, C2), Z)), land(land(slt(C, Z), slt(C2, Z)), slt(add(C, C2), Z)))"
R("calls.sadds.combine", f"{CALLS}:3027", "sadds(sadds(x, C2), C)", "sadds(x, add(C, C2))", SAME_SIGN)
R("calls.ssubs.combine", f"{CALLS}:3028", "ssubs(ssubs(x, C2), C)", "ssubs(x, add(C, C2))", SAME_SIGN)
R("calls.sadds.combine/mixedsign", f"{CALLS}:3044", "sadds(sadds(x, C2), C)", "sadds(x, sadds(C, C2))",
  note="control: the case LLVM refuses (different signs), with the saturated constant")

# ---------------------------------------------------------------- InstCombineCalls: min/max
R("calls.smax.clamp_canon", f"{CALLS}:2331", "smax(smin(x, A), B)", "smin(smax(x, B), A)", "sgt(A, B)")
R("calls.umax.clamp_canon", f"{CALLS}:2332", "umax(umin(x, A), B)", "umin(umax(x, B), A)", "ugt(A, B)")
R("calls.umax.clamp_canon/subst", f"{CALLS}:2332", "umax(umin(x, A), umin(B, A))", "umin(umax(x, umin(B, A)), A)",
  note="precondition B <= A eliminated by B := umin(B, A) (covers B < A)")
R("calls.smax.clamp_canon/subst", f"{CALLS}:2331", "smax(smin(x, A), smin(B, A))", "smin(smax(x, smin(B, A)), A)",
  note="precondition B <= A eliminated by B := smin(B, A)")
R("calls.smax.negnsw", f"{CALLS}:2384", "smax(negnsw(x), negnsw(y))", "negnsw(smin(x, y))")
R("calls.smin.negnsw", f"{CALLS}:2385", "smin(negnsw(x), negnsw(y))", "negnsw(smax(x, y))")
R("calls.smax.negnsw/subst", f"{CALLS}:2384", "smax(neg(smax(x, SMIN1)), neg(smax(y, SMIN1)))",
  "neg(smin(smax(x, SMIN1), smax(y, SMIN1)))", note="nsw (x, y != MIN) eliminated by x := smax(x, MIN+1)")
R("calls.smax.neg/nonsw", f"{CALLS}:2384", "smax(neg(x), neg(y))", "neg(smin(x, y))",
  note="control: without nsw")
for m in INV:
    R(f"calls.{m}.not_not", f"{CALLS}:2441", f"{m}(bnot(a), bnot(y))", f"bnot({INV[m]}(a, y))")
    R(f"calls.{m}.not_const", f"{CALLS}:2442", f"{m}(bnot(a), C)", f"bnot({INV[m]}(a, bnot(C)))")
    R(f"calls.{m}.not_tree", f"{CALLS}:2443", f"{m}(bnot(a), {m}(bnot(y), bnot(z)))",
      f"bnot({INV[m]}(a, {INV[m]}(y, z)))")
R("calls.smax.negabs", f"{CALLS}:2470", "smax(x, neg(x))", "abs(x)")
R("calls.smin.negabs", f"{CALLS}:2471", "smin(x, neg(x))", "neg(abs(x))")
R("calls.umax.negabs", f"{CALLS}:2472", "umax(x, neg(x))", "neg(abs(x))")
R("calls.umin.negabs", f"{CALLS}:2473", "umin(x, neg(x))", "abs(x)")
R("calls.smax.negabs.nsw", f"{CALLS}:2470", "smax(x, negnsw(x))", "absp(x)")
R("calls.smin.negabs.nsw", f"{CALLS}:2471", "smin(x, negnsw(x))", "negnsw(absp(x))")
R("calls.umax.negabs.nsw", f"{CALLS}:2472", "umax(x, negnsw(x))", "negnsw(absp(x))")
R("calls.umin.negabs.nsw", f"{CALLS}:2473", "umin(x, negnsw(x))", "absp(x)")
R("calls.abs.neg", f"{CALLS}:2186", "abs(neg(x))", "abs(x)")
R("calls.abs.negnsw", f"{CALLS}:2186", "abs(negnsw(x))", "absp(x)")
R("calls.absp.neg", f"{CALLS}:2186", "absp(neg(x))", "absp(x)")
R("calls.umin.one", f"{CALLS}:2243", "umin(x, ONE)", "zext(ne(x, Z))")
for m, cmpi in [("smax", "sgt"), ("umax", "ugt")]:
    R(f"calls.{m}.clamp_two", f"{CALLS}:1395", f"{m}({INV[m]}(x, add(C, ONE)), C)", f"sel({cmpi}(x, C), add(C, ONE), C)")
for m, cmpi in [("smin", "slt"), ("umin", "ult")]:
    R(f"calls.{m}.clamp_two", f"{CALLS}:1396", f"{m}({INV[m]}(x, C), add(C, ONE))", f"sel({cmpi}(x, add(C, ONE)), C, add(C, ONE))")
for m in INV:
    R(f"calls.{m}.reassoc_const", f"{CALLS}:1419", f"{m}({m}(x, C0), C1)", f"{m}(x, {m}(C0, C1))")
    R(f"calls.{m}.reassoc_operand", f"{CALLS}:1459", f"{m}({m}(x, C), y)", f"{m}({m}(x, y), C)")
R("calls.umax_smax.reassoc_const", f"{CALLS}:1421", "umax(smax(x, C0), C1)", "smax(x, umax(C0, C1))",
  "land(sge(C0, Z), sge(C1, Z))")
R("calls.smin_umin.reassoc_const", f"{CALLS}:1422", "smin(umin(x, C0), C1)", "umin(x, smin(C0, C1))",
  "land(sge(C0, Z), sge(C1, Z))")
R("calls.umax_smax.reassoc_const/noprec", f"{CALLS}:1421", "umax(smax(x, C0), C1)", "smax(x, umax(C0, C1))",
  note="control: without the non-negativity guard")
for m in INV:
    for i, (l, r) in enumerate([(f"{m}({m}(a, b), {m}(c, a))", f"{m}({m}(c, a), b)"),
                                (f"{m}({m}(a, b), {m}(a, d))", f"{m}({m}(a, d), b)"),
                                (f"{m}({m}(a, b), {m}(c, b))", f"{m}({m}(c, b), a)"),
                                (f"{m}({m}(a, b), {m}(b, d))", f"{m}({m}(b, d), a)")]):
        R(f"calls.{m}.factorize{i + 1}", f"{CALLS}:1490", l, r)
for m, fl in [("umax", "nuw"), ("umin", "nuw"), ("smax", "nsw"), ("smin", "nsw")]:
    cmpi = "uge" if fl == "nuw" else "sge"
    R(f"calls.{m}.move_add", f"{CALLS}:1293", f"{m}(add{fl}(x, C0), C1)", f"add{fl}({m}(x, sub(C1, C0)), C0)",
      # no overflow in C1 - C0 (asserted in the code: InstSimplify removes the other case)
      f"{cmpi}(C1, C0)" if fl == "nuw" else "lnot(lor(land(land(sge(C1, Z), slt(C0, Z)), slt(sub(C1, C0), Z)), land(land(slt(C1, Z), sge(C0, Z)), sge(sub(C1, C0), Z))))")
    R(f"calls.{m}.distrib_add", f"{CALLS}:1830", f"{m}(add{fl}(a, b), add{fl}(a, d))", f"add{fl}(a, {m}(b, d))")
    R(f"calls.{m}.distrib_sub", f"{CALLS}:1843", f"{m}(sub{fl}(a, b), sub{fl}(c, b))", f"sub{fl}({m}(a, c), b)")
R("calls.umax.distrib_add/noflag", f"{CALLS}:1830", "umax(add(a, b), add(a, d))", "add(a, umax(b, d))",
  note="control: without nuw")

# ---------------------------------------------------------------- InstCombineAddSub
R("addsub.umax_minus_C", f"{ADDSUB}:986", "add(umax(x, C), neg(C))", "usubs(x, C)")
R("addsub.uadds_minus_C", f"{ADDSUB}:991", "add(uadds(x, C), neg(C))", "umin(x, bnot(C))")
R("addsub.to_uadds", f"{ADDSUB}:1258", "add(umin(x, bnot(y)), y)", "uadds(x, y)")
R("addsub.usubs_plus", f"{ADDSUB}:1983", "add(usubs(a, b), b)", "umax(a, b)")
for m in INV:
    R(f"addsub.sum_minus_{m}", f"{ADDSUB}:2380", f"sub(add(x, y), {m}(x, y))", f"{INV[m]}(x, y)")
R("addsub.sum_minus_umin_yz", f"{ADDSUB}:2391", "sub(add(x, y), umin(y, z))", "add(x, usubs(y, z))")
R("addsub.sum_minus_umin_zy", f"{ADDSUB}:2392", "sub(add(x, z), umin(y, z))", "add(x, usubs(z, y))")
R("addsub.sub_smin_nsw", f"{ADDSUB}:2405", "sub(a, smin(subnsw(a, z), Z))", "smax(a, z)")
R("addsub.sub_smax_nsw", f"{ADDSUB}:2406", "sub(a, smax(subnsw(a, z), Z))", "smin(a, z)")
R("addsub.x_minus_usubs", f"{ADDSUB}:3019", "sub(x, usubs(x, y))", "umin(x, y)")
R("addsub.umax_minus", f"{ADDSUB}:3025", "sub(umax(x, y), y)", "usubs(x, y)")
R("addsub.minus_umin", f"{ADDSUB}:3032", "sub(a, umin(x, a))", "usubs(a, x)")
R("addsub.minus_umax", f"{ADDSUB}:3037", "sub(a, umax(x, a))", "neg(usubs(x, a))")
R("addsub.umin_minus", f"{ADDSUB}:3043", "sub(umin(x, b), b)", "neg(usubs(b, x))")

# ---------------------------------------------------------------- InstCombineSelect
R("sel.usubs", f"{SEL}:1192", "sel(ugt(a, b), sub(a, b), Z)", "usubs(a, b)")
R("sel.usubs.neg", f"{SEL}:1193", "sel(ugt(a, b), sub(b, a), Z)", "neg(usubs(a, b))")
R("sel.usubs.uge", f"{SEL}:1192", "sel(uge(a, b), sub(a, b), Z)", "usubs(a, b)")
R("sel.usubs.one", f"{SEL}:1171", "sel(ne(a, Z), add(a, M1), Z)", "usubs(a, ONE)")
R("sel.ssubs.negmin", f"{SEL}:1234", "sel(eq(a, SMIN), SMAX, sub(Z, a))", "ssubs(Z, a)")
R("sel.uadds.one", f"{SEL}:1283", "sel(eq(a, M1), M1, add(a, ONE))", "uadds(a, ONE)")
R("sel.uadds.ugt_notC", f"{SEL}:1296", "sel(ugt(x, bnot(C)), M1, add(x, C))", "uadds(x, C)")
R("sel.uadds.uge_notC", f"{SEL}:1297", "sel(uge(x, bnot(C)), M1, add(x, C))", "uadds(x, C)")
R("sel.uadds.ugt_notC_m1", f"{SEL}:1307", "sel(ugt(x, sub(bnot(C), ONE)), M1, add(x, C))", "uadds(x, C)", "ne(C, M1)")
R("sel.uadds.ugt_notC_m1/noprec", f"{SEL}:1303", "sel(ugt(x, sub(bnot(C), ONE)), M1, add(x, C))", "uadds(x, C)",
  note="control: C = -1 is excluded in the code ('Negative one does not work here')")
R("sel.uadds.uge_negC", f"{SEL}:1317", "sel(uge(x, neg(C)), M1, add(x, C))", "uadds(x, C)", "ne(C, Z)")
R("sel.uadds.uge_negC/noprec", f"{SEL}:1312", "sel(uge(x, neg(C)), M1, add(x, C))", "uadds(x, C)",
  note="control: C = 0 is excluded in the code ('Zero does not work here')")
R("sel.uadds.notx_ult", f"{SEL}:1335", "sel(ult(bnot(x), y), M1, add(x, y))", "uadds(x, y)")
R("sel.uadds.notx_ule", f"{SEL}:1335", "sel(ule(bnot(x), y), M1, add(x, y))", "uadds(x, y)")
R("sel.uadds.not_in_sum", f"{SEL}:1344", "sel(ult(x, y), M1, add(bnot(x), y))", "uadds(bnot(x), y)")
R("sel.uadds.wrapcheck", f"{SEL}:1355", "sel(ult(add(x, y), x), M1, add(x, y))", "uadds(x, y)")
R("sel.uadds.wrapcheck/ule", f"{SEL}:1352", "sel(ule(add(x, y), x), M1, add(x, y))", "uadds(x, y)",
  note="control: 'only valid for strict comparison'")
R("sel.sadds.max_one", f"{SEL}:1388", "sel(eq(a, SMAX), SMAX, add(a, ONE))", "sadds(a, ONE)")
R("sel.sadds.min_mone", f"{SEL}:1394", "sel(eq(a, SMIN), SMIN, add(a, M1))", "sadds(a, M1)")
R("sel.sadds.thresh", f"{SEL}:1405", "sel(sgt(x, sub(SMAX, C)), SMAX, add(x, C))", "sadds(x, C)", "sgt(C, Z)")
R("sel.sadds.thresh_m1", f"{SEL}:1405", "sel(sgt(x, sub(sub(SMAX, C), ONE)), SMAX, add(x, C))", "sadds(x, C)", "sgt(C, Z)")
R("sel.sadds.thresh_neg", f"{SEL}:1428", "sel(slt(x, sub(SMIN, C)), SMIN, add(x, C))", "sadds(x, C)", "slt(C, Z)")
R("sel.sadds.thresh_neg_p1", f"{SEL}:1428", "sel(slt(x, add(sub(SMIN, C), ONE)), SMIN, add(x, C))", "sadds(x, C)", "slt(C, Z)")
R("sel.sadds.thresh/noprec", f"{SEL}:1405", "sel(sgt(x, sub(SMAX, C)), SMAX, add(x, C))", "sadds(x, C)",
  note="control: without C > 0")
R("sel.sadds.var_max_slt", f"{SEL}:1463", "sel(slt(subnsw(SMAX, x), y), SMAX, add(x, y))", "sadds(x, y)")
R("sel.sadds.var_max_sle", f"{SEL}:1463", "sel(sle(subnsw(SMAX, x), y), SMAX, add(x, y))", "sadds(x, y)")
R("sel.sadds.var_min_sgt", f"{SEL}:1470", "sel(sgt(subnsw(SMIN, x), y), SMIN, add(x, y))", "sadds(x, y)")
R("sel.sadds.var_min_sge", f"{SEL}:1470", "sel(sge(subnsw(SMIN, x), y), SMIN, add(x, y))", "sadds(x, y)")
R("sel.sadds.var_max/nonsw", f"{SEL}:1463", "sel(slt(sub(SMAX, x), y), SMAX, add(x, y))", "sadds(x, y)",
  note="control: without nsw on INT_MAX - X")

BV_WIDTHS = list(range(1, 17)) + [24, 32, 48, 64]


def self_test():
    """Per-operation agreement of the three concrete semantics at widths 1..4 on all inputs."""
    ops1 = ["bnot", "neg", "negnsw", "abs", "absp"]
    ops2 = ["uadds", "usubs", "sadds", "ssubs", "umin", "umax", "smin", "smax", "add", "sub", "addnuw",
            "addnsw", "subnuw", "subnsw"] + sorted(CMP)
    consts = ["Z", "ONE", "M1", "SMIN", "SMAX", "SMIN1"]
    exprs = [P(f"{o}(x)") for o in ops1] + [P(f"{o}(x, y)") for o in ops2] + [P(c) for c in consts] + \
            [P("sel(ult(x, y), x, y)"), P("zext(slt(x, y))"), P("sel(ult(x, y), negnsw(x), y)")]
    bad = 0
    count = 0
    for w in range(1, 5):
        hh = z3.IntVal(1 << (w - 1))
        for e in exprs:
            for x, y in itertools.product(range(1 << w), repeat=2):
                v, p = evn(e, {"x": x, "y": y}, w)
                bv, bp = _enc(e, {"x": z3.BitVecVal(x, w), "y": z3.BitVecVal(y, w)}, bv_ops(w))
                lv, lp = _enc(e, {"x": z3.IntVal(x), "y": z3.IntVal(y)}, lia_ops(hh))
                bv, bp, lv, lp = (z3.simplify(t) for t in (bv, bp, lv, lp))
                tobool = lambda t: z3.is_true(t)
                pb, pl = tobool(bp), tobool(lp)
                if z3.is_bool(bv):
                    vb, vl = int(z3.is_true(bv)), int(z3.is_true(lv))
                else:
                    vb, vl = bv.as_long(), lv.as_long()
                vv = int(v)
                count += 1
                if bool(p) != pb or bool(p) != pl or (not p and not (vv == vb == vl)):
                    bad += 1
                    if bad < 5:
                        print("  MISMATCH", show(e), w, x, y, (vv, bool(p)), (vb, pb), (vl, pl))
    print(f"self-test: {count} (operation, width, input) triples, evn = bv = lia on all: {bad == 0} ({bad} mismatches)")
    return bad == 0


def analyse(rule, quiet=False):
    lhs, rhs, pre = rule["lhs"], rule["rhs"], rule["pre"]
    res = dict(id=rule["id"], src=rule["src"], lhs=show(lhs), rhs=show(rhs),
               pre=show(pre) if pre is not None else "", note=rule["note"])
    frag = classify(lhs, rhs, pre)
    res["frag"] = frag
    res["reasons"] = out_reasons(lhs, rhs, pre) if frag == "out" else []
    n = len(variables(lhs, rhs, pre))
    res["n"] = n
    # theorem-based decision
    if frag == "U":
        n_, L, q, wW = theorem_w_bound(lhs, rhs)
        res.update(L=L, q=q, wW=wW)
        ex = exhaustive(lhs, rhs, None, wW)
        res["thm_exh"] = None if ex is None else ex[0]
        res["thm_lra"] = lra_check(lhs, rhs)[0]
    elif frag in ("S", "K"):
        e2 = exhaustive(lhs, rhs, None, 2)
        e1 = exhaustive(lhs, rhs, None, 1)
        res["thm_2bit"] = e2[0]
        res["w1"] = e1[0]
    elif frag == "U+ring":
        res["thm_lra"] = lra_check(lhs, rhs)[0]
    # symbolic width
    ok, cex = lia_check(lhs, rhs, pre)
    res["lia_all_h"] = ok
    res["lia_cex"] = cex
    if ok is False:
        ok2, cex2 = lia_check(lhs, rhs, pre, hset=[1 << k for k in range(64)])
        res["lia_pow2"] = ok2
        res["lia_pow2_cex"] = cex2
        res["lia_from_w2"] = lia_check(lhs, rhs, pre, hmin=2)[0]
    # bit-vector and exhaustive per width
    fails = []
    cexs = {}
    for w in BV_WIDTHS:
        ex = exhaustive(lhs, rhs, pre, w, limit=1 << 18) if w <= 6 else None
        okb, cb = bv_check(lhs, rhs, pre, w)
        if ex is not None and okb is not None and ex[0] != okb:
            res.setdefault("disagree", []).append(w)
        if okb is False:
            fails.append(w)
            cexs[w] = cb
        elif okb is None:
            res.setdefault("bv_unknown", []).append(w)
    res["fail_widths"] = fails
    # direct re-evaluation of every counterexample found
    direct = {}
    for w, c in cexs.items():
        direct[w] = direct_check(lhs, rhs, pre, w, c)
    if res.get("lia_pow2") is False:
        c = dict(res["lia_pow2_cex"])
        h = c.pop("h__")
        w = h.bit_length()
        direct[f"lia@{w}"] = direct_check(lhs, rhs, pre, w, c)
    res["cex"] = {str(k): v for k, v in cexs.items()}
    res["direct_confirms"] = direct
    # consistency: all-width verdicts must match BV verdicts
    res["consistent"] = (ok is not True or not fails) and \
                        (res.get("thm_exh") in (None, ok if ok is not None else res.get("thm_exh"))) and \
                        (frag not in ("S", "K") or res["thm_2bit"] == (not any(w >= 2 for w in fails))) and \
                        (frag != "U" or res["thm_lra"] == ok) and \
                        all(direct.values()) and "disagree" not in res
    return res


def verdict(r):
    if r["lia_all_h"] is True:
        return "ALL widths"
    f = r["fail_widths"]
    if r.get("lia_from_w2") is True:
        return "fails at width 1 only; ALL widths >= 2 (symbolic h >= 2)"
    if r.get("lia_pow2") is True:
        return "all widths 1..64; fails only at non-power-of-two caps"
    if not f:
        return "?"
    fs = sorted(f)
    if fs == BV_WIDTHS:
        return "fails at every width tested"
    held = [w for w in BV_WIDTHS if w not in fs]
    if all(w < min(held) for w in fs):
        return f"fails at widths {fs}, holds from width {min(held)} on (tested to 64)"
    return f"fails at widths {fs}"


def main():
    t0 = time.time()
    good = self_test()
    print(f"\n{len(RULES)} rules\n")
    results = []
    for rule in RULES:
        r = analyse(rule)
        results.append(r)
        extra = ""
        if r["frag"] == "U":
            extra = f" n={r['n']} L={r['L']} q={r['q']} w_W={r['wW']} exh@w_W={r['thm_exh']} lra={r['thm_lra']}"
        elif r["frag"] in ("S", "K"):
            extra = f" 2bit={r['thm_2bit']} 1bit={r['w1']}"
        elif r["frag"] == "U+ring":
            extra = f" lra(real identity)={r['thm_lra']}"
        else:
            extra = " [" + "; ".join(r["reasons"]) + "]"
        print(f"{r['id']:<40} {r['frag']:<7} {verdict(r):<45}{extra}  consistent={r['consistent']}")
        print(f"    {r['lhs']}  -->  {r['rhs']}" + (f"   if {r['pre']}" if r["pre"] else ""))
        if r["fail_widths"]:
            w = min(r["fail_widths"])
            print(f"    counterexample at width {w}: {r['cex'][str(w)]}; direct evaluation confirms: {r['direct_confirms']}")
        if r["lia_all_h"] is False and r.get("lia_pow2") is True:
            print(f"    LIA counterexample at non-machine cap: {r['lia_cex']}")
        if r.get("bv_unknown"):
            print(f"    bit-vector timeouts at widths {r['bv_unknown']}")
    with open("out/llvm_folds.json", "w") as f:
        json.dump(results, f, indent=1, default=str)
    print(f"\nall rules consistent across engines: {all(r['consistent'] for r in results)}; self-test {good}")
    print(f"time {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
