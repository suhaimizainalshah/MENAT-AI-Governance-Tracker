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
