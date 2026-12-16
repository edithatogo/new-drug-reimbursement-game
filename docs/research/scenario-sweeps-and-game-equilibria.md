# Scenario Sweeps and Game Equilibria

This document outlines the theoretical foundations, parameter domains, and empirical interpretations of the scenario sweep and strategic bargaining models in the `new-drug-reimbursement-game` platform.

The plotted inputs are synthetic illustrations, not empirical calibration or
reimbursement recommendations. Each figure has a text description and a linked
CSV containing every plotted value. Series use different line patterns as well
as colour. The CSV headers state units; dimensionless shares and rates are
fractions, so `0.6` means 60%.

---

## 1. Chapter 7 Economic Scenarios

Pekarsky (2015, Chapter 7) formalizes four distinct institutional scenarios governing the Net Economic Benefit to Health (NEBH) of reimbursing a new clinical innovation with incremental cost $\Delta c$ and incremental health effect $\Delta h$:

| Scenario | Description | Efficiency Condition | Shadow Price ($\beta$) |
|---|---|---|---|
| **Scenario 1** | Expandable budget with efficient reallocation | $n > 0$ | $\beta = n$ |
| **Scenario 2** | Fixed budget with efficient reallocation | $n = m$ | $\beta = d$ |
| **Scenario 3** | Fixed budget with allocative inefficiency | $m > n, n \le d \le m$ | $\beta = \frac{1}{\frac{1}{d} + \frac{1}{n}(1 - \frac{n}{m})}$ |
| **Scenario 4** | Fixed budget with technical investment | $\mu < m, \phi > 1, d \le m$ | $\beta = \frac{1}{\frac{1}{d} + \frac{1}{\mu}(1 - \frac{\mu}{m})}$ |

### Figure 1: Net Health Benefit Frontiers
Below is the comparative Net Economic Benefit to Health (NEBH) across Scenarios 1–4 as incremental cost increases:

![Four downward-sloping net health benefit series; their values, line patterns and data link follow.](../figures/figure1_chapter7_scenarios_frontier.png)

The horizontal axis runs from £5,000 to £60,000 of incremental cost, with
200 equally spaced observations and an incremental health gain of one QALY.
All four series decrease linearly. Scenario 2 has the highest net benefit,
followed by Scenarios 1, 3 and 4 throughout this plotted range. The horizontal
zero line marks indifference; negative values mean a net health loss in the
specified synthetic scenario.

| Series | Line pattern | NEBH at £5,000 (QALYs) | NEBH at £60,000 (QALYs) |
| --- | --- | ---: | ---: |
| Scenario 1: Expandable Efficient | Solid | 0.7500 | -2.0000 |
| Scenario 2: Fixed Efficient | Dashed | 0.8000 | -1.4000 |
| Scenario 3: Fixed Allocative Inefficiency | Dotted | 0.7167 | -2.4000 |
| Scenario 4: Fixed Technical Investment | Dash-dot | 0.6333 | -3.4000 |

Table values are rounded to four decimal places.
[All 200 Figure 1 observations as CSV](../figures/figure1_chapter7_scenarios_frontier.csv)
retain the plotted precision.

---

## 2. Chapter 8 Strategic Pricing Equilibria

In Pekarsky (2015, Chapter 8, Game 1), a single pharmaceutical innovator selects an Incremental Price-Effectiveness Ratio (IPER) $p$, and a budget-constrained healthcare institution decides whether to reimburse:

$$\max_{p} \pi_{\text{firm}} = (p - \text{IMER}) \cdot \Delta h \quad \text{subject to} \quad \text{NEBH}(p) \ge 0$$

When the firm holds bargaining share $\alpha \in [0, 1]$:
- Offered Price: $p^*(\alpha) = \alpha \cdot \beta$
- Firm Economic Rent: $\pi_{\text{firm}} = \alpha \cdot \beta \cdot \Delta h$
- Health System Net Benefit: $\text{NEBH}_{\text{inst}} = (1 - \alpha) \cdot \beta \cdot \Delta h$

### Figure 2: Strategic Bargaining Surplus Division
The division of total surplus between innovator profits and healthcare system health gains is illustrated below:

![Manufacturer rent rises as the institution's currency-equivalent benefit falls; values and data link follow.](../figures/figure2_game_theoretic_pricing_equilibria.png)

The horizontal axis is the manufacturer's bargaining share from 0 to 1 in
steps of 0.01. With a synthetic threshold of £30,000 per health unit and an
incremental effect of two health units, the solid manufacturer-rent series
rises linearly from £0 to £60,000. The dashed institution-benefit series falls
from £60,000 to £0. They meet at a share of 0.5, with £30,000 on each series,
and sum to £60,000 at every share. Institution benefit is plotted in
currency-equivalent units, not QALYs.

[All 101 Figure 2 observations as CSV](../figures/figure2_game_theoretic_pricing_equilibria.csv)
provide both series with explicit unit labels.

---

## 3. Outcomes-Based Managed Entry Agreements

Under managed access agreements with conditional monitoring and clawback provisions:
- **Net Price (Monitoring Passed)**: $p_{\text{net}} = p_{\text{list}} \cdot (1 - r_{\text{rebate}})$
- **Net Price (Monitoring Failed with Clawback $c_r$)**: $p_{\text{effective}} = p_{\text{list}} \cdot (1 - r_{\text{rebate}}) \cdot (1 - c_r)$

### Figure 3: Managed Entry Settlement
The effective net settlement price across contract rebate tiers with and without performance penalties:

![Both settlement prices fall as rebates rise; failed monitoring retains an additional 20% reduction. Values and data link follow.](../figures/figure3_dynamic_and_ced_valuation.png)

The horizontal axis spans rebate rates from 0 to 0.6, with 50 equally spaced
observations and a synthetic list price of £50,000. The solid monitoring-passed
series decreases linearly from £50,000 to £20,000. The dashed monitoring-failed
series decreases from £40,000 to £16,000, always 80% of the passed price because
the same 20% clawback applies after the rebate. The lines do not cross.

[All 50 Figure 3 observations as CSV](../figures/figure3_dynamic_and_ced_valuation.csv)
provide both settlement prices.

---

## 4. Reproducing Figures via CLI

In the repository's pinned development environment, regenerate the figures
and their adjacent CSV alternatives together:

```bash
ndr-game sweep --output-dir docs/figures
```

The command reports the three PNG paths in `generated_figures` and the three
CSV paths in `generated_data`. Open a CSV with a text editor or a spreadsheet
that supports your assistive technology; an image viewer is not required to
read the data. The tests compare every CSV value with the corresponding plotted
series and check the committed data for drift.

See [Accessibility](../../ACCESSIBILITY.md) for evaluation scope, remaining
limitations and reporting. These text alternatives follow
[W3C's complex-image guidance](https://www.w3.org/WAI/tutorials/images/complex/);
line patterns provide the additional visual distinction described by
[WCAG 2.2 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html).
This change does not establish complete WCAG conformance.
