# Article format spec (for writers)

Each article is one file: `/mnt/project-files/affiliate-site/content/articles/<slug>.html`.
`/mnt/project-files` is a network mount: write the file once, then re-read it ~10 s later to confirm. Never search the whole folder.

## File structure

```
<!--meta
{"title": "...", "description": "150-160 chars, includes keyword", "date": "2026-12-02", "category": "Buying guide|Comparison|Review|How-to", "keyword": "...", "read_minutes": 12, "order": N}
-->
<p class="lead">Intro paragraph...</p>
... body HTML ...
```
Do NOT include <html>, <head>, <h1>, byline or disclosure box: the build adds them. Body starts with h2-level sections.

## Allowed components (CSS exists for these)

- `<p class="lead">` opening paragraph.
- Quick answer box: `<div class="verdict"><h2>Quick verdict</h2><p>...</p></div>`
- Comparison table: `<div class="table-wrap"><table class="compare"><thead>...</thead><tbody>...</tbody></table></div>`
- Product box:
```
<div class="product">
  <div class="product-head"><h3>1. Transistor</h3><span class="badge">Best overall</span></div>
  <p class="price">From about $19/month &middot; 14-day free trial</p>
  <p>...</p>
  <div class="pros-cons"><div class="pros"><h4>Pros</h4><ul><li>..</li></ul></div><div class="cons"><h4>Cons</h4><ul><li>..</li></ul></div></div>
  <p><a class="btn-aff" href="/go/transistor/">Try Transistor free &rarr;</a></p>
</div>
```
- Tip/note: `<div class="callout"><p>...</p></div>`
- FAQ: `<section class="faq"><h2>FAQ</h2><h3>Question?</h3><p>Answer</p>...</section>`
- Internal links to sibling articles: `<a href="/<slug>/">...</a>`.

## Affiliate links

ONLY via `/go/<slug>/` with these slugs: transistor, captivate, castmagic, opusclip, riverside, castos, libsyn, auphonic, alitu, descript, buzzsprout, fireflies. Any other product gets a plain external link to its official site (no /go/). Use 3-6 affiliate CTAs per article, naturally placed.

## Site articles (slugs, for internal links)

1. best-ai-tools-for-podcasters (Buying guide)
2. transistor-vs-captivate (Comparison)
3. castmagic-review (Review)
4. riverside-vs-descript (Comparison)
5. best-podcast-hosting-for-video-podcasts (Buying guide)
6. turn-podcast-into-short-clips-with-ai (How-to)
7. auphonic-vs-adobe-podcast-enhance (Comparison)
8. best-private-podcast-hosting (Buying guide)
9. castmagic-alternatives (Buying guide)
10. castos-vs-transistor (Comparison)
11. descript-alternatives (Buying guide)
12. opusclip-review (Review)
13. alitu-review (Review)
14. best-ai-show-notes-generator (Buying guide)

## Honesty rules (important: FTC + Google helpful-content)

- We have NOT personally tested these tools. Never invent hands-on experiences, test numbers, screenshots, quotes, or "we recorded 50 episodes". Write as an expert research-based guide: "based on the vendor's documentation and pricing page", "users on Reddit/G2 commonly report…" (only if broadly known), "in practice this means…".
- Prices: "from about $X/month as of December 2026", tell readers to confirm on the pricing page. Use facts from research/affiliate-programs.md; you may web-check vendor sites (WebFetch/WebSearch) to add accurate detail. Don't invent features.
- Give genuine cons and say who should NOT buy each tool. Mention good non-affiliate alternatives where honest (e.g. Adobe Podcast, Spotify for Creators free hosting).
- No fake ratings/stars, no fake review schema.

## Quality bar

- 1,800-2,800 words, US English, plain and specific, written for independent podcasters (solo creators, small businesses).
- Structure: lead, quick verdict, comparison table, detailed sections, "who should pick what", FAQ (4-6 Qs), conclusion with CTA.
- Target keyword in title, description, lead, one h2. Use h2/h3 headings that match real searches.
- Valid HTML; escape & as &amp;.
