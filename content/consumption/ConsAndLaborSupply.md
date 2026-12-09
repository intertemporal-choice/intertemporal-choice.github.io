(sec:ConsAndLaborSupply)=
# Consumption and Labor Supply

Consider a consumer who has a utility function

```{math}
\uFunc(\cNrm_{t},\leisure_{t})
```

where {math}`\leisure_{t}` is leisure (mnemonic: {math}`\leisure` for laZiness) and {math}`\cNrm_{t}` is consumption. Normalize the maximum possible labor supply to {math}`1`; actual labor supply is {math}`\labor_{t}`, so that

```{math}
\labor_{t} + \leisure_{t} = 1.
```

The wage earned for working one unit of time is {math}`\Wage_{t}`, and labor income is the wage rate multiplied by the amount of labor supplied,

```{math}
\begin{aligned}
\yNrm_{t} & = \Wage_{t}\labor_{t} \\
& = (1-\leisure_{t})\Wage_{t}.
\end{aligned}
```

Suppose the consumer has a fixed amount {math}`\xNrm_{t}` to spend in period {math}`t` on consumption and leisure,

```{math}
:label: eq:xdef

\xNrm_{t} = \cNrm_{t}+\leisure_{t} \Wage_{t},
```

where {math}`\xNrm_{t}` can differ from income {math}`\yNrm_{t}` because this might be a single period in a multi-period problem.

The price of leisure is {math}`\Wage_{t}` (your income is lower by this amount for every extra unit of time you spend not working) and the price of consumption is 1, so the first order condition from the optimal choice of leisure says that the ratio of the marginal utility of leisure to the marginal utility of consumption should be

:::{margin}
{math}`\uFunc^{\cNrm}` and {math}`\uFunc^{\leisure}` are the derivatives of {math}`\uFunc` with respect to {math}`\cNrm` and {math}`\leisure`, evaluated at the period's values {math}`(\cNrm_{t},\leisure_{t})`.
:::

```{math}
:label: eq:CLS-focwucul

\Wage_{t} = \left(\frac{\uFunc^{\leisure}}{\uFunc^{\cNrm}}\right).
```

To see this formally, note that the consumer's goal is to

```{math}
:label: eq:CLS-intramax

\max_{\{\cNrm_{t},\leisure_{t}\}} \uFunc(\cNrm_{t},\leisure_{t})
```

subject to a budget constraint

```{math}
:label: eq:lifebudget

\cNrm_{t} = \xNrm_{t}-\Wage_{t}\leisure_{t}
```

so {eq}`eq:CLS-intramax` becomes

```{math}
:label: eq:CLS-intramax2

\max_{\{ \leisure_{t} \}} \uFunc(\xNrm_{t}-\Wage_{t}\leisure_{t},\leisure_{t})
```

for which the FOC is

```{math}
\begin{aligned}
- \uFunc^{\cNrm}\Wage_{t} + \uFunc^{\leisure} & = 0 \\
\Wage_{t} & = (\uFunc^{\leisure}/\uFunc^{\cNrm}).
\end{aligned}
```

This is just the classic condition that says that the ratio of prices of two goods should equal the ratio of their marginal utilities, which applies in any standard microeconomic problem. For a quantitative comparison of how this condition manifests itself in the U.S. and Europe, see {cite:t}`zwiebelLeisure`.

Now, assume there is an "outer" utility function {math}`\fFunc(\bullet)` which depends on a Cobb-Douglas aggregate of consumption and leisure

```{math}
\uFunc(\cNrm_{t},\leisure_{t}) = \fFunc\left(\cNrm_{t}^{1-\leiShare}\leisure_{t}^{\leiShare}\right).
```

The inner function has the property that {math}`\leisure_{t} \Wage_{t} = \cNrm_{t} \leiShare/(1-\leiShare)`, which implies utility can be written

```{math}
\fFunc((\Wage_{t}(1-\leiShare)/\leiShare)^{-\leiShare}\cNrm_{t}).
```

To see this, note that the maximization problem is

```{math}
\max_{\leisure_{t}} \fFunc\left((\xNrm_{t}-\leisure_{t}\Wage_{t})^{1-\leiShare}\leisure_{t}^{\leiShare}\right).
```

FOC:

```{math}
:label: eq:CLS-CobbDouglasFOC

\begin{aligned}
(1-\leiShare) \Wage_{t}(\xNrm_{t}-\leisure_{t}\Wage_{t})^{-\leiShare}\leisure_{t}^{\leiShare}\fFunc^{\prime} & = \leiShare (\xNrm_{t}-\leisure_{t}\Wage_{t})^{1-\leiShare}\leisure_{t}^{\leiShare-1}\fFunc^{\prime} \\
\Wage_{t} \leisure_{t} & = \cNrm_{t} \leiShare/(1-\leiShare)
\end{aligned}
```

so

```{math}
:label: eq:CLS-utilityInC

\begin{aligned}
\fFunc(\cNrm_{t}^{1-\leiShare}\leisure_{t}^{\leiShare}) & = \fFunc(\cNrm_{t}^{1-\leiShare}(\leiShare \cNrm_{t}/((1-\leiShare)\Wage_{t}))^{\leiShare}) \\
& = \fFunc((\Wage_{t}(1-\leiShare)/\leiShare)^{-\leiShare}\cNrm_{t}).
\end{aligned}
```

Over long periods of time as wages have risen in the U.S., the proportion of time spent working has not changed very much (an old stylized fact recently reconfirmed by {cite:t}`rameyFrancisLeisure`). Similarly, across countries with vastly different levels of per capita income, or across people with vastly different levels of wages, the amount of variation in {math}`\leisure_{t}` is small compared to the size of the difference in wages.

These facts motivate the choice of utility function; {cite:t}`kpr:prodn` show that other choices of utility functions produce trends, but no such trends are evident in the data.

To see why this choice produces no trend, think about a model in which the lifetime lasts only a single period, with a lifetime budget constraint {math}`\Wage_{t} = \cNrm_{t}+\leisure_{t}\Wage_{t}`.

We can solve for the level of consumption over the lifetime as

```{math}
\begin{aligned}
\Wage_{t} & = \cNrm_{t}/(1-\leiShare) \\
\cNrm_{t} & = (1-\leiShare)\Wage_{t}
\end{aligned}
```

implying that leisure is

```{math}
:label: eq:CLS-leisureShare

\begin{aligned}
\leisure_{t} & = \leiShare \cNrm_{t}/((1-\leiShare)\Wage_{t}) \\
& = \leiShare
\end{aligned}
```

which is a constant (i.e. the amount of leisure does not trend up or down with the level of wages). Obviously this is what motivates the choice of an "inner" utility function that is Cobb-Douglas: For such a function, people will choose to spend constant proportions of their resources on consumption and leisure as wages rise.

Now consider a two period lifetime version of the model in which each period of life is characterized by a utility function of the same form and the lifetime optimization problem is

```{math}
:label: eq:CLS-twoPeriodProblem

\max \uFunc(\cNrm_{1},\leisure_{1}) + \DiscFac \uFunc(\cNrm_{2},\leisure_{2})
```

subject to a lifetime budget constraint

```{math}
:label: eq:DBC

\cNrm_{2} = (\Wage_{1}(1-\leisure_{1})-\cNrm_{1})\Rfree + (1-\leisure_{2}) \Wage_{2}.
```

If the "outer" utility function is of the CRRA form {math}`\fFunc(\chi) = \chi^{1-\CRRA}/(1-\CRRA)`, the first order condition with respect to {math}`\cNrm_{1}` implies that

```{math}
:label: eq:CLS-CRRAEuler

\begin{aligned}
(\Wage_{1}(1-\leiShare)/\leiShare)^{-\leiShare} \fFunc^{\prime}_{1} & = \Rfree \DiscFac (\Wage_{2}(1-\leiShare)/\leiShare)^{-\leiShare} \fFunc^{\prime}_{2} \\
\Wage_{1}^{-\leiShare} (\cNrm_{1}\Wage_{1}^{-\leiShare})^{-\CRRA} & = \Rfree\DiscFac \Wage_{2}^{-\leiShare} (\cNrm_{2}\Wage_{2}^{-\leiShare})^{-\CRRA} \\
\Wage_{1}^{-\leiShare(1-\CRRA)} \cNrm_{1}^{-\CRRA} & = \Rfree\DiscFac \Wage_{2}^{-\leiShare(1-\CRRA)} \cNrm_{2}^{-\CRRA} \\
\cNrm_{2}/\cNrm_{1} & = (\Rfree\DiscFac)^{1/\CRRA} (\Wage_{2}/\Wage_{1})^{-\leiShare(1-\CRRA)/\CRRA}
\end{aligned}
```

so in general the growth rate of consumption depends on the growth rate of wages. From now on, assume that the "outer" utility function is logarithmic, {math}`\fFunc(\chi) = \log \chi`, which is the {math}`\CRRA \rightarrow 1` limit of {eq}`eq:CLS-CRRAEuler`. The wage term then drops out and consumption growth depends only on the interest factor and the time preference factor,

```{math}
:label: eq:CLS-logEuler

\cNrm_{2}/\cNrm_{1} = \Rfree\DiscFac.
```

To obtain this result directly, start by noting that the lifetime budget constraint can be rewritten

```{math}
\begin{aligned}
\cNrm_{2} & = (\Wage_{1}-\overbrace{\leisure_{1}\Wage_{1}}^{\leiShare \cNrm_{1}/(1-\leiShare)}-\cNrm_{1})\Rfree + \Wage_{2} - \overbrace{\Wage_{2}\leisure_{2}}^{\leiShare \cNrm_{2}/(1-\leiShare)} \\
0 & = (\Wage_{1}-\cNrm_{1}/(1-\leiShare))\Rfree+\Wage_{2}-\cNrm_{2}/(1-\leiShare) \\
\cNrm_{2} & = (1-\leiShare)(\Rfree \Wage_{1}+\Wage_{2})- \Rfree \cNrm_{1}
\end{aligned}
```

so the lifetime optimization problem becomes

```{math}
\max_{\cNrm_{1}} \left\{\log \cNrm_{1}-\leiShare \log \Wage_{1} + \DiscFac \left(\log \cNrm_{2} - \leiShare \log \Wage_{2} \right)\right\}
```

with FOC

```{math}
\begin{aligned}
1/\cNrm_{1} & = \Rfree \DiscFac / \cNrm_{2} \\
\cNrm_{2}/\cNrm_{1} & = \Rfree\DiscFac.
\end{aligned}
```

The *level* of consumption follows from the intertemporal budget constraint. Substituting {eq}`eq:CLS-logEuler`, the present discounted value of consumption spending is

```{math}
\begin{aligned}
\PDV_{1}(\cNrm) & = \cNrm_{1}(1+\Rfree^{-1}(\Rfree \DiscFac)) \\
& = \cNrm_{1}(1+\DiscFac)
\end{aligned}
```

while the present discounted value of labor income is

```{math}
\begin{aligned}
\PDV_{1}(\yNrm) & = \Wage_{1}(1-\leisure_{1}) + \Rfree^{-1}(\Wage_{2}(1-\leisure_{2})) \\
& = \Wage_{1}+\Rfree^{-1}\Wage_{2}-(\leiShare/(1-\leiShare)) (\cNrm_{1}+\Rfree^{-1} \cNrm_{2})
\end{aligned}
```

where the second line uses {math}`\Wage_{t}\leisure_{t} = \leiShare \cNrm_{t}/(1-\leiShare)` to replace spending on leisure. Equating the two and defining human wealth {math}`\hNrm_{1}` as the present discounted value of the wage stream,

```{math}
\begin{aligned}
\PDV_{1}(\cNrm) & = \PDV_{1}(\yNrm) \\
\cNrm_{1}(1+\DiscFac)/(1-\leiShare) & = \Wage_{1}+\Rfree^{-1}\Wage_{2} \equiv \hNrm_{1} \\
\cNrm_{1} & = (1-\leiShare)\hNrm_{1}/(1+\DiscFac)
\end{aligned}
```

so consumption when young is a fixed fraction of human wealth, and the factor {math}`(1-\leiShare)` appears because a constant share {math}`\leiShare` of resources goes to leisure rather than to consumption goods.

Now we want to compare this to the [two period lifetime model](#sec:2PeriodLCModel) with no labor supply decision. In that model, the profile of consumption was unrelated to the profile of labor income over the lifetime, so "Fisherian Separation" held. In this model, the Fisherian Separation proposition is that the profile of {math}`\cNrm` is unrelated to the profile of wages {math}`\Wage`; however, the lifetime profile of *leisure spending* is identical to the lifetime profile of consumption spending,

```{math}
:label: eq:LabSup

\begin{aligned}
(\Wage_{2} \leisure_{2})/(\Wage_{1}\leisure_{1}) & = \cNrm_{2}/\cNrm_{1} = \Rfree\DiscFac \\
\leisure_{2}/\leisure_{1} & = \Rfree\DiscFac \Wage_{1}/\Wage_{2} \\
(1-\labor_{2})/(1-\labor_{1}) & = \Rfree\DiscFac \Wage_{1}/\Wage_{2}
\end{aligned}
```
so leisure moves in the opposite direction from wages, which means labor supply {math}`\labor = 1-\leisure` moves in the same direction as wages. This makes intuitive sense: You want to work harder when work pays better.

To make further progress, assume {math}`\Rfree\DiscFac=1` and define wage growth as {math}`\WGroFac=\Wage_{2}/\Wage_{1}=(1+\WGroRte)`. Assume that young people tend to work about half of their waking hours {math}`\labor_{1}=(1/2)` (remember vacations, weekends, etc.!). Note that under these assumptions we can rewrite {eq}`eq:LabSup` as

```{math}
:label: eq:LabSupNewer

\begin{aligned}
(1-\labor_{2})\WGroFac & = (1-\labor_{1}) \\
\WGroRte & = (1+\WGroRte) \labor_{2} - \labor_{1} \\
\labor_{2} & = (\WGroRte + \labor_{1})/(1+\WGroRte) \\
& = (2 \WGroRte + 1)/(2(1+\WGroRte)).
\end{aligned}
```

Empirically, wages in the U.S. tend to grow between youth and middle age by a factor {math}`\WGroFac` of about 2 to 4 (depending on occupation and education), so that {math}`\WGroRte` is about 1 to 3, but labor supply is about the same for 55 year olds as for 25 year olds, {math}`\labor_{2} \approx \labor_{1}`.

Suppose for analysis that {math}`\WGroRte=2`. Then {eq}`eq:LabSupNewer` becomes
```{math}
\labor_{2} = (5/6)
```
so the theory says middle aged people work more than young people by {math}`(2/6)/(3/6)=2/3`. This is of course absurd: it implies that middle aged people would barely have time to breathe because they were working so hard.

One objection to this analysis is that it assumed {math}`\Rfree\DiscFac=1`, which implies that consumption when young equals consumption when middle aged. In fact, on average consumption grows by about the same amount as wages between youth and middle age. So perhaps the right assumption is {math}`\Rfree\DiscFac/\WGroFac = 1`. Under this assumption, we obviously have {math}`\labor_{2}=\labor_{1}`, matching the empirical fact.

However, there is predictably different wage growth across occupations and education groups. Write {math}`\WGroFac_{i}=\WGroFac\Gamma_{i}`, where {math}`\Gamma_{i}` now will differ for people in different occupations indexed by {math}`i`, and plausible values range from {math}`\Gamma_{i}=0.5` (manual laborers) to {math}`\Gamma_{i}=1.5` (doctors), leaving the average value of {math}`\Gamma_{i}` across the two groups at {math}`1`. It is an empirical fact that the magnitude of variations in labor supply across these groups is rather small, both in youth and in middle age.

Assuming {math}`\Rfree\DiscFac/\WGroFac=1`, rewrite {eq}`eq:LabSup` for each occupation as
```{math}
(1-\labor_{2})\Gamma_{i} = (1-\labor_{1}).
```

For {math}`\Gamma_{i}=0.5`, if {math}`\labor_{1} = 1/2` we have
```{math}
(1-\labor_{2})0.5 = 1/2
```
implying {math}`\labor_{2} = 0`: manual laborers would work zero hours. However, if {math}`\Gamma_{i}=1.5` we have
```{math}
\begin{aligned}
(1-\labor_{2}) (3/2) & = 1/2 \\
(1-\labor_{2}) 3 & = 1 \\
\labor_{2} & = 2/3
\end{aligned}
```
so doctors would be working much harder when middle aged than when young. Thus, the theory says that if labor supplies are equal when young (which is approximately true), they should differ drastically by middle age (which is not remotely true). That is, lifetime labor supply does not seem to respond very much to predictable variation in lifetime wages. This is described in the literature as a "small intertemporal elasticity of labor supply."
