"""Build tidy processed CSVs for the Nvidia pitch deck from the two source projects.

Sources, read locally, nothing re-downloaded:
  ../dcf-valuation-nvidia/data/processed/ and results/
  ../semiconductor-industry-deep-dive/data/processed/
Every output CSV carries a source column and a year column where it applies.
Run from the project root: python3 scripts/build_data.py
"""
from pathlib import Path
import shutil
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DCF = ROOT.parent / "dcf-valuation-nvidia"
DEEP = ROOT.parent / "semiconductor-industry-deep-dive"
OUT = ROOT / "data" / "processed"
OUT.mkdir(parents=True, exist_ok=True)

SRC_IS = "Nvidia 10-K filings, SEC EDGAR CIK 1045810, via dcf-valuation-nvidia"
SRC_DCF = "dcf-valuation-nvidia, valuation date Nov 25, 2026"
SRC_DEEP = "semiconductor-industry-deep-dive, sources in its PROVENANCE.md"

# 1. Financials FY2022 to FY2026, income statement plus cash flow
is_ = pd.read_csv(DCF / "data" / "processed" / "income_statement.csv")
cf = pd.read_csv(DCF / "data" / "processed" / "cash_flow.csv")
fin = is_[["fiscal_year", "revenue", "gross_profit", "operating_income",
           "net_income"]].merge(
    cf[["fiscal_year", "net_cash_provided_by_operating_activities",
        "purchases_of_property_equipment_and_intangible_assets",
        "free_cash_flow", "payments_for_share_repurchases"]],
    on="fiscal_year")
fin["gross_margin_pct"] = fin["gross_profit"] / fin["revenue"] * 100
fin["operating_margin_pct"] = fin["operating_income"] / fin["revenue"] * 100
fin["net_margin_pct"] = fin["net_income"] / fin["revenue"] * 100
fin["fcf_margin_pct"] = fin["free_cash_flow"] / fin["revenue"] * 100
fin["revenue_growth_pct"] = fin["revenue"].pct_change() * 100
fin["year"] = fin["fiscal_year"].str[-4:]
fin["source"] = SRC_IS
fin.to_csv(OUT / "financials_fy2022_fy2026.csv", index=False)
print("wrote financials_fy2022_fy2026.csv", len(fin), "rows")

# 2. Revenue by market, with source and year
mk = pd.read_csv(DCF / "data" / "processed" / "revenue_by_market.csv")
mk["data_center_share_pct"] = mk["data_center"] / mk["total_revenue"] * 100
mk["gaming_share_pct"] = mk["gaming"] / mk["total_revenue"] * 100
mk["year"] = mk["fiscal_year"].str[-4:]
mk["source"] = SRC_IS
mk.to_csv(OUT / "revenue_by_market.csv", index=False)
print("wrote revenue_by_market.csv", len(mk), "rows")

# 3. Forecast FY2027 to FY2031, from the DCF results file
fc = pd.read_csv(DCF / "results" / "05_dcf.csv")
fc = fc.rename(columns={"ebit": "operating_income"})
fc["year"] = fc["fiscal_year"].str[-4:]
fc["source"] = SRC_DCF
fc.to_csv(OUT / "forecast_fy2027_fy2031.csv", index=False)
print("wrote forecast_fy2027_fy2031.csv", len(fc), "rows")

# 4. Valuation summary, one row, from the DCF summary file
vs = pd.read_csv(DCF / "results" / "05_dcf_summary.csv")
vs["valuation_date"] = "2026-11-25"
vs["year"] = 2026
vs["source"] = SRC_DCF
vs.to_csv(OUT / "valuation_summary.csv", index=False)
print("wrote valuation_summary.csv")

# 5. Sensitivity grids, copied from the DCF results
for name in ["06_sensitivity_wacc_tg.csv", "06_sensitivity_exit.csv"]:
    shutil.copy(DCF / "results" / name, OUT / name[3:])
    print("copied", name)

# 6. Industry market size, from the deep dive. The source file has unquoted
# commas in two notes fields, so parse it by hand: first five fields are
# fixed, the rest belong to the notes column.
import csv as _csv
with open(DEEP / "data" / "processed" / "market_size_annual.csv", newline="") as _f:
    _rows = list(_csv.reader(_f))
_ms = pd.DataFrame(
    [{"year": int(r[0]), "total_sales_usd_bn_sia_wsts": float(r[1]),
      "total_revenue_usd_bn_gartner": float(r[2]),
      "growth_pct_sia_wsts": float(r[3]) if r[3] else None,
      "source": r[4], "notes": ", ".join(r[5:])}
     for r in _rows[1:]])
_ms.to_csv(OUT / "industry_market_size.csv", index=False)
print("wrote industry_market_size.csv", len(_ms), "rows")

# 7. Top vendors 2024, Gartner, from the deep dive
tv = pd.read_csv(DEEP / "data" / "processed" / "top_vendors_2024_gartner.csv")
tv["year"] = 2024
tv.to_csv(OUT / "top_vendors_2024.csv", index=False)
print("wrote top_vendors_2024.csv", len(tv), "rows")

# 8. Peer economics, from the deep dive
pe = pd.read_csv(DEEP / "data" / "processed" / "company_economics.csv")
pe["year"] = pe["fiscal_year"]
pe.to_csv(OUT / "peer_economics.csv", index=False)
print("wrote peer_economics.csv", len(pe), "rows")

# 9. Foundry share, from the deep dive
fd = pd.read_csv(DEEP / "data" / "processed" / "foundry_share.csv")
fd.to_csv(OUT / "foundry_share.csv", index=False)
print("wrote foundry_share.csv", len(fd), "rows")

# 10. Segments 2025, SIA, from the deep dive
sg = pd.read_csv(DEEP / "data" / "processed" / "segments_2025_sia.csv")
sg.to_csv(OUT / "segments_2025.csv", index=False)
print("wrote segments_2025.csv", len(sg), "rows")

# 11. WACC inputs, from the DCF
wi = pd.read_csv(DCF / "data" / "processed" / "market_inputs.csv")
wi.to_csv(OUT / "wacc_inputs.csv", index=False)
print("wrote wacc_inputs.csv", len(wi), "rows")
print("done")
