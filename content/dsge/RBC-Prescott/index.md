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
        \uFunc(\cNrm,\leisure) & =  \frac{(\cNrm^{1-\leiShare}\leisure^{\leiShare})^{1-\CRRA}-1}{1-\CRRA} .
\end{aligned}\end{gathered}
```

Over the past century in the U.S., wages have risen very substantially, but hours
worked per person have not declined much if at all {cite:p}`rameyFrancisLeisure`. What kind of utility
function implies that the budget share of a good
(leisure) remains constant even as the price of the good changes
sharply? A Cobb-Douglas utility function. Hence the assumption that
utility is obtained from a Cobb-Douglas aggregate of consumption and
leisure is consistent with the lack of a strong trend in hours worked per
person.

:::{margin}
**Per person.** {cite:t}`rameyFrancisLeisure` find hours of work for people of prime age essentially unchanged over the century, the rise in women's hours making up for the fall in men's. Prescott's own words are that leisure per capita "has shown virtually no secular trend".
:::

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
of time, this implies that as wages rise, consumption rises in roughly
the same proportion.

One of the original promises of the DSGE literature was to calibrate
its business-cycle models based on either long-run facts (like the lack
of a trend in {math}`\leisure`) or on micro data (like intertemporal elasticities
estimated using household data). So how is {math}`\leiShare` calibrated?

:::{margin}
**Leisure equals its share,** as in [Consumption and Labor Supply's](#eq:CLS-leisureShare) one-period model.
:::

If consumption roughly equals labor income, {math}`\cNrm = (1-\leisure)\Wage`, {eq}`eq:wlc` gives {math}`\leisure = \leiShare`, so {math}`\leiShare` should be calibrated to the proportion of their available (i.e. non-sleep) time people spend not working. A 40-hour
work week (along with 8 hours of sleep a day) leaves 72 of 112 waking hours for leisure, {math}`72/112 \approx 0.64`. Prescott uses {math}`\leiShare = 2/3`, from the finding of {cite:t}`ghezBeckerAllocation` that households give a third of their productive time to the market, and this chapter follows him. Among other taste parameters, Prescott chooses log utility
({math}`\lim_{\CRRA \rightarrow 1}\uFunc(\cNrm,\leisure)`) and {math}`\DiscFac = 0.96` per year (0.99 per quarter, the model's period).

:::{margin}
**Log utility.** The limit of CRRA utility as {math}`\CRRA \rightarrow 1`: [CRRALim](#fact:crralim). Relative risk aversion {math}`\CRRA` now leaves the chapter. The {math}`\rho` that appears below is a different letter, the persistence of productivity.
:::

The aggregate production function is assumed to be Cobb-Douglas,

```{math}
\begin{gathered}\begin{aligned}
        \kLvl_{t+1} & =  \overbrace{\daleth}^{1-\deprRte} \kLvl_{t}+\yLvl_{t}-\cLvl_{t}  \\
        \yLvl_{t} & =  \PtyAgg_{t}\kLvl_{t}^{1-\labShare}\lLvl_{t}^{\labShare}
\end{aligned}\end{gathered}
```

where {math}`\labor_{t} = 1-\leisure_{t}` is labor supply per member of the working
population and {math}`\lLvl_{t} = \labor_{t}\NLvl` is aggregate labor input, and where
{math}`\NLvl` is the working population, taken to be constant; since each member's time endowment is 1, {math}`\NLvl` is also the aggregate amount of
hours available to members of the working population. Per member of the working population, capital, output and consumption are the plain letters {math}`\kNrm = \kLvl/\NLvl`, {math}`\yNrm = \yLvl/\NLvl` and {math}`\cNrm = \cLvl/\NLvl`.

With perfect competition each factor is paid its marginal product, so labor's share of output is the exponent {math}`\labShare`, constant whatever happens to capital and productivity. The wage and the gross return on capital are

:::{margin}
**Factor shares are exponents.** Competitive factors earn their marginal products, which exhaust output by [Euler's theorem](#fact:eulerstheorem).
:::

```{math}
:label: eq:RBC-factorPrices

\begin{gathered}\begin{aligned}
        \Wage_{t} & =  \labShare \yNrm_{t}/\labor_{t}  \\
        \Rfree_{t} & =  \daleth + (1-\labShare) \yNrm_{t}/\kNrm_{t}.
\end{aligned}\end{gathered}
```

Prescott sets
labor's share to a constant 64 percent, and chooses a depreciation
rate of {math}`\deprRte = 0.10` per year (0.025 per quarter). With these quarterly values, the model's steady state has hours of 0.30 of the time endowment, capital of about two and a half years' output, and consumption about three-quarters of output. Leisure, 0.70, is a little above its share {math}`\leiShare = 2/3`, because consumption exceeds labor income, which is 64 percent of output.

The crucial assumption, however, is about the productivity process,
since 'technology shocks' are assumed to drive business cycles.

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

(this is just the Solow residual).

Prescott 'estimates' a productivity process that takes the form

```{math}
\begin{gathered}\begin{aligned}
        \hat{\PtyAgg}_{t} & =  \ptyGroRte + \epsilon_{t}
\end{aligned}\end{gathered}
```

with a standard deviation of {math}`\sigma_{\epsilon} = 0.76` percent per quarter. The quotation marks are earned: the measured residual's growth rate has a standard deviation of 1.2 percent, and 0.76 is what is left after Prescott assigns part of that to errors in measuring hours. That describes the data. The model he simulates, like that of {cite:t}`hansenIndivisible`, sets growth to zero (he cites a finding that growing economies fluctuate in essentially the same way) and makes productivity stationary and highly persistent, {math}`\log \PtyAgg_{t+1} = \rho \log \PtyAgg_{t} + \epsilon_{t+1}`, with {math}`\rho = 0.9` (Hansen uses 0.95) and the same {math}`\sigma_{\epsilon}`. A footnote says that this process and the random walk "result in essentially the same fluctuations". The table below shows that for hours they do not.

Prescott makes sufficient assumptions (perfect competition, etc.) so
that the social planner's solution is the same as the competitive
equilibrium. With log utility, the social planner's problem is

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
key variables. The table gathers the statistics he reports, with this chapter's computations of the same model beside them:

:::{list-table} Standard deviations of key variables, in percent, data versus model
:header-rows: 1
:widths: 32 17 17 17 17
:name: tab:PrescottMoments

*   -
    -   {math}`\sigma_{\epsilon}`
    -   {math}`\sigma_{\yNrm}`
    -   {math}`\sigma_{\labor}`
    -   {math}`\sigma_{\labor}/\sigma_{\yNrm}`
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
*   -   Model, {math}`\rho = 0.9`
    -   0.76
    -   1.48
    -   0.85
    -   0.57
*   -   Model, random walk
    -   0.76
    -   1.19
    -   0.39
    -   0.33
*   -   Indivisible labor, {math}`\rho = 0.95`
    -   0.76
    -   1.85
    -   1.41
    -   0.76
:::

Prescott gives the first two rows in his text: the model's output varies 1.48 percent and the data's 1.76; the model's hours vary 52 percent as much as its output, the data's 95 percent. All are quarterly deviations from the Hodrick–Prescott trend. The last three rows are this chapter's computations, measured the same way. With Prescott's parameters the model gives his 1.48 for output, and hours that vary 57 percent as much, a little more than his 52. With a random walk, hours vary only a third as much as output, whatever the footnote says. The filter is not the reason: it leaves almost the same variation in productivity under either process (0.94 and 0.95 percent). The reason is the response. A 1 percent rise in productivity that is expected to fade raises hours 0.89 percent; one that lasts for good raises them 0.41, because consumption then rises most of the way with the wage. A rise that lasts almost for good works almost like one that lasts for good: with {math}`\rho = 0.999` the statistics are almost the random walk's. The last row is taken up below.

:::{margin}
(RBC-Prescott-FigureNotebook)=
**Computational versions.** The chapter's [notebook](RBC-Prescott.ipynb) provides computational versions of the model, under each process for productivity, simulates the table, and runs the figures' two experiments. Run it in your browser in [JupyterLite](https://intertemporal-choice.github.io/lite/notebooks/index.html?path=RBC-Prescott.ipynb), or open it in [Colab](https://colab.research.google.com/github/intertemporal-choice/intertemporal-choice.github.io/blob/main/content/dsge/RBC-Prescott/RBC-Prescott.ipynb) or [Binder](https://mybinder.org/v2/gh/intertemporal-choice/intertemporal-choice.github.io/main?labpath=content/dsge/RBC-Prescott/RBC-Prescott.ipynb).
:::

Since the shock's standard deviation is calibrated, it isn't a test of the model. Output's standard deviation comes out of the model, and isn't too bad a fit. However, the standard deviation of hours is a terrible fit. What it says is that
labor input is much more variable over the course of the business
cycle than this model would suggest. Prescott says so himself: he calls the relative volatility of hours and output "the most important deviation from theory", and the two economies his paper turns to next, Kydland and Prescott's and Hansen's, are attempts to repair it.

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

Capital that lasts is what makes this possible. In [the Brock-Mirman chapter](#sec:BrockMirman), where capital lasts one period, consumption is a constant share of output. Give that model this chapter's choice of hours, and the wage bill {math}`\Wage_{t}\labor_{t}` and consumption are both constant shares of output, so that {eq}`eq:wlc` holds at the same hours whatever the shock: hours never move. Only when capital lasts can saving carry the proceeds of a good quarter into later ones, so that consumption rises by less than the wage and it pays to work more.

:::{margin}
**Hours with full depreciation.** The notebook solves this chapter's model with {math}`\deprRte = 1`: the rule for hours is zero for every shock.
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

{numref}`fig:RBC-RandomWalkShock` and {numref}`fig:RBC-WhiteNoiseShock` run the two experiments of [the Brock-Mirman chapter](#sec:BrockMirman), following hours as well as output. Hours fall nearly three times as much on impact when the fall in productivity lasts one quarter (1.14 percent against 0.41), because the low wage will not last and it pays to take the time off now; afterward they rise slightly above normal while the capital run down in the bad quarter is rebuilt. When the fall is permanent, the wage and consumption keep falling toward their new, lower levels, and hours stay below normal only while capital is above its new steady state, which keeps the return on capital low.

To see this formally, combine the two first-order conditions. The intratemporal condition {eq}`eq:wlc` holds in every period, and because {eq}`eq:objlog` is separable in consumption and leisure, the intertemporal condition is the log-utility Euler equation,

```{math}
:label: eq:RBC-euler

\frac{1}{\cNrm_{t}} = \DiscFac \Ex_{t}\left[\frac{\Rfree_{t+1}}{\cNrm_{t+1}}\right]
```

with {math}`\Rfree_{t+1}` the gross return on capital of {eq}`eq:RBC-factorPrices`. Leave uncertainty aside, as the figures' experiments do once the shock has arrived. Then {math}`\cNrm_{t+1} = \Rfree_{t+1}\DiscFac\cNrm_{t}`, and with {eq}`eq:wlc` in both periods this gives the growth of leisure:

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

What this equation tells us is that there are two ways to make {math}`\leisure_{t}`
(and therefore {math}`\labor_{t}`) fluctuate over the business cycle:

1.  Make transitory movements in real wages induce a strong labor supply response

    *   The model already assumes one. Leisure moves one for one with a temporary change in the wage, and since leisure is about twice hours, hours move about twice as much: Prescott gives the model's "elasticity of labor supply with respect to a temporary change in the real wage" as 2 (it is 2.3 at this chapter's steady state). Even so, the model's hours vary only about half as much as the data's.

    *   Problem: A large number of microeconomic studies have estimated
        the elasticity of labor supply with respect to wages to be much too small to explain
        the observed fluctuations in hours over the business cycle, and [Consumption and Labor Supply](#sec:ConsAndLaborSupply) reached the same verdict from wages and hours over the life cycle. Indeed, there is even controversy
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
                        \frac{\Wage_{t}\leisure_{t}}{\cNrm_{t}} & =  \frac{\Wage_{t+1}\leisure_{t+1}}{\cNrm_{t+1}}  \\
                        \frac{\cNrm_{t+1}}{\cNrm_{t}} & =  \frac{\Wage_{t+1}\leisure_{t+1}}{\Wage_{t}\leisure_{t}}
                \end{aligned}\end{gathered}
        ```

        so if the labor supply response is not being driven by wage differences,
        there should be a one-for-one comovement of consumption with leisure; that is, recessions should be periods of high consumption and booms should be periods
        of low consumption!

The two problems are one. In logs, the intratemporal condition {eq}`eq:wlc` is

```{math}
:label: eq:RBC-leisureLog

\log \leisure_{t} = \log \left(\frac{\leiShare}{1-\leiShare}\right) + \log \cNrm_{t} - \log \Wage_{t}
```

in every period, whatever the interest rate and whatever is expected: leisure is high only when consumption is high relative to the wage. Since consumption falls in recessions, hours can fall in recessions only if the wage falls by more than consumption does. In the model it does, and the wage and hours move together, with a correlation of 0.92. The data are another matter. In Prescott's own table of the U.S. economy's cyclical behavior, hours vary 1.7 percent, and consumption of nondurables and of services 1.2 and 0.6, all moving with output. That would take a wage that varies between 1 and 2 percent and moves closely with hours; but output per hour varies 1.0 percent, and its correlation with output is 0.34. This is the point of Barro and King (1984), which Summers cites: with preferences that are separable over time, consumption and hours can rise together only if the wage rises.

:::{margin}
**How much the wage must move.** Leisure is about twice hours, so the 1.7 percent in hours is about 0.85 percent in leisure. By {eq}`eq:RBC-leisureLog` the wage must move by that plus consumption's 0.6 to 1.2, or somewhat less if the two do not move exactly together.
:::

This is a quite general problem with any DSGE framework in which
fluctuations in employment over the business cycle are driven by
voluntary changes in hours worked.

Prescott's own answer to the shortfall in hours is the indivisible labor of {cite:t}`hansenIndivisible`. He reports a finding that most of the variation in aggregate hours is in the number of people employed, not in the hours of those who are. So suppose that each person must work a fixed shift or not at all, and that a lottery decides who works. The economy as a whole then behaves as if utility were linear in hours: in Prescott's words, the aggregate elasticity of substitution between leisure at different dates "is infinity independent of the value of the elasticity for the individual". The table's last row is that economy, with Hansen's persistence. Its hours vary 76 percent as much as its output (Prescott reports 77 for Hansen's own computation), against 51 percent with divisible labor and the same persistence. The fit is bought with the assumption at issue. Those who are not working have lost a lottery and are fully insured against it: they consume what the employed consume and have more leisure, so they are the better off. Unemployment in this model is still a vacation.

These problems are part of a wider critique. {cite:t}`summers:skeptical` presses four objections:

*   *Are the parameters right?* Market work takes a sixth of households' time, not a third: a little more than half of adults work, and those who work do so about a quarter of the time. The real interest rate averaged about 1 percent over Prescott's sample, not 4. And the evidence is that labor responds only minimally to transitory changes in wages. The first correction does not rescue the model. With hours a sixth of time, the model's elasticity of labor supply is 5, not 2, and its hours vary 69 percent as much as its output: the fit improves because labor supply has become still less plausible.
*   *Where are the shocks?* Nothing independent of the Solow residual shows that technology moves in this way, and recessions would require that it regress. Much of the residual's movement is likely labor hoarding: firms keep workers they do not need through a downturn, so output per hour falls with no change in technology.
*   *What about prices?* The model is judged on quantities alone. Its predictions for prices fail: for the real wage, as above, and for asset returns, the equity premium puzzle of {cite:t}`mehraPrescottPuzzle`.
*   *And exchange failures?* In the Great Depression firms had output they wanted to sell and workers had labor they wanted to exchange for it, and the exchanges did not take place. A model with one representative agent has nobody who can fail to trade.

<!-- Switches the PDF to lettered appendix chapters. It has to be emitted from the end
of the last numbered chapter, because MyST only renders a page's heading as \chapter
when that heading is the first thing in the file. Ignored outside LaTeX exports. -->

```{raw:latex}
\appendix
```
