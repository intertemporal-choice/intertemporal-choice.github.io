"""The book's figure style, and `save`, which every figure cell ends with.

A chapter keeps its figures as files in the `figures/` folder beside it, drawn by the
notebook in the same folder. `save(fig, name)` writes `figures/<name>.png` and shows the
same bytes as the cell's one and only output, so the notebook's committed output and the
file the chapter uses are one picture. It closes the figure so the inline backend cannot
display it a second time. The figures are committed, and the build compares what a
re-run draws with what is committed, so the file must be the same bytes whenever the
picture is the same:

  - matplotlib's default PNG metadata carries its own version, which would change every
    file on every upgrade; `save` strips it (nothing else in a PNG varies);
  - the size and resolution are fixed here, not left to the notebook's environment.

`figures/` is resolved from the working directory, which Jupyter and the build both set to
the notebook's folder. PNG rather than SVG because the LaTeX export includes images with
\\includegraphics, which needs a raster or PDF file; an SVG would need a converter.

In the browser copy (JupyterLite, which runs Pyodide), matplotlib 3.10 warns that "The width
parameter as float was deprecated" whenever it lays out or draws math text, although matplotlib
itself passes integers there; ordinary Python with the same matplotlib does not. The warning is a
false alarm that a reader can do nothing about, so `use_book_style` silences it there, and only it.
"""

import io
import re
import sys
import warnings
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt

DPI = 200
FOLDER = "figures"
NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")

RC = {
    "figure.figsize": (6.4, 4.0),
    "font.size": 11,
    "axes.titlesize": 12,
    "axes.labelsize": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.frameon": False,
    "lines.linewidth": 1.8,
    "text.usetex": False,
}
FALSE_ALARM = r"The \w+ parameter as float was deprecated in Matplotlib 3\.10"  # see the docstring


def use_book_style() -> None:
    """Apply the book's rcParams. Call once, after the imports."""
    matplotlib.rcParams.update(RC)
    if sys.platform == "emscripten":  # the browser copy
        _ignore_false_alarm()


def _ignore_false_alarm() -> None:
    warnings.filterwarnings("ignore", message=FALSE_ALARM, category=matplotlib.MatplotlibDeprecationWarning)


def png_bytes(fig) -> bytes:
    """Render a figure to PNG at the book's resolution, with no varying metadata."""
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=DPI, bbox_inches="tight", metadata={"Software": None})
    return buffer.getvalue()


# Matplotlib draws \underline from 3.11 on. The browser's (JupyterLite's Pyodide) is older, and stops at it, so there
# \underline{x} in a figure's text is drawn as \underset{\_}{x}, the nearest it can: x over a low rule.
UNDERLINE = re.compile(r"\\underline\{((?:[^{}]|\{[^{}]*\})*)\}")
HAS_UNDERLINE = tuple(matplotlib.__version_info__[:2]) >= (3, 11)


def without_underline(text: str) -> str:
    """`text` with each \\underline{x} written \\underset{\\_}{x}, which matplotlib before 3.11 can draw."""
    return UNDERLINE.sub(lambda m: r"\underset{\_}{" + m.group(1) + "}", text)


def portable_mathtext(fig) -> None:
    """In place, before `fig` is drawn: its texts written so that this matplotlib can draw them (UNDERLINE)."""
    if HAS_UNDERLINE:
        return
    from matplotlib.text import Text

    for t in fig.findobj(Text):
        if "\\underline" in t.get_text():
            t.set_text(without_underline(t.get_text()))


def save(fig, name: str, folder: str | Path = FOLDER) -> None:
    """Write `<folder>/<name>.png`, show it as the cell's only output, close `fig`.

    Returns nothing, so that a cell ending in `style.save(...)` has the image as its only
    output and no echoed value beside it.
    """
    if not NAME.match(name):
        raise ValueError(f"figure name {name!r}: letters, digits, - and _ only")
    portable_mathtext(fig)
    data = png_bytes(fig)
    plt.close(fig)
    path = Path(folder) / f"{name}.png"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    try:
        from IPython import get_ipython
        from IPython.display import Image, display
    except ImportError:
        return
    if get_ipython() is not None:  # in a notebook: the figure is the cell's one output
        display(Image(data))


def self_test() -> list[str]:
    import tempfile

    failures = []
    use_book_style()

    def draw():
        fig, ax = plt.subplots()
        ax.plot([0, 1], [0, 1], label="line")
        ax.set_title("t")
        ax.legend()
        return fig

    first, second = png_bytes(draw()), png_bytes(draw())
    plt.close("all")
    if not first.startswith(b"\x89PNG\r\n\x1a\n"):
        failures.append("style: png_bytes did not produce a PNG")
    if first != second:
        failures.append("style: two renders of the same figure differ")
    if b"Software" in first or b"Matplotlib" in first:
        failures.append("style: the PNG carries matplotlib's version metadata")
    with tempfile.TemporaryDirectory() as tmp:
        if save(draw(), "Test", tmp) is not None:
            failures.append("style: save returned a value, which a notebook cell would echo")
        path = Path(tmp) / "Test.png"
        if not path.is_file() or path.read_bytes() != first:
            failures.append("style: save did not write the rendered bytes to <folder>/<name>.png")
        if plt.get_fignums():
            failures.append("style: a figure was left open after save")
        for bad in ("a b", "../x", "", ".hidden"):
            try:
                save(draw(), bad, tmp)
                failures.append(f"style: save accepted the name {bad!r}")
            except ValueError:
                plt.close("all")
    # the browser's false alarm is silenced, for each parameter it names, and nothing else is
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        _ignore_false_alarm()
        for name in ("width", "height", "x", "y", "x0"):
            warnings.warn(f"The {name} parameter as float was deprecated in Matplotlib 3.10 and will be removed "
                          f"in 3.12. Use int({name}) instead.", matplotlib.MatplotlibDeprecationWarning)
        warnings.warn("Another deprecation", matplotlib.MatplotlibDeprecationWarning)
    if [str(w.message) for w in caught] != ["Another deprecation"]:
        failures.append("style: the browser filter does not silence exactly matplotlib's float-parameter false alarm")
    got = without_underline(r"$\underline{\mathrm{v}}(m, c) + \underline{x}$")
    if got != r"$\underset{\_}{\mathrm{v}}(m, c) + \underset{\_}{x}$":
        failures.append(f"style: \\underline was not rewritten for an older matplotlib: {got}")
    if without_underline(r"$\bar{v}$") != r"$\bar{v}$":
        failures.append("style: a label without \\underline was changed")
    return failures
