#!/usr/bin/env python3
"""Build investments/rotation-plan.html — the Rotation Plan page for the Finance Portal.
REBUILT Nov 26, 2026 (graphics-first): shell (banner header, banner CSS/JS) lifted
verbatim from spacex.html; content is a graphics-carried, concise render of
Rotation_Plan_11-26-26.md — every fact preserved, prose cut to captions.
Body lives in rotation_body.html, page CSS in rotation.css.

STANDING RULES honored:
- INVESTMENT PAGES: no print button in the banner (cloned shell has none — verified).
- TYPE SCALE (§57): content text 1rem, small text 0.8125rem — enforced by rotation.css.
- NO NAME ON PAGES. Fonts: Outfit / DM Sans; no serif.
- Share counts rounded to whole numbers.
"""
import re, pathlib

BASE = pathlib.Path('/home/hatch/workspace/investments')
SRC = (BASE / 'spacex.html').read_text()
OUT = BASE / 'rotation-plan.html'
CSS = (BASE / 'rotation.css').read_text()
BODY = (BASE / 'rotation_body.html').read_text()

hdr_start = SRC.find('<header class="peptopia-hdr">')
assert hdr_start > 0
hdr_end = SRC.find('</header>', hdr_start) + len('</header>')
prefix = SRC[:hdr_end]
script_idx = SRC.find('<script id="peptopia-banner-js">')
assert script_idx > 0
suffix = '</div>\n\n' + SRC[script_idx:]
assert 'btn-print' not in prefix

prefix = re.sub(r'<title>.*?</title>', '<title>Rotation Plan — Out of the Dead Stocks, Into Growth</title>', prefix, flags=re.S)
assert 'Rotation Plan — Out of the Dead Stocks' in prefix

assert '</head>' in prefix
prefix = prefix.replace('</head>', '<style>\n' + CSS + '\n</style>\n</head>', 1)

assert 'David' not in BODY, 'personal name in page content'
html = prefix + BODY + '\n' + suffix

# SHARE BANNER STANDARD (added Dec 1, 2026): the live page carries the universal
# 1200x630 banner (og-peptopia-banner.png). Older shells carry the square
# IMG_3345 image; the current spacex.html shell carries no og meta at all.
# Normalize or insert so a rebuild never regresses the banner.
html = html.replace('content="https://x-peps.com/X-Peps/IMG_3345.png"',
                    'content="https://x-peps.com/og-peptopia-banner.png"')
html = html.replace('<meta property="og:image:width" content="512">',
                    '<meta property="og:image:width" content="1200">')
html = html.replace('<meta property="og:image:height" content="512">',
                    '<meta property="og:image:height" content="630">')
if 'og-peptopia-banner.png' not in html:
    banner_meta = ('<meta property="og:image" content="https://x-peps.com/og-peptopia-banner.png">\n'
                   '<meta property="og:image:width" content="1200">\n'
                   '<meta property="og:image:height" content="630">\n'
                   '<meta name="twitter:card" content="summary_large_image">\n'
                   '<meta name="twitter:image" content="https://x-peps.com/og-peptopia-banner.png">\n')
    html = re.sub(r'(<title>.*?</title>\n)', r'\1' + banner_meta, html, count=1, flags=re.S)
assert 'og-peptopia-banner.png' in html, 'share banner missing after build'

OUT.write_text(html)
print('wrote', OUT, len(html), 'bytes')
