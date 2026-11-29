import os
import random
import sys
import time

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, "html")
os.makedirs(OUT, exist_ok=True)

N = 100_000
random.seed(42)
x = [random.uniform(0, 1000) for _ in range(N)]
y = [random.uniform(0, 1000) for _ in range(N)]

results = {}

t0 = time.perf_counter()
import seraplot as sp
chart = sp.scatter("100k point interactive scatter", x=x, y=y)
chart.save(os.path.join(OUT, "seraplot_100k.html"))
results["seraplot_build_ms"] = (time.perf_counter() - t0) * 1000
results["seraplot_bytes"] = os.path.getsize(os.path.join(OUT, "seraplot_100k.html"))

t0 = time.perf_counter()
import plotly.graph_objects as go
fig = go.Figure(data=[go.Scattergl(x=x, y=y, mode="markers", marker=dict(size=4))])
fig.update_layout(title="100k point interactive scatter", template="plotly_white")
fig.write_html(os.path.join(OUT, "plotly_100k.html"), include_plotlyjs=True)
results["plotly_build_ms"] = (time.perf_counter() - t0) * 1000
results["plotly_bytes"] = os.path.getsize(os.path.join(OUT, "plotly_100k.html"))

t0 = time.perf_counter()
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(10, 7), dpi=120)
ax.scatter(x, y, s=4)
ax.set_title("100k point scatter (static, no interactivity)")
fig.savefig(os.path.join(OUT, "matplotlib_100k.png"))
plt.close(fig)
results["matplotlib_build_ms"] = (time.perf_counter() - t0) * 1000
results["matplotlib_bytes"] = os.path.getsize(os.path.join(OUT, "matplotlib_100k.png"))

print(results)
