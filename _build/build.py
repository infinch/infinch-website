#!/usr/bin/env python3
"""Builds every public page of infinch.com from one header, one footer and one set of styles.
Run: python3 _build/build.py   (writes the .html files into the site root)"""
import os, html, json, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = "20261211g"  # bump to refresh browser caches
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
    "scissors": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="7" r="3"/><circle cx="6" cy="17" r="3"/><path d="M8.5 8.5L20 19M8.5 15.5L20 5"/></svg>',
    "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 17H3v-5l2-5h14l2 5v5h-2"/><circle cx="7.5" cy="17" r="2"/><circle cx="16.5" cy="17" r="2"/><path d="M9.5 17h5M3 12h18"/></svg>',
    "plus": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M12 8v8M8 12h8"/></svg>',
    "screen": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="12" rx="2"/><path d="M8 20h8M12 16v4"/></svg>',
    "locate": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/></svg>',
    "alert": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/></svg>',
    "rupee": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 4h12M6 9h12M6 4h3a5 5 0 010 10H6l8 6"/></svg>',
}
WA_FLOAT = f'<a class="wa-float" href="{WA}Hello%20Infinch%2C%20I%20have%20a%20question." target="_blank" rel="noopener" aria-label="Chat with Infinch on WhatsApp"><svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.2z"/></svg></a>'


def img_for(key, img):
    return f"/assets/img/{img}" if img else None


def head(title, desc, extra=""):
    return f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#0A1120">
<meta property="og:site_name" content="Infinch">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://infinch.com/hero-1.jpg">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/favicon-180.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Noto+Sans+Devanagari:wght@400;600&display=swap" rel="stylesheet">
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
        for c in CATS) + f'<a class="mega-all" href="/#categories"><div><b>See all {N_USES} business types</b></div></a>'
    cls = "site-head over" if over else "site-head"
    return f"""<header class="{cls}">
<div class="topbar"><div class="wrap">
  <span class="hl hide-sm">Business space at fuel stations</span>
  <span class="grow"></span>
  <a class="hide-sm" href="mailto:{EMAIL}">{ICON['mail']}{EMAIL}</a>
  <a href="tel:{PHONE}">{ICON['phone']}{PHONE_TXT}</a>
</div></div>
<div class="wrap bar">
  <a class="brand" href="/" aria-label="Infinch home"><img src="/logo-web.png" alt="Infinch" width="56" height="42"></a>
  <button class="menu-btn" aria-label="Open menu" aria-expanded="false">{ICON['menu']}</button>
  <nav class="nav" aria-label="Main">
    {a('/', 'Home', 'home')}
    {a('/spaces.html', 'Find space', 'spaces')}
    <div class="dd"><button type="button" aria-haspopup="true">Business types {ICON['down']}</button><div class="mega">{mega}</div></div>
    {a('/list-your-space.html', 'For dealers', 'dealers')}
    {a('/plans.html', 'Plans', 'plans')}
    {a('/about.html', 'About', 'about')}
    {a('/contact.html', 'Contact', 'contact')}
  </nav>
  <a class="btn btn-amber btn-sm head-cta" href="/contact.html">Enquire now</a>
</div></header>
<div class="scrim"></div>
"""


def footer(scripts="", page_js=""):
    fl = "".join(f'<li><a href="/category.html?c={c["key"]}">{c["name"]}</a></li>' for c in CATS)
    return f"""<footer class="site-foot"><div class="wrap">
  <div class="foot-grid">
    <div>
      <a class="brand" href="/"><img src="/logo-web.png" alt="Infinch" height="42"></a>
      <p>Infinch offers ready, road-facing space at fuel stations to businesses that need a location fast. Space rent follows the oil company's own policy.</p>
      <p class="tagline">Infinite reach. Infinite adaptability.</p>
    </div>
    <div><h4>Business types</h4><ul>{fl}</ul></div>
    <div><h4>Infinch</h4><ul>
      <li><a href="/spaces.html">Find space</a></li>
      <li><a href="/list-your-space.html">List your fuel station</a></li>
      <li><a href="/plans.html">Free and Pro plans</a></li>
      <li><a href="/about.html">About</a></li>
      <li><a href="/contact.html">Contact</a></li>
      <li><a href="/terms.html">Terms</a></li>
      <li><a href="/privacy.html">Privacy</a></li>
    </ul></div>
    <div><h4>Contact</h4><ul>
      <li><a href="tel:{PHONE}">{PHONE_TXT}</a></li>
      <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li><a href="{WA}Hello%20Infinch" target="_blank" rel="noopener">WhatsApp</a></li>
      <li>Sector 7, Sonipat, Haryana</li>
    </ul></div>
  </div>
  <div class="legal"><span>© <span id="yr">2026</span> Infinch. All rights reserved.</span><span>Independent listing platform. Space rent follows the respective oil company's commercial-space policy.</span></div>
</div></footer>
{WA_FLOAT}
<button class="to-top" aria-label="Back to top">{ICON['up']}</button>
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js"></script>
<script src="/config.js?v={V}"></script>
<script src="/assets/js/formats.js?v={V}"></script>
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
        cats += f"""<article class="cat reveal"><a class="cat-head" href="/category.html?c={c['key']}"><span class="cat-ic">{ICON[c['icon']]}</span>
      <span class="cat-n">{c['count']} types</span><h3>{c['name']}</h3><p>{html.escape(c['blurb'])}</p></a>
      <div class="cat-chips">{chips}{f'<a class="more" href="/category.html?c={c["key"]}">+{more} more and others</a>' if more > 0 else f'<a class="more" href="/category.html?c={c["key"]}">Others</a>'}</div></article>"""
    slides = [
        ("/hero-1.jpg", "Fuel station with logistics, dark store, EV and parking zones"),
        ("/hero-2.jpg", "Fuel station business zones at dusk"),
        ("/zone-1.jpg", "Commercial space around a fuel station"),
        ("/zone-2.jpg", "Business zones at a fuel station"),
    ]
    caps = [
        ('Every fuel station is a <span>business address</span> waiting to open.', "Ready, road-facing land at fuel stations for warehousing, retail, food, offices, EV charging and more. Space rent fixed by oil-company policy.", ('/spaces.html', 'Find space near you'), ('/list-your-space.html', 'List your fuel station')),
        ('Dark store today. <span>Logistics hub</span> tomorrow.', "Like the finch that adapts to every island, one idle plot adapts to any business. The outlet is already on the main road.", ('/#categories', 'See business types'), ('/contact.html', 'Talk to the team')),
        ('Lit, staffed and open <span>all night</span>.', "Power, water, toilets and parking are already on site, so your setup takes days, not months.", ('/spaces.html', 'Browse live outlets'), ('/list-your-space.html', 'List your fuel station')),
        ('A battery-swap station at <span>every fuel stop</span>.', "Delivery riders already stop at fuel stations. Place swap cabinets where they are, one operator or many side by side.", ('/format.html?f=battery-swap', 'Battery swap slots'), ('/contact.html', 'Partner with us')),
    ]
    sl = "".join(f'<div class="slide{" on" if i == 0 else ""}"><img src="{s}" alt="{a}"{"" if i == 0 else " loading=lazy"}></div>' for i, (s, a) in enumerate(slides))
    cp = "".join(f"""<div class="caption{' on' if i == 0 else ''}"><span class="kicker">Infinch · Scale at speed</span><h1>{h}</h1><p class="lede">{p}</p>
      <div class="actions"><a class="btn btn-amber" href="{b1[0]}">{b1[1]} {ICON['arrow']}</a><a class="btn btn-ghost" href="{b2[0]}">{b2[1]}</a></div></div>""" for i, (h, p, b1, b2) in enumerate(caps))
    body = f"""{header('home', over=True)}
<section class="hero" id="hero" aria-label="Highlights">
  {sl}
  <div class="hero-copy"><div class="wrap">{cp}</div></div>
  <div class="hero-ctl"><button data-prev aria-label="Previous slide">{ICON['left']}</button><span class="count"><b>01</b> / 04</span><button data-next aria-label="Next slide">{ICON['right']}</button></div>
  <div class="bars"><div class="wrap"><i></i><i></i><i></i><i></i></div></div>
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

<div class="marquee" aria-hidden="true"><div class="t">
  <span>Quick commerce</span><span>E-commerce logistics</span><span>EV charging</span><span>Battery swapping</span><span>Fleet parking</span><span>Parcel lockers</span><span>Retail kiosks</span><span>Tyre and service</span>
  <span>Quick commerce</span><span>E-commerce logistics</span><span>EV charging</span><span>Battery swapping</span><span>Fleet parking</span><span>Parcel lockers</span><span>Retail kiosks</span><span>Tyre and service</span>
</div></div>

<section class="sec"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">How it works</span><h2>From search to signed agreement</h2></div><p class="lede">Browsing and asking are free. You pay only when you book.</p></div>
  <ol class="steps">
    <li class="reveal"><h3>Find</h3><p>Search outlets by district, pin code, business type and features like EV charging.</p></li>
    <li class="reveal"><h3>Ask</h3><p>Send an enquiry or WhatsApp. No sign-up needed to browse or ask.</p></li>
    <li class="reveal"><h3>Book</h3><p>Reserve the space with a one-time ₹1,000 booking fee. Full terms are shown before you pay.</p></li>
    <li class="reveal"><h3>Verify and open</h3><p>Your documents and planned activity are verified on site, the space agreement is signed with the oil company, and you open.</p></li>
  </ol>
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap doors">
  <a class="door reveal" href="/spaces.html"><img src="/hero-2.jpg" alt="" loading="lazy">
    <span class="kicker">For businesses</span><h3>Locations already on the main road</h3>
    <ul><li>Lit and staffed through the night</li><li>Space rent fixed by policy, no haggling</li><li>Grow across towns with no capex</li></ul>
    <span class="btn btn-amber">Browse spaces {ICON['arrow']}</span></a>
  <a class="door reveal" href="/list-your-space.html"><img src="/zone-1.jpg" alt="" loading="lazy">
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
      <li><span class="ic">{ICON['pin']}</span><div><span>Office</span><b>Sector 7, Sonipat, Haryana</b></div></li>
    </ul>
  </div>
  {enquiry_form()}
</div></section>
"""
    js = """
document.addEventListener('DOMContentLoaded', async () => {
  IF.slider(document.getElementById('hero'), 7000);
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
<section class="page-hero"><img class="bgimg" src="/hero-2.jpg" alt=""><div class="wrap">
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
      <a class="btn btn-ghost" href="#enquire">Ask a question first</a>
      <a class="btn btn-wa" id="pWa" target="_blank" rel="noopener">{ICON['wa']} WhatsApp the team</a>
      <a class="btn btn-ghost" href="tel:{PHONE}">{ICON['phone']} Call {PHONE_TXT}</a>
      <p class="note">Space rent as per the oil company's commercial-space policy, excluding GST. Reserve with a one-time ₹1,000 booking fee; you can set up only after on-site verification and signing of the space agreement with the oil company.</p>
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
  $('roField').value = r.ro_code; $('pBook').href = '/book.html?ro=' + r.ro_code;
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
  $('pList').innerHTML = [['Billing', r.billing_cycle], ['Bill per cycle', IF.inr(r.bill_amount)], ['Security deposit', IF.inr(r.security_deposit)], ['Booking fee (platform fee)', '₹1,000 one time']]
    .map(([k, v]) => '<div><dt>' + k + '</dt><dd>' + IF.esc(v) + '</dd></div>').join('');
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
<section class="page-hero"><img class="bgimg" id="fBg" src="/hero-1.jpg" alt=""><div class="wrap">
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
  if (c.img) $('fBg').src = c.img;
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
<section class="page-hero"><img class="bgimg" id="cBg" src="/hero-1.jpg" alt=""><div class="wrap">
  <p class="crumb"><a href="/">Home</a><span>/</span><a href="/#categories">Business types</a><span>/</span><span id="crumbName">Category</span></p>
  <span class="cat-ic big" id="cIcon"></span>
  <h1 id="cName">Business category</h1>
  <p class="lede" id="cBlurb"></p>
</div></section>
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
<section class="page-hero"><img class="bgimg" src="/zone-2.jpg" alt=""><div class="wrap">
  <p class="crumb"><a href="/">Home</a><span>/</span><span>For dealers</span></p>
  <h1>Earn monthly space rent from land your fuel station isn't using</h1>
  <p class="lede">Tell us how much open or built-up area you have. Infinch works out the space rent from your oil company's rate card, finds a verified business and handles the paperwork. You invest nothing.</p>
  <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:28px"><a class="btn btn-amber" href="#form">Submit my fuel station {ICON['arrow']}</a><a class="btn btn-wa" href="{WA}Hello%20Infinch%2C%20I%20want%20to%20list%20my%20fuel%20station." target="_blank" rel="noopener">{ICON['wa']} WhatsApp</a></div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="sec-head"><div><span class="kicker">How listing works</span><h2>Four steps to a monthly space rent</h2></div></div>
  <ol class="steps">
    <li class="reveal"><h3>Share details</h3><p>Fill the form with your outlet and the area you can offer.</p></li>
    <li class="reveal"><h3>Get verified</h3><p>The team checks the details and collects photos of the space on WhatsApp.</p></li>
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
  <span class="kicker">Takes two minutes</span><h2 style="margin-bottom:28px">Your fuel station details</h2>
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
    <div class="full form-actions"><button class="btn btn-amber" type="submit">Submit my fuel station</button><a class="btn btn-wa" href="{WA}Hello%20Infinch%2C%20I%20want%20to%20list%20my%20fuel%20station." target="_blank" rel="noopener">{ICON['wa']} Send on WhatsApp instead</a></div>
  </form>
  <p class="muted" style="margin-top:18px">Already listed and received an upload link from Infinch? Open that link to add photos and area for your outlet.</p>
</div></section>
"""
    write("list-your-space.html", head("List your fuel station — Infinch", "Fuel station dealers: list idle land on Infinch and earn monthly space rent worked out from your oil company's rate card. Zero investment.") + body + footer())


# ---------------------------------------------------------------- ABOUT
def about():
    body = f"""{header('about')}
<section class="page-hero"><img class="bgimg" src="/hero-1.jpg" alt=""><div class="wrap">
  <p class="crumb"><a href="/">Home</a><span>/</span><span>About</span></p>
  <h1>Built by people who run fuel networks</h1>
  <p class="lede">India has more than 1.3 lakh fuel outlets on its highways and town roads. Most have open land that earns nothing. Infinch turns that land into ready business locations.</p>
</div></section>
<section class="sec"><div class="wrap f-grid">
  <div class="f-img reveal"><img src="/zone-1.jpg" alt="Business zones around a fuel station" loading="lazy"></div>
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
<section class="sec"><div class="wrap"><div class="cta-band reveal"><img src="/hero-2.jpg" alt="" loading="lazy">
  <h2>Start with one outlet. Grow to a hundred.</h2><p class="lede">Sonipat and Panipat are live. More districts open as dealers join.</p>
  <div class="actions"><a class="btn btn-amber" href="/spaces.html">Find space {ICON['arrow']}</a><a class="btn btn-ghost" href="/list-your-space.html">List your fuel station</a></div>
</div></div></section>
"""
    write("about.html", head("About Infinch — Business space at fuel stations", "Infinch turns idle land at India's fuel stations into ready business locations, with space rent fixed by oil company policy.") + body + footer())


# ---------------------------------------------------------------- CONTACT
def contact():
    body = f"""{header('contact')}
<section class="page-hero"><img class="bgimg" src="/zone-2.jpg" alt=""><div class="wrap">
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
      <li><span class="ic">{ICON['pin']}</span><div><span>Office</span><b>Sector 7, Sonipat, Haryana</b></div></li>
    </ul>
  </div>
  {enquiry_form()}
</div></section>
"""
    write("contact.html", head("Contact Infinch", "Contact Infinch for business space at fuel stations: phone, WhatsApp, email and enquiry form.") + body + footer())


# ---------------------------------------------------------------- LEGAL
def legal(fname, title_txt, intro, sections):
    s = "".join(f"<h2>{h}</h2>" + "".join(f"<p>{p}</p>" for p in ps) for h, ps in sections)
    body = f"""{header('')}
<section class="page-hero"><div class="wrap"><p class="crumb"><a href="/">Home</a><span>/</span><span>{title_txt}</span></p><h1>{title_txt}</h1><p class="lede">{intro}</p></div></section>
<section class="sec"><div class="wrap prose">{s}<p class="muted" style="margin-top:40px">Last updated: December 2026. Questions: <a class="link" href="mailto:{EMAIL}">{EMAIL}</a></p></div></section>
"""
    write(fname, head(f"{title_txt} — Infinch", intro) + body + footer())


def legal_pages():
    legal("terms.html", "Terms and conditions", "The terms for using infinch.com, joining a plan, bidding for and booking space at a fuel station.", [
        ("1. About these terms", ["These terms apply to everyone who uses infinch.com: visitors, businesses looking for space (\"members\"), and fuel station dealers who list space (\"dealers\"). By using the site, sending an enquiry, joining a plan, placing a bid or paying a booking fee, you accept these terms.", "\"Space\" means the open land or covered area at a fuel retail outlet that is offered on Infinch. \"Space rent\" means the monthly amount payable for using that space. \"Space agreement\" means the written agreement under which a business uses the space."]),
        ("2. What Infinch is", ["Infinch is an independent platform that lists commercial space at fuel retail outlets and connects businesses with that space. Infinch is not an oil company and does not own the outlets listed. Each outlet stays under the control of its oil company and dealer."]),
        ("3. Accounts and plans", ["Infinch offers a Free plan and a paid Pro plan. The features of each plan are listed on the Plans page.", "Sign-in with email or Google will be needed to use member features. You must give true details and keep your sign-in private. One account is for one person or one business.", "Pro is billed in advance for the period you choose. Pro features, limits and price may change; any change applies from your next billing period, and we tell you before it does."]),
        ("4. Listings and space rent", ["Area, space rent, security deposit and other figures shown are indicative and follow the respective oil company's commercial-space policy. Final figures are those written in the space agreement.", "Space rent is shown excluding GST and other taxes, which are payable in addition.", "Photos, maps, due dates and other data are shown as received from dealers and field checks. Infinch updates them regularly but does not guarantee that every detail is current."]),
        ("5. Booking fee and payments", ["A one-time booking fee (platform fee) of ₹1,000 is payable when you book a space. It reserves the space for you once Infinch accepts your request.", "The booking fee is refunded in full if Infinch does not accept your request or the space turns out not to be available. It is not refunded if you withdraw after acceptance, or if verification fails because of false information or an activity that is not allowed.", "Before you start, you pay the first month's space rent (including a one-time onboarding charge, shown before you pay) and the security deposit shown for the outlet. Later space rent is paid in advance for each billing cycle.", "Payments are made only through the payment link or account shared by Infinch. Never pay a dealer or any person in cash on Infinch's behalf."]),
        ("6. Verification before you start", ["Booking and acceptance reserve the space; they do not allow you to start. On arrival, the Infinch team and the oil company verify your identity, business documents and the activity you plan to run.", "You may set up only after this verification is cleared and the space agreement is signed. Infinch or the oil company may refuse an activity that is not safe or not allowed at a fuel station."]),
        ("7. Bidding", ["When more than one business wants the same space, or a space comes up for renewal, Infinch may open a bid round for that space. Bidding is open to verified Pro members.", "The opening amount is the monthly space rent under oil company policy. Each bid is an offer of monthly space rent at or above that amount, and must be higher than the current highest bid.", "A bid round closes at the time shown. The highest valid bid at closing wins, subject to verification and the oil company's approval. Its amount becomes the monthly space rent in the space agreement.", "A bid is binding. The winner must pay the booking fee within 48 hours of the result; if not, the space may be offered to the next highest bidder. Infinch may cancel or restart a bid round that shows errors or unfair bidding."]),
        ("8. Space agreement, due dates and renewal", ["Every space agreement has a start date and an end date. Due dates shown on Infinch are taken from these agreements.", "Near the end date, the current occupant may be offered renewal first, as the oil company's policy allows. A space not renewed may be listed again or put to bidding."]),
        ("9. Permitted use and safety", ["You may run only the business stated in your booking and space agreement. Any change needs fresh written approval.", "Every business must follow the Petroleum Rules, 2002, the norms of the Petroleum and Explosives Safety Organisation (PESO), the oil company's safety rules, and all local laws and licences that apply to the business.", "No open flame, smoking, welding or heat sources inside the hazardous area around dispensers, tank fill points and vents.", "Food businesses (restaurants, dhabas, cloud kitchens and similar) cook on electric appliances only: induction plates, electric griddles and tandoors, microwave ovens, air fryers and electric fryers. LPG, PNG, coal, wood and any open flame are not allowed anywhere on the premises.", "No storage of petroleum products, gas cylinders, fireworks, chemicals or other hazardous goods without written approval.", "Tank fill points, the decantation area, tanker movement, fire-safety equipment and emergency exits must stay clear at all times.", "Infinch or the oil company may stop any activity that breaks these rules, without notice where safety requires it."]),
        ("10. Structures, power and fit-out", ["Only removable structures such as portacabins, containers and kiosks are allowed, with prior approval of their size and position. No permanent construction, digging or change to the outlet is allowed.", "Electrical connections are made only by a licensed electrician through a separate meter or sub-meter approved by the dealer. Electricity, water and other running charges are paid by the business unless the space agreement says otherwise.", "At the end of the agreement, the business removes its structure and returns the space in the condition it was given."]),
        ("11. Dealers", ["Dealers list only space they are entitled to offer under their oil company's policy, and give accurate area, photos and facility details.", "Infinch does not publish dealers' personal phone numbers. All public contact goes through the Infinch team."]),
        ("12. Use of the site", ["Do not give false information, place bids you do not mean to honour, copy or scrape listings, or use the site to contact dealers or members directly to avoid Infinch. Infinch may remove listings, enquiries, bids or accounts that break these terms."]),
        ("13. Content and brand", ["The Infinch name, logo, site design, photos and data belong to Infinch or its partners. You may not reuse them without written permission. Oil company names and marks belong to their owners and are used only to identify outlets."]),
        ("14. Liability", ["Infinch connects businesses with space and supports the paperwork. Each business is responsible for its own goods, staff, customers, licences and insurance at the outlet.", "To the extent the law allows, Infinch is not liable for indirect losses or loss of business, and its total liability for any claim is limited to the fees you paid to Infinch in the three months before the claim."]),
        ("15. Suspension and ending", ["Infinch may suspend an account, plan or booking for a breach of these terms. You may close your account at any time; fees already paid for a running Pro period are not refunded."]),
        ("16. Changes to these terms", ["Infinch may update these terms. The date below shows the latest version. Changes that affect a running booking or space agreement apply only with your consent."]),
        ("17. Law and disputes", ["These terms are governed by the laws of India. Disputes are first raised with Infinch at the contact below; if unresolved, the courts at Sonipat, Haryana have jurisdiction."]),
    ])
    legal("privacy.html", "Privacy", "What Infinch collects when you use the site, and how it is used.", [
        ("What we collect", ["When you send an enquiry or book a space we store your name, mobile number, email, and the details you type, such as company, business type, city and space needed. Dealers who list an outlet also share outlet details and photos.", "When sign-in launches, we will also store your account email, your plan, saved locations and pin codes, and any bids you place."]),
        ("How we use it", ["To reply to your enquiry, match you with outlets, run bookings and bid rounds, verify businesses with the oil company, and arrange the space agreement. Payments are processed by the payment provider; Infinch does not store card or bank details. We do not sell your details."]),
        ("Dealer details", ["Infinch does not publish dealers' personal phone numbers. All public contact goes through the Infinch team."]),
        ("Your choices", [f"To see, correct or delete what we hold about you, email {EMAIL} or call {PHONE_TXT}."]),
    ])



# ---------------------------------------------------------------- PLANS
def plans():
    free = ["Browse every live outlet on the map", "Search by district, business type and pin code", "Save up to 10 locations and 10 pin codes", "Send enquiries and book a space", "Space rent and photos for each outlet"]
    pro = ["Everything in Free", "Unlimited saved locations and pin codes", "Due-date calendar: when every occupied space's agreement ends", "Alerts when a space in your pin codes falls free or comes up for renewal", "Bid for spaces when several businesses want the same site", "Updated occupancy data for every outlet", "Priority site visits and one account manager for multi-location rollouts"]
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    body = f"""{header('plans')}
<section class="page-hero"><div class="wrap">
  <p class="crumb"><a href="/">Home</a><span>/</span><span>Plans</span></p>
  <span class="kicker">Plans</span>
  <h1>Start free. Go Pro to bid and plan ahead.</h1>
  <p class="lede">Free covers finding and booking a space. Pro is for businesses opening several locations: see when spaces fall due, track more pin codes, and bid when a site is in demand.</p>
</div></section>
<section class="sec"><div class="wrap">
  <div class="plans">
    <article class="plan"><h2>Free</h2><p class="plan-price">₹0</p><p class="muted">For a business looking for one or a few spaces.</p><ul class="ticks">{li(free)}</ul><a class="btn btn-ghost" href="/spaces.html">Find space</a></article>
    <article class="plan pro"><span class="plan-tag">Launching soon</span><h2>Pro</h2><p class="plan-price">Price at launch</p><p class="muted">For chains, fleets and brands rolling out across many locations.</p><ul class="ticks">{li(pro)}</ul><a class="btn btn-amber" href="#waitlist">Join the Pro waitlist</a></article>
  </div>
  <p class="muted" style="margin-top:24px">Booking any space carries a one-time booking fee (platform fee) of ₹1,000. Sign-in with email or Google is coming soon; until then, every Free feature is open without an account.</p>
</div></section>
<section class="sec band"><div class="wrap two">
  <div><h2>How bidding works</h2><ol class="steps-list">
    <li>A space gets interest from more than one business, or comes up for renewal.</li>
    <li>Infinch opens a timed bid round. The opening amount is the space rent under oil company policy.</li>
    <li>Verified Pro members bid monthly space rent at or above that amount.</li>
    <li>The highest valid bid at closing wins, after verification and oil company approval.</li>
    <li>The winner pays the booking fee within 48 hours and the space agreement is signed.</li>
  </ol></div>
  <div><h2>Due dates</h2><p class="lede" style="margin-top:16px">Every space agreement has an end date. Pro shows these dates for all occupied spaces in your pin codes, so you can plan your next location before it falls free.</p><p style="margin-top:16px"><a class="link" href="/terms.html">Read the full terms</a></p></div>
</div></section>
<section class="sec" id="waitlist" style="scroll-margin-top:110px"><div class="wrap contact-grid">
  <div><span class="kicker">Pro waitlist</span><h2>Get Pro first</h2><p class="lede" style="margin-top:16px">Tell us how many locations you plan. The team calls you before Pro opens.</p></div>
  {enquiry_form()}
</div></section>
"""
    js = """
document.addEventListener('DOMContentLoaded', () => {
  const sel = document.querySelector('select[name="format"]');
  if (sel) { const o = document.createElement('option'); o.textContent = 'Pro plan waitlist'; sel.prepend(o); sel.value = 'Pro plan waitlist'; }
});"""
    write("plans.html", head("Plans — Infinch", "Free and Pro plans on Infinch: find and book space free, or go Pro for unlimited pin codes, due-date calendar and bidding.") + body + footer("", js))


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
      <p class="lede" style="margin-top:12px">Takes two minutes. After you confirm, pay the ₹1,000 booking fee and the space is reserved for you while verification and the space agreement are completed.</p>

      <form class="book-form" id="bookForm" novalidate>
        <p style="position:absolute;left:-9999px" aria-hidden="true"><label>Leave empty <input name="website" tabindex="-1" autocomplete="off"></label></p>
        <fieldset class="panel form-grid"><legend>1. Your details</legend>
          <label class="fld">Your name<input name="name" required autocomplete="name"></label>
          <label class="fld">Mobile<input name="phone" type="tel" required autocomplete="tel" inputmode="tel" placeholder="10-digit mobile"></label>
          <label class="fld">Email<input name="email" type="email" autocomplete="email" placeholder="For the booking receipt"></label>
          <label class="fld">Company or shop name<input name="company" autocomplete="organization"></label>
        </fieldset>
        <fieldset class="panel form-grid"><legend>2. Your work</legend>
          <label class="fld">What will you run here?<select name="business_type" required>{fopts}</select></label>
          <label class="fld">How long do you need it?<select name="duration" required><option value="">Choose</option><option>1–3 months</option><option>3–6 months</option><option>6–11 months</option><option>1–3 years</option><option>3–5 years</option></select></label>
          <label class="fld">Start from<input name="start_date" type="date"></label>
          <label class="fld">Area you need (sq ft)<input name="size" inputmode="numeric" id="sizeField"></label>
          <label class="fld full">Describe the work<textarea name="message" placeholder="e.g. Grocery dark store with 6 delivery bikes, open 7 am to 11 pm"></textarea></label>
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
              <label class="opt"><input type="radio" name="structure_route" value="Connect me to a structure maker"><span><b>Connect me to a structure maker</b><small>Portacabin and container fabricators who build and install on site.</small></span></label>
            </div>
            <div class="partner" id="partner"></div>
          </div>
        </fieldset>
        <fieldset class="panel conditions"><legend>4. Booking conditions</legend>
          <ol>
            <li><b>Booking.</b> The space is reserved once the booking fee is paid and Infinch accepts your request.</li>
            <li><b>Verification before you start.</b> On arrival, the Infinch team and the oil company verify your identity, business documents and the activity you plan to run. You may set up only after this verification is cleared and the space agreement is signed with the oil company.</li>
            <li><b>Approved activity only.</b> You may run only the business stated in this booking. Any change needs fresh approval.</li>
            <li><b>Safety and statutory compliance.</b> All work must follow the Petroleum Rules, 2002, PESO norms and the oil company's safety rules. No open flame, smoking, welding or heat sources near dispensers, tank fill points or vents; food businesses cook on electric appliances only (induction plate, electric griddle, microwave), with no LPG, coal or open flame anywhere on the premises; no storage of petroleum, LPG cylinders, fireworks or other hazardous goods without written approval; tank fill points, the decantation area, fire equipment and exits stay clear at all times.</li>
            <li><b>Right to stop work.</b> Infinch or the oil company may stop any activity that breaks these conditions.</li>
          </ol>
        </fieldset>
        <label class="agree"><input type="checkbox" id="agree" required><span>I have read the booking conditions and the <a class="link" href="/terms.html" target="_blank">terms</a>, and I agree to them.</span></label>
        <label class="agree"><input type="checkbox" id="agree2" required><span>I will run only the business stated above and follow the Petroleum Rules, 2002, PESO norms and the oil company's safety rules.</span></label>
        <div class="form-msg" id="bookMsg" role="status" aria-live="polite"></div>
        <button class="btn btn-amber btn-lg" type="submit">Confirm and continue to payment {ICON['arrow']}</button>
      </form>

      <div class="panel pay" id="pay" hidden>
        <span class="kicker">Step 2 of 2</span>
        <h2>Pay the booking fee</h2>
        <p class="lede" style="margin:10px 0 18px">Your booking request is saved. Reference <b class="g" id="refCode"></b>. Keep it for any call or WhatsApp.</p>
        <div class="pay-amt"><span>Booking fee</span><b>₹1,000</b></div>
        <div id="payAction"></div>
        <p class="muted" style="margin-top:16px">After payment the team calls within one working day to schedule your on-site verification. You can set up only after verification is cleared and the licence is signed.</p>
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
  $('bsList').innerHTML = [['Area on offer', IF.fmtNum(r.area_sqft) + ' sq ft'], ['Monthly space rent', IF.inr(r.monthly_fee)], ['Security deposit', IF.inr(r.security_deposit)],
    ['First month', IF.inr(Math.round(r.monthly_fee * 1.25)) + ' incl. onboarding'], ['Booking fee now', '₹1,000']].map(([k, v]) => '<div><dt>' + k + '</dt><dd>' + IF.esc(v) + '</dd></div>').join('');
  try { const ph = await IF.photos(r.ro_code); const o = ph.find(p => p.category === 'OFFER') || ph[0];
    $('bsPh').innerHTML = o ? '<img src="' + IF.esc(IF.photoUrl(o.storage_path)) + '" alt="' + IF.esc(o.caption || name) + '">' : IF.placeholder(r.ro_name, 2);
  } catch (e) { $('bsPh').innerHTML = IF.placeholder(r.ro_name, 2); }
  const wa = t => IF.waLink(t); $('bsWa').href = wa('Hello Infinch, I want to book space at ' + name + ' (code ' + r.ro_code + ').');
  // covered structure options
  const P = C.STRUCTURE_PARTNER || {};
  const partnerHtml = (P.name || P.phone || P.website)
    ? '<div class="partner-box"><b>' + IF.esc(P.name || 'Structure partner') + '</b>' + (P.phone ? '<a href="tel:' + IF.esc(P.phone) + '">' + IF.esc(P.phone) + '</a>' : '') + (P.website ? '<a target="_blank" rel="noopener" href="' + IF.esc(P.website) + '">' + IF.esc(P.website.replace(/^https?:\\/\\//, '')) + '</a>' : '') + '</div>'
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
    if (!v('duration')) return msg('err', 'Choose how long you need the space.');
    if (!$('agree').checked || !$('agree2').checked) return msg('err', 'Tick both boxes to accept the booking conditions and safety rules.');
    const ref = 'INF-' + r.ro_code + '-' + Math.random().toString(36).slice(2, 7).toUpperCase();
    const covered = v('space_need') === 'Covered structure';
    const row = { kind: 'booking', name: v('name'), phone, email: v('email'), company: v('company'), ro_code: r.ro_code, city: r.district,
      space_format: v('business_type'), business_type: v('business_type'), duration: v('duration'), start_date: v('start_date'), size_needed: v('size'),
      space_need: v('space_need'), structure_route: covered ? v('structure_route') : null, message: v('message'),
      details: { ref, outlet: name, monthly_fee: r.monthly_fee, area_sqft: r.area_sqft }, page: location.pathname + location.search };
    const btn = f.querySelector('button[type="submit"]'); btn.disabled = true;
    const { error } = await window.sb.from('enquiries').insert(row);
    btn.disabled = false;
    if (error) return msg('err', 'Could not save the booking right now. Send it on WhatsApp instead, or call +91 99103 25203.');
    f.hidden = true; $('pay').hidden = false; $('refCode').textContent = ref;
    const waText = 'Hello Infinch, booking reference ' + ref + ' for ' + name + '. Name: ' + row.name + ', mobile: ' + phone + '.';
    $('payAction').innerHTML = C.PAYMENT_LINK
      ? '<a class="btn btn-amber btn-lg" target="_blank" rel="noopener" href="' + IF.esc(C.PAYMENT_LINK) + '">Pay ₹1,000 now</a><p class="muted" style="margin-top:10px">Write reference ' + ref + ' in the payment note.</p>'
      : '<div class="partner-box empty"><b>Online payment opens shortly</b><span>The team will call you with the payment link. To speed it up, send your reference on WhatsApp.</span></div><a class="btn btn-wa btn-lg" style="margin-top:14px" target="_blank" rel="noopener" href="' + wa(waText) + '">Send reference on WhatsApp</a>';
    $('pay').scrollIntoView({ behavior: 'smooth', block: 'start' });
  });
});"""
    write("book.html", head("Book space — Infinch", "Book business space at a fuel station: share your details, choose open space or a covered structure, and pay the booking fee.") + body + footer("", js))


if __name__ == "__main__":
    home(); spaces(); outlet(); fmt_page(); category(); dealers(); about(); contact(); legal_pages(); plans(); book()
