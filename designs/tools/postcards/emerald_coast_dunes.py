"""emerald-coast-dunes: Emerald Coast, the last design of the Florida series.

The picture. A clear mid-morning on Florida's Emerald Coast, seen from among the dunes. A tall dune of sugar-white sand
fills the left: a solid hill whose crest line winds down toward us, the slope facing the sea cream in the sun, the
landward side lilac in its own shade. A second dune on the right, turned from the sun, closes the gateway and lays its
long shadow across the foreground. Between them opens the Gulf: blue at the horizon, deep green, emerald, pale green
over the bar, then white where it meets a strip of damp sand. Sea oats grow in clumps on the crests and large in the
foreground, green stems bending under drooping gold seed heads of uneven height. A small ghost crab sits by its burrow
in the shade. No people, no buildings, no signs, no fence; the birds are left to the series' other designs.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the dunes, the sea oats at rest, the emerald water, the crab
at home. A gust (GUST) crosses from left to right: each stem leans over as it passes and rises again (`wind`), and fine
sand streams off the great dune's crest in low streaks (`veil`). As it passes on to the right the crab scuttles down to
the surf, waits while the wash runs up to its feet, and scuttles home (`crab_at`). Two waves a loop roll in over the bar, run up
the sand and draw back (`reach`).

How it is drawn. The dunes are drawn in screen space from a skyline and a ridge line (VIEW), sunlit on one side of the
ridge and shaded on the other, with sand under every crest. Warm cream light, lilac shade and gold-green grasses keep
the white sand from reading as snow. Each stem is one curve bent by the wind, drawn in whole pixels; the crab is two
hand-drawn sizes with two leg poses each, moved by whole pixels.

Ramps this design adds to the series' fl_sky: fl_dune_sand, fl_emerald_sea, fl_dune_blade, fl_dune_oat, fl_dune_crab.

The face. The clock and the date sit on the still sky. Above row 28 the dunes do not move, and the only stems that do
stand in the side columns (x 0-9 and 55-63); the sand veil stays below that row. The art version lifts the horizon and
brings the great dune and its sea oats higher.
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
        "description": "Sea oats nod on tall sugar-white dunes above the emerald Gulf as a breeze passes, and a ghost "
                       "crab scuttles down to the surf and home again. #florida #beach #pixelart"}
# the series' pair: a warm white clock and a coral-pink date
TEXT = ('#FFFAF0', '#FFC6B8')

pk.register_ramps({
    # the series' clear morning sky (manatee_spring.py)
    'fl_sky': pk.make_ramp(['#0A2C7C', '#1240A0', '#1A58BA', '#2E78CE', '#5A9EDE', '#96C6EC', '#D2EAF6']),
    # sugar sand: mauve and lilac in the shade, a warm blush where the two meet, cream in the sun
    'fl_dune_sand': pk.make_ramp(['#52508A', '#6A6AA4', '#8482B6', '#A298BC', '#C6B0B6', '#E2D0BA', '#F3E4C8',
                                  '#FFF4DC']),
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

# hy: the horizon's row; shore: the water's mean edge; great, far: each dune's skyline (x, row); ridge: the great
# dune's crest line coming down toward us (row, x), sunlit to its left and shaded to its right; far_ridge likewise;
# foot: where the far dune meets the beach (x, row); oats: clumps, see OATS
VIEW = {
    True: dict(
        hy=26, shore=45.5,
        great=[(-1, 14), (6, 13), (11, 14), (16, 19), (21, 27), (26, 35), (32, 42), (40, 49), (50, 55), (64, 60)],
        ridge=[(13, 7), (18, 8), (25, 12), (32, 16), (39, 16.5), (46, 14), (54, 14), (64, 20)],
        far=[(41, 49), (46, 45), (50, 39.5), (54, 35), (58, 33), (64, 32.5)],
        far_ridge=[(32, 57), (37, 58.5), (43, 61), (49, 62.5), (56, 66)],
        foot=[(41, 49), (48, 51), (56, 53), (64, 55)],
        cast=[(0, 65), (18, 61), (32, 56.5), (48, 53.5), (64, 52)]),
    False: dict(
        hy=31, shore=48.5,
        great=[(-1, 18), (4, 18), (9, 22), (13, 28), (18, 35), (24, 42), (31, 48), (40, 53), (51, 57), (64, 61)],
        ridge=[(18, 2), (24, 4), (31, 9), (38, 13.5), (45, 14), (52, 12), (58, 13), (64, 18)],
        far=[(43, 50), (48, 46), (52, 40.5), (55, 36), (59, 33.5), (64, 33)],
        far_ridge=[(32, 57.5), (37, 59), (43, 61.5), (49, 63), (55, 66)],
        cast=[(0, 66), (20, 62), (34, 58.5), (50, 56), (64, 54)],
        foot=[(44, 50), (51, 52), (58, 54), (64, 56)]),
}


def sky_stops(art):
    """Deep azure overhead, a strong clear blue behind the clock and date, paling only just above the sea."""
    if art:
        return [(0, ramp('fl_sky', 0.5)), (10, ramp('fl_sky', 1.2)), (19, ramp('fl_sky', 2.2)), (25, ramp('fl_sky', 5.4)),
                (63, ramp('fl_sky', 5.4))]
    return [(0, ramp('fl_sky', 1.2)), (8, ramp('fl_sky', 1.7)), (16, ramp('fl_sky', 2.3)), (25, ramp('fl_sky', 2.9)),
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

def ripples(steep, seed, wave=3.4):
    """Faint wind ripples that follow the slope."""
    t = YY + steep * XX + 2.6 * vn(XX, YY, 9.0, seed)
    return np.sin(2 * math.pi * t / wave) * (vn(XX, YY, 8.0, seed + 1) > 0.45)


def dunes(art):
    """The two dunes as solid hills: (steps of fl_dune_sand, mask) each, the far one first."""
    v = VIEW[art]
    x = np.arange(N, dtype=float)
    out = []
    top, foot = curve(v['far'], x)[None, :], curve(v['foot'], x)[None, :]
    rx = curve(v['far_ridge'], YY[:, 0])[:, None]
    lit = sstep((XX - rx) / 2.4 + 0.5)
    down = np.clip((YY - top) / 22.0, 0, 1)
    s = lit * (9.1 - 2.0 * down) + (1 - lit) * (1.7 + 1.7 * down)
    mask = (YY >= np.round(top)) & (YY <= foot) & (XX >= v['far'][0][0])
    out.append((s + 0.25 * ripples(-0.5, 61), mask))
    top = curve(v['great'], x)[None, :]
    rx = curve(v['ridge'], YY[:, 0])[:, None]
    soft = 1.4 + 3.0 * np.clip((YY - 30) / 34.0, 0, 1)
    lit = sstep((XX - rx) / soft + 0.5)
    down = np.clip((YY - top) / 34.0, 0, 1)
    shade = 1.1 + 1.8 * np.clip((rx - XX) / 16.0, 0, 1)
    s = lit * (9.6 - 2.9 * down) + (1 - lit) * shade
    # the far dune's long shadow lies across the great dune's foot
    edge = curve(v['cast'], x)[None, :] + 1.2 * (vn(XX, 0, 6.0, 81) - 0.5)
    dark = sstep((YY - edge) / 1.6 + 0.5)
    s = s + (2.7 - 0.9 * np.clip((YY - edge) / 9.0, 0, 1) - s) * dark * (lit > 0.5)
    s = s + ripples(0.35, 71) * 0.4
    out.append((s, YY >= np.round(top)))
    return out


# ---- sea oats

# a clump: root (x, row), its stems (x offset, height, lean, head length), and the size of the tuft at its root
OATS = {
    True: [((18, 23), [(0, 8, 1, 3)], 3),
           ((12, 15), [(-3, 7, -2, 3), (0, 10, 0, 4), (2, 8, 3, 4)], 4),
           ((30, 40), [(-2, 5, -3, 3), (0, 9, 0, 4), (1, 5, 4, 3)], 3),
           ((60, 33), [(-4, 8, -2, 3), (-1, 12, -1, 4), (2, 9, 1, 4)], 5),
           ((6, 57), [(-4, 22, -2, 6), (-2, 36, -1, 7), (0, 25, 2, 7), (2, 34, 6, 8), (4, 27, 10, 7), (5, 18, 11, 6)], 12),
           ((17, 66), [(-2, 13, -2, 5), (2, 17, 4, 6)], 9),
           ((60, 65), [(-4, 11, -5, 5), (0, 17, -3, 6), (2, 12, 1, 4)], 9)],
    False: [((14, 30), [], 3),
            ((24, 43), [(-2, 5, -3, 3), (0, 9, 0, 4), (1, 5, 4, 3)], 3),
            ((61, 34), [(-3, 7, -1, 3), (0, 12, -1, 3)], 4),
            ((3, 60), [(-4, 33, 0, 5), (-2, 44, 1, 4), (1, 28, 5, 7), (3, 21, 9, 7), (4, 13, 9, 6)], 10),
            ((16, 66), [(0, 13, 1, 5), (3, 10, 5, 5)], 8),
            ((60, 65), [(-4, 9, -5, 5), (0, 14, -3, 6), (2, 10, 1, 4)], 8)],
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
            if not art and cx < 32 and cy - h < 30:      # beside the clock: the tall stems keep to the side column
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
HOME = {True: (45, 59), False: (45, 60)}
SHORE_SPOT = {True: (37, 47), False: (38, 51)}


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

VEIL = {True: (14, 25), False: (28, 38)}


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
        x0 = int(np.argmax(top > y))                    # the first column of open air in this row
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
