#!/usr/bin/env python3
"""Check this repo's live pages against the job-search-os canon.

Usage: python scripts/check_claims.py <path to job-search-os>
Exit 0 = clean. Exit 1 = at least one problem (file:line printed).

Three checks over every Markdown file outside archive/:
1. Retired claims: the phrases retired in job-search-os
   context-library/canonical-fields.md. "Structural Mistrust" is allowed
   here (Jeff's ruling, 2026-11-28) and is not in the list.
2. Numbers: every number must appear somewhere in proof-points.md or
   canonical-fields.md. A number that isn't there was invented.
3. Links: every relative link must point at a file or folder that exists.

Limits: only Markdown is scanned (the script holds the phrase list itself).
The retired list is copied by hand from canonical-fields.md; when that
block changes, update RETIRED here too.
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
RETIRED = re.compile("|".join([
    r"8-agent", r"10-agent", r"agent fleet", r"Agent Operator", r"non-technical",
    r"non-commercial", r"Knowledge Compounding", r"Operator Profile",
    r"freeze line", r"substrate", r"merge rule", r"223,000", r"223K",
    r"201,000", r"13 markets", r"13 US cities", r"14 markets", r"13 seasons",
    r"6,383", r"62\.8%", r"three founding commissioners", r"\$235K",
    r"13 (?:bespoke )?scoring scripts", r"13 scripts", r"59/59", r"16/16",
    r"hand-verified weekly", r"70% vs 30%", r"briefs to buyers",
    r"\bdelve\b", r"\blandscape\b", r"\bsynergy\b", r"\bleverage\b",
    r"\brobust\b", r"\bstreamline\b", r"cutting[-]edge",
]), re.I)
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
LINK = re.compile(r"\]\((?!https?://|mailto:|#)([^)#\s]+)")

def live_files():
    for p in sorted(ROOT.rglob("*.md")):
        rel = p.relative_to(ROOT)
        if rel.parts[0] in ("archive", ".git"):
            continue
        yield p

def canon_numbers(jso):
    text = ""
    for f in ("context-library/proof-points.md", "context-library/canonical-fields.md"):
        text += (jso / f).read_text(encoding="utf-8") + "\n"
    return {n.replace(",", "") for n in NUM.findall(text)}

def main():
    if len(sys.argv) != 2:
        print(__doc__); return 2
    known = canon_numbers(pathlib.Path(sys.argv[1]).resolve())
    hits = 0
    for p in live_files():
        rel = p.relative_to(ROOT)
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            m = RETIRED.search(line)
            if m:
                hits += 1; print(f"{rel}:{n}: retired phrase: {m.group(0)}")
            # Numbers inside file names, paths and code spans are identifiers, not claims.
            prose = re.sub(r"`[^`]*`|\]\([^)]*\)", "", line)
            for num in NUM.findall(prose):
                if num.replace(",", "") not in known:
                    hits += 1; print(f"{rel}:{n}: number not in canon: {num}")
            for target in LINK.findall(line):
                if not (p.parent / target).exists():
                    hits += 1; print(f"{rel}:{n}: broken link: {target}")
    print(f"{hits} problem(s) in live files")
    return 1 if hits else 0

if __name__ == "__main__":
    sys.exit(main())
