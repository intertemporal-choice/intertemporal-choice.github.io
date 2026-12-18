"""Flag wordy phrases in the book's prose, each with a shorter form. It never rewrites anything.

Chris, 2026-12-17, after cutting "The first is that the risk makes the consumer worse off; we would like to know how
much the consumer would pay to be rid of it" to "First, the risk makes the consumer worse off; how much would the
consumer pay to be rid of it?": "This is emblemeatic of the excess verbiage that we want to systematically reduce or
eliminate." Earlier the same evening: "take the lesson to heart -- shorter is better". McCloskey's *Economical
Writing* applies to all of the book's text; this check finds the phrases her rules and his cuts remove most often.
A flag is a candidate, not a verdict: the writer, or the revising pass, decides each one.

It reads the prose of every page under content/ (Markdown pages, and the Markdown cells of notebooks), leaving out
math, code, link targets, comments, block quotations and text in quotation marks (someone's words, or a term being
named). Each finding prints as `path:line: "phrase" -> shorter form`, then a count for each phrase.

The phrases are PHRASES below; add one when Chris cuts a phrase that is likely to recur, with his cut as its
shorter form.

Usage: uv run python code/check_prose.py [PATH ...] [--strict] [--summary] [--self-test]
  PATH       pages or folders to read (default: content/)
  --strict   exit 1 if anything is flagged (the default is a warning: exit 0)
  --summary  print only the counts
"""

import argparse
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (pattern, shorter form). Patterns are matched case-insensitively, at word boundaries.
PHRASES = [
    # Chris's cuts of 2026-12-17
    (r"the (first|second|third) is that", '"First," / "Second," / "Third,"'),
    (r"we would like to know", "ask the question itself"),
    (r"it is easy to", "cut it, or say who does it"),
    (r"each one", '"each"'),
    (r"and each is", '", each"'),
    (r"which (is|are) (stated|given|shown|defined|called|known)", 'drop "which is/are"'),
    # phrases with a shorter equivalent
    (r"in order to", '"to"'),
    (r"so as to", '"to"'),
    (r"due to the fact", '"because"'),
    (r"the fact that", '"that", or recast'),
    (r"the reason (is|why)", '"because"'),
    (r"whether or not", '"whether"'),
    (r"the question of whether", '"whether"'),
    (r"(is|are) able to", '"can"'),
    (r"a number of", '"several" or "some"'),
    (r"in terms of", '"in", "by", or recast'),
    (r"in the case of", '"for" or "in"'),
    (r"for the purpose of", '"to" or "for"'),
    (r"the way in which", '"how"'),
    (r"the extent to which", '"how far" or "how much"'),
    (r"has the effect of", "the verb itself"),
    (r"prior to", '"before"'),
    (r"what this means is", "cut it"),
    # words that add nothing
    (r"it is worth (noting|emphasizing|stressing|mentioning|pointing out)", "cut it"),
    (r"it should be noted", "cut it"),
    (r"note that", 'cut "note that"'),
    (r"it turns out", "cut it"),
    (r"it can be shown", 'cut it, or "<source> shows"'),
    (r"it is (clear|obvious) that", "cut it"),
    (r"needless to say", "cut it"),
    (r"basically|essentially|actually|really", "cut it"),
    (r"very|quite", "cut it, or use a stronger word"),
    (r"in fact|of course|clearly|obviously", "cut it"),
    (r"furthermore|moreover", 'cut it, or "and"'),
    # pointing at the text instead of saying it
    (r"as (we )?(noted|mentioned|discussed|saw) (above|earlier|before)", "cut it, or link to the place"),
    (r"we (will|shall) (now )?(see|show|discuss|consider)", "say it now"),
    (r"in this (chapter|section|appendix|note),? we", 'cut it: no "This chapter ..." openings'),
]
COMPILED = [(re.compile(r"\b(?:" + p + r")\b", re.I), p, s) for p, s in PHRASES]


def blank(m):
    """Replace a match with spaces, keeping its newlines, so line numbers survive."""
    return re.sub(r"[^\n]", " ", m.group())


def prose(text):
    """The text with everything that is not prose blanked out."""
    text = re.sub(r"\A---\n.*?\n---\n", blank, text, flags=re.S)                # front matter
    text = re.sub(r"^(```|~~~).*?^\1\s*$", blank, text, flags=re.S | re.M)      # code, math and other fences
    text = re.sub(r"<!--.*?-->", blank, text, flags=re.S)                       # comments
    text = re.sub(r"^%.*$", blank, text, flags=re.M)                             # MyST comments
    text = re.sub(r"^\s*>.*$", blank, text, flags=re.M)                          # block quotations
    text = re.sub(r"^:[a-z-]+:.*$", blank, text, flags=re.M)                     # directive options
    text = re.sub(r"\$\$.*?\$\$", blank, text, flags=re.S)                       # display math
    text = re.sub(r"\{[\w:-]+\}`[^`]*`", blank, text)                            # roles: {math}`..`, {cite:t}`..`
    text = re.sub(r"`[^`\n]*`", blank, text)                                     # inline code
    text = re.sub(r"\$[^$\n]+\$", blank, text)                                   # inline math
    text = re.sub(r"\]\([^)\n]*\)", lambda m: "]" + blank(re.match(r".*", m.group()[1:])), text)  # link targets
    text = re.sub(r"\"[^\"\n]*\"|“[^”\n]*”", blank, text)                        # quotations
    return text


def findings_in(text):
    """(line, phrase as written, shorter form) for each flag in a page's text."""
    clean = prose(text)
    found = []
    for rx, _, shorter in COMPILED:
        for m in rx.finditer(clean):
            found.append((clean.count("\n", 0, m.start()) + 1, m.group(), shorter))
    return sorted(found)


def pages(paths):
    for path in paths:
        path = path if path.is_absolute() else ROOT / path
        files = [path] if path.is_file() else sorted(path.rglob("*.md")) + sorted(path.rglob("*.ipynb"))
        for f in files:
            if "_build" in f.parts or ".ipynb_checkpoints" in f.parts:
                continue
            yield f


def check(paths, summary=False, out=sys.stdout):
    counts = collections.Counter()
    for f in pages(paths):
        rel = f.relative_to(ROOT) if f.is_relative_to(ROOT) else f
        if f.suffix == ".ipynb":
            cells = json.loads(f.read_text())["cells"]
            parts = [(f"{rel}#cell{i}", "".join(c["source"])) for i, c in enumerate(cells) if c["cell_type"] == "markdown"]
        else:
            parts = [(str(rel), f.read_text())]
        for where, text in parts:
            for line, said, shorter in findings_in(text):
                counts[said.lower()] += 1
                if not summary:
                    print(f'{where}:{line}: "{said}" -> {shorter}', file=out)
    total = sum(counts.values())
    if total:
        print(f"\ncheck_prose: {total} wordy phrase(s), each a candidate for a cut:", file=out)
        for said, n in counts.most_common():
            print(f"  {n:4d}  {said}", file=out)
    else:
        print("check_prose: no wordy phrases found", file=out)
    return total


def self_test():
    flagged = (
        "The first is that the risk hurts; we would like to know how much.\n"
        "The two questions differ, and each is governed by one property; the measure answers each one.\n"
        "In order to save, note that the consumer is able to spend less, which is essentially very clear.\n"
    )
    found = {said.lower() for _, said, _ in findings_in(flagged)}
    want = {"the first is that", "we would like to know", "and each is", "each one", "in order to", "note that",
            "is able to", "essentially", "very"}
    assert want <= found, f"missed: {want - found}"
    lines = {line for line, _, _ in findings_in(flagged)}
    assert lines == {1, 2, 3}, lines
    clean = (
        "---\ntitle: In order to\n---\n"
        "A consumer saves; {math}`\\text{in order to}` and $\\text{very}$ are math.\n"
        "```python\n# note that this is code, in order to test\n```\n"
        "> In order to: a quotation.\n"
        'He wrote "it turns out" and named the "fact that" term.\n'
        "See [the page](very-long/in-order-to.md) and `in order to`.\n"
        "<!-- note that -->\n"
        "Everybody chose; nobody shall.\n"
    )
    assert findings_in(clean) == [], findings_in(clean)
    print("check_prose self-test: phrases flagged with their lines; math, code, quotations and links left alone")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="*", type=Path)
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--summary", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        self_test()
        return 0
    total = check(a.paths or [Path("content")], summary=a.summary)
    return 1 if (a.strict and total) else 0


if __name__ == "__main__":
    sys.exit(main())
