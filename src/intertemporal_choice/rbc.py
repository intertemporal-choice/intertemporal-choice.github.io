"""The Prescott real business cycle chapter's figure: the drawing, kept out of the notebook.

The chapter's notebook, content/dsge/RBC-Prescott/RBC-Prescott.ipynb, shows the economics: it
calibrates the planner's problem, solves it, simulates it and computes how output, hours,
consumption and the wage respond to a productivity shock under each process for productivity.
This module only draws those responses, so the notebook carries no plotting code (the book's rule:
drawing is "mechanics, not insight", and collapsing a cell does not hide it in every viewer).

`python -m intertemporal_choice --self-test` runs `self_test`.
"""

import re

import matplotlib.pyplot as plt
import numpy as np

from intertemporal_choice import notation

# The four panels, in reading order, each titled with the book's symbol for its variable.
TITLES = {
    "output": r"Output $\yNrm$",
    "hours": r"Hours $\labor$",
    "consumption": r"Consumption $\cNrm$",
    "wage": r"Wage $\Wage$",
}


def draw_responses(quarters, responses):
    """Output, hours, consumption and the wage, in percent deviations, quarter by quarter after the
    shock: one panel each, one line per process. `responses` maps each process's label to a dict
    holding the path of each variable in TITLES."""
    fig, axes = plt.subplots(2, 2, figsize=(8.5, 5.5), sharex=True)
    for ax, (variable, title) in zip(axes.flat, TITLES.items()):
        for label, paths in responses.items():
            ax.plot(quarters, paths[variable], label=label)
        ax.axhline(0, color="gray", linewidth=0.6)
        ax.set_title(notation.tex(title))
    for ax in axes[:, 0]:
        ax.set_ylabel("percent")
    for ax in axes[1]:
        ax.set_xlabel("quarters after the shock")
    axes[0, 1].legend()
    fig.tight_layout()
    return fig


def self_test() -> list[str]:
    failures = []
    quarters = np.arange(6)
    responses = {"rising": {v: 0.1 * quarters for v in TITLES}, "falling": {v: -0.1 * quarters for v in TITLES}}
    fig = draw_responses(quarters, responses)
    axes = fig.axes
    if len(axes) != 4:
        failures.append(f"rbc: draw_responses made {len(axes)} panels, not 4")
    for ax, variable in zip(axes, TITLES):
        # each process's line, then the zero line
        if len(ax.lines) != len(responses) + 1:
            failures.append(f"rbc: the {variable} panel has {len(ax.lines)} lines, not {len(responses) + 1}")
        elif not np.allclose(ax.lines[0].get_ydata(), responses["rising"][variable]):
            failures.append(f"rbc: the {variable} panel does not draw the path it was given")
        book_macros = re.findall(r"\\[A-Za-z]+", TITLES[variable])  # \yNrm and the like, which matplotlib can't print
        if any(m in ax.get_title() for m in book_macros):
            failures.append(f"rbc: the {variable} panel's title keeps a book macro: {ax.get_title()!r}")
    legends = [ax for ax in axes if ax.get_legend() is not None]
    if len(legends) != 1 or [t.get_text() for t in legends[0].get_legend().get_texts()] != list(responses):
        failures.append("rbc: the figure should carry one legend naming each process")
    plt.close(fig)
    return failures
