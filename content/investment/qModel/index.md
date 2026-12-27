(sec:qModel)=
# The Abel-Hayashi Marginal q Model

This section presents a discrete-time version of the Abel-Hayashi marginal {math}`\qMrg` model of investment {cite:p}`abel:q,hayashi:q`.

The chapter's [notebook](qModel.ipynb) solves the model exactly, without the approximations used below, draws the chapter's figures, and redraws them with sliders; run it in your browser with nothing to install, in [JupyterLite](https://intertemporal-choice.github.io/lite/notebooks/index.html?path=qModel.ipynb), or open it in [Colab](https://colab.research.google.com/github/intertemporal-choice/intertemporal-choice.github.io/blob/main/content/investment/qModel/qModel.ipynb) or [Binder](https://mybinder.org/v2/gh/intertemporal-choice/intertemporal-choice.github.io/main?labpath=content/investment/qModel/qModel.ipynb).

(Definitions)=
## Definitions

To simplify some algebra, we assume that a unit of investment purchased in period {math}`t` does not become productive until {math}`t+1`; the cost at {math}`t` reflects the present discounted value of the period-{math}`t+1` price of capital.

:::{margin}
This simplifies the discrete-time algebra. Continuous time is simpler to present, but hard to map into a transparent computational solution like the chapter's notebook.
:::

Adjustment costs are priced the same way. We repeatedly make approximations motivated by results from the continuous-time model; the key approximation will be the usual calculus result that if {math}`\epsilon` and {math}`\gamma` are "small" then {math}`\epsilon\gamma` can be approximated by zero. (We will call this fact [SmallSmallZero](#fact:smallsmallzero) in the MathFactsList.)

| Symbol | | Definition |
| --- | --- | --- |
| {math}`\kNrm_{t}` | - | Firm's capital stock at the beginning of period {math}`t` |
| {math}`\prodFunc(\kNrm)` | - | Gross output excluding investment and adjustment costs |
| {math}`\taxRte` | - | Tax rate on corporate earnings |
| {math}`\taxFree` | - | {math}`1-\taxRte` = Portion of earnings remaining after corporate tax |
| {math}`\revNet_{t} = \prodFunc(\kNrm_{t})\taxFree` | - | After tax revenues |
| {math}`\iNrm_{t}` | - | Investment in period {math}`t` (affects capital stock in period {math}`t+1`) |
| {math}`\jNrm_{t} = \jFunc(\iNrm_{t},\kNrm_{t})` | - | AdJustment costs incurred in period {math}`t`; smooth and convex |
| {math}`\DiscFac=\Rfree^{-1}` | - | Discount factor for future profits (inverse of interest factor) |
| {math}`\itcRte` | - | Investment tax credit (ITC) |
| {math}`1-\itcRte` | - | Cost of investment after ITC |

:::{margin}
To avoid arbitrage opportunities, assume that if you claimed an investment tax credit on a unit of investment in period {math}`t`, then if you resell the portion that remains after depreciation in a future period, you must repay the ITC corresponding to the remaining capital. Actual tax treatment of depreciation is too complicated to be worth incorporating into the model; these assumptions capture the core of it.

We neglect tax depreciation because, as shown in the [Hall-Jorgenson](#HallJorgensonTaxes) section, it matters only through the after-tax price of capital: deductions worth {math}`\deprAllow` per dollar of investment work exactly like an investment tax credit at the rate {math}`{\taxRte} \deprAllow`, for a given tax rate. So the ITC here can be read as including them, and including tax depreciation separately would add complication without adding any fundamental insights to the analysis. See {cite:t}`hsITC` for elaboration.
:::

The price of one unit of investment is {math}`\kapPrice_{t}`: what the firm pays for a new unit of capital (a machine, say), a price it takes as given. It is not the firm's share price, which is the value of a unit of capital once it is inside the firm, {math}`\vk` below. The effective after-tax price of one unit of investment is then {math}`\kapPriceNet_{t}=(1-\itcRte) \kapPrice_{t}`. (In the special case of a constant price {math}`\kapPrice_{t}=1`, this collapses to {math}`1-\itcRte`.)

| Symbol | | Definition |
| --- | --- | --- |
| {math}`\invSpendNet_{t} = (\iNrm_{t}+\jNrm_{t})\kapPriceNet_{t+1}\DiscFac` | - | Total after-tax period-{math}`t` spending on investment |
| {math}`\deprRte` | - | Depreciation rate |
| {math}`\DeprFac` | - | Depreciation factor {math}`=(1-\deprRte)` |
| {math}`\AdjCostPar` | - | Adjustment cost parameter |

(The-Problem)=
## The Problem

Firms maximize the net profits payable to shareholders, definable as the present discounted value of after-tax revenues after subtracting off costs of investment:

```{math}
\begin{aligned}
\eFunc_{t}(\kNrm_{t}) & = \max_{\{\iNrm\}_{t}^{\infty}}~\Ex_{t}\left[\sum_{n=0}^{\infty} \DiscFac^{n} \left(\revNet_{t+n}-\invSpendNet_{t+n}\right)\right].
\end{aligned}
```

Next period's capital is what remains of this period's capital after depreciation, plus current investment:

```{math}
\begin{aligned}
\kNrm_{t+1} & = \kNrm_{t}\DeprFac+\iNrm_{t}.
\end{aligned}
```

If capital markets are efficient, {math}`\eFunc_{t}(\kNrm_{t})` will also be the stock market value ("**e**quity" is the mnemonic) of the profit-maximizing firm because it is precisely the amount that a rational investor will be willing to pay if they care only about discounted after-tax income derived from owning (a share of) the firm.

We can simplify by thinking about the firm's shareholders as the suppliers of physical capital, not just financial capital. In this interpretation, {math}`\kNrm` represents not just the value of the physical machinery owned by the firm, but also the number of shares of stock outstanding in the firm. We can think of the firm in this way if we suppose that every time the firm purchases new physical capital, it does so by issuing new shares at a price equal to the marginal valuation of the firm's capital stock, purchasing the unit of capital at the price given by the after-tax cost of that capital (and after paying any associated adjustment costs).

:::{margin}
This leads to some subtlety in thinking about what happens to the firm's share price when an ITC is introduced; we discuss this briefly below.
:::

The Bellman equation for the firm's value can be derived from

```{math}
:label: eq:nudef

\begin{aligned}
\eFunc_{t}(\kNrm_{t}) & = \max_{\iNrm_{t}}~ \revNet_{t}-\invSpendNet_{t}+\DiscFac \Ex_{t}\left[\max_{\{\iNrm\}_{t+1}^{\infty}}\sum_{n=0}^{\infty} \DiscFac^{n} \left(\revNet_{t+1+n}-\invSpendNet_{t+1+n}\right)\right] \\
& = \max_{\iNrm_{t}}~ \revNet_{t}-\invSpendNet_{t}+\DiscFac \Ex_{t}[\eFunc_{t+1}(\kNrm_{t}\DeprFac + \iNrm_{t})]
\end{aligned}
```

which is equivalent to

```{math}
:label: eq:nuequiv

\begin{aligned}
\eFunc_{t}(\kNrm_{t}) & = \max_{\kNrm_{t+1}} \left\{ \revNet_{t}-(\overbrace{\kNrm_{t+1}-\kNrm_{t}\DeprFac}^{=\iNrm_{t}}+\overbrace{\jFunc(\kNrm_{t+1}-\kNrm_{t}\DeprFac,\kNrm_{t})}^{\text{costs of adjustment}})\kapPriceNet_{t+1}\DiscFac+\DiscFac \Ex_{t}[\eFunc_{t+1}(\kNrm_{t+1})]\right\}
\end{aligned}
```

and defining {math}`\jFunc_{t}^{\iNrm}=\jFunc^{\iNrm}(\iNrm_{t},\kNrm_{t})` as the derivative of adjustment costs with respect to the level of investment, the first order condition for optimization with respect to {math}`\kNrm_{t+1}` (or, equivalently, {math}`\iNrm_{t}`) is

:::{margin}
We implicitly assume in the following derivations that the structure of the {math}`\jFunc` function is appropriate to our needs; later we will define a specific {math}`\jFunc` that will always work, but here we want to leave the structure of the function general.
:::

```{math}
:label: eq:qMod-iFOC

\begin{aligned}
(1+\jFunc_{t}^{\iNrm})\kapPriceNet_{t+1}\DiscFac & = \DiscFac \Ex_{t}[\eFunc_{t+1}^{\kNrm}(\kNrm_{t+1})].
\end{aligned}
```

Thus: The PDV of the marginal cost (after tax, including adjustment costs) of an additional unit of investment should match the discounted expected marginal value of the resulting extra capital. (Recall that investment performed today {math}`\iNrm_{t}` is paid for tomorrow at price {math}`\kapPriceNet_{t+1}` so today's cost is {math}`\kapPriceNet_{t+1}\DiscFac`.)

Recalling that {math}`\revNet_{t} = \taxFree\prodFunc(\kNrm_{t})`, the [Envelope theorem](#sec:Envelope) applied to {eq}`eq:nuequiv` gives

```{math}
:label: eq:qMod-envelope

\begin{aligned}
\eFunc_{t}^{\kNrm}(\kNrm_{t}) & = \taxFree\prodFunc^{\kNrm}(\kNrm_{t}) + ((1 + \jFunc_{t}^{\iNrm})\DeprFac-\jFunc_{t}^{\kNrm})\kapPriceNet_{t+1}\DiscFac
\end{aligned}
```

and equivalently for period {math}`t+1` so that {eq}`eq:qMod-iFOC` can be rewritten as the Euler equation for investment,

```{math}
:label: eq:qMod-iEuler

\begin{aligned}
(1+\jFunc_{t}^{\iNrm})\kapPriceNet_{t+1} & = \Ex_{t}[\taxFree\prodFunc^{\kNrm}(\kNrm_{t+1}) +( \DeprFac + \jFunc_{t+1}^{\iNrm}-\deprRte \jFunc_{t+1}^{\iNrm} -\jFunc_{t+1}^{\kNrm})\kapPriceNet_{t+2}\DiscFac].
\end{aligned}
```

It will be useful to define the *net investment ratio* as the Greek letter {math}`\netInvRte` (the absence of a dot distinguishes {math}`\netInvRte` from the level of investment {math}`\iNrm`),

```{math}
:label: eq:iotaDef

\begin{aligned}
\netInvRte_{t} & = (\iNrm_{t}/\kNrm_{t} - \deprRte)
\end{aligned}
```

which measures how much investment differs from the proportion {math}`\deprRte` necessary to maintain the capital stock unchanged. It has derivatives

```{math}
:label: eq:iotai

\begin{aligned}
\netInvRte_{t}^{\iNrm} & = (1/\kNrm_{t}) \\
\netInvRte_{t}^{\kNrm} & = - (\iNrm_{t}/\kNrm_{t})/\kNrm_{t} \\
& = - (\netInvRte_{t}+\deprRte)/\kNrm_{t}.
\end{aligned}
```

We now specify a convex (quadratic) adjustment cost function centered around the depreciation rate {math}`\deprRte`. The rationale for this centering is that when {math}`\iNrm_{t} = \deprRte \kNrm_{t}` (investment exactly replaces depreciated capital), the firm is simply maintaining its existing capital stock and incurs no adjustment costs. Adjustment costs arise only when the firm deviates from this "replacement investment" benchmark:

```{math}
\begin{aligned}
\jFunc(\iNrm_{t},\kNrm_{t}) & = (\kNrm_{t}/2) \left(\frac{\iNrm_{t}-\deprRte \kNrm_{t}}{\kNrm_{t}}\right)^{2}\AdjCostPar \\
& = (\kNrm_{t}/2) \netInvRte_{t}^{2}\AdjCostPar
\end{aligned}
```

with derivatives (using {eq}`eq:iotai` to simplify)

```{math}
:label: eq:jk

\begin{aligned}
\jFunc^{\iNrm} & = \kNrm \netInvRte\AdjCostPar\netInvRte^{\iNrm} = \netInvRte\AdjCostPar \\
\jFunc^{\kNrm} & = \left(\netInvRte^{2}/2 - \kNrm \netInvRte(\netInvRte+\deprRte)/\kNrm\right)\AdjCostPar = \left(\netInvRte^{2}/2 - \netInvRte(\netInvRte+\deprRte)\right)\AdjCostPar = -\left(\netInvRte^{2}/2 + \netInvRte \deprRte\right)\AdjCostPar \\
\jFunc^{\iNrm} - \deprRte \jFunc^{\iNrm} - \jFunc^{\kNrm} & = \left(\netInvRte - \deprRte \netInvRte + \left(\netInvRte^{2}/2 + \netInvRte \deprRte\right)\right)\AdjCostPar = \left(\netInvRte + \netInvRte^2/2\right)\AdjCostPar \\
& = \jFunc^{\iNrm}+(\AdjCostPar/2)\netInvRte^{2}
\end{aligned}
```

so the Euler equation for investment {eq}`eq:qMod-iEuler` can be written

```{math}
:label: eq:iEuler2

\begin{aligned}
(1+\jFunc_{t}^{\iNrm})\kapPriceNet_{t+1} & = \Ex_{t}[\taxFree\prodFunc^{\kNrm}(\kNrm_{t+1}) +( \DeprFac + \jFunc_{t+1}^{\iNrm}+(\AdjCostPar/2)\netInvRte^{2}_{t+1})\kapPriceNet_{t+2}\DiscFac].
\end{aligned}
```

To begin interpreting this equation, consider first the case where the costs of adjustment are zero, {math}`\AdjCostPar = 0`. In this case {math}`\jFunc^{\iNrm}=\jFunc^{\kNrm}=0` and the Euler equation reduces to

```{math}
\begin{aligned}
\kapPriceNet_{t+1} & = \Ex_{t}[\taxFree\prodFunc^{\kNrm}(\kNrm_{t+1}) + \DeprFac \kapPriceNet_{t+2}\DiscFac].
\end{aligned}
```

Simplifying further, suppose that capital prices are constant at {math}`\kapPrice_{t}=1` and the ITC is unchanging so that the after-tax price of capital is constant at {math}`\kapPriceNet`. Then since {math}`1+\rfree+\deprRte \approx 1/\DiscFac \DeprFac`, the equation becomes

```{math}
:label: eq:qMod-KSS

\begin{aligned}
\kapPriceNet & = \Ex_{t}[\taxFree\prodFunc^{\kNrm}(\kNrm_{t+1})] + \kapPriceNet\DiscFac \DeprFac \\
(\rfree+\deprRte)\kapPriceNet & \approx \Ex_{t}[\taxFree\prodFunc^{\kNrm}(\kNrm_{t+1})].
\end{aligned}
```

This says that the cost of buying one unit of capital, {math}`\kapPriceNet`, is equal to the opportunity cost in lost interest plus the value lost to depreciation, {math}`(\rfree+\deprRte)`, which must match the (after-tax) payoff from ownership of that capital. This corresponds exactly to the formula for the equilibrium cost of capital in the [Hall-Jorgenson](#sec:HallJorgenson) model: In the presence of an investment tax credit at rate {math}`\itcRte`, the after-tax price of capital is {math}`\kapPriceNet=1-\itcRte`, and the firm will adjust its holdings of capital to the point where

```{math}
\begin{aligned}
(1-\itcRte)(\rfree+\deprRte)/\taxFree & = \prodFunc^{\kNrm}(\kNrm).
\end{aligned}
```

Now define {math}`\vk_{t} \equiv \eFunc_{t}^{\kNrm}` as the marginal value to the firm of ownership of one more unit of capital at the beginning of period {math}`t`; using this definition and the first order condition {eq}`eq:qMod-iFOC`, the envelope condition {eq}`eq:qMod-envelope` can be written

```{math}
:label: eq:lambdadyn

\begin{aligned}
\vk_{t} & = \taxFree\prodFunc^{\kNrm}(\kNrm_{t})- \jFunc_{t}^{\kNrm}\kapPriceNet_{t+1}\DiscFac+\DiscFac \DeprFac \Ex_{t}[\vk_{t+1}] \\
& \approx \taxFree\prodFunc^{\kNrm}(\kNrm_{t})- \jFunc_{t}^{\kNrm}\kapPriceNet_{t+1}\DiscFac+(1-\deprRte-\rfree) \Ex_{t}[\vk_{t}+\vk_{t+1}-\vk_{t}] \\
& = \taxFree\prodFunc^{\kNrm}(\kNrm_{t})- \jFunc_{t}^{\kNrm}\kapPriceNet_{t+1}\DiscFac+(1-\deprRte-\rfree) (\vk_{t}+\Ex_{t}[\Delta \vk_{t+1}] ) \\
(\rfree+\deprRte) \vk_{t} & \approx \taxFree\prodFunc^{\kNrm}(\kNrm_{t})- \jFunc_{t}^{\kNrm}\kapPriceNet_{t+1}\DiscFac + \Ex_{t}[\Delta \vk_{t+1}]
\end{aligned}
```

where the last approximation uses [SmallSmallZero](#fact:smallsmallzero) in the form {math}`(\rfree+\deprRte) \Ex_{t}[\Delta \vk_{t+1}] \approx 0`. Equation {eq}`eq:lambdadyn` can be rearranged as

```{math}
:label: eq:Edl

\begin{aligned}
\Ex_{t}[\Delta \vk_{t+1}] & \approx \rfree \vk_{t} - \left[\taxFree\prodFunc^{\kNrm}(\kNrm_{t})- \jFunc_{t}^{\kNrm}\kapPriceNet_{t+1}\DiscFac-\deprRte \vk_{t} \right].
\end{aligned}
```

This equation can best be understood as an arbitrage equation for the share price of the company if capital markets are efficient. The first term on the RHS {math}`\rfree\vk_{t}` is the flow of income that would be obtained from putting the value of an extra unit of capital in the bank. The term in brackets {math}`[]` is the flow value of having an extra unit of capital inside the firm: Extra after-tax revenues are measured by the first term, the second term accounts for the effect of the extra capital on costs of adjustment, and the final term reflects the cost to the firm of the extra depreciation that results from having more capital.

:::{margin}
This interpretation requires the assumption (made above) that the number of shares outstanding for the firm is equal to the number of units of capital the firm has; this is justifiable by the assumption that in an efficient capital market shares can always be issued or repurchased at an implicit interest rate corresponding to the riskless rate.
:::

Think first about the {math}`\Ex_{t} [\Delta \vk_{t+1}] = 0` case, in which the firm's value, share price, and size will be unchanging because the marginal value of capital inside the firm is equal to the opportunity cost of employing that capital outside the firm (leaving it in the bank). If these two options yield equivalent returns, it is because the firm is already the "right" size and should be neither growing nor shrinking.

Now consider the case where {math}`\Ex_{t} [\Delta \vk_{t+1}] < 0`, because

```{math}
\begin{aligned}
\rfree \vk_{t} & < \left[\taxFree\prodFunc^{\kNrm}(\kNrm_{t})-\kapPriceNet_{t+1}\DiscFac \jFunc_{t}^{\kNrm}-\deprRte \vk_{t} \right].
\end{aligned}
```

This says that an extra unit of capital is more valuable inside the firm than outside it, which means that 1) {math}`\vk_{t}` is above its steady-state value; 2) the firm will have positive net investment; and 3) the firm's share value will be falling over time (because the *level* of its share value today is high, reflecting the fact that the high marginal valuation of the firm's future investment has already been incorporated into {math}`\vk_{t}`).

:::{margin}
The case with rising share prices is symmetric.
:::

Now define "marginal {math}`\qMrg`" as the value of an additional unit of capital inside the firm divided by the after-tax purchase price of an additional unit of capital,

:::{margin}
The variable naming conventions here differ subtly from those in {cite:t}`romer:text`: what we call {math}`\vk` Romer calls {math}`\qMrg`. Romer also makes different assumptions about the production function.
:::

```{math}
\begin{aligned}
\qMrg_{t} & = \vk_{t}/\kapPriceNet_{t}.
\end{aligned}
```

The investment first order condition {eq}`eq:qMod-iFOC` implies

```{math}
\begin{aligned}
(1+\jFunc^{\iNrm})\kapPriceNet_{t+1}\DiscFac & = \DiscFac \vk_{t+1} \\
1+\netInvRte_{t}\AdjCostPar & = \qMrg_{t+1}
\end{aligned}
```

which constitutes the implicit definition of a function

```{math}
\begin{aligned}
\netInvFunc(\qMrg_{t+1}) & \equiv (\qMrg_{t+1}-1)/\AdjCostPar \\
\iNrm_{t} & = (\netInvFunc(\qMrg_{t+1})+\deprRte)\kNrm_{t}
\end{aligned}
```

and notice that this implies

- At a value of {math}`\qMrg_{t+1}=1`, investment takes place at a rate exactly equal to the depreciation rate ({math}`\netInvFunc(1)=0`)
- The investment ratio {math}`\netInvRte_{t}` is monotonically increasing in {math}`\qMrg_{t+1}` ({math}`\netInvFunc^{\prime}(\qMrg_{t+1})>0`)
- The strength with which {math}`\netInvRte_{t}` is related to {math}`\qMrg_{t+1}` depends on the magnitude of adjustment costs ({math}`d |\netInvFunc(\qMrg_{t+1})| / d \AdjCostPar < 0`)

(MarginalAndAverageQ)=
### Marginal and Average {math}`\qMrg`

Marginal {math}`\qMrg` is the value of one more unit of capital relative to its price, which nobody observes directly. What can be observed, when the firm's shares trade, is the ratio of the firm's market value to the replacement cost of its capital, Tobin's average {math}`\QAvg`. {cite:t}`hayashi:q` showed when the two are the same. Suppose the firm's after-tax revenue is proportional to its capital, as it is when the firm takes prices as given and produces with constant returns to scale in capital and the inputs it adjusts freely, such as labor; and suppose the cost of adjustment {math}`\jFunc(\iNrm,\kNrm)` is homogeneous of degree one in investment and capital. Then the value of the firm is proportional to its capital, by the same logic as [Euler's theorem](#fact:eulerstheorem): {math}`\eFunc_{t}(\kNrm_{t}) = \vk_{t} \kNrm_{t}`, and

```{math}
:label: eq:hayashi

\qMrg_{t} = \frac{\vk_{t}}{\kapPriceNet_{t}} = \frac{\eFunc_{t}(\kNrm_{t})}{\kapPriceNet_{t} \kNrm_{t}} = \QAvg_{t}.
```

Marginal {math}`\qMrg` then equals average {math}`\QAvg`, which can be measured from the stock market. The adjustment cost function used below, {math}`\jFunc(\iNrm,\kNrm) = (\kNrm/2)\AdjCostPar(\iNrm/\kNrm-\deprRte)^{2}`, is homogeneous of degree one, so the condition comes down to revenue. With the production function of the figures, {math}`\prodFunc(\kNrm) = \kNrm^{\kapShare}` with {math}`\kapShare < 1`, it fails: decreasing returns give the firm rents, which add to its market value without adding to the value of a marginal unit of capital, so average {math}`\QAvg` exceeds marginal {math}`\qMrg`.

(Phase-Diagrams)=
## Phase Diagrams

(Dynamics-of-k)=
### Dynamics of {math}`\kNrm`

The capital accumulation equation can be rewritten as

```{math}
:label: eq:qMod-kdyn

\begin{aligned}
\kNrm_{t+1} & = (1-\deprRte) \kNrm_{t} + \iNrm_{t} \\
\Delta \kNrm_{t+1} & = \iNrm_{t} - \deprRte \kNrm_{t} \\
& = \netInvFunc(\qMrg_{t+1}) \kNrm_{t}.
\end{aligned}
```

(Dynamics-of-q)=
### Dynamics of {math}`\qMrg`

To construct a phase diagram involving {math}`\qMrg`, we need to transform our equation {eq}`eq:lambdadyn` for the dynamics of {math}`\vk` into an equation for the dynamics of {math}`\qMrg`. As a preliminary, define the proportional change in the after-tax price of capital as

```{math}
\begin{aligned}
\nabla \kapPriceNet_{t+1} & \equiv \Delta \kapPriceNet_{t+1}/\kapPriceNet_{t}.
\end{aligned}
```

Recalling that {math}`\kapPriceNet_{t+1}=\Delta \kapPriceNet_{t+1} + \kapPriceNet_{t}`, dividing both sides of {eq}`eq:lambdadyn` by {math}`\kapPriceNet_{t}` yields

```{math}
:label: eq:qdel

\begin{aligned}
(\rfree+\deprRte) \qMrg_{t} & = \taxFree\prodFunc^{\kNrm}(\kNrm_{t})/\kapPriceNet_{t} - \jFunc_{t}^{\kNrm}(\Delta \kapPriceNet_{t+1}+\kapPriceNet_{t})\DiscFac/\kapPriceNet_{t} + \Ex_{t} \left[\left(\frac{ \vk_{t+1}}{\kapPriceNet_{t}}\right)-\left(\frac{ \vk_{t}}{\kapPriceNet_{t}}\right)\right] \\
& \approx \taxFree\prodFunc^{\kNrm}(\kNrm_{t})/\kapPriceNet_{t} - (1+\nabla \kapPriceNet_{t+1})\jFunc_{t}^{\kNrm}\DiscFac + \Ex_{t} \left[\left(\frac{ \vk_{t+1}}{\kapPriceNet_{t+1}}(1+\nabla \kapPriceNet_{t+1})\right)-\qMrg_{t}\right] \\
& = \taxFree\prodFunc^{\kNrm}(\kNrm_{t})/\kapPriceNet_{t} - (1+\nabla \kapPriceNet_{t+1})\jFunc_{t}^{\kNrm}\DiscFac + \Ex_{t} \left[(1+\nabla \kapPriceNet_{t+1})\qMrg_{t+1}-\qMrg_{t}\right].
\end{aligned}
```

Now assuming that {math}`\Delta \qMrg_{t+1}`, {math}`\nabla \kapPriceNet_{t+1}`, {math}`\rfree`, and {math}`\jFunc^{\kNrm}_{t}` are all "small" so that their interactions are approximately 0, we have

```{math}
:label: eq:dq

\begin{aligned}
\Ex_{t} \left[ \Delta \qMrg_{t+1}\right] & \approx (\rfree+\deprRte-\nabla \kapPriceNet_{t+1}) \qMrg_{t} - [\taxFree\prodFunc^{\kNrm}(\kNrm_{t})/\kapPriceNet_{t}-\jFunc^{\kNrm}_{t}\DiscFac].
\end{aligned}
```

Simplifying further, if the ITC is unchanging, and the pretax price of capital is unchanging at {math}`\kapPrice_{t+1}=\kapPrice_{t} = 1`, and {math}`\deprRte=0`, equation {eq}`eq:dq` becomes

```{math}
:label: eq:qdyn

\begin{aligned}
\Ex_{t}[\Delta \qMrg_{t+1}] & \approx \rfree \qMrg_{t} - \prodFunc^{\kNrm}(\kNrm_{t})/\taxCombFac_{t} + \jFunc_{t}^{\kNrm}\DiscFac
\end{aligned}
```

where

```{math}
\begin{aligned}
\taxCombFac_{t} & = (1-\itcRte_{t})/\taxFree_{t}
\end{aligned}
```

combines the effects of the corporate tax and the investment tax credit into a single tax term. Its inverse, {math}`\taxCombFac_{t}^{-1} = \taxFree_{t}/(1-\itcRte_{t})`, appears in subsequent analysis where it is convenient to express the tax-adjusted marginal product of capital as {math}`\taxCombFac^{-1} \prodFunc^{\kNrm}`.

The marginal product of capital appears below in three versions, and the text names the one it means:

- The *marginal product of capital* is the extra output from one more unit of capital, before any tax: {math}`\prodFunc^{\kNrm}`, or {math}`\PtyAgg\prodFunc^{\kNrm}` when productivity {math}`\PtyAgg` multiplies the production function, as in the [productivity shock](#PtyShk) below.
- The *after-tax* marginal product is what the firm keeps of it after the corporate tax, {math}`\taxFree\prodFunc^{\kNrm}`.
- The *tax-adjusted* marginal product, {math}`\taxCombFac^{-1}\prodFunc^{\kNrm} = \taxFree\prodFunc^{\kNrm}/(1-\itcRte)`, divides the after-tax marginal product by the after-ITC cost of investment. It is the one that the steady state ties to the interest rate: with {math}`\qMrg = 1` and {math}`\jFunc^{\kNrm} = 0`, {eq}`eq:qdyn` says {math}`\taxCombFac^{-1}\prodFunc^{\kNrm} = \rfree`.

### Results

{numref}`fig:qMod-lPhaseDiag` and {numref}`fig:qMod-qPhaseDiag` present two phase diagrams, one for {math}`\kNrm` and {math}`\vk` and one for {math}`\kNrm` and {math}`\qMrg`.

For most purposes, {math}`\qMrg` diagram is simpler, because our facts about the {math}`\netInvFunc` function imply that the {math}`\Delta \kNrm_{t+1} = 0` locus is always a horizontal line at {math}`\qMrg = 1`. This is because {math}`\qMrg=1` always corresponds to the circumstance in which the value of a unit of capital inside the firm, {math}`\vk`, matches the after-tax cost of a unit of capital, {math}`\kapPriceNet`; {math}`\qMrg=1` is the only value of {math}`\qMrg` at which the firm does not wish to change size ({math}`\Delta \kNrm_{t+1}=0`).

The slope of the {math}`\Ex_{t}[\Delta \qMrg_{t+1}]` locus is easiest to think about near the steady state value of {math}`\kNrm` where we can approximate {math}`\jFunc^{\kNrm}_{t} \approx 0`.

Pick a point on the {math}`\Ex_{t}[\Delta \qMrg_{t+1}]=0` locus. Now consider a value of {math}`\qMrg` that is slightly larger. From {eq}`eq:qdyn`, at the initial value of {math}`\kNrm` we would have {math}`\Ex_{t} [\Delta \qMrg_{t+1}] > 0`. Thus, the value of {math}`\kNrm` corresponding to {math}`\Ex_{t} [\Delta \qMrg_{t+1}] = 0` must be one that balances the higher {math}`\qMrg` by a higher value of {math}`\prodFunc^{\kNrm}`, which is to say a lower value of {math}`\kNrm`. This means that higher {math}`\qMrg` will be associated with lower {math}`\kNrm` so that the locus is downward-sloping.

For appropriate choices of parameter values the problem satisfies the usual conditions for stability and will therefore have a [saddle path](https://en.wikipedia.org/wiki/Saddle_point) solution, as depicted in the diagram.

The {math}`\vk` diagram is virtually indistinguishable from the {math}`\qMrg` diagram; the only difference is that the {math}`\Delta \kNrm_{t+1}` locus is located at the point {math}`\vk = \kapPriceNet` (i.e. the marginal value of investment is equal to the price of a unit of investment). The distinction between the diagrams reflects the fact that an increase in the investment tax credit will result in a rise in the steady-state value of {math}`\kNrm` which implies a fall in the pretax marginal product of capital.


:::{margin}
(qModel-FigureNotebook)=
This chapter's figures are drawn by its [figure notebook](qModel.ipynb). Run it in your browser, with nothing to install, in [JupyterLite](https://intertemporal-choice.github.io/lite/notebooks/index.html?path=qModel.ipynb), or open it in [Colab](https://colab.research.google.com/github/intertemporal-choice/intertemporal-choice.github.io/blob/main/content/investment/qModel/qModel.ipynb) or [Binder](https://mybinder.org/v2/gh/intertemporal-choice/intertemporal-choice.github.io/main?labpath=content/investment/qModel/qModel.ipynb).
:::

:::{figure} figures/lPhaseDiag.png
:name: fig:qMod-lPhaseDiag
:class: note-under

Phase diagram for {math}`\vk`

Note: With a price of capital {math}`\kapPrice = 1.2` and an investment tax credit of 10 percent, so that the line where capital is constant is at {math}`\vk = \kapPriceNet = 0.9 \times 1.2 = 1.08`. The locus where {math}`\vk` is constant sets aside the effect of capital on the costs of adjustment, as the text does near the steady state; the saddle path is exact. Above the diagram are the two equations of motion that define it, {eq}`eq:qMod-kdyn` with {math}`\netInvFunc(\qMrg) = (\qMrg-1)/\AdjCostPar` and {math}`\qMrg = \vk/\kapPriceNet`, and {eq}`eq:Edl`, with a constant price of capital. [[live version]](#qModel-FigureNotebook)
:::

:::{figure} figures/qPhaseDiag.png
:name: fig:qMod-qPhaseDiag
:class: note-under

Phase diagram for {math}`\qMrg`

Note: With the same investment tax credit: the line where capital is constant is at {math}`\qMrg = 1`. Above the diagram are the two equations of motion that define it, {eq}`eq:qMod-kdyn` with {math}`\netInvFunc(\qMrg) = (\qMrg-1)/\AdjCostPar`, and {eq}`eq:dq`, with a constant price of capital. [[live version]](#qModel-FigureNotebook)
:::

(Dynamics)=
## Dynamics

(Steady-State)=
### Steady State

The key to understanding the model's dynamics (as, really, with all infinite horizon models) is to figure out the steady state toward which it is heading, then to work out how it gets there. The key to the steady state, in turn, is that the capital stock will eventually reach a point where {math}`\jFunc^{\kNrm}=\jFunc^{\iNrm}=0`.

(PtyShk)=
### A Positive Shock to Productivity

Suppose that the firm's productivity suddenly, permanently, and unexpectedly rises. Productivity {math}`\PtyAgg` multiplies the production function: the firm's output from capital {math}`\kNrm` is {math}`\PtyAgg\prodFunc(\kNrm)`, and its marginal product of capital is {math}`\PtyAgg\prodFunc^{\kNrm}(\kNrm)`. Leading up to period {math}`t` the firm was in steady state with {math}`\PtyAgg = 1`; in periods {math}`t+1` and beyond, {math}`\PtyAgg>1`. The production function {math}`\prodFunc` itself does not change. What changes is {math}`\PtyAgg`, and with it the marginal product {math}`\PtyAgg\prodFunc^{\kNrm}` at every level of capital.

Note first that none of the tax terms has changed, and in the long run there is nothing to prevent the firm from adjusting its capital stock to the point consistent with the new level of productivity and then leaving it fixed there so that {math}`\jFunc^{\kNrm}=\jFunc^{\iNrm}=0`. With productivity {math}`\PtyAgg`, the marginal product in {eq}`eq:qdyn` is {math}`\PtyAgg\prodFunc^{\kNrm}`, so at the old steady state {math}`\Steady{\kNrm}_{<}` we had {math}`\rfree \Steady{\qMrg} = \taxCombFac^{-1} \prodFunc^{\kNrm}(\Steady{\kNrm}_{<})`, and at the new steady state {math}`\Steady{\kNrm}_{\geq}` we will have {math}`\rfree \Steady{\qMrg} = \PtyAgg \taxCombFac^{-1} \prodFunc^{\kNrm}(\Steady{\kNrm}_{\geq})`. The steady state value of {math}`\qMrg` never changes, {math}`\Steady{\qMrg}_{\geq} = \Steady{\qMrg}_{<} = 1`, so {math}`\PtyAgg\prodFunc^{\kNrm}(\Steady{\kNrm}_{\geq}) = \prodFunc^{\kNrm}(\Steady{\kNrm}_{<})`, which implies {math}`\Steady{\kNrm}_{\geq} > \Steady{\kNrm}_{<}`. That is, with higher productivity the equilibrium capital stock is larger, but the equilibrium marginal product of capital, {math}`\PtyAgg\prodFunc^{\kNrm}`, is the same, and so are its after-tax and tax-adjusted versions, since no tax has changed. What is lower is {math}`\prodFunc^{\kNrm}`, what the marginal unit of capital would produce at the old productivity.

Obviously in order to get from an initial capital stock of {math}`\Steady{\kNrm}_{<}` to a larger equilibrium capital stock of {math}`\Steady{\kNrm}_{\geq}` the firm will need to engage in investment in excess of the depreciation rate, incurring costs of adjustment. In the absence of a change in the environment, *expected* costs of adjustment will always be declining toward zero, because the firm's capital stock will always be moving toward its equilibrium value in which those costs are zero.

So we can tell the story as follows. Suppose that leading up to period {math}`t` the firm was in its steady-state. When the productivity shock occurs, the marginal product of capital, {math}`\PtyAgg\prodFunc^{\kNrm}`, jumps up: not because the production function {math}`\prodFunc` has changed, but because productivity {math}`\PtyAgg`, which multiplies it, has jumped. {math}`\jFunc_{t}^{\kNrm}` had been zero (because the firm was at steady state), but now the firm wishes it had more capital because extra capital would reduce future adjustment costs (the firm knows that its old steady-state capital stock is now too small, so it will have to be engaging in {math}`\netInvRte > 0` for a while), so {math}`\jFunc_{t}^{\kNrm}` becomes negative (that is, the firm knows that having more capital will reduce the adjustment costs associated with the higher investment that it will be undertaking). The combination {math}`\taxCombFac^{-1} \PtyAgg\prodFunc^{\kNrm}_{t} - \jFunc^{\kNrm}_{t} \DiscFac` therefore becomes a larger positive number, so at the initial level of {math}`\qMrg` the RHS of {eq}`eq:qdyn` would imply {math}`\Ex_{t}[\Delta \qMrg_{t+1}]` less than zero, so the new {math}`\Ex_{t}[\Delta \qMrg_{t+1}]=0` locus must be higher (because the equilibrating value of {math}`\qMrg` is higher for any {math}`\kNrm`). The saddle path is therefore also higher. So {math}`\qMrg`, and therefore {math}`\netInvRte`, jump up instantly when the new higher level of productivity is revealed, corresponding also to an immediate increase in the firm's share price (the marginal valuation of an additional unit of capital), since {math}`\taxCombFac` has not changed.

The jump in the share price does not last. {math}`\vk` falls back, period after period, all the way to its old value, {math}`\kapPriceNet`. The firm ends up larger, not more valuable per unit of capital, because it keeps adding capital until one more unit is worth exactly what it costs. That the share price of a firm whose productivity has permanently risen should fall is less strange than it sounds: {math}`\vk-\kapPriceNet` is, roughly, the discounted value of the extra profits that a unit of capital will earn while the firm is still smaller than its new steady state, and with each period of investment fewer of those extra profits remain ahead.

The phase diagrams with the saddle paths before and after the productivity increase together with the impulse response functions are plotted in {numref}`fig:ProductivityIncrease`.

:::{figure} figures/ProductivityIncrease.png
:name: fig:ProductivityIncrease
:class: note-under

Increase in productivity of 10 percent, unexpected and at once

Note: Top left, the phase diagram, whose legend names its lines, with the saddle paths before (gray, dashed) and after (red) the increase, and the path the economy takes, a dot a period; then, by period, the net investment rate, {math}`\vk` and {math}`\qMrg`, and capital relative to its old steady state. The price of capital is {math}`\kapPrice = 1.2`, not 1, so that {math}`\vk = \qMrg\kapPriceNet` and {math}`\qMrg` are drawn apart: with a price of 1 and no investment tax credit they would be the same line. Investment, {math}`\qMrg` and capital are the same with any price, and {math}`\vk` is proportional to it. [[live version]](#qModel-FigureNotebook)
:::

(Permanent-Tax-Cut)=
### A Permanent Tax Cut

Again starting from the steady state equilibrium, suppose {math}`\taxCombFac` unexpectedly and permanently decreases, which could happen because of a cut in corporate taxes or an increase in the ITC. Equation {eq}`eq:qdyn` implies that in steady state

```{math}
\begin{aligned}
\rfree \overbrace{\Steady{\qMrg}}^{=1} & = \prodFunc^{\kNrm}/\taxCombFac \\
\prodFunc^{\kNrm} & = \rfree \taxCombFac.
\end{aligned}
```

Dynamically, the story is as follows. Equation {eq}`eq:qdyn` implies that following the tax change the {math}`\Ex_{t}[\Delta \qMrg_{t+1}] = 0` locus must be higher because at any given {math}`\qMrg` the {math}`- \prodFunc^{\kNrm}/\taxCombFac` term is a larger negative number, while at the initial {math}`\kNrm` the {math}`\jFunc^{\kNrm}_{t}` term is also now negative; so the {math}`\Ex_{t}[\Delta \qMrg_{t+1}]=0` locus shifts up.

In contrast to the case with a productivity shock, the equilibrium marginal product of capital, {math}`\prodFunc^{\kNrm}`, will be lower than before. What the steady state holds fixed is the *tax-adjusted* marginal product, {math}`\prodFunc^{\kNrm}/\taxCombFac = \rfree`; with a lower {math}`\taxCombFac`, that requires a lower marginal product, which the firm reaches with a higher level of capital.

Notice that the qualitative story is the same whether the change in {math}`\taxCombFac` is due to a permanent reduction in the corporate tax rate (increase in {math}`\taxFree`) or a permanent increase in the investment tax credit (reduction in {math}`1-\itcRte`). In either case, {math}`\qMrg` and investment jump upward at time {math}`t` and then gradually decline back downward (though the equilibrium level of investment is higher than before the change).

There is, however, one interesting distinction between a decrease in {math}`\taxCombFac` due to a reduction in corporate taxes and a decrease caused by an increase in {math}`\itcRte`. Since {math}`\vk=\kapPriceNet\qMrg=(1-\itcRte)\kapPrice\qMrg`, an increase in {math}`\itcRte` reduces {math}`1-\itcRte` and therefore reduces the equilibrium value of {math}`\vk`, while a change in {math}`\taxFree` has no effect on equilibrium {math}`\vk`. This reflects a subtle distinction. {math}`\vk` is the after-tax marginal value of extra capital, and the equilibrium in this model will occur at the point where that marginal value is equal to the marginal cost. Changing {math}`\itcRte` changes that marginal cost, so it changes the equilibrium after-tax marginal value. Changing {math}`\taxFree` does not change the marginal cost of capital, so the equilibrium *after-tax* marginal value of capital is unchanged. The marginal *product* of capital is lower after a tax cut (equilibrium {math}`\prodFunc^{\kNrm}` is smaller), but that is exactly counterbalanced by the larger value of {math}`\taxFree` so that the *after-tax* marginal product, {math}`\taxFree\prodFunc^{\kNrm}`, is unchanged in the long run by the change in {math}`\taxFree`.

The phase diagrams with the saddle paths before and after the corporate tax reduction and the ITC increase, together with the impulse response functions, are plotted respectively in {numref}`fig:CorporateTaxReduction` and {numref}`fig:ITCIncrease`. Note that the {math}`\vk` saddle path actually jumps *downward* after the ITC increase. This is not an error; rather, recall that {math}`\vk` reflects marginal value of a unit of capital inside the firm, and recall that the *price* of purchasing that capital has gone down. Remembering that we are assuming that capital can move in and out of the firm, this has the surprising consequence that, for the original owners of the firm, the ITC is *bad* news because it means that the capital they own has a lower value (its value is ultimately tied to the price of capital, which has gone down). For a potential new shareholder, the investment tax credit means that you can obtain ownership of a share of the firm's capital by buying the capital at the ITC-discounted price, paying the adjustment costs, then giving the capital to the firm. Thus, the ITC has the effect of increasing the absolute value of a dollar of money relative to the value of a unit of capital inside the firm. So in this special case, you should think of the ITC as something that provides a discount to purchasing shares or capital {math}`\vk`. While the new saddle path for {math}`\vk` is lower than the old one, that does not reflect the adjustment for the fact that the new capital is being purchased at a cheaper price. The dynamics of {math}`\qMrg`, in this case, are more intuitive than those of {math}`\vk`: {math}`\qMrg` unambiguously increases, reflecting the fact that the value of capital to the firm exceeds its new (cheaper) cost.

In sum: In terms of effects on capital, the outcome from a corporate tax cut and an ITC tax cut are similar, but the analytics of {math}`\vk` are different, because the former raises the after-tax return that capital earns, {math}`\taxFree\prodFunc^{\kNrm}`, while the latter lowers the after-tax price of acquiring it, {math}`\kapPriceNet`.

:::{figure} figures/CorporateTaxReduction.png
:name: fig:CorporateTaxReduction
:class: note-under

Corporate tax reduction from 30 to 20 percent, unexpected and at once

Note: Drawn as in {numref}`fig:ProductivityIncrease`. [[live version]](#qModel-FigureNotebook)
:::

:::{figure} figures/ITCIncrease.png
:name: fig:ITCIncrease
:class: note-under

An investment tax credit of 10 percent, unexpected and at once

Note: Drawn as in {numref}`fig:ProductivityIncrease`. [[live version]](#qModel-FigureNotebook)
:::

(Future-Shock-To-Productivity)=
### A Future Shock to Productivity

Now consider a circumstance where the firm knows that at some date in the future, {math}`t+n`, productivity will rise from 1 to {math}`\PtyAgg>1`, so that from then on the firm's output from capital {math}`\kNrm` is {math}`\PtyAgg\prodFunc(\kNrm)`; as before, the production function {math}`\prodFunc` itself does not change.

The long run steady state is of course the same as in the example where the increase in productivity is immediately effective.

To determine the short run dynamics, notice several things. First, there can be no *anticipated* big jumps in the share price of the firm (the marginal value of capital inside the firm, {math}`\vk`). Thus, if the productivity jump occurs in period {math}`t+n` and the time periods are short enough, we must have

```{math}
\begin{aligned}
\Ex_{t+n-1}[\vk_{t+n}-\vk_{t+n-1}] & \approx 0.
\end{aligned}
```

But because the equilibrium capital stock is larger, we know that {math}`\jFunc^{\kNrm}_{\geq t+n}<0` and will stay negative thereafter (asymptoting to zero from below). This reflects the fact that if you know you will need higher capital in the future, the most efficient way to minimize the cost of obtaining that capital is to gradually start building some of it even before you need it, rather than trying to do it all at once. Note further that before period {math}`t+n` the model behaves according to the equations of motion defined by the problem under the {math}`{<}` parameter values, while at {math}`t+n` and after it behaves according to the new {math}`\geq` equations of motion.

:::{margin}
Strictly speaking, the path of {math}`\jFunc_{t}^{\kNrm}` changes the equations of motion before {math}`t+n` too. The phase diagrams set that effect aside; the chapter's notebook solves the model exactly, and its paths ({numref}`fig:FutureProductivityIncrease` and {numref}`fig:FutureITCIncrease`) have the shapes described here.
:::

Putting all this together, the story is as follows. Upon announcement of the productivity increase, {math}`\vk` jumps to the level such that, evolving exactly according to its {math}`{<}` equations of motion, it will arrive in period {math}`t+n` at a point exactly on the saddle path of the model corresponding to the {math}`{\geq}` equations of motion. Thereafter it will evolve toward the steady state, which will be at a higher level of capital than before, {math}`\Steady{\kNrm}_{\geq} > \Steady{\kNrm}_{<}`, because the greater productivity justifies a higher equilibrium capital stock.

Thus, {math}`\vk` jumps up at time {math}`t`, evolves to the northeast until time {math}`t+n`, and thereafter asymptotes downward toward the same equilibrium value it had originally before the productivity change. Since {math}`\taxCombFac` has not changed, the dynamics of {math}`\qMrg` and {math}`\netInvRte` are the same as those of {math}`\vk`.

The [exact solution](#AnnouncedChanges) shows how large these movements are, and in which periods they happen.

(Future-Increase-In-ITC)=
### A Future Increase in the ITC

Consider now the consequences if a surprise increase in the investment tax credit is passed at date {math}`t` that will become effective at date {math}`t+n>t`.

Inspection of {eq}`eq:qdyn` might suggest that the effects of a future tax cut would be identical to the effects of a future increase in productivity, since the two enter multiplicatively via {math}`\taxCombFac^{-1} \PtyAgg\prodFunc^{\kNrm}`. They are not, because an investment tax credit changes the price of capital, not just its after-tax return. Capital bought once the credit is in effect will be cheaper, so the firm has a reason to wait.

The dynamics of {math}`\vk` show this. As in the case of a [future increase in productivity](#Future-Shock-To-Productivity), {math}`\vk` must jump at {math}`t` to the level from which, evolving according to the old equations of motion, it arrives at {math}`t+n` on the saddle path of the new ones. But the new saddle path for {math}`\vk` is *lower* than the old one: as with an immediate increase in the ITC ({numref}`fig:ITCIncrease`), the marginal value of capital is tied to its price, which the credit will reduce, and in the new steady state {math}`\vk = \kapPriceNet` is lower by the amount of the credit. So {math}`\vk` jumps *down* at {math}`t`, where a productivity increase makes it jump up, and it keeps falling toward its new, lower steady state.

Investment follows {math}`\qMrg_{t+1} = \vk_{t+1}/\kapPriceNet_{t+1}`, since {math}`1+\netInvRte_{t}\AdjCostPar = \qMrg_{t+1}`: the price that matters for investment at {math}`t` is {math}`\kapPriceNet_{t+1}`, at which it is paid for. Until {math}`t+n-1` that price has not changed, so {math}`\qMrg` is below one and the firm invests less than it needs to replace depreciation, {math}`\netInvRte < 0`; and {math}`\netInvRte` keeps falling, along with {math}`\vk`, as the date of the credit approaches. At {math}`t+n-1`, the first period whose investment is paid for at the new, lower price {math}`\kapPriceNet_{t+n}`, {math}`\qMrg_{t+n}` jumps up, and so does investment, to a level above the one it had before the announcement.

So the path of {math}`\netInvRte` is: At {math}`t`, a discrete drop below zero; between {math}`t` and {math}`t+n-2`, a falling path, as the firm postpones investment; at {math}`t+n-1`, an upward jump; and after that, a path that asymptotes downward toward the steady state level of investment, at a capital stock larger than before. This postponement is the central result of {cite:t}`abelTempTax`, and it is why an anticipated or temporary tax incentive changes the timing of investment so strongly {cite:p}`auerbachHinesITC,hsITC`.

(AnnouncedChanges)=
### Announced Changes, Solved Exactly

The arguments above say which way things move. The chapter's notebook solves the model exactly, so it can also say by how much, and in which period. Here are its results for two changes announced, unexpectedly, at date 0 and taking effect at date 5. In the first, productivity rises by 10 percent. In the second, an investment tax credit of 10 percent lowers the price of capital paid for from date 5 on, which is the price of the investment made from date 4 on. The calibration is the notebook's: a capital share of 0.3, an interest rate of 4 percent, depreciation of 10 percent and an adjustment cost {math}`\AdjCostPar = 2`, a period being a year, and a price of capital {math}`\kapPrice = 1.2`.

The table gives the net investment rate, in percent, period by period. {numref}`fig:FutureProductivityIncrease` and {numref}`fig:FutureITCIncrease` show the paths of all the variables.

| announced at 0, in effect from 5 | productivity up 10 percent | investment tax credit of 10 percent |
| --- | --- | --- |
| {math}`\netInvRte_{0}` | 0.99 | −0.72 |
| {math}`\netInvRte_{1}` | 1.07 | −0.79 |
| {math}`\netInvRte_{2}` | 1.20 | −0.90 |
| {math}`\netInvRte_{3}` | 1.40 | −1.06 |
| {math}`\netInvRte_{4}` | 1.66 | 3.52 |
| {math}`\netInvRte_{5}` | 1.35 | 2.84 |
| {math}`\netInvRte_{6}` | 1.10 | 2.30 |

**A rise in productivity.** It raises the after-tax return to capital from date 5 on without changing what capital costs, so the value of installed capital rises as soon as the change is announced. {math}`\vk` jumps up at date 0, by 1.9 percent. Since the price of capital has not changed, {math}`\qMrg` jumps with it. Investment rises above replacement at once, and keeps rising until date 4. The investment made at date 4 becomes capital at date 5, the first to earn the higher return, so it is the largest. The firm still starts at date 0, because convex costs of adjustment make several moderate steps cheaper than one large one. {math}`\vk` and {math}`\qMrg` keep rising as the higher returns draw nearer, peak at date 5, and then fall back toward the price of capital as the new capital accumulates and its marginal product declines. Capital converges to a steady state 14.6 percent above the old one.

:::{figure} figures/FutureProductivityIncrease.png
:name: fig:FutureProductivityIncrease
:class: note-under

Increase in productivity of 10 percent, announced at 0 to take effect at 5

Note: Drawn as in {numref}`fig:ProductivityIncrease`. [[live version]](#qModel-FigureNotebook)
:::

**An investment tax credit.** The credit changes what capital costs, not what it earns. Capital paid for at date 5 or later costs 10 percent less than capital paid for earlier, so the firm waits. Investment falls below replacement at the announcement and keeps falling, to −1.06 percent at date 3, and capital shrinks, to 96.6 percent of its old steady state by date 4. At date 4, the first period whose investment is paid for at the new price, investment jumps to 3.52 percent. That is more than the 2.83 percent with which an immediate credit starts, because there is now more capital to rebuild. {math}`\vk` falls at the announcement, by 1.4 percent, and keeps falling: the value of installed capital is tied to the price of new capital, which will be 10 percent lower. {math}`\qMrg`, the marginal value divided by the price of capital, stays below one until the price falls at date 5, when it jumps to 1.07; then it declines to one. Capital ends 16.2 percent above its old steady state.

:::{figure} figures/FutureITCIncrease.png
:name: fig:FutureITCIncrease
:class: note-under

An investment tax credit of 10 percent, announced at 0 to take effect at 5

Note: Drawn as in {numref}`fig:ProductivityIncrease`: investment falls below replacement while the firm waits for the cheaper capital, and jumps at 4, the first period whose investment is paid for at the new price. [[live version]](#qModel-FigureNotebook)
:::

**How much notice the firm gets.** The shorter the notice, the sharper the postponement. Suppose the credit applies to investment from date 1, one period after the announcement. Then investment falls 1.51 percent below replacement at date 0 and jumps to 3.13 percent at date 1. If it applies only from date 9, investment falls by only 0.22 percent at first, but stays below replacement for nine periods, and capital runs down to 96.0 percent of its old steady state before the credit arrives. The notebook's sliders vary the notice, the size of the credit and the cost of adjustment.

The same logic is why lawmakers often make an investment incentive apply from a date before it becomes law, which removes the reason to wait. The Tax Cuts and Jobs Act (Public Law 115-97) became law in December 2017. Its 100 percent bonus depreciation applied to property acquired after 27 September 2017, the day the framework for the act was published, and that framework had already proposed expensing for investment made after that date.

**How far ahead a rise in productivity is announced.** The more notice, the smaller the jump at the announcement: {math}`\qMrg` jumps to 1.019 when the rise is five periods away, 1.006 when it is ten away, and 1.0005 when it is twenty away. The last few periods before the rise depend on the notice too, but less and less as it lengthens. With five periods' notice, they start from the old steady state. With twenty, the firm has been adding capital for fifteen periods already: five periods before the rise, its capital is 2.2 percent above the old steady state and {math}`\qMrg` is 1.009, and it reaches the new saddle path with capital 7.3 percent above the old steady state, against 6.5 percent with five periods' notice. With twenty periods' notice or more, the last stretch is the same whatever the notice. The reason is in the old equations of motion, which govern until the rise: a path that starts just above the old steady state stays near it for a long time and then leaves it along the one path that leads away from the steady state, as the saddle path is the one that leads into it. The longer the notice, the closer to the old steady state the economy starts, and the more exactly it follows that path to the new saddle path. The notebook's sliders move the notice out to 30 periods.

(Temporary-Rate-Rise)=
### A Temporary Rise in the Interest Rate

So far the interest rate has been constant. Now let it vary: {math}`\rfree_{t}` is the rate between {math}`t` and {math}`t+1`, and {math}`\DiscFac_{t} = 1/(1+\rfree_{t})` discounts from {math}`t+1` to {math}`t`. The firm has long been in its steady state, with the rate at {math}`\rfree_{\text{L}}`. At date 0 the central bank unexpectedly raises the rate to {math}`\rfree_{\text{H}}`, and announces, believably, that from date {math}`T` on it will be back at {math}`\rfree_{\text{L}}` for good.

The interest rate does not enter the first order condition {eq}`eq:qMod-iFOC`: a unit of investment made at {math}`t` is paid for at {math}`t+1` and adds a unit of capital then, worth {math}`\vk_{t+1}`, so {math}`\DiscFac_{t}` multiplies both sides and cancels. The line where capital is constant stays at {math}`\qMrg = 1`. The rate does enter {eq}`eq:dq`: near the steady state, where {math}`\jFunc^{\kNrm}_{t} \approx 0`, the locus where {math}`\qMrg` is constant is {math}`\qMrg = \taxFree\prodFunc^{\kNrm}(\kNrm)/((\rfree+\deprRte)\kapPriceNet)`, which a higher rate lowers. Were the rise permanent, capital would have to earn the higher user cost {math}`\rfree_{\text{H}}+\deprRte`, so the firm would want less of it: {math}`\qMrg` would fall at date 0 onto the new saddle path, and the firm would run its capital down to a new, lower steady state.

A temporary rise adds the logic of a [future change](#Future-Shock-To-Productivity). From {math}`T` on, the old equations of motion govern, and under them the only path to the old steady state is the old saddle path, so the economy must be on it at {math}`T`. And {math}`\qMrg` cannot jump at {math}`T`, because the date is known in advance: a jump that everyone expects in the share price would be a sure gain or loss to its holders. So {math}`\qMrg` jumps once, at date 0, to the one value from which the equations of motion with {math}`\rfree_{\text{H}}` carry the economy onto the old saddle path exactly at {math}`T`. While {math}`\qMrg < 1` the firm invests less than depreciation, and capital falls. But where capital is below its steady state the old saddle path is above {math}`\qMrg = 1`, so {math}`\qMrg` must rise above one by {math}`T`, and the firm starts to rebuild its capital before the rate comes down.

{numref}`fig:TemporaryRateRise` shows a rise from 4 to 6 percent that lasts two periods, {math}`T = 2`. At date 0, {math}`\qMrg` falls to 0.971 and the net investment rate to −0.67 percent, so that capital at date 1 is 0.7 percent below its steady state. Investment at date 1 is already above replacement, by 0.12 percent. It is paid for at date 2 and becomes capital then, so the high rate between dates 1 and 2 discounts its cost and its value alike; what decides it is that capital will be scarce at date 2. {math}`\qMrg` reaches 1.002 at {math}`T`, without a jump, and then declines to one along the old saddle path.

:::{figure} figures/TemporaryRateRise.png
:name: fig:TemporaryRateRise
:class: note-under

Interest rate rise from 4 to 6 percent for two periods, unexpected

Note: Drawn as in {numref}`fig:ProductivityIncrease`, except that the phase diagram has the locus where {math}`\vk` is constant at each rate, gray at the high one, and the saddle path at 4 percent, on which the economy must be at {math}`T = 2`; by period, the periods with the high rate are shaded. [[live version]](#qModel-FigureNotebook)
:::

The longer the rise, the larger the response. With {math}`T = 5`, {math}`\qMrg` falls to 0.948 at date 0 and capital to 96.3 percent of its steady state; as {math}`T` grows, the path approaches that of a permanent rise, in which {math}`\qMrg` falls to 0.929 and capital ends 15.1 percent lower. A rise that lasts one period lowers {math}`\qMrg` but leaves investment unchanged, since the only investment it could touch, made at date 0, is paid for and earns its return after the rate has fallen. Costs of adjustment make investment look through a short rise. With {math}`\AdjCostPar = 2`, the net investment rate falls at date 0 by 0.67 percentage points, less than a quarter of its fall under a permanent rise, 2.92; with {math}`\AdjCostPar = 8`, by 0.19, a seventh of 1.36. What moves investment is the expected path of the interest rate, not its current level: a central bank that wants to slow investment by raising rates must persuade firms that the rates will stay high.

The share price {math}`\vk` falls at date 0 and then rises predictably, yet no one can profit from seeing the rise coming. By the arbitrage equation {eq}`eq:Edl`, a shareholder earns the interest rate in every period, {math}`\rfree_{\text{H}}` and then {math}`\rfree_{\text{L}}`; while the rate is high, the rising price supplies the extra return. Only the fall at date 0, when the news arrives, could not have been predicted.

(qEvidence)=
## What the Data Say About {math}`\qMrg`

Hayashi's result made the model testable: regress investment on average {math}`\QAvg` measured from the stock market. The early verdict was poor. {cite:t}`summersQTax` found that investment responds to {math}`\QAvg` so weakly that the implied costs of adjustment are implausibly large, and that much of the movement in investment goes unexplained; {cite:t}`blanchardRheeSummers` found that measures of fundamentals, such as profits, predict investment better than market valuations do. Later work has offered several answers. {math}`\QAvg` is measured with a great deal of error, and correcting for it raises its explanatory power considerably {cite:p}`ericksonWhitedQ`. A "fundamental" {math}`\qMrg`, built from forecasts of profits instead of stock prices, does better {cite:p}`gilchristHimmelbergCashFlow`, as does one built from the prices of corporate bonds {cite:p}`philipponBondQ`. Counting intangible capital as capital improves the fit {cite:p}`petersTaylorIntangible`, and {cite:t}`andreiMannMoyenQ` find that {math}`\QAvg` has come to explain investment much better in recent decades, as the variation in {math}`\QAvg` itself has grown.

(qBeyondConvex)=
## Beyond Convex Costs of Adjustment

Quadratic costs of adjustment make net investment move smoothly, in proportion to {math}`\qMrg-1`. Plants do not behave that way: they invest in bursts, with long periods of little investment in between {cite:p}`domsDunneLumpy`. When investment cannot be reversed, or reversing it is costly, there is a range of {math}`\qMrg` around one in which the firm does nothing, and it buys capital only when {math}`\qMrg` rises above an upper threshold and sells only when {math}`\qMrg` falls below a lower one; {cite:t}`abel&eberly:unified` give a unified model, and {cite:t}`dixit&pindyck:option` and {cite:t}`adepOptions` connect it to the value of the option to wait. Fixed costs of adjustment make investment lumpy {cite:p}`caballero&engel:dynamics,cooperHaltiwangerAdjCosts`. Whether the lumpiness matters for aggregate investment is debated: {cite:t}`khanThomasNonconvex` find that in general equilibrium the movements of prices smooth it away, and {cite:t}`winberryLumpy` finds that it does not, with consequences for policies that aim to stimulate investment. Models used for monetary policy often instead put the cost on the *change* in investment, which produces the gradual, hump-shaped responses of investment seen in the data {cite:p}`cee:habits`.

## With Sliders

The chapter's [notebook](qModel.ipynb) redraws the phase diagram as the cost of adjustment, the interest rate and the depreciation rate change; the rise in productivity and the investment tax credit, with sliders for the size of each, the number of periods between its announcement and its effect, and the cost of adjustment; and the temporary rise in the interest rate, with sliders for how high and how long, and the cost of adjustment; run it in your browser with nothing to install, in [JupyterLite](https://intertemporal-choice.github.io/lite/notebooks/index.html?path=qModel.ipynb), or open it in [Colab](https://colab.research.google.com/github/intertemporal-choice/intertemporal-choice.github.io/blob/main/content/investment/qModel/qModel.ipynb) or [Binder](https://mybinder.org/v2/gh/intertemporal-choice/intertemporal-choice.github.io/main?labpath=content/investment/qModel/qModel.ipynb).
