"""Figure labels take their symbols from the registry: a check, run by code/notebook_math.py --check.

Chris, 2026-12-21 17:53:53 EST: "always always always take labels from the registry when possible". A label
names an object with its macro, `notation.tex(r"$\\kNrm_{t}$")`, so it prints what the book prints, and follows
a change of notation with no edit. This check reads every module in src/intertemporal_choice and the code of
every chapter notebook (from its _SST source where it has one), and fails on a string whose math types an
object's symbol itself: a Latin letter other than the dates t and T, a Greek letter, or a styled letter such as
\\mathrm{c} or \\mathcal{C}. Text inside \\text{...} and words such as \\mathrm{max} are not symbols, and a macro
written by name (\\kNrm) is what the rule asks for, wherever tex() expands it.

What can't come from the registry yet, because no macro names the object or the one that does prints something
else, is listed in ALLOWED with its reason; an entry that matches nothing fails the check, so the list can't go
stale. Strings in a self_test function are test data, not labels.

Usage: uv run python code/figure_labels.py   (or as part of code/notebook_math.py --check)
"""

import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GREEK = set("alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa varkappa lambda mu nu xi pi "
            "varpi rho varrho sigma varsigma tau upsilon phi varphi chi psi omega Gamma Theta Lambda Xi Pi Sigma Upsilon "
            "Phi Psi Omega daleth".split())
DATES = {"t", "T"}  # dates stay raw (rule D)
MATH = re.compile(r"(?<!\\)\$(.+?)(?<!\\)\$", re.S)
STYLED = r"\\(?:mathrm|mathsf|mathbf|mathcal|mathscr|mathfrak|mathbb|boldsymbol|pmb)\{([A-Za-z])\}"

# (file, symbol, why[, where]): a symbol a label may still type, and why. File is relative to the repo; "*" as the
# symbol allows every raw symbol in the file; where, if given, is a pattern the label's math must match.
ALLOWED = [
    ("src/intertemporal_choice/qmodel.py", "*",
     "the q chapter's labels take the registry's names in pull request B, after the registry's release of its rows"),
    ("src/intertemporal_choice/olg.py", "n",
     "population growth: the registry's \\PopnGroRte prints log Xi, the figure and Chris's earlier figures n"),
    ("src/intertemporal_choice/olg.py", "k",
     "the exact new steady state, a double-barred k: the registry's double bar is \\GoldRule, the golden rule",
     r"^\\bar\{\\bar\{k\}\}$"),
    ("src/intertemporal_choice/bubbles.py", "B", "the bubble: no registry row"),
    ("src/intertemporal_choice/accelerator.py", "c",
     "the multiplier's marginal propensity to consume: the registry's \\MPC prints kappa"),
    ("src/intertemporal_choice/accelerator.py", "v", "the accelerator: no registry row"),
    ("src/intertemporal_choice/lucas.py", "\\tau", "persistence: no registry row (\\taxRte is a tax)"),
    ("content/consumption/StickyExpectationsC/StickyExpectationsC.ipynb", "\\mathcal{C}",
     "simulated consumption: the text's \\CLvl prints a bold C"),
    ("content/consumption/StickyExpectationsC/StickyExpectationsC.ipynb", "\\mathcal{B}",
     "simulated bank balances: the text's \\BLvl prints a bold B"),
    ("content/consumption/UncertaintyRiskAversionAndPrudence/UncertaintyRiskAversionAndPrudence.ipynb", "\\alpha",
     "the size of the risk: stays raw by Chris's ruling of 2026-12-17 17:11:36"),
]


def symbols(math: str) -> list[str]:
    """The object symbols a piece of math types: styled letters, Greek letters and bare Latin letters, outside
    \\text{...} and multi-letter \\mathrm words; macros by name are not symbols."""
    math = re.sub(r"\\(?:text|textrm|operatorname|mathrm)\{[A-Za-z][A-Za-z]+\}", " ", math)
    math = re.sub(r"\\(?:text|textrm|operatorname)\{[^{}]*\}", " ", math)
    out = []
    for m in re.finditer(STYLED + r"|\\([A-Za-z]+)|([A-Za-z])", math):
        if m.group(1):
            out.append(m.group(0))
        elif m.group(2):
            if m.group(2) in GREEK:
                out.append("\\" + m.group(2))
        elif m.group(3) not in DATES:
            out.append(m.group(3))
    return out


def strings(source: str) -> list[tuple[int, str]]:
    """(line, text) of each string constant in the code that is not a docstring or in a self_test function."""
    tree = ast.parse(source)
    parents = {child: node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.JoinedStr):  # an f-string, whole: each {value} stands in as 0
            text = "".join(v.value if isinstance(v, ast.Constant) else "0" for v in node.values)
        elif isinstance(node, ast.Constant) and isinstance(node.value, str) and not isinstance(parents.get(node), ast.JoinedStr):
            text = node.value
        else:
            continue
        if "$" not in text or isinstance(parents.get(node), ast.Expr):
            continue  # no math, or a docstring or a bare string
        p = parents.get(node)
        while p is not None and not isinstance(p, ast.FunctionDef):
            p = parents.get(p)
        if p is not None and p.name == "self_test":
            continue
        found.append((node.lineno, text))
    return found


def notebook_code(path: Path) -> str:
    """A notebook's code cells, with IPython's magics (%pip, !uv) as `pass`, so the parser reads them."""
    cells = json.loads(path.read_text())["cells"]
    lines = []
    for c in cells:
        if c["cell_type"] == "code":
            for line in "".join(c["source"]).split("\n"):
                stripped = line.lstrip()
                lines.append(line[: len(line) - len(stripped)] + "pass" if stripped.startswith(("%", "!")) else line)
    return "\n".join(lines)


def sources(root: Path) -> dict[str, str]:
    out = {}
    for p in sorted((root / "src/intertemporal_choice").glob("*.py")):
        if not p.name.startswith("_notation"):
            out[str(p.relative_to(root))] = p.read_text()
    notebooks = sorted((root / "content").rglob("*.ipynb"))
    generated = {p.with_name(p.name.replace("_SST", "")) for p in notebooks if p.name.endswith("_SST.ipynb")}
    for p in notebooks:
        if p not in generated and "_build" not in p.parts:
            out[str(p.relative_to(root))] = notebook_code(p)
    return out


def problems(root: Path = ROOT, allowed=ALLOWED) -> list[str]:
    found, used = [], set()
    for name, source in sources(root).items():
        for line, text in strings(source):
            for math in MATH.findall(text):
                for sym in symbols(math):
                    entry = next((e for e in allowed if e[0] == name and e[1] in ("*", sym)
                                  and (len(e) < 4 or re.search(e[3], math))), None)
                    if entry:
                        used.add(entry)
                    else:
                        found.append(f"{name}:{line}: a label types {sym} in ${math}$: write the object with its "
                                     "macro, through notation.tex(); if no macro names it, add it to ALLOWED in "
                                     "code/figure_labels.py with the reason")
    found += [f"code/figure_labels.py: the ALLOWED entry {e[1]} in {e[0]} ({e[2]}) matches nothing now: remove it"
              for e in allowed if e not in used]
    return found


def self_test() -> list[str]:
    failures = []
    cases = [(r"k_{t+1}", ["k"]), (r"\kNrm_{t+1}", []), (r"\bar{\cNrm}-\alpha", ["\\alpha"]),
             (r"\mathcal{C} + \mathrm{max}\,x", ["\\mathcal{C}", "x"]), (r"\text{risky } c_{T}", ["c"]),
             (r"\Delta\,\log\,\cLvl^{\EmpLbl}_{t+1}", [])]
    for math, want in cases:
        if symbols(math) != want:
            failures.append(f"figure_labels: symbols({math!r}) gave {symbols(math)}, not {want}")
    src = 'def draw(ax, y):\n    ax.set_xlabel(r"$k_t$")\n    ax.set_ylabel(notation.tex(r"$\\kNrm$"))\n' \
          '    ax.text(0, 0, f"$y = {y}$\\nand $c$")\ndef self_test():\n    return "$k$"\n'
    if sorted(t for _, t in strings(src)) != sorted(["$k_t$", "$\\kNrm$", "$y = 0$\nand $c$"]):
        failures.append(f"figure_labels: strings() read {strings(src)}")
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:  # a raw label fails, an allowed one passes, a stale entry fails
        root = Path(tmp)
        (root / "src/intertemporal_choice").mkdir(parents=True)
        (root / "content").mkdir()
        (root / "src/intertemporal_choice/m.py").write_text('def draw(ax):\n    ax.set_xlabel(r"$k_t$")\n')
        if len(problems(root, allowed=[])) != 1:
            failures.append("figure_labels: a raw label was not reported")
        if problems(root, allowed=[("src/intertemporal_choice/m.py", "k", "test")]):
            failures.append("figure_labels: an allowed label was reported")
        if len(problems(root, allowed=[("src/intertemporal_choice/m.py", "k", "test"),
                                       ("src/intertemporal_choice/m.py", "c", "stale")])) != 1:
            failures.append("figure_labels: an ALLOWED entry that matches nothing was not reported")
    return failures


if __name__ == "__main__":
    bad = self_test() + problems()
    for p in bad:
        print(p, file=sys.stderr)
    print("figure labels: " + ("every label takes its symbols from the registry, or is allowed with its reason"
                               if not bad else f"{len(bad)} problem(s)"))
    sys.exit(1 if bad else 0)
