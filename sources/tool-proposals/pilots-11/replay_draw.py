"""Replay round eleven's MSC2020 draw using Python's random.Random.sample."""

from hashlib import sha256
from pathlib import Path
import random
import re
import subprocess


MESSAGE = "11|Another round"
PDF = Path(__file__).resolve().parents[2] / "msc2020.pdf"
PDF_DIGEST = "fa1c8aab782bd6b343d9cfc7403ce2f9cd583d7846fa53c8396836240d973ae9"
HEADING = re.compile(r"^[ \t]*(\d{2}(?:[A-Z]|-)\d{2})[ \t]+([^\n]+)", re.MULTILINE)


def main():
    assert sha256(PDF.read_bytes()).hexdigest() == PDF_DIGEST
    extracted = subprocess.check_output(["pdftotext", "-layout", str(PDF), "-"], text=True)
    entries = {}
    for page, contents in enumerate(extracted.split("\f"), 1):
        for code, label in HEADING.findall(contents):
            assert code not in entries
            entries[code] = (page, label.strip())
    assert len(entries) == 6006

    rng = random.Random(MESSAGE)
    drawn = rng.sample(sorted(entries), 10)
    for start in range(0, len(drawn), 2):
        print(f"Pair {start // 2 + 1}")
        for code in drawn[start : start + 2]:
            page, label = entries[code]
            print(f"  {code} (PDF page {page}) {label}")


if __name__ == "__main__":
    main()
