# Deploy (pick one, ~5 minutes)

## A. Cloudflare Pages, drag and drop (fastest, free, no git)
1. Sign in at https://dash.cloudflare.com (free account).
2. Workers & Pages -> Create -> Pages -> "Upload assets".
3. Project name: `podtoollab` -> upload the contents of `podtoollab-site.zip` (unzipped `dist` folder).
4. Site is live at https://podtoollab.pages.dev . Later: Custom domains -> add your domain.

## B. Cloudflare Pages via CLI (from this folder)
    python3 build.py && npx wrangler pages deploy dist --project-name podtoollab

## C. GitHub Pages
1. Create a PUBLIC repo `podtoollab`, push this folder (not dist/).
2. Settings -> Pages -> Source: "GitHub Actions". The workflow in .github/workflows builds and deploys on every push.

## After deploy
- Put the real URL into `site.json` ("url"), rebuild, redeploy (canonical tags + sitemap use it).
- Add the site to Google Search Console and Bing Webmaster Tools, submit /sitemap.xml.
- When an affiliate program approves you, paste your link into `affiliates.json`, rebuild, redeploy. All /go/<name>/ buttons update at once.

## Custom domain (GitHub Pages)
Available .com names checked 2026-12-02 (RDAP): podtoollab.com, podtoolslab.com, aipodtools.com, podtoolreview.com, podkitlab.com.
1. Buy the domain (Cloudflare Registrar ~ $10.5/yr at cost, or Porkbun ~ $11/yr).
2. DNS records at the registrar:
   - A  @  185.199.108.153
   - A  @  185.199.109.153
   - A  @  185.199.110.153
   - A  @  185.199.111.153
   - CNAME  www  matveimrnn-sys.github.io
   (On Cloudflare set these to "DNS only", grey cloud, until GitHub issues the HTTPS certificate.)
3. Add `static/CNAME` containing the domain, set "url" in site.json to https://<domain>, rebuild, push.
4. Repo Settings -> Pages -> Custom domain = <domain>, tick "Enforce HTTPS" when available.
