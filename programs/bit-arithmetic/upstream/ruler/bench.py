"""Build and compare Ruler on a pinned checkout; all regenerable files go in --cache."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
CACHE = HERE.parents[1] / "external/ruler-bench"
URL = "https://github.com/uwplse/ruler.git"
REV = "7ed456de94df26fdddc0c15417a987d101dc57b5"
WORKLOADS = ("bv4-stock", "bv32-stock", "bv64-mba", "bv64-shifts")
FIELDS = ("workload", "round", "backend", "seconds", "rules", "rule_sha256",
          "z3_valid", "z3_invalid", "z3_unknown", "exact_valid", "exact_invalid")


def run(*args, **kwargs):
    return subprocess.run(args, check=True, **kwargs)


def replace_once(path, before, after):
    text = path.read_text()
    if text.count(before) != 1:
        raise ValueError(f"Unexpected source at {path}: {before!r}")
    path.write_text(text.replace(before, after))


def build(cache, backend, env):
    checkout = cache / "source"
    if not checkout.exists():
        run("git", "init", "-q", checkout)
    rev = subprocess.run(["git", "-C", checkout, "cat-file", "-e", REV],
                         stderr=subprocess.DEVNULL).returncode
    if rev:
        run("git", "-C", checkout, "fetch", "--depth=1", URL, REV)
    target = cache / ("target-" + backend)
    env = dict(env, CARGO_TARGET_DIR=str(target))
    with tempfile.TemporaryDirectory(dir=cache, prefix=backend + "-") as tmp:
        src = Path(tmp)
        archive = subprocess.check_output(["git", "-C", checkout, "archive", REV])
        run("tar", "-x", "-C", src, input=archive)
        if backend != "z3":
            run("patch", "--batch", "--fuzz=0", "-p1", "-i", str(HERE / "ruler.patch"), cwd=src)
        shutil.copyfile(HERE / "Cargo.lock", src / "Cargo.lock")
        # Use the installed Z3 for both variants. Bundling Z3 would dominate disk usage.
        replace_once(src / "Cargo.toml", 'z3 = {version = "0.12.1", features = ["static-link-z3"]}',
                     'z3 = "0.12.1"')
        (src / "examples").mkdir(exist_ok=True)
        shutil.copyfile(HERE / "bench.rs", src / "examples/ruler_bench.rs")
        with (src / "src/lib.rs").open("a") as out:
            out.write("\npub static BENCH_COUNTS: [std::sync::atomic::AtomicUsize; 5] = "
                      "[const {std::sync::atomic::AtomicUsize::new(0)}; 5];\n")
            out.write("pub static BENCH_LINEAR: std::sync::atomic::AtomicBool = std::sync::atomic::AtomicBool::new(false);\n")
            out.write("pub static BENCH_PROVE: std::sync::atomic::AtomicBool = std::sync::atomic::AtomicBool::new(true);\n")
        bv = src / "src/bv.rs"
        for i, verdict in enumerate(("Invalid", "Valid", "Unknown")):
            tag = ("Sat", "Unsat", "Unknown")[i]
            index = (1, 0, 2)[i]
            old = f"SatResult::{tag} => ValidationResult::{verdict}"
            replace_once(bv, old, f"SatResult::{tag} => {{ $crate::BENCH_COUNTS[{index}]"
                         f".fetch_add(1, std::sync::atomic::Ordering::Relaxed); ValidationResult::{verdict} }}")
        if backend != "z3":
            replace_once(bv, "let points = &Self::MBA_POINTS", """
                if d > 1 && $crate::BENCH_LINEAR.load(std::sync::atomic::Ordering::Relaxed) {
                    return None;
                }
                let points = &Self::MBA_POINTS""")
            replace_once(bv, "return if equal {", """
                        $crate::BENCH_COUNTS[if equal { 3 } else { 4 }]
                            .fetch_add(1, std::sync::atomic::Ordering::Relaxed);
                        return if equal {""")
        if backend == "discovery":
            # A separate untimed run logs degree coverage with stock discovery samples.
            replace_once(bv, "let points = &Self::MBA_POINTS", '''
                if $crate::BENCH_TRACE.load(std::sync::atomic::Ordering::Relaxed) {
                    eprintln!("BENCH_DEGREE {}", d);
                }
                let points = &Self::MBA_POINTS''')
            replace_once(bv, "let mut cvecs = self_product(&consts, vars.len());",
                "let mut cvecs = self_product(&consts, vars.len());\n" + (HERE / "discovery.rs").read_text())
            replace_once(bv, "let mut vars = Vec::with_capacity(2);",
                'if !$crate::BENCH_PROVE.load(std::sync::atomic::Ordering::Relaxed) { return None; }\n'
                + "let mut vars = Vec::with_capacity(2);")
        with (src / "src/lib.rs").open("a") as out:
            out.write("pub static BENCH_TRACE: std::sync::atomic::AtomicBool = std::sync::atomic::AtomicBool::new(false);\n")
        # Package timestamps can match across disposable extracts of the same revision.
        # Force the instrumented crate to rebuild while retaining all dependencies.
        run("cargo", "clean", "--release", "-p", "ruler", cwd=src, env=env)
        run("cargo", "build", "--locked", "--release", "--example", "ruler_bench", cwd=src, env=env)
        binary = cache / ("ruler-" + backend)
        shutil.copy2(target / "release/examples/ruler_bench", binary)


def measure(cache, backend, workload, trial, env):
    with tempfile.NamedTemporaryFile(mode="w+", dir=cache, encoding="utf-8") as log:
        binary = ("discovery" if "-" in backend else
                  "z3" if backend == "z3" else "exact")
        run(cache / ("ruler-" + binary), workload, stdout=log,
            env=dict(env, BENCH_LINEAR=str(int(backend == "linear")), BENCH_BACKEND=backend), cwd=cache)
        log.seek(0)
        rules = []
        summary = None
        for line in log:
            if line.startswith("BENCH_RULE "):
                rules.append(line[len("BENCH_RULE "):])
            if line.startswith("BENCH_RESULT "):
                summary = line.split(maxsplit=3)
        if summary is None:
            raise ValueError(f"No result for {workload} ({backend})")
        _, nrules, seconds, counts = summary
        assert len(rules) == int(nrules) and rules == sorted(rules)
        digest = hashlib.sha256("".join(rules).encode()).hexdigest()
        snapshots = cache / "learned-rules"
        snapshots.mkdir(exist_ok=True)
        (snapshots / (digest + ".txt")).write_text("".join(rules))
        counts = json.loads(counts)
        if backend in ("z3", "table-z3", "random-z3", "bounded-z3"):
            assert sum(counts[:3]) > 0 and counts[3:] == [0, 0]
        elif workload != "bv64-shifts":
            assert sum(counts[3:]) > 0, "Fast path never ran"
        return (workload, trial, backend, seconds, nrules, digest, *counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=CACHE)
    parser.add_argument("--rounds", type=int, default=3)
    parser.add_argument("--workloads", choices=WORKLOADS, nargs="+", default=WORKLOADS)
    parser.add_argument("--build-only", choices=("z3", "exact", "discovery"))
    experiments = parser.add_mutually_exclusive_group()
    experiments.add_argument("--discovery", action="store_true",
                        help="compare extra synthesis samples with a size-matched random control")
    experiments.add_argument("--bounded-control", action="store_true",
                        help="run the same search experiment with uniform pairs in [0, 10]² and Z3")
    parser.add_argument("--skip-build", action="store_true")
    parser.add_argument("--output", type=Path, required=False)
    args = parser.parse_args()
    if args.rounds < 1:
        parser.error("rounds must be positive")
    cache = args.cache.resolve()
    cache.mkdir(exist_ok=True, parents=True)
    env = dict(os.environ, CARGO_HOME=str(cache / "cargo"),
               CARGO_BUILD_JOBS="2", CARGO_INCREMENTAL="0", RAYON_NUM_THREADS="1")
    # Select the already installed compiler, bypassing the archived rust-toolchain override.
    if "RUSTUP_TOOLCHAIN" not in env and shutil.which("rustup"):
        env["RUSTUP_TOOLCHAIN"] = subprocess.check_output(
            ["rustup", "show", "active-toolchain"], cwd=HERE, text=True).split()[0]
    if args.build_only:
        build(cache, args.build_only, env)
        return
    if not args.skip_build:
        for backend in (("discovery",) if args.discovery or args.bounded_control else ("z3", "exact")):
            build(cache, backend, env)
    output = args.output or cache / "timings.csv"
    with output.open("x", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(FIELDS)
        for workload in args.workloads:
            for trial in range(1, args.rounds + 1):
                if args.bounded_control:
                    backends = ("bounded-z3",)
                elif args.discovery:
                    backends = ("random-z3", "table-z3", "table-exact")
                else:
                    backends = ("z3", "linear", "exact")
                offset = (trial - 1) % len(backends)
                backends = backends[offset:] + backends[:offset]
                for backend in backends:
                    row = measure(cache, backend, workload, trial, env)
                    writer.writerow(row)
                    stream.flush()
                    print(workload, trial, backend, row[3], flush=True)


if __name__ == "__main__":
    main()
