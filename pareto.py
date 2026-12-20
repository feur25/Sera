import streamlit as st
import seraplot as sp
from constants import PALETTE, DANGER, MODERATE, END_LIFE
from data import csv_rows, aa, model_colors

_PRIORITY_HEX = {
    "Gain rapide":             0x059669,
    "Projet structurant":      0xF97316,
    "Optimisation secondaire": 0xD97706,
    "A challenger":            0xE11D48,
}


@st.cache_data
def build_bubble_levers():
    rows   = csv_rows("viz_v3_07_lever_compass.csv")
    labels = [aa(r["lever_name"])[:28] for r in rows]
    x      = [float(r["mean_effort_score"]) for r in rows]
    y      = [float(r["mean_impact_avoided_pct"]) for r in rows]
    sizes  = [float(r["bubble_size"]) * 2 for r in rows]

    seen_labels = []
    lever_palette = []
    for r in rows:
        lbl = aa(r["lever_name"])[:28]
        if lbl not in seen_labels:
            seen_labels.append(lbl)
            lever_palette.append(_PRIORITY_HEX.get(aa(r["priority_class"]), PALETTE[0]))
    lever_palette += list(PALETTE)

    chart = sp.bubble(
        "Leviers — Impact evite vs Effort requis",
        x=x, y=y, sizes=sizes, labels=labels,
        categories=labels,
        variant="categorical",
        x_label="Effort requis (0-100)", y_label="Impact CO2 evite (%)",
        width=1100, height=500, bg_color="#ffffff", palette=lever_palette,
        gridlines=True,
    ).nice_x_axis().no_legend().draw_tool(color="#ef4444").caption(
        aa("Vert = Gain rapide · Orange = Projet structurant · Ambre = Optimisation secondaire · Rouge = A challenger")
    )

    return chart


@st.cache_data
def build_hbar():
    rows = csv_rows("viz_v3_05_parallel_coordinates_models.csv")
    rows.sort(key=lambda r: float(r["mean_emissions_gco2e"]), reverse=True)
    labels = [aa(r["model_family"]) for r in rows]
    values = [round(float(r["mean_emissions_gco2e"]), 1) for r in rows]

    sp.bind_colors(model_colors())
    chart = sp.barh(
        "Emissions / inference · gCO2e",
        labels=labels, values=values,
        width=630, height=480, bg_color="#ffffff", palette=PALETTE,
    ).hide_grid().segment_bars().no_select().highlight(0, color=DANGER).highlight(len(rows) - 1, color=END_LIFE)

    image_xl_idx = next(
        (i for i, lbl in enumerate(labels) if "image" in lbl.lower() and "xl" in lbl.lower()),
        None,
    )
    n       = len(rows)
    max_val = float(values[0])
    chart   = chart.nice_x_axis(1000)
    if image_xl_idx is not None:
        img_val = float(values[image_xl_idx])
        x_line  = img_val / max_val
        y_top   = 1.0
        y_bot   = 1.0 - (image_xl_idx + 1.0) / n
        chart = (
            chart
            .highlight(image_xl_idx, MODERATE)
            .glow(MODERATE)
            .pulse(1.8, index=[image_xl_idx], color=MODERATE)
            .trace(x_line, y_top, x_line, y_bot,
                   color="#000000cc", width=2, dash="dashed")
        )

    sp.clear_color_bindings()
    return chart
