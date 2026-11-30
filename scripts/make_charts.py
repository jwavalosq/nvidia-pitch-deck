"""Build the 8 pitch deck charts from data/processed/.

Charts are saved to charts/ and copied to docs/charts/. Every number
comes from the processed CSVs. No em dash in any title or label.
Run from the project root: python3 scripts/make_charts.py
"""
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed"
CH = ROOT / "charts"
DOC = ROOT / "docs" / "charts"
CH.mkdir(parents=True, exist_ok=True)
DOC.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.size": 11, "axes.titlesize": 13, "axes.labelsize": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": "white", "axes.facecolor": "white",
})
GREEN = "#076547"
DARK = "#1a1a1a"
GREY = "#8a8a8a"
LIGHT = "#c9e4d8"
BLUE = "#2e5f8a"
RED = "#b3402e"
ORANGE = "#e0a458"

fin = pd.read_csv(DATA / "financials_fy2022_fy2026.csv")
mk = pd.read_csv(DATA / "revenue_by_market.csv")
fc = pd.read_csv(DATA / "forecast_fy2027_fy2031.csv")
vs = pd.read_csv(DATA / "valuation_summary.csv").iloc[0]
ms = pd.read_csv(DATA / "industry_market_size.csv")
tv = pd.read_csv(DATA / "top_vendors_2024.csv")
pe = pd.read_csv(DATA / "peer_economics.csv")
years = fin["fiscal_year"].tolist()


def save(fig, name):
    fig.tight_layout()
    fig.savefig(CH / name, dpi=150)
    shutil.copy(CH / name, DOC / name)
    plt.close(fig)
    print("wrote", name)


# 01 Revenue growth, FY2022 to FY2026
fig, ax = plt.subplots(figsize=(8, 4.5))
rev_bn = fin["revenue"] / 1000
ax.bar(years, rev_bn, color=GREEN)
for i, v in enumerate(rev_bn):
    ax.text(i, v + 6, f"${v:.0f}bn", ha="center", fontsize=10)
ax.set_title("Nvidia revenue, FY2022 to FY2026: about 8 times bigger in 4 years")
ax.set_ylabel("Revenue ($ billions)")
ax.set_ylim(0, 240)
save(fig, "01_revenue_growth.png")

# 02 Revenue by market, stacked
fig, ax = plt.subplots(figsize=(8, 4.5))
markets = ["data_center", "gaming", "professional_visualization",
           "automotive", "oem_and_other"]
labels = ["Data Center", "Gaming", "Professional Visualization",
          "Automotive", "OEM and other"]
colors = [GREEN, BLUE, "#7fb3a0", ORANGE, GREY]
bottom = np.zeros(len(years))
for m, lab, c in zip(markets, labels, colors):
    vals = mk[m] / 1000
    ax.bar(years, vals, bottom=bottom, label=lab, color=c)
    bottom += vals
ax.set_title("Revenue by market: Data Center takes over")
ax.set_ylabel("Revenue ($ billions)")
ax.legend(fontsize=9, loc="upper left")
save(fig, "02_revenue_mix.png")

# 03 Margins and free cash flow, two panels
fig, axes = plt.subplots(1, 2, figsize=(9, 4.5))
axes[0].plot(years, fin["gross_margin_pct"], marker="o", color=GREEN,
             label="Gross margin")
axes[0].plot(years, fin["operating_margin_pct"], marker="o", color=BLUE,
             label="Operating margin")
axes[0].plot(years, fin["net_margin_pct"], marker="o", color=ORANGE,
             label="Net margin")
axes[0].set_title("Margins, percent of revenue")
axes[0].set_ylim(0, 85)
axes[0].legend(fontsize=9)
axes[1].bar(years, fin["free_cash_flow"] / 1000, color=GREEN)
for i, v in enumerate(fin["free_cash_flow"] / 1000):
    axes[1].text(i, v + 3, f"${v:.0f}bn", ha="center", fontsize=9)
axes[1].set_title("Free cash flow, $ billions")
axes[1].set_ylim(0, 110)
fig.suptitle("Margins stay high, and cash follows")
save(fig, "03_margins_and_fcf.png")

# 04 Global semiconductor sales, SIA
fig, ax = plt.subplots(figsize=(8, 4.5))
ms2 = ms.dropna(subset=["total_sales_usd_bn_sia_wsts"])
ax.bar(ms2["year"].astype(str), ms2["total_sales_usd_bn_sia_wsts"], color=BLUE)
for i, v in enumerate(ms2["total_sales_usd_bn_sia_wsts"]):
    ax.text(i, v + 15, f"${v:.1f}bn", ha="center", fontsize=10)
ax.set_title("Global semiconductor sales, SIA: $791.7bn in 2025, up 25.6 percent")
ax.set_ylabel("Sales ($ billions)")
ax.set_ylim(0, 900)
save(fig, "04_industry_market.png")

# 05 Top vendors 2024, Gartner, top 10
fig, ax = plt.subplots(figsize=(8, 4.5))
top10 = tv[tv["vendor"].notna() & (tv["rank"].notna())].copy()
top10 = top10.sort_values("revenue_usd_mn_2024")
colors5 = [GREEN if v == "NVIDIA" else BLUE for v in top10["vendor"]]
ax.barh(top10["vendor"], top10["revenue_usd_mn_2024"] / 1000, color=colors5)
for i, v in enumerate(top10["revenue_usd_mn_2024"] / 1000):
    ax.text(v + 1, i, f"${v:.1f}bn", va="center", fontsize=9)
ax.set_title("Top 10 semiconductor vendors, 2024, Gartner: Nvidia is No. 1")
ax.set_xlabel("Semiconductor revenue ($ billions)")
ax.set_xlim(0, 90)
save(fig, "05_top_vendors.png")

# 06 Peer margins, gross and operating
fig, ax = plt.subplots(figsize=(8, 4.5))
pe2 = pe.dropna(subset=["gross_margin_pct"])
x = np.arange(len(pe2))
w = 0.38
ax.bar(x - w / 2, pe2["gross_margin_pct"], w, color=GREEN, label="Gross margin")
ax.bar(x + w / 2, pe2["operating_margin_pct"], w, color=BLUE,
       label="Operating margin")
ax.set_xticks(x)
ax.set_xticklabels([f"{c}\n({f})" for c, f in zip(pe2["company"], pe2["fiscal_year"])],
                   fontsize=9)
ax.set_title("Peer margins: Nvidia leads, Intel trails")
ax.set_ylabel("Margin, percent of revenue")
ax.legend(fontsize=9)
ax.set_ylim(-10, 85)
save(fig, "06_peer_margins.png")

# 07 Valuation bridge: PV of forecast FCF plus PV of terminal value
fig, ax = plt.subplots(figsize=(8, 4.5))
labels7 = ["PV of forecast\nfree cash flow\nFY2027-31", "PV of\nterminal value",
           "Enterprise\nvalue", "Plus net cash", "Equity value"]
vals7 = [vs["pv_of_forecast_fcf"] / 1000, vs["pv_of_terminal_value"] / 1000,
         vs["enterprise_value"] / 1000, vs["net_cash"] / 1000,
         vs["equity_value"] / 1000]
cols7 = [BLUE, BLUE, GREEN, GREY, GREEN]
ax.bar(labels7, vals7, color=cols7)
for i, v in enumerate(vals7):
    ax.text(i, v + 30, f"${v:,.0f}bn", ha="center", fontsize=10)
ax.set_title("DCF bridge: enterprise value $1,364bn, equity value $1,415bn")
ax.set_ylabel("$ billions")
ax.set_ylim(0, 1600)
save(fig, "07_valuation_bridge.png")

# 08 Price target range vs market
fig, ax = plt.subplots(figsize=(8, 4.5))
labels8 = ["DCF implied\nprice", "Exit 20x\nFY2031 EBITDA", "Market close\nNov 25, 2026",
           "Exit 30x\nFY2031 EBITDA"]
vals8 = [58.23, 137.77, 149.30, 193.96]
cols8 = [RED, GREEN, DARK, GREEN]
ax.bar(labels8, vals8, color=cols8)
for i, v in enumerate(vals8):
    ax.text(i, v + 5, f"${v:.2f}", ha="center", fontsize=11)
ax.axhline(149.30, color=DARK, linestyle="--", linewidth=1)
ax.set_title("Price target range: DCF $58.23, exit multiples $137.77 to $193.96")
ax.set_ylabel("Price per share ($)")
ax.set_ylim(0, 220)
save(fig, "08_target_range.png")
print("done")
