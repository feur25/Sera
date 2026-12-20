import streamlit as st
import seraplot as sp
from constants import PALETTE
from data import csv_rows, aa, model_colors


@st.cache_data
def build_parallel_full():
    rows = csv_rows("viz_v3_05_parallel_coordinates_models.csv")
    rows.sort(key=lambda r: float(r["mean_emissions_gco2e"]))
    labels    = [aa(r["model_family"]) for r in rows]
    axes_keys = ["mean_quality_score", "mean_energy_kwh", "mean_water_liters",
                 "mean_emissions_gco2e", "mean_cost_usd"]
    series = [[float(r[k]) for r in rows] for k in axes_keys]
    sp.bind_colors(model_colors())
    chart = sp.parallel(
        "14 architectures · 5 dimensions environnementales",
        labels=labels,
        axes=["Qualite /100", "Energie kWh", "Eau L", "CO2 gCO2e", "Cout USD"],
        series=series,
        width=1300, height=480, bg_color="#ffffff", palette=PALETTE,
    )
    sp.clear_color_bindings()
    return chart
