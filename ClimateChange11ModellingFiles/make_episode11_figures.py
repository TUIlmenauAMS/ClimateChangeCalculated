#!/usr/bin/env python3
"""Figures for Climate Change Calculated / Klimawandel Nachgerechnet Episode 11.

Sources (see description.md for full citations):
- NHTSA 2024 fatality rate: 1.19 per 100 million VMT
- Destatis / BASt 2024: 2,770 fatalities; ~3.8 per billion vehicle-km
- Tesla Vehicle Safety Report (rolling 12 months, mid-2026):
  FSD Supervised 5.69 million miles / major collision
  Tesla manual with active safety 2.08 million
  Tesla's estimated US average 0.70 million
- IIHS 2026 Waymo study: 1.28 vs 4.06 police-reportable crashes per million miles
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
import matplotlib.patheffects as pe

OUT = Path(__file__).resolve().parent / "fig"
OUT.mkdir(exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.grid": False,
    "savefig.dpi": 180,
    "savefig.bbox": "tight",
})

NAVY = "#0B3D5C"
TEAL = "#1A7A6D"
GOLD = "#C47B17"
RED = "#B23A2F"
GRAY = "#5A6570"
LIGHT = "#E8EEF2"
GREEN = "#2E7D4F"


def save(fig, name):
    path = OUT / name
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    print("wrote", path)


def fig_sae_levels():
    fig, ax = plt.subplots(figsize=(11.2, 5.2))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.2)
    ax.axis("off")
    ax.set_title("SAE J3016 — who is responsible?", fontsize=16, color=NAVY, pad=8, loc="left")

    levels = [
        (0, "L0", "No automation", "Human", "Human"),
        (1, "L1", "Assistance", "Human", "Human"),
        (2, "L2", "Partial", "Human", "Human\n(supervises)"),
        (3, "L3", "Conditional", "System\nin ODD", "System,\nhuman fallback"),
        (4, "L4", "High", "System\nin ODD", "System\nin domain"),
        (5, "L5", "Full", "System\neverywhere", "System"),
    ]
    # legal jump between L2 and L3
    ax.axvspan(5.95, 12, color="#E8F4EF", zorder=0)
    ax.axvspan(0, 5.95, color="#F7F1E8", zorder=0)
    ax.text(3.0, 5.85, "Driver remains legally responsible", ha="center", fontsize=10, color=GOLD, fontweight="bold")
    ax.text(9.0, 5.85, "System responsible while engaged", ha="center", fontsize=10, color=TEAL, fontweight="bold")

    for i, (lv, code, name, drives, monitors) in enumerate(levels):
        x = 0.35 + i * 1.92
        color = TEAL if lv >= 3 else GOLD
        box = FancyBboxPatch((x, 1.35), 1.72, 4.15, boxstyle="round,pad=0.04,rounding_size=0.12",
                             facecolor="white", edgecolor=color, linewidth=2, zorder=2)
        ax.add_patch(box)
        ax.text(x + 0.86, 4.95, code, ha="center", va="center", fontsize=18, fontweight="bold", color=color)
        ax.text(x + 0.86, 4.35, name, ha="center", va="center", fontsize=10, color=NAVY)
        ax.text(x + 0.86, 3.35, "Drives:\n" + drives, ha="center", va="center", fontsize=8.5, color=GRAY)
        ax.text(x + 0.86, 2.05, "Monitors:\n" + monitors, ha="center", va="center", fontsize=8.5, color=GRAY)

    ax.annotate("", xy=(6.15, 0.85), xytext=(5.75, 0.85),
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=2))
    ax.text(6.0, 0.35, "The legally important jump", ha="center", fontsize=10, color=NAVY, fontweight="bold")
    save(fig, "sae_levels.png")


def fig_product_classes():
    fig, ax = plt.subplots(figsize=(11.2, 5.4))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.4)
    ax.axis("off")
    ax.set_title("Four different products, often mixed up in headlines", fontsize=15, color=NAVY, pad=6, loc="left")

    cards = [
        (0.3, GOLD, "Level 2  highway", "Autopilot / Travel Assist\nBlueCruise / Super Cruise",
         "Lane keep + adaptive cruise\nCan follow a lane\nCannot turn at junctions"),
        (3.25, "#C45A12", "Level 2  city", "Tesla FSD (Supervised)\nXPeng NGP, Huawei ADS",
         "Turns, lights, stops\nDriver must supervise\nUpdate on existing cars"),
        (6.2, TEAL, "Level 3  highway", "Mercedes Drive Pilot\nBMW Personal Pilot L3",
         "Eyes-off in a narrow ODD\nMaker takes liability\nSpeed / weather / road limits"),
        (9.15, NAVY, "Level 4  robotaxi", "Waymo, Tesla Cybercab\nBaidu, Zoox\nAurora (freight)",
         "No driver in the car\nGeofenced cities\nA fleet, not a private car"),
    ]
    for x, color, title, examples, body in cards:
        box = FancyBboxPatch((x, 0.45), 2.75, 5.4, boxstyle="round,pad=0.05,rounding_size=0.12",
                             facecolor="white", edgecolor=color, linewidth=2.2)
        ax.add_patch(box)
        ax.add_patch(Rectangle((x, 4.95), 2.75, 0.9, facecolor=color, edgecolor="none"))
        ax.text(x + 1.375, 5.4, title, ha="center", va="center", fontsize=11, color="white", fontweight="bold")
        ax.text(x + 1.375, 4.15, examples, ha="center", va="center", fontsize=9, color=NAVY)
        ax.text(x + 1.375, 2.15, body, ha="center", va="center", fontsize=9, color=GRAY, linespacing=1.45)
    save(fig, "product_classes.png")


def fig_safety_miles():
    # Tesla-reported miles per major (airbag) collision, rolling 12 months ~ mid-2026
    labels = [
        "FSD (Supervised)",
        "Same Teslas,\nmanual + AEB",
        "US average\n(Tesla estimate)",
    ]
    miles = np.array([5.690675, 2.076014, 0.698781])  # millions
    colors = [TEAL, NAVY, GRAY]

    fig, ax = plt.subplots(figsize=(10.4, 5.4))
    y = np.arange(len(labels))
    bars = ax.barh(y, miles, color=colors, height=0.62, edgecolor="none")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=11)
    ax.set_xlabel("Million miles per major collision (Tesla definition: airbag-level)", fontsize=10)
    ax.set_xlim(0, 7.2)
    ax.invert_yaxis()
    fig.subplots_adjust(left=0.22)
    for bar, v in zip(bars, miles):
        ax.text(v + 0.12, bar.get_y() + bar.get_height() / 2, f"{v:.2f} M",
                va="center", fontsize=12, fontweight="bold", color=NAVY)
    ax.set_title("Tesla's own numbers — and the fairer comparison", fontsize=15, color=NAVY, loc="left")
    ax.text(0, -0.85,
            "Headline 8× vs US average. Vs the same cars driven manually: about 2.7×.\n"
            "Independent researchers (Reuters / UMTRI) warn that crash-type matching still matters.",
            fontsize=9, color=GRAY, transform=ax.get_xaxis_transform(), va="top")
    fig.tight_layout()
    save(fig, "safety_tesla_miles.png")


def fig_safety_waymo():
    fig, ax = plt.subplots(figsize=(10.4, 5.2))
    cats = ["Police-reportable\ncrashes\n(IIHS, 4 cities)", "Injury crashes\n(IIHS)", "Serious / fatal\ninjuries\n(Waymo, 220 M mi)"]
    remain = [32, 19, 6]  # 68% fewer, 81% fewer, 94% fewer
    human_bar = [100, 100, 100]
    x = np.arange(len(cats))
    w = 0.36
    ax.bar(x - w / 2, human_bar, w, color=GRAY, label="Matched human drivers = 100")
    ax.bar(x + w / 2, remain, w, color=TEAL, label="Waymo Driver (driverless)")
    ax.set_xticks(x)
    ax.set_xticklabels(cats, fontsize=10)
    ax.set_ylabel("Relative crash involvement (human = 100)")
    ax.set_ylim(0, 125)
    ax.set_title("Level 4, independently studied: Waymo vs humans in the same cities", fontsize=13.5, color=NAVY, loc="left")
    for i, v in enumerate(remain):
        ax.text(i + w / 2, v + 3, f"−{100-v}%", ha="center", fontsize=11, fontweight="bold", color=TEAL)
    ax.legend(frameon=False, loc="upper right")
    fig.subplots_adjust(bottom=0.22)
    fig.text(0.08, 0.04, "IIHS 2026: 50 million driverless miles, 2021–2024, SF / Phoenix / LA / Austin.  "
             "Waymo Safety Impact through Mar 2026: 220 million fully autonomous miles (company analysis).",
             fontsize=8.5, color=GRAY)
    save(fig, "safety_waymo.png")


def fig_fatality_baseline():
    fig, ax = plt.subplots(figsize=(10.4, 5.0))
    countries = ["United States\n2024", "Germany\n2024"]
    # per billion vehicle-km
    rates = [7.39, 3.8]
    colors = [GOLD, TEAL]
    bars = ax.bar(countries, rates, color=colors, width=0.45, edgecolor="none")
    ax.set_ylabel("Road fatalities per billion vehicle-kilometres")
    ax.set_title("The human baseline we should compare against", fontsize=15, color=NAVY, loc="left")
    ax.set_ylim(0, 9.5)
    notes = ["NHTSA: 1.19 / 100 million miles", "BASt / Destatis ≈ 3.8 / 10⁹ km"]
    for b, v, note in zip(bars, rates, notes):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.25, f"{v:.1f}", ha="center",
                fontsize=16, fontweight="bold", color=NAVY)
        ax.text(b.get_x() + b.get_width() / 2, v - 0.45, note, ha="center", va="top",
                fontsize=8.5, color="white")
    ax.text(0.5, -0.18, "US 2024: 39,254 deaths. Germany 2024: 2,770 deaths. Same physics, different roads, speeds, and mix.",
            transform=ax.transAxes, ha="center", fontsize=9, color=GRAY)
    fig.tight_layout()
    save(fig, "fatality_baseline.png")


def fig_one_trip():
    """Slide 16: what 1000 miles without a critical moment can (and cannot) tell us.
    Rule of three: zero events in n miles -> 95 % upper bound of the rate ~ 3/n (Poisson)."""
    miles = 1000
    ub = -np.log(0.05) / miles          # 2.996e-3 per mile
    exp_major_us = miles / 698781        # Tesla's US-average estimate, miles per major collision
    exp_fatal_us = miles * 1.19e-8       # NHTSA 2024

    fig, ax = plt.subplots(figsize=(10.6, 5.6))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6.2)
    ax.set_title("1000 miles of FSD, zero critical moments: what does that tell us?",
                 fontsize=15, color=NAVY, loc="left", pad=8)

    rows = [
        (4.35, TEAL, "My observation (1000 miles, Level 2, supervised)",
         "0 critical interventions (situations where I had to step in), 0 near-misses. Takeover: parking only.\nSmooth, confident, professional-style driving; it felt safe and relaxing.",
         "0 / 1000 mi"),
        (2.45, GOLD, "Rule of three: 95 % upper bound for critical moments",
         r"$P(0\ \mathrm{events}) = e^{-\lambda n} = 0.05 \;\Rightarrow\; \lambda \leq 3/n$, i.e. 3 per 1000 miles"
         "\nWith 95 % confidence: fewer than about 1 critical moment per 333 miles.",
         "\u2264 1 / 333 mi"),
        (0.55, NAVY, "What 1000 miles cannot show: the crash rate",
         f"US-average major crash: 1 per 0.70 million miles \u2192 expected {exp_major_us:.4f} crashes in 1000 miles.\n"
         f"US fatality: 1.19 per 10\u2078 miles \u2192 expected {exp_fatal_us:.6f} deaths. Zero was expected anyway.",
         "needs millions\nof miles"),
    ]
    for y, col, label, body, value in rows:
        ax.add_patch(FancyBboxPatch((0.2, y), 9.6, 1.6, boxstyle="round,pad=0.03,rounding_size=0.08",
                                    facecolor=LIGHT, edgecolor="none"))
        ax.add_patch(Rectangle((0.2, y), 0.12, 1.6, facecolor=col, edgecolor="none"))
        ax.text(0.5, y + 1.35, label, fontsize=12.5, color=col, fontweight="bold", va="top")
        ax.text(0.5, y + 0.12, body, fontsize=10.5, color=NAVY, va="bottom", linespacing=1.5)
        ax.text(9.6, y + 1.3, value, fontsize=17 if "\n" not in value else 12.5, color=col,
                fontweight="bold", ha="right", va="top")
    save(fig, "one_trip_probability.png")


# ---------------------------------------------------------------- Europe map
# Status 4 Dec 2026 (sources: RDW; national authorities; Tesla Mag tracker updated
# 4 Dec 2026; Reuters 4 Dec 2026).
APPROVED_2026 = {  # national recognition of the Dutch RDW provisional approval (10 Apr 2026)
    "Netherlands": ("NL", "10 Apr"),
    "Lithuania": ("LT", "20 May"),
    "Estonia": ("EE", "29 May"),
    "Denmark": ("DK", "9 Jun"),
    "Belgium": ("BE", "10 Jun"),
    "Slovenia": ("SI", "7 Sep"),
    "Czechia": ("CZ", "21 Sep"),
    "Croatia": ("HR", "29 Sep"),
    "Slovakia": ("SK", "16 Oct"),
    "Latvia": ("LV", "26 Oct"),
    "Finland": ("FI", "10 Nov"),
    "Italy": ("IT", "19 Nov"),
}
VOTE_YES_ANNOUNCED = {"France": ("FR", "4 Dec")}  # says it will vote yes on 15 Dec 2026
UNDER_REVIEW = {"Germany": ("DE", ""), "Sweden": ("SE", "")}
EU27 = ["Austria", "Belgium", "Bulgaria", "Croatia", "Cyprus", "Czechia", "Denmark", "Estonia",
        "Finland", "France", "Germany", "Greece", "Hungary", "Ireland", "Italy", "Latvia",
        "Lithuania", "Luxembourg", "Malta", "Netherlands", "Poland", "Portugal", "Romania",
        "Slovakia", "Slovenia", "Spain", "Sweden"]
SHP = Path(__file__).resolve().parent / "data" / "ne_110m_admin_0_countries.shp"


def _draw_country(ax, shape, **kw):
    from matplotlib.patches import Polygon
    pts = shape.points
    parts = list(shape.parts) + [len(pts)]
    for i in range(len(parts) - 1):
        ring = pts[parts[i]:parts[i + 1]]
        ax.add_patch(Polygon(ring, closed=True, **kw))


def fig_europe_fsd():
    """Schematic EU map of Tesla Assisted Driving (FSD Supervised) approvals, status 4 Dec 2026."""
    import shapefile
    sf = shapefile.Reader(str(SHP))
    fields = [f[0] for f in sf.fields[1:]]
    shapes = []
    pops = {}
    for sr in sf.iterShapeRecords():
        d = dict(zip(fields, sr.record))
        name = d["ADMIN"]
        shapes.append((name, sr.shape))
        pops[name] = float(d.get("POP_EST") or 0)
    eu_pop = sum(pops.get(c, 0) for c in EU27)
    appr_pop = sum(pops.get(c, 0) for c in APPROVED_2026)
    fr_pop = pops.get("France", 0)

    fig = plt.figure(figsize=(11.6, 6.3))
    ax = fig.add_axes([0.0, 0.08, 0.64, 0.84])
    side = fig.add_axes([0.65, 0.08, 0.35, 0.84])
    side.axis("off")
    side.set_xlim(0, 1)
    side.set_ylim(0, 1)
    for name, shp in shapes:
        if name in APPROVED_2026:
            col = TEAL
        elif name in VOTE_YES_ANNOUNCED:
            col = "#8DBF6A"
        elif name in UNDER_REVIEW:
            col = GOLD
        else:
            col = "#D5DDE3"
        _draw_country(ax, shp, facecolor=col, edgecolor="white", linewidth=0.4)
    ax.set_xlim(-11, 31)
    ax.set_ylim(36, 71)
    ax.set_aspect(1.6)
    ax.axis("off")
    ax.set_title("Tesla Assisted Driving (FSD Supervised) in the EU \u2014 4 December 2026",
                 fontsize=15, color=NAVY, loc="left")
    from matplotlib.patches import Patch
    side.legend(handles=[
        Patch(facecolor=TEAL, label="Approved nationally (12 EU states)"),
        Patch(facecolor="#8DBF6A", label="Announced it will vote yes on 15 Dec (France)"),
        Patch(facecolor=GOLD, label="Under review (Germany, Sweden)"),
        Patch(facecolor="#D5DDE3", label="No national approval yet"),
    ], loc="upper left", bbox_to_anchor=(0.0, 1.0), frameon=True,
       fancybox=False, framealpha=0.95, edgecolor="#D5DDE3", fontsize=9)

    # chronological order in two columns
    chrono = [("Netherlands", "10 Apr"), ("Lithuania", "20 May"), ("Estonia", "29 May"),
              ("Denmark", "9 Jun"), ("Belgium", "10 Jun"), ("Slovenia", "7 Sep"),
              ("Czechia", "21 Sep"), ("Croatia", "29 Sep"), ("Slovakia", "16 Oct"),
              ("Latvia", "26 Oct"), ("Finland", "10 Nov"), ("Italy", "19 Nov")]
    y0 = 0.66
    side.text(0.0, y0, "National approvals / recognitions, 2026", fontsize=9.5,
              color=NAVY, fontweight="bold")
    for i, (c, dt) in enumerate(chrono):
        col = i // 6
        row = i % 6
        side.add_patch(Rectangle((0.0 + col * 0.5, y0 - 0.075 - row * 0.052), 0.018, 0.028,
                                 facecolor=TEAL, edgecolor="none"))
        side.text(0.03 + col * 0.5, y0 - 0.061 - row * 0.052, f"{c}   {dt}",
                  fontsize=8.5, color=NAVY, va="center")

    # EU vote box
    share = 100 * appr_pop / eu_pop
    share_fr = 100 * (appr_pop + fr_pop) / eu_pop
    side.add_patch(FancyBboxPatch((0.0, 0.0), 0.98, 0.25, boxstyle="round,pad=0.01,rounding_size=0.02",
                                  facecolor="#F3F6F8", edgecolor=NAVY, lw=1.2))
    side.text(0.03, 0.21, "EU-wide decision: TCMV, 15 Dec 2026", fontsize=9.5, color=NAVY,
              fontweight="bold", va="center")
    side.text(0.03, 0.125,
              f"Qualified majority: 15 of 27 states\nand 65% of the EU population.\n"
              f"12 approving states: ~{share:.0f}% of population;\nwith France: ~{share_fr:.0f}%.",
              fontsize=8.5, color=NAVY, va="center")

    ax.text(0.0, -0.03,
            "Dutch RDW provisional EU type approval 10 Apr 2026 (Art. 39 Reg. (EU) 2018/858); other states recognise it nationally.",
            transform=ax.transAxes, fontsize=8.5, color=GRAY)
    save(fig, "europe_fsd_map.png")


def fig_regulations():
    fig, ax = plt.subplots(figsize=(11.2, 5.6))
    ax.axis("off")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.4)
    ax.set_title("The rulebook, in one picture", fontsize=16, color=NAVY, loc="left")

    rows = [
        (4.7, "UN R171  DCAS", "Level 2  driver assistance", "Driver is the driver.\nSeries 02 (~27 Dec 2026): supervised city manoeuvres.", TEAL),
        (3.45, "UN R157  ALKS", "Level 3  highway", "Eyes off in a narrow motorway ODD, up to 130 km/h.", GOLD),
        (2.2, "EU 2022/1426  ADS", "Level 4  limited series", "Driverless in a defined area; national operating permit.", NAVY),
        (0.95, "Germany StVG + AFGBV", "L3 on roads; L4 in a zone", "First EU country with a Level 4 operating law (2021/22).\nGlobal: UN GTR No. 26 on ADS (June 2026).", GRAY),
    ]
    ax.text(0.3, 5.85, "Instrument", fontsize=9, color=GRAY)
    ax.text(4.3, 5.85, "What it covers", fontsize=9, color=GRAY)
    ax.text(7.6, 5.85, "Engineering meaning", fontsize=9, color=GRAY)
    for y, left, mid, right, col in rows:
        ax.add_patch(FancyBboxPatch((0.2, y), 11.5, 1.1, boxstyle="round,pad=0.03,rounding_size=0.08",
                                    facecolor=LIGHT, edgecolor="none"))
        ax.add_patch(Rectangle((0.2, y), 0.12, 1.1, facecolor=col, edgecolor="none"))
        ax.text(0.5, y + 0.55, left, va="center", fontsize=12, color=NAVY, fontweight="bold")
        ax.text(4.3, y + 0.55, mid, va="center", fontsize=11, color=NAVY)
        ax.text(7.6, y + 0.55, right, va="center", fontsize=10, color=GRAY)
    save(fig, "regulations.png")


def fig_camera_lidar():
    fig, ax = plt.subplots(figsize=(11.0, 5.2))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.set_title("Sensors: physics, not branding", fontsize=16, color=NAVY, loc="left")

    def card(x, title, body, color):
        ax.add_patch(FancyBboxPatch((x, 0.5), 3.0, 4.7, boxstyle="round,pad=0.05,rounding_size=0.12",
                                    facecolor="white", edgecolor=color, lw=2))
        ax.add_patch(Rectangle((x, 4.45), 3.0, 0.75, facecolor=color, edgecolor="none"))
        ax.text(x + 1.5, 4.82, title, ha="center", va="center", fontsize=13, color="white", fontweight="bold")
        ax.text(x + 1.5, 2.4, body, ha="center", va="center", fontsize=10, color=NAVY, linespacing=1.5)

    card(0.3, "Cameras",
         "Photons → image\nCheap, high resolution\nColor, signs, lights\nFails in fog / glare\nHumans: two eyes",
         TEAL)
    card(3.5, "Radar / lidar",
         "Time of flight → range\nWorks in dark / rain better\nDirect 3-D geometry\nCost, moving parts, data\nRedundancy for Level 4",
         GOLD)
    card(6.7, "Fusion",
         "Wiener-style idea:\nweight each sensor\nby its signal-to-noise\nMore sensors help\nonly if they add\nindependent information",
         NAVY)
    save(fig, "camera_lidar.png")


def _merc(lon, lat):
    import math
    R = 6378137.0
    lon = np.asarray(lon, dtype=float)
    lat = np.asarray(lat, dtype=float)
    return R * np.radians(lon), R * np.log(np.tan(np.pi / 4 + np.radians(lat) / 2))


def fig_california_route():
    """Accurate map of the Oct 2025 trip. Land: OpenStreetMap simplified land polygons
    (data/bayarea_land_3857.json, extracted from osmdata.openstreetmap.de, ODbL)."""
    import json
    from matplotlib.path import Path as MPath
    from matplotlib.patches import PathPatch

    data = json.load(open(Path(__file__).resolve().parent / "data" / "bayarea_land_3857.json"))
    fig, ax = plt.subplots(figsize=(6.4, 8.0))
    ax.set_facecolor("#DCEBF5")
    for p in data["polys"]:
        verts, codes = [], []
        for ring in p["ext"] + p["holes"]:
            verts += ring
            codes += [MPath.MOVETO] + [MPath.LINETO] * (len(ring) - 2) + [MPath.CLOSEPOLY]
        ax.add_patch(PathPatch(MPath(verts, codes), facecolor="#F4F1EA", edgecolor="#9DB3C2", lw=0.6, zorder=1))

    # Stops, in the order driven (WGS84)
    stops = [
        ("SFO", 37.6213, -122.3790),
        ("Asilomar", 36.6186, -121.9330),
        ("Santa Cruz", 36.9741, -122.0308),
        ("Stanford", 37.4275, -122.1697),
        ("Burlingame", 37.5841, -122.3661),
        ("Berkeley", 37.8716, -122.2727),
    ]
    # Approximate driving path along main highways (US-101, CA-1, CA-17, I-280, Bay Bridge)
    legs = [
        [(37.6213, -122.3790), (37.55, -122.30), (37.48, -122.22), (37.40, -122.07), (37.34, -121.90),
         (37.22, -121.74), (37.01, -121.57), (36.85, -121.55), (36.68, -121.65), (36.62, -121.80),
         (36.60, -121.89), (36.6186, -121.9330)],
        [(36.6186, -121.9330), (36.60, -121.89), (36.66, -121.81), (36.77, -121.76), (36.86, -121.79),
         (36.93, -121.82), (36.98, -121.92), (36.9741, -122.0308)],
        [(36.9741, -122.0308), (37.05, -122.01), (37.15, -121.99), (37.23, -121.97), (37.30, -122.03),
         (37.36, -122.10), (37.4275, -122.1697)],
        [(37.4275, -122.1697), (37.48, -122.23), (37.55, -122.31), (37.5841, -122.3661)],
        [(37.5841, -122.3661), (37.66, -122.40), (37.73, -122.40), (37.775, -122.395), (37.798, -122.380),
         (37.812, -122.362), (37.822, -122.31), (37.835, -122.29), (37.8716, -122.2727)],
    ]
    for leg in legs:
        lat, lon = zip(*leg)
        x, y = _merc(lon, lat)
        ax.plot(x, y, color="white", lw=6.0, solid_capstyle="round", zorder=3)
        ax.plot(x, y, color=TEAL, lw=3.2, solid_capstyle="round", zorder=4)

    label_pos = {  # (dx, dy) in km, ha
        "SFO": (5, -3, "left"),
        "Asilomar": (-6, 1, "right"),
        "Santa Cruz": (-5, 2, "right"),
        "Stanford": (7, -9, "left"),
        "Burlingame": (-6, 1, "right"),
        "Berkeley": (5, 3, "left"),
    }
    halo = [pe.withStroke(linewidth=4, foreground="white")]
    for i, (name, lat, lon) in enumerate(stops, start=1):
        x, y = _merc(lon, lat)
        if name == "SFO":
            ax.plot(x, y, marker="s", ms=17, color=GOLD, mec="white", mew=1.8, zorder=6)
            ax.text(x, y, "\u2708", ha="center", va="center", fontsize=11, color="white", zorder=7)
            text = "SFO airport\n(start + end)"
        else:
            ax.plot(x, y, marker="o", ms=19, color=NAVY, mec="white", mew=1.8, zorder=6)
            ax.text(x, y, str(i), ha="center", va="center", fontsize=11, color="white",
                    fontweight="bold", zorder=7)
            text = name
        dx, dy, ha = label_pos[name]
        k = 1.25e3  # metres per km at ~37 deg N in Web Mercator
        ax.text(x + dx * k, y + dy * k, text, ha=ha, va="center", fontsize=16, color=NAVY,
                fontweight="bold" if name == "SFO" else "normal", path_effects=halo, zorder=8)

    def place(lon, lat, s, **kw):
        x, y = _merc(lon, lat)
        ax.text(x, y, s, **kw)
    place(-122.62, 37.08, "Pacific\nOcean", fontsize=15, color="#5F8AA6", ha="center", style="italic")
    place(-121.98, 36.80, "Monterey\nBay", fontsize=12, color="#5F8AA6", ha="center", style="italic")
    place(-122.25, 37.665, "SF Bay", fontsize=11, color="#5F8AA6", ha="center", style="italic")
    place(-122.50, 37.80, "San\nFrancisco", fontsize=11, color=GRAY, ha="right", va="center")

    x0, y0 = _merc(-122.90, 36.50)
    x1, y1 = _merc(-121.50, 38.00)
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(True)
        s.set_color("#9DB3C2")
    # scale bar 25 km
    sx, sy = _merc(-122.82, 36.56)
    L = 25e3 / np.cos(np.radians(36.6))
    ax.plot([sx, sx + L], [sy, sy], color=NAVY, lw=3)
    ax.text(sx + L / 2, sy + 2.5e3, "25 km", ha="center", va="bottom", fontsize=11, color=NAVY)
    ax.text(0.99, 0.005, "Map data \u00a9 OpenStreetMap contributors (ODbL)", transform=ax.transAxes,
            ha="right", va="bottom", fontsize=7.5, color=GRAY)
    save(fig, "california_route.png")


def fig_control_loop():
    fig, ax = plt.subplots(figsize=(11.0, 3.6))
    ax.axis("off")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 4)
    ax.set_title("Driving as a control loop", fontsize=15, color=NAVY, loc="left")
    labels = ["1  Perception", "2  Prediction", "3  Planning", "4  Control"]
    bodies = ["What is around me?", "Where will it go?", "Which path is legal\nand safe?", "Steer, torque, brake"]
    colors = [NAVY, TEAL, GOLD, RED]
    for i, (lab, body, col) in enumerate(zip(labels, bodies, colors)):
        x = 0.35 + i * 2.95
        ax.add_patch(FancyBboxPatch((x, 0.7), 2.55, 2.4, boxstyle="round,pad=0.04,rounding_size=0.1",
                                    facecolor="white", edgecolor=col, lw=2))
        ax.text(x + 1.275, 2.45, lab, ha="center", fontsize=13, color=col, fontweight="bold")
        ax.text(x + 1.275, 1.5, body, ha="center", fontsize=11, color=GRAY)
        if i < 3:
            ax.annotate("", xy=(x + 2.7, 1.9), xytext=(x + 2.55, 1.9),
                        arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.8))
    save(fig, "control_loop.png")


def fig_outlook():
    fig, ax = plt.subplots(figsize=(11.0, 5.2))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6.5)
    ax.set_title("Where the technology actually is (December 2026)", fontsize=15, color=NAVY, loc="left")
    items = [
        (4.5, TEAL, "Now", "Supervised Level 2 city driving: 12 EU states allow Tesla Assisted Driving.\nMercedes (KBA approval, 20 Nov) and BMW build Level 2 point-to-point on DCAS.\nLevel 4 robotaxis: Waymo; Tesla Cybercab in Austin since Sep 2026.\nBay Area: Tesla robotaxi rides still have a safety driver."),
        (2.55, GOLD, "Next", "15 Dec 2026: possible EU-wide vote on Tesla Assisted Driving.\nUN R171 Series 02 expected in force ~27 Dec 2026.\nBMW city functions and Mercedes MB.DRIVE ASSIST PRO in Germany: 2027.\nWaymo Munich: fully autonomous service planned for 2027."),
        (0.6, NAVY, "Open", "Who is liable when the driver is bored?\nApples-to-apples crash statistics.\nDoes convenience increase vehicle-kilometres (rebound)?"),
    ]
    for y, col, tag, body in items:
        ax.add_patch(FancyBboxPatch((0.25, y), 9.5, 1.7, boxstyle="round,pad=0.04,rounding_size=0.1",
                                    facecolor="white", edgecolor=col, lw=2))
        ax.add_patch(FancyBboxPatch((0.45, y + 0.55), 1.35, 0.6, boxstyle="round,pad=0.02,rounding_size=0.08",
                                    facecolor=col, edgecolor="none"))
        ax.text(1.12, y + 0.85, tag, ha="center", va="center", fontsize=12, color="white", fontweight="bold")
        ax.text(2.05, y + 0.85, body, va="center", fontsize=11, color=NAVY)
    save(fig, "outlook.png")


def fig_bmw_mercedes():
    """New L2 offers from BMW and Mercedes-Benz (status December 2026)."""
    fig, ax = plt.subplots(figsize=(11.4, 5.9))
    ax.axis("off")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.6)
    ax.set_title("New Level 2 offers from BMW and Mercedes-Benz (December 2026)",
                 fontsize=15, color=NAVY, loc="left")
    cols = [
        (0.25, "#1C69D4", "BMW  \u00b7  Neue Klasse iX3", "Chip: Qualcomm Snapdragon Ride\n(Snapdragon Ride Pilot, co-developed with BMW)", [
            ("Today", "Motorway Assistant: hands off up to 130 km/h,\nlane change confirmed by a glance (DCAS).\nCity Assistant: stop and go at traffic lights."),
            ("Price (DE)", "\u201cAutobahn- & City-Assistent\u201d \u20ac1,450\n(2 years + 2 years free extension)."),
            ("From 2027", "Navigation-guided city functions: turning,\nurban lane changes, roundabouts (DE first)."),
            ("Level 3", "Personal Pilot L3 dropped (Feb 2026)."),
        ]),
        (6.15, "#3A3A3A", "Mercedes-Benz  \u00b7  CLA and more", "Chip/software: NVIDIA DRIVE (EU, US);\nMomenta software in China", [
            ("Approval", "MB.DRIVE ASSIST PRO: KBA approval for\nassisted point-to-point driving, UN R171 DCAS\n(20 Nov 2026) \u2014 first in Germany."),
            ("Timeline", "Early access Stuttgart/Munich from Dec 2026;\norderable in Germany in H1 2027."),
            ("Price", "US: $3,950 for 3 years.\nGermany: not officially announced yet."),
            ("Level 3", "Drive Pilot L3 paused on 2026 S-Class."),
        ]),
    ]
    for x, col, title, chip, rows in cols:
        ax.add_patch(FancyBboxPatch((x, 0.15), 5.6, 5.95, boxstyle="round,pad=0.03,rounding_size=0.1",
                                    facecolor="white", edgecolor=col, lw=2.2))
        ax.add_patch(Rectangle((x, 5.35), 5.6, 0.75, facecolor=col, edgecolor="none"))
        ax.text(x + 2.8, 5.72, title, ha="center", va="center", fontsize=13, color="white", fontweight="bold")
        ax.text(x + 0.25, 4.95, chip, va="center", fontsize=10, color=col, fontweight="bold")
        y = 4.25
        for tag, body in rows:
            ax.add_patch(FancyBboxPatch((x + 0.2, y - 0.42), 1.25, 0.42, boxstyle="round,pad=0.02,rounding_size=0.06",
                                        facecolor=LIGHT, edgecolor="none"))
            ax.text(x + 0.825, y - 0.21, tag, ha="center", va="center", fontsize=8.5, color=NAVY, fontweight="bold")
            ax.text(x + 1.6, y - 0.21, body, va="center", fontsize=9, color=NAVY)
            y -= 1.02
    save(fig, "bmw_mercedes_offers.png")


def fig_robotaxi_price():
    """Gerald's own price comparison, hotel -> UC Berkeley (17/18 Sep 2026)."""
    fig, ax = plt.subplots(figsize=(6.2, 4.6))
    labels = ["Uber Comfort\nElectric", "Tesla\nRobotaxi"]
    vals = [103.49, 81.08]
    bars = ax.bar(labels, vals, color=["#7EC8E3", NAVY], width=0.55)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 2, f"${v:.2f}", ha="center", fontsize=13,
                color=NAVY, fontweight="bold")
    ax.set_ylim(0, 125)
    ax.set_ylabel("Fare (US$)")
    ax.set_title("Hotel \u2192 UC Berkeley: robotaxi vs Uber", fontsize=13, color=NAVY, loc="left")
    ax.annotate("", xy=(1.28, 81.08), xytext=(1.28, 103.49),
                arrowprops=dict(arrowstyle="<->", color=RED, lw=1.6))
    ax.plot([0.275, 1.3], [103.49, 103.49], color=RED, lw=0.8, ls=":")
    ax.text(1.33, 92.3, "\u2212$22.41", ha="left", va="center", fontsize=12, color=RED, fontweight="bold")
    ax.set_xlim(-0.5, 1.75)
    save(fig, "robotaxi_price.png")


def fig_europe_timeline():
    """Europe: approval and regulation timeline, April 2026 - January 2027 (status 4 Dec 2026)."""
    fig, ax = plt.subplots(figsize=(11.8, 6.0))
    ax.axis("off")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.0)
    ax.set_title("Europe: from national recognitions to an EU-wide decision (2026)",
                 fontsize=16, color=NAVY, loc="left")
    periods = [
        (0.15, "April \u2013 June", TEAL, [
            ("10 Apr", "Netherlands (RDW): provisional\nEU type approval, Art. 39", TEAL),
            ("20 May \u2013 10 Jun", "Lithuania, Estonia, Denmark,\nBelgium recognise it", TEAL),
            ("24 Jun", "WP.29 adopts UN R171\nSeries 02 (city DCAS)", NAVY),
        ]),
        (3.12, "July \u2013 September", TEAL, [
            ("1 Jul", "Germany: amended AFGBV\n(Level 4 operating rules) in force", GRAY),
            ("7 \u2013 29 Sep", "Slovenia, Czechia, Croatia", TEAL),
        ]),
        (6.09, "October \u2013 November", TEAL, [
            ("6 Oct", "Germany (BMV): agrees +10%\nspeed cap, backs EU-wide\napproval", GOLD),
            ("16 Oct \u2013 19 Nov", "Slovakia, Latvia, Finland,\nItaly \u2192 12 EU states", TEAL),
            ("20 Nov", "Mercedes MB.DRIVE ASSIST PRO:\nKBA approval (L2, UN R171)", "#3A3A3A"),
        ]),
        (9.06, "December \u2013 January", RED, [
            ("4 Dec", "France announces it will\nvote yes", "#5E9B3A"),
            ("15 Dec", "EU committee (TCMV):\npossible vote", RED),
            ("~27 Dec", "UN R171 Series 02\nexpected in force", NAVY),
        ]),
    ]
    w = 2.8
    for x, title, col, items in periods:
        ax.add_patch(FancyBboxPatch((x, 4.95), w, 0.62, boxstyle="round,pad=0.02,rounding_size=0.08",
                                    facecolor=NAVY, edgecolor="none"))
        ax.text(x + w / 2, 5.26, title, ha="center", va="center", fontsize=12, color="white", fontweight="bold")
        y = 4.7
        for date, text, c in items:
            nlines = text.count("\n") + 1
            h = 0.42 + 0.3 * nlines
            ax.add_patch(FancyBboxPatch((x, y - h), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                                        facecolor="#F3F6F8", edgecolor="none"))
            ax.add_patch(Rectangle((x, y - h), 0.08, h, facecolor=c, edgecolor="none"))
            ax.text(x + 0.2, y - 0.2, date, va="center", fontsize=9.5, color=c, fontweight="bold")
            ax.text(x + 0.2, y - 0.45, text, va="top", fontsize=9, color=NAVY)
            y -= h + 0.22
    save(fig, "europe_timeline.png")



if __name__ == "__main__":
    fig_sae_levels()
    fig_product_classes()
    fig_safety_miles()
    fig_safety_waymo()
    fig_fatality_baseline()
    fig_one_trip()
    fig_europe_fsd()
    fig_regulations()
    fig_camera_lidar()
    fig_california_route()
    fig_control_loop()
    fig_outlook()
    fig_bmw_mercedes()
    fig_robotaxi_price()
    fig_europe_timeline()
    print("done")
