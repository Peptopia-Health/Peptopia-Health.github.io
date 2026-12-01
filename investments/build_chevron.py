#!/usr/bin/env python3
"""Build investments/chevron.html — CVX poster mirroring spacex.html / nvda.html's design system.
Banner header, banner CSS/JS, and poster CSS are lifted verbatim from nvda.html.

STANDING RULE — TOP GAP, ZERO DEAD SPACE (David, Nov 26, 2026): the .poster flex gap
(10px, inherited from nvda.html) is the single standard gap between the header banner
and the first content. Never add top padding/margin or spacer elements.

STANDING RULE — ADVISORY AT TOP + 1-YEAR CHART (David, Nov 30, 2026): the decision
strip sits directly under the hero, followed by the wide interactive 1-year chart
(poster_chart.py, fresh Yahoo data). There is NO coach/advisory cell at the bottom.

CVX stance (rotation plan, Nov 26, 2026): CORE HOLD — 1,200 shares, cost $143,349,
a winner the plan does not touch ("winners untouched"). One of David's two
daily-briefing stocks (Chevron and Apple only)."""
import re, pathlib, sys
sys.path.insert(0, '/home/hatch/workspace/investments')
import poster_chart

NV = pathlib.Path('/home/hatch/workspace/investments/nvda.html').read_text()
OUT = pathlib.Path('/home/hatch/workspace/investments/chevron.html')

poster_css = re.search(r'<style>(.*?)</style>', NV, re.S).group(1)
banner_css = re.search(r'<style id="peptopia-banner-css">(.*?)</style>', NV, re.S).group(1)
banner_hdr = re.search(r'<header class="peptopia-hdr">.*?</header>', NV, re.S).group(0)
banner_js = re.search(r'<script id="peptopia-banner-js">(.*?)</script>', NV, re.S).group(1)

ZACKS = 'https://www.zacks.com/stock/news/3037448/chevron-advances-gorgon-stage-3-with-offshore-drilling-approval'
PA = 'https://petroleumaustralia.com.au/projects/nopsema-approves-six-new-wells-for-chevrons-gorgon-stage-3/'
SPLASH = 'https://splash247.com/chevron-under-fire-as-gorgon-methane-emissions-linked-to-deliberate-venting/'
FH = 'https://finnhub.io/?q=%22CVX%22'
MB_CMP = 'https://www.marketbeat.com/compare-stocks/?Symbols=NYSE:CVX,NYSE:XOM,NYSE:WFC'

# ---- DECISION STRIP + CHART (auto-built from the fresh Yahoo fetch at build time) ----
_rows, _px = poster_chart.fetch('CVX')
SH, COST, PORT = 1200, 143349.0, 1186858.0
_val = SH * _px
_pct_port = _val / PORT * 100
_vs_cost = (_val - COST) / COST * 100
_lo, _hi = 146.49, 236.48
_bar = round((_px - _lo) / (_hi - _lo) * 100)
decide_html = f'''
  <!-- DECISION STRIP -->
  <section class="coach decide">
    <h2>🎯 Decision Strip — The Call</h2>
    <div class="dgrid">
      <div class="dstat"><div class="dv">${_px:,.2f}</div><div class="dk">CVX latest check · Tue Dec 1</div></div>
      <div class="dstat"><div class="dv">HOLD · core</div><div class="dk">Winner — untouched by the rotation plan</div></div>
      <div class="dstat"><div class="dv">≈ ${_val:,.0f}</div><div class="dk">Position value today · 1,200 shares · your largest single holding</div></div>
      <div class="dstat"><div class="dv">+{_vs_cost:.0f}% on cost</div><div class="dk">Vs your $143,349 cost · ≈3.3% dividend yield on top</div></div>
    </div>
    <p><strong>The plan:</strong> hold. Chevron is the biggest position in the Rollover IRA and one of the winners the rotation explicitly leaves alone — the money for SPCX, Rocket Lab and the third leg comes out of Novo and FXAIX, never out of this. There is no sell level and no add level on the books; the standing watch items are oil prices, the dividend (yield ≈ 3.3%), and project execution like Gorgon Stage 3, which cleared its drilling approval this week. Chevron is one of your two daily-briefing stocks, so this line is checked every morning. Every trade is your own call and your own tap.</p>
  </section>
'''
chart_html = poster_chart.chart_block(
    'CVX', [(236.48, '52-wk high', '#C20F1E')],
    '📊 CVX — The Past Year')

body = f'''
  <!-- HERO -->
  <header class="hero">
    <div class="row" style="justify-content:space-between">
      <span class="chip tint-mint">🛢️ CVX DAILY POSTER</span>
      <span style="display:inline-flex;gap:6px">
        <span class="chip">Tue · Dec 1, 2026</span>
      </span>
    </div>
    <div class="row" style="margin-top:8px;gap:14px">
      <div>
        <h1><a href="https://www.chevron.com" target="_blank" rel="noopener">Chevron · CVX</a></h1>
        <div class="sub">Chevron traded near $214.37 late Tuesday morning, up 1.13% on the day, as Australia's offshore regulator approved six new Gorgon Stage 3 wells — your 1,200-share core position is worth ≈ $257,244 at this price, up about 79% on your cost, and the rotation plan leaves it exactly where it is.</div>
      </div>
    </div>
    <div class="row" style="margin-top:8px;gap:12px">
      <span class="price">$214.37</span>
      <span class="chg" style="color:#0E8A2E">▲ $2.38 · +1.13% late-morning Tue</span>
      <span class="meta">vs Mon close $211.99 · Mkt cap ≈ $420B · Beta 0.47 · P/E ≈ 15.6 · Yield ≈ 3.3%</span>
    </div>
    <div class="bar-wrap">
      <div class="bar"><div class="mark" style="left:{_bar}%"></div></div>
      <div class="bar-lab"><span>52-wk low $146.49</span><span>◉ Now: $214.37</span><span>52-wk high $236.48</span></div>
    </div>
  </header>
{decide_html}
{chart_html}

  <!-- HERO STATEMENTS -->
  <div class="grid2">
    <article class="hero-card hc-pos">
      <span class="tag g">▲ Hero · Positive</span>
      <h3>Gorgon Stage 3 clears its drilling approval — six new wells to keep the LNG plant fed</h3>
      <p>Australia's offshore regulator NOPSEMA has accepted Chevron's environment plan to drill six new subsea production wells at the Geryon and Eurytion fields — Gorgon Stage 3, the first of seven backfill fields meant to sustain supply to the Barrow Island gas plant (15.6 million tons of LNG capacity a year) as the foundation fields decline. The A$3 billion development was approved by the joint venture last December (Chevron operates, 47.33%), drilling starts early 2027, and tying new wells into existing infrastructure is the capital-efficient way to extend the asset's life. It lands on a strong tape: Q3 profit nearly tripled on better refining margins, and the shares are up about 41% in 2026. <a href="{ZACKS}">Zacks — Chevron advances Gorgon Stage 3 with offshore drilling approval, Nov 30</a> · <a href="{PA}">Petroleum Australia — NOPSEMA approves six new wells for Gorgon Stage 3, Dec 1</a></p>
    </article>
    <article class="hero-card hc-neg">
      <span class="tag r">▼ Hero · Negative</span>
      <h3>Gorgon's carbon-capture shortfall draws regulator fire — methane venting tied to CCS problems</h3>
      <p>Western Australia's environment department confirmed November 25 that large methane plumes satellites recorded over Gorgon came from deliberate venting of reservoir CO2 while the carbon capture system ran under constraints. The facility injected just 1.45 million tonnes of the 5.54 million tonnes of CO2 it separated in 2025–26 — 26%, against a licence expectation of at least 80% over a rolling five years — and the state minister has flagged possible licence amendments to tighten methane monitoring. No uncontrolled leak was found, but the CCS gap is a standing reputational and regulatory liability attached to Chevron's flagship LNG asset. <a href="{SPLASH}">Splash247 — Chevron under fire as Gorgon methane emissions linked to deliberate venting</a></p>
    </article>
  </div>

  <!-- SENTIMENT -->
  <section class="card">
    <h2>🧭 Sentiment &amp; Direction</h2>
    <div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:6px">
      <span class="chip tint-green">Late-morning Tue: +1.13% to $214.37</span>
      <span class="chip tint-green">5 sessions: +2.88% · 6 months: +14.31%</span>
      <span class="chip tint-green">Year to date: +40.66% · 1 year: +42.68%</span>
      <span class="chip tint-lilac">1 month: −5.88% — cooling after the Oct 30 high of $236.48</span>
      <span class="chip tint-lilac">Next earnings: Q4 · est. Jan 28, 2027</span>
      <span class="chip">Tue range so far: $213.43–$217.50 · open $215.93 · volume 2.3M shares and building vs 8.4M average</span>
    </div>
    <p><strong>Read (sentiment, not fact):</strong> A strong year taking a breather. The stock sits about 9% under its October high after a 41% run in 2026, and days like today — up on project news, not oil spikes — are what a core holding is supposed to do. Nothing in the tape argues with the plan's "winner, untouched" label.</p>
  </section>

  <!-- 1 · OVERVIEW -->
  <section class="card">
    <h2>1 · Market Overview &amp; Key Moves</h2>
    <table>
      <tr><td>Latest close (Mon Nov 30)</td><td class="n">$211.99 · session range $211.88–$215.57</td></tr>
      <tr><td>Tue Dec 1 late morning</td><td class="n">$214.37 · +$2.38 · +1.13% · open $215.93 · range $213.43–$217.50 so far</td></tr>
      <tr><td>Volume vs average</td><td class="n">2.3M shares so far today vs 8.4M average daily volume</td></tr>
      <tr><td>Market value</td><td class="n">≈ $420B</td></tr>
      <tr><td>Beta</td><td class="n">0.47 — moves about half as much as the market</td></tr>
      <tr><td>Trailing P/E</td><td class="n">≈ 15.6</td></tr>
      <tr><td>Dividend yield</td><td class="n">≈ 3.3%</td></tr>
      <tr><td>52-week range</td><td class="n">$146.49 – $236.48 (high Oct 30, 2026)</td></tr>
      <tr><td>Q3 2026 (Oct 30)</td><td class="n">EPS $5.28 · revenue $67.8B · profit nearly tripled on refining margins</td></tr>
      <tr><td>Next earnings</td><td class="n">Q4 · est. Jan 28, 2027</td></tr>
    </table>
    <p style="margin-top:6px">Today's catalyst is project news, not crude: the Gorgon Stage 3 drilling approval (six wells, Geryon and Eurytion, drilling from early 2027) plus the wrap-up of Chevron's Australian offshore asset swap with Woodside. The Hess acquisition is closed and integrated — the "Hess deal is done" line is now background, not a catalyst. Key levels: the October 30 high at $236.48 is the ceiling, the 50-day average near $215 is today's battleground, and the plan's only real tripwires are a broken oil price or a dividend question — neither is in evidence. <a href="{MB_CMP}">MarketBeat — CVX vs XOM comparison (market cap, beta, average volume)</a></p>
  </section>

  <!-- 2 · HIS PLAN -->
  <section class="card">
    <h2>2 · Your Plan — Decided</h2>
    <table>
      <tr><td>Stance (rotation plan, Nov 26, 2026)</td><td class="n">Hold · core position · winner untouched</td></tr>
      <tr><td>Status</td><td class="n">Held · 1,200 shares · Rollover IRA · no orders standing</td></tr>
      <tr><td>Cost basis</td><td class="n">$143,349 · ≈ $119.46 / share · position is +{_vs_cost:.1f}% vs cost</td></tr>
      <tr><td>Role in the portfolio</td><td class="n">Largest single holding · income (≈3.3% yield) + energy ballast</td></tr>
      <tr><td>Rotation plan</td><td class="n">Not a funding source — exits are Novo and FXAIX only</td></tr>
      <tr><td>Briefing watch</td><td class="n">One of two daily-briefing stocks (Chevron + Apple)</td></tr>
    </table>
    <p style="margin-top:6px">The plan's language is plain: "Winners untouched — CVX, AAPL, AMZN, LLY, AMGN, ET are all up 43–119% on cost. The plan does not touch them." Chevron is the anchor of that list — the largest dollar position in the Rollover IRA, paying a real dividend, in a portfolio whose risk budget is deliberately spent elsewhere (the SPCX reserve, Rocket Lab, the third leg). No trade has been placed and none is staged; execution of any future change would be your own action under your financial lock.</p>
  </section>

  <!-- 3 · POSITION SIZING -->
  <section class="card">
    <h2>3 · Position Sizing</h2>
    <div class="grid3">
      <div class="stat"><div class="v">1,200 sh</div><div class="k">Shares held · Rollover IRA</div></div>
      <div class="stat"><div class="v">≈ ${_val:,.0f}</div><div class="k">Value at today's price</div></div>
      <div class="stat"><div class="v">{_pct_port:.1f}%</div><div class="k">Of $1,186,858 portfolio</div></div>
      <div class="stat"><div class="v">$143,349</div><div class="k">Cost basis · +{_vs_cost:.0f}% vs cost today</div></div>
    </div>
    <p>At roughly a fifth of the whole portfolio, Chevron is the single biggest name you own — sized like a core holding because it is one. The TSP remains the safe core the retirement rests on; inside Fidelity, this is the steady payer that lets the aggressive sleeve be aggressive.</p>
  </section>

  <!-- 4 · RISK NOTES -->
  <section class="card">
    <h2>4 · Risk Notes</h2>
    <ul>
      <li><strong>Oil drives everything:</strong> earnings, the dividend's comfort, and the share price all trace back to crude and refining margins. Q3's near-tripled profit was a margins story; a sustained oil breakdown reverses it just as fast.</li>
      <li><strong>Concentration:</strong> ≈ {_pct_port:.0f}% of the total portfolio in one energy name. The beta (0.47) softens market swings, but a Chevron-specific shock — a major spill, a failed project — lands on a fifth of everything.</li>
      <li><strong>Gorgon CCS liability:</strong> the carbon-capture system stored 26% of separated CO2 in 2025–26 against an 80% licence expectation; regulators are openly discussing tighter licence terms. Remediation and monitoring costs are a slow drip, not a cliff — but they do not go away.</li>
      <li><strong>Post-run valuation:</strong> after +41% in 2026 the stock trades ≈9% under its October high at ~15.6× trailing earnings — not stretched for an integrated major, but the easy re-rating is behind it.</li>
      <li><strong>Dividend dependence:</strong> part of the hold case is the ≈3.3% yield. It is well covered at current oil prices; it is the first thing stress-tested if crude breaks down.</li>
    </ul>
  </section>

  <!-- SOURCES -->
  <section class="card srcs">
    <h2>🔗 Sources</h2>
    <p><a href="{ZACKS}">Zacks — Chevron advances Gorgon Stage 3 with offshore drilling approval, Nov 30</a> · <a href="{PA}">Petroleum Australia — NOPSEMA approves six new Gorgon Stage 3 wells, Dec 1</a> · <a href="{SPLASH}">Splash247 — Gorgon methane venting and CCS scrutiny, Nov 25 regulator findings</a> · <a href="{FH}">Finnhub — CVX snapshot (Dec 1 late morning $214.38, open $215.93, high $217.50, low $213.43, prev close $211.99, market cap $419.8B, P/E 15.6, five-session +2.88%, YTD +40.66%)</a> · <a href="{MB_CMP}">MarketBeat — CVX comparison (beta 0.47, average volume 8.4M)</a> · Rotation plan on file: Rotation Plan, Nov 26, 2026 (winners untouched)</p>
  </section>

  <p class="foot">CVX poster · Finance Portal · Prices from market data, can move after publication · Research summary for your own portfolio — not financial advice.</p>
'''

html = f'''<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CVX Daily Poster — Tuesday, December 1, 2026</title>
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
