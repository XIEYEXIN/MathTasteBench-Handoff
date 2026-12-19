"""Find candidate proof decisions in saved arXiv lists and local PDF files.

The output is a reading aid only. It never labels a strategy or confirms that an
author tried one. Page numbers are PDF positions, including blank pages.
"""
import argparse
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import unicodedata


class RecentList(HTMLParser):
    def __init__(self):
        super().__init__()
        self.current = None
        self.field = None
        self.records = {}

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "a":
            match = re.fullmatch(r"/abs/(\d{4}\.\d{4,5})(?:v\d+)?", data.get("href") or "")
            if match:
                self.current = match[1]
                self.records[self.current] = {"list-title": "", "list-authors": ""}
        if tag == "div" and self.current:
            for name in (data.get("class") or "").split():
                if name in self.records[self.current]:
                    self.field = name

    def handle_endtag(self, tag):
        if tag == "div":
            self.field = None
        elif tag == "dd":
            self.current = self.field = None

    def handle_data(self, data):
        if self.field:
            self.records[self.current][self.field] += data


def catalog(paths):
    seen = set()
    for path in paths:
        parser = RecentList()
        parser.feed(path.read_text(encoding="utf8"))
        parser.close()
        if not parser.records:
            raise ValueError(f"No arXiv entries found in {path}")
        for key, fields in parser.records.items():
            if key in seen:
                continue
            seen.add(key)
            title, authors = (" ".join(v.split()) for v in fields.values())
            title = re.sub(r"^Title:\s*", "", title)
            print(f"https://arxiv.org/abs/{key}", title, authors, sep="\t")


BLOCK = re.compile(
    r"\b(na[iï]ve(?:ly)?|first attempt|cannot simply|counterexample|"
    r"(?:does|do|would|will) not (?:suffice|work|yield|give|extend|directly)|"
    r"(?:natural|standard|obvious) (?:approach|idea|attempt)|one might|"
    r"too (?:weak|large|crude)|(?:main|key) (?:difficulty|obstacle)|"
    r"(?:approach|argument|bound|method|estimate|this) (?:fails|breaks down|loses|cannot)|"
    r"not enough|would fail|not sufficient|double count(?:ing)?)\b", re.I)
REPAIR = re.compile(
    r"\b(instead|to overcome|to circumvent|to remedy|to avoid|to get around|"
    r"we (?:replace|modify|refine|introduce|strengthen|split|decompose)|the key (?:is|idea))\b", re.I)


# Also look for the loss of a hypothesis and for an author explaining what
# prompted a different construction. Preserve the original scan for comparisons.
LOSS = re.compile(
    BLOCK.pattern + r"|\b(?:an? difficulty in|(?:this|the) obstruction|"
    r"(?:can|may) (?:destroy|invalidate)|(?:is|are) no longer (?:available|valid|true)|"
    r"(?:gives?|yields?) no (?:information|control|bound)|"
    r"(?:does|do) not (?:imply|control|guarantee)|"
    r"(?:is|are) not (?:sign.definite|preserved|sufficient)|"
    r"(?:a|the) natural (?:way|strategy)|cannot (?:be|in general) (?:applied|deduced|extended))\b", re.I)
TURN = re.compile(
    REPAIR.pattern + r"|\b(?:we (?:overcome|circumvent|remedy|resolve|bypass)|"
    r"(?:the|our) [‘'“\"]?(?:solution|insight|remedy)[’'”\"]? (?:is|was)|"
    r"this (?:suggests|leads us to|motivates)|let us look for|"
    r"we (?:therefore|instead|next) (?:use|consider|introduce|estimate|construct|provide)|"
    r"we (?:turn|pass|switch) to|to deal with this)\b", re.I)


def candidates(pages, expanded=False):
    blocks, repairs = (LOSS, TURN) if expanded else (BLOCK, REPAIR)
    hits = []
    for n, page in enumerate(pages, 1):
        for match in blocks.finditer(page):
            if match[0].lower() == "counterexample" and re.search(
                    r"\b(minimum|minimal|smallest)\s+$", page[:match.start()], re.I):
                continue  # A standard proof by contradiction gives many false alarms.
            # Search forward for a nearby repair, crossing at most one page.
            remaining = page[match.end():]
            next_page = pages[n] if n < len(pages) else ""
            repair = repairs.search((remaining + " " + next_page)[:1800])
            later = ""
            if repair:
                where = n + int(repair.start() > len(remaining))
                later = f" → p.{where} {repair[0]}"
            text = page[max(0, match.start()-75):match.end()+95]
            hits.append((not repair, n, match.start(), f"p.{n} {match[0]}{later}\t{text}"))
    return [row[-1] for row in sorted(hits)]


def scan(path, limit, expanded=False):
    raw = subprocess.run(["pdftotext", "-enc", "UTF-8", str(path.resolve()), "-"],
                         stdout=subprocess.PIPE, check=True).stdout.decode("utf8")
    pages = [" ".join(unicodedata.normalize("NFKC", s).replace("-\n", "").split())
             for s in raw.replace("\r\n", "\n").split("\f")]
    if not any(pages):
        raise ValueError(f"No extractable text in {path}")
    match = re.search(r"arXiv:\s*(\d{4}\.\d{4,5}v\d+)", pages[0])
    name = match[1] if match else path.name
    hits = candidates(pages, expanded)
    print(name, hashlib.sha256(path.read_bytes()).hexdigest(), f"{len(hits)} matches", sep="\t")
    for hit in hits[:limit]:
        print(" ", hit)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="Recent-list HTML, PDF or PDF directory")
    parser.add_argument("--limit", type=int, default=4, help="Max excerpts per PDF")
    parser.add_argument("--turns", action="store_true",
                        help="Include loss of hypotheses and indirect descriptions of repairs")
    args = parser.parse_args()
    if args.limit < 0:
        parser.error("Expected a nonnegative limit")
    lists, pdfs = [], []
    for path in args.paths:
        if path.is_dir():
            pdfs.extend(sorted(path.glob("*.pdf")))
        elif path.suffix.lower() in (".htm", ".html"):
            lists.append(path)
        elif path.suffix.lower() == ".pdf":
            pdfs.append(path)
        else:
            parser.error(f"Unsupported path {path}")
    if not lists and not pdfs:
        parser.error("No HTML or PDF files")
    catalog(lists)
    for pdf in dict.fromkeys(pdfs):
        scan(pdf, args.limit, args.turns)


if __name__ == "__main__":
    main()
