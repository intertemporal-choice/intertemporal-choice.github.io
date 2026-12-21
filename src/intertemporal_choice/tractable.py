"""A Tractable Model of Buffer Stock Saving: the notebook's figures, kept out of its notebook.

The notebook, content/consumption/TractableBufferStock/TractableBufferStock.ipynb, shows the economics:
the parameters, the solution by reverse shooting, the loci, growth rates and paths each figure plots, and
the checks on the solution. It computes them with its own functions and passes them here. This module
only draws: axes, labels, arrows and annotations.

`sliders` lets a reader change the model's parameters and watch the phase diagram, re-solved by the notebook's
own `solve` and redrawn on fixed axes as each slider moves, with the chapter's log-utility approximation to the target
beside the exact target. It replaces DemARK's TractableBufferStock-Interactive (Chris, 2026-11-28: one notebook per
chapter, its slider code kept here).

`python -m intertemporal_choice --self-test` runs `self_test`. Besides the drawing, it checks the
notebook's solver, `models.tractable_buffer_stock`, against HARK's TractableConsumerType when HARK is
installed, as it is in the book's own environment.
"""

import itertools

import numpy as np

from intertemporal_choice import notation, slider_check

M_TARG = r"\hat{m}"
M_LABEL = notation.tex(r"$\mNrm^{\EmpLbl}_{t}$")
C_LABEL = notation.tex(r"$\cNrm^{\EmpLbl}_{t}$")
THORN_LABEL = notation.tex(r"$\CRRA^{-1}(\rfree-\discRte) \approx \mathrm{þ}$")
UNLINED = dict(facecolor="white", edgecolor="none", pad=1)  # hides the line behind a label

# The sliders: name -> (first value, lowest, highest, step, label, readout format). The first values are the chapter's
# benchmark; the interest factor stays at its 1.03. The ranges are narrow enough that, on axes holding the target of
# every combination, the first picture's target is about 55 percent of the way across (Chris, 2026-10-27, of the OLG
# sliders: ranges "too wide, with the result that the figures often occupy too little of the available space"), and
# wide enough to reach log utility, where the approximation is meant to hold, and a fall in the time preference rate.
TARGET = {
    "rho": (2.0, 1.0, 2.4, 0.1, "relative risk aversion ϱ", ".1f"),
    "theta": (0.10, 0.095, 0.13, 0.005, "time preference rate ϑ", ".3f"),
    "g": (0.0, 0.0, 0.01, 0.001, "wage growth g", ".3f"),
    "p_unemp": (0.005, 0.0025, 0.0075, 0.0005, "risk of unemployment ℧", ".4f"),
}
MARGIN = 1.15  # the frame runs this far beyond the largest target any combination reaches

# While a picture is being drawn, "drawing" and a dot a second appear above it, but only after half a second, so a quick
# redraw does not flicker (Chris, 2026-10-27: "some indicator that calculations are ongoing ... a series of
# periods/dots that adds one dot per second").
_DOTS = "".join(f"{10 * i}%{{content:'{'.' * i}'}}" for i in range(10))
BUSY = ("<style>.ic-busy{opacity:0;animation:ic-show 0s .5s forwards}"
        ".ic-busy::after{content:'';animation:ic-dots 10s step-end .5s infinite}"
        f"@keyframes ic-show{{to{{opacity:1}}}}@keyframes ic-dots{{{_DOTS}}}</style>"
        "<span class='ic-busy'>drawing</span>")


def _arrow(width=1.5):
    return dict(arrowstyle="-|>", color="black", linewidth=width, mutation_scale=14)


def _growth_axes(ax):
    ax.tick_params(length=0)
    ax.set_xlabel(M_LABEL, loc="right")
    ax.set_ylabel("Growth", loc="top", rotation=0)


def draw_phase_diagram(ax, m_targ, c_targ, c, c_locus, m_locus):
    """The c and m loci, the stable arm c and arrows of motion, for m up to 1.5 times its target."""
    m_max, c_max = 1.5 * m_targ, 1.7 * c_targ
    m = np.linspace(0, m_max, 400)
    ax.plot(m, c_locus(m), color="black", linewidth=1.2)
    ax.plot(m, m_locus(m), color="black", linewidth=1.2)
    ax.plot(m, c(m), color="black", linewidth=1.2, linestyle="--")

    m_label = 1.25 * m_targ
    ax.text(m_label, c_locus(m_label), notation.tex(r"$\Delta \cNrm^{\EmpLbl}_{t+1} = 0$ →  "), ha="right", va="center")
    m_label = m_targ / 3
    ax.text(m_label, m_locus(m_label), notation.tex(r"$\Delta \mNrm^{\EmpLbl}_{t+1} = 0$ ↘"), ha="right", va="bottom")
    m_label = m_targ / 2
    ax.text(m_label, c(m_label), notation.tex(r"$\cNrm^{\EmpLbl}(\mNrm)$ = Stable Arm →  "), ha="right", va="center")
    ax.text(m_targ, c_targ, "SS ↘ ", ha="right", va="bottom")

    arrow = _arrow(1.2)
    for (x, y), (dx, dy) in [
        ((m_targ, c_targ / 2), (m_targ / 10, 0)),
        ((m_targ, c_targ / 2), (0, -c_targ / 5)),
        ((m_targ, 1.5 * c_targ), (-m_targ / 10, 0)),
        ((m_targ, 1.5 * c_targ), (0, c_targ / 5)),
    ]:
        ax.annotate("", xy=(x + dx, y + dy), xytext=(x, y), arrowprops=arrow)

    ax.set_xlim(0, m_max)
    ax.set_ylim(0, c_max)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel(M_LABEL, loc="right")
    ax.set_ylabel(C_LABEL, loc="top", rotation=0)


def draw_phase_sliders(ax, s, limits, approx):
    """The sliders' phase diagram for the solution `s` on the fixed frame `limits` = (m_max, c_max): the c locus in
    orange and the m locus in blue (as the Ramsey chapter colors its loci), the stable arm dashed, the target as a dot,
    the log-utility approximation `approx` as an open circle when it is in the frame, the arrows of motion, and a key
    below the frame that carries the numbers. Labels on the curves, as in the chapter's figure, would collide with
    some curve somewhere on the sliders' ranges; a key does not."""
    from matplotlib.lines import Line2D

    m_max, c_max = limits
    m = np.linspace(0, m_max, 400)
    ax.plot(m, s.c_locus(m), color="C1", linewidth=1.4)
    ax.plot(m, s.m_locus(m), color="C0", linewidth=1.4)
    ax.plot(m, s.c(m), color="black", linewidth=1.4, linestyle="--")
    ax.plot(s.m_targ, s.c_targ, "o", color="black", markersize=5)
    if 0 < approx < m_max:
        ax.plot(approx, s.m_locus(approx), "o", markerfacecolor="white", markeredgecolor="black", markersize=6)
    _motion_arrows(ax, s.m_targ, s.c_targ)
    ax.set_xlim(0, m_max)
    ax.set_ylim(0, c_max)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel(M_LABEL, loc="right")
    ax.set_ylabel(C_LABEL, loc="top", rotation=0)
    key = [
        (Line2D([], [], color="C1", linewidth=1.4), notation.tex(r"$\Delta \cNrm^{\EmpLbl}_{t+1} = 0$")),
        (Line2D([], [], color="C0", linewidth=1.4), notation.tex(r"$\Delta \mNrm^{\EmpLbl}_{t+1} = 0$")),
        (Line2D([], [], color="black", linewidth=1.4, linestyle="--"), notation.tex(r"stable arm $\cNrm^{\EmpLbl}(\mNrm)$")),
        (Line2D([], [], marker="o", color="black", linestyle="none", markersize=5), f"target ${M_TARG}$ = {s.m_targ:.2f}"),
        (Line2D([], [], marker="o", markerfacecolor="white", markeredgecolor="black", linestyle="none", markersize=6),
         f"log-utility approximation = {approx:.2f}, derived for ϱ = 1"),
    ]
    ax.legend(*zip(*key), loc="upper center", bbox_to_anchor=(0.5, -0.06), ncol=2, fontsize=9, frameon=False)


def _motion_arrows(ax, m_targ, c_targ):
    """The arrows of motion: right and down below the stable arm, left and up above it."""
    arrow = _arrow(1.2)
    for (x, y), (dx, dy) in [
        ((m_targ, c_targ / 2), (m_targ / 10, 0)),
        ((m_targ, c_targ / 2), (0, -c_targ / 5)),
        ((m_targ, 1.5 * c_targ), (-m_targ / 10, 0)),
        ((m_targ, 1.5 * c_targ), (0, c_targ / 5)),
    ]:
        ax.annotate("", xy=(x + dx, y + dy), xytext=(x, y), arrowprops=arrow)


def draw_consumption_function(ax, m_targ, c, c_perfect_foresight):
    """c, the perfect foresight consumption function and the 45 degree line, for m up to 15 times its target."""
    m_max = 15 * m_targ
    m = np.linspace(0, m_max, 600)
    c_pf = c_perfect_foresight(m)
    diagonal = np.linspace(0, c(m_max), 100)
    ax.plot(m, c(m), color="black")
    ax.plot(m, c_pf, color="black", linestyle="--", linewidth=1.2)
    ax.plot(diagonal, diagonal, color="black", linestyle="--", linewidth=1.2)

    top = c(m_max)
    ax.text(0.8 * top, 0.8 * top, "  ← 45 Degree Line", ha="left", va="center")
    m_label = m_targ / 3
    label = notation.tex(r"  ← Consumption Function $\cFunc(\mNrm^{\EmpLbl}_{t})$")
    ax.text(m_label, c(m_label), label, ha="left", va="center")
    m_label = 0.85 * m_max
    ax.text(
        m_label,
        c_perfect_foresight(m_label),
        notation.tex(r"Perf Foresight $\cFuncAbove(\mNrm^{\EmpLbl}_{t})$ →  "),
        ha="right",
        va="bottom",
    )

    ax.set_xlim(0, m_max)
    ax.set_ylim(0, 1.05 * c_pf[-1])
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel(M_LABEL, loc="right")
    ax.set_ylabel(C_LABEL, loc="top", rotation=0)


def draw_growth(ax, m_targ, growth, gamma, thorn):
    """Consumption growth for a consumer who stays employed, with income growth gamma and the perfect
    foresight growth rate thorn, and the precautionary increment between them."""
    m = np.linspace(0.5 * m_targ, 2.5 * m_targ, 400)
    g = growth(m)
    y_min, y_max = thorn - 0.01, g[0]

    ax.plot(m, g, color="black")
    ax.hlines([gamma, thorn], 0, 2.5 * m_targ, color="black", linewidth=1.2)
    ax.vlines(m_targ, y_min, y_max, color="black", linewidth=0.8)

    m_label = 2 * m_targ / 3
    ax.text(
        m_label + 0.25,
        growth(m_label),
        notation.tex(r"← $\Delta\,\log\,\cLvl^{\EmpLbl}_{t+1} \approx \mathrm{þ} + \urate(1+\prudEx\cGap_{t+1})\cGap_{t+1}$"),
        ha="left",
        va="center",
        bbox=UNLINED,
    )
    m_label = 2 * m_targ
    ax.annotate(
        "",
        xy=(m_label, growth(m_label)),
        xytext=(m_label, thorn),
        arrowprops=dict(arrowstyle="<->", color="black", linewidth=1),
    )
    ax.text(
        m_label - 0.25,
        (growth(m_label) + thorn) / 2,
        notation.tex(r"Precautionary Increment: $\urate(1+\prudEx\cGap_{t+1})\cGap_{t+1}$"),
        ha="right",
        va="center",
        bbox=UNLINED,
    )

    ax.set_xlim(0, 2.5 * m_targ)
    ax.set_ylim(y_min, y_max)
    ax.set_xticks([m_targ], [rf"${M_TARG}$"])
    ax.set_yticks([gamma, thorn], [notation.tex(r"$\WGroRtehFix$"), THORN_LABEL])
    _growth_axes(ax)


def draw_growth_higher_r(ax, m_old, m_new, growth_old, growth_new, gamma, thorn_old, thorn_new):
    """Consumption growth before and after a rise in the interest rate, with the shift it causes."""
    m = np.linspace(0.5 * m_old, 2.5 * m_old, 400)
    y_min, y_max = thorn_old - 0.01, growth_new(0.5 * m_new)

    ax.plot(m, growth_old(m), color="black")
    ax.plot(m, growth_new(m), color="black", linestyle="--")
    ax.hlines([gamma, thorn_old], 0, 2.5 * m_old, color="black", linewidth=1.2)
    ax.hlines(thorn_new, 0, 2.5 * m_old, color="black", linewidth=1.2, linestyle="--")
    ax.vlines(m_old, y_min, y_max, color="black", linewidth=0.8)
    ax.vlines(m_new, y_min, y_max, color="black", linewidth=0.8, linestyle=":")

    # The rise in r lifts the perfect foresight growth rate, and with it the whole locus.
    arrow = _arrow()
    m_arrow = 1.25 * m_new
    ax.annotate("", xy=(m_arrow, thorn_new), xytext=(m_arrow, thorn_old), arrowprops=arrow)
    ax.annotate("", xy=(m_arrow, growth_new(m_arrow)), xytext=(m_arrow, growth_old(m_arrow)), arrowprops=arrow)

    m_label = 5 * m_old / 6
    ax.text(m_label, growth_old(m_label), notation.tex(r"$\Delta\,\log\,\cLvl^{\EmpLbl}_{t+1}$ →  "), ha="right", va="bottom")
    m_label = 13 * m_old / 8
    ax.text(
        m_label,
        growth_new(m_label),
        notation.tex(r"  ← $\Delta\,\log\,\grave{\cLvl}^{\EmpLbl}_{t+1}$"),
        ha="left",
        va="bottom",
    )

    ax.set_xlim(0, 1.8 * m_new)
    ax.set_ylim(y_min, y_max)
    ax.set_xticks([m_old, m_new], [rf"${M_TARG}$", rf"$\grave{{{M_TARG}}}$"])
    ax.set_yticks(
        [gamma, thorn_new, thorn_old],
        [
            notation.tex(r"$\WGroRtehFix$"),
            notation.tex(r"$\CRRA^{-1}(\grave{\rfree}-\discRte) \approx \grave{\mathrm{þ}}$"),
            THORN_LABEL,
        ],
    )
    _growth_axes(ax)


def draw_growth_higher_p_unemp(ax, m_old, m_new, growth_old, growth_new, gamma_old, gamma_new, thorn):
    """Consumption growth before and after a rise in unemployment risk, with both targets."""
    m_max = 1.8 * m_new
    m = np.linspace(0.5 * m_old, m_max, 400)
    y_min, y_max = thorn - 0.01, growth_new(0.45 * m_new)

    ax.plot(m, growth_old(m), color="black")
    ax.plot(m, growth_new(m), color="black", linestyle="--")
    ax.hlines([gamma_old, thorn], 0, m_max, color="black", linewidth=1.2)
    ax.hlines(gamma_new, 0, m_max, color="black", linewidth=1.2, linestyle="--")
    ax.vlines([m_old, m_new], y_min, y_max, color="black", linewidth=0.8)
    ax.plot([m_old, m_new], [gamma_old, gamma_new], "o", color="black", markersize=6)
    ax.text(m_old, gamma_old, "Old Target ↗ ", ha="right", va="top")
    ax.text(m_new, gamma_new, " ↙ New Target", ha="left", va="bottom")

    arrow = _arrow()
    ax.annotate("", xy=(0.1 * m_old, gamma_new), xytext=(0.1 * m_old, gamma_old), arrowprops=arrow)
    ax.annotate("", xy=(m_old, growth_new(m_old)), xytext=(m_old, gamma_old), arrowprops=arrow)

    m_label = 7.5 * m_old / 12
    ax.text(
        m_label,
        growth_new(m_label),
        notation.tex(r"$\Delta\,\log\,\grave{\cLvl}^{\EmpLbl}_{t+1}$ →  "),
        ha="right",
        va="top",
    )

    ax.set_xlim(0, m_max)
    ax.set_ylim(y_min, y_max)
    ax.set_xticks([m_old, m_new], [rf"${M_TARG}$", rf"$\grave{{{M_TARG}}}$"])
    ax.set_yticks(
        [gamma_new, gamma_old, thorn],
        [notation.tex(r"New $\WGroRtehFix$"), notation.tex(r"Old $\WGroRtehFix$"), THORN_LABEL],
    )
    _growth_axes(ax)


def draw_new_target(ax, old, new, c_old, c_new, m_locus, m_path, c_path):
    """The old and new consumption functions, the m locus, and the path from the old target (old, new: (m, c))."""
    (m_old, c_old_targ), (m_new, c_new_targ) = old, new
    m = np.linspace(0, m_new + 2, 400)
    ax.plot(m, c_old(m), color="black", linewidth=1.2)
    ax.plot(m, c_new(m), color="black")
    ax.plot(m, m_locus(m), color="black", linewidth=1.2, linestyle="--")
    ax.plot(np.r_[m_old, m_path], np.r_[c_old_targ, c_path], ".", color="black", markersize=4)

    ax.text(m_old, 1.02 * c_old_targ, "Orig Target ↘", ha="right", va="bottom")
    ax.text(m_new, 0.98 * c_new_targ, " ↖ New Target", ha="left", va="top")
    ax.text(0.45 * m_old, 0.67 * c_old_targ, notation.tex(r"Orig $\cFunc(\mNrm^{\EmpLbl}_{t})$ →  "), ha="right", va="center")
    ax.text(0.9 * m_old, c_new(0.9 * m_old), notation.tex(r"  ← New $\cFunc(\mNrm^{\EmpLbl}_{t})$"), ha="left", va="top")

    ax.spines["left"].set_position(("data", 0))
    ax.set_xlim(-1, m_new + 2)
    ax.set_ylim(0, 1.3 * c_new_targ)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel(M_LABEL, loc="right")
    ax.set_ylabel(C_LABEL, loc="top", rotation=0)


def draw_path(ax, periods, series, ylabel, xticks=(0, 25, 50, 75)):
    """A time path: dots, time ticks, no ticks on the value axis."""
    ax.plot(periods[: len(series)], series, ".", color="black", markersize=6)
    ax.set_xlim(periods[0] - 2, periods[-1] + 2)
    ax.set_ylim(0, 1.05 * np.max(series))
    ax.set_xticks(list(xticks))
    ax.set_yticks([])
    ax.set_xlabel("Time", loc="right")
    ax.set_ylabel(ylabel, loc="top", rotation=0)


def draw_level(ax, periods, level, label):
    """A dashed horizontal line across a path figure, labeled from below at its middle."""
    ax.hlines(level, periods[0], periods[-1], color="black", linewidth=1.2, linestyle="--")
    middle = (periods[0] + periods[-1]) / 2
    ax.text(middle, level, f"↑\n{label}", ha="center", va="top")


def log_utility_target(e):
    """The chapter's approximation to the target under log utility, eq:TBS-mTargetLogCase, in rates: wage growth for a
    consumer who stays employed, the interest rate and the time preference rate."""
    g_hfix, r, theta = e.G_hfix - 1, e.R - 1, 1 / e.beta - 1
    return 1 + 1 / ((g_hfix - r) + theta * (1 + (g_hfix + theta - r) / e.p_unemp))


def _consumer(consumer, rho, theta, g, p_unemp):
    return consumer(rho=rho, beta=1 / (1 + theta), G=1 + g, p_unemp=p_unemp)


def phase_limits(consumer, solve, table=TARGET):
    """The sliders' fixed frame: m to MARGIN beyond the largest target any combination of the ranges' ends reaches
    (the target rises with risk aversion and unemployment risk and falls with impatience and growth, so the largest
    is at a corner), and c to 1.7 times the largest target consumption, as the chapter's figure has it."""
    names = list(table)
    targets = [solve(_consumer(consumer, **dict(zip(names, ends))))
               for ends in itertools.product(*(table[name][1:3] for name in names))]
    return MARGIN * max(t.m_targ for t in targets), 1.7 * max(t.c_targ for t in targets)


def _look(widgets, labels):
    """One label width for all the sliders, set by the longest label, and a track about 20 em long beside it."""
    label = 0.55 * max(len(text) for text in labels) + 1  # em: a character is about half an em wide
    return {"style": {"description_width": f"{label:.1f}em"}, "layout": widgets.Layout(width=f"{label + 25:.1f}em")}


def _controls(widgets, table):
    """The sliders. They redraw while they move: ipywidgets sends only the latest value while a picture is being
    drawn, so the picture keeps up instead of waiting for the release."""
    look = _look(widgets, [row[4] for row in table.values()])
    return {name: widgets.FloatSlider(value=value, min=low, max=high, step=step, description=label,
                                      readout_format=fmt, **look)
            for name, (value, low, high, step, label, fmt) in table.items()}


def _status(widgets):
    """The line for the "drawing" note. Its height is fixed, so the note coming and going does not move the picture."""
    return widgets.HTML(layout=widgets.Layout(height="1.5em"))


def _panel(widgets, explore, controls):
    """Show the sliders, the note that appears while a picture takes long to draw, and the picture."""
    from IPython.display import display

    status = _status(widgets)

    def draw(**values):
        status.value = BUSY
        try:
            explore(**values)
        finally:
            status.value = ""

    display(widgets.VBox([*controls.values(), status, widgets.interactive_output(draw, controls)]))


def sliders(consumer, solve, table=TARGET):
    """Sliders for risk aversion, the time preference rate, wage growth and the risk of unemployment: each move
    re-solves the model with `solve` and redraws the phase diagram (draw_phase_sliders) on axes holding every
    combination's target, with the log-utility approximation to the target beside the exact one."""
    import ipywidgets as widgets  # only the sliders need it
    import matplotlib.pyplot as plt

    limits = phase_limits(consumer, solve, table)

    def explore(rho, theta, g, p_unemp):
        e = _consumer(consumer, rho, theta, g, p_unemp)
        s = solve(e)
        fig, ax = plt.subplots(figsize=(6.4, 5.0))
        draw_phase_sliders(ax, s, limits, log_utility_target(e))
        plt.show()

    _panel(widgets, explore, _controls(widgets, table))


def _check_against_hark() -> list[str]:
    """The notebook's solver against HARK's TractableConsumerType, run here: every comparison value comes from
    HARK. The calibrations stay away from the edge of growth impatience, where HARK's solve stops at its cap of
    5,000 iterations before its stable arm covers the range."""
    try:
        import HARK.ConsumptionSaving.TractableBufferStockModel as tbs
    except ImportError:
        return []  # the core installs without HARK; the book's own environment, and CI, have it
    from intertemporal_choice.models import tractable_buffer_stock as model

    class Hark(tbs.TractableConsumerType):
        def pre_solve(self):
            super().pre_solve()
            self.assign_parameters(mUpperBnd=16 * self.mTarg)

    failures = []
    for changes in ({}, {"R": 1.07}, {"p_unemp": 0.015}, {"beta": 1 / 1.08}, {"p_unemp": 0.0005, "rho": 1.0}):
        e = model.Consumer(**changes)
        s = model.solve(e)
        h = Hark(UnempPrb=e.p_unemp, DiscFac=e.beta, Rfree=e.R, PermGroFac=e.G, CRRA=e.rho, verbose=0)
        h.solve()
        ours = [s.m_targ, s.c_targ, s.mpc_targ, s.mpc_targ_1, s.mpc_targ_2, s.mpc_0, e.kappa]
        theirs = [h.mTarg, h.cTarg, h.MPCtarg, h.MMPCtarg, h.MMMPCtarg, h.MPCmax, h.PFMPC]
        if not np.allclose(ours, theirs, rtol=1e-10, atol=0):
            failures.append(f"tractable: the target, its MPC and its derivatives, or the MPC at 0, differ from HARK's at {changes}")
        m = np.linspace(0, 15 * s.m_targ, 2001)
        cfunc = h.solution[0].cFunc
        if not (np.allclose(s.c(m), cfunc(m), rtol=0, atol=1e-10) and np.allclose(s.mpc(m), cfunc.derivative(m), rtol=0, atol=1e-10)):
            failures.append(f"tractable: the consumption function or its MPC differs from HARK's at {changes}")
    return failures


def self_test() -> list[str]:
    import matplotlib.pyplot as plt

    failures = []
    c = lambda m: np.minimum(m, 0.9 + 0.05 * m)  # a stand-in consumption function: concave, below the 45 degree line
    c_locus, m_locus = (lambda m: 0.2 * m), (lambda m: 0.97 + 0.03 * m)

    fig, ax = plt.subplots()
    draw_phase_diagram(ax, 5.0, 1.1, c, c_locus, m_locus)
    if len(ax.get_lines()) != 3 or len([t for t in ax.texts if getattr(t, "arrow_patch", None) is not None]) != 4:
        failures.append("tractable: draw_phase_diagram does not draw two loci, the stable arm and four arrows")
    plt.close(fig)

    fig, ax = plt.subplots()
    draw_consumption_function(ax, 5.0, c, lambda m: 0.06 * (m - 1 + 34))
    if len(ax.get_lines()) != 3 or ax.get_xlim() != (0.0, 75.0):
        failures.append("tractable: draw_consumption_function does not draw c, perfect foresight and the 45 degree line to 15 times target")
    plt.close(fig)

    growth = lambda m: 0.05 / m - 0.06
    fig, ax = plt.subplots()
    draw_growth(ax, 5.0, growth, -0.005, -0.033)
    if [t.get_text() for t in ax.get_xticklabels()] != [rf"${M_TARG}$"]:
        failures.append("tractable: draw_growth does not mark the target on the m axis")
    plt.close(fig)

    for draw in (draw_growth_higher_r, draw_growth_higher_p_unemp):
        fig, ax = plt.subplots()
        draw(ax, 5.0, 6.5, growth, lambda m: growth(m) + 0.02, -0.005, 0.0, -0.033)
        if len(ax.get_xticks()) != 2:
            failures.append(f"tractable: {draw.__name__} does not mark the old and new targets")
        plt.close(fig)

    fig, ax = plt.subplots()
    draw_new_target(ax, (5.0, 1.1), (7.0, 1.15), c, lambda m: 0.95 * c(m), m_locus, np.linspace(5, 7, 10), np.linspace(1.0, 1.15, 10))
    if len(ax.get_lines()) != 4:
        failures.append("tractable: draw_new_target does not draw two consumption functions, the m locus and the path")
    plt.close(fig)

    fig, ax = plt.subplots()
    periods = np.arange(-4, 75)
    draw_path(ax, periods, np.linspace(1.0, 2.0, 79), r"$\kappa_{t}$")
    draw_level(ax, periods, 0.06, "Perfect Foresight MPC")
    if len(ax.collections) != 1 or "Perfect Foresight MPC" not in ax.texts[0].get_text():
        failures.append("tractable: draw_level does not draw and label its line")
    plt.close(fig)

    from intertemporal_choice.models.tractable_buffer_stock import Consumer, solve

    # The approximation is the chapter's: close to the exact target under log utility, and only there.
    exact, approx = solve(Consumer(rho=1.0)).m_targ, log_utility_target(Consumer(rho=1.0))
    if not abs(approx / exact - 1) < 0.1 or not log_utility_target(Consumer()) < 0.5 * solve(Consumer()).m_targ:
        failures.append(f"tractable: the log-utility approximation is {approx:.3f} against an exact {exact:.3f} at rho = 1")
    # The sliders: fixed axes, and every slider moves the picture.
    failures += slider_check.check("tractable", sliders, Consumer, solve)
    redraw, controls = slider_check.capture(sliders, Consumer, solve)
    first = {key: control.value for key, control in controls.items()}
    if first != {name: row[0] for name, row in TARGET.items()} or first["rho"] != Consumer().rho:
        failures.append("tractable: the sliders do not start at the chapter's benchmark")
    ((_, m_max), _), = slider_check.picture(redraw, first)[0]  # the one axes' (xlim, ylim)
    share = solve(Consumer()).m_targ / m_max
    if not 0.5 < share < 0.65:
        failures.append(f"tractable: the first picture's target is {share:.0%} of the way across, not about 55 percent")
    return failures + _check_against_hark()
