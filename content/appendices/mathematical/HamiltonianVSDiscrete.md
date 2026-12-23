(sec:HamiltonianVSDiscrete)=
# Ramsey Growth in Discrete and Continuous Time

This appendix shows that the conditions of the Hamiltonian method, which the growth chapters of this book use to solve their models in continuous time, are the conditions of the discrete-time Bellman approach used so far, with the period shrunk to an instant. The model is the Ramsey/Cass-Koopmans (RCK) growth model without productivity growth. [The summary table](#tab:HVD-Summary) sets the two sets of conditions side by side. The Bellman equation itself, taken to continuous time, is the Hamilton-Jacobi-Bellman (HJB) equation, the form in which modern macroeconomics usually writes such problems.

## The Problem, in Discrete and Continuous Time

An economy produces output per person {math}`\prodFunc(\kNrm)` from capital per person {math}`\kNrm`. A social planner chooses consumption per person, {math}`\cNrm`, at every date from the present moment (date 0) into the infinite future, to maximize the discounted sum of the utility it yields, {math}`\uFunc(\cNrm)`. Output that is not consumed adds to capital. Depreciation, at rate {math}`\deprRte`, and population growth, at rate {math}`\PopnGroRte`, which spreads capital over more people, reduce capital per person.

:::{margin}
The population growth rate is written {math}`\PopnGroRte`: {math}`\PopnGroFac` is the population's growth factor and {math}`\lnat` is the natural log, so {math}`\PopnGroRte = \log \PopnGroFac`. In discrete time, where the population grows by the factor {math}`\PopnGroFac` a year, {math}`\PopnGroRte` stands for the net rate {math}`\PopnGroFac-1`, which it approximates when growth is slow.
:::

In discrete time, measure the state at the start of period {math}`t` by market resources, {math}`\mNrm_{t} = \prodFunc(\kNrm_{t}) + (1-\deprRte)\kNrm_{t}`: the period's output plus the capital left after depreciation. What is not consumed becomes the next period's capital, shared among a population larger by the factor {math}`1+\PopnGroRte`; earlier chapters called such an accumulation equation the Dynamic Budget Constraint. With discount factor {math}`\DiscFac` the planner maximizes {math}`\sum_{t=0}^{\infty}\DiscFac^{t}\uFunc(\cNrm_{t})`, so the value function {math}`\VFunc(\mNrm_{t})` satisfies the Bellman equation:

```{math}
:label: eq:HVD-bellman

\begin{gathered}\begin{aligned}
        \kNrm_{t+1} & =  (\mNrm_{t}-\cNrm_{t})/(1+\PopnGroRte)
\\      \VFunc(\mNrm_{t}) & =  \max_{\cNrm_{t}} \{\uFunc(\cNrm_{t}) + \DiscFac \VFunc(\mNrm_{t+1})\} .
\end{aligned}\end{gathered}
```

A unit of resources not consumed in period {math}`t` adds {math}`\Rfree_{t+1} \equiv (1+\prodFunc^{\prime}(\kNrm_{t+1})-\deprRte)/(1+\PopnGroRte)` to {math}`\mNrm_{t+1}`: the gross return, per person, on saving. So, as in the consumer's problem, the first-order condition, {math}`\uFunc^{\prime}(\cNrm_{t}) = \DiscFac\Rfree_{t+1}\VFunc^{\prime}(\mNrm_{t+1})`, and [the envelope theorem](#sec:Envelope) give the condition for optimal consumption and the Euler equation:

```{math}
:label: eq:HVD-discConditions

\begin{gathered}\begin{aligned}
        \uFunc^{\prime}(\cNrm_{t}) & =  \VFunc^{\prime}(\mNrm_{t})
\\      \VFunc^{\prime}(\mNrm_{t}) & =  \DiscFac \Rfree_{t+1} \VFunc^{\prime}(\mNrm_{t+1}) .
\end{aligned}\end{gathered}
```

In continuous time, the planner chooses the path of consumption that solves

```{math}
:label: eq:HVD-maxprob

\max \int_{0}^{\infty} \uFunc(\cNrm) e^{-\discRte t}\,dt
```

subject to the accumulation equation

```{math}
:label: eq:accum

\dot{\kNrm} = \prodFunc(\kNrm) - \cNrm - (\PopnGroRte+\deprRte)\kNrm ,
```

with capital at date 0, {math}`\kNrm(0)`, given and {math}`\kNrm > 0` at every date. A dot marks a derivative with respect to time, {math}`\discRte` is the time preference rate, and every variable is a function of time whose argument {math}`t` is omitted. Time is measured in years, so each rate is an annual rate. Write {math}`\rfree \equiv \prodFunc^{\prime}(\kNrm)-\deprRte` for the net return on capital, so that {math}`\rfree-\PopnGroRte` is its return per person, net of the dilution that population growth brings.

This is the discrete-time problem with the period shrunk to an instant. To see it, divide the year into {math}`J` periods, and measure output, consumption and utility as flows per year, as the continuous-time problem does. A period's flows, depreciation, population growth and discounting are then {math}`1/J` of a year's, and the discrete-time problem is

```{math}
:label: eq:HVD-bellmanJ

\begin{gathered}\begin{aligned}
        \mNrm_{t} & =  \prodFunc(\kNrm_{t})/J + (1-\deprRte/J)\kNrm_{t} , \qquad \kNrm_{t+1} = (\mNrm_{t}-\cNrm_{t}/J)/(1+\PopnGroRte/J)
\\      \VFunc(\mNrm_{t}) & =  \max_{\cNrm_{t}} \{\uFunc(\cNrm_{t})/J + \DiscFac \VFunc(\mNrm_{t+1})\} , \qquad \DiscFac = e^{-\discRte/J} ,
\end{aligned}\end{gathered}
```

which is the problem as first stated when {math}`J = 1`. Period {math}`t` begins at date {math}`t/J`, so {math}`\DiscFac^{t} = e^{-\discRte t/J}` is the continuous-time objective's discount factor at that date, and the planner's objective, {math}`\sum_{t=0}^{\infty}\DiscFac^{t}\uFunc(\cNrm_{t})/J`, becomes the integral as {math}`J \rightarrow \infty`. Substituting for {math}`\mNrm_{t}` in the equation for {math}`\kNrm_{t+1}` gives

```{math}
J(\kNrm_{t+1}-\kNrm_{t}) = (\prodFunc(\kNrm_{t})-\cNrm_{t}-(\PopnGroRte+\deprRte)\kNrm_{t})/(1+\PopnGroRte/J) ,
```

whose left side, the change in capital at an annual rate, becomes {math}`\dot{\kNrm}`, and whose divisor becomes 1: the continuous-time accumulation equation.

(sec:HVD-CostateLimit)=
## The Conditions as the Period Shrinks

With {math}`J` periods in the year, {math}`1/J` cancels from the first-order condition of [the Bellman equation](#eq:HVD-bellmanJ), so the two discrete-time conditions keep their form, with {math}`\Rfree_{t+1} = (1+\rfree/J)/(1+\PopnGroRte/J)`, where {math}`\rfree` is the net return on next period's capital, {math}`\prodFunc^{\prime}(\kNrm_{t+1})-\deprRte`. As {math}`J \rightarrow \infty`, what is produced and what depreciates within a period vanish, so {math}`\mNrm_{t}` becomes {math}`\kNrm`, and the value function becomes a function of capital, {math}`\VFuncCts(\kNrm)`: a curly V, to parallel the roman V of the discrete-time value function. The condition for optimal consumption becomes {math}`\uFunc^{\prime}(\cNrm) = \VFuncCts'(\kNrm)`: the marginal utility of consumption equals the marginal value of capital. Call that value {math}`\vk \equiv \VFuncCts'(\kNrm)`, as in [the Abel-Hayashi model of investment](#sec:qModel), where {math}`\vk` was the value to a firm of one more unit of capital.

The Euler equation says how {math}`\vk` changes over time. Rearranged, it says that the marginal value of resources grows by the factor {math}`1/(\DiscFac\Rfree_{t+1})` from one period to the next: it falls when the return on saving outweighs impatience, {math}`\DiscFac\Rfree_{t+1} > 1`. Since {math}`\DiscFac = e^{-\discRte/J}` and {math}`\Rfree_{t+1} \approx e^{(\rfree-\PopnGroRte)/J}`,

```{math}
:label: eq:vpk

\VFunc^{\prime}(\mNrm_{t+1})/\VFunc^{\prime}(\mNrm_{t}) = 1/(\DiscFac\Rfree_{t+1}) \approx e^{(\discRte-(\rfree-\PopnGroRte))/J} .
```

In each {math}`J`th of a year the marginal value of resources grows by this factor, which is growth at the annual rate {math}`\discRte-(\rfree-\PopnGroRte)`. As {math}`J \rightarrow \infty` the approximation becomes exact, and the marginal value of capital grows at the rate {math}`\dot{\vk}/\vk = \discRte-(\rfree-\PopnGroRte)`: the time preference rate less capital's return per person.

## The Hamiltonian's Conditions

The Hamiltonian method reaches these conditions without the detour through discrete time. It works with a costate variable. Since the costate is the Lagrange multiplier on the budget constraint for capital accumulation (the accumulation equation), it reveals the value of having one more unit of capital: it is {math}`\vk = \VFuncCts'(\kNrm)`. The current-value Hamiltonian is the payoff plus the costate times the right-hand side of the accumulation equation,

```{math}
:label: eq:hamilt

\Ham(\kNrm,\cNrm,\vk) = \uFunc(\cNrm) + (\prodFunc(\kNrm)-\cNrm-(\PopnGroRte+\deprRte)\kNrm)\vk ,
```

which is the utility of this instant's consumption plus this instant's addition to capital, valued at {math}`\vk`: like the maximand of the Bellman equation, it weighs what consumption yields now against the value of what saving leaves for later, and [the HJB equation](#eq:HVD-hjb) makes the parallel exact. Here {math}`\kNrm` is the state variable and {math}`\cNrm` is the control variable. ("Current-value" means that {math}`\vk` is measured in utility at date {math}`t`, not discounted to date 0.) An optimal path satisfies four conditions:

- optimization: the control maximizes the Hamiltonian at each date, {math}`\partial\Ham/\partial\cNrm = 0`;
- the costate equation: {math}`\dot{\vk} = \discRte\vk - \partial\Ham/\partial\kNrm`;
- the state equation: {math}`\dot{\kNrm} = \partial\Ham/\partial\vk`, which restates the accumulation equation;
- transversality: {math}`\lim_{t \rightarrow \infty} e^{-\discRte t}\vk\kNrm = 0`.

Here {math}`\partial\Ham/\partial\cNrm = \uFunc^{\prime}(\cNrm)-\vk`, so optimization is the condition for optimal consumption,

```{math}
:label: eq:uceqvk

\uFunc^{\prime}(\cNrm) = \vk = \VFuncCts'(\kNrm) ,
```

and {math}`\partial\Ham/\partial\kNrm = \vk(\prodFunc^{\prime}(\kNrm)-(\PopnGroRte+\deprRte))`, so the costate equation is

```{math}
:label: eq:lamgrow

\begin{gathered}\begin{aligned}
        \dot{\vk} & =  \discRte\vk - \vk(\prodFunc^{\prime}(\kNrm)-(\PopnGroRte+\deprRte))
\\      \dot{\vk}/\vk & =  \discRte-(\rfree-\PopnGroRte) ,
\end{aligned}\end{gathered}
```

the discrete-time Euler equation taken to continuous time. [The transversality condition](#eq:HVD-TVC) has a discrete-time counterpart too. Other problems with one state variable and one control are solved the same way, each with its own payoff, accumulation equation and discount rate; [the RCK chapter](#sec:RamseyCassKoopmans) does so for the model with productivity growth. {cite:t}`acemogluGrowth`, chapter 7, proves that an optimal path satisfies the four conditions.

## Consumption Growth

Differentiating [the condition for optimal consumption](#eq:uceqvk) with respect to time gives {math}`\dot{\cNrm} \uFunc^{\prime\prime}(\cNrm) = \dot{\vk}`. Dividing by {math}`\vk = \uFunc^{\prime}(\cNrm)` and using [the costate equation](#eq:lamgrow),

```{math}
:label: eq:HVD-cdot

\dot{\cNrm} \uFunc^{\prime\prime}(\cNrm)/\uFunc^{\prime}(\cNrm) = \discRte-(\rfree-\PopnGroRte) .
```

For a CRRA utility function {math}`\uFunc(\cNrm)=\cNrm^{1-\CRRA}/(1-\CRRA)`, {math}`-\uFunc^{\prime\prime}(\cNrm) \cNrm/\uFunc^{\prime}(\cNrm) = \CRRA`, so this becomes

```{math}
:label: eq:HVD-cgrow

\dot{\cNrm}/\cNrm = \CRRA^{-1}(\rfree-\PopnGroRte-\discRte) ,
```

the counterpart of the discrete-time {math}`\cNrm_{t+1}/\cNrm_{t} = (\DiscFac\Rfree_{t+1})^{1/\CRRA}`, which the two discrete-time conditions give as in [the perfect foresight model](#eq:PFCRRA-cgrow). Consumption grows when capital's return per person exceeds the time preference rate.

## The Transversality Condition

The transversality condition and its discrete-time counterpart are

```{math}
:label: eq:HVD-TVC

\lim_{t \rightarrow \infty} e^{-\discRte t} \vk \kNrm = 0 \qquad \text{and} \qquad \lim_{t \rightarrow \infty} \DiscFac^{t} \uFunc^{\prime}(\cNrm_{t}) \kNrm_{t} = 0 .
```

By the discrete-time conditions, {math}`\DiscFac^{t}\uFunc^{\prime}(\cNrm_{t}) = \uFunc^{\prime}(\cNrm_{0})/\prod_{s=1}^{t}\Rfree_{s}`, so the discrete-time condition says {math}`\lim_{t \rightarrow \infty} \kNrm_{t}/\prod_{s=1}^{t}\Rfree_{s} = 0`: the present value of capital in the far future is zero. (With a constant {math}`\Rfree` it reads {math}`\lim_{t \rightarrow \infty} \Rfree^{-t}\kNrm_{t} = 0`.) The continuous-time condition says the same: the costate equation gives {math}`e^{-\discRte t}\vk = \vk(0)e^{-\int_{0}^{t}(\rfree_{\tau}-\PopnGroRte)\,d\tau}`, whose exponential is the counterpart of {math}`1/\prod_{s=1}^{t}\Rfree_{s}`.

The constraint {math}`\kNrm > 0`, like the no-Ponzi condition in [the consumer's problem](#eq:PFCRRA-maxprob), rules out ending with negative wealth in present value; the transversality condition, an optimality condition, rules out ending with positive wealth in present value, which would be capital never consumed. Together they make the intertemporal budget constraint hold with equality.

Infinitely many paths of {math}`\cNrm` and {math}`\kNrm` satisfy the other three conditions, one for each level of consumption at date 0, and only one also satisfies the constraint {math}`\kNrm > 0` and the transversality condition. A path that starts with consumption too high runs capital to zero in finite time; one that starts too low accumulates capital past the golden rule, where {math}`\rfree = \PopnGroRte`, so its return per person {math}`\rfree-\PopnGroRte` turns negative and the transversality condition fails.

## The Hamilton-Jacobi-Bellman Equation

The Bellman equation can be taken to continuous time too. As the period shrinks, {math}`\mNrm_{t}` becomes {math}`\kNrm` and capital changes by {math}`\dot{\kNrm}/J` in a period, so [the Bellman equation with {math}`J` periods in the year](#eq:HVD-bellmanJ) becomes

```{math}
\VFuncCts(\kNrm) \approx \max_{\cNrm} \{\uFunc(\cNrm)/J + e^{-\discRte/J}\,\VFuncCts(\kNrm+\dot{\kNrm}/J)\} .
```

Since {math}`e^{-\discRte/J} \approx 1-\discRte/J` and {math}`\VFuncCts(\kNrm+\dot{\kNrm}/J) \approx \VFuncCts(\kNrm)+\VFuncCts'(\kNrm)\dot{\kNrm}/J`, subtracting {math}`\VFuncCts(\kNrm)` from both sides, multiplying by {math}`J` and letting {math}`J \rightarrow \infty` leaves the Hamilton-Jacobi-Bellman (HJB) equation:

```{math}
:label: eq:HVD-hjb

\discRte \VFuncCts(\kNrm) = \max_{\cNrm} \{\uFunc(\cNrm) + \VFuncCts'(\kNrm)(\prodFunc(\kNrm)-\cNrm-(\PopnGroRte+\deprRte)\kNrm)\} = \max_{\cNrm} \Ham(\kNrm,\cNrm,\VFuncCts'(\kNrm)) .
```

Its maximand is the current-value Hamiltonian with the costate set to {math}`\vk = \VFuncCts'(\kNrm)`, hence the "Hamilton" in its name. The optimization condition and the costate equation follow from the HJB equation by the two steps that gave the discrete-time conditions from the Bellman equation. Its first-order condition is [the condition for optimal consumption](#eq:uceqvk); and differentiating the HJB equation with respect to {math}`\kNrm`, by the envelope theorem, gives {math}`\discRte \VFuncCts'(\kNrm) = \VFuncCts''(\kNrm)\dot{\kNrm} + \VFuncCts'(\kNrm)(\rfree-\PopnGroRte)`, which is [the costate equation](#eq:lamgrow), since {math}`\vk = \VFuncCts'(\kNrm)` changes over time only as {math}`\kNrm` does, so that {math}`\dot{\vk} = \VFuncCts''(\kNrm)\dot{\kNrm}`. The Hamiltonian's conditions describe the optimal path from one starting point; the HJB equation describes the whole value function at once, which is what many numerical methods solve for. Benjamin Moll's [lecture notes on HJB equations](https://benjaminmoll.com/wp-content/uploads/2019/07/Lecture3_2149.pdf) derive the equation with more care.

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
    -   {math}`\dot{\kNrm}=\prodFunc(\kNrm)-\cNrm-(\PopnGroRte+\deprRte)\kNrm`
    -   {math}`\kNrm_{t+1}=(\mNrm_{t}-\cNrm_{t})/(1+\PopnGroRte)`
*   -   Transversality
    -   {math}`\lim_{t\rightarrow\infty}e^{-\discRte t}\vk\kNrm=0`
    -   {math}`\lim_{t\rightarrow\infty}\DiscFac^{t}\uFunc^{\prime}(\cNrm_{t})\kNrm_{t}=0`
*   -   Consumption growth
    -   {math}`\dot{\cNrm}/\cNrm=\CRRA^{-1}(\rfree-\PopnGroRte-\discRte)`
    -   {math}`\cNrm_{t+1}/\cNrm_{t}=(\DiscFac\Rfree_{t+1})^{1/\CRRA}`
:::
