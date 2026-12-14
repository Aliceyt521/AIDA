AIDA — Locked Strategy Specification

Universe: Point-in-time S&P 500 constituents, excluding financial firms.

Frequency: Monthly formation and rebalancing.

1. Construct MOM2, MAX5, information continuity and abnormal turnover using formation-date information only.
2. Winsorize each signal at the monthly cross-sectional 1st and 99th percentiles and compute percentile ranks.
3. Regress ranked continuity on ranked MAX5 cross-sectionally each month. Rank the resulting residuals.
4. Select the intersection of high residual continuity (rank ≥ 0.50) and low abnormal turnover (rank < 0.50).
5. Within this conditional universe, select the bottom 10% by ranked MOM2, breaking ties by PERMNO. Require at least 30 eligible stocks before selection.
6. Short the selected stocks using formation-date market-cap weights.
7. Allocate 200% of NAV to the S&P 500 total-return benchmark and −100% to the selected short portfolio. Hold for the following month.

Portfolio return:

R_AIDA = 2 × R_SP500 − R_short_basket − Costs

Gross exposure: 300%.

Net exposure: 100%.

All signal definitions, eligibility rules and portfolio parameters remain fixed.
