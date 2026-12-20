import streamlit as st
import seraplot as sp
from constants import PALETTE, ARCH_COLORS
from data import csv_rows, aa, model_colors

_ARCH_LABEL = {
    "dense":                 "Dense",
    "moe":                   "Mixture Experts",
    "encoder_decoder":       "Encodeur-Decodeur",
    "multimodal":            "Multimodal",
    "diffusion":             "Diffusion",
    "diffusion_transformer": "Diffusion Transfo",
    "encoder":               "Encodeur",
}
_ARCH_COLORS_READABLE = {_ARCH_LABEL.get(k, k): v for k, v in ARCH_COLORS.items()}


@st.cache_data
def build_canvas_flow():
    rows_m = csv_rows("viz_v3_05_parallel_coordinates_models.csv")
    rows_m.sort(key=lambda r: float(r["mean_emissions_gco2e"]))

    em_vals = [float(r["mean_emissions_gco2e"]) for r in rows_m]
    en_vals = [float(r["mean_energy_kwh"])      for r in rows_m]
    q_vals  = [float(r["mean_quality_score"])   for r in rows_m]
    names   = [aa(r["model_family"])            for r in rows_m]
    archs   = [_ARCH_LABEL.get(r["architecture"], r["architecture"]) for r in rows_m]

    sp.bind_colors(_ARCH_COLORS_READABLE)

    chart = sp.plot_web(
        "C A R B O N   W E B",
        x=em_vals, y=q_vals, sizes=en_vals,
        labels=names, categories=archs,
        x_label="CO2 gCO2e / inference (log)",
        y_label="Score qualite /100",
        z_label="Energie kWh",
        width=1440, height=580,
        bg_color="#ffffff", palette=PALETTE,
        log_scale=True,
        variant="scatter",
    )

    sp.clear_color_bindings()
    
    return chart


@st.cache_data
def build_radial_web():
    rows_m = csv_rows("viz_v3_05_parallel_coordinates_models.csv")
    rows_m.sort(key=lambda r: float(r["mean_emissions_gco2e"]))

    em_vals = [float(r["mean_emissions_gco2e"]) for r in rows_m]
    en_vals = [float(r["mean_energy_kwh"])      for r in rows_m]
    q_vals  = [float(r["mean_quality_score"])   for r in rows_m]
    names   = [aa(r["model_family"])            for r in rows_m]
    archs   = [_ARCH_LABEL.get(r["architecture"], r["architecture"]) for r in rows_m]

    sp.bind_colors(_ARCH_COLORS_READABLE)

    chart = sp.plot_web(
        "C A R B O N   R A D I A L",
        x=em_vals, y=q_vals, sizes=en_vals,
        labels=names, categories=archs,
        x_label="CO2 gCO2e (log)",
        y_label="Score qualite /100",
        z_label="Energie kWh",
        width=760, height=760,
        bg_color="#ffffff", palette=PALETTE,
        log_scale=True,
        variant="radial",
    ).no_select().draw_tool(color="#ef4444")

    sp.clear_color_bindings()

    return chart
