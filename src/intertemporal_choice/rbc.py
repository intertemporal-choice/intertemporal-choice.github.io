"""The Prescott real business cycle chapter's figures: the drawing, kept out of the notebook.

The chapter's notebook, content/dsge/RBC-Prescott/RBC-Prescott.ipynb, shows the economics: it
calibrates the planner's problem, solves it, simulates it, and runs the Brock-Mirman chapter's two
experiments, a fall in productivity that lasts for good and one that lasts a single quarter. This
module only draws each experiment's output and hours, so the notebook carries no plotting code (the
book's rule: drawing is "mechanics, not insight", and collapsing a cell does not hide it in every
viewer).

`python -m intertemporal_choice --self-test` runs `self_test`.
"""

import re

import matplotlib.pyplot as plt
import numpy as np

from intertemporal_choice import notation

# The two series each experiment follows, as Brock-Mirman's figures follow log output.
SERIES = {
    "output": r"Output $\yNrm$",
    "hours": r"Hours $\labor$",
}

# Output's dots are filled and hours' are rings around them, so where the two coincide, as at zero
# before the shock, both show, in print as well as in color.
MARKERS = {
    "output": dict(markersize=4),
    "hours": dict(markersize=7, markerfacecolor="none", markeredgewidth=1.2),
}


def draw_experiment(quarters, responses, levels=None):
    """One experiment, drawn as Brock-Mirman's figures draw theirs: output and hours, in percent deviations
    from their paths without the shock, one mark per quarter, the shock arriving in quarter t (0).
    `responses` holds the path of each variable in SERIES; `levels` maps values to mark with a dashed
    line to their labels, such as the level output approaches."""
    fig, ax = plt.subplots(figsize=(8.5, 8.5 / 1.618))
    for i, (variable, label) in enumerate(SERIES.items()):
        ax.plot(quarters, responses[variable], "o", color=f"C{i}", label=notation.tex(label), **MARKERS[variable])
    ax.axhline(0, color="gray", linestyle="--", linewidth=0.6)
    for level, label in (levels or {}).items():
        ax.axhline(level, color="gray", linestyle="--", linewidth=0.6)
        ax.annotate(notation.tex(label), xy=(1, level), xycoords=("axes fraction", "data"),
                    xytext=(4, 0), textcoords="offset points", va="center")
    ticks = [q for q in quarters if q >= 0 and q % 10 == 0]
    ax.set_xticks(ticks, ["$t$"] + [f"$t+{q}$" for q in ticks[1:]])
    ax.set_xlabel("Quarter", loc="right")
    ax.set_ylabel("percent", loc="top", rotation=0)
    ax.legend(frameon=False)
    return fig


def self_test() -> list[str]:
    failures = []
    quarters = np.arange(-2, 12)
    responses = {"output": 0.1 * np.maximum(quarters, 0), "hours": -0.1 * np.maximum(quarters, 0)}
    fig = draw_experiment(quarters, responses, {1.5: r"$1/\labShare$"})
    ax = fig.axes[0]
    if len(fig.axes) != 1:
        failures.append(f"rbc: draw_experiment made {len(fig.axes)} panels, not 1")
    series = [line for line in ax.lines if line.get_linestyle() == "None"]  # the dots, not the dashed levels
    if len(series) != len(SERIES):
        failures.append(f"rbc: draw_experiment drew {len(series)} series, not {len(SERIES)}")
    for line, variable in zip(series, SERIES):
        if not np.allclose(line.get_ydata(), responses[variable]):
            failures.append(f"rbc: the {variable} series is not the path it was given")
    dots = dict(zip(SERIES, series))
    if len(dots) == len(SERIES) and not (dots["hours"].get_markerfacecolor() == "none"
                                         and dots["hours"].get_markersize() > dots["output"].get_markersize()):
        failures.append("rbc: hours' marks are not rings around output's dots, so where the two coincide one hides the other")
    levels =sorted(line.get_ydata()[0] for line in ax.lines if line.get_linestyle() == "--")
    if levels != [0, 1.5]:
        failures.append(f"rbc: the dashed levels are {levels}, not the zero line and the level asked for")
    labels = [t.get_text() for t in ax.get_xticklabels()]
    if labels[:2] != ["$t$", "$t+10$"]:
        failures.append(f"rbc: the quarters are not labeled from t: {labels}")
    texts = [ax.get_legend().get_texts()[i].get_text() for i in range(len(SERIES))] + [a.get_text() for a in ax.texts]
    book_macros = {m for label in [*SERIES.values(), r"$1/\labShare$"] for m in re.findall(r"\\[A-Za-z]+", label)}
    if any(m in text for m in book_macros for text in texts):
        failures.append(f"rbc: a label keeps a book macro, which matplotlib can't print: {texts}")
    plt.close(fig)
    return failures
