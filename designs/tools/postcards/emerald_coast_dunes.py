"""emerald-coast-dunes: Emerald Coast, the last design of the Florida series.

The picture. A clear mid-morning on Florida's Emerald Coast, seen from among the dunes. A broad, low dune of sugar-white
sand rolls across the left: a long rounded back, nowhere steeper than about 30 degrees, easing out into a concave foot.
The slope facing the sea is cream in the sun, the landward side lilac in its own shade, and the two meet along a soft,
wavering crest line through warm half-tones. The rounded shoulder of a nearer dune rises on the right, sunlit along its
back, and fainter dunes lie behind it. Beyond them the Gulf runs unbroken to the panel's edge: blue at the horizon,
deep green, emerald, pale green over the bar, then white where it meets the sand. Sea oats stand in two clumps, a small
one on the crest against the sky and a large one in the near corner, green stems bending under drooping gold seed
heads, with bare, faintly rippled sand between. A small ghost crab sits by its burrow. No people, no buildings, no
signs, no fence; the birds are left to the series' other designs.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the dunes, the sea oats at rest, the emerald water, the crab
at home. A gust (GUST) crosses from left to right: each stem leans over as it passes and rises again (`wind`), and fine
sand streams off the great dune's crest in low streaks (`veil`). As it passes on to the right the crab scuttles over
to the surf, waits while the wash runs up to its feet, and scuttles home (`crab_at`). Two waves a loop roll in over the
bar, run up the sand and draw back (`reach`).

How it is drawn. The dunes are drawn in screen space from a skyline and a ridge line (VIEW), sunlit on one side of the
ridge and shaded on the other, with sand under every crest. Warm cream light, lilac shade and gold-green grasses keep
the white sand from reading as snow. Each stem is one curve bent by the wind, drawn in whole pixels; the crab is two
hand-drawn sizes with two leg poses each, moved by whole pixels.

Ramps this design adds to the series' fl_sky: fl_dune_sand, fl_emerald_sea, fl_dune_blade, fl_dune_oat, fl_dune_crab.

The face. The clock and the date sit on the still sky. Above row 28 the dunes do not move, and the only stems that do
stand in the left side column (x 0-9); the sand veil stays below that row. The art version lifts the horizon and brings
the great dune higher, with its sea oats on the summit.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'emerald-coast-dunes'
FRAMES, SPEED = 48, 200
META = {"title": "Emerald Coast", "category": "nature",
        "description": "Sea oats nod on rolling sugar-white dunes above the emerald Gulf as a breeze passes, and a ghost "
                       "crab scuttles down to the surf and home again. #florida #beach #pixelart"}
# the series' pair: a warm white clock and a coral-pink date
TEXT = ('#FFFAF0', '#FFC6B8')

pk.register_ramps({
    # the series' clear morning sky (manatee_spring.py)
    'fl_sky': pk.make_ramp(['#0A2C7C', '#1240A0', '#1A58BA', '#2E78CE', '#5A9EDE', '#96C6EC', '#D2EAF6']),
    # sugar sand: mauve and lilac in the shade, a warm blush where the two meet, cream in the sun
    'fl_dune_sand': pk.make_ramp(['#4A4884', '#5E5E9E', '#7876B2', '#9A90BC', '#C2AEB6', '#DECDB8', '#F2E4CA',
                                  '#FFF6E4']),
    # the Gulf: blue at the horizon, deep green, emerald, pale green over the bar, the white of its edge
    'fl_emerald_sea': pk.make_ramp(['#0E3E92', '#0A5A90', '#06706E', '#078A62', '#16A86C', '#4CCB8A', '#96E6B2',
                                    '#D8F8D8']),
    # sea oats' stems and blades: deep green at the root to sunlit straw green
    'fl_dune_blade': pk.make_ramp(['#17382E', '#24523A', '#3E7040', '#6A8E46', '#A0AC58', '#D2CC80']),
    # their seed heads: warm brown to pale gold
    'fl_dune_oat': pk.make_ramp(['#6A4030', '#9A6436', '#CC9444', '#EEC266', '#FFE8A4']),
    # the ghost crab: a sandy shell, its amber shade and claws
    'fl_dune_crab': pk.make_ramp(['#4A2A3A', '#8A4A3C', '#CC7C40', '#F0B060', '#FFE0A0']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` pixels across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def sstep(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def ramp_img(name, steps):
    """A ramp sampled at an array of fractional steps."""
    r = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(steps, 0, len(r) - 1.0001)
    i = np.floor(s).astype(int)
    return r[i] + (r[i + 1] - r[i]) * (s - i)[..., None]


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def curve(pts, at):
    """A smooth curve through (a, b) points, sampled at `at`: monotone cubic, so it never overshoots."""
    a, b = (np.array(c, float) for c in zip(*pts))
    d = np.diff(b) / np.diff(a)
    m = np.concatenate([[d[0]], np.where(d[1:] * d[:-1] > 0, 2 * d[1:] * d[:-1] / (d[1:] + d[:-1] + 1e-9), 0), [d[-1]]])
    at = np.clip(np.asarray(at, float), a[0], a[-1])
    i = np.clip(np.searchsorted(a, at, side='right') - 1, 0, len(d) - 1)
    h = a[i + 1] - a[i]
    t = (at - a[i]) / h
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * b[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (-2 * t ** 3 + 3 * t ** 2) * b[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


# ---- the layout of each version

# hy: the horizon's row; shore: the water's mean edge; great, right: each dune's skyline (x, row), nowhere steeper than
# about 30 degrees; haze: the fainter dunes behind the right one, the farthest first; ridge: the great dune's crest line
# winding down toward us (row, x), shaded to its left and sunlit to its right; swale: a shallow hollow down its sunlit
# face (row, x)
VIEW = {
    True: dict(
        hy=26, shore=40.2,
        great=[(-1, 26), (4, 23.2), (9, 21.2), (14, 20.4), (19, 20.9), (23, 22.4), (27, 24.8), (31, 27.2), (35, 28.9),
               (39, 30.4), (43, 32.7), (47, 35.5), (51, 38.2), (57, 41.6), (64, 43.8)],
        ridge=[(19, 17), (24, 18.5), (29, 16), (35, 12), (42, 12), (49, 18), (55, 24), (64, 27)],
        swale=[(24, 33), (32, 37), (40, 36), (48, 33), (64, 34)],
        haze=[[(58, 41), (61, 39.6), (64, 39)], [(54, 43.4), (59, 41.6), (64, 40.8)]],
        right=[(18, 64), (27, 60.6), (35, 56.2), (42, 52.6), (49, 50.4), (55, 49.8), (60, 50), (64, 50.8)]),
    False: dict(
        hy=31, shore=44.2,
        great=[(-1, 30.5), (4, 28), (9, 26.4), (14, 25.8), (19, 26.3), (23, 27.6), (27, 29.8), (31, 32.2), (35, 33.9),
               (39, 35.4), (43, 37.7), (47, 40.4), (51, 43), (57, 45.8), (64, 47)],
        ridge=[(25, 17), (30, 18.5), (35, 16), (41, 12), (48, 13.5), (55, 21), (64, 27)],
        swale=[(30, 33), (38, 37), (46, 36), (54, 33), (64, 34)],
        haze=[[(58, 43.4), (61, 42), (64, 41.4)], [(54, 46), (59, 44.2), (64, 43.4)]],
        right=[(24, 64), (32, 60.6), (40, 56.4), (47, 53.2), (53, 51.8), (58, 51.6), (64, 53)]),
}


def sky_stops(art):
    """Deep azure overhead, a strong clear blue behind the clock and date, paling only just above the sea."""
    if art:
        return [(0, ramp('fl_sky', 0.3)), (10, ramp('fl_sky', 0.9)), (20, ramp('fl_sky', 1.7)), (25, ramp('fl_sky', 4.8)),
                (63, ramp('fl_sky', 5.4))]
    return [(0, ramp('fl_sky', 0.9)), (8, ramp('fl_sky', 1.4)), (16, ramp('fl_sky', 2.0)), (25, ramp('fl_sky', 2.6)),
            (28, ramp('fl_sky', 4.4)), (31, ramp('fl_sky', 6.2)), (63, ramp('fl_sky', 6.2))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


# ---- the Gulf

SURF = BEATS // 2                     # poses from one wave to the next: two waves a loop


def surf_phase(p):
    return ((p + 7) % SURF) / SURF


def reach(p):
    """How far up the sand the wash stands, in rows: it runs in quickly and draws back slowly."""
    u = surf_phase(p)
    return 3.0 * (sstep((u - 0.42) / 0.2) - sstep((u - 0.66) / 0.5) - sstep((u + 1 - 0.66) / 0.5) + 1) if u >= 0.42 \
        else 3.0 * (1 - sstep((u + 1 - 0.66) / 0.5))


def shoreline(art, p):
    x = np.arange(N, dtype=float)
    wob = 1.4 * (vn(x, 0, 9.0, 3) - 0.5) + 1.6 * (vn(x, 0, 21.0, 8) - 0.5)
    return VIEW[art]['shore'] + 0.045 * (x - 30) + wob + reach(p) * (0.7 + 0.5 * vn(x, 0, 13.0, 5)) - 1.2


def sea(im, art, p):
    v = VIEW[art]
    hy, depth = v['hy'], v['shore'] - v['hy']
    u = (YY - hy + 1.6 * (vn(XX, YY * 2.5, 11.0, 4) - 0.5)) / depth
    s = curve([(-0.1, 0.0), (0.0, 0.4), (0.14, 1.9), (0.3, 3.6), (0.46, 5.2), (0.6, 7.6), (0.7, 7.2), (0.8, 5.6),
               (0.92, 7.6), (1.05, 9.0), (1.5, 9.2)], u)
    # low swells: broken darker and lighter bars that drift a pixel and back
    sway = math.sin(2 * math.pi * p / BEATS)
    s = s + 1.1 * (vn(XX + sway, YY * 4.0, 9.0, 12) - 0.5) * sstep(u * 4)
    img = ramp_img('fl_emerald_sea', np.round(s * 2) / 2)
    mask = YY >= hy
    im[mask] = img[mask]
    # the breaker: one ragged crest that rises on the bar and rolls in to become the wash
    q = surf_phase(p)
    if 0.0 <= q < 0.5:
        row = hy + depth * (0.62 + 0.36 * q / 0.5)
        a = min(1.0, 4 * q + 0.35)
        for x in range(N):
            w = vn(x, 1, 7.0, 31) + 0.35 * vn(x, 1, 2.6, 32)
            if w > 0.62 - 0.35 * q:
                y = int(round(row + 1.6 * (vn(x, 0, 12.0, 6) - 0.5) + 0.02 * (x - 30)))
                put(im, x, y, ramp('fl_emerald_sea', 10), a)
                put(im, x, y + 1, ramp('fl_emerald_sea', 5.0), 0.45 * a)


def beach(im, art, p):
    """The flat sand in the gap: sunlit, wet and darker just below the wash."""
    edge = shoreline(art, p)
    dry = shoreline(art, 0) * 0 + VIEW[art]['shore'] + 0.045 * (np.arange(N) - 30) + 3.4
    s = 7.0 + 1.0 * (vn(XX, YY * 2.2, 10.0, 41) - 0.5)
    wet = np.clip((dry[None, :] - YY) / 2.5 + 0.5, 0, 1)
    s = s - 2.3 * wet
    img = ramp_img('fl_dune_sand', np.round(s * 2) / 2)
    e = np.round(edge)[None, :]
    mask = YY > e
    im[mask] = img[mask]
    for x in range(N):
        y = int(e[0, x])
        put(im, x, y, ramp('fl_emerald_sea', 10))
        if vn(x, 4, 5.0, 17) > 0.5:
            put(im, x, y - 1, ramp('fl_emerald_sea', 9.4), 0.8)


# ---- the dunes

def ripples(seed, wave=4.8):
    """Faint wind ripples: long shallow arcs across the slope, in soft patches."""
    t = YY - 0.16 * XX + 0.006 * (XX - 34) ** 2 + 2.4 * vn(XX, YY, 14.0, seed)
    return np.sin(2 * math.pi * t / wave) * sstep((vn(XX, YY, 10.0, seed + 1) - 0.4) / 0.3)


def dunes(art):
    """The dunes as solid hills: (steps of fl_dune_sand, mask) each, the farthest first. Where sun and shade meet, the
    edge is soft and wavering, through the warm half-tones between them."""
    v = VIEW[art]
    x = np.arange(N, dtype=float)
    out = []
    for j, pts in enumerate(v['haze']):                  # faint with distance: half-tones, a little sun on top
        top = curve(pts, x)[None, :]
        s = 6.0 + 0.4 * j - 0.4 * (YY - top)
        out.append((s, (YY >= np.round(top)) & (XX >= pts[0][0])))
    # the great dune: shaded to the left of its ridge line, sunlit to the right
    top = curve(v['great'], x)[None, :]
    down = np.clip((YY - top) / 30.0, 0, 1)
    rx = curve(v['ridge'], YY[:, 0])[:, None] + 3.0 * (vn(0, YY, 6.0, 71) - 0.5)
    lit = sstep((XX - rx) / 7.0 + 0.5)
    hollow = np.exp(-((XX - curve(v['swale'], YY[:, 0])[:, None]) / 5.0) ** 2) * sstep((YY - top - 3) / 8.0)
    s = lit * (9.0 - 2.9 * sstep(down * 1.3) - 0.8 * hollow - 0.8 * sstep((XX - 40) / 12.0)) + (1 - lit) * (1.0 + 1.4 * down)
    out.append((s + ripples(71) * (0.2 + 0.2 * lit), YY >= np.round(top)))
    # the right one, nearest us: the sun lies over its rounded back, and its near side falls into shade
    top = curve(v['right'], x)[None, :]
    back = 1.2 + 0.08 * np.clip(XX - 30, 0, 34) + 2.0 * (vn(XX, 0, 9.0, 64) - 0.5)
    lit = 1 - sstep((YY - top - back) / 5.0 + 0.3)
    s = lit * 8.2 + (1 - lit) * 1.8
    out.append((s + ripples(61) * 0.25, (YY >= np.round(top)) & (XX >= v['right'][0][0])))
    return out


# ---- sea oats

# a clump: root (x, row), its stems (x offset, height, lean, head length), and the size of the tuft at its root
OATS = {
    True: [((12, 21), [(-3, 6, -3, 3), (-1, 11, -1, 4), (2, 8, 4, 4)], 4),
           ((8, 64), [(-4, 22, -2, 6), (-2, 33, -1, 7), (0, 25, 3, 7), (2, 29, 8, 7), (4, 20, 11, 6), (6, 11, 13, 5)],
            18)],
    False: [((3, 29), [(-2, 7, -1, 3), (0, 12, 0, 4), (1, 6, 3, 3)], 4),
            ((8, 66), [(-4, 19, -2, 5), (-2, 30, -1, 6), (0, 23, 3, 6), (2, 26, 8, 6), (4, 18, 11, 6), (6, 10, 13, 5)],
             16)],
}
GUST = (3, 11, 13)                    # the pose it enters on the left, poses to cross, poses it takes to pass a stem


def wind(x, p):
    """How hard the gust pushes at column x, 0..1: one soft rise and fall a loop, from left to right."""
    start, cross, length = GUST
    u = (p - start - cross * x / N) / length
    if not 0 < u < 1:
        return 0.0
    return float(sstep(u / 0.35) * (1 - sstep((u - 0.45) / 0.55)))


def stem_path(x0, y0, h, lean, push):
    """The pixels of one stem from its root to the bend at its top, and the bend itself."""
    out = []
    for i in range(int(h * 3) + 1):
        t = i / (h * 3)
        x = x0 + lean * t ** 2.0 + push * t ** 2.2
        y = y0 - h * t + 0.28 * abs(push) * t ** 2
        q = (int(round(x)), int(round(y)))
        if not out or out[-1] != q:
            out.append(q)
    return out


def oats(im, art, p):
    for (cx, cy), stems, tuft in OATS[art]:
        near = tuft > 4
        for j, (dx, h, lean, head) in enumerate(stems):
            b = wind(cx + dx + lean, p)
            push = b * (0.8 + 0.11 * h)
            if not art and cx < 10 and cy < 30:      # beside the clock: the tall stems keep to the side column
                push = min(push, 11.0 - (cx + dx + lean) - head)
            path = stem_path(cx + dx, cy, h, lean, push)
            for i, (x, y) in enumerate(path):
                put(im, x, y, ramp('fl_dune_blade', 3.5 + 4.2 * i / len(path) + (j % 2) * 0.8))
            # the seed head nods over downwind: a drooping spray of flat spikelets, widest in its middle
            x, y = path[-1]
            full = (1, 2, 3, 3, 2, 3, 2, 1) if near else (1, 2, 2, 1)
            fall = (0.1 if near else 0.2) + 0.02 * (j % 3)
            for i in range(head):
                hx = x + i - 1
                hy = int(round(y + fall * i * i * (1 - 0.4 * b)))
                wide = full[min(len(full) - 1, int(i * len(full) / head))]
                for m in range(wide):
                    put(im, hx, hy + m, ramp('fl_dune_oat', 8.6 - 2.3 * m - 1.5 * ((i + m + j) % 3 == 0)))
        # the blades at the root: a dense tuft of arching leaves
        n = tuft * 2
        for j in range(n):
            a = -1 + 2 * (j + 0.5) / n
            ln = tuft * (0.75 + 0.5 * float(_hash(j, cx, 5)))
            b = wind(cx, p) if stems else 0.0
            for i in range(int(ln * 2) + 1):
                t = i / (ln * 2)
                x = cx + a * tuft * 0.3 + a * ln * 0.9 * t + b * 0.16 * tuft * t * t
                y = cy - ln * 0.95 * t * (1 - 0.35 * abs(a)) + 0.7 * ln * abs(a) * t ** 3
                put(im, int(round(x)), int(round(y)), ramp('fl_dune_blade', 1.6 + 3.4 * t + 2.2 * (j % 3 == 0)))


# ---- the ghost crab

CRAB = {                              # seen from the front, walking sideways: two leg poses, near and far
    'near': (['..k..k...', 'c.BBBB.cc', 'ccBBBBBc.', '.lbbbbl..', 'l.l..l.l.'],
             ['..k..k...', 'c.BBBB.cc', 'ccBBBBBc.', 'l.bbbb.l.', '.l.ll..l.']),
    'far': (['..k.k..', 'cBBBBBc', '.lbbbl.', 'l.....l'], ['..k.k..', 'cBBBBBc', '.lbbbl.', '.l...l.']),
}
CRAB_LEGEND = {'k': ('fl_dune_crab', 0), 'B': ('fl_dune_crab', 7.4), 'b': ('fl_dune_crab', 4.4),
               'c': ('fl_dune_crab', 5.2), 'l': ('fl_dune_crab', 2.6)}
HOME = {True: (34, 51), False: (37, 55)}
SHORE_SPOT = {True: (51, 40), False: (51, 45)}


def crab_at(art, p):
    """(x, row of its feet, walking) at pose p: home, down to the wash, a pause at its edge, home again."""
    way = [(0, 0.0), (9, 0.0), (18, 1.0), (21, 1.0), (30, 0.0), (32, 0.0)]
    u = float(np.interp(p, *zip(*way)))
    (x0, y0), (x1, y1) = HOME[art], SHORE_SPOT[art]
    return int(round(x0 + (x1 - x0) * u)), int(round(y0 + (y1 - y0) * u)), 0 < u < 1


def crab(im, art, p):
    hx, hy = HOME[art]
    for dx, a in ((3, .7), (4, .9), (5, .9), (6, .7)):      # its burrow
        put(im, hx + dx, hy, ramp('fl_dune_sand', 0), a)
    x, y, go = crab_at(art, p)
    size = 'near' if y > hy - 7 else 'far'
    rows = CRAB[size][p % 2 if go else 0]
    for i in range(1, len(rows[0]) - 1):              # its shadow lies between its legs, so no pale gap shows there
        put(im, x - 4 + i, y, ramp('fl_dune_sand', 1.0), 0.85)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                put(im, x - 4 + i, y - len(rows) + 1 + j, ramp(*CRAB_LEGEND[ch]))


# ---- the veil of sand

VEIL = {True: (22, 29), False: (28, 35)}


def veil(im, art, p):
    """Fine sand lifted off the great dune's crest by the gust: low streaks that leave the crest along its upper
    slope, trail downwind and thin out."""
    t = (p - 5) / 15.0
    if not 0 < t < 1:
        return
    up = math.sin(math.pi * t) ** 0.7
    y0, y1 = VEIL[art]
    top = np.round(curve(VIEW[art]['great'], np.arange(N)))
    for y in range(y0, y1 + 1):
        x0 = 18 + int(np.argmax(top[18:] > y))          # the first column of open air beyond the crest
        reach_ = 13 - 0.5 * (y - y0) + 4 * float(_hash(y, 3, 9))
        for i in range(int(reach_)):
            w = (0.35 + 0.65 * float(_hash(y, 1, 23))) * sstep((vn(x0 + i - 1.6 * p + 5 * y, y * 7, 7.0, 51) - 0.2) / 0.4)
            put(im, x0 + i, y, ramp('fl_dune_sand', 9), 0.85 * up * float(w) * (1 - i / reach_) ** 0.9)


_STILL = {}


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(sky_colour(art, y))
        _STILL[art] = im, [(ramp_img('fl_dune_sand', np.round(s * 2) / 2), m) for s, m in dunes(art)]
    return _STILL[art]


def frame_at(p, art):
    sky, hills = still(art)
    im = sky.copy()
    sea(im, art, p)
    beach(im, art, p)
    for img, mask in hills:
        im[mask] = img[mask]
    veil(im, art, p)
    crab(im, art, p)
    oats(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'dunes')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'morning': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
