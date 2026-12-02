# Short-term momentum in Chinese A shares

Two stocks can both gain 8% in ten trading sessions. If one stock's industry gained 7% and the other's gained 1%, their returns relative to peers were quite different. Which part of the move carries into the next week?

This study splits each stock's past return into its Shenwan industry average and its return relative to that average. Across **559 weeks from 2015 to 2025**, the stocks furthest ahead of their industries underperformed those furthest behind by **47.76 basis points the following week**, on average. The corresponding spread between strong and weak industries was +14.89 basis points, with a 95% interval spanning zero. Both figures are before trading costs. [Results and limitations](RESULTS.md) · [Evaluation notebook](notebooks/07_evaluate_momentum_signals.ipynb)

![Average next-week stock returns from Q1 through Q5 were +30.11, +33.91, +30.73, +20.91 and −17.65 basis points.](figures/within_momentum_quintiles.png)

Q2 had the highest average next-week return. The largest drop was from Q4 to Q5, the group that had outperformed its industry peers by the most. [Plotting script](figures/plot_quintiles.py)

## Research roadmap

The research extends V1 along three complementary dimensions: the temporal dependence of momentum predictability (V1.2), the definition and construction of industry signals (V2), and the estimation of dynamic multi-industry exposures (V3). These extensions also provide complementary frameworks for evaluating the robustness of findings across different modelling assumptions.

### V1.2 — Industry cycles and state-dependent momentum (planned)

Does the predictive ability of momentum depend on the state of the industry cycle?

Let $S_{g,t}$ represent the state of industry $g$ at time $t$. A preliminary specification allows the predictive coefficients of industry and residual momentum to vary with the industry state:

```math
\begin{aligned}
\beta_I(S_{g,t}) &= \beta_I+\theta_I S_{g,t},\\
\beta_R(S_{g,t}) &= \beta_R+\theta_R S_{g,t}.
\end{aligned}
```

The research will investigate observable proxies for industry cycle states, examine whether momentum signals exhibit continuation or reversal under different industry conditions, and assess the incremental out-of-sample predictive value of conditioning on these states. The linear specification serves as a starting point rather than a restriction on the model.

### V2 — Industry classification and construction sensitivity (planned)

The baseline results differ across the SW2014 and SW2021 classification periods. V2 will investigate the extent to which momentum predictability depends on the definition and construction of industry momentum.

- **Industry classification:** Compare SW2014 and SW2021 classifications while attempting to distinguish classification effects from temporal and sample-composition effects.
- **Constituent weighting:** Investigate alternative weighting schemes for constructing industry momentum, rather than relying exclusively on equal weighting.
- **Industry size:** Examine sensitivity to the minimum number of eligible constituents required to construct an industry signal.

### V3 — Dynamic multi-industry exposure estimation (planned)

The baseline framework assigns each stock exclusively to a single industry. In practice, a firm's market behaviour may reflect exposures to multiple industries, with the relative importance of these exposures varying across firms and over time.

The proposed extension considers the following momentum decomposition:

```math
\mathrm{MOM}_{i,t}=\sum_{g=1}^{G}w_{i,g,t}\,\mathrm{INDMOM}_{g,t}+\mathrm{RESMOM}_{i,t}.
```

Here, $w_{i,g,t}$ represents the time-varying exposure of stock $i$ to industry $g$ at time $t$, while $\mathrm{RESMOM}_{i,t}$ represents the component of stock momentum unexplained by the estimated industry exposures.

The central methodological challenge is to reliably estimate these unobservable, heterogeneous and time-varying exposures using only historical market data available at the time of estimation.

Key research questions include:

- **Adaptive estimation horizons:** Whether appropriate historical estimation windows vary across stocks, industries and time, rather than remaining fixed across the entire universe.
- **Temporal weighting:** Whether historical observations should receive different weights, and whether the weighting structure should itself adapt to changes in market behaviour.
- **Information selection:** Which observable market variables, such as returns, trading activity and volatility, provide reliable information for estimating industry exposures.
- **Statistical identification:** How individual industry exposures can be distinguished when industry factors are highly correlated and historical observations are limited.
- **Estimation stability:** How to balance responsiveness to changing exposures against statistical reliability, distinguishing underlying changes from estimation noise.
- **Error propagation:** How uncertainty in estimated exposures affects momentum decomposition and the subsequent predictive power of residual momentum.
- **Lagged industry relationships:** Whether stock-industry relationships operate contemporaneously or with a time lag, and whether incorporating lagged industry movements improves exposure estimation.

The research will assess the suitability and limitations of existing statistical estimation methods and explore alternative estimation frameworks where necessary.

Both the estimated exposures and the resulting residual momentum will be evaluated through statistical stability, economic interpretability and out-of-sample performance. Even if individual industry exposures cannot be reliably identified, their aggregate contribution to stock momentum may still be estimable.

Beyond momentum decomposition, reliable dynamic industry exposure estimation could have broader applications in risk modelling, portfolio construction, return attribution and hedging.

### Cross-version evaluation

V1 provides a common benchmark, while V1.2, V2 and V3 investigate the temporal, constructional and structural dimensions of momentum predictability, respectively. These complementary frameworks allow findings to be tested across industry cycle states, alternative industry definitions and different exposure structures, helping distinguish robust predictive relationships from those dependent on particular modelling assumptions.

[Detailed results, limitations and research plan](RESULTS.md)

## Follow the analysis

| Stage | What happens | Notebooks |
| --- | --- | --- |
| Prepare the data | Select Shanghai and Shenzhen A shares, reconstruct dated industry membership and align daily quotes with weekly closes. | [01 Stock universe](notebooks/01_download_basic_data.ipynb) · [02 Shenwan history](notebooks/02_download_industry_data.ipynb) · [03 Quotes and returns](notebooks/03_download_daily_history.ipynb) |
| Build the signals | Compound each stock's returns, then calculate its industry mean and its deviation from that mean. | [04 Stock momentum](notebooks/04_build_weekly_stock_panel.ipynb) · [05 Industry decomposition](notebooks/05_build_industry_signals.ipynb) |
| Test predictability | Apply the liquidity and forward-return rules. Evaluate the 10-day signal and compare it with 20 days on matched stocks. | [06 Evaluation samples](notebooks/06_build_evaluation_universe.ipynb) · [07 Weekly tests](notebooks/07_evaluate_momentum_signals.ipynb) |

The published CSVs can be read directly. The results include weekly portfolio returns, period summaries and paired tests. The diagnostics show how many stocks enter or leave the sample at each stage. [Results tables](results/) · [Sample counts](diagnostics/)

## Reproduce V1

1. From the repository root, install the Python dependencies with `python -m pip install -r requirements.txt`.
2. For a fresh download, set `TUSHARE_TOKEN` in your environment or put `TUSHARE_TOKEN=your_token_here` in a local `.env` at the repository root. The account needs access to the Tushare endpoints used in 01–03. These notebooks reuse cached source files in `Data/` when available.
3. Launch `jupyter lab` from the repository root. Run 01 through 07 in order, starting each notebook with a fresh kernel.

The notebooks write local data under `Data/`. To run only 07, place `stock_evaluation.parquet` and `industry_evaluation.parquet` from 06 in `Data/Processed/evaluation_universe/`. The three result CSVs from a new run appear in `Data/Processed/momentum_results/full/`.
