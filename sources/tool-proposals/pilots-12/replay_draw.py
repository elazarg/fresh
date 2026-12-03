"""Replay the paired SEP and MSC2020 draw, using only the standard library and pdftotext."""

from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from random import Random
import re
import subprocess
from urllib.request import urlopen


SEED = "12|Try drawing from philosophy too"
ARCHIVE = "https://plato.stanford.edu/archives/fall2025/"
PDF = Path(__file__).resolve().parents[2] / "msc2020.pdf"
ENTRY_DIGEST = "c8eeb42c822983867c771a1012215ca97257fa9e85c5dff105566666b345ad53"
PDF_DIGEST = "fa1c8aab782bd6b343d9cfc7403ce2f9cd583d7846fa53c8396836240d973ae9"


class Contents(HTMLParser):
    def __init__(self):
        super().__init__()
        self.slugs = set()

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href", "")
            match = re.fullmatch(r"entries/([^/#?]+)/", href)
            if match:
                self.slugs.add(match[1])


def main():
    with urlopen(ARCHIVE + "contents.html", timeout=30) as response:
        parser = Contents()
        parser.feed(response.read().decode("utf-8"))
    slugs = sorted(parser.slugs)
    assert sha256(("\n".join(slugs) + "\n").encode()).hexdigest() == ENTRY_DIGEST
    assert sha256(PDF.read_bytes()).hexdigest() == PDF_DIGEST
    extracted = subprocess.check_output(["pdftotext", "-layout", str(PDF), "-"], text=True)
    entries = {}
    for page_number, page in enumerate(extracted.split("\f"), 1):
        for code, label in re.findall(r"^[ \t]*(\d{2}(?:[A-Z]|-)\d{2})[ \t]+([^\n]+)", page, re.M):
            assert code not in entries
            entries[code] = (page_number, label.strip())
    assert len(slugs) == 1843 and len(entries) == 6006

    rng = Random(SEED)
    philosophy = rng.sample(slugs, 10)
    mathematics = rng.sample(sorted(entries), 10)
    for index, (slug, code) in enumerate(zip(philosophy, mathematics), 1):
        page, label = entries[code]
        print(f"{index}. {ARCHIVE}entries/{slug}/ | {code} (p. {page}) {label}")
    print("Position for the independent philosophy-only reading:", 1 + rng.randrange(10))


if __name__ == "__main__":
    main()
