# Privacy

This page explains what the MENAT AI Governance and Safety Tracker records about its readers. Short version: as little as possible, and nothing about any individual. It follows the same approach as the ASEAN and EU trackers.

## What the page itself collects

Nothing. The tracker sets no cookies, runs no fingerprinting, and stores nothing about you on any server of its own. The only thing kept in your browser is your own theme choice, and it never leaves your device:

- **Theme choice** (`localStorage` key `metrk-theme`): whether you picked dark or light mode, stored as `dark` or `light`, so the choice survives a reload. Clearing the site's data in your browser removes it. It is not a cookie, and it does not identify you.

The page stores nothing else in your browser: no session storage, no cookies, and no record of which records you read.

## Visitor counting (GoatCounter)

The live page counts visits with [GoatCounter](https://www.goatcounter.com/), a privacy-friendly analytics service, on the same account as the ASEAN and EU trackers. It uses no cookies. The counting script is loaded from `gc.zgo.at`, and counts are sent to `suhaimizs.goatcounter.com` — those are the two GoatCounter addresses your browser contacts, and the only data-receiving domains besides the host.

What is counted, in aggregate only:

- Page visits, and which tab was opened (sent as an event such as `me-tab-compare`)
- The site that sent the visitor (the referrer, sent once per visit)
- Visitor country, and broad browser, system and screen-size details, as GoatCounter reports them in aggregate

What is never collected or shown:

- No individual visitors. The Visitors tab shows live totals only (visits and tabs opened, for the last 30 days and all time), fetched from GoatCounter's public counter. No individual is ever shown.
- No IP addresses stored by GoatCounter (it hashes and discards them, according to its privacy policy), no device or browser fingerprints, no names or accounts.

Do Not Track and Global Privacy Control are respected: if your browser sends either signal (`navigator.doNotTrack` or `window.doNotTrack` set to `1`, or `navigator.globalPrivacyControl` true), the page does not load the counting script, sends nothing, and does not fetch the live totals — the Visitors tab tells you so instead. Nothing is counted or fetched when the page is opened from a local file. Ad blockers and privacy browsers hide a share of visits, so the published numbers are a floor, not an exact count.

## Third parties involved in loading this page

Only two, and no other third-party script, font, tracker or advertisement is loaded:

- **GitHub Pages (hosting).** The page is served from GitHub Pages. When you load it, GitHub receives the request, as any web host does — including your IP address, which GitHub may keep in its server logs under its own privacy statement. The tracker itself does not receive or store that.
- **GoatCounter (visitor counting).** The counting script is loaded from `gc.zgo.at`, and counts are sent to `suhaimizs.goatcounter.com`. Those are the only other hosts your browser contacts to load or use this page. The live visitor counts on the Visitors tab are fetched from the same GoatCounter address.

Everything else on the page is served from this site, including the Pagefind search index, which runs entirely in your browser. Links out — to source pages and to AI Benar Advisory — send nothing anywhere until you click them; the destination site then applies its own privacy policy.

## Security headers

The page sets Content-Security-Policy and Referrer-Policy through `<meta>` tags, limiting which scripts can run and how much of the page address is shared with other sites. The CSP needs `'unsafe-inline'` because the page's own JavaScript and CSS are inline, so it is a partial mitigation; `'wasm-unsafe-eval'` is allowed so the Pagefind search index can run. GitHub Pages does not let a site set its own HTTP response headers, so `X-Content-Type-Options` and `X-Frame-Options` (and the CSP `frame-ancestors` rule, which also needs a header) are not set — and Permissions-Policy has no `<meta>` equivalent at all (browsers ignore a Permissions-Policy `<meta>` tag), so it cannot be set either while the site is hosted on GitHub Pages. If the site moves to a host that allows response headers, those should be set server-side.

## Corrections and contact

If something on the tracker is wrong, or you have a question about the data, open an issue at https://github.com/suhaimizainalshah/MENAT-AI-Governance-Tracker/issues, with a link to the source.

## Data in the tracker

The tracker records public AI laws, strategies, institutions, computing projects and incidents with official responses, each with a source link. It contains no personal data beyond the names of public officials and office-holders named in the official sources. Summaries are paraphrases written for this project; source material remains under its own copyright.

The data is licensed CC BY 4.0 (see DATA-LICENSE.md); the code is MIT (see LICENSE).
