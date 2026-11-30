(sec:Romer86)=
# The Romer (1986) Model

{cite:t}`romer:growth` relaunched the growth literature with a paper that
presented a model of increasing returns in which the endogenous accumulation
of knowledge lets per capita output grow without bound, at a rate
that can rise over time. This was an important break with the existing literature,
in which technological progress had largely been treated as completely
exogenous. The special case studied here, in which the exponents on capital and on
knowledge, {math}`\kapShare` and {math}`\extElas` below, sum to one, gives a
constant growth rate.

:::{margin}
See also the prescient paper by {cite:t}`arrowGrowth`; Alfred Marshall articulated similar ideas in the late 19th century.
:::

In Romer's model, firm {math}`j`'s production function is of the form

:::{margin}
Every quantity is a function of time; we drop the subscript {math}`t`, except in the two sums of past investment below, which run up to date {math}`t`.
:::

```{math}
\begin{gathered}\begin{aligned}
  \yNrm_{j} & =  \PtyAgg \FFunc(\kNrm_{j},\labor_{j}) ,
\end{aligned}\end{gathered}
```

where aggregate output-augmenting technological progress is captured by
{math}`\PtyAgg`. Its capital accumulates without depreciation,

```{math}
:label: eq:Romer-kdot

\begin{gathered}\begin{aligned}
  \dot{\kNrm}_{j} & =  \iNrm_{j}.
\end{aligned}\end{gathered}
```

:::{margin}
Progress here is Hicks-neutral: {math}`\PtyAgg` multiplies output, {math}`\PtyAgg\FFunc(\kNrm_{j},\labor_{j})`, raising the marginal products of capital and labor in the same proportion. The [RCK model](#sec:RamseyCassKoopmans) assumes instead labor-augmenting, Harrod-neutral progress, {math}`\FFunc(\kLvl,\PtyLab\NLvl)`, which a steady state with constant growth requires unless production is Cobb-Douglas. With the Cobb-Douglas form used below the two coincide: {math}`\PtyAgg\kNrm_{j}^{\kapShare}\labor_{j}^{1-\kapShare} = \kNrm_{j}^{\kapShare}(\PtyAgg^{1/(1-\kapShare)}\labor_{j})^{1-\kapShare}`.
:::

Firms and individuals are distributed along the unit interval with a total mass of 1,
as in the [Aggregation](#sec:Aggregation) appendix (and,
importantly, there is no population growth). Thus, aggregate investment is, e.g.,

```{math}
:label: eq:Romer-aggInv

\begin{gathered}\begin{aligned}
  \ILvl & =  \int_{0}^{1} \iNrm_{j} dj
.
\end{aligned}\end{gathered}
```

A capital marks an aggregate, to tell it from firm {math}`j`'s own value in lower case.
Romer assumes that the aggregate stock of knowledge in the economy is
proportional to the cumulative sum of past aggregate investment. Measured in units that make the factor of proportionality one,

```{math}
\begin{gathered}\begin{aligned}
  \Knwl_{t} & =   \int_{-\infty}^{t} \ILvl_{\tau} d\tau ,
\end{aligned}\end{gathered}
```

which, not coincidentally, is identical to the size of the aggregate capital stock,

```{math}
\begin{gathered}\begin{aligned}
  \KLvl_{t} & =   \int_{-\infty}^{t} \ILvl_{\tau} d\tau .
\end{aligned}\end{gathered}
```

Romer makes the crucial assumption that the effect of the stock of knowledge determines
productivity via

```{math}
\begin{gathered}\begin{aligned}
  \PtyAgg & =  \Knwl^{\extElas} ,
\end{aligned}\end{gathered}
```

where {math}`\extElas < 1`. Thus, suppressing the {math}`t` subscript, the firm-level
Cobb-Douglas production function can be written

```{math}
\begin{gathered}\begin{aligned}
  \yNrm_{j} & =  \kNrm_{j}^{\kapShare}\labor_{j}^{1-\kapShare}\Knwl^{\extElas} ,
\end{aligned}\end{gathered}
```

which is CRS at the firm level in {math}`(\kNrm,\labor)` holding aggregate knowledge {math}`\Knwl` fixed.

Aggregate output is

```{math}
\begin{gathered}\begin{aligned}
  \YLvl & =  {\KLvl}^\kapShare \NLvl^{1-\kapShare} \Knwl^{\extElas} = \KLvl^{\kapShare+\extElas} \NLvl^{1-\kapShare} .
\end{aligned}\end{gathered}
```

With {math}`\Knwl = \KLvl`, its exponents sum to {math}`1+\extElas`, so the economy has increasing returns to scale, and its population is constant: with {math}`\kapShare+\extElas` as its exponent on capital, it is the case of increasing returns with a constant population in the [generic analysis of endogenous growth](#sec:Endogenous), where steady-state growth requires the exponent on capital to be one.

Labor supply is inelastic, so the labor force is the population, {math}`\NLvl`. Dividing by it (or, equivalently, normalizing to {math}`\NLvl=1`), we have output and capital per person, plain capitals for the bold aggregates divided by {math}`\NLvl`:

```{math}
\begin{gathered}\begin{aligned}
  \YNrm & =  \KNrm^{\kapShare}\Knwl^{\extElas}.
\end{aligned}\end{gathered}
```

Now assume that households maximize a typical CRRA utility function,
but each household ignores the trivial effect its own investment
decision has on aggregate knowledge. Thus from the individual
firm/consumer's perspective, the marginal product of capital is
{math}`\kapShare \kNrm_{j}^{\kapShare-1}
 \labor_{j}^{1-\kapShare}\Knwl^{\extElas}`. If we normalize the model by
assuming that the aggregate quantity of labor adds up to {math}`\NLvl=1`,
we can set up and solve the Hamiltonian to obtain

```{math}
\begin{gathered}\begin{aligned}
  \dot{\cNrm}_{j}/\cNrm_{j} & =  \CRRA^{-1}(\kapShare \kNrm_{j}^{\kapShare-1} \Knwl^{\extElas} - \discRte).
\end{aligned}\end{gathered}
```

But if all households are identical and {math}`\Knwl=\KLvl`, this means that aggregate consumption
per capita, {math}`\CNrm`, evolves according to

```{math}
\begin{gathered}\begin{aligned}
  \dot{\CNrm}/\CNrm & =  \CRRA^{-1}(\kapShare \KNrm^{\kapShare-1}\Knwl^{\extElas}  - \discRte)
\\  & =  \CRRA^{-1}(\kapShare \KNrm^{\kapShare+\extElas-1}  - \discRte).
\end{aligned}\end{gathered}
```

A balanced growth path can occur in this economy if {math}`\kapShare+\extElas=1`, in which case

```{math}
\begin{gathered}\begin{aligned}
  \dot{\CNrm}/\CNrm & =  \CRRA^{-1}(\kapShare  - \discRte) ,
\end{aligned}\end{gathered}
```

so there is constant growth forever at a rate that depends on the degree
of impatience and capital's share in output.

Note finally that the steady-state growth rate that would be chosen by the
social planner is

```{math}
\begin{gathered}\begin{aligned}
  \dot{\CNrm}/\CNrm & =  \CRRA^{-1}(\kapShare +\extElas - \discRte),
\end{aligned}\end{gathered}
```

because the social planner would take into account the fact that
the externalities imply that there are higher returns to capital
accumulation at the social level than at the individual level.

Both growth rates are the RCK model's [Keynes-Ramsey rule](#eq:cdotOc) with no population growth, productivity growth or depreciation, and with a return to capital in place of {math}`\fFunc^{\prime}(\kNrm)`: the private return {math}`\kapShare` for the market, and the social return {math}`\kapShare+\extElas=1` for the planner, to whom the economy, {math}`\YLvl=\KLvl`, is the [Rebelo model](#sec:RebeloAK) with a marginal product of capital of one. As in the Rebelo model, each solution is well defined only if consumption grows more slowly than the return to capital, the [return impatience condition](#eq:PatR): {math}`\CRRA^{-1}(\kapShare-\discRte) < \kapShare` for the market, whose interest rate is {math}`\rfree=\kapShare`, and {math}`\CRRA^{-1}(1-\discRte) < 1` for the planner.

Thus, this model implies that capital accumulation should be subsidized
if the social planner wants to induce the private economy to move toward
the social optimum. The externality is the first of the failures of the welfare theorem's assumptions listed in [Decentralizing the Ramsey/Cass-Koopmans Model](#sec:DecRCK-Failures), and it drives the same kind of wedge between the private and the social return to saving as a [tax on capital income](#sec:RCKGov-CapitalTax) does in the RCK model with government.
