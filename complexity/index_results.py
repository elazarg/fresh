"""Build the complexity guide's views from the research register and project table."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "research"))
import track

# Select by source path so that adding a result to a track includes it automatically.
TOPICS = {
    "FC": ("Computational parts", "experiments-and-computational-parts"),
    "DT": ("Device replacement", "composition"),
    "TM": ("Streaming schedules", "streams-and-promises"),
    "RU": ("Update costs", "counting-and-representation"),
    "ER": ("Reversible memory", "reversibility-and-noise"),
    "ES": ("Equilibrium experiments", "group-testing-and-feedback"),
    "IS": ("Feedback and recall", "group-testing-and-feedback"),
}
DOC = HERE / "RESULTS.md"
LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\n]+)\)")


def projects():
    table = (HERE / "README.md").read_text().split("## Project directory\n")[1].split("\n## ")[0]
    records = []
    for line in table.splitlines():
        if not line.startswith("| ["):
            continue
        first, summary, related = (v.strip() for v in line.strip("|").split("|"))
        name, url = LINK.fullmatch(first).groups()
        label, other = LINK.fullmatch(related).groups()
        records.append(dict(name=name, url=url, summary=summary, related=label, other=other))
    dirs = {d.name for d in HERE.iterdir() if d.is_dir() and not d.name.startswith(("_", "."))}
    indexed = {p["url"].split("/")[0] for p in records}
    if dirs != indexed or len(indexed) != len(records):
        raise ValueError(f"Check the project table, folder differences {dirs ^ indexed}")
    return records


def collect():
    rows = track.register((ROOT / "research/README.md").read_text())
    items = {}
    children = defaultdict(list)
    for key, row in rows.items():
        if not row.source.startswith("../complexity/"):
            continue
        code = key[:2]
        title, section = TOPICS[code]
        source = row.source.removeprefix("../complexity/")
        script = track.CHECKS.get(row.check, "").removeprefix("complexity/")
        items[key] = dict(code=code, topic=title, title=row.title, state=row.state,
                          url=source, check=script, needs=row.needs,
                          literature="LITERATURE.md#" + section)
        for parent in row.needs:
            children[parent].append(key)
    if set(children) - set(items):
        raise ValueError(f"External prerequisites need links {set(children) - set(items)}")
    for key, item in items.items():
        item["next"] = children[key]
    return items


def markdown(items):
    lines = [
        "# Complexity results by dependency",
        "",
        "[Project map](README.md#project-directory) · [Literature](LITERATURE.md) · "
        "[Register](../research/README.md#work-register)",
        "",
        "Generated from the editable register by `index_results.py --write`. "
        "The [project table](README.md#project-directory) covers the other directories. "
        "Dependencies record the research sequence, including motivations. "
        "They need not be logically minimal. A check may cover several entries.",
        "",
        "A **proof** is a written argument, **exact** a finite computation, "
        "and **ready** a question available to pursue. These are internal labels.",
        "",
        "| Track | Entries | Status | Literature |",
        "|---|---:|---|---|",
    ]
    groups = {}
    for code, (name, section) in TOPICS.items():
        group = {key: v for key, v in items.items() if v["code"] == code}
        groups[code] = group
        counts = Counter(v["state"] for v in group.values())
        details = ", ".join(f"{n} {s}" for s, n in sorted(counts.items()))
        lines.append(f"| [{code} · {name}](#{code.lower()}) | {len(group)} | {details} | "
                     f"[Compare](LITERATURE.md#{section}) |")

    def refs(keys):
        return " ".join(f"[{key}](#{key.lower()})" for key in keys) or "—"

    lines.extend(["", "## Open questions", ""])
    for code, group in groups.items():
        questions = [key for key, row in group.items() if row["state"] in track.OPEN]
        lines.append(f"- **{TOPICS[code][0]}** {refs(questions)}")
    for code, group in groups.items():
        lines.extend(["", f"## {code}", "", f"**{TOPICS[code][0]}** · [Back to questions](#open-questions)",
                      "", "| ID | Status | Claim or question | Needs | Leads to | Check |",
                      "|---|---|---|---|---|---|"])
        for key, row in group.items():
            replay = f"[script]({row['check']})" if row["check"] else "—"
            lines.append(f'| <a name="{key.lower()}"></a>{key} | {row["state"]} | '
                         f'[{row["title"]}]({row["url"]}) | {refs(row["needs"])} | '
                         f'{refs(row["next"])} | {replay} |')
    return "\n".join(lines) + "\n"


def validate_guides(content):
    # The register already validates each individual claim and its section.
    cache = {}
    for name in ("README.md", "RESOURCES.md", "READING.md", "FRONTIERS.md", "LITERATURE.md", "RESULTS.md",
                 "structural-complexity/README.md", "complexity-field-test/README.md",
                 "foundations/README.md", "foundations/parts.md", "foundations/replacement.md",
                 "foundations/audit.md", "foundations/future.md", "foundations/transport.md",
                 "foundations/deadlines.md",
                 "foundations/shears.md", "foundations/pair-dials.md", "foundations/class-readers.md",
                 "foundations/noisy-registers.md", "foundations/coalitions.md",
                 "foundations/hidden-resets.md", "foundations/pair-threshold.md", "foundations/pair-noise.md",
                 "foundations/feedback-search.md", "foundations/local-erasure.md", "foundations/cascades.md",
                 "foundations/erasure-rate.md", "foundations/efficient-counts.md",
                 "foundations/shared-outputs.md", "foundations/hidden-degrees.md",
                 "foundations/message-shape.md", "foundations/bounded-obstructions.md",
                 "foundations/fixed-scores.md",
                 "foundations/linear-penalty.md", "foundations/seven-answers.md",
                 "foundations/moving-tests.md",
                 "foundations/folding.md", "foundations/order-memory.md",
                 "foundations/noisy-return.md", "foundations/private-addresses.md",
                 "erasure/correlated-streams.md", "erasure/compatible-cuts.md",
                 "erasure/one-dependency.md",
                 "erasure/spending-loss.md",
                 "structural-complexity/exact-depths.md",
                 "structural-complexity/deadline-levels.md",
                 "structural-complexity/universal-entropy.md",
                 "erasure/explicit-orders.md",
                 "structural-complexity/deadline-threshold.md",
                 "structural-complexity/exact-levels.md",
                 "structural-complexity/random-omissions.md",
                 "structural-complexity/anchor-entropy.md",
                 "erasure/visit-counts.md",
                 "structural-complexity/hidden-rows.md",
                 "structural-complexity/exact-threshold.md",
                 "structural-complexity/protected-samples.md",
                 "structural-complexity/balanced-cells.md",
                 "erasure/sparse-cuts.md",
                 "structural-complexity/many-answers.md",
                 "structural-complexity/long-computations.md",
                 "structural-complexity/count-boundaries.md",
                 "structural-complexity/shared-vector.md",
                 "erasure/marked-visits.md",
                 "erasure/advance-answers.md", "structural-complexity/hidden-bank.md",
                 "structural-complexity/omitted-column.md", "structural-complexity/tilted-entropy.md",
                 "galactic-hints/path-concentration.md",
                 "what-crosses-the-cut/README.md", "queueing-scheduling/NOTES.md"):
        path = HERE / name
        source = content if path == DOC else path.read_text()
        for _, link in LINK.findall(source):
            if link.startswith(("https://", "http://")):
                continue
            relative, _, anchor = link.partition("#")
            target = (path.parent / relative).resolve() if relative else path
            if target != DOC and not target.exists():
                raise ValueError(f"{name} points to missing {link}")
            if not anchor:
                continue
            if target not in cache:
                text = content if target == DOC else target.read_text()
                headings = re.findall(r"^#+ (.+)$", text, re.M)
                cache[target] = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                                 for h in headings} | set(re.findall(r'<a name="([^"]+)">', text))
            if anchor not in cache[target]:
                raise ValueError(f"{name} points to missing section {link}")


def explorer(output, items, folders):
    # Embed local sources as text. Even a detached copy works from file://.
    notes = {p.relative_to(HERE).as_posix(): p.read_text()
             for p in sorted(HERE.rglob("*")) if p.suffix in {".md", ".txt", ".tex", ".py"}
             and p.is_file() and not p.is_symlink() and not p.name == "index_results.py"}
    # Include the mathematical sources used by the cross-subject proofs.
    for name in ("algebra/word-equation-counts/NOTES.md", "geometry-physics/gauge-orders/NOTES.md",
                 "observation/invisible-flips/invisible_flips.md", "observation/conjugacy-class-walks/NOTES.md",
                 "programs/cofixed-points/duals.md", "programs/test-set-principles/NOTES.md",
                 "time/blind-sampling/sharing.md", "time/blind-sampling/contrast.md",
                 "time/blind-sampling/README.md", "time/cyclic-time-reversal/arrow.md"):
        notes["../" + name] = (ROOT / name).read_text()
    for filename in ("jumps.html", "two-times.html", "observation-times.html", "return-width.html", "critical-curve.html", "curve-lower.json", "curve-upper.json"):
        notes["erasure/" + filename] = (HERE / "erasure" / filename).read_text()
    notes["independent-set-search/delay.html"] = (HERE / "independent-set-search/delay.html").read_text()
    notes["independent-set-search/stages.html"] = (HERE / "independent-set-search/stages.html").read_text()
    notes["foundations/switches.html"] = (HERE / "foundations/switches.html").read_text()
    data = json.dumps(dict(items=items, projects=folders, notes=notes),
                      ensure_ascii=False).replace("<", r"\u003c")
    template = (HERE / "explorer.html.in").read_text()
    output.write_text(template.replace("@@DATA@@", data))


def bundle():
    """Publish only the staged snapshot, including the generator at that revision."""
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        subprocess.run(["git", "checkout-index", "--all", f"--prefix={root}/"],
                       cwd=ROOT, check=True)
        page = root / "complexity.html"
        subprocess.run([sys.executable, "-B", "complexity/index_results.py",
                        "--html", str(page)], cwd=root, check=True)
        # Fixed metadata keeps the bytes stable across identical rebuilds.
        target = HERE / "explorer.zip"
        with zipfile.ZipFile(target, "w") as archive:
            archive.writestr(zipfile.ZipInfo(page.name), page.read_bytes(),
                             compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        print(f"Wrote {target} from the Git index")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--check", action="store_true", help="verify index and navigation links")
    action.add_argument("--write", action="store_true", help="refresh RESULTS.md")
    action.add_argument("--html", type=Path, metavar="FILE", help="write an offline HTML explorer")
    action.add_argument("--bundle", action="store_true",
                        help="build complexity/explorer.zip from staged files only")
    args = parser.parse_args()
    if args.bundle:
        bundle()
        return
    items, folders = collect(), projects()
    content = markdown(items)
    validate_guides(content)
    if args.write:
        DOC.write_text(content)
    elif not DOC.is_file() or DOC.read_text() != content:
        parser.error("RESULTS.md is stale. Run complexity/index_results.py --write")
    elif args.html:
        explorer(args.html, items, folders)
    print(f"{len(folders)} projects, {len(items)} registered entries, "
          f"{sum(len(v['needs']) for v in items.values())} direct dependencies.")


if __name__ == "__main__":
    main()
