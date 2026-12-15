"""flagstaff-dark-sky: Dark Sky, a design of the Arizona series.

The picture. A clear night on the high plateau near Flagstaff, where the towns keep their lights low. The Milky Way
leans across a blue-violet sky: a broad river of stars with a warm uneven core, cream in the middle, then rose, then
violet, split along its length by a ragged dark lane. Tall ponderosa pines frame it, their trunks straight and bare
low down with the star light on their orange bark, their crowns open clumps of needles. Under the sky lies a wide
meadow of silver-green grass, with a low, even line of forested hills behind it (no mountain is drawn, on purpose) and
the few warm lights of a small town at their foot. A bull elk stands in the grass.

Something alive. The elk flicks an ear, lowers his head toward the grass, holds it there, and lifts it again. One slow
meteor crosses an empty part of the sky. A breath of wind passes over the meadow as one wide wave of light, and the
nearest blades lean with it. Single stars brighten and ease, each at its own time, once a loop. One light of the town
goes out early in the loop and comes on again much later.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the elk with his head up, every light on, the air still.

Colour. The series' night: az_night for the sky, never black, so that it shows on the panel; az_milky for the Milky
Way; az_ponderosa and az_bark for the pines; az_meadow for starlit grass; az_elk for the elk. The clock and date are
the series' pair, warm white and apricot.

The face. The clock and the date sit on still, dim sky. The Milky Way rises from the hills below the date and climbs the
right-hand side, dimmed wherever it nears the text; a tall pine holds the left side. Nothing changes at x 10-54 above
row 28. The art version lets the Milky Way cross the whole sky.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'flagstaff-dark-sky'
FRAMES, SPEED = 48, 200
META = {"title": "Dark Sky", "category": "nature",
        "description": "The Milky Way leans over ponderosa pines and a starlit meadow near Flagstaff, while an elk "
                       "grazes and a small town's few lights glow. #arizona #milkyway #pixelart"}
TEXT = ('#FFFAF0', '#FFD092')

pk.register_ramps({
    # the night sky: deep blue-violet overhead, a clearer blue low down
    'az_night': pk.make_ramp(['#17144E', '#1F1F68', '#2A3082', '#3B4A9C', '#5670B4', '#7E9CC8']),
    # the Milky Way, from the sky's own violet through rose to cream
    'az_milky': pk.make_ramp(['#2C2A7C', '#443898', '#664AAA', '#9468B4', '#C88CB4', '#F0BCB4', '#FFECD0']),
    # ponderosa needles by starlight
    'az_ponderosa': pk.make_ramp(['#081428', '#0E2238', '#163648', '#225054', '#3C7266', '#74A48C']),
    # ponderosa bark: plum shade, orange-brown, a pale lit edge
    'az_bark': pk.make_ramp(['#1E1630', '#38223A', '#5C343C', '#8E5440', '#C8865C']),
    # grass under the stars: silver-teal
    'az_meadow': pk.make_ramp(['#142C44', '#21465A', '#356872', '#5A8E90', '#90BCB0', '#CFE6D0']),
    # forested hills far off
    'az_hills': pk.make_ramp(['#101C40', '#1A2C54', '#28406A', '#3A5880']),
})

YY, XX = np.mgrid[0:N, 0:N].astype(float)


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def tones(name, step):
    """The colours of ramp `name` at an array of fractional steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, len(t) - 1.0001)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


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


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[y, x] += (arr(c) - im[y, x]) * a


# ---- the sky

HORIZON = {True: 43, False: 44}


def sky_steps(art):
    """(row, step of az_night), top to bottom: held dim behind the text, clearer near the hills."""
    if art:
        return [(0, 1.6), (20, 2.6), (34, 4.4), (44, 6.0), (63, 6.0)]
    return [(0, 1.8), (12, 2.4), (25, 3.2), (36, 4.8), (45, 6.4), (63, 6.4)]


def sky_stops(art):
    return [(y, ramp('az_night', s)) for y, s in sky_steps(art)]


# the Milky Way's spine, from the hills up to the top edge, and its half-width along the way
SPINE = {True: [(8, 50), (20, 37), (33, 23), (45, 10), (58, -6)],
         False: [(22, 52), (36, 43), (49, 33.5), (57, 22), (61, 10), (63, -6)]}
WIDTH = {True: (7.2, 10.4), False: (7.5, 7.5)}


def along(art):
    """For every pixel: how far along the spine its nearest point is (pixels), its signed distance from it, and 0..1
    along."""
    pts, s = [], 0.0
    sp = SPINE[art]
    for (x0, y0), (x1, y1) in zip(sp, sp[1:]):
        ln = math.hypot(x1 - x0, y1 - y0)
        for i in range(int(ln * 2)):
            t = i / int(ln * 2)
            pts.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, s + ln * t, (x1 - x0) / ln, (y1 - y0) / ln))
        s += ln
    pts = np.array(pts)
    d = np.hypot(XX[..., None] - pts[:, 0], YY[..., None] - pts[:, 1])
    i = d.argmin(-1)
    p = pts[i]
    side = np.sign((XX - p[..., 0]) * p[..., 4] - (YY - p[..., 1]) * p[..., 3])
    return p[..., 2], d.min(-1) * side, p[..., 2] / s


def calm(art):
    """1 where the sky must stay dim for the clock and the date, easing to 0 outside."""
    if art:
        return np.zeros((N, N))
    dx = np.maximum(0, np.maximum(10 - XX, XX - 51))
    dy = np.maximum(0, YY - 25)
    return np.clip(1 - np.hypot(dx, dy) / 4.5, 0, 1)


def galaxy(art):
    """How bright the Milky Way is at every pixel, 0..1: soft uneven edges, a bright broken core and a ragged dark
    lane wandering along it."""
    s, t, u = along(art)
    w = WIDTH[art][0] + (WIDTH[art][1] - WIDTH[art][0]) * u
    w = w * (0.80 + 0.45 * vn(s, np.sign(t) * 9, 7.0, 3))
    body = np.exp(-(np.abs(t) / w) ** 2.2 * 1.5)
    core = np.exp(-((t + 0.8) / (w * 0.50)) ** 2)
    clouds = 0.6 * vn(s * 0.8, t * 1.3, 5.0, 5) + 0.4 * vn(s, t, 2.6, 6)
    v = body * (0.28 + 0.24 * clouds) + core * (0.10 + 0.56 * clouds ** 1.3)
    # the dark lane: wandering, narrowing, breaking up, with a spur leaving it
    mid = 0.6 + 3.4 * (vn(s, 0, 9.0, 11) - 0.5) + 2.0 * (vn(s, 0, 3.4, 12) - 0.5)
    half = 0.5 + 2.1 * vn(s, 5, 6.0, 13)
    lane = np.clip(1.5 - np.abs(t - mid) / half, 0, 1)
    spur = np.clip(1.2 - np.abs(t - mid - 0.42 * ((s - 8) % 26)) / 1.1, 0, 1) * (((s - 8) % 26) < 11)
    v = v * (1 - (0.72 if art else 0.52) * lane) * (1 - 0.4 * spur)
    return v * (1 - 0.93 * calm(art))


def sky(art):
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
    g = galaxy(art)
    # five close steps, from the sky's violet to cream
    lv = np.floor(np.clip(g, 0, 0.999) * 11.5) / 11.5
    a = np.clip((g - 0.06) / 0.16, 0, 1)[..., None]
    a = np.floor(a * 4) / 4
    im = im + (tones('az_milky', 0.6 + 11.5 * lv) - im) * a
    # the stars: thick along the river, thin outside it; cream, rose and blue-white
    rnd = np.random.RandomState(8)
    quiet = calm(art)
    last = [(x, y) for x, y, _ in TWINKLE[art]]
    for _ in range(1300):
        x, y = rnd.randint(0, N), rnd.randint(0, HORIZON[art] - 1)
        pick, hue, mag = rnd.rand(3)
        if pick > 0.05 + 0.95 * g[y, x] ** 1.3:
            continue
        gap = 2.0 if g[y, x] > 0.25 else 4.2
        if any(math.hypot(x - a_, y - b_) < gap for a_, b_ in last):
            continue
        last.append((x, y))
        if quiet[y, x] > 0:
            if 16 <= x <= 46 and 3 <= y <= 25:
                continue
            mag *= 0.35
        c = '#FFF8E8' if hue < 0.5 else '#CFE0FF' if hue < 0.8 else '#FFD8D0'
        put(im, x, y, c, (0.62 if g[y, x] > 0.3 else 0.34) + (0.36 if g[y, x] > 0.3 else 0.6) * mag * (1 if quiet[y, x] < .5 else .5))
    return im


# ---- the hills and the town

def hills(im, art):
    """Two low, even lines of forested hills: no peak."""
    h = HORIZON[art]
    for x in range(N):
        far = h - 3.2 + 0.9 * math.sin(x / 13.0 + 1.0) + 0.5 * math.sin(x / 5.1)
        near = h - 1.0 + 0.7 * math.sin(x / 9.0 + 4.0) - 0.9 * float(vn(x, 3, 1.7, 31))
        for y in range(int(round(far)), h + 4):
            im[y, x] = arr(ramp('az_hills', 8.0 - 0.6 * (y - far)))
        for y in range(int(round(near)), h + 4):
            im[y, x] = arr(ramp('az_hills', 2.6 + 0.5 * (y - near)))


# (column, rows above the meadow's edge, strength)
TOWN = {True: [(38, 1, .75), (41, 2, 1.0), (43, 1, .6), (47, 1, .95), (48, 2, .55), (52, 2, .85), (56, 1, .65)],
        False: [(37, 1, .7), (40, 2, 1.0), (42, 1, .6), (46, 1, .95), (47, 2, .55), (51, 2, .85), (55, 1, .65)]}
SLEEPER = 3                                    # the light that goes out
OUT = (5, 24)                                  # poses


def town(im, art, p):
    h = HORIZON[art]
    cx = 47 if art else 46
    g = np.exp(-((XX - cx) / 10.0) ** 2 - ((YY - h + 1) / 3.6) ** 2) * 0.46
    g = np.where((YY < h + 1), g, g * 0.5)[..., None]
    warm = arr('#8E5088') + (arr('#F49A54') - arr('#8E5088')) * np.clip(g * 2.4, 0, 1)
    im += (warm - im) * g * 1.15
    for i, (x, up, s) in enumerate(TOWN[art]):
        if i == SLEEPER:
            s *= 1 - 0.92 * smoothstep((p - OUT[0] + 1) / 3) * (1 - smoothstep((p - OUT[1] + 1) / 4))
        row = int(round(float(edge(art, x)))) - up
        put(im, x, row, '#FFE2A0', s)
        for dx, a in ((-1, .3), (1, .3)):
            put(im, x + dx, row, '#F0A050', a * s)
        put(im, x, row + 1, '#E08A48', .4 * s)


# ---- the meadow

GUST = (4, 28)                                 # poses


def gust_at(p):
    if not GUST[0] <= p < GUST[1]:
        return None
    return -30 + 126 * (p - GUST[0] + 1) / (GUST[1] - GUST[0] + 1)


def gust(p):
    c = gust_at(p)
    if c is None:
        return np.zeros((N, N))
    d = (XX + 0.5 * (YY - 50) + 4 * (vn(XX, YY, 8.0, 61) - 0.5) - c) / 22.0
    return np.where(np.abs(d) < 1, 0.5 + 0.5 * np.cos(math.pi * d), 0)


def edge(art, x):
    return HORIZON[art] + 0.8 * np.sin(np.asarray(x, float) / 12.0 + 0.6)


def meadow_steps(art):
    """The grass: gentle swells running up into the distance, each with a lit crest and a soft foot, and short upright
    strokes of grass that grow longer toward us."""
    h = HORIZON[art]
    v = np.clip((YY - h) / (63 - h), 0, 1)
    s = (4.1 if art else 5.2) - 2.0 * v + 1.0 * np.exp(-((XX - 34) / 20.0) ** 2)
    # swells: slanting and bending, not level, so that the ground never looks like water
    roll = (YY - h) / (1.9 + 4.2 * v) + 0.9 * np.sin(XX / 15.0 + 2.2 * v) + 0.030 * XX
    s += 0.75 * np.sin(roll * 2.0) * (0.5 + 0.5 * v)
    s += 1.5 * (vn(XX, YY * 1.4, 9.0, 41) - 0.5)
    blades = vn(XX * 1.7, YY / (1.2 + 1.9 * v), 1.4, 42) - 0.5
    s += blades * (0.4 + 1.5 * v)
    return s


def meadow(im, art, p):
    land = YY >= np.round(edge(art, XX))
    s = meadow_steps(art) + 1.15 * gust(p) * (0.4 + 0.6 * np.clip((YY - HORIZON[art]) / 19, 0, 1))
    im[land] = tones('az_meadow', s)[land]


# grass close to us: fans of thin blades, (foot column, [(height, lean)])
TUFTS = {True: [(2, 'lms'), (9, 'sml'), (17, 'ms'), (41, 'sm'), (48, 'lms'), (55, 'sml'), (61, 'lm')],
         False: [(2, 'lms'), (9, 'sml'), (17, 'ms'), (41, 'sm'), (48, 'lms'), (55, 'sml'), (61, 'lm')]}
BLADE = {'l': (7, -1), 'm': (6, 1), 's': (4, 2)}


def tufts(im, art, p):
    c = gust_at(p)
    for n, (x, kinds) in enumerate(TUFTS[art]):
        bend = 1 if c is not None and -2 < c - x < 18 else 0
        for i, k in enumerate(kinds):
            hgt, lean = BLADE[k]
            hgt -= (n + i) % 3 == 0
            for j in range(hgt):
                t = j / (hgt - 1)
                xx = x + i * 2 - 2 + int(round(lean * t * t + bend * (t > 0.55)))
                put(im, xx, 63 - j, ramp('az_meadow', 2.3 + 1.4 * t + (1.8 if j == hgt - 1 else 0)))


# ---- the ponderosas

# each: foot (x, row), top row, trunk half-width, clumps (dx from the trunk, row, half-width, half-height)
PINES = {
    True: [
        dict(x=13, foot=49, top=22, w=1, clumps=[(2.4, 36, 2.4, 1.5), (-2.2, 34, 2.8, 1.9), (2.2, 31, 3.4, 2.2),
                                                 (-1.6, 28, 3.2, 2.1), (1, 25, 2.6, 2.2)]),
        dict(x=3, foot=55, top=-2, w=2, clumps=[(-3.5, 25.5, 3.2, 1.9), (4.4, 22, 3.4, 2.1), (-2.5, 19.5, 4.4, 2.8),
                                                (4.5, 15.5, 5.0, 2.9), (-3, 12, 4.6, 3.0), (3.5, 8.5, 5.4, 3.1),
                                                (-2, 4.5, 4.8, 3.0), (2, 1, 4.6, 2.8)]),
        dict(x=59, foot=51, top=13, w=1.5, clumps=[(-3.4, 33, 2.8, 1.6), (3, 30.5, 3.8, 2.3), (-3, 27.5, 4.2, 2.4),
                                                 (2.6, 24, 4.2, 2.7), (-2, 20.5, 3.6, 2.4), (1.4, 17.5, 3.0, 2.3),
                                                 (0, 14.5, 1.8, 2.2)]),
    ],
    False: [
        dict(x=12, foot=50, top=29, w=1, clumps=[(2.2, 39.5, 2.2, 1.4), (-2.2, 37.5, 3.0, 1.9), (2.0, 35, 3.2, 2.0),
                                                 (-0.8, 32.5, 2.6, 1.8), (0.2, 30.3, 1.6, 1.6)]),
        dict(x=3, foot=56, top=4, w=2, clumps=[(-3, 31.5, 3.0, 1.8), (3.4, 28.5, 3.8, 2.2), (-2.5, 25, 4.0, 2.7),
                                               (2.4, 21, 4.0, 2.8), (-2, 17, 4.2, 2.7), (2, 13, 4.0, 2.8),
                                               (-1.4, 9.5, 3.4, 2.5), (0.4, 6, 2.4, 2.6)]),
        dict(x=59, foot=52, top=26, w=1.5, clumps=[(-3, 40.5, 2.6, 1.5), (3, 38.5, 3.4, 2.0), (-2.5, 35.5, 3.6, 2.1),
                                                 (2, 32.5, 3.2, 2.2), (-0.8, 29.5, 2.4, 2.0), (0.4, 27.3, 1.4, 1.6)]),
    ],
}


def pine(im, art, d, seed):
    """One ponderosa: a straight trunk, bare low down, its right side lit by the Milky Way; a crown of separate flat
    clumps on alternate sides, each a dark mass of needles with a lit, ragged top."""
    x0, foot, w = d['x'], d['foot'], d['w']
    low = max(c[1] for c in d['clumps'])
    cols = {1: [2.4, 6.2], 1.5: [2.0, 4.4, 7.2], 2: [1.6, 3.4, 5.6, 8.2]}[w]
    for y in range(int(d['top']) + 1, foot + 1):
        thin = y < (d['top'] + low) / 2
        cc = cols[1:] if thin and len(cols) > 2 else cols
        for i, s in enumerate(cc):
            plate = -1.6 if _hash(x0 + i, y // 2 * 1.0, seed) > 0.72 else 0
            put(im, x0 + i, y, ramp('az_bark', max(0.6, s + plate - (2.0 if y < low else 0))))
    if foot < 63:                              # the grass closes round its foot
        for i in range(0, len(cols)):
            if i % 2 == 0:
                put(im, x0 + i, foot, ramp('az_meadow', 2.2))
            put(im, x0 + i, foot + 1, ramp('az_meadow', 2.6))
    mid = x0 + (len(cols) - 1) / 2
    for n, (dx, cy, rx, ry) in enumerate(d['clumps']):
        # the bough: a short slanting stroke from the trunk into its own clump
        if abs(dx) > 1.5:
            for px, py in pk.line(mid, cy + 2.5, mid + dx * 0.8, cy + 0.6):
                put(im, px, py, ramp('az_bark', 1.4))
        own = {}
        for y in range(int(cy - ry - 2), int(cy + ry + 3)):
            for x in range(int(mid + dx - rx - 2), int(mid + dx + rx + 3)):
                ex, ey = (x - mid - dx) / rx, (y - cy) / ry
                r = math.hypot(ex, ey) + 0.55 * (float(_hash(x, y, seed + n)) - 0.5) + (0.16 if ey > 0.4 else 0)
                if r < 1.0:
                    own[(x, y)] = ey
        for (x, y), ey in own.items():
            s = 3.6 - 1.9 * ey + 1.1 * (x - mid - dx) / rx
            if (x, y - 1) not in own:
                s += 2.4
            put(im, x, y, ramp('az_ponderosa', max(0.8, s)))


def pines(im, art):
    for n, d in enumerate(PINES[art]):
        pine(im, art, d, 70 + 9 * n)


# ---- the elk

# Hand-drawn, facing right. a antler, u ear, h head, e eye, m muzzle, d the dark neck and mane, t tan, l lit back,
# s belly shade, p pale rump, k leg, f far leg
ELK = {
    'up': ['.....a............',
           '.....a...a...a....',
           '......a..a...a....',
           '.......aaaa.a.....',
           '..........uaa.....',
           '..........uhhh....',
           '..........dhehhm..',
           '.........ddhhhm...',
           '.lllllllldddd.....',
           'plltttttttddd.....',
           'pptttttttttdd.....',
           'ppttttttttttd.....',
           '.tt.ssssttttd.....',
           '.tk.f...tkt.f.....',
           '.kk..f...k..f.....',
           '.k...f...k..f.....',
           '.k...f...k..f.....',
           '.k...f...k..f.....'],
    'mid': ['..................',
            '..................',
            '.......a..........',
            '.......a...a...a..',
            '........a..a...a..',
            '.........aaaa.a...',
            '...........uhh....',
            '..........udhehh..',
            '.llllllllddddhhhm.',
            'pllttttttdddd.....',
            'pptttttttttdd.....',
            'ppttttttttttd.....',
            '.tt.ssssttttd.....',
            '.tk.f...tkt.f.....',
            '.kk..f...k..f.....',
            '.k...f...k..f.....',
            '.k...f...k..f.....',
            '.k...f...k..f.....'],
    'low': ['..................',
            '..................',
            '..................',
            '..................',
            '...........a......',
            '...........a..a...',
            '...........a..a...',
            '...........aa.a.a.',
            '.llllllll...aaaa..',
            'plltttttttddduhh..',
            'ppttttttttdddhehh.',
            'pptttttttttdd.hhhm',
            '.tt.sssstttt...hm.',
            '.tk.f...tkt.f.....',
            '.kk..f...k..f.....',
            '.k...f...k..f.....',
            '.k...f...k..f.....',
            '.k...f...k..f.....'],
}
COAT = {'a': '#F2E2C0', 'u': '#A87850', 'h': '#8A5A3E', 'e': '#160E18', 'm': '#2A1A22', 'd': '#54321F', 't': '#D8AC74',
        'l': '#F2D098', 's': '#AC7C54', 'p': '#FFF0CC', 'k': '#5C3A2C', 'f': '#3E2C30'}
ELK_AT = {True: (25, 62), False: (25, 62)}


def elk_pose(p):
    if p in (9, 20):
        return 'mid'
    return 'low' if 10 <= p < 20 else 'up'


def elk(im, art, p):
    x0, foot = ELK_AT[art]
    for x in range(-1, 15):                    # his soft shadow in the grass
        put(im, x0 + x, foot + 1, ramp('az_meadow', 1.4), 0.6 if 0 < x < 13 else 0.35)
    name = elk_pose(p)
    rows = ELK[name]
    flick = name == 'up' and p in (4, 5, 26, 27)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == 'u' and flick:
                if j == 5:
                    put(im, x0 + 9, foot - len(rows) + 1 + j, COAT['u'])
                continue
            if ch in COAT:
                put(im, x0 + i, foot - len(rows) + 1 + j, COAT[ch])
    for x in (1, 4, 9, 12):                    # grass over his feet
        if x % 2:
            put(im, x0 + x - 1, foot, ramp('az_meadow', 5.4))


# ---- the stars that twinkle and the meteor

# (column, row, the middle of its brightening in poses)
TWINKLE = {True: [(22, 4, 6), (30, 12, 15), (17, 13, 23), (47, 25, 10), (54, 13, 27), (40, 33, 19), (37, 5, 30)],
           False: [(57, 4, 7), (56, 13, 22), (62, 22, 13), (17, 31, 19), (27, 33, 5), (44, 41, 27), (54, 36, 16)]}
METEOR = {True: ((35, 3), (15, 13)), False: ((33, 29), (19, 36))}
FALL = (11, 21)                                # poses


def lights(im, art, p):
    for x, y, c in TWINKLE[art]:
        d = abs((p - c + BEATS / 2) % BEATS - BEATS / 2)
        a = smoothstep(1 - d / 5.0)
        put(im, x, y, '#FFFAEA', 0.45 + 0.55 * a)
        for dx, dy in ((-1, 0), (1, 0), (0, 1)):
            put(im, x + dx, y + dy, '#B8B8F0', 0.30 * a)
    if FALL[0] <= p < FALL[1]:
        (x0, y0), (x1, y1) = METEOR[art]
        u = (p - FALL[0] + 1) / (FALL[1] - FALL[0] + 1)
        ln = math.hypot(x1 - x0, y1 - y0)
        head = u * (ln + 9)
        path = pk.line(x0, y0, x1, y1)
        for i, (x, y) in enumerate(path):
            back = head - i * ln / (len(path) - 1)
            if -1 <= back <= 9:
                tail = 0.35 + 0.65 * (back + 1) / 2.5 if back < 1.5 else 1 - (back - 1.5) / 7.5
                ends = min(1.0, i / 4 + 0.15, (len(path) - 1 - i) / 4 + 0.15)
                put(im, x, y, '#FFF4DC', 0.7 * max(0, tail) * ends)


# ---- one pose

_SKY = {}


def frame_at(p, art):
    if art not in _SKY:
        _SKY[art] = sky(art)
    im = _SKY[art].copy()
    lights(im, art, p)
    hills(im, art)
    town(im, art, p)
    meadow(im, art, p)
    pines(im, art)
    elk(im, art, p)
    tufts(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'night')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'night': sky_stops(False)[:3]}, keep=keep)
    pk.finish(problems, code)
