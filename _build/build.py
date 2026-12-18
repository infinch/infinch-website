#!/usr/bin/env python3
"""Builds every public page of infinch.com from one header, one footer and one set of styles.
Run: python3 _build/build.py   (writes the .html files into the site root)"""
import os, html, json, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = "20261218p"  # bump to refresh browser caches
PHONE, PHONE_TXT, EMAIL = "+919910325203", "+91 99103 25203", "hello@infinch.com"
WA = "https://wa.me/919910325203?text="

def _load_cats():
    js = open(os.path.join(ROOT, "assets/js/formats.js"), encoding="utf-8").read()
    arr = js[js.index("window.CATEGORIES = [") + len("window.CATEGORIES = "): js.index("];") + 1]
    arr = re.sub(r'(\b[a-z]+): ', r'"\1": ', arr)
    return json.loads(arr)
CATS = _load_cats()
USES = {u[0]: {"key": u[0], "name": u[1], "size": u[2], "short": u[3], "cat": c["key"]} for c in CATS for u in c["uses"]}
for c in CATS:
    c["count"] = sum(1 for u in c["uses"] if not (len(u) > 5 and u[5] == "other"))
N_USES = sum(c["count"] for c in CATS)


def use_opts(value="key", selected=None, any_label=None, other=False):
    out = f'<option value="">{any_label}</option>' if any_label else ""
    for c in CATS:
        out += f'<optgroup label="{html.escape(c["name"])}">' + "".join(
            f'<option value="{u[0] if value == "key" else html.escape(u[1] if u[1] != "Others" else "Others – " + c["name"])}"{" selected" if u[0] == selected else ""}>{html.escape(u[1])}</option>' for u in c["uses"]) + "</optgroup>"
    if other:
        out += '<option>Not sure yet</option>'
    return out

ICON = {
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 01-2.2 2 19.8 19.8 0 01-8.6-3.1 19.5 19.5 0 01-6-6A19.8 19.8 0 012.1 4.2 2 2 0 014.1 2h3a2 2 0 012 1.7c.1 1 .4 1.9.7 2.8a2 2 0 01-.5 2.1L8 9.9a16 16 0 006 6l1.3-1.3a2 2 0 012.1-.4c.9.3 1.8.6 2.8.7a2 2 0 011.7 2z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0114 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    "down": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "left": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"/></svg>',
    "right": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 6l6 6-6 6"/></svg>',
    "up": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 15l6-6 6 6"/></svg>',
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.2z"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2l8 4v6c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10V6z"/><path d="M9 12l2 2 4-4"/></svg>',
    "grid": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>',
    "box": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 8l-9-5-9 5v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8M7.5 5.5l9 5"/></svg>',
    "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="4" width="12" height="17" rx="2"/><path d="M10 2h4M12.5 8l-2.5 4.5h4L11.5 17"/></svg>',
    "cup": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9h13v5a6 6 0 01-6 6h-1a6 6 0 01-6-6z"/><path d="M17 11h1.5a2.5 2.5 0 010 5H17M8 2.5c-1 1.2 1 2.3 0 3.5M12 2.5c-1 1.2 1 2.3 0 3.5"/></svg>',
    "bag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 8h14l-1 13H6z"/><path d="M9 8V6a3 3 0 016 0v2"/></svg>',
    "brief": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 012-2h2a2 2 0 012 2v2M3 13h18"/></svg>',
    "sprout": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21v-9"/><path d="M12 12c0-4-3-6-7-6 0 4 3 6 7 6Z"/><path d="M12 15c0-3 2.5-5 7-5 0 3.5-2.5 5-7 5Z"/></svg>',
    "scissors": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="7" r="3"/><circle cx="6" cy="17" r="3"/><path d="M8.5 8.5L20 19M8.5 15.5L20 5"/></svg>',
    "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 17H3v-5l2-5h14l2 5v5h-2"/><circle cx="7.5" cy="17" r="2"/><circle cx="16.5" cy="17" r="2"/><path d="M9.5 17h5M3 12h18"/></svg>',
    "plus": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M12 8v8M8 12h8"/></svg>',
    "screen": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="12" rx="2"/><path d="M8 20h8M12 16v4"/></svg>',
    "locate": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/></svg>',
    "alert": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/></svg>',
    "mega": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11v2a1 1 0 001 1h2l5 4V6L6 10H4a1 1 0 00-1 1z"/><path d="M15.5 8.5a5 5 0 010 7"/><path d="M18.5 5.5a9 9 0 010 13"/></svg>',
    "rupee": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 4h12M6 9h12M6 4h3a5 5 0 010 10H6l8 6"/></svg>',
}
WA_FLOAT = f'<a class="wa-float" href="{WA}Hello%20Infinch%2C%20I%20have%20a%20question." target="_blank" rel="noopener" aria-label="Chat with Infinch on WhatsApp"><svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.2z"/></svg></a>'


def img_for(key, img):
    return f"/assets/img/{img}" if img else None


def inr_txt(n):
    s = str(int(n)); last3, rest = s[-3:], s[:-3]
    parts = []
    while len(rest) > 2: parts.insert(0, rest[-2:]); rest = rest[:-2]
    if rest: parts.insert(0, rest)
    return "₹" + ",".join(parts + [last3]) if parts else "₹" + last3


ADDRESS = "Khasra No. 301, Bhilawan, Geetapalli, Alambagh, Lucknow, Uttar Pradesh 226005"


def head(title, desc, extra=""):
    return f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#060A16">
<meta property="og:site_name" content="Infinch">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://infinch.com/big-5.jpg">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png"><link rel="icon" type="image/png" sizes="512x512" href="/favicon-512.png">
<link rel="apple-touch-icon" href="/favicon-180.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&family=Noto+Sans+Devanagari:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/site.css?v={V}">
{extra}</head>
<body>
"""


def header(active="", over=False):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    mega = "".join(
        f'<a href="/category.html?c={c["key"]}"><span class="mi">{ICON[c["icon"]]}</span><div><b>{c["name"]}</b><span>{c["count"]} business types + others</span></div></a>'
        for c in CATS) + f'<a href="/promote.html"><span class="mi">{ICON["mega"]}</span><div><b>Forecourt promotion</b><span>Brand stalls and sampling, by the day</span></div></a>' + f'<a class="mega-all" href="/#categories"><div><b>See all {N_USES} business types</b></div></a>'
    cls = "site-head over" if over else "site-head"
    return f"""<header class="{cls}">
<div class="wrap bar">
  <a class="brand" href="/" aria-label="Infinch home"><img src="/logo-white.png?v=20261216" alt="Infinch" width="177" height="42"></a>
  <button class="menu-btn" aria-label="Open menu" aria-expanded="false">{ICON['menu']}</button>
  <nav class="nav" aria-label="Main">
    {a('/', 'Home', 'home')}
    {a('/spaces.html', 'Find space', 'spaces')}
    <div class="dd"><button type="button" aria-haspopup="true">Business types {ICON['down']}</button><div class="mega">{mega}</div></div>
    {a('/promote.html', 'Promotion', 'promote')}
    {a('/list-your-space.html', 'For dealers', 'dealers')}
    {a('/plans.html', 'Plans', 'plans')}
    {a('/about.html', 'About', 'about')}
    {a('/contact.html', 'Contact', 'contact')}
  </nav>
  <button class="lang-btn" type="button" data-lang-toggle aria-label="हिंदी / English" title="हिंदी / English">हिं</button>
  <a class="btn btn-amber btn-sm head-cta" href="/contact.html">Enquire now</a>
</div></header>
<div class="scrim"></div>
"""


def footer(scripts="", page_js=""):
    fl = "".join(f'<li><a href="/category.html?c={c["key"]}">{c["name"]}</a></li>' for c in CATS)
    return f"""<footer class="site-foot"><div class="wrap">
  <div class="foot-grid">
    <div>
      <a class="brand" href="/"><img src="/logo-white.png?v=20261216" alt="Infinch" width="177" height="42"></a>
      <p>Infinch offers ready, road-facing space at fuel stations to businesses that need a location fast. Space rent follows the oil company's own policy.</p>
      <p class="tagline">Infinite reach. Infinite adaptability.</p>
    </div>
    <div><h4>Business types</h4><ul>{fl}</ul></div>
    <div><h4>Infinch</h4><ul>
      <li><a href="/spaces.html">Find space</a></li>
      <li><a href="/promote.html">Forecourt promotion</a></li>
      <li><a href="/list-your-space.html">List your fuel station</a></li>
      <li><a href="/plans.html">Plans</a></li>
      <li><a href="/structures.html">Ready structures</a></li>
      <li><a href="/about.html">About</a></li>
      <li><a href="/contact.html">Contact</a></li>
      <li><a href="/terms.html">Terms and conditions</a></li>
      <li><a href="/privacy.html">Privacy policy</a></li>
      <li><a href="/data-protection.html">Data protection</a></li>
      <li><a href="/refund.html">Refund and cancellation</a></li>
    </ul></div>
    <div><h4>Contact</h4><ul>
      <li><a href="tel:{PHONE}">{PHONE_TXT}</a></li>
      <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li><a href="{WA}Hello%20Infinch" target="_blank" rel="noopener">WhatsApp</a></li>
      <li>{ADDRESS}</li>
    </ul></div>
  </div>
  <div class="legal"><span>© <span id="yr">2026</span> Infinch. All rights reserved.</span><span>Independent listing platform. Space rent follows the respective oil company's commercial-space policy.</span></div>
</div></footer>
{WA_FLOAT}
<button class="to-top" aria-label="Back to top">{ICON['up']}</button>
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js"></script>
<script src="/config.js?v={V}"></script>
<script src="/assets/js/formats.js?v={V}"></script>
<script src="/assets/js/i18n.js?v={V}"></script>
<script src="/assets/js/core.js?v={V}"></script>
{scripts}{('<script>' + page_js + '</script>') if page_js else ''}
</body>
</html>
"""


LEAFLET_CSS = '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">\n'
LEAFLET_JS = '<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>\n'


def enquiry_form(kind="business", fmt_select=True, hidden=""):
    fmt = f'<label class="fld">Business type<select name="format">{use_opts("name", other=True)}</select></label>' if fmt_select else ""
    return f"""<form class="panel form-grid" data-enquiry data-kind="{kind}" novalidate>
  {hidden}
  <p style="position:absolute;left:-9999px" aria-hidden="true"><label>Leave empty <input name="website" tabindex="-1" autocomplete="off"></label></p>
  <label class="fld">Your name<input name="name" required autocomplete="name" placeholder="Full name"></label>
  <label class="fld">Mobile<input name="phone" type="tel" required autocomplete="tel" inputmode="tel" placeholder="10-digit mobile"></label>
  <label class="fld">Company<input name="company" autocomplete="organization" placeholder="Business name"></label>
  <label class="fld">Email<input name="email" type="email" autocomplete="email" placeholder="you@company.com"></label>
  {fmt}
  <label class="fld">City or district<input name="city" placeholder="e.g. Sonipat"></label>
  <label class="fld">Area or slots needed<input name="size" placeholder="e.g. 1,000 sq ft or 4 slots"></label>
  <label class="fld">How many locations<select name="locations"><option>1</option><option>2–5</option><option>6–20</option><option>More than 20</option></select></label>
  <label class="fld full">Anything else<textarea name="message" placeholder="Timeline, power needs, preferred roads"></textarea></label>
  <div class="form-msg" role="status" aria-live="polite"></div>
  <div class="full form-actions"><button class="btn btn-amber" type="submit">Send enquiry</button>
  <a class="btn btn-wa" data-wa href="{WA}Hello%20Infinch%2C%20I%20need%20space%20at%20a%20fuel%20station." target="_blank" rel="noopener">{ICON['wa']} WhatsApp instead</a></div>
</form>"""


def write(name, content):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", name, len(content))


# ---------------------------------------------------------------- HOME
def home():
    cats = ""
    for c in CATS:
        chips = "".join(f'<a href="/format.html?f={u[0]}">{html.escape(u[1])}</a>' for u in c["uses"][:4])
        more = c["count"] - 4
        cats += f"""<article class="cat reveal"><a class="cat-ph" href="/category.html?c={c['key']}" tabindex="-1" aria-hidden="true"><img src="/assets/img/t-{c['key']}.jpg?v=2" alt="" loading="lazy" width="720" height="405"></a><a class="cat-head" href="/category.html?c={c['key']}"><span class="cat-ic">{ICON[c['icon']]}</span>
      <span class="cat-n">{c['count']} types</span><h3>{c['name']}</h3><p>{html.escape(c['blurb'])}</p></a>
      <div class="cat-chips">{chips}{f'<a class="more" href="/category.html?c={c["key"]}">+{more} more and others</a>' if more > 0 else f'<a class="more" href="/category.html?c={c["key"]}">Others</a>'}</div></article>"""
    slides = [
        ("/big-5.jpg?v=1", "Fuel station plot on a national highway at sunset with a warehouse, truck parking and a food court on its land"),
        ("/assets/img/s-1.jpg?v=1", "Rider swapping a battery at a swap station beside a fuel station"),
        ("/big-6.jpg?v=1", "City fuel station at dusk with a row of lit shops and a cafe at the front of the plot"),
        ("/assets/img/s-2.jpg?v=1", "Dark store staff packing orders and delivery riders beside a fuel station"),
        ("/big-8.jpg?v=1", "Food court of six stalls with seating beside a fuel station in the evening"),
        ("/assets/img/s-3.jpg?v=1", "Car being washed in a service bay beside a fuel station"),
        ("/big-7.jpg?v=1", "Warehouse, dark store, parcel lockers and delivery vans beside a fuel station"),
        ("/assets/img/s-4.jpg?v=1", "Mobile phone shop with customers, fuel station seen through the glass"),
        ("/assets/img/s-5.jpg?v=1", "Highway fuel station complex at night with a food court, shops and truck parking"),
        ("/assets/img/s-6.jpg?v=1", "Family at a cafe counter beside a fuel station"),
        ("/assets/img/s-7.jpg?v=1", "Scooter showroom and a new car delivery beside a fuel station"),
        ("/assets/img/s-8.jpg?v=1", "Electric cars at fast chargers under a solar canopy beside a fuel station"),
        ("/assets/img/s-9.jpg?v=1", "Fuel station plaza at night with a showroom, restaurant, gym and shops"),
        ("/assets/img/s-10.jpg?v=1", "Gym and salon with glass fronts beside a fuel station"),
        ("/assets/img/s-11.jpg?v=1", "Convenience store lit in the evening beside a fuel station"),
        ("/assets/img/s-12.jpg?v=1", "Tractors and farm equipment on display beside a rural fuel station"),
    ]
    ROT = ["dark store", "warehouse", "EV hub", "café", "clinic", "office", "swap station"]
    rot = '<span class="rot" aria-label="business">' + "".join(f'<b{" class=on" if i == 0 else ""}>{w}</b>' for i, w in enumerate(ROT)) + '</span>'
    def words(t, o=0):
        return " ".join(f'<span class="w"><i style="--i:{k + o}">{w}</i></span>' for k, w in enumerate(t.split()))
    caps = [
        ("Business space at fuel stations", words("Every fuel station is a") + f' <span class="w"><i style="--i:5">{rot}</i></span> ' + words("waiting to open.", 6),
         "Ready, road-facing land at fuel stations for warehousing, retail, food, offices, EV charging and more. Space rent fixed by oil-company policy.", ('/spaces.html', 'Find space near you'), ('/plans.html', 'See plans')),
        ("Logistics and quick commerce", words("Prime land. On the main road.") + ' <em class="hl">' + words("Ready today.", 6) + '</em>',
         "Like the finch that adapts to every island, one idle plot adapts to any business. The outlet is already where your customers drive past.", ('/#categories', 'See business types'), ('/contact.html', 'Talk to the team')),
        ("Power, water and parking on site", words("Lit, staffed and") + ' <em class="hl">' + words("open all night.", 3) + '</em>',
         "Power, water, toilets and parking are already on site, so your setup takes days, not months.", ('/spaces.html', 'Browse live outlets'), ('/structures.html', 'Ready structures')),
        ("EV and battery swap", words("A battery-swap stop at") + ' <em class="hl">' + words("every fuel stop.", 4) + '</em>',
         "Delivery riders already stop at fuel stations. Place swap cabinets where they are, one operator or many side by side.", ('/format.html?f=battery-swap', 'Battery swap slots'), ('/contact.html', 'Partner with us')),
    ]
    ROT_HI = ["डार्क स्टोर", "गोदाम", "EV हब", "कैफ़े", "क्लिनिक", "ऑफ़िस", "स्वैप स्टेशन"]
    rot_hi = '<span class="rot" aria-label="business">' + "".join(f'<b{" class=on" if i == 0 else ""}>{w}</b>' for i, w in enumerate(ROT_HI)) + '</span>'
    caps_hi = [
        words("हर फ्यूल स्टेशन पर एक") + f' <span class="w"><i style="--i:5">{rot_hi}</i></span> ' + words("खुलने को तैयार है।", 6),
        words("बेहतरीन ज़मीन। मेन रोड पर।") + ' <em class="hl">' + words("आज ही तैयार।", 6) + '</em>',
        words("रोशनी, स्टाफ़ और") + ' <em class="hl">' + words("पूरी रात खुला।", 3) + '</em>',
        words("हर फ्यूल स्टेशन पर") + ' <em class="hl">' + words("बैटरी स्वैप पॉइंट।", 4) + '</em>',
    ]
    import html as _html
    sl = "".join(f'<div class="slide{" on" if i == 0 else ""}"><img {"src" if i == 0 else "data-src"}="{s}" alt="{a}"{" fetchpriority=high" if i == 0 else ""}></div>' for i, (s, a) in enumerate(slides))
    cp = "".join(f"""<div class="caption{' on' if i == 0 else ''}"><span class="kicker">{k}</span><h1 data-hi="{_html.escape(caps_hi[i], quote=True)}">{h}</h1><p class="lede">{p}</p>
      <div class="actions"><a class="btn btn-amber" href="{b1[0]}">{b1[1]} {ICON['arrow']}</a><a class="btn btn-ghost" href="{b2[0]}">{b2[1]}</a></div></div>""" for i, (k, h, p, b1, b2) in enumerate(caps))
    body = f"""{header('home', over=True)}
<section class="hero" id="hero" aria-label="Highlights">
  {sl}
  <div class="hero-copy"><div class="wrap">{cp}</div></div>
  <div class="hero-ctl"><button data-prev aria-label="Previous slide">{ICON['left']}</button><span class="count"><b>01</b> / {len(slides):02d}</span><button data-next aria-label="Next slide">{ICON['right']}</button></div>
  <div class="bars"><div class="wrap">{"<i></i>" * len(slides)}</div></div>
  <div class="finder"><div class="wrap">
    <form action="/spaces.html" method="get" role="search">
      <label><span>District</span><select name="district" id="fDistrict"><option value="">All districts</option></select></label>
      <label><span>Business type</span><select name="type">{use_opts("key", any_label="Any business")}</select></label>
      <label><span>Pin code <em>(optional)</em></span><input name="pin" inputmode="numeric" maxlength="6" pattern="[0-9]*" placeholder="e.g. 131301"></label>
      <button class="btn btn-amber" type="submit">{ICON['search']} Search outlets</button>
    </form>
  </div></div>
</section>

<div class="stats"><div class="wrap">
  <div class="stat"><b class="num" id="sOutlets">76</b><span><i class="live-dot"></i>Outlets live now</span></div>
  <div class="stat"><b class="num"><span id="sArea">57,000</span><small>sq ft</small></b><span>Space ready to lease</span></div>
  <div class="stat"><b class="num" id="sFrom">₹11,025</b><span>Monthly space rent from</span></div>
  <div class="stat"><b class="num">1.3 lakh<small>+</small></b><span>Fuel outlets across India to grow into</span></div>
</div></div>

<section class="sec" id="categories"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">What you can run here</span><h2>{len(CATS)} categories,<br>{N_USES} business types</h2></div>
  <p class="lede">From warehousing to a grooming studio, if a business needs a road-side address, a fuel station can host it. Open a category to see every type and the outlets where it fits.</p></div>
  <div class="cats">{cats}</div>
</div></section>

<section class="sec" id="gallery"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">Big plots, many businesses</span><h2>One fuel station, a whole market</h2></div>
  <p class="lede">Large outlets on highways and city roads have room for a food court, shops, showrooms, charging and parking on the same plot.</p></div>
  <div class="gal">
    <figure class="reveal"><img src="/assets/img/g-2.jpg?v=1" alt="Highway fuel station complex at night with a food court, shops, solar charging and truck parking" loading="lazy" width="1280" height="720"></figure>
    <figure class="reveal"><img src="/assets/img/g-4.jpg?v=1" alt="Fuel station plaza at night with a showroom, restaurant, gym and shops" loading="lazy" width="1280" height="720"></figure>
    <figure class="reveal"><img src="/assets/img/g-5.jpg?v=1" alt="Fuel station on a highway with a large logistics park and truck parking behind it" loading="lazy" width="1280" height="720"></figure>
    <figure class="reveal"><img src="/assets/img/g-6.jpg?v=1" alt="City fuel station at dusk with a row of lit shops beside the forecourt" loading="lazy" width="1280" height="720"></figure>
  </div>
</div></section>

<section class="sec band" id="live"><div class="wrap">
  <div class="sec-head"><div><span class="kicker"><i class="live-dot"></i>Live on Infinch</span><h2>Outlets you can book today</h2></div>
  <div class="rail-ctl"><button data-rail-prev aria-label="Previous outlets">{ICON['left']}</button><button data-rail-next aria-label="Next outlets">{ICON['right']}</button><a class="btn btn-ghost" href="/spaces.html">See all outlets</a></div></div>
  <div class="rail" id="rail"><div class="track" id="railTrack"><div class="skeleton"></div><div class="skeleton"></div><div class="skeleton"></div><div class="skeleton"></div></div></div>
</div></section>



<section class="sec band" id="map-sec"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">The network</span><h2>Every live outlet on one map</h2></div>
  <p class="lede">Tap a pin to see the space and space rent, then open the outlet. Switch to Satellite to see the land from above. Sonipat and Panipat first, more districts as dealers join.</p></div>
  <div class="map-wrap reveal"><div id="map"></div>
    <div class="map-legend"><span><i style="background:#3DD68C"></i>With photos</span><span><i style="background:#38C6B4"></i>EV or battery swap</span><span><i style="background:#F07A24"></i>Outlet</span></div></div>
</div></section>

<section class="sec" id="swap"><div class="wrap plaza">
  <div>
    <span class="kicker">Swap plaza</span>
    <h2>Many battery brands, one fuel station</h2>
    <p class="lede" style="margin-top:18px">In Chinese cities, delivery riders swap e-bike batteries in under a minute at cabinets from several companies standing side by side. India's swap networks are growing fast, and in smaller towns their hardest problem is finding the right spot. A fuel station already has the road, the power and the riders.</p>
    <ul>
      <li><b>One outlet, several operators</b>Each company leases its own cabinet slot.</li>
      <li><b>Site is ready</b>Power point, canopy cover, CCTV and staff around the clock.</li>
      <li><b>Placed safely</b>Cabinets kept away from the fuel dispensing area as per norms.</li>
    </ul>
    <a class="btn btn-amber" href="/format.html?f=battery-swap">See battery swap slots {ICON['arrow']}</a>
  </div>
  <div class="bay reveal" aria-label="Illustration: four swap cabinets from different operators">
    <div class="cab"><b>A</b><span></span><span class="out"></span><span></span><span></span></div>
    <div class="cab"><b>B</b><span></span><span></span><span class="out"></span><span></span></div>
    <div class="cab"><b>C</b><span class="out"></span><span></span><span></span><span></span></div>
    <div class="cab"><b>D</b><span></span><span></span><span></span><span class="out"></span></div>
    <p>Green: charged battery ready. Amber: returned battery charging.</p>
  </div>
</div></section>

<section class="sec" id="promotion"><div class="wrap promo-band reveal">
  <div class="pb-text">
    <span class="kicker">Forecourt promotion</span>
    <h2>Put your brand in front of every driver, for a day</h2>
    <p class="lede" style="margin-top:14px">Sampling, a brand stall, a new car on display or sign-ups. Your team sets up in the morning and leaves in the evening. Book one day or a whole month; the oil company approves every promotion before it runs.</p>
    <div class="promo-rates">
      <div><span>Cities and towns</span><b>{inr_txt(10000)}</b><small>per day</small></div>
      <div><span>Delhi, Mumbai, Bengaluru, Chennai</span><b>{inr_txt(20000)}</b><small>per day</small></div>
    </div>
    <p class="muted" style="margin:10px 0 22px">Excluding GST. A ₹999 booking fee and a 5% platform fee apply.</p>
    <a class="btn btn-amber" href="/promote.html">Book a promotion {ICON['arrow']}</a>
  </div>
  <div class="pb-side"><img class="pb-photo" src="/assets/img/c-promo.jpg?v=1218" alt="Brand promotion stall and display car on a fuel station forecourt" loading="lazy" width="1600" height="900">
  <ul class="pb-list">
    <li><b>Choose the outlet and dates</b><span>One day, a weekend or up to a month in one booking.</span></li>
    <li><b>Send details and documents</b><span>The same proposal letter, PAN and Aadhaar as a space booking.</span></li>
    <li><b>Pay half, then wait for approval</b><span>The oil company approves within 2 working days. Pay the other half after approval. If it declines, all but ₹999 is refunded.</span></li>
    <li><b>Set up on the marked spot</b><span>Away from dispensers and tank points, as per PESO norms.</span></li>
  </ul></div>
</div></section>

<div class="marquee" aria-hidden="true"><div class="t">
  <span>Quick commerce</span><span>E-commerce logistics</span><span>EV charging</span><span>Battery swapping</span><span>Fleet parking</span><span>Parcel lockers</span><span>Retail kiosks</span><span>Tyre and service</span>
  <span>Quick commerce</span><span>E-commerce logistics</span><span>EV charging</span><span>Battery swapping</span><span>Fleet parking</span><span>Parcel lockers</span><span>Retail kiosks</span><span>Tyre and service</span>
</div></div>

<section class="sec"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">How it works</span><h2>From search to signed agreement</h2></div><p class="lede">Browsing and asking are free. You pay only when you book.</p></div>
  <ol class="steps">
    <li class="reveal"><h3>Find</h3><p>Search outlets by district, pin code, business type and features like EV charging.</p></li>
    <li class="reveal"><h3>Ask</h3><p>Send an enquiry or WhatsApp. No sign-up needed to browse or ask.</p></li>
    <li class="reveal"><h3>Book</h3><p>Reserve with a ₹999 booking fee and half a month's space rent. Full terms are shown before you pay.</p></li>
    <li class="reveal"><h3>Verify and open</h3><p>Your documents and planned activity are verified on site, the NFR Rent Agreement is signed with the oil company, and you open.</p></li>
  </ol>
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap doors">
  <a class="door reveal" href="/spaces.html"><img src="/hero-2.jpg?v=1218" alt="" loading="lazy">
    <span class="kicker">For businesses</span><h3>Locations already on the main road</h3>
    <ul><li>Lit and staffed through the night</li><li>Space rent fixed by policy, no haggling</li><li>Grow across towns with no capex</li></ul>
    <span class="btn btn-amber">Browse spaces {ICON['arrow']}</span></a>
  <a class="door reveal" href="/list-your-space.html"><img src="/zone-1.jpg?v=1218" alt="" loading="lazy">
    <span class="kicker">For fuel station dealers</span><h3>Earn monthly space rent from idle land</h3>
    <ul><li>Share area and photos from your phone</li><li>Space rent worked out from your oil company's rate card</li><li>Monthly income, zero investment</li></ul>
    <span class="btn btn-amber">List your fuel station {ICON['arrow']}</span></a>
</div></section>

<section class="sec band" id="contact"><div class="wrap contact-grid">
  <div>
    <span class="kicker">Get started</span>
    <h2>Tell us what you need</h2>
    <p class="lede" style="margin-top:16px">Share the business type and city. The team replies within one working day with matching outlets and the space rent for each.</p>
    <ul class="lines">
      <li><span class="ic">{ICON['phone']}</span><div><span>Phone and WhatsApp</span><b><a href="tel:{PHONE}">{PHONE_TXT}</a></b></div></li>
      <li><span class="ic">{ICON['mail']}</span><div><span>Email</span><b><a href="mailto:{EMAIL}">{EMAIL}</a></b></div></li>
      <li><span class="ic">{ICON['pin']}</span><div><span>Office</span><b>{ADDRESS}</b></div></li>
    </ul>
  </div>
  {enquiry_form()}
</div></section>
"""
    js = """
document.addEventListener('DOMContentLoaded', async () => {
  IF.slider(document.getElementById('hero'), 5500);
  try {
    const rows = await IF.listings();
    const dists = [...new Set(rows.map(r => r.district))].sort();
    document.getElementById('fDistrict').insertAdjacentHTML('beforeend', dists.map(d => '<option>'+IF.esc(d)+'</option>').join(''));
    IF.countUp(document.getElementById('sOutlets'), rows.length);
    IF.countUp(document.getElementById('sArea'), rows.reduce((a, r) => a + r.area_sqft, 0));
    const min = Math.min(...rows.map(r => r.monthly_fee)); document.getElementById('sFrom').textContent = IF.inr(min);
    const order = [...rows].sort((a, b) => (!!b.cover_photo - !!a.cover_photo) || (b.ev_charger_existing + b.battery_swap_feasible - a.ev_charger_existing - a.battery_swap_feasible) || (b.area_sqft - a.area_sqft));
    document.getElementById('railTrack').innerHTML = order.slice(0, 14).map((r, i) => IF.card({ ...r, cover_photo: null }, i)).join('');
    IF.rail(document.getElementById('rail'));
    IF.map(document.getElementById('map'), rows);
  } catch (e) {
    document.getElementById('railTrack').innerHTML = '<div class="empty">Listings could not load. Refresh the page, or call +91 99103 25203.</div>';
  }
});"""
    write("index.html", head("Infinch — Business space at India's fuel stations", "Ready, road-facing land at fuel stations for warehousing, dark stores, retail, food, offices, EV charging and 50+ other businesses. Space rent as per oil company policy.", LEAFLET_CSS) + body + footer(LEAFLET_JS, js))


# ---------------------------------------------------------------- FIND SPACE
def spaces():
    body = f"""{header('spaces')}
<section class="page-hero"><img class="bgimg" src="/hero-2.jpg?v=1218" alt=""><div class="wrap">
  <p class="crumb"><a href="/">Home</a><span>/</span><span>Find space</span></p>
  <h1>Find space at a fuel station</h1>
  <p class="lede">Every outlet below is live, with area and monthly space rent worked out from the oil company's rate card. Filter, then open an outlet for photos and details.</p>
</div></section>
<div class="filters"><div class="wrap">
  <input type="search" id="q" placeholder="Outlet, village or road" aria-label="Search">
  <input id="pin" inputmode="numeric" maxlength="6" placeholder="Pin code" aria-label="Pin code" class="pin-in">
  <select id="district" aria-label="District"><option value="">All districts</option></select>
  <select id="type" aria-label="Business type">{use_opts("key", any_label="Any business")}</select>
  <select id="min" aria-label="Minimum area"><option value="">Any size</option><option value="500">500+ sq ft</option><option value="750">750+ sq ft</option><option value="1000">1,000+ sq ft</option></select>
  <label class="chip"><input type="checkbox" id="ev"> EV charger</label>
  <label class="chip"><input type="checkbox" id="swapf"> Battery swap</label>
  <label class="chip"><input type="checkbox" id="hw"> Highway</label>
  <select id="sort" aria-label="Sort"><option value="photos">Photos first</option><option value="rent">Lowest space rent</option><option value="area">Largest area</option><option value="name">Name A–Z</option><option value="near">Nearest to me</option></select>
  <button class="chip" type="button" id="near">{ICON['locate']} Near me</button>
</div></div>
<section class="sec" style="padding-top:0"><div class="wrap">
  <div class="result-bar"><b id="count">Loading outlets…</b><button class="btn btn-ghost btn-sm" id="reset" type="button">Clear filters</button></div>
  <div class="split">
    <div class="cards" id="list"><div class="skeleton"></div><div class="skeleton"></div><div class="skeleton"></div><div class="skeleton"></div></div>
    <div class="map-wrap"><div id="map"></div></div>
  </div>
</div></section>
"""
    js = """
document.addEventListener('DOMContentLoaded', async () => {
  const $ = id => document.getElementById(id), P = new URLSearchParams(location.search);
  let rows = [];
  try { rows = await IF.listings(); } catch (e) { $('list').innerHTML = '<div class="empty">Listings could not load. Refresh the page, or call +91 99103 25203.</div>'; $('count').textContent = ''; return; }
  [...new Set(rows.map(r => r.district))].sort().forEach(d => $('district').insertAdjacentHTML('beforeend', '<option>'+IF.esc(d)+'</option>'));
  $('q').value = P.get('q') || ''; $('pin').value = P.get('pin') || ''; $('district').value = P.get('district') || ''; $('type').value = P.get('type') || ''; $('min').value = P.get('min') || '';
  let me = null; const dist = x => me ? Math.hypot(x.latitude - me[0], (x.longitude - me[1]) * Math.cos(me[0] * Math.PI / 180)) * 111 : 0;
  $('ev').checked = P.get('ev') === '1' || P.get('type') === 'ev-charging'; $('swapf').checked = P.get('swap') === '1'; $('hw').checked = P.get('hw') === '1';
  const mp = IF.map($('map'), rows);
  function apply() {
    const q = $('q').value.trim().toLowerCase(), pin = $('pin').value.replace(/\\D/g, ''), d = $('district').value, min = +$('min').value || 0, t = $('type').value;
    let r = rows.filter(x => (!q || (x.ro_name + ' ' + x.address + ' ' + x.district + ' ' + x.pin_code).toLowerCase().includes(q)) && (!pin || String(x.pin_code || '').startsWith(pin)) && (!d || x.district === d) && x.area_sqft >= min
      && (!$('ev').checked || x.ev_charger_existing) && (!$('swapf').checked || x.battery_swap_feasible) && (!$('hw').checked || x.area_sqft >= 1000)
      && (!t || IF.fits(x, t)));
    const s = $('sort').value;
    r.sort(s === 'near' && me ? (a, b) => dist(a) - dist(b) : s === 'rent' ? (a, b) => a.monthly_fee - b.monthly_fee : s === 'area' ? (a, b) => b.area_sqft - a.area_sqft : s === 'name' ? (a, b) => a.ro_name.localeCompare(b.ro_name) : (a, b) => (t && (IF.priority(b, t) - IF.priority(a, t))) || (!!b.cover_photo - !!a.cover_photo) || (b.area_sqft - a.area_sqft));
    $('count').textContent = r.length + (r.length === 1 ? ' outlet' : ' outlets') + ' match' + (r.length === 1 ? 'es' : '') + (t ? ' · ' + FORMATS[t].name : '') + (pin ? ' · pin ' + pin : '') + (me && s === 'near' ? ' · nearest first (' + dist(r[0] || {latitude: me[0], longitude: me[1]}).toFixed(0) + ' km to the closest)' : '');
    $('list').innerHTML = r.length ? r.map(IF.card).join('') : '<div class="empty">No outlet matches these filters. Clear a filter, or <a class="link" href="/contact.html">tell us what you need</a>.</div>';
    if (mp) { const keep = new Set(r.map(x => x.ro_code)); Object.entries(mp.markers).forEach(([k, m]) => { const on = keep.has(+k); if (on && !mp.m.hasLayer(m)) m.addTo(mp.m); if (!on && mp.m.hasLayer(m)) mp.m.removeLayer(m); });
      const pts = r.filter(x => x.latitude).map(x => [+x.latitude, +x.longitude]); if (pts.length) mp.m.fitBounds(pts, { padding: [40, 40], maxZoom: 13 }); }
    const u = new URLSearchParams(); if (q) u.set('q', q); if (pin) u.set('pin', pin); if (d) u.set('district', d); if (t) u.set('type', t); if (min) u.set('min', min);
    if ($('ev').checked) u.set('ev', '1'); if ($('swapf').checked) u.set('swap', '1'); if ($('hw').checked) u.set('hw', '1');
    history.replaceState(null, '', location.pathname + (u.toString() ? '?' + u : ''));
  }
  ['q','pin','district','type','min','ev','swapf','hw','sort'].forEach(id => $(id).addEventListener(id === 'q' || id === 'pin' ? 'input' : 'change', apply));
  $('near').onclick = () => { if (!navigator.geolocation) return; $('near').textContent = 'Finding you…';
    navigator.geolocation.getCurrentPosition(p => { me = [p.coords.latitude, p.coords.longitude]; $('sort').value = 'near'; $('near').innerHTML = IF.ICON.pin + ' Sorted by distance'; apply(); },
      () => { $('near').textContent = 'Location blocked'; }, { timeout: 10000 }); };
  $('reset').onclick = () => { ['q','pin','district','type','min'].forEach(id => $(id).value = ''); ['ev','swapf','hw'].forEach(id => $(id).checked = false); apply(); };
  apply();
});"""
    write("spaces.html", head("Find space at fuel stations — Infinch", "Search live fuel-station outlets in Sonipat and Panipat by district, pin code and business type, with area and monthly space rent.", LEAFLET_CSS) + body + footer(LEAFLET_JS, js))


# ---------------------------------------------------------------- OUTLET
def outlet():
    body = f"""{header('spaces')}
<section class="sec" style="padding-top:36px"><div class="wrap" id="outlet">
  <p class="crumb"><a href="/">Home</a><span>/</span><a href="/spaces.html">Find space</a><span>/</span><span id="crumbName">Outlet</span></p>
  <div class="gallery" id="gallery"><div class="skeleton" style="grid-row:1/3"></div><div class="skeleton"></div><div class="skeleton"></div><div class="skeleton"></div><div class="skeleton"></div></div>
  <div class="o-layout">
    <div>
      <div class="o-title"><span class="kicker" id="oKicker">IndianOil outlet</span><h1 id="oName">Loading…</h1><p class="addr">{ICON['pin']}<span id="oAddr"></span></p><div class="o-badges" id="oBadges"></div></div>
      <div class="o-block"><h2>Space on offer</h2>
        <figure class="offer-fig" id="offerFig" hidden><button type="button" id="offerBtn"><img id="offerImg" alt="Offered area marked on the outlet photo"></button><figcaption id="offerCap"></figcaption></figure>
        <div class="facts" id="oFacts"></div></div>
      <div class="o-block"><h2>Already on site</h2><div class="amen" id="oAmen"></div></div>
      <div class="o-block"><h2>What you can run here</h2><p class="muted" style="margin:-8px 0 16px">Every business must follow the Petroleum Rules, 2002 and PESO safety norms. Cooking or heat-based work is allowed only outside the hazardous area, with the oil company's approval.</p><div class="uses" id="oUses"></div></div>
      <div class="o-block"><h2>Location</h2><div class="omap"><div id="omap"></div></div><p style="margin-top:12px"><a class="link" id="gmaps" target="_blank" rel="noopener">Open in Google Maps {ICON['arrow']}</a></p></div>
      <div class="o-block" id="enquire" style="scroll-margin-top:100px"><h2>Enquire about this outlet</h2>
        {enquiry_form(hidden='<input type="hidden" name="ro_code" id="roField">')}
      </div>
    </div>
    <aside class="price-card">
      <span class="muted">Monthly space rent</span>
      <div class="big num" id="pRent">—</div>
      <div class="per" id="pRate"></div>
      <dl id="pList"></dl>
      <a class="btn btn-amber" id="pBook" href="/book.html">Book this space {ICON['arrow']}</a>
      <a class="btn btn-ghost" id="pPromo" href="/promote.html">Book a promotion here</a>
      <a class="btn btn-ghost" href="#enquire">Ask a question first</a>
      <button class="btn btn-ghost" type="button" id="callDealer">{ICON['phone']} Call RO Dealer <span class="tier">Prime</span></button>
      <div class="connect" id="connectBox" hidden>
        <p><b>Call RO Dealer is a Prime feature.</b> Until sign-in opens, the Infinch team connects you: call {PHONE_TXT}, or leave your number and email below.</p>
        <form data-enquiry data-kind="contact" novalidate>
          <p style="position:absolute;left:-9999px" aria-hidden="true"><label>Leave empty <input name="website" tabindex="-1" autocomplete="off"></label></p>
          <input type="hidden" name="format" value="Call RO Dealer request"><input type="hidden" name="ro_code" id="roField2">
          <label class="fld">Name<input name="name" required autocomplete="name"></label>
          <label class="fld">Mobile<input name="phone" type="tel" required inputmode="tel" autocomplete="tel"></label>
          <label class="fld">Email<input name="email" type="email" autocomplete="email"></label>
          <div class="form-msg" role="status" aria-live="polite"></div>
          <button class="btn btn-amber" type="submit">Connect me</button>
        </form>
      </div>
      <a class="btn btn-wa" id="pWa" target="_blank" rel="noopener">{ICON['wa']} WhatsApp the team</a>
      <a class="btn btn-ghost" href="tel:{PHONE}">{ICON['phone']} Call {PHONE_TXT}</a>
      <p class="note">Need a closed shop or office? <a class="link" href="/structures.html">See ready structures</a>.</p>
      <p class="note">Space rent as per the oil company's commercial-space policy, excluding GST. A 5% platform fee applies on every payment. The space is yours from the day the oil company accepts your booking.</p>
    </aside>
  </div>
</div></section>
<section class="sec band"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">Close by</span><h2>Nearby outlets</h2></div><a class="btn btn-ghost" href="/spaces.html">See all outlets</a></div>
  <div class="cards" id="near"></div>
</div></section>
"""
    js = """
document.addEventListener('DOMContentLoaded', async () => {
  const $ = id => document.getElementById(id), ro = +new URLSearchParams(location.search).get('ro');
  let rows = [];
  try { rows = await IF.listings(); } catch (e) { $('oName').textContent = 'Could not load this outlet'; return; }
  const r = rows.find(x => x.ro_code === ro);
  if (!r) { $('oName').textContent = 'This outlet is not listed'; $('gallery').outerHTML = '<p class="lede">The link may be old. <a class="link" href="/spaces.html">Browse all live outlets</a>.</p>'; return; }
  const name = IF.title(r.ro_name);
  document.title = name + ', ' + r.district + ' — business space | Infinch';
  $('crumbName').textContent = name; $('oName').textContent = name; $('oAddr').textContent = IF.cleanAddr(r.address) + (r.pin_code ? ' – ' + r.pin_code : '');
  $('oKicker').textContent = 'IndianOil outlet · ' + r.district;
  $('roField').value = r.ro_code; $('roField2').value = r.ro_code; $('callDealer').onclick = () => { $('connectBox').hidden = !$('connectBox').hidden; }; $('pPromo').href = '/promote.html?ro=' + r.ro_code; $('pBook').href = '/book.html?ro=' + r.ro_code;
  const b = [];
  b.push('<span class="badge hw">' + IF.roadType(r.area_sqft) + '</span>');
  if (r.ev_charger_existing) b.push('<span class="badge ev">EV charger on site</span>');
  if (r.battery_swap_feasible) b.push('<span class="badge ev">Battery swap ready</span>');
  b.push('<span class="badge">Live listing</span>');
  $('oBadges').innerHTML = b.join('');
  $('oFacts').innerHTML = [
    ['Area offered', IF.fmtNum(r.area_sqft) + ' sq ft'], ['Type of space', r.space_type === 'Built-up' ? 'Built-up' : 'Open land'], ['Location type', IF.roadType(r.area_sqft)],
    ['Rate', IF.inr(r.rate_per_sqft) + ' per sq ft per month'], ['Billing', r.billing_cycle], ['Longest agreement term', (r.tenure_max_years || '—') + ' years']
  ].map(([k, v]) => '<div class="fact"><span>' + k + '</span><b>' + IF.esc(v) + '</b></div>').join('');
  const I = IF.ICON, am = [[I.power, 'Dedicated power supply', true], [I.water, 'Drinking water', r.drinking_water], [I.wc, 'Clean restrooms', r.toilet], [I.park, 'On-site parking', r.parking_available],
    [I.cctv, 'CCTV-monitored, staffed premises', true], [I.clock, 'Open from early to late', true], [I.ev, 'EV charger on site', r.ev_charger_existing], [I.swap, 'Battery-swap ready', r.battery_swap_feasible]];
  $('oAmen').innerHTML = am.filter(a => a[2]).map(a => '<div>' + a[0] + a[1] + '</div>').join('');
  $('oUses').innerHTML = CATEGORIES.map(c => '<a href="/category.html?c=' + c.key + '">' + IF.ICON[c.icon] + c.name + ' <small>' + c.uses.filter(u => r.area_sqft >= (u[4] || 0)).length + '</small></a>').join('');
  $('pRent').innerHTML = IF.inr(r.monthly_fee) + '<small style="font-size:.4em;color:var(--fog)"> /month</small>';
  $('pRate').textContent = IF.fmtNum(r.area_sqft) + ' sq ft at ' + IF.inr(r.rate_per_sqft) + ' per sq ft';
  const P = IF.plan(r.monthly_fee);
  $('pList').innerHTML = [['Pay to book', IF.inr(P.now)], ['', 'Half month ' + IF.inr(P.half) + ' + booking fee ₹999 + 5% platform fee'], ['Within 5 days of acceptance', IF.inr(P.balanceTotal)], ['', 'First month + 2 months advance, with platform fee'], ['Monthly from month 2', IF.inr(P.monthly) + ' incl. platform fee']]
    .map(([k, v]) => k ? '<div><dt>' + k + '</dt><dd>' + IF.esc(v) + '</dd></div>' : '<div class="sub"><dd>' + IF.esc(v) + '</dd></div>').join('');
  const wa = IF.waLink('Hello Infinch, I am interested in space at ' + name + ' (' + r.district + ', code ' + r.ro_code + ').');
  $('pWa').href = wa; document.querySelectorAll('[data-wa]').forEach(a => a.href = wa);
  $('gmaps').href = 'https://www.google.com/maps/search/?api=1&query=' + r.latitude + ',' + r.longitude;
  IF.map($('omap'), [r], { center: [+r.latitude, +r.longitude], zoom: 17, satellite: true });
  // photos
  let ph = [];
  try { ph = await IF.photos(r.ro_code); } catch (e) {}
  const g = $('gallery');
  if (!ph.length) { g.className = 'gallery single'; g.innerHTML = '<button type="button" style="cursor:default">' + IF.placeholder(r.ro_name, 1) + '</button>'; }
  else {
    const items = ph.map(p => ({ src: IF.photoUrl(p.storage_path), cap: p.caption || p.category }));
    const open = IF.lightbox(items);
    g.innerHTML = items.slice(0, 5).map((it, i) => '<button type="button" data-i="' + i + '"><img src="' + IF.esc(i === 0 ? it.src : IF.smallUrl(it.src)) + '" alt="' + IF.esc(it.cap) + '"><span class="cap">' + IF.esc(it.cap) + '</span>' + (i === 4 && items.length > 5 ? '<span class="more">+' + (items.length - 5) + ' photos</span>' : '') + '</button>').join('');
    if (items.length < 5) g.className = 'gallery single', g.innerHTML = g.innerHTML.split('</button>')[0] + '</button>';
    g.querySelectorAll('button').forEach(bt => bt.onclick = () => open(+bt.dataset.i));
    const oi = ph.findIndex(p => p.category === 'OFFER');
    if (oi >= 0) { $('offerFig').hidden = false; $('offerImg').src = items[oi].src; $('offerCap').textContent = items[oi].cap; $('offerBtn').onclick = () => open(oi); }
  }
  // nearby
  const d = x => Math.hypot(x.latitude - r.latitude, (x.longitude - r.longitude) * Math.cos(r.latitude * Math.PI / 180));
  $('near').innerHTML = rows.filter(x => x.ro_code !== r.ro_code).sort((a, b) => d(a) - d(b)).slice(0, 3).map(IF.card).join('');
});"""
    write("outlet.html", head("Outlet — Infinch", "Business space at a fuel station: area, monthly space rent, photos, facilities and location.", LEAFLET_CSS) + body + footer(LEAFLET_JS, js))


# ---------------------------------------------------------------- FORMAT
def fmt_page():
    body = f"""{header('cats')}
<section class="page-hero"><img class="bgimg" id="fBg" src="/big-5.jpg?v=1" alt=""><div class="wrap">
  <p class="crumb"><a href="/">Home</a><span>/</span><a id="catLink" href="/#categories">Category</a><span>/</span><span id="crumbName">Business type</span></p>
  <span class="kicker" id="fKicker">Business type</span>
  <h1 id="fName">Business space at a fuel station</h1>
  <p class="lede" id="fSummary"></p>
  <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:28px"><a class="btn btn-amber" href="#outlets">See matching outlets {ICON['arrow']}</a><a class="btn btn-ghost" href="#enquire">Enquire</a></div>
</div></section>
<section class="sec" style="padding-bottom:0"><div class="wrap">
  <div class="spec" style="margin-top:0">
    <div class="fact"><span>Typical size</span><b id="fSize"></b></div>
    <div class="fact"><span>Category</span><b id="fCat"></b></div>
    <div class="fact"><span>Space rent</span><b>As per oil company policy</b></div>
  </div>
  <div class="safety" id="fFlame" hidden>{ICON['alert']}<div><b>Electric cooking only</b><span>Cook only on electric appliances: induction plates, electric griddles and tandoors, microwave ovens, air fryers and electric fryers. No LPG, PNG, coal, wood or any open flame. The kitchen sits outside the hazardous area, with the oil company's approval, as per the Petroleum Rules, 2002 and PESO norms.</span></div></div>
</div></section>
<section class="sec"><div class="wrap two">
  <div><h2>What the site gives you</h2><ul class="ticks" id="fGives"></ul></div>
  <div><h2>More in this category</h2><div class="uses" id="fSiblings" style="margin-top:20px"></div></div>
</div></section>
<section class="sec band" id="outlets" style="scroll-margin-top:110px"><div class="wrap">
  <div class="sec-head"><div><span class="kicker"><i class="live-dot"></i>Live outlets</span><h2 id="oHead">Outlets where this fits</h2></div><a class="btn btn-ghost" id="allLink" href="/spaces.html">Filter on the map</a></div>
  <div class="cards" id="list"><div class="skeleton"></div><div class="skeleton"></div><div class="skeleton"></div></div>
  <p style="margin-top:28px;text-align:center"><button class="btn btn-ghost" id="more" type="button" hidden>Show all outlets</button></p>
</div></section>
<section class="sec" id="enquire" style="scroll-margin-top:110px"><div class="wrap contact-grid">
  <div><span class="kicker">Enquire</span><h2 id="formTitle">Tell us what you need</h2><p class="lede" style="margin-top:16px">Share the city and size. The team replies with matching outlets and the space rent for each.</p></div>
  {enquiry_form()}
</div></section>
"""
    js = """
document.addEventListener('DOMContentLoaded', async () => {
  const $ = id => document.getElementById(id);
  let key = new URLSearchParams(location.search).get('f'); if (!FORMATS[key]) key = 'dark-store';
  const f = FORMATS[key], c = CAT[f.cat];
  const label = f.other ? 'Other ' + c.name.toLowerCase() + ' businesses' : f.name;
  document.title = label + ' at fuel stations — Infinch';
  $('catLink').textContent = c.name; $('catLink').href = '/category.html?c=' + c.key; $('fKicker').textContent = c.name;
  $('crumbName').textContent = f.name; $('fName').textContent = f.other ? 'Your business at a fuel station' : f.name + ' at a fuel station'; $('fSummary').textContent = f.short + ' ' + c.blurb;
  $('fSize').textContent = f.size; $('fCat').textContent = c.name; $('formTitle').textContent = f.other ? 'Tell us about your business' : 'Enquire about a ' + f.name.toLowerCase();
  const FI = {'milk-collection': 'v-milk', 'procurement': 'v-milk', 'farm-equipment': 'v-farm', 'tractor-spares': 'v-farm', 'solar-shop': 'v-farm'};
  if (FI[key]) $('fBg').src = '/assets/img/' + FI[key] + '.jpg?v=1'; else if (c.img) $('fBg').src = c.img;
  $('fFlame').hidden = !f.flame;
  const sel = document.querySelector('select[name="format"]'); if (sel) sel.value = f.other ? 'Others – ' + c.name : f.name;
  $('fGives').innerHTML = c.gives.map(t => '<li>' + IF.esc(t) + '</li>').join('');
  $('fSiblings').innerHTML = c.uses.filter(u => u[0] !== key).map(u => '<a href="/format.html?f=' + u[0] + '">' + IF.esc(u[1]) + '</a>').join('');
  const wa = IF.waLink(f.other ? 'Hello Infinch, I need space at a fuel station for my business: ' : 'Hello Infinch, I need space for a ' + f.name.toLowerCase() + ' at a fuel station.'); document.querySelectorAll('[data-wa]').forEach(a => a.href = wa);
  $('allLink').href = '/spaces.html?type=' + key;
  try {
    let rows = (await IF.listings()).filter(x => IF.fits(x, key));
    rows.sort((a, b) => (IF.priority(b, key) - IF.priority(a, key)) || (!!b.cover_photo - !!a.cover_photo) || (b.area_sqft - a.area_sqft));
    const n = rows.filter(x => IF.priority(x, key)).length;
    $('oHead').textContent = (key === 'battery-swap' || key === 'swap-station') ? (n + ' outlets swap-ready now, ' + (rows.length - n) + ' more can host')
      : key === 'ev-charging' ? (n + ' outlets with EV chargers, ' + (rows.length - n) + ' more can host')
      : f.other ? (rows.length + ' outlets with space ready') : (rows.length + ' outlets where a ' + f.name.toLowerCase() + ' fits');
    let shown = 9; const draw = () => { $('list').innerHTML = rows.slice(0, shown).map(IF.card).join(''); $('more').hidden = shown >= rows.length; };
    $('more').onclick = () => { shown = rows.length; draw(); }; draw();
  } catch (e) { $('list').innerHTML = '<div class="empty">Listings could not load. Refresh the page.</div>'; }
});"""
    write("format.html", head("Business types — Infinch", "Business space at fuel stations for warehousing, dark stores, retail, food, offices, vehicle services, EV charging and more.") + body + footer("", js))


# ---------------------------------------------------------------- CATEGORY
def category():
    body = f"""{header('cats')}
<section class="page-hero"><img class="bgimg" id="cBg" src="/big-5.jpg?v=1" alt=""><div class="wrap">
  <p class="crumb"><a href="/">Home</a><span>/</span><a href="/#categories">Business types</a><span>/</span><span id="crumbName">Category</span></p>
  <span class="cat-ic big" id="cIcon"></span>
  <h1 id="cName">Business category</h1>
  <p class="lede" id="cBlurb"></p>
</div></section>
<section class="cat-show-sec"><div class="wrap"><div class="cat-show" id="cShow"></div></div></section>
<section class="sec"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">Business types</span><h2 id="cCount">Choose a type</h2></div><p class="lede">Open a type to see its typical size and every outlet where it fits.</p></div>
  <div class="use-grid" id="uses"></div>
</div></section>
<section class="sec band"><div class="wrap two">
  <div><h2>What every site gives you</h2><ul class="ticks" id="cGives"></ul></div>
  <div><h2>Safety first</h2><ul class="ticks">
    <li>All work follows the Petroleum Rules, 2002, PESO norms and the oil company's safety rules.</li>
    <li>No open flame, smoking or welding near dispensers, tank fill points or vents.</li>
    <li>Food businesses cook on electric appliances only: induction, electric griddle, microwave. No LPG or open flame.</li>
    <li>Tank fill points, the decantation area and fire equipment always stay clear.</li>
    <li>Your activity is verified on site before you set up.</li>
  </ul></div>
</div></section>
<section class="sec" id="enquire"><div class="wrap contact-grid">
  <div><span class="kicker">Enquire</span><h2>Tell us what you need</h2><p class="lede" style="margin-top:16px">Share the business type, city and size. The team replies with matching outlets and the space rent for each.</p></div>
  {enquiry_form()}
</div></section>
<section class="sec band"><div class="wrap">
  <h2 style="margin-bottom:32px">Other categories</h2>
  <div class="cats small" id="others"></div>
</div></section>
"""
    js = """
document.addEventListener('DOMContentLoaded', () => {
  const $ = id => document.getElementById(id);
  let key = new URLSearchParams(location.search).get('c'); if (!CAT[key]) key = 'logistics';
  const c = CAT[key];
  document.title = c.name + ' at fuel stations — Infinch';
  $('crumbName').textContent = c.name; $('cName').textContent = c.name; $('cBlurb').textContent = c.blurb; $('cIcon').innerHTML = IF.ICON[c.icon];
  if (c.img) $('cBg').src = c.img;
  const X = {village: ['v-milk', 'v-farm'], mobile: ['d-mobile', 'x-mobile'], food: ['d-food', 'x-food'], showroom: ['d-showroom', 'x-showroom'], ev: ['d-ev', 'x-ev']};
  const shots = (c.img ? [c.img] : []).concat((X[key] || ['d-' + key]).map(n => '/assets/img/' + n + '.jpg?v=1'));
  $('cShow').className = 'cat-show n' + shots.length;
  $('cShow').innerHTML = shots.map((u, i) => '<figure><img src="' + u + '" alt="' + IF.esc(c.name) + ' businesses on fuel station premises" ' + (i ? 'loading="lazy"' : 'fetchpriority="high"') + ' width="1600" height="900"></figure>').join('');
  $('cCount').textContent = c.count + ' business types and others';
  $('uses').innerHTML = c.uses.map(u => '<a class="use reveal' + (u[5] === 'other' ? ' use-other' : '') + '" href="/format.html?f=' + u[0] + '"><h3>' + IF.esc(u[1]) + '</h3><p>' + IF.esc(u[3]) + '</p><div class="meta"><span>' + IF.esc(u[2]) + '</span>' + (u[5] === 'flame' ? '<span class="tagf">Electric cooking only</span>' : '') + IF.ICON.arrow + '</div></a>').join('');
  $('cGives').innerHTML = c.gives.map(t => '<li>' + IF.esc(t) + '</li>').join('');
  $('others').innerHTML = CATEGORIES.filter(o => o.key !== key).map(o => '<a class="cat-mini" href="/category.html?c=' + o.key + '"><span class="cat-ic">' + IF.ICON[o.icon] + '</span><b>' + o.name + '</b><span>' + o.count + ' types</span></a>').join('');
  const sel = document.querySelector('select[name="format"]'); if (sel) sel.value = c.uses[0][1];
  IF.reveal();
});"""
    write("category.html", head("Business categories — Infinch", "Business categories that fit at fuel stations: logistics, EV, food, retail, offices, personal and vehicle services, health and advertising.") + body + footer("", js))


# ---------------------------------------------------------------- DEALERS
def dealers():
    body = f"""{header('dealers')}
<section class="page-hero"><img class="bgimg" src="/big-3.jpg?v=1218" alt=""><div class="wrap">
  <p class="crumb"><a href="/">Home</a><span>/</span><span>For dealers</span></p>
  <h1>Earn monthly space rent from land your fuel station isn't using</h1>
  <p class="lede">The Infinch team registers your outlet for you: drone and ground photography, area marking and a live listing, for a one-time fee of ₹4,999. Space rent follows your oil company's rate card, and Infinch finds a verified business.</p>
  <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:28px"><a class="btn btn-amber" href="#form">Request registration {ICON['arrow']}</a><a class="btn btn-wa" href="{WA}Hello%20Infinch%2C%20I%20want%20to%20list%20my%20fuel%20station." target="_blank" rel="noopener">{ICON['wa']} WhatsApp</a></div>
</div></section>
<section class="cat-show-sec"><div class="wrap"><div class="gal">
    <figure><img src="/assets/img/g-3.jpg?v=1" alt="City fuel station at sunset with a glass retail building behind" loading="lazy" width="1280" height="720"></figure>
    <figure><img src="/assets/img/g-1.jpg?v=1" alt="Fuel station at sunset with a container cafe, EV charging and a shop on its land" loading="lazy" width="1280" height="720"></figure>
</div></div></section>
<section class="sec"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">How registration works</span><h2>Four steps to a monthly space rent</h2></div><p class="lede">Only the Infinch team registers outlets, so every listing has the same photo quality and checked area.</p></div>
  <ol class="steps">
    <li class="reveal"><h3>Request</h3><p>Send the form with your outlet details. Registration costs ₹4,999, one time.</p></li>
    <li class="reveal"><h3>Site visit</h3><p>The team visits with a drone and camera, measures the offered area and marks it on the photos.</p></li>
    <li class="reveal"><h3>Go live</h3><p>Your outlet appears on the map with its space rent, worked out by policy.</p></li>
    <li class="reveal"><h3>Earn monthly</h3><p>When a verified business books, your share reaches you every billing cycle.</p></li>
  </ol>
</div></section>
<section class="sec band"><div class="wrap values">
  <div class="reveal"><span class="ic">{ICON['rupee']}</span><h3>Policy-based space rent</h3><p>Rates come from your oil company's commercial-space rate card, so nobody haggles.</p></div>
  <div class="reveal"><span class="ic">{ICON['shield']}</span><h3>Safe placement</h3><p>Every business is verified and placed outside the hazardous area, as per the Petroleum Rules, 2002 and PESO norms.</p></div>
  <div class="reveal"><span class="ic">{ICON['grid']}</span><h3>You stay in control</h3><p>You choose which area to offer, and nothing goes live without your confirmation.</p></div>
</div></section>
<section class="sec" id="form" style="scroll-margin-top:80px"><div class="wrap" style="max-width:920px">
  <span class="kicker">Registration ₹4,999, one time</span><h2 style="margin-bottom:12px">Request registration of your fuel station</h2><p class="muted" style="margin-bottom:28px">The team calls you to fix the site visit. The fee is paid at the visit.</p>
  <form class="panel form-grid" data-enquiry data-kind="dealer" novalidate>
    <p style="position:absolute;left:-9999px" aria-hidden="true"><label>Leave empty <input name="website" tabindex="-1" autocomplete="off"></label></p>
    <label class="fld">Dealer name<input name="name" required autocomplete="name"></label>
    <label class="fld">Mobile<input name="phone" type="tel" required autocomplete="tel" inputmode="tel" placeholder="10-digit mobile"></label>
    <label class="fld">Fuel station name<input name="outlet_name" required></label>
    <label class="fld">Oil company<select name="omc"><option>IndianOil (IOCL)</option><option>Bharat Petroleum (BPCL)</option><option>Hindustan Petroleum (HPCL)</option><option>Jio-bp</option><option>Nayara</option><option>Shell</option><option>CNG / city gas</option><option>Other</option></select></label>
    <label class="fld">RO / SAP code<input name="ro_code" inputmode="numeric" placeholder="If you know it"></label>
    <label class="fld">District<input name="city" required></label>
    <label class="fld">Area you can offer (sq ft)<input name="area_sqft" type="number" min="0" inputmode="numeric" placeholder="e.g. 1500"></label>
    <label class="fld">Type of space<select name="space_type"><option>Open land</option><option>Built-up room or shed</option><option>Both</option></select></label>
    <div class="fld full"><span>Already on site</span><div class="checks">
      <label><input type="checkbox" name="facilities" value="Power"> Power</label><label><input type="checkbox" name="facilities" value="Water"> Water</label>
      <label><input type="checkbox" name="facilities" value="Toilet"> Toilet</label><label><input type="checkbox" name="facilities" value="Parking"> Parking</label>
      <label><input type="checkbox" name="facilities" value="EV charger"> EV charger</label><label><input type="checkbox" name="facilities" value="Room for battery swap"> Room for battery swap</label>
    </div></div>
    <label class="fld full">Anything else<textarea name="message"></textarea></label>
    <div class="form-msg" role="status" aria-live="polite"></div>
    <div class="full form-actions"><button class="btn btn-amber" type="submit">Request registration</button><a class="btn btn-wa" href="{WA}Hello%20Infinch%2C%20I%20want%20to%20list%20my%20fuel%20station." target="_blank" rel="noopener">{ICON['wa']} Send on WhatsApp instead</a></div>
  </form>
</div></section>
"""
    write("list-your-space.html", head("List your fuel station — Infinch", "Fuel station dealers: list idle land on Infinch and earn monthly space rent worked out from your oil company's rate card. Zero investment.") + body + footer())


# ---------------------------------------------------------------- ABOUT
def about():
    body = f"""{header('about')}
<section class="page-hero"><img class="bgimg" src="/big-5.jpg?v=1" alt=""><div class="wrap">
  <p class="crumb"><a href="/">Home</a><span>/</span><span>About</span></p>
  <h1>Built by people who run fuel networks</h1>
  <p class="lede">India has more than 1.3 lakh fuel outlets on its highways and town roads. Most have open land that earns nothing. Infinch turns that land into ready business locations.</p>
</div></section>
<section class="sec"><div class="wrap f-grid">
  <div class="f-img reveal"><img src="/zone-1.jpg?v=1218" alt="Dark store with delivery riders beside a fuel station" loading="lazy"></div>
  <div>
    <span class="kicker">The name</span>
    <h2>Infinity and the finch</h2>
    <p class="lede" style="margin-top:18px">In 1835 Charles Darwin found that finches on the Galápagos had adapted to every island they lived on. One idle plot at a fuel station can adapt the same way: a dark store in one town, a swap station on a highway, a parcel point in a village. Infinite reach, infinite adaptability.</p>
  </div>
</div></section>
<section class="sec band"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">What we stand for</span><h2>How Infinch works</h2></div></div>
  <div class="values">
    <div class="reveal"><span class="ic">{ICON['rupee']}</span><h3>Fair, fixed space rent</h3><p>Space rent at every outlet follows the oil company's commercial-space rate card. Businesses see the final rate; nobody negotiates in the dark.</p></div>
    <div class="reveal"><span class="ic">{ICON['shield']}</span><h3>Verified outlets</h3><p>Areas and photos are checked before a listing goes live, and photos are approved one by one.</p></div>
    <div class="reveal"><span class="ic">{ICON['grid']}</span><h3>Zero capex for dealers</h3><p>Dealers invest nothing. Businesses bring their setup; Infinch handles discovery, terms and billing.</p></div>
  </div>
</div></section>
<section class="sec"><div class="wrap f-grid">
  <div>
    <span class="kicker">Reach us</span>
    <h2>Infinch office</h2>
    <ul class="lines">
      <li><span class="ic">{ICON['pin']}</span><div><span>Office</span><b>{ADDRESS}</b></div></li>
      <li><span class="ic">{ICON['mail']}</span><div><span>Email</span><b><a href="mailto:{EMAIL}">{EMAIL}</a></b></div></li>
      <li><span class="ic">{ICON['phone']}</span><div><span>Phone and WhatsApp</span><b><a href="tel:{PHONE}">{PHONE_TXT}</a></b></div></li>
    </ul>
  </div>
  <div>
    <span class="kicker">Policies</span>
    <h2>How we deal with you</h2>
    <p class="lede" style="margin-top:18px">Infinch is an independent platform. It is not an oil company and does not own the outlets listed. Every rule that applies to you is written down and open to read before you pay.</p>
    <div class="actions" style="margin-top:22px;flex-wrap:wrap"><a class="btn btn-ghost btn-sm" href="/terms.html">Terms and conditions</a><a class="btn btn-ghost btn-sm" href="/privacy.html">Privacy policy</a><a class="btn btn-ghost btn-sm" href="/data-protection.html">Data protection</a><a class="btn btn-ghost btn-sm" href="/refund.html">Refund and cancellation</a></div>
  </div>
</div></section>
<section class="sec"><div class="wrap"><div class="cta-band reveal"><img src="/hero-2.jpg?v=1218" alt="" loading="lazy">
  <h2>Start with one outlet. Grow to a hundred.</h2><p class="lede">Sonipat and Panipat are live. More districts open as dealers join.</p>
  <div class="actions"><a class="btn btn-amber" href="/spaces.html">Find space {ICON['arrow']}</a><a class="btn btn-ghost" href="/list-your-space.html">List your fuel station</a></div>
</div></div></section>
"""
    write("about.html", head("About Infinch — Business space at fuel stations", "Infinch turns idle land at India's fuel stations into ready business locations, with space rent fixed by oil company policy.") + body + footer())


# ---------------------------------------------------------------- CONTACT
def contact():
    body = f"""{header('contact')}
<section class="page-hero"><img class="bgimg" src="/zone-2.jpg?v=1218" alt=""><div class="wrap">
  <p class="crumb"><a href="/">Home</a><span>/</span><span>Contact</span></p>
  <h1>Talk to the Infinch team</h1>
  <p class="lede">Ask about a space, a city or a partnership. The team replies within one working day.</p>
</div></section>
<section class="sec"><div class="wrap contact-grid">
  <div>
    <ul class="lines" style="margin-top:0">
      <li><span class="ic">{ICON['phone']}</span><div><span>Phone</span><b><a href="tel:{PHONE}">{PHONE_TXT}</a></b></div></li>
      <li><span class="ic">{ICON['wa']}</span><div><span>WhatsApp</span><b><a href="{WA}Hello%20Infinch" target="_blank" rel="noopener">Chat on WhatsApp</a></b></div></li>
      <li><span class="ic">{ICON['mail']}</span><div><span>Email</span><b><a href="mailto:{EMAIL}">{EMAIL}</a></b></div></li>
      <li><span class="ic">{ICON['pin']}</span><div><span>Office</span><b>{ADDRESS}</b></div></li>
    </ul>
  </div>
  {enquiry_form()}
</div></section>
"""
    write("contact.html", head("Contact Infinch", "Contact Infinch for business space at fuel stations: phone, WhatsApp, email and enquiry form.") + body + footer())


# ---------------------------------------------------------------- LEGAL
def legal(fname, title_txt, intro, sections):
    import re as _re
    s = "".join(f'<h2 id="{_re.sub(r"[^a-z]+", "-", h.split(". ", 1)[-1].lower()).strip("-").split("-")[0]}">{h}</h2>' + "".join(p if p.startswith("<") else f"<p>{p}</p>" for p in ps) for h, ps in sections)
    body = f"""{header('')}
<section class="page-hero legal-hero"><div class="wrap"><p class="crumb"><a href="/">Home</a><span>/</span><span>{title_txt}</span></p><h1>{title_txt}</h1><p class="lede">{intro}</p></div></section>
<section class="sec legal-sec"><div class="wrap"><div class="prose">{s}<p class="muted" style="margin-top:40px">Last updated: December 2026. Questions: <a class="link" href="mailto:{EMAIL}">{EMAIL}</a></p></div></div></section>
"""
    write(fname, head(f"{title_txt} — Infinch", intro) + body + footer())


def legal_pages():
    legal("terms.html", "Terms and conditions", "The terms for using infinch.com, joining a plan, bidding for and booking space at a fuel station.", [
        ("1. About these terms", ["These terms apply to everyone who uses infinch.com: visitors, businesses looking for space (\"members\"), and fuel station dealers who list space (\"dealers\"). By using the site, sending an enquiry, joining a plan, placing a bid or paying a booking fee, you accept these terms.", "\"Space\" means the open land or covered area at a fuel retail outlet that is offered on Infinch. \"Space rent\" means the monthly amount payable for using that space. \"Space agreement\" means the written agreement under which a business uses the space."]),
        ("2. What Infinch is", ["Infinch is an independent platform that lists commercial space at fuel retail outlets and connects businesses with that space. Infinch is not an oil company and does not own the outlets listed. Each outlet stays under the control of its oil company and dealer."]),
        ("3. Membership plans", ["Infinch offers three plans: Basic (free), Pro (₹999) and Prime (₹1,999). Pro and Prime are a one-time fee, valid for one year from activation. The features of each plan are listed on the Plans page.", "Every plan can search by district, business type and pin code. Basic opens up to 5 outlets in full and shows two photos of each. Pro opens up to 50 outlets, with the road, entry and exit and facility photos and the due dates of occupied spaces. Prime opens every outlet, with drone photos, Call RO Dealer, and the queue and quote for upcoming spaces. An outlet counts once, however often it is opened during the year.", "Sign-in with email or Google is needed to use plan features. You must give true details and keep your sign-in private. One account is for one person or one business. Plan fees are not refunded once the plan is active."]),
        ("4. Listings and space rent", ["Area, space rent and other figures shown follow the respective oil company's commercial-space policy. Final figures are those written in the NFR Rent Agreement.", "Space rent is shown excluding GST and other taxes, which are payable in addition.", "Photos, maps, due dates and other data are shown as received from field checks. Infinch updates them regularly but does not guarantee that every detail is current."]),
        ("5. Booking and acceptance", ["To book, you fill the booking form, print the proposal letter on your letterhead, sign it, and upload it with your PAN, Aadhaar and signature. You then pay half a month's space rent, the booking fee of ₹999 and the platform fee.", "Infinch sends your proposal to the oil company at once. The oil company accepts or declines within 2 working days; Saturdays, Sundays and holidays are not counted.", "If the oil company declines, everything you paid is refunded except the ₹999 booking fee.", "The date of acceptance is your start date. The space is yours from that day, and every date in the agreement, every due date and every late fee counts from it."]),
        ("6. Payments, advance and platform fee", ["Within 5 days of acceptance you pay the balance 2½ months of space rent. With the half month paid at booking, this makes 3 months: the first month's space rent and 2 months' advance. If the balance is not paid within 5 days, the booking is cancelled and the half month paid at booking is forfeited.", "From the second month, space rent is due on the same date each month as the acceptance date. Where a month has no such date, it is due on the last day of that month. You have 5 days from the due date to pay without a late fee.", "The 2 months' advance stays with Infinch for the whole term and is adjusted against the last 2 months of occupation.", "A platform fee of 5% is added to every space-rent payment and goes to Infinch. The booking fee is ₹999, one time per booking.", "Infinch remits the space rent to the oil company within one working day of receiving it, and no later than the third working day after acceptance for the first payment.", "Payments are made only through the payment link or account shared by Infinch. Never pay a dealer or any person in cash on Infinch's behalf."]),
        ("7. Late payment, default and termination", ["After the 5 free days, a late fee of 1% of the amount due is added for each day, up to 25% (25 days).", "If the next month's rent falls due while a month is unpaid, it is added to the amount due. After its own 5 free days, the late fee of 1% a day runs on the full amount due, again up to 25%.", "If rent remains unpaid into the third month, the agreement ends automatically, and the space must be vacated within that month. A business that wants to stay must first pay the full amount due, with late fees.", "Amounts still due after the agreement ends remain payable. Infinch may refuse further bookings in the same name or PAN until they are paid.", "Non-payment is not notice. Notice must be given in writing."]),
        ("8. Worked example", ["Space rent ₹20,000 a month. The business books on 29 December and the oil company accepts on 31 December.",
            '<div class="tbl-wrap"><table class="compare"><thead><tr><th>Date</th><th>What happens</th><th>Amount</th></tr></thead><tbody>'
            '<tr><td>29 Dec</td><td>Booking: half month ₹10,000 + booking fee ₹999 + platform fee ₹500</td><td>₹11,499</td></tr>'
            '<tr><td>31 Dec</td><td>Oil company accepts. The space is yours from today.</td><td></td></tr>'
            '<tr><td>By 5 Jan</td><td>Balance 2½ months ₹50,000 + platform fee ₹2,500 (first month and 2 months advance)</td><td>₹52,500</td></tr>'
            '<tr><td>31 Jan, pay by 5 Feb</td><td>Second month: space rent + platform fee</td><td>₹21,000</td></tr>'
            '<tr><td>6 Feb</td><td>If unpaid: late fee 1% of ₹20,000</td><td>+ ₹200</td></tr>'
            '<tr><td>2 Mar</td><td>If still unpaid: late fee reaches the 25% cap</td><td>+ ₹5,000</td></tr>'
            '<tr><td>28 Feb, pay by 5 Mar</td><td>Third month falls due (February has no 31st); it is added to the amount due, and the late fee then runs on the full amount</td><td>₹20,000 + ₹1,000</td></tr>'
            '<tr><td>31 Mar</td><td>If the account is still unpaid: the agreement ends and the space is vacated within the month, unless the full amount is paid</td><td></td></tr>'
            '</tbody></table></div>',
            "Platform fee is shown on space rent only; GST applies in addition as per law."]),
        ("9. NFR Rent Agreement", ["The tenancy is between the oil company and the business, in the name on the PAN or the company's records. Infinch signs only as the facilitator that introduced the parties; it is not a party to the tenancy.", "The agreement runs for 11 months 29 days and renews by mutual consent. The space rent rises by 10% at each renewal.", "The first 3 months are a lock-in period. After that, the business may leave by giving 2 months' written notice; the 2 months' advance covers those months.", "The agreement is signed electronically by the business, the oil company's authorised signatory and Infinch, and a copy goes to all three by email.", "A party that needs a stamped copy may print the agreement on stamp paper of the value required in the state where the outlet is located and have it signed at the oil company's office. A term longer than 11 months 29 days needs registration with the Sub-Registrar, arranged and paid for by the business.", "The oil company's own terms for non-fuel-retail space form part of the agreement and prevail over any conflicting term."]),
        ("10. Queue, quote and bidding", ["Prime members may join the queue for a space that is about to fall free. The queue is first come, first served.", "A Prime member may also quote a monthly space rent for such a space. If no other quote arrives before the quote window closes, the quote goes forward to the oil company automatically for consideration.", "Where a space is marked for bidding, the highest valid bid at closing wins, subject to verification and the oil company's approval. A bid is binding, and the winner books within 48 hours of the result or the space may go to the next bidder."]),
        ("11. Permitted use and safety", ["You may run only the business stated in your booking and NFR Rent Agreement. Any change needs fresh written approval.", "Every business must follow the Petroleum Rules, 2002, the norms of the Petroleum and Explosives Safety Organisation (PESO), the oil company's safety rules, and all local laws and licences that apply to the business.", "No open flame, smoking, welding or heat sources inside the hazardous area around dispensers, tank fill points and vents.", "Food businesses (restaurants, dhabas, cloud kitchens and similar) cook on electric appliances only: induction plates, electric griddles and tandoors, microwave ovens, air fryers and electric fryers. LPG, PNG, coal, wood and any open flame are not allowed anywhere on the premises.", "No storage of petroleum products, gas cylinders, fireworks, chemicals or other hazardous goods without written approval.", "Tank fill points, the decantation area, tanker movement, fire-safety equipment and emergency exits must stay clear at all times.", "Infinch or the oil company may stop any activity that breaks these rules, without notice where safety requires it."]),
        ("12. Structures, power and fit-out", ["Only removable structures such as portacabins, containers and kiosks are allowed, with prior approval of their size and position. No permanent construction, digging or change to the outlet is allowed.", "Electrical connections are made only by a licensed electrician through a separate meter or sub-meter approved by the dealer. Electricity, water and other running charges are paid by the business unless the NFR Rent Agreement says otherwise.", "At the end of the agreement, the business removes its structure and returns the space in the condition it was given."]),
        ("13. Dealers", ["Only the Infinch team registers outlets. Registration costs ₹4,999, one time, and covers the site visit, drone and ground photography, area marking and the listing.", "Dealers offer only space they are entitled to offer under their oil company's policy.", "A dealer's phone number is shown only to Prime members, and only if the dealer agrees to it."]),
        ("14. Use of the site", ["Do not give false information, place bids you do not mean to honour, copy or scrape listings, or use the site to contact dealers or members directly to avoid Infinch. Infinch may remove listings, enquiries, bids or accounts that break these terms."]),
        ("15. Content and brand", ["The Infinch name, logo, site design, photos and data belong to Infinch or its partners. You may not reuse them without written permission. Oil company names and marks belong to their owners and are used only to identify outlets."]),
        ("16. Liability", ["Infinch connects businesses with space and supports the paperwork. Each business is responsible for its own goods, staff, customers, licences and insurance at the outlet.", "To the extent the law allows, Infinch is not liable for indirect losses or loss of business, and its total liability for any claim is limited to the fees you paid to Infinch in the three months before the claim."]),
        ("17. Suspension and ending", ["Infinch may suspend an account, plan or booking for a breach of these terms. You may close your account at any time; fees already paid for a running Pro period are not refunded."]),
        ("18. Changes to these terms", ["Infinch may update these terms. The date below shows the latest version. Changes that affect a running booking or NFR Rent Agreement apply only with your consent."]),
        ("19. Forecourt promotion", ["Any business, brand or agency may book the forecourt of a listed outlet for a promotion such as product display and sampling, a brand stall, a vehicle display or sign-ups, for one day or more. One booking covers up to 31 days; the first day must be at least 3 days after the booking.",
            "The promotion fee is charged per day: ₹10,000 a day at outlets in cities and towns, and ₹20,000 a day at outlets in Delhi, Mumbai, Bengaluru and Chennai, excluding GST. Infinch may revise these rates as agreed with the oil company; the rate shown when you book applies to that booking. A ₹999 booking fee and a 5% platform fee on the promotion fee are added.",
            "At booking you fill the promotion form, print the proposal letter on your letterhead, sign it, upload it with your PAN, Aadhaar and signature, and pay half of the promotion fee and platform fee, plus the ₹999 booking fee. Infinch sends the proposal to the oil company, which approves or declines within 2 working days. After approval, the other half is paid within 2 days and before the first day; if it is not paid by then, the booking is cancelled under the refund policy. The promotion runs only after approval and full payment. If it is declined, everything is refunded except the ₹999 booking fee.",
            "The setup is placed only on the spot marked by the dealer and the oil company, only during the hours booked, and is removed with the area left clean at the end of each day. Dispensers, driveways, tank fill points, the decantation area, tanker movement, fire equipment, air and water points and exits stay clear. No open flame, smoking, cooking with gas, generators, fireworks or heat sources; electricity only through the outlet's approved point, if offered.",
            "No promotion of other oil companies' fuels or lubricants, and no political, religious, unlawful or misleading material. The business is responsible for its staff and for any damage its setup or staff cause. Infinch, the dealer or the oil company may stop a promotion that breaks these terms or pause it in an emergency.",
            '<a class="link" href="/refund.html#forecourt">Cancellation and refunds for promotions</a>']),
        ("20. Other payment plans", ["Besides the standard booking, a space may be booked on one of two other plans, chosen on the booking form.",
            "<b>Book for ₹1, first month free.</b> You pay only a booking price for the area you need: ₹1 up to 100 sq ft, ₹449 up to 500 sq ft, ₹899 up to 1,000 sq ft, and ₹899 for each further 1,000 sq ft or part of it. The booking price counts toward the platform fee. If the oil company declines, it is refunded, less transaction charges. No rent is charged for the first month. Within 5 days of the oil company's acceptance you must start work on the site and pay the rent of the last 2 months of your stay with the 5% platform fee, less the booking price already paid; nothing is then payable in those two months. If either is not done within 5 days, the booking is cancelled and the booking price is forfeited to Infinch.",
            "<b>Quote your own rent.</b> You offer a monthly space rent and pay a ₹999 platform quote fee. The fee is the cost of the negotiation: it is never refunded and is not adjusted against any later payment. The oil company may accept, decline or make a counter-offer within the 2 working days after the day the offer is sent, and you have the 2 working days after the day a counter-offer reaches you to reply. You may make two offers in all; a further offer is possible only if Infinch allows it. If either side does not reply in time, or no rent is agreed, the offer lapses and is null and void. On acceptance, the first month's rent and 2 months' advance at the agreed rate, with the 5% platform fee, are paid within 5 days; if not, the booking is cancelled.",
            "<b>Refunds.</b> Wherever a refund is due under these terms or the refund policy, it is paid less the payment gateway's or bank's transaction charges.",
            "<b>How days are counted.</b> Working days leave out Saturdays, Sundays and the gazetted holidays of the central government and of the state where the outlet stands. A period of working days starts on the working day after the day the offer, counter-offer or proposal is sent. The 5 days after acceptance are 5 straight calendar days, holidays included. Infinch may, for good reason, allow either side one more working day.",
            "All other terms, including monthly rent dates, late fees, lock-in, notice, the term of the NFR Rent Agreement and the safety conditions, apply to every plan."]),
        ("21. Law and disputes", ["These terms are governed by the laws of India. Disputes are first raised with Infinch at the contact below; if unresolved, the courts at Ghaziabad, Uttar Pradesh have jurisdiction."]),
    ])
    legal("privacy.html", "Privacy policy", "What personal data Infinch collects, why, who sees it, how long it is kept and the rights you have over it.", [
        ("1. Who we are", [f"Infinch runs infinch.com, a platform that lists commercial space at fuel retail outlets and helps businesses book it. In this policy \"Infinch\", \"we\" and \"us\" mean the Infinch team, and \"you\" means anyone who visits the site, sends an enquiry, books a space or registers an outlet.", f"Address: {ADDRESS}. Email: {EMAIL}. Phone: {PHONE_TXT}.", "This policy follows the Digital Personal Data Protection Act, 2023 and the Information Technology Act, 2000 and the rules made under them."]),
        ("2. Data we collect", ["<b>When you send an enquiry:</b> your name, mobile number, email, company, business type, city, the space you need and your message, and the page you sent it from.", "<b>When you book a space:</b> the name and type of the booking entity, PAN, GSTIN if any, address, the business you will run, and the documents you upload: the signed proposal letter, PAN, Aadhaar and signature. You may upload a masked Aadhaar that shows only the last four digits.", "<b>When a dealer registers an outlet:</b> dealer and outlet name, oil company, outlet code, the area offered, photos of the site and the location recorded with each photo.", "<b>Automatically:</b> our hosting providers keep standard technical logs such as IP address, browser type and time of visit, to keep the site secure and running. If you use \"Near me\", your device's location is used on your device to sort outlets and is not stored by us.", "We do not use advertising trackers and we do not buy personal data from anyone."]),
        ("3. Why we use it", ["To reply to your enquiry and match you with outlets.", "To process a booking: verify the business, send the proposal to the oil company for acceptance, prepare the NFR Rent Agreement, raise and track space-rent dues, and issue invoices and refunds.", "To register and list a dealer's outlet.", "To meet legal, tax and accounting duties and to prevent fraud and misuse of the site.", "We use your data only for these purposes. We do not sell or rent it, and we do not use it for third-party marketing."]),
        ("4. Consent", ["We process your data with the consent you give when you submit a form or upload a document, and for the legitimate uses the law allows, such as meeting a legal duty. You may withdraw consent at any time by writing to us. If you withdraw consent for data that a running booking or agreement needs, we may not be able to continue that booking; data that the law requires us to keep is retained for that period."]),
        ("5. Who we share it with", ["<b>The oil company and the outlet's dealer:</b> the details and documents of a booking, so that the oil company can accept or decline it and sign the agreement.", "<b>Service providers that run the site for us:</b> secure database and file storage, website hosting, email delivery of enquiries to our team, map tiles and, when online payment is enabled, the payment gateway. They process data only on our instructions. Some of them may process data on servers outside India.", "<b>Authorities:</b> when a law, court order or government agency requires it.", "Nobody else. A dealer's personal phone number is never published; it is shown to a Prime member only where that dealer has agreed."]),
        ("6. Payments", ["Online payments are handled by the payment gateway on its own secure page. Card numbers, UPI PINs, net-banking passwords and CVV never reach Infinch's site or database. We receive only the payment reference, amount and status.", "Infinch never asks for an OTP, PIN or password by phone, WhatsApp or email."]),
        ("7. How we protect it", ["The whole site runs on HTTPS. Booking documents are kept in a private store that the public cannot open or list. Database rules allow only the authorised Infinch team to read enquiries, bookings and documents. Access is limited to people who need it for their work.", "No system is perfectly secure. If a breach affects your personal data, we will inform you and the Data Protection Board of India as the law requires.", '<a class="link" href="/data-protection.html">Read how your data is protected</a>']),
        ("8. How long we keep it", ["Enquiries that do not lead to a booking: up to 24 months, then deleted.", "Booking, agreement, invoice and payment records: for the term of the agreement and afterwards for as long as tax and accounting laws require.", "Documents of a booking the oil company declines, or that is cancelled before an agreement: deleted within 90 days after refunds are settled, unless a dispute is open.", "Dealer and outlet records: for as long as the outlet is listed, and afterwards as the law requires."]),
        ("9. Your rights", ["You may ask us to: tell you what personal data we hold about you and how it is used; correct or update it; erase it where the law does not require us to keep it; withdraw your consent; and name another person to exercise these rights if you die or become unable to act.", f"Write to {EMAIL} from your registered email or mobile. We may ask for proof that the request is yours. We acknowledge every request within 7 working days and complete valid requests within 30 days."]),
        ("10. Cookies and storage on your device", ["Infinch does not set advertising cookies. Your browser stores a few items on your own device so the site works: your language choice, a draft of a booking you have started, and a cached copy of pages for faster loading. You can clear them from your browser settings at any time."]),
        ("11. Children", ["The site is meant for businesses and adults. We do not knowingly collect data from anyone under 18. If you believe a child has sent us data, write to us and we will delete it."]),
        ("12. Changes to this policy", ["We may update this policy as the service or the law changes. The date at the bottom shows the latest version. A change that affects how we use data you have already given applies only after we tell you."]),
        ("13. Grievance officer", [f"For any question or complaint about your personal data, write to the Grievance Officer, Infinch, {ADDRESS}. Email: {EMAIL}. Phone: {PHONE_TXT}, Monday to Saturday, 10 am to 6 pm.", "If you are not satisfied with our reply, you may complain to the Data Protection Board of India."]),
    ])
    legal("data-protection.html", "Data protection", "How Infinch stores, guards and deletes the personal data and documents you share.", [
        ("Where your data is kept", ["Enquiries, bookings and dues are kept in a managed cloud database. Uploaded documents are kept in a separate private file store. Neither can be opened by the public or found through a search engine."]),
        ("Who can open it", ["Only the authorised Infinch team, after signing in. Every table in the database is locked by row-level rules, so a visitor or another customer cannot read your enquiry, booking or documents.", "The oil company and the outlet's dealer see only the bookings and documents of their own outlet."]),
        ("Your documents", ["PAN, Aadhaar, the signed proposal letter and your signature are used for one purpose: verifying the business and preparing the NFR Rent Agreement with the oil company. They are not used for anything else and are not shared with other businesses.", "You may mask the first eight digits of your Aadhaar number before uploading."]),
        ("Payments and card safety", ["Payments are taken only on the payment gateway's own page. Infinch never sees or stores a card number, CVV, UPI PIN or net-banking password.", "The amount you pay is worked out on the server from the outlet's space rent, not from anything typed in your browser, and a booking is marked paid only after the gateway confirms the payment to our server.", "Pay only through the payment link or account shared by Infinch. Never pay a dealer or any person in cash on Infinch's behalf, and never share an OTP with anyone who claims to be from Infinch."]),
        ("What we never do", ["Sell or rent your data.", "Publish a dealer's or a customer's personal phone number.", "Use your documents for marketing.", "Ask for passwords, PINs or OTPs."]),
        ("If something goes wrong", ["If we learn of a breach that affects your personal data, we will tell you what happened, what data was involved and what to do, and we will report it to the Data Protection Board of India as the law requires."]),
        ("Deleting your data", [f"Write to {EMAIL} to have your data erased. We delete what the law does not require us to keep and confirm to you when it is done. Records that tax and accounting laws require are kept for that period and then deleted."]),
        ("Report a security problem", [f"If you find a security problem on infinch.com, write to {EMAIL} with the details. Please do not open or copy anyone else's data while testing."]),
    ])
    legal("refund.html", "Refund and cancellation", "When a booking can be cancelled, what is refunded and how long a refund takes.", [
        ("Transaction charges", ["Wherever a refund is due under this policy, it is paid less the payment gateway's or bank's transaction charges on the original payment and on the refund."]),
        ("Other payment plans", ["<b>Book for ₹1, first month free.</b> If the oil company declines, the booking price is refunded. If it accepts and you do not pay and start work within 5 days, the booking price is forfeited. If you go ahead, it is adjusted against the amount due.",
            "<b>Quote your own rent.</b> The ₹999 platform quote fee is the cost of the negotiation. It is not refunded and not adjusted, whether the offer is accepted, declined or lapses."]),
        ("Booking fee", ["The booking fee of ₹999 pays for verifying your documents and sending your proposal to the oil company. It is not refundable once the booking is submitted."]),
        ("If the oil company declines", ["The oil company accepts or declines within 2 working days. If it declines, everything you paid at booking is refunded except the ₹999 booking fee: the half month's space rent and the platform fee paid on it."]),
        ("If you do not pay the balance", ["After acceptance, the balance of 2½ months' space rent is payable within 5 days. If it is not paid in that time, the booking is cancelled and the half month's space rent paid at booking is forfeited."]),
        ("Leaving after you have started", ["The first 3 months are a lock-in period. After that you may leave by giving 2 months' written notice. The 2 months' advance held by Infinch is adjusted against those last 2 months; it is not paid out in cash.", "Space rent and platform fee for months already used are not refundable."]),
        ("Termination for non-payment", ["If the agreement ends because space rent stays unpaid, the advance is first adjusted against the unpaid space rent and late fees. Any balance left after that is refunded."]),
        ("Plans", ["Pro and Prime are a one-time fee for one year. The fee is not refunded once the plan is active. If a plan could not be activated for a reason on Infinch's side, the fee is refunded in full."]),
        ("Forecourt promotion", ["If the oil company declines a promotion, everything paid is refunded except the ₹999 booking fee.",
            "At booking you pay half: half of the promotion fee and platform fee, plus the ₹999 booking fee. The other half is paid after approval.",
            "You may cancel before the oil company approves: everything is refunded except the ₹999 booking fee. After approval the dates are held for you, and a cancellation made at least 3 days before the first day costs 25% of the total promotion fee (half of the half paid at booking) plus the ₹999 booking fee; everything else paid is refunded. If the other half is not paid within 2 days of approval, or by the first day, the booking is cancelled on the same terms. Within 3 days of the first day, no refund.",
            "You may move the dates once, free of charge, if you ask at least 3 days before the first day and the new dates are approved by the oil company.",
            "If the oil company or the dealer stops or pauses a promotion for a reason not caused by you, such as an emergency or a safety order, the unused days are moved to new dates or refunded, as you choose. If a promotion is stopped because the conditions were broken, there is no refund for the remaining days."]),
        ("Dealer registration", ["The ₹4,999 registration fee is paid at the site visit and covers the visit, photography and listing. It is not refundable after the visit. If the team could not carry out the visit, it is refunded in full."]),
        ("Wrong or double payment", [f"If you were charged twice or paid a wrong amount, write to {EMAIL} with the payment reference. The excess is refunded after we check it with the payment gateway."]),
        ("How refunds are paid", ["Refunds go back to the original payment method: the same card, UPI ID or bank account. We start a refund within 7 working days of the event that makes it due; your bank may take a few more working days to show it.", "Late fees waived by Infinch are removed from the amount due and are not paid out."]),
        ("How to cancel or ask for a refund", [f"Write to {EMAIL} or call {PHONE_TXT} with your booking reference (for example INF-381989-AB12C). Requests are answered within 2 working days."]),
    ])



# ---------------------------------------------------------------- PLANS
def plans():
    rows = [
        ("Search by district, business type and pin code", "Yes", "Yes", "Yes"),
        ("Outlets you can open in full (photos and details)", "5", "Up to 50", "Unlimited"),
        ("Photos of each outlet", "2: offered space and pump front", "Offered space, road, entry and exit, facilities", "All, including drone photos"),
        ("Book a space", "Yes", "Yes", "Yes"),
        ("Due dates: when each occupied space falls free", "—", "Yes", "Yes"),
        ("Call RO Dealer", "—", "—", "Yes"),
        ("Queue and quote for upcoming spaces", "—", "—", "Yes"),
    ]
    def cell(v):
        return '<td class="no">—</td>' if v == "—" else f"<td>{v}</td>"
    table = "".join(f"<tr><th scope=\"row\">{r[0]}</th>{cell(r[1])}{cell(r[2])}{cell(r[3])}</tr>" for r in rows)
    body = f"""{header('plans')}
<section class="page-hero"><img class="bgimg" src="/big-4.jpg?v=1218" alt=""><div class="wrap">
  <p class="crumb"><a href="/">Home</a><span>/</span><span>Plans</span></p>
  <span class="kicker">Membership</span>
  <h1>Basic is free. Pro and Prime show more.</h1>
  <p class="lede">Every plan lets you search anywhere and book space. Basic opens 5 outlets in full; Pro opens up to 50 and adds full photos and due dates. Prime adds drone photos, a direct line to the RO dealer and a place in the queue for spaces about to fall free. Pro and Prime are a one-time fee, valid for one year.</p>
</div></section>
<section class="sec"><div class="wrap">
  <div class="plans three">
    <article class="plan"><h2>Basic</h2><p class="plan-price">Free</p><p class="muted">Look around and book a space.</p><a class="btn btn-ghost" href="/spaces.html">Find space</a></article>
    <article class="plan pro"><h2>Pro</h2><p class="plan-price">₹999 <small>for 1 year</small></p><p class="muted">For a business choosing between a few towns.</p><a class="btn btn-amber" href="#waitlist" data-plan="Pro plan (₹999)">Join Pro</a></article>
    <article class="plan prime"><span class="plan-tag">Most complete</span><h2>Prime</h2><p class="plan-price">₹1,999 <small>for 1 year</small></p><p class="muted">For chains and fleets opening many locations.</p><a class="btn btn-amber" href="#waitlist" data-plan="Prime plan (₹1,999)">Join Prime</a></article>
  </div>
  <div class="tbl-wrap"><table class="compare"><thead><tr><th></th><th>Basic</th><th>Pro</th><th>Prime</th></tr></thead><tbody>{table}</tbody></table></div>
  <p class="muted" style="margin-top:20px">Booking any space carries a ₹999 booking fee, and a 5% platform fee applies on every space-rent payment. Sign-in with email or Google is coming soon; plans activate with it.</p>
</div></section>
<section class="sec band"><div class="wrap two">
  <div><h2>Queue and quote</h2><ol class="steps-list">
    <li>Prime members join the queue for a space that is about to fall free, such as one whose agreement ends next year.</li>
    <li>The queue is first come, first served: the first member in line gets the first offer.</li>
    <li>A member may also quote a monthly space rent. If no other quote arrives before the quote window closes, the quote goes forward to the oil company automatically.</li>
    <li>Spaces marked for bidding go to the highest valid bid instead.</li>
  </ol></div>
  <div><h2>Call RO Dealer</h2><p class="lede" style="margin-top:16px">Prime members can call the dealer of an outlet directly to ask about the site. Numbers are shown only for dealers who agree to it.</p><p style="margin-top:16px"><a class="link" href="/terms.html">Read the full terms</a></p></div>
</div></section>
<section class="sec" id="waitlist" style="scroll-margin-top:110px"><div class="wrap contact-grid">
  <div><span class="kicker">Get Pro or Prime first</span><h2>Join before sign-in opens</h2><p class="lede" style="margin-top:16px">Tell us the plan you want. The team calls you to activate it as soon as sign-in opens.</p></div>
  {enquiry_form()}
</div></section>
"""
    js = """
document.addEventListener('DOMContentLoaded', () => {
  const sel = document.querySelector('select[name="format"]');
  const add = t => { const o = document.createElement('option'); o.textContent = t; sel.prepend(o); };
  if (sel) { add('Basic plan (free)'); add('Prime plan (₹1,999)'); add('Pro plan (₹999)'); sel.value = 'Prime plan (₹1,999)'; }
  document.querySelectorAll('[data-plan]').forEach(a => a.addEventListener('click', () => { if (sel) sel.value = a.dataset.plan; }));
});"""
    write("plans.html", head("Plans — Infinch", "Basic (free), Pro (₹999) and Prime (₹1,999) membership on Infinch: outlets you can open, photos, due dates, Call RO Dealer, queue and quote.") + body + footer("", js))




# ---------------------------------------------------------------- READY STRUCTURES (partner)
PARTNERS = [{
    "key": "metastar", "name": "Metastar Infra Pvt. Ltd.", "contact": "Ashish Sharma", "phone": "+91 81990 99994", "tel": "+918199099994",
    "website": "https://metastarindia.com", "site_label": "metastarindia.com",
    "about": "Maker of portable and prefabricated structures: container shops and offices, ACP and PUF-panel portacabins, booths, kiosks and bunk houses.",
    "works": [{
        "title": "Convenience store container", "where": "Uma Shankar, IOCL retail outlet, Panipat",
        "text": "A glass-fronted container store with lit signage, shelving, air conditioning and a cash counter, built and installed on open land at a working fuel station.",
        "photos": [("/assets/img/partners/metastar-front.jpg", "Store front with lit signage"), ("/assets/img/partners/metastar-inside-1.jpg", "Shelving with products"),
                   ("/assets/img/partners/metastar-inside-2.jpg", "Wall shelving inside the container"), ("/assets/img/partners/metastar-side.jpg", "Side view on the forecourt")],
    }],
}]


def structures():
    from urllib.parse import quote as _q
    pt = PARTNERS[0]
    works = ""
    for w in pt["works"]:
        g = "".join('<button class="wk-ph" type="button" data-i="%d"><img src="%s" alt="%s" loading="lazy"></button>' % (i, src, html.escape(cap)) for i, (src, cap) in enumerate(w["photos"]))
        works += ('<article class="work"><div class="wk-gal">' + g + '</div><div class="wk-txt"><span class="kicker">Work done</span><h3>' + w["title"]
                  + '</h3><p class="where">' + ICON['pin'] + ' ' + w["where"] + '</p><p>' + w["text"] + '</p></div></article>')
    wa = "https://wa.me/" + pt["tel"].lstrip("+") + "?text=" + _q("Hello, I found you on Infinch (infinch.com). I need a container / portacabin for a space at a fuel station.")
    site = pt["website"] + "/?ref=infinch"
    body = f"""{header('')}
<section class="page-hero"><img class="bgimg" src="/assets/img/partners/metastar-front.jpg" alt=""><div class="wrap">
  <p class="crumb"><a href="/">Home</a><span>/</span><span>Ready structures</span></p>
  <span class="kicker">Closed space</span>
  <h1>The open space is yours. Put up the shop you need.</h1>
  <p class="lede">Infinch gives you open land at the fuel station. For a closed shop, office or store room, you have two ways to build on it.</p>
</div></section>
<section class="sec"><div class="wrap">
  <div class="ways">
    <article class="way"><span class="cat-ic">{ICON['brief']}</span><h2>Build it your way</h2><p>Bring your own portacabin, container or kiosk, designed as you like, as long as it follows the oil company's rules:</p>
      <ul class="ticks"><li>Removable structure only, no permanent construction or digging</li><li>Size and position approved before it is placed</li><li>Fire-safe materials; electric appliances only, no LPG or open flame</li><li>Clear of tank fill points, vents, tanker movement and exits</li></ul></article>
    <article class="way pick"><span class="cat-ic">{ICON['box']}</span><h2>Get a ready structure</h2><p>Order a container or portacabin from our structure partner, built for fuel-station sites and delivered ready to use.</p>
      <ul class="ticks"><li>Container shops and offices, ACP and PUF-panel cabins, booths and kiosks</li><li>Light and movable: take it with you when you shift</li><li>Usually fabricated in 10 to 15 days, depending on the area</li><li>Price and delivery agreed directly with the partner</li></ul>
      <a class="btn btn-amber" href="#partner">See the partner {ICON['arrow']}</a></article>
  </div>
</div></section>
<section class="sec" id="infinch-cabin" style="scroll-margin-top:110px"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">Coming soon</span><h2>The Infinch cabin</h2></div><p class="lede">A ready, branded portacabin from Infinch itself, sized to the space you book. You bring your stock; the shop is already standing.</p></div>
  <div class="cabins">
    <article class="cabin"><b>50 sq ft</b><span>Kiosk</span><p>Counter shops: mobile covers, tea and snacks, recharge, tickets.</p></article>
    <article class="cabin"><b>100 sq ft</b><span>Single cabin</span><p>Small shop or office desk: telecom store, pharmacy counter, parlour chair.</p></article>
    <article class="cabin"><b>200 sq ft</b><span>Double cabin</span><p>Sweet shop, ice-cream parlour, mobile shop, clinic.</p></article>
    <article class="cabin"><b>500 sq ft and above</b><span>Joined cabins</span><p>Showroom, small gym, dark store. Built by joining standard cabins.</p></article>
  </div>
  <ul class="ticks cabin-ticks"><li>Three names on the front: Infinch, the oil company and your own brand</li><li>Lit signboard and inside lighting fitted</li><li>Removable structure, placed without digging, as the oil company's rules require</li><li>Electric fittings only; no LPG or open flame</li></ul>
  <p class="muted" style="margin-top:16px">Sizes, design and price will be announced here. Until then, order a structure from the partner below or bring your own.</p>
  <p style="margin-top:14px"><a class="btn btn-ghost" href="{WA}Hello%20Infinch%2C%20tell%20me%20when%20the%20Infinch%20cabin%20is%20available." target="_blank" rel="noopener">Tell me when it is available</a></p>
</div></section>
<section class="sec band" id="partner" style="scroll-margin-top:110px"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">Structure partner</span><h2>{pt['name']}</h2></div><p class="lede">{pt['about']}</p></div>
  {works}
  <div class="partner-card">
    <div><span class="muted">Representative</span><b>{pt['contact']}</b></div>
    <div><span class="muted">Phone</span><a href="tel:{pt['tel']}">{pt['phone']}</a></div>
    <div><span class="muted">Website</span><a href="{site}" target="_blank" rel="noopener">{pt['site_label']}</a></div>
    <div class="acts"><a class="btn btn-wa" target="_blank" rel="noopener" href="{wa}">WhatsApp</a>
      <a class="btn btn-amber" href="{site}" target="_blank" rel="noopener">Visit website {ICON['arrow']}</a></div>
  </div>
  <p class="muted" style="margin-top:18px">Say you found them on Infinch. Infinch introduces the partner only; the order, price, quality and delivery are between you and the partner.</p>
</div></section>
"""
    photos = [{"src": src, "cap": cap} for w in pt["works"] for (src, cap) in w["photos"]]
    js = """
document.addEventListener('DOMContentLoaded', () => { const P = """ + json.dumps(photos) + """;
  document.querySelectorAll('.wk-ph').forEach(b => b.addEventListener('click', () => IF.lightbox(P)(+b.dataset.i))); });"""
    write("structures.html", head("Ready structures — Infinch", "Put a container shop, office or portacabin on open space at a fuel station: build your own or order from Infinch's structure partner.") + body + footer("", js))


# ---------------------------------------------------------------- PRINTABLE DOCUMENTS
DOC_CSS = """
:root{--ink:#14181f;--fog:#5b6474;--line:#d9dde4;--amber:#E8731C}
*{box-sizing:border-box}html,body{margin:0;background:#eef0f3;color:var(--ink);font-family:"Times New Roman",Georgia,serif;font-size:12pt;line-height:1.55}
.bar{position:sticky;top:0;z-index:5;background:#101C36;color:#fff;font-family:system-ui,sans-serif;font-size:14px;display:flex;gap:12px;align-items:center;justify-content:center;flex-wrap:wrap;padding:10px 16px}
.bar button,.bar label{font:600 14px system-ui,sans-serif;background:#E8731C;color:#fff;border:0;border-radius:8px;padding:9px 14px;cursor:pointer}
.bar label{background:#2a3a5e}.bar input{display:none}
.page{width:210mm;min-height:297mm;margin:18px auto;background:#fff;padding:22mm 22mm 24mm;box-shadow:0 4px 24px rgba(0,0,0,.12)}
.lh{height:38mm;border:1.5px dashed #c7ccd5;border-radius:6px;display:grid;place-items:center;color:#8a93a3;font:13px system-ui,sans-serif;margin-bottom:8mm}
h1{font-size:15pt;text-align:center;margin:0 0 4mm;letter-spacing:.3px}h2{font-size:12pt;margin:6mm 0 2mm}
p{margin:0 0 3mm}ol{margin:0 0 3mm;padding-left:6mm}li{margin:0 0 2mm}
table{width:100%;border-collapse:collapse;margin:2mm 0 4mm;font-size:11pt}td,th{border:1px solid #9aa2ae;padding:5px 8px;text-align:left;vertical-align:top}th{width:38%;background:#f4f5f7;font-weight:600}
.blank{display:inline-block;min-width:40mm;border-bottom:1px solid #444}
.sigs{display:grid;grid-template-columns:repeat(3,1fr);gap:8mm;margin-top:14mm}.sig{border-top:1px solid #333;padding-top:2mm;font-size:10.5pt}.sig .img{height:18mm;display:flex;align-items:flex-end}.sig img{max-height:18mm;max-width:100%}
.two .sigs{grid-template-columns:1fr 1fr}.small{font-size:10pt;color:var(--fog)}
@media screen and (max-width:820px){.page{width:auto;margin:10px;padding:18px}.sigs{grid-template-columns:1fr}}
.bar.sub{top:52px;background:#1d2b4d;font-weight:500}.bar.sub input[type=range]{display:inline-block;vertical-align:middle;width:110px}
.page.has-lh{background-size:100% 100%;background-repeat:no-repeat;padding:var(--mt,48mm) 20mm var(--mb,22mm);height:297mm;overflow:hidden;font-size:var(--fs,11.5pt);line-height:1.45}
.page.has-lh .lh{display:none}.page.has-lh table{font-size:.9em}.page.has-lh td,.page.has-lh th{padding:3px 7px;background:rgba(255,255,255,.85)}.page.has-lh p,.page.has-lh li{margin-bottom:1.6mm}.page.has-lh .sigs{margin-top:3mm}.page.has-lh .sig{font-size:.9em;line-height:1.3}.page.has-lh .sig .img{height:13mm}.page.has-lh .sig img{max-height:13mm}
@media print{@page{size:A4;margin:0}html,body{background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}.bar{display:none}.page{margin:0;box-shadow:none;width:auto;min-height:0}.page.has-lh{width:210mm;height:297mm}.lh{border:0;color:transparent}}
"""

DOC_JS_COMMON = """
const D = (() => { try { return JSON.parse(localStorage.getItem('infinch_booking') || 'null'); } catch (e) { return null; } })() || {};
const B = '<span class="blank">&nbsp;</span>';
const e = v => v ? String(v).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])) : B;
const money = n => n ? 'Rs. ' + Math.round(n).toLocaleString('en-IN') : B;
document.querySelectorAll('[data-f]').forEach(el => { const k = el.dataset.f; el.innerHTML = k === 'rent' ? money(D.rent) : k === 'half' ? money(D.rent / 2) : k === 'adv' ? money(D.rent * 2) : k === 'bal' ? money(D.rent * 2.5) : k === 'area' ? (D.area ? Number(D.area).toLocaleString('en-IN') + ' sq ft' : B) : k === 'date' ? (D.date ? new Date(D.date).toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' }) : B) : e(D[k]); });
"""

def doc_page(fname, title, body, js="", css=""):
    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{title} — Infinch</title><link rel="icon" href="/favicon.ico"><style>{DOC_CSS}{css}</style></head><body>
{body}
<script>{DOC_JS_COMMON}{js}</script></body></html>"""
    write(fname, html)


def letter():
    body = """<div class="bar"><span>Upload a blank copy of your letterhead and the letter is placed on it.</span><label>Upload blank letterhead<input type="file" accept="image/*,application/pdf" id="lhIn"></label><label>Add signature<input type="file" accept="image/*" id="sigIn"></label><button onclick="print()">Print or save as PDF</button></div>
<div class="bar sub" id="fit" hidden><span>Fit the text to your letterhead:</span><span>Top <input type="range" id="mTop" min="20" max="90" value="48"> </span><span>Bottom <input type="range" id="mBot" min="10" max="60" value="22"> </span><span>Text size <input type="range" id="fs" min="8.5" max="12.5" step=".25" value="11.5"></span></div>
<div class="page" id="pg">
  <div class="lh" id="lhBox">Your letterhead prints here, or print this page on your own letterhead paper</div>
  <p style="text-align:right">Date: <span data-f="date"></span></p>
  <p>To<br>The Authorised Signatory<br>Indian Oil Corporation Limited<br>(Through Infinch, infinch.com)</p>
  <p class="sp-only"><b>Subject: Proposal to use space at <span data-f="outlet"></span> (RO code <span data-f="ro"></span>) — booking reference <span data-f="ref"></span></b></p>
  <p class="pr-only"><b>Subject: Proposal for a forecourt promotion at <span data-f="outlet"></span> (RO code <span data-f="ro"></span>) — booking reference <span data-f="ref"></span></b></p>
  <p>Dear Sir / Madam,</p>
  <p class="sp-only">I / we propose to use the space offered at the above retail outlet on the terms of the NFR Rent Agreement, for the business described below.</p>
  <p class="pr-only">I / we request permission to hold a promotion on the forecourt of the above retail outlet on the dates and hours below, on the spot marked by the dealer and the Corporation.</p>
  <table>
    <tr><th>Name of applicant</th><td data-f="name"></td></tr>
    <tr><th>Firm / company</th><td data-f="company"></td></tr>
    <tr><th>Constitution</th><td data-f="entity"></td></tr>
    <tr><th>PAN</th><td data-f="pan"></td></tr>
    <tr><th>GSTIN</th><td data-f="gstin"></td></tr>
    <tr><th>Address</th><td data-f="address"></td></tr>
    <tr><th>Mobile / email</th><td><span data-f="phone"></span> / <span data-f="email"></span></td></tr>
    <tr><th>Retail outlet</th><td><span data-f="outlet"></span>, <span data-f="address_outlet"></span></td></tr>
    <tr class="sp-only"><th>Area</th><td><span data-f="area"></span> (<span data-f="space_need"></span>)</td></tr>
    <tr class="sp-only"><th>Type of business</th><td data-f="business"></td></tr>
    <tr class="pr-only"><th>Promotion and brand</th><td data-f="business"></td></tr>
    <tr class="pr-only"><th>Dates</th><td data-f="promo_dates"></td></tr>
    <tr class="pr-only"><th>Daily hours</th><td data-f="promo_hours"></td></tr>
    <tr class="pr-only"><th>Setup and people</th><td data-f="promo_setup"></td></tr>
    <tr><th>Work to be carried out</th><td data-f="work"></td></tr>
    <tr class="sp-only"><th>Term</th><td>11 months 29 days, renewable</td></tr>
    <tr class="sp-only"><th id="rentLbl">Monthly space rent</th><td data-f="rent"></td></tr>
    <tr class="sp-only" id="planRow"><th>Payment plan</th><td data-f="plan_label"></td></tr>
    <tr class="pr-only"><th>Promotion fee</th><td><span id="promoFee"></span> (excluding GST)</td></tr>
  </table>
  <p><b>Declaration.</b> I / we declare that:</p>
  <ol>
    <li>The details above are true, and only the business stated above will be carried out on the space.</li>
    <li class="pr-only">The setup will be placed only on the spot marked by the dealer and the Corporation, only during the hours stated, and removed with the area left clean at the end of each day. Dispensers, driveways and air and water points will not be blocked.</li>
    <li>All work will follow the Petroleum Rules, 2002, PESO norms and the safety rules of Indian Oil Corporation Limited. No open flame, smoking, welding, LPG, coal or wood fire will be used on the premises; any cooking will be on electric appliances only.</li>
    <li>No petroleum products, gas cylinders, fireworks, chemicals or other hazardous goods will be stored without written approval.</li>
    <li>Tank fill points, the decantation area, tanker movement, fire equipment and exits will be kept clear at all times.</li>
    <li>I / we consent to verification of identity, documents and activity by the Corporation and Infinch, on site and otherwise.</li>
  </ol>
  <p>Copies of PAN and Aadhaar are enclosed.</p>
  <div class="sigs" style="grid-template-columns:1fr 1fr"><div class="sig"><div class="img" id="sigBox"></div>Signature of applicant<br>Name: <span data-f="name"></span><br>Seal (if any)</div><div></div></div>
</div>"""
    js = """
const pg = document.getElementById('pg'), fit = document.getElementById('fit');
const setM = () => { pg.style.setProperty('--mt', document.getElementById('mTop').value + 'mm'); pg.style.setProperty('--mb', document.getElementById('mBot').value + 'mm'); pg.style.setProperty('--fs', document.getElementById('fs').value + 'pt'); };
['mTop', 'mBot', 'fs'].forEach(i => document.getElementById(i).addEventListener('input', setM));
let manualFs = false; document.getElementById('fs').addEventListener('input', () => { manualFs = true; });
const autoFit = () => { if (manualFs || !pg.classList.contains('has-lh')) return; let f = 11.5; pg.style.setProperty('--fs', f + 'pt');
  while (pg.scrollHeight > pg.clientHeight + 1 && f > 8.5) { f -= .25; pg.style.setProperty('--fs', f + 'pt'); } document.getElementById('fs').value = f; };
['mTop', 'mBot'].forEach(i => document.getElementById(i).addEventListener('input', autoFit));
const useLh = url => { pg.classList.add('has-lh'); pg.style.backgroundImage = 'url(' + url + ')'; fit.hidden = false; setM(); autoFit(); try { localStorage.setItem('infinch_lh', url.length < 4e6 ? url : ''); } catch (e) {} };
async function pdfToImage(file) {
  if (!window.pdfjsLib) await new Promise((ok, no) => { const s = document.createElement('script'); s.src = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js'; s.onload = ok; s.onerror = no; document.head.appendChild(s); });
  pdfjsLib.GlobalWorkerOptions.workerSrc = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
  const doc = await pdfjsLib.getDocument({ data: await file.arrayBuffer() }).promise, page = await doc.getPage(1);
  const vp = page.getViewport({ scale: 2.5 }), c = document.createElement('canvas'); c.width = vp.width; c.height = vp.height;
  await page.render({ canvasContext: c.getContext('2d'), viewport: vp }).promise; return c.toDataURL('image/jpeg', .9);
}
const read = f => new Promise(ok => { const r = new FileReader(); r.onload = () => ok(r.result); r.readAsDataURL(f); });
document.getElementById('lhIn').addEventListener('change', async ev => { const f = ev.target.files[0]; if (!f) return;
  try { useLh(f.type === 'application/pdf' ? await pdfToImage(f) : await read(f)); } catch (e) { alert('This file could not be read. Upload a JPG, PNG or PDF of the blank letterhead.'); } });
document.getElementById('sigIn').addEventListener('change', async ev => { const f = ev.target.files[0]; if (f) document.getElementById('sigBox').innerHTML = '<img alt="Signature" src="' + await read(f) + '">'; });
try { const saved = localStorage.getItem('infinch_lh'); if (saved) useLh(saved); } catch (e) {}
const isPromo = D.kind === 'promotion';
if (!D.plan_label && document.getElementById('planRow')) document.getElementById('planRow').remove();
if (D.rent_label && document.getElementById('rentLbl')) document.getElementById('rentLbl').textContent = D.rent_label;
document.querySelectorAll(isPromo ? '.sp-only' : '.pr-only').forEach(el => el.remove());
if (isPromo) { document.getElementById('promoFee').innerHTML = money(D.promo_fee) + (D.promo_rate ? ' (Rs. ' + Math.round(D.promo_rate).toLocaleString('en-IN') + ' per day)' : ''); document.title = 'Proposal letter for a forecourt promotion — Infinch'; }"""
    doc_page("letter.html", "Proposal letter", body, js)


def agreement():
    body = """<div class="bar"><span>Draft for review. Final copy is issued after acceptance by Indian Oil Corporation Limited.</span><label>Add tenant signature<input type="file" accept="image/*" id="sigIn"></label><button onclick="print()">Print or save as PDF</button></div>
<div class="page">
  <p style="text-align:center;margin:0 0 3mm"><img src="/logo-color.png?v=20261216" alt="Infinch" style="height:9mm"></p>
  <h1>NFR RENT AGREEMENT</h1>
  <p class="small" style="text-align:center">Reference <span data-f="ref"></span> &nbsp;·&nbsp; Prepared through Infinch (infinch.com)</p>
  <p>This NFR Rent Agreement is made on the date of acceptance stated below, between:</p>
  <p><b>Indian Oil Corporation Limited</b>, a Government of India undertaking, acting through its authorised signatory (the <b>“Corporation”</b>); and</p>
  <p><b><span data-f="name"></span></b> <span data-f="company"></span>, <span data-f="entity"></span>, PAN <span data-f="pan"></span>, residing at / having its office at <span data-f="address"></span> (the <b>“Tenant”</b>).</p>
  <p><b>Infinch</b> (infinch.com) signs this agreement only as the facilitator that introduced the parties and recorded their acceptance. Infinch is not a party to the tenancy.</p>

  <h2>Schedule</h2>
  <table>
    <tr><th>Retail outlet</th><td><span data-f="outlet"></span> (RO code <span data-f="ro"></span>), <span data-f="address_outlet"></span></td></tr>
    <tr><th>Space</th><td><span data-f="area"></span>, as marked on the outlet photograph attached (<span data-f="space_need"></span>)</td></tr>
    <tr><th>Permitted business</th><td><span data-f="business"></span>: <span data-f="work"></span></td></tr>
    <tr><th>Date of acceptance (start date)</th><td><span class="blank">&nbsp;</span> — the Tenant may occupy the space from this date</td></tr>
    <tr><th>Term</th><td>11 months 29 days from the start date, renewable by mutual consent</td></tr>
    <tr><th>Monthly space rent</th><td><span data-f="rent"></span>, excluding GST</td></tr>
    <tr><th>Paid at booking</th><td>Half a month's space rent: <span data-f="half"></span></td></tr>
    <tr><th>Due within 5 days of acceptance</th><td>Balance 2½ months: <span data-f="bal"></span> (first month's space rent and 2 months' advance)</td></tr>
    <tr><th>Advance held</th><td>2 months' space rent: <span data-f="adv"></span>, adjusted against the last 2 months of occupation</td></tr>
    <tr><th>Rent due date</th><td>The same date each month as the start date (the last day of the month where that date does not exist), with 5 days to pay</td></tr>
    <tr><th>Lock-in</th><td>First 3 months</td></tr>
    <tr><th>Notice</th><td>2 months</td></tr>
    <tr><th>Increase</th><td>10% at each renewal</td></tr>
  </table>

  <h2>Terms</h2>
  <ol>
    <li><b>Use.</b> The Tenant uses the space only for the permitted business. Any change needs the Corporation's written approval. The Tenant may not sublet, assign or share the space.</li>
    <li><b>Payment.</b> Space rent is paid in advance through Infinch on or before the due date, and Infinch remits it to the Corporation. A platform fee of 5% on each payment and the booking fee of Rs. 999 are payable to Infinch and are not part of the space rent. GST applies as per law.</li>
    <li><b>Late payment.</b> If rent is not paid within 5 days of the due date, a late fee of 1% of the amount due is added for each further day, up to 25%. If the next month's rent also falls due, the late fee runs on the full amount due.</li>
    <li><b>Default.</b> If rent remains unpaid into the third month, this agreement ends automatically and the Tenant vacates within that month, unless the full amount due, with late fees, is paid first. Amounts still due remain recoverable from the Tenant.</li>
    <li><b>Lock-in and notice.</b> The Tenant may not leave during the first 3 months. After that, the Tenant may end this agreement by giving 2 months' written notice; the advance is adjusted against those months. Non-payment does not count as notice.</li>
    <li><b>Safety.</b> The Tenant complies with the Petroleum Rules, 2002, the norms of the Petroleum and Explosives Safety Organisation (PESO) and the Corporation's safety rules. No open flame, smoking, welding or heat source is allowed; any cooking is on electric appliances only, with no LPG, PNG, coal or wood. No hazardous goods are stored without written approval. Tank fill points, the decantation area, tanker movement, fire equipment and exits are kept clear at all times.</li>
    <li><b>Structures and utilities.</b> Only removable structures such as portacabins, containers and kiosks are allowed, with prior approval of size and position. No permanent construction or digging is allowed. Electricity is taken through a separate meter or sub-meter, and running charges are paid by the Tenant.</li>
    <li><b>Licences and conduct.</b> The Tenant holds every licence its business needs, and is responsible for its goods, staff, customers and insurance. The Tenant indemnifies the Corporation and the dealer against any loss caused by its business.</li>
    <li><b>Inspection and stoppage.</b> The Corporation may inspect the space at any time and stop any activity that is unsafe or breaks this agreement, without notice where safety requires it.</li>
    <li><b>Handover.</b> When this agreement ends, the Tenant removes its structures and belongings and hands back the space in the condition received.</li>
    <li><b>Corporation's NFR terms.</b> The Corporation's terms for non-fuel-retail space, as issued from time to time, form part of this agreement and prevail over any conflicting term above.</li>
    <li><b>Stamp duty and registration.</b> This agreement is executed electronically. A party that needs a stamped copy may print this agreement on stamp paper of the value required in the state where the outlet is located and have it signed at the Corporation's office. A term longer than 11 months 29 days requires registration with the Sub-Registrar, arranged and paid for by the Tenant.</li>
    <li><b>Law.</b> This agreement is governed by the laws of India. Courts having jurisdiction over the outlet's location decide any dispute.</li>
  </ol>

  <div class="sigs">
    <div class="sig"><div class="img" id="sigTenant"></div>For the Tenant<br><span data-f="name"></span></div>
    <div class="sig"><div class="img"></div>For Indian Oil Corporation Limited<br>Authorised signatory<br>Name, designation, office</div>
    <div class="sig"><div class="img"></div>Infinch (facilitator)<br>Authorised signatory</div>
  </div>
</div>"""
    js = """
document.getElementById('sigIn').addEventListener('change', ev => { const f = ev.target.files[0]; if (!f) return; const u = URL.createObjectURL(f); document.getElementById('sigTenant').innerHTML = '<img alt="Tenant signature" src="' + u + '">'; });"""
    doc_page("agreement.html", "NFR Rent Agreement", body, js, css="""
.sigs{break-inside:avoid}h2{break-after:avoid}tr,li{break-inside:avoid}
@media print{@page{size:A4;margin:16mm 18mm}html,body{width:auto!important;margin:0!important;padding:0!important}.page{padding:0!important;margin:0!important;width:100%!important;max-width:none!important;box-sizing:border-box}table{width:100%!important}}""")


# ---------------------------------------------------------------- BOOK
def book():
    fopts = use_opts("name", other=True)
    body = f"""{header('spaces')}
<section class="sec" style="padding-top:36px"><div class="wrap">
  <p class="crumb"><a href="/">Home</a><span>/</span><a href="/spaces.html">Find space</a><span>/</span><a id="crumbOutlet" href="/spaces.html">Outlet</a><span>/</span><span>Book</span></p>
  <div class="book-layout">
    <div>
      <span class="kicker">Book this space</span>
      <h1 class="book-h">Tell us about your business</h1>
      <p class="lede" style="margin-top:12px">Fill the form, choose how you want to pay, print the proposal letter on your letterhead and upload your documents. The oil company replies within 2 working days.</p>

      <form class="book-form" id="bookForm" novalidate>
        <p style="position:absolute;left:-9999px" aria-hidden="true"><label>Leave empty <input name="website" tabindex="-1" autocomplete="off"></label></p>
        <fieldset class="panel form-grid"><legend>1. Your details</legend>
          <label class="fld">Your name<input name="name" required autocomplete="name"></label>
          <label class="fld">Mobile<input name="phone" type="tel" required autocomplete="tel" inputmode="tel" placeholder="10-digit mobile"></label>
          <label class="fld">Email<input name="email" type="email" autocomplete="email" placeholder="For the booking receipt"></label>
          <label class="fld">Company or shop name<input name="company" autocomplete="organization"></label>
          <label class="fld">Booking in the name of<select name="entity"><option>Individual / proprietor</option><option>Partnership firm</option><option>Company / LLP</option></select></label>
          <label class="fld">PAN<input name="pan" maxlength="10" autocapitalize="characters" placeholder="As on the PAN card"></label>
          <label class="fld">GSTIN (if any)<input name="gstin" maxlength="15" autocapitalize="characters"></label>
          <label class="fld full">Address (as on Aadhaar or company records)<textarea name="address" rows="2"></textarea></label>
        </fieldset>
        <fieldset class="panel form-grid"><legend>2. Your work</legend>
          <label class="fld">What will you run here?<select name="business_type" required>{fopts}</select></label>
          <label class="fld">Agreement term<select name="duration" required><option>11 months 29 days (renewable)</option></select></label>
          <label class="fld">Preferred start<input name="start_date" type="date"></label>
          <label class="fld">Area you need (sq ft)<input name="size" inputmode="numeric" id="sizeField"></label>
          <label class="fld full">Describe the work in detail<textarea name="message" required placeholder="e.g. Grocery dark store with 6 delivery bikes, open 7 am to 11 pm, no cooking, no gas cylinders"></textarea></label>
          <p class="muted full" style="margin:0">This goes into your proposal letter for the oil company, so write exactly what you will do on the site.</p>
        </fieldset>
        <fieldset class="panel"><legend>3. Space you need</legend>
          <div class="choice">
            <label class="opt"><input type="radio" name="space_need" value="Open space" checked><span><b>Open space</b><small>Available at this outlet. You place your own setup on the marked land.</small></span></label>
            <label class="opt"><input type="radio" name="space_need" value="Covered structure"><span><b>Covered structure</b><small>A portacabin or container on the land, for a closed shop or store room.</small></span></label>
          </div>
          <div class="covered" id="covered" hidden>
            <p class="muted" style="margin:18px 0 12px">Infinch offers the open land. For a covered structure, choose how you want it:</p>
            <div class="choice">
              <label class="opt"><input type="radio" name="structure_route" value="Arrange myself" checked><span><b>I will arrange it myself</b><small>Bring your own portacabin or container. The team shares placement rules.</small></span></label>
              <label class="opt"><input type="radio" name="structure_route" value="Connect me to a structure maker"><span><b>Get a ready structure from our partner</b><small>Container shops and portacabins, light and movable, usually built in 10 to 15 days.</small></span></label>
            </div>
            <div class="partner" id="partner"></div>
          </div>
        </fieldset>
        <fieldset class="panel"><legend>4. How you want to pay</legend>
          <div class="choice plans3">
            <label class="opt"><input type="radio" name="pattern" value="standard" checked><span><b>Standard booking</b><small>Pay half a month's rent with the ₹999 booking fee now, and the balance 2½ months after acceptance.</small></span></label>
            <label class="opt"><input type="radio" name="pattern" value="one"><span><b>Book for <span id="onePrice">₹1</span>, first month free</b><small>Pay only the booking price now. After acceptance, pay your last 2 months' rent; there is nothing to pay in those two months.</small></span></label>
            <label class="opt"><input type="radio" name="pattern" value="quote"><span><b>Quote your own rent</b><small>Offer the monthly rent you can pay. The oil company accepts, declines or makes a counter-offer within 2 working days.</small></span></label>
          </div>
          <div class="quote-box" id="quoteBox" hidden>
            <label class="fld">Monthly rent you offer (₹, excluding GST)<input name="quote_rent" id="quoteRent" inputmode="numeric" placeholder="e.g. 16000"></label>
            <p class="muted" style="margin:8px 0 0">Listed rent for this space: <b id="listRent"></b>. Recommended offer: <b id="recRent"></b> or more.</p>
          </div>
        </fieldset>
        <fieldset class="panel conditions"><legend>5. Booking conditions</legend>
          <div class="money" id="money"></div>
          <div data-plan="standard"><ol>
            <li><b>Booking.</b> You pay half a month's space rent, the ₹999 booking fee and a 5% platform fee. Infinch sends your proposal to the oil company at once.</li>
            <li><b>Acceptance.</b> The oil company accepts or declines within 2 working days. If it declines, everything except the ₹999 booking fee is refunded, less the payment gateway's transaction charges.</li>
            <li><b>Start date.</b> The space is yours from the day of acceptance, and every date in the agreement counts from that day.</li>
            <li><b>Balance.</b> Within 5 days of acceptance you pay the balance 2½ months: the first month's space rent and 2 months' advance. If it is not paid in time, the booking is cancelled and the half-month payment is forfeited.</li>
            <li><b>Monthly space rent.</b> From the second month, rent is due on the same date each month as the acceptance date, with 5 days to pay. After that, a late fee of 1% of the amount due is added for each day, up to 25%.</li>
            <li><b>Non-payment.</b> If a month stays unpaid, the next month's rent is added and the late fee runs on the full amount due. If the third month is reached without payment, the agreement ends automatically and the space must be vacated within that month, unless the full amount due is paid.</li>
            <li><b>Lock-in and notice.</b> The first 3 months are a lock-in period. To leave later, give 2 months' notice; the 2 months' advance covers those months.</li>
            <li><b>Term and increase.</b> The NFR Rent Agreement runs for 11 months 29 days and renews; the space rent rises by 10% at each renewal.</li>
            <li><b>Refunds.</b> Wherever a refund is due, it is paid less the payment gateway's or bank's transaction charges.</li>
            <li><b>How days are counted.</b> Working days leave out Saturdays, Sundays and the gazetted holidays of the central government and of the outlet's state. The 5 days after acceptance are 5 straight calendar days, holidays included.</li>
            <li><b>Verification.</b> The oil company may verify your identity, documents and activity on site. You run only the business stated in this booking.</li>
            <li><b>Approved activity only.</b> You may run only the business stated in this booking. Any change needs fresh approval.</li>
            <li><b>Safety and statutory compliance.</b> All work must follow the Petroleum Rules, 2002, PESO norms and the oil company's safety rules. No open flame, smoking, welding or heat sources near dispensers, tank fill points or vents; food businesses cook on electric appliances only (induction plate, electric griddle, microwave), with no LPG, coal or open flame anywhere on the premises; no storage of petroleum, LPG cylinders, fireworks or other hazardous goods without written approval; tank fill points, the decantation area, fire equipment and exits stay clear at all times.</li>
            <li><b>Right to stop work.</b> Infinch or the oil company may stop any activity that breaks these conditions.</li>
          </ol></div>
          <div data-plan="one" hidden><ol>
            <li><b>Booking.</b> You pay only the booking price for the area you need: ₹1 up to 100 sq ft, ₹449 up to 500 sq ft, ₹899 up to 1,000 sq ft, and ₹899 for each further 1,000 sq ft or part of it. The booking price counts toward the platform fee.</li>
            <li><b>Acceptance.</b> Infinch sends your proposal to the oil company at once. It accepts or declines within the 2 working days after the day the proposal is sent. If it declines, the booking price is refunded, less the payment gateway's transaction charges.</li>
            <li><b>Start within 5 days.</b> The space is yours from the day of acceptance. Within 5 days you must start work on the site and pay your last 2 months' rent with the 5% platform fee, less the booking price already paid. If either is not done in time, the booking is cancelled and the booking price is forfeited.</li>
            <li><b>First month free.</b> No rent is charged for the first month. The amount paid after acceptance is the rent of the last 2 months of your stay, so you pay nothing in those two months.</li>
            <li><b>Monthly space rent.</b> From the second month, rent is due on the same date each month as the acceptance date, with 5 days to pay. After that, a late fee of 1% of the amount due is added for each day, up to 25%. If the third month is reached without payment, the agreement ends automatically and the space must be vacated.</li>
            <li><b>Lock-in and notice.</b> The first 3 months are a lock-in period. To leave later, give 2 months' notice.</li>
            <li><b>Term and increase.</b> The NFR Rent Agreement runs for 11 months 29 days and renews; the space rent rises by 10% at each renewal.</li>
            <li><b>Refunds.</b> Wherever a refund is due, it is paid less the payment gateway's or bank's transaction charges.</li>
            <li><b>How days are counted.</b> Working days leave out Saturdays, Sundays and the gazetted holidays of the central government and of the outlet's state. The 5 days after acceptance are 5 straight calendar days, holidays included.</li>
            <li><b>Verification.</b> The oil company may verify your identity, documents and activity on site. You run only the business stated in this booking.</li>
            <li><b>Approved activity only.</b> You may run only the business stated in this booking. Any change needs fresh approval.</li>
            <li><b>Safety and statutory compliance.</b> All work must follow the Petroleum Rules, 2002, PESO norms and the oil company's safety rules. No open flame, smoking, welding or heat sources near dispensers, tank fill points or vents; food businesses cook on electric appliances only (induction plate, electric griddle, microwave), with no LPG, coal or open flame anywhere on the premises; no storage of petroleum, LPG cylinders, fireworks or other hazardous goods without written approval; tank fill points, the decantation area, fire equipment and exits stay clear at all times.</li>
            <li><b>Right to stop work.</b> Infinch or the oil company may stop any activity that breaks these conditions.</li>
          </ol></div>
          <div data-plan="quote" hidden><ol>
            <li><b>Your offer.</b> You offer a monthly space rent and pay a ₹999 platform quote fee. It is the cost of the negotiation: it is not refunded and is not adjusted against any later payment, whatever the outcome. Infinch sends your proposal with the offer to the oil company at once.</li>
            <li><b>Reply in 2 working days.</b> The oil company may accept, decline or make a counter-offer within the 2 working days after the day your offer is sent. You then have the 2 working days after the day a counter-offer reaches you to accept it, decline it or make one more offer. You may make two offers in all.</li>
            <li><b>No reply or no agreement.</b> If either side does not reply in time, or no rent is agreed, the offer lapses and is null and void.</li>
            <li><b>On acceptance.</b> The space is yours from the day of acceptance. Within 5 days of acceptance you pay the first month's rent and 2 months' advance at the agreed rate, with the 5% platform fee. If it is not paid in time, the booking is cancelled.</li>
            <li><b>Monthly space rent.</b> From the second month, rent is due on the same date each month as the acceptance date, with 5 days to pay. After that, a late fee of 1% of the amount due is added for each day, up to 25%. If the third month is reached without payment, the agreement ends automatically and the space must be vacated.</li>
            <li><b>Lock-in and notice.</b> The first 3 months are a lock-in period. To leave later, give 2 months' notice.</li>
            <li><b>Term and increase.</b> The NFR Rent Agreement runs for 11 months 29 days and renews; the space rent rises by 10% at each renewal.</li>
            <li><b>Refunds.</b> Wherever a refund is due, it is paid less the payment gateway's or bank's transaction charges.</li>
            <li><b>How days are counted.</b> Working days leave out Saturdays, Sundays and the gazetted holidays of the central government and of the outlet's state. The 5 days after acceptance are 5 straight calendar days, holidays included.</li>
            <li><b>Verification.</b> The oil company may verify your identity, documents and activity on site. You run only the business stated in this booking.</li>
            <li><b>Approved activity only.</b> You may run only the business stated in this booking. Any change needs fresh approval.</li>
            <li><b>Safety and statutory compliance.</b> All work must follow the Petroleum Rules, 2002, PESO norms and the oil company's safety rules. No open flame, smoking, welding or heat sources near dispensers, tank fill points or vents; food businesses cook on electric appliances only (induction plate, electric griddle, microwave), with no LPG, coal or open flame anywhere on the premises; no storage of petroleum, LPG cylinders, fireworks or other hazardous goods without written approval; tank fill points, the decantation area, fire equipment and exits stay clear at all times.</li>
            <li><b>Right to stop work.</b> Infinch or the oil company may stop any activity that breaks these conditions.</li>
          </ol></div>
        </fieldset>
        <label class="agree"><input type="checkbox" id="agree" required><span>I have read the booking conditions and the <a class="link" href="/terms.html" target="_blank">terms</a>, and I agree to them.</span></label>
        <label class="agree"><input type="checkbox" id="agree2" required><span>I will run only the business stated above and follow the Petroleum Rules, 2002, PESO norms and the oil company's safety rules.</span></label>
        <div class="form-msg" id="bookMsg" role="status" aria-live="polite"></div>
        <button class="btn btn-amber btn-lg" type="submit">Save and continue {ICON['arrow']}</button>
      </form>

      <div class="panel pay" id="docs" hidden>
        <span class="kicker">Step 2 of 3</span>
        <h2>Proposal letter and documents</h2>
        <p class="lede" style="margin:10px 0 18px">Reference <b class="g" id="refCode"></b>. Keep it for any call or WhatsApp.</p>
        <ol class="steps-list">
          <li>Open your proposal letter. Upload a blank copy of your letterhead there (JPG, PNG or PDF) and your signature; the letter is placed on your letterhead. Save it as PDF. Or print it on your letterhead paper, sign it and scan it.</li>
          <li>Upload it with your PAN card, Aadhaar card (masked Aadhaar is fine) and your signature on white paper.</li>
        </ol>
        <p style="margin:14px 0 20px"><a class="btn btn-ghost" id="letterBtn" target="_blank" rel="noopener">Open proposal letter {ICON['arrow']}</a> <a class="btn btn-ghost" id="agrBtn" target="_blank" rel="noopener">Preview NFR Rent Agreement</a></p>
        <form id="docForm" class="form-grid" novalidate>
          <label class="fld">Proposal letter on your letterhead, signed<input type="file" name="letter" accept="image/*,application/pdf" required></label>
          <label class="fld">PAN card<input type="file" name="pan" accept="image/*,application/pdf" required></label>
          <label class="fld">Aadhaar card<input type="file" name="aadhaar" accept="image/*,application/pdf" required></label>
          <label class="fld">Your signature<input type="file" name="signature" accept="image/*" required></label>
          <p class="muted full" style="margin:0">Each file up to 5 MB: JPG, PNG or PDF. Files go to a private store that only the Infinch team can open.</p>
          <div class="form-msg full" id="docMsg" role="status" aria-live="polite"></div>
          <div class="full"><button class="btn btn-amber" type="submit">Upload and continue {ICON['arrow']}</button></div>
        </form>
      </div>

      <div class="panel pay" id="pay" hidden>
        <span class="kicker">Step 3 of 3</span>
        <h2>Pay to book</h2>
        <div class="pay-amt"><span id="payLabel">Half month + booking fee + platform fee</span><b id="payNow"></b></div>
        <div id="payAction"></div>
        <p class="muted" style="margin-top:16px" id="payAfter">Once paid, your proposal goes to the oil company, which accepts or declines within 2 working days. The NFR Rent Agreement is then sent to you, the oil company and Infinch.</p>
      </div>
    </div>

    <aside class="book-side">
      <div class="bs-card">
        <div class="bs-ph" id="bsPh"></div>
        <div class="bs-body">
          <h3 id="bsName">Loading…</h3>
          <p class="muted" id="bsAddr"></p>
          <dl id="bsList"></dl>
          <a class="link" id="bsLink" href="/spaces.html">View outlet details {ICON['arrow']}</a>
        </div>
      </div>
      <div class="bs-help"><b>Questions before booking?</b><a href="tel:{PHONE}">{ICON['phone']} {PHONE_TXT}</a><a id="bsWa" href="{WA}Hello%20Infinch" target="_blank" rel="noopener">{ICON['wa']} WhatsApp the team</a></div>
    </aside>
  </div>
</div></section>
"""
    js = """
document.addEventListener('DOMContentLoaded', async () => {
  const $ = id => document.getElementById(id), C = window.INFINCH, ro = +new URLSearchParams(location.search).get('ro');
  let rows = [];
  try { rows = await IF.listings(); } catch (e) { $('bsName').textContent = 'Could not load the outlet'; return; }
  const r = rows.find(x => x.ro_code === ro);
  if (!r) { $('bsName').textContent = 'Choose an outlet first'; $('bsAddr').innerHTML = '<a class="link" href="/spaces.html">Browse live outlets</a>'; $('bookForm').hidden = true; return; }
  const name = IF.title(r.ro_name);
  document.title = 'Book space at ' + name + ' — Infinch';
  $('crumbOutlet').textContent = name; $('crumbOutlet').href = $('bsLink').href = '/outlet.html?ro=' + r.ro_code;
  $('bsName').textContent = name; $('bsAddr').textContent = IF.cleanAddr(r.address);
  $('sizeField').value = r.area_sqft; $('sizeField').placeholder = 'Up to ' + IF.fmtNum(r.area_sqft);
  const T = (window.IFLANG && IFLANG.t) || (x => x);
  const P = IF.plan(r.monthly_fee);
  $('listRent').textContent = IF.inr(r.monthly_fee); $('recRent').textContent = IF.inr(Math.round(r.monthly_fee * (C.QUOTE_MIN_PCT || 60) / 100));
  const pat = () => document.querySelector('input[name="pattern"]:checked').value;
  const area = () => Math.min(r.area_sqft, Math.max(1, parseInt(($('sizeField').value || '').replace(/[^\\d]/g, ''), 10) || r.area_sqft));
  const quoted = () => parseInt(($('quoteRent').value || '').replace(/[^\\d]/g, ''), 10) || 0;
  const row3 = (a, b, c) => '<tr><th>' + T(a) + '</th><td>' + b + '</td><td><b>' + c + '</b></td></tr>';
  let M = { pattern: 'standard', now: P.now, rent: r.monthly_fee };
  const money = () => {
    const k = pat(); let side, table;
    $('onePrice').textContent = IF.inr(IF.bookPrice(area()));
    document.querySelectorAll('[data-plan]').forEach(el => { el.hidden = el.dataset.plan !== k; });
    $('quoteBox').hidden = k !== 'quote';
    if (k === 'one') {
      const O = IF.planOne(r.monthly_fee, area());
      M = { pattern: 'one', now: O.price, rent: r.monthly_fee, booking_price: O.price, after_accept: O.afterAccept };
      side = [['Pay now', IF.inr(O.price)], ['First month', T('Free')], ['Within 5 days of acceptance', IF.inr(O.afterAccept)], ['Monthly from month 2', IF.inr(O.monthly)]];
      table = row3('Now', T('Booking price for') + ' ' + IF.fmtNum(area()) + ' sq ft', IF.inr(O.price))
        + row3('First month', T('No rent'), T('Free'))
        + row3('Within 5 days of acceptance', T('Rent of the last 2 months') + ' ' + IF.inr(O.advance) + ' + ' + T('platform fee') + ' ' + IF.inr(O.platform) + ' \u2212 ' + T('booking price') + ' ' + IF.inr(O.credit), IF.inr(O.afterAccept))
        + row3('Every month from month 2', T('Space rent') + ' ' + IF.inr(r.monthly_fee) + ' + 5% ' + T('platform fee'), IF.inr(O.monthly));
    } else if (k === 'quote') {
      const q = quoted(), Q = IF.planQuote(q);
      M = { pattern: 'quote', now: Q.now, rent: q, quoted_rent: q, listed_rent: r.monthly_fee, on_accept: Q.onAccept };
      side = [['Listed rent', IF.inr(r.monthly_fee)], ['Your offer', q ? IF.inr(q) : '—'], ['Pay now', IF.inr(Q.now)], ['Within 5 days of acceptance', q ? IF.inr(Q.onAccept) : '—'], ['Monthly from month 2', q ? IF.inr(Q.monthly) : '—']];
      table = row3('Now', T('Platform quote fee (not refunded, not adjusted)'), IF.inr(Q.now))
        + row3('Within 5 days of acceptance', q ? T('First month and 2 months advance at your offer') + ' ' + IF.inr(Q.due) + ' + ' + T('platform fee') + ' ' + IF.inr(Q.platform) : T('Enter the rent you offer to see the amount.'), q ? IF.inr(Q.onAccept) : '—')
        + row3('Every month from month 2', T('Agreed rent') + ' + 5% ' + T('platform fee'), q ? IF.inr(Q.monthly) : '—');
    } else {
      M = { pattern: 'standard', now: P.now, rent: r.monthly_fee };
      side = [['Pay now', IF.inr(P.now)], ['Within 5 days of acceptance', IF.inr(P.balanceTotal)], ['Monthly from month 2', IF.inr(P.monthly)]];
      table = row3('Now', T('Half month') + ' ' + IF.inr(P.half) + ' + ' + T('booking fee') + ' ₹999 + ' + T('platform fee') + ' ' + IF.inr(P.nowParts.platform), IF.inr(P.now))
        + row3('Within 5 days of acceptance', T('Balance 2½ months') + ' ' + IF.inr(P.balance) + ' + 5% ' + T('platform fee'), IF.inr(P.balanceTotal))
        + row3('Every month from month 2', T('Space rent') + ' ' + IF.inr(r.monthly_fee) + ' + 5% ' + T('platform fee'), IF.inr(P.monthly));
    }
    $('bsList').innerHTML = [['Area on offer', IF.fmtNum(r.area_sqft) + ' sq ft'], ['Monthly space rent', IF.inr(r.monthly_fee)]].concat(side).map(([k2, v]) => '<div><dt>' + T(k2) + '</dt><dd>' + IF.esc(v) + '</dd></div>').join('');
    $('money').innerHTML = '<table class="mt">' + table + '</table><p class="muted" style="margin:8px 0 14px">' + T('Excluding GST.') + '</p>';
  };
  document.querySelectorAll('input[name="pattern"]').forEach(i => i.addEventListener('change', money));
  ['sizeField', 'quoteRent'].forEach(i => $(i).addEventListener('input', money));
  money();
  try { const ph = await IF.photos(r.ro_code); const o = ph.find(p => p.category === 'OFFER') || ph[0];
    $('bsPh').innerHTML = o ? '<img src="' + IF.esc(IF.photoUrl(o.storage_path)) + '" alt="' + IF.esc(o.caption || name) + '">' : IF.placeholder(r.ro_name, 2);
  } catch (e) { $('bsPh').innerHTML = IF.placeholder(r.ro_name, 2); }
  const wa = t => IF.waLink(t); $('bsWa').href = wa('Hello Infinch, I want to book space at ' + name + ' (code ' + r.ro_code + ').');
  // covered structure options
  const SP = C.STRUCTURE_PARTNER || {};
  const partnerHtml = (SP.name || SP.phone || SP.website)
    ? '<div class="partner-box"><b>' + IF.esc(SP.name || 'Structure partner') + '</b>' + (SP.contact ? '<span>' + IF.esc(SP.contact) + '</span>' : '') + (SP.phone ? '<a href="tel:' + IF.esc(SP.phone) + '">' + IF.esc(SP.phone.replace(/^\\+91/, '+91 ')) + '</a>' : '') + (SP.page ? '<a href="' + IF.esc(SP.page) + '" target="_blank">See their work and website</a>' : '') + '</div>'
    : '<div class="partner-box empty"><b>Structure partner</b><span>Partner contact will be listed here soon. Until then, the Infinch team connects you to a portacabin or container maker after booking.</span></div>';
  const sync = () => {
    const covered = document.querySelector('input[name="space_need"]:checked').value === 'Covered structure';
    $('covered').hidden = !covered;
    const conn = document.querySelector('input[name="structure_route"]:checked').value.startsWith('Connect');
    $('partner').innerHTML = covered && conn ? partnerHtml : '';
  };
  document.querySelectorAll('input[name="space_need"],input[name="structure_route"]').forEach(i => i.addEventListener('change', sync)); sync();
  const msg = (cls, t) => { $('bookMsg').className = 'form-msg ' + cls; $('bookMsg').textContent = t; };
  $('bookForm').addEventListener('submit', async e => {
    e.preventDefault(); const f = e.target;
    if (f.website.value) return;
    const fd = new FormData(f), v = k => (fd.get(k) || '').toString().trim() || null;
    const phone = (v('phone') || '').replace(/[^\\d+]/g, '');
    if (!v('name')) return msg('err', 'Enter your name.');
    if (phone.replace(/\\D/g, '').length < 10) return msg('err', 'Enter a 10-digit mobile number.');
    if (!v('message')) return msg('err', 'Describe the work you will do on the site.');
    money();
    if (M.pattern === 'quote' && !(M.quoted_rent >= 100)) return msg('err', 'Enter the monthly rent you offer.');
    if (!$('agree').checked || !$('agree2').checked) return msg('err', 'Tick both boxes to accept the booking conditions and safety rules.');
    const planLabel = M.pattern === 'one' ? 'Book for Rs. ' + M.booking_price + ' (first month free, last 2 months\u2019 rent after acceptance)' : M.pattern === 'quote' ? 'Rent offered by the applicant (reply within 2 working days)' : 'Standard booking';
    const ref = 'INF-' + r.ro_code + '-' + Math.random().toString(36).slice(2, 7).toUpperCase();
    const covered = v('space_need') === 'Covered structure';
    const row = { kind: 'booking', name: v('name'), phone, email: v('email'), company: v('company'), ro_code: r.ro_code, city: r.district,
      space_format: v('business_type'), business_type: v('business_type'), duration: v('duration'), start_date: v('start_date'), size_needed: v('size'),
      space_need: v('space_need'), structure_route: covered ? v('structure_route') : null, message: v('message'),
      details: { ref, outlet: name, monthly_fee: r.monthly_fee, area_sqft: r.area_sqft, entity: v('entity'), pan: (v('pan') || '').toUpperCase() || null, gstin: (v('gstin') || '').toUpperCase() || null, address: v('address'), pay_now: M.now, pattern: M.pattern, plan: planLabel, quoted_rent: M.quoted_rent || null, booking_price: M.booking_price || null, after_accept: M.after_accept || M.on_accept || null }, page: location.pathname + location.search };
    const btn = f.querySelector('button[type="submit"]'); btn.disabled = true;
    const { error } = await window.sb.from('enquiries').insert(row);
    btn.disabled = false;
    if (error) return msg('err', 'Could not save the booking right now. Send it on WhatsApp instead, or call +91 99103 25203.');
    IF.notify(row);
    const draft = { ref, ro: r.ro_code, outlet: name, address_outlet: IF.cleanAddr(r.address) + ', ' + r.district, area: r.area_sqft, rent: M.rent, pattern: M.pattern, plan_label: planLabel, rent_label: M.pattern === 'quote' ? 'Monthly space rent offered' : 'Monthly space rent',
      name: row.name, company: row.company, entity: v('entity'), pan: row.details.pan, gstin: row.details.gstin, address: v('address'), phone, email: row.email,
      business: row.business_type, work: row.message, space_need: row.space_need, date: new Date().toISOString().slice(0, 10) };
    try { localStorage.setItem('infinch_booking', JSON.stringify(draft)); } catch (e) {}
    f.hidden = true; $('docs').hidden = false; $('refCode').textContent = ref;
    $('letterBtn').href = '/letter.html'; $('agrBtn').href = '/agreement.html'; $('agrBtn').hidden = M.pattern !== 'standard';
    $('docs').scrollIntoView({ behavior: 'smooth', block: 'start' });
    const showPay = () => {
      $('docs').hidden = true; $('pay').hidden = false; $('payNow').textContent = IF.inr(M.now);
      $('payLabel').textContent = M.pattern === 'one' ? 'Booking price' : M.pattern === 'quote' ? 'Platform quote fee' : 'Half month + booking fee + platform fee';
      if (M.pattern === 'quote') $('payAfter').textContent = 'Once paid, your offer goes to the oil company, which accepts, declines or makes a counter-offer within 2 working days.';
      const waText = 'Hello Infinch, booking reference ' + ref + ' for ' + name + '. Name: ' + row.name + ', mobile: ' + phone + '.';
      $('payAction').innerHTML = C.PAYMENT_LINK
        ? '<a class="btn btn-amber btn-lg" target="_blank" rel="noopener" href="' + IF.esc(C.PAYMENT_LINK) + '">Pay ' + IF.inr(M.now) + ' now</a><p class="muted" style="margin-top:10px">Write reference ' + ref + ' in the payment note.</p>'
        : '<div class="partner-box empty"><b>Online payment opens shortly</b><span>The team will call you with the payment link. To speed it up, send your reference on WhatsApp.</span></div><a class="btn btn-wa btn-lg" style="margin-top:14px" target="_blank" rel="noopener" href="' + wa(waText) + '">Send reference on WhatsApp</a>';
      $('pay').scrollIntoView({ behavior: 'smooth', block: 'start' });
    };
    $('docForm').addEventListener('submit', async ev => {
      ev.preventDefault(); const df = ev.target, dm = $('docMsg');
      const files = ['letter', 'pan', 'aadhaar', 'signature'].map(k => [k, df[k].files[0]]);
      if (files.some(([, fl]) => !fl)) { dm.className = 'form-msg err'; dm.textContent = 'Choose all four files.'; return; }
      if (files.some(([, fl]) => fl.size > 5242880)) { dm.className = 'form-msg err'; dm.textContent = 'Each file must be 5 MB or less.'; return; }
      const bt = df.querySelector('button'); bt.disabled = true; dm.className = 'form-msg'; dm.textContent = 'Uploading…';
      for (const [k, fl] of files) {
        const ext = (fl.name.split('.').pop() || 'jpg').toLowerCase().replace(/[^a-z0-9]/g, '');
        const { error } = await window.sb.storage.from('booking-docs').upload(ref + '/' + k + '-' + Date.now() + '.' + ext, fl, { contentType: fl.type });
        if (error) { bt.disabled = false; dm.className = 'form-msg err'; dm.textContent = 'Upload failed for ' + k + '. Try again, or send the documents on WhatsApp with your reference.'; return; }
      }
      showPay();
    });
  });
});"""
    write("book.html", head("Book space — Infinch", "Book business space at a fuel station: share your details, choose open space or a covered structure, and pay the booking fee.") + body + footer("", js))


# ---------------------------------------------------------------- FORECOURT PROMOTION
PROMO_KINDS = ["Product display and sampling", "Brand activation stall", "Vehicle display", "Leaflets and sign-ups", "Standee or banner", "Other"]


def promote():
    kopts = "".join(f"<option>{k}</option>" for k in PROMO_KINDS)
    body = f"""{header('promote')}
<section class="sec" style="padding-top:36px"><div class="wrap">
  <p class="crumb"><a href="/">Home</a><span>/</span><span>Forecourt promotion</span></p>
  <div class="book-layout">
    <div>
      <span class="kicker">Forecourt promotion</span>
      <h1 class="book-h">Promote your brand at a fuel station</h1>
      <p class="lede" style="margin-top:12px">Book the forecourt for a day, a week or a month: product sampling, a brand stall, a vehicle display or sign-ups. Your team comes in the morning and leaves in the evening. The oil company approves every promotion before it runs.</p>
      <figure class="promo-shot"><img src="/assets/img/c-promo.jpg?v=1218" alt="Brand stall with a display car and flags on a fuel station forecourt" width="1600" height="900" fetchpriority="high"></figure>
      <div class="promo-rates">
        <div><span>Cities and towns</span><b>{inr_txt(10000)}</b><small>per day</small></div>
        <div><span>Delhi, Mumbai, Bengaluru, Chennai</span><b>{inr_txt(20000)}</b><small>per day</small></div>
      </div>
      <p class="muted" style="margin:10px 0 0">Excluding GST. A ₹999 booking fee and a 5% platform fee apply.</p>

      <form class="book-form" id="promoForm" novalidate>
        <p style="position:absolute;left:-9999px" aria-hidden="true"><label>Leave empty <input name="website" tabindex="-1" autocomplete="off"></label></p>
        <fieldset class="panel form-grid"><legend>1. Outlet and dates</legend>
          <label class="fld full">Fuel station<select name="ro" id="roSel" required><option value="">Loading outlets…</option></select></label>
          <label class="fld">First day<input name="from" type="date" id="dFrom" required></label>
          <label class="fld">Last day<input name="to" type="date" id="dTo" required></label>
          <label class="fld">Daily start<input name="t_from" type="time" value="09:00"></label>
          <label class="fld">Daily end<input name="t_to" type="time" value="19:00"></label>
          <label class="fld full">Dates not in a row, or anything about timing<textarea name="dates_note" rows="2" placeholder="e.g. Only Saturdays and Sundays in January, or 10 to 12 and 20 to 22 February"></textarea></label>
          <p class="muted full" style="margin:0" id="dayNote">The first day must be at least 3 days from today, so the oil company has time to approve.</p>
        </fieldset>
        <fieldset class="panel form-grid"><legend>2. Your details</legend>
          <label class="fld">Your name<input name="name" required autocomplete="name"></label>
          <label class="fld">Mobile<input name="phone" type="tel" required autocomplete="tel" inputmode="tel" placeholder="10-digit mobile"></label>
          <label class="fld">Email<input name="email" type="email" autocomplete="email" placeholder="For the booking receipt"></label>
          <label class="fld">Company or brand<input name="company" autocomplete="organization"></label>
          <label class="fld">Booking in the name of<select name="entity"><option>Individual / proprietor</option><option>Partnership firm</option><option>Company / LLP</option><option>Agency on behalf of a brand</option></select></label>
          <label class="fld">PAN<input name="pan" maxlength="10" autocapitalize="characters" placeholder="As on the PAN card"></label>
          <label class="fld">GSTIN (if any)<input name="gstin" maxlength="15" autocapitalize="characters"></label>
          <label class="fld full">Address (as on Aadhaar or company records)<textarea name="address" rows="2"></textarea></label>
        </fieldset>
        <fieldset class="panel form-grid"><legend>3. Your promotion</legend>
          <label class="fld">Type of promotion<select name="ptype" required>{kopts}</select></label>
          <label class="fld">Brand or product promoted<input name="brand" required placeholder="e.g. Brand name, product"></label>
          <label class="fld">Setup size<input name="setup" placeholder="e.g. One 10 x 10 ft canopy and a table"></label>
          <label class="fld">People on site<input name="staff" inputmode="numeric" placeholder="e.g. 3"></label>
          <label class="fld">Electricity needed<select name="power"><option>No</option><option>Yes, a normal plug point</option><option>Yes, more than a plug point</option></select></label>
          <label class="fld full">Describe the promotion in detail<textarea name="message" required placeholder="e.g. Free tasting of a new juice, 2 promoters, one canopy and a cooler, no music, setup at 9 am and packed by 7 pm"></textarea></label>
          <p class="muted full" style="margin:0">This goes into your proposal letter for the oil company, so write exactly what will happen on the forecourt.</p>
        </fieldset>
        <fieldset class="panel conditions"><legend>4. Promotion conditions</legend>
          <div class="money" id="money"></div>
          <ol>
            <li><b>Booking.</b> You pay the promotion fee for all the days booked, the ₹999 booking fee and a 5% platform fee. Infinch sends your proposal to the oil company at once.</li>
            <li><b>Approval.</b> The oil company approves or declines within 2 working days. The promotion runs only after approval. If it declines, everything except the ₹999 booking fee is refunded, less the payment gateway's transaction charges.</li>
            <li><b>Place and hours.</b> The setup goes only where the dealer and the oil company mark it, and only during the hours booked. Everything is packed up and the area left clean at the end of each day.</li>
            <li><b>Keep clear.</b> Dispensers, driveways, tank fill points, the decantation area, tanker movement, fire equipment, air and water points and exits stay clear at all times.</li>
            <li><b>Safety.</b> All activity follows the Petroleum Rules, 2002, PESO norms and the oil company's safety rules. No open flame, smoking, cooking with gas, generators, fireworks or heat sources on the forecourt. Electrical items only through the outlet's approved point, if offered.</li>
            <li><b>Content.</b> No promotion of other oil companies' fuels or lubricants, no political or religious material, and nothing unlawful or misleading. Sound, if any, stays at a low level that does not disturb customers or staff.</li>
            <li><b>Conduct.</b> Your staff follow the outlet's instructions and do not stop or crowd vehicles. You are responsible for any damage your setup or staff cause.</li>
            <li><b>Right to stop.</b> Infinch, the dealer or the oil company may stop a promotion that breaks these conditions, or pause it in an emergency.</li>
          </ol>
        </fieldset>
        <label class="agree"><input type="checkbox" id="agree" required><span>I have read the promotion conditions and the <a class="link" href="/terms.html#forecourt" target="_blank">terms</a>, and I agree to them.</span></label>
        <label class="agree"><input type="checkbox" id="agree2" required><span>The promotion will follow the Petroleum Rules, 2002, PESO norms and the oil company's safety rules.</span></label>
        <div class="form-msg" id="promoMsg" role="status" aria-live="polite"></div>
        <button class="btn btn-amber btn-lg" type="submit">Save and continue {ICON['arrow']}</button>
      </form>

      <div class="panel pay" id="docs" hidden>
        <span class="kicker">Step 2 of 3</span>
        <h2>Proposal letter and documents</h2>
        <p class="lede" style="margin:10px 0 18px">Reference <b class="g" id="refCode"></b>. Keep it for any call or WhatsApp.</p>
        <ol class="steps-list">
          <li>Open your proposal letter. Upload a blank copy of your letterhead there (JPG, PNG or PDF) and your signature; the letter is placed on your letterhead. Save it as PDF. Or print it on your letterhead paper, sign it and scan it.</li>
          <li>Upload it with your PAN card, Aadhaar card (masked Aadhaar is fine) and your signature on white paper.</li>
        </ol>
        <p style="margin:14px 0 20px"><a class="btn btn-ghost" id="letterBtn" href="/letter.html" target="_blank" rel="noopener">Open proposal letter {ICON['arrow']}</a></p>
        <form id="docForm" class="form-grid" novalidate>
          <label class="fld">Proposal letter on your letterhead, signed<input type="file" name="letter" accept="image/*,application/pdf" required></label>
          <label class="fld">PAN card<input type="file" name="pan" accept="image/*,application/pdf" required></label>
          <label class="fld">Aadhaar card<input type="file" name="aadhaar" accept="image/*,application/pdf" required></label>
          <label class="fld">Your signature<input type="file" name="signature" accept="image/*" required></label>
          <p class="muted full" style="margin:0">Each file up to 5 MB: JPG, PNG or PDF. Files go to a private store that only the Infinch team can open.</p>
          <div class="form-msg full" id="docMsg" role="status" aria-live="polite"></div>
          <div class="full"><button class="btn btn-amber" type="submit">Upload and continue {ICON['arrow']}</button></div>
        </form>
      </div>

      <div class="panel pay" id="pay" hidden>
        <span class="kicker">Step 3 of 3</span>
        <h2>Pay to book</h2>
        <div class="pay-amt"><span>Half of the promotion fee and platform fee + booking fee</span><b id="payNow"></b></div>
        <div id="payAction"></div>
        <p class="muted" style="margin-top:16px">Once paid, your proposal goes to the oil company, which approves or declines within 2 working days. After approval, pay the other half within 2 days and before the first day; the team then confirms your dates and the exact spot on the forecourt.</p>
      </div>
    </div>

    <aside class="book-side">
      <div class="bs-card">
        <div class="bs-ph" id="bsPh"></div>
        <div class="bs-body">
          <h3 id="bsName">Choose a fuel station</h3>
          <p class="muted" id="bsAddr"></p>
          <dl id="bsList"></dl>
          <a class="link" id="bsLink" href="/spaces.html" hidden>View outlet details {ICON['arrow']}</a>
        </div>
      </div>
      <div class="bs-help"><b>Questions before booking?</b><a href="tel:{PHONE}">{ICON['phone']} {PHONE_TXT}</a><a id="bsWa" href="{WA}Hello%20Infinch" target="_blank" rel="noopener">{ICON['wa']} WhatsApp the team</a></div>
    </aside>
  </div>
</div></section>
"""
    js = r"""
document.addEventListener('DOMContentLoaded', async () => {
  const $ = id => document.getElementById(id), C = window.INFINCH || {}, T = s => (window.IFLANG ? IFLANG.t(s) : s);
  const LEAD = C.PROMO_LEAD_DAYS || 3, MAXD = C.PROMO_MAX_DAYS || 31;
  const iso = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  const today = new Date(); today.setHours(0, 0, 0, 0);
  const minD = IF.addDays(today, LEAD); $('dFrom').min = $('dTo').min = iso(minD);
  let rows = [], r = null;
  try { rows = await IF.listings(); } catch (e) { $('roSel').innerHTML = '<option value="">' + T('Could not load outlets') + '</option>'; return; }
  rows.sort((a, b) => IF.title(a.ro_name).localeCompare(IF.title(b.ro_name)));
  $('roSel').innerHTML = '<option value="">' + T('Choose a fuel station') + '</option>' + rows.map(x => '<option value="' + x.ro_code + '">' + IF.esc(IF.title(x.ro_name) + ' — ' + x.district) + '</option>').join('');
  const want = +new URLSearchParams(location.search).get('ro'); if (rows.some(x => x.ro_code === want)) $('roSel').value = String(want);
  const days = () => { const a = $('dFrom').value, b = $('dTo').value; if (!a || !b) return 0; const n = Math.round((new Date(b) - new Date(a)) / 864e5) + 1; return n > 0 ? n : 0; };
  const money = () => {
    if (!r) { $('money').innerHTML = ''; return; }
    const n = days(), P = IF.promoPlan(n || 1, IF.isMetro(r));
    $('money').innerHTML = '<table class="mt"><tr><th>' + T('Rate') + '</th><td>' + IF.inr(P.rate) + ' ' + T('per day') + (IF.isMetro(r) ? ' (' + T('metro city') + ')' : '') + '</td><td></td></tr>'
      + (n ? '<tr><th>' + T('Total') + '</th><td>' + n + ' ' + T(n === 1 ? 'day' : 'days') + ' ' + IF.inr(P.fee) + ' + ' + T('platform fee') + ' ' + IF.inr(P.platform) + ' + ' + T('booking fee') + ' ₹999</td><td><b>' + IF.inr(P.total) + '</b></td></tr>'
        + '<tr><th>' + T('Now') + '</th><td>' + T('Half of the promotion fee and platform fee, plus the booking fee') + '</td><td><b>' + IF.inr(P.advance) + '</b></td></tr>'
        + '<tr><th>' + T('After approval') + '</th><td>' + T('The other half, within 2 days of approval and before the first day') + '</td><td><b>' + IF.inr(P.balance) + '</b></td></tr>' : '<tr><th>' + T('Now') + '</th><td>' + T('Choose the first and last day to see the total.') + '</td><td></td></tr>')
      + '</table><p class="muted" style="margin:8px 0 14px">' + T('Excluding GST.') + '</p>';
    $('bsList').innerHTML = [[T('Rate per day'), IF.inr(P.rate)], [T('Days'), n ? String(n) : '—'], [T('Pay now'), n ? IF.inr(P.advance) : '—'], [T('After approval'), n ? IF.inr(P.balance) : '—']].map(([k, v]) => '<div><dt>' + IF.esc(k) + '</dt><dd>' + IF.esc(v) + '</dd></div>').join('');
  };
  const pick = async () => {
    r = rows.find(x => String(x.ro_code) === $('roSel').value) || null;
    if (!r) { $('bsName').textContent = T('Choose a fuel station'); $('bsAddr').textContent = ''; $('bsPh').innerHTML = ''; $('bsLink').hidden = true; $('bsList').innerHTML = ''; money(); return; }
    const name = IF.title(r.ro_name);
    $('bsName').textContent = name; $('bsAddr').textContent = IF.cleanAddr(r.address) + ', ' + r.district; $('bsLink').hidden = false; $('bsLink').href = '/outlet.html?ro=' + r.ro_code;
    $('bsWa').href = IF.waLink('Hello Infinch, I want to book a forecourt promotion at ' + name + ' (code ' + r.ro_code + ').');
    history.replaceState(null, '', '/promote.html?ro=' + r.ro_code); money();
    try { const ph = await IF.photos(r.ro_code); const o = ph.find(p => p.category === 'FRONT') || ph[0];
      $('bsPh').innerHTML = o ? '<img src="' + IF.esc(IF.photoUrl(o.storage_path)) + '" alt="' + IF.esc(name) + '">' : IF.placeholder(r.ro_name, 2);
    } catch (e) { $('bsPh').innerHTML = IF.placeholder(r.ro_name, 2); }
  };
  $('roSel').addEventListener('change', pick);
  $('dFrom').addEventListener('change', () => { if (!$('dTo').value || $('dTo').value < $('dFrom').value) $('dTo').value = $('dFrom').value; $('dTo').min = $('dFrom').value || iso(minD); money(); });
  $('dTo').addEventListener('change', money);
  await pick();
  const msg = (cls, t) => { $('promoMsg').className = 'form-msg ' + cls; $('promoMsg').textContent = T(t); };
  $('promoForm').addEventListener('submit', async e => {
    e.preventDefault(); const f = e.target;
    if (f.website.value) return;
    const fd = new FormData(f), v = k => (fd.get(k) || '').toString().trim() || null, n = days();
    const phone = (v('phone') || '').replace(/[^\d+]/g, '');
    if (!r) return msg('err', 'Choose a fuel station.');
    if (!n) return msg('err', 'Choose the first and last day.');
    if (v('from') < iso(minD)) return msg('err', 'The first day must be at least 3 days from today.');
    if (n > MAXD) return msg('err', 'One booking can cover up to 31 days. For longer, book again or talk to the team.');
    if (!v('name')) return msg('err', 'Enter your name.');
    if (phone.replace(/\D/g, '').length < 10) return msg('err', 'Enter a 10-digit mobile number.');
    if (!v('brand')) return msg('err', 'Enter the brand or product promoted.');
    if (!v('message')) return msg('err', 'Describe the promotion.');
    if (!$('agree').checked || !$('agree2').checked) return msg('err', 'Tick both boxes to accept the promotion conditions and safety rules.');
    const P = IF.promoPlan(n, IF.isMetro(r)), name = IF.title(r.ro_name);
    const ref = 'INF-' + r.ro_code + '-P' + Math.random().toString(36).slice(2, 6).toUpperCase().padEnd(4, '0');
    const hours = (v('t_from') || '') + '–' + (v('t_to') || '');
    const row = { kind: 'promotion', name: v('name'), phone, email: v('email'), company: v('company'), ro_code: r.ro_code, city: r.district,
      space_format: 'Forecourt promotion', business_type: v('ptype'), duration: (n + (n === 1 ? ' day' : ' days')), start_date: v('from'), timeline: hours.slice(0, 40), size_needed: (v('setup') || '').slice(0, 120) || null, message: v('message'),
      details: { ref, outlet: name, from: v('from'), to: v('to'), days: n, hours, dates_note: v('dates_note'), brand: v('brand'), staff: v('staff'), power: v('power'),
        rate_per_day: P.rate, metro: IF.isMetro(r), fee: P.fee, platform_fee: P.platform, booking_fee: P.booking, total: P.total, pay_now: P.advance, balance_after_approval: P.balance,
        entity: v('entity'), pan: (v('pan') || '').toUpperCase() || null, gstin: (v('gstin') || '').toUpperCase() || null, address: v('address') }, page: location.pathname + location.search };
    const btn = f.querySelector('button[type="submit"]'); btn.disabled = true;
    const { error } = await window.sb.from('enquiries').insert(row);
    btn.disabled = false;
    if (error) return msg('err', 'Could not save the booking right now. Send it on WhatsApp instead, or call +91 99103 25203.');
    IF.notify(row);
    const fmt = d => new Date(d).toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric' });
    const draft = { kind: 'promotion', ref, ro: r.ro_code, outlet: name, address_outlet: IF.cleanAddr(r.address) + ', ' + r.district,
      name: row.name, company: row.company, entity: v('entity'), pan: row.details.pan, gstin: row.details.gstin, address: v('address'), phone, email: row.email,
      business: v('ptype') + ' — ' + v('brand'), work: row.message, promo_dates: fmt(v('from')) + (n > 1 ? ' to ' + fmt(v('to')) : '') + ' (' + n + (n === 1 ? ' day' : ' days') + ')' + (v('dates_note') ? '. ' + v('dates_note') : ''),
      promo_hours: hours, promo_setup: [v('setup'), v('staff') ? v('staff') + ' people' : null, v('power') && v('power') !== 'No' ? 'Electricity: ' + v('power') : 'No electricity needed'].filter(Boolean).join('; '),
      promo_fee: P.fee, promo_rate: P.rate, date: new Date().toISOString().slice(0, 10) };
    try { localStorage.setItem('infinch_booking', JSON.stringify(draft)); } catch (err) {}
    f.hidden = true; $('docs').hidden = false; $('refCode').textContent = ref;
    $('docs').scrollIntoView({ behavior: 'smooth', block: 'start' });
    const showPay = () => {
      $('docs').hidden = true; $('pay').hidden = false; $('payNow').textContent = IF.inr(P.advance);
      const waText = 'Hello Infinch, forecourt promotion reference ' + ref + ' at ' + name + '. Name: ' + row.name + ', mobile: ' + phone + '.';
      $('payAction').innerHTML = C.PAYMENT_LINK
        ? '<a class="btn btn-amber btn-lg" target="_blank" rel="noopener" href="' + IF.esc(C.PAYMENT_LINK) + '">' + T('Pay') + ' ' + IF.inr(P.advance) + '</a><p class="muted" style="margin-top:10px">' + T('Write the reference in the payment note:') + ' ' + ref + '</p>'
        : '<div class="partner-box empty"><b>' + T('Online payment opens shortly') + '</b><span>' + T('The team will call you with the payment link. To speed it up, send your reference on WhatsApp.') + '</span></div><a class="btn btn-wa btn-lg" style="margin-top:14px" target="_blank" rel="noopener" href="' + IF.waLink(waText) + '">' + T('Send reference on WhatsApp') + '</a>';
      $('pay').scrollIntoView({ behavior: 'smooth', block: 'start' });
    };
    $('docForm').addEventListener('submit', async ev => {
      ev.preventDefault(); const df = ev.target, dm = $('docMsg');
      const files = ['letter', 'pan', 'aadhaar', 'signature'].map(k => [k, df[k].files[0]]);
      if (files.some(([, fl]) => !fl)) { dm.className = 'form-msg err'; dm.textContent = T('Choose all four files.'); return; }
      if (files.some(([, fl]) => fl.size > 5242880)) { dm.className = 'form-msg err'; dm.textContent = T('Each file must be 5 MB or less.'); return; }
      const bt = df.querySelector('button'); bt.disabled = true; dm.className = 'form-msg'; dm.textContent = T('Uploading…');
      for (const [k, fl] of files) {
        const ext = (fl.name.split('.').pop() || 'jpg').toLowerCase().replace(/[^a-z0-9]/g, '');
        const { error } = await window.sb.storage.from('booking-docs').upload(ref + '/' + k + '-' + Date.now() + '.' + ext, fl, { contentType: fl.type });
        if (error) { bt.disabled = false; dm.className = 'form-msg err'; dm.textContent = T('Upload failed. Try again, or send the documents on WhatsApp with your reference.'); return; }
      }
      showPay();
    });
  });
});"""
    write("promote.html", head("Forecourt promotion — Infinch", "Book a fuel station forecourt for product sampling, a brand stall or a vehicle display, for one day or many. The oil company approves every promotion.") + body + footer("", js))


if __name__ == "__main__":
    home(); spaces(); outlet(); fmt_page(); category(); dealers(); about(); contact(); legal_pages(); plans(); structures(); letter(); agreement(); book(); promote()
