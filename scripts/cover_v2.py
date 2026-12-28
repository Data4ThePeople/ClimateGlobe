"""Cover for climate-globe in the new site design: words on the left, the globe on the right, on white.

Same data and same view as the first cover (the globe's #hero=1 mode): the latest month in the
data compared with the 1880-1900 average, centered on 25 W, 18 N, from the saved file the live globe reads (dist/data/mMM.gz). Nothing is downloaded.

    .venv/bin/python scripts/cover_v2.py
"""
import calendar
import gzip
import json
import struct
import os
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import shapefile  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
import d4tp_chart_style as d4  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SLUG = "climate-globe"
OUT = ROOT / "posts" / SLUG / "images" / "v2" / f"{SLUG}-hero-1680x1080.png"
LON0, LAT0 = np.deg2rad(-25), np.deg2rad(18)
META = json.loads((ROOT / "data" / "work" / "meta.json").read_text())
MONTH, YEAR, RANGE = META["latest_month"], META["latest_year"], 6
WHEN = f"{calendar.month_name[MONTH]} {YEAR}"
# Below and above a middle value: D4TP blue and dark orange around the neutral gray, a darker step past 4 degrees.
DARK_ORANGE = "#8a3d00"
CMAP = LinearSegmentedColormap.from_list("anomaly", [
    (0, d4.ACCENT_PRESS), (1 / 6, d4.DIVERGING[2]), (0.5, d4.DIVERGING[1]), (5 / 6, d4.DIVERGING[0]), (1, DARK_ORANGE)])
BLUE = d4.ACCENT
d4.use()
plt.rcParams["text.parse_math"] = False
W, H = 1680, 1080


def px(size):
    """Font size in points for a size in pixels."""
    return size * 72 / d4.DPI


def cover_figure(kicker, headline, subline):
    """The Step 2d cover: words in the left column. Returns the figure and a helper that places axes by pixels from the top left."""
    fig = plt.figure(figsize=(W / d4.DPI, H / d4.DPI), dpi=d4.DPI)
    y = (H - (40 + 62 + 76 * len(headline) + 26 + 48 * len(subline))) // 2 - 20
    fig.add_artist(plt.Rectangle((140 / W, 1 - (y + 8) / H), 64 / W, 8 / H, color=BLUE, transform=fig.transFigure))

    def t(y, s, size, font, c, w):
        fig.text(140 / W, 1 - y / H, s, fontsize=px(size), family=font, color=c, fontweight=w, va="top")
    t(y + 40, kicker, 30, "Inter", BLUE, "semibold")
    y += 102
    for s in headline:
        t(y, s, 64, "Schibsted Grotesk", d4.TEXT, "bold")
        y += 76
    y += 26
    for s in subline:
        t(y, s, 36, "Inter", d4.TEXT_MUTED, "normal")
        y += 48
    t(H - 138, "Data 4 The People", 28, "Inter", d4.TEXT, "semibold")

    def axes(x, y, w, h):
        ax = fig.add_axes([x / W, 1 - (y + h) / H, w / W, h / H])
        ax.grid(False)
        return ax
    return fig, axes


def load():
    b = gzip.decompress((ROOT / "dist" / "data" / f"m{MONTH:02d}.gz").read_bytes())
    assert b[:4] == b"CGM1"
    n, first, h, w = struct.unpack("<HHHH", b[4:12])
    q = np.frombuffer(b[12:12 + n * h * w], np.uint8).reshape(n, h, w)[YEAR - first]
    x = np.where(q == 0, np.nan, (q.astype(float) - 128) / 10)
    # the average of the drawn map has to match the one the globe page shows
    area = np.cos(np.deg2rad(np.arange(-89, 90, 2)))[:, None] * np.ones((1, w))
    ok = ~np.isnan(x)
    mean = (x * area)[ok].sum() / area[ok].sum()
    s = json.loads((ROOT / "data" / "work" / "stats.json").read_text())[str(MONTH)]["single"][YEAR - first]
    got = (round(mean, 2), round(s["mean"], 2), round(100 * s["land"]), round(100 * s["pop"]))
    assert abs(got[0] - got[1]) <= 0.011, got
    print(WHEN + ": mean %.2f; saved stats %.2f, land %d%%, people %d%%" % got)
    return x


def sample(x, lat, lon):
    """Bilinear over the 2-degree cells, skipping missing ones, as the live globe does."""
    r, c = (lat + 89) / 2, (lon + 179) / 2
    r0, c0 = np.floor(r).astype(int), np.floor(c).astype(int)
    num, den = np.zeros(lat.shape), np.zeros(lat.shape)
    for dr in (0, 1):
        for dc in (0, 1):
            v = x[np.clip(r0 + dr, 0, 89), (c0 + dc) % 180]
            k = np.where(np.isnan(v), 0, np.abs(1 - dr - (r - r0)) * np.abs(1 - dc - (c - c0)))
            num += np.nan_to_num(v) * k
            den += k
    return np.where(den >= 0.5, num / np.where(den > 0, den, 1), np.nan)


def lines(layer):
    """Shapefile lines on the visible half of the globe."""
    for s in shapefile.Reader(str(ROOT / "data" / "raw" / layer / f"{layer}.shp")).shapes():
        p = np.array(s.points)
        for a, b in zip(s.parts, [*s.parts[1:], len(p)]):
            lon, lat = np.deg2rad(p[a:b, 0]) - LON0, np.deg2rad(p[a:b, 1])
            z = np.sin(LAT0) * np.sin(lat) + np.cos(LAT0) * np.cos(lat) * np.cos(lon)
            X, Y = np.cos(lat) * np.sin(lon), np.cos(LAT0) * np.sin(lat) - np.sin(LAT0) * np.cos(lat) * np.cos(lon)
            yield np.where(z > 0, X, np.nan), np.where(z > 0, Y, np.nan)


def main():
    x = load()
    fig, axes = cover_figure("INTERACTIVE GLOBE", ["How much", "warmer is", "each part of", "the world?"],
                             [f"{WHEN} against", "the 1880-1900 average"])
    size, left, top = 780, 770, 90
    ax = axes(left, top, size, size)
    n = size * 3
    g = (np.arange(n) + 0.5) / n * 2 - 1
    X, Y = np.meshgrid(g, g[::-1])
    r2 = X ** 2 + Y ** 2
    Z = np.sqrt(np.clip(1 - r2, 0, None))
    lat = np.arcsin(np.clip(Y * np.cos(LAT0) + Z * np.sin(LAT0), -1, 1))
    lon = LON0 + np.arctan2(X, Z * np.cos(LAT0) - Y * np.sin(LAT0))
    v = sample(x, np.rad2deg(lat), (np.rad2deg(lon) + 180) % 360 - 180)
    print("on this side of the globe: %.1f to %.1f degrees" % (np.nanmin(v[r2 < 1]), np.nanmax(v[r2 < 1])))
    rgb = CMAP((np.nan_to_num(v) + RANGE) / (2 * RANGE))
    rgb[np.isnan(v)] = matplotlib.colors.to_rgba(d4.CONTEXT)
    rgb[r2 > 1] = matplotlib.colors.to_rgba(d4.BG)
    ax.imshow(rgb, extent=(-1, 1, -1, 1), interpolation="antialiased")
    for layer, lw, a in (("ne_110m_admin_0_boundary_lines_land", 0.35, 0.45), ("ne_110m_coastline", 0.8, 0.9)):
        for a_x, a_y in lines(layer):
            ax.plot(a_x, a_y, color=d4.TEXT, lw=lw, alpha=a)
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, ec=d4.TEXT_MUTED, lw=0.8))
    ax.set_xlim(-1.004, 1.004)
    ax.set_ylim(-1.004, 1.004)
    ax.axis("off")

    lg = axes(left + 30, 925, 520, 24)
    lg.imshow(np.linspace(0, 1, 600)[None], cmap=CMAP, aspect="auto", extent=(-RANGE, RANGE, 0, 1))
    lg.set_yticks([])
    lg.set_xticks([-6, -3, 0, 3, 6], ["\u22126\u00b0C", "\u22123", "0", "+3", "+6\u00b0C"], fontsize=px(28))
    lg.tick_params(pad=4)
    lg.spines["bottom"].set_visible(False)
    for at, ha, s, c in ((-RANGE, "left", "Cooler", BLUE), (RANGE, "right", "Warmer", d4.SERIES_TEXT[6])):
        lg.annotate(s, (at, 1), xytext=(0, 3), textcoords="offset points", ha=ha, va="bottom", fontsize=px(30), color=c,
                    fontweight="semibold")
    fig.add_artist(plt.Rectangle(((left + 630) / W, 1 - 949 / H), 36 / W, 24 / H, color=d4.CONTEXT, lw=0, transform=fig.transFigure))
    fig.text((left + 678) / W, 1 - 937 / H, "No data", fontsize=px(28), color=d4.TEXT_MUTED, va="center")
    d4.save(fig, OUT)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
