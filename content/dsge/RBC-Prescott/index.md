(sec:RBC-Prescott)=
# The Prescott Real Business Cycle Model

This chapter presents the elements of the original
Real Business Cycle model of aggregate fluctuations, as laid out
by {cite:t}`prescottTheoryAhead`, along with a few critiques articulated by {cite:t}`summers:skeptical` and others.

:::{margin}
The good news: you already know the hardest parts, the [consumption problem](#sec:PerfForesightCRRA) and the [choice of hours](#sec:ConsAndLaborSupply).
:::

Consider a representative household whose goal is to maximize

```{math}
\Ex_{t} \left[\sum_{n=0}^{\infty} \DiscFac^{n}\uFunc(\cNrm_{t+n},\leisure_{t+n})      \right]
```

where {math}`\leisure_{t}` is the fraction of time the representative agent spends at leisure (not working); the
alternative to leisure is the number of hours you work, which will be designated
{math}`\labor_{t}`, and the time endowment is normalized to 1, so that

```{math}
\begin{gathered}\begin{aligned}
        \labor_{t}+\leisure_{t} & =  1.
\end{aligned}\end{gathered}
```

Assume that the structure of the utility function is

```{math}
\begin{gathered}\begin{aligned}
        \uFunc(\cNrm,\leisure) & =  \frac{(\cNrm^{1-\leiShare}\leisure^{\leiShare})^{1-\CRRA}}{1-\CRRA} .
\end{aligned}\end{gathered}
```

Over the past century in the U.S., wages have risen very substantially, but hours
worked have not declined much if at all {cite:p}`rameyFrancisLeisure`. What kind of utility
function implies that the budget share of a good
(leisure) remains constant even as the price of the good changes
sharply? A Cobb-Douglas utility function. Hence the assumption that
utility is obtained from a Cobb-Douglas aggregate of consumption and
leisure is consistent with the lack of a strong trend in hours worked per
worker.

Within each period the household 'buys' leisure, at price {math}`\Wage_{t}`, and consumption, at price 1, so the ratio of the marginal utilities of leisure and consumption equals the wage. With this utility function, that condition says that spending on leisure is a fixed multiple of consumption:

:::{margin}
**The intratemporal condition.** Derived in [Consumption and Labor Supply](#eq:CLS-focwucul), with [Cobb-Douglas utility](#eq:CLS-CobbDouglasFOC): trading one unit of leisure for {math}`\Wage_{t}` of consumption leaves utility unchanged.
:::

```{math}
:label: eq:wlc

\begin{gathered}\begin{aligned}
        \Wage_{t}\leisure_{t}/\cNrm_{t} & =  \left(\frac{\leiShare}{1-\leiShare}\right)      .
\end{aligned}\end{gathered}
```

Since we know that {math}`\leisure` has been roughly constant over long periods
of time, this implies that as wages rise, consumption rises by roughly
the same amount.

One of the original promises of the DSGE literature was to calibrate
its business-cycle models based on either long-run facts (like the lack
of a trend in {math}`\leisure`) or on micro data (like intertemporal elasticities
estimated using household data). So how is {math}`\leiShare` calibrated?

:::{margin}
**Leisure equals its share,** as in [Consumption and Labor Supply's](#eq:CLS-leisureShare) one-period model.
:::

If consumption roughly equals labor income, {math}`\cNrm = (1-\leisure)\Wage`, {eq}`eq:wlc` gives {math}`\leisure = \leiShare`, so {math}`\leiShare` should be calibrated to the proportion of their available (i.e. non-sleep) time people spend not working. A 40-hour
work week (along with 8 hours of sleep a day) leaves 72 of 112 waking hours for leisure, so {math}`\leiShare = 72/112 \approx 0.64`; Prescott uses {math}`\leiShare = 2/3`, from the finding of {cite:t}`ghezBeckerAllocation` that households give a third of their productive time to the market. Among other taste parameters, Prescott chooses log utility
({math}`\lim_{\CRRA \rightarrow 1}\uFunc(\cNrm)`) and {math}`\DiscFac = 0.96` per year (0.99 per quarter, the model's period).

:::{margin}
**Log utility.** The limit of CRRA utility as {math}`\CRRA \rightarrow 1`: [CRRALim](#fact:crralim).
:::

The aggregate production function is assumed to be Cobb-Douglas,

```{math}
\begin{gathered}\begin{aligned}
        \kLvl_{t+1} & =  \overbrace{\daleth}^{1-\deprRte} \kLvl_{t}+\yLvl_{t}-\cLvl_{t}  \\
        \yLvl_{t} & =  \PtyAgg_{t}\kLvl_{t}^{1-\labShare}\lLvl_{t}^{\labShare}
\end{aligned}\end{gathered}
```

where {math}`\labor_{t} = 1-\leisure_{t}` is labor supply per member of the working
population and {math}`\lLvl_{t} = \labor_{t}\NLvl_{t}` is aggregate labor input, and where
{math}`\NLvl_{t}` is the working population; since each member's time endowment is 1, {math}`\NLvl_{t}` is also the aggregate amount of
hours available to members of the working population. Per member of the working population, capital and consumption are the plain letters {math}`\kNrm = \kLvl/\NLvl` and {math}`\cNrm = \cLvl/\NLvl`.

With perfect competition each factor is paid its marginal product, so labor's share of output is the exponent {math}`\labShare`, constant whatever happens to capital and productivity.

:::{margin}
**Factor shares are exponents.** Competitive factors earn their marginal products, which exhaust output by [Euler's theorem](#fact:eulerstheorem).
:::

Prescott sets
labor's share to a constant 64 percent, and chooses a depreciation
rate of {math}`\deprRte = 0.10` per year (0.025 per quarter). With {math}`\leiShare = 72/112` and these quarterly values, the model's steady state has hours of about a third of the time endowment (0.32), capital of about two and a half years' output, and consumption about three-quarters of output.

The crucial assumption, however, is about the productivity process,
since 'technology shocks' are assumed to drive business cycles.

Prescott defines the 'hat' operator {math}`\hat{}` as:

```{math}
\begin{gathered}\begin{aligned}
        \hat{X}_{t} & =  \left(\frac{X_{t}-X_{t-1}}{X_{t-1}}\right)
\end{aligned}\end{gathered}
```

which implies from the production function that

:::{margin}
**Growth rates of a product add.** By [TaylorOne](#fact:taylorone) and [MultPlus](#fact:multplus).
:::

```{math}
\begin{gathered}\begin{aligned}
        \hat{\PtyAgg}_{t} & \approx  \hat{\yLvl}_{t}-\labShare \hat{\lLvl}_{t} - (1-\labShare)\hat{\kLvl}_{t}.
\end{aligned}\end{gathered}
```

(this is just the Solow residual).

Prescott 'estimates' a productivity process that takes the form

```{math}
\begin{gathered}\begin{aligned}
        \hat{\PtyAgg}_{t} & =  \ptyGroRte + \epsilon_{t}
\end{aligned}\end{gathered}
```

with a standard deviation of {math}`\sigma_{\epsilon} = 0.76` per quarter. That describes the data. The model he simulates, like that of {cite:t}`hansenIndivisible`, instead makes productivity stationary and highly persistent, {math}`\log \PtyAgg_{t+1} = \rho \log \PtyAgg_{t} + \epsilon_{t+1}` with {math}`\rho` near one, and keeps {math}`\sigma_{\epsilon} = 0.76`.

Prescott makes sufficient assumptions (perfect competition, etc.) so
that the social planner's problem is the same as the decentralized
solution. With log utility, the social planner's problem is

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
        \kNrm_{t+1} & =  \daleth \kNrm_{t}+\PtyAgg_{t}\kNrm_{t}^{1-\labShare}\labor_{t}^{\labShare} - \cNrm_{t}  \\
        \log \PtyAgg_{t+1} & =  \rho \log \PtyAgg_{t} + \epsilon_{t+1}.
\end{aligned}\end{gathered}
```

Prescott argues that the way to judge the model is by whether it
produces plausible statistics for standard deviations of the
key variables. The statistics he reports, gathered in the table, argue that it does:

:::{list-table} Standard deviations of key variables, data versus model
:header-rows: 1
:widths: 32 17 17 17 17
:name: tab:PrescottMoments

*   -
    -   {math}`\sigma_{\epsilon}`
    -   {math}`\sigma_{y}`
    -   {math}`\sigma_{\labor}`
    -   {math}`\sigma_{\labor}/\sigma_{y}`
*   -   US Data
    -   0.76
    -   1.76
    -   1.67
    -   0.95
*   -   Model (Prescott)
    -   0.76
    -   1.48
    -   0.77
    -   0.52
*   -   Model, {math}`\rho = 0.95`
    -   0.76
    -   1.40
    -   0.69
    -   0.50
*   -   Model, {math}`\rho = 0.999`
    -   0.76
    -   1.19
    -   0.38
    -   0.32
*   -   Model, random walk
    -   0.76
    -   1.18
    -   0.37
    -   0.31
:::

Prescott gives these numbers in his text: the model's output varies 1.48 percent and the data's 1.76; the model's hours vary 52 percent as much as its output, the data's 95 percent. All are quarterly deviations from the Hodrick–Prescott trend. The last three rows are this chapter's calibration, measured the same way. With {math}`\rho = 0.95` the model comes close to Prescott's statistics. With a random walk, hours vary less than a third as much as output: a permanent rise in productivity mostly moves the trend, which the filter removes, and it gives little reason to work more now rather than later. With {math}`\rho = 0.999` the statistics are almost the random walk's: a rise that lasts almost for good works almost like one that lasts for good.

:::{margin}
(RBC-Prescott-FigureNotebook)=
**Computational versions.** The chapter's [notebook](RBC-Prescott.ipynb) provides computational versions of the model, under each process for productivity, simulates the table, and runs the figures' two experiments. Run it in your browser in [JupyterLite](https://intertemporal-choice.github.io/lite/notebooks/index.html?path=RBC-Prescott.ipynb), or open it in [Colab](https://colab.research.google.com/github/intertemporal-choice/intertemporal-choice.github.io/blob/main/content/dsge/RBC-Prescott/RBC-Prescott.ipynb) or [Binder](https://mybinder.org/v2/gh/intertemporal-choice/intertemporal-choice.github.io/main?labpath=content/dsge/RBC-Prescott/RBC-Prescott.ipynb).
:::

Since the shock's standard deviation is calibrated, it isn't a test of the model. Output's standard deviation comes out of the model, and isn't too bad a fit. However, the standard deviation of hours is a terrible fit. What it says is that
labor input is much more variable over the course of the business
cycle than this model would suggest.

What's going on? To understand the answer, we need to understand why
hours fluctuate in this model at all. Recall that we deliberately constructed the
model (by choosing a utility function that was Cobb-Douglas in consumption and
leisure) in a way designed to  prohibit any  long-run response of hours
worked to wages. Since hours worked are being chosen freely on a
day-by-day basis by workers in this model, there must be some
incentive that causes them to be willing to put up with  short-term
variation in hours (over the business cycle).

The answer is that transitory productivity shocks provide an incentive
to work harder some times than others. In particular, if there is a
temporary positive productivity shock you will be willing to work longer hours
than usual, while if there is a negative productivity shock everybody
wants to take a vacation.

:::{margin}
Thus the 1930s in the US could be characterized as 'The Great Vacation ...'
:::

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

{numref}`fig:RBC-RandomWalkShock` and {numref}`fig:RBC-WhiteNoiseShock` run the two experiments of [the Brock-Mirman chapter](#sec:BrockMirman), following hours as well as output. Hours fall nearly three times as much on impact when the fall in productivity lasts one quarter (1.08 percent against 0.39), because the low wage will not last and it pays to take the time off now; afterward they rise slightly above normal while the capital run down in the bad quarter is rebuilt. When the fall is permanent, the wage and consumption keep falling toward their new, lower levels, and hours stay below normal only while capital is above its new steady state, which keeps the return on capital low.

To see this formally, combine the two first-order conditions. The intratemporal condition {eq}`eq:wlc` holds in every period, and because {eq}`eq:objlog` is separable in consumption and leisure, the intertemporal condition is the log-utility Euler equation, {math}`\cNrm_{t+1} = \Rfree_{t+1}\DiscFac\cNrm_{t}`. Together they give the growth of leisure:

:::{margin}
**Intertemporal substitution of leisure.** Consumption and Labor Supply's [log-utility Euler equation](#eq:CLS-logEuler) and [two-period result](#eq:LabSup), {math}`\leisure_{t+1}/\leisure_{t} = \Rfree_{t+1}\DiscFac/(\Wage_{t+1}/\Wage_{t})`, in growth rates by [LogEps](#fact:logeps).
:::

```{math}
:label: eq:RBC-leisureGrowth

\hat{\leisure}_{t+1} \approx -\hat{\Wage}_{t+1}+(\rfree_{t+1}-\discRte)
```

What this equation tells us is that there are two ways to make {math}`\leisure_{t}`
(and therefore {math}`\labor_{t}`) fluctuate over the business cycle:

1.  Make transitory movements in real wages induce a strong labor supply response

    *   Problem: A large number of microeconomic studies have estimated
        the elasticity of labor supply with respect to wages to be much too small to explain
        the observed fluctuations in hours over the business cycle. Indeed, there is even controversy
        about whether real wages rise or fall over the business cycle. But even if we accept that
        wages fall during recessions, the evidence at the micro level does not seem to suggest that people are willing
        to dramatically change their work hours in response to transitory fluctuations in wages

2.  Make movements in interest rates induce a strong labor
    supply response (the idea is that you will work hard during the
    period of high interest rates in order to earn more cash
    which can be invested to take advantage of the high interest rate; in thinking about this,
    consider that a high value of {math}`\Rfree_{t+1}` will induce high leisure
    growth between {math}`t` and {math}`t+1` by resulting in low leisure in period
    {math}`t`)

    *   Problem: If this is the mechanism, there should at the same time be a strong consumption
        response:

        ```{math}
        \begin{gathered}\begin{aligned}
                        \Wage_{t}\leisure_{t}/\cNrm_{t} & =  \Wage_{t+1}\leisure_{t+1}/\cNrm_{t+1}  \\
                        \cNrm_{t+1}/\cNrm_{t} & =  \Wage_{t+1}\leisure_{t+1}/\Wage_{t}\leisure_{t}
                \end{aligned}\end{gathered}
        ```

        so if the labor supply response is not being driven by wage differences,
        there should be a one-for-one comovement of consumption with leisure; that is, recessions should be periods of high consumption and booms should be periods
        of low consumption!

This latter is a quite general problem with the DSGE framework in which
fluctuations in employment over the business cycle are driven by
voluntary changes in hours worked.

<!-- Switches the PDF to lettered appendix chapters. It has to be emitted from the end
of the last numbered chapter, because MyST only renders a page's heading as \chapter
when that heading is the first thing in the file. Ignored outside LaTeX exports. -->

```{raw:latex}
\appendix
```
