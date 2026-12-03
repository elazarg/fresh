"""Replay the draw, then compile and run counters on Princeton's pinned sources."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
JAR = "https://algs4.cs.princeton.edu/code/algs4.jar"


def fetch(url, digest):
    with urlopen(url, timeout=30) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"Source snapshot changed at {url}")
    return data


# Each insertion increments a named event at the implementing statement.
PATCHES = {
    "Bubble": [
        ("int exchanges = 0;", "int exchanges = 0; Checks.pass++;"),
        ("if (less(a[j], a[j-1]))", "Checks.compares++; if (less(a[j], a[j-1]))"),
        ("exchanges++;", "exchanges++; Checks.byPass[Checks.pass]++;"),
    ],
    "Merge": [("return v.compareTo(w) < 0;", "Checks.compares++; return v.compareTo(w) < 0;")],
    "Quick": [("int j = partition(a, lo, hi);", "Checks.mass += hi-lo; int j = partition(a, lo, hi);")],
    "BruteIndexMinPQ": [
        ("if (keys[i] == null) continue;", "Checks.slots++; if (keys[i] == null) continue;"),
    ],
    "HopcroftKarp": [("while (hasAugmentingPath(G)) {", "while (hasAugmentingPath(G)) { Checks.phases++;")],
    "PrimMST": [("if (pq.contains(w)) pq.decreaseKey(w, distTo[w]);",
                 "if (pq.contains(w)) { Checks.decreases++; pq.decreaseKey(w, distTo[w]); }")],
    "EulerianCycle": [
        ("int selfLoops = 0;", "Checks.built += graph.degree(v); int selfLoops = 0;"),
        ("Edge edge = adj[v].dequeue();", "Checks.dequeues++; Edge edge = adj[v].dequeue();"),
        ("edge.isUsed = true;", "Checks.claims++; edge.isUsed = true;"),
    ],
    "Cycle": [("for (int w : graph.adj(v)) {", "for (int w : graph.adj(v)) { Checks.visits++;")],
}


def main():
    record = json.loads((HERE / "draw.json").read_text())
    hashes = json.loads((HERE / "sources.json").read_text())
    remaining = record["pool"].copy()
    assert remaining == sorted(set(remaining))
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        jar = work / "algs4.jar"
        jar.write_bytes(fetch(JAR, hashes["algs4.jar"]))
        for draw in record["draw"]:
            assert remaining.pop(draw["index"]) == draw["url"]
            url = draw["url"].removesuffix(".html")
            name = url.rsplit("/", 1)[1]
            cls = name.removesuffix(".java")
            source = fetch(url, hashes[name]).decode()
            for original, instrumented in PATCHES[cls]:
                expected_matches = 4 if cls == "Cycle" else 1
                if source.count(original) != expected_matches:
                    raise ValueError(f"Unexpected instrumentation site in {name}")
                source = source.replace(original, instrumented)
            (work / name).write_text("import edu.princeton.cs.algs4.*;\n" + source)
        shutil.copy(HERE / "Checks.java", work)
        files = sorted(p.name for p in work.glob("*.java"))
        subprocess.run(["javac", "-cp", str(jar), *files], cwd=work, check=True)
        subprocess.run(["java", "-da", "-cp", f".:{jar}", "Checks"], cwd=work, check=True)


if __name__ == "__main__":
    main()
