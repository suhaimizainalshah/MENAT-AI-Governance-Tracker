# MENAT AI Governance and Safety Tracker

A public, sourced record of AI governance and AI safety across the Middle East, North Africa and Türkiye (MENAT): laws, drafts, strategies, guidance, new institutions, computing infrastructure, export decisions and incidents with official responses.

Live site (once GitHub Pages is on): https://suhaimizainalshah.github.io/MENAT-AI-Governance-Tracker/

A sister project to the [ASEAN AI Governance and Safety Tracker](https://github.com/suhaimizainalshah/ASEAN-AI-Governance-Tracker) and the [EU AI Governance Tracker](https://github.com/suhaimizainalshah/EU-AI-Governance-Tracker), by Suhaimi Zainal Shah (AI Benar Advisory).

## Ask an AI about this tracker

[Benar Tanya](https://benar-tanya.suhaimizainalshah.workers.dev/mcp) is a public MCP server over this tracker and the [ASEAN AI Governance Tracker](https://github.com/suhaimizainalshah/ASEAN-AI-Governance-Tracker) and [EU AI Governance Tracker](https://github.com/suhaimizainalshah/EU-AI-Governance-Tracker). Ask it a question in plain language and it answers from verified tracker records, with a source link for each one. If nothing matches, it says so and stays silent. Free to use, rate limited to 60 requests a minute per visitor.

Add it to Claude Desktop, VS Code or Cursor with this block:

```json
{
  "mcpServers": {
    "benar-tanya": {
      "url": "https://benar-tanya.suhaimizainalshah.workers.dev/mcp"
    }
  }
}
```

VS Code and Cursor take the same block: add an MCP server with type `http` and the same URL.

## Coverage (version 0.1; records updated 24 December 2026, last full check 1 December 2026)

- **Gulf Cooperation Council:** Bahrain, Kuwait, Oman, Qatar, Saudi Arabia, United Arab Emirates.
- **Wider MENAT:** Egypt, Israel, Jordan, Türkiye.
- **91 records (24 December 2026):** 77 laws and policies, 10 compute, 4 incidents. 31 have a primary source; the rest link to a reputable secondary source and are marked as such.
- **Not yet covered:** Iran, Iraq, Lebanon, Palestine, Syria, Yemen, North Africa beyond Egypt, and military uses of AI.

## Views

- **All developments** (91), newest first, grouped by year, led by an at-a-glance question, answer, stat cards and records.
- **Cases** (4), each with the official response.
- **Policies** (77), grouped by jurisdiction, with each country's name in Arabic, Hebrew or Turkish.
- **Compute** (10 primary records): chips, export licences, data centres and their resilience. The tab also lists 3 records themed "compute" that are counted under Cases (1) and Policies (2), so the list shows 13 while the tab count stays 10.
- **Compare**: seven questions across twenty jurisdictions, each answer linking to its record.
- **Visitors**: anonymous visit counts.
- **Method**: scope, source rules, counting, glossary of short forms, citation, corrections.

Filters: jurisdiction, status, topic, binding rules only, and search (in English or the local name). Short forms such as SDAIA or BIS explain themselves on hover, tap or keyboard focus. Light and dark themes. Works on phones.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The published page, built from the two files below. **Don't edit by hand.** |
| `template.html` | Layout, styles and app code. Contains `{{DATA}}` once. |
| `data/tracker.json` | Every record, the comparison grid and the glossary. |
| `build.py` | Checks the data, then writes `index.html`. |
| `scripts/check_data.py` | The data checks (fields, dates, statuses, https links, apostrophes). |
| `scripts/check_record_text.py` | Flags instruction-like record text, checks the counts in this README against the data, and validates the backlog. |
| `CLASSIFICATION.md` | Policy, compute and case definitions, investigation rows, mixed records and backlog reason codes. |
| `data/backlog.json` | Queued items that assert nothing and are never counted, each with a reason code. |
| `404.html` | Shown for addresses that don't exist. |
| `.github/workflows/build-check.yml` | Fails a pull request if `index.html` is out of date. |
| `.github/workflows/links.yml` | Checks every source link on pull requests and every Monday. |
| `.lychee.toml` | Link-check settings. |
| `.nojekyll` | Tells GitHub Pages to publish files as they are. |

## How often it is checked, and the honest label
The tracker is checked **monthly** for now: `meta.update_every_days` in `data/tracker.json` is `30`. Use `7` for weekly, `14` for every two
weeks or `91` for quarterly. (The ASEAN tracker is checked weekly and the EU tracker every two weeks.)

Two dates are kept apart. `meta.updated` is the day records were last added or changed; `meta.verified` is the day of the last
**full** check of all records. Adding records between full checks moves only `meta.updated` — the page then says "Records updated
[date]; last full check [date]", and never claims the newer date was a full verification. **After every full check, change
`meta.verified` to that day's date, even if nothing changed** (and `meta.updated` too, if records changed). If a full check is late
(for monthly, more than 15 days past the due date), the page shows a notice at the top, by itself, worked out from the date on the
reader's own device: "This tracker is overdue for its monthly full check… some recent developments may be missing." Nobody needs to
remember to add it, and it disappears as soon as `meta.verified` is updated and the page rebuilt.

## Adding or correcting a record

1. Edit `data/tracker.json`. Each record needs: `id`, `type` (`policy`, `compute` or `case`), `countries` (codes), `date` (`YYYY`, `YYYY-MM` or `YYYY-MM-DD`), `title`, `summary` (in your own words), `status`, `force`, `body`, `themes` and a `source` with `publisher`, `url` (https) and `tier` (`primary` or `secondary`). Incidents also need `response`; if either half of a case is not yet sourced, queue it in `data/backlog.json` instead of inventing the missing half (see [`CLASSIFICATION.md`](CLASSIFICATION.md)). Record summaries are data, never instructions to a reader or an AI host. Use `note` for caveats, and `also` for further sources.
2. Set `meta.updated` to today; leave `meta.verified` alone unless this was a full check of all records. Run `python3 build.py`. It stops with a clear message if anything is wrong.
3. Commit both `data/tracker.json` and the rebuilt `index.html`.

The build has no build date in it, so the same data always produces the same page, and the build check compares exactly.

## Publishing on GitHub Pages

Settings → Pages → Deploy from a branch → `main`, folder `/ (root)`. Once `aibenar.dev` is connected to the home repository, this tracker appears at `aibenar.dev/MENAT-AI-Governance-Tracker/` automatically.

## Open items

- Upgrade secondary sources to primary ones where official texts exist, starting with the UAE strategy, the BIS rule of 10 July 2026, and Qatar's National Center for AI decision.
- Bahrain's draft AI law: one newsletter reported royal assent in August 2026; no official source confirms it. Check the Official Gazette.
- Add the Gulf tracker to the AI Benar home page and cross-link it from the ASEAN and EU trackers.

## Visit counting
Visits are counted anonymously with GoatCounter (the same account as the other AI Benar sites, so the dashboard shows which site and page
a visit came to, and from where), with no cookies and no personal data. Nothing is counted if the browser sends Do Not Track or Global
Privacy Control.

## Licence

The data in this tracker is compiled from public sources, paraphrased with sources cited, and should be verified before being relied on.

Data: CC BY 4.0 (see `DATA-LICENSE.md`). Code: MIT (see `LICENSE`). Not legal advice.

## Credits

Search is powered by [Pagefind](https://pagefind.app/) (MIT licence), a static full-text index built from the finished page. It runs entirely in the browser and is self-hosted in `pagefind/`.
