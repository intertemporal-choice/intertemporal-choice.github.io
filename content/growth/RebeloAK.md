(sec:RebeloAK)=
# The Rebelo (1991) AK Model

In the simplest version of the model of {cite:t}`rebelo:long`, a [social planner maximizes](#eq:RCK-maxprob) the discounted sum of utility
in an economy with an {math}`\PtyAgg\kLvl` production function:

```{math}
:label: eq:RebeloAK-maxUtil

\max_{\{\cLvl\}_{0}^{\infty}} \int_0^{\infty} \uFunc(\cLvl) e^{-\discRte t} dt
```

subject to

```{math}
:label: eq:RebeloAK-kDot

\dot{\kLvl} = \PtyAgg\kLvl - \cLvl, \qquad \kLvl_{0} \text{ given},
```

where we have assumed zero population growth and zero depreciation
to make the analysis less cluttered. With no externality, the competitive equilibrium gives the same allocation as the planner, as in the [decentralized RCK model](#sec:decentralizingrck), unlike the [Romer (1986) model](#sec:Romer86), whose knowledge externality makes the two differ.

:::{margin}
With depreciation at the rate {math}`\deprRte` the return on capital is {math}`\PtyAgg-\deprRte`, and with population growth at the rate {math}`\PopnGroRte`, per capita growth is {math}`\balGroEndog = \CRRA^{-1}(\PtyAgg-\deprRte-\PopnGroRte-\discRte)`, as in the [RCK model's](#sec:RamseyCassKoopmans) [Keynes-Ramsey rule](#eq:cdotOc).
:::

This problem can be solved with the same [Hamiltonian apparatus](#sec:HamiltonianVSDiscrete) we used
to solve the [Ramsey/Cass-Koopmans model](#sec:RamseyCassKoopmans). With CRRA
utility whose coefficient of relative risk aversion is {math}`\CRRA`, the inverse of the elasticity of intertemporal substitution, the Hamiltonian's first-order conditions give

```{math}
:label: eq:RebeloAK-cGrowth

\dot{\cLvl}/\cLvl = \CRRA^{-1}(\PtyAgg - \discRte) .
```

So consumption grows at the same rate, {math}`\balGroEndog = \CRRA^{-1}(\PtyAgg - \discRte)`, at every date. The marginal product of capital is always {math}`\PtyAgg`, because {math}`\fFunc^{\prime}(\kLvl) = \PtyAgg`, so the interest rate is {math}`\rfree = \PtyAgg`, and the equation is the [RCK model's](#sec:RamseyCassKoopmans) [Keynes-Ramsey rule](#eq:cdotOc) with no population or productivity growth, consumption growth of {math}`\CRRA^{-1}(\rfree - \discRte)`.

:::{margin}
Growth is positive only if {math}`\PtyAgg > \discRte`: with {math}`\PtyAgg < \discRte` the economy shrinks forever.
:::

Unlike the [RCK model](#sec:RamseyCassKoopmans), whose production function has diminishing returns to capital, this model has no transitional dynamics: capital, too, grows at {math}`\balGroEndog` from the start.

:::{margin}
Constant consumption growth alone does not make capital grow at a constant rate. The budget constraint {eq}`eq:RebeloAK-kDot` and the [transversality condition](#eq:tvc) fix {math}`\cLvl_{0} = (\PtyAgg - \balGroEndog)\kLvl_{0}`, so capital and consumption both grow at {math}`\balGroEndog` from date 0.
:::

We can also use {eq}`eq:RebeloAK-kDot` to obtain an expression for the
growth rate of capital:

```{math}
:label: eq:RebeloAK-kGrowth

\dot{\kLvl}/\kLvl = \PtyAgg - \cLvl/\kLvl .
```

Since capital grows at {math}`\balGroEndog`, this implies that

```{math}
:label: eq:RebeloAK-cOverK

\cLvl/\kLvl = \PtyAgg - \balGroEndog = \PtyAgg - \CRRA^{-1}(\PtyAgg - \discRte) .
```

This is the continuous-time counterpart of the perfect foresight consumer's [marginal propensity to consume out of overall wealth](#eq:PFCRRA-cOfw), {math}`\rfree - \CRRA^{-1}(\rfree - \discRte)`, with {math}`\rfree = \PtyAgg` and no human wealth: capital is all of the planner's wealth. So the saving rate is constant, and set by the parameters:

```{math}
:label: eq:RebeloAK-savRte

\begin{aligned}
  \savRte & =  (\PtyAgg\kLvl - \cLvl)/\PtyAgg\kLvl = 1 - \PtyAgg^{-1} (\cLvl/\kLvl)
\\ & =  \balGroEndog/\PtyAgg
\\ & =  \CRRA^{-1}(1 - \discRte/\PtyAgg) .
\end{aligned}
```

Patience and the return set both the saving rate and growth, which are tied by {math}`\balGroEndog = \savRte\PtyAgg`. A Rebelo economy is the [constant-returns case](#tab:Endogenous-SteadyStateGrowth) in the [Endogenous chapter's](#sec:Endogenous) table, {math}`\balGroEndog = \savRte\PtyAgg - \deprRte - \PopnGroRte`, here with {math}`\deprRte = \PopnGroRte = 0`; that chapter assumed a constant saving rate, while here the planner chooses the saving rate, and it is constant.

:::{margin}
Rebelo's own point is about policy. In the market economy, a tax at the rate {math}`\TaxRte` on capital income lowers the after-tax return to {math}`(1-\TaxRte)\PtyAgg`, and growth for good, to {math}`\balGroEndog = \CRRA^{-1}((1-\TaxRte)\PtyAgg - \discRte)`. In the [RCK model with government](#sec:RCKGov-CapitalTax), the same tax changes the steady state instead. There the after-tax return must equal the time preference rate, as its [steady-state condition](#eq:RCKGov-kTaxSteady) says: {math}`(1-\TaxRte)(\fFunc^{\prime}(\Steady{\kNrm}_{\TaxRte})-\deprRte) = \discRte`, so {math}`\fFunc^{\prime}(\Steady{\kNrm}_{\TaxRte}) = \deprRte + \discRte/(1-\TaxRte)`. A higher marginal product means a lower capital stock, and growth returns to the rate of productivity growth, zero in that chapter. So differences in policy can explain lasting differences in growth across countries.
:::

A further requirement for the Rebelo model to have a well-defined
solution is that

```{math}
:label: eq:RebeloAK-impatience

\CRRA^{-1}(\PtyAgg-\discRte) < \PtyAgg .
```

Since {math}`\PtyAgg` is the interest rate in this model, this is the
[return impatience condition](#eq:PatR) that we imposed in the [infinite
horizon perfect foresight consumption model](#sec:PerfForesightCRRA). It says that the economy grows more slowly than the interest rate, {math}`\balGroEndog < \rfree`. That keeps consumption positive, {math}`\cLvl/\kLvl = \PtyAgg - \balGroEndog > 0`, and it is what the [transversality condition](#eq:tvc) requires.

In fact, the Rebelo AK model is essentially just a way of
reinterpreting the [perfect foresight infinite horizon
consumption problem](#sec:PerfForesightCRRA) as a model for economic growth. The principal distinction is that we usually use the
[perfect foresight infinite horizon model](#sec:PerfForesightCRRA) to analyze
circumstances where the agent has both labor and
capital income, whereas the Rebelo model rules out
labor income by assumption.

:::{margin}
Labor earns about two-thirds of GDP, so ruling out labor income looks crazy. The [Lucas model](#sec:LucasGrowth) gives an interpretation that makes it less so: {math}`\kLvl` is broad capital, human as well as physical, and what looks like labor income is a return to human capital.
:::
