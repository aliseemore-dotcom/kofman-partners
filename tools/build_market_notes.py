#!/usr/bin/env python3
"""Generates insights/market-notes-december-2026/index.html (preview, noindex).
Copy follows the approved Rev C brief word for word. Run: python3 tools/build_market_notes.py
"""
import os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.kofmanpartners.com"
SLUG = "/insights/market-notes-december-2026"
A = "/assets/insights/"
MAIL = "mailto:office@kofmanpartners.com?subject=Market%20Notes%20December%202026"
MAIL_PS = "mailto:office@kofmanpartners.com?subject=Off-market"
PRIVACY = "https://docs.google.com/document/d/1BRCly03-Nmy5Nzy9uDkluf4FHnZ8pyvGmogx1WRqUkw/preview"
e = html.escape

def pic(name, widths, w, h, alt, sizes="100vw", cls="", eager=False):
    ws = sorted(widths)
    ss = lambda ext: ", ".join("%s%s-%d.%s %dw" % (A, name, x, ext, x) for x in ws)
    big = ws[-1]
    return ('<picture><source type="image/webp" srcset="%s" sizes="%s"><img class="%s" src="%s%s-%d.jpg" srcset="%s" sizes="%s" width="%d" height="%d" alt="%s" %s decoding="async"></picture>'
            % (ss("webp"), sizes, cls, A, name, big, ss("jpg"), sizes, w, h, e(alt), 'fetchpriority="high"' if eager else 'loading="lazy"'))

LONDON_LIV = ([640, 1024, 1200], 1200, 800)
MARY = ([640, 941], 941, 1672)
DXB_BED = ([640, 1024, 1586], 1586, 992)
PEN1 = ([640, 1024, 1600, 1665], 1665, 945)
PEN2 = ([640, 1024, 1600, 1676], 1676, 938)
PENX = ([640, 1024, 1600, 1681], 1681, 935)

def P(name, spec, alt, **k): return pic(name, spec[0], spec[1], spec[2], alt, **k)

def mapfig(city, title, text, alt):
    pos = {"london": "50% 31%", "dubai": "50% 41%"}[city]
    img = ('<figure class="mapfig"><picture><source type="image/webp" srcset="%smap_%s-2000.webp" sizes="(max-width:1120px) 100vw, 1120px">'
           '<img src="%smap_%s-2000.jpg" sizes="(max-width:1120px) 100vw, 1120px" width="2000" height="2828" style="object-position:%s" alt="%s" loading="lazy" decoding="async"></picture>'
           '<div class="mapbox"><span class="lab">FROM OUR DESK · %s</span><strong>%s</strong><span>%s</span></div>'
           '<figcaption class="cap">LOCATION SHOWN APPROXIMATELY</figcaption><span class="osm">© OpenStreetMap contributors</span></figure>') % (A, city, A, city, pos, e(alt), city.upper(), e(title), e(text))
    return '<section class="mapsec" data-city="%s"><div class="wrap">%s</div></section>' % (city, img)

def fig(num, cap): return '<div class="fig"><div class="num">%s</div><p>%s</p></div>' % (num, e(cap))
def thismeans(t): return '<div class="box"><span class="lab">WHAT THIS MEANS</span><p>%s</p></div>' % e(t)
def photo(pict, cap="ILLUSTRATIVE IMAGE"):
    return '<figure class="ph">%s<figcaption class="over">%s</figcaption></figure>' % (pict, cap)
def view_list(items):
    return '<ol class="view">%s</ol>' % "".join('<li><strong>%s</strong> %s</li>' % (e(a), e(b)) for a, b in items)

CSS = """
:root{--black:#0A0A0A;--char:#2B2F33;--white:#fff;--steel:#6E767D;--onblack:rgba(255,255,255,.74)}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:64px}
body{margin:0;background:#fff;color:var(--black);font-family:Geist,system-ui,sans-serif;font-weight:300;font-size:17px;line-height:1.65;-webkit-font-smoothing:antialiased}
a{color:inherit}
a:focus-visible,button:focus-visible{outline:2px solid currentColor;outline-offset:4px}
img{max-width:100%;height:auto;display:block}
h1,h2,p,figure,blockquote,ol{margin:0}
.lab,.cap,.src,.over{font-family:'Geist Mono',ui-monospace,monospace;font-weight:400;font-size:11px;letter-spacing:.14em;text-transform:uppercase}
.lab{display:block;color:var(--steel);line-height:1.2}
.dark .lab,.box .lab{color:var(--onblack)}
.wrap{max-width:1120px;margin:0 auto;padding:0 clamp(20px,5vw,48px)}
section{padding:clamp(40px,5.5vw,76px) 0}
.dark{background:var(--black);color:#fff}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:start}
header.top{position:sticky;top:0;z-index:30;background:var(--black);border-bottom:1px solid rgba(255,255,255,.14)}
header.top .in{max-width:1120px;margin:0 auto;padding:12px clamp(20px,5vw,48px);display:flex;align-items:center;justify-content:space-between;gap:20px}
header.top img{width:min(220px,46vw);height:auto}
header.top nav{display:flex;gap:clamp(14px,2.4vw,30px)}
header.top nav a{font-family:'Geist Mono',monospace;font-size:11px;letter-spacing:.14em;text-transform:uppercase;text-decoration:none;color:var(--onblack);padding:10px 0;white-space:nowrap}
header.top nav a:hover{color:#fff}
.hero{padding:clamp(56px,9vw,120px) 0 clamp(48px,7vw,88px)}
h1{font-weight:500;font-size:clamp(42px,7vw,88px);line-height:1.02;letter-spacing:-.03em;margin:22px 0 22px;text-wrap:balance}
.stand{font-size:clamp(17px,1.8vw,21px);color:var(--onblack);max-width:34ch}
h2{font-weight:400;font-size:clamp(26px,3.2vw,40px);line-height:1.14;letter-spacing:-.02em;margin:14px 0 22px;text-wrap:balance}
.copy p{margin:0 0 1.1em;max-width:60ch}
.copy p:last-child{margin-bottom:0}
.intro{padding:clamp(36px,5vw,64px) 0}
.intro p.lead{font-size:clamp(19px,2.1vw,25px);line-height:1.5;max-width:44ch}
.dl{display:inline-block;margin-top:22px;font-family:'Geist Mono',monospace;font-size:11px;letter-spacing:.14em;text-transform:uppercase;text-underline-offset:6px;padding:8px 0}
.ph{position:relative;margin:0;background:var(--black)}
.ph img{width:100%;height:auto}
.over{position:absolute;right:12px;bottom:12px;color:#fff;background:rgba(10,10,10,.78);padding:5px 9px;font-size:10px}
.box{background:var(--black);color:#fff;padding:clamp(20px,2.6vw,30px);margin-top:28px}
.box p{margin-top:10px;font-size:16px;line-height:1.55}
.figs{display:grid;grid-template-columns:1fr 1fr;gap:0 clamp(20px,3vw,40px)}
.figs.row{grid-template-columns:repeat(4,1fr)}
.fig{border-top:1px solid var(--steel);padding:20px 0 26px}
.num{font-family:Geist,sans-serif;font-weight:400;font-size:clamp(34px,3.6vw,46px);line-height:1;letter-spacing:-.03em;white-space:nowrap}
.fig p{margin-top:10px;font-size:15px;line-height:1.5;max-width:28ch}
.dark .fig{border-top-color:rgba(255,255,255,.3)}
.src{display:block;margin-top:14px;color:var(--steel);font-size:10px}
.cap{display:block;color:var(--steel);margin-top:10px;font-size:10px}
.dark .cap{color:var(--onblack)}
.stack{display:grid;gap:24px}
.mapsec{padding:clamp(24px,4vw,48px) 0 clamp(36px,5vw,64px)}
.mapfig{position:relative;margin:0;background:#EEF0F1;overflow:hidden}
.mapfig img{width:100%;height:clamp(300px,36vw,440px);object-fit:cover}
.mapbox{position:absolute;left:0;bottom:0;background:var(--black);color:#fff;padding:clamp(16px,2.2vw,26px);display:flex;flex-direction:column;gap:6px;max-width:min(80%,360px)}
.mapbox .lab{color:var(--onblack);font-size:10px}
.mapbox strong{font-weight:400;font-size:clamp(18px,2vw,24px);line-height:1.2}
.mapbox span:last-child{font-size:14px;line-height:1.5;color:var(--onblack)}
.mapfig .cap{position:absolute;right:0;top:0;margin:0;background:var(--black);color:#fff;padding:7px 11px}
.osm{position:absolute;right:0;bottom:0;background:rgba(238,240,241,.92);color:var(--char);padding:4px 9px;font-family:'Geist Mono',monospace;font-size:10px;letter-spacing:.08em}
.quote blockquote>p{font-weight:300;font-size:clamp(22px,2.9vw,34px);line-height:1.34;letter-spacing:-.01em;max-width:26ch;text-wrap:balance}
.quote blockquote>p::before{content:"\\201C"}.quote blockquote>p::after{content:"\\201D"}
.quote cite{display:block;margin-top:22px;font-style:normal}
.quote .figs{grid-template-columns:1fr}
.view{list-style:none;padding:0;counter-reset:v;display:grid;grid-template-columns:repeat(3,1fr);gap:0 clamp(20px,3.4vw,44px)}
.view li{counter-increment:v;border-top:1px solid var(--steel);padding:18px 0 8px;font-size:16px;line-height:1.6}
.view li::before{content:counter(v);display:block;font-family:'Geist Mono',monospace;font-size:12px;color:var(--steel);margin-bottom:10px}
.view strong{font-weight:400;display:block;margin-bottom:8px;font-size:17px;line-height:1.35}
.sd{font-size:clamp(17px,1.8vw,20px);color:var(--onblack);margin-top:6px}
.btn{display:inline-block;border:1px solid #fff;color:#fff;background:transparent;padding:16px 32px;font-family:'Geist Mono',monospace;font-size:12px;letter-spacing:.18em;text-transform:uppercase;text-decoration:none;margin:8px 0 28px}
.btn:hover{background:#fff;color:var(--black)}
.cta h2{font-size:clamp(32px,4.6vw,56px);font-weight:500;letter-spacing:-.025em}
.cta .copy p{color:var(--onblack)}
.contacts{display:flex;flex-wrap:wrap;gap:12px 40px;margin-bottom:6px}
.contacts a{text-decoration:none;font-size:16px}
.contacts .lab{margin-bottom:4px;font-size:10px}
.sources{padding:44px 0;background:#fff;font-size:13px;line-height:1.65;color:var(--char)}
.sources h2{font-size:11px;font-family:'Geist Mono',monospace;letter-spacing:.14em;text-transform:uppercase;font-weight:400;color:var(--steel);margin:0 0 12px}
.sources ul{padding-left:1.2em;margin:0 0 24px}
.sources p{margin:0 0 .9em;max-width:100ch}
.sources a{word-break:break-word}
.co{border-top:1px solid var(--steel);margin-top:24px;padding-top:16px;font-size:12px}
footer{background:var(--black);color:rgba(255,255,255,.6);padding:32px 0 40px}
footer .row{display:flex;flex-wrap:wrap;gap:12px 28px;font-family:'Geist Mono',monospace;font-size:11px;letter-spacing:.14em;text-transform:uppercase}
footer a{text-decoration:none}footer a:hover{color:#fff}
.hero{padding:clamp(40px,6vw,76px) 0 clamp(36px,5vw,64px)}
.intro{padding:clamp(28px,4vw,48px) 0}
.introrow{display:flex;align-items:center;justify-content:space-between;gap:24px 48px;flex-wrap:wrap}
.intro p.lead{max-width:52ch}
.dl{margin-top:0;border:1px solid var(--black);padding:14px 26px;text-decoration:none;letter-spacing:.16em}
.dl:hover{background:var(--black);color:#fff}
picture{display:block}
.home{display:inline-block;margin-bottom:28px;font-family:'Geist Mono',monospace;font-size:11px;letter-spacing:.14em;text-transform:uppercase;text-decoration:none;color:var(--onblack);padding:6px 0;border-bottom:1px solid rgba(255,255,255,.35)}
.home:hover{color:#fff;border-bottom-color:#fff}
footer a:hover{text-decoration:underline;text-underline-offset:5px}
.city{border-top:4px solid var(--black)}
.photo-two{grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);align-items:stretch}
.photo-two .ph{height:100%;min-height:320px}
.photo-two .ph picture,.photo-two .ph img{height:100%}
.photo-two .ph img{object-fit:cover}
.case-two{grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr)}
.tall img{width:100%;aspect-ratio:4/5;object-fit:cover}
.result{grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);align-items:center}
header.top nav a.navcta{border:1px solid rgba(255,255,255,.5);padding:9px 16px;color:#fff}
header.top nav a.navcta:hover{background:#fff;color:var(--black)}
header.top nav a.on{color:#fff;box-shadow:0 1px 0 0 #fff}
header.top nav a.navcta.on{background:#fff;color:var(--black);box-shadow:none}
@media (max-width:1000px){.figs.row{grid-template-columns:1fr 1fr}}
@media (max-width:860px){.two,.photo-two,.case-two,.result{grid-template-columns:1fr}.view{grid-template-columns:1fr}.photo-two .ph{height:auto;min-height:0}.photo-two .ph picture,.photo-two .ph img{height:auto}.tall{max-width:440px}.dl{margin-top:4px}}
@media (max-width:640px){.figs,.figs.row{grid-template-columns:1fr 1fr}.quote .figs{grid-template-columns:1fr}.num{font-size:32px}.fig p{font-size:14px}.mapbox{position:static;max-width:none}.mapfig .cap,.osm{position:static;display:block;margin:0}.osm{padding:8px 14px}}
@media (max-width:520px){header.top nav a{font-size:10px;letter-spacing:.1em}body{font-size:16px}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

def build():
    h = []
    add = h.append
    add("""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<link rel="stylesheet" href="/fonts/fonts.css">
<link rel="preload" href="/fonts/geist-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<title>London. Dubai. Beyond. Market Notes, December 2026 | Kofman + Partners</title>
<meta name="description" content="Our December 2026 notes on prime property in London and Dubai: the latest market data, two recent client mandates and what it means if you are considering your next move.">
<link rel="canonical" href="%(site)s%(slug)s">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Kofman + Partners">
<meta property="og:title" content="London. Dubai. Beyond. Market Notes, December 2026 | Kofman + Partners">
<meta property="og:description" content="Our December 2026 notes on prime property in London and Dubai: the latest market data, two recent client mandates and what it means if you are considering your next move.">
<meta property="og:url" content="%(site)s%(slug)s">
<meta property="og:image" content="%(site)s%(a)sog-market-notes-december-2026.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0A0A0A">
<!-- datePublished below is the preview date: update it on go-live -->
<script type="application/ld+json">{"@context":"https://schema.org","@type":"Article","headline":"London. Dubai. Beyond. Market Notes, December 2026","datePublished":"2026-12-09","author":{"@type":"Organization","name":"Kofman + Partners"},"publisher":{"@type":"Organization","name":"Kofman + Partners","logo":{"@type":"ImageObject","url":"%(site)s/assets/logo-kofman-partners.png"}},"image":"%(site)s%(a)sog-market-notes-december-2026.jpg","mainEntityOfPage":"%(site)s%(slug)s"}</script>
<style>%(css)s</style>
<script src="/analytics.js" defer></script>
</head>
<body>
<header class="top"><div class="in">
  <a href="/" aria-label="Kofman + Partners, home"><img src="%(a)slogo_white_noLondon.png" alt="Kofman + Partners" width="1188" height="57"></a>
  <nav aria-label="Article sections"><a href="#london">London</a><a href="#dubai">Dubai</a><a href="#our-view">Our view</a><a class="navcta" href="#contact">Contact</a></nav>
</div></header>
<main>
""" % dict(site=SITE, slug=SLUG, a=A, css=CSS))
    # 5.1 hero
    add('<section class="dark hero"><div class="wrap"><a class="home" href="/">← Back to home page</a><span class="lab">DECEMBER 2026 · MARKET NOTES</span><h1>London. Dubai. Beyond.</h1><p class="stand">What we\'re seeing in London and Dubai this winter</p></div></section>')
    # 5.2 intro
    add('<section class="intro"><div class="wrap introrow"><!-- COPY: pending approval --><p class="lead">Welcome to our first market notes: a short note on what we\'re seeing across London and Dubai, and what it means if you\'re considering your next move.</p>'
        '<!-- TODO: replace href="#" with the final approved PDF --><a class="dl" href="#" data-event="pdf_download" data-analytics="market_notes_pdf">Download the PDF</a></div></section>')
    # 5.3 London market (text left, image right)
    add('<section id="london" class="city"><div class="wrap"><div class="two photo-two"><div><span class="lab">LONDON</span><h2>Quieter overall, competitive at the top</h2><div class="copy">'
        '<p>Prime central London prices are down 2.1% in the year to October (Knight Frank).</p>'
        '<p>The very top of the market tells a different story. Savills recorded 93 sales above £5 million in Q3 2026. Transactions fell 12% year on year, but total spend fell by only 3%. Homes above £10 million now account for 62% of spending in the £5m+ market, the highest share in seven years.</p></div>'
        + thismeans("Below the top tier, buyers have room to negotiate. At the very top, the best homes still move quickly, and many of the strongest opportunities never reach the open market.") + '</div>'
        + photo(P("ph_london_living_room", LONDON_LIV, "Bright living room with tall windows and views across central London", sizes="(max-width:860px) 100vw, 600px")) + '</div></div></section>')
    # 5.4 London figures (heading left, 2x2 right)
    add('<section style="padding-top:0"><div class="wrap"><span class="lab">LONDON · £5M+ MARKET · Q3 2026</span><h2>Fewer sales, but spending held up</h2><div class="figs row">'
        + fig("−12%", "Transactions above £5m, year on year") + fig("−3%", "Total spend above £5m, year on year")
        + fig("62%", "of £5m+ spending is on homes above £10m, the highest share in seven years") + fig("−2.1%", "Prime central London prices, year to October")
        + '</div><span class="src">SOURCES: SAVILLS, KNIGHT FRANK</span></div></section>')
    # 5.5 London case study
    add('<section style="padding-top:0"><div class="wrap"><div class="two case-two"><div><span class="lab">FROM OUR DESK · LONDON</span><h2>Marylebone. A family home found off-market</h2><div class="copy">'
        '<p>A family had spent almost two years searching for a London home with other agents, without success. They wanted a new three-bedroom apartment of around 100 sq m in Marylebone.</p>'
        '<p>We found it through our own network: a fully renovated apartment on the Hyde Park side of Marylebone that was never listed publicly. The family were the first to view it, while works were still under way.</p>'
        '<p>We negotiated the finish to the family\'s own specification, including parquet and colours, and secured air conditioning, for which freeholder consent may be required, depending on the lease and building requirements. We ran the legal process in parallel with the renovation, so contracts were exchanged on the day the home was ready, within the family\'s budget.</p></div></div>'
        '<figure class="tall">' + P("photo_marylebone", MARY, "Renovated apartment with herringbone parquet flooring and tall windows", sizes="(max-width:860px) 90vw, 440px") + '<figcaption class="cap">THE APARTMENT, ON COMPLETION</figcaption></figure></div></div></section>')
    # 5.6 London map
    add(mapfig("london", "Marylebone, London", "Three bedrooms, around 100 sq m. Never listed publicly.", "Street map of central London showing Marylebone, Mayfair, Knightsbridge, Belgravia and Kensington"))
    # 5.7 testimonial
    add('<section class="dark quote"><div class="wrap"><div class="two"><blockquote><p>The final result was beyond our expectations in terms of what we purchased. We are extremely happy to have been associated with Kofman + Partners.</p>'
        '<cite class="lab">— PRIVATE CLIENT, MARYLEBONE</cite></blockquote><div class="figs">' + fig("~2 years", "searching with other agents") + fig("Off-market", "found through our own network") + '</div></div></div></section>')
    # 5.8 London view
    add('<section id="our-view"><div class="wrap"><span class="lab">LONDON · OUR VIEW FOR 2027</span><h2>What this means for you</h2>' + view_list([
        ("If you are considering a property purchase.", "London may offer attractive opportunities for buyers with a long-term perspective. Buyers are still active at the very top of the market, and a quieter market can offer more choice and a stronger negotiating position."),
        ("If you are thinking of renting or relocating.", "We would start with Marylebone, Mayfair, Knightsbridge, Belgravia and Kensington."),
        ("The asking price is a starting point.", "Below the top tier, buyers may have room to negotiate, and the price on the listing can sometimes come down.")]) + '</div></section>')
    # 5.9 Dubai market
    add('<section id="dubai" class="city"><div class="wrap"><div class="two photo-two"><div><span class="lab">DUBAI</span><h2>Entering its next phase</h2><div class="copy"><p>Savills reported around 34,500 residential transactions worth AED 70.8 billion in Q3, with prime apartment prices up 4.0% year on year and villas and townhouses up 3.6%. At the ultra-prime end, Knight Frank recorded 86 sales above US$10 million, down from 131 in the previous quarter. October data from Property Finder points to a recovery in monthly activity.</p></div>'
        + thismeans("A more measured market rewards preparation. Motivated sellers and well-structured offers are creating real opportunities for buyers who know exactly what they want.") + '</div>'
        + photo(P("ph_dubai_bedroom", DXB_BED, "Bedroom with floor-to-ceiling windows and a view of the Dubai skyline", sizes="(max-width:860px) 100vw, 600px")) + '</div></div></section>')
    # 5.10 Dubai figures
    add('<section style="padding-top:0"><div class="wrap"><span class="lab">DUBAI · Q3 2026</span><h2>Prices rising, the very top cooling</h2><div class="figs row">'
        + fig("+4.0%", "Prime apartment prices, year on year") + fig("+3.6%", "Villas and townhouses, year on year")
        + fig("86", "Sales above US$10m in Q3, down from 131 in the previous quarter") + fig("~34,500", "Residential transactions, worth AED 70.8 billion")
        + '</div><span class="src">SOURCES: SAVILLS, KNIGHT FRANK</span></div></section>')
    # 5.11 Dubai case study (text left, two photos right)
    add('<!-- TODO: Trakheesi / Madmoun if required -->')
    add('<section style="padding-top:0"><div class="wrap"><div class="two"><div><span class="lab">FROM OUR DESK · DUBAI</span><h2 style="margin-bottom:8px">Peninsula, Business Bay</h2><p class="sd" style="color:var(--char);margin:0 0 22px">The right home, below asking</p><div class="copy">'
        '<p>A client buying a home for his family knew exactly what he wanted: a three-bedroom residence with canal views at Peninsula, Business Bay, at or below market price. His own agents had not found it.</p>'
        '<p>We sent the first option within a week. After six weeks of negotiation, we secured it at 15% below the asking price and below its original launch price.</p>'
        '<p>The deal also needed careful structuring. The client was buying with a mortgage that needed time for approval, while the seller had to move quickly. We structured the deal so both timelines held through to completion.</p>'
        '<p>As of November 2026, a comparable property in the same development was advertised at approximately 40% above our client\'s original purchase price. This represents an asking price, not a completed sale, independent valuation or realised investment return.</p></div></div>'
        '<div class="stack"><figure>' + P("pen_interior_1", PEN1, "Spacious marble-floored living area with sliding glass doors opening onto canal views", sizes="(max-width:860px) 100vw, 600px") + '</figure>'
        '<figure>' + P("pen_interior_2", PEN2, "Open-plan interior with glass walls overlooking the canal in Business Bay", sizes="(max-width:860px) 100vw, 600px") + '<figcaption class="cap">PENINSULA, BUSINESS BAY · CANAL VIEWS</figcaption></figure></div></div></div></section>')
    # 5.12 Dubai map
    add(mapfig("dubai", "Peninsula, Business Bay", "Three bedrooms with canal views. 15% below asking.", "Street map of central Dubai showing Downtown, Business Bay, DIFC and Al Wasl"))
    # 5.13 result
    add('<section class="dark"><div class="wrap"><div class="two result"><figure class="ph" style="background:none">' + P("pen_exterior", PENX, "Exterior of a modern waterfront residential building in Business Bay", sizes="(max-width:860px) 100vw, 600px") + '</figure>'
        '<div><span class="lab">THE RESULT</span><div class="num" style="margin-top:16px;font-size:clamp(88px,12vw,160px);line-height:.9">15%</div><p style="margin-top:14px;font-size:clamp(17px,1.8vw,21px);max-width:28ch;color:var(--onblack)">below the asking price, and below the original launch price</p></div></div></div></section>')
    # 5.14 Dubai view
    add('<section id="our-view-dubai"><div class="wrap"><span class="lab">DUBAI · OUR VIEW FOR 2027</span><h2>What this means for you</h2>' + view_list([
        ("If you are considering a property purchase.", "Dubai continues to present opportunities for buyers, depending on their individual objectives. Recent market data indicates continued transaction activity and growth in selected segments. With the ultra-prime end cooling, buyers may have more time to choose and more room to agree terms."),
        ("If you are thinking of renting or relocating.", "We would start with Downtown, Business Bay, DIFC and the canal-front residences around them."),
        ("The asking price is a starting point.", "Where sellers are motivated, the price on the listing may be open to negotiation. Our client at Peninsula purchased 15% below the asking price.")]) + '</div></section>')
    # 5.15 CTA (heading + button left, copy right)
    add('<section class="dark cta" id="contact"><div class="wrap"><div class="two"><div><span class="lab">A CONVERSATION WORTH HAVING</span><h2>Tell us what you have in mind</h2>'
        '<a class="btn" href="%s" data-analytics="market_notes_write_to_us">Write to us</a>'
        '<div class="contacts"><div><span class="lab">LONDON</span><a href="mailto:office@kofmanpartners.com">office@kofmanpartners.com</a></div><div><span class="lab">DUBAI</span><a href="mailto:dxb@kofmanpartners.com">dxb@kofmanpartners.com</a></div></div></div>'
        '<div class="copy">'
        '<p>We work well beyond London and Dubai, helping clients find the right property solution wherever they need it. If you are deciding where to place capital, write to us for an individual consultation. We will review your requirements and discuss suitable property opportunities based on your individual objectives.</p>'
        '<p>Many of our best opportunities come through relationships, local knowledge and knowing who to speak to, not only through listings.</p>'
        '<p>If you\'re considering a purchase, sale or investment in London or Dubai in 2027, or simply want a second opinion, write to us with a line about what you have in mind. One of our advisors will come back to you personally.</p>'
        '<p><a href="%s" data-analytics="market_notes_off_market">Write to us with "off-market"</a> and we\'ll share what we\'re currently able to show privately in London and Dubai.</p></div>'
        '</div></div></section>' % (MAIL, MAIL_PS))
    # 5.16 sources
    add('<section class="sources"><div class="wrap"><h2>Sources</h2><ul>'
        '<li>Knight Frank, Prime London Sales Index, data to October 2026</li>'
        '<li>Savills, London £5m+ Market Q3 2026 Analysis, November 2026: <a href="https://www.savills.co.uk/research_articles/229130/396027-0" target="_blank" rel="noopener">https://www.savills.co.uk/research_articles/229130/396027-0</a></li>'
        '<li>Knight Frank, Global Super-Prime Intelligence, Q3 2026 Edition: <a href="https://www.knightfrank.co.uk/site-assets/research/report-pdfs/global-super-prime-intelligence/gspi_2026_q3-1.pdf" target="_blank" rel="noopener">https://www.knightfrank.co.uk/site-assets/research/report-pdfs/global-super-prime-intelligence/gspi_2026_q3-1.pdf</a></li>'
        '<li>Savills, Dubai Residential Market Report Q3 2026: <a href="https://www.savills.co.uk/research_articles/229130/395342-0" target="_blank" rel="noopener">https://www.savills.co.uk/research_articles/229130/395342-0</a></li>'
        '<li>Property Finder, market data, October 2026</li></ul>'
        '<h2>Important information</h2>'
        '<p>Market information is for general information only and does not constitute financial, investment, legal or tax advice. Figures relate to specific reporting periods and market segments. Past price movements are not a guide to future performance. Client details have been anonymised and shared with permission.</p>'
        '<p>Kofman + Partners provides real estate agency and consultancy services in relation to direct property transactions. Kofman + Partners is not authorised by the Financial Conduct Authority to provide regulated investment advice or other regulated financial services. References to "investment" or "investment property" relate to direct real estate only. Clients should obtain independent financial, tax and legal advice from appropriately qualified and, where applicable, authorised advisers.</p>'
        '<p>Property values and rental income may rise or fall. Individual transaction outcomes are not necessarily representative of future results. All market information is subject to change.</p>'
        '<div class="co"><p>Kofman + Partners Limited · Registered in England and Wales, Company No. 10560257 · Registered office: 590 Green Lanes, London N13 5RY · Trading address: 12 Hay Hill, London W1J 8NR</p>'
        '<p>K P D Real Estate Brokerage L.L.C · RERA ORN 34639 · Business Bay, Dubai</p></div></div></section>')
    add('<script>(function(){var ids=["london","our-view","dubai","our-view-dubai","contact"],map={"our-view-dubai":"our-view"},links={},t=0;document.querySelectorAll("header.top nav a").forEach(function(a){links[a.getAttribute("href").slice(1)]=a});function upd(){t=0;var cur=null,line=window.innerHeight*.4;ids.forEach(function(i){var el=document.getElementById(i);if(el&&el.getBoundingClientRect().top<=line)cur=map[i]||i});Object.keys(links).forEach(function(k){links[k].classList.toggle("on",k===cur)})}window.addEventListener("scroll",function(){if(!t)t=requestAnimationFrame(upd)},{passive:true});upd()})();</script>')
    add('</main><footer><div class="wrap"><div class="row"><a href="/">← Back to home page</a><span>©2026 Kofman + Partners Limited</span><a href="https://www.instagram.com/kofmanpartners" target="_blank" rel="noopener">Instagram</a><a href="https://uk.linkedin.com/company/kofmanpartners" target="_blank" rel="noopener">LinkedIn</a><a href="#" data-cookie-settings>Cookies</a><a href="%s" target="_blank" rel="noopener">Privacy</a><a href="/legal">Legal</a></div></div></footer></body></html>\n' % PRIVACY)
    out = os.path.join(ROOT, "insights", "market-notes-december-2026")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write("\n".join(h))
    print("written", os.path.join(out, "index.html"))

if __name__ == "__main__":
    build()
