import os
import sys

import pandas as pd
import seraplot as sp

BASE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(BASE, "results")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, "report")
os.makedirs(OUT, exist_ok=True)
PREFIX = sys.argv[2] if len(sys.argv) > 2 else "interactive"

df = pd.read_csv(os.path.join(RESULTS, "interactive_100k.csv"))
med = df.groupby("tool")[["load_ms", "fcp_ms", "heap_after_mb", "zoom_interaction_ms", "pan_interaction_ms"]].median()
tools = ["seraplot", "plotly"]

timing_chart = sp.bar(
    "Real-browser timing, 100k-point interactive scatter (median of 30 trials, lower is better)",
    labels=["Full page load", "First contentful paint", "Zoom (5 wheel steps)", "Pan (drag)"],
    series=[
        [med.loc["seraplot", c] for c in ["load_ms", "fcp_ms", "zoom_interaction_ms", "pan_interaction_ms"]],
        [med.loc["plotly", c] for c in ["load_ms", "fcp_ms", "zoom_interaction_ms", "pan_interaction_ms"]],
    ],
    series_names=tools,
    y_label="milliseconds",
    variant="grouped",
).legend_position("left").no_select().no_background().group("sera_interactive_benchmark")
timing_chart.save(os.path.join(OUT, f"{PREFIX}-timing.html"))

mem_chart = sp.bar(
    "Chrome JS heap after load + interaction, 100k-point scatter (median of 30 trials)",
    labels=tools,
    values=[med.loc[t, "heap_after_mb"] for t in tools],
    y_label="MB",
).no_select().no_background().group("sera_interactive_benchmark")
mem_chart.save(os.path.join(OUT, f"{PREFIX}-memory.html"))

print(med)
print()
print("ratios (plotly / seraplot):")
print(med.loc["plotly"] / med.loc["seraplot"])
