# Provenance: every data source and date pulled

This project downloaded nothing new. Every number was reused from the two local
source projects, which were built on November 27, 2026. The sources below are the
original sources of those projects, with the dates they were pulled there. This
project was built locally on November 29 and 30, 2026, by reading the local folders
`../dcf-valuation-nvidia/` and `../semiconductor-industry-deep-dive/`.

## From the DCF project (Project 01)

- **Nvidia Corporation, Form 10-K for fiscal 2026, filed February 25, 2026, SEC
EDGAR company facts, CIK 1045810.** Used for: fiscal 2022 to fiscal 2026 income
statement, balance sheet, and cash flow statement; revenue by market; shares
outstanding at January 25, 2026, 24,304 million; cash and marketable securities
$62,556 million; the $4.5 billion H20 excess inventory and purchase obligations
charge in the first quarter of fiscal 2026. Pulled November 27, 2026, via the SEC
EDGAR company facts API and the filed 10-K documents in the DCF project
`data/raw/`.
- **Nvidia Corporation, Form 10-K for fiscal 2024, filed February 21, 2024, SEC
EDGAR.** Used for: fiscal 2022 and fiscal 2023 revenue by market and the fiscal
2023 acquisition termination cost of $1,353 million. Pulled November 27, 2026.
- **Share price at close, $149.30, November 25, 2026: Finnhub NVDA data and
MarketBeat.** Both reported the November 25, 2026 close. The previous close was
$155.38, the open was $144.06, the high was $150.37, and the low was $141.17. The
52 week high was $243.37 on October 6, 2026, and the 52 week low was $124.50 on
November 20, 2026. Pulled November 27, 2026.
- **Risk free rate, 4.85 percent: US Treasury daily par yield curve, 10 year,
November 25, 2026.** Pulled November 27, 2026.
- **Beta, 2.25: stockanalysis.com NVDA statistics, Beta (5Y) 2.25, November 25,
2026.** The 1 year beta from Finnhub was 2.41, shown for comparison only. Pulled
November 27, 2026.
- **Equity risk premium, 5.0 percent: an assumption, not a market quote.** Stated
in the DCF project BUILD_REPORT.md.
- **Pre-tax cost of debt, 5.0 percent: an assumption**, the risk free rate plus a
small spread, rounded. Stated in the DCF project BUILD_REPORT.md.
- **Tax rate, 16.0 percent: an assumption**, near the fiscal 2026 effective rate of
15.1 percent. Stated in the DCF project BUILD_REPORT.md.
- **Terminal growth rate, 2.5 percent: an assumption**, long run nominal growth.
Stated in the DCF project BUILD_REPORT.md.
- **Forecast assumptions, fiscal 2027 to fiscal 2031: assumptions from the DCF
project.** Revenue growth 35, 25, 18, 12, and 8 percent. Operating margin 58, 57,
56, 55, and 54 percent. Tax rate 16 percent. Depreciation 1.3 percent of revenue.
Capital spending 2.8 percent of revenue. Operating working capital 14.7 percent of
revenue.

## From the semiconductor deep dive (Project 03)

All pulled November 27, 2026, unless stated otherwise. Full source list is in the
deep dive PROVENANCE.md.

- **Semiconductor Industry Association (SIA), "Global Annual Semiconductor Sales
Increase 25.6% to $791.7 Billion in 2025", February 6, 2026.** Used for: 2025
sales $791.7 billion, 2024 sales $630.5 billion, growth 25.6 percent, logic
$301.9 billion up 39.9 percent, memory $223.1 billion up 34.8 percent, and the
projection of roughly $1 trillion in 2026, labeled as a projection.
- **Gartner, "Gartner Says Worldwide Semiconductor Revenue Grew 21% in 2024",
final results, April 10, 2025.** Used for: 2024 revenue $655.9 billion, 2023
revenue $542.1 billion, growth 21.0 percent, and the full top 10 vendor table.
- **Gartner, "Gartner Says Worldwide Semiconductor Revenue Grew 18% in 2024",
preliminary results, February 3, 2025.** Used for: data center semiconductor
revenue $112 billion in 2024, up from $64.8 billion in 2023.
- **World Semiconductor Trade Statistics (WSTS), Fall 2024 forecast table.** Used
for: 2023 total $526.9 billion and the 2024 category split. The WSTS 2024 total
of $626.9 billion is an earlier vintage and differs slightly from the later SIA
reported total of $630.5 billion. The SIA total is used for growth.
- **TrendForce via Focus Taiwan, March 13, 2026.** Used for: TSMC 2025 foundry
revenue $122.54 billion, 69.9 percent share, up from 64.4 percent in 2024;
Samsung Foundry $12.63 billion, 7.2 percent share; top 10 foundries combined
$169.47 billion.
- **SEMI, "SEMI Reports Global Semiconductor Equipment Billings Reached $135
Billion in 2025, Up 15% Year-on-Year", April 7, 2026.** Used for: 2025 billings
$135.1 billion, 2024 billings $117.1 billion.
- **Counterpoint Research, Q3 2025, as reported by Crucible Journal.** Used for:
DRAM shares SK hynix 34 percent, Samsung 33 percent, Micron 26 percent, top 3
combined 93 percent; HBM shares SK hynix 57 percent, Samsung 22 percent, Micron
21 percent.
- **TSMC, Broadcom, Intel, AMD FY2025, and ASML FY2024 economics, via secondary
summaries of their annual filings, November 2026.** Used for the peer table in
notebook 02. Flagged as secondary summaries. TSMC gross margin 59.9 percent
matches its annual report. Nvidia figures are from the filing itself, not a
summary.
- **Nasdaq index profile of Nvidia, October 2026.** Used for: fiscal 2026 Data
Center revenue split, large cloud companies $123.8 billion versus AI cloud,
industrial, and enterprise customers $70.0 billion.
- **Center for Strategic and International Studies (CSIS), "Collateral Damage: The
Domestic Impact of U.S. Semiconductor Export Controls".** Used for the regulation
timeline: CHIPS and Science Act signed August 2022, appropriating $52.7 billion;
US export controls October 2022; US updated controls October 2023; China
announced a $47.5 billion chip fund May 2024.

## Computed in this project

The following are calculations from the sources above, labeled as computed in the
notebooks and CSVs:

- Four year revenue CAGR, fiscal 2022 to fiscal 2026, 68.3 percent a year.
- Logic plus memory share of 2025 sales, 66.3 percent.
- The DCF rebuild in notebook 03: WACC, present values, terminal value,
enterprise value, equity value, implied price, fiscal 2031 EBITDA.
- The sensitivity grids, the market implied WACC of 7.92 percent, and the exit
multiple prices in notebook 04.
- The base price target of $138, the 20 times exit price of $137.77 rounded, and
the verdict Hold. These are judgements built on computed values, and they are
labeled as judgements in the notebooks and in BUILD_REPORT.md.

## Forecasts not used as facts

- SIA projection of roughly $1 trillion in global sales in 2026 (SIA, February 6,
2026). Labeled as a projection everywhere it appears.
- No other forecast is used as a fact in this project.
