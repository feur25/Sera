import csv
import streamlit as st
import seraplot as sp
from collections import defaultdict
from constants import PALETTE, MODERATE, BASE
from data import aa


@st.cache_data
def build_big_data():
    event_sample = []
    step = 5
    with open(BASE + "v3_ai_pipeline_events.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for idx, row in enumerate(reader):
            if idx % step:
                continue
            event_sample.append(row)
            if len(event_sample) >= 30000:
                break

    def fnum(row, key, default=0.0):
        try:
            return float(row.get(key, "") or default)
        except (ValueError, TypeError):
            return default

    scatter_rows = event_sample[::6]
    tokens    = [fnum(r, "input_tokens") + fnum(r, "output_tokens") for r in scatter_rows]
    latencies = [fnum(r, "latency_ms") for r in scatter_rows]
    labels_sc = [aa(r.get("model_family", "")) for r in scatter_rows]
    task_cats = [r.get("task_type", "") for r in scatter_rows]
    if latencies:
        p90 = sorted(latencies)[int(len(latencies) * 0.90)]
        valid = [(t, l, lb, tc) for t, l, lb, tc in zip(tokens, latencies, labels_sc, task_cats) if l <= p90]
        if valid:
            tokens, latencies, labels_sc, task_cats = map(list, zip(*valid))

    n_sc = len(tokens)
    if n_sc >= 2:
        mx = sum(tokens) / n_sc
        my = sum(latencies) / n_sc
        num = sum((t - mx) * (l - my) for t, l in zip(tokens, latencies))
        den = sum((t - mx) ** 2 for t in tokens)
        slope = num / den if den > 1e-9 else 0.0
        intercept = my - slope * mx
        x_lo, x_hi = min(tokens), max(tokens)
        y_lo, y_hi = min(latencies), max(latencies)
        y_rng = y_hi - y_lo if y_hi > y_lo else 1.0
        def _ny(y):
            return max(0.0, min(1.0, (y - y_lo) / y_rng))
        reg_y1 = _ny(slope * x_lo + intercept)
        reg_y2 = _ny(slope * x_hi + intercept)
    else:
        reg_y1, reg_y2 = 0.0, 0.0

    perf_scatter = (
        sp.scatter(
            "Exploration rapide: tokens vs latence",
            x=tokens, y=latencies,
            labels=labels_sc, groups=task_cats,
            variant="categorical",
            width=1160, height=560,
            x_label="tokens entree + sortie", y_label="latence ms",
            bg_color="#ffffff", palette=PALETTE,
        )
        .trace(x1=0.0, y1=reg_y1, x2=1.0, y2=reg_y2, color="#ef4444", width=2.0, dash="dashed")
        .mean()
        .median()
        .outliers()
        .zoom()
        .no_background()
    )

    yearly = defaultdict(lambda: {"emissions": [], "latency": []})
    for row in event_sample:
        key = str(int(fnum(row, "year")))
        yearly[key]["emissions"].append(fnum(row, "total_emissions_gco2e"))
        yearly[key]["latency"].append(fnum(row, "latency_ms"))

    full_years      = [k for k in sorted(yearly) if len(yearly[k]["emissions"]) >= 3000]
    trend_labels    = full_years
    trend_emissions = [sum(yearly[k]["emissions"]) / len(yearly[k]["emissions"]) for k in full_years]
    trend_latency   = [
        sorted(yearly[k]["latency"])[len(yearly[k]["latency"]) // 2]
        for k in full_years
    ]

    trend_chart = (
        sp.build_line_chart(
            "Cout moyen par inference, par annee",
            labels=trend_labels, values=trend_emissions,
            width=1160, height=560,
            y_label="gCO2e moyen / inference", bg_color="#ffffff", palette=PALETTE,
        )
        .fill_between(opacity=0.15)
        .secondary_y(trend_latency, color=MODERATE, label="latence mediane ms")
        .range_slider()
        .zoom()
        .no_background()
        .no_select()
        .caption(aa("Evolution du cout moyen d une inference par annee; latence mediane en surimpression (mediane = robuste aux jobs batch)."))
    )

    # latency_hist = (
    #     sp.build_histogram(
    #         "Distribution des latences echantillon",
    #         values=latencies,
    #         variant="step",
    #         width=800, height=560,
    #         x_label="ms", bg_color="#ffffff", palette=PALETTE,
    #     )
    #     .median(color=END_LIFE)
    #     .mean(color=MODERATE)
    #     .no_background()
    #     .caption(aa("La latence est regardee en distribution pour reperer les queues, pas seulement la moyenne."))
    # )

    return perf_scatter, trend_chart
