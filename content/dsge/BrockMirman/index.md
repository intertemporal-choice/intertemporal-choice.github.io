(sec:BrockMirman)=
# The Brock-Mirman Stochastic Growth Model

{cite:t}`brockmirman:growth` provided the first optimizing growth model with unpredictable (stochastic) shocks.

The social planner's goal is to solve the problem:

```{math}
\max ~~ \Ex\left[ \sum_{n=0}^{\infty} \DiscFac^{n} \log \cNrm_{t+n}\right]
```

```{math}
:label: eq:delk

\begin{gathered}\begin{aligned}
         & \text{s.t.}
\\      \kNrm_{t+1} & =  \yNrm_{t}-\cNrm_{t}
  \\  \yNrm_{t+1}   & =  \PtyAgg_{t+1} \kNrm_{t+1}^{\kapShare}
\end{aligned}\end{gathered}
```

where {math}`\PtyAgg_{t}` is the level of productivity in period {math}`t`, which is now allowed to be stochastic (alternative assumptions about the nature of productivity shocks are explored below). Note the key assumption
that the depreciation rate on capital is 100 percent. Nothing here is divided by population or by productivity: the normalizer is 1, so capital, output and consumption are written as plain letters, {math}`\kNrm`, {math}`\yNrm` and {math}`\cNrm`.

In this model the capital stock is not useful as a state variable: Because capital has a 100 percent depreciation rate, all that matters to the consumer when choosing how much to consume is how much income they have now, and not how that income breaks down into a part due to {math}`\kNrm` and a part due to {math}`\PtyAgg`. The consumption rule depends on {math}`\yNrm_{t}` alone. When productivity is persistent, as in the random walk below, {math}`\PtyAgg_{t}` also forecasts {math}`\PtyAgg_{t+1}`, so the value function depends on it too.

:::{margin}
**Bellman's equation.** The same recursive form as the consumer's [Bellman equation](#eq:bellman).
:::

The first step is to rewrite the problem in Bellman equation form

```{math}
\VFunc_{t}(\yNrm_{t}) = \max_{\cNrm_{t}} ~~ \log \cNrm_{t} + \DiscFac \Ex_{t} [\VFunc_{t+1}(\yNrm_{t+1})]
```

and take the first order condition:

:::{margin}
**The envelope theorem.** The first-order condition and the [envelope theorem](#eq:eulerv) give this Euler equation, as for the consumer.
:::

```{math}
\begin{gathered}\begin{aligned}
        \uP(\cNrm_{t}) & =  \DiscFac \Ex_{t}\left[\PtyAgg_{t+1} \kapShare \kNrm_{t+1}^{\kapShare-1} \uP(\cNrm_{t+1})\right]  \\
        \frac{1}{\cNrm_{t}} & =  \DiscFac \Ex_{t}\left[\frac{\PtyAgg_{t+1} \kapShare \kNrm_{t+1}^{\kapShare-1}}{\cNrm_{t+1}}\right]  \\
        1 & =  \DiscFac \Ex_{t} \left[\underbrace{\kapShare \PtyAgg_{t+1} \kNrm_{t+1}^{\kapShare-1}}_{\equiv \Risky_{t+1}}\frac{\cNrm_{t}}{\cNrm_{t+1}}\right]
\end{aligned}\end{gathered}
```

where our definition of {math}`\Risky_{t+1}` helps clarify the relationship of this equation
to the usual consumption Euler equation (and you should think about why this is the
right definition of the interest factor in this model).

:::{margin}
**The Euler equation with a risky return.** As in the [C-CAPM](#eq:CCAPM-ceuler), with capital's return in place of the portfolio's.
:::

:::{margin}
**The return is the marginal product.** With full depreciation, the gross return on capital is {math}`\fFunc^{\prime}(\kNrm)`, as in the [decentralized RCK model's prices](#eq:DecRCK-prices).
:::

Now we show that this FOC is satisfied by the consumption function {math}`\cNrm_{t} = \MPC \yNrm_{t}`, where {math}`\MPC = 1-\kapShare \DiscFac`. To see this, note
first that the proposed consumption rule implies that {math}`\kNrm_{t+1} = (1-\MPC) \yNrm_{t}`.

The first order condition says

```{math}
\begin{gathered}\begin{aligned}
1  & =  \DiscFac \Ex_{t} \left[\kapShare \frac{\PtyAgg_{t+1} \kNrm_{t+1}^{\kapShare}}{\kNrm_{t+1}}\frac{\MPC \yNrm_{t}}{\MPC \yNrm_{t+1}}\right]
\\  & =  \DiscFac \Ex_{t} \left[\kapShare \frac{\yNrm_{t+1}}{\kNrm_{t+1}}\frac{\MPC \yNrm_{t}}{\MPC \yNrm_{t+1}}\right]
\\ & =  \DiscFac \phantom{\Ex_{t}} \left[\kapShare \frac{\yNrm_{t}}{\kNrm_{t+1}}\right]
\\ & =  \DiscFac \phantom{\Ex_{t}} \left[\kapShare \frac{\yNrm_{t}}{\yNrm_{t}-\cNrm_{t}}\right]
\end{aligned}\end{gathered}
```

and, by the proposed consumption rule,

```{math}
\begin{gathered}\begin{aligned}
1 & =  \DiscFac \phantom{\Ex_{t}} \left[\kapShare \frac{\yNrm_{t}}{\yNrm_{t}(1-\MPC)}\right]
\\ & =  \DiscFac \phantom{\Ex_{t}} \left[\kapShare \frac{1}{(1-\MPC)}\right]
\\ (1-\MPC) & =  \kapShare \DiscFac
\\ \MPC     & =  1-\kapShare \DiscFac.
\end{aligned}\end{gathered}
```

An important way of judging a macroeconomic
model and deciding whether it makes sense is to examine the model's
implications for the dynamics of aggregate variables. Writing {math}`\lnat` for the natural log, so that {math}`\lnat\kNrm` is the log of {math}`\kNrm`,
this model says that the dynamics of the capital stock are given by

```{math}
:label: eq:BM-kDyn

\begin{gathered}\begin{aligned}
   \kNrm_{t+1} & =  (1-\MPC) \yNrm_{t}
\\ & =  \kapShare\DiscFac \PtyAgg_{t}\kNrm_{t}^{\kapShare}
\\ \lnat\kNrm_{t+1} & =  \log \kapShare\DiscFac + \lPtyAgg_{t} + \kapShare \lnat\kNrm_{t}
\end{aligned}\end{gathered}
```

which tells us that the dynamics of the (log) capital stock have two
components: One component ({math}`\lPtyAgg_{t}`) mirrors whatever happens
to the aggregate production technology; the other
is serially correlated with coefficient {math}`\kapShare` equal
to capital's share in output.

Similarly, since log output is simply {math}`\lnat\yNrm = \lPtyAgg + \kapShare \lnat\kNrm`, the dynamics
of output can be obtained from

```{math}
\begin{gathered}\begin{aligned}
  \lnat\yNrm_{t+1} & =  \lPtyAgg_{t+1} + \kapShare \lnat\kNrm_{t+1}
\\ & =  \kapShare \lnat\kNrm_{t+1} + \lPtyAgg_{t+1}
\\ & =  \kapShare (\log \kapShare \DiscFac \yNrm_{t}) + \lPtyAgg_{t+1}
\\ & =  \kapShare (\lnat\yNrm_{t} + \log \kapShare \DiscFac ) + \lPtyAgg_{t+1}
\end{aligned}\end{gathered}
```

so the dynamics of aggregate output, like aggregate capital,
reflect a component that mirrors {math}`\lPtyAgg` and a serially correlated
component with serial correlation coefficient {math}`\kapShare`.

The simplest assumption to make about the level of technology
is that its log follows a random walk:

```{math}
\begin{gathered}\begin{aligned}
  \lPtyAgg_{t+1} & =  \lPtyAgg_{t} + \epsilon_{t+1}.
\end{aligned}\end{gathered}
```

Under this assumption, consider the dynamic effects on the level of
output from a unit positive shock to
the log of technology in period {math}`t` (that is, {math}`\epsilon_{t}=1` where {math}`\epsilon_{s} = 0~\forall~s \neq t`). Suppose that
the economy had been at its original steady-state log output {math}`\lnat\TargetNrm{\yNrm}`
in the prior period. Then the expected dynamics of output would be given
by

```{math}
\begin{gathered}\begin{aligned}
  \lnat\yNrm_{t} & =  \lnat\TargetNrm{\yNrm} + \lPtyAgg_{t}
\\ \Ex_{t}[\lnat\yNrm_{t+1}] & =  \lnat\TargetNrm{\yNrm}+\lPtyAgg_{t}+\kapShare \lPtyAgg_{t}
\\ \Ex_{t}[\lnat\yNrm_{t+2}] & =  \lnat\TargetNrm{\yNrm}+\lPtyAgg_{t}+\kapShare \lPtyAgg_{t}+\kapShare^{2} \lPtyAgg_{t}
\end{aligned}\end{gathered}
```

and so on, as depicted in {numref}`fig:zRandWalk`.

:::{margin}
(BrockMirman-FigureNotebook)=
This chapter's figures are drawn by its [figure notebook](BrockMirman.ipynb). Open it in [Colab](https://colab.research.google.com/github/intertemporal-choice/intertemporal-choice.github.io/blob/main/content/dsge/BrockMirman/BrockMirman.ipynb) or [Binder](https://mybinder.org/v2/gh/intertemporal-choice/intertemporal-choice.github.io/main?labpath=content/dsge/BrockMirman/BrockMirman.ipynb).
:::

:::{figure} figures/RandomWalkShock.png
:name: fig:zRandWalk
:class: note-under

Dynamics of Output With a Random Walk Shock

[[live version]](#BrockMirman-FigureNotebook)
:::

Also interesting is the case where the level of
technology follows a white noise process,

```{math}
\begin{gathered}\begin{aligned}
  \lPtyAgg_{t+1} & =  \lnat\TargetNrm{\PtyAgg} + \epsilon_{t+1}.
\end{aligned}\end{gathered}
```

The dynamics of income in this case are depicted in {numref}`fig:zWhiteNoise`.

:::{figure} figures/WhiteNoiseShock.png
:name: fig:zWhiteNoise
:class: note-under

Dynamics of Output With A White Noise Shock

[[live version]](#BrockMirman-FigureNotebook)
:::

The key point of this analysis, again, is that the dynamics of the model
are governed by two components: The dynamics of the technology shock, and
the assumption about the saving/accumulation process.

For further analysis, consider a nonstochastic version of this model,
with {math}`\PtyAgg_{t} = 1 ~ \forall ~ t`. The consumption Euler equation is

:::{margin}
**The CRRA Euler equation.** [Perfect foresight CRRA's](#eq:PFCRRA-cgrow); here {math}`\CRRA=1`.
:::

```{math}
\begin{gathered}\begin{aligned}
        \frac{\cNrm_{t+1}}{\cNrm_{t}} & =  (\DiscFac \Rfree_{t+1})^{1/\CRRA}  \\
\end{aligned}\end{gathered}
```

But this is an economy with no technological progress, so the steady-state
interest rate must take on the value such that {math}`\cNrm_{t+1}/\cNrm_{t}=1`. Thus we
must have {math}`\DiscFac \Rfree = 1` or {math}`\Rfree = 1/\DiscFac`.

:::{margin}
**The modified golden rule.** [RCK's](#eq:RCK-modGoldenRule), with no growth and full depreciation, {math}`\deprRte=1`: {math}`\fFunc^{\prime}(\kNrm) = 1+\discRte = 1/\DiscFac`.
:::

We can further derive the steady state level of capital of a nonstochastic version of the model in which {math}`\lPtyAgg_{t}=\lPtyAgg~\forall~t`
from {eq}`eq:BM-kDyn`:

```{math}
:label: eq:BM-kSS

\begin{gathered}\begin{aligned}
  \lnat\kNrm & =  \log \kapShare\DiscFac  + \lPtyAgg + \kapShare \lnat\kNrm
  \\ (1-\kapShare) \lnat\kNrm & =  \log \kapShare\DiscFac + \lPtyAgg
\\ \lnat\kNrm & =  \frac{\log \kapShare\DiscFac + \lPtyAgg}{1-\kapShare}
\end{aligned}\end{gathered}
```

The nonstochastic version of the model is of course not very interesting, except as a point of comparison to the stochastic version of the model. But what could be meant by the 'steady state' of a stochastic model that never settles down? We can define a 'stochastic steady state' for such models in a number of (potentially) different ways:

:::{margin}
**As in buffer-stock saving.** The [target](#sec:TBS-FindingTarget) of tractable buffer stock is the no-shock limit: where wealth settles if no shock arrives, though one is expected.
:::

*   **The no-shock limit:** the location (if one exists) to which the model will converge after an arbitrarily long period in which no shocks occurred {math}`\lPtyAgg_{t+1}=\lPtyAgg_{t}~\forall~t` (even if in every period agents *expect* that shocks will occur)

*   **The mean:** the mean value of some variable in the model (say, {math}`\kNrm`)

*   **The expected-stationary point:** the value of some state variable, say {math}`\TargetNrm{\kNrm}`, such that {math}`\Ex_{t}[\kNrm_{t+1}] = \kNrm_{t}` if {math}`\kNrm_{t}=\TargetNrm{\kNrm}`.

We consider here the expected-stationary point, which we will show reduces (in this special case) to the same equation as for the nonstochastic version of the model, {math}`\kNrm_{t+1}=\kNrm_{t}`. To see this, rewrite the Euler equation as:

```{math}
\begin{gathered}\begin{aligned}
  1 & =  \DiscFac \Ex_{t} \left[\underbrace{\kapShare \PtyAgg_{t+1} \kNrm_{t+1}^{\kapShare-1}}_{\equiv \Risky_{t+1}}\frac{\cNrm_{t}}{\cNrm_{t+1}}\right]
  \\   1 & =  \DiscFac \Ex_{t} \left[\kapShare \PtyAgg_{t+1} \kNrm_{t+1}^{\kapShare-1}\frac{\yNrm_{t}}{\yNrm_{t+1}}\right]
  \\   1 & =  \DiscFac \Ex_{t} \left[\kapShare \PtyAgg_{t+1} \kNrm_{t+1}^{\kapShare-1}\frac{\PtyAgg_{t} \kNrm_{t}^{\kapShare}}{\PtyAgg_{t+1} \kNrm_{t+1}^{\kapShare}}\right]
  \\   1 & =  \DiscFac \Ex_{t} \left[\kapShare \kNrm_{t+1}^{\kapShare-1}\frac{\PtyAgg_{t} \kNrm_{t}^{\kapShare}}{\kNrm_{t+1}^{\kapShare}}\right] =  \DiscFac \left[\kapShare \kNrm_{t+1}^{\kapShare-1}\frac{\PtyAgg_{t} \kNrm_{t}^{\kapShare}}{\kNrm_{t+1}^{\kapShare}}\right]
\end{aligned}\end{gathered}
```

where the expectations operator disappears because no variables are stochastic (the {math}`\PtyAgg_{t+1}` terms in the numerator and denominator cancel, and {math}`\kNrm_{t+1}` is directly chosen in {math}`t` so is known). For any given {math}`\PtyAgg_{t}`, the steady state where {math}`\kNrm_{t+1}=\kNrm_{t}=\TargetNrm{\kNrm}` is then where

```{math}
\begin{gathered}\begin{aligned}
  1 & =  \DiscFac \kapShare \PtyAgg_{t} \TargetNrm{\kNrm}_{t}^{\kapShare-1}
\\ \lnat\TargetNrm{\kNrm} & =  \frac{\log \DiscFac \kapShare + \lPtyAgg_{t}}{1-\kapShare}
\end{aligned}\end{gathered}
```

which is the generalization of the nonstochastic solution derived in {eq}`eq:BM-kSS`.

The result that the nonstochastic and stochastic steady states are the same is special to the Brock-Mirman model; it is NOT true of many other models of growth; it occurs here because of the linearity of the consumption function, among other special assumptions. Furthermore, the expected-stationary point will generally differ at least a little from the no-shock limit and the mean.
