(sec:EntrepreneurPF)=
# An Entrepreneur Under Perfect Foresight

Consider a firm characterized by the following:

| Symbol | Description |
|--------|-------------|
| {math}`\kap_{t}` | Firm's capital stock at the beginning of period {math}`t` |
| {math}`\fFunc(\kap)` | The firm's total output depends only on {math}`k` |
| {math}`\inv_{t}` | Investment in period {math}`t` |
| {math}`\jFunc(i,k)` | Adjustment costs associated with investment {math}`\inv` given capital {math}`k` |
| {math}`\invSpendNet_{t} = \inv_{t}+\jFunc_{t}` | Expenditures (purchases plus adjustment costs) on investment |
| {math}`\DiscFac=1/\Rfree` | Discount factor for future profits (inverse of interest factor) |

Taxes are left out here to keep the algebra transparent; the [{math}`\qMrg` model](#sec:qModel) section works through the same problem with corporate taxes and an investment tax credit.

Suppose that the firm's goal is to pick the sequence {math}`\inv_{t}` that solves:

```{math}
\begin{gathered}\begin{aligned}
  \eFunc(\kap_{t}) & =  \max_{\{\inv\}_{t}^{\infty}}~\sum_{n=0}^{\infty} \DiscFac^{n} \left(f_{t+n}-\inv_{t+n}-\jFunc_{t+n}\right)
\end{aligned}\end{gathered}
```

subject to the transition equation for capital,

```{math}
:label: eq:kAccum

\begin{gathered}\begin{aligned}
  \kap_{t+1} & =  (\kap_{t}+\inv_{t})\DeprFac
\end{aligned}\end{gathered}
```

where {math}`\DeprFac = (1-\deprRte)` is the amount of capital left after one period of depreciation at rate {math}`\deprRte`. {math}`\eFunc_{t}` is the value of the profit-maximizing firm: If capital markets are efficient this is the equity value that the firm would command if somebody wanted to buy it.

:::{margin}
There are some small differences between the formulation of the model here and in the [marginal q model](#sec:qModel) section. Here, investment costs are paid at the time of investment and the depreciation factor applies to {math}`(\kap_{t}+\inv_{t})` rather than just {math}`\kap_{t}`. These changes simplify the computational solution without changing any key results.
:::

The firm's Bellman equation can be written:

```{math}
\begin{gathered}\begin{aligned}
  \eFunc_{t}(\kap_{t}) & =  \max_{\{\inv\}_{t}^{\infty}}~\sum_{n=0}^{\infty} \DiscFac^{n} \left(f_{t+n}-\inv_{t+n}-\jFunc_{t+n}\right)
  \\ & =  \max_{\{\inv_{t}\}}~ f_{t}-\inv_{t}-\jFunc(\inv_{t},\kap_{t})+\DiscFac \left[\max_{\{i\}_{t+1}^{\infty}}\sum_{n=0}^{\infty} \DiscFac^{n} \left(f_{t+1+n}-\inv_{t+1+n}-\jFunc_{t+1+n}\right)\right]
\\ & =  \max_{\{\inv_{t}\}}~ f_{t}-\inv_{t}-\jFunc(\inv_{t},\kap_{t})+\DiscFac \eFunc_{t+1}\left((\kap_{t}+\inv_{t})\DeprFac\right)
\end{aligned}\end{gathered}
```

Define {math}`\jFunc_{t}^{\inv}` as the derivative of adjustment costs with respect to the level of investment.

The first order condition for optimal investment implies:

```{math}
:label: eq:Entrep-iFOC

\begin{gathered}\begin{aligned}
  0 & =  -1 -\jFunc^{\inv}_{t} + \DeprFac\DiscFac \eFunc_{t+1}^{\kap}(\kap_{t+1})
\\ 1+\jFunc^{\inv}_{t} & =  \DeprFac\DiscFac \eFunc_{t+1}^{\kap}(\kap_{t+1})
\end{aligned}\end{gathered}
```
:::{margin}
A superscript on a function names the variable it is differentiated with respect to, and a subscript dates the values at which it is evaluated: {math}`\jFunc^{\inv}_{t}` is the derivative of {math}`\jFunc` with respect to {math}`\inv` at {math}`(\inv_{t},\kap_{t})`, and {math}`\fFunc^{\kap}_{t+1}` is the derivative of {math}`\fFunc` with respect to {math}`\kap` at date {math}`t+1`'s capital.
:::

In words: The marginal cost of an additional unit of investment (the LHS) should be equal to the discounted marginal value of the resulting extra capital (the RHS).

The Envelope theorem says

```{math}
:label: eq:iEnvelope

\begin{gathered}\begin{aligned}
  \eFunc_{t}^{\kap}(\kap_{t}) & =  \fFunc^{\kap}(\kap_{t}) - \jFunc_{t}^{\kap}+\DiscFac \eFunc_{t+1}^{\kap}(\kap_{t+1})\overbrace{\left(\frac{\partial \kap_{t+1}}{\partial \kap_{t}}\right)}^{\DeprFac}
\\  & =  \fFunc^{\kap}(\kap_{t}) - \jFunc_{t}^{\kap}+\underbrace{\DiscFac \DeprFac \eFunc_{t+1}^{\kap}(\kap_{t+1})}_{=(1+\jFunc_{t}^{\inv})}
\end{aligned}\end{gathered}
```

where the underbraced term follows from {eq}`eq:Entrep-iFOC`. So the corresponding {math}`t+1` equation can be substituted into {eq}`eq:Entrep-iFOC` to obtain

```{math}
:label: eq:Entrep-iEuler

\begin{gathered}\begin{aligned}
 (1+\jFunc_{t}^{\inv})  & = \left( \fFunc^{\kap}(\kap_{t+1})+(1+\jFunc_{t+1}^{\inv}-\jFunc_{t+1}^{\kap})\right)\DeprFac\DiscFac
\end{aligned}\end{gathered}
```

which is the Euler equation for investment.

## Steady State

Now suppose that a steady state exists in which the capital stock is at its optimal level and is not adjusting, so costs of adjustment are zero: {math}`\jFunc_{t}=\jFunc_{t+1}=\jFunc^{\inv}_{t}=\jFunc^{\inv}_{t+1}=\jFunc^{\kap}_{t}=\jFunc^{\kap}_{t+1}=0`.

If {math}`\jFunc^{\inv}_{t} = \jFunc^{\inv}_{t+1} = \jFunc^{\kap}_{t+1}` then {eq}`eq:Entrep-iEuler` reduces to

```{math}
:label: eq:kSSimplicit

\begin{gathered}\begin{aligned}
 1 & = \overbrace{\DiscFac}^{=\Rfree^{-1}} \DeprFac\left[\fFunc^{\kap}(\Steady{k})+1\right]
\\ \Rfree & =  \DeprFac (1+\fFunc^{\kap}(\Steady{k}))
\end{aligned}\end{gathered}
```

so that the capital stock is equal to the value that causes its marginal product to match the interest factor, after compensating for depreciation.

## Phase Diagram Analysis

Another way to analyze this problem is in terms of the marginal value of capital, {math}`\vk_{t} \equiv \eFunc_{t}^{\kap}(\kap_{t})`.

Rewrite {eq}`eq:iEnvelope` as

```{math}
\begin{gathered}\begin{aligned}
  \vk_{t} & =  \fFunc^{\kap}(\kap_{t}) - \jFunc_{t}^{\kap}+\DiscFac \DeprFac (\vk_{t}+\vk_{t+1}-\vk_{t})
\\ & =  \fFunc^{\kap}(\kap_{t}) - \jFunc_{t}^{\kap}+\DiscFac \DeprFac (\vk_{t}+\Delta \vk_{t+1})
\\ (1-\DiscFac\DeprFac) \vk_{t} & =  \fFunc^{\kap}(\kap_{t}) - \jFunc_{t}^{\kap}+\Delta \vk_{t+1}
\\ \vk_{t} & =  \frac{\fFunc^{\kap}(\kap_{t}) - \jFunc_{t}^{\kap}+\Delta \vk_{t+1}}{(1-\DiscFac\DeprFac)}
\end{aligned}\end{gathered}
```

and the phase diagram is constructed using the {math}`\Delta \vk_{t+1} = 0` locus. In the vicinity of the steady state, we can assume {math}`\jFunc_{t}^{\kap} \approx 0` in which case the {math}`\Delta \vk_{t+1}=0` locus becomes

```{math}
:label: eq:lamNearSS

\begin{gathered}\begin{aligned}
 \vk_{t} & =  \frac{\fFunc^{\kap}(\kap_{t})}{(1-\DiscFac\DeprFac)}
\end{aligned}\end{gathered}
```

which implies (since {math}`\fFunc^{\kap}(\kap_{t})` is downward sloping in {math}`\kap_{t}`) that the {math}`\Delta \vk_{t}=0` locus (that is, the {math}`\vk_{t}(\kap_{t})` function that corresponds to {math}`\Delta \vk_{t}=0`) is downward sloping.

The phase diagram is depicted in {numref}`fig:Entrep-lPhaseDiag`.

:::{figure} /content/figures/EntrepreneurPF/lPhaseDiag.png
:name: fig:Entrep-lPhaseDiag
:width: 80%

Phase diagram showing the {math}`\Delta \vk=0` and {math}`\Delta \kap=0` loci.
:::

The steady state of the model will be the point at which {math}`\kap_{t+1}=\kap_{t}=\Steady{\kap}`, implying from {eq}`eq:kAccum` a steady-state investment rate of

```{math}
:label: eq:iSS

\begin{gathered}\begin{aligned}
  \Steady{\kap} & =  (\Steady{\kap}+\Steady{i})\DeprFac
\\ \Steady{i} & =  (1-\DeprFac)\Steady{\kap}/\DeprFac = (\deprRte/\DeprFac) \Steady{\kap}
\end{aligned}\end{gathered}
```

and solving {eq}`eq:kSSimplicit` for {math}`\fFunc^{\kap}(\Steady{k})`

```{math}
\begin{gathered}\begin{aligned}
 \left(\frac{(1 - \DiscFac\DeprFac)}{\DiscFac \DeprFac}\right) & =   \fFunc^{\kap}(\Steady{k})
\end{aligned}\end{gathered}
```

which can be substituted into {eq}`eq:lamNearSS` to obtain the steady-state value of {math}`\vk`:

```{math}
\begin{gathered}\begin{aligned}
\Steady{\vk} & =   \left(\frac{\Rfree}{\DeprFac}\right) .
\end{aligned}\end{gathered}
```

## The Entrepreneur's Problem

We now wish to modify the problem in two ways. First, we have been assuming that the firm has only physical capital, and no financial assets. Second, we have been assuming that the manager running the firm only cares about the PDV of profits; suppose instead we want to assume that the firm is a small business run by an entrepreneur who must live off the dividends of the firm, and thus they are maximizing the discounted sum of utility from dividends {math}`\uFunc(\cNrm_t)` rather than just the level of discounted profits. (Note that we designate dividends by {math}`\cNrm_{t}`; dividends were not explicitly chosen in the {math}`\qMrg`-model version of the problem, because the Modigliani-Miller theorem says that the firm's value is unaffected by its dividend policy).

We call the maximizer running this firm the "entrepreneur." The entrepreneur's level of monetary assets {math}`m_{t}` evolves according to

```{math}
\begin{gathered}\begin{aligned}
  m_{t+1} & =  f_{t+1}+\left(m_{t}-\inv_{t}-\jFunc_{t}-\cNrm_{t}\right)\Rfree.
\end{aligned}\end{gathered}
```

That is, next period the firm's money is next period's profits plus the return factor on the money at the beginning of this period, minus this period's investment and associated adjustment costs, minus dividends paid out (which, having been paid out, are no longer part of the firm's money).

The entrepreneur's Bellman equation can now be written

```{math}
\begin{gathered}\begin{aligned}
  \vFunc_{t}(\kap_{t},m_{t}) & =  \max_{\{\inv_{t},\cNrm_{t}\}}~~\uFunc(\cNrm_{t}) +\DiscFac \vFunc_{t+1}(\kap_{t+1},m_{t+1})
\end{aligned}\end{gathered}
```

**Derivation:** Value is simply the discounted sum of utility from future dividends:

```{math}
\begin{gathered}\begin{aligned}
  \vFunc_{t}(\kap_{t},m_{t}) & =  \max_{\{i,c\}_{t}^{\infty}} \sum_{n=0}^{\infty} \DiscFac^{n} \uFunc(\cNrm_{t+n})
\\ & =  \max_{\{i,c\}_{t}^{\infty}} \left(\uFunc(\cNrm_{t})+\DiscFac\sum_{n=0}^{\infty} \DiscFac^{n} \uFunc(\cNrm_{t+1+n})\right)
\\ & =  \max_{\{\inv_{t},\cNrm_{t}\}}~~\uFunc(\cNrm_{t})+\DiscFac \vFunc_{t+1}(\kap_{t+1},m_{t+1}).
\end{aligned}\end{gathered}
```

Assume that {math}`\fFunc` and {math}`\jFunc` do not depend directly on {math}`m_{t}`. That is, their partial derivatives with respect to {math}`m_{t}` are zero.

## Euler Equation for Dividends

Then we will have

(Here {math}`\cNrm_{t}` is the firm's dividend payout, so {math}`\uP(\cNrm_{t})` is the marginal utility of a dividend dollar.)

FOC wrt {math}`\cNrm_{t}`:

```{math}
\begin{gathered}\begin{aligned}
\uP(\cNrm_{t}) & =  \Rfree\DiscFac \vNum^{m}_{t+1}
\end{aligned}\end{gathered}
```

Envelope wrt {math}`m_{t}`:

```{math}
\begin{gathered}\begin{aligned}
  \vNum_{t}^{m} & =  \Rfree\DiscFac \vNum_{t+1}^{m}
\end{aligned}\end{gathered}
```

and combining the FOC with the Envelope theorem we get the usual

```{math}
\begin{gathered}\begin{aligned}
  \vNum^{m}_{t} & =  \Rfree \DiscFac \vNum^{m}_{t+1}
\\ & =  \uP(\cNrm_{t})
\\ & =  \Rfree\DiscFac \uP(\cNrm_{t+1})
\\ & =  \uP(\cNrm_{t+1})
\end{aligned}\end{gathered}
```

where the last line follows because we have assumed {math}`\Rfree\DiscFac=1`.

## Alternative Formulation

Now note that the value function can be rewritten as

```{math}
:label: eq:vOfmtp1

\begin{gathered}\begin{aligned}
  \vFunc_{t}(\kap_{t},m_{t}) & =  \max_{\{\inv_{t},m_{t+1}\}}~~\uFunc((f_{t+1}-m_{t+1})/\Rfree+m_{t}-\inv_{t}-\jFunc_{t}) +\DiscFac \vFunc_{t+1}(\kap_{t+1},m_{t+1})
\end{aligned}\end{gathered}
```

This holds because maximizing with respect to {math}`m_{t+1}` (subject to the accumulation equation) is equivalent to maximizing with respect to the components of {math}`m_{t+1}`.

## Investment FOC for Entrepreneur

For the version in {eq}`eq:vOfmtp1` the FOC with respect to {math}`\inv_{t}` is

```{math}
:label: eq:iFOCGen

\begin{gathered}\begin{aligned}
  \uP(\cNrm_{t})((1+\jFunc_{t}^{\inv})-\fFunc_{t+1}^{\kap}\DeprFac/\Rfree)& =  \DeprFac\DiscFac \vNum_{t+1}^{\kap}
\end{aligned}\end{gathered}
```

**Derivation:** This holds because the derivative of the RHS of {eq}`eq:vOfmtp1` with respect to {math}`\inv_{t}` is

```{math}
\begin{gathered}\begin{aligned}
  \uP(\cNrm_{t})\left(\left(\frac{\partial f_{t+1}}{\partial \kap_{t+1}}\frac{\partial \kap_{t+1}}{\partial \inv_{t}}\right)/\Rfree-\frac{\partial \inv_{t}}{\partial \inv_{t}}-\frac{\partial \jFunc_{t}}{\partial \inv_{t}}\right)+\DiscFac\left(\frac{\partial \kap_{t+1}}{\partial \inv_{t}}\right)\vFunc^{\kap}_{t+1}(\kap_{t+1},m_{t+1})
\end{aligned}\end{gathered}
```

(remember that {math}`m_{t+1}` is a control variable and thus its derivative with respect to investment is zero) so the FOC translates to

```{math}
\begin{gathered}\begin{aligned}
  \uP(\cNrm_{t})(\fFunc_{t+1}^{\kap}\DeprFac/\Rfree-1-\jFunc_{t}^{\inv})+\DiscFac\DeprFac \vNum_{t+1}^{\kap}&=0
\end{aligned}\end{gathered}
```

which reduces to {eq}`eq:iFOCGen`.

## Envelope Theorem for Capital

Now we can use the envelope theorem with respect to {math}`\kap_{t}` to show that

```{math}
:label: eq:kEnvelopeGen

\begin{gathered}\begin{aligned}
  \vNum_{t}^{\kap} & =  \uP(\cNrm_t)(\fFunc_{t+1}^{\kap}\DeprFac/\Rfree-\jFunc_{t}^{\kap})+\DiscFac \DeprFac \vNum_{t+1}^{\kap}
\end{aligned}\end{gathered}
```

This can be seen by directly taking the derivative of the RHS of {eq}`eq:vOfmtp1` with respect to {math}`\kap_{t}`:

```{math}
\begin{gathered}\begin{aligned}
  \uP(\cNrm_{t})\left(\left(\frac{\partial f_{t+1}}{\partial \kap_{t+1}}\frac{\partial \kap_{t+1}}{\partial \kap_{t}}\right)/\Rfree-\frac{\partial \jFunc_{t}}{\partial \kap_{t}}\right)+ \DiscFac \left(\frac{\partial \kap_{t+1}}{\partial \kap_{t}}\right) \vNum_{t+1}^{\kap}
\end{aligned}\end{gathered}
```

and noting that the Envelope theorem tells us the derivatives with respect to the controls {math}`m_{t+1}` and {math}`\inv_{t}` are zero while {math}`\partial \kap_{t+1}/\partial \kap_{t} = \DeprFac`.

## Euler Equation for Investment (Entrepreneur)

Now we can combine {eq}`eq:iFOCGen` and {eq}`eq:kEnvelopeGen` to derive the Euler equation for investment

```{math}
:label: eq:iEulerGen

\begin{gathered}\begin{aligned}
   (1+\jFunc_{t}^{\inv}) & = \DeprFac\DiscFac \left[ \fFunc^{\kap}(\kap_{t+1})+(1+\jFunc_{t+1}^{\inv}-\jFunc_{t+1}^{\kap})\right]
.
\end{aligned}\end{gathered}
```

**Derivation:** To see this, start with the Envelope theorem and substitute from {eq}`eq:iFOCGen`,

```{math}
:label: eq:vkEqup

\begin{gathered}\begin{aligned}
  \vNum_{t}^{\kap} & =  \uP(\cNrm_{t})(\fFunc_{t+1}^{\kap}\DeprFac/\Rfree-\jFunc_{t}^{\kap})+\overbrace{\DeprFac \DiscFac \vNum_{t+1}^{\kap}}^{= \uP(\cNrm_{t})((1+\jFunc_{t}^{\inv})-\fFunc_{t+1}^{\kap}\DeprFac /\Rfree)}
\\ & =  \uP(\cNrm_{t})(\fFunc_{t+1}^{\kap}\DeprFac/\Rfree-\jFunc_{t}^{\kap})+\uP(\cNrm_{t})((1+\jFunc_{t}^{\inv})-\fFunc_{t+1}^{\kap}\DeprFac /\Rfree)
\\ & =  \uP(\cNrm_{t})\left(1+\jFunc_{t}^{\inv}-\jFunc_{t}^{\kap}\right)
\end{aligned}\end{gathered}
```

which means that we can rewrite {eq}`eq:iFOCGen` substituting the rolled-forward version:

```{math}
\begin{gathered}\begin{aligned}
  \uP(\cNrm_{t})((1+\jFunc_{t}^{\inv})-\fFunc_{t+1}^{\kap}\DeprFac/\Rfree)& =  \DeprFac\DiscFac \vNum_{t+1}^{\kap}
\\  & =  \DeprFac\DiscFac \uP(\cNrm_{t+1})\left(1+\jFunc_{t+1}^{\inv}-\jFunc_{t+1}^{\kap}\right)
\\   (1+\jFunc_{t}^{\inv}) & = \DeprFac\DiscFac \left[ \fFunc^{\kap}(\kap_{t+1})+(1+\jFunc_{t+1}^{\inv}-\jFunc_{t+1}^{\kap})\right]
\end{aligned}\end{gathered}
```

where the last line follows because with {math}`\Rfree\DiscFac=1` we know that {math}`\cNrm_{t+1}=\cNrm_{t}` implying {math}`\uP(\cNrm_{t+1})=\uP(\cNrm_{t})`.

## Observational Equivalence

Since behavior (for either a firm manager or a consumer) is determined by Euler equations, and the Euler equations for both consumption and investment are identical in this model to the Euler equations for the standard models, there is no observable consequence for investment of the fact that the firm is being run by a utility maximizer, and there is no observable consequence for consumption of the fact that the consumer owns a business enterprise with costly capital adjustment.

## Impulse Responses: Monetary Shock

Now consider a firm of this kind that happens to have arrived in period {math}`t` with positive monetary assets {math}`m_{t}>0` and with capital equal to the steady-state target value {math}`\kap_{t}=\Steady{k}`.

Suppose that a thief steals all the firm's monetary assets.

The consequences for the firm are depicted in {numref}`fig:mlossIRF`.

:::{figure} /content/figures/EntrepreneurPF/mlossIRF.png
:name: fig:mlossIRF
:width: 80%

Impulse response to a negative shock to {math}`m_t` (monetary assets stolen).
:::

Dividends follow a random walk. Thus, there is a one-time downward adjustment to the level of dividends to reflect the stolen money. Thereafter dividends are constant, as are monetary assets (which are constant at zero forever).

The theft of the money has no effect on investment or the capital stock, because the firm's investment decisions are made on the basis of whether they are profitable and the theft of the money has no effect on the profitability of investments.

## Impulse Responses: Capital Shock

Now consider another kind of shock: The firm's main building gets hit by a meteor, destroying some of the firm's capital stock.

The results are depicted in {numref}`fig:klossIRF`.

:::{figure} /content/figures/EntrepreneurPF/klossIRF.png
:name: fig:klossIRF
:width: 80%

Impulse response to a negative shock to {math}`k_t` (capital destroyed by meteor).
:::

Again, because dividends follow a random walk, what the firm's managers do is to assess the effect of the meteor shock on the firm's total value and they adjust the level of dividends downward immediately to the sustainable new level of dividends. Thereafter there is no change in the level of dividends.

Investment is more complicated. The firm's capital stock is obviously reduced below its steady-state value by the meteor, so there must be a period of high investment expenditures to bring capital back toward its steady state. However, the firm started out with monetary assets of zero. Therefore the high initial investment expenditures will be paid for by borrowing, driving the firm's monetary assets to a permanent negative value (the firm goes into debt to pay for its rebuilding). Gradually over time the capital stock is rebuilt back to its target level, and investment expenditures return to zero (or the level consistent with replacing depreciated capital).

## Numerical Solution

The solution code uses the following definitions for the production and adjustment cost functions:

:::{margin}
The cost-of-adjustment function differs slightly from the [marginal q model](#sec:qModel)'s because depreciation is timed differently in {eq}`eq:kAccum`. The two coincide in the continuous-time limit; this form is more transparent in discrete-time code.
:::

```{math}
:label: eq:fjFuncs

\begin{gathered}\begin{aligned}
\fFunc(k,\labor)&= \PtyAgg k^\kapShare \labor^{1-\kapShare} \\
\jFunc(i,\kap)&=\frac{\AdjCostPar k}{2}\left(\frac{i}{k}-\frac{\deprRte}{\DeprFac}\right)^2
\end{aligned}\end{gathered}
```

where {math}`\PtyAgg` is the firm's productivity and {math}`\labor` is the labor supplied by the entrepreneur (assumed equal to 1).

:::{margin}
The code also includes the parameters {math}`\kapPriceNet` and {math}`\taxFree` (respectively the investment cost after the Investment Tax Credit and the untaxed portion of earnings) in order to study the impact of tax policies. Both parameters are however assumed equal to 1 and thus the equations in the code are equivalent to the simpler ones described in this section.
:::

The policy functions are obtained using the method of *reverse shooting*, which is based on recovering for a given {math}`k_{t+1}` and {math}`\eFunc_{t+1}(k_{t+1})` the values of {math}`k_t`, {math}`i_t` and {math}`\eFunc_{t}(k_{t})` consistent with the first order conditions and transition equations.

The reverse-shooting equation for capital comes from a combination of the dynamic budget constraint and the Euler equation. For convenience defining

```{math}
\begin{gathered}\begin{aligned}
  z_t& \equiv k_{t+1}/\DeprFac
\end{aligned}\end{gathered}
```

so that

```{math}
:label: eq:izk

\begin{gathered}\begin{aligned}
  i_{t} = z_{t}-k_{t},
\end{aligned}\end{gathered}
```

we can rewrite the investment Euler equation as

```{math}
\begin{gathered}\begin{aligned}
 (1+\jFunc_{t}^{i}) & = \DeprFac\DiscFac \left( \fFunc^{k}(k_{t+1})+(1+\jFunc_{t+1}^{i}-\jFunc_{t+1}^{k})\right)\\
 \left(1+\AdjCostPar\left(\frac{\overbrace{i_t}^{z_{t}-k_{t}}}{k_t}-\frac{\deprRte}{\DeprFac}\right)\right) & = \DeprFac\DiscFac \left( \fFunc^{k}(k_{t+1})+(1+\jFunc_{t+1}^{i}-\jFunc_{t+1}^{k})\right)
\end{aligned}\end{gathered}
```

so that

```{math}
\begin{gathered}\begin{aligned}
\frac{z_t}{k_t}-1 & =\DeprFac\DiscFac\left( \fFunc^{k}(k_{t+1})+(1+\jFunc_{t+1}^{i}-\jFunc_{t+1}^{k})\right)/\AdjCostPar-1/\AdjCostPar+\deprRte/\DeprFac\\
k_t&=\frac{z_t}{\DeprFac\DiscFac\left( \fFunc^{k}(k_{t+1})+(1+\jFunc_{t+1}^{i}-\jFunc_{t+1}^{k})\right)/\AdjCostPar-1/\AdjCostPar+\deprRte/\DeprFac+1}.
\end{aligned}\end{gathered}
```

With the values of {math}`i_{t}` and {math}`j_{t}` obtained from these reverse-shooting equations, the reverse-shooting equation for value is very simple: It is the Bellman equation

```{math}
\begin{gathered}\begin{aligned}
  \eFunc_{t}(k_{t})&=f_{t}-i_{t}-j_{t}+\eFunc_{t+1}(k_{t+1})/\Rfree,
\end{aligned}\end{gathered}
```

where note that {math}`f_{t}` and {math}`i_{t}-j_{t}` are direct functions of {math}`k_{t}` and {math}`i_{t}` which we have already computed.

The steady-state level of capital can be obtained from {eq}`eq:kSSimplicit`:

```{math}
:label: eq:Entrep-kSS

\begin{gathered}\begin{aligned}
 \Rfree/\DeprFac -1 & =   \fFunc^{k}(\Steady{k})
\\ \frac{1}{\kapShare} \left(\Rfree/\DeprFac -1\right) & =   \Steady{k}^{\kapShare-1}
\\ \left(\frac{1}{\kapShare} \left(\Rfree/\DeprFac -1\right)\right)^{1/(\kapShare-1)} & =   \Steady{k}
\end{aligned}\end{gathered}
```

while the steady-state value of {math}`\vk` comes from substituting {math}`\Steady{\kap}` into {eq}`eq:lamNearSS`. Steady-state value is straightforward to compute, given that in the steady state the capital stock and amount of investment are constant:

```{math}
\begin{gathered}\begin{aligned}
  \eFunc(\Steady{\kap}) & =  \sum_{n=0}^{\infty} (\fFunc(\Steady{\kap})-\Steady{i})\DiscFac^{n}
\\ & =  (\Rfree/\rfree)(\fFunc(\Steady{\kap}) - \Steady{i}).
\end{aligned}\end{gathered}
```

The reverse shooting routine starts its backwards iterations from a {math}`k_{\hat{t}}` level very close to the steady state of the model. The accuracy of the solution is improved if we approximate {math}`i_{\hat{t}}` with a first order Taylor expansion using the derivative of investment at the steady state:

```{math}
\begin{gathered}\begin{aligned}
    i_{\hat{t}}&=\Steady{i}+\Steady{i}^k\epsilon
\end{aligned}\end{gathered}
```

where the {math}`\Steady{~}` identifies variables at the steady state and {math}`\epsilon` is the deviation from the steady state. {math}`\Steady{i}^k` is computed by differentiating the Euler equation with respect to {math}`\kap`:

```{math}
\begin{gathered}\begin{aligned}
    (j^{ii}_t i^k_t+j^{ik}_t) = \DeprFac\DiscFac\left(f^{kk}_{\hat{t}}\DeprFac(1+i^k_t)+(\jFunc^{ik}_{\hat{t}}\DeprFac(1+i^k_t)+\jFunc^{ii}_{\hat{t}}i^k_{\hat{t}}
-\jFunc^{kk}_{\hat{t}}\DeprFac(1+i^k_t)-\jFunc^{ki}_{\hat{t}}i^k_{\hat{t}})\right)
\end{aligned}\end{gathered}
```

which at the steady-state where {math}`i^{k}_{\hat{t}}=i^{k}_{t}=\Steady{i}^{k}` becomes:

```{math}
:label: eq:iEulerSS

\begin{gathered}\begin{aligned}
    (j^{ii}_t \Steady{i}^k+j^{ik}_t)=\DeprFac\DiscFac\left(f^{kk}_{\hat{t}}\DeprFac(1+\Steady{i}^k)+(\jFunc^{ik}_{\hat{t}}\DeprFac(1+\Steady{i}^k)+\jFunc^{ii}_{\hat{t}}\Steady{i}^k-\jFunc^{kk}_{\hat{t}}\DeprFac(1+\Steady{i}^k)
    -\jFunc^{ki}_{\hat{t}}\Steady{i}^k)\right)
\end{aligned}\end{gathered}
```

and given any particular set of parameter values {math}`\Steady{i}^k` can be found using standard numerical rootfinding methods.

Finally since the problem is solved under perfect foresight the entrepreneur's consumption function is simply:

```{math}
\begin{gathered}\begin{aligned}
    \cNrm_t=\left(\frac{\Rfree-(\Rfree\DiscFac)^{1/\CRRA}}{\Rfree}\right)(m_t+\eFunc_{t}(k_{t})-f_t)
\end{aligned}\end{gathered}
```

because this corresponds to the solution to a perfect foresight consumption problem in which the consumer has monetary resources {math}`m_{t}` and net nonmonetary financial resources {math}`\eFunc_{t}(k_{t})-f_t` (see the [perfect foresight CRRA](#sec:PerfForesightCRRA) section).
