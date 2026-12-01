(sec:BlanchardFiniteHorizon-Appendix)=
# Appendix: The Blanchard (1985) Model of Perpetual Youth

This is the appendix to the chapter [The Blanchard (1985) Model of Perpetual Youth](#sec:BlanchardFiniteHorizon).

(sec:BlanchardFiniteHorizon-DiscreteTime)=
## The Survival-Inclusive Time Preference Rate in Discrete Time

In continuous time, the chapter's [objective](#eq:BFH-objfunc) discounts utility at the survival-inclusive time preference rate {math}`\discRteEff \equiv \discRte+\diePrb`: a constant probability of death adds the death rate to the time preference rate. The same holds, approximately, in discrete time. Suppose life lasts at most until {math}`t+1`, and that a consumer who dies before {math}`t+1` gets no utility then. With no chance of death, the value of the consumer's problem at {math}`t`, with resources {math}`\mNrm_{t}`, would be {math}`\VFunc_{t}(\mNrm_{t}) = \max \{\uFunc(\cNrm_{t}) + \uFunc(\cNrm_{t+1})/(1+\discRte)\}`; with a probability {math}`\diePrb` of dying between {math}`t` and {math}`t+1`, it is

```{math}
:label: eq:BFH-discreteApprox

\begin{gathered}\begin{aligned}
  \VFunc_{t}(\mNrm_{t}) & = \max \left\{\uFunc(\cNrm_{t}) + \left(\frac{1}{1+\discRte}\right)\left[(1-\diePrb)\uFunc(\cNrm_{t+1}) + \diePrb \cdot 0\right]\right\}
\\ & = \max \left\{\uFunc(\cNrm_{t}) + \left(\frac{1-\diePrb}{1+\discRte}\right)\uFunc(\cNrm_{t+1})\right\}
\\ & \approx \max \left\{\uFunc(\cNrm_{t}) + \left(\frac{1}{1+\discRte+\diePrb}\right)\uFunc(\cNrm_{t+1})\right\} .
\end{aligned}\end{gathered}
```

The consumer behaves almost exactly like one who never dies but has the time preference rate {math}`\discRte+\diePrb`. The approximation drops terms of second order in the rates, {math}`\diePrb\discRte` and {math}`\diePrb^{2}`, which vanish relative to the rates themselves as the period shrinks; in continuous time it is exact.
