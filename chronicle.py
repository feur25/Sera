import math
import streamlit as st
from collections import defaultdict
import seraplot as sp
from constants import (
    INDIGO, TEAL, COMPLEX_C, FABRICATION, USAGE_C, COOLING_C, END_LIFE,
    PALETTE, PHASE_COLORS, ARCH_COLORS,
)
from data import csv_rows, aa


@st.cache_data
def build_canvas_masterpiece():
    CW, CH = 1440, 920

    SB_W, SB_H = 570, 570
    SB_X = (CW - SB_W) // 2
    SB_Y = (CH - SB_H) // 2 - 14
    SB_CX = SB_X + SB_W // 2
    SB_CY = SB_Y + SB_H // 2

    SIDE_SZ = 356
    SIDE_R  = SIDE_SZ // 2 - 2
    LP_X    = 8
    LP_Y    = (CH - SIDE_SZ) // 2 - 14
    RP_X    = CW - SIDE_SZ - 8
    RP_Y    = LP_Y
    LP_CX   = LP_X + SIDE_SZ // 2
    LP_CY   = LP_Y + SIDE_SZ // 2
    RP_CX   = RP_X + SIDE_SZ // 2
    RP_CY   = RP_Y + SIDE_SZ // 2

    R_INNER = 302
    R_MODEL = 336
    R_LABEL = 372
    R_OUTER = 400
    R_HALO  = 440

    rows_sun = csv_rows("viz_v3_01_sunburst_lifecycle.csv")
    phase_totals = defaultdict(float)
    phase_system = defaultdict(lambda: defaultdict(float))
    system_component = defaultdict(lambda: defaultdict(float))
    for r in rows_sun:
        ph, sy, co = r["level_1_phase"], r["level_2_system"], r["level_3_component"]
        v = float(r["total_emissions_kgco2e"])
        phase_totals[ph] += v
        phase_system[ph][sy] += v
        system_component[(ph, sy)][co] += v

    order = ["Fabrication", "Usage", "Refroidissement", "Fin de vie"]
    s_labels, s_parents, s_values = [], [], []
    for ph in order:
        ph_aa = aa(ph)
        s_labels.append(ph_aa); s_parents.append(""); s_values.append(round(phase_totals[ph]))
        for sy, sv in sorted(phase_system[ph].items(), key=lambda x: -x[1])[:5]:
            sy_key = ph_aa[:4] + " " + aa(sy)
            s_labels.append(sy_key); s_parents.append(ph_aa); s_values.append(round(sv))
            for co, cv_v in sorted(system_component[(ph, sy)].items(), key=lambda x: -x[1])[:4]:
                s_labels.append(aa(co)[:18]); s_parents.append(sy_key); s_values.append(round(cv_v))

    sp.bind_colors(PHASE_COLORS)
    sunburst = sp.sunburst(
        "Cycle de vie IA",
        labels=s_labels, parents=s_parents, values=s_values,
        width=SB_W, height=SB_H, bg_color="#ffffff", palette=PALETTE,
        variant="zoomable",
    ).no_select()
    sp.clear_color_bindings()

    rows_m = csv_rows("viz_v3_05_parallel_coordinates_models.csv")
    _ARCH_INT = {
        "dense": 0x6366F1, "moe": 0x7C3AED, "encoder_decoder": 0x0891B2,
        "multimodal": 0x0EA5E9, "diffusion": 0xD97706,
        "diffusion_transformer": 0xE11D48, "encoder": 0x059669,
    }
    _ARCH_LABEL_ORB = {
        "dense": "Dense", "moe": "MoE", "encoder_decoder": "Enc-Dec",
        "multimodal": "Multimodal", "diffusion": "Diffusion",
        "diffusion_transformer": "Diff Transfo", "encoder": "Encodeur",
    }
    axes_keys = ["mean_quality_score", "mean_energy_kwh", "mean_water_liters",
                 "mean_emissions_gco2e", "mean_cost_usd"]

    arch_buckets = {}
    for r in rows_m:
        a = r["architecture"]
        arch_buckets.setdefault(a, []).append(r)

    arch_order = sorted(arch_buckets.keys())
    raw_avgs = {
        a: [sum(float(r[k]) for r in arch_buckets[a]) / len(arch_buckets[a]) for k in axes_keys]
        for a in arch_order
    }
    n_ax = len(axes_keys)
    ax_min = [min(raw_avgs[a][i] for a in arch_order) for i in range(n_ax)]
    ax_max = [max(raw_avgs[a][i] for a in arch_order) for i in range(n_ax)]
    def _norm(vals):
        return [
            (vals[i] - ax_min[i]) / (ax_max[i] - ax_min[i]) if ax_max[i] > ax_min[i] else 0.5
            for i in range(n_ax)
        ]

    radar_values  = [_norm(raw_avgs[a]) for a in arch_order]
    radar_names   = [_ARCH_LABEL_ORB.get(a, a) for a in arch_order]
    radar_palette = [_ARCH_INT.get(a, 0x6366F1) for a in arch_order]

    parallel = sp.build_radar_chart(
        "",
        axes=["Score", "Energie", "Eau", "CO2", "Cout"],
        series=radar_values,
        series_names=radar_names,
        filled=True, fill_opacity=45,
        width=SIDE_SZ, height=SIDE_SZ,
        palette=radar_palette,
    ).zoom().no_select()

    rows_lo = csv_rows("viz_v3_08_lollipop_sector_context.csv")
    rows_lo.sort(key=lambda r: float(r["mean_emissions_mtco2e"]), reverse=True)
    label_fix = {
        "Production " + chr(0xe9)+"lectrique": "Prod. elect.",
        "Transport routier": "Transport",
        "Agriculture et " + chr(0xe9)+"levage": "Agriculture",
        "B" + chr(0xe2)+"timents": "Batiments",
        "Acier": "Acier", "Ciment": "Ciment", "Aviation": "Aviation",
        "Fabrication " + chr(0xe9)+"lectronique": "Fab. elec.",
        "Data centers hors IA": "Data centers",
        "R" + chr(0xe9)+"seaux t" + chr(0xe9)+"l" + chr(0xe9)+"coms": "Telecoms",
        "IA dans les data centers": "IA centers",
        "Streaming vid" + chr(0xe9)+"o": "Streaming",
    }
    lo_labels = [label_fix.get(r["sector"], aa(r["sector"])[:14]) for r in rows_lo]
    lo_values = [round(float(r["mean_emissions_mtco2e"])) for r in rows_lo]
    lollipop = sp.lollipop(
        "MtCO2e",
        labels=lo_labels, values=lo_values,
        width=SIDE_SZ, height=SIDE_SZ, bg_color="#ffffff", palette=PALETTE,
    ).zoom().pick().no_select().no_hover().highlight(0, color="#e11d48")

    rows_mod = csv_rows("viz_v3_05_parallel_coordinates_models.csv")
    rows_mod.sort(key=lambda r: -float(r["mean_emissions_gco2e"]))
    MODELS = [
        (aa(r["model_family"])[:14],
         float(r["mean_emissions_gco2e"]),
         ARCH_COLORS.get(r["architecture"], INDIGO))
        for r in rows_mod
    ]
    N       = len(MODELS)
    LOG_MIN = math.log10(max(MODELS[-1][1], 0.1))
    LOG_MAX = math.log10(MODELS[0][1])
    LOG_RNG = LOG_MAX - LOG_MIN

    halo_pts = [
        [SB_CX + R_HALO * math.cos(math.radians(-90 + i * 5)),
         SB_CY + R_HALO * math.sin(math.radians(-90 + i * 5))]
        for i in range(73)
    ]

    cv = sp.Canvas(CW, CH, bg="#ffffff")

    phase_colors_local = {
        "Fabrication": FABRICATION, "Usage": USAGE_C,
        "Refroidissement": COOLING_C, "Fin de vie": END_LIFE,
    }
    phase_pct = {ph: phase_totals[ph] / sum(phase_totals.values()) for ph in order}

    cv.circle(cx=SB_CX, cy=SB_CY, r=R_HALO,
              fill="none", stroke=INDIGO + "0e", stroke_width=88, opacity=1.0, layer="bg")
    cv.circle(cx=SB_CX, cy=SB_CY, r=R_OUTER + 2,
              fill="none", stroke=INDIGO + "44", stroke_width=1, opacity=1.0, layer="bg")
    cv.circle(cx=SB_CX, cy=SB_CY, r=R_OUTER - 2,
              fill="none", stroke=TEAL + "22", stroke_width=1, opacity=1.0, layer="bg")
    cv.curve(points=halo_pts, color=TEAL + "18", width=1, opacity=1.0, layer="bg")

    for i in range(N):
        angle_deg = -90 + i * (360 / N)
        rad = math.radians(angle_deg)
        cv.line(
            x1=SB_CX + (R_OUTER - 5) * math.cos(rad),
            y1=SB_CY + (R_OUTER - 5) * math.sin(rad),
            x2=SB_CX + (R_OUTER + 5) * math.cos(rad),
            y2=SB_CY + (R_OUTER + 5) * math.sin(rad),
            color=INDIGO + "50", width=1, layer="bg",
        )

    cumul = 0.0
    for ph in order:
        pct     = phase_pct[ph]
        mid_rad = math.radians(-90 + cumul * 360 + pct * 180)
        lx      = SB_CX + (R_OUTER + 26) * math.cos(mid_rad)
        ly      = SB_CY + (R_OUTER + 26) * math.sin(mid_rad)
        col     = phase_colors_local.get(ph, INDIGO)
        cv.circle(cx=lx, cy=ly, r=4, fill=col, stroke="none", opacity=0.9, layer="bg")
        cv.text(
            content=f"{aa(ph)} {round(pct*100)}%",
            x=lx + (7 if math.cos(mid_rad) >= 0 else -7), y=ly + 4,
            size=8.5, color=col,
            anchor="start" if math.cos(mid_rad) >= 0 else "end",
            layer="bg",
        )
        cumul += pct

    for i, (name, em, _) in enumerate(MODELS):
        angle_deg = -90 + i * (360 / N)
        rad       = math.radians(angle_deg)
        cos_a, sin_a = math.cos(rad), math.sin(rad)
        lx = SB_CX + R_LABEL * cos_a
        ly = SB_CY + R_LABEL * sin_a
        anchor     = "start" if cos_a >= 0 else "end"
        text_angle = angle_deg if cos_a >= 0 else angle_deg + 180
        cv.text(content=name, x=lx, y=ly + 3, size=9, color="#334155",
                anchor=anchor, rotation=text_angle, font="sans-serif", layer="bg")

    cv.place(sunburst, x=SB_X, y=SB_Y, w=SB_W, h=SB_H)
    cv.place(parallel, x=LP_X, y=LP_Y, w=SIDE_SZ, h=SIDE_SZ, clip="circle")
    cv.place(lollipop, x=RP_X, y=RP_Y, w=SIDE_SZ, h=SIDE_SZ, clip="circle")

    cv.circle(cx=SB_CX, cy=SB_CY, r=R_INNER,
              fill="none", stroke=INDIGO + "50", stroke_width=1, opacity=1.0)
    cv.circle(cx=LP_CX, cy=LP_CY, r=SIDE_R + 3,
              fill="none", stroke=INDIGO + "66", stroke_width=1.5, opacity=1.0)
    cv.circle(cx=LP_CX, cy=LP_CY, r=SIDE_R + 10,
              fill="none", stroke=INDIGO + "1a", stroke_width=7, opacity=1.0)
    cv.circle(cx=RP_CX, cy=RP_CY, r=SIDE_R + 3,
              fill="none", stroke=INDIGO + "66", stroke_width=1.5, opacity=1.0)
    cv.circle(cx=RP_CX, cy=RP_CY, r=SIDE_R + 10,
              fill="none", stroke=INDIGO + "1a", stroke_width=7, opacity=1.0)

    for i, (name, em, col) in enumerate(MODELS):
        angle_deg = -90 + i * (360 / N)
        rad       = math.radians(angle_deg)
        cos_a, sin_a = math.cos(rad), math.sin(rad)
        t      = (math.log10(max(em, 0.1)) - LOG_MIN) / LOG_RNG if LOG_RNG > 0 else 0.5
        node_r = round(5 + t * 27)
        node_x = SB_CX + R_MODEL * cos_a
        node_y = SB_CY + R_MODEL * sin_a
        cv.line(x1=SB_CX + R_INNER * cos_a, y1=SB_CY + R_INNER * sin_a,
                x2=SB_CX + (R_MODEL - node_r - 2) * cos_a,
                y2=SB_CY + (R_MODEL - node_r - 2) * sin_a,
                color=col + "42", width=1, opacity=1.0)
        cv.circle(cx=node_x, cy=node_y, r=node_r,
                  fill=col + "bb", stroke=col, stroke_width=1.5, opacity=1.0)

    conn_y      = SB_CY
    conn_mid_lx = (LP_CX + SIDE_R + 10 + SB_CX - R_OUTER - 3) * 0.5
    conn_mid_rx = (SB_CX + R_OUTER + 3 + RP_CX - SIDE_R - 10) * 0.5
    cv.line(x1=LP_CX + SIDE_R + 10, y1=conn_y,
            x2=SB_CX - R_OUTER - 3, y2=conn_y,
            color=COMPLEX_C + "30", width=1.2, dash="3 6")
    cv.text("profils → cycle de vie", x=conn_mid_lx, y=conn_y - 8,
            size=7.5, color=COMPLEX_C + "90", anchor="middle")
    cv.line(x1=SB_CX + R_OUTER + 3, y1=conn_y,
            x2=RP_CX - SIDE_R - 10, y2=conn_y,
            color=FABRICATION + "30", width=1.2, dash="3 6")
    cv.text("cycle de vie → contexte sectoriel", x=conn_mid_rx, y=conn_y - 8,
            size=7.5, color=FABRICATION + "90", anchor="middle")

    cv.text(content="PROFILS MODELES", x=LP_CX, y=LP_Y - 18,
            size=8, color=INDIGO + "80", anchor="middle", weight="bold", letter_spacing=2)
    cv.text(content="EMISSIONS SECTORIELLES", x=RP_CX, y=RP_Y - 18,
            size=8, color=INDIGO + "80", anchor="middle", weight="bold", letter_spacing=2)
    cv.text(content="C A R B O N   O R B I T", x=SB_CX, y=SB_Y - 26,
            size=9.5, color="#101820", anchor="middle", weight="bold", letter_spacing=4)
    cv.text(
        content="clic: zoom couche  |  centre: remonter  |  survol: focus  |  shift+clic: comparer",
        x=SB_CX, y=CH - 10, size=7.5, color="#64748b", anchor="middle",
    )
    return cv.build()


