"""ice-canoe-race: Ice Canoe Race, a design of the Québec series.

The picture. Dusk on the St. Lawrence below the old city of Québec. The river fills the lower part of the panel: a
patchwork of broken sheet ice in floes of many sizes, angular with straight broken edges, white to pale blue on top
with only a light glaze of rose from the sky, lilac in shade, a bright rim where the dusk catches the far edge, and a
dark blue side face above the water, with channels and leads of open water between them, deep blue near us with level
streaks of rose, and a strip of gold under the far shore where it mirrors the sky. Behind, the old city stands on its
cliff: old stone houses with steep snowy roofs, chimneys and warm windows, a grand château of our own with steep green
copper roofs and a tall tower (no spires, no crosses, no name), the long wall along the cliff's edge, the dusky cliff
itself, and the lower town's small houses and lamps along its foot. The sky runs from deep blue overhead through
violet and rose to gold behind the roofs.

Something alive. Two racing canoes, long and slim, each with one team of five tiny figures in grey helmets: a
red-orange crew in a cobalt canoe near us, a teal crew in an orange-red canoe further out. Two gulls circle over the
cliff.

The story, once a loop (48 frames at 200 ms), told in 32 poses on the shared three-frame beat (`beat`): of every three
frames two may change and the third holds, so every figure moves in clean sprite steps and no pixel can go on, off and
on again in under 0.6 s. Frame 0: the near crew, out of their cobalt canoe, haul its bow up onto a big floe, its stern
still in the water, while the far canoe is paddled along a channel further out. The near crew run the canoe across the
floe until its bow juts out over the water at the far edge; the whole canoe drops into the water with a splash that
grows, holds and sinks ahead of the bow; they jump in and paddle off to the right, three paddles on our side stroking
together. The teal crew reach the far floe, climb out and run their canoe over it. Both crews race out of the picture,
the river lies quiet for a moment, and both canoes are paddled in again from the left (the next heat), the cobalt one
up to the big floe as the loop joins. The far floes drift slowly downstream, the windows glow steadily and the gulls
circle.

How it is drawn. The still floes are cells of a flattened Voronoi pattern with gaps of water between them and a third
of the cells left open, snapped to whole pixels so their broken edges stay crisp; the far ones are flat angular
slivers sampled four by four a pixel, so they drift by fractions of a pixel without popping; the big and far floes are
drawn by hand, the big one with pressure ridges and cracks across it. Each floe has a lit rim along its far edge and a
blue side one or two rows deep above the water. A canoe is drawn column by column: each column sits on the ice or in
the water, so the bow rides up onto the floe in two steps and the canoe drops into the water whole, never rotated.
Every figure is a fixed hand-drawn sprite. Paddlers sit with a helmet, a face, shoulders and a torso leaning forward,
three of them stroking on our side. Out on the ice the crew run just beyond the hull, bent forward, an arm reaching to
the gunwale and their legs striding on the ice, each with the white ice between them, so they read as five people
running rather than one many-legged creature.

The face. The clock and the date sit on the still deep-blue sky. The château's tower rises in the right-hand column, a
tall house on the high cliff in the left; between them the roofs stop below row 26, and everything that moves stays
below row 28 there.

Ramps: the series' qc_dusk, qc_snow, qc_window, qc_lamp and qc_river (from dufferin_slide.py), and this design's
qc_canoe_*.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'ice-canoe-race'
FRAMES, SPEED = 48, 200
META = {"title": "Ice Canoe Race", "category": "creative",
        "description": "Two crews race their canoes across the ice floes of the St. Lawrence at dusk, pushing over "
                       "the ice and paddling the channels, the old city glowing on its cliff behind. "
                       "#quebec #winter #pixelart"}
TEXT = ('#FFF4DE', '#FFC88C')

# ---- the Québec series' light (from dufferin_slide.py), and this design's own materials

pk.register_ramps({
    'qc_dusk': pk.make_ramp(['#111A56', '#22277A', '#4A3A96', '#9A5CA8', '#E07E9E', '#FFAE88', '#FFD49C']),
    'qc_snow': pk.make_ramp(['#1E2A72', '#3E50A2', '#7480C8', '#B0A8DC', '#E2BCD8', '#FFDCD6', '#FFF6EC']),
    'qc_window': pk.make_ramp(['#4A1E44', '#93364A', '#D8603E', '#FFA048', '#FFD070', '#FFF2BC']),
    'qc_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
    'qc_river': pk.make_ramp(['#2A2C78', '#54469A', '#9A64AA', '#E08CA4', '#FFB894', '#FFDCA8']),
    # open water at dusk: deep blue near us, violet, then rose and gold where it mirrors the sky
    'qc_canoe_water': pk.make_ramp(['#0C1240', '#16205E', '#28307A', '#463E92', '#7C52A0', '#C46E9C', '#FFA88E']),
    # the canoes' hulls: orange-red, and cobalt
    'qc_canoe_red': pk.make_ramp(['#4A1030', '#901C34', '#D8382E', '#FF6A3C', '#FFB07A']),
    'qc_canoe_cobalt': pk.make_ramp(['#0E0E3A', '#182A7A', '#2450C8', '#4C8CF4', '#B4D8FF']),
    # broken river ice: deep blue sides, pale blue to white tops; and the same in lilac shade
    'qc_canoe_ice': pk.make_ramp(['#141E5C', '#26388C', '#4C66B4', '#86A0DA', '#BCD0F0', '#E4EEFC', '#FFFFFF']),
    'qc_canoe_lilac': pk.make_ramp(['#1E1E5E', '#3A3888', '#6662B0', '#9A92D2', '#C6BEE8', '#E6E0F6', '#FFFCFF']),
    # the old city's stone in the dusk, and the cliff under it
    'qc_canoe_stone': pk.make_ramp(['#1A1440', '#2E2252', '#4A3462', '#6E4E74', '#9A7086', '#CCA0A0']),
    'qc_canoe_cliff': pk.make_ramp(['#0C0E36', '#1E1A4C', '#3A2C64', '#5C3E78', '#86568A', '#B87A96', '#E0A4A4']),
    # green copper roofs
    'qc_canoe_copper': pk.make_ramp(['#0C2236', '#163C4C', '#24625E', '#3E8C78', '#7CC0A0', '#C4ECCC']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += ((arr(c) if isinstance(c, str) else c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


POSES = beat(FRAMES - 1) + 1          # 32 poses a loop
PLACES = FRAMES // 3                  # 16 beats a loop


# ---- the sky

def sky_stops(art):
    d = [ramp('qc_dusk', s) for s in range(11)]
    if art:
        return [(0, d[0]), (5, d[1]), (9, d[2]), (12, d[3]), (15, d[5]), (18, d[7]), (21, d[9]), (24, d[10]),
                (63, d[10])]
    return [(0, d[0]), (10, d[1]), (18, d[2]), (25, d[3]), (27, d[5]), (28, d[7]), (30, d[9]), (32, d[10]),
            (63, d[10])]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def clouds(im, art):
    if not art:
        return
    for cx, cy, w in ((20, 9, 12), (48, 5, 9), (6, 14, 6)):
        for y in range(cy - 2, cy + 2):
            for x in range(int(cx - w), int(cx + w) + 1):
                u = ((x - cx) / w) ** 2 + ((y - cy + 0.5) / 1.6) ** 2 + 0.6 * (vnoise(x, y * 3, 3, 8) - 0.5)
                if u < 1:
                    put(im, x, y, ramp('qc_dusk', 6.6 if y >= cy else 4.4), 0.7)
    for x, y in ((33, 2), (58, 10), (12, 3), (40, 12)):
        put(im, x, y, '#8C90D8', 0.6)


# ---- the river: where it starts, its water, its floes

RIVER = {True: 33, False: 39}       # the river's first row
CHANNEL = 42                        # the far canoe's waterline in its channel
S = 4                               # each pixel is sampled S x S for the floes' edges
ASPECT = 2.4                        # floes seen from a low angle: a row is worth this many columns


def ramp_np(name, steps):
    """A ramp's colours at an array of fractional steps: an array of steps' shape x 3."""
    r = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(steps, 0, len(r) - 1.0001)
    i = np.floor(s).astype(int)
    t = (s - i)[..., None]
    return r[i] * (1 - t) + r[i + 1] * t


def water(x, y, art):
    """Open water: deep blue near us, mirroring rose and gold further out, in level broken streaks."""
    r0 = RIVER[art]
    t = min(1.0, max(0.0, (y - r0) / (63 - r0)))
    base = ramp('qc_canoe_water', 2.6 - 1.9 * t ** 0.7)
    s = vnoise(x * 0.25 + 3.0 * math.sin(y * 1.7), y * 1.0, 1.0, 23 + y % 3)
    near_shore = max(0.0, 1 - (y - r0) / 2.5)
    sheen = 0.25 * (1 - t) ** 2 + 0.5 * smoothstep((s - 0.62) / 0.15) * (1 - 0.6 * t)
    lit = ramp('qc_canoe_water', 8.8 - 3.6 * t)
    if near_shore > 0:
        return mix(mix(base, lit, min(1.0, sheen)), ramp('qc_canoe_water', 10.0), 0.85 * near_shore)
    return mix(base, lit, min(1.0, sheen))


def inside(poly, xs, ys):
    """Point-in-polygon for arrays of points (even-odd rule)."""
    res = np.zeros(xs.shape, bool)
    n = len(poly)
    for i in range(n):
        x0, y0 = poly[i]
        x1, y1 = poly[(i + 1) % n]
        cond = (y0 > ys) != (y1 > ys)
        with np.errstate(divide='ignore', invalid='ignore'):
            xc = x0 + (ys - y0) * (x1 - x0) / (y1 - y0)
        res ^= cond & (xs < xc)
    return res


# sample points, rows then columns, in panel coordinates
GY, GX = np.meshgrid((np.arange(N * S) + 0.5) / S, (np.arange(N * S) + 0.5) / S, indexing='ij')

# The near floe the red crew run over, drawn by hand, and the far floe the teal crew push over.
BIG = [(18.6, 47.8), (23.4, 46.5), (25.8, 47.0), (31.6, 45.4), (37.6, 45.9), (40.2, 45.1), (45.6, 46.6),
       (48.9, 49.3), (47.7, 51.4), (48.6, 53.4), (46.0, 55.5), (41.2, 56.1), (38.6, 57.0), (30.4, 56.5),
       (26.8, 57.1), (21.6, 56.1), (17.9, 54.3), (18.7, 52.3), (17.6, 50.5)]


def _span(poly, y):
    """The polygon's left and right edges along row y."""
    xs = []
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        if (y0 > y) != (y1 > y):
            xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
    return min(xs), max(xs)


BIG_LEFT, BIG_RIGHT = _span(BIG, 53.5)   # its edges along the red canoe's track
# broken sheet ice on the big floe: pressure ridges (a bright crest over a lilac shadow) and cracks (thin blue)
RIDGES = [[(19.5, 49.6), (22.0, 48.6), (24.5, 48.9), (27.5, 47.6)], [(39.5, 55.6), (42.5, 54.6), (45.5, 54.2)]]
CRACKS = [[(23.0, 56.0), (26.0, 55.0), (28.0, 55.4), (31.0, 54.6)], [(33.0, 47.0), (35.0, 47.9), (38.0, 47.4)],
          [(43.0, 47.6), (45.0, 48.8)]]
FAR_FLOE = [(47.2, 39.8), (52.0, 38.9), (58.0, 39.4), (64.5, 39.0), (64.5, 44.8), (57.0, 45.4), (49.5, 45.0),
            (46.4, 43.0)]
# open water where the canoes need it: either side of the big floe
LEADS = [[(-1, 45.6), (9, 46.4), (16.0, 46.6), (16.8, 49.0), (16.6, 56.0), (12.0, 58.6), (6.0, 58.2), (-1, 58.8)],
         [(50.4, 46.4), (65, 46.0), (65, 58.4), (55.0, 58.2), (49.0, 56.6), (50.0, 51.0)]]


def dilate(m, r):
    out = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx * dx + dy * dy <= r * r:
                out |= np.roll(np.roll(m, dy, 0), dx, 1)
    return out


def voronoi(seeds, gap, water_cells, period=None, dx=0.0):
    """Label every sample with its nearest seed (in a flattened metric), or -1 for water: within gap(y)/2 of the line
    between two cells, or in a cell given to the water. period: the seeds repeat every `period` columns."""
    pts = []
    for i, (sx, sy) in enumerate(seeds):
        reps = range(-2, 64 // period + 3) if period else (0,)
        for r in reps:
            pts.append((sx + dx + (r * period if period else 0), sy, i))
    P = np.array([(p[0], p[1]) for p in pts])
    ids = np.array([p[2] for p in pts])
    d = (GX[..., None] - P[:, 0]) ** 2 + (ASPECT * (GY[..., None] - P[:, 1])) ** 2
    o = np.argsort(d, axis=-1)[..., :2]
    i1, i2 = o[..., 0], o[..., 1]
    d1 = np.take_along_axis(d, i1[..., None], -1)[..., 0]
    d2 = np.take_along_axis(d, i2[..., None], -1)[..., 0]
    p1, p2 = P[i1], P[i2]
    sep = np.sqrt((p1[..., 0] - p2[..., 0]) ** 2 + (ASPECT * (p1[..., 1] - p2[..., 1])) ** 2)
    edge = (d2 - d1) / (2 * np.maximum(sep, 1e-6))
    lab = ids[i1].copy()
    lab[edge < gap / 2] = -1
    lab[np.isin(lab, list(water_cells))] = -1
    return lab


def static_seeds(art):
    """Seeds for the still floes, closer together far out, of many sizes; about a third of the cells are open water."""
    rnd = random.Random(11)
    seeds = []
    y = CHANNEL + 2.8
    while y < 68:
        k = y - CHANNEL
        dx = 4.5 + 0.7 * k
        x = -dx * rnd.random()
        while x < 70:
            seeds.append((x + 0.3 * dx * (rnd.random() - 0.5), y + 0.5 * (rnd.random() - 0.5) * (1.4 + 0.12 * k)))
            x += dx * (0.5 + 1.1 * rnd.random())
        y += 1.6 + 0.17 * k
    water_cells = {i for i in range(len(seeds)) if rnd.random() < 0.3}
    return seeds, water_cells


GAPNOISE = np.repeat(np.repeat(np.array([[vnoise(x, y * 2.0, 4.0, 61) for x in range(N)] for y in range(N)]), 4, 0),
                     4, 1)


DRIFT_PERIOD = 16                    # the far floes repeat every 16 columns and drift that far a loop


def sliver(cx, cy, rx, ry, seed):
    """A far floe: a flat angular plate of five to seven corners."""
    rnd = random.Random(seed)
    n = rnd.choice((5, 6, 7))
    a0 = rnd.random() * math.pi
    pts = []
    for i in range(n):
        a = a0 + 2 * math.pi * (i + 0.3 * (rnd.random() - 0.5)) / n
        r = 1 - 0.35 * rnd.random()
        pts.append((cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)))
    return pts


def drift_floes(art):
    """The far floes over one period: small flat slivers with open water between, larger toward the channel."""
    rnd = random.Random(3 if art else 4)
    rows = [(RIVER[art] + 0.9, 0.7, 2.2), (RIVER[art] + 2.9, 1.0, 3.0), (RIVER[art] + 5.2, 1.2, 3.8)] if art \
        else [(RIVER[art] + 0.9, 0.8, 2.4)]
    out = []
    for j, (cy, ry, rx) in enumerate(rows):
        x = rnd.random() * 4
        while x < DRIFT_PERIOD - 1:
            w = rx * rnd.uniform(0.7, 1.4)
            out.append((x + w, cy + 0.5 * (rnd.random() - 0.5), w, ry * rnd.uniform(0.8, 1.2), 100 + len(out)))
            x += 2 * w + rnd.uniform(1.5, 4.0)
    return out


_STATIC = {}


def static_labels(art):
    """The still floes' labels (and -1 for water) at every sample below the far channel, the big and far floes drawn
    by hand over them with a gap of open water round each, the leads kept open."""
    if art not in _STATIC:
        seeds, wc = static_seeds(art)
        gap = (0.6 + 0.12 * np.clip(GY - CHANNEL, 0, None)) * (0.4 + 1.3 * GAPNOISE)
        lab = voronoi(seeds, gap, wc)
        for lead in LEADS:
            lab[inside(lead, GX, GY)] = -1
        for poly, idx in ((BIG, 900), (FAR_FLOE, 901)):
            m = inside(poly, GX, GY)
            lab[dilate(m, 3) & ~m] = -1
            lab[m] = idx
        tones = {i: (7.3 + 0.9 * random.Random(i).random() if random.Random(i + 500).random() < 0.62
                     else 5.0 + 0.9 * random.Random(i).random()) for i in range(len(seeds))}
        tones[900], tones[901] = 8.0, 7.6
        _STATIC[art] = (lab, tones, dilate(inside(FAR_FLOE, GX, GY), 3))
    return _STATIC[art]


_DRIFT = {}


def drift_labels(art, b):
    key = (art, b)
    if key not in _DRIFT:
        lab = np.full(GX.shape, -1)
        rows = GY < CHANNEL
        dx = DRIFT_PERIOD * b / POSES
        for i, (cx, cy, rx, ry, seed) in enumerate(drift_floes(art)):
            for r in range(-2, N // DRIFT_PERIOD + 2):
                poly = sliver(cx + dx + r * DRIFT_PERIOD, cy, rx, ry, seed)
                if max(p[0] for p in poly) < 0 or min(p[0] for p in poly) > N:
                    continue
                m = rows & inside(poly, GX, GY)
                lab[m] = 1000 + i
        _DRIFT[key] = lab
    return _DRIFT[key]


def drift_tone(i):
    return 6.4 + 1.4 * random.Random(i).random()


def channel_edge(x, art):
    """The far channel's top and bottom rows at column x (floats), wavering a little."""
    return CHANNEL - 2.4 - 0.6 * vnoise(x, 1, 4.0, 51), CHANNEL + 1.8 + 0.7 * vnoise(x, 2, 5.0, 52)


_WATER = {}


def water_hi(art):
    if art not in _WATER:
        w = np.array([[rgb(water(x, y, art)) for x in range(N)] for y in range(N)], float)
        _WATER[art] = np.repeat(np.repeat(w, S, 0), S, 1)
    return _WATER[art]


def labels(art, b):
    lab, tones, hand = static_labels(art)
    top = np.array([channel_edge(x, art)[0] for x in range(N)])
    bot = np.array([channel_edge(x, art)[1] for x in range(N)])
    col = np.minimum((GX).astype(int), N - 1)
    far = GY < top[col]
    chan = (GY >= top[col]) & (GY < bot[col])
    out = lab.copy()
    out[chan & (lab != 901)] = -1
    # the still ice is snapped to whole pixels (each takes its centre sample), so its broken edges stay crisp and
    # straight; only the drifting far slivers keep sub-pixel edges, so that they glide without popping
    out = np.repeat(np.repeat(out[S // 2::S, S // 2::S], S, 0), S, 1)
    far &= ~hand
    out[far] = drift_labels(art, b)[far]
    out[GY < RIVER[art]] = -2
    return out, tones


def river(im, art, b):
    """Water, each floe's blue side and lit top, averaged from S x S samples a pixel."""
    lab, tones = labels(art, b)
    r0 = RIVER[art]
    floe = lab >= 0
    col = water_hi(art).copy()
    # the floes' tops: their tone, a lit rim along the far edge, a faint drift of snow
    tone = np.zeros(lab.shape)
    for i in (int(v) for v in np.unique(lab[floe])):
        tone[lab == i] = tones[i] if i < 1000 else drift_tone(i)
    up = np.roll(lab, S, 0)
    rim = floe & (up != lab)
    near_edge = floe & (np.roll(lab, -S, 0) == -1)
    snow = np.repeat(np.repeat(np.array([[vnoise(x * 0.45, y * 1.6, 3.0, 31) for x in range(N)] for y in range(N)]),
                               S, 0), S, 1)
    st = tone + 0.6 * (snow - 0.5) + 1.6 * rim - 0.6 * near_edge
    # broken sheet ice: pale blue to white on top, lilac where it lies in shade (lilac floes, and patches of shade)
    lil = np.clip((7.0 - tone) / 1.2, 0, 1)
    lil = np.maximum(lil, 0.7 * np.clip((0.45 - snow) / 0.25, 0, 1))
    # the sides: a floe's edge standing above the water, one or two rows deep, blue under lilac
    depth = np.where(GY > 50, 2 * S, S)
    side = np.zeros(lab.shape, bool)
    side_k = np.zeros(lab.shape)
    for k in range(1, 2 * S + 1):
        above = np.roll(floe, k, 0) & (k <= depth) & ~floe & (lab != -2) & ~side
        side_k[above] = k / depth[above]
        side |= above
    # just under a side, the water mirrors it a little
    glow = ~floe & ~side & (lab == -1) & (np.roll(side, S, 0) | np.roll(side, S // 2, 0))
    col[glow] = col[glow] * 0.8 + ramp_np('qc_canoe_ice', np.full(glow.sum(), 3.0)) * 0.2
    col[side] = ramp_np('qc_canoe_ice', 3.0 - 1.6 * side_k[side])
    ice = ramp_np('qc_canoe_ice', st[floe] + 0.3)
    shade = ramp_np('qc_canoe_lilac', st[floe] + 1.4)
    top = ice * (1 - lil[floe][:, None]) + shade * lil[floe][:, None]
    glaze = (0.13 * np.clip((st[floe] - 6.0) / 3.0, 0, 1))[:, None]     # only a light glaze of rose from the sky
    col[floe] = top * (1 - glaze) + np.array(rgb('#FFC2C6'), float) * glaze
    px = col.reshape(N, S, N, S, 3).mean(axis=(1, 3))
    m = lab.reshape(N, S, N, S).max(axis=(1, 3)) > -2
    for y in range(r0, N):
        for x in range(N):
            if m[y, x]:
                im[y, x] = px[y, x]
    for line in RIDGES:
        for (xa, ya), (xb, yb) in zip(line, line[1:]):
            for x, y in pk.line(xa, ya, xb, yb):
                put(im, x, y, ramp('qc_canoe_ice', 10.0))
                put(im, x, y + 1, ramp('qc_canoe_lilac', 5.2), 0.8)
    for line in CRACKS:
        for (xa, ya), (xb, yb) in zip(line, line[1:]):
            for x, y in pk.line(xa, ya, xb, yb):
                put(im, x, y, ramp('qc_canoe_ice', 4.6), 0.75)


def on_ice(x):
    """Is column x of the near canoe's track on the big floe?"""
    return BIG_LEFT <= x + 0.5 <= BIG_RIGHT


def far_on_ice(x):
    return x + 0.5 >= 47.2


# ---- the old city on its cliff

def cliff_top(x, art):
    """The row where the cliff's rock begins under the city's wall: higher to the left (upstream)."""
    if art:
        return 24.0 - 2.0 * smoothstep((22 - x) / 20) + 0.4 * vnoise(x, 0, 6.0, 3)
    return 33.0 - 2.0 * smoothstep((14 - x) / 10) + 0.4 * vnoise(x, 0, 6.0, 3)


def cliff(im, art):
    """The cliff under the city: a steep face in dusky mauve, lighter near its top where the city's glow falls, with
    the lower town's houses along its foot and a dark strip of shore with lamps."""
    r0 = RIVER[art]
    for x in range(N):
        top = cliff_top(x, art)
        for y in range(int(math.ceil(top)), r0 - 1):
            rel = (y - top) / max(1.0, r0 - 1 - top)
            n = vnoise(x * 0.8, y * 0.35, 4.0, 13)
            c = ramp('qc_canoe_cliff', 3.8 - 2.0 * rel + 1.2 * (n - 0.5))
            put(im, x, y, c)
    lower_town(im, art)
    # the foot: a dark strip of shore with warm lamps along it
    for x in range(N):
        put(im, x, r0 - 1, ramp('qc_canoe_cliff', 1.6 + 0.6 * vnoise(x, 1, 3.0, 4)))
    for x in (4, 15, 23, 31, 42, 50, 61):
        put(im, x, r0 - 1, ramp('qc_lamp', 8.6))


def lower_town(im, art):
    """Small old houses in a row along the cliff's foot, snow on their roofs, one warm window each, with gaps."""
    rnd = random.Random(21 if art else 22)
    base = RIVER[art] - 2
    x = rnd.randint(0, 2)
    while x < N:
        w = rnd.choice((3, 4, 4, 5))
        h = rnd.choice((2, 2, 3)) if art else 2
        if rnd.random() < 0.8:
            for y in range(base - h + 1, base + 1):
                for i in range(w):
                    shade = 0.6 if i == w - 1 else 0
                    put(im, x + i, y, ramp('qc_canoe_stone', 1.6 + 0.5 * vnoise(x + i, y, 2.0, 5) - shade))
            for i in range(w):
                put(im, x + i, base - h, ramp('qc_snow', 5.2 if i < w - 1 else 3.6))
            if rnd.random() < 0.85:
                put(im, x + rnd.randint(1, w - 2), base - (1 if h == 2 else rnd.randint(0, 1)),
                    ramp('qc_window', 7.4 + 2 * rnd.random()))
        x += w + rnd.choice((1, 1, 2, 3))


def house(im, x0, w, eave, foot, roof_h, seed, chimney=None, hipped=False):
    """An old stone house: walls from eave+1 to foot, a steep roof of snow over the eave rising roof_h rows (pitched,
    or hipped with a short flat ridge), a 2-px chimney, single warm windows never side by side."""
    rnd = random.Random(seed)
    for y in range(eave + 1, foot + 1):
        for x in range(x0, x0 + w):
            shade = 1.0 if x >= x0 + w - 1 else 0.0
            put(im, x, y, ramp('qc_canoe_stone', 2.2 + 0.6 * vnoise(x, y, 2.0, seed) - shade))
    cx = x0 + w / 2
    for y in range(eave - roof_h, eave + 1):
        t = (y - (eave - roof_h)) / max(1, roof_h)
        half = (1.6 if hipped else 0.6) + t * (w / 2 + 0.4 - (1.6 if hipped else 0.6))
        for x in range(int(math.floor(cx - half + 0.5)), int(math.ceil(cx + half - 0.5))):
            left = x + 0.5 < cx
            c = ramp('qc_snow', (5.8 if left else 3.8) + 0.8 * t)
            if y == eave:
                c = ramp('qc_canoe_stone', 1.2)
            put(im, x, y, c)
    if chimney is not None:
        top = eave - roof_h - 1
        for y in range(top, eave - roof_h + 2):
            put(im, x0 + chimney, y, ramp('qc_canoe_stone', 2.6))
            put(im, x0 + chimney + 1, y, ramp('qc_canoe_stone', 1.4))
    for y in range(eave + 2, foot, 3):
        x = x0 + 1 + rnd.randint(0, max(0, w - 3))
        if rnd.random() < 0.7:
            put(im, x, y, ramp('qc_window', 7.6 + 1.8 * rnd.random()))


def hip(im, x0, x1, top, base, ridge, dormers=()):
    """A steep copper hip roof over columns x0..x1 from its ridge row `top` to its eave row `base`."""
    cx = (x0 + x1 + 1) / 2
    for y in range(top, base + 1):
        t = (y - top) / max(1, base - top)
        half = ridge / 2 + t * ((x1 - x0 + 1) / 2 - ridge / 2)
        l, r = int(round(cx - half)), int(round(cx + half)) - 1
        for x in range(l, r + 1):
            if x == l:
                c = ramp('qc_canoe_copper', 5.0)
            elif x >= r - (1 if r - l > 5 else 0):
                c = ramp('qc_canoe_copper', 1.8)
            else:
                c = ramp('qc_canoe_copper', 3.2 + (0.5 if (x - l) % 3 == 1 else 0) + 0.6 * t)
            if y == top:
                c = ramp('qc_snow', 7.0 if x < r else 4.6)
            elif y == base:
                c = ramp('qc_snow', 6.0 if x < r else 4.0)
            put(im, x, y, c)
    for x in dormers:
        put(im, x, base - 3, ramp('qc_snow', 6.2))
        put(im, x, base - 2, ramp('qc_window', 7.6))


def chateau_walls(im, x0, x1, y0, y1, seed, shade_right=1, rows=None, cols=2):
    rnd = random.Random(seed)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            c = ramp('qc_canoe_stone', 2.6 + 0.5 * vnoise(x, y, 2.0, seed) - (1.0 if x > x1 - shade_right else 0))
            put(im, x, y, c)
    for y in (rows or range(y0 + 1, y1, 3)):
        for x in range(x0 + 1, x1 + 1 - shade_right, cols):
            r = rnd.random()
            if r < 0.2:
                continue
            put(im, x, y, ramp('qc_window', 7.0 + 2.2 * rnd.random()))
            put(im, x, y + 1, ramp('qc_window', 5.6), 0.6)


def city(im, art):
    """The old city along the cliff top: houses of stone under snowy roofs, the château with its copper roofs and tall
    tower, and the long wall along the cliff's edge in front of them. Drawn again for each version, not scaled."""
    if art:
        foot = 23
        for x0, w, eave, rh, seed, ch, hp in [(-2, 6, 17, 3, 1, None, False), (4, 6, 15, 3, 2, 1, True),
                                              (10, 5, 18, 3, 3, None, False), (15, 7, 16, 3, 4, 4, True),
                                              (22, 5, 18, 3, 5, 1, False), (26, 6, 19, 3, 6, None, False),
                                              (52, 6, 18, 3, 7, 3, True), (58, 7, 16, 3, 8, None, False)]:
            house(im, x0, w, eave, foot, rh, seed, chimney=ch, hipped=hp)
        # the château: two wings under copper hip roofs, the tall tower between them
        chateau_walls(im, 31, 52, 16, foot, 4, rows=range(17, foot - 1, 3))
        hip(im, 31, 39, 11, 15, 3, dormers=(34,))
        hip(im, 46, 53, 12, 15, 2, dormers=(50,))
        chateau_walls(im, 38, 46, 9, 16, 9, shade_right=2, rows=(10, 13))
        hip(im, 38, 46, 2, 8, 2, dormers=(42,))
    else:
        foot = 32
        # the left column: the cliff rises high and a tall house stands on it
        house(im, 0, 7, 22, foot, 3, 1, chimney=4)
        house(im, 7, 5, 26, foot, 2, 2, hipped=True)
        # the middle: low roofs that stop below row 26
        for x0, w, eave, rh, seed, ch, hp in [(12, 6, 29, 2, 3, None, False), (18, 5, 30, 2, 4, 1, True),
                                              (23, 7, 29, 2, 5, None, False), (30, 5, 30, 2, 6, 2, False),
                                              (35, 6, 29, 2, 7, None, True), (41, 6, 30, 2, 8, 1, False),
                                              (47, 6, 29, 2, 9, None, False)]:
            house(im, x0, w, eave, foot, rh, seed, chimney=ch, hipped=hp)
        # the right column: the château's tower and a wing
        chateau_walls(im, 52, 63, 22, foot, 4, rows=range(23, foot - 1, 3))
        hip(im, 51, 58, 18, 21, 2)
        chateau_walls(im, 55, 63, 14, 21, 9, shade_right=2, rows=(15, 18))
        hip(im, 55, 63, 7, 13, 2, dormers=(59,))
    # the long wall along the cliff's edge, its coping lit pink
    for x in range(N):
        ct = cliff_top(x, art)
        top = int(math.floor(ct)) - 1
        for y in range(top, int(math.ceil(ct)) + 1):
            c = ramp('qc_canoe_stone', 1.8 + 0.5 * vnoise(x, y, 2.0, 77))
            if y == top:
                c = ramp('qc_snow', 4.4)
            put(im, x, y, c)


# ---- the canoes and their crews

# One team colour a crew (red-orange in the cobalt canoe, teal in the red one), white and grey helmets, skin varied.
RED_SUIT, RED_DARK = '#FF5A2C', '#A8282C'
TEAL_SUIT, TEAL_DARK = '#22C8B4', '#0C6E78'
SKINS = ['#F0BC94', '#A87048', '#E8B08C', '#C8946C', '#8C5A3C']
HELMET = {'H': '#565E82', 'h': '#A4AACA'}          # grey helmets lit along the top, dark enough for the ice
PADDLE = '#F2CC92'
LEGS = '#2A2250'                                    # dark tights, so legs show on the ice and the hull

# Sprites facing right: (rows, the row index that sits on the gunwale's row g, the column of the figure's x).
# H, h the helmet, s skin, S suit, a an arm in the suit's shade, L a leg.
SIT = (['.Hh', '.Ss', 'SSa', 'SS.'], 4, 0)            # paddling: helmet, face, shoulders, a torso leaning forward
# running on the ice just beyond the hull, bent forward, an arm reaching to the gunwale; legs striding, then passing
PUSH = [(['..Hh', '..Ss', '.SS.', '.SSa', '.L.a', 'L..L'], 6, 0),
        (['..Hh', '..Ss', '.SS.', '.SSa', '..La', '..L.'], 6, 0)]
FAR_SIT = (['Hh', 'SS', 'S.'], 3, 0)
FAR_PUSH = [(['.Hh', '.Sa', 'L.L'], 3, 0), (['.Hh', '.Sa', '.L.'], 3, 0)]


def figure(im, x, g, sprite, suit, dark, skin):
    rows, at, ox = sprite
    legend = dict(HELMET, s=skin, S=suit, a=dark, L=LEGS)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                put(im, x + i - ox, g - at + j, legend[ch])


def hull(im, x0, length, deck, ramp_name, on_ice_at, in_water=None):
    """A canoe's hull from its stern at column x0 to its bow, drawn column by column. deck(x) is the gunwale's row for
    that column, on the ice or in the water. Rows: the upswept tips, the bright gunwale, the side, and the keel, which
    is shorter (the rocker) and in the water hidden under a pale waterline. A column neither on the ice nor in the
    water juts out over it."""
    in_water = in_water or (lambda x: not on_ice_at(x))
    for i in range(length):
        x = x0 + i
        if not 0 <= x < N:
            continue
        g = deck(x)
        ice = on_ice_at(x)
        wet = in_water(x)
        if i in (0, length - 1):
            put(im, x, g - 1, ramp(ramp_name, 8.0))
            put(im, x, g, ramp(ramp_name, 5.6))
            if ice:
                put(im, x, g + 1, ramp('qc_snow', 3.6), 0.6)
            continue
        put(im, x, g, ramp(ramp_name, 9.0))
        put(im, x, g + 1, ramp(ramp_name, 5.4))
        keel = 2 <= i <= length - 3
        if keel:
            if wet:
                put(im, x, g + 2, ramp('qc_snow', 6.6), 0.55)        # the waterline
            else:
                put(im, x, g + 2, ramp(ramp_name, 3.0))
                if ice:
                    put(im, x, g + 3, ramp('qc_snow', 3.6), 0.7)      # its shadow on the ice
        elif ice:
            put(im, x, g + 2, ramp('qc_snow', 3.6), 0.6)


def paddle(im, x, g, pose, wet):
    """A paddle on our side of the hull, one clean diagonal from the paddler's hands into the water: reaching
    forward, or swept back at the end of the stroke. The blade stirs a pale ripple where it goes in."""
    if pose == 0:
        pts, ripple = [(x + 3, g - 1), (x + 3, g), (x + 4, g + 1)], (x + 5, wet)
    else:
        pts, ripple = [(x + 2, g - 1), (x + 1, g), (x, g + 1)], (x - 1, wet)
    for p in pts:
        put(im, *p, PADDLE)
    put(im, ripple[0] - 1, wet, ramp('qc_snow', 7.0), 0.55)
    put(im, *ripple, ramp('qc_snow', 6.0), 0.35)


def wake(im, stern, g, wet, length):
    """A short faint wake trailing behind the stern on the water."""
    put(im, stern - 1, wet, ramp('qc_snow', 6.0), 0.4)
    put(im, stern - 3, wet, ramp('qc_snow', 5.0), 0.25)


# The red canoe: its stern column pose by pose (32 poses a loop on the beat, frame 0 is pose 0), and what its crew do.
# They haul the bow up onto the big floe, run it across until its bow juts out over the water at the far edge, and
# the whole canoe drops into the water with a splash; they jump in and paddle away. Both
# canoes are out of sight for a few poses (the quiet), and the red one is paddled back up to the floe as the loop joins.
RED_LEN = 20
RED_RUN = [2, 3, 4, 6, 8, 10, 13, 16, 19, 22, 25, 28, 31, 33, 35, 38,
           41, 44, 47, 50, 53, 56, 59, 62, 65, 65, -17, -13, -9, -5, -2, 0]
RED_DO = ['push'] * 6 + ['run'] * 7 + ['drop', 'jump'] + ['paddle'] * 17
SPLASH_AT = RED_DO.index('drop')
# The teal canoe: paddled along the far channel, run over the far floe, gone, and paddled in again.
TEAL_LEN = 16
TEAL_RUN = [8, 10, 13, 15, 18, 20, 23, 25, 28, 30, 32, 34, 36, 38, 41, 44,
            47, 50, 53, 56, 59, 62, 65, 65, 65, 65, -13, -9, -5, -1, 2, 5]
assert len(RED_RUN) == len(RED_DO) == len(TEAL_RUN) == POSES


def red_deck_at(b):
    """The gunwale's row for each column: in the water (54) left of the floe, rising over two columns onto it (52),
    level on it and jutting out level past its far edge while the crew run; all in the water once it has dropped."""
    do = RED_DO[b]

    def deck(x):
        if do in ('drop', 'jump', 'paddle'):
            return 54
        if x + 0.5 >= BIG_LEFT:
            return 52
        return 53 if x + 0.5 >= BIG_LEFT - 2 else 54
    return deck


def red_canoe(im, b, art):
    x0, do = RED_RUN[b], RED_DO[b]
    if x0 >= N:
        return
    deck = red_deck_at(b)
    wet = lambda x: deck(x) == 54  # noqa: E731
    if do == 'paddle':
        wake(im, x0, 54, 56, RED_LEN)
    hull(im, x0, RED_LEN, deck, 'qc_canoe_cobalt', lambda x: not wet(x) and on_ice(x), lambda x: wet(x))
    stroke = b // 2 % 2          # a paddle stroke a beat, all together
    for i in range(5):
        fx = x0 + 1 + 4 * i
        g = deck(fx + 1)
        out = do in ('push', 'run') and not wet(fx + 1)
        if out:                      # out on the ice, running bent over beside it
            figure(im, fx, g, PUSH[(b // 2 + i) % 2], RED_SUIT, RED_DARK, SKINS[i])
        else:
            figure(im, fx, g, SIT, RED_SUIT, RED_DARK, SKINS[i])
            if do in ('paddle', 'push') and i % 2 == 0:   # alternate sides: ours are the first, middle and last
                paddle(im, fx, g, stroke, 56)


def teal_deck(x):
    return CHANNEL - 3 if far_on_ice(x) else CHANNEL - 2


def teal_canoe(im, b, art):
    x0 = TEAL_RUN[b]
    if x0 >= N:
        return
    pushing = 10 <= b <= 22
    if not pushing:
        wake(im, x0, teal_deck(x0), CHANNEL, TEAL_LEN)
    hull(im, x0, TEAL_LEN, teal_deck, 'qc_canoe_red', far_on_ice)
    stroke = (b + 1) // 2 % 2
    for i in range(5):
        fx = x0 + 1 + 3 * i
        g = teal_deck(fx + 1)
        if pushing:
            figure(im, fx, g, FAR_PUSH[(b // 2 + i) % 2], TEAL_SUIT, TEAL_DARK, SKINS[i])
        else:
            figure(im, fx, g, FAR_SIT, TEAL_SUIT, TEAL_DARK, SKINS[i])
            if i % 2 == 0:
                px = fx + 2 if stroke == 0 else fx - 1
                put(im, px, g, PADDLE)
                put(im, px + (1 if stroke == 0 else -1), g + 1, PADDLE)
                put(im, px + (1 if stroke == 0 else -1), CHANNEL, ramp('qc_snow', 6.0), 0.35)


# ---- the gulls

# A gull's two poses, facing right: a shallow uneven V (the far wing shorter), and wings arched in a glide.
# One tone tinted by the dusk, the body a touch lighter; no stroke ever crosses another.
GULL = [['pp...p', '..pbp.'], ['..pbp.', 'pp...p']]


def gulls(im, b, art):
    """Two gulls circling over the cliff, each a fixed sprite moved on the beat, never rotated, a new pose a beat."""
    q = b / 2
    # each on its own half of the panel, so they never cross; on the face below the clock's still space
    for cx, cy, rx, ry, ph in ((19, 25.6 if art else 32.6, 7, 0.8, 0.0), (47, 26.0 if art else 33.0, 6, 0.8, 0.5)):
        a = 2 * math.pi * (q / PLACES + ph)
        x = int(round(cx + rx * math.cos(a))) - 3
        y = int(round(cy + ry * math.sin(a)))
        facing = -1 if math.sin(a) > 0 else 1
        rows = GULL[(b // 2 + int(ph * 8)) % 2]
        for j, row in enumerate(rows):
            r = row if facing > 0 else row[::-1]
            for i, ch in enumerate(r):
                c = {'p': '#D8BED6', 'b': '#EEDCE4'}.get(ch)
                if c:
                    put(im, x + i, y + j, c)


# ---- the splash where the red canoe meets the water

SPLASH = (0.4, 0.8, 1.0, 0.7, 0.45, 0.22)
# tongues of water thrown up and forward from the bow: (lean in columns a row, height in rows, base column)
TONGUES = [(0.25, 4.6, 1.2), (0.7, 6.0, 2.6), (1.2, 3.8, 4.2), (1.7, 2.6, 5.4)]
DROPS = [(7.4, -3.6), (4.6, -7.4), (8.6, -1.8), (6.0, -5.6)]


def splash(im, b, art):
    """Where the bow drops into the water: a broad low body of foam at the waterline with tongues of unlike height
    thrown up and forward (none back over the crew), tapering to a pixel, and a few loose drops. It grows over two
    poses, holds, and sinks over three, white over a lilac underside."""
    age = b - SPLASH_AT
    if not 0 <= age < len(SPLASH):
        return
    s = SPLASH[age]
    grow = (0.5, 0.8, 1.0, 0.85, 0.6, 0.4)[age]
    cx, wy = RED_RUN[SPLASH_AT] + RED_LEN, 56.0
    field = {}
    for x in range(int(cx), int(cx + 9)):                # the foam's body, two rows deep
        u = abs(x + 0.5 - (cx + 3.5)) / 4.5
        if u < 1:
            field[(x, int(wy))] = max(field.get((x, int(wy)), 0), 1 - u ** 2)
            field[(x, int(wy) - 1)] = max(field.get((x, int(wy) - 1), 0), 0.8 * (1 - u ** 1.5))
    for lean, h, x0 in TONGUES if age else ():         # the first pose is the low foam alone
        hh = h * grow
        for j in range(int(math.ceil(hh))):
            y = wy - 2 - j
            fx = cx + x0 + lean * j
            wid = 1.6 * (1 - j / max(1.0, hh)) + 0.5
            for x in range(int(fx - wid), int(fx + wid) + 1):
                a = max(0.0, 1 - abs(x + 0.5 - fx) / wid) * (1 - 0.5 * j / max(1.0, hh))
                field[(x, int(y))] = max(field.get((x, int(y)), 0), a)
    if age >= 1:
        for dx, dy in DROPS:
            p = (int(cx + dx * (0.8 + 0.15 * age)), int(wy + dy * grow + age))
            field[p] = max(field.get(p, 0), 0.8)
    for (x, y), a in field.items():
        v = a * s
        if v < 0.22:
            continue
        # opaque, faded through the foam's own tones (white, lilac, blue) rather than mixed into the dark water
        step = 4.0 + 6.0 * min(1.0, (v - 0.22) / 0.6) - (1.4 if y >= wy - 1 else 0)
        put(im, x, y, ramp('qc_snow', step))


# ---- a frame

_BACK = {}


def back(art):
    if art not in _BACK:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(sky_colour(art, y))
        clouds(im, art)
        cliff(im, art)
        city(im, art)
        _BACK[art] = im
    return _BACK[art].copy()


def frame(k, art):
    b = beat(k)
    im = back(art)
    river(im, art, b)
    teal_canoe(im, b, art)
    red_canoe(im, b, art)
    splash(im, b, art)
    gulls(im, b, art)
    return im


_CACHE = {}


def film(art):
    """The 32 poses, painted once each, laid out over 48 frames by the beat."""
    if art not in _CACHE:
        poses = {}
        for k in range(FRAMES):
            if beat(k) not in poses:
                poses[beat(k)] = np.clip(frame(k, art), 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'canoes')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
