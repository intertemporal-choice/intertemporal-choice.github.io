"""Assert the built site is servable, and its figures are what their notebooks draw, before
it is published.

`myst build` exits 0 on a site whose every stylesheet 404s. That happened on 2026-09-09:
the repository moved to `<org>.github.io`, which serves from the domain root, while
`BASE_URL` still carried the old project-site prefix. Every asset path was one directory
too deep, the build reported success, and the deployed page rendered unstyled with MyST's
own "Site not loading correctly?" banner.

So the deploy gate cannot be the build's exit code. This checks the output instead:

  1. index.html exists and carries real content
  2. no asset path is prefixed with the repository name, which is the signature of a
     BASE_URL meant for a project site being used on a root-served one
  3. the expected number of pages were emitted, not counting the forwarding pages that
     code/write_redirects.py adds for moved URLs

It also enforces that every figure a chapter shows is drawn by the notebook beside it,
content/<part>/<Chapter>/<Chapter>.ipynb, into the chapter's figures/ folder (see
code/build_site.py). MyST does not: a figure whose file is stale builds and deploys. So:

  4. every figure is exactly one image: `figures/<name>.png` beside a chapter that has its
     notebook, `/content/<part>/<Chapter>/figures/<name>.png` drawn by that chapter's notebook
     (a Supplemental Note showing a chapter's figure, its caption linking the notebook), or an
     image listed in code/figure_exemptions.txt; no notebook output is
     embedded, and no image appears outside a figure unless it is exempt
  5. the exemptions list stays honest: each entry has a kind (`exception`, data that cannot
     be obtained; `pending`, not yet ported; `remote`, drawn by a REMARK whose CI regenerates
     and checks it) and a reason, is used by a current page, and every file under
     content/figures/ is listed. A `remote` entry is a raw.githubusercontent.com/econ-ark/
     URL pinned to a full commit SHA, never a branch or a tag, and its reason names the
     repository (econ-ark/<repo>) that draws it; any other image from the web is rejected.
     REMARKs only: DemARKs do not check their figures, so a chapter redraws them itself
  6. every notebook in the build sits beside its chapter, is listed in toc.yml as a child of
     that chapter, and carries outputs; and both the chapter and the notebook's own page link
     to open the notebook in Colab and in Binder (Chris, 2026-10-12), so a reader can run it
     without installing anything; and so does the caption of every figure the notebook draws
     (Chris, 2026-10-21: "the caption of each figure or table should have a link to the notebook").
     A figure marked `:class: note-under` states them once instead: its note ends with a
     "[live version]" link to a margin note on its page, and that margin note carries the links
     (Chris, 2026-11-27, 22:11:09 EST: "Let's make a first marginfootnote that indicates the links
     for the notebook that generates the figures, and then the last sentence of the notes for each
     figure can just be "[live version]" with a link to that first marginnote"; asked whether the
     check should require it, 23:02:44 EST: "yes require such a link")
  7. the figures are current. A notebook the build re-ran (its code or the environment
     changed) redrew its figures over the committed files, so a file that now differs from
     the committed one beyond a small tolerance means the notebook was changed without its
     figures being re-run and committed; a figure drawn but never committed fails too. The
     tolerance allows the pixel or two of antialiasing that differs between machines.

It also checks that links to labeled targets land (Chris, 2026-10-16):

  8. every target MyST lists in myst.xref.json (each labeled equation, heading, figure, table,
     proof and fact, and each heading's implicit anchor) carries its id in the served page.
     MyST records a target's id in the page data whether or not the theme renders it, and a
     browser can only land on an id in the HTML. Until 2026-10-16 the Math Facts boxes rendered
     with no id, so every #fact- link opened the page at its top while the build passed

And that margin notes stay in the margin (Chris, 2026-11-30, 10:03:51 EST: "add the verify_build
guard too"):

  9. no margin note (an aside in the page's tree) sits inside a list item. The theme draws such a
     note over the list instead of beside it: until 2026-11-30 the three notes in the Endogenous
     chapter's nested list of steady-state growth cases covered the list's text. Working on the
     tree catches every way of writing the note, at any indentation

And that a function is written as one (Chris, 2026-11-30, 11:13:23 EST: "Our universal notational convention is
that functions are upright Roman letters, and quantities are italic"; 11:39:55 EST: it applies to "the entire book
and all the connected handouts"). PROPOSED, not yet approved:

  10. a function's macro (\\cFunc, \\vFunc, \\uFunc, \\VFuncCts, \\vCntn, ...) takes its argument wherever it stands for a
      number. It may go without one where it names the function itself (alone in its math), inside a derivative
      (\\partial \\vFunc, d\\vFunc), or as what is chosen (\\max_{\\{\\cFunc\\}}); any other use without an argument must
      be listed in code/function_argument_exemptions.txt, by page and token

`--self-test` runs every check against synthetic bad input and fails if any check passes
it, so a check that has silently stopped discriminating is caught rather than trusted.

Usage: uv run python code/verify_build.py [--self-test]
"""

import argparse
import io
import json
import logging
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

logging.basicConfig(level=logging.INFO, format="%(message)s", force=True)
log = logging.getLogger(__name__)

BUILD = Path("_build/html")
REPO_SLUG = "intertemporal-choice.github.io"
GITHUB_REPO = f"intertemporal-choice/{REPO_SLUG}"
MIN_BYTES = 2000
MIN_PAGES = 40
EXEMPTIONS = Path("code/figure_exemptions.txt")
FIGURES = Path("content/figures")
KINDS = {"exception", "pending", "remote"}
# A remote figure comes from an Econ-ARK REMARK, pinned to a commit:
# raw.githubusercontent.com/econ-ark/<repo>/<40-hex SHA>/<path>. DemARKs do not qualify (Chris, 2026-10-12):
# their CI does not check their figures, so a chapter draws a DemARK figure in its own notebook.
PINNED_REMOTE = re.compile(r"^https://raw\.githubusercontent\.com/(econ-ark)/([^/]+)/[0-9a-f]{40}/\S+\.(?:png|svg)$")
# RMS difference over 0-255 pixel values below which a redrawn figure counts as the same.
TOLERANCE = 3.0

ASSET = re.compile(r'(?:href|src)="(/[^"]*)"')
REFRESH = re.compile(r'<meta http-equiv="refresh"', re.IGNORECASE)
CHAPTER_LOCATION = re.compile(r"^/content/[^/]+/([^/]+)/index\.md$")
# Another chapter's figure, shown on a page that is not that chapter (a Supplemental Note).
CHAPTER_FIGURE = re.compile(r"^/(content/[^/]+/([^/]+))/figures/[A-Za-z0-9][A-Za-z0-9_-]*\.png$")
NOTEBOOK_LOCATION = re.compile(r"^/content/[^/]+/([^/]+)/\1\.ipynb$")
FIGURE_FILE = re.compile(r"^figures/[A-Za-z0-9][A-Za-z0-9_-]*\.png$")


def bad_prefixes(html: str, slug: str) -> list[str]:
    """Asset paths that start with the repository name, one directory too deep."""
    return sorted({p for p in ASSET.findall(html) if p.startswith(f"/{slug}/")})


def is_redirect(html: str) -> bool:
    """A forwarding page written by code/write_redirects.py, which is not a page of the book."""
    return bool(REFRESH.search(html))


def check(build: Path, slug: str) -> list[str]:
    failures = []

    index = build / "index.html"
    if not index.exists():
        return [f"{index} does not exist"]

    html = index.read_text(errors="ignore")
    if len(html) < MIN_BYTES:
        failures.append(f"index.html is {len(html)} bytes, under the {MIN_BYTES} floor")

    stale = bad_prefixes(html, slug)
    if stale:
        failures.append(
            f"{len(stale)} asset paths prefixed with /{slug}/, e.g. {stale[0]}"
        )

    pages = [
        p
        for p in build.rglob("*.html")
        if not is_redirect(p.read_text(errors="ignore"))
    ]
    if len(pages) < MIN_PAGES:
        failures.append(
            f"only {len(pages)} html pages built, under the {MIN_PAGES} floor"
        )

    return failures


# ---------------------------------------------------------------- figures from notebooks


def parse_exemptions(text: str) -> tuple[dict[str, tuple[str, str]], list[str]]:
    """`kind path reason` lines, one per static figure allowed to stay a static image."""
    entries, problems = {}, []
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        parts = line.split(None, 2)
        if len(parts) < 3:
            problems.append(f"{EXEMPTIONS} line {n}: expected 'kind path reason', got {line.strip()!r}")
            continue
        kind, path, reason = parts
        if kind not in KINDS:
            problems.append(f"{EXEMPTIONS} line {n}: kind {kind!r} is not one of {sorted(KINDS)}")
        remote = path.startswith(("http://", "https://"))
        if remote != (kind == "remote"):
            problems.append(f"{EXEMPTIONS} line {n}: only a `remote` entry may be a URL, and a `remote` entry must be one")
        elif remote:
            m = PINNED_REMOTE.match(path)
            if not m:
                problems.append(
                    f"{EXEMPTIONS} line {n}: {path} is not a raw.githubusercontent.com/econ-ark/ URL pinned"
                    " to a full commit SHA (a branch or a tag can move)"
                )
            elif f"{m.group(1)}/{m.group(2)}" not in reason:
                problems.append(f"{EXEMPTIONS} line {n}: the reason must name {m.group(1)}/{m.group(2)}, the repository that draws it")
        if path in entries:
            problems.append(f"{EXEMPTIONS} line {n}: {path} is listed twice")
        entries[path] = (kind, reason.strip())
    return entries, problems


def current_pages(build: Path) -> dict[str, dict]:
    """The page records of the pages the site currently has (stale JSON left behind is not)."""
    project = json.loads((build / "config.json").read_text())["projects"][0]
    slugs = [p["slug"] for p in project.get("pages", []) if "slug" in p]
    if project.get("index"):
        slugs.append(project["index"])
    return {s: json.loads((build / f"{s}.json").read_text()) for s in slugs if (build / f"{s}.json").exists()}


def descendants(node):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from descendants(value)
    elif isinstance(node, list):
        for value in node:
            yield from descendants(value)


def is_output(node: dict) -> bool:
    return node.get("type") == "output" and "jupyter_data" in node


def notebook_beside(repo: Path, location: str) -> bool:
    """Whether the page at `location` is a chapter index with its notebook beside it."""
    m = CHAPTER_LOCATION.match(location)
    return bool(m) and (repo / location.lstrip("/")).parent.joinpath(f"{m.group(1)}.ipynb").is_file()


def drawing_notebook(repo: Path, src: str) -> str | None:
    """The notebook that draws another chapter's figure at `src`, relative to the repository, if it exists."""
    m = CHAPTER_FIGURE.match(src)
    if not m:
        return None
    rel = f"{m.group(1)}/{m.group(2)}.ipynb"
    return rel if (repo / rel).is_file() else None


LIVE_VERSION = "[live version]"
NOT_TARGETS = {"cite", "citeGroup", "crossReference", "footnoteReference", "link"}  # carry identifiers, but name others


def text_of(node) -> str:
    return "".join(n.get("value", "") for n in descendants(node) if n.get("type") == "text")


def live_version_target(fig: dict) -> str | None:
    """The identifier a figure's note links to with its closing "[live version]", if the note ends with one."""
    legends = [c for c in fig.get("children", []) if isinstance(c, dict) and c.get("type") == "legend"]
    paragraphs = [n for n in descendants(legends[-1]) if n.get("type") == "paragraph"] if legends else []
    if not paragraphs:
        return None
    tail = [c for c in paragraphs[-1].get("children", [])
            if not (c.get("type") == "text" and not c.get("value", "").strip())]
    last = tail[-1] if tail else {}
    if text_of(last).strip() != LIVE_VERSION:
        return None
    if last.get("type") == "crossReference":
        return last.get("identifier")
    url = str(last.get("url", "")) if last.get("type") == "link" else ""
    return url[1:].lower() if url.startswith("#") else None


def margin_targets(mdast) -> dict[str, dict]:
    """Each target inside a margin note (an aside), its identifier mapped to that note."""
    targets = {}
    for aside in (n for n in descendants(mdast) if n.get("type") == "aside"):
        for n in descendants(aside):
            if n.get("identifier") and n.get("type") not in NOT_TARGETS:
                targets[n["identifier"]] = aside
    return targets


def figure_problems(slug: str, location: str, mdast, exempt: dict, used: set, repo: Path) -> list[str]:
    """Figures that are not one image drawn by the chapter's notebook or exempt."""
    problems = []
    margin_notes = margin_targets(mdast)

    def launch_urls(fig, name) -> tuple[set[str] | None, str]:
        """The links that count for a figure's launch links, and where they are: its caption's, or, for a
        note-under figure, those of the margin note its note's closing "[live version]" links to. None, with
        the problem reported, if a note-under figure's note has no such link."""
        if "note-under" not in str(fig.get("class") or "").split():
            return link_urls(fig), "caption"
        target = live_version_target(fig)
        if target is None:
            problems.append(f'{slug}: {name} is note-under, but its note does not end with a "{LIVE_VERSION}"'
                            " link to the margin note that links its notebook")
            return None, ""
        if target not in margin_notes:
            problems.append(f'{slug}: {name}\'s "{LIVE_VERSION}" links to {target!r}, which is not in a margin note'
                            " on its page")
            return None, ""
        return link_urls(margin_notes[target]), f'margin note (its "{LIVE_VERSION}" target, {target})'

    def check_launch(fig, name, rel) -> None:
        urls, where = launch_urls(fig, name)
        if urls is None:
            return
        for service, url in launch_links(rel).items():
            if url not in urls:
                problems.append(f"{slug}: {name}'s {where} has no link to open {rel} in {service} ({url})")

    def image_problem(src: str | None, what: str) -> None:
        src = src or ""
        if src.startswith(("http://", "https://")):
            used.add(src)
            if exempt.get(src, ("",))[0] != "remote":
                problems.append(
                    f"{slug}: {what} is the remote image {src}; list it in {EXEMPTIONS} as a `remote`"
                    " figure pinned to a commit, or draw it in the chapter's notebook"
                )
        elif src.startswith(f"/{FIGURES}/"):
            used.add(src)
            if src not in exempt:
                problems.append(
                    f"{slug}: {what} is the static image {src}; draw it in the chapter's"
                    f" notebook or list it in {EXEMPTIONS}"
                )
        elif FIGURE_FILE.match(src):
            if not notebook_beside(repo, location):
                problems.append(
                    f"{slug}: {what} uses {src}, but the page is not a chapter with its notebook"
                    " beside it (content/<part>/<Chapter>/<Chapter>.ipynb)"
                )
        elif CHAPTER_FIGURE.match(src):
            if not drawing_notebook(repo, src):
                problems.append(
                    f"{slug}: {what} uses {src}, but no notebook beside that chapter draws it"
                    " (content/<part>/<Chapter>/<Chapter>.ipynb)"
                )
        else:
            problems.append(
                f"{slug}: {what} uses {src!r}, which is neither figures/<name>.png beside the"
                " chapter nor an exempt image"
            )

    def one_figure(fig: dict) -> None:
        name = f"figure {fig.get('label') or '(unlabelled)'}"
        nodes = list(descendants(fig.get("children", [])))
        images = [n for n in nodes if n.get("type") == "image"]
        if any(is_output(n) for n in nodes):
            problems.append(f"{slug}: {name} embeds a notebook output; chapters use the file the notebook saves")
        if len(images) != 1:
            problems.append(f"{slug}: {name} shows {len(images)} images, not one")
            return
        if images[0].get("placeholder"):
            problems.append(f"{slug}: {name} falls back to a placeholder image")
        src = images[0].get("urlSource") or images[0].get("url") or ""
        image_problem(src, name)
        chapter = CHAPTER_LOCATION.match(location)
        if FIGURE_FILE.match(src) and chapter and notebook_beside(repo, location):
            # A figure drawn by the chapter's notebook links to it in its caption.
            check_launch(fig, name, f"{Path(location.lstrip('/')).parent}/{chapter.group(1)}.ipynb")
        drawn_by = drawing_notebook(repo, src)
        if drawn_by:
            # Another chapter's figure links, in its caption, to the notebook that draws it.
            check_launch(fig, name, drawn_by)

    def visit(node) -> None:
        if isinstance(node, list):
            for value in node:
                visit(value)
        elif isinstance(node, dict):
            if node.get("type") == "container" and node.get("kind") == "figure":
                one_figure(node)
                return
            if node.get("type") == "image":
                image_problem(node.get("urlSource") or node.get("url"), "an image outside any figure")
            for value in node.values():
                visit(value)

    visit(mdast)
    return problems


def exemption_problems(entries: dict, used: set, figure_files: list[str]) -> list[str]:
    problems = [
        f"{path} is listed in {EXEMPTIONS} but no current page shows it"
        for path in entries
        if path not in used
    ]
    problems += [f"{f} is not listed in {EXEMPTIONS}" for f in figure_files if f not in entries]
    return problems


def toc_parents(toc: str) -> dict[str, str | None]:
    """Every file in toc.yml, mapped to the file it is listed under (None at the top)."""
    parents: dict[str, str | None] = {}

    def walk(entries, parent):
        for entry in entries or []:
            if not isinstance(entry, dict):
                continue
            file = entry.get("file")
            if isinstance(file, str):
                parents[file] = parent
            walk(entry.get("children"), file if isinstance(file, str) else parent)

    walk((yaml.safe_load(toc) or {}).get("project", {}).get("toc"), None)
    return parents


def launch_links(rel: str) -> dict[str, str]:
    """The links that open the notebook at `rel` (relative to the repository) in Colab and Binder."""
    return {
        "Colab": f"https://colab.research.google.com/github/{GITHUB_REPO}/blob/main/{rel}",
        "Binder": f"https://mybinder.org/v2/gh/{GITHUB_REPO}/main?labpath={rel}",
    }


def link_urls(mdast) -> set[str]:
    return {n.get("url") for n in descendants(mdast) if n.get("type") == "link"}


def notebook_problems(pages: dict[str, dict], toc: str) -> list[str]:
    parents = toc_parents(toc)
    by_location = {record.get("location"): (slug, record) for slug, record in pages.items()}
    listed = [f for f in parents if f.endswith(".ipynb")]
    problems, built = [], 0
    for slug, record in pages.items():
        if record.get("kind") != "Notebook":
            continue
        location = record.get("location", "")
        if not NOTEBOOK_LOCATION.match(location):
            problems.append(
                f"{slug}: notebook page {location} is not content/<part>/<Chapter>/<Chapter>.ipynb"
                " beside its chapter"
            )
            continue
        built += 1
        rel = location.lstrip("/")
        chapter = str(Path(rel).parent / "index.md")
        if parents.get(rel) != chapter:
            problems.append(f"{slug}: {rel} is not listed in toc.yml as a child of {chapter}")
        if not any(is_output(n) for n in descendants(record.get("mdast"))):
            problems.append(f"{slug}: notebook carries no cell output: committed without outputs?")
        chapter_slug, chapter_record = by_location.get("/" + chapter, (chapter, {}))
        for where, mdast in ((slug, record.get("mdast")), (chapter_slug, chapter_record.get("mdast"))):
            urls = link_urls(mdast)
            for service, url in launch_links(rel).items():
                if url not in urls:
                    problems.append(f"{where}: no link to open {rel} in {service} ({url})")
    if built != len(listed):
        problems.append(
            f"{len(listed)} notebooks are listed in toc.yml but {built} were built as notebooks"
            " (is a kernelspec missing?)"
        )
    return problems


def check_figures(build: Path, repo: Path) -> list[str]:
    exemptions = repo / EXEMPTIONS
    entries, problems = parse_exemptions(exemptions.read_text() if exemptions.exists() else "")
    pages = current_pages(build)
    used: set = set()
    for slug, record in pages.items():
        problems += figure_problems(slug, record.get("location", ""), record.get("mdast"), entries, used, repo)
    figure_files = [
        "/" + str(p.relative_to(repo))
        for p in sorted((repo / FIGURES).rglob("*"))
        if p.is_file() and not p.name.startswith(".")
    ]
    problems += exemption_problems(entries, used, figure_files)
    problems += notebook_problems(pages, (repo / "toc.yml").read_text())
    return problems


# ---------------------------------------------------------------- figures are current


def rms_difference(a: bytes, b: bytes) -> float | None:
    """RMS difference between two PNGs over 0-255 pixel values; None if their sizes differ."""
    import numpy as np
    from PIL import Image

    first, second = Image.open(io.BytesIO(a)).convert("RGBA"), Image.open(io.BytesIO(b)).convert("RGBA")
    if first.size != second.size:
        return None
    diff = np.asarray(first, dtype=float) - np.asarray(second, dtype=float)
    return float(np.sqrt((diff**2).mean()))


# Every chapter's figure files, as a git pathspec (`:(glob)` keeps `*` from crossing `/`),
# so that a figure deleted from the working tree is reported as well as one changed.
FIGURE_PATHSPEC = ":(glob)content/*/*/figures/*.png"


def git_status(repo: Path, pathspec: str = FIGURE_PATHSPEC) -> dict[str, str]:
    """Path -> the two status letters of `git status --porcelain`, for paths that have any."""
    out = subprocess.run(
        ["git", "status", "--porcelain", "--untracked-files=all", "--", pathspec],
        cwd=repo, capture_output=True, text=True, check=True,
    ).stdout
    return {line[3:]: line[:2] for line in out.splitlines() if len(line) > 3}


def committed(repo: Path, path: str) -> bytes | None:
    done = subprocess.run(["git", "show", f"HEAD:{path}"], cwd=repo, capture_output=True)
    return done.stdout if done.returncode == 0 else None


def figure_freshness(repo: Path) -> list[str]:
    """Figures whose file no longer matches what is committed: see check 7."""
    problems = []
    for path, status in sorted(git_status(repo).items()):
        if status == "??" or status.startswith("A"):
            problems.append(f"{path} was drawn but is not committed: commit it")
            continue
        if "M" not in status and "D" not in status:
            continue
        before = committed(repo, path)
        if before is None or "D" in status:
            problems.append(f"{path} is committed but was deleted or replaced: run the notebook and commit")
            continue
        rms = rms_difference(before, (repo / path).read_bytes())
        if rms is None:
            problems.append(f"{path}: the notebook now draws a different size from the committed file: commit it")
        elif rms > TOLERANCE:
            problems.append(
                f"{path}: the notebook draws a different figure from the committed one"
                f" (RMS difference {rms:.1f} > {TOLERANCE}): run it and commit its figures"
            )
        else:
            log.info("%s: redrawn within tolerance of the committed file (RMS %.2f)", path, rms)
    return problems


# ---------------------------------------------------------------- anchors


def anchor_problems(build: Path) -> list[str]:
    """Targets in myst.xref.json whose id is missing from the served page."""
    xref = build / "myst.xref.json"
    if not xref.exists():
        return [f"{xref} does not exist"]
    pages: dict[Path, str | None] = {}
    problems = []
    for ref in json.loads(xref.read_text())["references"]:
        if ref.get("kind") == "page":
            continue
        anchor = ref.get("html_id") or ref["identifier"]
        page = build / ref["url"].lstrip("/") / "index.html"
        if page not in pages:
            pages[page] = page.read_text(errors="ignore") if page.exists() else None
        if pages[page] is None:
            problems.append(f"{ref['url']}#{anchor}: the page was not built")
        elif f'id="{anchor}"' not in pages[page]:
            problems.append(
                f"{ref['url']}#{anchor}: the {ref['kind']} has no id in the served page, so a link to it"
                " opens the page at its top (a Math Fact must sit inside its ::::{div})"
            )
    return problems


# ---------------------------------------------------------------- margin notes


def margins_in_lists(slug: str, mdast) -> list[str]:
    """Margin notes (asides) inside a list item, which the theme draws over the list."""
    problems = []

    def visit(node, in_item: bool) -> None:
        if isinstance(node, list):
            for child in node:
                visit(child, in_item)
            return
        if not isinstance(node, dict):
            return
        if node.get("type") == "aside" and in_item:
            pieces = (n.get("value", "") if n.get("type") == "text" else f"${n.get('value', '')}$"
                      for n in descendants(node) if n.get("type") in ("text", "inlineMath"))
            words = " ".join("".join(pieces).split()[:8])
            problems.append(
                f'{slug}: a margin note inside a list item ("{words} ..."); the theme draws it over the list,'
                " so move it out of the list"
            )
            return
        in_item = in_item or node.get("type") == "listItem"
        for value in node.values():
            visit(value, in_item)

    visit(mdast, False)
    return problems


# ---------------------------------------------------------------- functions take their arguments (PROPOSED)


FUNCTION_EXEMPTIONS = Path("code/function_argument_exemptions.txt")
FUNCTION_MACRO = re.compile(r"\\(?:[a-zA-Z]Func|cEndFunc|CEndFunc|uFuncInv|muFuncInv|cFuncAbove|cFuncBelow|cCntn|vCntn|"
                            r"CCntn|VCntn|VFuncCts|valfn|Value|prodFunc|ProdFunc|uFuncOuter|pdf|cdf|utilFunc)(?![A-Za-z])")
SCRIPT = re.compile(r"\s*(?:\\prime|'|\}|[_^](?:\{(?:[^{}]|\{[^{}]*\})*\}|\\[A-Za-z]+|[A-Za-z0-9]))")
ARGUMENT = re.compile(r"\s*(?:\(|\\left\s*\(|\\[bB]ig[lg]?\s*\()")


def function_token(value: str, start: int, end: int) -> tuple[str, int]:
    """The macro at value[start:end] with the subscripts, superscripts and primes after it, and where they end."""
    i = end
    while (m := SCRIPT.match(value, i)) and m.end() > i:
        i = m.end()
    token = value[start:i].strip()
    while token.count("}") > token.count("{"):  # a brace closing an accent around the macro, \bar{\cFunc}
        token = token[:token.rindex("}")] + token[token.rindex("}") + 1:]
    return token.strip(), i


def functions_without_arguments(value: str) -> list[str]:
    """Each function macro in one piece of math that stands without its argument where it may not."""
    found = []
    for m in FUNCTION_MACRO.finditer(value):
        token, i = function_token(value, m.start(), m.end())
        if ARGUMENT.match(value, i):
            continue
        before = value[:m.start()].rstrip()
        rest = re.sub(r"\\(?:bar|hat|tilde|check|underline|overline|Max|Min)\{", "", value)
        if re.fullmatch(r"\s*" + re.escape(token) + r"[\s}]*", rest) or re.fullmatch(r"[\s{}]*", re.sub(re.escape(token), "", rest, 1)):
            continue  # the math names the function itself
        if re.search(r"(\\partial|\bd)\s*(\\(underline|overline|bar|hat|tilde|Max|Min)\{)?$", before):
            continue  # inside a derivative, of the function or of its decorated form (the registry's \Max and \Min too)
        if re.search(r"\\\{\s*$", before):
            continue  # what is chosen, \max_{\{\cFunc\}}
        found.append(token)
    return found


def parse_function_exemptions(text: str) -> set[tuple[str, str]]:
    """(location, token) pairs: a page's location (/content/...) and a function token it may write without an argument."""
    pairs = set()
    for line in text.splitlines():
        line = line.split(" #", 1)[0].strip()
        if line and not line.startswith("#"):
            location, token = line.split(None, 1)
            pairs.add((location, token.strip()))
    return pairs


def function_problems(build: Path, repo: Path) -> list[str]:
    exempt = parse_function_exemptions((repo / FUNCTION_EXEMPTIONS).read_text() if (repo / FUNCTION_EXEMPTIONS).exists() else "")
    problems = []
    for slug, record in current_pages(build).items():
        location = record.get("location", "")
        for node in descendants(record.get("mdast")):
            if node.get("type") in ("math", "inlineMath"):
                for token in functions_without_arguments(node.get("value", "")):
                    if (location, token) not in exempt:
                        problems.append(f"{location}: {token} without its argument in ${node['value'][:60]}$; a function takes "
                                        "its argument, or (\\cdot); else list it in " + str(FUNCTION_EXEMPTIONS))
    return problems


def margin_problems(build: Path) -> list[str]:
    return [p for slug, record in current_pages(build).items() for p in margins_in_lists(slug, record.get("mdast"))]


# ---------------------------------------------------------------- self-tests



def self_test_site() -> list[str]:
    failures = []
    if not bad_prefixes(f'<a href="/{REPO_SLUG}/build/app.css">', REPO_SLUG):
        failures.append("stale-prefix check did not fire on a stale prefix")
    if bad_prefixes('<a href="/build/app.css">', REPO_SLUG):
        failures.append("stale-prefix check fired on a correct root path")
    if not is_redirect('<meta http-equiv="refresh" content="0; url=/content/numerical">'):
        failures.append("a forwarding page was counted as a page of the book")
    if is_redirect('<meta charset="utf-8"><title>Envelope</title>'):
        failures.append("a page of the book was taken for a forwarding page")
    if not check(Path("/nonexistent"), REPO_SLUG):
        failures.append("missing-index check did not fire")
    return failures


# Synthetic page nodes for the figure self-test.
def _fig(*children, label="fig:t", cls=None):
    return {"type": "container", "kind": "figure", "label": label, "children": list(children), **({"class": cls} if cls else {})}


def _img(src, placeholder=False):
    return {"type": "image", "urlSource": src, **({"placeholder": True} if placeholder else {})}


def _out(*mimes):
    return {"type": "outputs", "children": [{"type": "output", "jupyter_data": {"data": {m: "x" for m in mimes}}}]}


def self_test_figures() -> list[str]:
    failures = []
    png, static = ("image/png", "text/plain"), "/content/figures/A/a.png"
    sha = "0123456789abcdef0123456789abcdef01234567"
    remote = f"https://raw.githubusercontent.com/econ-ark/REMARK/{sha}/figures/r.png"
    exempt = {
        static: ("pending", "port to a notebook beside the chapter"),
        remote: ("remote", "drawn and checked by econ-ark/REMARK's CI"),
    }
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "repo"
        chapter = repo / "content/part/A"
        (chapter / "figures").mkdir(parents=True)
        (chapter / "index.md").write_text("# A\n")
        (chapter / "A.ipynb").write_text("{}")
        (chapter / "figures/a.png").write_bytes(b"png")
        (repo / "content/part/B").mkdir()
        (repo / "content/part/B/index.md").write_text("# B\n")  # a chapter folder with no notebook
        (repo / FIGURES / "A").mkdir(parents=True)
        (repo / FIGURES / "A/a.png").write_bytes(b"png")
        (repo / "code").mkdir()
        (repo / EXEMPTIONS).write_text(f"pending {static} port to a notebook beside the chapter\n")
        toc = (
            "project:\n  toc:\n    - file: content/a.md\n    - file: content/part/A/index.md\n"
            "      children:\n        - file: content/part/A/A.ipynb\n    - file: content/part/B/index.md\n"
        )
        (repo / "toc.yml").write_text(toc)
        at_a, at_b, plain = "/content/part/A/index.md", "/content/part/B/index.md", "/content/a.md"
        caption = {"type": "caption", "children": [{"type": "link", "url": u} for u in launch_links("content/part/A/A.ipynb").values()]}
        colab_caption = {"type": "caption", "children": [{"type": "link", "url": launch_links("content/part/A/A.ipynb")["Colab"]}]}

        def live(target="a-notebook", last=True, as_link=False):
            """A note ending (or not, `last=False`) with "[live version]" linking `target`."""
            ref = ({"type": "link", "url": f"#{target}"} if as_link else {"type": "crossReference", "identifier": target})
            ref["children"] = [{"type": "text", "value": LIVE_VERSION}]
            tail = [ref, {"type": "text", "value": " "}] + ([] if last else [{"type": "text", "value": "More."}])
            return {"type": "legend", "children": [{"type": "paragraph", "children": [{"type": "text", "value": "Note: x. "}, *tail]}]}

        def margin(links=caption["children"], target="a-notebook"):
            return {"type": "aside", "children": [{"type": "paragraph", "identifier": target, "children": list(links)}]}

        def page(*children):
            return {"type": "root", "children": list(children)}

        under = lambda note, src="figures/a.png": _fig(_img(src), note, cls="note-under")

        good = {
            "a notebook-drawn figure beside its chapter": (at_a, _fig(_img("figures/a.png"), caption)),
            "an exempt static image": (plain, _fig(_img(static))),
            "an exempt remote image pinned to a commit": (at_a, _fig(_img(remote))),
            "another chapter's figure, linked to the notebook that draws it": (plain, _fig(_img("/content/part/A/figures/a.png"), caption)),
            'a note-under figure whose note ends with "[live version]" to the margin note that links the notebook': (
                at_a, page(margin(), under(live()))),
            'the same, with "[live version]" a plain link to the margin note': (at_a, page(margin(), under(live(as_link=True)))),
            "another chapter's note-under figure, whose margin note links the notebook that draws it": (
                plain, page(margin(), under(live(), "/content/part/A/figures/a.png"))),
        }
        bad = {
            "an embedded notebook output": (at_a, _fig(_out(*png))),
            "a figure with two images": (at_a, _fig(_img("figures/a.png"), _img("figures/b.png"))),
            "an unlisted static image": (plain, _fig(_img("/content/figures/B/b.png"))),
            "an empty figure": (at_a, _fig({"type": "_lift"})),
            "a placeholder": (at_a, _fig(_img("figures/a.png", placeholder=True), caption)),
            "a notebook-drawn figure whose caption has no launch links": (at_a, _fig(_img("figures/a.png"))),
            "a notebook-drawn figure whose caption links Colab but not Binder": (at_a, _fig(_img("figures/a.png"), colab_caption)),
            "a figures/ file on a chapter with no notebook": (at_b, _fig(_img("figures/x.png"))),
            "a figures/ file on a page that is not a chapter": (plain, _fig(_img("figures/x.png"))),
            "an image from somewhere else": (at_a, _fig(_img("../pictures/a.png"))),
            "an unlisted image outside a figure": (plain, {"type": "root", "children": [_img("/x.png")]}),
            "an unlisted remote image": (at_a, _fig(_img(remote.replace("/r.png", "/s.png")))),
            "another chapter's figure whose caption has no launch links": (plain, _fig(_img("/content/part/A/figures/a.png"))),
            "another chapter's figure whose caption links Colab but not Binder": (plain, _fig(_img("/content/part/A/figures/a.png"), colab_caption)),
            "a figure from a chapter with no notebook": (plain, _fig(_img("/content/part/B/figures/x.png"), caption)),
            "an unmarked figure whose page, but not its caption, links the notebook": (
                at_a, {"type": "root", "children": [{"type": "paragraph", "children": caption["children"]},
                                                    _fig(_img("figures/a.png"))]}),
            "a note-under figure whose page doesn't link the notebook": (at_a, _fig(_img("figures/a.png"), cls="note-under")),
            'a note-under figure whose page links the notebook, but whose note has no "[live version]"': (
                at_a, page({"type": "paragraph", "children": caption["children"]}, under(None))),
            'a note-under figure whose "[live version]" is not the note\'s last words': (at_a, page(margin(), under(live(last=False)))),
            'a note-under figure whose "[live version]" links a paragraph outside any margin note': (
                at_a, page({"type": "paragraph", "identifier": "a-notebook", "children": caption["children"]}, under(live()))),
            'a note-under figure whose "[live version]" links a margin note that links Colab but not Binder': (
                at_a, page(margin(colab_caption["children"]), under(live()))),
            'a note-under figure whose "[live version]" links a target that is not there': (at_a, page(margin(), under(live("elsewhere")))),
        }
        for name, (location, node) in good.items():
            if figure_problems("p", location, node, exempt, set(), repo):
                failures.append(f"figure check rejected {name}: {figure_problems('p', location, node, exempt, set(), repo)}")
        for name, (location, node) in bad.items():
            if not figure_problems("p", location, node, exempt, set(), repo):
                failures.append(f"figure check accepted {name}")

        for name, text in {
            "a missing reason": "pending /content/figures/A/a.png\n",
            "an unknown kind": "maybe /content/figures/A/a.png some reason\n",
            "a duplicate": f"pending {static} r\npending {static} r\n",
            "a remote figure on a branch": "remote https://raw.githubusercontent.com/econ-ark/REMARK/main/figures/r.png econ-ark/REMARK\n",
            "a remote figure on a tag": "remote https://raw.githubusercontent.com/econ-ark/REMARK/v1.1.0/figures/r.png econ-ark/REMARK\n",
            "a remote figure on a short SHA": "remote https://raw.githubusercontent.com/econ-ark/REMARK/0123456/figures/r.png econ-ark/REMARK\n",
            "a remote figure from another host": f"remote https://example.org/econ-ark/REMARK/{sha}/r.png econ-ark/REMARK\n",
            "a remote figure outside econ-ark": f"remote https://raw.githubusercontent.com/someone/REMARK/{sha}/r.png someone/REMARK\n",
            "a remote figure whose reason names no repository": f"remote {remote} drawn elsewhere\n",
            "a URL under a non-remote kind": f"exception {remote} econ-ark/REMARK\n",
            "a remote kind on a local path": f"remote {static} econ-ark/REMARK\n",
        }.items():
            if not parse_exemptions(text)[1]:
                failures.append(f"exemptions parser accepted {name}")
        if parse_exemptions(f"# comment\n\npending {static} port it # soon\n")[1]:
            failures.append("exemptions parser rejected a comment, a blank line or a # in a reason")
        if parse_exemptions(f"remote {remote} drawn and checked by econ-ark/REMARK's CI\n")[1]:
            failures.append("exemptions parser rejected a remote figure pinned to a commit")
        if not exemption_problems(exempt, set(), []):
            failures.append("an exemption no page uses was accepted")
        if not exemption_problems({}, set(), [static]):
            failures.append("a file under content/figures missing from the exemptions was accepted")
        if toc_parents(toc) != {"content/a.md": None, "content/part/A/index.md": None, "content/part/A/A.ipynb": "content/part/A/index.md", "content/part/B/index.md": None}:
            failures.append(f"toc parents misread: {toc_parents(toc)}")

        # End to end on a synthetic build.
        build = Path(tmp) / "html"
        build.mkdir()
        nb_loc = "/content/part/A/A.ipynb"

        def page(slug, kind, location, mdast):
            (build / f"{slug}.json").write_text(json.dumps({"kind": kind, "location": location, "mdast": mdast}))

        def write_config(slugs):
            (build / "config.json").write_text(json.dumps({"projects": [{"index": "index", "pages": [{"slug": s} for s in slugs]}]}))

        launch = {"type": "paragraph", "children": [{"type": "link", "url": u} for u in launch_links(nb_loc[1:]).values()]}
        colab_only = {"type": "paragraph", "children": [{"type": "link", "url": launch_links(nb_loc[1:])["Colab"]}]}

        def reset():
            page("index", "Article", "/README.md", {"type": "root", "children": []})
            page("content.a", "Article", plain, _fig(_img(static)))
            page("content.part.a", "Article", at_a, {"type": "root", "children": [_fig(_img("figures/a.png"), caption), launch]})
            page("content.part.a.a", "Notebook", nb_loc, {"type": "root", "children": [_out(*png), launch]})
            page("content.old", "Notebook", "/content/old.ipynb", {"children": []})  # stale, not current
            write_config(["content.a", "content.part.a", "content.part.a.a"])

        reset()
        if check_figures(build, repo):
            failures.append(f"end-to-end check rejected a good build: {check_figures(build, repo)}")
        cases = {
            "a notebook built without outputs": lambda: page("content.part.a.a", "Notebook", nb_loc, {"children": []}),
            "a notebook not beside a chapter": lambda: (page("content.b", "Notebook", "/content/b.ipynb", _out(*png)), write_config(["content.a", "content.part.a", "content.part.a.a", "content.b"])),
            "a listed notebook that was not built as one": lambda: page("content.part.a.a", "Article", nb_loc, _out(*png)),
            "a notebook not listed under its chapter": lambda: (repo / "toc.yml").write_text(toc.replace("      children:\n        - file: content/part/A/A.ipynb\n", "    - file: content/part/A/A.ipynb\n")),
            "a chapter with no launch links for its notebook": lambda: page("content.part.a", "Article", at_a, _fig(_img("figures/a.png"))),
            "a notebook page with no launch links": lambda: page("content.part.a.a", "Notebook", nb_loc, _out(*png)),
            "a chapter that links Colab but not Binder": lambda: page("content.part.a", "Article", at_a, {"type": "root", "children": [_fig(_img("figures/a.png")), colab_only]}),
        }
        for name, spoil in cases.items():
            reset()
            (repo / "toc.yml").write_text(toc)
            spoil()
            if not check_figures(build, repo):
                failures.append(f"end-to-end check accepted {name}")
    return failures


def self_test_freshness() -> list[str]:
    failures = []
    from PIL import Image

    def png(shade: int, size=(40, 30), spot: int | None = None) -> bytes:
        image = Image.new("RGB", size, (shade, shade, shade))
        if spot is not None:
            image.putpixel((0, 0), (spot, spot, spot))
        buffer = io.BytesIO()
        image.save(buffer, format="PNG")
        return buffer.getvalue()

    if rms_difference(png(100), png(100)) != 0.0:
        failures.append("identical images do not have RMS difference 0")
    if rms_difference(png(100), png(100, size=(41, 30))) is not None:
        failures.append("images of different sizes were compared")
    if not 0 < rms_difference(png(100), png(100, spot=110)) < TOLERANCE:
        failures.append("a one-pixel change is not within tolerance")
    if rms_difference(png(100), png(0)) <= TOLERANCE:
        failures.append("a wholly different image is within tolerance")

    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@x", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@x"}

    def git(*args, cwd):
        subprocess.run(["git", *args], cwd=cwd, env=env, check=True, capture_output=True)

    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp)
        figures = repo / "content/part/A/figures"
        figures.mkdir(parents=True)
        (figures / "a.png").write_bytes(png(100))
        git("init", "-q", "-b", "main", cwd=repo)
        git("add", "-A", cwd=repo)
        git("commit", "-q", "-m", "figures", cwd=repo)
        if figure_freshness(repo):
            failures.append(f"an unchanged figure was rejected: {figure_freshness(repo)}")
        (figures / "a.png").write_bytes(png(100, spot=110))
        if figure_freshness(repo):
            failures.append("a figure redrawn within tolerance was rejected")
        (figures / "a.png").write_bytes(png(0))
        if not figure_freshness(repo):
            failures.append("a figure that differs from the committed one was accepted")
        (figures / "a.png").write_bytes(png(100, size=(41, 30)))
        if not figure_freshness(repo):
            failures.append("a figure of a new size was accepted")
        (figures / "a.png").write_bytes(png(100))
        (figures / "b.png").write_bytes(png(50))
        if not figure_freshness(repo):
            failures.append("a drawn but uncommitted figure was accepted")
        (figures / "b.png").unlink()
        (figures / "a.png").unlink()
        if not figure_freshness(repo):
            failures.append("a deleted committed figure was accepted")
    return failures


def self_test_anchors() -> list[str]:
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        build = Path(tmp)
        if not anchor_problems(build):
            failures.append("a build with no myst.xref.json was accepted")
        page = build / "content" / "facts"
        page.mkdir(parents=True)
        (page / "index.html").write_text('<h2 id="intro">Intro</h2><div id="fact-a"><aside>A</aside></div><aside>B</aside>')
        refs = [
            {"kind": "page", "url": "/content/facts"},
            {"kind": "heading", "identifier": "intro", "url": "/content/facts", "implicit": True},
            {"kind": "div", "identifier": "fact:a", "html_id": "fact-a", "url": "/content/facts"},
        ]
        (build / "myst.xref.json").write_text(json.dumps({"references": refs}))
        if anchor_problems(build):
            failures.append("targets whose ids are in the page were rejected")
        refs.append({"kind": "admonition", "identifier": "fact:b", "html_id": "fact-b", "url": "/content/facts"})
        refs.append({"kind": "equation", "identifier": "eq:c", "html_id": "eq-c", "url": "/content/gone"})
        (build / "myst.xref.json").write_text(json.dumps({"references": refs}))
        found = anchor_problems(build)
        if not any("#fact-b:" in p for p in found):
            failures.append("a target with no id in its page was accepted")
        if not any("#eq-c:" in p for p in found):
            failures.append("a target on a page that was not built was accepted")
        if len(found) != 2:
            failures.append(f"anchor check reported {len(found)} problems, expected 2: {found}")
    return failures


def self_test_margins() -> list[str]:
    failures = []
    note = {"type": "aside", "kind": "margin", "children": [{"type": "paragraph", "children": [{"type": "text", "value": "Exact opposite of facts."}]}]}
    item = lambda *children: {"type": "listItem", "children": list(children)}
    lst = lambda *items: {"type": "list", "ordered": True, "children": list(items)}
    root = lambda *children: {"type": "root", "children": list(children)}
    text = {"type": "paragraph", "children": [{"type": "text", "value": "A case."}]}
    bad = {
        "a margin note inside a list item": root(lst(item(text, note))),
        "a margin note in a list nested inside a list item": root(lst(item(text, lst(item(text, note))))),
    }
    good = {
        "a margin note at the top level": root(note, lst(item(text))),
        "a margin note after a list": root(lst(item(text)), note),
    }
    for name, mdast in bad.items():
        found = margins_in_lists("p", mdast)
        if not found:
            failures.append(f"margin check accepted {name}")
        elif "p:" not in found[0] or "Exact opposite of facts" not in found[0]:
            failures.append(f"margin check's message names neither the page nor the note: {found[0]}")
    for name, mdast in good.items():
        if margins_in_lists("p", mdast):
            failures.append(f"margin check rejected {name}")
    return failures


def self_test_functions() -> list[str]:
    failures = []
    bad = {
        "a value function standing as a number": r"\VFunc_{t} = \max \{\uFunc(\cNrm_{t})\}",
        "a consumption function equal to a formula": r"\cFunc_{1} = \frac{\bNbr_{1}+\hNbr_{1}}{1+\DiscFac}",
        "marginal utility at a date, written as a number": r"\uFunc^{c}_{t} = \DiscFac\Rfree \vFunc^{m}_{t+1}",
    }
    good = {
        "a function with its argument": r"\VFunc_{t}(\mNrm_{t}) = \max \{\uFunc(\cNrm_{t})\}",
        "a derivative's argument after its primes": r"\uFunc^{\prime}(\cNrm_{t}) = \VFuncCts'(\kNrm)",
        "the function named alone": r"\vFunc_{t+1}",
        "an accented function named alone": r"\bar{\cFunc}",
        "an accented function with its argument": r"\bar{\cFunc}(\mNrm) = \MPC(\mNrm-1+\hNrm)",
        "a partial derivative of the function": r"\partial \vFunc_{t}/\partial \mNrm_{t}",
        "the function chosen": r"\max_{\{\CFunc\}_{t}^{T}} \uFunc(\CNrm_{t})",
    }
    for name, value in bad.items():
        if not functions_without_arguments(value):
            failures.append(f"function check accepted {name}")
    for name, value in good.items():
        if functions_without_arguments(value):
            failures.append(f"function check rejected {name}: {functions_without_arguments(value)}")
    pairs = parse_function_exemptions("# comment\n/content/a.md \\uFunc^{c}_{t}  # marginal utility\n")
    if pairs != {("/content/a.md", "\\uFunc^{c}_{t}")}:
        failures.append(f"function exemptions misread: {pairs}")
    return failures


def self_test() -> bool:
    """Every check must reject input it is supposed to reject."""
    failures = self_test_site() + self_test_figures() + self_test_freshness() + self_test_anchors() + self_test_margins() + self_test_functions()
    for f in failures:
        log.error("SELF-TEST FAIL: %s", f)
    log.info("self-test %s", "FAILED" if failures else "passed")
    return not failures


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        sys.exit(0 if self_test() else 1)

    repo = Path(".")
    problems = check(BUILD, REPO_SLUG)
    if not problems:
        problems = check_figures(BUILD, repo) + figure_freshness(repo) + anchor_problems(BUILD) + margin_problems(BUILD) + function_problems(BUILD, repo)
    for p in problems:
        log.error("FAIL: %s", p)
    if problems:
        sys.exit(1)
    log.info(
        "built site looks servable: index.html ok, asset paths root-relative,"
        " every figure drawn by its notebook or exempt, and current; every labeled target has its id;"
        " no margin note inside a list; every function with its argument or exempt"
    )
