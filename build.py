# -*- coding: utf-8 -*-
"""
Stellar Packaging Solutions - static site generator.

    python build.py            # writes public/ (deploy) and preview/ (double-click friendly)

Pages are generated for English (/en/) and Indonesian (/id/) from content.py.
No runtime dependencies besides Pillow (to read image sizes).
"""
import html, json, os, shutil, sys, datetime
from urllib.parse import quote
from PIL import Image
import content as C

ROOT = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf8"))
SITE = CFG["site_url"].rstrip("/")
LANGS = ("en", "id")
TODAY = datetime.date.today().isoformat()
_E = lambda s: html.escape(str(s), quote=True)

# ------------------------------------------------------------------ small helpers
_dim = {}
def dims(path):
    if path not in _dim:
        with Image.open(os.path.join(ROOT, "assets", path)) as im:
            _dim[path] = im.size
    return _dim[path]

ARROW = '<svg class="ico" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M6 18L18 6M6 6H18V18"/></svg>'
ARROW_R = '<svg class="ico" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M4 12H20M13 5L20 12L13 19"/></svg>'
WA_ICON = '<svg class="ico" viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true" focusable="false"><path d="M12.04 2a9.9 9.9 0 0 0-8.5 14.9L2 22l5.25-1.5A9.9 9.9 0 1 0 12.04 2Zm0 1.8a8.1 8.1 0 1 1-4.2 15l-.3-.18-3.1.88.9-3-.2-.32A8.1 8.1 0 0 1 12.04 3.8Zm-3 3.6c-.2 0-.5.07-.75.35-.26.28-1 1-1 2.4s1.03 2.8 1.17 3c.15.2 2 3.2 4.95 4.35 2.45.97 2.95.78 3.48.73.53-.05 1.7-.7 1.95-1.37.24-.68.24-1.26.17-1.38-.07-.12-.27-.2-.57-.35-.3-.15-1.7-.84-1.97-.94-.27-.1-.46-.15-.66.15-.2.3-.76.94-.93 1.13-.17.2-.34.22-.64.07-.3-.15-1.25-.46-2.38-1.47-.88-.78-1.47-1.75-1.64-2.05-.17-.3-.02-.46.13-.6.13-.13.3-.34.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.07-.15-.66-1.6-.9-2.18-.24-.57-.48-.5-.66-.5Z"/></svg>'

class Page:
    def __init__(self, key, lang, offline=False):
        self.key, self.lang, self.offline = key, lang, offline
        self.dir = lang if key == "home" else f"{lang}/{C.SLUGS[key][LANGS.index(lang)]}"
    def t(self, pair):            # pick language from (en, id)
        return pair[0] if self.lang == "en" else pair[1]
    # relative URL from this page to another page / asset
    def to_root(self):
        return "../" * (self.dir.count("/") + 1)
    def asset(self, p):
        return self.to_root() + "assets/" + p
    def link(self, key, lang=None, frag=""):
        lang = lang or self.lang
        d = lang if key == "home" else f"{lang}/{C.SLUGS[key][LANGS.index(lang)]}"
        rel = os.path.relpath(d, self.dir).replace(os.sep, "/")
        rel = "./" if rel == "." else rel + "/"
        if self.offline:
            rel = rel + "index.html"
        return rel + frag
    def abs_url(self, key=None, lang=None):
        key = key or self.key; lang = lang or self.lang
        d = lang if key == "home" else f"{lang}/{C.SLUGS[key][LANGS.index(lang)]}"
        return f"{SITE}/{d}/"

def img(p, name, alt, sizes="100vw", loading="lazy", cls="", priority=False):
    w, h = dims(f"img/{name}.webp")
    w7, _ = dims(f"img/{name}-760.webp")
    attrs = f'fetchpriority="high" ' if priority else ""
    return (f'<img src="{p.asset(f"img/{name}.webp")}" srcset="{p.asset(f"img/{name}-760.webp")} {w7}w, {p.asset(f"img/{name}.webp")} {w}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{_E(alt)}" loading="{"eager" if priority else loading}" decoding="async" {attrs}'
            f'{"class=" + chr(34) + cls + chr(34) if cls else ""}>')

def btn(href, label, kind="primary", icon=ARROW, extra=""):
    return f'<a class="btn btn--{kind}" href="{href}"{extra}><span>{label}</span>{icon}</a>'

def wa_link(text):
    return f"https://wa.me/{C.COMPANY['wa_number']}?text={quote(text)}"

def mail_link(subject, body):
    return f"mailto:{C.COMPANY['email']}?subject={quote(subject)}&body={quote(body)}"

# ------------------------------------------------------------------ SEO / meta
META = {
    "home": (("Flexible Packaging Manufacturer Indonesia | Stellar Packaging", "Produsen Kemasan Fleksibel Indonesia | Stellar Packaging"),
             ("Stellar Packaging Solutions prints, laminates and converts flexible packaging in East Java, with specialist tissue and hygiene packaging. Request a quote.",
              "Stellar Packaging Solutions mencetak, melaminasi, dan mengonversi kemasan fleksibel di Jawa Timur, dengan spesialisasi kemasan tisu dan higiene. Minta penawaran.")),
    "about": (("About Stellar Packaging Solutions | Printed Flexible Packaging", "Tentang Stellar Packaging Solutions | Kemasan Fleksibel Cetak"),
              ("Meet PT Stellar Packaging Solutions, a printed and laminated flexible packaging manufacturer in Mojokerto, East Java, specialising in tissue and hygiene packaging.",
               "Kenali PT Stellar Packaging Solutions, produsen kemasan fleksibel cetak dan laminasi di Mojokerto, Jawa Timur, dengan spesialisasi kemasan tisu dan higiene.")),
    "products": (("Products & Solutions | CPP Tissue Packaging & Laminated Packaging", "Produk & Solusi | Kemasan Tisu CPP & Kemasan Laminasi"),
                 ("CPP overwrap rolls, LLDPE bundle bags, solvent-based and solvent-free lamination, plus centre seal, stand-up, three-side seal, side gusset and flat bottom formats.",
                  "Roll overwrap CPP, kantong bundel LLDPE, laminasi berbasis pelarut dan tanpa pelarut, serta format centre seal, stand-up, three-side seal, side gusset, dan flat bottom.")),
    "industries": (("Industries We Serve | Printed Flexible Packaging", "Industri yang Kami Layani | Kemasan Fleksibel Cetak"),
                   ("Flexible packaging for food, frozen food, personal care, beverages, health & nutrition, home care, seasonings & oils, and snacks & confectionery.",
                    "Kemasan fleksibel untuk makanan, makanan beku, perawatan diri, minuman, kesehatan & nutrisi, perawatan rumah, bumbu & minyak, serta camilan & kembang gula.")),
    "production": (("Production & Quality | Rotogravure Printing", "Produksi & Kualitas | Pencetakan Rotogravure"),
                   ("From cylinder engraving to rotogravure printing, slitting, inspection and quality control: how Stellar prints and checks flexible packaging.",
                    "Dari pengukiran silinder hingga pencetakan rotogravure, slitting, inspeksi, dan pengendalian kualitas: cara Stellar mencetak dan memeriksa kemasan fleksibel.")),
    "contact": (("Request a Quote | Stellar Packaging Solutions", "Minta Penawaran | Stellar Packaging Solutions"),
                ("Send your artwork, structure or product to Stellar Packaging Solutions and request a quote for printed flexible packaging. WhatsApp and email available.",
                 "Kirim desain, struktur, atau produk Anda ke Stellar Packaging Solutions dan minta penawaran kemasan fleksibel cetak. Tersedia WhatsApp dan email.")),
}
PAGE_NAMES = {k: v for k, v in [("home", ("Home", "Beranda"))] + [(k, l) for k, l in C.NAV] + [("contact", ("Request a quote", "Minta penawaran"))]}

def jsonld(p, extra=None):
    org = {
        "@type": "Organization", "@id": f"{SITE}/#organization",
        "name": C.COMPANY["legal"], "url": f"{SITE}/",
        "logo": f"{SITE}/assets/img/logo.webp",
        "description": p.t(META["home"][1]),
        "address": {"@type": "PostalAddress", "streetAddress": "Buluresik, Manduro MG, Ngoro", "addressLocality": "Mojokerto",
                    "addressRegion": "Jawa Timur", "postalCode": "61384", "addressCountry": "ID"},
        "contactPoint": [{"@type": "ContactPoint", "contactType": "sales", "email": C.COMPANY["email"],
                          "telephone": "+" + C.COMPANY["wa_number"], "availableLanguage": ["English", "Indonesian"]}],
    }
    graph = [org, {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": "Stellar Packaging Solutions",
                   "inLanguage": ["en", "id"], "publisher": {"@id": f"{SITE}/#organization"}}]
    if p.key != "home":
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": p.t(PAGE_NAMES["home"]), "item": p.abs_url("home")},
            {"@type": "ListItem", "position": 2, "name": p.t(PAGE_NAMES[p.key]), "item": p.abs_url()}]})
    if extra:
        graph.append(extra)
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>"

def head(p, extra_ld=None):
    title, desc = p.t(META[p.key][0]), p.t(META[p.key][1])
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{p.abs_url(lang=l)}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}/">'
    robots = "index,follow,max-image-preview:large" if CFG["environment"] == "production" else "noindex,nofollow"
    og_locale = "en_US" if p.lang == "en" else "id_ID"
    other = "id_ID" if p.lang == "en" else "en_US"
    return f"""<!doctype html>
<html lang="{p.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{_E(title)}</title>
<meta name="description" content="{_E(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{p.abs_url()}">
{alts}
<meta property="og:type" content="website"><meta property="og:site_name" content="Stellar Packaging Solutions">
<meta property="og:title" content="{_E(title)}"><meta property="og:description" content="{_E(desc)}">
<meta property="og:url" content="{p.abs_url()}"><meta property="og:image" content="{SITE}/assets/og-image.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{og_locale}"><meta property="og:locale:alternate" content="{other}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{_E(title)}">
<meta name="twitter:description" content="{_E(desc)}"><meta name="twitter:image" content="{SITE}/assets/og-image.jpg">
<meta name="theme-color" content="#101e30">
<link rel="icon" href="{p.asset('favicon.ico')}" sizes="32x32"><link rel="icon" type="image/png" href="{p.asset('icon-192.png')}" sizes="192x192">
<link rel="apple-touch-icon" href="{p.asset('icon-180.png')}">
<link rel="preload" href="{p.asset('fonts/dm-sans-var.woff')}" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{p.asset('site.css')}?v={CFG['asset_version']}">
<script src="{p.asset('site.js')}?v={CFG['asset_version']}" defer></script>
<script>document.documentElement.classList.add('js')</script>
{jsonld(p, extra_ld)}
</head>
"""

# ------------------------------------------------------------------ global chrome
def header(p):
    nav = "".join(f'<a href="{p.link(k)}"{" aria-current=" + chr(34) + "page" + chr(34) if k == p.key else ""}>{p.t(l)}</a>' for k, l in C.NAV)
    other = "id" if p.lang == "en" else "en"
    langs = "".join(
        f'<a href="{p.link(p.key, l)}" lang="{l}" hreflang="{l}"{" aria-current=" + chr(34) + "true" + chr(34) if l == p.lang else ""} '
        f'aria-label="{"English" if l == "en" else "Bahasa Indonesia"}">{l.upper()}</a>' for l in LANGS)
    quote_label = p.t(PAGE_NAMES["contact"])
    return f"""<body>
<a class="skip" href="#main">{p.t(("Skip to content", "Langsung ke konten"))}</a>
<header class="site-header" id="top">
<div class="site-header__bar">
<a class="brand" href="{p.link('home')}" aria-label="Stellar Packaging Solutions - {p.t(PAGE_NAMES['home'])}">
<img src="{p.asset('img/logo.webp')}" width="160" height="160" alt="" decoding="async" fetchpriority="high"><span><strong>Stellar Packaging</strong><small>SOLUTIONS</small></span></a>
<nav class="nav" aria-label="{p.t(('Main navigation', 'Navigasi utama'))}">{nav}</nav>
<div class="site-header__actions">
<div class="lang" role="group" aria-label="{p.t(('Language', 'Bahasa'))}">{langs}</div>
<a class="btn btn--primary btn--sm site-header__cta" href="{p.link('contact')}"><span>{quote_label}</span>{ARROW}</a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-menu"><span class="menu-btn__label">{p.t(('Menu', 'Menu'))}</span><span class="menu-btn__bars" aria-hidden="true"></span></button>
</div>
</div>
<nav class="mobile-menu" id="mobile-menu" aria-label="{p.t(('Mobile navigation', 'Navigasi seluler'))}" hidden>
{nav}<a class="btn btn--primary" href="{p.link('contact')}"><span>{quote_label}</span>{ARROW}</a>
</nav>
</header>
<main id="main">
"""

def footer(p):
    c = C.COMPANY
    cols = "".join(f'<li><a href="{p.link(k)}">{p.t(l)}</a></li>' for k, l in C.NAV)
    return f"""</main>
<footer class="site-footer">
<div class="wrap site-footer__grid">
<div class="site-footer__brand">
<a class="brand brand--light" href="{p.link('home')}"><img src="{p.asset('img/logo.webp')}" width="160" height="160" alt="" loading="lazy" decoding="async"><span><strong>Stellar Packaging</strong><small>SOLUTIONS</small></span></a>
<p>{p.t(("Printed, laminated and converted flexible packaging from East Java.", "Kemasan fleksibel cetak, laminasi, dan converting dari Jawa Timur."))}</p>
</div>
<nav aria-label="{p.t(('Footer navigation', 'Navigasi footer'))}"><h2 class="footer-h">{p.t(('Explore', 'Jelajahi'))}</h2><ul>{cols}<li><a href="{p.link('contact')}">{p.t(PAGE_NAMES['contact'])}</a></li></ul></nav>
<div><h2 class="footer-h">{p.t(('Contact', 'Kontak'))}</h2>
<address>
<span>{c['legal']}</span>
<a href="{c['maps']}" target="_blank" rel="noopener">{c['address_lines'][0]}<br>{c['address_lines'][1]}<span class="sr"> ({p.t(('opens Google Maps in a new tab', 'membuka Google Maps di tab baru'))})</span></a>
<a href="https://wa.me/{c['wa_number']}" target="_blank" rel="noopener">WhatsApp {c['wa_display']}</a>
<a href="mailto:{c['email']}">{c['email']}</a>
</address></div>
</div>
<div class="wrap site-footer__base"><p>© {CFG['year']} {c['legal']}</p><a href="#top">{p.t(('Back to top', 'Kembali ke atas'))}</a></div>
</footer>
</body>
</html>
"""

def page_head(p, title, lead, crumbs=True):
    bc = f'<nav class="crumbs" aria-label="{p.t(("Breadcrumb", "Jejak halaman"))}"><a href="{p.link("home")}">{p.t(PAGE_NAMES["home"])}</a><span aria-hidden="true">/</span><span aria-current="page">{p.t(PAGE_NAMES[p.key])}</span></nav>' if crumbs else ""
    return f'<section class="page-head"><div class="wrap">{bc}<h1>{title}</h1><p class="lead">{lead}</p></div></section>'

def cta_band(p, heading=None, text=None, topic=None):
    c = C.COMPANY
    heading = heading or p.t(("Built around your product.", "Dibangun untuk produk Anda."))
    text = text or p.t(("Bring us your artwork, desired structure or the product you need to pack. We’ll work from there.",
                        "Kirim desain, struktur yang diinginkan, atau produk yang perlu dikemas. Kami bantu langkah selanjutnya."))
    wa_msg = p.t(("Hello Stellar, I would like to discuss a packaging project.", "Halo Stellar, saya ingin mendiskusikan proyek kemasan."))
    return f"""<section class="cta-band"><div class="wrap cta-band__grid">
<div><h2>{heading}</h2><p>{text}</p></div>
<div class="cta-band__actions">
{btn(p.link('contact'), p.t(PAGE_NAMES['contact']), 'light')}
{btn(wa_link(wa_msg), p.t(('WhatsApp us', 'Hubungi via WhatsApp')), 'outline-light', WA_ICON, ' target="_blank" rel="noopener"')}
<a class="link-light" href="mailto:{c['email']}">{c['email']}</a>
</div></div></section>"""

# ------------------------------------------------------------------ format icons (illustrative line drawings)
def format_svg(kind):
    ink, seal = "#17283b", "#c9d7ee"
    body = {
        "centre": f'<rect x="28" y="18" width="64" height="114" fill="#fff" stroke="{ink}" stroke-width="1.6"/><rect x="28" y="18" width="64" height="12" fill="{seal}" stroke="{ink}" stroke-width="1.6"/><rect x="28" y="120" width="64" height="12" fill="{seal}" stroke="{ink}" stroke-width="1.6"/><rect x="56" y="30" width="8" height="90" fill="{seal}" stroke="{ink}" stroke-width="1.6"/>',
        "standup": f'<path d="M30 20H90V112Q60 146 30 112Z" fill="#fff" stroke="{ink}" stroke-width="1.6"/><rect x="30" y="20" width="60" height="12" fill="{seal}" stroke="{ink}" stroke-width="1.6"/><path d="M30 112Q60 90 90 112" fill="none" stroke="{ink}" stroke-width="1.4" stroke-dasharray="4 4"/>',
        "threeside": f'<rect x="28" y="18" width="64" height="114" fill="#fff" stroke="{ink}" stroke-width="1.6"/><rect x="28" y="18" width="64" height="12" fill="{seal}" stroke="{ink}" stroke-width="1.6"/><rect x="28" y="30" width="10" height="102" fill="{seal}" stroke="{ink}" stroke-width="1.6"/><rect x="82" y="30" width="10" height="102" fill="{seal}" stroke="{ink}" stroke-width="1.6"/>',
        "gusset": f'<rect x="28" y="18" width="64" height="114" fill="#fff" stroke="{ink}" stroke-width="1.6"/><rect x="28" y="18" width="64" height="12" fill="{seal}" stroke="{ink}" stroke-width="1.6"/><rect x="28" y="120" width="64" height="12" fill="{seal}" stroke="{ink}" stroke-width="1.6"/><path d="M42 30V120M78 30V120" stroke="{ink}" stroke-width="1.4" stroke-dasharray="4 4"/>',
        "flat": f'<rect x="28" y="18" width="64" height="92" fill="#fff" stroke="{ink}" stroke-width="1.6"/><rect x="28" y="18" width="64" height="12" fill="{seal}" stroke="{ink}" stroke-width="1.6"/><path d="M28 110L40 132H104L92 110Z" fill="#fff" stroke="{ink}" stroke-width="1.6"/><path d="M28 110H92" stroke="{ink}" stroke-width="1.4" stroke-dasharray="4 4"/>',
    }[kind]
    return f'<svg viewBox="0 0 120 150" role="img" aria-hidden="true" focusable="false" class="fmt-svg">{body}</svg>'

# ------------------------------------------------------------------ reusable blocks
def spec_table(p, rows=None, cls="spec"):
    rows = rows or C.CAPABILITY
    items = "".join(f"<div><dt>{p.t(k)}</dt><dd>{p.t(v)}</dd></div>" for k, v in rows)
    return f'<dl class="{cls}">{items}</dl>'

def product_cta(p, prod):
    return btn(p.link("contact") + f"?product={prod['slug']}", p.t(("Request a quote", "Minta penawaran")), "primary")

def sps_section(p):
    mode = CFG["sps_mode"]
    if mode == "off":
        return ""
    block = C.SPS["confirmed" if mode == "confirmed" else "neutral"]
    logos = "".join(
        f'<li><img src="{p.asset(f"sps/{f}.png")}" alt="{_E(n)} logo" loading="lazy" decoding="async" width="{dims(f"sps/{f}.png")[0]}" height="{dims(f"sps/{f}.png")[1]}"></li>'
        for f, n in C.NETWORK)
    return f"""<section class="section sps" aria-labelledby="sps-h"><div class="wrap">
<div class="sps__head"><h2 id="sps-h">{p.t(block['title'])}</h2><p>{p.t(block['text'])}</p></div>
<ul class="logo-grid" aria-label="{p.t(C.SPS['aria'])}">{logos}</ul>
<p class="fine">{p.t(C.SPS['note'])}</p>
</div></section>"""

# ------------------------------------------------------------------ pages
def home(p):
    c = C.COMPANY
    facts = "".join(f"<div><dt>{p.t(k)}</dt><dd>{p.t(v)}</dd></div>" for k, v in [C.CAPABILITY[i] for i in (0, 1, 2, 5)])
    hero = f"""<section class="hero"><div class="wrap hero__grid">
<div class="hero__copy">
<p class="hero__kicker">{p.t(('Flexible packaging manufacturer · East Java', 'Produsen kemasan fleksibel · Jawa Timur'))}</p>
<h1>{p.t(('Printed with purpose.', 'Dicetak dengan tujuan.'))}</h1>
<p class="lead">{p.t(('Stellar Packaging Solutions prints, laminates and converts flexible packaging in East Java, with a specialist focus on tissue and hygiene packaging.',
                       'Stellar Packaging Solutions mencetak, melaminasi, dan mengonversi kemasan fleksibel di Jawa Timur, dengan fokus spesialis pada kemasan tisu dan higiene.'))}</p>
<div class="hero__cta">{btn(p.link('contact'), p.t(PAGE_NAMES['contact']))}<a class="link-arrow" href="{p.link('products')}"><span>{p.t(('Explore our products', 'Lihat produk kami'))}</span>{ARROW_R}</a></div>
</div>
<figure class="hero__media">{img(p, 'tissue-rolls', p.t(('Printed tissue packaging rolls in multiple designs', 'Roll kemasan tisu cetak dengan beragam desain')), '(min-width: 960px) 52vw, 100vw', priority=True)}
<figcaption>{p.t(('Printed overwrap rolls for tissue packaging', 'Roll overwrap cetak untuk kemasan tisu'))}</figcaption></figure>
</div>
<div class="facts"><div class="wrap"><dl>{facts}</dl></div></div></section>"""

    intro = f"""<section class="section"><div class="wrap">
<div class="intro">
<h2>{p.t(('What you see on the shelf starts with what happens here.', 'Yang Anda lihat di rak berawal dari proses di sini.'))}</h2>
<div><p class="lead">{p.t(('From the first cylinder to the final reel, every detail has a part to play.', 'Dari silinder pertama hingga gulungan terakhir, setiap detail memiliki peran.'))}</p>
<p>{p.t(('PT Stellar Packaging Solutions turns approved artwork into printed film, bonds protective layers to it and converts it into rolls, bags and pouches. Tissue and hygiene packaging is where we have refined our process the most.',
        'PT Stellar Packaging Solutions mengubah desain yang disetujui menjadi film cetak, menyatukannya dengan lapisan pelindung, lalu mengonversinya menjadi roll, kantong, dan pouch. Kemasan tisu dan higiene adalah bidang yang paling kami sempurnakan.'))}</p>
<a class="link-arrow" href="{p.link('about')}"><span>{p.t(('About Stellar', 'Tentang Stellar'))}</span>{ARROW_R}</a></div>
</div>
<ol class="trio">
<li><h3>{p.t(('Print', 'Cetak'))}</h3><p>{p.t(('Colour registers on the film.', 'Warna tercetak tepat pada film.'))}</p></li>
<li><h3>{p.t(('Laminate', 'Laminasi'))}</h3><p>{p.t(('Protective layers bond to the print.', 'Lapisan pelindung menyatu dengan film.'))}</p></li>
<li><h3>{p.t(('Form', 'Bentuk'))}</h3><p>{p.t(('The film folds and seals around the tissue.', 'Film dilipat dan disegel membungkus tisu.'))}</p></li>
</ol></div></section>"""

    capab = f"""<section class="section section--grey"><div class="wrap capab">
<figure class="capab__img">{img(p, 'printing', p.t(('Printed film on the rotogravure line', 'Film cetak pada lini rotogravure')), '(min-width: 960px) 34vw, 100vw')}</figure>
<div class="capab__body">
<h2>{p.t(('Built in the details.', 'Dibangun dari detail.'))}</h2>
<p class="lead">{p.t(('A closer look at our production floor.', 'Melihat lebih dekat lantai produksi kami.'))}</p>
{spec_table(p)}
<p class="fine">{p.t(C.CAPABILITY_NOTE)}</p>
<div class="row">{btn(p.link('contact') + '?topic=specs', p.t(('Ask for specifications', 'Minta spesifikasi')), 'primary')}<a class="link-arrow" href="{p.link('production')}"><span>{p.t(('Production & quality', 'Produksi & kualitas'))}</span>{ARROW_R}</a></div>
</div></div></section>"""

    cards = ""
    for pr in C.PRODUCTS[:2]:
        specs = spec_table(p, pr["specs"], "spec spec--compact")
        cards += f"""<article class="pcard"><a class="pcard__img" href="{p.link('products', frag='#' + pr['slug'])}" tabindex="-1" aria-hidden="true">{img(p, pr['img'], '', '(min-width: 960px) 28vw, 100vw')}</a>
<div class="pcard__body"><h3><a href="{p.link('products', frag='#' + pr['slug'])}">{p.t(pr['name'])}</a></h3><p>{p.t(pr['desc'])}</p>{specs}</div></article>"""
    more = "".join(f'<li><a href="{p.link("products", frag="#" + pr["slug"])}"><span>{p.t(pr["name"])}</span>{ARROW_R}</a></li>' for pr in C.PRODUCTS[2:])
    products = f"""<section class="section" id="products"><div class="wrap">
<div class="sec-title"><h2>{p.t(('Printed reels. Ready for the next stage.', 'Roll cetak. Siap untuk tahap berikutnya.'))}</h2>
<p>{p.t(('Overwrap rolls and bundle bags, shaped by the everyday demands of tissue converting.', 'Roll overwrap dan kantong bundel, dibentuk oleh kebutuhan sehari-hari proses converting tisu.'))}</p></div>
<div class="pcards">{cards}</div>
<div class="more"><h3>{p.t(('More structures. More ways to pack.', 'Lebih banyak struktur. Lebih banyak cara mengemas.'))}</h3>
<p>{p.t(('Lamination and finished formats, specified around your product and filling line.', 'Laminasi dan format kemasan, disesuaikan dengan produk dan lini pengisian Anda.'))}</p>
<ul class="chips">{more}</ul></div>
</div></section>"""

    inds = "".join(f"""<li><a class="icard" href="{p.link('industries', frag='#' + i['slug'])}"><span class="icard__img">{img(p, i['img'], p.t(i['alt']), '(min-width: 960px) 22vw, (min-width: 600px) 44vw, 100vw')}</span>
<span class="icard__name">{p.t(i['name'])}</span><span class="icard__tag">{p.t(i['tag'])}</span></a></li>""" for i in C.INDUSTRIES)
    industries = f"""<section class="section section--grey"><div class="wrap">
<div class="sec-title"><h2>{p.t(('Your product has a world. We help it fit.', 'Produk Anda punya dunianya. Kami membantu menyesuaikannya.'))}</h2>
<p>{p.t(('Different products ask different things of a pack. Explore the priorities behind each application.', 'Setiap produk menuntut hal berbeda dari kemasannya. Jelajahi kebutuhan tiap aplikasi.'))}</p></div>
<ul class="igrid">{inds}</ul>
<p class="fine">{p.t(C.SPECIALIZATION_NOTE)} {p.t(C.IMAGE_NOTE)}</p>
</div></section>"""

    stages = ""
    for n, s in enumerate(C.STAGES, 1):
        media = img(p, s["img"], p.t(s["alt"]), '(min-width: 960px) 40vw, 100vw') if s["img"] else ""
        if not s["img"]:
            checks = "".join(f"<li>{p.t(q)}</li>" for q in C.QUALITY_CHECKS)
            media = f'<div class="stage__checks"><ul>{checks}</ul></div>'
        stages += f"""<li class="stage" data-stage>
<button class="stage__btn" type="button" aria-expanded="false"><span class="stage__no" aria-hidden="true">{n}</span><span class="stage__title">{p.t(s['name'])}</span></button>
<div class="stage__media">{media}</div>
<div class="stage__body"><h3>{p.t(s['head'])}</h3><p>{p.t(s['text'])}</p></div></li>"""
    prod = f"""<section class="section section--navy" id="production"><div class="wrap">
<div class="sec-title sec-title--light"><h2>{p.t(('From artwork to dispatch, step by step.', 'Dari desain hingga pengiriman, tahap demi tahap.'))}</h2>
<p>{p.t(C.QUALITY_SENTENCE)}</p></div>
<ol class="stages" data-stages>{stages}</ol>
<div class="row row--light">{btn(p.link('production'), p.t(('Production & quality', 'Produksi & kualitas')), 'light')}</div>
</div></section>"""

    return head(p) + header(p) + hero + intro + capab + products + industries + prod + sps_section(p) + cta_band(p) + footer(p)


def about(p):
    c = C.COMPANY
    body = f"""{page_head(p, p.t(('A flexible packaging manufacturer in East Java.', 'Produsen kemasan fleksibel di Jawa Timur.')),
        p.t(('PT Stellar Packaging Solutions prints, laminates and converts flexible packaging from Mojokerto. Tissue and hygiene packaging is our current specialization.',
             'PT Stellar Packaging Solutions mencetak, melaminasi, dan mengonversi kemasan fleksibel dari Mojokerto. Kemasan tisu dan higiene adalah spesialisasi kami saat ini.')))}
<section class="section"><div class="wrap two">
<div><h2>{p.t(('What we do', 'Apa yang kami kerjakan'))}</h2></div>
<div class="prose">
<p>{p.t(('We take your artwork from engraved cylinder to finished reel. Rotogravure printing, solvent-based and solvent-free lamination, and converting into rolls, bags and pouches are handled around the structure your product needs.',
        'Kami membawa desain Anda dari silinder terukir hingga roll jadi. Pencetakan rotogravure, laminasi berbasis pelarut dan tanpa pelarut, serta converting menjadi roll, kantong, dan pouch dikerjakan sesuai struktur yang dibutuhkan produk Anda.'))}</p>
<p>{p.t(('Our specialist strength is tissue packaging: overwrap rolls and bundle bags, refined through repetition. Other structures and formats are confirmed job by job.',
        'Keunggulan spesialis kami adalah kemasan tisu: roll overwrap dan kantong bundel, disempurnakan setiap produksi. Struktur dan format lainnya dikonfirmasi per pesanan.'))}</p>
</div></div></section>
<section class="section section--grey"><div class="wrap">
<ol class="trio trio--large">
<li><h3>{p.t(('Print', 'Cetak'))}</h3><p>{p.t(('Colour registers on the film.', 'Warna tercetak tepat pada film.'))}</p></li>
<li><h3>{p.t(('Laminate', 'Laminasi'))}</h3><p>{p.t(('Protective layers bond to the print.', 'Lapisan pelindung menyatu dengan film.'))}</p></li>
<li><h3>{p.t(('Form', 'Bentuk'))}</h3><p>{p.t(('The film folds and seals around the tissue.', 'Film dilipat dan disegel membungkus tisu.'))}</p></li>
</ol>
<div class="trio-photos">
<figure>{img(p, 'printing', p.t(('Printed film on the rotogravure line', 'Film cetak pada lini rotogravure')), '(min-width: 960px) 30vw, 100vw')}</figure>
<figure>{img(p, 'slitting', p.t(('Finished film rolls on the slitter', 'Roll film jadi pada mesin slitter')), '(min-width: 960px) 30vw, 100vw')}</figure>
<figure>{img(p, 'inspection', p.t(('Web inspection camera monitoring printed film', 'Kamera inspeksi web memantau film cetak')), '(min-width: 960px) 30vw, 100vw')}</figure>
</div></div></section>
<section class="section"><div class="wrap two">
<div><h2>{p.t(('How we work with you', 'Cara kami bekerja bersama Anda'))}</h2></div>
<div class="prose"><p>{p.t(('Bring us your artwork, desired structure or the product you need to pack. We’ll work from there.', 'Kirim desain, struktur yang diinginkan, atau produk yang perlu dikemas. Kami bantu langkah selanjutnya.'))}</p>
<p>{p.t(('Technical datasheets and minimum order quantities are available on request.', 'Lembar data teknis dan jumlah pesanan minimum tersedia atas permintaan.'))}</p>
<div class="row">{btn(p.link('products'), p.t(('Products & solutions', 'Produk & solusi')), 'primary')}<a class="link-arrow" href="{p.link('production')}"><span>{p.t(('Production & quality', 'Produksi & kualitas'))}</span>{ARROW_R}</a></div></div>
</div></section>
<section class="section section--grey"><div class="wrap two">
<div><h2>{p.t(('Company details', 'Data perusahaan'))}</h2></div>
<dl class="details">
<div><dt>{p.t(('Company', 'Perusahaan'))}</dt><dd>{c['legal']}</dd></div>
<div><dt>{p.t(('Address', 'Alamat'))}</dt><dd><a href="{c['maps']}" target="_blank" rel="noopener">{c['address_lines'][0]}, {c['address_lines'][1]}<span class="sr"> ({p.t(('opens Google Maps in a new tab', 'membuka Google Maps di tab baru'))})</span></a></dd></div>
<div><dt>WhatsApp</dt><dd><a href="https://wa.me/{c['wa_number']}" target="_blank" rel="noopener">{c['wa_display']}</a></dd></div>
<div><dt>{p.t(('Sales email', 'Email penjualan'))}</dt><dd><a href="mailto:{c['email']}">{c['email']}</a></dd></div>
</dl></div></section>"""
    return head(p) + header(p) + body + sps_section(p) + cta_band(p) + footer(p)


def products(p):
    idx = ""
    blocks = ""
    ld_items = []
    for g, (gname, gtext) in C.GROUPS.items():
        idx += f'<li class="prod-index__group">{p.t(gname)}</li>'
        items = [x for x in C.PRODUCTS if x["group"] == g]
        inner = ""
        for pr in items:
            idx += f'<li><a href="#{pr["slug"]}">{p.t(pr["name"])}</a></li>'
            apps = p.t(pr["apps"]) if pr["apps"] else p.t(C.UNSPECIFIED_APPS)
            specs = spec_table(p, pr["specs"], "spec spec--compact") if pr["specs"] else f'<p class="muted">{p.t(C.UNSPECIFIED_SPECS)}</p>'
            if g == "format":
                media = f'<div class="fmt-fig">{format_svg(pr["icon"])}<span>{p.t(pr["shape"])}</span></div>'
            else:
                cap = f'<figcaption>{p.t(pr["caption"])}</figcaption>' if pr.get("caption") else ""
                media = f'<figure class="product__img">{img(p, pr["img"], p.t(pr["alt"]), "(min-width: 960px) 36vw, 100vw")}{cap}</figure>'
            inner += f"""<article class="product product--{g}" id="{pr['slug']}">
{media}
<div class="product__body"><h3>{p.t(pr['name'])}</h3><p>{p.t(pr['desc'])}</p>
<h4>{p.t(('Applications', 'Aplikasi'))}</h4><p>{apps}</p>
<h4>{p.t(('Specifications', 'Spesifikasi'))}</h4>{specs}
<div class="row">{product_cta(p, pr)}</div></div></article>"""
            ld_items.append({"@type": "ListItem", "position": len(ld_items) + 1, "item": {
                "@type": "Product", "name": p.t(pr["name"]), "description": p.t(pr["desc"]),
                "brand": {"@type": "Brand", "name": "Stellar Packaging Solutions"},
                **({"image": f"{SITE}/assets/img/{pr['img']}.webp"} if pr.get("img") else {}),
                "manufacturer": {"@id": f"{SITE}/#organization"}}})
        note = f'<p class="fine">{p.t(C.FORMAT_NOTE)}</p>' if g == "format" else ""
        blocks += f'<section class="pgroup" aria-labelledby="g-{g}"><div class="pgroup__head"><h2 id="g-{g}">{p.t(gname)}</h2><p>{p.t(gtext)}</p></div><div class="pgroup__items pgroup__items--{g}">{inner}</div>{note}</section>'
    ld = {"@type": "ItemList", "name": p.t(PAGE_NAMES["products"]), "itemListElement": ld_items}
    body = f"""{page_head(p, p.t(('Products & solutions', 'Produk & solusi')),
        p.t(('Overwrap rolls and bundle bags for tissue, two lamination routes and five finished formats, specified around your product and filling line.',
             'Roll overwrap dan kantong bundel untuk tisu, dua jalur laminasi, dan lima format kemasan, disesuaikan dengan produk dan lini pengisian Anda.')))}
<section class="section section--tight"><div class="wrap products-layout">
<nav class="prod-index" aria-label="{p.t(('Products on this page', 'Produk di halaman ini'))}"><ul>{idx}</ul></nav>
<div class="products-main">{blocks}
<p class="fine">{p.t(C.SPECIALIZATION_NOTE)}</p></div>
</div></section>"""
    return head(p, ld) + header(p) + body + cta_band(p) + footer(p)


def industries(p):
    rows = ""
    toc = ""
    for i in C.INDUSTRIES:
        toc += f'<li><a href="#{i["slug"]}">{p.t(i["name"])}</a></li>'
        rows += f"""<article class="industry" id="{i['slug']}">
<figure>{img(p, i['img'], p.t(i['alt']), '(min-width: 960px) 40vw, 100vw')}</figure>
<div class="industry__body"><h2>{p.t(i['name'])}</h2><p class="industry__tag">{p.t(i['tag'])}</p>
<dl class="details details--compact"><div><dt>{p.t(('Packaging priorities', 'Prioritas kemasan'))}</dt><dd>{p.t(i['prio'])}</dd></div>
<div><dt>{p.t(('Typical formats', 'Format umum'))}</dt><dd>{p.t(i['fmt'])}</dd></div></dl>
<div class="row">{btn(p.link('contact') + '?industry=' + i['slug'], p.t(('Discuss this application', 'Diskusikan aplikasi ini')), 'primary')}</div></div></article>"""
    body = f"""{page_head(p, p.t(('Industries we serve', 'Industri yang kami layani')),
        p.t(('Different products ask different things of a pack. Explore the priorities behind each application.', 'Setiap produk menuntut hal berbeda dari kemasannya. Jelajahi kebutuhan tiap aplikasi.')))}
<section class="section section--tight"><div class="wrap">
<div class="callout" role="note"><p>{p.t(C.SPECIALIZATION_NOTE)}</p></div>
<nav class="toc" aria-label="{p.t(('Industries', 'Industri'))}"><ul>{toc}</ul></nav>
<div class="industry-list">{rows}</div>
<p class="fine">{p.t(C.IMAGE_NOTE)}</p>
</div></section>"""
    return head(p) + header(p) + body + cta_band(p) + footer(p)


def production(p):
    rows = ""
    for n, s in enumerate(C.STAGES, 1):
        if s["slug"] == "quality":
            checks = "".join(f"<li>{p.t(q)}</li>" for q in C.QUALITY_CHECKS)
            media = f'<div class="qc-card"><h3>{p.t(("Checked throughout production and before dispatch", "Diperiksa selama produksi dan sebelum pengiriman"))}</h3><ul>{checks}</ul></div>'
        else:
            media = f'<figure>{img(p, s["img"], p.t(s["alt"]), "(min-width: 960px) 30vw, 100vw")}</figure>'
            if s.get("img2"):
                media = f'<div class="pair"><figure>{img(p, s["img"], p.t(s["alt"]), "(min-width: 960px) 15vw, 50vw")}</figure><figure>{img(p, s["img2"], p.t(s["alt2"]), "(min-width: 960px) 15vw, 50vw")}</figure></div>'
        rows += f"""<article class="step" id="{s['slug']}"><div class="step__no" aria-hidden="true">{n}</div>
<div class="step__text"><h2>{p.t(s['name'])}</h2><p class="step__head">{p.t(s['head'])}</p><p>{p.t(s['text'])}</p></div>
<div class="step__media">{media}</div></article>"""
    body = f"""{page_head(p, p.t(('Production & quality', 'Produksi & kualitas')),
        p.t(('From the first cylinder to the final reel, every detail has a part to play.', 'Dari silinder pertama hingga gulungan terakhir, setiap detail memiliki peran.')))}
<section class="section section--tight"><div class="wrap"><div class="steps">{rows}</div></div></section>
<section class="section section--grey"><div class="wrap two">
<div><h2>{p.t(('Technical capability', 'Kapabilitas teknis'))}</h2><p class="muted">{p.t(C.CAPABILITY_NOTE)}</p></div>
<div>{spec_table(p)}<div class="row">{btn(p.link('contact') + '?topic=specs', p.t(('Ask for specifications', 'Minta spesifikasi')), 'primary')}</div></div>
</div></section>"""
    return head(p) + header(p) + body + cta_band(p) + footer(p)


def contact(p):
    c = C.COMPANY
    T = lambda en, id_: p.t((en, id_))
    cats = "".join(f'<option value="{x["slug"]}">{p.t(x["name"])}</option>' for x in C.PRODUCTS)
    msgs = {
        "name": T("Enter your name.", "Masukkan nama Anda."),
        "company": T("Enter your company name.", "Masukkan nama perusahaan."),
        "email": T("Enter a valid email address, for example name@company.com.", "Masukkan alamat email yang valid, misalnya nama@perusahaan.com."),
        "phone": T("Enter a phone or WhatsApp number with 8 to 15 digits.", "Masukkan nomor telepon atau WhatsApp dengan 8 sampai 15 digit."),
        "category": T("Select a product category.", "Pilih kategori produk."),
        "requirements": T("Describe your packaging requirements (at least 10 characters).", "Jelaskan kebutuhan kemasan Anda (minimal 10 karakter)."),
        "file_type": T("This file type is not supported. Use PDF, AI, EPS, PSD, PNG, JPG or ZIP.", "Jenis file ini tidak didukung. Gunakan PDF, AI, EPS, PSD, PNG, JPG, atau ZIP."),
        "file_size": T("The file is larger than {mb} MB. Send a smaller file or share a link in the message.", "Ukuran file melebihi {mb} MB. Kirim file yang lebih kecil atau cantumkan tautan pada pesan."),
        "summary": T("Please fix the highlighted fields:", "Mohon perbaiki kolom yang ditandai:"),
        "sending": T("Sending…", "Mengirim…"),
        "success_title": T("Your enquiry has been sent.", "Permintaan Anda telah terkirim."),
        "success_text": T("Our sales team will review it and get back to you by email or WhatsApp.", "Tim penjualan kami akan meninjaunya dan menghubungi Anda melalui email atau WhatsApp."),
        "reference": T("Reference", "Referensi"),
        "error_title": T("We could not send your enquiry.", "Kami tidak dapat mengirim permintaan Anda."),
        "error_text": T("Nothing was lost: your details are still in the form. Try again, or send the same message by WhatsApp or email.", "Data Anda masih ada di formulir. Coba lagi, atau kirim pesan yang sama melalui WhatsApp atau email."),
        "wa_label": T("Send by WhatsApp", "Kirim via WhatsApp"),
        "mail_label": T("Send by email", "Kirim via email"),
        "wa_intro": T("Hello Stellar, I would like to request a quote.", "Halo Stellar, saya ingin meminta penawaran."),
        "subject": T("Quote request", "Permintaan penawaran"),
        "topic_specs": T("Enquiry about: technical specifications", "Pertanyaan tentang: spesifikasi teknis"),
        "topic_industry": T("Enquiry about the application: {name}", "Pertanyaan tentang aplikasi: {name}"),
        "industries": {i["slug"]: p.t(i["name"]) for i in C.INDUSTRIES},
        "labels": {"name": T("Name", "Nama"), "company": T("Company", "Perusahaan"), "email": "Email", "phone": T("Phone / WhatsApp", "Telepon / WhatsApp"),
                   "category": T("Product category", "Kategori produk"), "requirements": T("Packaging requirements", "Kebutuhan kemasan"),
                   "quantity": T("Estimated quantity", "Perkiraan jumlah"), "message": T("Message", "Pesan")},
    }
    def field(name, label, control, hint="", required=True, cls=""):
        req = ' <span class="req" aria-hidden="true">*</span>' if required else ""
        hid = f'<p class="hint" id="{name}-hint">{hint}</p>' if hint else ""
        desc = (f"{name}-hint " if hint else "") + f"{name}-error"
        control = control.replace("__DESC__", f'aria-describedby="{desc}"')
        return f'<div class="field {cls}" data-field="{name}"><label for="{name}">{label}{req}</label>{control}{hid}<p class="field__error" id="{name}-error" hidden></p></div>'
    def ctl(name, typ="text", extra="", req=True):
        return f'<input id="{name}" name="{name}" type="{typ}"{" required" if req else ""} __DESC__ {extra}>'
    form = f"""<form class="form" id="quote-form" method="post" action="{CFG['form']['endpoint']}" enctype="multipart/form-data" novalidate
 data-endpoint="{CFG['form']['endpoint']}" data-max-mb="{CFG['form']['max_file_mb']}" data-wa="{c['wa_number']}" data-email="{c['email']}" data-lang="{p.lang}"
 data-messages="{_E(json.dumps(msgs, ensure_ascii=False))}">
<div class="form-errors" role="alert" tabindex="-1" hidden></div>
<input type="hidden" name="lang" value="{p.lang}"><input type="hidden" name="industry" id="industry" value="">
<div class="hp" aria-hidden="true"><label for="website">Website</label><input id="website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
<div class="form-grid">
{field('name', T('Full name', 'Nama lengkap'), ctl('name', 'text', 'autocomplete="name"'))}
{field('company', T('Company', 'Perusahaan'), ctl('company', 'text', 'autocomplete="organization"'))}
{field('email', 'Email', ctl('email', 'email', 'autocomplete="email" inputmode="email"'))}
{field('phone', T('Phone / WhatsApp', 'Telepon / WhatsApp'), ctl('phone', 'tel', 'autocomplete="tel" inputmode="tel"'), T('Include the country code, for example +62.', 'Sertakan kode negara, misalnya +62.'))}
{field('category', T('Product category', 'Kategori produk'), f'<select id="category" name="category" required __DESC__><option value="">{T("Select a category", "Pilih kategori")}</option>{cats}<option value="other">{T("Other / not sure yet", "Lainnya / belum yakin")}</option></select>', cls='')}
{field('quantity', T('Estimated quantity', 'Perkiraan jumlah'), ctl('quantity', 'text', 'autocomplete="off"', False), T('For example, kilograms, rolls or pieces per order. Optional.', 'Misalnya kilogram, roll, atau pcs per pesanan. Opsional.'), False)}
{field('requirements', T('Packaging requirements', 'Kebutuhan kemasan'), '<textarea id="requirements" name="requirements" rows="5" required __DESC__></textarea>', T('Product to pack, structure, size, number of colours or anything already decided.', 'Produk yang dikemas, struktur, ukuran, jumlah warna, atau hal yang sudah ditentukan.'), cls='field--wide')}
{field('message', T('Additional message', 'Pesan tambahan'), '<textarea id="message" name="message" rows="3" __DESC__></textarea>', '', False, 'field--wide')}
{field('artwork', T('Artwork attachment', 'Lampiran desain'), f'<input id="artwork" name="artwork" type="file" accept=".pdf,.ai,.eps,.psd,.png,.jpg,.jpeg,.zip" __DESC__>', T(f'Optional. PDF, AI, EPS, PSD, PNG, JPG or ZIP, up to {CFG["form"]["max_file_mb"]} MB.', f'Opsional. PDF, AI, EPS, PSD, PNG, JPG, atau ZIP, maksimal {CFG["form"]["max_file_mb"]} MB.'), False, 'field--wide')}
</div>
<p class="fine">{T('Fields marked * are required. We use your details only to answer this enquiry.', 'Kolom bertanda * wajib diisi. Data Anda hanya kami gunakan untuk menanggapi permintaan ini.')}</p>
<div class="form-actions"><button class="btn btn--primary" type="submit"><span class="btn__label">{T('Send enquiry', 'Kirim permintaan')}</span>{ARROW}</button></div>
<div class="form-fallback" hidden></div>
</form>
<div class="form-success" id="form-success" role="status" tabindex="-1" hidden></div>"""
    MAILTO = mail_link(T('Flexible packaging enquiry', 'Pertanyaan kemasan fleksibel'), T('Hello Stellar,\n\nI would like to discuss a packaging project.', 'Halo Stellar,\n\nSaya ingin mendiskusikan proyek kemasan.'))
    aside = f"""<aside class="contact-aside" aria-label="{T('Contact details', 'Detail kontak')}">
<h2>{T('Talk to our team', 'Hubungi tim kami')}</h2>
<p>{T('Bring us your artwork, desired structure or the product you need to pack. We’ll work from there.', 'Kirim desain, struktur yang diinginkan, atau produk yang perlu dikemas. Kami bantu langkah selanjutnya.')}</p>
<div class="stack">{btn(wa_link(T('Hello Stellar, I would like to discuss a packaging project.', 'Halo Stellar, saya ingin mendiskusikan proyek kemasan.')), T('WhatsApp us', 'Hubungi via WhatsApp'), 'primary', WA_ICON, ' target="_blank" rel="noopener"')}</div>
<dl class="details details--compact">
<div><dt>WhatsApp</dt><dd><a href="https://wa.me/{c['wa_number']}" target="_blank" rel="noopener">{c['wa_display']}</a></dd></div>
<div><dt>{T('Sales email', 'Email penjualan')}</dt><dd><a href="{MAILTO}">{c['email']}</a></dd></div>
<div><dt>{T('Address', 'Alamat')}</dt><dd>{c['legal']}<br>{c['address_lines'][0]}<br>{c['address_lines'][1]}<br><a href="{c['maps']}" target="_blank" rel="noopener">{T('Open in Google Maps', 'Buka di Google Maps')}<span class="sr"> ({T('opens in a new tab', 'membuka di tab baru')})</span></a></dd></div>
</dl>
<p class="fine">{T('Technical datasheets and minimum order quantities are available on request.', 'Lembar data teknis dan jumlah pesanan minimum tersedia atas permintaan.')}</p>
</aside>"""
    body = f"""{page_head(p, T('Request a quote', 'Minta penawaran'), T('Tell us what you need to pack. Attach your artwork if you have it, and our sales team will respond.', 'Ceritakan apa yang perlu dikemas. Lampirkan desain jika sudah ada, dan tim penjualan kami akan menanggapi.'))}
<section class="section section--tight"><div class="wrap contact-layout"><div class="contact-form" id="enquiry"><div class="context" id="context" hidden></div>{form}<noscript><p class="fine">{T('JavaScript is off: the form will submit directly to our server.', 'JavaScript nonaktif: formulir akan dikirim langsung ke server kami.')}</p></noscript></div>{aside}</div></section>"""
    return head(p) + header(p) + body + footer(p)


def gate():
    """Language chooser at the site root (x-default)."""
    c = C.COMPANY
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}/{l}/">' for l in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{SITE}/">'
    robots = "index,follow" if CFG["environment"] == "production" else "noindex,nofollow"
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Stellar Packaging Solutions | English / Bahasa Indonesia</title>
<meta name="description" content="Choose your language: English or Bahasa Indonesia. Stellar Packaging Solutions, printed flexible packaging from East Java.">
<meta name="robots" content="{robots}"><link rel="canonical" href="{SITE}/">{alts}
<meta property="og:title" content="Stellar Packaging Solutions"><meta property="og:image" content="{SITE}/assets/og-image.jpg"><meta property="og:url" content="{SITE}/">
<meta name="theme-color" content="#101e30"><link rel="icon" href="assets/favicon.ico" sizes="32x32"><link rel="stylesheet" href="assets/site.css?v={CFG['asset_version']}">
<script>(function(){{try{{var s=localStorage.getItem('sps-lang');var l=s||((navigator.language||'en').toLowerCase().indexOf('id')===0?'id':'en');if(!/[?&]stay/.test(location.search))location.replace(l+'__DEST__');}}catch(e){{}}}})();</script></head>
<body class="gate"><main id="main" class="gate__main"><img src="assets/img/logo.webp" width="96" height="96" alt="Stellar Packaging Solutions">
<h1>Stellar Packaging Solutions</h1><p>Printed with purpose. / Dicetak dengan tujuan.</p>
<div class="gate__links"><a class="btn btn--primary" href="en/" data-lang="en"><span>English</span>{ARROW}</a><a class="btn btn--primary" href="id/" data-lang="id"><span>Bahasa Indonesia</span>{ARROW}</a></div></main>
<script>document.querySelectorAll('[data-lang]').forEach(function(a){{a.addEventListener('click',function(){{try{{localStorage.setItem('sps-lang',a.dataset.lang)}}catch(e){{}}}})}})</script></body></html>"""


def not_found():
    return """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>404 | Stellar Packaging Solutions</title>
<meta name="robots" content="noindex"><link rel="icon" href="/assets/favicon.ico"><link rel="stylesheet" href="/assets/site.css"></head>
<body class="gate"><main class="gate__main"><img src="/assets/img/logo.webp" width="96" height="96" alt="Stellar Packaging Solutions"><h1>404</h1>
<p>This page does not exist. / Halaman tidak ditemukan.</p>
<div class="gate__links"><a class="btn btn--primary" href="/en/"><span>English</span></a><a class="btn btn--primary" href="/id/"><span>Bahasa Indonesia</span></a></div></main></body></html>"""


BUILDERS = {"home": home, "about": about, "products": products, "industries": industries, "production": production, "contact": contact}


def sitemap():
    urls = [f'<url><loc>{SITE}/</loc><lastmod>{TODAY}</lastmod><xhtml:link rel="alternate" hreflang="en" href="{SITE}/en/"/><xhtml:link rel="alternate" hreflang="id" href="{SITE}/id/"/><xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/"/><priority>0.5</priority></url>']
    for key in C.SLUGS:
        for lang in LANGS:
            pg = Page(key, lang)
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{pg.abs_url(lang=l)}"/>' for l in LANGS)
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{pg.abs_url(lang="en")}"/>'
            pr = "1.0" if key == "home" else "0.8"
            urls.append(f'<url><loc>{pg.abs_url()}</loc><lastmod>{TODAY}</lastmod>{alts}<priority>{pr}</priority></url>')
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n"


def robots():
    if CFG["environment"] != "production":
        return "User-agent: *\nDisallow: /\n"
    return f"User-agent: *\nAllow: /\nDisallow: /api/\n\nSitemap: {SITE}/sitemap.xml\n"


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf8") as f:
        f.write(text)


def build(out, offline):
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(out)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(out, "assets"))
    for f in ("site.css", "site.js"):
        shutil.copy(os.path.join(ROOT, "src", f), os.path.join(out, "assets", f))
    n = 0
    for key in C.SLUGS:
        for lang in LANGS:
            pg = Page(key, lang, offline)
            write(os.path.join(out, pg.dir, "index.html"), BUILDERS[key](pg)); n += 1
    g = gate().replace("__DEST__", "/index.html" if offline else "/")
    if offline:
        g = g.replace('href="en/"', 'href="en/index.html"').replace('href="id/"', 'href="id/index.html"')
    write(os.path.join(out, "index.html"), g)
    if not offline:
        write(os.path.join(out, "sitemap.xml"), sitemap())
        write(os.path.join(out, "robots.txt"), robots())
        write(os.path.join(out, "404.html"), not_found())
        shutil.copytree(os.path.join(ROOT, "api"), os.path.join(out, "api"))
        shutil.copy(os.path.join(ROOT, "htaccess.txt"), os.path.join(out, ".htaccess"))
    print(f"built {n} pages -> {out}")


if __name__ == "__main__":
    build(os.path.join(ROOT, "public"), False)
    build(os.path.join(ROOT, "preview"), True)
