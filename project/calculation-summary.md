# Portfolio Calculation Summary

**Starting capital:** ₹1,00,000

The values below are calculated from the illustrative prices in data/portfolio.csv. They are examples for demonstrating the method, not verified market transactions.

| Company | Planned allocation | Illustrative price | Whole shares | Amount invested | Unused allocation |
|---|---:|---:|---:|---:|---:|
| Reliance Industries | ₹25,000.00 | ₹1,238.45 | 20 | ₹24,769.00 | ₹231.00 |
| HDFC Bank | ₹20,000.00 | ₹872.40 | 22 | ₹19,192.80 | ₹807.20 |
| TCS | ₹20,000.00 | ₹2,512.95 | 7 | ₹17,590.65 | ₹2,409.35 |
| ITC | ₹15,000.00 | ₹302.00 | 49 | ₹14,798.00 | ₹202.00 |
| Larsen & Toubro | ₹20,000.00 | ₹4,287.65 | 4 | ₹17,150.60 | ₹2,849.40 |
| **Total** | **₹1,00,000.00** | — | **102** | **₹93,501.05** | **₹6,498.95** |

## Formula

Number of shares = floor(Planned allocation ÷ Share price)

Amount invested = Number of shares × Share price

Unused allocation = Planned allocation − Amount invested

## Illustrative scenarios

If the invested shares as a group were to change by a hypothetical percentage, while the cash balance remained unchanged:

| Change in invested share value | Approximate portfolio value | Profit / (loss) |
|---:|---:|---:|
| −10% | ₹90,148.85 | (₹9,851.15) |
| +5% | ₹98,176.10 | (₹1,823.90) |
| +10% | ₹1,02,848.16 | ₹2,848.16 |

These are simplified sensitivity scenarios, not expected returns or forecasts. They exclude dividends, fees, taxes and changes in cash interest. Replace the illustrative share prices with verified prices and rerun the script before final submission.
