# Nvidia (NVDA): a great company at a demanding price

I am Jesus Avalos. This is the 10-slide Nvidia stock pitch deck, Project 02 of my
three finance portfolio projects. Project 01 valued Nvidia with a discounted cash
flow. Project 03 studied the semiconductor industry. This project puts the two
together the way an equity analyst would pitch a stock, in ten slides, with every
number traced to its source.

This is a learning portfolio project. It is not investment advice. Do not buy or sell
Nvidia on the basis of this deck.

## The question, and why it matters

After the DCF, I had a number and a problem. The number was $58.23. The problem was
that the market said $149.30. A pitch deck forces me to answer the question the DCF
alone cannot: is the market wrong, is my discount rate wrong, or is there a second
way to value the same company that lands closer to the market? That question is what
this deck is for. A valuation without a story is a spreadsheet. A story without
numbers is an opinion. The deck is both, side by side, so you can argue with either.

## What I did

I reused my two finished projects instead of re-collecting data I already had. The
financials, the forecast, and the WACC come from my DCF project at
github.com/jwavalosq/dcf-valuation-nvidia. The industry size, the vendor rankings,
the foundry shares, and the peer margins come from my semiconductor deep dive at
github.com/jwavalosq/semiconductor-industry-deep-dive. I did not download any new
filings and I did not invent any number. Every figure in the deck is recomputed in
five notebooks from those two sources, and notebook 05 checks every headline number
against the original source file it came from.

The five notebooks run in order:

1. `01_financials_and_company.ipynb`: the company, its revenue mix, its margins, and
its cash.
2. `02_industry_and_peers.ipynb`: the industry, who leads it, and where Nvidia sits
against its peers.
3. `03_valuation_dcf_rebuild.ipynb`: the DCF rebuilt from scratch, step by step, and
checked against Project 01.
4. `04_sensitivity_and_target_math.ipynb`: what would have to change for the market
to be right, the exit multiple check, and the price target.
5. `05_verdict_and_slide_numbers.ipynb`: every slide number in one table, each one
cross-checked against its source.

The deck itself is `docs/deck.html`, one self-contained HTML file with ten slides and
the charts embedded, so it prints cleanly to PDF. `docs/deck.pdf` is that printout.
`docs/index.html` is the story site, one chapter per notebook.

## What I found

Nvidia in fiscal 2026, ended January 25, 2026:

- Revenue $215,938 million, up 65.5 percent, about 8 times bigger than fiscal 2022.
Data Center was $193,737 million, 89.7 percent of revenue. Gaming was $16,042
million, 7.4 percent.
- Gross margin 71.1 percent. Operating margin 60.4 percent. Net income $120,067
million, 55.6 percent of revenue.
- Free cash flow $96,676 million, 44.8 percent of revenue. Share buybacks were
$40,086 million.

The industry around it, from Project 03:

- Global semiconductor sales hit $791.7 billion in 2025, up 25.6 percent (SIA,
February 6, 2026). Logic and memory together were 66.3 percent of the market.
- Nvidia was the No. 1 vendor in 2024 at $76.7 billion, 11.7 percent share, up
120.1 percent (Gartner, April 10, 2025). TSMC held 69.9 percent of foundry revenue
in 2025 (TrendForce, March 2026).

The valuation, at November 25, 2026:

- WACC 16.06 percent, from a cost of equity of 16.10 percent: a 4.85 percent risk
free rate plus a beta of 2.25 times a 5 percent equity risk premium.
- Enterprise value $1,364,120 million. Equity value $1,415,264 million. Implied
share price $58.23, on 24,304 million shares. The market close was $149.30, so the
DCF price is 61.0 percent below the market.
- The terminal value is 58.5 percent of the enterprise value, so most of the answer
comes from the assumption about growth after fiscal 2031.
- The market price implies a WACC of about 7.92 percent on my cash flows. At a 10
percent WACC the DCF price would be $107.17. At 20 percent it would be $44.75.
- The exit multiple check tells a different story. Valuing fiscal 2031 EBITDA of
$287,622 million at 20 times gives $137.77 a share, and at 30 times it gives
$193.96.

## The verdict

**Hold at $149.30. Base price target $138 (the 20 times exit price of $137.77,
rounded). Range $58 to $194.**

I do not smooth the tension away. The DCF says $58.23 and the exit multiples say
$137.77 to $193.96, and the market sits inside the exit range and far above the DCF.
That is why the verdict is Hold, not Buy and not Sell. I would get more interested
near $138 or below, and I would change my mind if the beta case or the growth case
moved.

## Who this helps

It helps me, first, because I can now take a valuation and an industry study and
turn them into a pitch a non-expert can follow in ten slides, with the disagreement
between two methods stated openly instead of hidden. It helps a recruiter see that I
can do the work analysts actually do: read a filing, build a model, check it a second
way, and defend a verdict. It helps a beginner because every slide says where its
numbers come from, and every notebook shows the arithmetic.

## How to run it

You need Python 3.12 and the packages in `requirements.txt`: pandas, matplotlib,
nbformat, nbconvert, nbclient, ipykernel, jupyter_client.

```bash
pip install -r requirements.txt
python3 scripts/build_data.py
python3 scripts/make_charts.py
python3 scripts/build_notebooks.py
python3 scripts/run_notebooks.py
python3 scripts/build_deck.py
```

Or run everything in order with one command:

```bash
python3 scripts/rebuild_all.py
```

Open `docs/deck.html` in a browser for the ten slides, and `docs/index.html` for the
story site. Print `docs/deck.html` to save the deck as a PDF, or use the copy at
`docs/deck.pdf`.

## The honest limits, read this before you quote a price

This is a model and a pitch, not a prediction. The implied price of $58.23 depends
entirely on the assumptions from Project 01, above all the beta of 2.25, which sets
the WACC, and the forecast that revenue growth fades from 35 percent to 8 percent
over five years. If you believe Nvidia's beta should be lower, or its growth should
stay higher for longer, your price will be higher. Say which assumption you changed
and by how much, or the price means nothing.

The valuation date is November 25, 2026, the last trading day before Thanksgiving.
The share price, the Treasury yield, and the beta are all from that date. Fiscal 2027
quarterly results are not used. The model starts from the fiscal 2026 10-K only.

Other limits: peer comparisons use the latest reported year for each company, Nvidia
fiscal 2026 against the others fiscal 2025 and ASML fiscal 2024, so they are not the
same twelve months. SIA counts sales and Gartner counts vendor revenue, so their
totals are close but not identical, and I never mix them in one calculation. The SIA
projection of roughly $1 trillion in 2026 is a projection, not a fact. The base
target of $138 is a judgement built on the 20 times exit multiple, not a computed
value like the DCF price, and notebook 04 says so.

No language model was trained or used here. The numbers come from filings and from
the market sources named in PROVENANCE.md. Nothing in this repo is investment advice,
and nothing here promises a return.

## Files

- `scripts/build_data.py`: builds the tidy CSVs in `data/processed/` from the two
source projects.
- `scripts/make_charts.py`: builds the 8 charts in `charts/` and `docs/charts/`.
- `scripts/build_notebooks.py`: generates notebooks 01 to 05.
- `scripts/run_notebooks.py`: executes all five notebooks from a clean state.
- `scripts/build_deck.py`: builds `docs/deck.html` and `docs/index.html`.
- `scripts/rebuild_all.py`: runs every step above in order.
- `notebooks/`: 01 to 05, executed, zero errors.
- `data/processed/`: 13 small tidy CSVs, each with a source and a year.
- `results/`: the CSV outputs of the five notebooks.
- `charts/` and `docs/charts/`: 8 PNGs each.
- `docs/deck.html`: the 10-slide deck, self-contained, charts embedded.
- `docs/deck.pdf`: the deck printed to PDF, 11 pages (title page plus 10 slides).
- `docs/index.html`: the story site, one chapter per notebook.
- `BUILD_REPORT.md`: exact inputs, sources, assumptions, and verification.
- `PROVENANCE.md`: every data source, filing, and date pulled.
