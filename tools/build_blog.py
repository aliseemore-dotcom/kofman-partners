#!/usr/bin/env python3
"""Builds the Blog from blog-src/*.md into blog/index.html and blog/<slug>/index.html.

Article file: blog-src/<slug>.md
---
title: Article title
date: 2026-12-08
description: One or two sentences for search results and the list.
image: /assets/blog/cover.jpg      (optional, cover for the list and the article)
---
Body in Markdown: ## headings, paragraphs, **bold**, *italic*, [links](url),
![alt](/assets/blog/pic.jpg), - lists, > quotes.

Run from anywhere:  python3 tools/build_blog.py
Then run tools/build_commercial_routes.py to refresh sitemap.xml.
"""
import glob, html, os, re, shutil
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "blog-src")
OUT = os.path.join(ROOT, "blog")
SITE = "https://www.kofmanpartners.com"
PRIVACY = "https://docs.google.com/document/d/1BRCly03-Nmy5Nzy9uDkluf4FHnZ8pyvGmogx1WRqUkw/preview"

def esc(s): return html.escape(s, quote=True)

def inline(t):
    t = esc(t)
    t = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", r'<img src="\2" alt="\1" loading="lazy">', t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: '<a href="%s"%s>%s</a>' % (
        m.group(2), ' target="_blank" rel="noopener"' if m.group(2).startswith("http") else "", m.group(1)), t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", t)
    return t

def render(md):
    out, para, items, kind = [], [], [], None
    def flush():
        nonlocal para, items, kind
        if para: out.append("<p>%s</p>" % inline(" ".join(para))); para = []
        if items: out.append("<%s>%s</%s>" % (kind, "".join("<li>%s</li>" % inline(i) for i in items), kind)); items, kind = [], None
    for line in md.split("\n"):
        s = line.strip()
        if not s: flush(); continue
        m = re.match(r"^(#{2,3})\s+(.*)", s)
        if m: flush(); n = len(m.group(1)); out.append("<h%d>%s</h%d>" % (n, inline(m.group(2)), n)); continue
        if re.match(r"^!\[[^\]]*\]\([^)\s]+\)$", s): flush(); out.append("<figure>%s</figure>" % inline(s)); continue
        if s.startswith(">"): flush(); out.append("<blockquote>%s</blockquote>" % inline(s.lstrip("> "))); continue
        m = re.match(r"^([-*]|\d+\.)\s+(.*)", s)
        if m:
            k = "ol" if m.group(1)[0].isdigit() else "ul"
            if items and k != kind: flush()
            kind = k; items.append(m.group(2)); continue
        if items: flush()
        para.append(s)
    flush()
    return "\n".join(out)

def load():
    posts = []
    for f in sorted(glob.glob(os.path.join(SRC, "*.md"))):
        raw = open(f, encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
        if not m: raise SystemExit("Missing front matter in " + f)
        meta = dict(l.split(":", 1) for l in m.group(1).split("\n") if ":" in l)
        meta = {k.strip(): v.strip() for k, v in meta.items()}
        for k in ("title", "date", "description"):
            if not meta.get(k): raise SystemExit("%s: '%s' is required" % (os.path.basename(f), k))
        meta["slug"] = os.path.splitext(os.path.basename(f))[0]
        meta["body"] = render(m.group(2).strip())
        d = date.fromisoformat(meta["date"]); meta["d"] = d
        meta["pretty"] = "%d %s %d" % (d.day, d.strftime("%B"), d.year)
        posts.append(meta)
    return sorted(posts, key=lambda p: p["d"], reverse=True)

def urls():
    p = load()
    return (["/blog"] + ["/blog/" + x["slug"] for x in p]) if p else []

CSS = """
html,body{margin:0;padding:0;background:#0C0B0A;color:#FFFDFA;font-family:Geist,sans-serif;font-weight:300}
a{color:#FFFDFA}
header{position:sticky;top:0;z-index:30;background:rgba(10,10,10,.92);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);border-bottom:1px solid rgba(255,255,255,.12)}
.bar{max-width:1320px;margin:0 auto;padding:18px 32px;display:flex;align-items:center;justify-content:space-between;gap:24px;box-sizing:border-box}
.bar img{display:block;width:220px;height:auto}
nav{display:flex;align-items:center;gap:30px}
nav a{font-size:11px;letter-spacing:.14em;text-transform:uppercase;text-decoration:none;white-space:nowrap;color:rgba(255,255,255,.6)}
nav a:hover,nav a[aria-current]{color:#fff}
main{max-width:1320px;margin:0 auto;padding:clamp(48px,9vh,110px) 32px 90px;box-sizing:border-box}
.eyebrow{font-size:10px;letter-spacing:.3em;text-transform:uppercase;color:rgba(255,255,255,.55);font-weight:500}
h1{font-weight:300;font-size:clamp(28px,4.2vw,52px);line-height:1.12;letter-spacing:-.015em;margin:18px 0 0;text-wrap:balance}
.lead{color:rgba(255,255,255,.62);font-size:15px;line-height:1.7;max-width:56ch;margin:20px 0 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));gap:clamp(20px,2.4vw,36px);margin-top:clamp(36px,6vh,64px)}
.card{display:flex;flex-direction:column;text-decoration:none;color:#FFFDFA;border-top:1px solid rgba(255,255,255,.16);padding-top:22px}
.card img{width:100%;aspect-ratio:3/2;object-fit:cover;display:block;margin-bottom:22px}
.card h2{font-weight:300;font-size:22px;line-height:1.25;letter-spacing:-.01em;margin:10px 0 12px;text-wrap:balance}
.card p{margin:0;color:rgba(255,255,255,.62);font-size:14px;line-height:1.65}
.card:hover h2{text-decoration:underline;text-underline-offset:5px;text-decoration-thickness:1px}
.date{font-family:'Geist Mono',ui-monospace,monospace;font-size:11px;letter-spacing:.08em;color:rgba(255,255,255,.5)}
article{max-width:720px;margin:0 auto}
article .cover{width:100%;height:auto;display:block;margin:40px 0 8px}
.body{font-size:17px;line-height:1.8;color:rgba(255,253,250,.86);margin-top:36px}
.body h2{font-weight:300;font-size:clamp(22px,2.6vw,28px);line-height:1.25;margin:2.2em 0 .6em;letter-spacing:-.01em}
.body h3{font-weight:400;font-size:18px;margin:1.8em 0 .5em}
.body p{margin:0 0 1.3em}
.body img{max-width:100%;height:auto;display:block}
.body figure{margin:2em 0}
.body blockquote{margin:2em 0;padding:4px 0 4px 22px;border-left:1px solid rgba(255,255,255,.4);color:#FFFDFA;font-size:19px;line-height:1.6}
.body ul,.body ol{padding-left:1.3em;margin:0 0 1.3em}
.body li{margin:.4em 0}
.back{display:inline-block;margin-top:56px;font-size:10px;letter-spacing:.26em;text-transform:uppercase;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.42);padding-bottom:7px}
.cta{margin-top:64px;padding-top:32px;border-top:1px solid rgba(255,255,255,.16);font-size:14px;color:rgba(255,255,255,.62);line-height:1.7}
footer{border-top:1px solid rgba(255,255,255,.12);padding:46px 32px 56px}
.foot{max-width:1320px;margin:0 auto;display:flex;justify-content:space-between;gap:16px 24px;flex-wrap:wrap;color:rgba(255,255,255,.45);font-size:11px;letter-spacing:.18em;text-transform:uppercase}
.foot a{color:rgba(255,255,255,.45);text-decoration:none}.foot a:hover{color:#fff}
@media (max-width:900px){.bar{padding:10px 20px}nav{gap:18px}nav .opt{display:none}}
@media (max-width:520px){.bar img{width:150px}nav{gap:14px}main{padding-left:20px;padding-right:20px}footer{padding-left:20px;padding-right:20px}}
@media (max-width:700px){.foot{flex-direction:column;align-items:flex-start;gap:14px}}
html{scroll-padding-top:70px}
"""

def page(title, desc, path, body, og_image=None, article=None):
    img = og_image or "/assets/logo-kofman-partners.png"
    ld = ""
    if article:
        ld = '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Article","headline":%s,"datePublished":"%s","description":%s,"image":"%s","author":{"@type":"Organization","name":"Kofman + Partners"},"publisher":{"@type":"Organization","name":"Kofman + Partners","logo":{"@type":"ImageObject","url":"%s/assets/logo-kofman-partners.png"}},"mainEntityOfPage":"%s%s"}</script>' % (
            __import__("json").dumps(article["title"]), article["date"], __import__("json").dumps(article["description"]), SITE + img, SITE, SITE, path)
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="/fonts/fonts.css">
<link rel="preload" href="/fonts/geist-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<title>%(t)s</title>
<meta name="description" content="%(d)s">
<link rel="canonical" href="%(site)s%(p)s">
<meta property="og:type" content="%(og)s">
<meta property="og:site_name" content="Kofman + Partners">
<meta property="og:title" content="%(t)s">
<meta property="og:description" content="%(d)s">
<meta property="og:url" content="%(site)s%(p)s">
<meta property="og:image" content="%(site)s%(img)s">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0A0A0A">
%(ld)s
<style>%(css)s</style>
<script src="/analytics.js" defer></script>
</head>
<body>
<header><div class="bar">
  <a href="/" style="line-height:0"><img src="/assets/logo-wordmark.png" alt="Kofman + Partners" width="550" height="40"></a>
  <nav>
    <a class="opt" href="/residential">Residential</a>
    <a class="opt" href="/lettings">Lettings</a>
    <a class="opt" href="/how-we-work">How we work</a>
    <a class="opt" href="/commercial/">Commercial</a>
    <a href="/blog" aria-current="page">Blog</a>
  </nav>
</div></header>
<main>
%(body)s
</main>
<footer><div class="foot">
  <span>©2026 Kofman + Partners Limited</span>
  <span>London · Dubai · Zurich</span>
  <a href="https://www.instagram.com/kofmanpartners" target="_blank" rel="noopener">Instagram</a>
  <a href="https://uk.linkedin.com/company/kofmanpartners" target="_blank" rel="noopener">LinkedIn</a>
  <a href="#" data-cookie-settings>Cookies</a>
  <a href="%(priv)s" target="_blank" rel="noopener">Privacy</a>
  <a href="/legal">Legal</a>
</div></footer>
</body>
</html>
""" % dict(t=esc(title), d=esc(desc), site=SITE, p=path, img=img, og="article" if article else "website", ld=ld, css=CSS, body=body, priv=PRIVACY)

def main():
    posts = load()
    shutil.rmtree(OUT, ignore_errors=True)
    if not posts:
        print("No articles in blog-src/ — blog not generated."); return
    cards = "".join(
        '<a class="card" href="/blog/%s">%s<span class="date">%s</span><h2>%s</h2><p>%s</p></a>' % (
            p["slug"], ('<img src="%s" alt="" loading="lazy">' % esc(p["image"])) if p.get("image") else "",
            p["pretty"], esc(p["title"]), esc(p["description"])) for p in posts)
    idx = '<span class="eyebrow">Blog</span><h1>Insights</h1><p class="lead">Notes on prime property, from the Kofman + Partners team.</p><div class="grid">%s</div>' % cards
    os.makedirs(OUT)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(
        page("Blog — Kofman + Partners", "Notes on prime property in London, Dubai and across Europe, from the Kofman + Partners team.", "/blog", idx))
    for p in posts:
        cover = '<img class="cover" src="%s" alt="">' % esc(p["image"]) if p.get("image") else ""
        body = ('<article><span class="eyebrow">Blog</span><h1>%s</h1><p style="margin:18px 0 0"><span class="date">%s</span></p>%s<div class="body">%s</div>'
                '<div class="cta">To discuss this with an adviser, email <a href="mailto:office@kofmanpartners.com">office@kofmanpartners.com</a> or call <a href="tel:+447563724825" style="text-decoration:none">+44 7563 724825</a>.</div>'
                '<a class="back" href="/blog">All articles</a> <a class="back" href="/" style="margin-left:24px">Back to home page</a></article>') % (esc(p["title"]), p["pretty"], cover, p["body"])
        d = os.path.join(OUT, p["slug"]); os.makedirs(d)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(
            page(p["title"] + " — Kofman + Partners", p["description"], "/blog/" + p["slug"], body, p.get("image"), p))
    print("%d article(s) built" % len(posts))

if __name__ == "__main__":
    main()
