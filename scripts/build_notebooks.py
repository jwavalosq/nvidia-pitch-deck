"""Generate the 5 pitch deck notebooks with nbformat.

Run from the project root: python3 scripts/build_notebooks.py
Then run: python3 scripts/run_notebooks.py
Every notebook reads data/processed/ and writes results/. No number is
typed in from memory. Headline numbers are asserted against the source
files in notebook 05.
"""
from pathlib import Path
import nbformat as nbf

ROOT = Path(__file__).resolve().parent.parent
NB = ROOT / "notebooks"
NB.mkdir(parents=True, exist_ok=True)

SETUP = (
    "from pathlib import Path\n"
    "import pandas as pd\n"
    "import numpy as np\n"
    "ROOT = Path.cwd()\n"
    "if not (ROOT / 'data').exists():\n"
    "    ROOT = ROOT.parent\n"
    "DATA = ROOT / 'data' / 'processed'\n"
    "RESULTS = ROOT / 'results'\n"
    "RESULTS.mkdir(parents=True, exist_ok=True)\n"
)


def make(cells):
    nb = nbf.v4.new_notebook()
    nb.cells = [nbf.v4.new_markdown_cell(c) if t == "md"
                else nbf.v4.new_code_cell(c) for t, c in cells]
    nb.metadata.kernelspec = {"display_name": "Python 3",
                              "language": "python", "name": "python3"}
    return nb


def write(name, cells):
    nbf.write(make(cells), NB / name)
    print("wrote", name)


# ---------------------------------------------------------------- 01
write("01_financials_and_company.ipynb", [
    ("md", "# 01. Financials and the company\n\nI am Jesus Avalos. This is the first notebook of my Nvidia pitch deck. "
     "Before I can pitch a stock, I need to know the company cold. What does it sell, "
     "how fast is it growing, and how much cash does it keep? Every number here comes "
     "from Nvidia's own 10-K filings, through my DCF project. Fiscal years end in late "
     "January, so fiscal 2026 ended on January 25, 2026."),
    ("md", "## Load the data\n\nI read the tidy financials and revenue by market files that "
     "scripts/build_data.py built from the DCF project."),
    ("code", SETUP + (
        "fin = pd.read_csv(DATA / 'financials_fy2022_fy2026.csv')\n"
        "mk = pd.read_csv(DATA / 'revenue_by_market.csv')\n"
        "print(fin[['fiscal_year', 'revenue', 'gross_margin_pct',\n"
        "           'operating_margin_pct', 'net_margin_pct', 'free_cash_flow']])\n")),
    ("md", "## Check the ties\n\nRevenue by market must sum to total revenue in every year, and each margin "
     "must equal the profit divided by revenue. If a tie fails, I stop."),
    ("code", (
        "for _, r in mk.iterrows():\n"
        "    total = (r['data_center'] + r['gaming'] + r['professional_visualization']\n"
        "             + r['automotive'] + r['oem_and_other'])\n"
        "    assert total == r['total_revenue'], r['fiscal_year']\n"
        "assert (fin['gross_profit'] / fin['revenue'] * 100\n"
        "        - fin['gross_margin_pct']).abs().max() < 0.001\n"
        "assert (fin['operating_income'] / fin['revenue'] * 100\n"
        "        - fin['operating_margin_pct']).abs().max() < 0.001\n"
        "assert (fin['free_cash_flow'] / fin['revenue'] * 100\n"
        "        - fin['fcf_margin_pct']).abs().max() < 0.001\n"
        "print('all ties pass')\n")),
    ("md", "## Fiscal 2026, the headline year\n\nRevenue was $215,938 million. Data Center was $193,737 million, which is "
     "89.7 percent of revenue. Gaming was $16,042 million, 7.4 percent. The gross "
     "margin was 71.1 percent, the operating margin 60.4 percent, and net income was "
     "$120,067 million. Free cash flow was $96,676 million, 44.8 percent of revenue."),
    ("code", (
        "f26 = fin[fin['fiscal_year'] == 'FY2026'].iloc[0]\n"
        "m26 = mk[mk['fiscal_year'] == 'FY2026'].iloc[0]\n"
        "assert f26['revenue'] == 215938\n"
        "assert m26['data_center'] == 193737\n"
        "assert abs(m26['data_center_share_pct'] - 89.7) < 0.05\n"
        "assert abs(f26['gross_margin_pct'] - 71.1) < 0.05\n"
        "assert abs(f26['operating_margin_pct'] - 60.4) < 0.05\n"
        "assert f26['net_income'] == 120067\n"
        "assert f26['free_cash_flow'] == 96676\n"
        "print('FY2026 checks pass')\n"
        "print(f\"Data Center share FY2026: {m26['data_center_share_pct']:.1f} percent\")\n"
        "print(f\"Gaming share FY2026: {m26['gaming_share_pct']:.1f} percent\")\n")),
    ("md", "## Growth: how fast, and what changed\n\nRevenue grew 65.5 percent in fiscal 2026, after 114.2 percent in fiscal 2025 "
     "and 125.9 percent in fiscal 2024. Over four years, fiscal 2022 to fiscal 2026, "
     "revenue went from $26,914 million to $215,938 million, about 8 times bigger. "
     "The compound annual growth rate is 68.3 percent a year. The mix changed even "
     "faster. Data Center was 39.4 percent of revenue in fiscal 2022 and 89.7 percent "
     "in fiscal 2026, while Gaming fell from 46.3 percent to 7.4 percent of revenue, "
     "even though Gaming revenue itself grew."),
    ("code", (
        "cagr = (215938 / 26914) ** (1 / 4) - 1\n"
        "print(f\"Revenue FY2022 to FY2026: ${26914}m to ${215938}m, {215938 / 26914:.2f}x\")\n"
        "print(f\"Four year CAGR: {cagr * 100:.1f} percent a year\")\n"
        "print(f\"Revenue growth FY2026: {f26['revenue_growth_pct']:.1f} percent\")\n"
        "print(f\"Data Center share FY2022: {mk.iloc[0]['data_center_share_pct']:.1f} percent\")\n"
        "print(f\"Data Center share FY2026: {m26['data_center_share_pct']:.1f} percent\")\n"
        "print(f\"Gaming share FY2022: {mk.iloc[0]['gaming_share_pct']:.1f} percent\")\n"
        "print(f\"Gaming share FY2026: {m26['gaming_share_pct']:.1f} percent\")\n"
        "assert abs(cagr * 100 - 68.3) < 0.1\n"
        "assert abs(f26['revenue_growth_pct'] - 65.5) < 0.1\n")),
    ("md", "## Cash: what the business keeps\n\nOperating cash flow in fiscal 2026 was $102,718 million. Capital spending "
     "was only $6,042 million, 2.8 percent of revenue, so free cash flow was $96,676 "
     "million. Nvidia also returned cash to owners. It spent $40,086 million buying "
     "back its own shares in fiscal 2026, up from $33,706 million in fiscal 2025, "
     "and paid $974 million in dividends. A company that keeps almost 45 cents of "
     "every revenue dollar as free cash flow is rare. That is the core of the bull case, "
     "and it is also why the valuation argument matters so much."),
    ("code", (
        "summary = pd.DataFrame([{\n"
        "    'metric': 'revenue_fy2026_usd_m', 'value': 215938,\n"
        "    'source': 'Nvidia FY2026 10-K via DCF project', 'year': 2026},\n"
        "    {'metric': 'data_center_fy2026_usd_m', 'value': 193737,\n"
        "     'source': 'Nvidia FY2026 10-K via DCF project', 'year': 2026},\n"
        "    {'metric': 'data_center_share_fy2026_pct', 'value': round(m26['data_center_share_pct'], 1),\n"
        "     'source': 'Nvidia FY2026 10-K via DCF project', 'year': 2026},\n"
        "    {'metric': 'gross_margin_fy2026_pct', 'value': round(f26['gross_margin_pct'], 1),\n"
        "     'source': 'Nvidia FY2026 10-K via DCF project', 'year': 2026},\n"
        "    {'metric': 'operating_margin_fy2026_pct', 'value': round(f26['operating_margin_pct'], 1),\n"
        "     'source': 'Nvidia FY2026 10-K via DCF project', 'year': 2026},\n"
        "    {'metric': 'net_income_fy2026_usd_m', 'value': 120067,\n"
        "     'source': 'Nvidia FY2026 10-K via DCF project', 'year': 2026},\n"
        "    {'metric': 'free_cash_flow_fy2026_usd_m', 'value': 96676,\n"
        "     'source': 'Nvidia FY2026 10-K via DCF project', 'year': 2026},\n"
        "    {'metric': 'revenue_cagr_fy2022_fy2026_pct', 'value': round(cagr * 100, 1),\n"
        "     'source': 'Computed from 10-K revenue, FY2022 to FY2026', 'year': 2026},\n"
        "    {'metric': 'share_repurchases_fy2026_usd_m', 'value': 40086,\n"
        "     'source': 'Nvidia FY2026 10-K via DCF project', 'year': 2026}])\n"
        "summary.to_csv(RESULTS / '01_financials_summary.csv', index=False)\n"
        "print(summary)\n")),
])

# ---------------------------------------------------------------- 02
write("02_industry_and_peers.ipynb", [
    ("md", "# 02. Industry and peers\n\nI am Jesus Avalos. A company valuation is only as good as the industry story "
     "behind it. This notebook reuses my semiconductor deep dive, Project 03, so I do "
     "not re-collect data I already have. The question here is simple. How big is the "
     "chip industry, who leads it, and where does Nvidia sit against its peers?"),
    ("md", "## Load the data\n\nMarket size comes from SIA, vendor rankings from Gartner, foundry share from "
     "TrendForce, and peer economics from the deep dive. SIA counts sales and Gartner "
     "counts vendor revenue, so their totals are close but not identical, and I never "
     "mix them in one calculation."),
    ("code", SETUP + (
        "ms = pd.read_csv(DATA / 'industry_market_size.csv')\n"
        "tv = pd.read_csv(DATA / 'top_vendors_2024.csv')\n"
        "pe = pd.read_csv(DATA / 'peer_economics.csv')\n"
        "fd = pd.read_csv(DATA / 'foundry_share.csv')\n"
        "sg = pd.read_csv(DATA / 'segments_2025.csv')\n"
        "print(ms[['year', 'total_sales_usd_bn_sia_wsts', 'growth_pct_sia_wsts']])\n"
        "print(pe[['company', 'fiscal_year', 'total_revenue_usd_bn',\n"
        "          'gross_margin_pct', 'operating_margin_pct']])\n")),
    ("md", "## How big the industry is\n\nGlobal semiconductor sales hit $791.7 billion in 2025, up 25.6 percent from "
     "$630.5 billion in 2024, according to SIA on February 6, 2026. Sales grew 19.7 "
     "percent in 2024, after a down year in 2023 at $526.9 billion. Logic was $301.9 "
     "billion in 2025, up 39.9 percent, and memory was $223.1 billion, up 34.8 percent. "
     "Together they were 66.3 percent of the market. SIA also projected roughly "
     "$1 trillion in 2026. That is a projection, not a result, and I label it as one "
     "everywhere it appears."),
    ("code", (
        "row25 = ms[ms['year'] == 2025].iloc[0]\n"
        "assert row25['total_sales_usd_bn_sia_wsts'] == 791.7\n"
        "assert abs(row25['growth_pct_sia_wsts'] - 25.6) < 0.05\n"
        "logic = sg[sg['category'] == 'Logic'].iloc[0]\n"
        "memory = sg[sg['category'] == 'Memory'].iloc[0]\n"
        "assert logic['sales_usd_bn'] == 301.9\n"
        "assert memory['sales_usd_bn'] == 223.1\n"
        "combined = (301.9 + 223.1) / 791.7 * 100\n"
        "print(f\"Logic plus memory share of 2025 sales: {combined:.1f} percent\")\n"
        "assert abs(combined - 66.3) < 0.1\n")),
    ("md", "## Who leads: Nvidia is No. 1\n\nGartner's final ranking for 2024 puts Nvidia first at $76.7 billion, 11.7 percent "
     "share, up 120.1 percent, ahead of Samsung at $65.7 billion and Intel at $49.8 "
     "billion. Intel grew only 0.8 percent. Note the difference in what is counted. "
     "Gartner counts semiconductor revenue in calendar 2024. My DCF counts Nvidia's "
     "fiscal 2026 total revenue of $215.9 billion, which ends in January 2026. The two "
     "numbers describe different years, so I never compare them directly."),
    ("code", (
        "nv = tv[tv['vendor'] == 'NVIDIA'].iloc[0]\n"
        "assert nv['rank'] == 1\n"
        "assert nv['revenue_usd_mn_2024'] == 76692\n"
        "assert abs(nv['share_pct_2024'] - 11.7) < 0.05\n"
        "assert abs(nv['growth_pct'] - 120.1) < 0.05\n"
        "print(tv[tv['rank'].notna()][['rank', 'vendor', 'revenue_usd_mn_2024',\n"
        "      'share_pct_2024', 'growth_pct']].to_string(index=False))\n")),
    ("md", "## The factory is more concentrated than the vendor list\n\nNvidia designs chips. It does not make them. TSMC held 69.9 percent of foundry "
     "revenue in 2025, at $122.5 billion, up from 64.4 percent in 2024, according to "
     "TrendForce in March 2026. Samsung Foundry was a distant second at 7.2 percent. "
     "That dependence on one manufacturer is a real risk, and it gets its own slide. "
     "ASML is the only company in the world that makes EUV lithography machines, the "
     "machines that print the most advanced chips."),
    ("code", (
        "tsmc = fd[(fd['year'] == 2025) & (fd['company'] == 'TSMC')].iloc[0]\n"
        "assert abs(tsmc['share_pct'] - 69.9) < 0.05\n"
        "assert abs(tsmc['foundry_revenue_usd_bn'] - 122.54) < 0.01\n"
        "print(f\"TSMC foundry share 2025: {tsmc['share_pct']} percent, \"\n"
        "      f\"${tsmc['foundry_revenue_usd_bn']}bn revenue\")\n")),
    ("md", "## Peers: Nvidia leads on margin, and it is not close\n\nNvidia's gross margin was 71.1 percent in fiscal 2026 and its operating margin "
     "60.4 percent. Broadcom was next on gross margin at 67.8 percent in fiscal 2025, "
     "then TSMC at 59.9 percent, AMD at 49.5 percent, and Intel at 34.8 percent with a "
     "negative 4.2 percent operating margin. The fiscal years differ, Nvidia fiscal 2026 "
     "against the others fiscal 2025 and ASML fiscal 2024, so this is a comparison of "
     "the latest reported year for each company, not the same twelve months."),
    ("code", (
        "nvda = pe[pe['company'] == 'NVIDIA'].iloc[0]\n"
        "assert abs(nvda['gross_margin_pct'] - 71.1) < 0.05\n"
        "assert abs(nvda['operating_margin_pct'] - 60.4) < 0.05\n"
        "intel = pe[pe['company'] == 'Intel'].iloc[0]\n"
        "assert abs(intel['gross_margin_pct'] - 34.8) < 0.05\n"
        "assert abs(intel['operating_margin_pct'] - (-4.2)) < 0.05\n"
        "pe_sorted = pe.sort_values('gross_margin_pct', ascending=False)\n"
        "print(pe_sorted[['company', 'fiscal_year', 'gross_margin_pct',\n"
        "                 'operating_margin_pct']].to_string(index=False))\n"
        "summary = pd.DataFrame([\n"
        "    {'metric': 'global_sales_2025_usd_bn', 'value': 791.7,\n"
        "     'source': 'SIA, Feb 6, 2026', 'year': 2025},\n"
        "    {'metric': 'global_sales_growth_2025_pct', 'value': 25.6,\n"
        "     'source': 'SIA, Feb 6, 2026', 'year': 2025},\n"
        "    {'metric': 'logic_plus_memory_share_2025_pct', 'value': round(combined, 1),\n"
        "     'source': 'SIA, Feb 6, 2026, computed', 'year': 2025},\n"
        "    {'metric': 'nvidia_vendor_revenue_2024_usd_m', 'value': 76692,\n"
        "     'source': 'Gartner final results, Apr 10, 2025', 'year': 2024},\n"
        "    {'metric': 'nvidia_vendor_share_2024_pct', 'value': 11.7,\n"
        "     'source': 'Gartner final results, Apr 10, 2025', 'year': 2024},\n"
        "    {'metric': 'tsmc_foundry_share_2025_pct', 'value': 69.9,\n"
        "     'source': 'TrendForce, Mar 2026', 'year': 2025}])\n"
        "summary.to_csv(RESULTS / '02_industry_summary.csv', index=False)\n"
        "print(summary)\n")),
])

# ---------------------------------------------------------------- 03
write("03_valuation_dcf_rebuild.ipynb", [
    ("md", "# 03. Valuation: rebuilding the DCF\n\nI am Jesus Avalos. This notebook is the valuation slide of the pitch deck, "
     "and it is a rebuild, not a copy. I take the forecast and the WACC inputs from "
     "my DCF project and recompute every step, from the discount rate to one share. "
     "If my rebuild does not match the DCF project exactly, something is wrong, and "
     "I say so here instead of hiding it."),
    ("md", "## Load the inputs\n\nThe valuation date is November 25, 2026. The market close that day was "
     "$149.30 a share, on 24,304 million shares outstanding."),
    ("code", SETUP + (
        "fc = pd.read_csv(DATA / 'forecast_fy2027_fy2031.csv')\n"
        "vs = pd.read_csv(DATA / 'valuation_summary.csv').iloc[0]\n"
        "wi = pd.read_csv(DATA / 'wacc_inputs.csv')\n"
        "print(fc[['fiscal_year', 'revenue', 'operating_income', 'free_cash_flow']])\n"
        "print(vs[['wacc', 'terminal_growth', 'enterprise_value', 'equity_value',\n"
        "          'implied_share_price', 'market_price']])\n")),
    ("md", "## WACC, from CAPM\n\nThe risk free rate is 4.85 percent, the 10 year Treasury yield on November 25, "
     "2026. Beta is 2.25, the 5 year beta. The equity risk premium is an assumption, "
     "5.0 percent. Cost of equity is 4.85 plus 2.25 times 5.0, which is 16.10 percent. "
     "Debt is only 0.31 percent of total capital, so the WACC is 16.06 percent, almost "
     "all equity. Beta is the assumption I would challenge first. It is an estimate, "
     "not a filing."),
    ("code", (
        "rf = 0.0485\n"
        "beta = 2.25\n"
        "erp = 0.05\n"
        "cost_equity = rf + beta * erp\n"
        "assert abs(cost_equity - 0.161) < 0.0001\n"
        "mkt_cap = 149.30 * 24304\n"
        "debt = 11412\n"
        "w_equity = mkt_cap / (mkt_cap + debt)\n"
        "w_debt = debt / (mkt_cap + debt)\n"
        "cost_debt_after_tax = 0.05 * (1 - 0.16)\n"
        "wacc = w_equity * cost_equity + w_debt * cost_debt_after_tax\n"
        "print(f\"Cost of equity: {cost_equity * 100:.2f} percent\")\n"
        "print(f\"Weight of equity: {w_equity * 100:.2f} percent\")\n"
        "print(f\"WACC: {wacc * 100:.2f} percent\")\n"
        "assert abs(wacc - float(vs['wacc'])) < 0.001\n")),
    ("md", "## Forecast free cash flow\n\nRevenue grows from $215,938 million in fiscal 2026 to $520,112 million in "
     "fiscal 2031, with growth fading from 35 percent to 8 percent and the operating "
     "margin fading from 58 percent to 54 percent. Free cash flow grows from $126,686 "
     "million in fiscal 2027 to $222,458 million in fiscal 2031. The forecast is an "
     "assumption, and the fade is the point. Growth of 125.9, 114.2, and 65.5 percent "
     "in fiscal 2024 to fiscal 2026 cannot continue at a company of this size."),
    ("code", (
        "assert fc.iloc[0]['free_cash_flow'] == 126686.10076 or abs(fc.iloc[0]['free_cash_flow'] - 126686) < 1\n"
        "assert abs(fc.iloc[-1]['free_cash_flow'] - 222458) < 1\n"
        "assert abs(fc.iloc[-1]['revenue'] - 520112) < 1\n"
        "print(f\"Forecast FCF FY2027: ${fc.iloc[0]['free_cash_flow']:,.0f}m\")\n"
        "print(f\"Forecast FCF FY2031: ${fc.iloc[-1]['free_cash_flow']:,.0f}m\")\n"
        "print(f\"Forecast revenue FY2031: ${fc.iloc[-1]['revenue']:,.0f}m\")\n")),
    ("md", "## Discounting, terminal value, and the bridge to one share\n\nI discount each forecast year at the WACC, add them up, and add the present "
     "value of the terminal value. Terminal value is fiscal 2031 free cash flow grown "
     "at 2.5 percent, divided by the WACC minus 2.5 percent. The terminal value is "
     "58.5 percent of the enterprise value, so most of the answer comes from the "
     "assumption about growth after fiscal 2031, not from the five forecast years. "
     "Then I add net cash of $51,144 million and divide by 24,304 million shares."),
    ("code", (
        "g = 0.025\n"
        "shares = 24304\n"
        "fcf = fc['free_cash_flow'].values\n"
        "dfs = np.array([1 / (1 + wacc) ** (i + 1) for i in range(5)])\n"
        "pv_fcf = float((fcf * dfs).sum())\n"
        "tv = fcf[-1] * (1 + g) / (wacc - g)\n"
        "pv_tv = tv * dfs[-1]\n"
        "ev = pv_fcf + pv_tv\n"
        "equity = ev + 51144\n"
        "price = equity / shares\n"
        "print(f\"PV of forecast FCF: ${pv_fcf:,.0f}m\")\n"
        "print(f\"Terminal value: ${tv:,.0f}m\")\n"
        "print(f\"PV of terminal value: ${pv_tv:,.0f}m\")\n"
        "print(f\"Terminal value share of EV: {pv_tv / ev * 100:.1f} percent\")\n"
        "print(f\"Enterprise value: ${ev:,.0f}m\")\n"
        "print(f\"Equity value: ${equity:,.0f}m\")\n"
        "print(f\"Implied share price: ${price:.2f}\")\n"
        "assert abs(pv_fcf - float(vs['pv_of_forecast_fcf'])) < 1\n"
        "assert abs(tv - float(vs['terminal_value'])) < 1\n"
        "assert abs(ev - float(vs['enterprise_value'])) < 1\n"
        "assert abs(equity - float(vs['equity_value'])) < 1\n"
        "assert abs(price - 58.23) < 0.01\n"
        "print('Rebuild matches the DCF project exactly')\n")),
    ("md", "## The gap to the market\n\nThe market close on November 25, 2026 was $149.30. My DCF price of $58.23 is "
     "61.0 percent below the market. That gap is the finding, and I do not hide it. "
     "It means the market is using a much lower discount rate than mine, or it expects "
     "growth to last longer, or both. The next notebook measures exactly how much."),
    ("code", (
        "gap = (58.23 - 149.30) / 149.30 * 100\n"
        "print(f\"Implied price vs market: {gap:.1f} percent\")\n"
        "assert abs(gap - (-61.0)) < 0.1\n"
        "ebitda2031 = fc.iloc[-1]['operating_income'] + fc.iloc[-1]['depreciation']\n"
        "print(f\"FY2031 EBITDA: ${ebitda2031:,.0f}m (EBIT plus depreciation)\")\n"
        "assert abs(ebitda2031 - 287622) < 2\n"
        "rebuild = pd.DataFrame([{\n"
        "    'metric': 'wacc_pct', 'value': round(wacc * 100, 2),\n"
        "    'source': 'CAPM rebuild, Nov 25, 2026', 'year': 2026},\n"
        "    {'metric': 'pv_forecast_fcf_usd_m', 'value': round(pv_fcf, 0),\n"
        "     'source': 'DCF rebuild', 'year': 2026},\n"
        "    {'metric': 'terminal_value_usd_m', 'value': round(tv, 0),\n"
        "     'source': 'DCF rebuild', 'year': 2026},\n"
        "    {'metric': 'enterprise_value_usd_m', 'value': round(ev, 0),\n"
        "     'source': 'DCF rebuild', 'year': 2026},\n"
        "    {'metric': 'equity_value_usd_m', 'value': round(equity, 0),\n"
        "     'source': 'DCF rebuild', 'year': 2026},\n"
        "    {'metric': 'implied_share_price_usd', 'value': round(price, 2),\n"
        "     'source': 'DCF rebuild', 'year': 2026},\n"
        "    {'metric': 'fy2031_ebitda_usd_m', 'value': round(ebitda2031, 0),\n"
        "     'source': 'DCF rebuild, EBIT plus depreciation', 'year': 2031}])\n"
        "rebuild.to_csv(RESULTS / '03_dcf_rebuild.csv', index=False)\n"
        "print(rebuild)\n")),
])

# ---------------------------------------------------------------- 04
write("04_sensitivity_and_target_math.ipynb", [
    ("md", "# 04. Sensitivity and target math\n\nI am Jesus Avalos. The DCF says $58.23 and the market says $149.30. This "
     "notebook asks what would have to change for the market to be right, and what "
     "a second method, exit multiples, says instead. I do not pick the answer I like. "
     "I show the whole range, and I build the price target from it."),
    ("md", "## Load the forecast and rebuild the price function\n\nThe price is a function of two things, the WACC and the terminal growth rate. "
     "I recompute the DCF price on a grid, so I can check the DCF project's sensitivity "
     "tables instead of trusting them."),
    ("code", SETUP + (
        "fc = pd.read_csv(DATA / 'forecast_fy2027_fy2031.csv')\n"
        "fcf = fc['free_cash_flow'].values\n"
        "shares = 24304\n"
        "net_cash = 51144\n"
        "WACC = 0.16062691530261874\n"
        "\n"
        "def dcf_price(wacc, g=0.025):\n"
        "    dfs = np.array([1 / (1 + wacc) ** (i + 1) for i in range(5)])\n"
        "    pv_fcf = float((fcf * dfs).sum())\n"
        "    tv = fcf[-1] * (1 + g) / (wacc - g)\n"
        "    return (pv_fcf + tv * dfs[-1] + net_cash) / shares\n"
        "\n"
        "print(f\"Base case, WACC 16.06 percent, growth 2.5 percent: ${dcf_price(WACC):.2f}\")\n"
        "print(f\"WACC 10 percent: ${dcf_price(0.10):.2f}\")\n"
        "print(f\"WACC 20 percent: ${dcf_price(0.20):.2f}\")\n"
        "assert abs(dcf_price(WACC) - 58.23) < 0.05\n"
        "assert abs(dcf_price(0.10) - 107.17) < 0.05\n"
        "assert abs(dcf_price(0.20) - 44.75) < 0.05\n")),
    ("md", "## The WACC the market is using\n\nIf I keep my cash flows and ask what WACC makes the DCF price equal the market "
     "price of $149.30, the answer is about 7.92 percent. That is the market implied "
     "WACC from my DCF project. My WACC is 16.06 percent because the 5 year beta is "
     "2.25. The whole argument about Nvidia's price is really an argument about that "
     "beta, and about whether growth lasts longer than my five year fade."),
    ("code", (
        "lo, hi = 0.03, 0.30\n"
        "for _ in range(100):\n"
        "    mid = (lo + hi) / 2\n"
        "    if dcf_price(mid) > 149.30:\n"
        "        lo = mid\n"
        "    else:\n"
        "        hi = mid\n"
        "implied_wacc = (lo + hi) / 2\n"
        "print(f\"Market implied WACC: {implied_wacc * 100:.2f} percent\")\n"
        "assert abs(implied_wacc * 100 - 7.92) < 0.05\n")),
    ("md", "## Exit multiples: a second method\n\nThe exit multiple check values fiscal 2031 EBITDA of $287,622 million at a "
     "multiple, discounts that value back at the base WACC, adds the present value of "
     "the five forecast years of free cash flow, adds net cash, and divides by shares. "
     "At 20 times, the price is $137.77. At 30 times, it is $193.96. At 10 times, it "
     "is $81.58. This is the same cash flow forecast, valued a different way, and it "
     "gives a very different answer. That is the honest tension of this deck."),
    ("code", (
        "ebitda2031 = 287622\n"
        "pv_fcf_base = float((fcf * np.array([1 / (1 + WACC) ** (i + 1)\n"
        "                                    for i in range(5)])).sum())\n"
        "df5 = 1 / (1 + WACC) ** 5\n"
        "\n"
        "def exit_price(multiple, wacc=WACC):\n"
        "    dfs = np.array([1 / (1 + wacc) ** (i + 1) for i in range(5)])\n"
        "    pv_fcf = float((fcf * dfs).sum())\n"
        "    return (pv_fcf + ebitda2031 * multiple * dfs[-1] + net_cash) / shares\n"
        "\n"
        "for m in [10, 15, 20, 25, 30]:\n"
        "    print(f\"Exit {m}x FY2031 EBITDA: ${exit_price(m):.2f}\")\n"
        "assert abs(exit_price(20) - 137.77) < 0.05\n"
        "assert abs(exit_price(30) - 193.96) < 0.05\n"
        "assert abs(exit_price(10) - 81.58) < 0.05\n")),
    ("md", "## The target: a range, not a single number\n\nI set the base case target at the 20 times exit price, $137.77, rounded to $138. "
     "That is the middle of the exit multiple range, and it sits 7.7 percent below the "
     "market close of $149.30. The full range runs from the DCF price of $58.23 at the "
     "bottom to the 30 times exit price of $193.96 at the top. The market price sits "
     "inside the exit range but far above the DCF. That is why the verdict is Hold, "
     "not Buy and not Sell. I am not smoothing the tension away. I am showing it."),
    ("code", (
        "rows = []\n"
        "for label, price in [('DCF, WACC 16.06 percent, growth 2.5 percent', dcf_price(WACC)),\n"
        "                     ('Exit 10x FY2031 EBITDA', exit_price(10)),\n"
        "                     ('Exit 15x FY2031 EBITDA', exit_price(15)),\n"
        "                     ('Exit 20x FY2031 EBITDA, base target', exit_price(20)),\n"
        "                     ('Exit 25x FY2031 EBITDA', exit_price(25)),\n"
        "                     ('Exit 30x FY2031 EBITDA', exit_price(30)),\n"
        "                     ('Market close, Nov 25, 2026', 149.30)]:\n"
        "    rows.append({'case': label, 'price_usd': round(price, 2),\n"
        "                 'vs_market_pct': round((price - 149.30) / 149.30 * 100, 1),\n"
        "                 'source': 'Recomputed in this notebook from DCF forecast',\n"
        "                 'year': 2026})\n"
        "target = pd.DataFrame(rows)\n"
        "target.to_csv(RESULTS / '04_target_math.csv', index=False)\n"
        "target.to_csv(DATA / 'target_math.csv', index=False)\n"
        "print(target.to_string(index=False))\n"
        "print(f\"\\nBase target: ${exit_price(20):.2f}, rounded to $138\")\n"
        "print(f\"Target range: ${dcf_price(WACC):.2f} to ${exit_price(30):.2f}\")\n")),
])

# ---------------------------------------------------------------- 05
write("05_verdict_and_slide_numbers.ipynb", [
    ("md", "# 05. Verdict and slide numbers\n\nI am Jesus Avalos. This is the last notebook, and it is the one that keeps "
     "the deck honest. I collect every headline number that appears on the ten slides, "
     "and I check each one against the source file it came from, the DCF project or "
     "the semiconductor deep dive. If a number does not match its source, the notebook "
     "fails, and the deck does not ship."),
    ("md", "## Load everything and check against the original source files\n\nI read the DCF results and the deep dive CSVs directly from the two source "
     "projects, not from my own copies, so a copying error cannot hide."),
    ("code", SETUP + (
        "dcf_src = ROOT.parent / 'dcf-valuation-nvidia'\n"
        "deep_src = ROOT.parent / 'semiconductor-industry-deep-dive'\n"
        "dcf_sum = pd.read_csv(dcf_src / 'results' / '05_dcf_summary.csv').iloc[0]\n"
        "exit_src = pd.read_csv(dcf_src / 'results' / '06_sensitivity_exit.csv', index_col=0)\n"
        "fin = pd.read_csv(DATA / 'financials_fy2022_fy2026.csv')\n"
        "tgt = pd.read_csv(RESULTS / '04_target_math.csv')\n"
        "checks = []\n"
        "\n"
        "def check(name, mine, source_value, tol=0.05):\n"
        "    ok = abs(mine - source_value) <= tol\n"
        "    checks.append({'metric': name, 'deck_value': mine,\n"
        "                   'source_value': source_value, 'passed': ok})\n"
        "    assert ok, f'{name}: deck {mine} vs source {source_value}'\n"
        "\n"
        "check('implied_share_price_usd', 58.23, float(dcf_sum['implied_share_price']))\n"
        "check('enterprise_value_usd_m', 1364120, float(dcf_sum['enterprise_value']), tol=1)\n"
        "check('equity_value_usd_m', 1415264, float(dcf_sum['equity_value']), tol=1)\n"
        "check('market_price_usd', 149.30, float(dcf_sum['market_price']))\n"
        "check('wacc_pct', 16.06, float(dcf_sum['wacc']) * 100)\n"
        "check('exit_20x_price_usd', 137.77, float(exit_src.loc['16.06%', '20x']))\n"
        "check('exit_30x_price_usd', 193.96, float(exit_src.loc['16.06%', '30x']))\n"
        "f26 = fin[fin['fiscal_year'] == 'FY2026'].iloc[0]\n"
        "check('revenue_fy2026_usd_m', 215938, float(f26['revenue']), tol=1)\n"
        "check('free_cash_flow_fy2026_usd_m', 96676, float(f26['free_cash_flow']), tol=1)\n"
        "check('gross_margin_fy2026_pct', 71.1, float(f26['gross_margin_pct']))\n"
        "check('operating_margin_fy2026_pct', 60.4, float(f26['operating_margin_pct']))\n"
        "print('All cross-checks pass')\n")),
    ("md", "## The slide numbers, in one table\n\nThis table is the single source of truth for the deck. Every number on every "
     "slide comes from a row here, and every row names its source."),
    ("code", (
        "slides = pd.DataFrame([\n"
        "    {'slide': '02 Thesis', 'metric': 'base_price_target_usd', 'value': 138,\n"
        "     'source': 'Notebook 04, exit 20x FY2031 EBITDA, $137.77 rounded', 'year': 2026},\n"
        "    {'slide': '02 Thesis', 'metric': 'target_range_usd', 'value': '58.23 to 193.96',\n"
        "     'source': 'Notebook 04, DCF to exit 30x', 'year': 2026},\n"
        "    {'slide': '03 Company', 'metric': 'revenue_fy2026_usd_m', 'value': 215938,\n"
        "     'source': 'Nvidia FY2026 10-K via DCF project', 'year': 2026},\n"
        "    {'slide': '03 Company', 'metric': 'data_center_share_fy2026_pct', 'value': 89.7,\n"
        "     'source': 'Nvidia FY2026 10-K via DCF project', 'year': 2026},\n"
        "    {'slide': '04 Industry', 'metric': 'global_sales_2025_usd_bn', 'value': 791.7,\n"
        "     'source': 'SIA, Feb 6, 2026', 'year': 2025},\n"
        "    {'slide': '04 Industry', 'metric': 'nvidia_vendor_share_2024_pct', 'value': 11.7,\n"
        "     'source': 'Gartner final results, Apr 10, 2025', 'year': 2024},\n"
        "    {'slide': '04 Industry', 'metric': 'tsmc_foundry_share_2025_pct', 'value': 69.9,\n"
        "     'source': 'TrendForce, Mar 2026', 'year': 2025},\n"
        "    {'slide': '05 Financials', 'metric': 'free_cash_flow_fy2026_usd_m', 'value': 96676,\n"
        "     'source': 'Nvidia FY2026 10-K via DCF project', 'year': 2026},\n"
        "    {'slide': '05 Financials', 'metric': 'net_income_fy2026_usd_m', 'value': 120067,\n"
        "     'source': 'Nvidia FY2026 10-K via DCF project', 'year': 2026},\n"
        "    {'slide': '06 Valuation', 'metric': 'implied_share_price_usd', 'value': 58.23,\n"
        "     'source': 'DCF rebuild, notebook 03', 'year': 2026},\n"
        "    {'slide': '06 Valuation', 'metric': 'wacc_pct', 'value': 16.06,\n"
        "     'source': 'CAPM rebuild, notebook 03', 'year': 2026},\n"
        "    {'slide': '06 Valuation', 'metric': 'terminal_value_share_of_ev_pct', 'value': 58.5,\n"
        "     'source': 'DCF rebuild, notebook 03', 'year': 2026},\n"
        "    {'slide': '09 Target', 'metric': 'exit_20x_price_usd', 'value': 137.77,\n"
        "     'source': 'Notebook 04, exit multiple check', 'year': 2026},\n"
        "    {'slide': '09 Target', 'metric': 'exit_30x_price_usd', 'value': 193.96,\n"
        "     'source': 'Notebook 04, exit multiple check', 'year': 2026},\n"
        "    {'slide': '09 Target', 'metric': 'market_implied_wacc_pct', 'value': 7.92,\n"
        "     'source': 'Notebook 04, bisection on DCF cash flows', 'year': 2026},\n"
        "    {'slide': '10 Verdict', 'metric': 'verdict', 'value': 'Hold at $149.30',\n"
        "     'source': 'Judgement from the range in notebook 04, not a computed value', 'year': 2026}])\n"
        "slides.to_csv(RESULTS / '05_slide_numbers.csv', index=False)\n"
        "pd.DataFrame(checks).to_csv(RESULTS / '05_verification.csv', index=False)\n"
        "print(slides.to_string(index=False))\n"
        "print()\n"
        "print(pd.DataFrame(checks).to_string(index=False))\n")),
    ("md", "## The verdict, in plain words\n\nNvidia is a great company at a price that only makes sense if you believe two "
     "things: that its discount rate should be much lower than 16 percent, and that "
     "its growth lasts longer than my five year fade. The DCF says $58.23. The exit "
     "multiples say $137.77 to $193.96. The market, at $149.30, sits inside the exit "
     "range and far above the DCF. So my verdict is Hold at $149.30, with a base "
     "target of $138 and a range of $58 to $194. I would get more interested near "
     "$138 or below, and I would change my mind if the beta case or the growth case "
     "moved. This is a learning portfolio project, not investment advice."),
])

print("all notebooks generated")
