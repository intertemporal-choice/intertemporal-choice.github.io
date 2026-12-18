(sec:UncertaintyRiskAversionAndPrudence)=
# Uncertainty, Risk Aversion, and Prudence

A consumer who faces a risk to future consumption suffers two distinct consequences. First, the risk makes the consumer worse off; how much would the consumer pay to be rid of it? Second, if the risk cannot be avoided by buying insurance, it changes the consumer's behavior, inducing extra saving; how much? The two questions have different answers, each governed by a different property of the utility function.

*Precautionary saving* is a flow: the cut in spending that an uncertain future induces, given current resources. The stock it piles up is *precautionary wealth*, not "precautionary savings," which is easily confused with the flow. Labor income is taken as given, so saving more means spending less.

:::{margin}
When uncertainty rises, households also want to work more, resulting in a paradox of toil.
:::

The figures in this chapter are drawn by its [figure notebook](UncertaintyRiskAversionAndPrudence.ipynb), which also computes the chapter's numerical example; open it in [Colab](https://colab.research.google.com/github/intertemporal-choice/intertemporal-choice.github.io/blob/main/content/consumption/UncertaintyRiskAversionAndPrudence/UncertaintyRiskAversionAndPrudence.ipynb) or [Binder](https://mybinder.org/v2/gh/intertemporal-choice/intertemporal-choice.github.io/main?labpath=content/consumption/UncertaintyRiskAversionAndPrudence/UncertaintyRiskAversionAndPrudence.ipynb) to run it without installing anything.

(sec:UR-Premia)=
## Risk Premia and Precautionary Premia

Suppose the consumer would consume {math}`\bar{\cNrm}` without risk, and now faces an additive mean-zero shock {math}`\epsilon` equal to {math}`-\alpha` or {math}`+\alpha` with probability one half each; {math}`\alpha>0` is the size of the risk.

(sec:UR-RiskPremium)=
### The Pratt-Arrow Risk Premium

The risk premium {math}`\RiskPrem` of {cite:t}`pratt:smallandlarge` measures how much the consumer dislikes the risk: it is the cut in certain consumption that leaves the consumer exactly as badly off as the risk does:

```{math}
:label: eq:RiskPrem

\uFunc(\bar{\cNrm}-\RiskPrem) = \Ex[\uFunc(\bar{\cNrm}+\epsilon)].
```

{math}`\RiskPrem` is what the consumer would pay, in certain consumption, to be rid of the risk.

{numref}`fig:RiskPremium` constructs {math}`\RiskPrem` geometrically. The two possible outcomes {math}`\bar{\cNrm}-\alpha` and {math}`\bar{\cNrm}+\alpha` are marked on the horizontal axis; the dotted chord joins the corresponding points on the utility function. Because each outcome occurs with probability one half, expected utility {math}`\Ex[\uFunc(\bar{\cNrm}+\epsilon)]` is the height of the midpoint of that chord, which sits directly above {math}`\bar{\cNrm}`. It lies below {math}`\uFunc(\bar{\cNrm})`, the curve's height at {math}`\bar{\cNrm}`: by Jensen's inequality, for any mean-zero risk when {math}`\uFunc` is concave, {math}`\uPP<0`. Tracing that height back to the curve gives the certainty equivalent {math}`\bar{\cNrm}-\RiskPrem`; its distance from {math}`\bar{\cNrm}` is the risk premium. Risk aversion, the concavity of {math}`\uFunc`, is what makes {math}`\RiskPrem` positive.

:::{margin}
(UncertaintyRiskAversionAndPrudence-FigureNotebook)=
This chapter's figures are drawn by its [figure notebook](UncertaintyRiskAversionAndPrudence.ipynb). Open it in [Colab](https://colab.research.google.com/github/intertemporal-choice/intertemporal-choice.github.io/blob/main/content/consumption/UncertaintyRiskAversionAndPrudence/UncertaintyRiskAversionAndPrudence.ipynb) or [Binder](https://mybinder.org/v2/gh/intertemporal-choice/intertemporal-choice.github.io/main?labpath=content/consumption/UncertaintyRiskAversionAndPrudence/UncertaintyRiskAversionAndPrudence.ipynb).
:::

:::{figure} figures/RiskPremium.png
:name: fig:RiskPremium
:align: center
:class: note-under

The Pratt-Arrow risk premium {math}`\RiskPrem`

Note: Drawn for the numerical illustration below. Expected utility is the midpoint of the chord, which lies below the utility function because {math}`\uFunc` is concave. [[live version]](#UncertaintyRiskAversionAndPrudence-FigureNotebook)
:::

(sec:UR-PrecPremium)=
### The Kimball Precautionary Premium

Saving, however, depends not on willingness to pay but on marginal utilities: what matters for behavior is the risk's effect on expected *marginal* utility. The precautionary premium {math}`\PrecPrem` of {cite:t}`kimball:smallandlarge` is the cut in certain consumption that raises marginal utility as much as the risk does:

```{math}
:label: eq:PrecPrem

\uP(\bar{\cNrm}-\PrecPrem) = \Ex[\uP(\bar{\cNrm}+\epsilon)].
```

It is {eq}`eq:RiskPrem` with {math}`\uP` in place of {math}`\uFunc`. A consumer facing the risk acts, at the margin, like one with no risk whose consumption is {math}`\PrecPrem` lower; the saving that makes the cut is precautionary saving.

{numref}`fig:PrecautionaryPremium` repeats the geometry of the previous figure one derivative up. The chord now joins {math}`\uP(\bar{\cNrm}-\alpha)` to {math}`\uP(\bar{\cNrm}+\alpha)`, and its midpoint gives {math}`\Ex[\uP(\bar{\cNrm}+\epsilon)]`. The inequality reverses: {math}`\uP` is *convex*, so the chord lies *above* the curve, and the risk *raises* expected marginal utility. Convexity of {math}`\uP` means {math}`\uPPP>0`, the property Kimball named prudence. Since {math}`\uP` slopes down, reading the higher marginal utility back to the curve gives {math}`\bar{\cNrm}-\PrecPrem`, *below* {math}`\bar{\cNrm}`: {math}`\PrecPrem>0`. Prudence, not risk aversion, generates precautionary saving.

:::{figure} figures/PrecautionaryPremium.png
:name: fig:PrecautionaryPremium
:align: center
:class: note-under

The Kimball precautionary premium {math}`\PrecPrem`

Note: Drawn for the numerical illustration below. Expected marginal utility is the midpoint of the chord, which lies above {math}`\uP` because {math}`\uP` is convex. [[live version]](#UncertaintyRiskAversionAndPrudence-FigureNotebook)
:::

(sec:UR-AbsolutePrudence)=
### Absolute Risk Aversion and Absolute Prudence

The parallel carries over to the curvatures that govern the two premia. Writing {math}`\std^{2}=\Ex[\epsilon^{2}]=\alpha^{2}` for the variance of the risk, a second-order expansion of each side of {eq}`eq:RiskPrem` around {math}`\bar{\cNrm}` gives

```{math}
:label: eq:RiskPremApprox

\RiskPrem \approx \left(\frac{\std^{2}}{2}\right)\left(\frac{-\uPP(\bar{\cNrm})}{\uP(\bar{\cNrm})}\right),
```

in which the second factor is the coefficient of absolute risk aversion. The identical calculation applied to {eq}`eq:PrecPrem`, with {math}`\uP` in place of {math}`\uFunc`, gives

```{math}
:label: eq:PrecPremApprox

\PrecPrem \approx \left(\frac{\std^{2}}{2}\right)\left(\frac{-\uPPP(\bar{\cNrm})}{\uPP(\bar{\cNrm})}\right),
```

whose second factor Kimball calls the coefficient of absolute prudence. Absolute prudence stands to the precautionary premium as absolute risk aversion stands to the risk premium.

:::{margin}
Multiplied by {math}`\bar{\cNrm}`, the coefficients become relative risk aversion {math}`-\bar{\cNrm}\uPP/\uP` and relative prudence {math}`-\bar{\cNrm}\uPPP/\uPP`.
:::

For the CRRA utility function used throughout this book, absolute risk aversion is {math}`\CRRA/\bar{\cNrm}` while absolute prudence is {math}`(\CRRA+1)/\bar{\cNrm}`. First, in this family risk aversion implies prudence: a CRRA consumer who dislikes risk also saves against it. Second, prudence strictly exceeds risk aversion, so {math}`\PrecPrem>\RiskPrem`: a sure loss of {math}`\RiskPrem` costs as much welfare as the risk but raises marginal utility, and with it the motive to save, by less. A difference of exactly one is special to CRRA.

With log utility, {math}`\CRRA=1`, relative risk aversion is one but relative prudence is two: the curvature that governs precautionary saving is twice the one that governs distaste for risk. Relative risk aversion alone does not pin down how much precautionary saving a risk induces.

For a risk-averse consumer, prudence exceeds risk aversion exactly when absolute risk aversion falls as consumption rises, since

```{math}
\frac{d}{d\cNrm}\left(\frac{-\uPP}{\uP}\right) = \frac{-\uPP}{\uP}\left(\frac{-\uPP}{\uP}-\frac{-\uPPP}{\uPP}\right).
```

CRRA utility has this property; under constant absolute risk aversion the two coefficients are equal, and under quadratic utility prudence is zero. For risks of any size, {cite:t}`pratt:smallandlarge`'s theorem, applied to {math}`-\uP` in place of {math}`\uFunc`, gives {math}`\PrecPrem\geq\RiskPrem` for every risk exactly when absolute prudence is at least absolute risk aversion at every level of consumption. The appendix shows [when prudence must exceed risk aversion](#sec:UR-PrudenceExceedsRiskAversion) more generally.

(sec:UR-NumericalIllustration)=
### A Numerical Illustration

Take relative risk aversion {math}`\CRRA=6`, baseline consumption {math}`\bar{\cNrm}=3`, and a risk of {math}`\alpha=0.75`, so consumption is either {math}`2.25` or {math}`3.75` with equal probability. Solved exactly, {eq}`eq:RiskPrem` and {eq}`eq:PrecPrem` give {math}`\RiskPrem\approx 0.454` and {math}`\PrecPrem\approx 0.494` (marked in {numref}`fig:RiskPremium` and {numref}`fig:PrecautionaryPremium`), so {math}`\PrecPrem>\RiskPrem`.

The approximations {eq}`eq:RiskPremApprox` and {eq}`eq:PrecPremApprox` give {math}`0.5625` and {math}`0.65625`, both more than twenty percent too high: a local approximation errs when the shock is {math}`\pm 25` percent of consumption. They show how the premia depend on preferences and on the risk's scale, not their level when the risk is large. The chapter's [figure notebook](UncertaintyRiskAversionAndPrudence.ipynb) computes these numbers and draws the three figures; change its parameters to redraw them.

(sec:UR-ConsumersProblem)=
## Precautionary Saving in the Consumer's Problem

The premia describe a consumer whose consumption is handed over. A real consumer chooses how much to spend and how much to carry forward; precautionary saving is the part of that choice that responds to risk. The analysis of this choice began with a two-period model by {cite:t}`LelandPrecaution`, which {cite:t}`SibleyPIH` and {cite:t}`MillerPIH` extended to many periods. Interest in it grew after {cite:t}`zeldesStochastic` solved a benchmark version numerically and {cite:t}`barskymankiwzeldes:aer` traced what it implies for government debt. Preferences here are the same in every period, leaving aside the questions of time consistency raised by {cite:t}`laibson:goldeneggs` and others.

The problem has two parts: how resources carry over from one period to the next, and how they are divided within a period. Assets {math}`\aNrm_{t}` held at the end of period {math}`t` earn interest at the rate {math}`\rfree`, so *market resources*, or "cash on hand," in period {math}`t+1` are

```{math}
:label: eq:UR-mtp1

\mNrm_{t+1} = \Rfree\aNrm_{t} + \yNrm_{t+1},
```

where {math}`\Rfree \equiv 1+\rfree` is the interest *factor* and {math}`\yNrm_{t+1}` is labor income. Think of {math}`\mNrm` as the bank balance just after the paycheck and the interest arrive. Spending comes out of {math}`\mNrm_{t}`, leaving assets {math}`\aNrm_{t} = \mNrm_{t}-\cNrm_{t}`.

Choosing well today requires knowing what each level of resources tomorrow is worth: the value function {math}`\vFunc_{t+1}(\mNrm_{t+1})`, taken for now as given. With time preference factor {math}`\DiscFac` and beliefs about next period's income captured by the expectations operator {math}`\Ex_{t}`, the value of ending period {math}`t` with assets {math}`\aNrm` is

```{math}
:label: eq:UR-vEnd

\vCntn(\aNrm) = \DiscFac\,\Ex_{t}[\vFunc_{t+1}(\Rfree\aNrm+\tilde{\yNrm}_{t+1})],
```

where {math}`\succ` marks the end of the period and the tilde marks income not yet known in period {math}`t`. The value function for period {math}`t` is the value of the best division of {math}`\mNrm_{t}` between consumption and assets,

```{math}
\vFunc_{t}(\mNrm_{t}) = \max_{\cNrm}\left\{\uFunc(\cNrm)+\vCntn(\mNrm_{t}-\cNrm)\right\},
```

and under standard assumptions the best division equates the marginal utility of consumption to the marginal value of end-of-period assets, {math}`\vCntn^{\prime}`:

```{math}
:label: eq:UR-FOC

\uP(\mNrm_{t}-\aNrm_{t}) = \vCntn^{\prime}(\aNrm_{t}).
```

Otherwise, moving a little from consumption to assets, or back, would raise value.

{numref}`fig:EquateMargUtils` draws the two sides of {eq}`eq:UR-FOC` against {math}`\aNrm` for a given {math}`\mNrm_{t}`. Marginal utility {math}`\uP(\mNrm_{t}-\aNrm)` rises with {math}`\aNrm`, because saving more leaves less to consume. The marginal value of assets, {math}`\vCntn^{\prime}(\aNrm)`, falls with {math}`\aNrm`, and the figure shows it twice: the lower curve for a consumer who is sure to receive next period's mean income, {math}`\Ex_{t}[\tilde{\yNrm}_{t+1}]`, and the upper curve for a consumer whose income is risky. The risk moves the optimal assets from {math}`\aNrm^{*}` to {math}`\aNrm^{**}`: the consumer spends {math}`\aNrm^{**}-\aNrm^{*}` less, and that cut is the precautionary saving the risk induces. Repeating the construction for every {math}`\mNrm_{t}` traces out the consumption function {math}`\cFunc_{t}(\mNrm_{t})`.

:::{figure} figures/EquateMargUtils.png
:name: fig:EquateMargUtils
:align: center
:class: note-under

Marginal utility of consumption and marginal value of end-of-period assets

Note: {math}`\vCntn^{\prime}(\aNrm)`, the marginal value of ending period {math}`t` with assets {math}`\aNrm`, is {math}`\DiscFac\Rfree\,\Ex_{t}[\vFunc_{t+1}^{\prime}(\Rfree\aNrm+\tilde{\yNrm}_{t+1})]` with risky income (solid) and {math}`\DiscFac\Rfree\,\vFunc_{t+1}^{\prime}(\Rfree\aNrm+\Ex_{t}[\tilde{\yNrm}_{t+1}])` with income certain at its mean (dashed). Drawn for a consumer for whom period {math}`t+1` is the last, so that {math}`\vFunc_{t+1}=\uFunc`, with {math}`\CRRA=2`, {math}`\DiscFac=\Rfree=1`, {math}`\mNrm_{t}=3`, and next period's income {math}`1-0.75` or {math}`1+0.75`. [[live version]](#UncertaintyRiskAversionAndPrudence-FigureNotebook)
:::

Why does the risk raise the marginal value of assets? Differentiating {eq}`eq:UR-vEnd` gives

```{math}
\vCntn^{\prime}(\aNrm) = \DiscFac\Rfree\,\Ex_{t}[\vFunc_{t+1}^{\prime}(\Rfree\aNrm+\tilde{\yNrm}_{t+1})],
```

an expected marginal value, the kind of object the precautionary premium was built from. If {math}`\vFunc_{t+1}^{\prime}` is convex, that is, if the value function is prudent, a mean-zero risk raises the expectation, and the whole curve shifts up and to the right. {cite:t}`kimball:smallandlarge` shows that the value function's absolute prudence, {math}`-\vFunc_{t+1}^{\prime\prime\prime}/\vFunc_{t+1}^{\prime\prime}`, and its relative prudence, {math}`-\mNrm\vFunc_{t+1}^{\prime\prime\prime}/\vFunc_{t+1}^{\prime\prime}`, measure how far a risk of a given size shifts the curve. When the value function has constant relative risk aversion, its relative prudence is relative risk aversion plus one, as for CRRA utility above.

(sec:UncertaintyRiskAversionAndPrudence-AppendixResults)=
## Results in the Appendix

The [appendix](#sec:UncertaintyRiskAversionAndPrudence-Appendix) derives two further results.

- *[When prudence must exceed risk aversion](#sec:UR-PrudenceExceedsRiskAversion).* If a small forced cut in consumption would lead an optimizing investor to take on more risk, the precautionary motive is stronger than risk aversion, whatever the objective function.
- *[Prudence with risk aversion and intertemporal substitution separated](#sec:UncertaintyRiskAversionAndPrudence-PrudenceKP).* The appendix briefly analyzes Kreps-Porteus preferences, of which Epstein-Zin-Weil preferences are the isoelastic form.
