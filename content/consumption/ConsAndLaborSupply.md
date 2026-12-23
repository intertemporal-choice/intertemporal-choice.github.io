(sec:ConsAndLaborSupply)=
# Consumption and Labor Supply

[The Fisher two-period problem](#sec:2PeriodLCModel) takes the consumer's income as given. Here we generalize to a consumer who also chooses how much to work. Within a period, the consumer divides spending between consumption and leisure so that the ratio of their marginal utilities equals the wage. With the Cobb-Douglas utility function that [fits the long-run facts](#sec:CLS-WhyCobbDouglas), the division is in constant proportions, so hours of work do not trend as wages rise. Across periods, [the problem is Fisher's again](#sec:CLS-TwoPeriods), with total spending on consumption and leisure in place of consumption, and the value of the consumer's time in place of income. A wage that is higher for life leaves hours of work unchanged, but [a wage that is higher only for a while raises them](#sec:CLS-PermanentTemporary) while it lasts.

The model's [prediction for hours of work over a lifetime](#sec:CLS-LifetimeHours) is its weak point: people should work much more when their wage is predictably high than they do. The [intertemporal elasticity of labor supply](#sec:CLS-Elasticity) is smaller than the model says. The failure returns in the [real business cycle (RBC) model](#sec:RBC-Prescott), whose account of fluctuations in hours rests on the same mechanism.

(sec:CLS-WithinPeriod)=
## Leisure Is a Good Whose Price Is the Wage

Consider a consumer with utility function

```{math}
\uFunc(\cNrm_{t},\leisure_{t})
```

where {math}`\leisure_{t}` is leisure (mnemonic: {math}`\leisure` for laZiness) and {math}`\cNrm_{t}` is consumption. Normalize maximum labor supply to {math}`1`; actual labor supply is {math}`\labor_{t}`, so

```{math}
\labor_{t} + \leisure_{t} = 1.
```

The wage for one unit of time is {math}`\Wage_{t}`, and labor income is the wage multiplied by labor supplied,

```{math}
\begin{aligned}
\yNrm_{t} & = \Wage_{t}\labor_{t} \\
& = (1-\leisure_{t})\Wage_{t}.
\end{aligned}
```

Leisure is a good the consumer buys: its price is {math}`\Wage_{t}` (your income is lower by this amount for every extra unit of time not worked), and the price of consumption is 1. Suppose the consumer has a fixed amount {math}`\xNrm_{t}` to spend in period {math}`t` on consumption and leisure,

```{math}
:label: eq:xdef

\xNrm_{t} = \cNrm_{t}+\leisure_{t} \Wage_{t},
```

where {math}`\xNrm_{t}` can differ from income {math}`\yNrm_{t}` because this might be a single period in [a multi-period problem](#sec:CLS-TwoPeriods).

The first order condition for leisure says that the ratio of the marginal utility of leisure to that of consumption should equal the wage,

```{math}
:label: eq:CLS-focwucul

\Wage_{t} = \left(\frac{\uFunc^{\leisure}}{\uFunc^{\cNrm}}\right).
```

:::{margin}
{math}`\uFunc^{\cNrm}` and {math}`\uFunc^{\leisure}` are the derivatives of {math}`\uFunc` with respect to {math}`\cNrm` and {math}`\leisure`, evaluated at the period's values {math}`(\cNrm_{t},\leisure_{t})`. Formally, substitute {math}`\cNrm_{t} = \xNrm_{t}-\Wage_{t}\leisure_{t}` from {eq}`eq:xdef` into the utility function and maximize {math}`\uFunc(\xNrm_{t}-\Wage_{t}\leisure_{t},\leisure_{t})` over {math}`\leisure_{t}`; the first order condition is {math}`- \uFunc^{\cNrm}\Wage_{t} + \uFunc^{\leisure} = 0`.
:::

This is the classic condition that the ratio of prices of two goods should equal the ratio of their marginal utilities, which applies in any standard microeconomic problem. For a quantitative comparison of how this condition manifests itself in the U.S. and Europe, see {cite:t}`zwiebelLeisure`.

(sec:CLS-WhyCobbDouglas)=
## Cobb-Douglas Utility Keeps Hours From Trending

Over long periods as wages have risen in the U.S., the proportion of time spent working has changed little. {cite:t}`rameyFrancisLeisure` estimate that productivity rose about ninefold between 1900 and 2005, and the real wage with it. In their figures average weekly hours of work per person aged 14 or over fell only from about 28 to about 23, and for people aged 25 to 54 hardly changed (about 30 and 31).

Similarly, across countries with vastly different per capita incomes, or people with vastly different wages, the variation in {math}`\leisure_{t}` is small compared to the difference in wages. {cite:t}`bickFuchsLagakosHours` find that output per hour is more than sixteen times as high in the richest third of countries as in the poorest third, while adults in the poorest third work about fifty percent more hours (28.5 per week against 19.0).

{cite:t}`keynesGrandchildren` predicted that the standard of life would be "between four and eight times as high" a hundred years later, and he was about right. He also expected work to shrink with it, to "three-hour shifts or a fifteen-hour week." It has not. Hours of work do respond to the wage in the long run: across many countries and more than a century, {cite:t}`boppartKrusellLabor` put their decline at a little below half a percent per year. But compared to the wage, they barely move.

These facts motivate the choice of utility function: to a first approximation, we want one for which a wage that is higher for life leaves hours of work unchanged. {cite:t}`kpr:prodn` show which utility functions have that property; with any other choice, hours of work trend up or down as long as wages keep growing. The simplest choice with no trend has an "outer" utility function {math}`\uFuncOuter(\bullet)` of a Cobb-Douglas aggregate of consumption and leisure,

:::{margin}
Hours can stay constant while wages grow steadily only if utility is the logarithm of consumption plus a function of leisure, or a power of consumption times a function of leisure. The Cobb-Douglas form is such a product when its outer function is CRRA, and such a sum when it is logarithmic.
:::

```{math}
\uFunc(\cNrm_{t},\leisure_{t}) = \uFuncOuter\left(\cNrm_{t}^{1-\leiShare}\leisure_{t}^{\leiShare}\right).
```

The two functions do different jobs. The Cobb-Douglas inner function governs how the consumer divides spending between consumption and leisure within a period. The outer function governs how willing the consumer is to move spending between periods, and plays no part within a period: in the ratio of marginal utilities in {eq}`eq:CLS-focwucul` its derivative cancels, leaving

```{math}
:label: eq:CLS-CobbDouglasFOC

\begin{aligned}
\Wage_{t} & = \left(\frac{\leiShare}{1-\leiShare}\right)\left(\frac{\cNrm_{t}}{\leisure_{t}}\right) \\
\Wage_{t} \leisure_{t} & = \cNrm_{t} \leiShare/(1-\leiShare).
\end{aligned}
```

:::{margin}
The marginal utilities are {math}`\uFunc^{\cNrm} = \uFuncOuter^{\prime}(\bullet)(1-\leiShare)\cNrm_{t}^{-\leiShare}\leisure_{t}^{\leiShare}` and {math}`\uFunc^{\leisure} = \uFuncOuter^{\prime}(\bullet)\leiShare\cNrm_{t}^{1-\leiShare}\leisure_{t}^{\leiShare-1}`, where {math}`\uFuncOuter^{\prime}(\bullet)` is the derivative of the outer function at {math}`\cNrm_{t}^{1-\leiShare}\leisure_{t}^{\leiShare}`. It multiplies both, so it cancels in their ratio.
:::

Spending on leisure is a fixed multiple of spending on consumption. Since the two add up to {math}`\xNrm_{t}`,

```{math}
:label: eq:CLS-shares

\begin{aligned}
\cNrm_{t} & = (1-\leiShare)\xNrm_{t} \\
\Wage_{t}\leisure_{t} & = \leiShare\xNrm_{t}.
\end{aligned}
```

As with any two goods and a Cobb-Douglas utility function, the consumer spends a constant share of the total on each.

To see why this choice produces no trend, consider a model in which the lifetime is a single period. The consumer's only resource is one unit of time, which is worth {math}`\Wage_{t}`, so {math}`\xNrm_{t}=\Wage_{t}` and

```{math}
:label: eq:CLS-leisureShare

\begin{aligned}
\cNrm_{t} & = (1-\leiShare)\Wage_{t} \\
\leisure_{t} & = \leiShare
\end{aligned}
```

so leisure is constant (it does not trend up or down with the level of wages). A higher wage makes leisure more expensive, which by itself would lead the consumer to take less (the substitution effect). But it also makes the consumer richer in the same proportion, which by itself would lead the consumer to take more (the income effect). For a Cobb-Douglas utility function the two effects exactly cancel.

:::{margin}
The two effects can be told apart [when the wage is higher only for a while](#sec:CLS-PermanentTemporary): see {eq}`eq:CLS-temporaryWage`.
:::

For [the two-period problem](#sec:CLS-TwoPeriods) we need the utility that a given amount of spending buys. Substituting {eq}`eq:CLS-shares` into the Cobb-Douglas aggregate,

```{math}
:label: eq:CLS-utilityInX

\begin{aligned}
\cNrm_{t}^{1-\leiShare}\leisure_{t}^{\leiShare} & = ((1-\leiShare)\xNrm_{t})^{1-\leiShare}(\leiShare \xNrm_{t}/\Wage_{t})^{\leiShare} \\
& = (1-\leiShare)^{1-\leiShare}\leiShare^{\leiShare}\xNrm_{t}\Wage_{t}^{-\leiShare}.
\end{aligned}
```

This is a constant, multiplied by spending deflated by {math}`\Wage_{t}^{\leiShare}`. When the price of consumption is 1 and the price of leisure is {math}`\Wage_{t}`, {math}`\Wage_{t}^{\leiShare}` measures the price of the aggregate.

(sec:CLS-TwoPeriods)=
## With Two Periods, the Problem Is Fisher's

Now consider a two period lifetime in which each period has a utility function of the same form and the lifetime problem is

```{math}
:label: eq:CLS-twoPeriodProblem

\max \uFunc(\cNrm_{1},\leisure_{1}) + \DiscFac \uFunc(\cNrm_{2},\leisure_{2})
```

subject to a lifetime budget constraint

```{math}
:label: eq:DBC

\cNrm_{2} = (\Wage_{1}(1-\leisure_{1})-\cNrm_{1})\Rfree + (1-\leisure_{2}) \Wage_{2}.
```

Move the spending on leisure in each period to join the spending on consumption, and the budget constraint is

```{math}
:label: eq:CLS-ibc

\begin{aligned}
\xNrm_{2} & = (\Wage_{1}-\xNrm_{1})\Rfree + \Wage_{2} \\
\xNrm_{1}+\Rfree^{-1}\xNrm_{2} & = \Wage_{1}+\Rfree^{-1}\Wage_{2} \equiv \hNrm_{1}.
\end{aligned}
```

This is [the intertemporal budget constraint of the Fisher problem](#eq:2PLC-ibc), with total spending {math}`\xNrm` in place of consumption. [Human wealth](#eq:humw) {math}`\hNrm_{1}` is now the present discounted value of the wage: of what the consumer would earn by working all the time.

:::{margin}
Actual labor income, {math}`\yNrm_{t} = \Wage_{t}-\Wage_{t}\leisure_{t}`, is what is left after buying leisure. As in the simplest case of the Fisher problem, the consumer starts life with no bank balances.
:::

The consumer will divide each period's spending as in {eq}`eq:CLS-shares`, so the only remaining choice is how much to spend in each period: the choice in the Fisher problem. If the "outer" utility function is of the [CRRA form](#eq:crrautil) {math}`\uFuncOuter(\chi) = \chi^{1-\CRRA}/(1-\CRRA)`, then by {eq}`eq:CLS-utilityInX` utility in period {math}`t` is a constant multiplied by {math}`\Wage_{t}^{-\leiShare(1-\CRRA)}\xNrm_{t}^{1-\CRRA}/(1-\CRRA)`, and the problem is

```{math}
\max_{\xNrm_{1}} \left\{\Wage_{1}^{-\leiShare(1-\CRRA)}\frac{\xNrm_{1}^{1-\CRRA}}{1-\CRRA} + \DiscFac \Wage_{2}^{-\leiShare(1-\CRRA)}\frac{\xNrm_{2}^{1-\CRRA}}{1-\CRRA}\right\}
```

subject to {eq}`eq:CLS-ibc`. The first order condition is

```{math}
:label: eq:CLS-CRRAEuler

\begin{aligned}
\Wage_{1}^{-\leiShare(1-\CRRA)} \xNrm_{1}^{-\CRRA} & = \Rfree\DiscFac \Wage_{2}^{-\leiShare(1-\CRRA)} \xNrm_{2}^{-\CRRA} \\
\xNrm_{2}/\xNrm_{1} & = (\Rfree\DiscFac)^{1/\CRRA} (\Wage_{2}/\Wage_{1})^{-\leiShare(1-\CRRA)/\CRRA}
\end{aligned}
```

and consumption grows by the same factor as spending, {math}`\cNrm_{2}/\cNrm_{1}=\xNrm_{2}/\xNrm_{1}`, because consumption is a constant share of spending. So in general consumption growth depends on wage growth.

The reason: the wage is the price of leisure, so a rising wage makes the aggregate more expensive in the second period than in the first. Dividing spending in each period by the price of the aggregate, the {math}`\Wage_{t}^{\leiShare}` that deflates spending in {eq}`eq:CLS-utilityInX`, turns {eq}`eq:CLS-CRRAEuler` into

```{math}
:label: eq:CLS-realEuler

\frac{\xNrm_{2}\Wage_{2}^{-\leiShare}}{\xNrm_{1}\Wage_{1}^{-\leiShare}} = \left(\DiscFac\Rfree\,(\Wage_{1}/\Wage_{2})^{\leiShare}\right)^{1/\CRRA}.
```

This is [the Euler equation of the Fisher problem](#eq:c1euler), at the real interest factor {math}`\Rfree\,(\Wage_{1}/\Wage_{2})^{\leiShare}`. A higher wage in the second period acts like a lower interest rate. The consumer buys less of the aggregate in the second period, when it costs more; but each unit bought then takes more spending. Which effect wins depends on {math}`\CRRA`, whose inverse is [the intertemporal elasticity of substitution in the Fisher problem](#eq:2PLC-substitutionElasticity). With {math}`\CRRA > 1`, spending is higher in the period when the wage is higher, and consumption with it. Consumption depends on the wage whenever consumption and leisure are not independent in utility. {cite:t}`heckmanLifeCycle` pointed out that the dependence could explain why [consumption and income rise and fall together over the life cycle](#sec:CLS-LifetimeHours).

From now on, assume the "outer" utility function is logarithmic, {math}`\uFuncOuter(\chi) = \log \chi`, the {math}`\CRRA \rightarrow 1` limit of {eq}`eq:CLS-CRRAEuler`. The two effects then cancel: the wage term drops out, and the growth of consumption and of spending depends only on the interest factor and the time preference factor,

:::{margin}
See the [math fact](#fact:crralim) showing that {math}`\chi^{1-\CRRA}/(1-\CRRA)` approaches {math}`\log \chi` as {math}`\CRRA` approaches 1.
:::

```{math}
:label: eq:CLS-logEuler

\cNrm_{2}/\cNrm_{1} = \xNrm_{2}/\xNrm_{1} = \Rfree\DiscFac.
```

The *level* of spending follows from the intertemporal budget constraint, as in the Fisher problem. Substituting {math}`\xNrm_{2}=\Rfree\DiscFac\xNrm_{1}` into {eq}`eq:CLS-ibc`,

```{math}
:label: eq:CLS-levels

\begin{aligned}
\xNrm_{1}(1+\DiscFac) & = \hNrm_{1} \\
\xNrm_{1} & = \hNrm_{1}/(1+\DiscFac) \\
\cNrm_{1} & = (1-\leiShare)\hNrm_{1}/(1+\DiscFac) \\
\leisure_{1} & = \leiShare \hNrm_{1}/((1+\DiscFac)\Wage_{1}).
\end{aligned}
```

The expression for {math}`\xNrm_{1}` is [the consumption function of the Fisher problem](#eq:2PLC-cFuncLog) for logarithmic utility and no initial bank balances; those for {math}`\cNrm_{1}` and {math}`\leisure_{1}` divide that spending between consumption and leisure in their constant shares. So consumption when young is a fixed fraction of human wealth, and {math}`(1-\leiShare)` appears because a constant share {math}`\leiShare` of resources goes to leisure rather than to consumption goods.

In the Fisher problem, the profile of consumption was unrelated to that of labor income over the lifetime, so "[Fisherian Separation](#par:2PLC-FisherianSeparation)" held. In this model, Fisherian Separation means that the profile of {math}`\cNrm` is unrelated to the profile of wages {math}`\Wage`; however, the lifetime profile of *leisure spending* is identical to that of consumption spending,

```{math}
:label: eq:LabSup

\begin{aligned}
(\Wage_{2} \leisure_{2})/(\Wage_{1}\leisure_{1}) & = \cNrm_{2}/\cNrm_{1} = \Rfree\DiscFac \\
\leisure_{2}/\leisure_{1} & = \Rfree\DiscFac \Wage_{1}/\Wage_{2} \\
(1-\labor_{2})/(1-\labor_{1}) & = \Rfree\DiscFac \Wage_{1}/\Wage_{2}
\end{aligned}
```

so leisure moves opposite to wages, which means labor supply {math}`\labor = 1-\leisure` moves with wages. This makes intuitive sense: You want to work harder when work pays better.

(sec:CLS-PermanentTemporary)=
## Only a Temporary Wage Change Moves Hours

How much harder depends on whether the change in the wage is permanent (higher for life) or temporary (higher only for a while). From {eq}`eq:CLS-levels` and {eq}`eq:LabSup`, leisure at the two ages is

```{math}
:label: eq:CLS-leisureLevels

\begin{aligned}
\leisure_{1} & = \leiShare \hNrm_{1}/((1+\DiscFac)\Wage_{1}) \\
\leisure_{2} & = \Rfree\DiscFac\leiShare \hNrm_{1}/((1+\DiscFac)\Wage_{2}).
\end{aligned}
```

At each age the consumer spends a fixed fraction of human wealth on leisure, and how much leisure that buys depends on its price at that age, the wage.

Start with a consumer whose wage is the same at both ages, {math}`\Wage_{1}=\Wage_{2}=\Wage`, and let {math}`\Rfree=\DiscFac=1`. Human wealth is then {math}`\hNrm_{1}=2\Wage`, and {eq}`eq:CLS-leisureLevels` gives

```{math}
:label: eq:CLS-equalWages

\leisure_{1} = \leisure_{2} = \leiShare,
```

as in the single period model of {eq}`eq:CLS-leisureShare`: the consumer works {math}`1-\leiShare` of the time at both ages.

Suppose first that the wage rises by one percent at both ages. Human wealth rises by one percent, and so does spending on leisure at each age; but the price of leisure has risen by one percent too, so leisure does not change. The single period model gave the same result, and the Cobb-Douglas utility function [was chosen to deliver it](#sec:CLS-WhyCobbDouglas): a permanent change in the wage leaves hours of work unchanged.

Suppose instead that the wage rises by a small amount when young only. Human wealth is {math}`\hNrm_{1}=\Wage_{1}+\Rfree^{-1}\Wage_{2}`, so it rises by only {math}`\Wage_{1}/\hNrm_{1}` percent for each percent rise in {math}`\Wage_{1}`, and differentiating the logarithms of {eq}`eq:CLS-leisureLevels` gives

```{math}
:label: eq:CLS-temporaryWage

\begin{aligned}
\frac{d \log \leisure_{1}}{d \log \Wage_{1}} & = \frac{\Wage_{1}}{\hNrm_{1}} - 1 \\
\frac{d \log \leisure_{2}}{d \log \Wage_{1}} & = \frac{\Wage_{1}}{\hNrm_{1}}.
\end{aligned}
```

The term {math}`\Wage_{1}/\hNrm_{1}` is the income effect: the consumer is richer, and takes more leisure at both ages. The {math}`{-1}` is the substitution effect: leisure has become more expensive, but only when young. For our consumer {math}`\Wage_{1}/\hNrm_{1}=1/2`, so a wage one percent higher when young means half a percent less leisure when young and half a percent more when middle aged. If the consumer works half the time ({math}`\leiShare=1/2`), that is half a percent more work when young and half a percent less when middle aged.

A temporary change in the wage moves hours because its income effect is spread over the whole lifetime, while its substitution effect falls entirely on the period when the wage is high. With many periods in place of two, the wage of any one period would be a small part of human wealth and the income effect close to zero. Little but the substitution effect would be left: leisure in that period would fall by one percent for each percent rise in its wage. That is how the [RBC model](#sec:RBC-Prescott) gets hours of work to move with productivity.

(sec:CLS-LifetimeHours)=
## Hours Follow the Wage Less Than the Model Says

A lifetime has its own predictable changes in the wage. Empirically, wages in the U.S. tend to grow between youth and middle age by a factor of about 2 to 3 (depending on occupation and education). At any one date, men with twenty years of experience are paid nearly twice as much per hour as men just starting {cite:p}`lagakosEtAlWageGrowth`, and wages in general rise over those twenty years too. But labor supply is about the same for 55 year olds as for 25 year olds, {math}`\labor_{2} \approx \labor_{1}`: among those who work, average weekly hours are about 42 at ages 25 to 34 and about 40 at ages 55 to 64 {cite:p}`mcgrattanRogersonHours`. What does the model say?

Assume {math}`\Rfree\DiscFac=1` and define wage growth as {math}`\WGroFac=\Wage_{2}/\Wage_{1}`. Assume young people work about half their waking hours {math}`\labor_{1}=(1/2)` (remember vacations, weekends, etc.!). Under these assumptions, {eq}`eq:LabSup` becomes

:::{margin}
Working half the time when young is an assumption about {math}`\leiShare`: by {eq}`eq:CLS-levels`, {math}`\leisure_{1}=1/2` requires {math}`\leiShare(1+\WGroFac/\Rfree)/(1+\DiscFac)=1/2`.
:::

```{math}
:label: eq:LabSupNewer

\begin{aligned}
1-\labor_{2} & = (1-\labor_{1})/\WGroFac \\
\labor_{2} & = 1 - 1/(2\WGroFac).
\end{aligned}
```

Suppose {math}`\WGroFac=3`. Then {eq}`eq:LabSupNewer` becomes {math}`\labor_{2} = (5/6)`, so the theory says middle aged people work more than young people by {math}`(2/6)/(3/6)=2/3`. This is of course absurd: middle aged people would barely have time to breathe.

One objection is that we assumed {math}`\Rfree\DiscFac=1`, which by {eq}`eq:CLS-logEuler` implies that consumption when young equals consumption when middle aged. In fact, on average consumption grows by about the same amount as wages between youth and middle age {cite:p}`carroll&summers:cparallelsy`. So perhaps the right assumption is {math}`\Rfree\DiscFac/\WGroFac = 1`. Under this assumption, {eq}`eq:LabSup` gives {math}`\labor_{2}=\labor_{1}`, matching the empirical fact.

:::{margin}
Why consumption follows income so closely over the life cycle is the subject of [Buffer Stock Saving and Age Profiles](#sec:BufferStockAgeProfiles).
:::

However, wage growth differs predictably across occupations and education groups {cite:p}`carroll&summers:cparallelsy`. Write {math}`\WGroFac_{i}=\WGroFac\Gamma_{i}`, where {math}`\Gamma_{i}` differs across occupations indexed by {math}`i`, and plausible values range from {math}`\Gamma_{i}=0.5` (manual laborers) to {math}`\Gamma_{i}=1.5` (doctors), leaving the average of {math}`\Gamma_{i}` across the two groups at {math}`1`. Empirically, labor supply varies rather little across these groups, both in youth and in middle age.

:::{margin}
{cite:t}`carroll&summers:cparallelsy` show income by age for nine occupations and five levels of education, and hourly earnings and yearly hours by age for two education groups, from {cite:t}`ghezBeckerAllocation`. Hours vary little with age in either group, though the profiles of earnings differ.
:::

Assuming {math}`\Rfree\DiscFac/\WGroFac=1`, rewrite {eq}`eq:LabSup` for each occupation as

```{math}
1-\labor_{2} = (1-\labor_{1})/\Gamma_{i}.
```

If {math}`\labor_{1} = 1/2`, then for {math}`\Gamma_{i}=0.5` this gives {math}`1-\labor_{2}=1`: manual laborers would work zero hours when middle aged. For {math}`\Gamma_{i}=1.5` it gives {math}`1-\labor_{2}=1/3`, or {math}`\labor_{2}=2/3`, so doctors would work much harder when middle aged than when young. Thus, the theory says that if labor supplies are equal when young (which is approximately true), they should differ drastically by middle age (which is not remotely true). That is, lifetime labor supply seems to respond little to predictable variation in lifetime wages.

:::{margin}
Manual laborers are exactly at the limit: leisure cannot exceed the time available, so for any smaller {math}`\Gamma_{i}` the answer would still be zero hours.
:::

(sec:CLS-Elasticity)=
## Labor Supply Is Less Elastic Than the Model Says

The literature sums up the failure in a single number. Taking logarithms of the ratio of leisure at the two ages in {eq}`eq:LabSup`,

```{math}
:label: eq:CLS-logLabSup

\begin{aligned}
\log (\leisure_{2}/\leisure_{1}) & = \log \Rfree\DiscFac - \log (\Wage_{2}/\Wage_{1}) \\
& \approx \rfree - \discRte - \log (\Wage_{2}/\Wage_{1})
\end{aligned}
```

:::{margin}
The approximation is the math fact [LogEps](#fact:logeps). The RBC model's [equation for the growth of leisure](#eq:RBC-leisureGrowth) is this one, between each period and the next.
:::

where {math}`\rfree` and {math}`\discRte` are the interest rate and the time preference rate, {math}`\Rfree=1+\rfree` and {math}`\DiscFac=1/(1+\discRte)`. A wage one percent higher in the second period than in the first means leisure one percent lower: the elasticity of leisure with respect to a predictable difference in the wage is {math}`{-1}`, the substitution effect in {eq}`eq:CLS-temporaryWage`. Since {math}`\labor=1-\leisure`, one percent less leisure is {math}`\leisure/\labor` percent more labor, so the corresponding elasticity of labor supply is {math}`\leisure/\labor`: 1 for someone who works half the time, and 2 for someone who works a third. This is the *intertemporal elasticity of labor supply* (also called the Frisch elasticity).

Estimates from the hours and wages of individual workers are smaller. For men in their prime working years, the classic estimates of {cite:t}`macurdyLelasticity` are below one half. Reviewing the evidence since, {cite:t}`chettyEtAlMicroMacro` conclude that it supports about one half for the hours of people who work ({cite:t}`blundmac99` survey the methods). The literature calls this a "small intertemporal elasticity of labor supply."

The model's elasticity of {math}`\leisure/\labor` comes from the Cobb-Douglas form, not from the absence of a trend in hours. [The conditions](#sec:CLS-WhyCobbDouglas) of {cite:t}`kpr:prodn` are also met by utility functions that add a function of leisure to the logarithm of consumption, and that function can be chosen to give any elasticity. So the evidence rejects a large elasticity, not the kind of utility function that keeps hours from trending.

The estimates from individual workers may be too low, for a reason the model leaves out. If working also builds the skills that raise later wages, the wage understates the reward to work when young: {cite:t}`imaiKeaneHumanCapital` estimate an elasticity of 3.8 when they allow for the skills. For this reason among others, {cite:t}`keaneRogersonReassessment` argue that small estimates from individual workers are compatible with a large response of hours in total.

The size of the elasticity matters well beyond the life cycle. To explain how much hours of work fluctuate over the business cycle as the response to temporary changes in the wage, the [RBC model](#sec:RBC-Prescott) needs an elasticity several times larger than the estimates from individual workers {cite:p}`chettyEtAlMicroMacro`.
