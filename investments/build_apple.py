#!/usr/bin/env python3
"""Build investments/apple.html — AAPL poster mirroring spacex.html / nvda.html's design system.
Banner header, banner CSS/JS, and poster CSS are lifted verbatim from nvda.html.

STANDING RULE — TOP GAP, ZERO DEAD SPACE (David, Nov 26, 2026): the .poster flex gap
(10px, inherited from nvda.html) is the single standard gap between the header banner
and the first content. Never add top padding/margin or spacer elements.

STANDING RULE — ADVISORY AT TOP + 1-YEAR CHART (David, Nov 30, 2026): the decision
strip sits directly under the hero, followed by the wide interactive 1-year chart
(poster_chart.py, fresh Yahoo data). There is NO coach/advisory cell at the bottom.

AAPL stance (rotation plan, Nov 26, 2026): CORE HOLD — 415 shares, cost $66,118,
+119% on cost at the plan check, a winner the plan does not touch. One of David's
two daily-briefing stocks (Chevron and Apple only)."""
import re, pathlib, sys
sys.path.insert(0, '/home/hatch/workspace/investments')
import poster_chart

NV = pathlib.Path('/home/hatch/workspace/investments/nvda.html').read_text()
OUT = pathlib.Path('/home/hatch/workspace/investments/apple.html')

poster_css = re.search(r'<style>(.*?)</style>', NV, re.S).group(1)
banner_css = re.search(r'<style id="peptopia-banner-css">(.*?)</style>', NV, re.S).group(1)
banner_hdr = re.search(r'<header class="peptopia-hdr">.*?</header>', NV, re.S).group(0)
banner_js = re.search(r'<script id="peptopia-banner-js">(.*?)</script>', NV, re.S).group(1)

TU = 'https://tradersunion.com/news/stocks/show/4488128-apple-stock-forecast-rejection-near-360/'
ABN = 'https://www.americanbankingnews.com/2026/12/01/apple-inc-aapl-stock-acquired-by-asset-one-wealth-management-llc.html'
FH = 'https://finnhub.io/?q=%22AAPL%22'
MB_CMP = 'https://www.marketbeat.com/compare-stocks/?Symbols=NASDAQ:AAPL,NASDAQ:AMZN'

# ---- DECISION STRIP + CHART (auto-built from the fresh Yahoo fetch at build time) ----
_rows, _px = poster_chart.fetch('AAPL')
SH, COST, PORT = 415, 66118.0, 1186858.0
_val = SH * _px
_pct_port = _val / PORT * 100
_vs_cost = (_val - COST) / COST * 100
_lo, _hi = 243.42, 360.83
_bar = round((_px - _lo) / (_hi - _lo) * 100)
decide_html = f'''
  <!-- DECISION STRIP -->
  <section class="coach decide">
    <h2>🎯 Decision Strip — The Call</h2>
    <div class="dgrid">
      <div class="dstat"><div class="dv">${_px:,.2f}</div><div class="dk">AAPL latest check · Tue Dec 1</div></div>
      <div class="dstat"><div class="dv">HOLD · core</div><div class="dk">Winner — untouched by the rotation plan</div></div>
      <div class="dstat"><div class="dv">≈ ${_val:,.0f}</div><div class="dk">Position value today · 415 shares</div></div>
      <div class="dstat"><div class="dv">+{_vs_cost:.0f}% on cost</div><div class="dk">Vs your $66,118 cost · the biggest percentage winner you own</div></div>
    </div>
    <p><strong>The plan:</strong> hold. Apple is the second-largest position in the Rollover IRA and, at +{_vs_cost:.0f}% on cost, the biggest percentage winner in the book — the rotation plan names it untouchable, and the funding for SPCX, Rocket Lab and the third leg comes out of Novo and FXAIX instead. There is no sell level and no add level on the books: today's dip is the stock bumping against the $360 ceiling it has failed at twice, not a change in the story. Apple is one of your two daily-briefing stocks, so this line is checked every morning. Every trade is your own call and your own tap.</p>
  </section>
'''
chart_html = poster_chart.chart_block(
    'AAPL', [(360.83, '52-wk high', '#C20F1E')],
    '📊 AAPL — The Past Year')

body = f'''
  <!-- HERO -->
  <header class="hero">
    <div class="row" style="justify-content:space-between">
      <span class="chip tint-mint">🍎 AAPL DAILY POSTER</span>
      <span style="display:inline-flex;gap:6px">
        <span class="chip">Tue · Dec 1, 2026</span>
      </span>
    </div>
    <div class="row" style="margin-top:8px;gap:14px">
      <div>
        <h1><a href="https://www.apple.com" target="_blank" rel="noopener">Apple · AAPL</a></h1>
        <div class="sub">Apple traded near $350.68 late Tuesday morning, down 0.94% as the shares pulled back again from the $360.83 high set November 13 — your 415-share core position is worth ≈ $145,532 at this price, up about 120% on your cost, and the rotation plan leaves it exactly where it is.</div>
      </div>
    </div>
    <div class="row" style="margin-top:8px;gap:12px">
      <span class="price">$350.68</span>
      <span class="chg" style="color:#C20F1E">▼ $3.32 · −0.94% late-morning Tue</span>
      <span class="meta">vs Mon close $354.00 · Mkt cap ≈ $5.2T · Beta 1.07 · P/E ≈ 39.4</span>
    </div>
    <div class="bar-wrap">
      <div class="bar"><div class="mark" style="left:{_bar}%"></div></div>
      <div class="bar-lab"><span>52-wk low $243.42</span><span>◉ Now: $350.68</span><span>52-wk high $360.83</span></div>
    </div>
  </header>
{decide_html}
{chart_html}

  <!-- HERO STATEMENTS -->
  <div class="grid2">
    <article class="hero-card hc-pos">
      <span class="tag g">▲ Hero · Positive</span>
      <h3>Holiday demand is real — iPhone Duo delivery waits stretched to 39 days after Black Friday</h3>
      <p>Delivery estimates for Apple's premium iPhone Duo ran as long as 39 days in the wake of Black Friday — the classic signature of demand outrunning supply in the biggest quarter of Apple's year. Alongside it, Apple signed commercial news-licensing deals with more than 25 publishers — the Associated Press, BBC, CNN, The Washington Post, USA TODAY among them — so Siri AI can answer from current and archived reporting with links back to the originals. The fundamental backdrop is fresh: fiscal Q4 (reported November 2) beat with $2.10 EPS against $1.99 expected, and Bernstein carries a $380 target while China Renaissance is at $425. <a href="{ABN}">American Banking News — Apple news roundup (iPhone Duo waits, Siri AI publisher deals), Dec 1</a></p>
    </article>
    <article class="hero-card hc-neg">
      <span class="tag r">▼ Hero · Negative</span>
      <h3>Rejected at $360 again — and the OpenAI trade-secret fight escalated to 481 alleged secrets</h3>
      <p>Apple ran to $359.44 on Monday and closed down 1.27% while the Nasdaq gained 1.45% — a second failed attempt at the $360 area, with technicians now pointing at $330 support if long positions unwind into rising yields (the 10-year approached 5% this morning). In court filings dated November 30, Apple said it has identified at least 481 trade secrets it alleges OpenAI, its io Products unit, and former Apple employees misused — an escalating legal fight at the center of Apple's AI-hardware strategy. COO Sabih Khan's $38.8 million of share sales (November 25 and 27, disclosed by SEC filing) and Michael Burry's disclosed bearish positioning add to the near-term noise. <a href="{TU}">Traders Union — Apple forecast: rejection near $360 puts $330 support in focus, Dec 1</a></p>
    </article>
  </div>

  <!-- SENTIMENT -->
  <section class="card">
    <h2>🧭 Sentiment &amp; Direction</h2>
    <div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:6px">
      <span class="chip tint-red">Late-morning Tue: −0.94% to $350.68</span>
      <span class="chip tint-green">5 sessions: +2.34% · 1 month: +3.62%</span>
      <span class="chip tint-green">Year to date: +28.95% · 1 year: +22.5%</span>
      <span class="chip tint-lilac">Ceiling: $360.83 (Nov 13) · support talk at $330</span>
      <span class="chip tint-lilac">Consensus: Moderate Buy · average target $347.11</span>
      <span class="chip">Tue range so far: $348.45–$351.72 · open $350.93 · volume 9.5M shares and building vs 49M average</span>
    </div>
    <p><strong>Read (sentiment, not fact):</strong> A momentum pause at a known ceiling, not a breakdown. The stock is up 29% this year, trades above its 50-day ($343.85) and far above its 200-day ($305.19) averages, and the average analyst target ($347.11) now sits slightly below the price — the market is asking Apple to grow into its multiple. For a hold-and-leave-alone position, none of that asks for an action.</p>
  </section>

  <!-- 1 · OVERVIEW -->
  <section class="card">
    <h2>1 · Market Overview &amp; Key Moves</h2>
    <table>
      <tr><td>Latest close (Mon Nov 30)</td><td class="n">$354.00 · −1.27% · intraday high $359.44</td></tr>
      <tr><td>Tue Dec 1 late morning</td><td class="n">$350.68 · −$3.32 · −0.94% · open $350.93 · range $348.45–$351.72 so far</td></tr>
      <tr><td>Volume vs average</td><td class="n">9.5M shares so far today vs 49M average daily volume</td></tr>
      <tr><td>Market value</td><td class="n">≈ $5.2T — the largest company in the market</td></tr>
      <tr><td>Beta</td><td class="n">1.07</td></tr>
      <tr><td>Trailing P/E</td><td class="n">≈ 39.4</td></tr>
      <tr><td>Moving averages</td><td class="n">50-day $343.85 · 200-day $305.19 — price above both</td></tr>
      <tr><td>52-week range</td><td class="n">$243.42 – $360.83 (high Nov 13, 2026)</td></tr>
      <tr><td>Fiscal Q4 (Nov 2)</td><td class="n">EPS $2.10 vs $1.99 expected · revenue $114.5B · dividend $0.27 paid Nov 16</td></tr>
      <tr><td>Next earnings</td><td class="n">Fiscal Q1 · est. Jan 27, 2027</td></tr>
    </table>
    <p style="margin-top:6px">Today's moves are positioning, not news about the business: a second rejection at $360, a near-5% 10-year yield pressing growth multiples, and the OpenAI litigation headline. The business headlines point the other way — 39-day iPhone Duo waits after Black Friday and 25+ publisher deals feeding Siri AI. Key levels: $360.83 resistance, the 50-day at $343.85 as first support, and $330 as the level technicians cite if the pullback deepens. None of them are plan levels — the plan has no price triggers on Apple at all. <a href="{MB_CMP}">MarketBeat — AAPL vs AMZN comparison (market cap, beta, average volume)</a></p>
  </section>

  <!-- 2 · HIS PLAN -->
  <section class="card">
    <h2>2 · Your Plan — Decided</h2>
    <table>
      <tr><td>Stance (rotation plan, Nov 26, 2026)</td><td class="n">Hold · core position · winner untouched</td></tr>
      <tr><td>Status</td><td class="n">Held · 415 shares · Rollover IRA · no orders standing</td></tr>
      <tr><td>Cost basis</td><td class="n">$66,118 · ≈ $159.32 / share · position is +{_vs_cost:.1f}% vs cost</td></tr>
      <tr><td>Role in the portfolio</td><td class="n">Second-largest holding · growth anchor of the Rollover IRA</td></tr>
      <tr><td>Rotation plan</td><td class="n">Not a funding source — exits are Novo and FXAIX only</td></tr>
      <tr><td>Briefing watch</td><td class="n">One of two daily-briefing stocks (Chevron + Apple)</td></tr>
    </table>
    <p style="margin-top:6px">The plan's language is plain: "Winners untouched — CVX, AAPL, AMZN, LLY, AMGN, ET are all up 43–119% on cost. The plan does not touch them." Apple leads that list on percentage. The aggressive mandate spends its risk on the rotation sleeve; Apple is part of what the sleeve is measured against, not part of what funds it. No trade has been placed and none is staged; execution of any future change would be your own action under your financial lock.</p>
  </section>

  <!-- 3 · POSITION SIZING -->
  <section class="card">
    <h2>3 · Position Sizing</h2>
    <div class="grid3">
      <div class="stat"><div class="v">415 sh</div><div class="k">Shares held · Rollover IRA</div></div>
      <div class="stat"><div class="v">≈ ${_val:,.0f}</div><div class="k">Value at today's price</div></div>
      <div class="stat"><div class="v">{_pct_port:.1f}%</div><div class="k">Of $1,186,858 portfolio</div></div>
      <div class="stat"><div class="v">$66,118</div><div class="k">Cost basis · +{_vs_cost:.0f}% vs cost today</div></div>
    </div>
    <p>About an eighth of the whole portfolio and the second-largest single name you own. Together with Chevron it is the ballast of the Fidelity side — which is exactly why the rotation plan funds itself from the two laggards instead of trimming winners like this one.</p>
  </section>

  <!-- 4 · RISK NOTES -->
  <section class="card">
    <h2>4 · Risk Notes</h2>
    <ul>
      <li><strong>Valuation:</strong> ≈ 39× trailing earnings with the average analyst target ($347.11) below the current price. The multiple assumes the services-and-AI story keeps delivering; a guidance miss at the January 27 report would be punished accordingly.</li>
      <li><strong>The $360 ceiling:</strong> two failed attempts (Nov 13 high, Monday's $359.44) mark real resistance. Technicians flag $330, then the 200-day at $305, as the path if momentum unwinds — a 6–13% air pocket is possible without any company news.</li>
      <li><strong>AI litigation:</strong> the OpenAI dispute (481 alleged trade secrets, countersuits flying) sits on top of Apple's most important strategic race. It is a headline and legal-cost risk today, a strategy risk if injunctions ever reach products.</li>
      <li><strong>Rates:</strong> a 10-year yield near 5% pressures every long-duration growth multiple, Apple included — today's softness is partly that, not Apple.</li>
      <li><strong>Insider optics:</strong> COO Khan sold ≈ $38.8M of stock in late November while keeping over a million shares. Routine for executives, but it feeds the cautious tape around the name.</li>
    </ul>
  </section>

  <!-- SOURCES -->
  <section class="card srcs">
    <h2>🔗 Sources</h2>
    <p><a href="{TU}">Traders Union — Apple forecast: rejection near $360, OpenAI dispute, insider sales, Dec 1</a> · <a href="{ABN}">American Banking News — Apple roundup: iPhone Duo delivery waits, Siri AI publisher deals, consensus target, Dec 1</a> · <a href="{FH}">Finnhub — AAPL snapshot (Dec 1 late morning $350.57–$350.68, open $350.99, high $351.72, low $348.45, prev close $354.00, market cap $5.21T, P/E 39.4, beta 1.06)</a> · <a href="{MB_CMP}">MarketBeat — AAPL comparison (average volume 49M, beta 1.07)</a> · Rotation plan on file: Rotation Plan, Nov 26, 2026 (winners untouched)</p>
  </section>

  <p class="foot">AAPL poster · Finance Portal · Prices from market data, can move after publication · Research summary for your own portfolio — not financial advice.</p>
'''

html = f'''<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AAPL Daily Poster — Tuesday, December 1, 2026</title>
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
