(sec:UncertaintyRiskAversionAndPrudence-Appendix)=
# Appendix: Uncertainty, Risk Aversion, and Prudence

This is the appendix to the chapter [Uncertainty, Risk Aversion, and Prudence](#sec:UncertaintyRiskAversionAndPrudence), which [states its results](#sec:UncertaintyRiskAversionAndPrudence-AppendixResults) without proof.

(sec:UncertaintyRiskAversionAndPrudence-PrudenceKP)=
## Separating Risk Aversion from Intertemporal Substitution

Under time-separable expected utility a single parameter does two jobs: {math}`\CRRA` measures relative risk aversion, and its inverse is the elasticity of intertemporal substitution, {math}`\varsigma = 1/\CRRA`. Preferences of the kind proposed by {cite:t}`KrepsPorteus:Prefs` give each its own parameter. {cite:t}`KimballWeil:Poss` work out how strong the precautionary motive is for such preferences: the counterpart of the chapter's [relative prudence](#sec:UR-AbsolutePrudence) becomes

```{math}
:label: eq:UR-PrudenceKW

\mathcal{P} = (1 + \varsigma\eta)\,\CRRA,
```

where {math}`\eta` measures how fast absolute risk tolerance grows with wealth: it is the elasticity of absolute risk tolerance with respect to wealth, which equals minus the elasticity of absolute risk aversion. Time-separable CRRA utility is the case {math}`\varsigma = 1/\CRRA` and {math}`\eta = 1`, which gives back {math}`\mathcal{P} = \CRRA+1`. More generally, since {math}`\varsigma` and {math}`\CRRA` are positive, any risk tolerance that rises with wealth ({math}`\eta>0`) makes the precautionary motive stronger than risk aversion: {math}`\mathcal{P}>\CRRA`.

(sec:UR-PrudenceExceedsRiskAversion)=
## When Prudence Must Exceed Risk Aversion

The inequality {math}`\mathcal{P}>\CRRA` is one instance of a far more general result, first suggested by {cite:t}`DrezeModigliani`. Suppose that a small forced cut in consumption, which leaves the consumer with more assets, would lead an optimizing investor to take on more risk; Drèze and Modigliani call this property "endogenously decreasing absolute risk aversion." Then, however unusual the objective function, the precautionary saving motive is stronger than risk aversion.

The argument runs through complementarity. If the extra assets that come from consuming less make the consumer willing to accept risks that were previously a matter of indifference, then lower consumption and the bearing of such risks are complements. Complementarity is symmetric, so taking on one of those risks makes lower consumption more attractive: given a free choice, a consumer who is induced to accept such a risk responds by consuming less. Risk aversion determines how much the consumer has to be paid to accept the risk, but that payment does not cancel the extra saving the risk induces.

Additive habit formation provides an example (in contrast to the multiplicative habits of {cite:t}`carroll:solvinghabits`). For a consumer with additive habits, consuming less today both raises assets and lowers the habit against which future consumption will be judged, so it unambiguously raises the consumer's willingness to bear risk. By the principle above, such a consumer is more prudent than risk averse.

(sec:UncertaintyRiskAversionAndPrudence-Target)=
## From Precautionary Saving to Precautionary Wealth

The chapter's [analysis of the consumer's problem](#sec:UR-ConsumersProblem) weighed the present against the future for a given level of resources {math}`\mNrm_{t}`. It cannot address what is perhaps the central question: by how much does precaution raise the resources that consumers hold? A framework that takes {math}`\mNrm` as given has nothing to say about that. Answering it requires a horizon long enough that {math}`\vFunc` and {math}`\vCntn` capture the value of all future periods, and assumptions under which optimal behavior is the same in every period, so that a single consumption function describes the relation between resources and spending.

The assumption that makes this work is impatience, understood as a condition on preferences that keeps wealth, or the ratio of wealth to income, from growing without bound. The [perfect foresight CRRA](#sec:PerfForesightCRRA) chapter defines the absolute patience factor {math}`\APFac \equiv (\Rfree\DiscFac)^{1/\CRRA}`, the factor by which a perfect foresight consumer's consumption grows. When labor income grows by the factor {math}`\PermGroFac`, the condition required is a growth impatience condition (GIC), which in its simplest form requires {math}`\APFac` to be less than {math}`\PermGroFac`; {cite:t}`BufferStockTheory` gives the precise conditions. With no income growth, the GIC comes down to {math}`\APFac < 1`, which holds exactly when {math}`\Rfree\DiscFac < 1`.

Given impatience, the exact nature of the income risk matters less. A particularly simple case adapts a model of {cite:t}`toche:urisk`, which [the chapter on a tractable model of buffer stock saving](#sec:TractableBufferStock) develops in full. A consumer is either a worker or a retiree. Retirees receive no labor income and consume out of their wealth. Workers are paid a steady wage, but each period carries the same probability {math}`\urate` that they will be forced to retire, and that is the only risk in the model. With CRRA utility a retiree faces no risk at all, and behaves very simply: they spend a constant fraction of {math}`\mNrm` every period, a fraction set by the degree of impatience and by the elasticity of intertemporal substitution {math}`1/\CRRA`. The worker's problem is more interesting. It is the subject of the chapter on a tractable model of buffer stock saving, and {numref}`fig:ConsFuncTarget` shows its solution, with everything measured relative to the worker's permanent labor income.

:::{margin}
(UncertaintyRiskAversionAndPrudence-Appendix-FigureNotebook)=
The chapter's [figure notebook](../../consumption/UncertaintyRiskAversionAndPrudence/UncertaintyRiskAversionAndPrudence.ipynb) draws this figure. Open it in [Colab](https://colab.research.google.com/github/intertemporal-choice/intertemporal-choice.github.io/blob/main/content/consumption/UncertaintyRiskAversionAndPrudence/UncertaintyRiskAversionAndPrudence.ipynb) or [Binder](https://mybinder.org/v2/gh/intertemporal-choice/intertemporal-choice.github.io/main?labpath=content/consumption/UncertaintyRiskAversionAndPrudence/UncertaintyRiskAversionAndPrudence.ipynb).
:::

:::{figure} /content/consumption/UncertaintyRiskAversionAndPrudence/figures/ConsFuncTarget.png
:name: fig:ConsFuncTarget
:align: center
:class: note-under

The Consumption Function and the Target

Note: The consumption function {math}`\cFunc(\mNrm)` of a worker who faces a risk of forced retirement, the consumption function {math}`\cFuncAbove(\mNrm)` of the same worker without the risk, and the level of consumption that would leave a worker who stays employed with unchanged {math}`\mNrm`. The first and the last meet at the target {math}`\mTrgNrm`. Drawn for the benchmark parameters of the tractable buffer stock model: {math}`\urate=0.005`, {math}`\DiscFac=1/1.10`, {math}`\Rfree=1.03`, {math}`\PermGroFac=1` and {math}`\CRRA=2`. [[live version]](#UncertaintyRiskAversionAndPrudence-Appendix-FigureNotebook)
:::

Start with the straight black line. For any {math}`\mNrm`, it gives the spending at which a worker who keeps the job would start next period with the same {math}`\mNrm`: labor income plus the interest earned on assets. It slopes upward because more resources earn more interest.

The upper line, {math}`\cFuncAbove(\mNrm)`, is the consumption function the worker would follow if the risk did not exist, with labor income adjusted so that removing the risk does not raise its expected growth. Impatience shows in the fact that this line lies everywhere above the black one: an impatient consumer who faced no risk would choose to spend more than could be sustained indefinitely. The lower curve is the consumption function {math}`\cFunc(\mNrm)` when the risk is present. Because the only difference between the two is the risk, the gap {math}`\cFuncAbove(\mNrm)-\cFunc(\mNrm)` is the precautionary saving of a worker with resources {math}`\mNrm`.

Under standard assumptions about preferences and risk, the consumption function crosses the black line, and {cite:t}`BufferStockTheory` proves that it crosses it only once. The crossing defines a *target* level of resources, {math}`\mTrgNrm`: a worker who has {math}`\mTrgNrm` today, and stays employed, will have {math}`\mTrgNrm` again next period. The target is stable. Below it, consumption is less than labor income plus interest, so {math}`\mNrm` rises, and consumption climbs along {math}`\cFunc(\mNrm)` toward the target; above it, consumption exceeds labor income plus interest, and {math}`\mNrm` falls. The worker holds a *buffer stock* of wealth, and aims at the target.

Three properties of {numref}`fig:ConsFuncTarget` summarize the effect of uncertainty:

1. {math}`\cFunc(\mNrm) < \cFuncAbove(\mNrm)`: consumption is lower when the future is uncertain.
2. {math}`\lim_{\mNrm\to\infty}\left(\cFuncAbove(\mNrm)-\cFunc(\mNrm)\right) = 0`: as resources grow without bound, the effect of the labor income risk vanishes. (The approach is slow, and the figure's range does not show it.)
3. {math}`\cFunc(\mNrm)` is strictly concave, so {math}`\cFunc^{\prime}(\mNrm)`, the share of an unexpected extra dollar that is spent, is larger for poorer consumers than for richer ones.

The concavity has an intuition close to that of liquidity constraints. When a consumer's liquidity constraint binds, a little extra cash is spent in full, an MPC of one; after a large windfall the constraint no longer binds, and the MPC falls below one. With a precautionary motive, each extra unit of wealth eases the restraint that the risk places on spending, and the relief is greater for a consumer with few resources, living close to the edge, than for one with plenty. Liquidity constraints, precautionary motives, or both together therefore make the consumption function concave ({cite:t}`carroll&kimball:concavity`; {cite:t}`LiqConstr`), and {cite:t}`huggett:higherW` shows that concavity of the consumption function in turn means higher wealth in equilibrium.

(sec:UncertaintyRiskAversionAndPrudence-CGrowTarget)=
### Consumption Growth at the Target

A target has a consequence that is surprising at first sight: at the target, the consumption of a worker who stays employed grows exactly as fast as that worker's labor income, by the factor {math}`\PermGroFac/(1-\urate)`, whatever the interest rate and however impatient the worker is. Since {math}`\urate` is small, its growth rate is close to the predictable growth rate of labor income, {math}`\PermGroRte`:

```{math}
:label: eq:UR-CGrowTarget

\Ex_{t}[\Delta\log\cNrm^{e}_{t+1}] = \log\PermGroFac-\log(1-\urate) \approx \PermGroRte,
```

where the superscript {math}`e` denotes a worker who stays employed. That consumption grows with income may seem natural, but it seems at odds with the usual way of studying consumption growth, through an approximation to the first-order condition, or Euler equation:

```{math}
:label: eq:UR-CGrowEuler

\Ex_{t}[\Delta\log\cNrm^{e}_{t+1}] \approx \CRRA^{-1}(\rfree-\discRte) + \phi,
```

in which {math}`\discRte` is the time preference rate and {math}`\phi` is the contribution of the precautionary motive to consumption growth. There is no contradiction, because {math}`\phi` is not a fixed number: it depends on where the consumer is relative to the target. Equating {eq}`eq:UR-CGrowTarget` and {eq}`eq:UR-CGrowEuler` gives its value at the target,

```{math}
:label: eq:UR-phi

\phi \approx \PermGroRte - \CRRA^{-1}(\rfree-\discRte).
```

At the target, the precautionary contribution takes whatever value is needed to make consumption grow with income. Prudence is thus the engine of buffer stock saving: it determines how strongly a consumer cuts spending in response to risk, and through the target it determines how much precautionary wealth the consumer ends up holding.
