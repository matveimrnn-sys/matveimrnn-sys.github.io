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
