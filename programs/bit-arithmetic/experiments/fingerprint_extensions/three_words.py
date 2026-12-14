"""Benchmark the three-word extension in Ruler's actual validation hook (cache is disposable)."""
import argparse
import csv
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
TOPIC = HERE.parents[1]
sys.path.insert(0, str(TOPIC / "lib"))
sys.path.insert(0, str(TOPIC / "structure"))
from universal import universal_points
from mba_digit_certificate import certify

BASE = "7ed456de94df26fdddc0c15417a987d101dc57b5"
CACHE = TOPIC / "external/mba-extensions"


def run(*args, **kw):
    return subprocess.run(args, check=True, **kw)


def build(cache, env):
    src = cache / "ruler"
    if not src.exists():
        run("git", "clone", "--depth=1", "https://github.com/uwplse/ruler.git", src)
    if subprocess.check_output(["git", "-C", src, "rev-parse", "HEAD"], text=True).strip() != BASE:
        run("git", "-C", src, "fetch", "--depth=1", "origin", BASE)
    # Extract pristine inputs every time. No edits to a user's existing checkout.
    import tempfile
    with tempfile.TemporaryDirectory(dir=cache) as tmp:
        root = Path(tmp)
        archive = subprocess.check_output(["git", "-C", src, "archive", BASE])
        run("tar", "-x", "-C", root, input=archive)
        run("patch", "--batch", "--fuzz=0", "-p1", "-i", str(TOPIC / "upstream/ruler/ruler.patch"), cwd=root)
        manifest = root / "Cargo.toml"
        manifest.write_text(manifest.read_text().replace('z3 = {version = "0.12.1", features = ["static-link-z3"]}', 'z3 = "0.12.1"'))
        shutil.copy(TOPIC / "upstream/ruler/Cargo.lock", root)
        tables = []
        for d in range(1, 4):
            pts = universal_points(7, d)[0]
            certify(pts, 7, d)
            triples = [[sum(p[c-1] for c in range(1, 8) if c & (1 << i)) for i in range(3)] for p in pts]
            tables.append(f"const TABLE{d}: [[u8; 3]; {len(pts)}] = {triples};")
        bv = root / "src/bv.rs"
        s = bv.read_text()
        def edit(before, after):
            nonlocal s
            assert s.count(before) == 1, before
            s = s.replace(before, after)
        edit("vars: &mut Vec<Symbol>) -> Option<usize>", "vars: &mut Vec<Symbol>, limit: usize) -> Option<usize>")
        edit("vars.len() == 2", "vars.len() == limit")
        edit("let d = Self::mba_degree(lhs, &mut vars)?.max(Self::mba_degree(rhs, &mut vars)?);", """
                let limit = $crate::LIMIT.load(std::sync::atomic::Ordering::Relaxed);
                let d = Self::mba_degree(lhs, &mut vars, limit)?.max(Self::mba_degree(rhs, &mut vars, limit)?);
                if vars.len() == 3 {
                    TABLES
                    let points: &[[u8; 3]] = match d {
                        1 => &TABLE1, 2 => &TABLE2, 3 => &TABLE3, _ => return None
                    };
                    let evaluate = |expr: &[Self]| {
                        let mut values: Vec<CVec<Self>> = Vec::with_capacity(expr.len());
                        for n in expr {
                            let row = match n {
                                Self::Var(v) => {
                                    let i = vars.iter().position(|other| other == v).unwrap();
                                    points.iter().map(|p| Some(BV::new(u128::from(p[i])))).collect()
                                }
                                _ => n.eval(points.len(), |id| &values[usize::from(*id)]),
                            };
                            values.push(row);
                        }
                        values.pop().unwrap()
                    };
                    $crate::COUNTS[d+1].fetch_add(1, std::sync::atomic::Ordering::Relaxed);
                    return Some(evaluate(lhs) == evaluate(rhs));
                }
                $crate::COUNTS[1].fetch_add(1, std::sync::atomic::Ordering::Relaxed);
                """.replace("TABLES", "\n".join(tables)))
        edit("let mut cfg = z3::Config::new();", "$crate::COUNTS[0].fetch_add(1, std::sync::atomic::Ordering::Relaxed);\n                let mut cfg = z3::Config::new();")
        bv.write_text(s)
        with (root / "src/lib.rs").open("a") as f:
            f.write("\npub static LIMIT: std::sync::atomic::AtomicUsize = std::sync::atomic::AtomicUsize::new(2);\n"
                    "pub static COUNTS: [std::sync::atomic::AtomicUsize; 5] = [const {std::sync::atomic::AtomicUsize::new(0)}; 5];\n")
        (root / "examples").mkdir(exist_ok=True)
        shutil.copy(HERE / "three_words.rs", root / "examples/three_words.rs")
        run("cargo", "clean", "--release", "-p", "ruler", cwd=root, env=env)
        run("cargo", "build", "--release", "--locked", "--example", "three_words", cwd=root, env=env)
        shutil.copy2(cache / "target/release/examples/three_words", cache / "three_words")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=CACHE)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cache = args.cache.resolve()
    cache.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, CARGO_TARGET_DIR=str(cache / "target"), CARGO_HOME=str(cache / "cargo"),
               CARGO_BUILD_JOBS="2", RAYON_NUM_THREADS="1")
    build(cache, env)
    with args.output.open("x") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["recipe", "round", "variables", "seconds", "rules", "sha256",
                         "z3_calls", "two_or_fewer", "three_linear", "three_quadratic", "three_cubic"])
        for recipe in ["stock32", "stock4", "identities32"]:
            for trial in range(1, 5):
                for limit in ((2, 3) if trial % 2 else (3, 2)):
                    out = subprocess.check_output([cache / "three_words", recipe, str(limit)], env=env, text=True)
                    rules = sorted(l[5:] for l in out.splitlines() if l.startswith("RULE "))
                    summary = next(l.split()[1:] for l in out.splitlines() if l.startswith("RESULT "))
                    digest = hashlib.sha256("\n".join(rules).encode()).hexdigest()
                    writer.writerow([recipe, trial, limit, summary[0], len(rules), digest, *summary[1:]])
                    f.flush()


if __name__ == "__main__":
    main()

