"""Checks data/tracker.json before every build. Run: python3 scripts/check_data.py"""
import json, re, sys
d = json.load(open("data/tracker.json", encoding="utf-8"))
errors = []
STATUS = {"in_force","decided","draft","proposed","drafting","announced","reported"}
FORCE = {"binding","guidance","policy","institution","licence","commercial","incident"}
TYPES = {"policy","compute","case"}
codes = {c["code"] for c in d["countries"]}
ids = set()
for r in d["records"]:
    rid = r.get("id", "?")
    if rid in ids: errors.append(f"{rid}: duplicate id")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", str(rid)): errors.append(f"{rid}: id must be letters, digits, hyphens or underscores")
    ids.add(rid)
    for f in ("type","countries","date","title","summary","status","force","body","themes","source"):
        if not r.get(f): errors.append(f"{rid}: missing {f}")
    if r.get("type") not in TYPES: errors.append(f"{rid}: unknown type {r.get('type')}")
    if r.get("status") not in STATUS: errors.append(f"{rid}: unknown status {r.get('status')}")
    if r.get("force") not in FORCE: errors.append(f"{rid}: unknown force {r.get('force')}")
    if not re.fullmatch(r"\d{4}(-\d{2}(-\d{2})?)?", r.get("date","")): errors.append(f"{rid}: date must be YYYY, YYYY-MM or YYYY-MM-DD")
    for c in r.get("countries", []):
        if c not in codes: errors.append(f"{rid}: unknown country {c}")
    if r.get("type") == "case" and not r.get("response"): errors.append(f"{rid}: incidents need an official response")
    for s in [r.get("source", {})] + r.get("also", []):
        if not str(s.get("url","")).startswith("https://") or any(c in str(s.get("url","")) for c in '"<>\\ \t\r\n'): errors.append(f"{rid}: source links must be plain https:// URLs with no spaces or quotes")
        if s.get("tier") not in ("primary","secondary"): errors.append(f"{rid}: source tier must be primary or secondary")
    for f in ("title","summary","response","note"):
        if "'" in r.get(f, "") : errors.append(f"{rid}: use a typographic apostrophe (’) in {f}")
for c, row in d["compare"]["cells"].items():
    for k, v in row.items():
        if v["ref"] and v["ref"] not in ids: errors.append(f"compare {c}/{k}: no record {v['ref']}")
m = d.get("meta", {})
if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(m.get("verified", ""))):
    errors.append("meta.verified must be the date of the last full check, YYYY-MM-DD")
if "updated" in m and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(m.get("updated", ""))):
    errors.append("meta.updated must be the date records were last updated, YYYY-MM-DD")
if not isinstance(m.get("update_every_days"), int) or not (1 <= m["update_every_days"] <= 120):
    errors.append("meta.update_every_days must be a whole number of days, 1 to 120 (7 = weekly, 30 = monthly)")
if errors:
    print("\n".join(errors)); sys.exit(1)
print(f"data OK: {len(d['records'])} records, {len(codes)} jurisdictions")
