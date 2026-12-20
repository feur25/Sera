import csv
import math
import streamlit as st
from collections import defaultdict
import seraplot as sp
from constants import PALETTE, ARCH_COLORS, FABRICATION, INDIGO, COMPLEX_C, BASE
from data import csv_rows, aa


@st.cache_data
def build_star_scatter():
    CW, CH  = 1440, 1080
    CCX, CCY = 720, 530

    rows_m = csv_rows("viz_v3_05_parallel_coordinates_models.csv")
    rows_m.sort(key=lambda r: float(r["mean_quality_score"]))

    model_events = defaultdict(list)
    with open(BASE + "v3_ai_pipeline_events.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            mid = row["model_id"]
            if len(model_events[mid]) < 60:
                try:
                    q = float(row["quality_score_0_100"])
                    e = float(row["total_emissions_gco2e"])
                    if e > 0:
                        model_events[mid].append((q, math.log10(e)))
                except (ValueError, KeyError):
                    pass

    q_vals   = [float(r["mean_quality_score"]) for r in rows_m]
    e_vals   = [math.log10(max(float(r["mean_emissions_gco2e"]), 0.001)) for r in rows_m]
    labels_m = [aa(r["model_family"]) for r in rows_m]
    archs_m  = [r["architecture"] for r in rows_m]

    SW, SH = 520, 400
    SX = CCX - SW // 2
    SY = CCY - SH // 2 - 10

    PAD_L, PAD_T, PAD_R, PAD_B = 62, 36, 22, 56
    IW = SW - PAD_L - PAD_R
    IH = SH - PAD_T - PAD_B

    q_min, q_max = min(q_vals), max(q_vals)
    e_min, e_max = min(e_vals), max(e_vals)
    q_rng = q_max - q_min or 1
    e_rng = e_max - e_min or 1

    sp.bind_colors(ARCH_COLORS)
    main_scatter = sp.scatter(
        "Qualite vs log(Emissions) — 14 architectures",
        x=q_vals, y=e_vals, labels=labels_m, groups=archs_m,
        x_label="Score qualite /100", y_label="log10 gCO2e / inference",
        width=SW, height=SH, bg_color="#ffffff", palette=PALETTE,
    ).glow(COMPLEX_C).no_select()
    sp.clear_color_bindings()

    R_MINI = 435
    MINI_W, MINI_H = 168, 126

    cv = sp.Canvas(CW, CH, bg="#ffffff")
    cv.circle(cx=CCX, cy=CCY, r=R_MINI - MINI_W // 2 - 20,
              fill="none", stroke=INDIGO + "0c", stroke_width=1, opacity=1.0)
    cv.circle(cx=CCX, cy=CCY, r=R_MINI + MINI_W // 2 + 20,
              fill="none", stroke=INDIGO + "08", stroke_width=1, opacity=1.0)
    cv.place(main_scatter, x=SX, y=SY, w=SW, h=SH)

    N = len(rows_m)
    for i, r in enumerate(rows_m):
        angle_deg = -90 + i * (360 / N)
        rad = math.radians(angle_deg)
        cos_a, sin_a = math.cos(rad), math.sin(rad)

        mini_cx = CCX + R_MINI * cos_a
        mini_cy = CCY + R_MINI * sin_a
        mini_x  = round(mini_cx - MINI_W / 2)
        mini_y  = round(mini_cy - MINI_H / 2)

        q  = float(r["mean_quality_score"])
        e  = math.log10(max(float(r["mean_emissions_gco2e"]), 0.001))
        px = SX + PAD_L + (q - q_min) / q_rng * IW
        py = SY + PAD_T + (1 - (e - e_min) / e_rng) * IH

        col       = ARCH_COLORS.get(r["architecture"], FABRICATION)
        half_diag = math.sqrt((MINI_W / 2) ** 2 + (MINI_H / 2) ** 2)
        ax = mini_cx - cos_a * (half_diag + 4)
        ay = mini_cy - sin_a * (half_diag + 4)
        hg = f"sat_{i}"

        cv.line(x1=round(px), y1=round(py), x2=round(ax), y2=round(ay),
                color=col + "4a", width=1.2, dash="2 5", hover_group=hg)
        cv.circle(cx=round(px), cy=round(py), r=5,
                  fill=col, stroke="#ffffff", stroke_width=1.5, opacity=0.92,
                  hover_group=hg)

        mid  = r["model_id"]
        evts = model_events.get(mid, [])
        if len(evts) >= 3:
            ex  = [p[0] for p in evts]
            ey  = [p[1] for p in evts]
            grp = aa(r["model_family"])
            sp.bind_colors({grp: col})
            mini = sp.scatter(
                "",
                x=ex, y=ey,
                labels=[grp] * len(ex),
                groups=[grp] * len(ex),
                width=MINI_W, height=MINI_H,
                bg_color="#ffffff", palette=PALETTE,
            ).no_axes().no_title().hide_grid().no_legend().no_background().no_hover()
            sp.clear_color_bindings()
            cv.place(mini, x=mini_x, y=mini_y, w=MINI_W, h=MINI_H, group=hg)
        else:
            cv.circle(cx=round(mini_cx), cy=round(mini_cy), r=18,
                      fill=col + "22", stroke=col + "66", stroke_width=1, opacity=1.0,
                      hover_group=hg)

        name  = aa(r["model_family"])
        lbl_y = mini_y - 9 if sin_a < -0.1 else mini_y + MINI_H + 14
        cv.text(content=name, x=round(mini_cx), y=lbl_y,
                size=8.5, color=col, anchor="middle", weight="bold")

    cv.text(
        content="C O N S T E L L A T I O N   D E   M O D E L E S",
        x=CCX, y=28, size=11, color="#101820",
        anchor="middle", weight="bold", letter_spacing=3,
    )
    cv.text(
        content="distribution evenementielle · qualite vs log(emissions) · 14 architectures",
        x=CCX, y=50, size=8, color="#64748b", anchor="middle",
    )
    cv.text(
        content="chaque satellite : jusqu'a 60 evenements reels de ce modele",
        x=CCX, y=CH - 16, size=7.5, color="#94a3b8", anchor="middle",
    )
    return cv.build()
