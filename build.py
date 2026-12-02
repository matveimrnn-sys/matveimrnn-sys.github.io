#!/usr/bin/env python3
"""Static site builder for the affiliate review site.

Usage:  python3 build.py            -> writes the site into ./dist
Content:
  content/articles/*.html  article body with a <!--meta {json} --> header
  content/pages/*.html     static pages (about, disclosure, privacy, contact)
  affiliates.json          slug -> affiliate URL (used for /go/<slug>/ redirects)
  site.json                site name, base URL, etc.
"""
import html, json, re, shutil, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
SITE = json.loads((ROOT / "site.json").read_text())
AFF = {k: v for k, v in json.loads((ROOT / "affiliates.json").read_text()).items() if not k.startswith("_")}

META_RE = re.compile(r"^\s*<!--meta\s*(\{.*?\})\s*-->", re.S)


def load(path):
    raw = path.read_text()
    m = META_RE.match(raw)
    if not m:
        sys.exit(f"missing <!--meta {{...}} --> header in {path}")
    meta = json.loads(m.group(1))
    meta["body"] = raw[m.end():].strip()
    meta["slug"] = path.stem
    return meta


DISCLOSURE_BOX = (
    '<aside class="disclosure"><strong>Disclosure:</strong> Some links on this page are affiliate links. '
    'If you buy through them we may earn a commission at no extra cost to you. '
    'It never changes our verdicts. <a href="/affiliate-disclosure/">How we make money</a>.</aside>'
)


def layout(title, description, body, path, *, article=None, jsonld=None):
    canonical = SITE["url"].rstrip("/") + path
    full_title = title if title == SITE["name"] else f"{title} | {SITE['name']}"
    ld = ""
    if jsonld:
        ld = f'<script type="application/ld+json">{json.dumps(jsonld)}</script>'
    og_type = "article" if article else "website"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="{html.escape(SITE['name'])}">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="/style.css">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{ld}
</head>
<body>
<header class="site-header"><div class="wrap">
<a class="logo" href="/"><span class="logo-mark">&#9679;</span> {html.escape(SITE['name'])}</a>
<nav><a href="/#reviews">Reviews</a><a href="/#comparisons">Comparisons</a><a href="/#guides">Guides</a><a href="/about/">About</a></nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer class="site-footer"><div class="wrap">
<p><strong>{html.escape(SITE['name'])}</strong> &middot; {html.escape(SITE['tagline'])}</p>
<p>Reader-supported: when you buy through links on our site, we may earn an affiliate commission. <a href="/affiliate-disclosure/">Affiliate disclosure</a> &middot; <a href="/how-we-test/">How we research</a> &middot; <a href="/privacy/">Privacy</a> &middot; <a href="/contact/">Contact</a></p>
<p class="small">&copy; {SITE['year']} {html.escape(SITE['name'])}. Prices and features change often; check the vendor's site before you buy.</p>
</div></footer>
</body>
</html>
"""


def write(path, content):
    out = DIST / path.lstrip("/")
    if path.endswith("/"):
        out = out / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content)


def fmt_date(d):
    return date.fromisoformat(d).strftime("%B %-d, %Y")


def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    for f in (ROOT / "static").iterdir():
        shutil.copy(f, DIST / f.name)

    articles = sorted((load(p) for p in (ROOT / "content/articles").glob("*.html")),
                      key=lambda a: (a.get("order", 99), a["title"]))
    urls = ["/"]

    # check that every /go/ link has an affiliate entry
    for a in articles:
        for slug in re.findall(r'href="/go/([a-z0-9-]+)/"', a["body"]):
            if slug not in AFF:
                sys.exit(f"{a['slug']}: unknown affiliate slug '{slug}' (add it to affiliates.json)")

    for a in articles:
        path = f"/{a['slug']}/"
        urls.append(path)
        body = re.sub(r'<a ([^>]*?)href="/go/', r'<a \1rel="sponsored nofollow noopener" target="_blank" href="/go/', a["body"])
        updated = a.get("updated", a["date"])
        head = f"""<article class="post">
<p class="crumbs"><a href="/">Home</a> &rsaquo; {html.escape(a['category'])}</p>
<h1>{html.escape(a['title'])}</h1>
<p class="byline">By {html.escape(SITE['author'])} &middot; Updated {fmt_date(updated)} &middot; {a.get('read_minutes', 10)} min read</p>
{DISCLOSURE_BOX}
"""
        others = [o for o in articles if o is not a][:4]
        related = "".join(f'<li><a href="/{o["slug"]}/">{html.escape(o["title"])}</a></li>' for o in others)
        tail = f'<section class="related"><h2>Keep reading</h2><ul>{related}</ul></section></article>'
        jsonld = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"],
                  "description": a["description"], "datePublished": a["date"], "dateModified": updated,
                  "author": {"@type": "Organization", "name": SITE["name"]},
                  "publisher": {"@type": "Organization", "name": SITE["name"]},
                  "mainEntityOfPage": SITE["url"].rstrip("/") + path}
        write(path, layout(a["title"], a["description"], head + body + tail, path, article=True, jsonld=jsonld))

    # static pages
    for p in (ROOT / "content/pages").glob("*.html"):
        pg = load(p)
        path = f"/{pg['slug']}/"
        urls.append(path)
        write(path, layout(pg["title"], pg["description"], f'<article class="post page"><h1>{html.escape(pg["title"])}</h1>{pg["body"]}</article>', path))

    # homepage
    def cards(cat):
        items = [a for a in articles if a["category"] == cat]
        return "".join(
            f'<a class="card" href="/{a["slug"]}/"><span class="tag">{html.escape(a["category"])}</span>'
            f'<h3>{html.escape(a["title"])}</h3><p>{html.escape(a["description"])}</p></a>' for a in items)

    home = f"""<section class="hero">
<h1>Find the right AI tools for your podcast</h1>
<p>{html.escape(SITE['name'])} compares podcast hosting, AI editing, audio cleanup and clip tools on what matters to independent shows: price, output quality, and how much time they really save. We don't take payment for rankings.</p>
<p><a class="btn" href="/best-ai-tools-for-podcasters/">See our top picks</a> <a class="btn ghost" href="/how-we-test/">How we research</a></p>
</section>
<section id="guides"><h2>Buying guides</h2><div class="grid">{cards('Buying guide')}{cards('How-to')}</div></section>
<section id="comparisons"><h2>Head-to-head comparisons</h2><div class="grid">{cards('Comparison')}</div></section>
<section id="reviews"><h2>In-depth reviews</h2><div class="grid">{cards('Review')}</div></section>
<section class="stack"><h2>The podcast workflow, step by step</h2>
<ol class="steps"><li><strong>Record</strong> remote interviews in studio quality (Riverside).</li>
<li><strong>Clean up</strong> audio automatically (Auphonic, Descript Studio Sound).</li>
<li><strong>Edit</strong> by editing the transcript (Descript, Alitu).</li>
<li><strong>Repurpose</strong> into show notes, posts and clips (Castmagic, OpusClip).</li>
<li><strong>Host &amp; distribute</strong> everywhere (Transistor, Captivate, Castos).</li></ol></section>
"""
    write("/", layout(SITE["name"], SITE["tagline"] + ". Independent comparisons of podcast hosting, AI editing and repurposing tools.", home, "/",
                      jsonld={"@context": "https://schema.org", "@type": "WebSite", "name": SITE["name"], "url": SITE["url"]}))

    # affiliate redirects
    for slug, info in AFF.items():
        url = html.escape(info["url"])
        write(f"/go/{slug}/", f'<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow">'
              f'<meta http-equiv="refresh" content="0;url={url}"><link rel="canonical" href="{url}"><title>Redirecting to {html.escape(info["name"])}</title></head>'
              f'<body><p>Redirecting to <a href="{url}" rel="sponsored nofollow">{html.escape(info["name"])}</a>…</p>'
              f'<script>location.replace({json.dumps(info["url"])})</script></body></html>')

    # 404, robots, sitemap
    write("/404.html", layout("Page not found", "Page not found", '<article class="post page"><h1>Page not found</h1><p><a href="/">Back to the homepage</a></p></article>', "/404.html"))
    base = SITE["url"].rstrip("/")
    (DIST / "robots.txt").write_text(f"User-agent: *\nDisallow: /go/\nSitemap: {base}/sitemap.xml\n")
    today = date.today().isoformat()
    sm = "".join(f"<url><loc>{base}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)
    (DIST / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    (DIST / ".nojekyll").write_text("")
    print(f"built {len(articles)} articles, {len(urls)} pages -> {DIST}")


if __name__ == "__main__":
    build()
