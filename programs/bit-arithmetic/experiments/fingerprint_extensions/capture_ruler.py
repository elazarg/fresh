"""Capture calls to the solver after Ruler's two-word validator; outputs are disposable."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

TOPIC = Path(__file__).resolve().parents[2]
REV = "7ed456de94df26fdddc0c15417a987d101dc57b5"


def run(*args, **kw):
    return subprocess.run(args, check=True, **kw)


def main(cache):
    cache.mkdir(parents=True, exist_ok=True)
    git = cache / "source"
    if not git.exists():
        run("git", "init", "-q", git)
    if subprocess.run(
        ["git", "-C", git, "cat-file", "-e", REV], stderr=subprocess.DEVNULL
    ).returncode:
        run(
            "git",
            "-C",
            git,
            "fetch",
            "--depth=1",
            "https://github.com/uwplse/ruler.git",
            REV,
        )
    env = dict(
        os.environ,
        CARGO_HOME=str(cache / "cargo"),
        CARGO_TARGET_DIR=str(cache / "target"),
        CARGO_BUILD_JOBS="2",
        RAYON_NUM_THREADS="1",
        CARGO_INCREMENTAL="0",
    )
    with tempfile.TemporaryDirectory(dir=cache) as tmp:
        src = Path(tmp)
        run(
            "tar",
            "-x",
            "-C",
            src,
            input=subprocess.check_output(["git", "-C", git, "archive", REV]),
        )
        run(
            "patch",
            "-s",
            "--batch",
            "--fuzz=0",
            "-p1",
            "-i",
            str(TOPIC / "upstream/ruler/ruler.patch"),
            cwd=src,
        )
        shutil.copy(TOPIC / "upstream/ruler/Cargo.lock", src)
        manifest = src / "Cargo.toml"
        manifest.write_text(
            manifest.read_text().replace(
                'features = ["static-link-z3"]', "features = []"
            )
        )
        bv = src / "src/bv.rs"
        text = bv.read_text()
        tag = "match solver.check() {"
        assert text.count(tag) == 1
        bv.write_text(
            text.replace(
                tag,
                "let started = std::time::Instant::now();\nlet verdict = solver.check();\n"
                "let nanos = started.elapsed().as_nanos();\n"
                'if std::env::var_os("CAPTURE_RULER").is_some() {\n'
                '    eprintln!("QUERY\\t{}\\t{}\\t{:?}\\t{}", lhs, rhs, verdict, nanos);\n'
                "}\nmatch verdict {",
            )
        )
        examples = src / "examples"
        examples.mkdir(exist_ok=True)
        (examples / "capture.rs").write_text("""
mod bv32 { ruler::impl_bv!(32); }
use bv32::Bv;
#[path = "../tests/recipes/bv32.rs"] mod stock;
#[path = "../tests/recipes/bv4_base.rs"] mod small;
fn main() {
    let n = match std::env::args().nth(1).unwrap().as_str() {
        "4" => small::bv4_rules().to_str_vec().len(),
        "32" => stock::bv32_rules().to_str_vec().len(),
        _ => panic!("unsupported recipe")
    };
    println!("RULE_COUNT {}", n);
}
""")
        run("cargo", "clean", "--release", "-p", "ruler", cwd=src, env=env)
        run(
            "cargo",
            "build",
            "--release",
            "--locked",
            "--example",
            "capture",
            cwd=src,
            env=env,
        )
    for w in [32, 4]:
        proc = run(
            cache / "target/release/examples/capture",
            str(w),
            cwd=cache,
            env=dict(env, CAPTURE_RULER="1"),
            capture_output=True,
            text=True,
        )
        rows = [
            line.split("\t")[1:]
            for line in proc.stderr.splitlines()
            if line.startswith("QUERY\t")
        ]
        assert rows and all(len(r) == 4 for r in rows)
        (count,) = [
            int(l.split()[1])
            for l in proc.stdout.splitlines()
            if l.startswith("RULE_COUNT ")
        ]
        (cache / f"stock{w}.json").write_text(
            json.dumps(dict(count=count, queries=rows))
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, default=TOPIC / "external/theory-trials")
    main(p.parse_args().cache.resolve())
