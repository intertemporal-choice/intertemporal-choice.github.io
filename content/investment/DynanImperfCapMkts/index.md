(sec:DynanImperfCapMkts)=
# Investment and Capital Market Imperfections

The chapter's [notebook](DynanImperfCapMkts.ipynb) draws its figure of credit spreads from Moody's bond yields; open it in [Colab](https://colab.research.google.com/github/intertemporal-choice/intertemporal-choice.github.io/blob/main/content/investment/DynanImperfCapMkts/DynanImperfCapMkts.ipynb) or [Binder](https://mybinder.org/v2/gh/intertemporal-choice/intertemporal-choice.github.io/main?labpath=content/investment/DynanImperfCapMkts/DynanImperfCapMkts.ipynb).

Every model of investment we have seen so far assumes that capital markets are
perfect. A project is valued at its expected payoff and its risk, it is undertaken
whenever that value exceeds the cost of acquiring and installing the capital, and the
cost is governed by an economy-wide interest rate. The amount of investment that
results is efficient.

Capital markets in the real world are not like this, and the largest reason is
asymmetric information. A firm knows more about its own projects than the people it
borrows from. Two distinct problems follow. Under adverse selection, lenders cannot tell
good credit risks from bad ones, so the market rate reflects the average risk; the good
risks are unwilling to borrow at that rate, and the market fills with bad ones
{cite:p}`akerlofLemons`. Lenders may then ration credit rather than raise the rate
{cite:p}`stiglitzWeissRationing`, and a firm that issues new shares signals that its
managers think them overpriced {cite:p}`myersMajlufFinancing`. Under moral hazard, once the
money has been lent, the borrower has an incentive to do things that are not in
the lender's interest {cite:p}`jensenMecklingAgency`.

## Sources of External Finance

One place these problems show up is in the structure of the financial system itself.
Funds flow from savers to borrowers by two routes. They travel directly when a household
buys a firm's stocks or bonds, and indirectly when a household deposits at a bank that
then lends to the firm. Asymmetric information is worse along the direct route, because
a household knows far less about a firm's projects than a bank does, and because no
single household has a stake large enough to make paying for monitoring worthwhile.

Financial intermediaries exist largely because of this. A bank becomes a specialist in
acquiring information about firms, which is more efficient at scale, and so gets
around some of the problem {cite:p}`diamondMonitoring`. It does not get around all of it, and there remains
asymmetric information along the indirect route as well (and between depositors and the
bank). How much a bank can lend then depends on its own capital, which gives the condition
of the banking system a role of its own {cite:p}`holmstromTiroleIntermediation`.

The composition of firms' finance reflects this. In the flow-of-funds figures of
{cite:t}`mayerFinancialSystems` for U.S. nonfinancial enterprises from 1970 to 1985,
retained earnings supplied two-thirds of all their sources of funds, loans 23 percent,
bonds and short-term securities 11 percent, and new shares less than 1 percent. Most
outside financing is done indirectly, through intermediaries, which is what the
information problems predict. The skew is in fact sharper than those numbers suggest,
since financial intermediaries rather than households hold much of the stock and most of
the bonds. Note also how little comes from new shares. Net issuance has since turned
negative: in the Federal Reserve's Financial Accounts, U.S. nonfinancial corporations
retired more stock than they issued in every year from 1984 to 2025 except 1991–93, a net
8.5 trillion dollars in all {cite:p}`fedZ1`, although individual firms issue and retire
stock far more often than the "pecking order" of {cite:t}`myersMajlufFinancing` would
predict {cite:p}`famaFrenchIssuance`. The model we turn to now explains why a debt
contract is the optimal arrangement between an outside investor and an entrepreneur.

## Costly State Verification

The formal treatment follows the exposition of {cite:t}`romer:text`, in its chapter on
financial markets and financial crises. The model's ideas come from {cite:t}`townsendCSV`,
who introduced costly state verification and showed why it makes debt the optimal
contract, and from {cite:t}`galeHellwigDebt` and {cite:t}`williamsonIntermediation`. It
is deliberately specific, since it takes up one particular information problem, but it
generalizes to others and the qualitative conclusions survive.

An entrepreneur can undertake a project requiring one unit of resources. Project output
is distributed uniformly on {math}`[0,2\mu]`, so expected output is {math}`\mu`, and
{math}`\mu` varies across entrepreneurs. The entrepreneur has wealth {math}`W<1` and must
borrow {math}`1-W` from investors. Investors know {math}`\mu` and {math}`W`; the only hidden
information is realized output. Because all of her money is tied up in the project,
her payment back to investors cannot exceed the project's output, so the investors bear some
of the risk. Everyone is risk neutral, the risk-free interest rate is {math}`\rfree`,
and outside investors are competitive, so in equilibrium their expected rate of return
must equal {math}`\rfree`. The entrepreneur undertakes the project when

```{math}
:label: eq:DICM-undertake

\mu - \Ex[\text{payment to investor}] > (1+\rfree)W.
```

Suppose first that outside investors can observe output without cost, so that they know
what the entrepreneur knows. Every project with {math}`\mu > 1+\rfree` is financed, and the loan
contract is written so that the expected payment to the investor is
{math}`(1-W)(1+\rfree)`. The investor is content, earning exactly what lending at the
risk-free rate would have paid. So is the entrepreneur, whose expected income is

```{math}
\mu - (1-W)(1+\rfree) = W(1+\rfree) + \mu - (1+\rfree),
```

which exceeds {math}`W(1+\rfree)` precisely because {math}`\mu > 1+\rfree`.

Now let the investor pay a cost {math}`c>0` to observe the entrepreneur's output. We take
up this case, "costly state verification," because it is the most straightforward of the
information problems to analyze, though in practice other frictions
matter more. We also assume the investor's wealth exceeds {math}`1-W`, so that a single
investor can fund a project. (Drop that assumption and investors begin waiting for someone
else to pay the verification cost, which is a complication of its own.)

The expected payment to the investor must cover the required return and the verification
costs it expects to bear,

```{math}
:label: eq:DICM-breakeven

\Ex[\text{payment to investor}] = (1+\rfree)(1-W) + \Ex[\text{verification costs}],
```

and the entrepreneur keeps whatever output remains. Her income is therefore maximized by
the contract that minimizes expected verification costs. As long as verification is
deterministic and the investor can commit to carrying it out, that contract is debt; random
audits can do better {cite:p}`borderSobelAuditing,mookherjeePngAuditing`. The
investor receives a fixed payment {math}`D` whenever output is high enough to cover it,
verifying nothing; when output falls short, the investor verifies and takes everything
there is. Verifying always would be wasteful, and a payment that varied with output
without verification would be worthless, since the entrepreneur would report that things
had turned out badly every time.

## The Equilibrium Debt Contract

The face value {math}`D` is endogenous, so we solve for it. Write the investor's expected
net receipts as {math}`\mathcal{R}(D)`. If {math}`D \geq 2\mu` the investor always takes the
whole output and always verifies, so {math}`\mathcal{R} = \mu - c`. If {math}`D < 2\mu`,
then with probability {math}`(2\mu-D)/2\mu` output exceeds {math}`D` and the investor
receives {math}`D` without verifying, while with probability {math}`D/2\mu` output falls
short and the investor verifies and collects {math}`D/2` on average (the mean of a uniform
draw conditional on landing below {math}`D`). Collecting terms,

```{math}
:label: eq:DICM-receipts

\mathcal{R}(D) = D - \frac{D^{2}}{4\mu} - \frac{Dc}{2\mu},
```

so that {math}`\mathcal{R}` is rising as long as {math}`2\mu - c > D`. Expected net receipts
therefore increase with {math}`D` up to {math}`D = 2\mu - c` and fall thereafter,
leveling out at {math}`D = 2\mu`.

Equilibrium sets {math}`\mathcal{R}(D)` equal to the return the investor requires,
{math}`(1+\rfree)(1-W)`. Three cases arise as that requirement rises. When it is low the
equation has a single relevant root on the rising branch. When it is higher there are
two roots, but the larger of them is not a competitive equilibrium, because another
investor would undercut anyone who offered it. When the requirement exceeds the maximum
of {math}`\mathcal{R}`, no lending takes place at all, since the entrepreneur cannot meet the
investor's required return in expected value.

Because the investor verifies whenever output falls below the equilibrium face value,
which happens with probability {math}`D^{*}/2\mu`, expected verification costs are
{math}`(D^{*}/2\mu)c`. Writing these costs as a wedge, the agency cost
{math}`\mathcal{A}(c,\rfree,W,\mu)`, the project is undertaken only when

```{math}
:label: eq:DICM-agency

\mu > 1 + \rfree + \mathcal{A}(c,\rfree,W,\mu),
```

and differentiation shows that the wedge grows with the verification cost and with the
interest rate, and shrinks with the entrepreneur's wealth and with the quality of her
project. Models built on moral hazard or adverse selection instead of costly state
verification deliver much the same comparative statics.

## Implications

Four things follow, and each of them marks a real departure from the
[{math}`\qMrg` model](#sec:qModel).

Agency costs raise the cost of external finance and reduce investment, since
[the condition for undertaking a project with agency costs](#eq:DICM-agency) demands a strictly better project than the frictionless condition
{math}`\mu > 1+\rfree` would. Some projects that would be funded under full information (those with
{math}`1+\rfree < \mu < 1+\rfree+\mathcal{A}`) simply go unfunded.

Output and interest rates acquire indirect effects on investment alongside the direct
ones the {math}`\qMrg` model already delivers. Higher output raises current profitability
and with it the internal funds {math}`W` the entrepreneur can put into the project.
Interest rates move the face value {math}`D` and therefore the expected verification
costs. This is the "financial accelerator" of {cite:t}`bernankeGertlerAgency` and
{cite:t}`bggAccelerator`: a recession lowers firms' net worth, which raises the cost of
external finance and lowers investment, which deepens the recession. In
{cite:t}`kiyotakiMooreCredit` the same amplification works through the value of the
collateral that limits how much firms can borrow.

Variables with no place in the {math}`\qMrg` model begin to matter, cash flow most of all.
Firms with more of their own resources fund projects more cheaply, and a large empirical
literature mostly finds that investment moves with cash flow. Unfortunately, the finding is
harder to interpret than it looks, because cash flow moves with profitability, which
ought to affect investment even when information is symmetric (a firm having a good year
is both richer and, plausibly, facing better projects). We take that identification
problem up in [investment and cash flow](#sec:iAndCashFlow).

Changes in the financial system itself alter investment, by making verification harder
or easier. The collapse of the banking system during the Great Depression destroyed
precisely the specialists who had been evaluating projects cheaply, which raised the
cost of credit and helped drive investment down {cite:p}`bernankeDepression`.

(ExternalFinancePremium)=
## The Premium on External Finance

The model's central prediction is that external finance carries a premium, which rises
with the borrower's risk and falls with its net worth, and so should widen in a recession,
when net worth falls. Corporate bond yields are consistent with this, though only partly as evidence for it: in the
model a promised yield exceeds the risk-free rate even without verification costs, because it
compensates the lender for default.
[The figure of credit spreads](#fig:CreditSpread) shows a century of one measure, the spread between the yields on
Moody's Baa-rated and Aaa-rated corporate bonds. Since 1919 it has averaged 1.7 percentage points
in recessions and 1.0 in expansions, and it reached 5.6 points in May 1932, 3.4 in December 2008
and 1.7 in April 2020.

:::{margin}
(DynanImperfCapMkts-FigureNotebook)=
This chapter's figures are drawn by its [figure notebook](DynanImperfCapMkts.ipynb). Open it in [Colab](https://colab.research.google.com/github/intertemporal-choice/intertemporal-choice.github.io/blob/main/content/investment/DynanImperfCapMkts/DynanImperfCapMkts.ipynb) or [Binder](https://mybinder.org/v2/gh/intertemporal-choice/intertemporal-choice.github.io/main?labpath=content/investment/DynanImperfCapMkts/DynanImperfCapMkts.ipynb).
:::

:::{figure} figures/CreditSpread.png
:name: fig:CreditSpread
:class: note-under

The spread between the yields on Moody's seasoned Baa-rated and Aaa-rated corporate bonds

Note: In percentage points, monthly from 1919, with the NBER's recessions shaded. Data from FRED (series BAA, AAA and USREC), downloaded on 2026-10-31. [[live version]](#DynanImperfCapMkts-FigureNotebook)
:::

[The nonfinancial figure](#fig:NonfinancialBonds) and [the financial figure](#fig:FinancialBonds), from the third chapter
of Matthew Raskin's Johns Hopkins dissertation {cite:p}`raskinUnconventional`, plot the yields on five-year bonds of
nonfinancial and of financial firms, by credit rating, against the five-year Treasury
yield, from 1997 to 2013. The spread over Treasuries is larger the lower the rating, and in
the financial crisis of 2008–09 it widened enormously, most of all for the lowest-rated
bonds and for financial firms: the yield on BB-rated bonds rose to almost 15 percent for
nonfinancial firms and to about 35 percent for financial firms, while the Treasury yield
fell. {cite:t}`gilchristZakrajsekSpreads` split credit spreads into the part explained by
the expected rate of default and an "excess bond premium," which they interpret as
reflecting the capacity of the financial sector to bear risk, and find that the excess
premium predicts economic activity.

:::{figure} /content/figures/Imperfections/NonfinancialBonds.png
:name: fig:NonfinancialBonds
:align: center

Yields on five-year Treasury and nonfinancial corporate bonds, by credit rating. From the third chapter of Matthew Raskin's Johns Hopkins dissertation {cite:p}`raskinUnconventional`.
:::

:::{figure} /content/figures/Imperfections/FinancialBonds.png
:name: fig:FinancialBonds
:align: center

Yields on five-year Treasury and financial corporate bonds, by credit rating. From the third chapter of Matthew Raskin's Johns Hopkins dissertation {cite:p}`raskinUnconventional`.
:::
