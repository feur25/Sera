import math
import streamlit as st
from collections import defaultdict
import seraplot as sp
from constants import (
    PALETTE, ARCH_COLORS, PHASE_COLORS, PRIORITY_COLORS,
    FABRICATION, USAGE_C, COOLING_C, END_LIFE, DANGER, COMPLEX_C, MODERATE,
)
from data import csv_rows, aa


@st.cache_data
def build_chronicle_river():
    CW, CH = 1440, 3280
    PAPER  = "#ffffff"
    INK    = "#101820"
    MUTED  = "#8896a4"
    RULE   = "#e2e8ef"

    cv = sp.Canvas(CW, CH, bg=PAPER)

    rows_manifest = csv_rows("manifest_v3.csv")
    rows_s        = csv_rows("viz_v3_08_lollipop_sector_context.csv")
    rows_s.sort(key=lambda r: float(r["mean_emissions_mtco2e"]), reverse=True)
    rows_m    = csv_rows("viz_v3_05_parallel_coordinates_models.csv")
    rows_sun  = csv_rows("viz_v3_01_sunburst_lifecycle.csv")
    rows_h    = csv_rows("viz_v3_04_heatmap_local_hour_region.csv")
    rows_l    = csv_rows("viz_v3_07_lever_compass.csv")
    rows_edges = csv_rows("viz_v3_06_impact_metro_edges.csv")
    rows_take  = csv_rows("viz_v3_09_analytical_takeaways.csv")
    rows_rd    = csv_rows("viz_v3_03_ridgeline_usage_sample.csv")

    def clean(chart, glow=None):
        chart = chart.no_axes().hide_grid().no_title().no_legend().no_background()
        return chart.glow(glow) if glow else chart

    def frow(row, key):
        return float(row[key])

    def top_rows(rows, key, n, reverse=True):
        return sorted(rows, key=lambda r: float(r[key]), reverse=reverse)[:n]

    raw_rows  = top_rows(
        [r for r in rows_manifest if r["file_name"].startswith("v3_")],
        "row_count_excluding_header", 6,
    )
    raw_chart = clean(sp.barh(
        "",
        labels=[aa(r["file_name"].replace(".csv", "").replace("v3_", ""), 18) for r in raw_rows],
        values=[int(r["row_count_excluding_header"]) / 1000.0 for r in raw_rows],
        width=260, height=260, bg_color=PAPER, palette=PALETTE,
    ).text_auto(), USAGE_C)

    top_sector_label = aa(rows_s[0]["sector"], 18)
    sp.bind_colors({top_sector_label: DANGER})
    sector_chart = clean(sp.bubble(
        "",
        x=[frow(r, "mean_electricity_twh") for r in rows_s],
        y=[frow(r, "mean_emissions_mtco2e") for r in rows_s],
        sizes=[frow(r, "mean_emissions_mtco2e") ** 0.48 * 3.0 for r in rows_s],
        labels=[aa(r["sector"], 18) for r in rows_s],
        x_label="Electricite", y_label="CO2",
        width=360, height=360, bg_color=PAPER, palette=PALETTE,
    ), DANGER)
    sp.clear_color_bindings()

    phase_totals = defaultdict(float)
    phase_system = defaultdict(lambda: defaultdict(float))
    for r in rows_sun:
        ph = aa(r["level_1_phase"], 20)
        sy = aa(r["level_2_system"], 20)
        v  = frow(r, "total_emissions_kgco2e")
        phase_totals[ph] += v
        phase_system[ph][sy] += v
    pack_labels, pack_parents, pack_values = ["Lifecycle"], [""], [0]
    for ph, val in sorted(phase_totals.items(), key=lambda x: -x[1]):
        pack_labels.append(ph)
        pack_parents.append("Lifecycle")
        pack_values.append(max(1, round(val)))
    pack_values[0] = sum(pack_values[1:])
    sp.bind_colors(PHASE_COLORS)
    pack_chart = clean(sp.circle_pack(
        "",
        labels=pack_labels, parents=pack_parents, values=pack_values,
        variant="basic",
        width=300, height=300, bg_color=PAPER, palette=PALETTE,
    ), FABRICATION)
    sp.clear_color_bindings()

    mx    = [frow(r, "mean_quality_score") for r in rows_m]
    my    = [math.log10(frow(r, "mean_emissions_gco2e") + 0.001) for r in rows_m]
    mlabs = [aa(r["model_family"]) for r in rows_m]
    sp.bind_colors(ARCH_COLORS)
    model_chart = clean(sp.scatter(
        "",
        x=mx, y=my, labels=mlabs,
        groups=[aa(r["architecture"]) for r in rows_m],
        x_label="Qualite", y_label="log CO2",
        width=430, height=430, bg_color=PAPER, palette=PALETTE,
    ), COMPLEX_C)
    sp.clear_color_bindings()

    co2_edges = top_rows(
        [r for r in rows_edges if aa(r["impact_type"]).lower().startswith("co")],
        "edge_weight", 10,
    )
    sankey_nodes_used = []
    for r in co2_edges:
        for k in ("source_station", "target_station"):
            v = aa(r[k], 16)
            if v not in sankey_nodes_used:
                sankey_nodes_used.append(v)
    sk_idx = {v: i for i, v in enumerate(sankey_nodes_used)}
    sankey_i, sankey_j, sankey_w = [], [], []
    for r in co2_edges:
        a, b = aa(r["source_station"], 16), aa(r["target_station"], 16)
        if a in sk_idx and b in sk_idx:
            sankey_i.append(sk_idx[a])
            sankey_j.append(sk_idx[b])
            sankey_w.append(frow(r, "edge_weight"))
    flow_chart = clean(sp.sankey(
        "",
        labels=sankey_nodes_used, edges_i=sankey_i, edges_j=sankey_j, edges_w=sankey_w,
        variant="gradient", width=320, height=320, bg_color=PAPER, palette=PALETTE,
        node_width=16, node_gap=8,
    ).zoom(), COOLING_C)

    regs_raw = ["Afrique", "Am\xe9rique du Nord", "Am\xe9rique du Sud",
                "Asie", "Europe", "Moyen-Orient", "Oc\xe9anie"]
    regs_a   = [aa(r) for r in regs_raw]
    heat_vals = []
    for reg in regs_raw:
        for hh in range(24):
            match = [r for r in rows_h if r["world_region"] == reg and int(r["local_hour"]) == hh]
            heat_vals.append(frow(match[0], "mean_grid_intensity_gco2e_kwh") if match else 0.0)
    heat_chart = clean(sp.heatmap(
        "",
        values=heat_vals, labels=regs_a,
        col_labels=[f"{h}h" for h in range(24)],
        color_low=0xFFFFFF, color_mid=0x0EA5E9, color_high=0xE11D48,
        width=330, height=330, bg_color=PAPER, variant="polar",
    ), MODERATE)

    buckets = defaultdict(list)
    for r in rows_rd:
        buckets[r["task_type"]].append(frow(r, "total_emissions_gco2e"))
    rd_vals, rd_labs = [], []
    for task, src in sorted(buckets.items(), key=lambda kv: len(kv[1]), reverse=True)[:9]:
        for v in src[:150]:
            rd_vals.append(math.log10(v + 0.01)); rd_labs.append(aa(task, 18))
    ridge_chart = clean(sp.ridgeline(
        "",
        values=rd_vals, labels=rd_labs, variant="gradient",
        overlap=0.68, n_points=80,
        width=390, height=390, bg_color=PAPER, palette=PALETTE,
    ).zoom(), USAGE_C)

    route_names  = sorted({aa(r["route_line"], 9) for r in rows_edges})
    impact_names = sorted({aa(r["impact_type"], 9) for r in rows_edges})
    chord_labels = route_names + impact_names
    chord_index  = {v: i for i, v in enumerate(chord_labels)}
    matrix = [[0.0] * len(chord_labels) for _ in chord_labels]
    for r in rows_edges:
        a, b = aa(r["route_line"], 9), aa(r["impact_type"], 9)
        matrix[chord_index[a]][chord_index[b]] += frow(r, "edge_weight")
    chord_chart = clean(sp.chord(
        "",
        labels=chord_labels, matrix=matrix, variant="arc",
        width=360, height=360, bg_color=PAPER, palette=PALETTE,
        gap_deg=5.0, arc_width=15.0,
    ).zoom(), COMPLEX_C)

    lever_x    = [frow(r, "mean_effort_score") for r in rows_l]
    lever_y    = [frow(r, "mean_impact_avoided_pct") for r in rows_l]
    lever_labs = [aa(r["lever_name"], 20) for r in rows_l]
    sp.bind_colors(PRIORITY_COLORS)
    lever_chart = clean(sp.bubble(
        "",
        x=lever_x, y=lever_y,
        sizes=[frow(r, "bubble_size") * 2.1 for r in rows_l],
        labels=lever_labs,
        groups=[aa(r["priority_class"]) for r in rows_l],
        x_label="Effort", y_label="Impact",
        width=370, height=370, bg_color=PAPER, palette=PALETTE,
    ), END_LIFE)
    sp.clear_color_bindings()

    tree_labels  = ["Emissions"] + [aa(r["sector"], 20) for r in rows_s]
    tree_parents = [""] + ["Emissions"] * len(rows_s)
    tree_values  = [0.0] + [frow(r, "mean_emissions_mtco2e") for r in rows_s]
    sp.bind_colors({tree_labels[1]: DANGER, tree_labels[2]: DANGER})
    tree_chart = clean(sp.treemap(
        "",
        labels=tree_labels, parents=tree_parents, values=tree_values,
        variant="gradient", width=420, height=420, bg_color=PAPER, palette=PALETTE,
    ), FABRICATION).zoom()
    sp.clear_color_bindings()

    centers = [
        (305.0,  480.0, 260, USAGE_C,    "DONNEES",   "560k lignes synthetiques",     raw_chart),
        (1060.0, 480.0, 360, DANGER,     "SECTEURS",  "CO2 par secteur MtCO2e",       sector_chart),
        (320.0, 1010.0, 300, FABRICATION,"CYCLE",     "fabrication usage fin de vie",  pack_chart),
        (1052.0,1010.0, 430, COMPLEX_C,  "MODELES",   "qualite contre carbone",        model_chart),
        (325.0, 1560.0, 320, COOLING_C,  "PIPELINE",  "flux CO2 stations",             flow_chart),
        (1057.0,1560.0, 330, MODERATE,   "HEURES",    "quand calculer bas carbone",    heat_chart),
        (360.0, 2110.0, 390, USAGE_C,    "USAGES",    "distributions reelles",         ridge_chart),
        (1057.0,2110.0, 360, COMPLEX_C,  "COUPLAGES", "flux multi-impact",             chord_chart),
        (374.0, 2700.0, 370, END_LIFE,   "LEVIERS",   "impact effort risque",          lever_chart),
        (1060.0,2700.0, 420, FABRICATION,"SYNTHESE",  "top secteurs CO2",              tree_chart),
    ]

    sec_meta = [
        (200,  "01", "LE CONTEXTE",      USAGE_C,
         "Dimensionner l impact : volumes de donnees et poids carbone des secteurs emetteurs."),
        (730,  "02", "LES EMPREINTES",   FABRICATION,
         "Cycle de vie complet et familles de modeles face a l empreinte carbone."),
        (1265, "03", "L INFRASTRUCTURE", COOLING_C,
         "Reseau electrique : flux de stations et intensite CO2 horaire par region."),
        (1800, "04", "LES USAGES",       MODERATE,
         "Distributions reelles d emission par tache et couplages multi-impact."),
        (2350, "05", "LES LEVIERS",      END_LIFE,
         "Priorites d action : arbitrages effort-impact et synthese sectorielle globale."),
    ]
    for sec_y, num, title, col, desc in sec_meta:
        cv.text(num, x=20.0, y=float(sec_y + 26), size=10.0, color=col,
                weight="bold", anchor="start", letter_spacing=4, layer="fg")
        cv.text(title, x=50.0, y=float(sec_y + 26), size=11.0, color=INK,
                weight="bold", anchor="start", letter_spacing=3, layer="fg")
        cv.text(desc, x=20.0, y=float(sec_y + 48), size=8.5, color="#64748b",
                anchor="start", layer="fg")

    trunk_pts = [[720.0, 155.0], [720.0, float(CH - 90)]]
    cv.curve(points=trunk_pts, color="#edf0f4", width=2.5, tension=0.0, layer="bg")
    cv.curve(points=trunk_pts, color=RULE, width=0.8, opacity=0.55, tension=0.0, layer="fg")

    spine = [[cx, cy] for cx, cy, *_ in centers]
    cv.curve(points=spine, color="#e4eaf2", width=4.0, tension=0.52, layer="bg")
    cv.curve(points=spine, color="#6366f1", width=0.8, opacity=0.18, tension=0.52, layer="fg")

    cv.text("AI ENVIRONMENT CHRONICLE", x=72.0, y=78.0, size=40.0, color=INK,
            weight="bold", anchor="start", layer="fg")
    cv.text(
        "Une requete IA traverse des donnees, des modeles, un reseau electrique et des leviers d action.",
        x=72.0, y=116.0, size=13.0, color="#4a5a6a", anchor="start", layer="fg",
    )
    cv.text(
        "10 visualisations sur donnees synthetiques AI Environment v3  \xb7  structure chronologique en 5 actes.",
        x=72.0, y=140.0, size=10.5, color=MUTED, anchor="start", layer="fg",
    )

    def node_shell(cx, cy, d, col, idx):
        r = d * 0.5
        cv.circle(cx=cx, cy=cy, r=r + 50.0, fill=col + "04", stroke="none",
                  stroke_width=0, layer="bg")
        cv.circle(cx=cx, cy=cy, r=r + 32.0, fill=col + "07", stroke="none",
                  stroke_width=0, layer="bg")
        cv.circle(cx=cx, cy=cy, r=r + 19.0, fill="none", stroke=col + "25",
                  stroke_width=1.2, layer="fg")
        cv.circle(cx=cx, cy=cy, r=r + 11.0, fill="none", stroke="#dde3ea",
                  stroke_width=6.5, opacity=0.90, layer="fg")
        cv.circle(cx=cx, cy=cy, r=r + 3.5, fill="none", stroke=col,
                  stroke_width=2.0, opacity=0.75, layer="fg")
        bx = cx - r * 0.78 if cx < 720.0 else cx + r * 0.78
        by = cy - r * 0.64
        cv.circle(cx=bx, cy=by, r=16.0, fill=INK, stroke="#ffffff",
                  stroke_width=2.5, layer="fg")
        cv.text(str(idx), x=bx, y=by + 5.5, size=11.0, color="#ffffff",
                weight="bold", anchor="middle", layer="fg")

    def node_caption(cx, cy, d, col, title, sub):
        r   = d * 0.5
        sg  = 1 if cx < 720.0 else -1
        anc = "start" if cx < 720.0 else "end"
        y_cap  = cy - d * 0.08
        x_edge = cx + r * sg
        x_lbl  = cx + (r + 14.0) * sg
        cv.line(x1=x_edge, y1=y_cap, x2=720.0 - sg * 20.0, y2=y_cap,
                color=col + "30", width=0.9, layer="fg")
        cv.circle(cx=x_edge, cy=y_cap, r=2.5, fill=col, stroke="none",
                  stroke_width=0, opacity=0.65, layer="fg")
        cv.text(title, x=x_lbl, y=y_cap - 8.0, size=11.0, color=INK,
                weight="bold", anchor=anc, letter_spacing=3, layer="fg")
        cv.text(sub, x=x_lbl, y=y_cap + 9.0, size=8.0, color="#64748b",
                anchor=anc, layer="fg")

    def callout(x, y, title, body, num, side="right", col="#ec4899"):
        w, h = 222.0, 74.0
        bx = x if side == "right" else x - w
        cv.rect(x=bx, y=y, w=w, h=h, fill="#ffffff", stroke=col + "40",
                stroke_width=1.0, rx=10.0, opacity=0.98, layer="fg")
        cv.rect(x=bx, y=y + 4.0, w=4.0, h=h - 8.0, fill=col, stroke="none",
                stroke_width=0, rx=3.0, layer="fg")
        cv.circle(cx=bx + 22.0, cy=y + 24.0, r=10.0, fill=col,
                  stroke="none", stroke_width=0, layer="fg")
        cv.text(str(num), x=bx + 22.0, y=y + 28.5, size=7.5, color="#ffffff",
                weight="bold", anchor="middle", layer="fg")
        cv.text(title, x=bx + 40.0, y=y + 22.0, size=9.5, color=INK,
                weight="bold", anchor="start", layer="fg")
        cv.text(body, x=bx + 40.0, y=y + 44.0, size=7.5, color="#64748b",
                anchor="start", layer="fg")

    for i, (cx, cy, d, col, title, sub, chart) in enumerate(centers, start=1):
        r = d * 0.5
        node_shell(cx, cy, d, col, i)
        cv.place(chart, x=cx - r, y=cy - r, w=d, h=d, opacity=1.0, clip="circle")
        node_caption(cx, cy, d, col, title, sub)

    top_sector  = rows_s[0]
    top_lever   = max(rows_l, key=lambda r: frow(r, "mean_impact_avoided_pct"))
    low_model   = min(rows_m, key=lambda r: frow(r, "mean_emissions_gco2e"))
    worst_model = max(rows_m, key=lambda r: frow(r, "mean_emissions_gco2e"))

    callout(720.0, 215.0,
            aa(top_sector["sector"], 24),
            f'{frow(top_sector, "mean_emissions_mtco2e"):.0f} MtCO2e par an en moyenne',
            1, "right", DANGER)
    callout(720.0, 726.0,
            aa(worst_model["model_family"], 24),
            f'{frow(worst_model, "mean_emissions_gco2e"):.0f} gCO2e par inference',
            2, "right", DANGER)
    callout(720.0, 1278.0,
            "Fenetre propre",
            "la region et l heure changent le bilan CO2",
            3, "right", COOLING_C)
    callout(720.0, 1813.0,
            aa(top_lever["lever_name"], 24),
            f'{frow(top_lever, "mean_impact_avoided_pct"):.0f}% d impact evite en moyenne',
            4, "right", END_LIFE)
    callout(720.0, 2363.0,
            aa(low_model["model_family"], 24),
            "petit modele, faible empreinte carbone",
            5, "right", END_LIFE)

    cv.line(x1=0.0, y1=2985.0, x2=float(CW), y2=2985.0, color=RULE, width=1.0, layer="fg")
    cv.text("PRISES DE POSITION ANALYTIQUES", x=72.0, y=3016.0, size=10.0,
            color=FABRICATION, weight="bold", anchor="start", letter_spacing=4, layer="fg")
    for j, take in enumerate(rows_take[:8]):
        fy = 3048.0 + j * 26.0
        cv.text(f'{int(take["insight_order"])}.', x=72.0, y=fy, size=9.0,
                color=FABRICATION, weight="bold", anchor="start", layer="fg")
        cv.text(aa(take["insight_title"], 64), x=102.0, y=fy, size=9.0,
                color=INK, weight="bold", anchor="start", layer="fg")
        cv.text(aa(take["interpretation"], 82), x=545.0, y=fy, size=8.0,
                color=MUTED, anchor="start", layer="fg")

    cv.text(
        "SeraPlot Canvas  .  real mini-plots on an organic timeline  .  synthetic AI environment dataset V3",
        x=720.0, y=float(CH - 26), size=8.0, color="#9aa6b2",
        anchor="middle", letter_spacing=2, layer="fg",
    )
    return cv.build()
