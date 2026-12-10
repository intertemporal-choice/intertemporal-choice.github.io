# Consumption Theory

This part opens with the argument that started the modern theory: Keynes's
consumption function, the evidence it could not explain, and Friedman's answer, that
consumption follows permanent rather than current income.

Fisher's two-period problem then lays the theoretical foundation. It exposes the logic
of intertemporal choice in the simplest setting that contains anything interesting, one
in which a budget constraint trades current against future consumption and the Euler
equation {math}`\uFunc^{\prime}(\cNbr_{1}) = \Rfree \DiscFac \uFunc^{\prime}(\cNbr_{2})`
sets the ratio of current to future marginal utility equal to the interest factor times
the time preference factor.

Letting the consumer also choose how much to work changes less than one might expect:
the problem is Fisher's again, in total spending on consumption and leisure. But the
model's predictions for hours of work over a lifetime fit the facts badly, a failure
that returns in the real business cycle model.

Extending that problem in one direction gives the Diamond overlapping generations
model, which lets us ask how public pensions and government debt shift resources across
cohorts. Extending Fisher's problem in the other direction,
toward many periods and uncertain income, gives the perfect foresight CRRA consumption
function and then the random walk result. Three departures from that benchmark follow:
expectations that respond only sluggishly to news, habit formation, and durable goods.

Admitting a precautionary motive yields buffer stock behavior, which reconciles the
theory with observed age profiles of consumption and income (the hump the perfect
foresight model cannot produce). The part closes with time-inconsistent discounting.

<!-- PDF-only setup, ignored by every other export. This is the first article of the
export, so it runs before any equation or symbol below depends on it. It must sit BELOW
the heading above: anything above a page's first heading stops MyST rendering that
heading as \chapter.

\counterwithin numbers equations within the section (2.7.1) rather than the chapter
(2.304), which is what a book class does by default once its chapters are real.

\cancel and \mathscr stand in for the cancel and mathrsfs packages, which cannot be
reached from here. MyST only ever injects 14 hardcoded packages, has no configuration
key for others, and \usepackage is already an error stub by the time a body block runs,
so only the template preamble could load them. Left undefined, LaTeX drops the wrapper
and prints the bare symbol, which would make Carroll's bliss point \cancel{\cNrm}
identical to ordinary consumption and \kPriceAfterITC identical to the ordinary price.
KaTeX supports both natively, so the website is unaffected and these fallbacks stay out
of its way. Replace them with the real packages if the template is ever vendored.

The contents list and the PDF's bookmarks show the parts and their notes by name only, not
each note's own subsections. The template's \tableofcontents runs before this block, so
tocdepth cannot simply be set here; \addtocontents writes the setting into the .toc file
itself, ahead of the first note's entry, which is where the contents list reads it. -->


```{raw:latex}
\counterwithin{equation}{section}
\providecommand{\cancel}[1]{{\not{#1}}}
\providecommand{\mathscr}[1]{\mathcal{#1}}
\addtocontents{toc}{\protect\setcounter{tocdepth}{1}}
\hypersetup{bookmarksdepth=1}
```
