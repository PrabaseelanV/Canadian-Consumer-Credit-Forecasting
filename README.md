# Canadian Consumer Credit Share Forecasting

**Banking analytics · time-series forecasting · interpretable regression · model validation**

A graduate group research project at Ontario Tech University (MBAI 5100 — Business Analytics, Fall 2026). Presented in the professional portfolio of **Prabaseelan Vettivelu**, Master of Financial Data Analytics student. The underlying research and original notebook are collaborative Group 10 work; no claim of sole authorship is made.

## Business question

Can public lending balances and interest rates improve forecasts of credit cards' share of outstanding non-mortgage consumer credit at Canadian chartered banks, three months ahead?

A national credit-composition forecast can serve as an external reference for a bank's portfolio monitoring. It measures aggregate borrowing mix, not individual borrower default probability or delinquency.

## Executive findings

- **121** monthly observations (July 2016–July 2026); **53** matched historical forecast targets (March 2022–July 2026).
- The rate-spread model (M2) achieved an RMSE of **0.2439 percentage points**, a **13.4% reduction** from the no-change benchmark (M1).
- The exploratory M2 + prior-month CPI specification reached **0.2363 pp RMSE** (16.1% lower than M1; 3.1% lower than M2). Improvement was uneven across time periods.
- More complex borrowing-share regressions and tested calendar-month/quarter indicators did not improve overall RMSE relative to M2.

![Forecast accuracy by model and CPI extension](results/figures/model_accuracy.png)

## Data and feature engineering

Monthly outstanding balances, lending rates and year-over-year CPI came from Bank of Canada datasets. Credit-card share is calculated as 100 × card balances / total outstanding non-mortgage consumer credit. Predictors include the current borrowing share, its trailing three-month change, personal-loan share, unsecured line-of-credit share, rate spread (card rate minus unsecured LOC rate), and lagged CPI.

![Historical consumer-credit shares](results/figures/credit_share_trends.png)

See [Data sources and definitions](data/README.md) for series IDs, units and provenance.

## Modeling and evaluation

| Model | Specification | MAE (pp) | RMSE (pp) |
|---|---|---:|---:|
| M1 | No-change benchmark | 0.2349 | 0.2818 |
| M2 | Current share + fitted change from rate spread | 0.1960 | 0.2439 |
| M3 | Borrowing-share regression | 0.4055 | 0.4757 |
| M4 | M3 + rate spread | 0.3504 | 0.4246 |
| M5 | M4 + prior-month CPI | 0.3679 | 0.4494 |
| M2 + CPI | Rate spread + prior-month CPI (exploratory) | 0.1754 | 0.2363 |

All results use the same 53 target months. Expanding-window rolling-origin validation began with 60 completed examples, and the models used only outcomes at or before each forecast origin. Forecast origins span December 2021–April 2026. MAE and RMSE are measured in percentage points (lower is better). M5 is the original M4 + CPI specification; it is not M2 + CPI.

![Actual and predicted shares](results/figures/actual_vs_forecasts.png)

### Robustness and diagnostics

- M2's early-period RMSE was 0.2819 pp versus 0.3664 for M1; in January 2024–July 2026, M1 (0.2012) outperformed M2 (0.2129).
- Adding lagged CPI to M2 slightly worsened early-period RMSE (0.2895), but improved later-period RMSE (0.1897).
- Sensitivity tests excluded selected early 2018 training examples without changing evaluation targets; M2's RMSE increased to 0.2709 pp.
- Additional group analyses examined COVID-era borrowing composition, forecast lag and bias, multicollinearity, unusual source observations, one-month forecasts and seasonal indicators.

![Evaluation subperiods](results/figures/subperiod_accuracy.png)

## Practical implications

The study supports a simple benchmark and continued evaluation of rate-adjusted models as candidate tools for aggregate portfolio monitoring. Before operational adoption, compare against bank-specific portfolios, test truly prospective forecast performance using release-time data, and monitor forecast error as rate and borrowing regimes change.

## Repository guide

| Resource | Purpose |
|---|---|
| [Group research notebook](notebooks/group10_forecasting.ipynb) | Original model and diagnostic logic, with portfolio-relative paths and cleared outputs |
| [Independent replication](src/verify_forecasts.py) | Reproduces the eight core model forecasts from the workbook and checks all 53 target rows against the supplied forecasts |
| [Figure generation](src/make_figures.py) | Regenerates four portfolio visuals using supplied data |
| [Data sources](data/README.md) | Definitions, source references and data notes |
| [Results tables](results/tables/) | 33 originally supplied supporting CSVs |
| [Core model comparison](results/tables/24_FINAL_model_comparison.csv) | Original M1–M5 comparison |
| [CPI model comparison](results/tables/31_cpi_all_models_accuracy.csv) | CPI extensions of M1–M4 |
| [Seasonality](results/tables/34_seasonal_m2_accuracy.csv) | Seasonal model comparisons |

## Reproduce

Python 3.10+ recommended. From repository root:

```bash
python -m pip install -r requirements.txt
python src/verify_forecasts.py
python src/make_figures.py
```

The independent NumPy OLS replication matched all eight model specifications on all 53 targets within 1e-9 percentage points. To rerun the complete group analysis, open the Jupyter notebook and run all cells with the listed packages installed. Notebook outputs are written to `results/reproduced/` so the supplied reference tables remain intact. The complete notebook has not been executed in this verification environment.

## Limitations

Historical evaluation uses the supplied latest-published dataset, not a reconstructed real-time vintage. Actual publication lags and subsequent revisions are not fully reflected. Overlapping three-month forecast targets may introduce dependence. Aggregate borrowing shares share a denominator, so regression associations should not be interpreted causally. Model extensions were compared on the same historical targets, not a separate untouched holdout, and may be subject to model-selection bias. The relatively small sample, period-specific performance, and unusual June 2024 LOC changes warrant caution.

## Attribution

Ontario Tech University, MBAI 5100 — Business Analytics, Fall 2026, Group 10 (final report dated December 11, 2026). Group project, shared with permission confirmed by the portfolio owner; individual contributions are not specified here. Source data credited to the Bank of Canada. The portfolio summary and independent replication are separate adaptations for presentation and verification.
