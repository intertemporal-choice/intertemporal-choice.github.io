"""Build the in-browser copies of the figure notebooks: a JupyterLite site, served at /lite/.

JupyterLite runs Python in the browser (Pyodide), so a reader opens a notebook and runs it
with nothing installed and no server, e.g.
https://intertemporal-choice.github.io/lite/notebooks/index.html?path=Fisher2Period.ipynb

Only notebooks whose packages Pyodide has can go here: numpy, scipy, matplotlib and ipywidgets
are enough for those in NOTEBOOKS. HARK cannot run in a browser (it needs numba), so a notebook that
uses it stays with Colab and Binder.

Each notebook is published as the book has it, except that the reader, who is already running
it, sees the economics straight away:

  - the frontmatter cell, which MyST reads and Jupyter would show as a stray heading, becomes
    the title, followed by one line telling the reader to run all the cells;
  - the cell with the links that open the notebook elsewhere is dropped, and so are cells tagged
    `remove-cell`, such as the checks of a chapter's numbers, which the book's build runs;
  - the bootstrap cell, whose `%pip install` from GitHub Pyodide cannot do, is dropped. The book's
    package, which is pure Python, is copied beside the notebooks, and the site's configuration
    (jupyter-lite.json) loads ipywidgets, which Pyodide lacks, when the page starts;
  - the kernelspec names JupyterLite's own kernel, `python`, instead of the book's `python3`, which
    JupyterLite does not have; otherwise it asks the reader to choose a kernel before anything runs.

Each version of what is published keeps the readers' copies in a store of its own (see
storage_name), so an update reaches a reader who has run a notebook before. And every page asks the
server, each time it starts, whether the site's settings and files have changed (see REVALIDATE),
so an update reaches a reader as soon as it is published, not up to ten minutes later.

`--self-test` checks those changes against a synthetic notebook, the store's name and the pages.

Usage: python code/build_lite.py OUTPUT_DIR   (CI: _build/html/lite, after the MyST build)
       python code/build_lite.py --self-test
"""

import argparse
import hashlib
import json
import logging
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(message)s", force=True)
log = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "code" / "jupyterlite"  # jupyter-lite.json: the site's name and settings
PACKAGE = ROOT / "src" / "intertemporal_choice"
NOTEBOOKS = [
    "content/consumption/Fisher2Period/Fisher2Period.ipynb",
    "content/asset_pricing/Portfolio-CRRA/Portfolio-CRRA.ipynb",
    "content/consumption/OLGModel/OLGModel.ipynb",
    "content/consumption/SocSecAndKAccum/SocSecAndKAccum.ipynb",
    "content/asset_pricing/Bubbles/Bubbles.ipynb",
    "content/asset_pricing/LucasAssetPrice/LucasAssetPrice.ipynb",
    "content/growth/RamseyCassKoopmans/RamseyCassKoopmans.ipynb",
    "content/growth/RCKWithGov/RCKWithGov.ipynb",
    "content/growth/BlanchardFiniteHorizon/BlanchardFiniteHorizon.ipynb",
    "content/investment/qModel/qModel.ipynb",
    "content/consumption/TractableBufferStock/TractableBufferStock.ipynb",
    "content/dsge/BrockMirman/BrockMirman.ipynb",
    "content/dsge/RBC-Prescott/RBC-Prescott.ipynb",
    "content/consumption/Envelope/Envelope.ipynb",
]
BROWSER_KERNEL = {"name": "python", "display_name": "Python (Pyodide)", "language": "python"}
RUN_FIRST = "**First, choose Run \u2192 Run All Cells in the menu above.**"
SLIDERS = " The sliders appear below the figures."  # for a notebook with sliders (skip-execution cells)
FRONTMATTER = re.compile(r"\A\s*---\n(.*?)\n---\s*\Z", re.S)
TITLE = re.compile(r'^title:\s*"?(.*?)"?\s*$', re.M)
# GitHub Pages tells browsers to keep every file for ten minutes (max-age=600), and JupyterLite reads
# its settings and the notebooks with fetch(), which takes the browser's copy while it is fresh, even
# on a hard reload. So for ten minutes after a deploy a reader could get the old settings and the old
# notebook (2026-10-27, 08:31-08:41, in Chris's Chrome). This script, first in each page's head, makes
# the page's fetches ask the server each time; an unchanged file costs a "304 Not Modified".
REVALIDATE_MARK = "<!-- build_lite: revalidate -->"
REVALIDATE = REVALIDATE_MARK + """
    <script>
      (() => {
        const fetch = window.fetch.bind(window);
        window.fetch = (input, init = {}) => fetch(input, init.cache ? init : { ...init, cache: "no-cache" });
      })();
    </script>"""


def text(cell: dict) -> str:
    return "".join(cell.get("source", ""))


def for_the_browser(nb: dict) -> dict:
    """The notebook as a reader in the browser should see it: title, how to run it, then the economics."""
    cells = nb.get("cells") or []
    m = FRONTMATTER.match(text(cells[0])) if cells and cells[0].get("cell_type") in ("markdown", "raw") else None
    if not m:
        return nb
    title = TITLE.search(m.group(1))
    name = title.group(1).removeprefix("Figures: ") if title else ""
    links = lambda c: c.get("cell_type") == "markdown" and "colab.research.google.com" in text(c) and "mybinder.org" in text(c)
    bootstrap = lambda c: c.get("cell_type") == "code" and "import intertemporal_choice" in text(c) and "%pip install" in text(c)
    removed = lambda c: "remove-cell" in (c.get("metadata") or {}).get("tags", [])  # checks the build runs
    kept = [c for c in cells[1:] if not links(c) and not bootstrap(c) and not removed(c)]
    sliders = any("skip-execution" in (c.get("metadata") or {}).get("tags", []) for c in kept)
    nb["cells"] = [
        {"cell_type": "markdown", "id": cells[0].get("id", "title"), "metadata": {}, "source": f"# {name}"},
        {"cell_type": "markdown", "id": "run-first", "metadata": {}, "source": RUN_FIRST + (SLIDERS if sliders else "")},
    ] + kept
    nb.setdefault("metadata", {})["kernelspec"] = dict(BROWSER_KERNEL)
    return nb


def stage(folder: Path) -> None:
    for rel in NOTEBOOKS:
        nb = json.loads((ROOT / rel).read_text())
        (folder / Path(rel).name).write_text(json.dumps(for_the_browser(nb), indent=1, ensure_ascii=False) + "\n")
    shutil.copytree(PACKAGE, folder / PACKAGE.name, ignore=shutil.ignore_patterns("__pycache__"))


def storage_name(folder: Path) -> str:
    """The name of the browser's store for the readers' copies of the notebooks, which changes with
    what is published. JupyterLite saves a notebook a reader has run in the browser, and from then
    on opens that copy instead of the site's. So a reader who had run one kept it after an update,
    beside the new package: on 2026-10-27 the OLG notebook of the evening before failed with a
    TypeError against the new olg.py. Under a new name each version opens as published, and a
    reader's changes last as long as the version they were made in."""
    digest = hashlib.sha256()
    for path in sorted(p for p in folder.rglob("*") if p.is_file()):
        digest.update(path.relative_to(folder).as_posix().encode() + b"\0" + path.read_bytes() + b"\0")
    return f"JupyterLite Storage - Intertemporal Choice {digest.hexdigest()[:12]}"


def build(output: Path) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        contents = Path(tmp) / "contents"
        contents.mkdir()
        stage(contents)
        config = json.loads((CONFIG / "jupyter-lite.json").read_text())
        config["jupyter-config-data"]["contentsStorageName"] = storage_name(contents)
        # Build in the temporary folder, so the build's own cache (.jupyterlite.doit.db) stays out
        # of the repository.
        (Path(tmp) / "jupyter-lite.json").write_text(json.dumps(config, indent=2) + "\n")
        subprocess.run(
            ["jupyter", "lite", "build", "--contents", str(contents), "--output-dir", str(output.resolve()),
             "--no-sourcemaps"],
            cwd=tmp, check=True,
        )
    pages = revalidate(output)
    if REVALIDATE_MARK not in (output / "notebooks" / "index.html").read_text():
        raise SystemExit("build_lite: the notebook page does not ask the server for fresh files")
    log.info("JupyterLite site with %d notebooks in %s; %d pages ask for fresh files", len(NOTEBOOKS), output, pages)


def revalidate(output: Path) -> int:
    """Put REVALIDATE first in the head of every page of the built site; returns how many pages."""
    pages = 0
    for page in sorted(output.rglob("index.html")):
        text = page.read_text()
        if REVALIDATE_MARK in text or "<head>" not in text:
            continue
        page.write_text(text.replace("<head>", "<head>\n    " + REVALIDATE, 1))
        pages += 1
    return pages


def self_test() -> bool:
    nb = {"cells": [
        {"cell_type": "markdown", "id": "a", "metadata": {},
         "source": '---\ntitle: "Figures: The Fisher Two-Period Problem"\nexecute:\n  depends_on_env: [IC_EXEC_ENV]\n---'},
        {"cell_type": "markdown", "id": "l", "metadata": {},
         "source": "Open it in [Colab](https://colab.research.google.com/x) or [Binder](https://mybinder.org/x)."},
        {"cell_type": "markdown", "id": "e", "metadata": {}, "source": "The consumer has ..."},
        {"cell_type": "code", "id": "b", "metadata": {}, "outputs": [], "execution_count": None,
         "source": "try:\n    import intertemporal_choice\nexcept ImportError:\n    %pip install -q git+https://example"},
        {"cell_type": "code", "id": "c", "metadata": {}, "source": "x = 1", "outputs": [], "execution_count": None},
        {"cell_type": "code", "id": "k", "metadata": {"tags": ["remove-cell"]}, "source": "assert True",
         "outputs": [], "execution_count": None},
        {"cell_type": "code", "id": "s", "metadata": {"tags": ["skip-execution"]}, "source": "slider()",
         "outputs": [], "execution_count": None},
    ]}
    out = for_the_browser(json.loads(json.dumps(nb)))
    failures = []
    sources = [c["source"] for c in out["cells"]]
    if sources[:2] != ["# The Fisher Two-Period Problem", RUN_FIRST + SLIDERS]:
        failures.append(f"the notebook should open with its title and RUN_FIRST with the sliders, not {sources[:2]!r}")
    if out["cells"][2:] != [nb["cells"][2], nb["cells"][4], nb["cells"][6]]:
        failures.append("the links and bootstrap cells were not the only ones dropped")
    no_sliders = json.loads(json.dumps(nb))
    no_sliders["cells"] = no_sliders["cells"][:-1]
    if for_the_browser(no_sliders)["cells"][1]["source"] != RUN_FIRST:
        failures.append("a notebook without sliders is told that the sliders appear below the figures")
    if out.get("metadata", {}).get("kernelspec") != BROWSER_KERNEL:
        failures.append("the browser's copy does not name JupyterLite's kernel")
    plain = {"cells": [{"cell_type": "markdown", "id": "a", "metadata": {}, "source": "# Already a title"}]}
    if for_the_browser(json.loads(json.dumps(plain))) != plain:
        failures.append("a notebook without frontmatter changed")
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        (folder / "a.ipynb").write_text("{}")
        (folder / "pkg").mkdir()
        (folder / "pkg" / "m.py").write_text("x = 1\n")
        first, again = storage_name(folder), storage_name(folder)
        (folder / "pkg" / "m.py").write_text("x = 2\n")
        changed = storage_name(folder)
    if first != again:
        failures.append("the store's name differs for the same files")
    if changed == first:
        failures.append("the store's name did not change when the package did")
    with tempfile.TemporaryDirectory() as tmp:
        site = Path(tmp)
        (site / "notebooks").mkdir()
        page = "<html>\n<head>\n    <title>t</title>\n    <script>start()</script>\n</head>\n</html>\n"
        (site / "notebooks" / "index.html").write_text(page)
        (site / "fragment").mkdir()
        (site / "fragment" / "index.html").write_text("<p>no head</p>\n")
        first, again = revalidate(site), revalidate(site)
        patched = (site / "notebooks" / "index.html").read_text()
        if (first, again) != (1, 0) or patched.count(REVALIDATE_MARK) != 1:
            failures.append(f"revalidate patched {first} pages, then {again}; the page has the script {patched.count(REVALIDATE_MARK)} times")
        if patched.index(REVALIDATE_MARK) > patched.index("start()"):
            failures.append("revalidate's script does not come before the page's own")
        if (site / "fragment" / "index.html").read_text() != "<p>no head</p>\n":
            failures.append("revalidate changed a page without a head")
    missing = [rel for rel in NOTEBOOKS if not (ROOT / rel).is_file()]
    if missing:
        failures.append(f"listed notebooks that do not exist: {missing}")
    for f in failures:
        log.error("build_lite self-test: %s", f)
    if not failures:
        log.info("build_lite self-test: ok")
    return not failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("output", nargs="?", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return 0 if self_test() else 1
    if not args.output:
        parser.error("OUTPUT_DIR is required")
    build(args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
