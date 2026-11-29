# Real-browser interactive benchmark

A chart that builds fast is not the same thing as a chart that *feels* fast once a
real person opens it. This scenario, proposed directly by an external review of
the earlier benchmarks, measures what happens after the file is generated:
opening it in a real, visible Chromium instance (Playwright-driven, not headless
HTML parsing) and timing what the browser itself reports.

## Scenario

- 100,000-point scatter chart, identical random data (`seed=42`), generated once
  per tool (`gen_charts.py`).
- SeraPlot: `sp.scatter(...)` (canvas + typed-array renderer for big data).
- Plotly: `go.Scattergl(...)` (WebGL renderer -- the fair counterpart for this
  point count; plain SVG `Scatter` would not be representative).
- Matplotlib is excluded from the interactive comparison below, for a concrete
  reason, not an oversight: its native output is a static PNG. There is no
  zoom, no pan, nothing for a browser to interact with -- the metrics this test
  measures do not exist for it. Reporting a number anyway would be exactly the
  kind of apples-to-oranges comparison this whole benchmark effort has been
  correcting. `gen_charts.py` still times and sizes the Matplotlib PNG for the
  record.

## What's measured (`measure.py`, one fresh Chromium launch per trial)

- `load_ms` -- wall-clock time from navigation start to the browser's `load` event.
- `fcp_ms` -- First Contentful Paint, read directly from the Performance API
  (`performance.getEntriesByType('paint')`), not inferred.
- `heap_before_mb` / `heap_after_mb` -- JS heap size via the Chrome DevTools
  Protocol (`Performance.getMetrics`), before and after the interaction below.
- `zoom_interaction_ms` -- wall-clock time for 5 synthetic wheel-zoom steps
  centered on the chart, settled to the next animation frame.
- `pan_interaction_ms` -- wall-clock time for a synthetic click-drag pan,
  settled to the next animation frame.

30 trials per tool, run directly on the host (not inside a resource-constrained
Docker container like the other scenarios in `tools/benchmarks/`) -- the point
of this test is the real, local, interactive experience, which a throttled
container would misrepresent.

## Results (median of 30 trials each)

| Metric | SeraPlot | Plotly | Ratio (Plotly / SeraPlot) |
|---|---:|---:|---:|
| Full page load | 554 ms | 953 ms | 1.72x slower |
| First contentful paint | 560 ms | 964 ms | 1.72x slower |
| JS heap after load+interaction | 1.85 MB | 25.6 MB | 13.8x more |
| Zoom (5 wheel steps) | 176 ms | 181 ms | ~tied |
| Pan (drag) | 217 ms | 433 ms | 2.0x slower |

Zoom is a genuine tie -- both renderers keep up with the input at this point
count, and that's reported as-is rather than rounded into a win. Pan and the
page-weight metrics (load, paint, memory) show a real, repeatable gap.

## Reproducing

```
python gen_charts.py            # writes html/seraplot_100k.html, plotly_100k.html, matplotlib_100k.png
python orchestrator.py 30       # runs 30 trials/tool, writes results/interactive_100k.csv
python analyze_interactive.py   # prints the medians/ratios, writes report/*.html
```
