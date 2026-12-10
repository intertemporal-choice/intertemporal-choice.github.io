(sec:RBC-Prescott)=
# The Prescott Real Business Cycle Model

In the Real Business Cycle model of {cite:t}`prescottTheoryAhead`, business cycles are the efficient response of a representative household to shocks to technology. [Its hours vary about half as much as the data's](#sec:RBC-Data), and [what would make them vary more](#sec:RBC-WhyHoursFluctuate) is a willingness to shift work across time that microeconomic studies do not find. {cite:t}`summers:skeptical` and others [doubted its parameters, its shocks and its silence about prices](#sec:RBC-Critique). [The literature since](#sec:RBC-ToHANK) kept Prescott's method and added what his model left out.

:::{margin}
The good news: every ingredient used in construction of this model is something we have studied in depth earlier in the class; links will be provided as we go.
:::

(sec:RBC-Household)=
## Cobb-Douglas Utility Gives Hours No Trend

A representative household maximizes

```{math}
\Ex_{t} \left[\sum_{n=0}^{\infty} \DiscFac^{n}\uFunc(\cNrm_{t+n},\leisure_{t+n})      \right]
```

where {math}`\leisure_{t}` is the fraction of its time spent at leisure and {math}`\labor_{t}` the fraction spent working, so that

```{math}
\begin{gathered}\begin{aligned}
        \labor_{t}+\leisure_{t} & =  1.
\end{aligned}\end{gathered}
```

Utility is

```{math}
\begin{gathered}\begin{aligned}
        \uFunc(\cNrm,\leisure) & =  \frac{(\cNrm^{1-\leiShare}\leisure^{\leiShare})^{1-\CRRA}-1}{1-\CRRA} .
\end{aligned}\end{gathered}
```

Over the past century in the U.S., wages have risen substantially, but hours
worked per person have not declined much if at all {cite:p}`rameyFrancisLeisure`. What kind of utility function keeps the budget share of a good (leisure) constant even as its price changes sharply? [A Cobb-Douglas one](#sec:CLS-WhyCobbDouglas).

:::{margin}
**Per person.** {cite:t}`rameyFrancisLeisure` find hours of work for people of prime age essentially unchanged over the century, the rise in women's hours making up for the fall in men's.
:::

Within each period the household 'buys' leisure at price {math}`\Wage_{t}` and consumption at price 1, so the ratio of their marginal utilities equals the wage. With Cobb-Douglas utility, spending on leisure is a fixed multiple of consumption:

```{math}
:label: eq:wlc

\begin{gathered}\begin{aligned}
        \Wage_{t}\leisure_{t}/\cNrm_{t} & =  \left(\frac{\leiShare}{1-\leiShare}\right)      .
\end{aligned}\end{gathered}
```

:::{margin}
**The intratemporal condition.** Derived in [Consumption and Labor Supply](#eq:CLS-focwucul), with [Cobb-Douglas utility](#eq:CLS-CobbDouglasFOC): trading one unit of leisure for {math}`\Wage_{t}` of consumption leaves utility unchanged.
:::

Since {math}`\leisure` has been roughly constant over long periods, consumption has risen roughly in proportion to wages.

A wage that is high only for a while [hardly changes consumption](#sec:CLS-PermanentTemporary). Then {eq}`eq:wlc` says that leisure falls 1 percent for each percent the wage is higher, so hours rise {math}`\leisure/\labor` percent. That response of hours to a temporary change in the wage is the model's *[Frisch elasticity](#sec:CLS-Elasticity)* of labor supply: about 2, if leisure is twice hours.

The dynamic stochastic general equilibrium (DSGE) literature originally promised to calibrate its models from long-run facts (like the lack of a trend in {math}`\leisure`) or micro data (like elasticities estimated from household data). So how is {math}`\leiShare` calibrated?

:::{margin}
**Leisure equals its share,** as in [Consumption and Labor Supply's](#eq:CLS-leisureShare) one-period model.
:::

If consumption roughly equals labor income, {math}`\cNrm = (1-\leisure)\Wage`, {eq}`eq:wlc` gives {math}`\leisure = \leiShare`: the share of waking time not spent working. A 40-hour week and 8 hours of sleep a day leave 72 of 112 waking hours for leisure, {math}`72/112 \approx 0.64`. Prescott uses {math}`\leiShare = 2/3`, from the finding of {cite:t}`ghezBeckerAllocation` that households give a third of their productive time to the market. He also chooses log utility and {math}`\DiscFac = 0.96` per year (0.99 per quarter, the model's period).

:::{margin}
**Log utility.** The limit of CRRA utility as {math}`\CRRA \rightarrow 1`: [CRRALim](#fact:crralim). Plain {math}`\rho` is a different letter, [the persistence of productivity](#sec:RBC-Production).
:::

(sec:RBC-Production)=
## The Solow Residual Supplies the Shocks

The aggregate production function is Cobb-Douglas,

```{math}
\begin{gathered}\begin{aligned}
        \kLvl_{t+1} & =  (1-\deprRte) \kLvl_{t}+\yLvl_{t}-\cLvl_{t}  \\
        \yLvl_{t} & =  \PtyAgg_{t}\kLvl_{t}^{1-\labShare}\lLvl_{t}^{\labShare}
\end{aligned}\end{gathered}
```

where {math}`\NLvl` is the constant working population and {math}`\lLvl_{t} = \labor_{t}\NLvl` is aggregate labor input. Per member, capital, output and consumption are {math}`\kNrm = \kLvl/\NLvl`, {math}`\yNrm = \yLvl/\NLvl` and {math}`\cNrm = \cLvl/\NLvl`.

Competitive firms pay each factor its marginal product, so the wage and the gross return on capital are

:::{margin}
**Factor shares are exponents.** Marginal products exhaust output, by [Euler's theorem](#fact:eulerstheorem).
:::

```{math}
:label: eq:RBC-factorPrices

\begin{gathered}\begin{aligned}
        \Wage_{t} & =  \labShare \yNrm_{t}/\labor_{t}  \\
        \Rfree_{t} & =  1-\deprRte + (1-\labShare) \yNrm_{t}/\kNrm_{t}.
\end{aligned}\end{gathered}
```

Prescott sets labor's share to 64 percent and depreciation to {math}`\deprRte = 0.10` per year (0.025 per quarter). [In the steady state](#RBC-Prescott-FigureNotebook) hours are 0.30 of the time endowment, a little under a third because consumption exceeds labor income. Capital is about two and a half years' output, consumption about three-quarters of it, and the Frisch elasticity {math}`0.70/0.30 = 2.3`.

The crucial assumption is about productivity, since 'technology shocks' are assumed to drive business cycles.

Write {math}`\hat{X}_{t}` for the growth rate of a variable {math}`X`,

```{math}
\begin{gathered}\begin{aligned}
        \hat{X}_{t} & =  \left(\frac{X_{t}-X_{t-1}}{X_{t-1}}\right)
\end{aligned}\end{gathered}
```

so that the production function implies

:::{margin}
**Growth rates of a product add.** By [TaylorOne](#fact:taylorone) and [MultPlus](#fact:multplus).
:::

```{math}
\begin{gathered}\begin{aligned}
        \hat{\PtyAgg}_{t} & \approx  \hat{\yLvl}_{t}-\labShare \hat{\lLvl}_{t} - (1-\labShare)\hat{\kLvl}_{t}.
\end{aligned}\end{gathered}
```

(the [Solow residual](https://en.wikipedia.org/wiki/Solow_residual)).

Prescott 'estimates' the productivity process

```{math}
\begin{gathered}\begin{aligned}
        \hat{\PtyAgg}_{t} & =  \ptyGroRte + \epsilon_{t}
\end{aligned}\end{gathered}
```

with a standard deviation of {math}`\sigma_{\epsilon} = 0.76` percent per quarter. The standard deviation of the measured residual is 1.2 percent; Prescott assigns the rest to errors in measuring hours. The model he simulates sets growth to zero and makes productivity stationary and persistent, {math}`\log \PtyAgg_{t+1} = \rho \log \PtyAgg_{t} + \epsilon_{t+1}`, with {math}`\rho = 0.9` and the same {math}`\sigma_{\epsilon}`. A footnote says this process and the random walk "result in essentially the same fluctuations". {numref}`tab:PrescottMoments` shows that for hours they do not.

(sec:RBC-Data)=
## The Model's Hours Vary Half as Much as the Data's

Prescott assumes enough (perfect competition, etc.) that the social planner's solution is the competitive equilibrium. With log utility, the planner's problem is

:::{margin}
**The planner and the market agree.** As in [the decentralized RCK model](#sec:DecRCK-PlannerSolution).
:::

```{math}
:label: eq:objlog

\max \Ex_{t}\left[\sum_{n=0}^{\infty}\DiscFac^{n} \left((1-\leiShare) \log \cNrm_{t+n} + \leiShare \log (1-\labor_{t+n})\right)\right]
```

subject to

```{math}
\begin{gathered}\begin{aligned}
        \kNrm_{t+1} & =  (1-\deprRte) \kNrm_{t}+\PtyAgg_{t}\kNrm_{t}^{1-\labShare}\labor_{t}^{\labShare} - \cNrm_{t}  \\
        \log \PtyAgg_{t+1} & =  \rho \log \PtyAgg_{t} + \epsilon_{t+1}.
\end{aligned}\end{gathered}
```

Prescott would judge the model by whether it produces plausible standard deviations of the key variables. {numref}`tab:PrescottMoments` gathers those he reports, with our computations beside them. Two rows change the [Frisch elasticity](#sec:RBC-Household) from the model's 2.3: to 0.75, the value microeconomic studies support ([Summers's critique](#sec:RBC-Critique)), and to infinity ([indivisible labor](#sec:RBC-IndivisibleLabor)).

:::{list-table} Standard deviations of key variables, in percent, data versus model
:header-rows: 1
:widths: 32 17 17 17 17
:name: tab:PrescottMoments

*   -
    -   Shock
    -   Output
    -   Hours
    -   Hours/Output
*   -   U.S. Data
    -   0.76
    -   1.76
    -   1.67
    -   0.95
*   -   Model, Prescott's numbers
    -   0.76
    -   1.48
    -   0.77
    -   0.52
*   -   Model, our numbers
    -   0.76
    -   1.48
    -   0.85
    -   0.57
*   -   Model, random walk
    -   0.76
    -   1.19
    -   0.39
    -   0.33
*   -   Model, Frisch elasticity 0.75
    -   0.76
    -   1.21
    -   0.42
    -   0.35
*   -   Indivisible labor, {math}`\rho = 0.95`
    -   0.76
    -   1.85
    -   1.41
    -   0.76
:::

The rows for the data and for Prescott's numbers are from his text; all are quarterly deviations from the [Hodrick–Prescott trend](https://en.wikipedia.org/wiki/Hodrick%E2%80%93Prescott_filter). With a random walk, hours vary only a third as much as output, whatever the footnote says. A 1 percent rise in productivity expected to fade raises hours 0.89 percent; a permanent one raises them only 0.41, [because consumption then rises most of the way with the wage](#sec:RBC-WhyHoursFluctuate).

:::{margin}
(RBC-Prescott-FigureNotebook)=
**Computational versions.** The [notebook](RBC-Prescott.ipynb) provides computational versions of the model, under each process for productivity, simulates the table, and runs the figures' two experiments. Run it in your browser in [JupyterLite](https://intertemporal-choice.github.io/lite/notebooks/index.html?path=RBC-Prescott.ipynb), or open it in [Colab](https://colab.research.google.com/github/intertemporal-choice/intertemporal-choice.github.io/blob/main/content/dsge/RBC-Prescott/RBC-Prescott.ipynb) or [Binder](https://mybinder.org/v2/gh/intertemporal-choice/intertemporal-choice.github.io/main?labpath=content/dsge/RBC-Prescott/RBC-Prescott.ipynb).
:::

The shock's standard deviation is calibrated, so it isn't a test of the model. The standard deviation of output comes out of the model, and isn't too bad a fit. But the standard deviation of hours is a terrible fit: hours are much more variable over the business cycle than the model suggests. As Prescott points out, the relative volatilities of hours and output are "the most important deviation from theory".

(sec:RBC-WhyHoursFluctuate)=
## Hours Move When It Pays to Work Now

What's going on? To understand the answer, we need to understand why hours fluctuate at all. Cobb-Douglas utility [was chosen](#sec:RBC-Household) to prohibit any long-run response of hours to wages. Since workers choose their hours freely, something must make them willing to vary their hours over the business cycle.

Temporary productivity shocks provide an incentive to work harder at some times than others: after a temporary positive shock you will be willing to work longer hours than usual, while after a negative one everybody wants to take a vacation.

:::{margin}
Thus the 1930s in the U.S. could be characterized as 'The Great Vacation ...'
:::

Hours can respond only because capital lasts. In [the Brock-Mirman chapter](#sec:BrockMirman), where capital lasts one period, [consumption is a constant share of output](#eq:BM-kDyn). So is the wage bill {math}`\Wage_{t}\labor_{t}`, by {eq}`eq:RBC-factorPrices`, so with this chapter's choice of hours {eq}`eq:wlc` would hold at the same hours whatever the shock: hours would never move. Only when capital lasts can saving carry the proceeds of a good quarter into later ones, so consumption rises less than the wage and it pays to work more.

:::{figure} figures/RandomWalkShock.png
:name: fig:RBC-RandomWalkShock
:class: note-under

Dynamics of Output and Hours With a Random Walk Shock

Note: Percent deviations from the paths without the shock, by quarter, after a permanent fall of 1 percent in productivity at {math}`t`. Output keeps falling toward {math}`-1/\labShare` percent as capital falls to match productivity; hours fall, then return to normal. Brock-Mirman's {numref}`fig:zRandWalk` runs the same experiment. [[live version]](#RBC-Prescott-FigureNotebook)
:::

:::{figure} figures/WhiteNoiseShock.png
:name: fig:RBC-WhiteNoiseShock
:class: note-under

Dynamics of Output and Hours With a White Noise Shock

Note: Percent deviations from the paths without the shock, by quarter, after a fall of 1 percent in productivity at {math}`t` that lasts one quarter ({math}`\rho = 0`). Both drop at {math}`t`; from the next quarter both are close to normal, hours slightly above it. Brock-Mirman's {numref}`fig:zWhiteNoise` runs the same experiment. [[live version]](#RBC-Prescott-FigureNotebook)
:::

In {numref}`fig:RBC-RandomWalkShock` and {numref}`fig:RBC-WhiteNoiseShock`, hours fall nearly three times as much on impact when the fall in productivity lasts one quarter (1.14 percent against 0.41), because the low wage will not last and it pays to take the time off now; afterward they rise slightly above normal while capital is rebuilt. When the fall is permanent, the wage and consumption keep falling toward their new levels, and hours stay below normal only while capital is above its new steady state, which keeps the return on capital low.

Formally, combine the two first-order conditions. The intratemporal condition {eq}`eq:wlc` holds in every period, and because {eq}`eq:objlog` is separable in consumption and leisure, the intertemporal condition is the log-utility Euler equation,

```{math}
:label: eq:RBC-euler

\frac{1}{\cNrm_{t}} = \DiscFac \Ex_{t}\left[\frac{\Rfree_{t+1}}{\cNrm_{t+1}}\right]
```

with {math}`\Rfree_{t+1}` the gross return on capital of {eq}`eq:RBC-factorPrices`. Without uncertainty, {math}`\cNrm_{t+1} = \Rfree_{t+1}\DiscFac\cNrm_{t}`, and with {eq}`eq:wlc` in both periods this gives the growth of leisure:

:::{margin}
**Intertemporal substitution of leisure.** Consumption and Labor Supply's [log-utility Euler equation](#eq:CLS-logEuler) and [two-period result](#eq:LabSup), in growth rates by [LogEps](#fact:logeps).
:::

```{math}
:label: eq:RBC-leisureGrowth

\begin{gathered}\begin{aligned}
        \frac{\leisure_{t+1}}{\leisure_{t}} & =  \frac{\Rfree_{t+1}\DiscFac}{\Wage_{t+1}/\Wage_{t}}  \\
        \hat{\leisure}_{t+1} & \approx  -\hat{\Wage}_{t+1}+(\rfree_{t+1}-\discRte)
\end{aligned}\end{gathered}
```

where {math}`\rfree_{t+1} = \Rfree_{t+1}-1` is the interest rate and {math}`\discRte = 1/\DiscFac - 1` is the time preference rate.

So there are two ways to make {math}`\leisure_{t}`
(and therefore {math}`\labor_{t}`) fluctuate over the business cycle:

1.  Make temporary movements in real wages induce a strong labor supply response

    *   The model already assumes one, a Frisch elasticity of 2.3, and even so its hours vary only about half as much as the data's.

    *   Problem: Microeconomic studies such as {cite:t}`macurdyLelasticity`, surveyed by {cite:t}`blundmac99`, find the Frisch elasticity much too small to explain the fluctuations in hours over the business cycle, and [Consumption and Labor Supply](#sec:CLS-LifetimeHours) reached the same verdict from wages and hours over the life cycle. Indeed, there is even controversy
        about whether real wages rise or fall over the business cycle (Abraham and Haltiwanger 1995; Solon, Barsky and Parker 1994).

2.  Make movements in interest rates induce a strong labor
    supply response (you work hard when interest rates are high, to earn more to invest at the high rate: a high {math}`\Rfree_{t+1}` induces high leisure growth between {math}`t` and {math}`t+1` by lowering leisure in period {math}`t`)

    *   Problem: Consumption should then respond strongly as well, since {eq}`eq:wlc` holds in both periods:

        ```{math}
        \begin{gathered}\begin{aligned}
                        \frac{\Wage_{t}\leisure_{t}}{\cNrm_{t}} & =  \frac{\Wage_{t+1}\leisure_{t+1}}{\cNrm_{t+1}}  \\
                        \frac{\cNrm_{t+1}}{\cNrm_{t}} & =  \frac{\Wage_{t+1}\leisure_{t+1}}{\Wage_{t}\leisure_{t}}
                \end{aligned}\end{gathered}
        ```

        so if the labor supply response is not driven by wage differences, consumption should move one-for-one with leisure: recessions should be periods of high consumption and booms of low consumption!

The two problems are one. In logs, {eq}`eq:wlc` is

```{math}
:label: eq:RBC-leisureLog

\log \leisure_{t} = \log \left(\frac{\leiShare}{1-\leiShare}\right) + \log \cNrm_{t} - \log \Wage_{t}
```

in every period, whatever the interest rate and whatever is expected: leisure is high only when consumption is high relative to the wage. Since consumption falls in recessions, hours can fall only if the wage falls by more. In the data it does not: in Prescott's own table of U.S. cyclical behavior, hours vary 1.7 percent and consumption of nondurables and of services 1.2 and 0.6, all moving with output, while output per hour varies only 1.0 percent and its correlation with output is 0.34. Barro and King (1984), whom Summers cites, made the point: with preferences separable over time, consumption and hours can rise together only if the wage rises.

This is a quite general problem with any representative agent DSGE framework in which
fluctuations in employment over the business cycle are driven by
voluntary changes in hours worked, or with any model with perfect capital markets and no uncertainty.

(sec:RBC-IndivisibleLabor)=
## Indivisible Labor Buys the Fit by Assumption

Prescott himself answers the shortfall in hours with the indivisible labor of {cite:t}`hansenIndivisible`. Most of the variation in aggregate hours, he reports, is in the number of people employed, not in the hours of those who are. So suppose each person must work a fixed shift or not at all, and a lottery decides who works. The economy then behaves as if utility were linear in hours: its Frisch elasticity is infinite, whatever the individual's. With Hansen's persistence of 0.95, its hours vary 76 percent as much as its output ({numref}`tab:PrescottMoments`).

:::{margin}
**Linear in hours.** Each person put to work gives up the same leisure, a full shift, so expected utility falls in proportion to the number working.
:::

The fit is bought with the assumption at issue. Those not working have lost a lottery but are fully insured against it: they consume what the employed consume and have more leisure, so they are better off. Unemployment is still a vacation.

(sec:RBC-Critique)=
## Most of Summers's Objections Have Stood

{cite:t}`summers:skeptical` pressed four objections.

*Are the parameters right?* Summers held that the evidence Prescott claimed did not tie down his parameters: market work takes a sixth of households' time, not [a third](#sec:RBC-Household); the real interest rate had averaged 1 percent, not [the 4](#eq:RCK-modGoldenRule) that {math}`\DiscFac = 0.96` implies; and, above all, labor responds minimally to temporary changes in wages. Later calibrations moved toward him on hours, to a fifth of time, and away from him on the interest rate, to 6.5 percent {cite:p}`kpr:prodn`. On labor supply the evidence has gone his way: reviewing it, Chetty, Guren, Manoli and Weber (2011) recommend a Frisch elasticity of 0.75, movements into and out of work included, against the model's 2.3. With 0.75, the model's hours vary 35 percent as much as its output ({numref}`tab:PrescottMoments`).

*Where are the shocks?* Apart from the Solow residual itself, Summers found no evidence that technology moves as the model requires, least of all backward in recessions. He suspected that most of the residual's cyclical movement is labor hoarding: firms keep workers they do not need through a recession, so output per hour falls with no change in technology.

Solow was of the same mind. {cite:t}`solowTechChange` wrote that what belongs in a production function is "capital in use, not capital in place". His [Nobel lecture](https://www.nobelprize.org/prizes/economic-sciences/1987/solow/lecture/) takes up Prescott's paper: over a quarter or a year, he cannot imagine shocks to technology large enough to be responsible for the business cycle. Later measurement agrees: remove changes in how intensively capital and labor are used, and about half of the residual's variance is left (Burnside, Eichenbaum and Rebelo 1993; Basu, Fernald and Kimball 2006); in Basu, Fernald and Kimball's series a rise in technology at first lowers hours.

*What about prices?* Summers objected that Prescott judges the model on quantities alone, and that its implications for prices fail: for the real wage, as in {eq}`eq:RBC-leisureLog`, and for asset returns, [the equity premium puzzle](#sec:EquityPremiumPuzzle) of {cite:t}`mehraPrescottPuzzle`. Both failures stand. The failure on the real wage is now called the *labor wedge*: the gap between the two sides of {eq}`eq:wlc`, which is zero in the model and in the data widens in recessions, as if a tax on labor had risen (Shimer 2009).

*What about exchange failures?* In the Great Depression, Summers wrote, firms had output they wanted to sell and workers had labor they wanted to exchange for it, and the exchanges did not take place; he looked to breakdowns in credit markets for the cause. The financial crisis of 2008 was such a breakdown. A model with one representative agent has nobody who can fail to trade.

(sec:RBC-ToHANK)=
## The Method Outlived the Representative Agent

The literature following Prescott's representative agent DSGE framework kept his method and added what his model left out. Sticky prices and wages gave a role to monetary policy and other shocks to demand {cite:p}`woodfordInterestPrices`. The estimated models central banks took up added [habits](#sec:Habits), [costs of adjusting investment](#sec:qModel) and half a dozen more shocks ({cite:t}`cee:habits`; Smets and Wouters 2007), and the financial crisis added the [financial accelerator](#sec:DynanImperfCapMkts) of {cite:t}`bggAccelerator`. Throughout, the household remained a representative agent.

The move to heterogeneous agent modeling profoundly changes many of the model's implications. The assumption of optimizing consumers is not at issue. What has changed profoundly is the description of the circumstances the consumer faces, and the fact that different consumers face different circumstances. A representative agent bears no risk of its own and can borrow freely, so it spends only [about four cents of a windfall dollar](#eq:PFCRRA-cOfw) in the first year, and, by {eq}`eq:RBC-euler`, its spending answers to the interest rate. Precautionary saving and liquidity constraints change those implications, for observable behavior and for macroeconomic dynamics.

In [the tractable buffer stock model](#sec:TractableBufferStock), [prudence](#eq:UR-PrudenceKW) induces a [natural borrowing constraint](#eq:Aiyagari-NaturalLimit) that deters impatient consumers from borrowing, so they hold only a buffer stock of wealth; in [the life cycle version](#sec:BufferStockAgeProfiles) of {cite:t}`carrollBSLCPIH`, their consumption tracks their income for most of working life. Such models easily generate marginal propensities to consume (MPCs) of [40 percent or higher](#eq:TBS-MPCat0).

A large literature, going all the way back to {cite:t}`friedmanWindfalls`, finds annual MPCs of 30 to 70 percent, including recent evidence from the Norwegian national registry {cite:p}`fagereng-mpc-2021`. In heterogeneous-agent New Keynesian (HANK) models {cite:p}`kmvHANK`, a cut in the interest rate raises spending mainly through the labor income it creates, not through intertemporal substitution, and it matters who receives a transfer.

<!-- Switches the PDF to lettered appendix chapters. It has to be emitted from the end
of the last numbered chapter, because MyST only renders a page's heading as \chapter
when that heading is the first thing in the file. Ignored outside LaTeX exports. -->

```{raw:latex}
\appendix
```
