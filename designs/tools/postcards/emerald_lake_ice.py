"""emerald-lake-ice: Emerald Lake, a design of the Yukon series.

The picture. A late-winter afternoon at Emerald Lake in the southern Yukon, seen from a snowy slope above its near
shore. The small, rounded lake lies frozen glass-clear and glows through its ice: a vivid emerald where it is deep,
paling to turquoise and a milky aqua over the pale marl of its shallow edges, and a little bluer toward the far shore
where the ice gives back the sky. Wind has swept the snow off most of it, leaving soft curving streaks of drifted snow
across the ice (not covering it), long white fracture lines that wander across it, and little strings of frozen white
bubbles caught in the clear ice. Snowy scree slopes and rocky outcrops ring it, with a few dark spruce on its shores.
Behind it rise the mountains: two great peaks whose sunward (left) faces glow pink and gold at the top in the low sun
while their lower flanks and gullies fill with blue shadow, and a hazier ridge behind them. The sky is deep blue
overhead, paling through violet and rose to a pale gold low on the left, where the sun is setting off the panel. No
signs, lettering or people.

Something alive. A breath of wind sends snow streaks drifting across the ice; a raven flies across high above the
lake, its shadow sliding over the ice and the snow below in step, and it calls once with its beak open; the glint of
the low sun on the ice shifts slowly along it; the pink light on the peaks warms and fades.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the still frozen lake, the peaks glowing. The alpenglow
deepens and spreads down the faces (GLOW_RISE); a breath of wind runs across the lake from the left and thin streams
of loose snow drift over the ice and settle (GUST); the raven crosses from left to right, calling once in the middle
(RAVEN, CALL), while its shadow, its own shape blurred, crosses the lake in step; the sun's glint slides along the
ice and back (GLINT_OUT, GLINT_BACK); the glow eases back (GLOW_FALL), and everything is as in frame 0.

How it is drawn. The far range is built rank by rank, back to front (RANKS), as in kluane_dall_sheep.py: each peak has
a lit face and a shaded one parted by a ridge that wanders down from the summit, spurs and couloirs where bare rock
shows in masses, and the low sun reaching down each lit face from its summit; the change of the glow is a blend between
two finished pictures of the range, stepped in sixths on the beat. The lake is one rounded shore line (SHORE) with
bays and points; its colour comes from a depth that is deepest in a long basin off the lake's middle, so that the
green never makes a round pupil. The snow streaks, cracks and bubble strings are laid over it by hand-placed curves
and clusters. The raven is a set of fixed hand-drawn sprites (a V seen a little from below, a shallow glide, a call
with the beak open), never rotated. Every material is a ramp: the Yukon series' yk_ ramps and warm_snow() from
aurora_tent.py, and this design's yk_emerald_deep (the lake's green through clear ice), yk_emerald_shallow (the
turquoise shallows over the marl), yk_emerald_glow (the alpenglow), yk_emerald_dusk (the sky low over the range) and
yk_emerald_crag (the outcrops' rock).

The face. The clock and the date sit on the still deep-blue sky in the series' cream and pale gold pair. The great
peaks rise only in the side columns; across the middle the range stays below row 28, and there its glow changes only
below row 28, easing to nothing at the clock's space; the raven flies below row 28 there, in front of the far range,
so nothing at x 10-54 above row 28 changes. The art version raises the peaks across the middle, and its raven crosses
in front of their lit faces.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep, noise  # noqa: E402

SLUG = 'emerald-lake-ice'
FRAMES, SPEED = 48, 200
META = {"title": "Emerald Lake", "category": "nature",
        "description": "Emerald Lake in the Yukon lies frozen glass-clear and glowing green among snowy mountains, "
                       "snow streaks drifting over the ice as a raven's shadow crosses. #yukon #frozenlake #pixelart"}
TEXT = ('#FFF6E2', '#FFD596')

# ---- the Yukon series' light (aurora_tent.py): blue polar twilight, pink low sun on snow, the aurora's green

pk.register_ramps({
    'yk_twilight': pk.make_ramp(['#050A26', '#0A1540', '#14245E', '#26387E', '#4A4C96', '#86609E', '#D48AA4',
                                 '#FFC0A6']),
    'yk_snow': pk.make_ramp(['#0E1648', '#1E2C72', '#3A50A0', '#6E80C6', '#A8AADC', '#DCC6E4', '#FFE6E8',
                             '#FFF8F4']),
    'yk_aurora': pk.make_ramp(['#071C34', '#0A3448', '#0E5A5A', '#16886A', '#2EB878', '#7CE89A', '#D8FFD0']),
    'yk_pink_sun': pk.make_ramp(['#3E2058', '#7A3A78', '#C0608E', '#F090A4', '#FFC4BC', '#FFEEDC']),
    'yk_spruce': pk.make_ramp(['#03070F', '#06101C', '#0A1A28', '#102634', '#1A3644', '#2C4E5A']),
    'yk_window': pk.make_ramp(['#3A1430', '#7A2836', '#BC4E34', '#E8823A', '#FFB452', '#FFDC8C', '#FFF6D4']),
    'yk_ice': pk.make_ramp(['#08183C', '#0E2E5C', '#1A507E', '#3A82A4', '#7EBCC8', '#D4F2EE']),
    'yk_rock': pk.make_ramp(['#060A22', '#0C1434', '#162048', '#222E5C', '#344274', '#4C5A8C']),
    'yk_wood': pk.make_ramp(['#140C1C', '#2E1A26', '#52302E', '#7E4E3C', '#AC7654', '#DCA87C']),
    'yk_smoke': pk.make_ramp(['#262C5C', '#464E84', '#7278AA', '#A4A6CA', '#D4D2E6', '#F2EEF4']),
})

# ---- this picture's materials

pk.register_ramps({
    # the lake's green seen through clear ice: a deep bottle emerald to a vivid green and a pale mint
    'yk_emerald_deep': pk.make_ramp(['#04242E', '#063E40', '#0A5E50', '#0E8262', '#1AA674', '#46CC8E', '#9CEEBE',
                                     '#E2FFEE']),
    # the shallows over the pale marl: teal, turquoise, a milky aqua at the very edge
    'yk_emerald_shallow': pk.make_ramp(['#0C3A54', '#10627A', '#18909C', '#2CB8B4', '#64D8C8', '#AAF0E0',
                                        '#E6FFF8']),
    # alpenglow on the peaks: shaded lilac through rose to a gold-cream at the lit summits
    'yk_emerald_glow': pk.make_ramp(['#3C3E8E', '#6A4C9C', '#A65A9C', '#DA6E98', '#F68E98', '#FFAE9E', '#FFCEA6',
                                     '#FFEAC2']),
    # the sky low over the range: violet, rose, a pale gold on the sun's side
    'yk_emerald_dusk': pk.make_ramp(['#3E4692', '#6A56A0', '#A0689E', '#D4869E', '#F2AAA0', '#FFCCA6',
                                     '#FFE6B6']),
    # outcrops and crags: night-blue rock, its sunward faces touched with rose
    'yk_emerald_crag': pk.make_ramp(['#121634', '#1E2446', '#2E3258', '#42426C', '#58507C', '#74648A',
                                     '#987C94']),
})


def vnoise(x, y, scale=4.0, seed=0):
    """The kit's value noise, with a scale that may differ across and down: (sx, sy)."""
    if isinstance(scale, tuple):
        return pk.vnoise(x / scale[0], y / scale[1], 1.0, seed)
    return pk.vnoise(x, y, scale, seed)


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def warm_snow(level):
    """Snow in warm light (aurora_tent.py), from lilac through the low sun's rose to a pale amber: never olive."""
    if level < 0.5:
        return mix(ramp('yk_snow', 5.0), ramp('yk_pink_sun', 3.8), level * 2)
    return mix(ramp('yk_pink_sun', 3.8), ramp('yk_window', 5.6), (level - 0.5) * 2)


def calm_zone(x, y):
    """On the face: 1 where nothing may change (x 10-54, rows 0-27), easing to 0 over 4 px around it."""
    dx = max(0.0, 10 - x, x - 54)
    dy = max(0.0, y - 27)
    return 1 - smoothstep(math.hypot(dx, dy) / 4.0)


# ---- the story, by pose

GLOW_RISE, GLOW_FALL = (4, 11), (19, 27)    # the alpenglow deepens over these poses and eases back
GUST = (6, 24)                              # a breath of wind sends loose snow drifting over the ice
RAVEN = (8, 24)                             # the raven is in sight over these poses
CALL = (15, 17)                             # and calls with its beak open over these
GLINT_OUT, GLINT_BACK = (5, 13), (18, 27)   # the sun's glint slides along the ice and back


def env(p, rise, fall):
    return pk.hold(p, BEATS, rise, fall)


# ---- sky

def sky_stops(art):
    """Top to bottom: deep blue overhead, blue and violet, then rose and a pale gold low behind the range."""
    return [(0, ramp('yk_twilight', 2.2)), (10, ramp('yk_twilight', 3.1)), (20, ramp('yk_twilight', 3.9)),
            (25, ramp('yk_twilight', 4.4)), (28, ramp('yk_emerald_dusk', 1.0)), (31, ramp('yk_emerald_dusk', 3.0)),
            (34, ramp('yk_emerald_dusk', 5.2)), (38, ramp('yk_emerald_dusk', 7.4)), (63, ramp('yk_emerald_dusk', 8.4))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))
    # the sun is setting off the left edge: its gold lingers low on that side, a broad soft band with no disc
    for y in range(22, 44):
        for x in range(N):
            g = math.exp(-((x + 4) / 26.0) ** 2 - ((y - 34) / 7.0) ** 2)
            if not art and y < 28 and 10 <= x <= 54:
                g = 0.0
            put(im, x, y, ramp('yk_emerald_dusk', 9.6), 0.7 * g)


# ---- the far range: two great peaks lit pink and gold on their sunward (left) faces, a lower ridge between

# Each rank: its peaks (summit column, summit row, left slope, right slope, rows the low sun reaches down), the row
# where it ends, how much of the evening air lies over it, and a seed. Back to front.
RANKS = {
    True: [
        dict(peaks=[(4, 22, 0.7, 0.8, 6), (31, 20, 0.7, 0.75, 7), (62, 21, 0.8, 0.7, 6)],
             base=38, haze=0.36, seed=11),
        dict(peaks=[(15, 9, 1.0, 1.15, 15), (47, 6, 1.1, 0.95, 18)],
             base=40, haze=0.08, seed=23),
    ],
    False: [
        dict(peaks=[(4, 22, 0.7, 1.3, 6), (24, 29.2, 0.5, 0.5, 4), (40, 29.0, 0.5, 0.55, 4), (60, 20, 1.3, 0.7, 6)],
             base=38, haze=0.36, seed=11),
        dict(peaks=[(2, 10, 1.0, 1.8, 15), (32, 30.4, 0.6, 0.6, 5), (62, 8, 1.8, 1.0, 16)],
             base=40, haze=0.08, seed=23),
    ],
}


def rank_layer(rank, art):
    """One rank of peaks: {(x, y): (colour at the quiet glow, colour at the deep glow, cover)} (kluane_dall_sheep.py).
    Each peak has a lit face (left, toward the sun) and a shaded one, parted by a ridge that wanders down from the
    summit; spurs fan out across each face with couloirs between them where bare rock shows in masses; the low sun
    reaches only the upper faces, and below that everything is in blue shadow."""
    out = {}
    P, base, haze, seed, low = rank['peaks'], rank['base'], rank['haze'], rank['seed'], rank.get('low', False)

    def top(pk_, x):
        sx, sy, sl, sr, _ = pk_
        s = sl if x < sx else sr
        return sy + abs(x - sx) * s + 1.6 * (vnoise(x, sx, 2.3, seed) - 0.4) * min(1.0, abs(x - sx) / 2.0)
    for x in range(N):
        own = min(P, key=lambda q: top(q, x))
        sx, sy, sl, sr, reach = own
        t0 = top(own, x)
        y0 = max(0, int(math.floor(t0)))
        for y in range(y0, base + 1):
            cov = min(1.0, y + 1 - t0)
            down = max(0.0, y + 0.5 - sy)
            ridge = sx + (vnoise(down, sx, 3.0, seed + 3) - 0.45) * min(4.0, 0.5 * down)
            lit = x + 0.5 <= ridge
            half = max(1.0, down / (sl if lit else sr))
            u = min(1.0, abs(x + 0.5 - ridge) / half)
            f = u * 1.7 + 0.9 * vnoise(down * 0.35, u * 2 + (0 if lit else 9), 1.3, seed + 5)
            part = f - math.floor(f)
            spur = smoothstep(part / 0.4) * (1 - smoothstep((part - 0.7) / 0.3))
            gully = 1 - spur
            mass = vnoise(x * 0.7 + (0.45 if lit else -0.45) * y, y * 0.5, 3.2, seed + 9)
            rock = (gully > 0.5 and mass > 0.8 - 0.006 * down and 3 < down) and not low
            if not lit and 2 < down < 12 and 0 < x + 0.5 - ridge < 1.6 and vnoise(down, sx, 2.0, seed + 17) > 0.35:
                rock = not low
            edge = vnoise(x, y, 2.0, seed + 13)
            pair = []
            for deep in (0.0, 1.0):
                r = reach + 3.0 * deep + 3.0 * (spur - 0.5) + 2.0 * (edge - 0.5)
                sun = 0.0 if low else max(0.0, 1 - down / max(1.0, r)) ** 0.8
                if lit:
                    s = 2.4 + 5.8 * sun ** 0.6 + 0.7 * spur + deep * (0.9 - 0.5 * sun)
                    c = ramp('yk_emerald_glow', s)
                    c = mix(ramp('yk_snow', 3.2 + 1.4 * spur), c, smoothstep(sun * 3.0))
                    if deep:
                        c = mix(c, ramp('yk_pink_sun', 3.0), 0.3 * sun * (1 - 0.6 * sun))
                else:
                    s = 3.0 + 1.4 * spur + 0.8 * sun * (1 - u)
                    c = ramp('yk_snow', s)
                if low:
                    c = ramp('yk_snow', 2.4 + 0.9 * spur + 0.8 * (y == y0) - 0.04 * down)
                if rock:
                    c = mix(ramp('yk_emerald_crag', 4.4 + 1.0 * spur if lit else 3.0 + 0.6 * spur),
                            ramp('yk_emerald_glow', 3.0 + 1.0 * deep), (0.5 if lit else 0.15) * sun)
                if y == y0 and not low:
                    c = mix(c, ramp('yk_emerald_glow', 4.0 + 1.5 * sun + deep * sun), 0.4)
                foot = smoothstep((y - (base - 12)) / 12.0)
                c = mix(c, ramp('yk_snow', 1.8), 0.55 * foot)
                c = mix(c, sky_colour(art, min(y, 40)), haze)
                pair.append(c)
            out[(x, y)] = (pair[0], pair[1], cov)
    return out


_RANGE = {}


def far_range(art):
    """The sky and the whole far range as two images (quiet glow, deep glow) and the weight of the change per pixel."""
    if art in _RANGE:
        return _RANGE[art]
    lo = np.zeros((N, N, 3))
    sky(lo, art)
    hi = lo.copy()
    for rank in RANKS[art]:
        for (x, y), (c0, c1, cov) in rank_layer(rank, art).items():
            lo[y, x] += (arr(c0) - lo[y, x]) * cov
            hi[y, x] += (arr(c1) - hi[y, x]) * cov
    w = np.ones((N, N))
    if not art:
        for y in range(N):
            for x in range(N):
                w[y, x] = 1 - calm_zone(x, y)
    _RANGE[art] = (lo, hi, w)
    return _RANGE[art]


# ---- the lake: a small rounded lake seen from the slope above its near shore

# The shore: a rounded lake seen at a slant, a little wider on the near side, with gentle bays and points: a low snowy
# point on the left, a bay under the cliff on the right, the near shore hidden under the bank we look over.
def _shore():
    pts = []
    for i in range(72):
        t = 2 * math.pi * i / 72
        r = (1.0 + 0.035 * math.sin(2 * t + 0.9) + 0.03 * math.sin(3 * t + 2.0) + 0.02 * math.sin(5 * t + 0.3)
             - 0.12 * math.exp(-((t - math.pi) / 0.16) ** 2)                 # the point on the left
             + 0.05 * math.exp(-((t - 0.45) / 0.3) ** 2))                    # the bay under the cliff
        y = 49.6 + 10.6 * r * math.sin(t)
        x = 31.5 + 25.0 * r * math.cos(t) * (1 + 0.08 * math.sin(t))
        pts.append((x, y))
    return pts


SHORE = _shore()


def _cover(pts, ss=4):
    g = (np.arange(N * ss) + 0.5) / ss
    px, py = np.meshgrid(g, g)
    inside = np.zeros(px.shape, bool)
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        if y0 == y1:
            continue
        cross = ((y0 <= py) & (py < y1)) | ((y1 <= py) & (py < y0))
        xi = x0 + (py - y0) * (x1 - x0) / (y1 - y0)
        inside ^= cross & (px < xi)
    return inside


def _distances():
    """Each pixel's distance to the shore, in pixels: (inside the lake, outside it)."""
    ss = 4
    inside = _cover(SHORE, ss)
    g = (np.arange(N * ss) + 0.5) / ss
    edge = inside & ~(np.roll(inside, 1, 0) & np.roll(inside, -1, 0) & np.roll(inside, 1, 1) & np.roll(inside, -1, 1))
    ey, ex = np.nonzero(edge)
    ex, ey = g[ex], g[ey]
    din, dout = np.zeros((N, N)), np.zeros((N, N))
    cov = inside.reshape(N, ss, N, ss).mean(axis=(1, 3))
    for y in range(N):
        for x in range(N):
            d = np.sqrt(((ex - x - 0.5) ** 2 + ((ey - y - 0.5) * 1.6) ** 2).min())    # rows count more: seen at a slant
            if cov[y, x] >= 0.5:
                din[y, x] = d
            else:
                dout[y, x] = d
    return cov, din, dout


LAKE, DIN, DOUT = _distances()


def shelf_width(x, y):
    """How wide the marl shelf is along this part of the shore, in pixels: broad in the bays on the left and the
    near side, narrow under the steep right shore where the cliff drops straight in."""
    right = smoothstep((x - 44.0) / 8.0) * (1 - smoothstep((y - 50.0) / 5.0))
    left = 1 - smoothstep((x - 8.0) / 14.0)
    return 4.4 - 3.0 * right + 2.0 * left + 2.0 * (vnoise(x, y, 5.0, 93) - 0.5) + 1.2 * smoothstep((y - 52.0) / 6.0)


def depth(x, y):
    """The lake's depth, 0 at the shore to 1 in its deepest water: a long, bent basin lying off the middle, so that
    the green has no round centre."""
    xi, yi = min(N - 1, int(x)), min(N - 1, int(y))
    shelf = smoothstep(DIN[yi, xi] / max(1.0, shelf_width(x, y)))
    bx = (x - 35.0) / 20.0
    by = (y - (48.6 + 2.4 * bx - 1.6 * math.sin(bx * 2.6))) / 5.6
    basin = math.exp(-(bx * bx * 0.8 + by * by))
    lumps = vnoise(x * 0.6, y * 1.6, 6.0, 91)
    return shelf * (0.45 + 0.55 * basin) * (0.82 + 0.36 * lumps)


def ice_colour(x, y):
    """The clear ice and the green beneath it: emerald where deep, turquoise and a milky aqua over the marl."""
    d = depth(x + 0.5, y + 0.5)
    bay = smoothstep((shelf_width(x, y) - 5.0) / 1.5)          # the pale marl shows only in the broad bays
    shallow = ramp('yk_emerald_shallow', 4.2 + 0.9 * bay - 0.9 * smoothstep(d / 0.3))
    green = ramp('yk_emerald_deep', 5.4 - 2.8 * smoothstep((d - 0.3) / 0.6))
    c = mix(shallow, green, smoothstep((d - 0.2) / 0.4))
    # the ice gives back the blue sky a little toward the far shore, where we see it at a low angle
    far = 1 - smoothstep((y - 38.5) / 7.0)
    c = mix(c, ramp('yk_ice', 3.4), 0.22 * far)
    # broad soft sheen in the ice, lying along the lake
    c = mix(c, ramp('yk_emerald_shallow', 7.6), 0.14 * smoothstep((vnoise(x * 0.3, y, 4.0, 92) - 0.55) / 0.3))
    return c


# snow streaks: wind-drifted snow in soft curving streaks across the ice, swept from the left. Each is a curve
# (x from, x to, row at the start, rise over its length, bow, half-width at its widest, seed).
STREAKS = [
    (16, 54, 50.6, -2.4, 2.0, 1.25, 101),
    (7, 34, 55.6, 0.6, -1.6, 1.35, 104),
    (34, 58, 57.4, -1.2, -1.2, 1.1, 105),
    (22, 42, 45.0, -1.2, -1.0, 0.85, 102),
]


def streak_alpha(x, y):
    """How much drifted snow lies on the ice at (x, y), 0..1: thin at its ends, thickest in its middle, broken."""
    a = 0.0
    for x0, x1, y0, rise, bow, half, seed in STREAKS:
        if not x0 - 2 <= x <= x1 + 2:
            continue
        t = (x - x0) / (x1 - x0)
        tc = min(1.0, max(0.0, t))
        cy = y0 + rise * tc + bow * math.sin(math.pi * tc) + 0.6 * (vnoise(x, 0, 5.0, seed) - 0.5)
        # a rounded head on the upwind (left) end, trailing off downwind in a long tapering tail
        w = half * smoothstep(tc / 0.12) * (1 - tc) ** 0.7 * (0.75 + 0.5 * vnoise(x, 1, 3.5, seed + 1))
        d = abs(y - cy)
        v = smoothstep((w + 0.5 - d) / 0.9) * (1 - smoothstep((abs(t - 0.5) - 0.48) / 0.06))
        v *= 0.65 + 0.35 * smoothstep((vnoise(x * 0.5, y, 2.0, seed + 2) - 0.25) / 0.5)
        a = max(a, v)
    return a


def snow_on_ice(x, y, a):
    """Drifted snow: lilac and thin at its edges, a pale cream with the low sun's pink where it lies thick."""
    lit = vnoise(x * 0.8, y, 2.5, 111)
    return ramp('yk_snow', 5.0 + 1.6 * smoothstep((a - 0.35) / 0.5) + 0.3 * lit)


# long white fracture lines in the clear ice: each a wandering line (start, heading in degrees, steps, seed). None
# crosses another or a streak's thick middle, and none branches, so they make no letters or crosses.
CRACKS = [
    ((8.0, 48.4), -6.0, 12, 121),
    ((41.0, 40.2), 14.0, 15, 122),
    ((25.5, 41.4), 4.0, 10, 123),
]


def crack_pixels():
    out = {}
    for (sx, sy), head, steps, seed in CRACKS:
        x, y, a = sx, sy, math.radians(head)
        for i in range(steps):
            if noise(i, seed, 1) > 0.72:                   # a fracture turns in sharp kinks
                a += 0.9 * (noise(i, seed, 3) - 0.5)
            x += math.cos(a)
            y += 0.75 * math.sin(a)
            q = (int(math.floor(x)), int(math.floor(y)))
            strength = (0.75 + 0.25 * noise(i, seed, 2)) * min(1.0, (i + 1) / 3.0, (steps - i) / 3.0)
            out[q] = max(out.get(q, 0.0), strength)
    return out


CRACK = crack_pixels()

# strings of frozen bubbles: short uneven vertical strings of pale dots, never a pair or a diagonal
BUBBLES = [
    (14, 52, ((0, 0), (0, 1), (0, 3))),
    (47, 49, ((0, 0), (0, 2), (0, 3), (1, 5))),
    (31, 46, ((0, 0), (0, 2), (0, 3))),
    (53, 51, ((0, 0), (0, 1), (0, 3))),
    (38, 52, ((0, 0), (0, 2), (0, 3), (1, 4))),
    (20, 41, ((0, 0), (0, 1), (0, 3))),
]


def lake(im):
    for y in range(N):
        for x in range(N):
            cov = LAKE[y, x]
            if cov <= 0:
                continue
            c = ice_colour(x, y)
            drift = smoothstep((2.0 - DIN[y, x] - 2.6 * vnoise(x * 0.5, y, 3.0, 95)) / 0.5)
            k = CRACK.get((x, y), 0.0)
            if k:
                c = mix(c, ramp('yk_emerald_shallow', 9.6), k)
            s = streak_alpha(x + 0.5, y + 0.5)
            if s > 0:
                c = mix(c, snow_on_ice(x, y, s), min(1.0, 1.3 * s))
            if drift > 0:                                        # snow drifted onto the ice along the shore
                c = mix(c, ramp('yk_snow', 4.6 + 0.8 * vnoise(x, y, 3.0, 96)), 0.85 * drift)
            im[y, x] += (arr(c) - im[y, x]) * cov
    for bx, by, dots in BUBBLES:
        for i, (dx, dy) in enumerate(dots):
            x, y = bx + dx, by + dy
            near_crack = any((x + i, y + j) in CRACK for i in (-2, -1, 0, 1, 2) for j in (-2, -1, 0, 1, 2))
            if LAKE[y, x] > 0.9 and streak_alpha(x + 0.5, y + 0.5) < 0.2 and not near_crack:
                put(im, x, y, ramp('yk_emerald_shallow', 9.0), 0.7 - 0.12 * i)


# ---- the shores: snowy scree slopes, outcrops, a few spruce, and the near bank we look over

def bank(x):
    """The near bank's crest, the row where the snow slope we stand on hides the lake's near shore: lowest in the
    middle, rising to both corners."""
    u = (x - 30.0) / 34.0
    return 61.2 - 3.6 * u * u + 0.6 * (vnoise(x, 0, 5.0, 171) - 0.5)


def foot(x):
    """The range's foot, where the scree slopes begin."""
    return 35.0 + 0.8 * math.sin(x * 0.21 + 0.6) + 0.5 * (vnoise(x, 0, 4.0, 133) - 0.5)


# scree fans at the gully mouths along the range's foot: (column, row)
FANS = [(5.0, 34.5), (18.5, 35.5), (31.0, 34.6), (44.0, 35.2), (57.0, 34.2)]


def shores(im):
    """The ground round the lake: scree fans spreading from the gully mouths under the range, snow-covered in lilac
    with faint stripes of stone running down them and blue shadow between them, the slopes that face the low sun
    warmed with rose."""
    for y in range(32, N):
        for x in range(N):
            if LAKE[y, x] >= 1.0:
                continue
            f0 = foot(x + 0.5)
            if y + 1 <= f0:
                continue
            cov = min(1.0, y + 1 - f0)
            fan, rib = 0.0, 0.5
            for ax, ay in FANS:
                dy = y + 0.5 - ay
                if dy <= 0:
                    continue
                ang = math.atan2(x + 0.5 - ax, dy * 1.8)
                w = math.exp(-(ang / 0.75) ** 2) * math.exp(-dy / 11.0)
                if w > fan:
                    fan, rib = w, vnoise(ang * 9.0, dy * 0.25, 1.0, 131 + int(ax))
            rise = smoothstep(DOUT[y, x] / 8.0)                  # the slopes climb away from the shore
            facing = smoothstep((x - 34.0) / 22.0)              # the right-hand slopes face the low sun
            s = 3.0 + 1.6 * fan + 0.6 * rise + 0.7 * (rib - 0.5) * fan + 0.4 * (vnoise(x, y, 6.0, 132) - 0.5)
            c = ramp('yk_snow', s)
            c = mix(c, warm_snow(0.3 + 0.3 * fan), 0.5 * facing * (0.3 + 0.7 * fan))
            if rib > 0.72 and fan > 0.25:                       # stone showing through the snow on the fans
                c = mix(c, ramp('yk_emerald_crag', 3.6), 0.35 * smoothstep((rib - 0.72) / 0.1))
            im[y, x] += (arr(c) - im[y, x]) * (1 - LAKE[y, x]) * cov


def near_bank(im):
    """The snow slope we look from: its crest catches the low sun, the slope below it lies in blue shadow."""
    for x in range(N):
        top = bank(x + 0.5)
        for y in range(int(math.floor(top)), N):
            cov = min(1.0, y + 1 - top)
            d = y + 0.5 - top
            ripple = vnoise(x * 0.4 + 1.2 * d, d, (4.0, 1.5), 172)
            c = ramp('yk_snow', 3.6 - 0.25 * d + 0.6 * (ripple - 0.5))
            if d < 1.2:
                c = mix(c, mix(ramp('yk_snow', 6.2), ramp('yk_pink_sun', 4.4), 0.3), 0.75)
            im[y, x] += (arr(c) - im[y, x]) * cov


# outcrops: hand-placed crag faces (tone on yk_emerald_crag, polygon); the sunward faces lean left. A cliff drops into
# the lake on the right; a crag breaks the near bank on the left.
OUTCROPS = [
    (5.4, [(-0.5, 64.5), (-0.5, 58.4), (2.0, 56.2), (3.6, 58.8), (3.0, 64.5)]),
    (2.6, [(2.0, 56.2), (5.2, 57.0), (7.6, 60.2), (8.6, 64.5), (3.0, 64.5), (3.6, 58.8)]),
    ('snow', [(1.0, 57.8), (2.0, 56.6), (3.0, 57.4), (3.4, 58.6), (1.6, 58.8)]),
]

# the cliff on the right shore: long upright bands of rock dropping into the lake (column from, to, tone, top row,
# foot row). The faces that look left, toward the lake and the low sun, are lit and touched with rose.
CLIFF = [(52.4, 53.8, 4.2, 42.6, 45.0), (53.8, 55.0, 2.4, 41.0, 46.6), (55.0, 57.4, 5.6, 39.0, 48.6),
         (57.4, 58.4, 2.8, 37.6, 49.4), (58.4, 60.9, 5.2, 36.0, 50.4), (60.9, 61.8, 2.2, 35.0, 50.8),
         (61.8, 64.5, 4.4, 33.8, 51.2)]


def cliff(im):
    for x0, x1, tone, top, foot_ in CLIFF:
        for x in range(int(x0), int(math.ceil(x1))):
            a = max(0.0, min(1.0, x + 1 - x0, x1 - x))
            t = top + 1.2 * (vnoise(x, 0, 2.0, 145) - 0.5)
            f = foot_ + 0.8 * (vnoise(x, 1, 2.0, 146) - 0.5)
            for y in range(int(t), int(math.ceil(f)) + 1):
                cv = a * max(0.0, min(1.0, y + 1 - t, f - y + 0.5))
                down = (y - t) / max(1.0, f - t)
                st = tone + 0.6 * (vnoise(x * 2, y * 0.4, 1.5, 147) - 0.5) - 1.2 * down
                c = ramp('yk_emerald_crag', st)
                if tone > 4:
                    c = mix(c, ramp('yk_emerald_glow', 3.4), 0.35 * (1 - down))
                put(im, x, y, c, cv)
    # snow lying along the band tops, thicker on the lit bands
    for x0, x1, tone, top, foot_ in CLIFF:
        for x in range(int(x0), int(math.ceil(x1))):
            a = max(0.0, min(1.0, x + 1 - x0, x1 - x))
            t = top + 1.2 * (vnoise(x, 0, 2.0, 145) - 0.5)
            for k in range(2 if tone > 4 else 1):
                put(im, x, int(t) + k, mix(ramp('yk_snow', 5.4), warm_snow(0.45), 0.5 if tone > 4 else 0.0),
                    a * (0.85 if k == 0 else 0.45))



SS = 4
_G = (np.arange(N * SS) + 0.5) / SS


def cover(pts):
    """How much of each pixel the polygon pts [(x, y)] covers, as an N x N array (aurora_tent.py)."""
    px, py = np.meshgrid(_G, _G)
    inside = np.zeros(px.shape, bool)
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        if y0 == y1:
            continue
        cross = ((y0 <= py) & (py < y1)) | ((y1 <= py) & (py < y0))
        xi = x0 + (py - y0) * (x1 - x0) / (y1 - y0)
        inside ^= cross & (px < xi)
    return inside.reshape(N, SS, N, SS).mean(axis=(1, 3))


def outcrops(im):
    for tone, poly in OUTCROPS:
        cov = cover(poly)
        ys, xs = np.nonzero(cov > 0.02)
        for y, x in zip(ys, xs):
            if tone == 'snow':
                c = mix(ramp('yk_snow', 5.0), warm_snow(0.55), 0.6)
            else:
                c = ramp('yk_emerald_crag', tone + 0.8 * (vnoise(x, y, 2.2, 141) - 0.5))
            im[y, x] += (arr(c) - im[y, x]) * cov[y, x]


def far_spruce(im, cx, foot, height, width, seed, tone=0.0):
    """A small spruce on a far shore (aurora_tent.py): widening only from the tip down, a little snow on the side
    away from the sun."""
    for y in range(int(foot - height), int(foot) + 1):
        t = max(0.0, (y - (foot - height)) / height)
        w = width * (0.1 + 0.9 * t) * (0.85 + 0.3 * noise(y, seed, 51))
        for x in range(int(cx - w - 1), int(cx + w + 2)):
            a = max(0.0, min(1.0, w + 0.5 - abs(x + 0.5 - cx)))
            if a <= 0:
                continue
            s = 2.6 + tone + 0.8 * (noise(x, y, seed) - 0.5) - 0.6 * t
            put(im, x, y, ramp('yk_spruce', s), a)
            if x + 0.5 < cx - w * 0.2 and noise(x, y, seed + 3) > 0.5 and y % 2 == seed % 2:
                put(im, x, y, ramp('yk_snow', 4.4), 0.6 * a)


def tall_spruce(im, cx, foot, height, width, seed):
    """A near spruce at the panel's edge (aurora_tent.py): a narrow spire whose boughs hang in uneven clumps, a
    little club at the top, and lumps of snow on bough tops."""
    top = foot - height
    widths = {}
    for y in range(int(top), int(foot) + 1):
        t = max(0.0, (y - top) / height)
        clump = vnoise(0, y, 2.3, seed) * 0.7 + 0.3 * noise(y, seed, 62)
        club = 0.8 * math.exp(-((y - top - 2.2) / 1.5) ** 2)
        base = width * (0.08 + 0.92 * t ** 0.9)
        wl = base * (0.45 + 0.8 * clump) + club
        wr = base * (0.45 + 0.8 * vnoise(1, y, 2.1, seed + 9)) + club
        widths[y] = (wl, wr)
    for y, (wl, wr) in widths.items():
        for x in range(int(cx - wl - 1), int(cx + wr + 2)):
            dx = x + 0.5 - cx
            w = wl if dx < 0 else wr
            a = max(0.0, min(1.0, w + 0.5 - abs(dx)))
            if a <= 0:
                continue
            s = 2.0 + 0.8 * (noise(x, y, seed) - 0.5) - 0.6 * (y - top) / height
            put(im, x, y, ramp('yk_spruce', s), a)
        above = widths.get(y - 1, (0, 0))
        for x in range(int(cx - wl), int(cx + wr) + 1):
            dx = x + 0.5 - cx
            if abs(dx) > (above[0] if dx < 0 else above[1]) + 0.6 and abs(dx) < (wl if dx < 0 else wr) - 0.2:
                if noise(x, y, seed + 5) > 0.45:
                    put(im, x, y, mix(ramp('yk_snow', 5.0), warm_snow(0.5), 0.5 * (dx < 0)), 0.8)


# far spruce on the shores: (column, foot row, height, half-width at the foot, tone)
FAR_SPRUCE = [(2.5, 47.0, 9.0, 2.4, 0.3), (5.6, 44.0, 6.0, 1.9, 0.7), (9.2, 41.4, 3.6, 1.3, 1.2),
              (49.4, 38.8, 4.2, 1.4, 1.1)]


def trees(im, art):
    for i, (cx, foot, h, w, tone) in enumerate(FAR_SPRUCE):
        far_spruce(im, cx, foot, h, w, 151 + i, tone)
    tall_spruce(im, 59.5, 64.0, 14.0, 4.4, 161)


# ---- the light that changes: alpenglow, the glint, the wind's snow

def glint(im, p):
    """The low sun's glint on the ice: a short soft dash of pale gold that slides along the ice and back."""
    g = env(p, GLINT_OUT, GLINT_BACK)
    gx, gy = 19.0 + 10.0 * g, 42.0
    for x in range(int(gx) - 5, int(gx) + 7):
        for y in (gy - 1, gy, gy + 1):
            y = int(y)
            d = abs(x + 0.5 - gx) / (4.2 if y == gy else 2.0)
            a = max(0.0, 1 - d) ** 1.1 * (0.95 if y == gy else 0.3)
            if a > 0 and LAKE[y, x] > 0.9:
                put(im, x, y, mix(ramp('yk_snow', 7.2), ramp('yk_window', 6.4), 0.35), a)


# loose snow the wind carries over the ice: (row, the pose it sets out from the left shore, its length in pixels)
WISPS = [(43.4, 6, 9), (48.6, 7, 11), (53.2, 8, 8), (46.0, 10, 7), (57.0, 10, 10), (41.2, 12, 6), (51.0, 13, 9)]
WISP_SPEED = 3.0                                # pixels a pose


def gust(im, p):
    """A breath of wind runs across the lake from the left: thin streaks of loose snow drift over the ice, pale in
    the low light, each brightest at its head and trailing off behind, fading in off the left shore and out at the
    right. Each wisp keeps its own row, so a pixel sees one pass."""
    for row, start, length in WISPS:
        head = 4.0 + WISP_SPEED * (p - start)
        if head < 2 or head - length > 62:
            continue
        y = int(row)
        for x in range(int(head - length) - 1, int(head) + 2):
            if not 0 <= x < N:
                continue
            u = (head - (x + 0.5)) / length                     # 0 at the head, 1 at the tail's end
            a = smoothstep((u + 0.12) / 0.25) * (1 - smoothstep((u - 0.35) / 0.65))
            a *= 0.95 * min(1.0, LAKE[y, x] * 1.2) * (1 - smoothstep((x - 52.0) / 6.0))
            a = round(a * 8) / 8
            if a > 0:
                put(im, x, y, mix(ramp('yk_snow', 6.2), warm_snow(0.55), 0.3), a)
                if y + 1 < N:
                    put(im, x, y + 1, ramp('yk_snow', 5.4), 0.4 * a)


# ---- the raven: hand-drawn sprites facing right, never rotated

RAVEN_SPRITES = {
    'up': ['K......K.',
           '.K....KK.',
           '.KK..KK..',
           '..KKKKKBB',
           '..KKK....'],
    'down': ['.........',
             'KK.....KK',
             '.KKK.KKK.',
             '..KKKKKBB',
             '..KK.....'],
    'call': ['..........',
             'KK.....KK.',
             '.KKK.KKK.B',
             '..KKKKKKB.',
             '..KK....B.'],
}
RAVEN_COL = {'K': '#0A0A18', 'B': '#1C1C2A'}


def raven_at(p, art):
    """The raven's sprite top-left and its shadow's place at pose p, or None out of sight."""
    q = (p - RAVEN[0]) / (RAVEN[1] - RAVEN[0])
    if not 0 <= q <= 1:
        return None
    if art:
        x, y = -10 + 84 * q, 23 - 5 * math.sin(math.pi * q)
    else:
        x, y = -10 + 84 * q, 30.5 - 1.5 * math.sin(math.pi * q)
    sx, sy = x + 6 - 12 * q, 45 + 6 * q                       # its shadow on the lake, falling across it
    return x, y, sx, sy


def raven(im, p, art):
    at = raven_at(p, art)
    if at is None:
        return
    x, y, _, _ = at
    pose = 'call' if CALL[0] <= p < CALL[1] else ('up' if (p - RAVEN[0]) % 4 < 2 else 'down')
    x0, y0 = int(round(x)), int(round(y))
    for j, row in enumerate(RAVEN_SPRITES[pose]):
        for i, ch in enumerate(row):
            if ch in RAVEN_COL:
                put(im, x0 + i, y0 + j, RAVEN_COL[ch])


def raven_shadow(im, p, art):
    """The raven's shadow: its own shape, moved onto the ice and the snow below and blurred, darkening what it
    crosses toward a deep blue."""
    at = raven_at(p, art)
    if at is None:
        return
    _, _, sx, sy = at
    pose = 'up' if (p - RAVEN[0]) % 4 < 2 else 'down'
    rows = RAVEN_SPRITES[pose]
    shape = np.zeros((len(rows) + 2, len(rows[0]) + 2))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in RAVEN_COL:
                shape[j + 1, i + 1] = 1.0
    soft = shape.copy()
    soft[1:-1, 1:-1] = (shape[1:-1, 1:-1] * 4 + shape[:-2, 1:-1] + shape[2:, 1:-1] + shape[1:-1, :-2]
                        + shape[1:-1, 2:]) / 8.0
    x0, y0 = int(round(sx)) - 1, int(round(sy)) - 1
    deep = arr(ramp('yk_snow', 1.4))
    for j in range(soft.shape[0]):
        for i in range(soft.shape[1]):
            a = round(min(1.0, soft[j, i] * 1.5) * 4) / 4 * 0.85
            x, y = x0 + i, y0 + j
            if a > 0 and 0 <= x < N and 0 <= y < N:
                im[y, x] = im[y, x] * (1 - a) + (im[y, x] * 0.3 + deep * 0.7) * a


# ---- frames

_STILL = {}


def still(art):
    """Everything in front of the range, which never changes (lake, shores, cliff, outcrops, spruce), and where the
    range shows through it."""
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        lo, _, _ = far_range(art)
        im[:] = lo
        shores(im)
        lake(im)
        near_bank(im)
        cliff(im)
        outcrops(im)
        trees(im, art)
        # where the range shows through untouched by the ground, it takes the changing glow
        _STILL[art] = (im, np.all(np.abs(im - lo) < 1e-6, axis=2))
    return _STILL[art]


def frame_at(p, art):
    lo, hi, w = far_range(art)
    g = round(env(p, GLOW_RISE, GLOW_FALL) * 6) / 6
    sky_im = lo + (hi - lo) * (g * w)[..., None]
    base, open_ = still(art)
    im = base.copy()
    im[open_] = sky_im[open_]
    gust(im, p)
    glint(im, p)
    raven_shadow(im, p, art)
    raven(im, p, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'lake')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)[:5]}, keep=keep)
    pk.finish(problems, code)
