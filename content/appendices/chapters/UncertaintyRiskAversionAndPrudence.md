(sec:UncertaintyRiskAversionAndPrudence-Appendix)=
# Appendix: Uncertainty, Risk Aversion, and Prudence

This is the appendix to the chapter [Uncertainty, Risk Aversion, and Prudence](#sec:UncertaintyRiskAversionAndPrudence), which [states its results](#sec:UncertaintyRiskAversionAndPrudence-AppendixResults) without proof.

(sec:UR-PrudenceExceedsRiskAversion)=
## When Prudence Must Exceed Risk Aversion

{cite:t}`DrezeModigliani` first suggested a general result. Suppose that a small forced cut in consumption, which leaves the consumer with more assets, would lead an optimizing investor to take on more risk; Drèze and Modigliani call this property "endogenously decreasing absolute risk aversion." Then, whatever the objective function, the precautionary motive is stronger than risk aversion.

If the assets that come from consuming less make the consumer willing to accept risks that were a matter of indifference, lower consumption and bearing those risks are complements. Complementarity is symmetric: taking on such a risk makes lower consumption more attractive, so a consumer induced to accept it consumes less. Risk aversion sets what the consumer must be paid to accept the risk; the payment does not cancel the extra saving the risk induces.

Additive habits are an example (unlike the multiplicative habits of {cite:t}`carroll:solvinghabits`): consuming less today both raises assets and lowers the habit against which future consumption is judged, so it raises the consumer's willingness to bear risk; by the principle above, the consumer is more prudent than risk averse.

(sec:UncertaintyRiskAversionAndPrudence-PrudenceKP)=
## Separating Risk Aversion from Intertemporal Substitution

Under time-separable expected utility a single parameter does two jobs: {math}`\CRRA` measures relative risk aversion, and its inverse is the elasticity of intertemporal substitution, {math}`\varsigma = 1/\CRRA`. Preferences of the kind proposed by {cite:t}`KrepsPorteus:Prefs` give each its own parameter. For such preferences, {cite:t}`KimballWeil:Poss` find that the counterpart of the chapter's [relative prudence](#sec:UR-AbsolutePrudence) becomes

```{math}
:label: eq:UR-PrudenceKW

\mathcal{P} = (1 + \varsigma\eta)\,\CRRA,
```

where {math}`\eta` is the elasticity of absolute risk tolerance with respect to wealth, which equals minus the elasticity of absolute risk aversion. Time-separable CRRA utility is the case {math}`\varsigma = 1/\CRRA` and {math}`\eta = 1`, which gives back {math}`\mathcal{P} = \CRRA+1`. More generally, since {math}`\varsigma` and {math}`\CRRA` are positive, any risk tolerance that rises with wealth ({math}`\eta>0`) makes the precautionary motive stronger than risk aversion: {math}`\mathcal{P}>\CRRA`, an instance of [Drèze and Modigliani's result](#sec:UR-PrudenceExceedsRiskAversion).
