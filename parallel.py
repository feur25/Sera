import streamlit as st
import seraplot as sp
from data import csv_rows, aa


@st.cache_data
def build_heatmap_grid():
    rows = csv_rows("viz_v3_04_heatmap_local_hour_region.csv")
    regions_raw = [
        "Afrique", "Am\xe9rique du Nord",
        "Am\xe9rique du Sud", "Asie", "Europe",
        "Moyen-Orient", "Oc\xe9anie",
    ]
    regions_a = [aa(r) for r in regions_raw]
    matrix = []
    for reg in regions_raw:
        row_vals = []
        for h in range(24):
            m = [r for r in rows if r["world_region"] == reg and int(r["local_hour"]) == h]
            row_vals.append(float(m[0]["mean_grid_intensity_gco2e_kwh"]) if m else 0.0)
        matrix.append(row_vals)
    flat_values = [v for row in matrix for v in row]
    return (
        sp.heatmap(
            "Intensite carbone du reseau electrique — gCO2e/kWh · heure locale et region",
            values=flat_values,
            labels=regions_a,
            col_labels=[f"{h}h" for h in range(24)],
            color_low=0xFFFFFF,
            color_mid=0x0EA5E9,
            color_high=0xE11D48,
            show_values=True,
            width=1300, height=300,
            bg_color="#ffffff",
            variant="annotated",
        )
        .cadrage(cols=["17h", "18h", "19h", "20h", "21h"], color="#6366f1")
    )
