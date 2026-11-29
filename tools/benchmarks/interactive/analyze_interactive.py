import os

import pandas as pd
import seraplot as sp

BASE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(BASE, "results")
OUT = os.path.join(BASE, "report")
os.makedirs(OUT, exist_ok=True)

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
).legend_position("left").no_select().no_background()
timing_chart.save(os.path.join(OUT, "interactive_timing.html"))

mem_chart = sp.bar(
    "Chrome JS heap after load + interaction, 100k-point scatter (median of 30 trials)",
    labels=tools,
    values=[med.loc[t, "heap_after_mb"] for t in tools],
    y_label="MB",
).no_select().no_background()
mem_chart.save(os.path.join(OUT, "interactive_memory.html"))

print(med)
print()
print("ratios (plotly / seraplot):")
print(med.loc["plotly"] / med.loc["seraplot"])
