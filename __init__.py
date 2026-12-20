import math
import streamlit as st
import seraplot as sp
from constants import PALETTE, ARCH_COLORS, COMPLEX_C
from data import csv_rows, aa, model_colors


@st.cache_data
def build_scatter_quality():
    rows   = csv_rows("viz_v3_05_parallel_coordinates_models.csv")
    x      = [float(r["mean_quality_score"]) for r in rows]
    y      = [math.log10(float(r["mean_emissions_gco2e"]) + 0.001) for r in rows]
    labels = [aa(r["model_family"]) for r in rows]
    groups = [aa(r["architecture"]) for r in rows]
    sp.bind_colors(ARCH_COLORS)
    chart = sp.scatter(
        "Frontiere de Pareto — Qualite vs log(Emissions)",
        x=x, y=y, labels=labels, groups=groups,
        x_label="Score qualite /100", y_label="log10 gCO2e / inference",
        width=630, height=480, bg_color="#ffffff", palette=PALETTE,
    ).glow(COMPLEX_C)
    sp.clear_color_bindings()
    return chart


@st.cache_data
def build_radar3d():
    rows = csv_rows("viz_v3_05_parallel_coordinates_models.csv")
    selected = [r for r in rows if aa(r["model_family"]) in [
        "Chat 8B", "Chat 72B", "MoE 160B", "Texte eco 2B", "Vision 12B"
    ]][:5] or rows[:5]

    def norm(vals):
        mn, mx = min(vals), max(vals)
        return [round((v - mn) / (mx - mn) * 100, 1) if mx > mn else 50.0 for v in vals]

    raw = [
        [float(r["mean_quality_score"]) for r in selected],
        [float(r["mean_energy_kwh"]) for r in selected],
        [float(r["mean_water_liters"]) for r in selected],
        [float(r["mean_emissions_gco2e"]) for r in selected],
        [float(r["mean_cost_usd"]) for r in selected],
    ]
    inv    = [norm(raw[0])] + [[100 - v for v in norm(s)] for s in raw[1:]]
    series = [[inv[ai][mi] for ai in range(5)] for mi in range(len(selected))]
    names  = [aa(r["model_family"]) for r in selected]
    sp.bind_colors(model_colors())
    chart = (
        sp.radar3d(
            "Efficacite globale (100 = meilleur de classe)",
            axes=["Qualite", "Energie", "Eau", "Emissions", "Cout"],
            series=series, series_names=names,
            width=680, height=640, bg_color="#ffffff",
            ring_gap=1.0, fill_opacity=0.28, palette=PALETTE,
        )
        .show_labels("left")
    )
    sp.clear_color_bindings()
    return chart
