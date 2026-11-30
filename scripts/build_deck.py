"""Build docs/deck.html (self-contained 10-slide deck) and docs/index.html
(story site, one chapter per notebook).

Run from the project root: python3 scripts/build_deck.py
Charts are embedded as base64 in the deck so it is one file. The story
site references docs/charts/ by relative path. No em dash anywhere.
"""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CH = ROOT / "charts"
DOC = ROOT / "docs"
DOC.mkdir(parents=True, exist_ok=True)

GREEN = "#076547"
BLUE = "#2e5f8a"
RED = "#b3402e"


def img64(name):
    data = base64.b64encode((CH / name).read_bytes()).decode()
    return f"data:image/png;base64,{data}"


def fig(name, caption):
    return (f'<figure><img src="{img64(name)}" alt="{caption}">'
            f"<figcaption>{caption}</figcaption></figure>")


CSS = """
body { font-family: Georgia, serif; line-height: 1.55; color: #1a1a1a;
  max-width: 960px; margin: 0 auto; padding: 24px; background: #fdfdf8; }
h1 { font-size: 2em; line-height: 1.2; color: #076547; }
h2 { color: #076547; border-bottom: 2px solid #076547; padding-bottom: 6px; }
h3 { color: #2e5f8a; }
.slide { background: white; border: 1px solid #ccc; border-radius: 8px;
  padding: 28px 32px; margin: 28px 0; box-shadow: 0 2px 8px rgba(0,0,0,0.08);
  min-height: 520px; position: relative; }
.slide .num { position: absolute; top: 14px; right: 20px; color: #8a8a8a;
  font-size: 0.9em; }
.slide .kicker { color: #076547; font-weight: bold; letter-spacing: 1px;
  text-transform: uppercase; font-size: 0.85em; }
figure { margin: 18px 0; }
img { max-width: 100%; height: auto; border: 1px solid #ccc; }
figcaption { font-size: 0.85em; color: #555; margin-top: 6px; }
table { border-collapse: collapse; width: 100%; margin: 16px 0; font-size: 0.95em; }
th, td { border: 1px solid #bbb; padding: 8px; text-align: left; }
th { background: #076547; color: white; }
.lead { font-size: 1.15em; }
.answer { background: #e8f5ee; border-left: 4px solid #076547; padding: 14px; }
.warn { background: #fff3e0; border-left: 4px solid #b3402e; padding: 14px; }
.big { font-size: 2.2em; color: #076547; font-weight: bold; }
.red { color: #b3402e; font-weight: bold; }
nav a { margin-right: 14px; color: #076547; }
.half { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
@media print {
  body { background: white; padding: 0; }
  .slide { box-shadow: none; page-break-after: always; margin: 0;
    border: none; min-height: auto; }
  nav { display: none; }
}
"""

SLIDES = []

SLIDES.append(f"""
<section class="slide"><span class="num">01 / 10</span>
<p class="kicker">Stock pitch deck</p>
<h1>Nvidia (NVDA): a great company at a demanding price</h1>
<p class="lead">I am Jesus Avalos. I valued Nvidia with a discounted cash flow, I studied
the chip industry around it, and now I put the two together in ten slides, the way
an equity analyst would pitch a stock.</p>
<p class="answer"><strong>The short version:</strong> the business is superb. The price is
the problem. My DCF says one share is worth $58.23. Exit multiples say $137.77 to
$193.96. The market closed at $149.30 on November 25, 2026. My verdict is Hold.</p>
<p><strong>Valuation date:</strong> November 25, 2026. <strong>Market close:</strong>
$149.30. <strong>Base price target:</strong> $138. <strong>Range:</strong> $58 to $194.</p>
<p><em>This is a learning portfolio project. It is not investment advice. Do not buy
or sell Nvidia on the basis of this deck.</em></p>
</section>
""")

SLIDES.append("""
<section class="slide"><span class="num">02 / 10</span>
<p class="kicker">Thesis</p>
<h2>The thesis in four lines</h2>
<ol>
<li><strong>Nvidia is the No. 1 chip vendor in the world.</strong> Gartner puts it first
in 2024 at $76.7 billion, 11.7 percent share, up 120.1 percent.</li>
<li><strong>The business is superb.</strong> Revenue of $215,938 million in fiscal 2026,
a 71.1 percent gross margin, a 60.4 percent operating margin, and free cash flow of
$96,676 million.</li>
<li><strong>The price is the problem.</strong> My DCF, at a 16.06 percent WACC, says
$58.23 a share, 61.0 percent below the market close of $149.30.</li>
<li><strong>But a second method softens the verdict.</strong> Valuing fiscal 2031 EBITDA
of $287,622 million at 20 times gives $137.77, and at 30 times it gives $193.96.</li>
</ol>
<p class="answer"><strong>Price target:</strong> <span class="big">$138</span> (the 20 times
exit price of $137.77, rounded), with a range of $58 to $194. <strong>Verdict: Hold</strong>
at $149.30. The market sits inside the exit range and far above the DCF, so there is
no simple buy or sell here.</p>
</section>
""")

SLIDES.append(f"""
<section class="slide"><span class="num">03 / 10</span>
<p class="kicker">Company</p>
<h2>The company: one market now runs it</h2>
<p>Nvidia designs chips. It does not make them. TSMC makes them, and that matters
later in this deck. In fiscal 2026, ended January 25, 2026, Nvidia earned $215,938
million of revenue. Data Center was $193,737 million of that, 89.7 percent. Gaming
was $16,042 million, 7.4 percent. In fiscal 2022, Data Center was only 39.4 percent
and Gaming was 46.3 percent. The company changed completely in four years.</p>
<p>It spends heavily to stay ahead. Research and development was $18,497 million in
fiscal 2026. It also returns cash. It spent $40,086 million buying back its own shares
in fiscal 2026 and paid $974 million in dividends.</p>
<div class="half">
{fig("02_revenue_mix.png", "Revenue by market, FY2022 to FY2026. Source: Nvidia 10-K filings, SEC EDGAR, via my DCF project.")}
{fig("06_peer_margins.png", "Peer margins, latest reported year each. Nvidia FY2026, TSMC, Broadcom, Intel and AMD FY2025, ASML FY2024. Source: semiconductor deep dive.")}
</div>
</section>
""")

SLIDES.append(f"""
<section class="slide"><span class="num">04 / 10</span>
<p class="kicker">Industry</p>
<h2>The industry: record sales, concentrated factories</h2>
<p>Global semiconductor sales hit $791.7 billion in 2025, up 25.6 percent from $630.5
billion in 2024, according to SIA on February 6, 2026. Logic was $301.9 billion and
memory was $223.1 billion. Together they were 66.3 percent of the market. Data center
semiconductor revenue was $112 billion in 2024, up from $64.8 billion in 2023,
according to Gartner in February 2025. That is the wave Nvidia rides.</p>
<p>The factory is more concentrated than the vendor list. TSMC held 69.9 percent of
foundry revenue in 2025, at $122.5 billion, according to TrendForce in March 2026.
Samsung Foundry was a distant second at 7.2 percent. ASML is the only company in the
world that makes EUV lithography machines.</p>
<div class="half">
{fig("04_industry_market.png", "Global semiconductor sales, SIA. Source: SIA press release, Feb 6, 2026.")}
{fig("05_top_vendors.png", "Top 10 semiconductor vendors, 2024. Source: Gartner final results, Apr 10, 2025.")}
</div>
</section>
""")

SLIDES.append(f"""
<section class="slide"><span class="num">05 / 10</span>
<p class="kicker">Financials</p>
<h2>The financials: growth, margins, and cash</h2>
<p>Revenue went from $26,914 million in fiscal 2022 to $215,938 million in fiscal 2026,
about 8 times bigger in four years, a compound growth rate of 68.3 percent a year.
Growth was 125.9 percent in fiscal 2024, 114.2 percent in fiscal 2025, and 65.5 percent
in fiscal 2026. It is slowing, and at this size it has to.</p>
<p>Margins stayed high. The gross margin was 71.1 percent in fiscal 2026, the operating
margin 60.4 percent, and net income was $120,067 million, 55.6 percent of revenue.
Operating cash flow was $102,718 million, capital spending was only $6,042 million,
so free cash flow was $96,676 million, 44.8 percent of revenue.</p>
<div class="half">
{fig("01_revenue_growth.png", "Nvidia revenue, FY2022 to FY2026. Source: Nvidia 10-K filings, SEC EDGAR, via my DCF project.")}
{fig("03_margins_and_fcf.png", "Margins and free cash flow, FY2022 to FY2026. Source: Nvidia 10-K filings, SEC EDGAR, via my DCF project.")}
</div>
</section>
""")

SLIDES.append(f"""
<section class="slide"><span class="num">06 / 10</span>
<p class="kicker">Valuation</p>
<h2>The valuation: the DCF says $58.23</h2>
<p>I rebuilt the DCF from my Project 01 in notebook 03, and it matches exactly. The
WACC is 16.06 percent, from a cost of equity of 16.10 percent: a 4.85 percent risk free
rate, the 10 year Treasury yield on November 25, 2026, plus a beta of 2.25 times a 5
percent equity risk premium. Debt is only 0.31 percent of capital, so the WACC is
almost all equity.</p>
<p>Forecast free cash flow grows from $126,686 million in fiscal 2027 to $222,458
million in fiscal 2031. The present value of those five years is $565,828 million.
The terminal value is $1,681,222 million, worth $798,292 million today, which is 58.5
percent of the enterprise value. Enterprise value is $1,364,120 million. Add net cash
of $51,144 million, divide by 24,304 million shares, and one share is worth
<span class="red">$58.23</span>, 61.0 percent below the market close of $149.30.</p>
{fig("07_valuation_bridge.png", "DCF bridge, $ billions. Source: DCF rebuild in notebook 03, from my DCF project.")}
</section>
""")

SLIDES.append("""
<section class="slide"><span class="num">07 / 10</span>
<p class="kicker">Catalysts</p>
<h2>Catalysts: what could push the price up</h2>
<ul>
<li><strong>AI data center demand keeps growing.</strong> Data center semiconductor
revenue was $112 billion in 2024, up from $64.8 billion in 2023 (Gartner, February
2025). Nvidia's Data Center revenue grew 68 percent in fiscal 2026 alone.</li>
<li><strong>The buildout keeps being funded.</strong> Worldwide semiconductor equipment
billings were $135.1 billion in 2025, up 15 percent from $117.1 billion in 2024
(SEMI, April 7, 2026). TSMC guided 2026 capital spending of $52 to $56 billion.</li>
<li><strong>Memory stays tight.</strong> Three companies held 93 percent of DRAM revenue
in the third quarter of 2025, and SK hynix led high-bandwidth memory with 57 percent
(Counterpoint, Q3 2025). Tight memory helps the AI hardware cycle, and it also
limits it, so this is a catalyst and a risk at once.</li>
<li><strong>The industry could keep growing.</strong> SIA projected roughly $1 trillion
in global sales in 2026. That is a projection, not a result, and I do not use it as
a fact anywhere in this deck.</li>
</ul>
<p>If Data Center demand stays at fiscal 2026 levels for two more years instead of
fading the way my forecast assumes, the DCF price rises a lot. That is the bull case,
and it is measurable in notebook 04.</p>
</section>
""")

SLIDES.append("""
<section class="slide"><span class="num">08 / 10</span>
<p class="kicker">Risks</p>
<h2>Risks: what could break the story</h2>
<ul>
<li><strong>Concentration.</strong> Data Center is 89.7 percent of revenue, and large
cloud companies were $123.8 billion of that in fiscal 2026, against $70.0 billion
from AI cloud, industrial, and enterprise customers (company disclosures as reported
in October 2026). A few customers drive most of the business.</li>
<li><strong>One factory.</strong> TSMC held 69.9 percent of foundry revenue in 2025.
If TSMC has a problem, Nvidia has a problem, and there is no second source at that
scale.</li>
<li><strong>Governments.</strong> US export controls on advanced chips started on
October 7, 2022 and were tightened in October 2023. China announced a $47.5 billion
domestic chip fund in May 2024. The $4.5 billion H20 inventory charge in the first
quarter of fiscal 2026 shows what export rules can cost.</li>
<li><strong>Margins fade.</strong> My forecast already assumes the operating margin
fades from 58 percent to 54 percent. A 60 percent margin invites competition and
pricing pressure.</li>
<li><strong>The discount rate.</strong> At a 10 percent WACC the DCF price would be
$107.17. At 20 percent it would be $44.75. The whole valuation turns on the beta
of 2.25, which is an estimate, not a filing.</li>
</ul>
</section>
""")

SLIDES.append(f"""
<section class="slide"><span class="num">09 / 10</span>
<p class="kicker">Target</p>
<h2>The target: a range, not a single number</h2>
<p>The market price implies a WACC of about 7.92 percent on my cash flows, at 2.5
percent terminal growth. My WACC is 16.06 percent. That gap is the argument. The
exit multiple check values the same forecast a different way, and it lands much
closer to the market.</p>
<table>
<tr><th>Case</th><th>Price</th><th>vs market</th></tr>
<tr><td>DCF, WACC 16.06 percent, growth 2.5 percent</td><td>$58.23</td><td>-61.0 percent</td></tr>
<tr><td>Exit 10x FY2031 EBITDA of $287,622m</td><td>$81.58</td><td>-45.4 percent</td></tr>
<tr><td>Exit 15x FY2031 EBITDA</td><td>$109.67</td><td>-26.5 percent</td></tr>
<tr><td><strong>Exit 20x FY2031 EBITDA, base target</strong></td><td><strong>$137.77</strong></td><td>-7.7 percent</td></tr>
<tr><td>Exit 25x FY2031 EBITDA</td><td>$165.87</td><td>+11.1 percent</td></tr>
<tr><td>Exit 30x FY2031 EBITDA</td><td>$193.96</td><td>+29.9 percent</td></tr>
<tr><td>Market close, Nov 25, 2026</td><td>$149.30</td><td>-</td></tr>
</table>
{fig("08_target_range.png", "Price target range vs market close. Source: notebook 04, recomputed from the DCF forecast.")}
</section>
""")

SLIDES.append("""
<section class="slide"><span class="num">10 / 10</span>
<p class="kicker">Verdict</p>
<h2>The verdict: Hold at $149.30</h2>
<p class="answer"><strong>Verdict: Hold.</strong> Base price target <strong>$138</strong>
(the 20 times exit price of $137.77, rounded). Range <strong>$58 to $194</strong>.
The market, at $149.30, sits inside the exit range and far above the DCF. I would
get more interested near $138 or below, and I would change my mind if the beta case
or the growth case moved.</p>
<p><strong>What would change my mind:</strong></p>
<ul>
<li>A lower beta, or a lower WACC, would lift the DCF price fast. At a 10 percent WACC
it would be $107.17, still below the market, but much closer.</li>
<li>Data Center growth staying near fiscal 2026 levels for two more years would lift
both the DCF and the exit values.</li>
<li>A price near $138 or below would put the market at or under my base target, which
is a different decision from buying at $149.30.</li>
<li>On the other side, a TSMC disruption, tighter export controls, or a sharp margin
fall would push me toward the DCF end of the range.</li>
</ul>
<p><em>This is a learning portfolio project, not investment advice. It describes what
I found and how I found it. It does not tell you to buy, sell, or hold Nvidia.</em></p>
<p>Sources: my DCF project at github.com/jwavalosq/dcf-valuation-nvidia and my
semiconductor deep dive at github.com/jwavalosq/semiconductor-industry-deep-dive.
Full sources and verification are in BUILD_REPORT.md and PROVENANCE.md.</p>
</section>
""")

deck = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Nvidia (NVDA) stock pitch deck, by Jesus Avalos</title>
<style>{CSS}</style>
</head>
<body>
<nav><a href="#slide-1">Cover</a><a href="#slide-2">Thesis</a><a href="#slide-3">Company</a>
<a href="#slide-4">Industry</a><a href="#slide-5">Financials</a><a href="#slide-6">Valuation</a>
<a href="#slide-7">Catalysts</a><a href="#slide-8">Risks</a><a href="#slide-9">Target</a>
<a href="#slide-10">Verdict</a></nav>
<h1>Nvidia (NVDA): a great company at a demanding price</h1>
<p class="lead">A 10-slide stock pitch by Jesus Avalos. Valuation date November 25, 2026.
Market close $149.30. Base price target $138. Verdict: Hold.</p>
{''.join(SLIDES)}
<p><em>Learning portfolio project, not investment advice. Print this page to save the
deck as a PDF: use your browser print dialog, one slide per page.</em></p>
</body>
</html>
"""

(DOC / "deck.html").write_text(deck)
print("wrote docs/deck.html, slides:", len(SLIDES))

# ---------------------------------------------------------------- story site
def sfig(name, caption):
    return (f'<figure><img src="charts/{name}" alt="{caption}">'
            f"<figcaption>{caption}</figcaption></figure>")


site = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Nvidia stock pitch deck: the story behind the slides</title>
<style>{CSS}</style>
</head>
<body>
<nav><a href="#question">The question</a><a href="#company">Company</a>
<a href="#industry">Industry</a><a href="#valuation">Valuation</a>
<a href="#target">Target</a><a href="#verdict">Verdict</a>
<a href="deck.html">The 10-slide deck</a></nav>
<h1>Nvidia (NVDA): a great company at a demanding price</h1>
<p class="lead">I am Jesus Avalos. This is Project 02 of my three finance portfolio projects,
the 10-slide Nvidia pitch deck. Project 01 valued Nvidia with a discounted cash flow.
Project 03 studied the semiconductor industry. This project puts the two together the
way an equity analyst would pitch a stock, in ten slides, with every number traced
to its source.</p>
<p class="answer"><strong>The answer, in one line:</strong> the business is superb, the
price is the problem. My DCF says $58.23 a share. Exit multiples say $137.77 to
$193.96. The market closed at $149.30 on November 25, 2026. Base price target $138,
range $58 to $194, verdict Hold.</p>

<h2 id="question">The question</h2>
<p>After the DCF, I had a number and a problem. The number was $58.23. The problem was
that the market said $149.30. A pitch deck forces me to answer the question the DCF
alone cannot: is the market wrong, is my discount rate wrong, or is there a second
way to value the same company that lands closer to the market? The deck answers it
with both methods on the table, and it does not smooth the tension away.</p>

<h2 id="company">Chapter 1. The company and its financials</h2>
<p>Notebook 01. Revenue was $215,938 million in fiscal 2026, up 65.5 percent, after
114.2 percent in fiscal 2025 and 125.9 percent in fiscal 2024. Data Center was
$193,737 million, 89.7 percent of revenue. The gross margin was 71.1 percent, the
operating margin 60.4 percent, net income was $120,067 million, and free cash flow
was $96,676 million, 44.8 percent of revenue. Nvidia also spent $40,086 million
buying back its own shares in fiscal 2026.</p>
{sfig("01_revenue_growth.png", "Nvidia revenue, FY2022 to FY2026. Source: Nvidia 10-K filings, SEC EDGAR, via my DCF project.")}
{sfig("02_revenue_mix.png", "Revenue by market, FY2022 to FY2026. Source: Nvidia 10-K filings, SEC EDGAR, via my DCF project.")}
{sfig("03_margins_and_fcf.png", "Margins and free cash flow, FY2022 to FY2026. Source: Nvidia 10-K filings, SEC EDGAR, via my DCF project.")}

<h2 id="industry">Chapter 2. The industry and the peers</h2>
<p>Notebook 02. Global semiconductor sales hit $791.7 billion in 2025, up 25.6 percent
from $630.5 billion in 2024 (SIA, February 6, 2026). Logic was $301.9 billion and
memory was $223.1 billion, 66.3 percent of the market together. Gartner's final
ranking for 2024 puts Nvidia first at $76.7 billion, 11.7 percent share, up 120.1
percent, ahead of Samsung at $65.7 billion and Intel at $49.8 billion. TSMC held
69.9 percent of foundry revenue in 2025 (TrendForce, March 2026). On margins, Nvidia
leads its peers: 71.1 percent gross and 60.4 percent operating in fiscal 2026, against
Broadcom at 67.8 percent gross in fiscal 2025 and Intel at 34.8 percent gross with a
negative 4.2 percent operating margin.</p>
{sfig("04_industry_market.png", "Global semiconductor sales, SIA. Source: SIA press release, Feb 6, 2026.")}
{sfig("05_top_vendors.png", "Top 10 semiconductor vendors, 2024. Source: Gartner final results, Apr 10, 2025.")}
{sfig("06_peer_margins.png", "Peer margins, latest reported year each. Nvidia FY2026, TSMC, Broadcom, Intel and AMD FY2025, ASML FY2024. Source: semiconductor deep dive.")}

<h2 id="valuation">Chapter 3. The valuation, rebuilt</h2>
<p>Notebook 03. I rebuilt the DCF from my Project 01 and it matches exactly. WACC
16.06 percent, from a cost of equity of 16.10 percent: a 4.85 percent risk free rate
plus a beta of 2.25 times a 5 percent equity risk premium. Forecast free cash flow
grows from $126,686 million in fiscal 2027 to $222,458 million in fiscal 2031. The
present value of those five years is $565,828 million. The terminal value is
$1,681,222 million, worth $798,292 million today, 58.5 percent of the enterprise
value. Enterprise value is $1,364,120 million, equity value is $1,415,264 million,
and the implied share price is $58.23 on 24,304 million shares.</p>
{sfig("07_valuation_bridge.png", "DCF bridge, $ billions. Source: DCF rebuild in notebook 03, from my DCF project.")}

<h2 id="target">Chapter 4. Sensitivity and the target</h2>
<p>Notebook 04. At a 10 percent WACC the DCF price would be $107.17. At 20 percent it
would be $44.75. Terminal growth barely moves it. The market price implies a WACC of
about 7.92 percent on my cash flows. The exit multiple check values fiscal 2031
EBITDA of $287,622 million at a multiple: $81.58 at 10 times, $109.67 at 15 times,
$137.77 at 20 times, $165.87 at 25 times, and $193.96 at 30 times. I set the base
target at the 20 times price, $137.77, rounded to $138, with a range of $58 to $194.</p>
{sfig("08_target_range.png", "Price target range vs market close. Source: notebook 04, recomputed from the DCF forecast.")}

<h2 id="verdict">Chapter 5. The verdict</h2>
<p>Notebook 05. Every headline number on the ten slides was checked against the source
file it came from, and all checks pass. The verdict is Hold at $149.30. The market
sits inside the exit range and far above the DCF, so there is no simple buy or sell.
I would get more interested near $138 or below, and I would change my mind if the
beta case or the growth case moved. This is a learning portfolio project, not
investment advice.</p>

<div class="warn"><strong>The honest limits, read this before you quote a price.</strong>
The DCF price depends entirely on its assumptions, above all the beta of 2.25 and the
forecast that revenue growth fades from 35 percent to 8 percent over five years. The
valuation date is November 25, 2026, and fiscal 2027 quarterly results are not used.
Peer fiscal years differ, so peer comparisons use the latest reported year for each
company. SIA and Gartner measure the market differently, so their totals are never
mixed in one calculation. The SIA projection of roughly $1 trillion in 2026 is a
projection, not a fact.</div>

<p><a href="deck.html">Read the 10-slide deck</a>. Full sources are in PROVENANCE.md,
assumptions and verification in BUILD_REPORT.md.</p>
</body>
</html>
"""

(DOC / "index.html").write_text(site)
print("wrote docs/index.html")
