(sec:BlanchardFiniteHorizon-Appendix)=
# Appendix: The Blanchard (1985) Model of Perpetual Youth

This is the appendix to the chapter [The Blanchard (1985) Model of Perpetual Youth](#sec:BlanchardFiniteHorizon).

(sec:BlanchardFiniteHorizon-DiscreteTime)=
## The Survival-Inclusive Time Preference Rate in Discrete Time

In continuous time, the chapter's [objective](#eq:BFH-objfunc) discounts utility at the survival-inclusive time preference rate {math}`\discRteEff \equiv \discRte+\diePrb`: a constant probability of death adds the death rate to the time preference rate. The same holds, approximately, in discrete time. Suppose life lasts at most until {math}`t+1`, and that a consumer who dies before {math}`t+1` gets no utility then. With no chance of death, the value of the consumer's problem at {math}`t`, with resources {math}`\mNrmNow`, would be {math}`\VFunc_{t}(\mNrmNow) = \max \{\uFunc(\cNrmNow) + \uFunc(\cNrmNxt)/(1+\discRte)\}`; with a probability {math}`\diePrb` of dying between {math}`t` and {math}`t+1`, it is

```{math}
:label: eq:BFH-discreteApprox

\begin{gathered}\begin{aligned}
  \VFunc_{t}(\mNrmNow) & = \max \left\{\uFunc(\cNrmNow) + \left(\frac{1}{1+\discRte}\right)\left[(1-\diePrb)\uFunc(\cNrmNxt) + \diePrb \cdot 0\right]\right\}
\\ & = \max \left\{\uFunc(\cNrmNow) + \left(\frac{1-\diePrb}{1+\discRte}\right)\uFunc(\cNrmNxt)\right\}
\\ & \approx \max \left\{\uFunc(\cNrmNow) + \left(\frac{1}{1+\discRte+\diePrb}\right)\uFunc(\cNrmNxt)\right\} .
\end{aligned}\end{gathered}
```

The consumer behaves almost exactly like one who never dies but has the time preference rate {math}`\discRte+\diePrb`. The approximation drops terms of second order in the rates, {math}`\diePrb\discRte` and {math}`\diePrb^{2}`, which vanish relative to the rates themselves as the period shrinks; in continuous time it is exact.

(sec:BlanchardFiniteHorizon-LowestRate)=
## How Low the Interest Rate Can Go When Income Falls with Age

When income falls with age, the chapter's [locus of constant consumption](#eq:BFH-fallingCdotEq0) approaches the vertical line where {math}`\rfree = \discRte+\PermGroRte` if {math}`\discRte+\PermGroRte > -\deprRte`. If income falls faster still, the locus has no vertical asymptote and rises without bound only as the capital stock does.

The steady-state interest rate exceeds {math}`\discRte+\PermGroRte`, so it can be negative only if {math}`\PermGroRte < -\discRte`, but that is not enough. However fast income falls, the steady-state interest rate stays above {math}`\kapShare(\discRte+\diePrb)-(1-\kapShare)\deprRte`, which it approaches as {math}`\PermGroRte \rightarrow -\infty` and nearly all income arrives at birth. So it can be negative only if depreciation is large enough as well, {math}`(1-\kapShare)\deprRte > \kapShare(\discRte+\diePrb)`. With the values in [the RCK model's phase diagram](#fig:RamseySSPlot), {math}`\kapShare = 0.3`, {math}`\discRte = 0.02` and {math}`\deprRte = 0.08`, and the 50-year horizon, {math}`\diePrb = 0.02`, it is: the bound is −4.4 percent.

(sec:BlanchardFiniteHorizon-DebtFallingIncome)=
## Government Debt When Income Falls with Age

With falling income, and the same tax on everyone, the debt's term in {math}`\dot{\CNrm}` is no longer the {math}`-\diePrb\discRteEff\Debt` of the chapter's [dynamics with debt](#eq:BFH-debtDynamics); at a constant interest rate it is {math}`-\diePrb\discRteEff\Debt(\rfreeEff-\PermGroRte)/\rfreeEff`, still negative while {math}`\rfreeEff > 0`. So falling income enlarges the debt's effect: with the 50-year horizon and income falling 2 percent a year with age, a debt of half of output lowers the steady-state capital stock by 1.4 percent, against 0.7 percent with flat income.

While the interest rate is negative, the tax that pays the interest on the debt, {math}`\rfree\Debt`, is negative: a transfer. A constant debt satisfies the government's condition on its debt at infinity, as in [the RCK model with government](#sec:RCKGov-Debt), only if the new steady-state interest rate is positive, that is, only if the debt is large enough to bring the capital stock below the golden rule; otherwise its present discounted value grows without bound.
