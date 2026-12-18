(sec:UncertaintyRiskAversionAndPrudence)=
# Uncertainty, Risk Aversion, and Prudence

A consumer who faces a risk to future consumption suffers two distinct consequences, and it is easy to conflate them. The first is that the risk makes the consumer worse off; we would like to know how much the consumer would pay to be rid of it. The second is that, if the risk cannot be avoided by buying insurance, it changes the consumer's behavior, inducing extra saving; we would like to know how much. The two questions have different answers, each governed by a different property of the utility function. The first part of this chapter defines the measure that answers each. The rest follows the second question into the consumer's choice of how much to save, and its [appendix](#sec:UncertaintyRiskAversionAndPrudence-Appendix) follows it on to the stock of wealth that such choices build up, drawing on the theoretical parts of {cite:t}`CarrollKimballPSPW`.

Two terms are worth separating at the outset. *Precautionary saving* is a flow: the cut in current spending that a consumer makes because the future is uncertain, given the resources the consumer has now. The stock of extra wealth that past precautionary saving has piled up is better called *precautionary wealth* than "precautionary savings," a phrase too easily confused with the flow. Throughout, labor income is taken as given, so the only way to save more is to spend less.

:::{margin}
When uncertainty rises, households also want to work more, resulting in a paradox of toil.
:::

The figures in this chapter and its appendix are drawn by its [figure notebook](UncertaintyRiskAversionAndPrudence.ipynb), which also computes the chapter's numerical example and takes the appendix's consumption function from the [HARK](https://docs.econ-ark.org/) toolkit; open it in [Colab](https://colab.research.google.com/github/intertemporal-choice/intertemporal-choice.github.io/blob/main/content/consumption/UncertaintyRiskAversionAndPrudence/UncertaintyRiskAversionAndPrudence.ipynb) or [Binder](https://mybinder.org/v2/gh/intertemporal-choice/intertemporal-choice.github.io/main?labpath=content/consumption/UncertaintyRiskAversionAndPrudence/UncertaintyRiskAversionAndPrudence.ipynb) to run it without installing anything.

(sec:UR-Premia)=
## Risk Premia and Precautionary Premia

Suppose the consumer would consume {math}`\bar{\cNrm}` in the absence of risk, and now faces an additive mean-zero shock {math}`\epsilon` that takes the value {math}`-\alpha` or {math}`+\alpha`, each with probability one half. The parameter {math}`\alpha>0` indexes the size of the risk.

(sec:UR-RiskPremium)=
### The Pratt-Arrow Risk Premium

The measure of how much the consumer dislikes the risk was introduced by {cite:t}`pratt:smallandlarge`. The risk premium {math}`\RiskPrem` is the amount by which certain consumption would have to be reduced to make the consumer exactly as badly off as the risk makes them:

```{math}
:label: eq:RiskPrem

\uFunc(\bar{\cNrm}-\RiskPrem) = \Ex[\uFunc(\bar{\cNrm}+\epsilon)].
```

In words, {math}`\RiskPrem` measures willingness to pay, in units of certain consumption, to have the risk removed.

{numref}`fig:RiskPremium` constructs {math}`\RiskPrem` geometrically. The two possible outcomes {math}`\bar{\cNrm}-\alpha` and {math}`\bar{\cNrm}+\alpha` are marked on the horizontal axis, and the dotted straight line joining the corresponding points on the utility function is the chord between them. Because each outcome occurs with probability one half, expected utility {math}`\Ex[\uFunc(\bar{\cNrm}+\epsilon)]` is the height of the midpoint of that chord, which sits directly above {math}`\bar{\cNrm}`. The figure shows this height lying strictly below {math}`\uFunc(\bar{\cNrm})`, the height of the curve itself at {math}`\bar{\cNrm}`; this is Jensen's inequality, and it holds for any mean-zero risk whenever {math}`\uFunc` is concave, {math}`\uPP<0`. Tracing that height horizontally back to the utility function locates the certainty-equivalent consumption level {math}`\bar{\cNrm}-\RiskPrem`, and the horizontal distance from there to {math}`\bar{\cNrm}` is the risk premium. Concavity of {math}`\uFunc` is therefore exactly what makes {math}`\RiskPrem` positive: risk aversion is what makes the risk unwelcome.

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

Willingness to pay, however, is not what determines saving. Saving is chosen by comparing marginal utilities, so the object that matters for behavior is the effect of the risk on expected *marginal* utility. The corresponding measure comes from {cite:t}`kimball:smallandlarge`, who defines the precautionary premium {math}`\PrecPrem` as the reduction in certain consumption that would raise marginal utility by as much as the risk does:

```{math}
:label: eq:PrecPrem

\uP(\bar{\cNrm}-\PrecPrem) = \Ex[\uP(\bar{\cNrm}+\epsilon)].
```

The definition is {eq}`eq:RiskPrem` with {math}`\uP` written everywhere in place of {math}`\uFunc`. Its behavioral content is that a consumer facing the risk acts, at the margin, like a consumer with no risk whose consumption has been cut by {math}`\PrecPrem`; the extra saving that produces the cut is precautionary saving.

{numref}`fig:PrecautionaryPremium` repeats the geometry of the previous figure one derivative up. The chord now joins {math}`\uP(\bar{\cNrm}-\alpha)` to {math}`\uP(\bar{\cNrm}+\alpha)`, and its midpoint gives {math}`\Ex[\uP(\bar{\cNrm}+\epsilon)]`. The direction of the inequality reverses: because {math}`\uP` is a *convex* function, the chord lies *above* the curve, so the risk *raises* expected marginal utility. Convexity of {math}`\uP` means {math}`\uPPP>0`, the property Kimball named prudence. Since {math}`\uP` is downward sloping, reading the elevated marginal utility back to the curve locates a consumption level *below* {math}`\bar{\cNrm}`, namely {math}`\bar{\cNrm}-\PrecPrem`, so {math}`\PrecPrem>0`. Prudence, not risk aversion, is what generates precautionary saving.

:::{figure} figures/PrecautionaryPremium.png
:name: fig:PrecautionaryPremium
:align: center
:class: note-under

The Kimball precautionary premium {math}`\PrecPrem`

Note: Drawn for the numerical illustration below. Expected marginal utility is the midpoint of the chord, which lies above {math}`\uP` because {math}`\uP` is convex. [[live version]](#UncertaintyRiskAversionAndPrudence-FigureNotebook)
:::

(sec:UR-AbsolutePrudence)=
### Absolute Risk Aversion and Absolute Prudence

The parallel between the two definitions carries over to the parallel between the two measures of curvature that govern them. Writing {math}`\std^{2}=\Ex[\epsilon^{2}]=\alpha^{2}` for the variance of the risk, a second-order expansion of each side of {eq}`eq:RiskPrem` around {math}`\bar{\cNrm}` gives

```{math}
:label: eq:RiskPremApprox

\RiskPrem \approx \left(\frac{\std^{2}}{2}\right)\left(\frac{-\uPP(\bar{\cNrm})}{\uP(\bar{\cNrm})}\right),
```

in which the second factor is the coefficient of absolute risk aversion. The identical calculation applied to {eq}`eq:PrecPrem`, with {math}`\uP` in place of {math}`\uFunc`, gives

```{math}
:label: eq:PrecPremApprox

\PrecPrem \approx \left(\frac{\std^{2}}{2}\right)\left(\frac{-\uPPP(\bar{\cNrm})}{\uPP(\bar{\cNrm})}\right),
```

in which the second factor is what Kimball calls the coefficient of absolute prudence. Absolute prudence therefore stands to the precautionary premium exactly as absolute risk aversion stands to the risk premium.

:::{margin}
Multiplying each coefficient by {math}`\bar{\cNrm}` yields the relative measures, relative risk aversion {math}`-\bar{\cNrm}\uPP/\uP` and relative prudence {math}`-\bar{\cNrm}\uPPP/\uPP`.
:::

For the CRRA utility function used throughout this book, absolute risk aversion is {math}`\CRRA/\bar{\cNrm}` while absolute prudence is {math}`(\CRRA+1)/\bar{\cNrm}`. Two things follow. First, prudence is implied by risk aversion in this family, so any CRRA consumer who dislikes risk also saves against it. Second, prudence strictly exceeds risk aversion, so {math}`\PrecPrem>\RiskPrem`: the risk moves behavior by more than it moves welfare. That the two coefficients differ by exactly one unit of relative curvature is a special feature of CRRA; the appendix shows [when prudence must exceed risk aversion](#sec:UR-PrudenceExceedsRiskAversion) more generally.

Logarithmic utility makes the gap concrete. Setting {math}`\CRRA=1` gives relative risk aversion of one but relative prudence of two, so the log consumer's precautionary saving is governed by a curvature twice as large as the curvature that governs their distaste for the risk. Quoting a coefficient of relative risk aversion therefore does not by itself pin down how much precautionary saving a risk will induce.

(sec:UR-NumericalIllustration)=
### A Numerical Illustration

Take relative risk aversion {math}`\CRRA=6`, baseline consumption {math}`\bar{\cNrm}=3`, and a risk of {math}`\alpha=0.75`, so consumption is either {math}`2.25` or {math}`3.75` with equal probability. Solving {eq}`eq:RiskPrem` and {eq}`eq:PrecPrem` exactly gives {math}`\RiskPrem\approx 0.454` and {math}`\PrecPrem\approx 0.494`, confirming {math}`\PrecPrem>\RiskPrem`. These are the premia marked in {numref}`fig:RiskPremium` and {numref}`fig:PrecautionaryPremium`.

The approximations are less impressive. Equations {eq}`eq:RiskPremApprox` and {eq}`eq:PrecPremApprox` return {math}`0.5625` and {math}`0.65625`, overstating both premia by more than twenty percent. The discrepancy is what a local approximation should be expected to produce when the risk is a shock of {math}`\pm 25` percent of consumption. The approximations are reliable guides to how the premia depend on preferences and on the scale of the risk, and unreliable guides to their level when the risk is large. The chapter's [figure notebook](UncertaintyRiskAversionAndPrudence.ipynb) computes these numbers and draws all four figures; its parameters can be changed and the figures redrawn.

(sec:UR-ConsumersProblem)=
## Precautionary Saving in the Consumer's Problem

The premia describe a consumer whose consumption is simply handed over. A real consumer chooses how much to spend and how much to carry into the future, and precautionary saving is the part of that choice that responds to risk. The analysis of this choice began with a two-period model by {cite:t}`LelandPrecaution`, which {cite:t}`SibleyPIH` and {cite:t}`MillerPIH` extended to many periods. Interest in it grew after {cite:t}`zeldesStochastic` solved a benchmark version numerically and {cite:t}`barskymankiwzeldes:aer` traced its implications for the effects of government debt. Preferences here are the same in every period, which leaves aside the questions of time consistency raised by {cite:t}`laibson:goldeneggs` and others.

The problem has two parts: how resources carry over from one period to the next, and how they are divided within a period. Assets {math}`\aNrm_{t}` held at the close of period {math}`t` earn interest at the rate {math}`\rfree`, so the resources available in period {math}`t+1`, called *market resources* or "cash on hand," are

```{math}
:label: eq:UR-mtp1

\mNrm_{t+1} = \Rfree\aNrm_{t} + \yNrm_{t+1},
```

where {math}`\Rfree \equiv 1+\rfree` is the interest *factor* and {math}`\yNrm_{t+1}` is labor income. Think of {math}`\mNrm` as the balance in the consumer's bank account just after the paycheck and the interest have arrived. Spending in period {math}`t` is paid for out of {math}`\mNrm_{t}`, so the assets left at the end of the period are {math}`\aNrm_{t} = \mNrm_{t}-\cNrm_{t}`.

A good choice today requires knowing what each possible level of resources tomorrow is worth. The value function {math}`\vFunc_{t+1}(\mNrm_{t+1})` records exactly that; for now we take it as given. With time preference factor {math}`\DiscFac` and beliefs about next period's income captured by the expectations operator {math}`\Ex_{t}`, the value of ending period {math}`t` with assets {math}`\aNrm` is

```{math}
:label: eq:UR-vEnd

\vFunc_{\cntn,t}(\aNrm) = \DiscFac\,\Ex_{t}[\vFunc_{t+1}(\Rfree\aNrm+\tilde{\yNrm}_{t+1})],
```

where the tilde marks income that is not yet known in period {math}`t`. The value function for period {math}`t` is the value of the best division of {math}`\mNrm_{t}` between consumption and assets,

```{math}
\vFunc_{t}(\mNrm_{t}) = \max_{\cNrm}\left\{\uFunc(\cNrm)+\vFunc_{\cntn,t}(\mNrm_{t}-\cNrm)\right\},
```

and under standard assumptions the best division equates the marginal utility of consumption to the marginal value of assets:

```{math}
:label: eq:UR-FOC

\uP(\mNrm_{t}-\aNrm_{t}) = \vFunc_{\cntn,t}^{\prime}(\aNrm_{t}).
```

If the two sides differed, moving a little of the resources from consumption to assets, or back, would raise value.

{numref}`fig:EquateMargUtils` draws the two sides of {eq}`eq:UR-FOC` against {math}`\aNrm` for a given {math}`\mNrm_{t}`. Marginal utility {math}`\uP(\mNrm_{t}-\aNrm)` rises with {math}`\aNrm`, because saving more leaves less to consume. The marginal value of assets falls with {math}`\aNrm`, and the figure shows it twice: the lower curve for a consumer who is sure to receive next period's mean income, {math}`\Ex_{t}[\tilde{\yNrm}_{t+1}]`, and the upper curve for a consumer whose income is risky. Adding the risk moves the optimal choice of assets from {math}`\aNrm^{*}` to {math}`\aNrm^{**}`. Since {math}`\cNrm_{t}=\mNrm_{t}-\aNrm_{t}`, the consumer spends {math}`\aNrm^{**}-\aNrm^{*}` less, and that cut in spending is the precautionary saving the risk induces. Repeating the construction for every {math}`\mNrm_{t}` traces out the consumption function {math}`\cFunc_{t}(\mNrm_{t})`.

:::{figure} figures/EquateMargUtils.png
:name: fig:EquateMargUtils
:align: center
:class: note-under

Marginal utility of consumption and marginal value of end-of-period assets

Note: With risky income, {math}`\vFunc_{\cntn,t}^{\prime}(\aNrm) = \DiscFac\Rfree\,\Ex_{t}[\vFunc_{t+1}^{\prime}(\Rfree\aNrm+\tilde{\yNrm}_{t+1})]`; with income certain at its mean, it is {math}`\DiscFac\Rfree\,\vFunc_{t+1}^{\prime}(\Rfree\aNrm+\Ex_{t}[\tilde{\yNrm}_{t+1}])`. Drawn for a consumer for whom period {math}`t+1` is the last, so that {math}`\vFunc_{t+1}=\uFunc`, with {math}`\CRRA=2`, {math}`\DiscFac=\Rfree=1`, {math}`\mNrm_{t}=3`, and next period's income {math}`1-0.75` or {math}`1+0.75`. [[live version]](#UncertaintyRiskAversionAndPrudence-FigureNotebook)
:::

Why does the risk raise the marginal value of assets? Differentiating {eq}`eq:UR-vEnd` gives

```{math}
\vFunc_{\cntn,t}^{\prime}(\aNrm) = \DiscFac\Rfree\,\Ex_{t}[\vFunc_{t+1}^{\prime}(\Rfree\aNrm+\tilde{\yNrm}_{t+1})],
```

an expectation of a marginal value, which is exactly the kind of object the precautionary premium was built from. If {math}`\vFunc_{t+1}^{\prime}` is convex, that is, if the value function is prudent, a mean-zero risk raises the expectation, and the whole curve shifts up and to the right. {cite:t}`kimball:smallandlarge` shows that the value function's absolute prudence, {math}`-\vFunc_{t+1}^{\prime\prime\prime}/\vFunc_{t+1}^{\prime\prime}`, and its relative prudence, {math}`-\mNrm\vFunc_{t+1}^{\prime\prime\prime}/\vFunc_{t+1}^{\prime\prime}`, measure how far a risk of a given size shifts the curve. When the value function has constant relative risk aversion, its relative prudence is relative risk aversion plus one, as for CRRA utility above.

(sec:UncertaintyRiskAversionAndPrudence-AppendixResults)=
## Results in the Appendix

The [appendix](#sec:UncertaintyRiskAversionAndPrudence-Appendix) derives four further results, which are stated here without their derivations.

- *[Prudence with risk aversion and intertemporal substitution separated](#sec:UncertaintyRiskAversionAndPrudence-PrudenceKP).* For preferences of the Kreps-Porteus kind, which give relative risk aversion {math}`\CRRA` and the elasticity of intertemporal substitution {math}`\varsigma` a parameter each, the counterpart of relative prudence is {math}`(1+\varsigma\eta)\CRRA`, where {math}`\eta` is the elasticity of absolute risk tolerance with respect to wealth. It exceeds {math}`\CRRA` whenever absolute risk tolerance rises with wealth.
- *[When prudence must exceed risk aversion](#sec:UR-PrudenceExceedsRiskAversion).* If a small forced cut in consumption would lead an optimizing investor to take on more risk, the precautionary motive is stronger than risk aversion, whatever the objective function.
- *[Precautionary wealth and the target](#sec:UncertaintyRiskAversionAndPrudence-Target).* An impatient worker who risks losing labor income for good consumes less than without the risk, by an amount that vanishes as resources grow. The consumption function is strictly concave, and it leads resources to a stable target.
- *[Consumption growth at the target](#sec:UncertaintyRiskAversionAndPrudence-CGrowTarget).* At the target, the consumption of a worker who stays employed grows exactly as fast as that worker's labor income, whatever the interest rate and however impatient the worker; the precautionary motive's contribution to consumption growth takes whatever value makes this so.
