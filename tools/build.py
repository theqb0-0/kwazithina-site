#!/usr/bin/env python3
"""Builds every page of the KwaziThina Publishers site into ../site.

The pages are plain HTML, so they load fully even when JavaScript is slow or switched off.
Books, authors, news, the gallery, events and partners come from the JSON files in
site/content (edited in Pages CMS). Cloudflare runs this script on every change:
build command  python3 tools/build.py
"""
from pathlib import Path
import html
import json
import re
from datetime import date
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
CONTENT = SITE / "content"
DOMAIN = "https://kwazithina.co.za"
VERSION = "2"
TODAY = date.today()

NAME = "KwaziThina Publishers"
DESCRIPTOR = "African Independent Publishing and Literary Development House"
SLOGAN = "Let Africa Tell Her Stories."
POSITIONING = ("Advancing African literature, developing literary voices, preserving knowledge and creating platforms "
               "through which African stories and intellectual expression can reach the world.")
EMAIL = "info@kwazithina.co.za"
WA = "27614461891"
WA_SHOW = "+27 61 446 1891"
TEL = "+27793061668"
TEL_SHOW = "+27 79 306 1668"
ADDRESS = "Mzintlava A/A, Luqoqweni Section C, Lusikisiki, Eastern Cape, 4820"

ICONS = {
 "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 "back": '<path d="M19 12H5"/><path d="m12 19-7-7 7-7"/>',
 "pen": '<path d="M12 20h9"/><path d="M16.376 3.622a1 1 0 0 1 3.002 3.002L7.368 18.635a2 2 0 0 1-.855.506l-2.872.838a.5.5 0 0 1-.62-.62l.838-2.872a2 2 0 0 1 .506-.854z"/>',
 "book": '<path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/>',
 "cap": '<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>',
 "hands": '<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
 "plus": '<path d="M5 12h14"/><path d="M12 5v14"/>',
 "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
 "pin": '<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
 "chat": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
 "cal": '<path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/>',
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 "award": '<path d="m15.477 12.89 1.515 8.526a.5.5 0 0 1-.81.47l-3.58-2.687a1 1 0 0 0-1.197 0l-3.586 2.686a.5.5 0 0 1-.81-.469l1.514-8.526"/><circle cx="12" cy="8" r="6"/>',
 "mic": '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><path d="M12 19v3"/>',
 "feather": '<path d="M12.67 19a2 2 0 0 0 1.416-.588l6.154-6.172a6 6 0 0 0-8.49-8.49L5.586 9.914A2 2 0 0 0 5 11.328V18a1 1 0 0 0 1 1z"/><path d="M16 8 2 22"/><path d="M17.5 15H9"/>',
 "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
 "menu": '<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h16"/>',
 "down": '<path d="m6 9 6 6 6-6"/>',
 "star": '<path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z"/>',
 "out": '<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
 "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.59 13.51 6.83 3.98"/><path d="m15.41 6.51-6.82 3.98"/>',
 "facebook": '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
 "instagram": '<rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><path d="M17.5 6.5h.01"/>',
 "youtube": '<path d="M2.5 17a24.12 24.12 0 0 1 0-10 2 2 0 0 1 1.4-1.4 49.56 49.56 0 0 1 16.2 0A2 2 0 0 1 21.5 7a24.12 24.12 0 0 1 0 10 2 2 0 0 1-1.4 1.4 49.55 49.55 0 0 1-16.2 0A2 2 0 0 1 2.5 17"/><path d="m10 15 5-3-5-3z"/>',
 "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/>',
}

def ic(name):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[name]}</svg>'

def e(s):
    return html.escape(str(s or ""), quote=True)

def exists(url):
    return bool(url) and url.startswith("/") and (SITE / url.lstrip("/")).is_file()

def ph(name, label, cls="", extra=""):
    """A photo slot: shows /assets/photos/<name>.jpg, or the brand pattern and a label until that file exists."""
    src = f"/assets/photos/{name}.jpg"
    if exists(src):
        return f'<div class="ph has-img {cls}" style="--img:url(\'{src}\'){extra}" role="img" aria-label="{e(label)}"></div>'
    return (f'<div class="ph {cls}" style="{extra.lstrip(";")}" role="img" aria-label="{e(label)}">'
            f'<span class="ph-label" aria-hidden="true">Photo: {e(label)} ({name}.jpg)</span></div>')

def wash_img(name):
    src = f"/assets/photos/{name}.jpg"
    style = f' style="--img:url(\'{src}\')"' if exists(src) else ""
    return f'<div class="wash-img"{style} aria-hidden="true"></div>'

def todo(text):
    return f'<mark class="todo">[{e(text)}]</mark>'

def paras(text):
    return "".join(f"<p>{e(p.strip())}</p>" for p in re.split(r"\n\s*\n", text or "") if p.strip())

def fmt_date(s, with_day=True):
    try:
        d = date.fromisoformat(s)
    except (TypeError, ValueError):
        return ""
    return f"{d.day} {d:%B %Y}" if with_day else f"{d:%B %Y}"

def load(name):
    p = CONTENT / f"{name}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []

def slugify(s):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", str(s).lower().replace("'", ""))).strip("-")

def money(n):
    return f"R{int(n):,}".replace(",", " ")

# ---------------------------------------------------------------- content

BOOKS = [b for b in load("books") if b.get("title")]
for b in BOOKS:
    b["slug"] = b.get("slug") or slugify(b["title"])
    b["pages"] = [s.strip() for s in (b.get("author_pages") or "").split(",") if s.strip()]
AUTHORS = [a for a in load("authors") if a.get("name")]
for a in AUTHORS:
    a["slug"] = a.get("slug") or slugify(a["name"])
AUTH = {a["slug"]: a for a in AUTHORS}
NEWS = sorted([n for n in load("news") if n.get("title")], key=lambda n: n.get("date") or "", reverse=True)
for n in NEWS:
    n["slug"] = n.get("slug") or slugify(n["title"])
EVENTS = sorted([v for v in load("events") if v.get("title") and (v.get("date") or "") >= TODAY.isoformat()], key=lambda v: v["date"])
GALLERY = [g for g in load("gallery") if g.get("title") and g.get("photos")]
PARTNERS = [p for p in load("partners") if p.get("name")]

CATS = [("fiction", "Fiction"), ("nonfiction", "Non-fiction"), ("memoir", "Memoir"), ("poetry", "Poetry"),
        ("children", "Children's books"), ("teen", "Teen anthologies")]
CAT_NAME = dict(CATS)
STATUS = {"available": ("Available", "ok"), "enquire": ("Price on request", "ask"),
          "coming-soon": ("Coming soon", "soon"), "out-of-stock": ("Out of stock", "off")}
NEWS_CATS = [("announcement", "Announcements"), ("book-release", "Book releases"), ("author", "Author features"),
             ("festival", "Festival updates"), ("research", "Research and language"), ("partnership", "Partnerships"),
             ("event", "Literary events"), ("recognition", "Recognition"), ("feature", "In the media"), ("programme", "Programmes")]
NEWS_CAT = dict(NEWS_CATS)

SOCIAL = [
    ("facebook", "Facebook", "https://www.facebook.com/KwaziThina"),
    ("instagram", "Instagram", "https://www.instagram.com/kwazithinapublishers/"),
    ("youtube", "YouTube", "https://www.youtube.com/@kwazithinapublishing"),
    ("linkedin", "LinkedIn", "https://www.linkedin.com/company/kwazithina-publishers-ktp/"),
]

LD = "/literary-development/"
PROGRAMMES = [
    (LD, "Literary Development", "All our programmes, and our work in schools"),
    (LD + "atabi/", "Africa Teen Authors Book Initiative (ATABI)", "Young African writers, published since 2021"),
    (LD + "funda-mpondo/", "Funda Mpondo", "Where African stories, knowledge and languages meet the world"),
    (LD + "lit-gala/", "KTP Lit Gala", "Literary recognition and celebration"),
]

# ---------------------------------------------------------------- page frame

def header(path):
    def cur(p, exact=False):
        on = path == p if exact else path.startswith(p)
        return ' aria-current="page"' if on else ""
    in_ld = path.startswith(LD)
    dd = "".join(f'<a href="{u}"{" aria-current=page" if path == u else ""}>{e(t)}<span>{e(s)}</span></a>' for u, t, s in PROGRAMMES)
    mob_ld = "".join(f'<a class="sub" href="{u}">{e(t)}</a>' for u, t, s in PROGRAMMES[1:])
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
<div class="wrap head-in">
<a class="brand" href="/" aria-label="{NAME}, home"><span class="mark"><img src="/assets/img/ktp-mark-clean.png" alt="" width="52" height="38"></span><span class="lock"><b>KwaziThina Publishers</b><small>Let Africa tell her stories.</small></span></a>
<nav class="nav" aria-label="Main">
<a href="/"{cur("/", True)}>Home</a>
<a href="/about/"{cur("/about/")}>About KTP</a>
<a href="/publishing/"{cur("/publishing/")}>Publishing</a>
<a href="/books/"{cur("/books/")}>Our Books</a>
<a href="/authors/"{cur("/authors/")}>Our Authors</a>
<details class="dd{" is-current" if in_ld else ""}"><summary>Literary Development {ic("down")}</summary><div class="dd-panel">{dd}</div></details>
<a href="/news/"{cur("/news/")}>News &amp; Insights</a>
<a href="/contact/"{cur("/contact/")}>Contact</a>
</nav>
<a class="btn btn-red btn-sm head-cta" href="/publishing/#enquire">Publish With Us</a>
<details class="mob"><summary aria-label="Open the menu">{ic("menu")} Menu</summary>
<nav class="mob-panel" aria-label="Main">
<a href="/">Home</a>
<a href="/about/">About KTP</a>
<a href="/publishing/">Publishing</a>
<a href="/books/">Our Books</a>
<a href="/authors/">Our Authors</a>
<a href="{LD}">Literary Development</a>
{mob_ld}
<a href="/news/">News &amp; Insights</a>
<a href="/gallery/">Gallery</a>
<a href="/contact/">Contact</a>
<a class="btn btn-red" href="/publishing/#enquire">Publish With Us {ic("arrow")}</a>
</nav></details>
</div>
</header>'''

def footer():
    soc = "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{NAME} on {n}">{ic(k)}</a>' for k, n, u in SOCIAL)
    return f'''<footer class="site-foot">
<div class="wrap">
<div class="foot-grid">
<div>
<div class="foot-brand lockup"><span class="mark"><img src="/assets/img/ktp-mark-clean.png" alt="" width="76" height="55"></span><span class="lock"><b>KwaziThina Publishers</b><small>Let Africa tell her stories.</small></span></div>
<p class="foot-desc">{DESCRIPTOR}</p>
<p>{POSITIONING}</p>
<div class="socials">{soc}</div>
</div>
<div><h2>KTP</h2><ul>
<li><a href="/about/">About KTP</a></li><li><a href="/publishing/">Publishing</a></li><li><a href="/books/">Our Books</a></li><li><a href="/authors/">Our Authors</a></li><li><a href="/news/">News &amp; Insights</a></li><li><a href="/gallery/">Gallery</a></li>
</ul></div>
<div><h2>Literary Development</h2><ul>
<li><a href="{LD}atabi/">ATABI</a></li><li><a href="{LD}funda-mpondo/">Funda Mpondo</a></li><li><a href="{LD}funda-mpondo/#research-day">Funda Mpondo Research Day</a></li><li><a href="{LD}funda-mpondo/#esigela">Esigela SA</a></li><li><a href="{LD}lit-gala/">KTP Lit Gala</a></li><li><a href="{LD}#schools">Schools and reading</a></li>
</ul></div>
<div><h2>Get in touch</h2><ul>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><a href="tel:{TEL}">{TEL_SHOW}</a></li>
<li><a href="https://wa.me/{WA}">WhatsApp {WA_SHOW}</a></li>
<li>{e(ADDRESS)}</li>
</ul></div>
</div>
<div class="foot-bottom"><span>&copy; <span data-year>{TODAY.year}</span> {NAME}. All rights reserved.</span><span><a href="/privacy/">Privacy</a> &middot; <a href="/contact/">Contact</a></span></div>
</div>
</footer>

<a class="wa" href="https://wa.me/{WA}?text={quote("Hello KwaziThina, ")}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp"><svg class="wa-ic" viewBox="0 0 24 24" width="30" height="30" fill="currentColor" aria-hidden="true" focusable="false"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg></a>'''

ORG_LD = {
    "@context": "https://schema.org", "@type": "Organization", "name": NAME, "alternateName": "KTP",
    "description": f"{DESCRIPTOR}. {POSITIONING}", "slogan": SLOGAN, "url": DOMAIN + "/", "logo": DOMAIN + "/icon-512.png",
    "email": EMAIL, "telephone": TEL, "foundingDate": "2019",
    "founder": {"@type": "Person", "name": "Nomawele Njongo"},
    "address": {"@type": "PostalAddress", "streetAddress": "Mzintlava A/A, Luqoqweni Section C", "addressLocality": "Lusikisiki",
                "addressRegion": "Eastern Cape", "postalCode": "4820", "addressCountry": "ZA"},
    "sameAs": [u for k, n, u in SOCIAL],
}

def page(path, title, desc, body, image="/og-image.jpg", ld=None, kind="website"):
    full_title = title if title.startswith("KwaziThina") else f"{title} | {NAME}"
    url = DOMAIN + path
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (ld or []))
    return f'''<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#E4040C">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/icon-192.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/source-sans-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={VERSION}">
{ld_html}</head>
<body>
{header(path)}
<main id="main">
{body}
</main>
{footer()}
<script src="/assets/js/site.js?v={VERSION}" defer></script>
</body>
</html>
'''

def crumbs_html(crumbs):
    return '<nav class="crumbs" aria-label="You are here">' + '<span aria-hidden="true">/</span>'.join(
        f'<a href="{u}">{e(t)}</a>' for u, t in crumbs) + "</nav>" if crumbs else ""

def page_hero(kicker, title, lead, photo, tone="", crumbs=None, btns="", extra=""):
    return f'''<section class="page-hero wash {tone}">{wash_img(photo)}
<div class="wrap">{crumbs_html(crumbs)}<p class="kicker mt-s">{kicker}</p><h1>{title}</h1><p class="lead">{lead}</p>{extra}{btns}</div></section>'''

def cta_band(color="sec-ink", title="Let Africa Tell Her Stories.", text="Publish with us, bring a programme to your school, or partner with KTP.",
             btns=None):
    btns = btns or [("Publish With Us", "/publishing/#enquire", "btn-red"), ("Partner with KTP", "/contact/?topic=partnerships", "btn-ghost")]
    b = "".join(f'<a class="btn {c}" href="{h}">{e(t)} {ic("arrow") if i == 0 else ""}</a>' for i, (t, h, c) in enumerate(btns))
    return f'''<section class="sec-tight"><div class="wrap"><div class="cta-band {color}" data-rv>
<div><h2>{title}</h2><p class="lead">{text}</p></div>
<div class="btns">{b}</div>
</div></div></section>'''

def sec_head(kicker, title, lead="", btn="", kcls=""):
    return (f'<div class="sec-head"><div><p class="kicker {kcls}">{kicker}</p><h2>{title}</h2>'
            + (f'<p class="lead">{lead}</p>' if lead else "") + f'</div>{btn}</div>')

def on_page(links):
    return ""  # section tab bar removed at the owner's request; anchors still work

# ---------------------------------------------------------------- shared blocks

PILLARS = [
    ("red", "pen", "A", "Independent Publishing", "/publishing/",
     "From manuscript to a finished book in readers' hands.",
     ["Manuscript development, editing and proofreading", "Book design and typesetting", "Publishing and production", "Author support and book marketing"]),
    ("blue", "cap", "B", "Literary Development", LD,
     "Growing readers and writers, from classrooms to continents.",
     ["Africa Teen Authors Book Initiative (ATABI)", "Funda Mpondo's educational work and Esigela SA", "Reading and writing programmes in schools", "Author development and mentorship"]),
    ("yellow", "feather", "C", "Research, Language and Heritage", LD + "funda-mpondo/#research-day",
     "Recording and advancing African knowledge and languages.",
     ["Funda Mpondo Research Day", "Indigenous language development", "Documentation of cultural knowledge", "Mpondoland heritage and oral traditions"]),
    ("ink", "globe", "D", "Literary Platforms and International Exchange", LD + "funda-mpondo/#festival",
     "Stages where African writers meet readers and the world.",
     ["Funda Mpondo International Literary Festival", "Literary conversations and book engagements", "Cultural exchange", "KTP Lit Gala"]),
]

PILLAR_PIC = {"red": "publish", "blue": "schools", "yellow": "heritage", "ink": "conversations"}

def pillars():
    out = []
    for col, icon, letter, title, href, lead, items in PILLARS:
        lis = "".join(f"<li>{ic('check')}<span>{e(x)}</span></li>" for x in items)
        out.append(f'''<a class="pillar pillar-{col}" style="--img:url('/assets/photos/{PILLAR_PIC[col]}.jpg')" href="{href}" data-rv><span class="pl-top"><span class="p-ic">{ic(icon)}</span></span>
<h3>{e(title)}</h3><p>{e(lead)}</p><ul>{lis}</ul><span class="p-go">Find out more {ic("arrow")}</span></a>''')
    return f'<div class="pillars">{"".join(out)}</div><p class="pillars-note">Four connected parts of one mandate: to publish, develop, preserve and share African stories and knowledge.</p>'

def cover_html(b, cls=""):
    img = b.get("cover") or ""
    if exists(img):
        return f'<div class="cover has-img {cls}" style="--img:url(\'{e(img)}\')" role="img" aria-label="Cover of {e(b["title"])}"></div>'
    colours = ["#E4040C", "#1436CD", "#17171A", "#B97E14"]
    c = colours[sum(map(ord, b["title"])) % 4]
    return (f'<div class="cover {cls}" style="--c:{c}" role="img" aria-label="Cover of {e(b["title"])}"><div class="cover-fake"><b>{e(b["title"])}</b>'
            f'<span>{e(b.get("author") or NAME)}</span></div></div>')

def price_html(b):
    if not b.get("price"):
        return ""
    if b.get("sale_price"):
        return f'{money(b["sale_price"])}<s>{money(b["price"])}</s>'
    return money(b["price"])

def buy(b):
    if b.get("status") in ("coming-soon", "out-of-stock"):
        msg = f'Hello KwaziThina, please let me know when "{b["title"]}" is available.'
        return ("https://wa.me/" + WA + "?text=" + quote(msg), "Ask to be told", True)
    link = b.get("buy_link") or ""
    if link.startswith("https://") and b.get("status") != "enquire":
        return (link, "Buy online", True)
    msg = f'Hello KwaziThina, I would like to order "{b["title"]}".'
    return ("https://wa.me/" + WA + "?text=" + quote(msg), "Order on WhatsApp" if b.get("price") else "Enquire about this book", True)

def status_html(b):
    label, cls = STATUS.get(b.get("status") or "available", STATUS["available"])
    return f'<span class="status st-{cls}">{label}</span>'

def fmt_label(b):
    return "eBook" if b.get("format") == "ebook" else "Print"

def book_card(b):
    tags = " ".join(filter(None, [b.get("category"), "ebook" if b.get("format") == "ebook" else "print"]))
    href = f'/books/{b["slug"]}/'
    p = price_html(b)
    return f'''<article class="book" data-tags="{e(tags)}">
<a class="book-open" href="{href}" aria-label="{e(b["title"])}: details">{cover_html(b)}</a>
<p class="book-meta"><span class="fmt">{fmt_label(b)}</span>{status_html(b)}</p>
<h3><a href="{href}">{e(b["title"])}</a></h3>
{f'<p class="by">{e(b["author"])}</p>' if b.get("author") else ""}
{f'<p class="cost">{p}</p>' if p else ""}
<a class="link-arrow" href="{href}">View book {ic("arrow")}</a>
</article>'''

def author_visual(a, cls=""):
    if exists(a.get("photo")):
        return f'<div class="ph has-img a-photo {cls}" style="--img:url(\'{e(a["photo"])}\')" role="img" aria-label="Portrait of {e(a["name"])}"></div>'
    books = books_by(a["slug"])
    if books and exists(books[0].get("cover")):
        return f'<div class="a-photo a-cover {cls}" aria-hidden="true"><div class="cover has-img" style="--img:url(\'{e(books[0]["cover"])}\')"></div></div>'
    initials = "".join(w[0] for w in a["name"].split()[:2])
    return f'<div class="a-photo mono {cls}" aria-hidden="true"><span>{e(initials)}</span></div>'

def books_by(slug):
    return [b for b in BOOKS if slug in b["pages"]]

def author_card(a):
    n = len(books_by(a["slug"]))
    return f'''<a class="acard" href="/authors/{a["slug"]}/" data-rv>{author_visual(a)}<div class="ac-body"><h3>{e(a["name"])}</h3><p>{e(a.get("role"))}</p>
<span class="ac-n">{n} {"title" if n == 1 else "titles"} with KTP</span></div></a>'''

def news_card(n, h="h3"):
    img = n.get("image") or ""
    is_cover = "/covers/" in img
    pic = (f'<div class="nc-img{" is-cover" if is_cover else ""}"><img src="{e(img)}" alt="{e(n.get("image_alt"))}" loading="lazy"></div>' if exists(img) else "")
    cat = NEWS_CAT.get(n.get("category"), "News")
    return f'''<article class="news-card" data-tags="{e(n.get("category"))}">{pic}<div class="nc-body">
<p class="nc-meta"><span>{e(cat)}</span><time datetime="{e(n.get("date"))}">{fmt_date(n.get("date"))}</time></p>
<{h}><a href="/news/{n["slug"]}/">{e(n["title"])}</a></{h}><p>{e(n.get("summary"))}</p>
<a class="link-arrow" href="/news/{n["slug"]}/">Read more {ic("arrow")}</a></div></article>'''

def events_block():
    if not EVENTS:
        return f'<p class="empty">New dates are announced here first. Follow us on <a href="{SOCIAL[0][2]}" target="_blank" rel="noopener">Facebook</a> for updates.</p>'
    items = "".join(f'''<article class="event" data-date="{e(v["date"])}"><time datetime="{e(v["date"])}"><b>{date.fromisoformat(v["date"]).day}</b>{date.fromisoformat(v["date"]):%b %Y}</time>
<div><h3>{e(v["title"])}</h3><p class="muted">{e(v.get("place"))}</p>{f"<p>{e(v.get('details'))}</p>" if v.get("details") else ""}
{f'<a class="link-arrow" href="{e(v["link"])}" target="_blank" rel="noopener">Find out more {ic("arrow")}</a>' if (v.get("link") or "").startswith("https://") else ""}</div></article>''' for v in EVENTS)
    return f'<div class="events">{items}</div>'

PGROUPS = [("strategic", "Strategic partners"), ("programme", "Programme partners"), ("institutional", "Institutional collaborators"),
           ("exhibitor", "Exhibitors and supporters"), ("media", "Media and knowledge partners")]

def partners_block():
    """One cluster of partner logos; anyone without a logo is named in a single line under it."""
    order = [g for g, _ in PGROUPS]
    seen, logos, names = set(), [], []
    for p in sorted(PARTNERS, key=lambda p: order.index(p["group"]) if p.get("group") in order else 99):
        logo = p.get("logo")
        if exists(logo):
            if logo not in seen:
                seen.add(logo)
                logos.append(f'<li><img src="{e(logo)}" alt="{e(p["name"])}" loading="lazy"></li>')
        else:
            names.append(e(p["name"]))
    also = f'<p class="logo-also">Also with us: {", ".join(names)}.</p>' if names else ""
    return f'<div class="logo-wall"><ul>{"".join(logos)}</ul></div>{also}'

MILESTONES = [
    ("2019", "KTP is established in Luqoqweni, Lusikisiki, Mpondoland."),
    ("2021", "The Africa Teen Authors Book Initiative (ATABI) begins."),
    ("2022", "Funda Mpondo is founded, and reading and writing work in schools begins."),
    ("2023", "The inaugural KTP Lit Gala, Radisson Blu, Sandton."),
    ("2024", "ATABI publishes in English and French. Second KTP Lit Gala."),
    ("2026", "Participating publisher in the DSAC Publishing Hub."),
]

def milestones():
    return '<ol class="milestones">' + "".join(f'<li data-rv><b>{y}</b><span>{e(t)}</span></li>' for y, t in MILESTONES) + "</ol>"

# ---------------------------------------------------------------- home

def home():
    order = ["Bank Your Story", "Zagqotsa Iincwadi", "Imivila Yemphilo", "Unspoken Shame"]
    featured = sorted([b for b in BOOKS if b.get("featured")], key=lambda b: order.index(b["title"]) if b["title"] in order else 99)[:4] or BOOKS[:4]
    shown_authors = [AUTH[s] for s in ("nomawele-njongo", "kwazi-njongo", "thina-njongo", "zongezile-matshoba") if s in AUTH]
    body = f'''<section class="hero pattern">
<div class="wrap hero-grid">
<div>
<p class="kicker">{DESCRIPTOR}</p>
<h1 class="mt-s">Publishing African stories. <span class="accent-blue">Developing literary voices.</span> <span class="accent">Advancing African knowledge.</span></h1>
<p class="lead">{NAME} is an {DESCRIPTOR} advancing African literature, developing literary voices and creating platforms through which African stories, knowledge and intellectual expression can reach the world.</p>
<div class="btns"><a class="btn btn-blue" href="/books/">Explore Our Books {ic("arrow")}</a><a class="btn btn-line" href="#work">Discover Our Work</a><a class="btn btn-red" href="/publishing/">Publish With Us</a></div>
</div>
<div class="mosaic" aria-label="Photos from KwaziThina Publishers programmes">
<div class="tile tile-k duo duo-red" data-rv style="--img:url('/assets/photos/home-1.jpg')"><span class="letter" aria-hidden="true">K</span></div>
<div class="tile tile-t duo duo-blue" data-rv style="--img:url('/assets/photos/home-2.jpg')"><span class="letter" aria-hidden="true">T</span></div>
<div class="tile tile-p duo duo-yellow" data-rv style="--img:url('/assets/photos/home-3.jpg')"><span class="letter" aria-hidden="true">P</span></div>
<div class="inst-card"><b>Est. 2019</b><span>Luqoqweni, Lusikisiki, Mpondoland</span></div>
</div>
</div>
</section>

<section class="motto"><div class="wrap"><p class="motto-line" data-type="{SLOGAN}"><span class="motto-ghost">{SLOGAN}</span><span class="motto-typed" aria-hidden="true">{SLOGAN}</span></p></div></section>

<section class="sec" id="who"><div class="wrap split">
<div>{ph("about", "Women in traditional dress at a KTP event", "", ";aspect-ratio:4/5")}</div>
<div><p class="kicker">Who we are</p><h2 class="mt-s">A publishing house built from Mpondoland, for Africa.</h2>
<p class="lead mt-s">{NAME} was established in 2019 in Luqoqweni, Lusikisiki. It is named after the founder's sons, Kwazi and Thina.</p>
<p>What began as a small rural publishing initiative is now an African independent publishing and literary development institution. We publish African authors, develop young readers and writers, record African knowledge and languages, and build literary platforms that connect Mpondoland with the world.</p>
<p class="philosophy">African stories must be told, owned and preserved.</p>
<div class="btns mt-m"><a class="btn btn-ink" href="/about/">About KTP {ic("arrow")}</a></div></div>
</div></section>

<section class="sec sec-cream" id="work"><div class="wrap">
{sec_head("Our areas of work", "One institution, four connected areas of work", "Publishing, literary development, research and language, and literary platforms work together. Each one feeds the others.")}
{pillars()}
</div></section>

<section class="sec" id="books"><div class="wrap">
{sec_head("Featured books", "From our shelf", "Memoir, fiction, non-fiction, poetry, children's books and the voices of young Africans.", f'<a class="btn btn-blue" href="/books/">Explore Our Books {ic("arrow")}</a>', "blue")}
<div class="books row">{"".join(book_card(b) for b in featured)}</div>
</div></section>

<section class="sec sec-cream" id="authors"><div class="wrap">
{sec_head("Our authors", "The voices behind our books", "Established and first-time writers, from Mpondoland and across Africa.", f'<a class="btn btn-line" href="/authors/">All authors {ic("arrow")}</a>')}
<div class="acards">{"".join(author_card(a) for a in shown_authors)}</div>
</div></section>

<section class="sec sec-soft" id="programmes"><div class="wrap">
{sec_head("Literary development and programmes", "Growing readers. Developing writers. Creating authors.", "", f'<a class="btn btn-ink" href="{LD}">Literary Development {ic("arrow")}</a>')}
{programme_cards()}
<p class="sec-note">Since 2022 we have promoted reading and writing in schools, from Lusikisiki to Umlazi and Soweto. <a href="{LD}#schools">See where we work {ic("arrow")}</a></p>
</div></section>

<section class="sec wash research" id="research">{wash_img("funda-hero")}<div class="wrap">
{sec_head("Research, language and heritage", "Documenting knowledge. Preserving language. Securing heritage.", "African knowledge lives in our languages, oral traditions and communities. Through Funda Mpondo we create space to research it, record it and pass it on.")}
<div class="cards three on-dark">
<a class="card dark" style="--img:url('/assets/photos/research-day.jpg')" href="{LD}funda-mpondo/#research-day" data-rv><span class="sq yellow">{ic("search")}</span><h3>Funda Mpondo Research Day</h3><p>A scholarly programme where researchers, academics, writers and cultural practitioners present research and debate ideas.</p><span class="p-go">Research Day {ic("arrow")}</span></a>
<a class="card dark" style="--img:url('/assets/photos/esigela.jpg')" href="{LD}funda-mpondo/#heritage" data-rv><span class="sq">{ic("feather")}</span><h3>Language, culture and heritage</h3><p>African languages, oral traditions and cultural knowledge, recorded and celebrated.</p><span class="p-go">Language and heritage {ic("arrow")}</span></a>
<a class="card dark" style="--img:url('/assets/photos/about-side.jpg')" href="{LD}funda-mpondo/#language-board" data-rv><span class="sq blue">{ic("users")}</span><h3>IsiMpondo Language Board</h3><p>Funda Mpondo engages and collaborates with the Board in its work to develop and preserve isiMpondo.</p><span class="p-go">Our collaboration {ic("arrow")}</span></a>
</div>
</div></section>

<section class="sec" id="journey"><div class="wrap">
{sec_head("Our institutional journey", "From one book to an institution", "", f'<a class="btn btn-line" href="/about/#recognition">Recognition and achievements {ic("arrow")}</a>')}
{milestones()}
<div class="highlight mt-l" data-rv><span class="sq">{ic("award")}</span><div><h3>Participating publisher, DSAC Publishing Hub</h3>
<p>KTP was one of 11 publishers in the Department of Sport, Arts and Culture Publishing Hub, which produced 20 books. Our titles were <a href="/books/zagqotsa-iincwadi/">Zagqotsa Iincwadi</a> and <a href="/books/imivila-yemphilo/">Imivila Yemphilo</a>. KTP received a Certificate of Acknowledgement at the recognition ceremony in Pretoria on 27 November 2026.</p></div></div>
</div></section>

<section class="founder wash">{wash_img("founder-wide")}
<div class="wrap"><div class="founder-in" data-rv>
<p class="kicker">Our founder</p>
<h2>Nomawele Njongo</h2>
<p class="role">Founder and Executive Director, {NAME}<br>South African Literary Advocate</p>
<p class="lead">Nomawele founded KTP in 2019 with her autobiography. She has since built ATABI, Funda Mpondo and the KTP Lit Gala, and compiles the African Teen Soul anthologies.</p>
<div class="btns mt-m"><a class="btn btn-white" href="/authors/nomawele-njongo/">Founder profile {ic("arrow")}</a></div>
</div></div>
</section>

<section class="sec sec-cream" id="partners"><div class="wrap">
{sec_head("Partnerships and collaborations", "Working with others", "Organisations that have worked with KTP on specific programmes and events.")}
{partners_block()}
</div></section>

<section class="sec" id="news"><div class="wrap">
{sec_head("News, publications and events", "News &amp; Insights", "", f'<a class="btn btn-line" href="/news/">All news {ic("arrow")}</a>')}
<div class="news-grid">{"".join(news_card(n) for n in NEWS[:3])}</div>
<h3 class="mt-l sub-h">Upcoming events</h3>
{events_block()}
</div></section>

{cta_band("sec-ink", "Work with KwaziThina Publishers", "Publish your book, bring our programmes to your school, collaborate on research, language and heritage, or partner with us.",
          [("Contact KTP", "/contact/", "btn-red"), ("Partnerships", "/contact/?topic=partnerships", "btn-ghost")])}'''
    return page("/", f"{NAME}: {DESCRIPTOR}",
                f"{NAME} is an {DESCRIPTOR}: publishing African stories, developing literary voices and advancing African knowledge. {SLOGAN}",
                body, ld=[ORG_LD])

def programme_cards():
    return f'''<div class="cards three">
<a class="icard" href="{LD}atabi/" data-rv>{ph("atabi", "Nomawele Njongo with young writers and their books")}<div class="ic-body"><span class="since">Since 2021</span><h3>Africa Teen Authors Book Initiative (ATABI)</h3><p>Teen writers from across Africa and the diaspora, published in English and French.</p><span class="p-go">ATABI {ic("arrow")}</span></div></a>
<a class="icard" href="{LD}funda-mpondo/" data-rv>{ph("funda-mpondo", "Women in Mpondo dress at the Funda Mpondo backdrop")}<div class="ic-body"><span class="since">Since 2022</span><h3>Funda Mpondo</h3><p>A year-round literary, educational, research, language and cultural platform, with an international festival at its heart.</p><span class="p-go">Funda Mpondo {ic("arrow")}</span></div></a>
<a class="icard" href="{LD}lit-gala/" data-rv>{ph("lit-gala", "A speech at the KTP Lit Gala")}<div class="ic-body"><span class="since">Since 2023</span><h3>KTP Lit Gala</h3><p>KTP's platform for literary recognition and celebration.</p><span class="p-go">KTP Lit Gala {ic("arrow")}</span></div></a>
</div>'''

# ---------------------------------------------------------------- about

def about():
    tl = [("18 October 2019", "KTP is established in Luqoqweni, Lusikisiki, Mpondoland, with the release of its first title."),
          ("2020", "KTP publishes its first books by young authors: Memoirs of a Teen by Kwazi Njongo and Wars Within by Thina Njongo."),
          ("2021", "The Africa Teen Authors Book Initiative (ATABI) begins on 1 February. KTP starts publishing other African authors."),
          ("2022", "Funda Mpondo is founded. KTP begins reading and writing work in schools, and the Esigela SA pilot runs at Toli High School."),
          ("2023", "The inaugural KTP Lit Gala, with Amaro Literacy Mission, at Radisson Blu, Sandton."),
          ("2024", "ATABI publishes 50 young writers in two anthologies, including KTP's first book in French. The second KTP Lit Gala is held with Brand South Africa during the Funda Mpondo International Literary Festival. World Read Aloud celebration at Luqoqweni Primary School."),
          ("2025", "The 4th Funda Mpondo International Literary Festival, Bridging Generations Through Tales of the Past, Present and Future."),
          ("2026", "KTP takes part in the Department of Sport, Arts and Culture Publishing Hub.")]
    rows = "".join(f'<li data-rv><b>{e(d)}</b><span>{e(t)}</span></li>' for d, t in tl)
    values = ["African ownership", "Literary excellence", "Cultural integrity", "Creativity and innovation", "Collaboration", "Sustainability"]
    body = f'''{page_hero("About KTP", NAME, f"An {DESCRIPTOR}. {POSITIONING}", "about-hero", "", [("/", "Home"), ("/about/", "About KTP")], extra=f'<p class="hero-slogan">{SLOGAN}</p>')}
{on_page([("profile", "Who we are"), ("vision", "Vision and mission"), ("work", "Our work"), ("history", "Our history"), ("recognition", "Recognition"), ("founder", "Founder"), ("partners", "Partners")])}

<section class="sec" id="profile"><div class="wrap split">
<div><p class="kicker">Who we are</p><h2 class="mt-s">From a rural publishing initiative to an African institution</h2>
<p class="lead mt-s">{NAME} was established in 2019 in Luqoqweni, Lusikisiki, in Mpondoland in the Eastern Cape.</p>
<p>The name KwaziThina comes from the founder's sons, Kwazi and Thina, who both published books of their own as teenagers.</p>
<p>KTP began as a small rural publishing initiative. It has grown into an African independent publishing and literary development institution, working in publishing, literary development, education, research, language, heritage and cultural exchange.</p>
<p>Everything we do comes back to one commitment: African intellectual ownership. African stories and knowledge should be written, published and kept by Africans, and should travel as far as any other stories in the world.</p></div>
<div>{ph("about", "Women in traditional dress at a KTP event", "", ";aspect-ratio:4/5")}</div>
</div></section>

<section class="sec sec-cream" id="vision"><div class="wrap">
<div class="cards two">
<div class="card" data-rv><span class="sq">{ic("star")}</span><h3>Our vision</h3><p>To become a leading African independent publishing and literary development institution, advancing literary excellence, intellectual ownership, knowledge preservation and the global visibility of African stories.</p></div>
<div class="card" data-rv><span class="sq blue">{ic("book")}</span><h3>Our mission</h3><p>To publish and promote African literature, develop literary talent, cultivate reading and writing cultures, preserve indigenous knowledge and create sustainable opportunities for African authors and literary communities.</p></div>
</div>
<div class="phil mt-m" data-rv><p class="kicker">Our philosophy</p><p class="phil-q">African stories must be told, owned and preserved.</p></div>
<div class="values mt-m"><h3>Our values</h3><ul>{"".join(f"<li>{e(v)}</li>" for v in values)}</ul></div>
</div></section>

<section class="sec" id="work"><div class="wrap">
{sec_head("Our areas of work", "Four connected areas of work")}
{pillars()}
</div></section>

<section class="sec sec-cream" id="history"><div class="wrap split" style="align-items:start">
<div><p class="kicker">Our history</p><h2 class="mt-s">The institution, year by year</h2><ul class="timeline mt-m">{rows}</ul></div>
<div class="sticky-col">{ph("about-side", "A KTP programme in Mpondoland", "", ";aspect-ratio:4/5")}</div>
</div></section>

<section class="sec" id="recognition"><div class="wrap">
{sec_head("Institutional recognition and achievements", "Recognition and achievements")}
<div class="recog" data-rv>
<div>{ph("dsac-certificate", "DSAC Certificate of Acknowledgement", "", ";aspect-ratio:4/3")}</div>
<div><p class="kicker blue">2026</p><h3 class="mt-s">Department of Sport, Arts and Culture Publishing Hub</h3>
<p>KTP was one of the participating publishers in the DSAC Publishing Hub. The Hub involved 11 publishers producing 20 books. KTP's titles were:</p>
<ul class="ticks"><li>{ic("check")}<span><a href="/books/zagqotsa-iincwadi/">Zagqotsa Iincwadi</a> by Zongezile Matshoba</span></li><li>{ic("check")}<span><a href="/books/imivila-yemphilo/">Imivila Yemphilo</a> by Fortune Andile Mgwenya</span></li></ul>
<p class="mt-s">KTP received a Certificate of Acknowledgement for its role as a participating publisher. The recognition ceremony was held on 27 November 2026 in Pretoria.</p></div>
</div>
<div class="cards three mt-m">
<div class="card" data-rv><span class="sq blue">{ic("globe")}</span><h3>ATABI 2024</h3><p class="muted">164 entries from 30 African countries and the diaspora. 50 young writers published, in English and in KTP's first French edition.</p></div>
<div class="card" data-rv><span class="sq yellow">{ic("book")}</span><h3>An Avbob trolley library</h3><p class="muted">Won for Luqoqweni J.S.S. through Esigela SA: one of 500 chosen from 7,000 applications.</p></div>
<div class="card" data-rv><span class="sq ink">{ic("pen")}</span><h3>Empowering Young Voices</h3><p class="muted">Essays by 15 high school learners, chosen from over 1,000 entries in the NYDA Internet In A Box Writing Competition.</p></div>
</div>
</div></section>

<section class="founder wash" id="founder">{wash_img("founder-wide")}
<div class="wrap"><div class="founder-in" data-rv>
<p class="kicker">Our founder</p>
<h2>Nomawele Njongo</h2>
<p class="role">Founder and Executive Director, {NAME}<br>South African Literary Advocate</p>
<p class="lead">Nomawele established KTP and leads its work in publishing, literary development, language, heritage and knowledge platforms.</p>
<div class="btns mt-m"><a class="btn btn-white" href="/authors/nomawele-njongo/">Read her profile {ic("arrow")}</a></div>
</div></div>
</section>

<section class="sec" id="partners"><div class="wrap">
{sec_head("Partnerships and collaborations", "Who we have worked with", "Organisations that have worked with KTP on specific programmes and events.")}
{partners_block()}
</div></section>
{cta_band()}'''
    return page("/about/", "About KTP", f"{NAME} is an {DESCRIPTOR}, established in 2019 in Luqoqweni, Lusikisiki, Mpondoland. Vision, mission, history and recognition.", body)

# ---------------------------------------------------------------- publishing

STEPS = [
    ("Shape Your Story", "Step 1", "We work through your manuscript with you until it is ready for publication.",
     ["Manuscript assessment and development", "Structural and line editing", "Proofreading", "Your voice kept: you approve every change"],
     ["Your complete manuscript", "Your answers to editorial questions", "Your approval of the edited text"]),
    ("Build Your Book", "Step 2", "Your edited text becomes a professionally designed book.",
     ["Cover design", "Typesetting and page layout", "ISBN registration, which identifies your book in the book trade", "Print-ready files, and printing where your package includes it"],
     ["Your ideas for the cover", "Sign-off on the cover and the final proof"]),
    ("Build Your Author Brand", "Step 3", "Readers buy from authors they know. We help you show up as one.",
     ["An author brand guide", "Coaching sessions on presenting yourself and your book", "Marketing templates"],
     ["An author photo and a short biography", "Time for the coaching sessions"]),
    ("Launch and Sell", "Step 4", "We plan the launch with you and help you reach readers.",
     ["A launch plan and timeline", "Marketing copy for your book", "Introductions to KTP's networks and book events"],
     ["Your launch date and guest list", "Promotion through your own networks"]),
]

def journey():
    tabs = "".join(f'<button type="button" class="step-btn" role="tab" id="st-{i}" aria-controls="sp-{i}" aria-selected="{"true" if i == 0 else "false"}"><span class="n">{i + 1}</span><span>{e(t)}<small>{e(s)}</small></span></button>' for i, (t, s, l, inc, you) in enumerate(STEPS))
    panels = "".join(f'''<div class="step-panel" role="tabpanel" id="sp-{i}" aria-labelledby="st-{i}"><p class="kicker">{e(s)} of 4</p><h3>{e(t)}</h3><p>{e(l)}</p>
<div class="step-cols"><div><h4>What we do</h4><ul>{"".join(f"<li>{ic('check')}<span>{e(x)}</span></li>" for x in inc)}</ul></div>
<div><h4>What you provide</h4><ul class="you">{"".join(f"<li>{ic('arrow')}<span>{e(x)}</span></li>" for x in you)}</ul></div></div>
<div class="bar" aria-hidden="true"><i style="width:{(i + 1) * 25}%"></i></div></div>''' for i, (t, s, l, inc, you) in enumerate(STEPS))
    return f'''<div class="journey" data-journey>
<div class="steps" role="tablist" aria-label="The four steps of the publishing journey">{tabs}</div>
<div>{panels}</div>
</div>'''

def form_fields_common(prefix):
    return f'''<div class="two">
<div class="field"><label for="{prefix}-name">Your name</label><input id="{prefix}-name" name="name" autocomplete="name" required></div>
<div class="field"><label for="{prefix}-email">Email</label><input id="{prefix}-email" name="email" type="email" autocomplete="email" required></div>
</div>
<div class="two">
<div class="field"><label for="{prefix}-phone">Phone <small>(optional)</small></label><input id="{prefix}-phone" name="phone" type="tel" autocomplete="tel"></div>
<div class="field"><label for="{prefix}-org">Organisation or school <small>(optional)</small></label><input id="{prefix}-org" name="organisation" autocomplete="organization"></div>
</div>'''

def form_open(topic_label=""):
    hidden = f'<input type="hidden" name="topic" value="{e(topic_label)}">' if topic_label else ""
    return f'''<form class="form contact-form" action="https://api.web3forms.com/submit" method="POST">
<input type="hidden" name="access_key" value="WEB3FORMS_KEY">
<input type="hidden" name="from_name" value="KwaziThina website">
<input type="hidden" name="redirect" value="{DOMAIN}/contact/thank-you/">
{hidden}<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">'''

def form_close(btn="Send"):
    return f'''<div><button class="btn btn-red" type="submit">{btn} {ic("arrow")}</button></div>
<p class="form-status" role="status" aria-live="polite"></p>
<p class="muted small">We use your details only to reply to you. Read our <a href="/privacy/">privacy notice</a>.</p>
</form>'''

def publishing():
    services = [("Manuscript development", "pen"), ("Editing", "pen"), ("Proofreading", "check"), ("Book design", "star"), ("Typesetting", "book"),
                ("Publishing and ISBN", "award"), ("Production and printing", "book"), ("Author support", "users"), ("Book marketing", "globe")]
    faqs = [
        ("How long does it take?", "Our aim is 90 days from a signed agreement and a complete manuscript to your launch. The real time depends on the length and condition of your manuscript, how quickly you return edits and approvals, the number of design rounds, and printing and delivery times. We agree the dates with you in writing before work starts."),
        ("What does it cost?", "It depends on what your book needs. After a consultation we send you a written quote that lists what is included and what costs extra. Nothing starts until you have agreed to it."),
        ("Does an ISBN mean shops and libraries will stock my book?", "No. An ISBN identifies your publication in the book trade. It does not guarantee that a bookshop, online store or library will accept or stock your book. Retailers and libraries make their own choices."),
        ("Do you guarantee sales?", "No publisher can honestly promise sales, distribution, retail placement or a successful launch. What we promise is a professional book, a clear plan and our support to help you reach readers."),
        ("Who do you publish?", "Emerging and established African writers, at home and across the continent: memoir, fiction, non-fiction, poetry, children's books and writing in African languages."),
        ("Will my book still sound like me?", "Yes. Editing makes your voice clearer, never different. You approve every change."),
    ]
    faq_html = "".join(f'<details><summary>{e(q)}{ic("plus")}</summary><div><p>{e(a)}</p></div></details>' for q, a in faqs)
    stages = ["A complete first draft", "A draft that needs work", "An edited manuscript", "Print-ready files", "Just an idea for now"]
    genres = ["Memoir or biography", "Fiction", "Non-fiction", "Poetry", "Children's book", "Academic or research", "Other"]
    body = f'''{page_hero("Publishing", "Your story, a real book, within 90 days.", "Independent publishing is one of KTP's four areas of work. We take African writers from manuscript to launch: editing, design, production, author support and marketing.", "publish-hero", "wash-red", [("/", "Home"), ("/publishing/", "Publishing")], f'<div class="btns mt-m"><a class="btn btn-white" href="#enquire">Send a publishing enquiry {ic("arrow")}</a><a class="btn btn-ghost" href="#how">How it works</a></div>', '<p class="hero-fine">The 90-day timeline depends on your manuscript and agreed terms. <a href="#terms">See how it works</a>.</p>')}
{on_page([("how", "How it works"), ("services", "Services"), ("terms", "Costs and timing"), ("promise", "What we promise"), ("questions", "Questions"), ("enquire", "Enquire")])}

<section class="sec sec-soft" id="how"><div class="wrap">
{sec_head("The publishing journey", "Four steps, from manuscript to launch", "Tap each step to see what we do and what we need from you.")}
{journey()}
</div></section>

<section class="sec" id="services"><div class="wrap">
{sec_head("Our publishing services", "Everything a book needs")}
<ul class="svc">{"".join(f'<li data-rv>{ic(i)}<span>{e(s)}</span></li>' for s, i in services)}</ul>
</div></section>

<section class="sec sec-cream" id="terms"><div class="wrap">
{sec_head("Costs and timing", "Clear terms before anything starts")}
<div class="cards three">
<div class="card" data-rv><span class="sq">{ic("check")}</span><h3>What your quote includes</h3><p class="muted">Every quote is written and lists the services in your package, the number of printed copies if printing is included, the payment schedule and the agreed dates.</p></div>
<div class="card" data-rv><span class="sq blue">{ic("plus")}</span><h3>What costs extra</h3><p class="muted">Anything outside your package is quoted separately before it is done, for example extra print runs, extra rounds of changes after sign-off, or marketing beyond the agreed plan.</p></div>
<div class="card" data-rv><span class="sq yellow">{ic("cal")}</span><h3>What the 90 days depends on</h3><p class="muted">A complete manuscript, the condition and length of the text, how quickly you return edits and approvals, and printing and delivery times.</p></div>
</div>
</div></section>

<section class="sec" id="promise"><div class="wrap split">
<div>{ph("publish", "Signing a newly published book", "", ";aspect-ratio:4/5")}</div>
<div><p class="kicker">What we promise, and what we don't</p><h2 class="mt-s">Honest publishing</h2>
<ul class="ticks mt-m">
<li>{ic("check")}<span>A professionally edited, designed and produced book.</span></li>
<li>{ic("check")}<span>Your African voice kept. You approve every edit.</span></li>
<li>{ic("check")}<span>A clear plan, written terms and dates agreed with you.</span></li>
<li>{ic("check")}<span>Our support and networks to help you reach readers.</span></li>
</ul>
<p class="note mt-m">We do not guarantee sales, distribution, retail placement or a successful launch. An ISBN identifies your book; it does not guarantee that shops or libraries will stock it.</p>
</div>
</div></section>

<section class="sec sec-cream" id="questions"><div class="wrap">
{sec_head("Questions", "Good questions")}
<div class="faq">{faq_html}</div>
</div></section>

<section class="sec" id="enquire"><div class="wrap split" style="align-items:start">
<div><p class="kicker">Publishing enquiry</p><h2 class="mt-s">Tell us about your book</h2>
<p class="lead mt-s">We reply within two working days to arrange a consultation. You can also reach us on WhatsApp.</p>
<ul class="contact-list mt-m">
<li><span class="sq">{ic("chat")}</span><div><b>WhatsApp</b><a href="https://wa.me/{WA}?text={quote("Hello KwaziThina, I would like to publish a book.")}" target="_blank" rel="noopener">{WA_SHOW}</a></div></li>
<li><span class="sq blue">{ic("mail")}</span><div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
</ul></div>
<div>{form_open("Publishing services")}
{form_fields_common("pe")}
<div class="two">
<div class="field"><label for="pe-genre">Type of book</label><select id="pe-genre" name="book_type">{"".join(f"<option>{e(g)}</option>" for g in genres)}</select></div>
<div class="field"><label for="pe-stage">Where is your manuscript now?</label><select id="pe-stage" name="manuscript_stage">{"".join(f"<option>{e(s)}</option>" for s in stages)}</select></div>
</div>
<div class="two">
<div class="field"><label for="pe-lang">Language</label><input id="pe-lang" name="language" placeholder="For example English, isiXhosa"></div>
<div class="field"><label for="pe-words">Rough length <small>(optional)</small></label><input id="pe-words" name="length" placeholder="For example 40,000 words"></div>
</div>
<div class="field"><label for="pe-msg">About your book</label><textarea id="pe-msg" name="message" required placeholder="What is your book about, and what would you like help with?"></textarea></div>
{form_close("Send my enquiry")}</div>
</div></section>'''
    return page("/publishing/", "Publishing: your story, a real book", "Independent publishing with KwaziThina Publishers: manuscript development, editing, proofreading, design, typesetting, production, author support and marketing.", body)

# ---------------------------------------------------------------- books

def books_page():
    chips = [("all", "All books")] + CATS + [("ebook", "eBooks")]
    present = {b.get("category") for b in BOOKS} | ({"ebook"} if any(b.get("format") == "ebook" for b in BOOKS) else set())
    chip_html = "".join(f'<button type="button" class="chip" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{e(t)}</button>' for k, t in chips if k == "all" or k in present)
    body = f'''{page_hero("Our Books", "Stories and knowledge from Africa.", "Memoir, fiction, non-fiction, poetry, children's books and anthologies of young African writers. Open a book to read more and order it.", "books-hero", "wash-blue", [("/", "Home"), ("/books/", "Our Books")])}
<section class="sec"><div class="wrap">
<div class="shelf-tools" role="group" aria-label="Show books by type" data-filter-for="shelf" hidden>{chip_html}<span class="shelf-count" aria-live="polite"></span></div>
<div class="books" id="shelf">{"".join(book_card(b) for b in BOOKS)}</div>
</div></section>
<section class="sec sec-cream" id="bulk"><div class="wrap split">
<div><p class="kicker blue">Ordering</p><h2 class="mt-s">How ordering works</h2>
<ul class="ticks mt-m">
<li>{ic("check")}<span><strong>Buy online</strong> pays safely through Paystack. <strong>Order on WhatsApp</strong> lets you chat to us first.</span></li>
<li>{ic("check")}<span>We deliver anywhere in South Africa.</span></li>
<li>{ic("check")}<span><strong>Schools, libraries and institutions:</strong> we take bulk orders. Tell us the titles and quantities and we will send a quote.</span></li>
</ul>
<div class="btns mt-m"><a class="btn btn-blue" href="/contact/?topic=books">Bulk order enquiry {ic("arrow")}</a></div></div>
<div>{ph("books", "Books on the KTP stand at a book fair", "", ";aspect-ratio:4/3")}</div>
</div></section>
{cta_band("sec-blue", "Want to see your book here?", "Find out how we publish African writers.", [("Publishing", "/publishing/", "btn-white"), ("Send an enquiry", "/publishing/#enquire", "btn-ghost")])}'''
    ld = [{"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": f'{DOMAIN}/books/{b["slug"]}/', "name": b["title"]} for i, b in enumerate(BOOKS)]}]
    return page("/books/", "Our Books", "Books published by KwaziThina Publishers: memoir, fiction, non-fiction, poetry, children's books and the African Teen Soul anthologies.", body, ld=ld)

def book_page(b):
    href, label, ext = buy(b)
    authors = [AUTH[s] for s in b["pages"] if s in AUTH]
    links = " ".join(f'<a href="/authors/{a["slug"]}/">{e(a["name"])}</a>' for a in authors)
    rows = [("Author", e(b.get("author"))), ("Author profile", links),
            ("Format", fmt_label(b) + (f" ({e(b.get('edition'))})" if b.get("edition") else "")),
            ("Category", e(CAT_NAME.get(b.get("category"), ""))),
            ("Language", e(b.get("language"))),
            ("ISBN", e(b.get("isbn"))),
            ("Status", status_html(b))]
    dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows if v)
    more = [x for x in BOOKS if x is not b and set(x["pages"]) & set(b["pages"])][:4]
    p = price_html(b)
    body = f'''<section class="sec book-page"><div class="wrap">
{crumbs_html([("/", "Home"), ("/books/", "Our Books"), (f"/books/{b['slug']}/", b["title"])])}
<div class="bp-grid mt-m">
<div class="bp-cover">{cover_html(b)}</div>
<div><p class="book-meta"><span class="fmt">{fmt_label(b)}</span>{status_html(b)}</p>
<h1 class="bp-title">{e(b["title"])}</h1>
{f'<p class="bp-by">{e(b["author"])}</p>' if b.get("author") else ""}
{paras(b.get("description")) or "<p class='muted'>More about this book is coming soon.</p>"}
{f'<p class="bp-price">{p}</p>' if p else '<p class="bp-price small-price">Price on request</p>'}
<div class="btns"><a class="btn btn-red" href="{e(href)}" target="_blank" rel="noopener">{e(label)} {ic("out")}</a><a class="btn btn-line" href="/contact/?topic=books">Bulk order for a school or library</a></div>
<dl class="details mt-m">{dl}</dl>
<p class="muted small mt-s">Delivery anywhere in South Africa. Questions? <a href="/contact/?topic=books">Contact us</a>.</p>
</div></div>
{f'<div class="mt-l"><h2 class="sub-h">More from the same author</h2><div class="books row mt-s">{"".join(book_card(x) for x in more)}</div></div>' if more else ""}
<p class="mt-l"><a class="link-arrow" href="/books/">{ic("back")} All books</a></p>
</div></section>'''
    ld = {"@context": "https://schema.org", "@type": "Book", "name": b["title"], "author": b.get("author") or NAME,
          "publisher": {"@type": "Organization", "name": NAME}, "url": f'{DOMAIN}/books/{b["slug"]}/',
          "bookFormat": "https://schema.org/EBook" if b.get("format") == "ebook" else "https://schema.org/Paperback"}
    if b.get("isbn"):
        ld["isbn"] = b["isbn"]
    if b.get("description"):
        ld["description"] = b["description"]
    if b.get("cover"):
        ld["image"] = DOMAIN + b["cover"]
    if b.get("language"):
        ld["inLanguage"] = b["language"]
    desc = (b.get("description") or f'{b["title"]}, published by {NAME}.')[:155]
    return page(f'/books/{b["slug"]}/', b["title"], desc, body, image=b.get("cover") or "/og-image.jpg", ld=[ld], kind="book")

# ---------------------------------------------------------------- authors

def authors_page():
    founder = AUTH.get("nomawele-njongo")
    others = [a for a in AUTHORS if a["slug"] != "nomawele-njongo"]
    body = f'''{page_hero("Our Authors", "The voices behind our books.", "Established and first-time writers whose books carry Africa's stories, history and hopes.", "authors-hero", "", [("/", "Home"), ("/authors/", "Our Authors")])}
{f"""<section class="sec"><div class="wrap split">
<div>{author_visual(founder, "big")}</div>
<div><p class="kicker">Founder and author</p><h2 class="mt-s">{e(founder["name"])}</h2><p class="role-dark mt-s">{e(founder["role"])}</p>
{paras(founder["bio"].split(chr(10)+chr(10))[0])}
<div class="btns mt-m"><a class="btn btn-ink" href="/authors/{founder["slug"]}/">Full profile and books {ic("arrow")}</a></div></div>
</div></section>""" if founder else ""}
<section class="sec sec-cream"><div class="wrap">
{sec_head("Our authors", "KTP authors")}
<div class="acards">{"".join(author_card(a) for a in others)}</div>
<p class="mt-m muted">Our African Teen Soul anthologies have also published more than a hundred young writers from across Africa and the diaspora. <a href="{LD}atabi/">About ATABI</a>.</p>
</div></section>
{cta_band("sec-ink", "Become a KTP author", "Find out how we publish African writers.", [("Publishing", "/publishing/", "btn-red"), ("Send an enquiry", "/publishing/#enquire", "btn-ghost")])}'''
    return page("/authors/", "Our Authors", "Meet the authors of KwaziThina Publishers, led by founder Nomawele Njongo.", body)

def author_page(a):
    books = books_by(a["slug"])
    bio = paras(a.get("bio")) or (f'<p>{e(a["name"])} is published by {NAME}.</p><p>{todo("Approved biography and photograph to come")}</p>')
    feats = a.get("features") or []
    rel_news = [n for n in NEWS if a["name"].split()[0] in (n.get("body") or "") + n.get("title", "")][:3]
    feat_html = "".join(f'<li><a href="{e(f["link"])}" target="_blank" rel="noopener">{e(f["title"])} {ic("out")}</a><span>{e(f.get("source"))}</span></li>' for f in feats if (f.get("link") or "").startswith("https://"))
    body = f'''<section class="sec author-page"><div class="wrap">
{crumbs_html([("/", "Home"), ("/authors/", "Our Authors"), (f"/authors/{a['slug']}/", a["name"])])}
<div class="ap-grid mt-m">
<div>{author_visual(a, "big")}</div>
<div><h1 class="ap-name">{e(a["name"])}</h1><p class="role-dark mt-s">{e(a.get("role"))}</p>
<div class="ap-bio mt-m">{bio}</div>
{f'<blockquote class="quote mt-m">{e(a["quote"])}<footer class="quote-by muted">{e(a.get("quote_by"))}</footer></blockquote>' if a.get("quote") else ""}
</div></div>
{f'<div class="mt-l"><h2 class="sub-h">Books by {e(a["name"])}</h2><div class="books row mt-s">{"".join(book_card(b) for b in books)}</div></div>' if books else ""}
{f'<div class="mt-l"><h2 class="sub-h">Interviews and features</h2><ul class="features mt-s">{feat_html}</ul></div>' if feat_html else ""}
{f'<div class="mt-l"><h2 class="sub-h">In the news</h2><div class="news-grid mt-s">{"".join(news_card(n) for n in rel_news)}</div></div>' if rel_news else ""}
<p class="mt-l"><a class="link-arrow" href="/authors/">{ic("back")} All authors</a></p>
</div></section>'''
    ld = {"@context": "https://schema.org", "@type": "Person", "name": a["name"], "url": f'{DOMAIN}/authors/{a["slug"]}/', "jobTitle": a.get("role") or ""}
    desc = (a.get("bio") or f'{a["name"]}, author published by {NAME}.').split("\n")[0][:155]
    return page(f'/authors/{a["slug"]}/', a["name"], desc, body, image=a.get("photo") or "/og-image.jpg", ld=[ld], kind="profile")

# ---------------------------------------------------------------- literary development

SCHOOLS = [("Xhaka Primary School", ""), ("Toli High School", "Where the Esigela SA pilot ran in 2022"), ("Sangoni High School", ""),
           ("Ben Mali", "confirm"), ("Zwelethu High School", ""), ("Umlazi High School", "")]

def schools_section():
    lis = "".join(f'<li><b>{e(n)}{" " + todo("confirm official name") if note == "confirm" else ""}</b>{f"<span>{e(note)}</span>" if note and note != "confirm" else ""}</li>' for n, note in SCHOOLS)
    return f'''<section class="sec" id="schools"><div class="wrap">
{sec_head("In schools since 2022", "Growing Readers. Developing Writers. Creating Authors.", "KTP promotes reading and writing in schools: read-aloud days, reading campaigns, writing workshops and the chance for learners to become published authors.")}
<div class="schools">
<div class="sch-col" data-rv><h3>{ic("cap")} Schools we have worked in</h3><ul class="sch-list">{lis}</ul></div>
<div class="sch-col" data-rv><h3>{ic("book")} Book fairs with Amaro Literacy Mission</h3><ul class="sch-list"><li><b>Ibhongo High School</b><span>Soweto</span></li><li><b>Igugu Primary School</b><span>Soweto</span></li></ul>
<h3 class="mt-m">{ic("mic")} World Read Aloud Celebration</h3><ul class="sch-list"><li><b>Luqoqweni Primary School</b><span>2024</span></li></ul></div>
<div class="sch-photo">{ph("schools", "A hall full of learners at a KTP reading event", "", ";aspect-ratio:4/5")}</div>
</div>
<p class="mt-m">Learners' writing is developed further through <a href="{LD}funda-mpondo/#esigela">Esigela SA</a>, now part of Funda Mpondo, and through <a href="{LD}atabi/">ATABI</a>.</p>
<div class="btns mt-m"><a class="btn btn-ink" href="/contact/?topic=schools">Bring a programme to your school {ic("arrow")}</a></div>
</div></section>'''

def literary_development():
    body = f'''{page_hero("Literary Development", "Growing readers and writers, from classrooms to continents.", "Literary development is one of KTP's four areas of work. Our programmes connect young writers, schools, researchers and audiences, and feed the books we publish.", "initiatives-hero", "", [("/", "Home"), (LD, "Literary Development")])}
<section class="sec sec-soft"><div class="wrap">
{sec_head("Our programmes", "Three KTP programmes, one mission")}
{programme_cards()}
</div></section>
{schools_section()}
<section class="sec sec-cream"><div class="wrap">
{sec_head("How the work connects", "Part of one institution")}
<div class="cards">
<div class="card" data-rv><span class="sq">{ic("pen")}</span><h3>Writers become authors</h3><p class="muted">Young writers from ATABI and our schools work are published by KTP.</p></div>
<div class="card" data-rv><span class="sq blue">{ic("users")}</span><h3>Readers meet writers</h3><p class="muted">Festivals, book engagements and galas bring books to their readers.</p></div>
<div class="card" data-rv><span class="sq yellow">{ic("feather")}</span><h3>Knowledge is recorded</h3><p class="muted">Research Day and language work keep African knowledge in writing.</p></div>
<div class="card" data-rv><span class="sq ink">{ic("globe")}</span><h3>Stories travel</h3><p class="muted">International writers come to Mpondoland, and our authors reach the world.</p></div>
</div>
</div></section>
{cta_band("sec-ink", "Partner with our programmes", "Schools, universities, funders and literary organisations: let's work together.", [("Get in touch", "/contact/?topic=schools", "btn-red"), ("Partnerships", "/contact/?topic=partnerships", "btn-ghost")])}'''
    return page(LD, "Literary Development", "KTP's literary development work: ATABI, Funda Mpondo, the KTP Lit Gala and reading and writing programmes in schools since 2022.", body)

def atabi():
    themes = [("2025", "One Africa, Many Voices"), ("2024", "The Africa We Want"), ("2023", "The Taste of My Culture"), ("2022", "Social Media Impact on Teenagers"), ("2021", "African Teens in the Covid-19 Era")]
    trows = "".join(f'<li><b>{y}</b><span>{e(t)}</span></li>' for y, t in themes)
    teen_books = [b for b in BOOKS if b.get("category") == "teen"]
    body = f'''{page_hero("Literary Development / ATABI", "Africa Teen Authors Book Initiative", "A KTP writing programme for African teenagers. Selected stories are published in the African Teen Soul anthologies.", "atabi-hero", "wash-blue", [("/", "Home"), (LD, "Literary Development"), (LD + "atabi/", "ATABI")])}
<section class="sec"><div class="wrap split">
<div><p class="kicker blue">History and purpose</p><h2 class="mt-s">Young Africans, telling Africa's story</h2>
<p class="lead mt-s">ATABI began on 1 February 2021 in Luqoqweni, Eastern Cape. It was inspired by Kwazi and Thina Njongo, who were published authors as teenagers.</p>
<p>Each year, teens write a short story on one theme. A panel of judges, working in English and French, chooses the stories for the next African Teen Soul anthology.</p>
<ul class="ticks mt-m">
<li>{ic("check")}<span>Writing and personal growth workshops</span></li>
<li>{ic("check")}<span>A certificate for every teen who writes to the theme</span></li>
<li>{ic("check")}<span>Published writers join the ATABI alumni network and can become ambassadors</span></li>
</ul></div>
<div>{ph("atabi", "Nomawele Njongo with young writers and their books", "", ";aspect-ratio:4/5")}</div>
</div></section>
<section class="sec sec-soft"><div class="wrap">
{sec_head("Participation", "ATABI 2024 in numbers")}
<div class="stats on-dark">
<div class="stat"><b>164</b><span>Stories entered</span></div>
<div class="stat"><b>30</b><span>African countries and the diaspora</span></div>
<div class="stat"><b>50</b><span>Writers published: 25 in English, 25 in French</span></div>
<div class="stat"><b>2021</b><span>The year ATABI began</span></div>
</div>
</div></section>
<section class="sec"><div class="wrap split" style="align-items:start">
<div><p class="kicker blue">Themes</p><h2 class="mt-s">One theme every year</h2><ul class="timeline mt-m">{trows}</ul></div>
<div><p class="kicker blue">Taking part</p><h2 class="mt-s">The rules, simply</h2>
<p class="lead mt-s">These were the rules for the 2025 round. New rounds are announced in News &amp; Insights.</p>
<ul class="ticks mt-m">
<li>{ic("check")}<span>You are 13 to 19 years old and African, living in Africa or anywhere else.</span></li>
<li>{ic("check")}<span>Your story is true, your own, and has never been published.</span></li>
<li>{ic("check")}<span>One story of up to 1,500 words, in English or French, sent as a PDF.</span></li>
<li>{ic("check")}<span>You keep ownership of your story. KTP gets the right to publish it.</span></li>
<li>{ic("check")}<span>There is no entry fee.</span></li>
</ul>
<div class="btns mt-m"><a class="btn btn-blue" href="/contact/?topic=schools">Ask about the next round {ic("arrow")}</a></div></div>
</div></section>
<section class="sec sec-cream"><div class="wrap">
{sec_head("The anthologies", "African Teen Soul", "", f'<a class="btn btn-blue" href="/books/">All books {ic("arrow")}</a>', "blue")}
<div class="books row">{"".join(book_card(b) for b in teen_books[:4])}</div>
<h3 class="mt-l sub-h">Partners and editors</h3>
<p class="max-760">With thanks to the editors, writers and partners who make each book possible, including Prof. Faith Ben-Daniels and Justical Gyan (English and French editors, Ghana), Dr Wale Okediran, Dr Rabiaa Marhouch (Morocco), UNESCO for Peace USA (Guinea) and Chikumbutso Ndaferankhande (Malawi).</p>
</div></section>
{cta_band("sec-ink", "Bring ATABI to your school", "Teachers and parents: we'd love to hear from you.", [("Contact us", "/contact/?topic=schools", "btn-red")])}'''
    return page(LD + "atabi/", "Africa Teen Authors Book Initiative (ATABI)", "ATABI is KwaziThina Publishers' writing programme for African teenagers aged 13 to 19. Selected stories are published in the African Teen Soul anthologies.", body)

def funda():
    comps = [("festival", "globe", "Funda Mpondo International Literary Festival", "The annual flagship gathering."),
             ("research-day", "search", "Funda Mpondo Research Day", "A dedicated scholarly and intellectual programme."),
             ("esigela", "cap", "Esigela SA Learners' Literary Development Programme", "Reading and writing development for learners."),
             ("heritage", "feather", "Language, Culture and Heritage", "African languages, oral traditions and cultural knowledge."),
             ("conversations", "mic", "Literary Conversations and Book Engagements", "Discussions, launches and reviews with writers and readers."),
             ("language-board", "users", "IsiMpondo Language Board engagement", "Collaboration on language development and preservation.")]
    comp_html = "".join(f'<a class="comp" href="#{i}" data-rv><span class="sq{" blue" if n % 3 == 1 else (" yellow" if n % 3 == 2 else "")}">{ic(icn)}</span><h3>{e(t)}</h3><p>{e(d)}</p></a>' for n, (i, icn, t, d) in enumerate(comps))
    eds = [("2022", "Re-Imagining Storytelling", "The first festival, held on International Literacy Day."),
           ("2023", "Brewing Stories, Building Community", ""),
           ("2024", None, "The second KTP Lit Gala was held during the festival, at the Lusikisiki Health Resource Centre."),
           ("2025", "Bridging Generations Through Tales of the Past, Present and Future", "3 and 4 September, Lusikisiki Health Resource Centre. Dr Gcina Mhlophe led the My Grandmother's Story session.")]
    rows = "".join(f'<li><b>{y}</b><span>{e(t) if t else todo("2024 theme")}</span>{f"<span>{e(d)}</span>" if d else ""}</li>' for y, t, d in eds)
    themes = ["African literature", "History", "Language", "Culture", "Education", "Heritage", "Society"]
    body = f'''{page_hero("Literary Development / Funda Mpondo", "Funda Mpondo", "Where African Stories, Knowledge and Languages Meet the World.", "funda-hero", "wash-red", [("/", "Home"), (LD, "Literary Development"), (LD + "funda-mpondo/", "Funda Mpondo")])}
{on_page([("about", "About"), ("festival", "Festival"), ("research-day", "Research Day"), ("esigela", "Esigela SA"), ("heritage", "Language and heritage"), ("conversations", "Conversations"), ("language-board", "IsiMpondo Language Board")])}

<section class="sec" id="about"><div class="wrap split">
<div><p class="kicker">About Funda Mpondo</p><h2 class="mt-s">A year-round platform, founded by KTP</h2>
<p class="lead mt-s">Funda Mpondo is a literary, educational, research, language and cultural platform founded by {NAME} in 2022.</p>
<p>It began as an idea on a whiteboard and a one-day event for Mpondoland. Today it runs through the year: an international literary festival, a research day, a learners' programme, language and heritage work, and conversations between writers and readers. Writers, academics and storytellers come from across South Africa and from countries such as Ghana, Kenya, Malawi and Lesotho.</p>
<a class="link-arrow mt-s" href="/news/mukurukuru-media-feature/">Read the story {ic("arrow")}</a></div>
<div>{ph("funda-mpondo", "Women in Mpondo dress at the Funda Mpondo backdrop", "", ";aspect-ratio:4/5")}</div>
</div></section>

<section class="sec sec-cream"><div class="wrap">
{sec_head("How Funda Mpondo is structured", "Six parts, one platform")}
<div class="comps">{comp_html}</div>
</div></section>

<section class="sec sec-soft" id="festival"><div class="wrap split" style="align-items:start">
<div><p class="kicker">The flagship gathering</p><h2 class="mt-s">Funda Mpondo International Literary Festival</h2>
<p class="lead mt-s">Held every year in Lusikisiki, the festival brings local and international writers, poets, academics and readers together, and brings visitors and business to the town.</p>
<div class="btns mt-m"><a class="btn btn-white" href="/contact/?topic=funda-mpondo">Attend, exhibit or partner {ic("arrow")}</a></div></div>
<div class="panel-light"><h3>The festival so far</h3><ul class="timeline mt-s">{rows}</ul>
<p class="muted small">Next festival: dates and venue will be announced in <a href="/news/">News &amp; Insights</a>.</p></div>
</div></section>

<section class="sec" id="research-day"><div class="wrap split">
<div>{ph("research-day", "A panel discussion on the Funda Mpondo stage", "", ";aspect-ratio:4/3")}</div>
<div><p class="kicker blue">Funda Mpondo Research Day</p><h2 class="mt-s">Advancing Research. Documenting Knowledge. Shaping African Intellectual Discourse.</h2>
<p class="lead mt-s">Research Day creates space for researchers, academics, writers, cultural practitioners and other knowledge producers to present research and take part in scholarly dialogue.</p>
<p>It has its own programme, separate from the festival's literary events, so that research about Africa is presented, questioned and recorded in Mpondoland itself.</p>
<h3 class="mt-m small-h">Themes may include</h3>
<ul class="tags">{"".join(f"<li>{e(t)}</li>" for t in themes)}</ul>
<div class="btns mt-m"><a class="btn btn-blue" href="/contact/?topic=research">Present or collaborate {ic("arrow")}</a></div></div>
</div></section>

<section class="sec sec-soft" id="esigela"><div class="wrap split flip">
<div>{ph("esigela", "Learners listening during a programme session", "", ";aspect-ratio:4/3")}</div>
<div><p class="kicker">Part of Funda Mpondo</p><h2 class="mt-s">Esigela SA Learners' Literary Development Programme</h2>
<p class="lead mt-s" style="color:#3A2A08">Esigela SA helps learners read more, write their own stories and see their names on a real book.</p>
<p>It began in May 2022 with a pilot at Toli High School in Lusikisiki. 89 learners took part, and their short stories became <em>Surviving a Global Pandemic</em>, about the lessons of Covid-19. Esigela SA keeps its own name and purpose as part of Funda Mpondo.</p>
<ul class="ticks mt-m">
<li>{ic("check")}<span>Read Aloud days and reading campaigns</span></li>
<li>{ic("check")}<span>Writing workshops</span></li>
<li>{ic("check")}<span>Publishing learners' stories</span></li>
<li>{ic("check")}<span>A high school career expo, co-hosted with Align With God's Purpose NPO</span></li>
</ul>
<p class="mt-m">Results include an Avbob trolley library for Luqoqweni J.S.S., and <em>Empowering Young Voices</em>, essays by 15 learners chosen from over 1,000 entries in the NYDA Internet In A Box Writing Competition.</p>
<div class="btns mt-m"><a class="btn btn-ink" href="{LD}#schools">Our work in schools {ic("arrow")}</a></div></div>
</div></section>

<section class="sec" id="heritage"><div class="wrap split">
<div><p class="kicker">Language, Culture and Heritage</p><h2 class="mt-s">Keeping our languages and stories alive</h2>
<p class="lead mt-s">Activities focused on African languages, oral traditions and cultural knowledge, with isiMpondo and Mpondoland heritage at the centre.</p>
<p>Storytelling sessions such as My Grandmother's Story, led by Dr Gcina Mhlophe in 2025, connect the generations and put oral traditions on record.</p></div>
<div>{ph("heritage", "A guest writes on the 'Where did our story meet?' board", "", ";aspect-ratio:4/3")}</div>
</div></section>

<section class="sec sec-cream" id="conversations"><div class="wrap split flip">
<div><p class="kicker blue">Literary Conversations and Book Engagements</p><h2 class="mt-s">Writers and readers, in conversation</h2>
<p class="lead mt-s">Panel discussions, book launches, reviews and engagements with writers and readers, at the festival and through the year.</p>
<div class="btns mt-m"><a class="btn btn-line" href="/contact/?topic=funda-mpondo">Propose a book engagement {ic("arrow")}</a></div></div>
<div>{ph("conversations", "Nomawele Njongo signs a book for a reader", "", ";aspect-ratio:4/3")}</div>
</div></section>

<section class="sec" id="language-board"><div class="wrap">
<div class="board" data-rv>
<p class="kicker">IsiMpondo Language Board</p>
<h2 class="mt-s">Preserving Our Language. Advancing Its Development. Securing Its Future.</h2>
<p class="lead mt-s">The IsiMpondo Language Board works on the research, documentation, development, standardisation and promotion of isiMpondo, and on preserving the linguistic and cultural knowledge it carries.</p>
<p>Funda Mpondo engages and collaborates with the Board, so that its language work has a place within the wider literary and cultural life of Funda Mpondo.</p>
<p class="note">The IsiMpondo Language Board is an independent body with its own identity, leadership, governance and history. It is not owned by KTP and is not part of Funda Mpondo. Our relationship is one of engagement and collaboration.</p>
<div class="btns mt-m"><a class="btn btn-ink" href="/contact/?topic=research">Language and heritage collaboration {ic("arrow")}</a></div>
</div>
</div></section>
{cta_band("sec-ink", "Be part of Funda Mpondo", "Attend, present research, exhibit, partner with us or bring your school.", [("Get in touch", "/contact/?topic=funda-mpondo", "btn-red"), ("Partnerships", "/contact/?topic=partnerships", "btn-ghost")])}'''
    return page(LD + "funda-mpondo/", "Funda Mpondo", "Funda Mpondo: Where African Stories, Knowledge and Languages Meet the World. A year-round literary, educational, research, language and cultural platform founded by KwaziThina Publishers.", body)

def gala():
    body = f'''{page_hero("Literary Development / KTP Lit Gala", "KTP Lit Gala", "KwaziThina Publishers' platform for literary recognition and celebration.", "gala-hero", "", [("/", "Home"), (LD, "Literary Development"), (LD + "lit-gala/", "KTP Lit Gala")])}
<section class="sec"><div class="wrap split">
<div><p class="kicker">About the gala</p><h2 class="mt-s">Celebrating African literature</h2>
<p class="lead mt-s">The KTP Lit Gala brings writers, readers, educators and partners together to celebrate storytelling, promote reading and recognise those who grow African literature.</p>
<p>Every guest goes home with a book.</p></div>
<div>{ph("lit-gala", "A speech at the KTP Lit Gala", "", ";aspect-ratio:4/3")}</div>
</div></section>
<section class="sec sec-cream"><div class="wrap">
{sec_head("History", "The galas so far")}
<div class="cards two">
<div class="card" data-rv><p class="kicker">2023</p><h3 class="mt-s">Inaugural KTP Lit Gala</h3><p class="muted">Hosted in partnership with Amaro Literacy Mission at Radisson Blu, Sandton.</p></div>
<div class="card" data-rv><p class="kicker blue">2024</p><h3 class="mt-s">Second KTP Lit Gala</h3><p class="muted">Held in partnership with Brand South Africa during the Funda Mpondo International Literary Festival at the Lusikisiki Health Resource Centre.</p></div>
</div>
</div></section>
{cta_band("sec-red", "Partner with us or attend the next gala", "Tell us how you'd like to be part of it.", [("Get in touch", "/contact/?topic=lit-gala", "btn-white")])}'''
    return page(LD + "lit-gala/", "KTP Lit Gala", "The KTP Lit Gala is KwaziThina Publishers' literary recognition and celebration platform. Inaugural gala 2023, Radisson Blu, Sandton; second gala 2024, Lusikisiki.", body)

# ---------------------------------------------------------------- news, gallery

def news_page():
    present = {n.get("category") for n in NEWS}
    chips = "".join(f'<button type="button" class="chip" data-filter="{k}" aria-pressed="false">{e(t)}</button>' for k, t in NEWS_CATS if k in present)
    body = f'''{page_hero("News &amp; Insights", "News &amp; Insights", "Announcements, book releases, programme and festival updates, recognition, and what others write about KTP.", "news-hero", "", [("/", "Home"), ("/news/", "News &amp; Insights")])}
<section class="sec"><div class="wrap">
<div class="shelf-tools" role="group" aria-label="Show news by type" data-filter-for="newslist" hidden><button type="button" class="chip" data-filter="all" aria-pressed="true">All</button>{chips}<span class="shelf-count" aria-live="polite"></span></div>
<div class="news-grid" id="newslist">{"".join(news_card(n, "h2") for n in NEWS)}</div>
</div></section>
<section class="sec sec-cream" id="events"><div class="wrap">
{sec_head("Events", "Upcoming events")}
{events_block()}
</div></section>
{cta_band("sec-ink", "Media enquiries", "Writing about KTP, our authors or our programmes? We'd love to help.", [("Contact us", "/contact/?topic=media", "btn-red")])}'''
    return page("/news/", "News & Insights", "News from KwaziThina Publishers: announcements, book releases, author features, festival updates, research and language, partnerships and recognition.", body)

def news_item(n):
    url = f'{DOMAIN}/news/{n["slug"]}/'
    img = n.get("image") or ""
    link = n.get("link") or ""
    ext = link.startswith("https://")
    share = [("WhatsApp", "https://wa.me/?text=" + quote(n["title"] + " " + url)), ("Facebook", "https://www.facebook.com/sharer/sharer.php?u=" + quote(url, safe="")),
             ("LinkedIn", "https://www.linkedin.com/sharing/share-offsite/?url=" + quote(url, safe="")), ("X", "https://twitter.com/intent/tweet?url=" + quote(url, safe="") + "&text=" + quote(n["title"]))]
    others = [x for x in NEWS if x is not n][:3]
    body = f'''<article class="sec article"><div class="wrap">
{crumbs_html([("/", "Home"), ("/news/", "News & Insights"), (f"/news/{n['slug']}/", n["title"])])}
<div class="art-in mt-m">
<p class="nc-meta"><span>{e(NEWS_CAT.get(n.get("category"), "News"))}</span><time datetime="{e(n.get("date"))}">{fmt_date(n.get("date"))}</time></p>
<h1 class="art-title">{e(n["title"])}</h1>
<p class="lead mt-s">{e(n.get("summary"))}</p>
{f'<figure class="art-img{" is-cover" if "/covers/" in img else ""}"><img src="{e(img)}" alt="{e(n.get("image_alt"))}"></figure>' if exists(img) else ""}
<div class="prose mt-m">{paras(n.get("body"))}</div>
{f'<p class="mt-m"><a class="btn btn-ink" href="{e(link)}"{" target=_blank rel=noopener" if ext else ""}>{e(n.get("link_label") or "Read more")} {ic("out" if ext else "arrow")}</a></p>' if link else ""}
<div class="share mt-l"><span>{ic("share")} Share</span>{"".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{t}</a>' for t, u in share)}<button type="button" class="copy-link" data-url="{e(url)}" hidden>Copy link</button></div>
</div>
{f'<div class="mt-l"><h2 class="sub-h">More news</h2><div class="news-grid mt-s">{"".join(news_card(x) for x in others)}</div></div>' if others else ""}
<p class="mt-l"><a class="link-arrow" href="/news/">{ic("back")} All news</a></p>
</div></article>'''
    ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": n["title"], "datePublished": n.get("date"),
          "publisher": {"@type": "Organization", "name": NAME, "logo": {"@type": "ImageObject", "url": DOMAIN + "/icon-512.png"}}, "url": url}
    if exists(img):
        ld["image"] = DOMAIN + img
    return page(f'/news/{n["slug"]}/', n["title"], (n.get("summary") or n["title"])[:155], body, image=img if exists(img) else "/og-image.jpg", ld=[ld], kind="article")

def gallery_page():
    albums = []
    for g in GALLERY:
        gid = slugify(g.get("programme") or g["title"])
        figs = []
        for p in g["photos"]:
            src = p.get("image") if isinstance(p, dict) else p
            cap = p.get("caption", "") if isinstance(p, dict) else ""
            if not exists(src):
                continue
            sm = src.replace(".jpg", "-sm.jpg")
            thumb = sm if exists(sm) else src
            figs.append(f'<figure><a href="{e(src)}" data-lb data-cap="{e(cap)}"><img src="{e(thumb)}" alt="{e(cap or g["title"])}" loading="lazy"></a>{f"<figcaption>{e(cap)}</figcaption>" if cap else ""}</figure>')
        meta = " &middot; ".join(filter(None, [fmt_date(g.get("date"), False), e(g.get("place"))]))
        albums.append((gid, g["title"], f'<section class="album" id="{gid}"><h2>{e(g["title"])}</h2>{f"<p class=meta>{meta}</p>" if meta else ""}<div class="grid-photos">{"".join(figs)}</div></section>'))
    body = f'''{page_hero("Gallery", "Moments from our work.", "Photographs from KTP's programmes, events and publishing work, organised by programme.", "gallery-hero", "", [("/", "Home"), ("/gallery/", "Gallery")])}
{on_page([(i, t) for i, t, h in albums]) if albums else ""}
<section class="sec"><div class="wrap albums">{"".join(h for i, t, h in albums) or '<p class="empty">Photo albums are on the way.</p>'}</div></section>
{cta_band("sec-ink", "Watch us on YouTube", "Interviews, festival stages and gala moments.", [("Visit our channel", "https://www.youtube.com/@kwazithinapublishing", "btn-red")])}'''
    return page("/gallery/", "Gallery", "Photographs from KwaziThina Publishers: Funda Mpondo, school programmes, the KTP Lit Gala and publishing events.", body)

# ---------------------------------------------------------------- contact, privacy, 404

TOPICS = [("publishing", "Publishing services"), ("books", "Book purchases and bulk orders"), ("submissions", "Author submissions"),
          ("schools", "School and literary development programmes"), ("funda-mpondo", "Funda Mpondo"),
          ("research", "Research, language and heritage collaboration"), ("lit-gala", "KTP Lit Gala"),
          ("partnerships", "Partnerships"), ("media", "Media enquiries"), ("general", "General enquiries")]

def contact():
    opts = '<option value="" disabled selected>Choose a reason</option>' + "".join(f'<option value="{k}">{e(t)}</option>' for k, t in TOPICS)
    body = f'''{page_hero("Contact", "Contact KTP.", "Tell us what you're contacting us about, and the right person will reply within two working days.", "contact-hero", "wash-red", [("/", "Home"), ("/contact/", "Contact")])}
<section class="sec"><div class="wrap split" style="align-items:start">
<div>
<h2>Send us a message</h2>
<div class="mt-m">{form_open()}
<div class="field"><label for="f-topic">What is your enquiry about?</label><select id="f-topic" name="topic" required>{opts}</select></div>
{form_fields_common("f")}
<div class="field"><label for="f-msg">Your message</label><textarea id="f-msg" name="message" required></textarea></div>
{form_close("Send message")}</div>
</div>
<div>
<div class="card">
<h2 class="h-sm">Other ways to reach us</h2>
<ul class="contact-list mt-m">
<li><span class="sq blue">{ic("mail")}</span><div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
<li><span class="sq">{ic("phone")}</span><div><b>Phone</b><a href="tel:{TEL}">{TEL_SHOW}</a></div></li>
<li><span class="sq yellow">{ic("chat")}</span><div><b>WhatsApp</b><a href="https://wa.me/{WA}" target="_blank" rel="noopener">{WA_SHOW}</a></div></li>
<li><span class="sq ink">{ic("pin")}</span><div><b>Visit</b>{e(ADDRESS)}<br><a href="https://www.google.com/maps/search/?api=1&amp;query=Luqoqweni%2C%20Lusikisiki%2C%20Eastern%20Cape" target="_blank" rel="noopener">Open in Google Maps</a></div></li>
</ul>
<div class="btns mt-m">{"".join(f'<a class="btn btn-line btn-sm" href="{u}" target="_blank" rel="noopener">{ic(k)} {n}</a>' for k, n, u in SOCIAL)}</div>
</div>
<div class="card mt-m"><h2 class="h-sm">Publishing your book?</h2><p class="muted">Use our publishing enquiry form so we have the details we need.</p><a class="link-arrow" href="/publishing/#enquire">Publishing enquiry {ic("arrow")}</a></div>
</div>
</div></section>'''
    return page("/contact/", "Contact", "Contact KwaziThina Publishers about publishing, book orders, author submissions, school programmes, Funda Mpondo, research and language, the KTP Lit Gala, partnerships or media.", body)

def thank_you():
    body = f'''<section class="hero pattern"><div class="wrap" style="max-width:760px">
<p class="kicker">Message sent</p><h1 class="mt-s">Thank you.</h1>
<p class="lead mt-s">Your message is on its way to {NAME}. We reply within two working days.</p>
<div class="btns mt-m"><a class="btn btn-ink" href="/">Back to the home page {ic("arrow")}</a><a class="btn btn-line" href="/books/">Explore our books</a></div>
</div></section>'''
    return page("/contact/thank-you/", "Thank you", "Your message has been sent.", body)

def privacy():
    body = f'''{page_hero("Privacy", "Privacy notice", "How we look after the details you share with us.", "privacy-hero", "", [("/", "Home"), ("/privacy/", "Privacy")])}
<section class="sec"><div class="wrap prose">
<p>{NAME} respects your privacy and follows South Africa's Protection of Personal Information Act (POPIA).</p>
<h2>What we collect</h2>
<p>When you use a form on this website, we receive your name, email address, phone number and organisation (if you give them), the reason for your enquiry and your message. When you buy a book online, our payment provider, Paystack, collects what it needs to process the payment and delivery.</p>
<h2>How we use it</h2>
<ul><li>To reply to your enquiry.</li><li>To process and deliver your order.</li><li>To tell you about our books and events, only if you ask us to.</li></ul>
<p>We don't sell or rent your details to anyone.</p>
<h2>Visitor statistics</h2>
<p>We count visits to this website with Cloudflare Web Analytics, which does not use cookies and does not track you across other websites.</p>
<h2>Services we use</h2>
<p>This website is hosted by Cloudflare. Form messages are delivered by Web3Forms. Online payments are handled by Paystack. Each looks after data under its own privacy policy.</p>
<h2>Your rights</h2>
<p>You can ask to see, correct or delete the personal details we hold about you. Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Contact</h2>
<p>{NAME}, {e(ADDRESS)}. <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>'''
    return page("/privacy/", "Privacy notice", "How KwaziThina Publishers handles your personal information.", body)

def notfound():
    links = [("/", "Home"), ("/about/", "About KTP"), ("/publishing/", "Publishing"), ("/books/", "Our Books"), ("/authors/", "Our Authors"), (LD, "Literary Development"), ("/news/", "News & Insights"), ("/contact/", "Contact")]
    body = f'''<section class="hero pattern"><div class="wrap" style="max-width:860px">
<p class="kicker">Page not found</p>
<h1 class="mt-s">This page has moved, or never existed.</h1>
<p class="lead mt-s">Our website is new, so some old links point to pages that have moved. Try one of these:</p>
<ul class="nf-links mt-m">{"".join(f'<li><a href="{u}">{e(t)} {ic("arrow")}</a></li>' for u, t in links)}</ul>
</div></section>'''
    return page("/404.html", "Page not found", "This page could not be found.", body)

# ---------------------------------------------------------------- write everything

def pages():
    out = {
        "index.html": home(), "about/index.html": about(), "publishing/index.html": publishing(),
        "books/index.html": books_page(), "authors/index.html": authors_page(),
        "literary-development/index.html": literary_development(), "literary-development/atabi/index.html": atabi(),
        "literary-development/funda-mpondo/index.html": funda(), "literary-development/lit-gala/index.html": gala(),
        "news/index.html": news_page(), "gallery/index.html": gallery_page(), "contact/index.html": contact(),
        "contact/thank-you/index.html": thank_you(), "privacy/index.html": privacy(), "404.html": notfound(),
    }
    for b in BOOKS:
        out[f'books/{b["slug"]}/index.html'] = book_page(b)
    for a in AUTHORS:
        out[f'authors/{a["slug"]}/index.html'] = author_page(a)
    for n in NEWS:
        out[f'news/{n["slug"]}/index.html'] = news_item(n)
    return out

GENERATED = ["index.html", "about", "publishing", "books", "authors", "literary-development", "news", "gallery", "contact", "privacy", "404.html",
             "publish", "initiatives"]

if __name__ == "__main__":
    import shutil
    for g in GENERATED:   # clear old generated pages so removed books or news do not linger
        p = SITE / g
        if p.is_dir():
            shutil.rmtree(p)
        elif p.exists():
            p.unlink()
    out = pages()
    for rel, htm in out.items():
        f = SITE / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(htm, encoding="utf-8")
    urls = [r for r in out if r not in ("404.html", "contact/thank-you/index.html")]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
        "".join(f"  <url><loc>{DOMAIN}/{u.replace('index.html', '')}</loc></url>\n" for u in urls) + "</urlset>\n"
    (SITE / "sitemap.xml").write_text(sm, encoding="utf-8")
    print("built", len(out), "pages")
