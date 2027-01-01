"""Builds index.html from template.html and data/tracker.json.
The output depends only on those two files, so the build check can compare exactly."""
import json, subprocess, sys
if subprocess.run([sys.executable, "scripts/check_data.py"]).returncode != 0:
    sys.exit("Build stopped: fix the problems listed above, then run python3 build.py again.")
data = json.load(open("data/tracker.json", encoding="utf-8"))
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
tpl = open("template.html", encoding="utf-8").read()
assert tpl.count("{{DATA}}") == 1, "template.html must contain {{DATA}} exactly once"
open("index.html", "w", encoding="utf-8").write(tpl.replace("{{DATA}}", blob))
print("built index.html")

# rows.html: every record as plain HTML, for full-text search (Pagefind) and for reading without JavaScript. Search results open the
# record on the main page (#r-<id>), the same way the EU tracker's search works.
import html as _h
def _safe_url(u):
    u = str(u or "").strip()
    return u if u.startswith("https://") and not any(c in u for c in '"<>\\ \t\r\n') else "#"
cn = {c["code"]: c["name"] for c in data["countries"]}
rows = sorted(data["records"], key=lambda r: r["date"], reverse=True)
arts = "".join(
    f'<article><h2 id="r-{_h.escape(str(r["id"]), quote=True)}">{_h.escape(r["title"])}</h2><p class="m">{_h.escape(", ".join(cn.get(c, c) for c in r["countries"]))} · {_h.escape(str(r["date"]))} · {_h.escape(str(r["status"]).replace("_", " "))}</p>'
    f'<p>{_h.escape(r["summary"])}</p>' + (f'<p>Official response: {_h.escape(r["response"])}</p>' if r.get("response") else "") +
    f'<p class="m">Source: <a href="{_h.escape(_safe_url(r["source"]["url"]), quote=True)}">{_h.escape(r["source"]["publisher"])}</a>. Issued by {_h.escape(r["body"])}.</p></article>'
    for r in rows)
open("rows.html", "w", encoding="utf-8").write(f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>All records: {_h.escape(data["meta"]["title"])}</title><meta name="description" content="Every record in the MENAT AI Governance Tracker as plain text: laws, strategies, institutions and incidents across 20 jurisdictions, with sources."><link rel="canonical" href="https://aibenar.dev/MENAT-AI-Governance-Tracker/rows.html">
<style>body{{font:1rem/1.6 system-ui,sans-serif;max-width:46rem;margin:2rem auto;padding:0 1rem;color:#24151a}}.m{{color:#5f4a50;font-size:.9rem}}article{{border-bottom:1px solid #e8dadc;padding:.5rem 0}}a{{color:#8a1f33}}</style></head>
<body><p><a href="./">Back to the tracker</a></p><main data-pagefind-body><h1>All records: {_h.escape(data["meta"]["title"])}</h1>{arts}</main></body></html>
""")
print(f"built rows.html ({len(rows)} records)")
import shutil as _sh, subprocess as _sp
if _sh.which("npx"):
    r = _sp.run(["npx", "-y", "pagefind@1.3.0", "--site", ".", "--glob", "rows.html"], capture_output=True, text=True)
    print("search index (Pagefind):", "rebuilt" if r.returncode == 0 else "FAILED: " + r.stderr[-300:])
else:
    print("search index (Pagefind): not rebuilt, as npx (Node.js) is not installed. Run: npx -y pagefind@1.3.0 --site . --glob rows.html")
