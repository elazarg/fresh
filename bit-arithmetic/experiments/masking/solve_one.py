"""Run one SMT solver (Python API) on one SMT-LIB file; print 'result seconds'.
The caller enforces the wall-clock limit by killing this process.

    python -I solve_one.py z3|bitwuzla|cvc5 FILE
"""
import sys, time


def run(solver, path):
    t0 = time.perf_counter()
    if solver == "z3":
        import z3
        s = z3.Solver()
        s.add(z3.parse_smt2_file(path))
        r = str(s.check())
    elif solver == "bitwuzla":
        import bitwuzla, io, contextlib
        tm = bitwuzla.TermManager()
        opts = bitwuzla.Options()
        p = bitwuzla.Parser(tm, opts)
        p.parse(path, parse_only=True)
        bz = p.bitwuzla()
        r = str(bz.check_sat()).lower()
    elif solver == "cvc5":
        import cvc5
        tm = cvc5.TermManager()
        slv = cvc5.Solver(tm)
        slv.setOption("produce-models", "false")
        sm = cvc5.SymbolManager(tm)
        ip = cvc5.InputParser(slv, sm)
        ip.setFileInput(cvc5.InputLanguage.SMT_LIB_2_6, path)
        r = None
        while True:
            cmd = ip.nextCommand()
            if cmd.isNull(): break
            if "check-sat" in str(cmd):
                r = str(slv.checkSat()).lower(); continue
            cmd.invoke(slv, sm)
    else:
        raise SystemExit("unknown solver")
    return r, time.perf_counter() - t0


if __name__ == "__main__":
    r, dt = run(sys.argv[1], sys.argv[2])
    print(r, f"{dt:.3f}")
