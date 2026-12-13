#!/usr/bin/env python3
"""Builds the KwaziThina Publishers site pages into ../site.

The live site has no build step: these pages are plain HTML files. This script only
exists so the shared header, footer and icons stay identical on every page.
Run it with:  python3 tools/build.py
"""
from pathlib import Path
import html

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://kwazithina.co.za"
VERSION = "1"

WA = "27614461891"
WA_TEXT = "Hello%20KwaziThina%2C%20"

ICONS = {
 "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 "pen": '<path d="M12 20h9"/><path d="M16.376 3.622a1 1 0 0 1 3.002 3.002L7.368 18.635a2 2 0 0 1-.855.506l-2.872.838a.5.5 0 0 1-.62-.62l.838-2.872a2 2 0 0 1 .506-.854z"/>',
 "book": '<path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/>',
 "cap": '<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>',
 "hands": '<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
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
 "heart": '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
 "menu": '<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h16"/>',
 "down": '<path d="m6 9 6 6 6-6"/>',
 "megaphone": '<path d="m3 11 18-5v12L3 14v-3z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/>',
 "star": '<path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z"/>',
 "facebook": '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
 "instagram": '<rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><path d="M17.5 6.5h.01"/>',
 "youtube": '<path d="M2.5 17a24.12 24.12 0 0 1 0-10 2 2 0 0 1 1.4-1.4 49.56 49.56 0 0 1 16.2 0A2 2 0 0 1 21.5 7a24.12 24.12 0 0 1 0 10 2 2 0 0 1-1.4 1.4 49.55 49.55 0 0 1-16.2 0A2 2 0 0 1 2.5 17"/><path d="m10 15 5-3-5-3z"/>',
 "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/>',
}

def ic(name):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[name]}</svg>'

def e(s):
    return html.escape(s, quote=True)

def ph(name, label, cls="", extra=""):
    """A photo slot. Shows the photo /assets/photos/<name>.jpg when it exists, the brand pattern until then."""
    src = f"/assets/photos/{name}.jpg"
    return (f'<div class="ph {cls}" data-img="{src}" style="--img:url(\'{src}\'){extra}" role="img" aria-label="{e(label)}">'
            f'<span class="ph-label" aria-hidden="true">Photo: {e(label)} ({name}.jpg)</span></div>')

def wash_img(name):
    src = f"/assets/photos/{name}.jpg"
    return f'<div class="wash-img" data-img="{src}" style="--img:url(\'{src}\')" aria-hidden="true"></div>'

def todo(text):
    return f'<mark class="todo">[{e(text)}]</mark>'

SOCIAL = [
    ("facebook", "Facebook", "https://www.facebook.com/KwaziThina"),
    ("instagram", "Instagram", "https://www.instagram.com/kwazithinapublishers/"),
    ("youtube", "YouTube", "https://www.youtube.com/@kwazithinapublishing"),
    ("linkedin", "LinkedIn", "https://www.linkedin.com/company/kwazithina-publishers-ktp/"),
]

INITS = [
    ("/initiatives/atabi/", "Africa Teen Authors Book Initiative", "ATABI: teen writers across Africa"),
    ("/initiatives/funda-mpondo/", "Funda Mpondo Literary Festival", "Our yearly festival in Lusikisiki"),
    ("/initiatives/esigela/", "Esigela SA Learners Book Initiative", "Reading and writing in schools"),
    ("/initiatives/lit-gala/", "KTP Lit Gala", "An evening for African literature"),
]

def header(path):
    def cur(p):
        return ' aria-current="page"' if path == p else ""
    in_init = path.startswith("/initiatives/")
    dd_items = "".join(f'<a href="{u}"{cur(u)}>{e(t)}<span>{e(s)}</span></a>' for u, t, s in [("/initiatives/", "All initiatives", "How we grow readers and writers")] + INITS)
    mob_init = "".join(f'<a class="sub" href="{u}">{e(t)}</a>' for u, t, s in INITS)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
<div class="wrap head-in">
<a class="brand" href="/" aria-label="KwaziThina Publishers, home"><img src="/assets/img/ktp-mark.png" alt="" width="52" height="38"><span>KwaziThina<small>Publishers</small></span></a>
<nav class="nav" aria-label="Main">
<a href="/publish/"{cur("/publish/")}>Publish with us</a>
<a href="/books/"{cur("/books/")}>Books</a>
<a href="/authors/"{cur("/authors/")}>Authors</a>
<details class="dd{" is-current" if in_init else ""}"><summary>Initiatives {ic("down")}</summary><div class="dd-panel">{dd_items}</div></details>
<a href="/about/"{cur("/about/")}>About</a>
<a href="/news/"{cur("/news/")}>News</a>
<a href="/contact/"{cur("/contact/")}>Contact</a>
</nav>
<a class="btn btn-red btn-sm head-cta" href="/contact/?topic=publish">Book a free call</a>
<details class="mob"><summary aria-label="Open the menu">{ic("menu")} Menu</summary>
<nav class="mob-panel" aria-label="Main">
<a href="/">Home</a>
<a href="/publish/">Publish with us</a>
<a href="/books/">Books</a>
<a href="/authors/">Authors</a>
<a href="/initiatives/">Initiatives</a>
{mob_init}
<a href="/about/">About</a>
<a href="/gallery/">Gallery</a>
<a href="/news/">News</a>
<a href="/contact/">Contact</a>
<a class="btn btn-red" href="/contact/?topic=publish">Book a free call {ic("arrow")}</a>
</nav></details>
</div>
</header>'''

def footer():
    soc = "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="KwaziThina on {n}">{ic(k)}</a>' for k, n, u in SOCIAL)
    inits = "".join(f'<li><a href="{u}">{e(t)}</a></li>' for u, t, s in INITS)
    return f'''<footer class="site-foot">
<div class="wrap">
<div class="foot-grid">
<div>
<div class="foot-brand"><img src="/assets/img/ktp-mark.png" alt="" width="58" height="42"><b>KwaziThina<br>Publishers</b></div>
<p>A Pan-African publisher from Lusikisiki, Eastern Cape. We help African writers publish, and we grow readers and writers in our communities.</p>
<div class="socials">{soc}</div>
</div>
<div><h2>Explore</h2><ul>
<li><a href="/publish/">Publish with us</a></li><li><a href="/books/">Books</a></li><li><a href="/authors/">Authors</a></li><li><a href="/about/">About</a></li><li><a href="/gallery/">Gallery</a></li><li><a href="/news/">News</a></li>
</ul></div>
<div><h2>Initiatives</h2><ul>{inits}</ul></div>
<div><h2>Get in touch</h2><ul>
<li><a href="mailto:info@kwazithina.co.za">info@kwazithina.co.za</a></li>
<li><a href="tel:+27793061668">+27 79 306 1668</a></li>
<li><a href="https://wa.me/{WA}">WhatsApp +27 61 446 1891</a></li>
<li>Mzintlava A/A, Luqoqweni Section C,<br>Lusikisiki, Eastern Cape, 4820</li>
</ul></div>
</div>
<div class="foot-bottom"><span>&copy; <span data-year>2026</span> KwaziThina Publishers. All rights reserved.</span><span><a href="/privacy/">Privacy</a></span></div>
</div>
</footer>
<div class="foot-tiles" aria-hidden="true"><i></i><i></i><i></i></div>
<a class="wa" href="https://wa.me/{WA}?text={WA_TEXT}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{ic("chat")}</a>'''

def page(path, title, desc, body, extra_head=""):
    full_title = title if title.startswith("KwaziThina") else f"{title} | KwaziThina Publishers"
    url = DOMAIN + path
    return f'''<!doctype html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#E4040C">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/icon-192.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/baloo2-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/nunito-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css?v={VERSION}">
{extra_head}</head>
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

def cta_band(color="sec-ink", title="Ready to tell your story?", text="Book a free call. We'll talk about your book, your goals and the best way to get there.", btn="Book a free call", href="/contact/?topic=publish"):
    btn_cls = "btn-red" if color != "sec-red" else "btn-white"
    return f'''<section class="sec-tight"><div class="wrap"><div class="cta-band {color}" data-rv>
<div><h2>{title}</h2><p class="lead">{text}</p></div>
<div class="btns"><a class="btn {btn_cls}" href="{href}">{btn} {ic("arrow")}</a></div>
</div></div></section>'''

def page_hero(kicker, title, lead, photo, tone="", crumbs=None, btns=""):
    cr = ""
    if crumbs:
        cr = '<p class="crumbs">' + " / ".join(f'<a href="{u}">{e(t)}</a>' for u, t in crumbs) + "</p>"
    return f'''<section class="page-hero wash {tone}">{wash_img(photo)}
<div class="wrap">{cr}<p class="kicker mt-s">{kicker}</p><h1>{title}</h1><p class="lead">{lead}</p>{btns}</div></section>'''

# ---------------------------------------------------------------- shared blocks

PATHS = f'''<h2 class="paths-title">What brings you here?</h2>
<div class="paths">
<a class="path path-red" href="/publish/"><span class="p-ic">{ic("pen")}</span><h3>I want to publish</h3><p>Turn your manuscript into a real book, in 90 days.</p><span class="p-go">How it works {ic("arrow")}</span></a>
<a class="path path-blue" href="/books/"><span class="p-ic">{ic("book")}</span><h3>I want to read</h3><p>Stories by African writers, from memoirs to teen anthologies.</p><span class="p-go">Shop the books {ic("arrow")}</span></a>
<a class="path path-yellow" href="/initiatives/"><span class="p-ic">{ic("cap")}</span><h3>Schools and teens</h3><p>Writing programmes that turn young people into authors.</p><span class="p-go">See our initiatives {ic("arrow")}</span></a>
<a class="path path-ink" href="/contact/?topic=partner"><span class="p-ic">{ic("hands")}</span><h3>I want to partner</h3><p>Support a festival, a gala or books for a school.</p><span class="p-go">Work with us {ic("arrow")}</span></a>
</div>'''

PARTNERS = ["Brand South Africa", "National Heritage Council", "Walter Sisulu University", "Department of Education",
            "Magwa Tea SA", "Amaro Literacy Mission", "Eastern Cape Women Writers Association", "Gandundu Lodge", "Nase Construction",
            "Align With God's Purpose NPO"]
RIBBON = '<div class="ribbon" aria-label="Partners and supporters"><div class="ribbon-track">' + \
    "".join(f"<span>{e(p)}</span>" for p in PARTNERS) + "".join(f'<span aria-hidden="true">{e(p)}</span>' for p in PARTNERS) + "</div></div>"

STEPS = [
    ("Shape your story", "Step 1", "We read your manuscript with you and make it the best it can be.",
     ["A close read of your manuscript", "Editing for flow, clarity and voice", "Your African voice kept, never watered down"]),
    ("Build your book", "Step 2", "Your words become a real, professional book.",
     ["Cover design", "Page layout and formatting", "Your own ISBN, so stores and libraries can stock it"]),
    ("Build your author brand", "Step 3", "Readers buy from authors they know. We help them get to know you.",
     ["A brand strategy guide made for you", "12 weekly coaching sessions", "Ready-to-use marketing templates"]),
    ("Launch and sell", "Step 4", "Day 90: your book goes out into the world.",
     ["A launch plan and timeline", "Marketing copy for your book", "Introductions to our distribution partners and network"]),
]

def journey(light=False):
    tabs = "".join(f'<button type="button" class="step-btn" role="tab" id="st-{i}" aria-controls="sp-{i}" aria-selected="{"true" if i == 0 else "false"}"><span class="n">{i + 1}</span><span>{e(t)}<small>{e(s)}</small></span></button>' for i, (t, s, l, items) in enumerate(STEPS))
    panels = "".join(f'''<div class="step-panel" role="tabpanel" id="sp-{i}" aria-labelledby="st-{i}"><p class="kicker">{e(s)} of 4</p><h3>{e(t)}</h3><p>{e(l)}</p>
<ul>{"".join(f"<li>{ic('check')}<span>{e(x)}</span></li>" for x in items)}</ul>
<div class="bar" aria-hidden="true"><i style="width:{(i + 1) * 25}%"></i></div></div>''' for i, (t, s, l, items) in enumerate(STEPS))
    return f'''<div class="journey" data-journey>
<div class="steps" role="tablist" aria-label="The four steps of the 90-day journey">{tabs}</div>
<div>{panels}</div>
</div>'''

def pack_list():
    packs = [
        ("Publishing", "Everything to turn your manuscript into a finished book.", ["Editing, design and formatting", "Your ISBN", "Launch plan and timeline", "Marketing copy for your book"]),
        ("Author brand", "Build a name readers remember and follow.", ["Brand strategy guide", "12 weekly coaching sessions", "Marketing templates"]),
        ("Ecosystem", "Keep your book selling after launch day.", ["The KTP author network", "Introductions to distribution partners", "A plan for more than one income stream"]),
    ]
    return '<div class="packs">' + "".join(f'''<article class="pack" data-rv><h3>{e(t)}</h3><p class="muted">{e(d)}</p><ul>{"".join(f"<li>{ic('check')}<span>{e(x)}</span></li>" for x in items)}</ul>
<p class="price">Price: {todo("price")}</p><a class="btn btn-line btn-sm" href="/contact/?topic=publish">Ask about this {ic("arrow")}</a></article>''' for t, d, items in packs) + "</div>"

INIT_CARDS = f'''<div class="cards">
<a class="icard" href="/initiatives/atabi/" data-rv>{ph("atabi", "ATABI teen writers")}<div class="ic-body"><span class="since">Since 2021</span><h3>Africa Teen Authors Book Initiative</h3><p>A yearly writing programme for teens. The best stories become a book.</p><span class="p-go">Find out more {ic("arrow")}</span></div></a>
<a class="icard" href="/initiatives/funda-mpondo/" data-rv>{ph("funda-mpondo", "Funda Mpondo festival")}<div class="ic-body"><span class="since">Since 2022</span><h3>Funda Mpondo Literary Festival</h3><p>Our yearly festival of stories and heritage in Lusikisiki.</p><span class="p-go">Find out more {ic("arrow")}</span></div></a>
<a class="icard" href="/initiatives/esigela/" data-rv>{ph("esigela", "Learners with their book")}<div class="ic-body"><span class="since">Since 2022</span><h3>Esigela SA Learners Book Initiative</h3><p>Reading and writing in schools. Learners become published authors.</p><span class="p-go">Find out more {ic("arrow")}</span></div></a>
<a class="icard" href="/initiatives/lit-gala/" data-rv>{ph("lit-gala", "KTP Lit Gala")}<div class="ic-body"><span class="since">Since 2023</span><h3>KTP Lit Gala</h3><p>An evening that honours African writers. Every guest leaves with a book.</p><span class="p-go">Find out more {ic("arrow")}</span></div></a>
</div>'''

REEL = '<div class="reel" aria-hidden="true"><div class="reel-track">' + "".join(ph(f"reel-{i}", f"Event photo {i}") for i in list(range(1, 9)) * 2) + "</div></div>"

# ---------------------------------------------------------------- pages

def home():
    body = f'''<section class="hero pattern">
<div class="wrap hero-grid">
<div>
<h1>Your story, a real book, <span class="accent">in 90 days.</span></h1>
<p class="lead">We help African writers edit, design, print and sell their books. Step by step, in plain words.</p>
<div class="btns"><a class="btn btn-red" href="/publish/">Publish my book {ic("arrow")}</a><a class="btn btn-line" href="/books/">Shop the books</a></div>
<p class="hero-note">{ic("pin")} <span>Based in <strong>Lusikisiki, Eastern Cape</strong>. Publishing African stories since 2019.</span></p>
</div>
<div class="mosaic" aria-label="Photos from KwaziThina events">
<div class="tile tile-k duo duo-red" data-rv data-img="/assets/photos/home-1.jpg" style="--img:url('/assets/photos/home-1.jpg')"><span class="letter" aria-hidden="true">K</span></div>
<div class="tile tile-t duo duo-blue" data-rv data-img="/assets/photos/home-2.jpg" style="--img:url('/assets/photos/home-2.jpg')"><span class="letter" aria-hidden="true">T</span></div>
<div class="tile tile-p" data-rv style="background:var(--yellow)">{ph("home-3", "Author with her book", "", ";position:absolute;inset:0;border-radius:0")}<span class="letter" aria-hidden="true">P</span></div>
<div class="journey-card" aria-hidden="true">
<h3>Your book</h3><p class="meta">How your 90 days run</p>
<div class="jc-row"><span>Shape your story</span><span class="pill pill-done">Done</span></div>
<div class="jc-row"><span>Build your book</span><span class="pill pill-done">Done</span></div>
<div class="jc-row"><span>Author brand</span><span class="pill pill-now">This week</span></div>
<div class="jc-row"><span>Launch day</span><span class="pill pill-next">Day 90</span></div>
</div>
</div>
</div>
</section>

<section class="sec-tight"><div class="wrap">{PATHS}</div></section>

{RIBBON}

<section class="sec-tight"><div class="wrap"><div class="stats">
<div class="stat" data-rv><b>2019</b><span>The year KTP began, with our founder's own book</span></div>
<div class="stat" data-rv><b>20</b><span>Books in our shop, in print and as eBooks</span></div>
<div class="stat" data-rv><b>30</b><span>Countries our 2024 teen writing programme drew entries from</span></div>
<div class="stat" data-rv><b>89</b><span>Learners who wrote a book in our first school project</span></div>
</div></div></section>

<section class="sec sec-red" id="publish">
<div class="wrap">
<div class="sec-head"><div><p class="kicker">Publish with us</p><h2>Not a printer. A publisher.</h2>
<p class="lead">Many African writers have a powerful story and no idea where to start. We walk with you, one step at a time, from manuscript to launch day.</p></div>
<a class="btn btn-white" href="/publish/">See the full plan {ic("arrow")}</a></div>
{journey()}
</div>
</section>

<section class="sec" id="books">
<div class="wrap">
<div class="sec-head"><div><p class="kicker blue">From our shelf</p><h2>Books by African writers</h2><p class="lead">Memoirs, novels, poetry and the voices of young Africans.</p></div>
<a class="btn btn-blue" href="/books/">See all books {ic("arrow")}</a></div>
<div class="books row" data-books="featured"><p class="muted">Loading the books. <a href="/books/">See all books</a>.</p></div>
</div>
</section>

<section class="sec sec-yellow" id="initiatives">
<div class="wrap">
<div class="sec-head"><div><p class="kicker">Beyond the page</p><h2>Growing readers and writers</h2><p class="lead" style="color:#3A2A08">Four programmes that take stories into schools, villages and stages across Africa.</p></div>
<a class="btn btn-ink" href="/initiatives/">All initiatives {ic("arrow")}</a></div>
{INIT_CARDS}
</div>
</section>

<section class="founder wash">{wash_img("founder-wide")}
<div class="wrap"><div class="founder-in" data-rv>
<p class="kicker">Our founder</p>
<h2>Nomawele Njongo</h2>
<p class="lead">An award-winning author who started KTP in 2019 with her own book. A year later her teenage sons, Kwazi and Thina, published books of their own, and the company took their names.</p>
<blockquote class="quote">"A compelling David-and-Goliath story of our lifetime."<footer class="quote-by">Vytjie Mentor, former ANC MP and Caucus Chair, on <cite>Abortion by The Womb of Democracy</cite></footer></blockquote>
<div class="btns mt-m"><a class="btn btn-white" href="/about/">Our story {ic("arrow")}</a><a class="btn btn-ghost" href="/authors/">Meet our authors</a></div>
</div></div>
</section>

<section class="sec-tight">{REEL}<div class="wrap mt-s"><a class="link-arrow" href="/gallery/">See the gallery {ic("arrow")}</a></div></section>

<section class="sec sec-cream">
<div class="wrap">
<div class="sec-head"><div><p class="kicker">News</p><h2>In the news</h2></div><a class="btn btn-line" href="/news/">All news {ic("arrow")}</a></div>
<div class="news" data-news="3"></div>
</div>
</section>

{cta_band()}'''
    return page("/", "KwaziThina Publishers: African stories, published", "KwaziThina Publishers helps African writers turn their manuscripts into real books in 90 days. Books, teen writing programmes and the Funda Mpondo Literary Festival, from Lusikisiki.", body)

def publish():
    faqs = [
        ("How long does it take?", "Our plan takes you from manuscript to launch in 90 days. Traditional publishing often takes a year or more. The exact time depends on where your manuscript is when we start, and we agree the dates with you on the first call."),
        ("What does it cost?", "It depends on what your book needs and which packages you choose. Book a free call and we'll give you a clear price before anything starts."),
        ("Who do you publish?", "Emerging and established African writers, at home and across the continent. Memoirs, novels, poetry, business books and children's and teen writing are all welcome."),
        ("What happens on the free call?", "We get to know you and your book. You tell us about your story and your goals, we explain how we work, and you decide if it's a good fit. There's no cost and no pressure."),
        ("Will my book still sound like me?", "Yes. Our promise is that your African voice is made stronger, never changed into something else. You approve every edit."),
    ]
    faq_html = "".join(f'<details><summary>{e(q)}{ic("plus")}</summary><div><p>{e(a)}</p></div></details>' for q, a in faqs)
    body = f'''{page_hero("Publish with us", "From manuscript to published author in 90 days.", "We don't just print books. We edit, design and launch them, and help you build the author brand that keeps them selling.", "publish-hero", "wash-red", [("/", "Home"), ("/publish/", "Publish with us")], f'<div class="btns mt-m"><a class="btn btn-white" href="/contact/?topic=publish">Book a free call {ic("arrow")}</a><a class="btn btn-ghost" href="#how">How it works</a></div>')}
<nav class="on-page-nav" aria-label="On this page"><div class="wrap"><a href="#how">How it works</a><a href="#what">What you get</a><a href="#for">Who it's for</a><a href="#promise">Our promise</a><a href="#questions">Questions</a></div></nav>

<section class="sec sec-red" id="how"><div class="wrap">
<div class="sec-head"><div><p class="kicker">How it works</p><h2>Four steps. 90 days.</h2><p class="lead">Tap each step to see what happens.</p></div></div>
{journey()}
</div></section>

<section class="sec" id="what"><div class="wrap">
<div class="sec-head"><div><p class="kicker">What you get</p><h2>Three packages, one goal</h2><p class="lead">Choose what your book needs. Most authors take all three.</p></div></div>
{pack_list()}
</div></section>

<section class="sec sec-cream" id="for"><div class="wrap split">
<div>{ph("publish", "An author at a book launch", "", ";aspect-ratio:4/5")}</div>
<div><p class="kicker">Who it's for</p><h2 class="mt-s">Like many African writers, you have a powerful story.</h2>
<p class="lead mt-s">But publishing feels a little overwhelming. That's where we come in.</p>
<ul class="ticks mt-m">
<li>{ic("check")}<span>You don't know where to start.</span></li>
<li>{ic("check")}<span>You're tired of printers posing as publishers.</span></li>
<li>{ic("check")}<span>You want a publisher who helps you grow, not just print.</span></li>
<li>{ic("check")}<span>You want your story told in your own voice.</span></li>
</ul>
<div class="btns mt-m"><a class="btn btn-red" href="/contact/?topic=publish">Book a free call {ic("arrow")}</a></div>
</div>
</div></section>

<section class="sec" id="promise"><div class="wrap">
<div class="sec-head"><div><p class="kicker">The KTP promise</p><h2>Four promises we make to you</h2></div></div>
<div class="cards">
<div class="card" data-rv><span class="sq">{ic("cal")}</span><h3>90 days</h3><p class="muted">From manuscript to branded author in 90 days, not the usual 12 months or more.</p></div>
<div class="card" data-rv><span class="sq blue">{ic("mic")}</span><h3>Your voice</h3><p class="muted">Your African storytelling voice is made stronger, never compromised.</p></div>
<div class="card" data-rv><span class="sq yellow">{ic("star")}</span><h3>Our blueprint</h3><p class="muted">The same steps that built KTP, shared with you directly.</p></div>
<div class="card" data-rv><span class="sq ink">{ic("users")}</span><h3>Our network</h3><p class="muted">A growing circle of distributors, marketers and writers across Africa.</p></div>
</div>
</div></section>

<section class="sec sec-cream" id="questions"><div class="wrap">
<div class="sec-head"><div><p class="kicker">Questions</p><h2>Good questions</h2></div></div>
<div class="faq">{faq_html}</div>
</div></section>

{cta_band("sec-red", "Let's talk about your book", "The first call is free. Tell us about your story and we'll show you the way.")}'''
    return page("/publish/", "Publish your book in 90 days", "Turn your manuscript into a real, published book in 90 days with KwaziThina Publishers: editing, cover, ISBN, author brand coaching and a launch plan.", body)

def books():
    chips = [("all", "All books"), ("teen", "Teen anthologies"), ("fiction", "Fiction"), ("nonfiction", "Real life and memoir"), ("poetry", "Poetry"), ("ebook", "eBooks")]
    chip_html = "".join(f'<button type="button" class="chip" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{e(t)}</button>' for k, t in chips)
    body = f'''{page_hero("Books", "Stories from Africa, told by Africans.", "Memoirs, novels, poetry and the voices of young Africans. Tap a book to read more, then buy it online or order on WhatsApp.", "books-hero", "wash-blue", [("/", "Home"), ("/books/", "Books")])}
<section class="sec"><div class="wrap">
<div class="shelf-tools" role="group" aria-label="Show books by type">{chip_html}<span class="shelf-count" aria-live="polite"></span></div>
<div class="books" data-books="all"><noscript><p>To see the books, please turn on JavaScript, or <a href="https://wa.me/{WA}">ask us on WhatsApp</a>.</p></noscript></div>
</div></section>
<section class="sec sec-cream"><div class="wrap split">
<div><p class="kicker">How buying works</p><h2 class="mt-s">Easy to order, delivered to you</h2>
<ul class="ticks mt-m">
<li>{ic("check")}<span>Tap <strong>Buy now</strong> to pay safely online, or <strong>Order on WhatsApp</strong> to chat to us first.</span></li>
<li>{ic("check")}<span>We deliver anywhere in South Africa.</span></li>
<li>{ic("check")}<span>Buying for a school, a book club or an event? Ask us about bulk orders.</span></li>
</ul>
<div class="btns mt-m"><a class="btn btn-blue" href="/contact/?topic=buy">Ask about bulk orders {ic("arrow")}</a></div></div>
<div>{ph("books", "Our books on a table", "", ";aspect-ratio:4/3")}</div>
</div></section>
{cta_band("sec-blue", "Want to see your book here?", "We publish African writers in 90 days. Start with a free call.", "Publish my book", "/publish/")}'''
    return page("/books/", "Books", "Buy books from KwaziThina Publishers: memoirs, novels, poetry and the African Teen Soul anthologies by young writers from across Africa.", body)

def authors():
    body = f'''{page_hero("Authors", "The voices behind our books.", "Our authors carry Africa's stories: its culture, its history, its struggles and its hopes.", "authors-hero", "", [("/", "Home"), ("/authors/", "Authors")])}
<section class="sec"><div class="wrap">
<div class="split">
<div>{ph("author-nomawele", "Portrait of Nomawele Njongo", "", ";aspect-ratio:4/5")}</div>
<div><p class="kicker">Founder and author</p><h2 class="mt-s">Nomawele Njongo</h2>
<p class="lead mt-s">An award-winning author and a proud storyteller of Africa's heritage.</p>
<p>Nomawele founded KwaziThina Publishers in 2019 with her autobiography, <em>Abortion by The Womb of Democracy</em>, now in its second edition. She also wrote <em>Bank Your Story</em>, <em>Enslaved Mind Liberty</em> and <em>Crypto Basics</em>, compiles the African Teen Soul anthologies and curates the Funda Mpondo Literary Festival.</p>
<blockquote class="quote mt-m" style="font-size:22px">"A compelling David-and-Goliath story of our lifetime that should be told to girls in primary and high school."<footer class="quote-by muted">Vytjie Mentor, former ANC MP and Caucus Chair</footer></blockquote>
<div class="btns mt-m"><a class="btn btn-blue" href="/books/">Her books {ic("arrow")}</a></div></div>
</div>
</div></section>
<section class="sec sec-cream"><div class="wrap">
<div class="sec-head"><div><p class="kicker">Our authors</p><h2>More KTP authors</h2></div></div>
<div class="cards three">
<article class="card" data-rv>{ph("author-kwazi", "Kwazi Njongo", "", ";aspect-ratio:1/1;margin-bottom:16px")}<h3>Kwazi Njongo</h3><p class="muted"><em>Memoirs of a Teen</em> tells his story of growing up in Luqoqweni and winning spelling and quiz competitions. He published as a teenager, and KTP is named after him and his brother.</p></article>
<article class="card" data-rv>{ph("author-thina", "Thina Njongo", "", ";aspect-ratio:1/1;margin-bottom:16px")}<h3>Thina Njongo</h3><p class="muted">Author of <em>Wars Within</em>, about the battles teenagers fight inside and how parents can understand them. He published as a teenager, and KTP carries his name too.</p></article>
<article class="card" data-rv>{ph("author-asive", "Asive", "", ";aspect-ratio:1/1;margin-bottom:16px")}<h3>Asive {todo("surname")}</h3><p class="muted">{todo("A line about Asive and her book")}</p></article>
</div>
<p class="mt-m muted">Our shelf also carries Ukeme Okon, Yanga Pato, Mziwoxolo Dano, Zongezile Matshoba, Fortune Andile Mgwenya, Noluvuyo Gqadu, poetry by Chenoa, and more than a hundred young writers from the African Teen Soul anthologies.</p>
</div></section>
{cta_band("sec-ink", "Become a KTP author", "Join the African writers shaping the true story of Africa.", "Publish my book", "/publish/")}'''
    return page("/authors/", "Authors", "Meet the authors of KwaziThina Publishers, led by founder and award-winning author Nomawele Njongo.", body)

def initiatives():
    body = f'''{page_hero("Initiatives", "Every story matters.", "We're more than a publisher. Our four programmes take reading and writing into schools, villages and stages across Africa.", "initiatives-hero", "", [("/", "Home"), ("/initiatives/", "Initiatives")])}
<section class="sec sec-yellow"><div class="wrap">
<div class="sec-head"><div><p class="kicker">Our programmes</p><h2>Four ways we grow readers and writers</h2></div></div>
{INIT_CARDS}
</div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><div><p class="kicker">How we work</p><h2>Built with the community</h2></div></div>
<div class="cards">
<div class="card" data-rv><span class="sq">{ic("users")}</span><h3>Start with people</h3><p class="muted">We plan each programme with local leaders, teachers and families.</p></div>
<div class="card" data-rv><span class="sq blue">{ic("book")}</span><h3>Share books</h3><p class="muted">We bring books and learning materials to schools, libraries and community centres.</p></div>
<div class="card" data-rv><span class="sq yellow">{ic("pen")}</span><h3>Teach and mentor</h3><p class="muted">Workshops, reading events and mentorship that build real skills.</p></div>
<div class="card" data-rv><span class="sq ink">{ic("award")}</span><h3>Measure what changes</h3><p class="muted">We listen to feedback and track results so each year is better than the last.</p></div>
</div>
</div></section>
<section class="sec sec-cream"><div class="wrap">
<div class="sec-head"><div><p class="kicker">Coming up</p><h2>Upcoming events</h2></div><a class="btn btn-line" href="/news/">News {ic("arrow")}</a></div>
<div class="news" data-events><p class="empty">New dates are on the way. Follow us on <a href="https://www.facebook.com/KwaziThina" target="_blank" rel="noopener">Facebook</a> to hear first.</p></div>
</div></section>
{cta_band("sec-ink", "Partner with us", "Support the festival, the gala, a school library or the next teen anthology.", "Become a partner", "/contact/?topic=partner")}'''
    return page("/initiatives/", "Initiatives", "KwaziThina's initiatives: the Africa Teen Authors Book Initiative, the Funda Mpondo Literary Festival, the Esigela SA Learners Book Initiative and the KTP Lit Gala.", body)

def atabi():
    themes = [("2025", "One Africa, Many Voices"), ("2024", "The Africa We Want"), ("2023", "The Taste of My Culture"), ("2022", "Social Media Impact on Teenagers"), ("2021", "African Teens in the Covid-19 Era")]
    trows = "".join(f'<li><b>{y}</b><span>{e(t)}</span></li>' for y, t in themes)
    body = f'''{page_hero("Initiatives / ATABI", "Africa Teen Authors Book Initiative", "A yearly writing programme for African teenagers. The best stories are published in our African Teen Soul anthologies.", "atabi-hero", "wash-blue", [("/", "Home"), ("/initiatives/", "Initiatives"), ("/initiatives/atabi/", "ATABI")])}
<section class="sec"><div class="wrap split">
<div><p class="kicker blue">What it is</p><h2 class="mt-s">Young Africans, telling Africa's story</h2>
<p class="lead mt-s">ATABI began on 1 February 2021 in Luqoqweni, Eastern Cape. It was inspired by Kwazi and Thina Njongo, who were published authors at 13 and 15.</p>
<p>Each year, teens write a short story on one theme. A panel of judges, working in English and French, picks the stories for the next African Teen Soul book.</p>
<ul class="ticks mt-m">
<li>{ic("check")}<span>Writing and personal growth workshops</span></li>
<li>{ic("check")}<span>A certificate for every teen who writes to the theme</span></li>
<li>{ic("check")}<span>Published writers join the ATABI alumni network and can become ambassadors</span></li>
</ul></div>
<div>{ph("atabi", "ATABI writers", "", ";aspect-ratio:4/5")}</div>
</div></section>
<section class="sec sec-blue"><div class="wrap">
<div class="stats" style="--muted:rgba(255,255,255,.85)">
<div class="stat"><b style="color:#fff">164</b><span>Stories sent in for ATABI 2024</span></div>
<div class="stat"><b style="color:var(--yellow)">30</b><span>African countries and the diaspora</span></div>
<div class="stat"><b style="color:#fff">50</b><span>Writers published: 25 in English, 25 in French</span></div>
<div class="stat"><b style="color:var(--yellow)">5</b><span>Years of the programme, since 2021</span></div>
</div>
</div></section>
<section class="sec"><div class="wrap split">
<div><p class="kicker blue">The themes</p><h2 class="mt-s">One theme every year</h2><ul class="timeline mt-m">{trows}</ul></div>
<div><p class="kicker blue">How to take part</p><h2 class="mt-s">The rules, simply</h2>
<p class="lead mt-s">These were the rules for the 2025 programme. New dates are announced at the start of each year.</p>
<ul class="ticks mt-m">
<li>{ic("check")}<span>You are 13 to 19 years old and African, living in Africa or anywhere else.</span></li>
<li>{ic("check")}<span>Your story is true, your own, and has never been published.</span></li>
<li>{ic("check")}<span>One story of up to 1,500 words, in English or French, sent as a PDF.</span></li>
<li>{ic("check")}<span>You keep ownership of your story. We get the right to publish it.</span></li>
<li>{ic("check")}<span>There is no entry fee.</span></li>
</ul>
<div class="btns mt-m"><a class="btn btn-blue" href="/contact/?topic=school">Ask about the next round {ic("arrow")}</a></div></div>
</div></section>
<section class="sec sec-cream"><div class="wrap">
<div class="sec-head"><div><p class="kicker blue">The books</p><h2>African Teen Soul anthologies</h2></div><a class="btn btn-blue" href="/books/">Shop the books {ic("arrow")}</a></div>
<p class="max-640">With thanks to the editors, writers and partners who make each book possible, including Prof. Faith Ben Daniels and Justical Gyan (English and French editors, Ghana), Dr Wale Okediran, Dr Rabiaa Marhouch (Morocco), UNESCO for Peace USA (Guinea) and Chikumbutso Ndaferankhande (Malawi).</p>
</div></section>
{cta_band("sec-ink", "Bring ATABI to your school", "Teachers and parents: we'd love to hear from you.", "Contact us", "/contact/?topic=school")}'''
    return page("/initiatives/atabi/", "Africa Teen Authors Book Initiative (ATABI)", "ATABI is KwaziThina's yearly writing programme for African teenagers aged 13 to 19. Selected stories are published in the African Teen Soul anthologies.", body)

def funda():
    eds = [("2022", "Re-Imagining Storytelling", "The first festival, held on International Literacy Day."),
           ("2023", "Brewing Stories, Building Community", ""),
           ("2024", todo("theme"), ""),
           ("2025", "Bridging Generations Through Tales of the Past, Present and Future", "3 and 4 September, Lusikisiki Health Resource Centre. Dr Gcina Mhlophe led the My Grandmother's Story session.")]
    rows = "".join(f'<li><b>{y}</b><span>{t if "mark" in t else e(t)}</span>{f"<span>{e(d)}</span>" if d else ""}</li>' for y, t, d in eds)
    body = f'''{page_hero("Initiatives / Funda Mpondo", "Funda Mpondo Literary Festival", "A yearly festival of stories, heritage and literature in Lusikisiki, Eastern Cape.", "funda-hero", "wash-red", [("/", "Home"), ("/initiatives/", "Initiatives"), ("/initiatives/funda-mpondo/", "Funda Mpondo")])}
<section class="sec"><div class="wrap split">
<div><p class="kicker">Our story</p><h2 class="mt-s">From a whiteboard to an international stage</h2>
<p class="lead mt-s">Funda Mpondo began in 2022 as an idea on a whiteboard and R3,000. It grew from a one-day event for Mpondoland into a four-day international festival.</p>
<p>Writers, academics and storytellers now come from across South Africa and from countries like Ghana, Kenya, Malawi and Lesotho. The festival also brings visitors and business to Lusikisiki.</p>
<a class="link-arrow mt-s" href="https://mukurukurumedia.co.za/nomawele-njongos-vision-powers-mpondolands-global-literary-stage/" target="_blank" rel="noopener">Read the story on Mukurukuru Media {ic("arrow")}</a></div>
<div>{ph("funda-mpondo", "Funda Mpondo festival stage", "", ";aspect-ratio:4/5")}</div>
</div></section>
<section class="sec sec-red"><div class="wrap">
<div class="sec-head"><div><p class="kicker">Why it matters</p><h2>More than a festival</h2></div></div>
<div class="cards">
<div class="card" style="color:var(--ink)" data-rv><span class="sq">{ic("globe")}</span><h3>Rural growth</h3><p class="muted">Literary tourism that brings visitors and money to rural Eastern Cape.</p></div>
<div class="card" style="color:var(--ink)" data-rv><span class="sq blue">{ic("users")}</span><h3>Culture</h3><p class="muted">Local and international writers, poets and creatives, side by side.</p></div>
<div class="card" style="color:var(--ink)" data-rv><span class="sq yellow">{ic("book")}</span><h3>Literacy</h3><p class="muted">Workshops and school sessions that build a love of reading.</p></div>
<div class="card" style="color:var(--ink)" data-rv><span class="sq ink">{ic("feather")}</span><h3>Heritage</h3><p class="muted">isiMpondo stories and oral traditions, recorded for the next generation.</p></div>
</div>
</div></section>
<section class="sec"><div class="wrap split">
<div><p class="kicker">Every year</p><h2 class="mt-s">The festival so far</h2><ul class="timeline mt-m">{rows}</ul></div>
<div><p class="kicker">Next festival</p><h2 class="mt-s">Join us in Lusikisiki</h2>
<p class="lead mt-s">Dates, venue and programme: {todo("next festival details")}</p>
<p>Partners have included Brand South Africa (Play Your Part), the National Heritage Council, Walter Sisulu University and the Department of Education.</p>
<div class="btns mt-m"><a class="btn btn-red" href="/contact/?topic=partner">Partner or exhibit {ic("arrow")}</a><a class="btn btn-line" href="/contact/?topic=media">Media enquiries</a></div></div>
</div></section>
{cta_band()}'''
    return page("/initiatives/funda-mpondo/", "Funda Mpondo Literary Festival", "The Funda Mpondo Literary Festival is a yearly festival of storytelling, heritage and literature in Lusikisiki, Eastern Cape, curated by Nomawele Njongo.", body)

def esigela():
    body = f'''{page_hero("Initiatives / Esigela SA", "Esigela SA Learners Book Initiative", "We help learners read more, write their own stories and see their names on a real book.", "esigela-hero", "", [("/", "Home"), ("/initiatives/", "Initiatives"), ("/initiatives/esigela/", "Esigela SA")])}
<section class="sec"><div class="wrap split">
<div><p class="kicker yellow">How it started</p><h2 class="mt-s">89 learners. One book.</h2>
<p class="lead mt-s">Esigela SA began in May 2022 with a pilot at Toli Senior Secondary School in Lusikisiki.</p>
<p>89 learners took part, and their short stories became <em>Surviving a Global Pandemic</em>, about the lessons of Covid-19. After that success, the programme set out to reach more schools.</p></div>
<div>{ph("esigela", "Learners holding their book", "", ";aspect-ratio:4/5")}</div>
</div></section>
<section class="sec sec-yellow"><div class="wrap">
<div class="sec-head"><div><p class="kicker">What we do in schools</p><h2>Five parts of the programme</h2></div></div>
<div class="cards three">
<div class="card" data-rv><span class="sq">{ic("mic")}</span><h3>Read Aloud Day</h3><p class="muted">Yearly celebrations of reading in every school we work with.</p></div>
<div class="card" data-rv><span class="sq blue">{ic("book")}</span><h3>Reading campaigns</h3><p class="muted">Regular campaigns that make reading a daily habit.</p></div>
<div class="card" data-rv><span class="sq ink">{ic("pen")}</span><h3>Writing workshops</h3><p class="muted">Guidance that helps learners find and grow their voice.</p></div>
<div class="card" data-rv><span class="sq">{ic("award")}</span><h3>Publishing</h3><p class="muted">Learners' stories become real, published books.</p></div>
<div class="card" data-rv><span class="sq blue">{ic("cap")}</span><h3>Career Expo</h3><p class="muted">A yearly high school career expo, co-hosted with Align With God's Purpose NPO.</p></div>
<div class="card" data-rv><span class="sq ink">{ic("hands")}</span><h3>Partnerships</h3><p class="muted">Working with schools, teachers and literary organisations.</p></div>
</div>
</div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><div><p class="kicker yellow">Results</p><h2>What we're proud of</h2></div></div>
<div class="cards three">
<div class="card" data-rv><h3>Surviving a Global Pandemic</h3><p class="muted">Short stories by Toli Senior Secondary learners, published in 2022.</p></div>
<div class="card" data-rv><h3>An Avbob Trolley Library</h3><p class="muted">Won for Luqoqweni J.S.S.: one of 500 chosen from 7,000 applications.</p></div>
<div class="card" data-rv><h3>Empowering Young Voices</h3><p class="muted">Essays by 15 high school learners, chosen from over 1,000 entries in the NYDA Internet In A Box Writing Competition.</p></div>
</div>
</div></section>
{cta_band("sec-ink", "Bring Esigela SA to your school", "Principals, teachers and parents: let's talk.", "Contact us", "/contact/?topic=school")}'''
    return page("/initiatives/esigela/", "Esigela SA Learners Book Initiative", "Esigela SA helps South African learners read more, write their own stories and become published authors. Piloted at Toli Senior Secondary School in Lusikisiki.", body)

def gala():
    body = f'''{page_hero("Initiatives / KTP Lit Gala", "KTP Lit Gala", "An evening that celebrates storytelling, promotes reading and honours African writers.", "gala-hero", "", [("/", "Home"), ("/initiatives/", "Initiatives"), ("/initiatives/lit-gala/", "KTP Lit Gala")])}
<section class="sec"><div class="wrap split">
<div><p class="kicker">The first gala</p><h2 class="mt-s">27 October 2023, Radisson Blu, Sandton</h2>
<p class="lead mt-s">Our first gala was held with the Amaro Literacy Mission from the United States.</p>
<ul class="ticks mt-m">
<li>{ic("check")}<span>25 global literacy advocates from America</span></li>
<li>{ic("check")}<span>A US Embassy diplomat and the CEO of Brand South Africa</span></li>
<li>{ic("check")}<span>Literacy advocates from Botswana, Zimbabwe, Lesotho, Congo and South Africa</span></li>
</ul></div>
<div>{ph("lit-gala", "Guests at the KTP Lit Gala", "", ";aspect-ratio:4/5")}</div>
</div></section>
<section class="sec sec-ink"><div class="wrap split flip">
<div><p class="kicker">The second gala</p><h2 class="mt-s">Writers from across Southern Africa</h2>
<p class="lead mt-s">Writers from several provinces and from Botswana, Lesotho and Malawi joined teachers, lecturers, publishers and partners.</p>
<p>Partners: Brand South Africa, Walter Sisulu University, Magwa Tea SA, Nase Construction and Gandundu Lodge.</p></div>
<div>{ph("lit-gala-2", "The second KTP Lit Gala", "", ";aspect-ratio:4/3")}</div>
</div></section>
<section class="sec"><div class="wrap">
<div class="cards three">
<div class="card" data-rv><span class="sq">{ic("book")}</span><h3>A book for every guest</h3><p class="muted">Every guest goes home with a free book. At the second gala, each also got a pack of Magwa Tea.</p></div>
<div class="card" data-rv><span class="sq blue">{ic("users")}</span><h3>Community</h3><p class="muted">Book lovers, writers and educators in one room.</p></div>
<div class="card" data-rv><span class="sq yellow">{ic("award")}</span><h3>Recognition</h3><p class="muted">Honouring the writers and readers who grow African literature.</p></div>
</div>
</div></section>
{cta_band("sec-red", "Sponsor or attend the next gala", "Tell us how you'd like to be part of it.", "Get in touch", "/contact/?topic=partner")}'''
    return page("/initiatives/lit-gala/", "KTP Lit Gala", "The KTP Lit Gala celebrates storytelling and honours African writers. The first gala was held at the Radisson Blu, Sandton, in October 2023.", body)

def about():
    tl = [("18 October 2019", "KTP begins with the release of Nomawele Njongo's autobiography."),
          ("2020", "Her teenage sons, Kwazi and Thina, publish their own books. The company takes their names."),
          ("1 February 2021", "The Africa Teen Authors Book Initiative (ATABI) launches."),
          ("2021", "We start publishing other African authors."),
          ("2022", "The first Funda Mpondo Literary Festival, and the Esigela SA pilot at Toli Senior Secondary."),
          ("27 October 2023", "The first KTP Lit Gala, at the Radisson Blu, Sandton."),
          ("December 2024", "Two teen anthologies, including our first book in French.")]
    rows = "".join(f'<li data-rv><b>{e(d)}</b><span>{e(t)}</span></li>' for d, t in tl)
    body = f'''{page_hero("About us", "Let Africa tell her own stories.", "For too long, Africa's story has been told by outsiders. KwaziThina Publishers gives African storytellers the platform, support and business guidance they need to tell it themselves.", "about-hero", "", [("/", "Home"), ("/about/", "About")])}
<section class="sec"><div class="wrap split">
<div><p class="kicker">Our story</p><h2 class="mt-s">It started with one book</h2><ul class="timeline mt-m">{rows}</ul></div>
<div>{ph("about", "The KTP team", "", ";aspect-ratio:4/5;position:sticky;top:100px")}</div>
</div></section>
<section class="sec sec-cream"><div class="wrap">
<div class="cards two">
<div class="card" data-rv><span class="sq">{ic("heart")}</span><h3>Our mission</h3><p class="muted">We publish books that drive change and lift up stories that are often left out. We shape literature and education across Africa and its diaspora, always with African ownership and an African point of view.</p></div>
<div class="card" data-rv><span class="sq blue">{ic("users")}</span><h3>What we do</h3><p class="muted">We support new and established African authors. Our team loves African literature and education, and we work to make every author's journey a success.</p></div>
</div>
</div></section>
<section class="founder wash">{wash_img("founder-wide")}
<div class="wrap"><div class="founder-in" data-rv>
<p class="kicker">A note from our founder</p>
<blockquote class="quote" style="border:0;padding:0;margin-top:16px">"I know the feeling of a story that keeps you up at night, and that doesn't fit the mould. I created KTP as a home where African stories can take root and grow. Your voice matters."<footer class="quote-by">Nomawele Njongo, founder</footer></blockquote>
<div class="btns mt-m"><a class="btn btn-white" href="/authors/">Meet our authors {ic("arrow")}</a></div>
</div></div>
</section>
<section class="sec"><div class="wrap">
<div class="sec-head"><div><p class="kicker">Partners</p><h2>Who we work with</h2><p class="lead">Thank you to the organisations that have stood with us.</p></div></div>
</div>{RIBBON}</section>
{cta_band()}'''
    return page("/about/", "About us", "KwaziThina Publishers began in 2019 in Lusikisiki, Eastern Cape, with founder Nomawele Njongo's autobiography. Today we publish African authors and run four literacy programmes.", body)

def gallery():
    body = f'''{page_hero("Gallery", "Moments from our journey.", "Launches, festivals, galas and classrooms: the people behind the stories.", "gallery-hero", "", [("/", "Home"), ("/gallery/", "Gallery")])}
<section class="sec"><div class="wrap">
<div class="albums" data-gallery><p class="empty">Our photo albums are being added. Follow us on <a href="https://www.facebook.com/KwaziThina" target="_blank" rel="noopener">Facebook</a> and <a href="https://www.youtube.com/@kwazithinapublishing" target="_blank" rel="noopener">YouTube</a> for the latest photos and videos.</p></div>
</div></section>
{cta_band("sec-ink", "Watch us on YouTube", "Interviews, festival stages and gala moments.", "Visit our channel", "https://www.youtube.com/@kwazithinapublishing")}'''
    return page("/gallery/", "Gallery", "Photos from KwaziThina Publishers: book launches, the Funda Mpondo Literary Festival, the KTP Lit Gala and our school programmes.", body)

def news():
    body = f'''{page_hero("News", "News and press", "What's new at KTP, and what others are saying about our work.", "news-hero", "", [("/", "Home"), ("/news/", "News")])}
<section class="sec"><div class="wrap">
<div class="news" data-news><p class="muted">Loading the news.</p></div>
</div></section>
<section class="sec sec-cream"><div class="wrap">
<div class="sec-head"><div><p class="kicker">Coming up</p><h2>Upcoming events</h2></div></div>
<div class="news" data-events><p class="empty">New dates are on the way.</p></div>
</div></section>
{cta_band("sec-ink", "Media enquiries", "Writing about KTP, our authors or the festival? We'd love to help.", "Contact us", "/contact/?topic=media")}'''
    return page("/news/", "News", "News and press about KwaziThina Publishers, the Funda Mpondo Literary Festival and the Africa Teen Authors Book Initiative.", body)

def contact():
    topics = [("publish", "I want to publish my book (free call)"), ("buy", "Buying books or bulk orders"), ("school", "Schools, teens and ATABI"),
              ("partner", "Partnerships and sponsorship"), ("media", "Media and interviews"), ("other", "Something else")]
    opts = "".join(f'<option value="{k}">{e(t)}</option>' for k, t in topics)
    body = f'''{page_hero("Contact", "Let's talk.", "Book a free call about your book, order books, or ask us anything. We reply within two working days.", "contact-hero", "wash-red", [("/", "Home"), ("/contact/", "Contact")])}
<section class="sec"><div class="wrap split" style="align-items:start">
<div>
<h2>Send us a message</h2>
<form class="form contact-form mt-m" action="https://api.web3forms.com/submit" method="POST">
<input type="hidden" name="access_key" value="WEB3FORMS_KEY">
<input type="hidden" name="from_name" value="KwaziThina website">
<input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="field"><label for="f-topic">What is it about?</label><select id="f-topic" name="topic">{opts}</select></div>
<div class="two">
<div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></div>
<div class="field"><label for="f-phone">Phone <small>(optional)</small></label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
</div>
<div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
<div class="field"><label for="f-msg">Your message</label><textarea id="f-msg" name="message" required placeholder="Tell us a little about your book, or how we can help."></textarea></div>
<div><button class="btn btn-red" type="submit">Send message {ic("arrow")}</button></div>
<p class="form-status" role="status" aria-live="polite"></p>
<p class="muted" style="font-size:14px">We only use your details to reply to you. Read our <a href="/privacy/">privacy notice</a>.</p>
</form>
</div>
<div>
<div class="card">
<h2 style="font-size:28px">Other ways to reach us</h2>
<ul class="contact-list mt-m">
<li><span class="sq">{ic("chat")}</span><div><b>WhatsApp</b><a href="https://wa.me/{WA}" target="_blank" rel="noopener">+27 61 446 1891</a></div></li>
<li><span class="sq blue">{ic("phone")}</span><div><b>Phone</b><a href="tel:+27793061668">+27 79 306 1668</a></div></li>
<li><span class="sq yellow">{ic("mail")}</span><div><b>Email</b><a href="mailto:info@kwazithina.co.za">info@kwazithina.co.za</a></div></li>
<li><span class="sq ink">{ic("pin")}</span><div><b>Visit</b>Mzintlava A/A, Luqoqweni Section C, Lusikisiki, Eastern Cape, 4820<br><a href="https://www.google.com/maps/search/?api=1&amp;query=Luqoqweni%2C%20Lusikisiki%2C%20Eastern%20Cape" target="_blank" rel="noopener">Open in Google Maps</a></div></li>
</ul>
<div class="btns mt-m">{"".join(f'<a class="btn btn-line btn-sm" href="{u}" target="_blank" rel="noopener">{ic(k)} {n}</a>' for k, n, u in SOCIAL)}</div>
</div>
</div>
</div></section>'''
    return page("/contact/", "Contact us", "Contact KwaziThina Publishers in Lusikisiki: book a free call about publishing your book, order books, or ask about our programmes.", body)

def privacy():
    body = f'''{page_hero("Privacy", "Privacy notice", "How we look after the details you share with us.", "privacy-hero", "", [("/", "Home"), ("/privacy/", "Privacy")])}
<section class="sec"><div class="wrap prose">
<p>KwaziThina Publishers respects your privacy and follows South Africa's Protection of Personal Information Act (POPIA).</p>
<h2>What we collect</h2>
<p>When you use our contact form, we receive your name, email address, phone number (if you give it) and your message. When you buy a book, our payment provider, Paystack, collects what it needs to process the payment and delivery.</p>
<h2>How we use it</h2>
<ul><li>To reply to your message.</li><li>To process and deliver your order.</li><li>To tell you about our books and events, only if you ask us to.</li></ul>
<p>We don't sell or rent your details to anyone.</p>
<h2>Services we use</h2>
<p>Our website is hosted by Cloudflare. Contact form messages are delivered by Web3Forms. Online payments are handled by Paystack. Each of these looks after data under its own privacy policy.</p>
<h2>Your rights</h2>
<p>You can ask to see, correct or delete the personal details we hold about you. Email <a href="mailto:info@kwazithina.co.za">info@kwazithina.co.za</a>.</p>
<h2>Contact</h2>
<p>KwaziThina Publishers, Mzintlava A/A, Luqoqweni Section C, Lusikisiki, Eastern Cape, 4820. <a href="mailto:info@kwazithina.co.za">info@kwazithina.co.za</a>.</p>
</div></section>'''
    return page("/privacy/", "Privacy notice", "How KwaziThina Publishers handles your personal information.", body)

def notfound():
    body = f'''<section class="hero pattern"><div class="wrap" style="max-width:760px">
<p class="kicker">Page not found</p>
<h1 class="mt-s">This page has moved, or never existed.</h1>
<p class="lead">Our website is new, so some old links point to pages that have moved. Try one of these:</p>
</div><div class="wrap mt-m">{PATHS}</div></section>'''
    return page("/404.html", "Page not found", "This page could not be found.", body)

PAGES = {
    "index.html": home, "publish/index.html": publish, "books/index.html": books, "authors/index.html": authors,
    "initiatives/index.html": initiatives, "initiatives/atabi/index.html": atabi, "initiatives/funda-mpondo/index.html": funda,
    "initiatives/esigela/index.html": esigela, "initiatives/lit-gala/index.html": gala, "about/index.html": about,
    "gallery/index.html": gallery, "news/index.html": news, "contact/index.html": contact, "privacy/index.html": privacy,
    "404.html": notfound,
}

if __name__ == "__main__":
    for rel, fn in PAGES.items():
        out = SITE / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(fn(), encoding="utf-8")
    urls = [p for p in PAGES if p != "404.html"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
        "".join(f"  <url><loc>{DOMAIN}/{u.replace('index.html', '')}</loc></url>\n" for u in urls) + "</urlset>\n"
    (SITE / "sitemap.xml").write_text(sm, encoding="utf-8")
    print("built", len(PAGES), "pages")
