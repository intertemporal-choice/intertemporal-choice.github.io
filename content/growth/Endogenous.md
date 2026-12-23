(sec:Endogenous)=
# What Endogenous Growth Requires

The [neoclassical theory of economic growth](#sec:RamseyCassKoopmans), as formulated
by {cite:t}`solow:contribution`, {cite:t}`cass:growth` and {cite:t}`koopmans:growth`, attributes virtually all long-run growth to technological
progress. The level of technology is taken to be an exogenously
growing factor outside the model. So the baseline model of growth
says that growth is caused mostly by a factor that is not in the model.

Solow and the others made this assumption because they modeled firms as perfectly
competitive, and models of perfect competition
are the simplest existing models of firm behavior, with
well-understood implications.

But models with perfect competition and no externalities require
constant returns to scale, and say that all factors of production are
paid their marginal product; and [Euler's theorem](#fact:eulerstheorem) says that the sum of the factor payments
exhausts all output, as in the [RCK model](#eq:RCK-outputExhausted):

```{math}
:label: eq:Endogenous-outputExhausted

\begin{gathered}\begin{aligned}
  \yLvl & =  \ProdFunc_{\kLvl} \kLvl + \ProdFunc_{\NLvl} \NLvl.
\end{aligned}\end{gathered}
```
:::{margin}
{math}`\ProdFunc_{\kLvl}` and {math}`\ProdFunc_{\NLvl}` are the derivatives of {math}`\ProdFunc` with respect to {math}`\kLvl` and {math}`\NLvl`, evaluated at {math}`(\kLvl,\NLvl)`: the marginal products.
:::

So the perfectly competitive firm has no money left over with which
to finance basic research, invent patentable technologies, or do anything
other than meet the payroll of production workers and pay the cost of
capital. No firm can afford to pay for technological research,
and within these assumptions technological progress can only be exogenous.

This unsatisfactory situation persisted from 1956 to 1986, when a famous
paper by Paul {cite:t}`romer:growth` dropped the assumption of no externalities: in the [Romer (1986) model](#sec:Romer86), knowledge that one firm creates spills over to the others. That paper led the way to the formulation
of a new generation of models that allow a role for investment in
knowledge to affect growth.

The Romer paper spawned a great deal of further theoretical work by
a host of others, but a penetrating
paper by Sergio {cite:t}`rebelo:long`, the source of the [Rebelo {math}`\PtyAgg\kLvl` model](#sec:RebeloAK), provided a succinct summary
of the key feature of all of these models. This chapter summarizes
the Rebelo point as interpreted by
{cite:t}`barro&salaimartin:book`.

## Production With Any Returns to Scale

Rebelo's key observation is as follows. Consider the class of models
with a Cobb-Douglas aggregate production function in capital and labor:

:::{margin}
Every quantity is a function of time; we drop the subscript {math}`t`.
:::

```{math}
:label: eq:Endogenous-prodFunc

\begin{gathered}\begin{aligned}
  \yLvl & =  \PtyAgg \kLvl^\kapShare \NLvl^\labShare ,
\end{aligned}\end{gathered}
```

where no restriction is made on the exponents {math}`\labShare` and {math}`\kapShare`. Solow, Cass and Koopmans all assumed {math}`\labShare+\kapShare=1`; Rebelo relaxes this restriction. With increasing returns, {math}`\labShare+\kapShare>1`, the exponents can't be income shares: paying each factor its marginal product would cost {math}`\kapShare\yLvl+\labShare\yLvl`, more than all of output.

Now suppose for simplicity that in this economy saving is a constant proportion of gross income. Little is lost: on the [RCK model's balanced growth path](#sec:RCK-SteadyState) the saving rate is constant too.

In continuous time, the growth of the capital stock is given by

```{math}
:label: eq:Endogenous-capAccum

\begin{gathered}\begin{aligned}
  \dot{\kLvl} & =  \savRte \PtyAgg \kLvl^\kapShare \NLvl^\labShare - \deprRte \kLvl.
\end{aligned}\end{gathered}
```

Everyone supplies one unit of labor inelastically, so labor is the population, {math}`\NLvl`. Suppose further that population growth is constant at

```{math}
:label: eq:Endogenous-popGro

\begin{gathered}\begin{aligned}
  \dot{\NLvl}/\NLvl & =  \PopnGroRte,
\end{aligned}\end{gathered}
```

:::{margin}
The population growth rate is written {math}`\PopnGroRte`: {math}`\PopnGroFac` is the population's growth factor and {math}`\lnat` is the natural log, so {math}`\PopnGroRte = \log \PopnGroFac`.
:::

and as usual define per capita variables as the aggregate normalized
by population, a plain letter for its bold level, e.g., {math}`\kNrm = \kLvl/\NLvl`. Then the aggregate per capita accumulation
equation can be rewritten

```{math}
:label: eq:Endogenous-capAccumPerCapita

\begin{gathered}\begin{aligned}
  \dot{\kNrm} & =  \savRte \PtyAgg \kNrm^\kapShare \NLvl^{\labShare+\kapShare-1} - (\deprRte+\PopnGroRte) \kNrm
\\ \dot{\kNrm}/\kNrm & =  \savRte \PtyAgg \kNrm^{\kapShare-1} \NLvl^{\labShare+\kapShare-1}-(\deprRte+\PopnGroRte) .  
\end{aligned}\end{gathered}
```

## Characteristics of the Steady State

If this model has a [steady-state growth rate](#sec:RCK-SteadyState), that rate must
satisfy

```{math}
:label: eq:Endogenous-ssGrowth

\begin{gathered}\begin{aligned}
  \dot{\kNrm} / \kNrm & =  \balGroEndog
\end{aligned}\end{gathered}
```

for some constant {math}`\balGroEndog`, the endogenous counterpart of the [RCK model's](#sec:RamseyCassKoopmans) {math}`\PtyGroRte`. From {eq}`eq:Endogenous-capAccumPerCapita`, this implies
that

```{math}
:label: eq:Endogenous-growthRate

\begin{gathered}\begin{aligned}
  \balGroEndog & =  \savRte \PtyAgg \kNrm^{\kapShare-1} \NLvl^{\labShare+\kapShare-1} - (\deprRte+\PopnGroRte). 
\end{aligned}\end{gathered}
```

Since {math}`\balGroEndog` is constant, so is the first term on the right, {math}`\savRte \PtyAgg \kNrm^{\kapShare-1} \NLvl^{\labShare+\kapShare-1}`. Its growth rate, {math}`\kapShare-1` times that of {math}`\kNrm` plus {math}`\labShare+\kapShare-1` times that of {math}`\NLvl`, must therefore be zero:

```{math}
:label: eq:Endogenous-ssCondition

0 = (\kapShare-1) \balGroEndog + (\labShare+\kapShare-1) \PopnGroRte .
```

The level of productivity, {math}`\PtyAgg`, does not appear in this condition: it doesn't affect which cases have steady-state growth, only the rate.

### Possibilities for Steady-State Growth

The [table of possibilities for steady-state growth](#tab:Endogenous-SteadyStateGrowth) catalogs, from {eq}`eq:Endogenous-ssCondition`, the circumstances under which steady-state growth {math}`\balGroEndog` can be different from zero endogenously; the rates in its cells come from {eq}`eq:Endogenous-growthRate`.

:::{list-table} Possibilities for steady-state growth
:header-rows: 1
:name: tab:Endogenous-SteadyStateGrowth
:widths: 40 30 30

* - Returns to scale, population growth
  - {math}`\kapShare < 1`
  - {math}`\kapShare = 1`
* - constant, {math}`\labShare+\kapShare = 1`; any {math}`\PopnGroRte`
  - {math}`\balGroEndog = 0`: the Solow model
  - {math}`\balGroEndog = \savRte\PtyAgg - \deprRte - \PopnGroRte`: the [Rebelo {math}`\PtyAgg\kLvl` model](#sec:RebeloAK) {math}`(\labShare = 0)`
* - increasing, {math}`\labShare+\kapShare > 1`; {math}`\PopnGroRte > 0`
  - {math}`\balGroEndog = \frac{\labShare+\kapShare-1}{1-\kapShare}\PopnGroRte > 0`
  - no steady state
* - increasing, {math}`\labShare+\kapShare > 1`; {math}`\PopnGroRte = 0`
  - {math}`\balGroEndog = 0`
  - {math}`\balGroEndog = \savRte\PtyAgg\NLvl^{\labShare} - \deprRte`: the [Romer (1986) model](#sec:Romer86)
:::

With constant returns, population growth drops out of the condition {eq}`eq:Endogenous-ssCondition`, since its coefficient {math}`\labShare+\kapShare-1` is zero. Then if {math}`\kapShare < 1` the condition holds only at {math}`\balGroEndog = 0`, the Solow case. If {math}`\kapShare = 1` (so {math}`\labShare = 0`) it holds at any {math}`\balGroEndog`, and {eq}`eq:Endogenous-growthRate` sets {math}`\balGroEndog = \savRte\PtyAgg - \deprRte - \PopnGroRte`: the saving rate determines growth, as in the [Rebelo {math}`\PtyAgg\kLvl` model](#sec:RebeloAK).

Why the Solow case cannot generate perpetual growth can be understood using the growth accounting framework of {cite:t}`solowTechChange`, which says that there are only three sources of long-run growth: technology, labor, and capital. So there are only two potential sources of growth of output per unit of labor: technology and an increase in the capital/labor ratio. But if {math}`\kapShare < 1`, the gross marginal product of capital approaches zero as the capital/labor ratio approaches infinity; subtracting out depreciation, eventually the net marginal product of capital becomes negative. Capital accumulation can sustain growth only so long.

With increasing returns and {math}`\kapShare < 1`, a growing population yields positive growth, and the faster the population grows the faster per capita income grows. That is the exact opposite of the facts: across countries, faster population growth goes with slower growth of per capita income. Models of this kind, in which population growth sets the long-run growth rate, are called semi-endogenous; {cite:t}`jonesRandD` is the standard reference.

With increasing returns and {math}`\kapShare = 1`, a growing population leaves the condition {math}`0 = \PopnGroRte\labShare`, which no {math}`\balGroEndog` satisfies: growth, {math}`\savRte\PtyAgg\NLvl^{\labShare} - \deprRte - \PopnGroRte`, rises without bound as the population grows. A constant population satisfies the condition at any {math}`\balGroEndog`, and {eq}`eq:Endogenous-growthRate` sets {math}`\balGroEndog = \savRte\PtyAgg\NLvl^{\labShare} - \deprRte`, the case the [Romer (1986) model](#sec:Romer86) takes up. That rate rises with the size of the population, so a larger economy grows faster. This scale effect is the standard objection to this class of models {cite:p}`jonesRandD`; the [Romer (1986) model](#sec:Romer86) normalizes {math}`\NLvl = 1`, which hides it.

The table leaves out three cases: decreasing returns, {math}`\labShare+\kapShare < 1`, where a growing population makes {math}`\balGroEndog` negative; {math}`\kapShare > 1`, where no steady state is stable; and a shrinking population, {math}`\PopnGroRte < 0`, under which per capita income grows only with decreasing returns, and falls with increasing ones.

So whatever the details of endogenous growth models may be, in the end
any model that generates steady-state growth without exogenous
technological progress or a shrinking population must be mathematically reducible to a form like
that of either the [Rebelo {math}`\PtyAgg\kLvl` model](#sec:RebeloAK), increasing returns with {math}`\kapShare < 1` and a growing population, or increasing returns with {math}`\kapShare = 1` and a constant population, as in the [Romer (1986) model](#sec:Romer86).

The bottom line is that there are only two configurations of the model
that are capable of generating perpetual growth in a way that makes any
sense: the [Rebelo {math}`\PtyAgg\kLvl` model](#sec:RebeloAK), and increasing returns with {math}`\kapShare = 1` and a constant population, as in the [Romer (1986) model](#sec:Romer86).

:::{margin}
In the [Romer (1986) model](#sec:Romer86) this chapter's {math}`\kapShare`, the exponent on aggregate capital, is capital's share of income plus the elasticity of a knowledge externality, Romer's {math}`\kapShare+\extElas`, which balanced growth requires to be one.
:::

What this means is that any model that aims to permit perpetual
long-run growth must ultimately boil down to a structure in which
there are constant returns to scale for some set of factors of
production that can jointly be accumulated forever. In the [Rebelo](#sec:RebeloAK) and [Romer (1986)](#sec:Romer86) models that set is capital alone; in the [Lucas model](#sec:LucasGrowth) it is physical and human capital together.
