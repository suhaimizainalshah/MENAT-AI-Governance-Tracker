#!/usr/bin/env python3
"""Build the review pack for a pull request: one readable Markdown file listing every new, changed or
removed record, with its source link, plus the counts before and after.

    python3 scripts/review_pack.py BASE_TRACKER.json HEAD_TRACKER.json --date YYYY-MM-DD --out review/REVIEW-YYYY-MM-DD.md [--decisions DECISIONS.txt] [--title "Monthly update"]

BASE_TRACKER.json and HEAD_TRACKER.json are data/tracker.json from the main branch and from the
pull-request branch (for example: git show main:data/tracker.json > /tmp/base.json;
git show <branch>:data/tracker.json > /tmp/head.json). The pack is committed on the PR branch and
linked from the PR body, so the reviewer reads this file instead of the raw data diff.

--decisions DECISIONS.txt (optional) inserts the judgement calls for this run, one per line, into the
"What needs your decision" section. Without it the section says none were flagged.

Uses only the Python standard library.
"""
import argparse
import hashlib
import json
import re
import sys


def fingerprint(row):
    return hashlib.sha1(json.dumps(row, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()[:10]


def clean(text, n=140):
    t = re.sub(r"\s+", " ", str(text or "")).strip().replace("|", "/")
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"


def describe(r):
    src = (r.get("source") or {}).get("url")
    tier = (r.get("source") or {}).get("tier", "")
    title = (r.get("source") or {}).get("title") or (r.get("source") or {}).get("publisher") or "Source"
    link = f" [{clean(title, 70)}]({src})" if src else " (no source link)"
    countries = ", ".join(r.get("countries", []))
    note = f" Note: {clean(r.get('note'), 120)}" if (r.get("note") or "").strip() else ""
    return (f"**{r.get('id')}** {clean(r.get('title'))} ({countries}, {r.get('date', 'no date')}, "
            f"{r.get('type', '')}, {r.get('status', '')}, {tier}).{link}{note}")


def show_change(old, new):
    o, n = clean(old, 100000), clean(new, 100000)
    if isinstance(old, str) and isinstance(new, str) and (len(o) > 120 or len(n) > 120):
        i = 0
        while i < min(len(o), len(n)) and o[i] == n[i]:
            i += 1
        j = max(o.rfind(" ", 0, i), n.rfind(" ", 0, i))
        cut = j + 1 if j > 40 else 0
        o2 = ("…" + o[cut:]) if cut else o
        n2 = ("…" + n[cut:]) if cut else n
        return f"{o2[:300]!r} → {n2[:300]!r}"
    return f"{clean(old, 200)!r} → {clean(new, 200)!r}"


def field_changes(old, new):
    changes = []
    for key in sorted(set(old) | set(new)):
        if key in ("also",):
            continue
        if old.get(key) != new.get(key):
            changes.append(f"{key}: {show_change(old.get(key), new.get(key))}")
    return changes


def main(argv):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("base", help="data/tracker.json from the main branch")
    p.add_argument("head", help="data/tracker.json from the pull-request branch")
    p.add_argument("--date", required=True, help="date of the update, YYYY-MM-DD")
    p.add_argument("--out", required=True, help="where to write the review pack")
    p.add_argument("--title", default="Monthly update", help="short title for this update")
    p.add_argument("--decisions", help="text file with one judgement call per line")
    args = p.parse_args(argv)

    base = json.load(open(args.base, encoding="utf-8"))
    head = json.load(open(args.head, encoding="utf-8"))
    b_recs = {r["id"]: r for r in base.get("records", []) if "id" in r}
    h_recs = {r["id"]: r for r in head.get("records", []) if "id" in r}
    added = [h_recs[i] for i in sorted(h_recs) if i not in b_recs]
    changed = [(b_recs[i], h_recs[i]) for i in sorted(h_recs)
               if i in b_recs and fingerprint(h_recs[i]) != fingerprint(b_recs[i])]
    removed = [b_recs[i] for i in sorted(b_recs) if i not in h_recs]

    out = [f"# Review pack — {args.date} ({args.title})", "",
           "Read this instead of the raw data diff. For each record, open its source and check the date, "
           "the body and the summary against what the source actually says. Unverified items are reported "
           "to the reviewer rather than stored in a backlog file, so anything you cannot confirm stays out "
           "of the data.",
           "",
           "## Counts",
           "",
           "| What | Before | After | Change |",
           "| --- | ---: | ---: | ---: |"]
    for name, b, h in [("Records", len(b_recs), len(h_recs)),
                       ("Jurisdictions covered", len({c for r in b_recs.values() for c in r.get("countries", [])}),
                        len({c for r in h_recs.values() for c in r.get("countries", [])}))]:
        d = h - b
        out.append(f"| {name} | {b} | {h} | {'+' if d > 0 else ''}{d if d else '—'} |")
    compare_changed = base.get("compare") != head.get("compare")
    glossary_changed = base.get("glossary") != head.get("glossary")
    if compare_changed or glossary_changed:
        out.append("")
        if compare_changed:
            out.append("_The compare table changed in this update._")
        if glossary_changed:
            out.append("_The glossary changed in this update._")
    out.append("")
    out.append("## What needs your decision")
    out.append("")
    if args.decisions:
        for line in open(args.decisions, encoding="utf-8"):
            line = line.strip()
            if line:
                out.append(f"- {line}")
    else:
        out.append("_None flagged by this run. Any judgement calls are in the pull request body._")
    out.append("")

    if added:
        out.append(f"## New records ({len(added)})")
        for r in added:
            out.append(f"- {describe(r)}")
        out.append("")
    if changed:
        out.append(f"## Changed records ({len(changed)})")
        for old, new in changed:
            out.append(f"- {describe(new)}")
            for c in field_changes(old, new):
                out.append(f"  - {c}")
        out.append("")
    if removed:
        out.append(f"## Removed records ({len(removed)}), listed for information")
        for r in removed:
            out.append(f"- {describe(r)}")
        out.append("")
    if not (added or changed or removed):
        out.append("_No records were added or changed, so there is nothing to check._")
        out.append("")

    out.append("## How to review this pack")
    out.append("")
    out.append("1. Read the counts. A big jump should have an obvious cause in the sections below.")
    out.append("2. Spot-check two or three records: open the source link and confirm the date, the body and the summary.")
    out.append("3. Check nothing vanished without a reason: removed records are listed, and the pull request body should say why.")
    out.append("4. Answer the items under \"What needs your decision\", if any, then merge when the checks are green.")
    out.append("")
    out.append("_Generated by `scripts/review_pack.py` from the main branch and the pull-request branch. "
               "It lists only what changed; the full data is in `data/tracker.json`._")
    text = "\n".join(out).rstrip() + "\n"
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {args.out}")


if __name__ == "__main__":
    main(sys.argv[1:])
