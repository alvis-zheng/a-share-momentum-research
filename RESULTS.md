# V1 results

**Ten-day industry-relative winners underperformed industry-relative losers the following week.** Across 559 weekly sorts from 30 January 2015 to 26 December 2025, the strongest fifth averaged −17.65 basis points the next week and the weakest fifth +30.11. Winners trailed in 351 weeks (62.8%). [Weekly results](results/weekly_results.csv) · [Limitations](#limitations) · [V2 and V3](#research-plan)

## Where the reversal appears

`MOM` compounds each stock's returns. `INDMOM` averages `MOM` across eligible stocks in its industry. `WITHIN = MOM − INDMOM`. The stock tests rank all eligible stocks together each week. The industry test ranks industries and uses the equal-weighted next-week return of each industry's evaluated stocks.

| Ranked asset | 10-day signal | Mean Rank IC | Q5 − Q1 (bp/week) | 95% interval for spread |
| --- | --- | ---: | ---: | ---: |
| Stock | Own momentum (`MOM`) | −0.0484 | −38.82 | [−55.86, −21.77] |
| Stock | Industry mean (`INDMOM`) | −0.0059 | +13.25 | [−2.68, +29.18] |
| Stock | Relative to industry (`WITHIN`) | −0.0495 | **−47.76** | **[−62.68, −32.85]** |
| Stock | Industry mean excluding the stock | −0.0017 | +17.22 | [+2.84, +31.60] |
| Stock | Relative to industry excluding the stock | −0.0494 | −47.69 | [−62.58, −32.79] |
| Industry | Industry mean (`INDMOM`) | +0.0151 | +14.89 | [−0.71, +30.49] |

Rank IC is the weekly Spearman correlation with next-week returns. Q5 − Q1 is the gross return of the highest-scoring group minus the lowest. Tied scores stay together. Weeks receive equal weight. The approximate 95% intervals use four-lag Newey–West standard errors. [Factor summary](results/factor_summary.csv)

Removing the industry mean made the stock spread **8.94 bp more negative** than sorting on raw momentum (paired 95% interval for `WITHIN − MOM` [−14.62, −3.27] bp). The Rank IC difference was −0.0011 [−0.0051, +0.0030]. The clearest effect of the adjustment was at the two ends of the ranking. [Paired comparisons](results/paired_comparisons.csv)

## How stable is the result?

- **Self-inclusion.** Removing the stock multiplies its `WITHIN` score by $n/(n-1)$ in an equal-weighted industry of size $n$. This preserves ranks among peers and shifted the overall spread by just +0.07 bp.
- **Lookback.** The 10-day test uses **1,940,047 stock-weeks**, including 10,737 without a 20-day signal. On the **1,929,310 matched stock-weeks**, `WITHIN` spreads were −48.94 bp at 10 days and −51.74 bp at 20 days. The paired 10-minus-20 difference was +2.80 bp [−5.62, +11.22]. [Paired comparisons](results/paired_comparisons.csv) · [Sample counts](diagnostics/universe_counts_by_week.csv)
- **Classification periods.** The stock `WITHIN` spread was −50.58 bp under SW2014 and −43.61 bp under SW2021. Industry ranks showed less persistence in the later sample. Their Rank IC moved from +0.0384 to −0.0193 and the industry spread from +21.02 to +5.85 bp. The later Rank IC interval includes zero. [Period estimates](results/factor_summary.csv)

## Limitations

- **Industry history.** Each stock has one label. SW2014 gives way to SW2021 on 30 July 2021, so the classification and calendar period change together. Historical publication dates and revisions are unverified. In the 10-day base, 14,755 of 2,171,887 stock-weeks (0.68%) lacked a dated industry, which can omit early STAR Market observations. Explaining the period difference through investor herding would require trading-flow evidence. [Coverage counts](diagnostics/factor_counts_by_week.csv)
- **Peer groups and extremes.** Eligibility requires a signal-close quote, a listing age of at least 45 market sessions and at least 8 of 10 usable returns (16 of 20 for the longer window). A ten-contributor minimum preserves smaller industries. The smallest qualifying 10-day group had 14 stocks. Equal weighting and untrimmed returns leave the peer mean sensitive to extreme movers. [Industry counts](diagnostics/industry_counts_by_week.csv)
- **Trading interpretation.** After signal formation, the liquidity screen targets the bottom 10% by 20-session average traded value in each industry. Among screened-in stocks, 2,043 stock-weeks without a next-week quote received zero and two with a recorded delisting by week-end were excluded. The gross in-sample spreads can carry sector and style exposures. A tradable test would need realistic entry prices, turnover costs and short availability. [Evaluation rules](notebooks/06_build_evaluation_universe.ipynb)

## Research plan

### V1.2 — Industry cycles and state-dependent momentum

**Does the predictive ability of momentum depend on the state of the industry cycle?**

The V1 framework evaluates momentum signals across the full sample without explicitly accounting for the changing states of individual industries. However, the same momentum signal may have different predictive implications depending on the state of the industry in which it arises.

Let $S_{g,t}$ represent the state of industry $g$ at time $t$, where stock $i$ belongs to industry $g$, and let $r_{i,t+h}$ denote its subsequent return over horizon $h$. A preliminary state-dependent predictive model can be formulated as:

```math
\begin{aligned}
r_{i,t+h}={}&\alpha
+\beta_I\mathrm{INDMOM}_{g,t}
+\beta_R\mathrm{RESMOM}_{i,t}
+\delta S_{g,t}\\
&+\theta_I S_{g,t}\mathrm{INDMOM}_{g,t}
+\theta_R S_{g,t}\mathrm{RESMOM}_{i,t}
+\varepsilon_{i,t+h}.
\end{aligned}
```

The interaction terms allow the predictive relationships of industry and residual momentum to vary with the industry cycle state. Changes in the magnitude or sign of the conditional coefficients may help explain why momentum signals exhibit continuation under certain industry conditions and reversal under others.

This linear interaction model serves as an initial specification rather than a restriction on the functional form of state-dependent predictability or the estimation of industry cycle states.

- **Industry cycle estimation.** Investigate observable proxies for industry cycle states, including longer-horizon industry returns, trend direction, trend strength and market breadth. Distinguish market-implied industry cycles from underlying business cycles.
- **State-dependent predictability.** Examine whether the direction, magnitude and statistical significance of the predictive relationships of INDMOM and RESMOM vary across industry states.
- **Interaction effects.** Test whether the interaction coefficients are statistically significant and whether the conditional predictive coefficients change sign across industry states.
- **Temporal sensitivity.** Assess the sensitivity of the results to alternative cycle definitions, estimation horizons and momentum windows, while accounting for information overlap between cycle variables and momentum signals.
- **Out-of-sample evaluation.** Determine whether conditioning on industry states provides incremental predictive value relative to V1, using only information available at each prediction date.

The objective is not to assume that industry cycles are directly observable or follow a predetermined structure, but to investigate whether observable market behaviour provides useful information about the time-varying predictive relationships of momentum signals.

### V2 — Industry classification and construction sensitivity

**How much does the industry definition matter?**

- **Classification sensitivity.** Compare the original SW2014 and SW2021 periods (`Pre21` and `Post21`) with a retrospective SW2021 history where coverage permits (`Full21`). The backcast uses hindsight. Where the two histories overlap, `Matched` holds stocks and dates fixed and changes only the industry labels. This aims to distinguish classification effects from temporal and sample-composition effects.
- **Constituent weighting.** Hold industry labels fixed and vary how much each stock contributes to its industry's momentum. Candidate weights include market capitalisation, free-float capitalisation, traded value and inverse volatility.
- **Industry size.** Examine the sensitivity of industry momentum and within-industry momentum to alternative minimum constituent requirements.
- **Robustness.** Retain the 10-day momentum window as the primary specification and use the 20-day window for robustness checks.


### V3 — Dynamic multi-industry exposure estimation

**Can stock momentum be decomposed more reliably by accounting for multiple, time-varying industry exposures?**

The baseline framework assigns each stock exclusively to one industry. However, a firm's market behaviour may reflect multiple industry exposures. A battery producer, for example, could move with carmakers, electronics manufacturers and materials suppliers, with the relative importance of these exposures changing over time.

Consider the following momentum decomposition:

```math
\mathrm{MOM}_{i,t}=\sum_{g=1}^{G}w_{i,g,t}\,\mathrm{INDMOM}_{g,t}+\mathrm{RESMOM}_{i,t}.
```

Here, $w_{i,g,t}$ represents the time-varying exposure of stock $i$ to industry $g$ at time $t$. Unlike fixed industry membership or business-composition weights, these exposures are intended to capture relationships implied by historical market behaviour.

#### Methodological challenges

The central challenge is not simply constructing the decomposition, but reliably estimating its unobservable exposure parameters using information available at each estimation date.

- **Heterogeneous estimation horizons.** Different stocks may require different lengths of historical data. Even for the same stock, exposures to different industries may operate over different time scales.
- **Adaptive estimation horizons.** The appropriate estimation window for a particular stock-industry relationship may itself change over time as market behaviour evolves.
- **Temporal weighting.** Historical observations need not contribute equally to exposure estimation. Both the weighting structure and the rate at which older information loses relevance may vary across stocks, industries and time.
- **Information selection.** Investigate which observable market variables provide useful information about industry exposures, including returns, trading activity and volatility.
- **Lagged industry relationships.** Investigate whether stock-industry relationships operate contemporaneously or with a time lag, and whether accounting for lagged industry movements improves exposure estimation.
- **Statistical identification.** Highly correlated industry factors may produce substantially different exposure estimates with similar explanatory power, making individual exposures difficult to identify.
- **Responsiveness and stability.** Longer estimation windows may produce more stable estimates but respond slowly to changing exposures, while shorter windows may capture recent changes at the cost of greater estimation uncertainty.
- **Error propagation.** Errors in estimated industry exposures may distort the residual momentum signal and affect subsequent conclusions about return predictability.

#### Proposed research approach

1. Establish baseline exposure estimates using trailing regressions on industry returns, excluding the target stock from the industry return calculation where applicable.
2. Assess the sensitivity of estimated exposures to estimation horizons, temporal weighting schemes, lag structures and information sets.
3. Investigate alternative statistical estimation methods capable of accommodating heterogeneous and time-varying exposures, particularly under limited observations and correlated industry factors.
4. Examine whether the individual exposures are statistically identifiable and whether their aggregate contribution can be estimated reliably even when individual estimates remain unstable.
5. Construct residual momentum signals using the estimated exposures and compare their predictive performance with the original single-industry decomposition.
6. Assess whether the findings remain robust across different industry cycle states identified in V1.2 and alternative industry constructions examined in V2.

#### Evaluation

The proposed framework will be evaluated in terms of:

- Statistical identification and estimation uncertainty.
- Exposure stability and responsiveness to changing market behaviour.
- Economic interpretability.
- Sensitivity to modelling assumptions.
- Out-of-sample return predictability.
- Incremental predictive value relative to V1.
- Robustness across industry cycle states (V1.2).
- Robustness across industry classifications and construction methods (V2).

Reliable estimation of individual industry exposures is not assumed to be achievable. Identifying the conditions under which exposure estimation becomes unreliable, and examining whether the aggregate industry component remains estimable, are themselves potential research objectives.

Beyond momentum decomposition, reliable dynamic industry exposure estimation could have applications in risk modelling, portfolio construction, return attribution and hedging.
