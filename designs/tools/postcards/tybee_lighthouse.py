"""tybee-lighthouse: Tybee Island, from the Georgia series.

The picture. Sunrise on Tybee Island, seen from among the dunes. The lighthouse stands left of the middle behind the
first dune: a tall tower of eight sides that narrows as it climbs, black at its foot, white for a third of its height,
black again under its gallery, with a black watch room, a lantern and a domed cap. Three of its sides show, the left one
in violet shade, the right one lit by the low sun, and tiny windows climb the middle one. The lamp still glows, softly
and steadily, with no beam. Low dark shrubs grow at its foot. In front roll dunes of warm sand with violet shade, and
sea oats rise from them, green stems arching over under drooping gold seed heads. To the right, beyond the sand, lies a
glimpse of blue-green sea with the sun half risen on its horizon and a peach shine below it, under a sky that goes from
morning blue through rose to peach.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. A breath of wind comes off the sea and the oats lean over and rise
again, the right-hand ones first (`gust`). Three brown pelicans glide in from the right in file, each giving a slow
wingbeat or two in its turn, pass behind the tower and leave on the left (`pelicans`). A small wave runs up the beach
and drains away (`run_up`), and the morning is still again. The film starts at story pose START, so that frame 0 shows
the first pelicans out over the sea.

How it is drawn. The tower is drawn row by row from its two outlines and its band rows (PLAN), each band's edge bent down
on the side faces, as seen from below. The dunes are solid hills from a skyline and a ridge line, sunlit to the right of
it and shaded to the left, with the sun along each crest. The pelicans are two hand-drawn sprites moved by whole pixels.

The face. The scene is drawn again: the tower is slimmer and stands in the left side column, its steep side to the
panel's edge, the pelicans keep below row 28, and the clock and the date sit on open sky.

Ramps: the series' ga_ ramps (savannah_azaleas.py) and this picture's own, ga_tybee_black, ga_tybee_sand,
ga_tybee_blade, ga_tybee_oat and ga_tybee_pelican.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tybee-lighthouse'
FRAMES, SPEED = 48, 200
META = {"title": "Tybee Island", "category": "nature",
        "description": "Tybee Island's black and white lighthouse stands over the dunes at sunrise while sea oats bend in "
                       "the breeze and brown pelicans glide past. #georgia #lighthouse #pixelart"}
# the series' pair: a deep indigo clock and a deep plum date, for open morning skies
TEXT = ('#17103C', '#4A0A38')
SKY_TEXT_MIN = 2.5                    # the lowest step of ga_sky that keeps the text at 4.5:1

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # morning sky: 0-2 dusk blue, 3-4 morning blue, 5-6 lilac to rose, 7-8 peach, 9-10 pale gold
    'ga_sky': pk.make_ramp(['#38489A', '#5C7CC6', '#8CB2E4', '#C2C6E4', '#F4C2BE', '#FFD0A6', '#FFEBC6']),
    # azalea, cherry and peach blossom: violet shade, rose, pink, palest pink
    'ga_pink': pk.make_ramp(['#3C1650', '#841C64', '#CE3480', '#F2669E', '#FFA2C2', '#FFE2E4']),
    # fresh spring green: lawns, new leaves, crops
    'ga_leaf': pk.make_ramp(['#0C2A3A', '#14483E', '#2A7040', '#5CA044', '#A6CE56', '#E8F2A0']),
    # evergreen: live oak, pine, cypress, palmetto
    'ga_oak': pk.make_ramp(['#0E1C32', '#15323E', '#225040', '#42723E', '#869C48', '#DCCC7C']),
    # marsh, creek and sea: deep blue-green to a peach-lit shine
    'ga_marsh': pk.make_ramp(['#0A2A42', '#125064', '#2A7E86', '#62AEA8', '#B0D8C4', '#FAECD0']),
    # red clay (2-4), brick (5-6) and warm sand (7-10)
    'ga_clay': pk.make_ramp(['#46223E', '#843C48', '#BC604C', '#DE8C66', '#F4BC92', '#FFE8C8']),
    # pale stone, white paint, foam: violet in shade, cream in the sun
    'ga_stone': pk.make_ramp(['#3C3862', '#6A6892', '#A09EB6', '#D4CAC8', '#F6E8D8', '#FFFCF2']),
    # Spanish moss, lichen, bleached driftwood
    'ga_moss': pk.make_ramp(['#2A3C46', '#48605F', '#70887A', '#9CB098', '#CCD6B8', '#F4F0D4']),
    # dark wood and bark: plum-black to a peach-lit edge
    'ga_wood': pk.make_ramp(['#1A1028', '#341F38', '#583842', '#885C54', '#C08E76', '#F2CCA6']),
    # distance: blue hills, lilac trees, peach haze
    'ga_haze': pk.make_ramp(['#586898', '#7A8AB0', '#A2AAC4', '#CCBECC', '#EFCEC4', '#FFE4CC']),
    # this picture's own: the tower's black paint, violet-black in shade to a peach-lit edge
    'ga_tybee_black': pk.make_ramp(['#100E26', '#1E1A38', '#30284A', '#4C3A56', '#8A5C5E', '#E0A480']),
    # dune sand at dawn: violet shade, mauve, rose, warm sand, pale gold
    'ga_tybee_sand': pk.make_ramp(['#54487E', '#7C6696', '#AC829A', '#DCA490', '#F6C898', '#FFE6BC']),
    # sea oats: blue-green root to straw, and their seed heads
    'ga_tybee_blade': pk.make_ramp(['#1C3A40', '#2C5646', '#527A48', '#8C9C50', '#CCBE70', '#F4E2A0']),
    'ga_tybee_oat': pk.make_ramp(['#5E3440', '#93543C', '#CC8A3E', '#F0BA58', '#FFE29A']),
    # the brown pelicans: dark flight feathers to silver-brown backs
    'ga_tybee_pelican': pk.make_ramp(['#221A2C', '#3C2C38', '#5C4646', '#84685C', '#B0917A', '#D8BC9C']),
})


# ---- helpers the series shares (savannah_azaleas.py)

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
    """Smooth value noise in 0..1 on arrays, features about `scale` across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (0.64, -0.77)                   # toward the sun: upper right


def dot(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[int(y), int(x)] += (arr(c) - im[int(y), int(x)]) * a


def clumps(im, name, blobs, seed=0, base=3.0, lift=2.8, rag=0.42, top=9.6, crown=0.0, low=0.8, flat=1.1):
    """Leaves or blossom as overlapping ragged rounds, back to front, each lit from the upper right. blobs:
    (x, y, radius, brighter by). crown > 0 also shades the whole group as one round form."""
    mx, my = np.mean([b[0] for b in blobs]), np.mean([b[1] for b in blobs])
    for i, (cx, cy, r, more) in enumerate(blobs):
        ux, uy = XX - cx, YY - cy
        g = _hash(XX, YY, seed + 13.0 * (i % 7))
        on = np.hypot(ux, uy * flat) < r * (1 - rag / 2 + rag * g)
        s = base + more + lift * (ux * SUN[0] + uy * SUN[1]) / r + 1.1 * (g - 0.5)
        s = s + crown * ((XX - mx) * SUN[0] + (YY - my) * SUN[1])
        im[on] = colours(name, whole(np.clip(s, low, top)))[on]


def curve(pts, at):
    """A smooth line through (a, b) points, sampled at `at`: monotone cubic, so it never overshoots."""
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

# tower: cx, its middle column; the first row of each part, top to bottom; half, its half-width by row.
# dunes, back to front: skyline (x, row), ridge (row, x): sunlit to the right of it, shaded to the left; lit: its tone.
PLAN = {
    True: dict(
        horizon=39, sun=(36, 39), shore=[(20, 44.0), (40, 45.2), (64, 46.2)], run=3.4,
        sky=[(0, 0.9), (10, 2.2), (19, 4.2), (27, 5.8), (34, 7.0), (39, 7.7), (63, 7.7)],
        clouds=[(8, 36, 59, 2.6, 1), (13, 53, 73, 2.2, 2), (12, -8, 9, 2.2, 6), (31, 46, 60, 1.3, 4)],
        tower=dict(cx=19.5, ball=1, dome=2, glass=4, watch=8, gallery=10, black=12, white=20, low=36, foot=53,
                   left=[(11, 4.6), (20, 5.0), (36, 6.4), (46, 7.7), (54, 9.4)],
                   right=[(11, 4.4), (20, 4.6), (36, 5.9), (46, 7.2), (54, 8.8)], lamp=3.0, deck=6.4,
                   windows=[(15, 20), (25, 20), (32, 21), (42, 21)]),
        shrubs=[(3, 49.6, 3.6, 0), (8, 51, 3.0, .3), (30, 51.6, 2.8, .3), (27.4, 52.4, 2.4, 0), (-1, 51, 3.6, 0),
                (11.6, 52.6, 2.4, 0)],
        dunes=[dict(top=[(-1, 51.6), (10, 52.6), (20, 52), (28, 52.4), (36, 55), (44, 58), (64, 62)],
                    ridge=[(50, 12), (56, 17), (64, 10)], tone=7.3),
               dict(top=[(24, 64), (31, 58), (37, 53.6), (43, 50.6), (48, 49.6), (54, 50.4), (64, 52)],
                    ridge=[(49, 48), (53, 46), (58, 49), (64, 44)], tone=8.0),
               dict(top=[(-1, 58), (6, 57.6), (13, 59), (21, 61.4), (30, 63), (40, 63), (64, 64)],
                    ridge=[(57, 10), (60, 22), (64, 32)], tone=7.6)],
        oats=[((5, 61), [(0, 16, 2, 7), (3, 8, 3, 5)], 5),
              ((57, 65), [(-8, 11, -6, 7), (-5, 19, -6, 9), (-1, 35, -3, 11), (2, 27, 0, 10), (4, 19, 3, 8)], 12)],
        birds=dict(row=18, gap=24, end=0, flap=(0, 2))),
    False: dict(
        horizon=42, sun=(32, 42), shore=[(10, 47.0), (34, 48.0), (64, 49)], run=3.0,
        sky=[(0, 1.9), (6, 2.9), (13, 3.8), (21, 5.2), (30, 6.5), (37, 7.4), (42, 7.8), (63, 7.8)],
        clouds=[(3, 56, 72, 2, 2)],
        tower=dict(cx=6, ball=2, dome=3, glass=5, watch=8, gallery=9, black=11, white=17, low=31, foot=51,
                   left=[(10, 3.0), (17, 3.3), (31, 4.4), (41, 5.4), (51, 6.6)],
                   right=[(10, 3.0), (17, 3.1), (31, 3.9), (41, 4.8), (51, 6.0)], lamp=2.0, deck=4.5,
                   windows=[(13, 6), (21, 6), (27, 7), (36, 7)]),
        shrubs=[(16, 51.6, 2.5, .3), (13, 52.6, 2.1, 0), (-0.5, 52, 2.4, 0)],
        dunes=[dict(top=[(-1, 52), (8, 52.4), (16, 52.4), (24, 54.4), (34, 58), (64, 62)],
                    ridge=[(50, 5), (56, 9), (64, 2)], tone=7.3),
               dict(top=[(18, 64), (26, 59), (32, 55.4), (38, 53), (43, 52.2), (50, 53), (64, 54.4)],
                    ridge=[(51, 43), (55, 41), (59, 44), (64, 38)], tone=8.0),
               dict(top=[(-1, 60), (6, 59.6), (13, 60.6), (21, 62.6), (30, 64), (64, 66)],
                    ridge=[(59, 8), (64, 22)], tone=7.6)],
        oats=[((2, 62), [(1, 6, 3, 5)], 4),
              ((57, 65), [(-7, 10, -5, 6), (-4, 16, -5, 8), (0, 27, -3, 9), (3, 21, 1, 8), (5, 14, 3, 6)], 10)],
        birds=dict(row=28, gap=27, end=6, flap=(0,))),
}


# ---- the story's timing, in poses

START = 14                            # the story's pose shown at frame 0: the pelicans well out in the open sky
PASS = 8                              # the pose at which the first pelican's bill comes in on the right
STEP = 6                              # pixels a pelican glides a pose
RUN_UP = 25                           # the pose at which the wave leaves the sea


def gust(x, q):
    """How hard the breeze leans on column x at story pose q, 0..1: one breath off the sea a loop, from the right."""
    u = (q - (N - x) / 16.0) / 11.0
    return float(ease(u / 0.4) * (1 - ease((u - 0.45) / 0.55))) if 0 < u < 1 else 0.0


def run_up(q):
    """How far up the sand the wash stands, 0..1: up quickly, a pause, and slowly back."""
    t = (q - RUN_UP) % BEATS
    return float(ease(t / 3.0) * (1 - ease((t - 4) / 5.0)))


def wetness(q):
    """The wet sheen it leaves, 0..1, drying after it has gone."""
    t = (q - RUN_UP) % BEATS
    return float(ease(t / 3.0) * (1 - ease((t - 6) / 5.0)))


# ---- the sky, the sun and the sea

def sky_stops(art):
    return [(y, ramp('ga_sky', s)) for y, s in PLAN[art]['sky']]


def sky(im, art):
    P = PLAN[art]
    s = np.interp(YY, [a for a, _ in P['sky']], [b for _, b in P['sky']])
    sx, sy = P['sun']
    d = np.hypot((XX - sx) * 0.62, (YY - sy) * 1.15)
    glow = np.clip(1 - d / 17.0, 0, 1) ** 1.5
    s = s + (9.6 - s) * glow * 0.85
    im[:] = colours('ga_sky', s)
    for cy, x0, x1, thick, seed in P['clouds']:              # level drifts of puffs, lit from below by the sun
        x = np.arange(N)
        env = np.sqrt(np.clip(1 - ((x - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2, 0, 1))
        up = np.round(thick * env * (0.45 + 0.9 * vn(x, 0 * x, 4.0, seed)))
        low = np.round(cy + 0.03 * (x - x0))
        for i in x:
            if env[i] <= 0.2:
                continue
            for y in range(int(low[i] - up[i]), int(low[i]) + 1):
                c = ramp('ga_pink', 9.6) if y == low[i] else ramp('ga_haze', 6.2 if y > low[i] - 2 else 5.4)
                dot(im, i, y, c, 0.85 if y == low[i] else 0.7)
    for j, half in enumerate((5, 5, 5, 4, 3)):                  # the sun, half risen
        im[sy - 1 - j, sx - half:sx + half + 1] = arr('#FFF8DA')


def sea(im, art, q):
    """A glimpse of the sea: blue-green, a peach shine under the sun, a low line of surf, and the wash on the sand."""
    P = PLAN[art]
    hy, sx = P['horizon'], P['sun'][0]
    edge = curve(P['shore'], np.arange(N)) + 0.9 * (vn(np.arange(N), 0, 7.0, 3) - 0.5)
    foam = np.round(edge + P['run'] * run_up(q) * (0.75 + 0.5 * vn(np.arange(N), 0, 9.0, 8))).astype(int)
    water = (YY >= hy)
    u = (YY - hy) / 6.0
    s = 3.2 + 1.6 * u + 0.9 * (vn(XX, YY * 4, 8.0, 12) - 0.5)
    im[water] = colours('ga_marsh', whole(s, 2))[water]
    for y in range(hy, 56):                                  # the shine: broken dashes, wider toward us
        j = y - hy
        half = 3.4 + 0.9 * j
        for x in range(N):
            w = 1 - abs(x + 0.5 - sx - 1.5 * (float(_hash(y, 2, 5)) - 0.5)) / (half + 2.5)
            if w > 0 and float(vn(x, y * 9, 2.6, 21)) < 0.25 + 0.75 * w and (j % 2 == 0 or j < 1):
                dot(im, x, y, ramp('ga_sky', 9.3), 0.5 + 0.45 * w)
            elif w > 0:
                dot(im, x, y, ramp('ga_sky', 6.4), 0.5 * w)
    sand = YY > foam[None, :]
    damp = np.clip((edge + P['run'] + 1.2)[None, :] - YY, 0, 1) * 1.0
    st = 6.6 - 1.4 * damp - 0.9 * damp * wetness(q)
    im[sand] = colours('ga_tybee_sand', whole(st, 2))[sand]
    for x in range(N):
        dot(im, x, foam[x], ramp('ga_stone', 9.6))
        if vn(x, 3, 4.0, 17) > 0.45:
            dot(im, x, foam[x] - 1, ramp('ga_stone', 7.6), 0.8)


# ---- the lighthouse

def tower(im, art):
    """Tybee's tower: eight sides, three of them seen, narrowing as it climbs; black, white and black, the white band a
    third of its height; a black gallery on brackets, the watch room, the lantern and its domed cap. The sun is low on
    the right: the left face lies in violet shade, the right one is lit."""
    T = PLAN[art]['tower']
    cx = T['cx']
    for y in range(T['gallery'], T['foot'] + 1):
        x0 = int(round(cx - float(curve(T['left'], y)) + 0.01))
        x1 = int(round(cx + float(curve(T['right'], y)) - 0.01))
        wide = x1 - x0 + 1
        side = max(2, int(round(wide * 0.27)))
        for x in range(x0, x1 + 1):
            face = 0 if x < x0 + side else 2 if x > x1 - side else 1
            # from below, each band's edge bends down on the side faces
            bend = y - (1 if x < x0 + side - 1 or x > x1 - side + 1 else 0)
            white = T['white'] <= bend < T['low']
            if white:
                s = (3.2, 6.4, 9.2)[face]
                c = ramp('ga_stone', s)
                if face == 2:
                    c = arr(c) * .8 + arr(ramp('ga_sky', 8.6)) * .2
            else:
                s = (0.8, 2.6, 5.0)[face] + (2.2 if x == x1 else 0)
                c = ramp('ga_tybee_black', s)
            dot(im, x, y, c)
    for y, x in T['windows']:
        white = T['white'] <= y < T['low']
        for j in range(2):
            dot(im, x, y + j, ramp('ga_tybee_black', 2.0) if white else ramp('ga_haze', 5.4 if j == 0 else 3.4))

    def row(y, half, steps):
        x0, x1 = int(round(cx - half + 0.01)), int(round(cx + half - 0.01))
        for x in range(x0, x1 + 1):
            t = (x - x0) / max(1, x1 - x0)
            dot(im, x, y, ramp('ga_tybee_black', steps[0] if t < 0.3 else steps[1] if t < 0.72 else steps[2]))
    body = float(curve(T['left'], T['black']))
    row(T['gallery'], T['deck'], (2.4, 4.2, 7.6))            # the gallery's deck, then its brackets
    row(T['gallery'] + 1, (T['deck'] + body) / 2, (0.4, 1.0, 3.0))
    for y in range(T['watch'], T['gallery']):
        row(y, T['lamp'] + (1.0 if art else 1.5), (0.8, 2.2, 5.4))
    # the lantern: warm glass between dark edges
    g0, g1 = T['glass'], T['watch']
    x0, x1 = int(round(cx - T['lamp'] - 0.49)), int(round(cx + T['lamp'] + 0.49))
    for y in range(g0, g1):
        for x in range(x0, x1 + 1):
            if x in (x0, x1):
                c = ramp('ga_tybee_black', 2.2 if x == x0 else 5.4)
            else:
                d = abs(x - cx) / T['lamp']
                c = ('#FFF6C8', '#FFD874', '#F6A850')[0 if d < 0.34 else 1 if d < 0.7 else 2]
            dot(im, x, y, c)
    for y in range(T['dome'], g0):
        down = g0 - y
        row(y, T['lamp'] + 1.1 - 1.2 * (down - 1), (1.0, 2.8, 6.4))
    row(T['ball'], 0.5 if cx % 1 else 0.4, (1.6, 3.0, 4.0))


def lamp_glow(im, art):
    """The lamp's soft, steady halo on the sky."""
    T = PLAN[art]['tower']
    d = np.hypot(XX - T['cx'], YY - (T['glass'] + T['watch'] - 1) / 2)
    a = 0.75 * np.clip(1 - d / (11.0 if art else 8.0), 0, 1) ** 1.3
    im += (arr('#FFE6A8') - im) * a[..., None]


# ---- the dunes and the shrubs

def dunes(im, art, i):
    """One dune as a solid hill: a soft crest, gold to the right of its ridge line, violet to the left, through rose."""
    D = PLAN[art]['dunes'][i]
    top = curve(D['top'], np.arange(N, dtype=float))[None, :] + 0.5 * (vn(XX[:1], 0, 6.0, 33 + i) - 0.5)
    rx = curve(D['ridge'], YY[:, 0])[:, None] + 3.4 * (vn(0, YY, 5.0, 71 + i) - 0.5)
    lit = ease((XX - rx) / 13.0 + 0.5)
    down = YY - top
    s = lit * (D['tone'] - 0.09 * down) + (1 - lit) * (2.2 + 0.1 * down)
    crest = np.clip(1.6 - down, 0, 1)                        # the sun along the crest, even on the shaded side
    s = s + crest * (1.6 + 2.2 * (1 - lit))
    rip = np.sin(2 * math.pi * (YY - 0.2 * XX + 2.4 * vn(XX, YY, 12.0, 61 + i)) / 4.6)
    s = s + 0.6 * rip * ease((down - 2) / 3) * ease((vn(XX, YY, 9.0, 66) - 0.35) / 0.3)
    on = (YY >= np.round(top)) & (XX >= D['top'][0][0])
    im[on] = colours('ga_tybee_sand', whole(np.clip(s, 1, 9.6), 2))[on]


def shrubs(im, art):
    clumps(im, 'ga_oak', PLAN[art]['shrubs'], 5, base=2.8, lift=2.4, rag=0.5, top=7)


# ---- the sea oats

def oats(im, art, q):
    """The clumps: arching stems that bend down under their seed heads, over a tuft of blades. The breeze leans each stem
    to the left, its top furthest."""
    for (cx, cy), stems, tuft in PLAN[art]['oats']:
        n = tuft * 2
        for j in range(n):
            a = -1 + 2 * (j + 0.5) / n
            ln = tuft * (0.7 + 0.5 * float(_hash(j, cx, 5)))
            b = gust(cx, q)
            for i in range(int(ln * 2) + 1):
                t = i / (ln * 2)
                x = cx + a * tuft * 0.5 + a * ln * 0.75 * t - b * 0.13 * tuft * t * t
                y = cy - ln * 0.95 * t * (1 - 0.35 * abs(a)) + 0.6 * ln * abs(a) * t ** 3
                dot(im, int(round(x)), int(round(y)), ramp('ga_tybee_blade', 0.8 + 3.6 * t + 1.8 * (j % 3 == 0)))
        for j, (dx, h, lean, head) in enumerate(stems):
            push = -gust(cx + dx, q) * (0.6 + 0.085 * h)
            m = int(h * 3)
            for i in range(m + 1):
                t = i / m
                x = cx + dx + lean * t * t + push * t ** 2.2
                y = cy - h * t + 0.2 * abs(push) * t * t
                dot(im, int(round(x)), int(round(y)), ramp('ga_tybee_blade', 2.2 + 5.0 * t + 0.8 * (j % 2)))
            # the seed head: it carries the stem's arch over to the left, then hangs, heavy with flat spikelets
            side = -1 if lean <= 0 else 1
            full = (1, 2, 2, 3, 2, 3, 2, 1)
            for i in range(2 * head):
                t = i / (2 * head - 1)
                a = math.radians(38 - 112 * t)                   # from climbing, over the top, to hanging
                x, y = x + 0.5 * side * max(0.35, math.cos(a)), y - 0.5 * math.sin(a)
                wide = full[min(len(full) - 1, int(t * len(full)))]
                for k in range(wide):
                    tone = 9.0 - 2.0 * k - 1.0 * (i % 4 == 3) - 1.4 * t
                    dx_, dy_ = (-side * k, 0) if t > 0.6 else (0, k)     # thick sideways once it hangs
                    dot(im, int(round(x)) + dx_, int(round(y)) + dy_, ramp('ga_tybee_oat', tone))


# ---- the pelicans: fixed hand-drawn sprites, flying left, never rotated

PELICAN = {
    'glide': ["............PPPP.....",
              "..........wWPP.......",
              ".....HH..wWWw........",
              "..KKKHHNBBBBBBbt.....",
              "KKKkk.NBBWWWBBbtt....",
              ".........wWWWw.......",
              "..........wWWWWPP....",
              ".............PPPPPP.."],
    'up': ["...........PP..PP....",
           "..........WWPPPP.....",
           ".........wWWWPP......",
           ".....HH..WWWWP.......",
           "..KKKHHNBWWWWBbt.....",
           "KKKkk.NBBBBBBBbtt....",
           "........bbbbb........"],
}
COAT = {'H': '#FFF2D2', 'N': ramp('ga_tybee_pelican', 1.6), 'B': ramp('ga_tybee_pelican', 4.4),
        'b': ramp('ga_tybee_pelican', 2.8), 'W': ramp('ga_tybee_pelican', 8.0), 'w': ramp('ga_tybee_pelican', 5.6),
        'P': ramp('ga_tybee_pelican', 0.8), 'K': '#C08058', 'k': '#7A4C40', 't': ramp('ga_tybee_pelican', 2.4)}


def pelicans(im, art, q):
    """Three in file, evenly spaced, gliding; each in turn gives a slow wingbeat or two, as pelicans in a line do.
    On the face they are gone once behind the tower (`end`): only a column of sky lies beyond it."""
    B = PLAN[art]['birds']
    for i in range(3):
        x = N - STEP * (q - PASS) + B['gap'] * i
        name = 'up' if (q - 15 - 3 * i) in B['flap'] else 'glide'
        rows = PELICAN[name]
        y = B['row'] + (0, 2, 1)[i]
        for j, r in enumerate(rows):
            for k, ch in enumerate(r):
                if ch in COAT and x + k >= B['end']:
                    dot(im, x + k, y + j, COAT[ch])


_STILL = {}


def layer(draw):
    """What draw(im) paints, as (picture, mask), to lay over each pose."""
    im = np.full((N, N, 3), -1.0)
    draw(im)
    return im, im[..., 0] >= 0


def still(art):
    """What never changes, in layers: the sky, the tower, the dunes."""
    if art not in _STILL:
        ground = np.zeros((N, N, 3))
        sky(ground, art)
        lamp_glow(ground, art)
        _STILL[art] = dict(
            ground=ground, tower=layer(lambda f: tower(f, art)),
            dunes=layer(lambda f: (shrubs(f, art), dunes(f, art, 0), dunes(f, art, 1), dunes(f, art, 2))))
    return _STILL[art]


def frame_at(p, art):
    q = (p + START) % BEATS
    L = still(art)
    im = L['ground'].copy()

    def lay(name):
        im[L[name][1]] = L[name][0][L[name][1]]
    pelicans(im, art, q)
    sea(im, art, q)
    lay('tower')
    lay('dunes')
    oats(im, art, q)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dawn')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(ramp('ga_sky', SKY_TEXT_MIN + i / 10))) for t in TEXT for i in range(75)) >= 4.5
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'morning': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
