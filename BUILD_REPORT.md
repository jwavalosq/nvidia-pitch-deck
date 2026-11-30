# Build report: Nvidia stock pitch deck

Built locally on November 29 and 30, 2026. Local build only. Not published to
GitHub, not posted to LinkedIn, nothing submitted. Publish only on an explicit go
from Jesus.

## Headline result

Valuation date: November 25, 2026, the last trading day before Thanksgiving,
November 26, 2026.

- Market close, November 25, 2026: $149.30
- DCF implied share price: $58.23, 61.0 percent below the market
- Exit 20 times FY2031 EBITDA: $137.77
- Exit 30 times FY2031 EBITDA: $193.96
- Base price target: $138 (the 20 times exit price of $137.77, rounded)
- Target range: $58.23 to $193.96
- Market implied WACC, at my cash flows and 2.5 percent terminal growth: 7.92 percent
- Verdict: Hold at $149.30

## The ten slides

1. Cover: Nvidia (NVDA), a great company at a demanding price. Verdict up front.
2. Thesis, with a price target: four lines, base target $138, range $58 to $194.
3. Company: Data Center 89.7 percent of revenue, R and D $18,497 million, buybacks
$40,086 million.
4. Industry: $791.7 billion in 2025, up 25.6 percent, Nvidia No. 1 vendor, TSMC
69.9 percent of foundry revenue.
5. Financials: revenue about 8 times bigger in four years, margins, free cash flow
$96,676 million.
6. Valuation: the DCF rebuilt, WACC 16.06 percent, implied price $58.23.
7. Catalysts: data center demand, equipment billings, TSMC capex, tight memory.
8. Risks: concentration, one factory, export controls, margin fade, the beta.
9. Target: the full case table, DCF to exit 30 times, against the market.
10. Verdict: Hold at $149.30, what would change my mind, not investment advice.

## Exact inputs, reused from the two source projects

Nothing was re-downloaded. Every number below was read from the local folders
`../dcf-valuation-nvidia/` and `../semiconductor-industry-deep-dive/`, and
recomputed in the notebooks.

### From the DCF project (Project 01)

Fiscal 2026, ended January 25, 2026, from the Nvidia 10-K filings, SEC EDGAR
CIK 1045810:

- Revenue $215,938 million, up 65.5 percent on fiscal 2025. Four year compound
growth, fiscal 2022 to fiscal 2026, 68.3 percent a year.
- Data Center $193,737 million, 89.7 percent of revenue. Gaming $16,042 million,
7.4 percent. Professional Visualization $3,191 million. Automotive $2,349 million.
OEM and other $619 million.
- Gross profit $153,463 million, gross margin 71.1 percent. Operating income
$130,387 million, operating margin 60.4 percent. Net income $120,067 million,
55.6 percent of revenue.
- Operating cash flow $102,718 million. Capital spending $6,042 million, 2.8
percent of revenue. Free cash flow $96,676 million, 44.8 percent of revenue.
- Share repurchases $40,086 million. Dividends paid $974 million.
- Research and development $18,497 million.

Valuation, at November 25, 2026:

- WACC 16.06 percent. Cost of equity 16.10 percent, from a risk free rate of 4.85
percent, the 10 year Treasury yield on November 25, 2026, plus a beta of 2.25 times
a 5 percent equity risk premium. Debt is 0.31 percent of total capital.
- Forecast free cash flow grows from $126,686 million in fiscal 2027 to $222,458
million in fiscal 2031. Revenue grows from $215,938 million to $520,112 million,
with growth fading from 35 percent to 8 percent and the operating margin fading
from 58 percent to 54 percent.
- Present value of the five forecast years: $565,828 million. Terminal value:
$1,681,222 million, worth $798,292 million today at a terminal growth rate of 2.5
percent. The terminal value is 58.5 percent of the enterprise value.
- Enterprise value: $1,364,120 million. Net cash: $51,144 million. Equity value:
$1,415,264 million.
- Implied share price: $58.23, on 24,304 million shares outstanding. Market close
$149.30.
- Fiscal 2031 EBITDA: $287,622 million, operating income $280,860 million plus
depreciation $6,761 million.

Sensitivity, recomputed in notebook 04 from the same forecast:

- At a 10 percent WACC the DCF price would be $107.17. At 20 percent it would be
$44.75. Terminal growth from 1.5 percent to 3.5 percent moves the base price from
$55.68 to $61.19.
- Exit multiples at the base WACC: 10 times $81.58, 15 times $109.67, 20 times
$137.77, 25 times $165.87, 30 times $193.96.
- Market implied WACC: 7.92 percent, found by bisection on the DCF cash flows.

### From the semiconductor deep dive (Project 03)

- Global semiconductor sales $791.7 billion in 2025, up 25.6 percent from $630.5
billion in 2024, after $526.9 billion in 2023 (SIA, February 6, 2026).
- Logic $301.9 billion in 2025, up 39.9 percent. Memory $223.1 billion, up 34.8
percent. Together 66.3 percent of the market.
- Data center semiconductor revenue $112 billion in 2024, up from $64.8 billion in
2023 (Gartner, February 2025).
- Top vendors 2024, Gartner final results, April 10, 2025: Nvidia $76,692 million,
11.7 percent, up 120.1 percent. Samsung $65,697 million, 10.0 percent. Intel
$49,804 million, 7.6 percent, up 0.8 percent. SK hynix $44,186 million. Qualcomm
$32,976 million. Broadcom $27,801 million. Micron $27,619 million. AMD $24,127
million. Apple $20,510 million. MediaTek $15,934 million.
- TSMC 69.9 percent of foundry revenue in 2025, at $122.54 billion, up from 64.4
percent in 2024. Samsung Foundry 7.2 percent (TrendForce, March 2026).
- Peer economics, latest reported year each: Nvidia FY2026 revenue $215.9 billion,
gross margin 71.1 percent, operating margin 60.4 percent, net income $120.1
billion. TSMC FY2025 revenue $122.9 billion, gross margin 59.9 percent, operating
margin 50.8 percent, net income $55.2 billion, capex $40.9 billion, 2026 capex
guidance $52 to $56 billion. Broadcom FY2025 revenue $63.9 billion, gross margin
67.8 percent, operating margin 39.9 percent, net income $23.1 billion. Intel
FY2025 revenue $52.9 billion, gross margin 34.8 percent, operating margin negative
4.2 percent, net loss about $0.3 billion. AMD FY2025 revenue $34.6 billion, gross
margin 49.5 percent, operating margin 10.7 percent, net income $4.3 billion. ASML
FY2024 revenue 28.3 billion euros, gross margin 51.3 percent, net income 7.6
billion euros. The non-Nvidia figures come from secondary summaries of annual
filings, flagged in the deep dive PROVENANCE.md.
- Memory, Q3 2025 (Counterpoint): DRAM top 3 combined 93 percent, SK hynix 34
percent, Samsung 33 percent, Micron 26 percent. High-bandwidth memory: SK hynix
57 percent, Samsung 22 percent, Micron 21 percent.
- Equipment billings $135.1 billion in 2025, up 15 percent from $117.1 billion in
2024 (SEMI, April 7, 2026).
- Large cloud companies $123.8 billion of Nvidia fiscal 2026 Data Center revenue,
against $70.0 billion from AI cloud, industrial, and enterprise customers
(company disclosures as reported in October 2026).
- Regulation timeline: CHIPS and Science Act, $52.7 billion, August 2022. US
export controls October 7, 2022, tightened October 2023. China $47.5 billion
domestic chip fund, May 2024. H20 excess inventory and purchase obligations charge
$4.5 billion, first quarter of fiscal 2026, from the Nvidia 10-K.

## How the target was set

The base target of $138 is a judgement, not a computed value. It is the 20 times
exit price of $137.77, rounded, from notebook 04. I chose the 20 times multiple as
the base case because it is the middle of the exit range and because it is the
multiple at which the price sits closest to the market without assuming the top of
the range. The range runs from the DCF price of $58.23 at the bottom to the 30
times exit price of $193.96 at the top. The verdict, Hold, follows from where the
market sits: inside the exit range, far above the DCF. If the DCF were the only
method, the verdict would be Sell. If the exit multiples were the only method, the
verdict would be close to Hold with a small downside. The deck shows both, and the
verdict is the judgement between them.

## Verification

All checks were run on November 30, 2026, from a clean state:

1. All five notebooks were re-executed with nbconvert, in order, from a clean
state. Zero errors in all five. Error counts were read from the executed notebook
files: 0 in each.
2. Notebook 03 rebuilds the DCF from the forecast and the WACC inputs and matches
the DCF project exactly: enterprise value $1,364,120 million, equity value
$1,415,264 million, implied share price $58.23, terminal value share of enterprise
value 58.5 percent.
3. Notebook 04 recomputes the sensitivity grids and the exit multiples from the
same forecast and matches the DCF project exactly: WACC 10 percent gives $107.17,
WACC 20 percent gives $44.75, exit 20 times gives $137.77, exit 30 times gives
$193.96, market implied WACC 7.92 percent.
4. Notebook 05 cross-checks 11 headline numbers against the original source files
in the two source projects, not against my copies: implied price, enterprise
value, equity value, market price, WACC, exit 20 times, exit 30 times, fiscal 2026
revenue, free cash flow, gross margin, operating margin. All 11 pass. Results are
in `results/05_verification.csv`.
5. The income statement ties, revenue by market sums to total revenue in every
year, and free cash flow equals operating cash flow less capital spending in every
year. These ties are asserted in notebook 01.
6. The charts were rebuilt from `data/processed/` and checked by eye. All 8 render.
`docs/index.html` references all 8 charts that exist in `docs/charts/`, and
`docs/deck.html` embeds all 8 as base64.
7. A grep for the em dash character across all text files in the project returned 0
matches.
8. No number in the headline findings lacks a source. Every historical number is
traced to a 10-K filing or to a named source in PROVENANCE.md. Every assumption is
labelled as an assumption. The base target is labelled as a judgement.

## Bugs found and fixed during the build

- The deep dive file `market_size_annual.csv` has unquoted commas in two notes
fields, so two rows have 7 fields against 6 headers and a plain pandas read shifts
the columns. `scripts/build_data.py` now parses that file by hand, taking the first
five fields as fixed and joining the rest as notes. The fixed values were checked
against the source: 2023 $526.9 billion, 2024 $630.5 billion, 2025 $791.7 billion,
growth 25.6 percent in 2025.
- Notebook 04 first used the WACC rounded to 0.1606, which gave $137.79 at 20 times
instead of the source $137.77. It now uses the exact WACC 0.1606269153, and all
recomputed values match the source exactly.

## Limits, stated plainly

- This is a learning project, not investment advice. It does not recommend buying,
selling, or holding Nvidia.
- The valuation date is November 25, 2026. The share price, Treasury yield, and
beta are from that date. Fiscal 2027 quarterly results, including the third quarter
reported on November 19, 2026, are not used. The model starts from the fiscal 2026
10-K only.
- The cost of debt is an assumption, 5.0 percent before tax, because Nvidia's
interest expense is tiny and its debt is small. The market value of debt is proxied
by book value. These limits are inherited from the DCF project.
- Non-marketable equity securities of $22,251 million at January 25, 2026 are not
added separately in the bridge. They are treated as part of the operating business
in the DCF project. That is a simplification, inherited here.
- The terminal value is 58.5 percent of the enterprise value. Most of the answer
comes from the assumption about growth after fiscal 2031, not from the five forecast
years.
- Peer fiscal years differ. Nvidia is fiscal 2026, TSMC, Broadcom, Intel, and AMD
are fiscal 2025, ASML is fiscal 2024. Peer comparisons use the latest reported year
for each company, not the same twelve months.
- SIA and WSTS count sales. Gartner counts vendor revenue. Their totals are close
but not identical, so they are never mixed in one calculation.
- Forecasts are labeled as forecasts. The SIA projection of roughly $1 trillion in
2026 is not a fact, and no forecast in this project is presented as one.
- The base target of $138 is a judgement built on the 20 times exit multiple. A
different multiple gives a different target, and the deck shows the whole table so
you can pick your own.

## Files created

- `README.md`, `BUILD_REPORT.md`, `PROVENANCE.md`, `requirements.txt`, `.gitignore`
- `data/processed/`: 13 CSVs
- `notebooks/`: 01 to 05, executed, zero errors
- `results/`: 6 CSVs
- `charts/` and `docs/charts/`: 8 PNGs each
- `docs/deck.html`: the 10-slide deck, self-contained, charts embedded
- `docs/deck.pdf`: the deck printed to PDF, 11 pages (title page plus 10 slides)
- `docs/index.html`: the story site
- `scripts/`: `build_data.py`, `make_charts.py`, `build_notebooks.py`,
`run_notebooks.py`, `build_deck.py`, `rebuild_all.py`
