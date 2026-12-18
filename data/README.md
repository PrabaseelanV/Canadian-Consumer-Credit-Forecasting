# Data provenance and dictionary

The aligned workbook contains 121 observations, July 2016–July 2026, from the Group 10 research project. The five lending-balance series and CPI values were independently compared with the supplied source CSV exports and matched on all 121 months. The two rate series are present in the workbook; their separate original export was not supplied for independent source-level reconciliation.

| Field | Description | Unit |
|---|---|---|
| date | Reference month | YYYY-MM-DD |
| V122667758 | Total outstanding non-mortgage consumer credit | CAD millions |
| V122667761 | Credit-card balances | CAD millions |
| V122667759 | Personal loans | CAD millions |
| V122667762 | Secured lines of credit | CAD millions |
| V122667763 | Unsecured lines of credit | CAD millions |
| V122667812 | Credit-card interest rate on outstanding balances | % |
| V122667814 | Unsecured LOC interest rate on outstanding balances | % |
| CPI_YoY / STATIC_TOTALCPICHANGE | Unadjusted total CPI year-over-year change | % |
| CPI_YoY_Lag1 | Previous-month CPI year-over-year change | % |

## References from the research report

- [Bank of Canada — consumer-credit balances](https://www.bankofcanada.ca/?p=197469)
- [Bank of Canada — lending interest rates](https://www.bankofcanada.ca/?p=197471)
- [Bank of Canada Valet — total CPI year-over-year](https://www.bankofcanada.ca/valet/observations/STATIC_TOTALCPICHANGE/csv)
- [Bank of Canada terms of use](https://www.bankofcanada.ca/terms/)

The original supplied balance and CPI exports are in `source/`. This package uses the historical project snapshot rather than retrieving current or revised values. Source metadata and units are retained in original exports. Data remain subject to the Bank of Canada's terms of use; group-material publication permission was confirmed by the portfolio owner.
