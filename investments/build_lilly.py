#!/usr/bin/env python3
"""Build investments/lilly.html — LLY poster mirroring spacex.html / nvda.html's design system.
Banner header, banner CSS/JS, and poster CSS are lifted verbatim from nvda.html.

STANDING RULE — TOP GAP, ZERO DEAD SPACE (David, Nov 26, 2026): the .poster flex gap
(10px, inherited from nvda.html) is the single standard gap between the header banner
and the first content. Never add top padding/margin or spacer elements.

STANDING RULE — ADVISORY AT TOP + 1-YEAR CHART (David, Nov 30, 2026): the decision
strip sits directly under the hero, followed by the wide interactive 1-year chart
(poster_chart.py, fresh Yahoo data). There is NO coach/advisory cell at the bottom.

LLY stance (rotation plan, Nov 26, 2026): HOLD — 15 shares, cost $13,373, +53% on
cost at the plan check, a winner the plan does not touch. The GLP-1 leader — the
mirror image of the Novo exit on the Novo poster."""
import re, pathlib, sys
sys.path.insert(0, '/home/hatch/workspace/investments')
import poster_chart

NV = pathlib.Path('/home/hatch/workspace/investments/nvda.html').read_text()
OUT = pathlib.Path('/home/hatch/workspace/investments/lilly.html')

poster_css = re.search(r'<style>(.*?)</style>', NV, re.S).group(1)
banner_css = re.search(r'<style id="peptopia-banner-css">(.*?)</style>', NV, re.S).group(1)
banner_hdr = re.search(r'<header class="peptopia-hdr">.*?</header>', NV, re.S).group(0)
banner_js = re.search(r'<script id="peptopia-banner-js">(.*?)</script>', NV, re.S).group(1)

NW = 'https://www.newswire.ca/news-releases/lilly-s-foundayo-r-orforglipron-approved-as-canada-s-first-and-only-once-daily-glp-1-pill-for-weight-loss-819355194.html'
TREND = 'https://trendonomist.com/health-canada-approves-countrys-first-once-daily-glp-1-weight-loss-pill-offering-an-alternative-to-injections/'
FH = 'https://finnhub.io/?q=%22LLY%22'
MB_CMP = 'https://www.marketbeat.com/compare-stocks/?Symbols=NYSE:LLY,NYSE:NVO,OTCMKTS:DSNKY,NYSE:MRK'

# ---- DECISION STRIP + CHART (auto-built from the fresh Yahoo fetch at build time) ----
_rows, _px = poster_chart.fetch('LLY')
SH, COST, PORT = 15, 13373.0, 1186858.0
_val = SH * _px
_pct_port = _val / PORT * 100
_vs_cost = (_val - COST) / COST * 100
_lo, _hi = 850.51, 1475.25
_bar = round((_px - _lo) / (_hi - _lo) * 100)
decide_html = f'''
  <!-- DECISION STRIP -->
  <section class="coach decide">
    <h2>🎯 Decision Strip — The Call</h2>
    <div class="dgrid">
      <div class="dstat"><div class="dv">${_px:,.2f}</div><div class="dk">LLY latest check · Tue Dec 1</div></div>
      <div class="dstat"><div class="dv">HOLD</div><div class="dk">Winner — untouched by the rotation plan</div></div>
      <div class="dstat"><div class="dv">≈ ${_val:,.0f}</div><div class="dk">Position value today · 15 shares</div></div>
      <div class="dstat"><div class="dv">+{_vs_cost:.0f}% on cost</div><div class="dk">Vs your $13,373 cost · GLP-1 leader, still extending the lead</div></div>
    </div>
    <p><strong>The plan:</strong> hold. Lilly is the winning side of the GLP-1 trade — the reason the Novo position is being exited is, in large part, that this company keeps taking the growth: Foundayo, its once-daily GLP-1 pill, was announced today as Canada's first approved oral GLP-1 for weight loss, while Novo's rival pill still waits. The rotation plan lists LLY among the winners it does not touch, and there is no sell level or add level on the books. Small position, strong story, nothing to do. Every trade is your own call and your own tap.</p>
  </section>
'''
chart_html = poster_chart.chart_block(
    'LLY', [(891.50, 'Your avg cost', '#0070D0'), (1475.25, '52-wk high', '#C20F1E')],
    '📊 LLY — The Past Year')

body = f'''
  <!-- HERO -->
  <header class="hero">
    <div class="row" style="justify-content:space-between">
      <span class="chip tint-mint">💉 LLY DAILY POSTER</span>
      <span style="display:inline-flex;gap:6px">
        <span class="chip">Tue · Dec 1, 2026</span>
      </span>
    </div>
    <div class="row" style="margin-top:8px;gap:14px">
      <div>
        <h1><a href="https://www.lilly.com" target="_blank" rel="noopener">Eli Lilly · LLY</a></h1>
        <div class="sub">Lilly traded near $1,405.73 late Tuesday morning, up 0.82% on the day, as the company announced Health Canada's approval of Foundayo — the first once-daily GLP-1 pill for weight loss in Canada — your 15-share position is worth ≈ $21,086 at this price, up about 58% on your cost, and the rotation plan leaves it exactly where it is.</div>
      </div>
    </div>
    <div class="row" style="margin-top:8px;gap:12px">
      <span class="price">$1,405.73</span>
      <span class="chg" style="color:#0E8A2E">▲ $11.41 · +0.82% late-morning Tue</span>
      <span class="meta">vs Mon close $1,394.32 · Mkt cap ≈ $1.31T · Beta 0.4 · P/E ≈ 47.5</span>
    </div>
    <div class="bar-wrap">
      <div class="bar"><div class="mark" style="left:{_bar}%"></div></div>
      <div class="bar-lab"><span>52-wk low $850.51</span><span>◉ Now: $1,405.73</span><span>52-wk high $1,475.25</span></div>
    </div>
  </header>
{decide_html}
{chart_html}

  <!-- HERO STATEMENTS -->
  <div class="grid2">
    <article class="hero-card hc-pos">
      <span class="tag g">▲ Hero · Positive</span>
      <h3>Foundayo wins Canada — the first once-daily GLP-1 pill approved for weight loss, announced today</h3>
      <p>Eli Lilly Canada announced December 1 that Health Canada has issued a Notice of Compliance for Foundayo (orforglipron) for both weight management and type 2 diabetes — the first and only GLP-1 pill approved for weight loss in Canada, with Novo's oral Wegovy still awaiting authorization there. The data behind it: in ATTAIN-1, patients on the highest dose who stayed on treatment lost an average of 11.2% of body weight versus 2.1% on placebo, and the ACHIEVE program consistently brought HbA1c under 7%. Canadian pharmacies are expected to stock it from January 2027. It is the latest marker in the race your portfolio is positioned on both sides of — Lilly extending, Novo defending. <a href="{NW}">Lilly via CNW — Foundayo approved as Canada's first once-daily GLP-1 pill, Dec 1</a> · <a href="{TREND}">Trendonomist — Health Canada approves first once-daily GLP-1 weight-loss pill</a></p>
    </article>
    <article class="hero-card hc-neg">
      <span class="tag r">▼ Hero · Negative</span>
      <h3>The price already assumes the win — ≈47× earnings, 5% under the high, with litigation and reimbursement wrinkles</h3>
      <p>At ≈ $1.31 trillion and a trailing P/E near 47.5, Lilly is priced for the GLP-1 story to keep compounding for years — the stock is still about 5% below its November 16 high of $1,475.25 after a 31% six-month run, and any stumble in the pill rollout gets punished first and analyzed later. Two quieter items sit underneath: Lilly withdrew its Canadian weight-management reimbursement review in October (the diabetes review continues, with an expert committee December 16), so Canadian coverage terms are unsettled even after approval; and the U.S. GLP-1 litigation pile — thousands of plaintiffs suing Lilly and Novo over alleged undisclosed side effects — keeps growing in the background. Neither dents today's approval; both cap how much good news the multiple can absorb. <a href="{FH}">Finnhub — LLY snapshot (P/E 47.5, market cap $1.31T, returns), Dec 1</a></p>
    </article>
  </div>

  <!-- SENTIMENT -->
  <section class="card">
    <h2>🧭 Sentiment &amp; Direction</h2>
    <div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:6px">
      <span class="chip tint-green">Late-morning Tue: +0.82% to $1,405.73</span>
      <span class="chip tint-green">5 sessions: +4.23% · 6 months: +31.94%</span>
      <span class="chip tint-green">Year to date: +30.65% · 1 year: +34.21%</span>
      <span class="chip tint-lilac">1 month: −0.49% — consolidating under the Nov 16 high</span>
      <span class="chip tint-lilac">Next: Canada diabetes committee Dec 16 · Q4 earnings est. Feb 2, 2027</span>
      <span class="chip">Tue range so far: $1,394.76–$1,420.17 · open $1,401.93 · volume 0.7M shares and building vs ≈3.0M average</span>
    </div>
    <p><strong>Read (sentiment, not fact):</strong> The leader is leading. A month of sideways consolidation after a huge run, positive approval news on top, and a low beta (0.4) that makes the ride calmer than the headline multiple suggests. The sentiment question for Lilly is never demand — it is how much perfection is already in the price.</p>
  </section>

  <!-- 1 · OVERVIEW -->
  <section class="card">
    <h2>1 · Market Overview &amp; Key Moves</h2>
    <table>
      <tr><td>Latest close (Mon Nov 30)</td><td class="n">$1,394.32 · session range $1,378.29–$1,414.14</td></tr>
      <tr><td>Tue Dec 1 late morning</td><td class="n">$1,405.73 · +$11.41 · +0.82% · open $1,401.93 · range $1,394.76–$1,420.17 so far</td></tr>
      <tr><td>Volume vs average</td><td class="n">0.7M shares so far today vs ≈3.0M average daily volume</td></tr>
      <tr><td>Market value</td><td class="n">≈ $1.31T</td></tr>
      <tr><td>Beta</td><td class="n">0.4 — defensive for a growth name</td></tr>
      <tr><td>Trailing P/E</td><td class="n">≈ 47.5</td></tr>
      <tr><td>50-day average</td><td class="n">$1,292.94 — price well above it</td></tr>
      <tr><td>52-week range</td><td class="n">$850.51 – $1,475.25 (high Nov 16, 2026)</td></tr>
      <tr><td>Q3 2026 (Oct 29)</td><td class="n">EPS $7.48 · revenue $24.4B · revenue mix led by Mounjaro (35%) and Zepbound (21%)</td></tr>
      <tr><td>Next earnings</td><td class="n">Q4 · est. Feb 2, 2027</td></tr>
    </table>
    <p style="margin-top:6px">Today's catalyst is the Foundayo Canada announcement — first-mover status for the oral GLP-1 in another major market, with U.S. Foundayo on sale since January 2026 and a January 2027 Canadian pharmacy launch expected. The GLP-1 race frame for the week: Lilly's pill approved, Novo's oral Wegovy still pending in Canada, and Bank of America downgrading Novo this morning partly on exactly this share-shift. Key levels: the $1,475.25 November high overhead, the 50-day at $1,292.94 far below, and your average cost at $891.50 marking how early this position was built. <a href="{MB_CMP}">MarketBeat — LLY vs NVO comparison (market cap, beta, average volume)</a></p>
  </section>

  <!-- 2 · HIS PLAN -->
  <section class="card">
    <h2>2 · Your Plan — Decided</h2>
    <table>
      <tr><td>Stance (rotation plan, Nov 26, 2026)</td><td class="n">Hold · winner untouched</td></tr>
      <tr><td>Status</td><td class="n">Held · 15 shares · Rollover IRA · no orders standing</td></tr>
      <tr><td>Cost basis</td><td class="n">$13,373 · ≈ $891.50 / share · position is +{_vs_cost:.1f}% vs cost</td></tr>
      <tr><td>Role in the portfolio</td><td class="n">GLP-1 leader exposure · the growth side of the pharma pair</td></tr>
      <tr><td>Rotation plan</td><td class="n">Not a funding source — exits are Novo and FXAIX only</td></tr>
      <tr><td>The pair trade, in one line</td><td class="n">Exit the laggard (Novo) · keep the leader (Lilly)</td></tr>
    </table>
    <p style="margin-top:6px">The plan's language is plain: "Winners untouched — CVX, AAPL, AMZN, LLY, AMGN, ET are all up 43–119% on cost. The plan does not touch them." Lilly is the smallest of the winners by dollars and the most thematic: it is the standing answer to the Novo exit. Holding the company that is winning the category while selling the one losing it is the whole logic of the rotation in miniature. No trade has been placed and none is staged; execution of any future change would be your own action under your financial lock.</p>
  </section>

  <!-- 3 · POSITION SIZING -->
  <section class="card">
    <h2>3 · Position Sizing</h2>
    <div class="grid3">
      <div class="stat"><div class="v">15 sh</div><div class="k">Shares held · Rollover IRA</div></div>
      <div class="stat"><div class="v">≈ ${_val:,.0f}</div><div class="k">Value at today's price</div></div>
      <div class="stat"><div class="v">{_pct_port:.1f}%</div><div class="k">Of $1,186,858 portfolio</div></div>
      <div class="stat"><div class="v">$13,373</div><div class="k">Cost basis · +{_vs_cost:.0f}% vs cost today</div></div>
    </div>
    <p>A toe-hold by design — under 2% of the portfolio, big enough to matter if the GLP-1 decade plays out, small enough that even a bad year for the name is a rounding error against the TSP core. If the story keeps compounding, the position's job is simply to be there.</p>
  </section>

  <!-- 4 · RISK NOTES -->
  <section class="card">
    <h2>4 · Risk Notes</h2>
    <ul>
      <li><strong>Valuation:</strong> ≈ 47.5× trailing earnings at ≈ $1.31T. The multiple prices in years of GLP-1 dominance; it leaves no room for a supply stumble, a safety headline, or a competitor's better pill.</li>
      <li><strong>Concentration of story:</strong> Mounjaro and Zepbound are over half of revenue. The franchise is the company, for now — pipeline breadth (oncology, immunology) is real but secondary.</li>
      <li><strong>Reimbursement friction:</strong> approval is not coverage — Lilly withdrew the Canadian weight-management reimbursement review in October, and U.S. pricing politics around GLP-1s stay live into 2027. Volume growth depends on payers saying yes.</li>
      <li><strong>Litigation overhang:</strong> thousands of U.S. plaintiffs allege undisclosed GLP-1 side effects against Lilly and Novo. Early-stage and industry-wide, but it is a permanent headline generator.</li>
      <li><strong>Competition:</strong> Novo's oral Wegovy, Amgen's and others' candidates, and eventually generics all aim at the same market. Lilly's lead is wide today; the pill form factor is exactly where leads get contested.</li>
      <li><strong>Position size cuts both ways:</strong> at 15 shares, the risk to the portfolio is minimal — and so is the benefit if Lilly doubles again. That asymmetry is the plan's choice, not an oversight.</li>
    </ul>
  </section>

  <!-- SOURCES -->
  <section class="card srcs">
    <h2>🔗 Sources</h2>
    <p><a href="{NW}">Lilly / CNW — Foundayo (orforglipron) approved as Canada's first once-daily GLP-1 pill for weight loss, Dec 1</a> · <a href="{TREND}">Trendonomist — Health Canada approval details, Novo oral Wegovy still pending, pharmacy launch expected Jan 2027</a> · <a href="{FH}">Finnhub — LLY snapshot (Dec 1 late morning $1,404–$1,406, open $1,401.93, high $1,420.17, low $1,394.76, prev close $1,394.32, market cap $1.31T, P/E 47.5, beta 0.38)</a> · <a href="{MB_CMP}">MarketBeat — LLY/NVO comparison (beta 0.4, average volume ≈3.0M, 50-day $1,292.94)</a> · Rotation plan on file: Rotation Plan, Nov 26, 2026 (winners untouched)</p>
  </section>

  <p class="foot">LLY poster · Finance Portal · Prices from market data, can move after publication · Research summary for your own portfolio — not financial advice.</p>
'''

html = f'''<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>LLY Daily Poster — Tuesday, December 1, 2026</title>
<link rel="apple-touch-icon" href="/Tuscarora_Arboretum/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@700;800&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&display=swap" rel="stylesheet">
<style>{poster_css}</style>
<style id="peptopia-banner-css">{banner_css}</style>
</head>
<body>
<div class="poster">
{banner_hdr}
{body}
</div>
<script id="peptopia-banner-js">{banner_js}</script>
</body>
</html>'''

OUT.write_text(html)
print("wrote", OUT, len(html), "bytes")
