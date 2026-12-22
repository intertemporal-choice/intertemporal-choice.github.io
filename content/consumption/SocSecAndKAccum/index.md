(sec:SocSecAndKAccum)=
# Social Security and Capital Accumulation

Consider a household with a 2-period lifetime, whose optimization problem is written in the most general way possible, with the last line reflecting the assumption that no labor income is earned in period 2:

```{math}
\begin{aligned}
\vFunc(\bNrm_{1,t}) & = \max_{\{\cNrm_{1,t}\}} ~~ \uFunc(\cNrm_{1,t}) + \DiscFac \uFunc(\cNrm_{2,t+1}) \\
& \text{s.t.} \\
\yNrm_{1,t} & = (\Wage_{1,t}-\taxNetTrans_{1,t}) \\
\aNrm_{1,t} & = \yNrm_{1,t} - \cNrm_{1,t}
\end{aligned}
```

and, when old,

```{math}
\begin{aligned}
\yNrm_{2,t+1} & = (\Wage_{2,t+1}-\taxNetTrans_{2,t+1}) = -\taxNetTrans_{2,t+1} \\
\cNrm_{2,t+1} & = \Rfree_{t+1} \aNrm_{1,t}+\yNrm_{2,t+1}.
\end{aligned}
```

Under logarithmic utility, the [Fisher two-period model](#sec:2PeriodLCModel) section shows that the solution to this problem is

```{math}
:label: eq:c1

\cNrm_{1,t} = \left(\frac{\yNrm_{1,t}+\yNrm_{2,t+1}/\Rfree_{t+1}}{1+\DiscFac}\right).
```

The only role of government in this economy is to run a Social Security program. Suppose that initially this economy had no Social Security system and we are interested in the effects of introducing a Pay-As-You-Go Social Security system that is expected to remain a constant size from generation to generation from now on: {math}`\taxNetTrans_{2,t+1} = -\taxNetTrans_{1,t+1}` while {math}`\taxNetTrans_{1,t+1} = \taxNetTrans_{1,t}`, so that taxes are greater than transfers when young and transfers are greater than taxes when old.

The effects of Social Security on first period consumption can be seen by writing out explicitly the value for {math}`\cNrm_{1,t}` from equation {eq}`eq:c1`, substituting the definitions of {math}`\yNrm_{1,t}` and {math}`\yNrm_{2,t+1}`:

```{math}
\begin{aligned}
\cNrm_{1,t} & = \left(\Wage_{1,t}-\taxNetTrans_{1,t}-\taxNetTrans_{2,t+1}/\Rfree_{t+1}\right)/(1+\DiscFac) \\
& = \left(\Wage_{1,t}-\underbrace{\rfree_{t+1}\taxNetTrans_{1,t}/\Rfree_{t+1}}_{\text{consume less b/c poorer}}\right)/(1+\DiscFac)
\end{aligned}
```

where the expression with the underbrace comes from the effect of introducing a constant-sized PAYG Social Security system in the [generational accounts](#sec:GenAcctsAndGov) section. If taxes paid when young {math}`\taxNetTrans_{1,t}` are positive (as they are after the introduction of the Social Security system) and the interest rate is positive, the expression with the underbrace is a positive number, and since it is being subtracted from {math}`\Wage_{1,t}` it is clear that consumption in the first period of life will *decline* with the introduction of the Social Security system. The reason is that the household is poorer in a lifetime sense: the rate of return on Social Security contributions is lower than the market interest rate.

Does the decline in consumption mean the saving rate rises? No: saving is *after-tax* income minus consumption, and net taxes on the young have risen. For saving we have

```{math}
\begin{aligned}
\aNrm_{1,t} & = \overbrace{(\Wage_{1,t}-\taxNetTrans_{1,t})}^{\text{Less after-tax income}} - \overbrace{\cNrm_{1,t}}^{\text{Lower consumption b/c poorer}} \\
& = \Wage_{1,t}(1-1/(1+\DiscFac)) - \taxNetTrans_{1,t}+ [r_{t+1}\taxNetTrans_{1,t}/\Rfree_{t+1}]/(1+\DiscFac) \\
& = \Wage_{1,t}\left(\frac{\DiscFac}{1+\DiscFac}\right)-\taxNetTrans_{1,t}\left(1-\frac{r_{t+1}}{\Rfree_{t+1}(1+\DiscFac)}\right)
\end{aligned}
```

or, over a common denominator,

```{math}
\begin{aligned}
\aNrm_{1,t} & = \Wage_{1,t}\left(\frac{\DiscFac}{1+\DiscFac}\right)-\taxNetTrans_{1,t}\left(\frac{\Rfree_{t+1}(1+\DiscFac)-r_{t+1}}{\Rfree_{t+1}(1+\DiscFac)}\right) \\
& = \Wage_{1,t}\left(\frac{\DiscFac}{1+\DiscFac}\right)-\taxNetTrans_{1,t}\left(\frac{1+\Rfree_{t+1}\DiscFac}{\Rfree_{t+1}(1+\DiscFac)}\right).
\end{aligned}
```

So if {math}`\taxNetTrans_{1,t}>0` then saving is less than before the introduction of Social Security.

Now consider the implications in a {cite:t}`diamond:olg` OLG model where saving is the source of capital accumulation. Suppose there is no population growth so that

```{math}
\begin{aligned}
K_{t+1} & = \aNrm_{1,t} \\
& = \Wage_{1,t}\left(\frac{\DiscFac}{1+\DiscFac}\right)-\taxNetTrans_{1,t}\left(\frac{1+\Rfree_{t+1}\DiscFac}{\Rfree_{t+1}(1+\DiscFac)}\right) \\
& = (1-\kapShare)K^{\kapShare}_{t} \left(\frac{\DiscFac}{1+\DiscFac}\right)-\taxNetTrans_{1,t}\left(\frac{1+\Rfree_{t+1}\DiscFac}{\Rfree_{t+1}(1+\DiscFac)}\right) \\
& = \mathcal{Q} K^{\kapShare}_{t} -\taxNetTrans_{1,t}\left(\frac{1+\Rfree_{t+1}\DiscFac}{\Rfree_{t+1}(1+\DiscFac)}\right)
\end{aligned}
```

where {math}`\mathcal{Q}=(1-\kapShare)\DiscFac/(1+\DiscFac)` as before in the [Diamond OLG model](#sec:OLGModel) section.

Thus the capital accumulation curve is shifted down (the figure simplifies by assuming a constant downward shift, though strictly speaking {math}`\Rfree_{t+1}` depends on {math}`k_{t+1}`). The dynamics of the introduction of Social Security are captured in the figure, under the assumption that the economy was at its steady-state equilibrium level {math}`\Steady{\kNrm}` before the Social Security system was introduced. The effect of introduction is an immediate increase in consumption, as the old generation spends everything it gets and the young generation doesn't need to do as much retirement saving as before. Over time the economy will converge to its new, lower level of capital {math}`\Steady{\kNrm}_{\geq}`.

:::{margin}
(SocSecAndKAccum-FigureNotebook)=
This chapter's figure is drawn by its [figure notebook](SocSecAndKAccum.ipynb). Run it in your browser, with nothing to install, in [JupyterLite](https://intertemporal-choice.github.io/lite/notebooks/index.html?path=SocSecAndKAccum.ipynb), or open it in [Colab](https://colab.research.google.com/github/intertemporal-choice/intertemporal-choice.github.io/blob/main/content/consumption/SocSecAndKAccum/SocSecAndKAccum.ipynb) or [Binder](https://mybinder.org/v2/gh/intertemporal-choice/intertemporal-choice.github.io/main?labpath=content/consumption/SocSecAndKAccum/SocSecAndKAccum.ipynb).
:::

:::{figure} figures/SocSecAndKAccum.png
:name: fig:SocSecAndKAccum
:class: note-under

Convergence of OLG Economy After Intro of Social Security

Note: With a capital share of a third, a discount factor of 0.96 a year and no population growth, a generation being 36 years. The young pay the old a tenth of the wage in the old steady state, and the interest factor is held at its old value. [[live version]](#SocSecAndKAccum-FigureNotebook)
:::

The [Diamond OLG chapter's notebook](../OLGModel/OLGModel.ipynb) traces the introduction of Social Security with sliders for the size of the contributions, the capital share and patience. It also draws the exact curve, with {math}`\Rfree_{t+1}` moving with capital: the simplification overstates the fall in capital, 33 percent instead of 30 with contributions of a tenth of the wage, and with contributions of a fifth it finds no steady state where the exact model has one. Run it in your browser, in [JupyterLite](https://intertemporal-choice.github.io/lite/notebooks/index.html?path=OLGModel.ipynb).
