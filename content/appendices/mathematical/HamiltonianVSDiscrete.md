(sec:HamiltonianVSDiscrete)=
# Ramsey Growth in Discrete and Continuous Time

This appendix derives the optimality conditions of a continuous-time version of the Ramsey/Cass-Koopmans (RCK) model, without productivity growth, using the Hamiltonian, and maps each to its counterpart in the discrete-time (Bellman) solution. It ends with the equation that unites the two methods, the Hamilton-Jacobi-Bellman (HJB) equation, the form in which modern macroeconomics usually writes continuous-time problems.

## The Problem, in Continuous and Discrete Time

The problem is to choose a path of consumption per capita {math}`\cNrm` from the present moment (arbitrarily called date 0) into the infinite future, {math}`\{\cNrm\}_{0}^{\infty}`, that solves the problem

:::{margin}
The objective counts each date's per capita utility once, as [the RCK chapter's planner](#eq:RCK-maxprob) does; a note there says what changes when it is weighted by the size of the population.
:::

```{math}
:label: eq:HVD-maxprob

\max_{\{\cNrm\}_{0}^{\infty}} \int_{0}^{\infty} \uFunc(\cNrm) e^{-\discRte t}\,dt
```

subject to

```{math}
\begin{gathered}\begin{aligned}
        \dot{\kNrm} & =  \fFunc(\kNrm) - \cNrm - (\PopnGroRte+\deprRte)\kNrm
\\      \kNrm & >  0 ~\forall~t
\end{aligned}\end{gathered}
```

where {math}`\discRte` is the time preference rate, {math}`\PopnGroRte` is the population growth rate, and {math}`\deprRte` is the depreciation rate. Every variable is a function of time; the argument {math}`t` is omitted. Capital at date 0, {math}`\kNrm(0)`, is given. Write {math}`\rfree \equiv \fFunc^{\prime}(\kNrm)-\deprRte` for the net return on capital, so that {math}`\rfree-\PopnGroRte` is its return per person, net of the dilution that population growth brings. All of these rates are measured at an annual rate.

:::{margin}
The population growth rate is written {math}`\PopnGroRte`: {math}`\PopnGroFac` is the population's growth factor and {math}`\lnat` is the natural log, so {math}`\PopnGroRte = \log \PopnGroFac`. In discrete time, where the population grows by the factor {math}`\PopnGroFac` a period, {math}`\PopnGroRte` stands for the net rate {math}`\PopnGroFac-1`, which it approximates when growth is slow.
:::

The discrete-time version of the problem measures the state at the start of period {math}`t` by market resources, {math}`\mNrm_{t} = \fFunc(\kNrm_{t}) + (1-\deprRte)\kNrm_{t}`. What is not consumed becomes the next period's capital, shared among a population larger by the factor {math}`1+\PopnGroRte`, and the value function {math}`\VFunc` satisfies the Bellman equation:

```{math}
:label: eq:HVD-bellman

\begin{gathered}\begin{aligned}
        \kNrm_{t+1} & =  (\mNrm_{t}-\cNrm_{t})/(1+\PopnGroRte)
\\      \VFunc(\mNrm_{t}) & =  \max_{\cNrm_{t}} \{\uFunc(\cNrm_{t}) + \DiscFac \VFunc(\mNrm_{t+1})\} .
\end{aligned}\end{gathered}
```

Its first-order condition and the envelope theorem give

```{math}
:label: eq:HVD-discFOC

\uFunc^{\prime}(\cNrm_{t}) = \VFunc^{\prime}(\mNrm_{t})
```

and

```{math}
:label: eq:HVD-discEuler

\VFunc^{\prime}(\mNrm_{t}) = \DiscFac \Rfree_{t+1} \VFunc^{\prime}(\mNrm_{t+1}), \qquad \Rfree_{t+1} \equiv (1+\fFunc^{\prime}(\kNrm_{t+1})-\deprRte)/(1+\PopnGroRte),
```

where {math}`\Rfree_{t+1}` is the gross return, per person, on a unit of resources saved in period {math}`t`.

## The Hamiltonian's Conditions

The value of the continuous-time problem as a function of initial capital is {math}`\VFuncCts(\kNrm)`, a curly V to parallel the roman {math}`\VFunc` of the discrete-time value function.

The current-value Hamiltonian is

```{math}
:label: eq:hamilt

\Ham(\kNrm,\cNrm,\vk) = \uFunc(\cNrm) + (\fFunc(\kNrm)-\cNrm-(\PopnGroRte+\deprRte)\kNrm)\vk
```

where {math}`\kNrm` is the state variable, {math}`\cNrm` is the control variable, and
{math}`\vk` is the costate variable.

The condition for optimal consumption is

```{math}
\frac{\partial \Ham}{\partial \cNrm} = 0 ,
```

which gives {math}`\uFunc^{\prime}(\cNrm) = \vk`. Since {math}`\vk` is the Lagrange multiplier on the budget constraint for capital accumulation, it reveals the value of having one more unit of capital: {math}`\vk = \VFuncCts'(\kNrm)`. So

```{math}
:label: eq:uceqvk

\uFunc^{\prime}(\cNrm) = \vk = \VFuncCts'(\kNrm) .
```

The equality {math}`\uFunc^{\prime}(\cNrm) = \VFuncCts'(\kNrm)` is the counterpart of the discrete-time [first-order condition](#eq:HVD-discFOC), {math}`\uFunc^{\prime}(\cNrm_{t})=\VFunc^{\prime}(\mNrm_{t})`, so the intuition for why the marginal utility of consumption should equal the marginal value of extra resources carries over to it.

:::{margin}
In discrete time the identity holds for market resources {math}`\mNrm_{t}`; as the period shrinks, the output produced within it vanishes and {math}`\mNrm_{t}` becomes {math}`\kNrm_{t}`, so in continuous time capital is the right measure.
:::

The costate equation says how the value of a unit of capital changes over time: its rate of change is the discount rate times the costate, less the derivative of the Hamiltonian with respect to the state variable. Capital appears in the Hamiltonian only in the accumulation term, so {math}`\partial\Ham/\partial\kNrm = \vk(\fFunc^{\prime}(\kNrm)-(\PopnGroRte+\deprRte))`, and the costate equation is

```{math}
:label: eq:lamgrow

\begin{gathered}\begin{aligned}
        \dot{\vk} & =  \discRte\vk - \partial\Ham/\partial\kNrm
\\      & =  \discRte\vk - \vk(\fFunc^{\prime}(\kNrm)-(\PopnGroRte+\deprRte))
\\      \dot{\vk}/\vk & =  \discRte-(\rfree-\PopnGroRte) .
\end{aligned}\end{gathered}
```

The accumulation equation for capital must also hold,

```{math}
:label: eq:accum

\dot{\kNrm} = \fFunc(\kNrm)-\cNrm-(\PopnGroRte+\deprRte)\kNrm,
```

the continuous-time counterpart of the [discrete-time accumulation equation](#eq:HVD-bellman), which we have previously called the Dynamic Budget Constraint.

(sec:HVD-CostateSource)=
## Where the Costate Equation Comes From

The costate equation is a first-order condition, as the condition for optimal consumption is: it is the condition for the best amount of capital to hold at each date. To see this, attach a multiplier to the accumulation equation at each date, and write it {math}`\vk e^{-\discRte t}`, so that {math}`\vk` is measured in utility at date {math}`t`. The planner then maximizes

```{math}
:label: eq:HVD-multiplierObjective

\begin{gathered}\begin{aligned}
        & \int_{0}^{\infty} \left(\uFunc(\cNrm) + \vk(\fFunc(\kNrm)-\cNrm-(\PopnGroRte+\deprRte)\kNrm - \dot{\kNrm})\right) e^{-\discRte t}\,dt
\\      & \qquad =  \int_{0}^{\infty} \left(\Ham(\kNrm,\cNrm,\vk) - \vk\dot{\kNrm}\right) e^{-\discRte t}\,dt ,
\end{aligned}\end{gathered}
```

which equals the objective on any path that satisfies the accumulation equation. The term in {math}`\dot{\kNrm}` is in the way, because capital's rate of change cannot be chosen apart from its level. Integrating that term by parts moves the time derivative from capital to the multiplier:

```{math}
-\int_{0}^{\infty} \vk\dot{\kNrm}\, e^{-\discRte t}\,dt = \vk(0)\kNrm(0) - \lim_{t \rightarrow \infty} e^{-\discRte t}\vk\kNrm + \int_{0}^{\infty} (\dot{\vk}-\discRte\vk)\kNrm\, e^{-\discRte t}\,dt .
```

So the planner maximizes

```{math}
:label: eq:HVD-multiplierByParts

\int_{0}^{\infty} \left(\Ham(\kNrm,\cNrm,\vk) + (\dot{\vk}-\discRte\vk)\kNrm\right) e^{-\discRte t}\,dt + \vk(0)\kNrm(0) - \lim_{t \rightarrow \infty} e^{-\discRte t}\vk\kNrm ,
```

in which consumption and capital can be chosen date by date. The first-order condition for {math}`\cNrm` is {math}`\partial\Ham/\partial\cNrm = 0`, [the condition for optimal consumption](#eq:uceqvk). The first-order condition for {math}`\kNrm` is

```{math}
:label: eq:HVD-costateFOC

\partial\Ham/\partial\kNrm + \dot{\vk} - \discRte\vk = 0 ,
```

which is [the costate equation](#eq:lamgrow). The limit term is the source of [the transversality condition](#eq:HVD-TVC). These steps show why the conditions take the form they do; {cite:t}`acemogluGrowth`, chapter 7, proves that an optimal path satisfies them.

Rearranged, the costate equation prices capital as an asset:

```{math}
:label: eq:HVD-costateAsset

\discRte\vk = \partial\Ham/\partial\kNrm + \dot{\vk} = \vk(\rfree-\PopnGroRte) + \dot{\vk} .
```

A unit of capital is worth {math}`\vk`, in utility. Holding it pays a dividend, {math}`\vk(\rfree-\PopnGroRte)`, which is capital's return per person valued in utility, and a capital gain, {math}`\dot{\vk}`. Along an optimal path the two add up to the return the planner requires on anything valued in utility, {math}`\discRte\vk`. If they came to more, saving more would raise the objective; if less, consuming more would. So when capital's return per person exceeds the time preference rate, {math}`\rfree-\PopnGroRte > \discRte`, the dividend more than pays the required return, and the price must be falling: {math}`\dot{\vk} < 0`. Since {math}`\vk = \uFunc^{\prime}(\cNrm)`, marginal utility is falling, so consumption is rising.

The same steps work for any problem with one state variable and one control. The Hamiltonian is the payoff plus the costate times the right-hand side of the accumulation equation; the control maximizes it; and the costate satisfies {math}`\dot{\vk} = \discRte\vk - \partial\Ham/\partial\kNrm`, with the problem's own discount rate in place of {math}`\discRte`. [The RCK chapter](#sec:RamseyCassKoopmans) applies them to the model with productivity growth.

Two derivations below reach the costate equation by other routes: as [the limit of the discrete-time Euler equation](#sec:HVD-CostateLimit), and, from [the HJB equation](#eq:HVD-hjb), by the envelope theorem.

(sec:HVD-CostateLimit)=
## The Costate Equation as a Limit

Up to now in this book we haven't thought very much about what the
time period is. Generally, we have expressed things in terms of
yearly rates, so that for example we might choose {math}`\Rfree=1.04` and
{math}`\DiscFac=1/1.04` to represent an interest rate of
4 percent and a discount rate of 4 percent.

One of the attractive features of the time-consistent model we have
been using is that it generates self-similar behavior as the time interval is
changed. A quarterly version of the model takes the fourth roots, {math}`\Rfree=1.04^{1/4} \approx 1.0099` and {math}`\DiscFac=1.04^{-1/4}`, and implies
consumption of almost exactly 1/4 of the amount implied by the annual
model, so that four quarters of such behavior would aggregate to the
prediction of the annual model. In general, dividing the year into {math}`J` periods makes the per-period factors the {math}`J`th roots of the annual ones.

In this model the per-period factors are {math}`\DiscFac = e^{-\discRte/J}` and {math}`\Rfree_{t+1} \approx e^{(\rfree-\PopnGroRte)/J}`. Taking logs of the [discrete-time Euler equation](#eq:HVD-discEuler),

```{math}
\lnat \VFunc^{\prime}(\mNrm_{t+1}) - \lnat \VFunc^{\prime}(\mNrm_{t}) = -\lnat \DiscFac - \lnat \Rfree_{t+1} \approx (\discRte-(\rfree-\PopnGroRte))/J,
```

and multiplying by {math}`J`,

```{math}
:label: eq:vpk

J(\lnat \VFunc^{\prime}(\mNrm_{t+1}) - \lnat \VFunc^{\prime}(\mNrm_{t})) \approx \discRte-(\rfree-\PopnGroRte) .
```

The left side is the change in {math}`\lnat \VFunc^{\prime}` over one period, expressed at an annual rate. As {math}`J \rightarrow \infty`, {math}`\mNrm_{t}` becomes {math}`\kNrm`, {math}`\VFunc^{\prime}` becomes {math}`\VFuncCts'`, and the left side becomes {math}`(d/dt)\lnat \VFuncCts'(\kNrm) = \dot{\vk}/\vk`. The approximations become exact in the limit, which leaves [the costate equation](#eq:lamgrow). So the costate equation of the Hamiltonian method is the discrete-time condition {math}`\VFunc^{\prime}(\mNrm_{t})=\DiscFac\Rfree_{t+1}\VFunc^{\prime}(\mNrm_{t+1})`, taken to continuous time.

## The Transversality Condition

Finally, the transversality condition is

```{math}
:label: eq:HVD-TVC

\lim_{t \rightarrow \infty} e^{-\discRte t} \vk \kNrm = 0
```

and its discrete-time counterpart is

```{math}
:label: eq:HVD-discTVC

\lim_{t \rightarrow \infty} \DiscFac^{t} \uFunc^{\prime}(\cNrm_{t}) \kNrm_{t} = 0.
```

By the discrete-time conditions, for any utility function, {math}`\DiscFac^{t}\uFunc^{\prime}(\cNrm_{t}) = \uFunc^{\prime}(\cNrm_{0})/\prod_{s=1}^{t}\Rfree_{s}`, so the condition says {math}`\lim_{t \rightarrow \infty} \kNrm_{t}/\prod_{s=1}^{t}\Rfree_{s} = 0`: the present value of capital in the far future is zero. (With a constant {math}`\Rfree` it reads {math}`\lim_{t \rightarrow \infty} \Rfree^{-t}\kNrm_{t} = 0`.) In continuous time, the costate equation gives {math}`e^{-\discRte t}\vk = \vk(0)e^{-\int_{0}^{t}(\rfree_{\tau}-\PopnGroRte)\,d\tau}`, so the condition is {math}`\lim_{t \rightarrow \infty} e^{-\int_{0}^{t}(\rfree_{\tau}-\PopnGroRte)\,d\tau}\kNrm = 0`.

The constraint {math}`\kNrm > 0`, like the no-Ponzi condition in the consumer's problem, rules out ending with negative wealth in present value; the transversality condition, an optimality condition, rules out ending with positive wealth in present value, which would be capital never consumed. Together they make the intertemporal budget constraint hold with equality.

Among the infinite number of time paths of {math}`\cNrm` and {math}`\kNrm` that
satisfy the first-order conditions above, only one also satisfies the
constraint {math}`\kNrm > 0` and this transversality condition. A path that starts
with consumption too high runs capital to zero in finite time; one that starts
too low accumulates capital past the golden rule, where its return
{math}`\rfree-\PopnGroRte` is negative, so the transversality condition fails.

## Consumption Growth

Now differentiate [the condition for optimal consumption](#eq:uceqvk) with respect to time,

```{math}
\dot{\cNrm} \uFunc^{\prime\prime}(\cNrm) =  \dot{\vk} ,
```

divide by {math}`\vk = \uFunc^{\prime}(\cNrm)`, and use [the costate equation](#eq:lamgrow):

```{math}
:label: eq:HVD-cdot

\begin{gathered}\begin{aligned}
        \frac{\dot{\cNrm} \uFunc^{\prime\prime}(\cNrm)}{\uFunc^{\prime}(\cNrm)} & =  \discRte-(\rfree-\PopnGroRte)  \\
        \dot{\cNrm} & =  -\frac{\uFunc^{\prime}(\cNrm)}{\uFunc^{\prime\prime}(\cNrm)} (\rfree-\PopnGroRte-\discRte) .
\end{aligned}\end{gathered}
```

For a CRRA utility function {math}`\uFunc(\cNrm)=\cNrm^{1-\CRRA}/(1-\CRRA)`, {math}`-\uFunc^{\prime\prime}(\cNrm) \cNrm/\uFunc^{\prime}(\cNrm) = \CRRA`, so this becomes

```{math}
:label: eq:HVD-cgrow

\dot{\cNrm}/\cNrm = \CRRA^{-1}(\rfree-\PopnGroRte-\discRte) ,
```

the counterpart of the discrete-time {math}`\cNrm_{t+1}/\cNrm_{t} = (\DiscFac\Rfree_{t+1})^{1/\CRRA}`.

## The Hamilton-Jacobi-Bellman Equation

Modern treatments write a continuous-time problem like this one as a single equation for its value function, the Hamilton-Jacobi-Bellman (HJB) equation:

```{math}
:label: eq:HVD-hjb

\discRte \VFuncCts(\kNrm) = \max_{\cNrm} \{\uFunc(\cNrm) + \VFuncCts'(\kNrm)(\fFunc(\kNrm)-\cNrm-(\PopnGroRte+\deprRte)\kNrm)\} = \max_{\cNrm} \Ham(\kNrm,\cNrm,\VFuncCts'(\kNrm)) .
```

It is the [Bellman equation](#eq:HVD-bellman) taken to continuous time. Read as an asset-pricing equation, it says that the return required on the value of the problem, {math}`\discRte \VFuncCts(\kNrm)`, equals the dividend, the flow of utility {math}`\uFunc(\cNrm)`, plus the capital gain, {math}`\VFuncCts'(\kNrm)\dot{\kNrm}`. Its maximand is the current-value Hamiltonian with the costate set to {math}`\vk = \VFuncCts'(\kNrm)`, hence the "Hamilton" in its name. Its first-order condition is [the condition for optimal consumption](#eq:uceqvk); and differentiating it with respect to {math}`\kNrm`, by the envelope theorem, gives {math}`\discRte \VFuncCts'(\kNrm) = \VFuncCts''(\kNrm)\dot{\kNrm} + \VFuncCts'(\kNrm)(\rfree-\PopnGroRte)`, which, since {math}`\dot{\vk} = \VFuncCts''(\kNrm)\dot{\kNrm}`, is [the costate equation](#eq:lamgrow). The Hamiltonian's conditions describe the optimal path from one starting point; the HJB equation describes the whole value function at once, which is what many numerical methods solve for.

Benjamin Moll's [lecture notes on HJB equations](https://benjaminmoll.com/wp-content/uploads/2019/07/Lecture3_2149.pdf) derive the equation from the discrete-time Bellman equation of the neoclassical growth model and show its connection to the Hamiltonian; Wikipedia's [article on the HJB equation](https://en.wikipedia.org/wiki/Hamilton%E2%80%93Jacobi%E2%80%93Bellman_equation) states it in general. {cite:t}`achdouHACT` write the problem of each household facing uninsurable income risk as an HJB equation and the distribution of wealth as a Kolmogorov forward equation, which makes a heterogeneous-agent model a system of two partial differential equations; theirs is the form much of the modern continuous-time literature in macroeconomics uses.

## Summary

[The summary table](#tab:HVD-Summary) sets each condition of the continuous-time solution beside its discrete-time counterpart (consumption growth for CRRA utility).

:::{list-table} The continuous-time conditions beside their discrete-time counterparts
:header-rows: 1
:name: tab:HVD-Summary

*   -
    -   Continuous time
    -   Discrete time
*   -   Consumption
    -   {math}`\uFunc^{\prime}(\cNrm)=\vk=\VFuncCts'(\kNrm)`
    -   {math}`\uFunc^{\prime}(\cNrm_{t})=\VFunc^{\prime}(\mNrm_{t})`
*   -   Euler equation
    -   {math}`\dot{\vk}/\vk=\discRte-(\rfree-\PopnGroRte)`
    -   {math}`\VFunc^{\prime}(\mNrm_{t})=\DiscFac\Rfree_{t+1}\VFunc^{\prime}(\mNrm_{t+1})`
*   -   Resources
    -   {math}`\dot{\kNrm}=\fFunc(\kNrm)-\cNrm-(\PopnGroRte+\deprRte)\kNrm`
    -   {math}`\kNrm_{t+1}=(\mNrm_{t}-\cNrm_{t})/(1+\PopnGroRte)`
*   -   Transversality
    -   {math}`\lim_{t\rightarrow\infty}e^{-\discRte t}\vk\kNrm=0`
    -   {math}`\lim_{t\rightarrow\infty}\DiscFac^{t}\uFunc^{\prime}(\cNrm_{t})\kNrm_{t}=0`
*   -   Consumption growth
    -   {math}`\dot{\cNrm}/\cNrm=\CRRA^{-1}(\rfree-\PopnGroRte-\discRte)`
    -   {math}`\cNrm_{t+1}/\cNrm_{t}=(\DiscFac\Rfree_{t+1})^{1/\CRRA}`
:::
