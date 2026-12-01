#!/usr/bin/env python3
"""Build investments/novo.html — NVO poster mirroring spacex.html / nvda.html's design system.
Banner header, banner CSS/JS, and poster CSS are lifted verbatim from nvda.html.

STANDING RULE — TOP GAP, ZERO DEAD SPACE (David, Nov 26, 2026): the .poster flex gap
(10px, inherited from nvda.html) is the single standard gap between the header banner
and the first content. Never add top padding/margin or spacer elements.

STANDING RULE — ADVISORY AT TOP + 1-YEAR CHART (David, Nov 30, 2026): the decision
strip sits directly under the hero, followed by the wide interactive 1-year chart
(poster_chart.py, fresh Yahoo data). There is NO coach/advisory cell at the bottom.

NVO stance (rotation plan, Nov 26, 2026): FULL EXIT in the Rollover IRA — EXECUTED
Tue Dec 1, 2026: all 500 shares sold, filled at $40.84 = $20,420 into the rotation
pool (cost was $53,795). The FXAIX exit is the remaining pool-building leg; the pool
funds the $30,000 SPCX reserve, Rocket Lab, and a third leg. There is no buy line on
this poster — the strip states the completed exit and the next leg."""
import re, pathlib, sys
sys.path.insert(0, '/home/hatch/workspace/investments')
import poster_chart

NV = pathlib.Path('/home/hatch/workspace/investments/nvda.html').read_text()
OUT = pathlib.Path('/home/hatch/workspace/investments/novo.html')

poster_css = re.search(r'<style>(.*?)</style>', NV, re.S).group(1)
banner_css = re.search(r'<style id="peptopia-banner-css">(.*?)</style>', NV, re.S).group(1)
banner_hdr = re.search(r'<header class="peptopia-hdr">.*?</header>', NV, re.S).group(0)
banner_js = re.search(r'<script id="peptopia-banner-js">(.*?)</script>', NV, re.S).group(1)

MB_DOWN = 'https://www.marketbeat.com/instant-alerts/analyst-novo-nordisk-as-nyse-nvo-downgraded-by-bank-of-america-to-underperform-2026-12-01/'
TIP = 'https://www.tipranks.com/news/the-fly/novo-nordisk-downgraded-to-underperform-from-neutral-at-bofa-thefly-news'
FH = 'https://finnhub.io/?q=%22NVO%22'
MB_CMP = 'https://www.marketbeat.com/compare-stocks/?Symbols=NYSE:LLY,NYSE:NVO,OTCMKTS:DSNKY,NYSE:MRK'

# ---- DECISION STRIP + CHART (auto-built from the fresh Yahoo fetch at build time) ----
_rows, _px = poster_chart.fetch('NVO')
SH, COST, PORT = 500, 53795.0, 1186858.0
_val = SH * _px
_pct_port = _val / PORT * 100
_vs_cost = (_val - COST) / COST * 100
_lo, _hi = 35.12, 64.16
_bar = round((_px - _lo) / (_hi - _lo) * 100)
decide_html = f'''
  <!-- DECISION STRIP -->
  <section class="coach decide">
    <h2>🎯 Decision Strip — The Call</h2>
    <div class="dgrid">
      <div class="dstat"><div class="dv">${_px:,.2f}</div><div class="dk">NVO latest check · Tue Dec 1</div></div>
      <div class="dstat"><div class="dv">EXIT · complete</div><div class="dk">All 500 shares sold Tue Dec 1, 2026 · filled at $40.84 · Rollover IRA</div></div>
      <div class="dstat"><div class="dv">$20,420</div><div class="dk">Actual proceeds · now sitting in the rotation pool as cash</div></div>
      <div class="dstat"><div class="dv">Next leg: FXAIX exit</div><div class="dk">FXAIX exit + cash on hand complete the ≈ $48,100 pool · funds the SPCX reserve, Rocket Lab, third leg</div></div>
    </div>
    <p><strong>Done:</strong> Novo is out — the whole 500-share position sold in the Rollover IRA on Tuesday, December 1, 2026, filled at $40.84 a share (3:44 PM ET), where the swap costs no tax. The $20,420 proceeds are in the rotation pool as cash. Next leg: the FXAIX exit — with cash on hand it brings the pool to ≈ $48,100, and $30,000 of it is already spoken for as the SPCX reserve (buy only at the $110 line). There is no price at which this plan buys Novo back and no recovery target to wait for — Bank of America's downgrade to Underperform this morning, with its target cut to $41.85, landed the same day and changes nothing. The loss against the $53,795 cost is real but sunk; the money has better work to do. Every trade is your own call and your own tap.</p>
  </section>
'''
chart_html = poster_chart.chart_block(
    'NVO', [(41.85, 'BofA target', '#C20F1E'), (35.12, '52-wk low', '#0070D0')],
    '📊 NVO — The Past Year')

body = f'''
  <!-- HERO -->
  <header class="hero">
    <div class="row" style="justify-content:space-between">
      <span class="chip tint-mint">💊 NVO DAILY POSTER</span>
      <span style="display:inline-flex;gap:6px">
        <span class="chip">Tue · Dec 1, 2026</span>
      </span>
    </div>
    <div class="row" style="margin-top:8px;gap:14px">
      <div>
        <h1><a href="https://www.novonordisk.com" target="_blank" rel="noopener">Novo Nordisk · NVO</a></h1>
        <div class="sub">Novo traded near $41.38 late Tuesday morning, up 0.58% on the day and about 9% over five sessions, as Bank of America downgraded the stock to Underperform and cut its target to $41.85 — for your plan the move changes nothing: the full 500-share exit in the Rollover IRA is decided, and at this price it yields ≈ $20,690 toward the ≈ $48,100 rotation pool.</div>
      </div>
    </div>
    <div class="row" style="margin-top:8px;gap:12px">
      <span class="price">$41.38</span>
      <span class="chg" style="color:#0E8A2E">▲ $0.24 · +0.58% late-morning Tue</span>
      <span class="meta">vs Mon close $41.14 · Mkt cap ≈ $186B · Beta 0.7 · P/E ≈ 10.9</span>
    </div>
    <div class="bar-wrap">
      <div class="bar"><div class="mark" style="left:{_bar}%"></div></div>
      <div class="bar-lab"><span>52-wk low $35.12</span><span>◉ Now: $41.38</span><span>52-wk high $64.16</span></div>
    </div>
  </header>
{decide_html}
{chart_html}

  <!-- HERO STATEMENTS -->
  <div class="grid2">
    <article class="hero-card hc-pos">
      <span class="tag g">▲ Hero · Positive</span>
      <h3>The stock is having its best week in months — up about 9% in five sessions off the lows</h3>
      <p>Novo has climbed about 9.24% over the last five sessions and 2.14% over the past month, trading above its 50-day average of $39.36 after a long slide from the $64.16 January high. The third quarter (reported November 4) still showed a business throwing off cash — EPS of DKK 3.79 on DKK 79.2 billion of revenue — and Novo's Medicare GLP-1 Bridge campaign is pushing wider, cheaper access to its obesity medicines into 2027. For the plan, a firmer price is simply a better exit price: every dollar of this bounce lands in the rotation pool. <a href="{FH}">Finnhub — NVO snapshot, Dec 1 (five-session return, Q3 figures)</a></p>
    </article>
    <article class="hero-card hc-neg">
      <span class="tag r">▼ Hero · Negative</span>
      <h3>Bank of America downgrades Novo to Underperform — target cut from $55.23 to $41.85</h3>
      <p>Bank of America cut Novo Nordisk from Neutral to Underperform on Tuesday, slashing its price target to $41.85 (DKK 285, down from DKK 350). The firm cited low growth visibility: the obesity market "hasn't trended for Novo as many expected," mid-term pricing stays uncertain, and Novo's 2027 guidance carries "multiple unknowns." That is the Street saying out loud what your rotation plan already concluded — the pipeline story that justified a $53,795 position is not paying, while Lilly's pill (Foundayo, approved in Canada this week) keeps taking the growth narrative. <a href="{MB_DOWN}">MarketBeat — BofA downgrades Novo Nordisk to Underperform, Dec 1</a> · <a href="{TIP}">TipRanks / The Fly — BofA downgrade note, Dec 1</a></p>
    </article>
  </div>

  <!-- SENTIMENT -->
  <section class="card">
    <h2>🧭 Sentiment &amp; Direction</h2>
    <div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:6px">
      <span class="chip tint-green">Late-morning Tue: +0.58% to $41.38</span>
      <span class="chip tint-green">5 sessions: +9.24% · 1 month: +2.14%</span>
      <span class="chip tint-red">1 year: −12.89% · Year to date: −18.8%</span>
      <span class="chip tint-red">BofA: Underperform · target $41.85 (Dec 1)</span>
      <span class="chip tint-lilac">Next earnings: Q4 · est. Feb 3, 2027</span>
      <span class="chip">Tue range so far: $41.15–$41.65 · open $41.18 · volume 3.9M shares and building vs ≈13M average</span>
    </div>
    <p><strong>Read (sentiment, not fact):</strong> A short-term bounce inside a long downtrend. The shares are 35% below the January high and the analyst community is still cutting numbers — but none of that is an argument about your position, because the exit decision was made on the plan, not the chart. If anything, a green week is a friendlier tape to sell into.</p>
  </section>

  <!-- 1 · OVERVIEW -->
  <section class="card">
    <h2>1 · Market Overview &amp; Key Moves</h2>
    <table>
      <tr><td>Latest close (Mon Nov 30)</td><td class="n">$41.14 · +$0.07 on the day</td></tr>
      <tr><td>Tue Dec 1 late morning</td><td class="n">$41.38 · +$0.24 · +0.58% · open $41.18 · range $41.15–$41.65 so far</td></tr>
      <tr><td>Volume vs average</td><td class="n">3.9M shares so far today vs ≈13M average daily volume</td></tr>
      <tr><td>Market value</td><td class="n">≈ $186B</td></tr>
      <tr><td>Beta</td><td class="n">0.7</td></tr>
      <tr><td>Trailing P/E</td><td class="n">≈ 10.9</td></tr>
      <tr><td>50-day average</td><td class="n">$39.36 — price is back above it</td></tr>
      <tr><td>52-week range</td><td class="n">$35.12 – $64.16</td></tr>
      <tr><td>Q3 2026 (Nov 4)</td><td class="n">EPS DKK 3.79 · revenue DKK 79.2B</td></tr>
      <tr><td>Next earnings</td><td class="n">Q4 · est. Feb 3, 2027</td></tr>
    </table>
    <p style="margin-top:6px">Today's catalyst is the Bank of America downgrade — Underperform, target $41.85, on weak growth visibility and an obesity market that is not trending Novo's way. The competitive backdrop keeps tightening: Lilly's once-daily GLP-1 pill Foundayo (orforglipron) won Health Canada approval (announced December 1) while Novo's oral Wegovy still awaits Canadian authorization, and U.S. pricing pressure on GLP-1s is a standing headline into 2027. Key levels for an exit, not an entry: the $41.85 BofA target is essentially today's price, the 50-day average at $39.36 is first support, and the 52-week low at $35.12 marks how far the slide has already gone. <a href="{MB_CMP}">MarketBeat — LLY vs NVO comparison (market cap, beta, average volume)</a></p>
  </section>

  <!-- 2 · HIS PLAN -->
  <section class="card">
    <h2>2 · Your Plan — Decided</h2>
    <table>
      <tr><td>Decision (Nov 26, 2026)</td><td class="n">Full exit · 500 shares · Rollover IRA</td></tr>
      <tr><td>Status</td><td class="n">Not yet executed · at $41.38 the exit yields ≈ $20,690</td></tr>
      <tr><td>Cost basis</td><td class="n">$53,795 · ≈ $107.59 / share · position is {_vs_cost:.1f}% vs cost</td></tr>
      <tr><td>Where the money goes</td><td class="n">Rotation pool ≈ $48,100 (with FXAIX exit + cash)</td></tr>
      <tr><td>Pool already spoken for</td><td class="n">$30,000 SPCX reserve · ≈ $10,000 Rocket Lab · ≈ $8,000 third leg</td></tr>
      <tr><td>Buy line</td><td class="n">None — this name is not coming back</td></tr>
    </table>
    <p style="margin-top:6px">The reasoning, in your terms: the pipeline story didn't pay, Novo alone fell below the plan's funding assumption (≈ $19,570 at the November 26 plan check), and you prefer the rotation's risk over waiting years for a recovery. FXAIX covers the top-up to the $30,000 SPCX reserve, so the Novo exit does not need to hit any particular price to work — it just needs to happen. What has <em>not</em> happened: no trade has been placed. Execution is your own action under your financial lock.</p>
  </section>

  <!-- 3 · POSITION SIZING -->
  <section class="card">
    <h2>3 · Position Sizing</h2>
    <div class="grid3">
      <div class="stat"><div class="v">500 sh</div><div class="k">Shares held · Rollover IRA</div></div>
      <div class="stat"><div class="v">≈ ${_val:,.0f}</div><div class="k">Value at today's price</div></div>
      <div class="stat"><div class="v">{_pct_port:.1f}%</div><div class="k">Of $1,186,858 portfolio</div></div>
      <div class="stat"><div class="v">$53,795</div><div class="k">Cost basis · {_vs_cost:.0f}% vs cost today</div></div>
    </div>
    <p>Small enough that the exit is a housekeeping move, not a portfolio event — the retirement picture rests on the TSP and the winners (Chevron, Apple, Lilly) that the plan leaves untouched. What matters is what the proceeds become: pool cash with named jobs, instead of a drug stock waiting on a turnaround.</p>
  </section>

  <!-- 4 · RISK NOTES -->
  <section class="card">
    <h2>4 · Risk Notes</h2>
    <ul>
      <li><strong>Analyst momentum is against it:</strong> BofA's Underperform call (Dec 1) follows a year of target cuts — Scotiabank trimmed its target to $50 on Nov 30. Downgrade cycles tend to come in clusters; waiting for a "better" exit price can mean chasing the stock down instead.</li>
      <li><strong>Competitive position:</strong> Lilly is winning the GLP-1 narrative — Foundayo is the first once-daily GLP-1 pill approved in Canada, U.S.-approved since January 2026, while Novo's oral Wegovy is still waiting on regulators. Share loss in obesity is the core of the downgrade.</li>
      <li><strong>Pricing pressure:</strong> U.S. GLP-1 pricing deals and Medicare expansion cut both ways — more volume, less price. BofA flagged mid-term pricing uncertainty explicitly.</li>
      <li><strong>Guidance risk:</strong> "multiple unknowns" in 2027 guidance (BofA). The next hard checkpoint is Q4 earnings, est. February 3, 2027.</li>
      <li><strong>What the exit gives up:</strong> a trailing P/E near 11 and a real, cash-generative diabetes franchise — if Novo re-rates, the pool money will not share in it. That is the accepted cost of the rotation, decided November 26.</li>
      <li><strong>Execution:</strong> the exit is a market sale in the Rollover IRA — no tax event, no wash-sale concern inside the IRA. Your tap, your timing, under the financial lock.</li>
    </ul>
  </section>

  <!-- SOURCES -->
  <section class="card srcs">
    <h2>🔗 Sources</h2>
    <p><a href="{MB_DOWN}">MarketBeat — Bank of America downgrades Novo Nordisk to Underperform, Dec 1</a> · <a href="{TIP}">TipRanks / The Fly — BofA target DKK 285, growth-visibility note, Dec 1</a> · <a href="{FH}">Finnhub — NVO snapshot (Dec 1 late morning $41.38, open $41.18, high $41.65, low $41.15, prev close $41.14, P/E 10.9, five-session +9.24%)</a> · <a href="{MB_CMP}">MarketBeat — LLY/NVO comparison (market cap ≈ $186B, beta 0.7, average volume)</a> · Rotation plan on file: Rotation Plan, Nov 26, 2026 (exit 500 sh, pool ≈ $48,100)</p>
  </section>

  <p class="foot">NVO poster · Finance Portal · Prices from market data, can move after publication · Research summary for your own portfolio — not financial advice.</p>
'''

html = f'''<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>NVO Daily Poster — Tuesday, December 1, 2026</title>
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
