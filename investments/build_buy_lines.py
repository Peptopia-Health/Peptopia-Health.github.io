#!/usr/bin/env python3
"""Buy Lines chart generator (David's order, Dec 29, 2026).

Builds buy-lines-chart.png — three stacked panels (NVDA / SPCX / ANT), each
with the daily-close trend (past year, or since IPO where no full year
exists), a red dashed line at David's average cost, and the current price
marked with the $ and % gap vs his cost — plus buy-lines-data.json with the
same numbers for the Finance Portal's Buy Lines section table.

Data: poster_chart.fetch (Yahoo chart API, house standard; cache fallback to
chart-data-<sym>.json). POSITIONS below are David's own Fidelity fills as
reported by him — they change ONLY when David reports new fills. Never edit
them from a Plaid snapshot or any other source.

Run by hand:  python3 build_buy_lines.py
build_portal.py also runs this on every portal build, so the chart and the
section numbers refresh every time the Finance Portal updates.
"""
import datetime, json, pathlib, sys

HERE = pathlib.Path('/home/hatch/workspace/investments')
sys.path.insert(0, str(HERE))
import poster_chart  # noqa: E402

# ── POSITIONS — David's reported fills (Dec 28, 2026). Edit ONLY on his word.
POSITIONS = [
    {'sym': 'NVDA', 'name': 'NVIDIA',   'shares': 238.096, 'avg_cost': 143.16,
     'footnote': '238.096 shares · your buy line $143'},
    {'sym': 'SPCX', 'name': 'SpaceX',   'shares': 100,     'avg_cost': 155.88,
     'footnote': '100 shares · trading only since its IPO on Jun 12, 2026 — no full year exists yet'},
    {'sym': 'ANT',  'name': 'Anthropic', 'shares': 100,    'avg_cost': 155.59,
     'footnote': '100 shares · trading only since its IPO on Nov 19, 2026 — no full year exists yet'},
]
FILLS_NOTE = 'Cost: your Fidelity fills, Dec 28, 2026'

LINE = '#1F4E79'
FILL = '#D9E2F0'
RED = '#C0272D'
GREEN = '#1E7B34'
GREY = '#666666'


def money(v, dec=2):
    s = f'{abs(v):,.{dec}f}'
    return ('−$' if v < 0 else '$') + s


def build():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates

    series = []
    for p in POSITIONS:
        rows, _meta_price = poster_chart.fetch(p['sym'])
        if not rows:
            raise SystemExit(f'buy-lines: no price rows for {p["sym"]} — refusing to build')
        dates = [datetime.datetime.fromtimestamp(r[0] / 1000,
                 tz=datetime.timezone.utc).astimezone(
                     datetime.timezone(datetime.timedelta(hours=-5))).date()
                 for r in rows]
        closes = [r[1] for r in rows]
        cur = closes[-1]
        diff = round(cur - p['avg_cost'], 2)
        pct = round(diff / p['avg_cost'] * 100, 1)
        series.append({**p, 'dates': dates, 'closes': closes, 'current': cur,
                       'diff': diff, 'diff_pct': pct,
                       'pos_diff': round(diff * p['shares']),
                       'as_of': dates[-1]})

    as_of = max(s['as_of'] for s in series)
    as_of_long = as_of.strftime('%a %b %-d, %Y')

    fig, axes = plt.subplots(3, 1, figsize=(10, 14.5))
    fig.suptitle('Your Buy Lines vs Current Price — price trend, past year (or since IPO)',
                 fontsize=17, fontweight='bold', y=0.985)
    for ax, s in zip(axes, series):
        d, c = s['dates'], s['closes']
        ax.plot(d, c, color=LINE, lw=2.2)
        ax.fill_between(d, c, min(c) - (max(c) - min(c)) * 0.25,
                        color=FILL, alpha=0.55, zorder=0)
        ax.axhline(s['avg_cost'], color=RED, ls=(0, (6, 3)), lw=2.2)
        gap_col = RED if s['diff'] < 0 else GREEN
        word = 'BELOW' if s['diff'] < 0 else ('ABOVE' if s['diff'] > 0 else 'AT')
        ax.set_title(f"{s['sym']} — {s['name']}", loc='left',
                     fontsize=16, fontweight='bold', pad=26)
        ax.text(0, 1.045,
                f"Now {money(s['current'])}  vs  your cost {money(s['avg_cost'])}"
                f"   →   {money(s['diff'])} ({s['diff_pct']:+.1f}%)  —  {word} your cost",
                transform=ax.transAxes, fontsize=13.5, fontweight='bold',
                color=gap_col, va='bottom')
        ax.text(d[0], s['avg_cost'] + (max(c) - min(c)) * 0.02,
                f"Your avg cost {money(s['avg_cost'])}", fontsize=12.5,
                fontweight='bold', color=RED, va='bottom')
        ax.annotate(f"Now {money(s['current'])}",
                    xy=(d[-1], c[-1]),
                    xytext=(d[-1] - datetime.timedelta(days=max(12, (d[-1] - d[0]).days // 9)),
                            s['avg_cost'] + (max(c) - min(c)) * 0.06),
                    fontsize=12.5, fontweight='bold', color=RED,
                    arrowprops=dict(arrowstyle='-', color=RED, lw=1.4))
        ax.scatter([d[-1]], [c[-1]], s=70, color=RED, zorder=5)
        ax.grid(axis='y', color='#DDDDDD', lw=0.8)
        ax.set_axisbelow(True)
        for spine in ('top', 'right'):
            ax.spines[spine].set_visible(False)
        ax.tick_params(labelsize=11.5)
        span = (d[-1] - d[0]).days
        if span > 120:
            ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
        else:
            ax.xaxis.set_major_locator(mdates.AutoDateLocator())
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))
        ax.text(0, -0.14, s['footnote'], transform=ax.transAxes,
                fontsize=11.5, color=GREY, va='top')
    fig.text(0.07, 0.012,
             f'Prices: Yahoo Finance daily closes; current = last close, {as_of_long}.  {FILLS_NOTE}.',
             fontsize=11.5, color=GREY)
    fig.tight_layout(rect=(0, 0.02, 1, 0.965), h_pad=3.2)
    out_png = HERE / 'buy-lines-chart.png'
    fig.savefig(out_png, dpi=200)
    plt.close(fig)

    data = {'as_of': as_of_long,
            'as_of_iso': as_of.isoformat(),
            'source': 'Yahoo Finance daily closes via poster_chart.fetch',
            'fills_note': FILLS_NOTE,
            'holdings': [{k: s[k] for k in ('sym', 'name', 'shares', 'avg_cost',
                                             'current', 'diff', 'diff_pct',
                                             'pos_diff', 'footnote')}
                          for s in series]}
    (HERE / 'buy-lines-data.json').write_text(json.dumps(data, indent=1))
    print('buy-lines: wrote', out_png, 'and buy-lines-data.json as of', as_of_long)
    for s in series:
        print(f"  {s['sym']}: now {money(s['current'])} vs cost "
              f"{money(s['avg_cost'])} → {money(s['diff'])} ({s['diff_pct']:+.1f}%), "
              f"position {money(s['pos_diff'], 0)}")
    return data


if __name__ == '__main__':
    build()
