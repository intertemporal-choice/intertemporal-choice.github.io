(sec:UncertaintyRiskAversionAndPrudence-Appendix)=
# Appendix: Uncertainty, Risk Aversion, and Prudence

This is the appendix to the chapter [Uncertainty, Risk Aversion, and Prudence](#sec:UncertaintyRiskAversionAndPrudence), which [states its results](#sec:UncertaintyRiskAversionAndPrudence-AppendixResults) without proof.

(sec:UncertaintyRiskAversionAndPrudence-PrudenceKP)=
## Separating Risk Aversion from Intertemporal Substitution

Under time-separable expected utility a single parameter does two jobs: {math}`\CRRA` measures relative risk aversion, and its inverse is the elasticity of intertemporal substitution, {math}`\varsigma = 1/\CRRA`. Preferences of the kind proposed by {cite:t}`KrepsPorteus:Prefs` give each its own parameter. {cite:t}`KimballWeil:Poss` work out how strong the precautionary motive is for such preferences: the counterpart of the chapter's [relative prudence](#sec:UR-AbsolutePrudence) becomes

```{math}
:label: eq:UR-PrudenceKW

\mathcal{P} = (1 + \varsigma\eta)\,\CRRA,
```

where {math}`\eta` measures how fast absolute risk tolerance grows with wealth: it is the elasticity of absolute risk tolerance with respect to wealth, which equals minus the elasticity of absolute risk aversion. Time-separable CRRA utility is the case {math}`\varsigma = 1/\CRRA` and {math}`\eta = 1`, which gives back {math}`\mathcal{P} = \CRRA+1`. More generally, since {math}`\varsigma` and {math}`\CRRA` are positive, any risk tolerance that rises with wealth ({math}`\eta>0`) makes the precautionary motive stronger than risk aversion: {math}`\mathcal{P}>\CRRA`.

(sec:UR-PrudenceExceedsRiskAversion)=
## When Prudence Must Exceed Risk Aversion

The inequality {math}`\mathcal{P}>\CRRA` is one instance of a far more general result, first suggested by {cite:t}`DrezeModigliani`. Suppose that a small forced cut in consumption, which leaves the consumer with more assets, would lead an optimizing investor to take on more risk; Drèze and Modigliani call this property "endogenously decreasing absolute risk aversion." Then, however unusual the objective function, the precautionary saving motive is stronger than risk aversion.

The argument runs through complementarity. If the extra assets that come from consuming less make the consumer willing to accept risks that were previously a matter of indifference, then lower consumption and the bearing of such risks are complements. Complementarity is symmetric, so taking on one of those risks makes lower consumption more attractive: given a free choice, a consumer who is induced to accept such a risk responds by consuming less. Risk aversion determines how much the consumer has to be paid to accept the risk, but that payment does not cancel the extra saving the risk induces.

Additive habit formation provides an example (in contrast to the multiplicative habits of {cite:t}`carroll:solvinghabits`). For a consumer with additive habits, consuming less today both raises assets and lowers the habit against which future consumption will be judged, so it unambiguously raises the consumer's willingness to bear risk. By the principle above, such a consumer is more prudent than risk averse.
