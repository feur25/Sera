import csv
import json
import os
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable
HTML = sys.argv[2] if len(sys.argv) > 2 else os.path.join(BASE, "html")
RESULTS = sys.argv[3] if len(sys.argv) > 3 else os.path.join(BASE, "results")
MEASURE = os.path.join(BASE, "measure.py")

TRIALS = int(sys.argv[1]) if len(sys.argv) > 1 else 10

TARGETS = {
    "seraplot": os.path.join(HTML, "seraplot_100k.html"),
    "plotly": os.path.join(HTML, "plotly_100k.html"),
}

os.makedirs(RESULTS, exist_ok=True)
out_path = os.path.join(RESULTS, "interactive_100k.csv")

rows = []
for tool, path in TARGETS.items():
    for trial in range(TRIALS):
        proc = subprocess.run([PY, MEASURE, tool, path, str(trial), RESULTS], capture_output=True, text=True, timeout=60)
        if proc.returncode != 0:
            print(f"FAIL {tool} trial {trial}: {proc.stderr[-500:]}")
            continue
        row = json.loads(proc.stdout.strip().splitlines()[-1])
        rows.append(row)
        print(tool, trial, "ok")

fieldnames = ["tool", "trial", "load_ms", "fcp_ms", "heap_before_mb", "heap_after_mb", "zoom_interaction_ms", "pan_interaction_ms", "chart_found"]
with open(out_path, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fieldnames)
    w.writeheader()
    w.writerows(rows)

print("wrote", out_path, "rows:", len(rows))
