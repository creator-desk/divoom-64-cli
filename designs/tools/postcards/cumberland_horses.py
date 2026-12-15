"""cumberland-horses: Cumberland Island, in the Georgia series.

The picture. Low tide early on a spring morning. We stand on the wet sand and look along the empty beach to where its
lines run together. On the left low dunes roll down to the sand, with a few tufts of grass, and behind them stands a
dark line of live oaks, cut low and slanting by the sea wind, on bent trunks with a little moss. On the right lies the
sea, blue-green, with three thin broken lines of surf. The flat between is a film of water that mirrors the sky turned
over, peach far off, then rose and lilac near us, broken by long low bars of damp sand. The sun is low over the sea.

Something alive. Three wild horses walk along the flat in a loose file: a dark brown one farther off, her neck
stretched forward, a small chestnut foal, and nearest to us a tall bay with an upright neck. Each has a soft broken
mirror under its hooves.

The story, once a loop (48 frames at 200 ms). Frame 0: all three on the panel, heads up. The bay stops, lowers her
head toward the sand, swishes her tail, lifts her head again and walks on after the others. A thin wave slides up over the
flat, reaches almost to her hooves and drains away. Each horse leaves at the right edge and comes in again at the left
within the loop, a lap as long as the panel and the horse together, so nobody appears or vanishes in the open and all
are back in their places when the loop ends.

The walk. The horses are fixed hand-drawn bodies with four drawn legs that take turns: one hoof in the air, three on
the ground, and a hoof on the ground keeps its own pixels while the body passes over it. Each horse steps on every
second frame, the bay on the even frames and the sea and the other two on the odd, which keeps the share of the
picture that changes at once small (see `walks`).

The face. The scene is drawn again with a lower horizon, smaller oaks and a smaller bay and foal; the clock and the
date sit on open sky, and nothing at x 10-54 above row 28 changes.

The ramps (ga_*), the text pair and the small helpers are the series' own, from savannah_azaleas.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cumberland-horses'
FRAMES, SPEED = 48, 200
META = {"title": "Cumberland Island", "category": "nature",
        "description": "Wild horses walk the empty beach of Cumberland Island at low tide, with dunes and live oaks "
                       "behind them. #georgia #horses #pixelart"}
# the series' pair: a deep indigo clock and a deep plum date, for open morning skies
TEXT = ('#17103C', '#4A0A38')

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
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


POSES = FRAMES // 2


def tide(k):
    """The sea's pose at frame k: it changes on the odd frames only, 24 poses a loop."""
    return (k + 1) // 2 % POSES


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


def curve(pts, x):
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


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


YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (0.64, -0.77)                   # toward the sun: upper right, over the sea


# ---- the picture's plan, for the art version and the face

PLAN = {
    True: dict(
        horizon=26, vanish=31.0,
        sky=[(0, 1.9), (6, 3.0), (12, 4.6), (17, 6.0), (22, 7.6), (26, 9.0)],
        # the oaks: their wind-cut crown line, low toward the sea, and the trunks under it
        crown=[(-2, 8), (3, 6.6), (7, 8.6), (9, 10.4), (12, 10), (16, 12), (18, 15), (21, 14.6), (25, 17), (29, 21.6)],
        under=[(-2, 18), (6, 18.6), (12, 18), (18, 20), (24, 21), (30, 23)],
        trunks=[(3, 25, -1, 15), (9, 25, 13, 15), (16, 26, 11, 17), (22, 26, 18, 19), (26, 26, 23, 20)],
        moss=[(6, 18, 4), (13, 18, 3), (19, 20, 3)],
        # the dunes' crest, the dunes' foot, and the edge of the wet flat
        dune=[(0, 21.6), (5, 20.8), (10, 22.4), (14, 24), (18, 23.4), (23, 24.6), (27, 25.4), (31, 26)],
        foot=[(0, 32.6), (8, 31), (16, 28.8), (24, 27), (31, 26)],
        flat=[(0, 36.6), (9, 34), (18, 30.6), (26, 27.6), (31, 26.2)],
        grass=[(2, 21, 3), (8, 22, 3), (17, 23, 3), (3, 27, 3), (22, 24, 2)],
        shore=42.0, reach=15.0,
        # the bars of damp sand on the wet flat: middle column, row, half its length, half its depth
        bars=[(22, 31, 9, .5), (39, 32, 5, .4), (10, 35.6, 10, .6), (33, 36, 8, .7), (50, 41, 5, .7), (20, 40, 9, .9),
              (2, 43, 6, 1), (40, 44, 10, 1.1), (60, 48, 7, 1.1), (16, 49, 10, 1.4), (34, 54, 11, 1.3), (58, 56, 9, 1.6),
              (4, 58, 10, 1.7), (30, 62, 10, 1.2)]),
    False: dict(
        horizon=35, vanish=32.0,
        sky=[(0, 2.9), (9, 4.0), (18, 5.5), (26, 7.2), (31, 8.4), (35, 9.0)],
        crown=[(-2, 18), (3, 17), (7, 19.6), (9, 23), (11, 26), (14, 26.4), (18, 28.6), (21, 28.2), (25, 29.6), (29, 32.6)],
        under=[(-2, 27.6), (6, 28), (12, 29.4), (18, 30.6), (24, 31.6), (30, 33)],
        trunks=[(2, 33, -1, 27), (7, 33, 10, 28), (15, 34, 12, 29), (20, 34, 17, 30), (25, 34, 22, 31)],
        moss=[(5, 29, 3), (11, 30, 2)],
        dune=[(0, 31.4), (5, 30.6), (10, 32), (14, 33.2), (18, 32.8), (23, 33.8), (28, 34.4), (32, 35)],
        foot=[(0, 40.4), (8, 39), (16, 37.2), (24, 35.9), (32, 35)],
        flat=[(0, 43), (9, 41), (18, 38.6), (26, 36.4), (32, 35.2)],
        grass=[(2, 31, 3), (8, 31, 2), (17, 33, 2)],
        shore=47.0, reach=11.0,
        bars=[(22, 38.4, 8, .4), (38, 40, 6, .4), (8, 42.6, 9, .5), (30, 43, 8, .6), (48, 46, 5, .6), (18, 47, 8, .8),
              (2, 50, 6, .9), (38, 50, 9, .9), (60, 54, 7, 1), (14, 54.4, 8, 1.1), (36, 57, 9, 1.1), (56, 60, 8, 1.2),
              (6, 61, 9, 1.3)]),
}


def sky_stops(art):
    return [(y, ramp('ga_sky', s)) for y, s in PLAN[art]['sky']] + [(63, ramp('ga_sky', 9.6))]


# ---- the shore

def oaks(im, P):
    """Live oaks behind the dunes, cut low by the sea wind: one long crown that climbs away from the sea, dark under, with
    the sun on its seaward heads, on bent trunks, and a little moss."""
    for x0, y0, x1, y1 in P['trunks']:
        for y in range(y1, y0 + 1):
            t = (y0 - y) / max(1, y0 - y1)
            x = x0 + (x1 - x0) * t ** 1.5
            dot(im, round(x), y, ramp('ga_wood', 1.6))
            dot(im, round(x) + 1, y, ramp('ga_wood', 3.6))
    rnd = np.random.RandomState(4)
    blobs = []
    for gy in np.arange(0, 40, 2.3):
        for gx in np.arange(-3, 36, 2.9):
            x, y = gx + 1.6 * (rnd.rand() - 0.5), gy + 1.4 * (rnd.rand() - 0.5)
            r = 1.9 + 1.1 * rnd.rand()
            top, low = float(curve(P['crown'], x)), float(curve(P['under'], x))
            if x < P['crown'][-1][0] - 1 and top + r * 0.6 <= y <= max(low - r * 0.6, top + r * 0.6 + 1.6):
                hem = float(ease(1 - (y - top) / 5.0))
                blobs.append((x, y, r, 1.9 * hem - 0.5 + 1.2 * (float(vn(x, y, 6, 8)) - 0.5)))
    clumps(im, 'ga_oak', blobs, 3, base=2.6, lift=2.3, rag=0.45, top=8.2, low=0.8)
    for x, y, n in P['moss']:
        for j in range(n):
            dot(im, x + (j > n // 2), y + j, ramp('ga_moss', 4.6 - 0.4 * j))
            if j < n - 2:
                dot(im, x + 1, y + j, ramp('ga_moss', 3.4))


def dunes(im, P):
    """Low dunes in two soft rolls, cream where they face the sun over the sea, rose and violet-brown behind each roll;
    pale dry sand at their foot."""
    crest, foot, flat = curve(P['dune'], XX), curve(P['foot'], XX), curve(P['flat'], XX)
    left = XX <= P['vanish']
    on = left & (YY >= np.round(crest)) & (YY < np.round(foot))
    down = (YY - crest) / np.maximum(1, foot - crest)
    roll = np.sin((XX - 1.3 * (YY - crest)) / 2.9 + 0.4) + 0.5 * np.sin((XX - 0.4 * YY) / 1.7 + 2)
    s = 8.2 - 1.6 * down - 1.5 * np.clip(roll, -0.2, 1.2) * np.sin(math.pi * np.clip(down, 0, 1)) - 0.5 * (XX < 9)
    s = np.where(YY - np.round(crest) < 1, 9.4, s)
    im[on] = colours('ga_clay', whole(np.clip(s, 5, 9.6), 2))[on]
    on = left & (YY >= np.round(foot)) & (YY < np.round(flat))
    s = 8.0 + 0.9 * (vn(XX, 2.6 * YY, 5, 62) - 0.5)
    im[on] = colours('ga_clay', whole(s, 2))[on]
    for i, (x, y, h) in enumerate(P['grass']):
        blades(im, x, int(round(y)), h, i)


def blades(im, x, y, h, i):
    """A tuft of dune grass: thin blades of unlike height from one foot, their tips bent away from the sea."""
    for k, (dx, up) in enumerate(((0, 0), (2, 1), (-1, 1), (1, 2))[:3 + i % 2]):
        n = h - up
        for j in range(n):
            dot(im, x + dx - (1 if j and j == n - 1 else 0), y + 1 - j, ramp('ga_oak', min(8, 4.2 + 1.2 * j + 0.8 * (k == 1))))


def slope(x, P):
    """How far column x lies from the vanishing point, 0 .. 1 at the right edge: the water's lines all meet there."""
    return np.clip((x - P['vanish']) / (63 - P['vanish']), 0, None)


def edge_row(P, row, wob=0.0, lobes=0.5):
    """The line on the beach that reaches the panel's right edge at `row`, per pixel column."""
    u = slope(XX, P)
    return P['horizon'] + (row - P['horizon']) * u ** 1.12 + lobes * np.sin(XX / 3.7 + wob) * u


def sea(im, P, p):
    """The sea beyond the flat: blue-green at the horizon, paler over the sandbars, with three thin broken lines of
    surf that run together toward the far end of the beach."""
    H = P['horizon']
    right = XX >= P['vanish'] - 1
    shore = edge_row(P, P['shore'], 0.6)
    on = (YY >= H) & (YY <= np.round(shore)) & right
    d = (YY - H) / np.maximum(1, shore - H)
    s = 4.0 + 3.2 * d + 0.9 * (vn(XX * 0.4, YY * 1.4, 1.8, 71) - 0.5)
    im[on] = colours('ga_marsh', whole(np.clip(s, 3.4, 7.4), 1))[on]
    for i, (f, near) in enumerate(((0.27, 0.46), (0.53, 0.40), (0.78, 0.34))):
        line = np.round(edge_row(P, H + f * (P['shore'] - H), 1.7 * i + 2))
        gaps = vn(XX + 1.1 * math.sin(2 * math.pi * (p / POSES + i / 3)), 0 * XX + 7 * i, 5.0, 72)
        foam = on & (YY == line) & (gaps > 0.36) & (slope(XX, P) > near)
        im[foam] = colours('ga_stone', np.full((N, N), 8.6 + 0.3 * i))[foam]
        under = on & (YY == line + 1) & (gaps > 0.36) & (slope(XX, P) > near + 0.1) & (i > 0)
        im[under] = colours('ga_marsh', np.full((N, N), 4.4 + 0.5 * i))[under]


WET = np.array([0.91, 0.87, 0.91])     # what wet sand takes from the sky it mirrors


def flat(im, P):
    """The wet flat at low tide: a thin film of water that holds the sky turned over, gold far off, then peach, rose
    and lilac near us, and long low bars of damp sand that break it up, each with a darker near lip."""
    H = P['horizon']
    left_edge = np.where(XX <= P['vanish'], np.round(curve(P['flat'], XX)), H)
    on = YY >= left_edge
    v = np.clip((YY - H) / (63 - H), 0, 1)
    sky = colours('ga_sky', whole(8.6 - 5.0 * v ** 1.1, 2)) * WET
    sand = np.zeros((N, N), bool)
    for x, r, half, deep in P['bars']:                           # low bars, ragged, tilted a little toward the sea
        u = (XX - x) / half
        rag = 0.35 * (vn(XX, YY * 1.3, 2.6, 83) - 0.5) + 0.5 * (vn(XX, 0 * YY + r, 5.0, 84) - 0.5)
        sand |= np.abs(u) ** 1.6 + np.abs((YY - r - 0.07 * (XX - x)) / (deep + 0.5)) ** 1.6 < 0.9 + rag
    damp = colours('ga_clay', whole(7.5 - 1.7 * v + 0.8 * (vn(XX * 0.5, YY * 1.5, 2.0, 85) - 0.5), 2))
    out = np.where(sand[..., None], sky + (damp - sky) * 0.8, sky)
    lip = np.roll(sand, 1, 0) & ~sand & (v > 0.12)
    out = np.where(lip[..., None], sky + (colours('ga_clay', np.full((N, N), 5.4)) - sky) * (0.30 + 0.25 * v)[..., None], out)
    im[on] = out[on]
    return on, ~sand


# ---- the wave

def wave_at(p):
    """The thin wave, once a loop: 0 out, 1 at its farthest up the flat; and how bright its foam still is."""
    if 7 <= p <= 14:
        return float(ease((p - 6) / 8.0)), 1.0
    if 14 < p <= 21:
        return 1 - float(ease((p - 14) / 8.0)), max(0.0, 1 - (p - 14) / 6.0)
    return 0.0, 0.0


def wash(im, P, p):
    """The water's edge and the thin wave that slides up over the flat and drains."""
    far, foam = wave_at(p)
    row = P['shore'] + far * P['reach']
    edge = np.round(edge_row(P, row, 0.6 + 1.2 * far, 0.5 + 0.6 * far))
    right = XX >= P['vanish']
    sheet = right & (YY > np.round(edge_row(P, P['shore'], 0.6))) & (YY < edge)
    thin = colours('ga_sky', whole(3.4 + 2.2 * vn(XX * 0.4, YY * 1.3, 1.8, 91), 1)) * np.array([0.84, 1.0, 0.98])
    im[sheet] = im[sheet] + (thin[sheet] - im[sheet]) * 0.85
    lip = right & (YY == edge) & (slope(XX, P) > 0.1)
    im[lip] = colours('ga_stone', np.full((N, N), 9.4))[lip]
    if 0 < far:                                                  # the lace left behind the front
        base = right & (YY == np.round(edge_row(P, P['shore'], 0.6))) & (vn(XX, 0 * XX, 3, 95) > 0.5)
        im[base] = colours('ga_stone', np.full((N, N), 8.6))[base]


# ---- the horses

# Drawn by hand, facing right, without legs and tail. B coat, H head, h muzzle, e ear, m mane, D belly in shade.
BIG = dict(hind=4, fore=12, legs=6, tail=(2, 8), heads={
    'up': ['..............e.....', '............mmHH....', '...........mmBHHH...', '..........mmBBBHHH..',
           '.........mmBBBBHHHH.', '.........mBBBBB.HHhh', '...BBBBBBmBBBBB..hh.', '..BBBBBBBBBBBBB.....',
           '..BBBBBBBBBBBBB.....', '..BBBBBBBBBBBBB.....', '..BBBBBBBBBBBB......', '..BBBBDDDDBBBB......'],
    'mid': ['....................', '....................', '....................', '.............me.....',
            '...........mmmHHH...', '.........mmmBBHHHH..', '...BBBBBBmmBBBBHHHH.', '..BBBBBBBBBBBBB.HHhh',
            '..BBBBBBBBBBBBB..hh.', '..BBBBBBBBBBBBB.....', '..BBBBBBBBBBBB......', '..BBBBDDDDBBBB......'],
    'low': ['......................'] * 6 + [
        '...BBBBBBmm....e......', '..BBBBBBBBBmmmmHHH....', '..BBBBBBBBBBBBBHHHHH..', '..BBBBBBBBBBBBB.HHHHH.',
        '..BBBBBBBBBBB....HHhh.', '..BBBBDDDDBBB.....hh..']})
MID = dict(hind=3, fore=11, legs=5, tail=(1, 7), heads={
    'up': ['............e.....', '..........mmHH....', '.........mmBHHH...', '........mmBBBHHH..', '........mBBBB.Hhh.',
              '..BBBBBBmBBBB..h..', '.BBBBBBBBBBBB.....', '.BBBBBBBBBBBB.....', '.BBBBBBBBBBB......', '.BBBBDDDDBBB......'],
    'mid': ['..................', '..................', '...........mme....', '.........mmmHHH...', '........mmBBHHHH..', '..BBBBBBmBBBBHHHh.',
            '.BBBBBBBBBBBB.Hhh.', '.BBBBBBBBBBBB.....', '.BBBBBBBBBBB......', '.BBBBDDDDBBB......'],
    'low': ['....................'] * 5 + [
        '..BBBBBBmm...e......', '.BBBBBBBBBmmmHHH....', '.BBBBBBBBBBBBHHHHH..', '.BBBBBBBBBBB..HHHHh.',
        '.BBBBDDDDBBB...HHh..']})
SMALL = dict(hind=3, fore=9, legs=5, tail=(1, 6), heads={
    'up': ['...........e...', '.........mmHH..', '.......mmmBHHH.', '..BBBBBmBBB.HHh', '.BBBBBBBBBB..h.', '.BBBBBBBBBB....',
           '.BBBBBBBBB.....', '.BBBDDDDBB.....']})
FOAL = dict(hind=2, fore=7, legs=5, tail=(0, 4), heads={
    'up': ['........e...', '......mmHH..', '......mBHHh.', '......mBB.h.', '.BBBBBBBB...', '.BBBBBBBB...', '.BBDDDBB....']})
TINY = dict(hind=2, fore=6, legs=4, tail=(0, 4), heads={
    'up': ['.......e..', '.....mHH..', '.....mBHh.', '.BBBBBB.h.', '.BBBBBB...', '.BDDDBB...']})

# Where each joint of a leg stands from its hip, from top to hoof, as the hoof comes forward, stands under, goes back
# and swings. While the body goes one step on, a standing hoof's place moves one step back, so it stays on the same
# ground; the four legs take turns, one in the air at a time: a walk's four beats.
REACH = {'fwd': (0, .3, .5, .75, 1), 'under': (0, 0, 0, 0, 0), 'back': (0, -.3, -.5, -.75, -1)}
PHASE = ('fwd', 'under', 'back', 'lift')


def leg(n, step, phase, hind):
    """The columns of a leg of n rows, top to hoof (None: off the ground)."""
    if phase == 'lift':
        return ([0, 1, 1, 0, 0, None] if hind else [0, 1, 2, 1, 1, None])[-n:]
    out = [int(round(step * np.interp(j / (n - 1), (0, .25, .5, .75, 1), REACH[phase]))) for j in range(n)]
    if hind and phase == 'under':
        out[n // 2] -= 1                                        # the hock
        out[n // 2 - 1] -= 1
    return out


TAILS = {'hang': (0, 0, -1, -1, -1, -1, 0, 0), 'out': (0, -1, -2, -2, -3, -3, -3, -2), 'in': (0, 0, 0, 0, 1, 1, 1, 0)}
COAT = {
    'bay': dict(B='#8A4228', H='#7A3824', h='#341A28', m='#24142A', e='#4A2028', D='#5E2A28', K='#3A1C2A', F='#4A2430'),
    'chestnut': dict(B='#A64E2A', H='#984426', h='#5E2C2A', m='#5A2628', e='#7A3424', D='#7E3A2C', K='#7A3A2E',
                     F='#5E2E30'),
    'dark': dict(B='#4E2C34', H='#44262E', h='#1E1224', m='#1A1024', e='#2A1628', D='#321C2C', K='#2A1828', F='#3A2430'),
}
RIM = '#FFD2A0'


def walks(step, lap, frames):
    """How a horse goes: its step in columns, the columns of one lap (the panel and its own length, so that it goes out
    at the right and comes in again at the left unseen), and the frames on which it takes a step."""
    frames = sorted(frames)
    assert len(frames) * step == lap
    return dict(step=step, lap=lap, frames=frames)


# Each horse keeps its own slow time, a step every second frame, so that little of the picture changes at once: the bay on
# the even frames, the dark one on the odd, the foal on the odd ones until the bay has left the panel. The bay stands
# while its head is down. The other two make up their extra steps as they cross the panel's edge, out of sight.
REST = (6, 8, 10)
BAY = walks(4, 84, [k for k in range(0, FRAMES, 2) if k not in REST])
DARK = walks(3, 81, [1, 3, 5, 6, 8, 9, 10, 11, 12] + list(range(13, FRAMES, 2)))
YOUNG = walks(3, 78, [1, 3, 5, 6, 8, 10, 11, 13, 15, 17, 18, 19, 20, 21, 23, 25, 27, 31, 32] + list(range(34, FRAMES, 2)))
# (sprite, coat, left column at frame 0, row of the hooves, how it goes, phase of its walk at frame 0)
BAND = {
    True: [(SMALL, 'dark', 46, 47, DARK, 2), (FOAL, 'chestnut', 28, 53, YOUNG, 0), (BIG, 'bay', 2, 58, BAY, 0)],
    False: [(SMALL, 'dark', 46, 52, DARK, 2), (TINY, 'chestnut', 28, 56, YOUNG, 0), (MID, 'bay', 3, 60, BAY, 0)],
}
# the bay's head and tail, by frame
HEAD = dict([(4, 'mid'), (5, 'mid'), (12, 'mid'), (13, 'mid')] + [(k, 'low') for k in range(6, 12)])
SWISH = {8: 'out', 9: 'out', 10: 'in', 11: 'in', 24: 'out', 25: 'out', 26: 'in', 27: 'in'}


def horse(kind, coat, x0, go, ph, k, bay):
    """One horse at frame k: {(column, rows above the hooves): colour}, and its left column."""
    n, pal = kind['legs'], COAT[coat]
    taken = sum(0 < q <= k for q in go['frames'])
    out_by = go['lap'] - N
    wrapped = x0 + taken * go['step'] >= N
    x = x0 + taken * go['step'] - (go['lap'] if wrapped else 0)
    assert x >= -out_by
    t = ph + taken - (len(go['frames']) if wrapped else 0)      # it changes feet out of sight, to arrive as it began
    standing = bay and REST[0] <= k < REST[-1] + 2
    rows = kind['heads'].get(HEAD.get(k, 'up') if bay else 'up') or kind['heads']['up']
    body = len(kind['heads']['up'])
    out = {}

    def limb(at, phase, hind, near):
        for j, dx in enumerate(leg(n, go['step'], phase, hind)):
            if dx is None:
                continue
            c = pal['F'] if not near else pal['B'] if j < 1 else pal['D'] if j < 2 else pal['K']
            out[(at + dx, n - 1 - j)] = c
            if j < 2 and near:
                out[(at + dx + (-1 if hind else 1), n - 1 - j)] = c
            elif j == 0:
                out[(at + dx + 1, n - 1 - j)] = c
    h, f = kind['hind'], kind['fore']
    for at, off, hind, near in ((h + 1, 2, True, False), (f - 1, 3, False, False), (h, 0, True, True), (f, 1, False, True)):
        phase = PHASE[(t - off) % 4]
        limb(at, 'under' if standing and phase in ('lift', 'back') else phase, hind, near)
    tx, tn = kind['tail']
    lean = TAILS[SWISH.get(k, 'hang') if bay else 'hang']
    base = next(i for i, r in enumerate(kind['heads']['up']) if r[kind['hind']] == 'B')
    top = n + body - 2 - base
    for j in range(tn):
        for w in ((0,) if j < 2 or j == tn - 1 or kind in (FOAL, TINY) else (0, 1)):
            out[(tx + lean[min(7, j)] - 1 + w + (j == 0), top - j)] = pal['m']
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            c = arr(pal[ch])
            above = j == 0 or rows[j - 1][i] == '.'
            front = i == len(row) - 1 or row[i + 1] == '.'
            if above and ch in 'BH':
                c = c + (arr(RIM) - c) * (0.55 if ch == 'B' else 0.4)
            elif front and ch in 'BH':
                c = c + (arr(RIM) - c) * 0.25
            elif ch == 'B' and j > 1 and rows[j - 2][i] == '.':
                c = c + (arr(RIM) - c) * 0.16
            out[(i, n + body - 1 - j)] = c
    return out, x


def band(im, art, k, pool):
    """Every horse at frame k: its soft broken mirror in the wet sand first, then the horses, far to near."""
    drawn = []
    for i, (kind, coat, x0, foot, go, ph) in enumerate(BAND[art]):
        px, x = horse(kind, coat, x0, go, ph, k, i == 2)
        drawn.append((px, x, foot))
    for px, x, foot in drawn:
        seen = {}
        for (i, up), c in px.items():
            seen.setdefault((i, int(up * 0.62)), []).append(arr(c))
        for (i, down), cs in seen.items():
            xx, yy = x + i + (1 if down % 4 == 2 else 0), foot + 1 + down
            if down % 4 == 3 or not (0 <= xx < N and 0 <= yy < N):
                continue
            a = (0.46 if pool[yy, xx] else 0.30) * (1 - 0.06 * down)
            im[yy, xx] += (np.mean(cs, 0) * 0.7 + arr('#6A5A8A') * 0.3 - im[yy, xx]) * max(0, a)
    for px, x, foot in drawn:
        for (i, up), c in px.items():
            dot(im, x + i, foot - up, c)


# ---- one frame

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        oaks(im, P)
        on, pool = flat(im, P)
        dunes(im, P)
        _STILL[art] = im, pool & on
    return _STILL[art]


def frame_at(k, art):
    ground, pool = still(art)
    im = ground.copy()
    sea(im, PLAN[art], tide(k))
    wash(im, PLAN[art], tide(k))
    band(im, art, k, pool)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'beach')


if __name__ == '__main__':
    skies = {'morning': sky_stops(False)[:4]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
