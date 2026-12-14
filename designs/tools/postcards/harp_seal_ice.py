"""harp-seal-ice: Seals on the Ice, the last design of the Québec series.

The picture. Dusk over the pack ice of the Gulf of St. Lawrence by the Magdalen Islands, seen wide and from a little
above the ice. A field of broken sheets runs from our feet to the horizon: angular floes of every size, flat and narrow
far off and broad near us, lilac on top with a bright rose far edge catching the low light and a dark blue side face
over the water, cracks along the near sheets' length, a pressure ridge of jumbled blocks at our feet, and the sea dark
blue in the leads and the open pool between, with the sky's rose laid on it in thin level streaks. Far off, on the
horizon, the low hills of the islands: red-brown cliffs under snow. The sky runs from deep blue overhead through
violet and rose to gold at the horizon, with a glow where the sun has gone down on the right and no sun disc.

Something alive. Harp seals rest here and there on the floes, small and seen whole from a distance: four silver-grey
adults (10-12 px long), each with a dark head held a little off the ice and a dark harp mark running back and down
its flank, and three white pups (5-7 px) lying beside them, each with a blue shadow so it shows on the snow. No seal
shows an eye; none faces us. Three gulls glide overhead.

The story, once a loop (48 frames at 200 ms), told in 32 poses on the shared three-frame beat (`beat`). Frame 0: the
seals rest and the water is still. The adult on the near left floe hitches to the floe's left end and slides head
first into the channel, with a small splash that grows over three poses and sinks over four, and a ring that
spreads; its head comes up in the open pool in a ripple, looks one way and the other, and dives with a smaller ring.
Meanwhile the pup on the middle left floe rolls onto its back, stretches and rolls back, and the adult on the near
right floe raises its head to look round and lays it down again. Then the diver comes up at the floe's right end,
hauls out and hitches back along the floe to where it lay, so the loop joins. All the while three small floes in
the open water drift a pixel and back, and the gulls glide.

How it is drawn. The pack is a field of cells round seeds laid in rows (`_field`), wide and flat toward the horizon,
each pair of neighbours parted by a lead of its own width or touching at a faint seam; the seals' four sheets are
hand-placed polygons laid over it with a lead round them, and the open water is cut where the story needs it. Every
sheet is snapped to whole pixels and painted by `ice_colour`. The small drifting floes use `floe_paint` (from
levis_ferry.py), whose half-water row ends keep a one-pixel drift from flashing. The seals are fixed hand-drawn
sprites, mirrored for direction, never rotated: each pose is its own drawing.

The face. The clock and the date sit on the still deep-blue sky. The islands stay below row 28 between x 10 and 54;
everything that moves lies below row 38, and the face's gulls keep to the side columns (x 0-9 and 55-63). The art
version lets its sky fall to gold more slowly, adds thin clouds and early stars, and lets its gulls glide across the
open sky.

Ramps: the series' qc_dusk, qc_snow and qc_river (from dufferin_slide.py), and this design's qc_harp_ice (the floes),
qc_harp_sea (the open water), qc_harp_seal (the adults), qc_harp_pup (the pups) and qc_harp_cliff (the islands).
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'harp-seal-ice'
FRAMES, SPEED = 48, 200
META = {"title": "Seals on the Ice", "category": "nature",
        "description": "Harp seals and their white pups rest on the pack ice by the Magdalen Islands at dusk; one "
                       "slides into a channel and pops up for a look round. #quebec #winter #pixelart"}
TEXT = ('#FFF4DE', '#FFC88C')

# ---- the Québec series' light (from dufferin_slide.py): blue-white snow, pink-gold dusk

pk.register_ramps({
    'qc_dusk': pk.make_ramp(['#111A56', '#22277A', '#4A3A96', '#9A5CA8', '#E07E9E', '#FFAE88', '#FFD49C']),
    'qc_snow': pk.make_ramp(['#1E2A72', '#3E50A2', '#7480C8', '#B0A8DC', '#E2BCD8', '#FFDCD6', '#FFF6EC']),
    'qc_river': pk.make_ramp(['#2A2C78', '#54469A', '#9A64AA', '#E08CA4', '#FFB894', '#FFDCA8']),
})

# ---- this design's

pk.register_ramps({
    # the floes: blue side faces, lilac tops, pink-cream far edges
    'qc_harp_ice': pk.make_ramp(['#141C5C', '#283A8C', '#5268B8', '#8E98D6', '#C8BCE4', '#F0D8E4', '#FFF4EE']),
    # the open sea between the floes: deep blue near us, violet and rose where it takes the sky
    'qc_harp_sea': pk.make_ramp(['#0C1240', '#16205E', '#24327E', '#3C4696', '#6A58A4', '#B072A8', '#F0A0A0']),
    # the adults: dark slate head and harp, silver-grey coat, warm where the dusk lights the back
    'qc_harp_seal': pk.make_ramp(['#141430', '#24223E', '#3C3A58', '#5E5C78', '#86829A', '#B4A8B4', '#E2CCC8']),
    # the pups' white coats: lilac in the shade, cream in the light
    'qc_harp_pup': pk.make_ramp(['#4C4E92', '#8A8AC4', '#C4C0E2', '#EEE6EE', '#FFF8F2']),
    # the islands' cliffs: red-brown, dim at this distance
    'qc_harp_cliff': pk.make_ramp(['#1E1438', '#3A1E44', '#5E2A48', '#84404E', '#A85E5E', '#D08C7C']),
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


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
HORIZON = 30                          # the last row of sky and islands; the sea begins below it


# ---- the sky

def sky_stops(art):
    d = [ramp('qc_dusk', s) for s in range(11)]
    if art:
        return [(0, d[0]), (7, d[1]), (13, d[2]), (18, d[3]), (22, d[4]), (25, d[6]), (27, d[8]), (29, d[9]),
                (31, d[10]), (63, d[10])]
    return [(0, d[0]), (10, d[1]), (18, d[2]), (25, d[3]), (26, d[5]), (27, d[7]), (29, d[9]), (31, d[10]),
            (63, d[10])]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def sky(im, art):
    for y in range(HORIZON + 1):
        for x in range(N):
            c = sky_colour(art, y)
            # the sun has just gone down beyond the right-hand horizon: a warm glow there, no disc
            g = math.hypot((x - 58) / 22.0, (y - HORIZON) / 9.0)
            if g < 1 and y > 18:
                c = mix(c, ramp('qc_dusk', 10), 0.42 * (1 - g) ** 1.5)
            put(im, x, y, c)
    if art:
        # thin level clouds lit from below, and a few early stars high up
        for cx, cy, w in ((20, 16, 12), (47, 11, 9), (8, 21, 6)):
            for y in range(cy - 1, cy + 2):
                for x in range(int(cx - w), int(cx + w) + 1):
                    u = ((x - cx) / w) ** 2 + ((y - cy) / 1.2) ** 2 + 0.6 * (vnoise(x, y * 3, 3, 8) - 0.5)
                    if u < 1:
                        put(im, x, y, ramp('qc_dusk', 6.4 if y > cy else 4.4), 0.6)
        for x, y in ((31, 3), (52, 5), (12, 7), (59, 2), (40, 7), (4, 3)):
            put(im, x, y, '#8C90D8', 0.6)


# ---- the islands on the horizon: low red-brown cliffs under a cap of snow

def island_top(x):
    """The islands' top row at column x, or None: low hills, below row 28 between x 10 and 54, a little higher at
    the panel's edges."""
    if x <= 21:
        h = 3.6 - 1.6 * smoothstep((x - 5) / 5.0) - 2.0 * smoothstep((x - 16) / 5.0)
    elif 40 <= x:
        h = 2.0 * smoothstep((x - 40) / 4.0) + 1.6 * smoothstep((x - 55) / 4.0)
    else:
        return None
    top = HORIZON + 0.5 - h - 0.5 * vnoise(x, 3, 2.5, 9)
    return max(top, 28.0) if 10 <= x <= 54 else top


def islands(im):
    for x in range(N):
        t = island_top(x)
        if t is None:
            continue
        ty = int(math.floor(t + 0.5))
        if ty > HORIZON:
            continue
        for y in range(ty, HORIZON + 1):
            if y < HORIZON - 1:
                c = ramp('qc_snow', 6.4 - 1.2 * (y - ty) + 0.8 * vnoise(x, 1, 2.0, 4))   # snow on the hills, lit pink
            elif y == HORIZON:
                c = ramp('qc_harp_cliff', 1.8)                           # the cliffs' shaded foot
            else:
                c = ramp('qc_harp_cliff', 3.6 + 0.8 * vnoise(x * 1.5, y, 1.5, 6))    # the red cliff face
            put(im, x, y, mix(c, sky_colour(True, y), 0.25))


# ---- the sea

def water_colour(x, y):
    """The open sea at row y: violet and rose under the horizon, deep blue toward us."""
    t = (y - HORIZON - 1) / 22.0
    return ramp('qc_harp_sea', 5.6 - 4.0 * min(1.0, max(0.0, t)) ** 0.55)


def streak(x, y):
    """How much of the sky's rose lies on the water at (x, y), in thin level streaks: 0..1. Still."""
    band = vnoise(x * 0.15, y * 1.0, 1.0, 41)
    run = vnoise(x * 0.3, y * 3.0, 1.6, 43)
    far = max(0.0, 1.0 - (y - HORIZON - 1) / 30.0)
    return max(0.0, band - 0.45) * 2.4 * (0.45 + 0.55 * far) * (1 if run > 0.3 else 0)


def sea(im):
    for y in range(HORIZON + 1, N):
        for x in range(N):
            c = water_colour(x, y)
            s = streak(x, y)
            if s > 0:
                c = mix(c, ramp('qc_harp_sea', 6.6), min(0.75, s))
            put(im, x, y, c)


# ---- the pack: a field of broken sheets

def poly_mask(pts):
    """The pixels whose centres lie inside a polygon [(x, y)]."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    out = set()
    for y in range(int(math.floor(min(ys))), int(math.ceil(max(ys))) + 1):
        for x in range(int(math.floor(min(xs))), int(math.ceil(max(xs))) + 1):
            px, py, inside = x + 0.5, y + 0.5, False
            j = len(pts) - 1
            for i in range(len(pts)):
                (xi, yi), (xj, yj) = pts[i], pts[j]
                if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi) + xi:
                    inside = not inside
                j = i
            if inside:
                out.add((x, y))
    return out


def spacing(y):
    """The pack's sheets' usual width and depth in pixels at row y: small and flat far off, broad near us."""
    d = max(0.0, (y - HORIZON) / (N - HORIZON))
    return 11.0 + 18.0 * d, 1.5 + 7.0 * d ** 1.1


# the sheets the seals lie on, hand-placed: name, polygon (level near edge, ends broken off at a slant, a far edge of
# a few straight pieces)
FLOES = [
    ('m1', [(1.0, 44.6), (-2, 40.4), (3, 38.6), (11, 38.2), (16, 39.0), (21.4, 40.6), (19.2, 44.6)]),
    ('m2', [(38.6, 46.0), (36.4, 42.0), (41, 39.4), (49, 39.0), (55, 38.4), (62, 39.4), (66, 40.0), (66, 46.0)]),
    ('n1', [(8.6, 55.0), (6.6, 50.4), (8.8, 48.6), (14, 47.4), (20, 47.0), (25, 47.6), (29.6, 50.0), (27.6, 55.0)]),
    ('n2', [(36.4, 59.0), (34.4, 52.4), (38, 49.6), (46, 49.0), (52, 49.6), (58, 48.4), (66, 49.4), (66, 59.0)]),
]
FLOE_MASK = {name: poly_mask(pts) for name, pts in FLOES}
OPEN = [                           # open water: x0, y0, x1, y1
    (21, 40, 36, 47),              # the pool in the middle, where the diver comes up
    (0, 46, 5, 56),                # the channel left of the diver's floe, where it slides in
    (30, 47, 33, 56),              # the lead right of it, where it hauls out
    (0, 45, 21, 46),               # the lead between the middle and near sheets, joining them
    (0, 56, 35, 57),               # and the lead under the diver's sheet, joining the two
]
DRY = [(0, 59, 9, 63), (33, 58, 38, 63)]      # stray leads at our feet that read as dark shapes, closed up


def _field():
    """Every sea pixel's sheet, or -1 for open water: a field of cells round seeds laid in rows (wide and flat far
    off), each pair of neighbours parted by a lead of its own width or none, with the open water and the seals'
    hand-placed sheets laid over it. Returns (cell, water) as arrays."""
    rnd = random.Random(3)
    seeds = []
    y = HORIZON + 0.8
    while y < N + 6:
        wx, wy = spacing(y)
        x = -rnd.uniform(0, wx)
        while x < N + wx:
            seeds.append((x + rnd.uniform(-0.3, 0.3) * wx, y + rnd.uniform(-0.25, 0.25) * wy))
            x += wx * rnd.uniform(0.75, 1.3)
        y += wy * 0.9
    S = np.array(seeds)
    wet = [any(x0 <= sx <= x1 and y0 <= sy <= y1 for x0, y0, x1, y1 in OPEN) or (sy > CALM_ROW and rnd.random() < 0.04)
           for sx, sy in seeds]

    def lead(i, j):
        # far off the sheets mostly touch, so the far field stays calm; near us more of them part
        i, j = int(min(i, j)), int(max(i, j))
        r = random.Random(i * 7919 + j * 104729)
        far = max(S[i, 1], S[j, 1]) < CALM_ROW
        return 0.0 if r.random() < (0.92 if far else 0.55) else r.uniform(0.06, 0.28)

    cell = -np.ones((N, N), int)
    water = np.zeros((N, N), bool)
    for y in range(HORIZON + 1, N):
        wx, wy = spacing(y + 0.5)
        for x in range(N):
            dx = (S[:, 0] - (x + 0.5)) / wx
            dy = (S[:, 1] - (y + 0.5)) / wy
            d2 = dx * dx + dy * dy
            i, j = np.argsort(d2)[:2]
            sep = math.hypot((S[i, 0] - S[j, 0]) / wx, (S[i, 1] - S[j, 1]) / wy)
            gap = (d2[j] - d2[i]) / (2 * sep)
            w = 0.12 if wet[j] else lead(i, j)
            cell[y, x] = i
            water[y, x] = wet[i] or gap < w * 0.5
    for pts in LEADS:                    # a few long dark leads across the far field
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            for x in range(int(ax), int(bx) + 1):
                y = int(round(ay + (by - ay) * (x - ax) / max(1, bx - ax)))
                if 0 <= x < N and HORIZON < y < N:
                    water[y, x] = True
    for x0, y0, x1, y1 in DRY:            # stray leads closed up: each pixel joins the sheet beside it
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if water[y, x]:
                    near = [q for d in range(1, N) for q in (x - d, x + d)
                            if 0 <= q < N and not water[y, q] and not (x0 <= q <= x1)]
                    if near:
                        cell[y, x] = cell[y, near[0]]
                        water[y, x] = False
    for x0, y0, x1, y1 in OPEN:
        water[y0:y1 + 1, x0:x1 + 1] = True
    for k, (name, pts) in enumerate(FLOES):
        m = FLOE_MASK[name]
        for (x, y) in m:
            if 0 <= x < N and HORIZON < y < N:
                cell[y, x] = len(seeds) + k
                water[y, x] = False
        # a lead round its ends and its near side, so it stands clear as a sheet of its own
        for (x, y) in m:
            for q in ((x - 1, y), (x + 1, y), (x, y + 1), (x - 1, y + 1), (x + 1, y + 1)):
                if q not in m and 0 <= q[0] < N and HORIZON < q[1] < N:
                    water[q[1], q[0]] = True
    cell[water] = -1
    return cell, water, len(seeds)


CALM_ROW = 47          # above this row (beyond the near floes) the field is kept calm: few leads, no seams
# long leads across the far field, as polylines (x, y), left to right
LEADS = [[(-1, 33.0), (14, 33.6), (30, 34.6)], [(36, 33.4), (52, 32.8), (64, 33.2)],
         [(-1, 37.4), (9, 36.8), (20, 37.6)], [(40, 36.6), (56, 37.4), (64, 36.8)]]
CELL, WATER, NSEEDS = _field()


def ice_colour(x, y):
    """The colour of a sheet's pixel: its far edge bright and rose with the low light, its top lilac, paler toward
    the far edge, a seam where it meets a nearer sheet, and a blue side face over the water below it."""
    i = CELL[y, x]
    depth = (y - HORIZON) / (N - HORIZON)
    thick = 1 if y < 46 else 2
    below = [y + t < N and WATER[y + t, x] for t in range(1, thick + 1)]
    calm = i < NSEEDS and y < CALM_ROW            # the far field: no edge where two sheets touch, a softer tone
    if calm:
        far = y - 1 <= HORIZON or WATER[y - 1, x]
        seam = False
        tone = random.Random(int(i)).uniform(-0.35, 0.35)
    else:
        far = y - 1 <= HORIZON or CELL[y - 1, x] != i
        seam = y + 1 < N and not WATER[y + 1, x] and CELL[y + 1, x] != i
        tone = random.Random(int(i)).uniform(-0.8, 0.8)
    if below[0] or (thick == 2 and below[1] and not far):
        c = ramp('qc_harp_ice', 2.0 if below[0] else 2.8)
    elif far:
        c = mix(ramp('qc_harp_ice', (7.8 if calm else 8.8) + 0.3 * tone), ramp('qc_river', 9.4), 0.3)
    else:
        st = 6.3 + 0.5 * tone + 0.8 * vnoise(x * 0.5, y * 1.8, 3.0, 31) - 0.6 * depth
        c = ramp('qc_harp_ice', st - (0.5 if seam else 0.0))
    warm = max(0.0, 1.0 - depth * 1.6)               # far ice takes the sky's rose
    haze = 0.7 * max(0.0, 1.0 - depth * 2.4) ** 1.2       # and melts into the glow on the water
    return mix(mix(c, ramp('qc_river', 9.0), 0.4 * warm), water_colour(x, y), haze)


# cracks along the seals' sheets' length (never toward us: that leaves a heart), as (x, y) points of a zigzag
CRACKS = [[(9, 54), (14, 53), (19, 54), (24, 53), (28, 54)], [(36, 57), (42, 56), (48, 57), (55, 56), (63, 57)],
          [(38, 44), (45, 45), (52, 44), (60, 45)]]
# a pressure ridge: a line of jumbled blocks across the near ice, (x, base row, height)
RIDGES = [[(x, 61 - (x // 7) % 2, (1, 2, 2, 1, 2, 1, 1, 2, 2, 1, 2, 1, 1, 2, 1, 1)[x % 16]) for x in range(0, 19)]]


def crack(im, pts):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for x in range(x0, x1):
            y = int(round(y0 + (y1 - y0) * (x - x0) / (x1 - x0)))
            if 0 <= x < N and not WATER[y, x]:
                put(im, x, y, ramp('qc_harp_ice', 3.4))
                if not WATER[y - 1, x]:
                    put(im, x, y - 1, ramp('qc_harp_ice', 7.6), 0.6)


def ridge(im, pts, seed):
    """A pressure ridge: blocks of broken ice pushed up in a line, each with a lit rose top, a blue face toward us and
    a shadow at its foot."""
    rnd = random.Random(seed)
    for (x, y, h) in pts:
        if not 0 <= x < N or WATER[y, x]:
            continue
        put(im, x, y + 1, ramp('qc_harp_ice', 3.0), 0.7)
        for t in range(h):
            put(im, x, y - t, ramp('qc_harp_ice', 4.0 + 0.8 * t + 0.6 * rnd.random()))
        put(im, x, y - h, mix(ramp('qc_harp_ice', 9.2 + 0.8 * rnd.random()), ramp('qc_river', 9.4), 0.25))


def pack(im):
    for y in range(HORIZON + 1, N):
        for x in range(N):
            if not WATER[y, x]:
                put(im, x, y, ice_colour(x, y))
    for pts in CRACKS:
        crack(im, pts)
    for i, pts in enumerate(RIDGES):
        ridge(im, pts, 50 + i)


def floe_paint(im, cells, ox, oy, depth, tone, thick, ends=0.5):
    """A small sheet adrift at (ox, oy) (after levis_ferry.py): a lit top, a bright far edge, a shaded near side
    `thick` rows deep, and each row's end pixels half water, so a step sideways changes no pixel by much."""
    shown = {(dx + ox, dy + oy) for dx, dy in cells if dy + oy > HORIZON}
    warm = max(0.0, 1.0 - depth * 1.6)
    for (x, y) in shown:
        end = (x - 1, y) not in shown or (x + 1, y) not in shown
        far_edge = (x, y - 1) not in shown
        if far_edge:
            c = mix(ramp('qc_harp_ice', 8.6 + 0.3 * tone), ramp('qc_river', 9.4), 0.3)
        else:
            c = ramp('qc_harp_ice', 6.0 + 0.4 * tone - 0.6 * depth)
        if end:
            c = mix(c, water_colour(x, y), ends)
        put(im, x, y, mix(c, ramp('qc_river', 9.0), 0.4 * warm))
    for (x, y) in shown:
        for t in range(1, thick + 1):
            if (x, y + t) not in shown and (x, y + t - 1) in shown:
                put(im, x, y + t, ramp('qc_harp_ice', 2.0 if t == 1 else 2.6))
    return shown


# small sheets adrift in the open water: (polygon, drift in pixels, pose it drifts out on, pose it drifts back on)
DRIFTERS = [
    ([(23.4, 46.6), (22.6, 45.4), (25, 44.6), (28.4, 45.0), (27.6, 46.6)], 1, 6, 22),
    ([(32.4, 41.4), (31.6, 40.4), (34.4, 39.6), (35.2, 40.4), (34.4, 41.4)], -1, 13, 28),
    ([(14.4, 57.6), (13.6, 56.6), (17.0, 56.0), (19.2, 56.6), (18.6, 57.6)], 1, 18, 2),
]


# ---- the seals: fixed hand-drawn sprites, mirrored for direction

# adults, facing left: K the dark head, k the short muzzle, H the harp mark running back and down the flank, G the
# silver coat, g its shade low on the body, L the dusk light along the back, f the fore flipper under the chest, F the
# hind flippers in a small fork at the tail. A teardrop, thickest at the shoulders, the head lifted a row. Each
# pose its own drawing.
ADULT = {
    'rest': [
        '.KK.........',
        'kKKGLL......',
        '..GGGHLLL...',
        '..GGGGHHGgF.',
        '..gfggggg.FF',
    ],
    'hump': [                          # hitching forward: the middle of the back humped up a row, the belly
        '.KK...LL....',                # still on the ice
        'kKKGLLGGL...',
        '..GGGGHHGL..',
        '..GGGGGGHgF.',
        '..gfggggg.FF',
    ],
    'raise': [                         # the head lifted high to look round
        'KK..........',
        'kKG.........',
        '..GGLL......',
        '..GGGHLLL...',
        '..GGGGHHGgF.',
        '..gfggggg.FF',
    ],
}
ADULT_SMALL = {
    'rest': [
        '.KK.......',
        'kKKGLL....',
        '..GGHLL...',
        '..GGGHHgF.',
        '..gfggg.FF',
    ],
}
# pups, facing left: a plump white teardrop, P its white coat, C the creamy back, p the lilac shade, n a tiny dark
# nose at the head's tip (no eyes), q the hind flippers in a small V.
PUP = {
    'curl': [                          # lying side-on, the head end rounded and a little raised
        '.PCC..q',
        'nPPCCP.',
        '.ppppPq',
    ],
    'roll': [                          # rolling over: rounder, a fore flipper up
        '..q....',
        '.PCCC.q',
        'nPPPPP.',
        '.ppppPq',
    ],
    'back': [                          # rolled onto its back and stretched long, a fore flipper raised
        '...q....',
        'nPPPPPPq',
        '.ppppppq',
    ],
}
PUP_SMALL = {
    'curl': [
        '.PC.q',
        'nPPC.',
        '.pppq',
    ],
}


def seal_legend(lit=0.0):
    return {
        'K': ramp('qc_harp_seal', 0.5), 'k': ramp('qc_harp_seal', 1.6), 'H': ramp('qc_harp_seal', 1.0),
        'G': ramp('qc_harp_seal', 7.6 + lit), 'g': ramp('qc_harp_seal', 6.0 + lit),
        'L': ramp('qc_harp_seal', 9.4 + lit), 'f': ramp('qc_harp_seal', 1.8), 'F': ramp('qc_harp_seal', 3.0),
    }


def pup_legend():
    return {'P': ramp('qc_harp_pup', 9.4), 'C': mix(ramp('qc_harp_pup', 9.6), '#FFE6C4', 0.45),
            'p': ramp('qc_harp_pup', 6.0), 'q': ramp('qc_harp_pup', 4.4), 'n': ramp('qc_harp_seal', 1.0)}


def mirror(rows):
    return [r[::-1] for r in rows]


def lay(im, rows, x0, y0, legend, flip=False, clip=None, shadow=True):
    """Paint a sprite with its top-left at (x0, y0), mirrored if flip; clip(x, y) False hides a pixel (under water).
    A blue shadow lies under it and one column beyond its tail and head, so it stands off the snow."""
    rows = mirror(rows) if flip else rows
    cells = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                cells[(x0 + i, y0 + j)] = legend[ch]
    if clip:
        cells = {q: c for q, c in cells.items() if clip(*q)}
    if shadow:
        bottom = {}
        for (x, y) in cells:
            bottom[x] = max(bottom.get(x, -1), y)
        for x, y in bottom.items():
            q = (x, y + 1)
            if q not in cells and (clip is None or clip(*q)):
                put(im, x, y + 1, ramp('qc_harp_ice', 3.0), 0.75)
    for (x, y), c in cells.items():
        put(im, x, y, c)
    return cells


HEAD = {                               # the diver's head up in the water, facing left, its wet crown catching the
    'up': ['.LL.', 'kKKK', '.KKK'],    # sky; and sinking
    'low': ['.LL.', '.KKK'],
}


# ---- the story: the diver, the splash and rings, the pup and the adult that looks round

DIVER_Y = 47              # the diver's top row on its floe
EDGE_L, EDGE_R = 7, 29    # the diver's floe's first and last columns of ice along its body's rows


def diver_pose(b):
    """The diver at pose b: ('seal', pose, x0) on its floe, ('head', pose, x, y) in the water, or None.
    It faces left throughout: it slides in at the floe's left end, comes up in the pool, and hauls out at the
    right end, hitching back along the floe to where it lay."""
    seq = {0: ('seal', 'rest', 8), 1: ('seal', 'rest', 8), 2: ('seal', 'rest', 8), 3: ('seal', 'hump', 7),
           4: ('seal', 'rest', 4), 5: ('seal', 'rest', 1), 6: ('seal', 'rest', -2),
           11: ('head', 'low', 27, 43), 12: ('head', 'up', 27, 42), 13: ('head', 'up', 27, 42),
           14: ('head', 'upr', 27, 42), 15: ('head', 'upr', 27, 42), 16: ('head', 'low', 27, 43),
           20: ('head', 'up', 30, 47), 21: ('seal', 'rest', 26), 22: ('seal', 'rest', 22), 23: ('seal', 'rest', 19),
           24: ('seal', 'rest', 18), 25: ('seal', 'hump', 16), 26: ('seal', 'rest', 14), 27: ('seal', 'hump', 12),
           28: ('seal', 'rest', 10), 29: ('seal', 'hump', 9), 30: ('seal', 'rest', 8), 31: ('seal', 'rest', 8)}
    return seq.get(b)


def diver_clip(x, y):
    return EDGE_L <= x <= EDGE_R


# rings on the water: (centre x, centre y, first pose, poses)
RINGS = [(4.5, 50.5, 6, 6), (28.5, 43.5, 17, 5)]
SPLASH = (2, 47, 4)               # the splash sprite's top-left where the diver enters, and the pose it starts on
# the splash, a pose a sprite: it grows over three poses and sinks over five, its tongues leaning out, its drops to
# one side. W white water, w its lilac shade.
SPLASHES = [
    (['.......', '.......', '.......', '..wWw..'], 0.8),
    (['.......', '.......', '..wW...', '.wWWWw.'], 0.9),
    (['...w...', '.w.W.w.', '..WWW..', '.WWWWWw'], 1.0),
    (['.......', '..w.w..', '..WWw..', '.WWWWW.'], 0.85),
    (['.......', '.......', '..wW...', '.wWWWw.'], 0.7),
    (['.......', '.......', '.......', '.wWWw..'], 0.5),
    (['.......', '.......', '.......', '..ww...'], 0.35),
]


def rings(im, b, water):
    for cx, cy, b0, n in RINGS:
        age = b - b0
        if not 0 <= age < n:
            continue
        r = 2.0 + 1.0 * age
        a = 0.85 * (1 - age / (n + 1))
        for y in range(int(cy - r) - 1, int(cy + r) + 2):
            for x in range(int(cx - r) - 2, int(cx + r) + 3):
                d = math.hypot((x + 0.5 - cx) / r, (y + 0.5 - cy) / (0.42 * r))
                w = max(0.0, 1.0 - abs(d - 1.0) * r * 0.9)
                if w > 0 and (x, y) in water:
                    put(im, x, y, ramp('qc_harp_sea', 8.4), a * w)


def splash(im, b):
    x0, y0, b0 = SPLASH
    age = b - b0
    if not 0 <= age < len(SPLASHES):
        return
    rows, a = SPLASHES[age]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in 'Ww':
                put(im, x0 + i, y0 + j, ramp('qc_harp_ice', 9.6 if ch == 'W' else 6.8), a)


def pup2_pose(b):
    """The pup on the middle floe rolls onto its back, stretches and rolls back."""
    return {9: 'roll', 10: 'roll', 11: 'back', 12: 'back', 13: 'back', 14: 'back', 15: 'roll'}.get(b, 'curl')


def b_raised(b):
    """The adult on the near right floe raises its head and lays it down again."""
    return 14 <= b <= 19


GULL = {
    'v': ['GG..G', '..GG.'],
    'a': ['.GGG.', 'G...G'],
}


def gulls(im, b, art):
    paths = [  # centre x, centre y, radius x, radius y, phase, pose offset, facing left
        (5.0, 13.0, 2.0, 1.5, 0.0, 0, False),
        (59.0, 21.0, 2.0, 1.5, 0.4, 1, True),
        (59.5, 6.0, 1.5, 1.0, 0.7, 0, False),
    ] if not art else [
        (20.0, 12.0, 3.0, 2.0, 0.0, 0, False),
        (48.0, 19.0, 3.0, 2.0, 0.4, 1, True),
        (58.0, 8.0, 2.0, 1.5, 0.7, 0, False),
    ]
    for cx, cy, rx, ry, ph, po, left in paths:
        gb = (b + po) // 2 * 2 - po
        a = 2 * math.pi * (gb / BEATS + ph)
        x, y = int(round(cx + rx * math.cos(a))), int(round(cy + ry * math.sin(a)))
        rows = GULL['v' if ((gb + po) // 4) % 2 == 0 else 'a']
        if left:
            rows = mirror(rows)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == 'G':
                    put(im, x - 2 + i, y - 1 + j, '#E8DEEE')


# ---- a frame

_BACK = {}


def back(art):
    """The still picture: the sky, the islands, the sea and the pack. Returns it and the open-water pixels (where
    rings may show)."""
    if art not in _BACK:
        im = np.zeros((N, N, 3))
        sky(im, art)
        islands(im)
        sea(im)
        pack(im)
        drift = set()
        for pts, _, _, _ in DRIFTERS:
            drift |= {(x + d, y + t) for x, y in poly_mask(pts) for d in (-1, 0, 1) for t in (0, 1)}
        water = {(x, y) for y in range(HORIZON + 1, N) for x in range(N) if WATER[y, x] and (x, y) not in drift}
        _BACK[art] = (im, water)
    im, water = _BACK[art]
    return im.copy(), water


def drifters(im, b):
    for pts, d, out, back_ in DRIFTERS:
        off = d if (out <= b < back_ if out < back_ else not back_ <= b < out) else 0
        depth = (max(q[1] for q in pts) - HORIZON) / (N - HORIZON)
        floe_paint(im, poly_mask(pts), off, 0, depth, 0.2, 1)


def frame(k, art):
    b = beat(k)
    im, water = back(art)
    rings(im, b, water)
    drifters(im, b)
    # the middle sheets' seals
    lay(im, ADULT_SMALL['rest'], 2, 40, seal_legend(), flip=True)
    lay(im, PUP[pup2_pose(b)], 13, 40 if pup2_pose(b) == 'roll' else 41, pup_legend())
    lay(im, ADULT_SMALL['rest'], 46, 40, seal_legend())
    lay(im, PUP_SMALL['curl'], 57, 42, pup_legend())
    # the diver
    d = diver_pose(b)
    if d and d[0] == 'head':
        _, pose, x, y = d
        rows = HEAD['low'] if pose == 'low' else (mirror(HEAD['up']) if pose == 'upr' else HEAD['up'])
        y0 = y + (1 if pose == 'low' else 0)
        bot = y0 + len(rows)
        # the ring of ripples round its neck, pale rose on the dark water, the head standing in it
        for yy in range(bot - 1, bot + 3):            # only its near half: the head stands above its far side
            for xx in range(x - 6, x + 10):
                e = math.hypot((xx + 0.5 - (x + 2)) / 4.6, (yy + 0.5 - (bot - 0.6)) / 1.6)
                wgt = max(0.0, 1.0 - abs(e - 1.0) * 3.2)
                if wgt > 0 and (xx, yy) in water:
                    put(im, xx, yy, ramp('qc_harp_sea', 8.6), 0.8 * wgt)
        lay(im, rows, x, y0, {'K': ramp('qc_harp_seal', 2.6), 'k': ramp('qc_harp_seal', 3.8),
                               'L': ramp('qc_harp_seal', 8.4)}, shadow=False)
    if d and d[0] == 'seal':
        _, pose, x = d
        lay(im, ADULT[pose], x, DIVER_Y, seal_legend(0.3), clip=diver_clip)
    if b_raised(b):
        lay(im, ADULT['raise'], 41, 49, seal_legend(0.3))
    else:
        lay(im, ADULT['rest'], 41, 50, seal_legend(0.3))
    lay(im, PUP['curl'], 55, 52, pup_legend())
    splash(im, b)
    gulls(im, b, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for k in range(FRAMES):
            b = beat(k)
            if b not in poses:
                poses[b] = np.clip(frame(k, art), 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'pack_ice')


def poses_sheet(path, art=True, scale=4):
    """Every pose of a version side by side at `scale`, for drafting."""
    from PIL import Image
    fr = film(art)
    ks = sorted({beat(k): k for k in range(FRAMES)}.values())
    side = N * scale + 4
    sheet = Image.new('RGB', (8 * side, math.ceil(len(ks) / 8) * side), (36, 36, 36))
    for i, k in enumerate(ks):
        sheet.paste(Image.fromarray(fr[k].astype('uint8')).resize((N * scale, N * scale), Image.NEAREST),
                    (i % 8 * side, i // 8 * side))
    sheet.save(path)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'draft':
        from PIL import Image
        out = sys.argv[2]
        for art in (False, True):
            im = Image.fromarray(film(art)[0].astype('uint8'))
            im.resize((512, 512), Image.NEAREST).save(os.path.join(out, f'draft-{"art" if art else "face"}.png'))
        poses_sheet(os.path.join(out, 'draft-poses.png'))
        sys.exit(0)
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
