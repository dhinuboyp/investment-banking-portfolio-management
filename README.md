# Stock Market Investment and Portfolio Management

**B.Com academic project | Virtual capital: ₹1,00,000**

This repository contains a student-level study of a hypothetical Indian equity portfolio. It covers company selection, sector diversification, allocation, whole-share calculations, risk discussion and simple return scenarios.

## Objectives
1. Understand stock-market investing and portfolio management.
2. Build a virtual portfolio with ₹1,00,000.
3. Select five Indian listed companies from different sectors.
4. Allocate capital and calculate whole shares.
5. Explain the investment rationale and key risks for each company.
6. Review diversification and possible portfolio outcomes.

## Selected companies and planned allocation

| Company | Sector | Allocation |
|---|---|---:|
| Reliance Industries | Energy, retail and digital services | ₹25,000 |
| HDFC Bank | Banking and financial services | ₹20,000 |
| Tata Consultancy Services (TCS) | IT services | ₹20,000 |
| ITC | FMCG and consumer products | ₹15,000 |
| Larsen & Toubro (L&T) | Engineering and infrastructure | ₹20,000 |
| **Total** | | **₹1,00,000** |

## Price-data limitation
The prices in data/portfolio.csv are **illustrative inputs for demonstrating calculations**. They are not claimed to be actual NSE closing prices or executable quotes. Replace them with verified closing prices from a reliable exchange or market-data source on the date required by your faculty before submitting.

The calculations use whole shares only. Unspent money remains as cash. Brokerage, taxes, stamp duty and other transaction costs are excluded.

## Files
- project/company-analysis.md — company selection and risk discussion.
- data/portfolio.csv — allocation and illustrative price inputs.
- scripts/calculate_portfolio.py — recalculates share quantities and scenario outcomes.
- references.md — suggested sources for verifying company and market information.

## Run the calculation
Requires Python 3:

    python scripts/calculate_portfolio.py

## Conclusion
The exercise demonstrates how capital can be distributed across sectors and how share quantities can be calculated. Diversification may reduce company-specific risk, but it cannot eliminate market-wide losses. Actual investment decisions require current data and independent research.

*Prepared as an academic simulation, not as a recommendation to buy or sell securities.*
