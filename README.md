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
Research Evolution and Naming Conventions

Throughout the development of this project, several working names were used to reflect different stages of the research process, including ICMM, D3, D3 MESA, and ultimately AIDA.

These names represent successive stages of a unified research program rather than separate final investment strategies.

ICMM — The Exploratory Research Framework

ICMM was the working name used during the initial investigation of conditional momentum, information continuity, and market mispricing.

The research focused on whether the predictive content of past returns depends not only on their magnitude, but also on the path through which information is incorporated into asset prices.

This stage examined short-horizon momentum, information continuity, extreme daily returns, abnormal turnover, and their interactions through systematic signal construction, ablation experiments, and economic mechanism tests.

D3 — The Signal Identification Stage

D3, originally recorded as "D3_CresMAX_LA", was a specific experimental specification identified within the ICMM research framework.

Its construction incorporated residualized information continuity, extreme-return controls, abnormal turnover, and short-horizon momentum.

The designation D3 originated from the internal experimental numbering system rather than from an independent strategy name. Its short-side selection mechanism subsequently became the foundation of the final AIDA portfolio.

D3 MESA — Market-Enhanced Short Alpha

D3 MESA represented the transition from signal identification to portfolio implementation.

The name Market-Enhanced Short Alpha reflected the combination of systematic market exposure with the stock-selection information embedded in the original D3 short portfolio.

The portfolio was constructed with:

- 200% long exposure to the S&P 500 Total Return Index;
- 100% short exposure to the selected D3 equity portfolio;
- Monthly portfolio rebalancing;
- Value-weighted short positions.

This stage introduced a portfolio allocation framework without introducing a new predictive signal or conducting additional signal parameter optimization.

AIDA — Asymmetric Information Diffusion Alpha

AIDA is the final and official name of the strategy presented in this repository.

The name reflects the central economic hypothesis of our research: information arrival and information absorption are distinct processes, and the incorporation of information into asset prices may exhibit economically meaningful asymmetries.

- Asymmetric: The predictive implications of information diffusion may differ across return directions, information environments, and the long and short sides of the market.
- Information Diffusion: The strategy investigates the gradual incorporation and interpretation of information through observable price and trading patterns.
- Alpha: The objective is to identify incremental return predictability beyond conventional asset-pricing factors and evaluate its potential investment value after implementation costs.

From Exploratory Research to the Final Strategy

The research progression can be summarized as:

ICMM → D3 → D3 MESA → AIDA

Exploratory Research → Signal Identification → Portfolio Implementation → Final Unified Strategy

Historical notebooks, intermediate datasets, variable names, and output directories may retain their original identifiers to preserve research provenance, transparency, and reproducibility.

These historical identifiers should not be interpreted as separate final strategies or independent sources of alpha.

Unless explicitly stated otherwise, the final portfolio construction, economic interpretation, empirical evaluation, and investment analysis presented in this repository refer to AIDA (Asymmetric Information Diffusion Alpha).

AIDA is the culmination of this research process, integrating signal construction, economic mechanism identification, portfolio implementation, and investment feasibility analysis into a unified framework.

«Information can travel at light speed; understanding cannot.

The arrival is an event; the absorption is a process.»