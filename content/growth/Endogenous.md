(sec:Endogenous)=
# What Endogenous Growth Requires

The neoclassical theory of economic growth, as formulated
by {cite:t}`solow:contribution`, and {cite:t}`cass:growth`-{cite:t}`koopmans:growth`, attributes virtually all long-run growth to technological
progress. The level of technology is taken to be an exogenously
growing factor outside the model. So the baseline model of growth
says that growth is caused mostly by a factor that is not in the model.

:::{margin}
Why did Solow make the CRS assumption? CRS was required for perfect competition w/o externalities.
:::

It is important to understand why Solow and others made this
assumption. The answer is that models of perfect competition
are the simplest existing models of firm behavior, with
well-understood implications.

:::{margin}
In a framework with constant returns to scale, perfect competition, and no externalities, it is impossible to incorporate an economic theory of {math}`\PtyGroRte`, the growth rate of labor-augmenting productivity in the [RCK model](#sec:RamseyCassKoopmans), because all income is exhausted by payments to {math}`\kLvl` and {math}`\NLvl`.
:::

But models with perfect competition require
constant returns to scale, and say that all factors of production are
paid their marginal product; and [Euler's theorem](#fact:eulerstheorem) says that the sum of the factor payments
exhausts all output, as in the [RCK model](#eq:RCK-outputExhausted):

```{math}
:label: eq:EulersTheorem

\begin{gathered}\begin{aligned}
  \yLvl & =  \FFunc_{\kLvl} \kLvl + \FFunc_{\NLvl} \NLvl.
\end{aligned}\end{gathered}
```

Thus, the perfectly competitive firm has no money left over with which
to finance basic research, invent patentable technologies, or do anything
other than meet the payroll of production workers and pay the cost of
capital. Thus, no firm can afford to pay for technological research,
and there is therefore no alternative to the assumption that
technological progress occurs exogenously.

This unsatisfactory situation persisted for a long time, but a famous
paper by Paul {cite:t}`romer:growth` led the way to the formulation
of a new generation of models that allow a role for investment in
knowledge to affect growth.

The Romer paper spawned a great deal of further theoretical work by
a host of others, but a penetrating
paper by Sergio {cite:t}`rebelo:long` provided a succinct summary
of the key feature of all of these models. This chapter summarizes
the Rebelo point as interpreted by
{cite:t}`barro&salaimartin:book`.

## The Key Point

Rebelo's key observation is as follows. Consider the class of models
with a Cobb-Douglas aggregate production function in capital and labor:

```{math}
:label: eq:prodfn

\begin{gathered}\begin{aligned}
  \yLvl_t & =  \PtyAgg \kLvl_t^\kapShare \NLvl_t^\labShare ,
\end{aligned}\end{gathered}
```

where no restriction is made on the {math}`\labShare` and {math}`\kapShare` coefficients.

(Recall that Solow, Cass, and Koopmans all assumed {math}`\labShare+\kapShare=1`;
Rebelo is relaxing this restriction). Now suppose for simplicity that
in this economy saving is a constant proportion of gross income.

In continuous time, the growth of the capital stock is given by

```{math}
:label: eq:Endo-dbc

\begin{gathered}\begin{aligned}
  \dot{\kLvl}_t & =  \savRte \PtyAgg \kLvl_t^\kapShare \NLvl_t^\labShare - \deprRte \kLvl_t.
\end{aligned}\end{gathered}
```

Everyone supplies one unit of labor inelastically, so labor is the population, {math}`\NLvl_t`. Suppose further that population growth is constant at

```{math}
:label: eq:Endo-popGro

\begin{gathered}\begin{aligned}
  \dot{\NLvl}_t/\NLvl_t & =  \PopnGroRte,
\end{aligned}\end{gathered}
```

:::{margin}
The population growth rate is written {math}`\PopnGroRte`: {math}`\PopnGroFac` is the population's growth factor and {math}`\lnat` is the natural log, so {math}`\PopnGroRte = \log \PopnGroFac`.
:::

and as usual define per capita variables as the aggregate normalized
by population, a plain letter for its bold level, e.g. {math}`\kNrm_t = \kLvl_t/\NLvl_t`. Then the aggregate per capita accumulation
equation can be rewritten

```{math}
:label: eq:dbcpc

\begin{gathered}\begin{aligned}
  \dot{\kNrm}_t & =  \savRte \PtyAgg \kNrm_t^\kapShare \NLvl^{\labShare+\kapShare-1}_t - (\deprRte+\PopnGroRte) \kNrm_t
\\ \dot{\kNrm}_{t}/\kNrm_{t} & =  \savRte \PtyAgg \kNrm_{t}^{\kapShare-1} \NLvl^{\labShare+\kapShare-1}_{t}-(\deprRte+\PopnGroRte) .  
\end{aligned}\end{gathered}
```

## Characteristics of the Steady State

If this model has a steady-state growth rate, that rate must
satisfy

```{math}
:label: eq:ss

\begin{gathered}\begin{aligned}
  \dot{\kNrm}_t / \kNrm_t & =  \balGroEndog
\end{aligned}\end{gathered}
```

for some constant {math}`\balGroEndog`, the endogenous counterpart of the RCK model's {math}`\PtyGroRte`. (The value of {math}`\PtyAgg` does not affect the conclusions
from here on, and so we will assume without loss of generality that {math}`\PtyAgg=1`). From {eq}`eq:dbcpc`, this implies
that

```{math}
:label: eq:gdyn

\begin{gathered}\begin{aligned}
  \balGroEndog & =  \savRte \kNrm_t^{\kapShare-1} \NLvl^{\labShare+\kapShare-1}_t - (\deprRte+\PopnGroRte). 
\end{aligned}\end{gathered}
```

Take the time derivative of this equation to obtain

```{math}
:label: eq:AKeqn

\begin{gathered}\begin{aligned}
  0 & =  \savRte\left((\kapShare-1)\kNrm_t^{\kapShare-2}\dot{\kNrm}_t \NLvl_t^{\labShare+\kapShare-1}+\kNrm_t^{\kapShare-1}(\labShare+\kapShare-1)\dot{\NLvl}_t \NLvl_t^{\labShare+\kapShare-2}\right)
\\  & =  \savRte \kNrm_{t}^{\kapShare-1}\NLvl_{t}^{\labShare+\kapShare-1}\left((\kapShare-1)\dot{\kNrm}_t/\kNrm_{t} +(\labShare+\kapShare-1)(\dot{\NLvl}_t/\NLvl_t)\right)
\\ 0 & =  (\kapShare-1) \dot{\kNrm}_t/\kNrm_t + (\dot{\NLvl}_t/\NLvl_t) (\labShare+\kapShare-1)
\\   & =  (\kapShare-1) \balGroEndog + \PopnGroRte (\labShare+\kapShare-1). 
\end{aligned}\end{gathered}
```

Using this equation, we can construct a catalog of the
possible circumstances under which steady-state growth {math}`\balGroEndog` can
be different from zero endogenously.

### Possibilities for Steady State Growth

1.  {math}`\labShare+\kapShare = 1` (Constant Returns Models)

    1.  {math}`\{\labShare, \kapShare\} < 1 \rightarrow \balGroEndog = 0` (Solow case)

        :::{margin}
        In the Solow case {math}`\kapShare = 1-\labShare`, so the second term in {eq}`eq:AKeqn` vanishes.
        :::

    2.  {math}`\labShare = 0, \kapShare = 1`: {cite:t}`rebelo:long` [{math}`\PtyAgg\kLvl` growth model](#sec:RebeloAK)

2.  {math}`\labShare+\kapShare > 1` (Increasing Returns Models)

    1.  {math}`\{\labShare, \kapShare\} < 1`

        1.  {math}`\PopnGroRte > 0 \rightarrow \balGroEndog = \overbrace{\left(\frac{\labShare+\kapShare-1}{(1-\kapShare)}\right)}^{>0} \PopnGroRte`

            :::{margin}
            Increasing returns with {math}`\kapShare < 1`: Growth in per capita incomes faster the faster is pop growth. Exact opposite of facts.
            :::

        2.  {math}`\PopnGroRte = 0 \rightarrow \balGroEndog = 0`

    2.  {math}`\labShare>0, \kapShare = 1`

        1.  {math}`\PopnGroRte>0 \rightarrow 0 = \PopnGroRte(\labShare+\kapShare-1)` which is not satisfied for any {math}`\balGroEndog`

            :::{margin}
            Steady-state growth is impossible when {math}`\kapShare = 1`, {math}`\labShare+\kapShare \neq 1` and {math}`\PopnGroRte \neq 0`.
            :::

        2.  {math}`\PopnGroRte=0 \rightarrow 0 = 0` which can be satisfied for any {math}`\balGroEndog`

The catalog leaves out three cases: decreasing returns, {math}`\labShare+\kapShare < 1`, where a growing population makes {math}`\balGroEndog` negative; {math}`\kapShare > 1`, where no steady state is stable; and a shrinking population, {math}`\PopnGroRte < 0`, under which per capita income grows only with decreasing returns, and falls with increasing ones.

So whatever the details of endogenous growth models may be, in the end
any model that generates steady-state growth without exogenous
technological progress or a shrinking population must be mathematically reducible to a form like
that of either the Rebelo {math}`\PtyAgg\kLvl` model, increasing returns with {math}`\kapShare < 1` and a growing population, or increasing returns with {math}`\kapShare = 1` and a constant population.

It is worth delving a bit further into why the Solow case cannot
generate perpetual growth. The answer can be understood using
the Solow growth accounting framework, which says that there are only three sources
of long-run growth: technology, labor, and capital. Thus, there are only
two potential sources of growth of output per unit of labor: Technology
and an increase in the capital/labor ratio. But if {math}`\kapShare < 1`,
the gross marginal product of capital approaches zero as the capital/labor
ratio approaches infinity; subtracting out depreciation, eventually the
net marginal product of capital becomes negative. Thus, capital accumulation
can sustain growth only so long.

The bottom line is that there are only two configurations of the model
that are capable of generating perpetual growth in a way that makes any
sense: the Rebelo {math}`\PtyAgg\kLvl` model, and increasing returns with {math}`\kapShare = 1` and a constant population.

:::{margin}
Increasing returns with {math}`\kapShare = 1` and a constant population is taken up in the [Romer (1986) model](#sec:Romer86) chapter. There this chapter's {math}`\kapShare`, the exponent on aggregate capital, is capital's share of income plus the elasticity of a knowledge externality, Romer's {math}`\kapShare+\extElas`, which balanced growth requires to be one.
:::

What this means is that any model that aims to permit perpetual
long-run growth must ultimately boil down to a structure in which
there are constant returns to scale for some set of factors of
production that can jointly be accumulated forever. In the [Rebelo](#sec:RebeloAK) and [Romer (1986)](#sec:Romer86) models that set is capital alone; in the [Lucas model](#sec:LucasGrowth) it is physical and human capital together.
