"""underground-lake: Underground Lake, a cave design of the Tennessee series.

The picture. A glass-clear lake in a Tennessee cave. A flat wooden boat floats on it with two people in jackets, and a
lantern hangs from a bent iron at its bow. The lantern is the one warm light: it throws gold on the ribbed rock of the
ceiling and down through the clear water on to the pale stones of the bed, and falls off in steps to teal and
plum-blue. Four pale trout circle in that light over their own soft shadows, and the boat's shadow lies on the bed too.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. The trout swim round their ring, each to the place of the next but
one. The boat drifts two pixels toward the bow and back, and the lantern swings a little, so that its light slides over
the rock. One trout rises and touches the surface; the ring it makes spreads and fades. Frame 0: all at rest.

The face. The same cave seen from lower down, with a plain dark wall behind the clock, stalactites in the side columns
only, and the light low; nothing at x 10-54 above row 28 moves.

The text pair for dark scenes and the helpers vn, ease, colours, whole and beat come from the series' opener
(smokies_wildflowers.py); the tn_lake_* ramps belong to this design.

Helpers to copy:
- rib and mound: rounded folds and hanging points of rock, lit from below by a lamp that may move;
- lake: a bed seen through clear water, each pixel's ray bent at the surface and followed down, lit by the same lamp;
- TROUT: a slim trout in five hand-drawn headings, mirrored for the other three, each with two bends of the tail.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'underground-lake'
FRAMES, SPEED = 48, 200
META = {"title": "Underground Lake", "category": "nature",
        "description": "A small wooden boat with a lantern floats on a glass-clear lake inside a Tennessee cave, and pale "
                       "trout circle in its light. #tennessee #cave #pixelart"}
# the series' pair for dusk, night, indoor and cave scenes, light on dark: a lamp-cream clock and a peach date
TEXT_DARK = ('#FFEFC4', '#FFBE88')

# shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # cave rock under a lamp: plum-blue (0-3), mauve (4-5), rose (6), amber (7-8), gold (9-10)
    'tn_lake_rock': pk.make_ramp(['#262650', '#3E427C', '#6A5490', '#AC6C7C', '#E6A062', '#FFDC92']),
    # the stones on it: blue shade (0-2), grey-green (3-4), buff (5-7), pale gold (8-10)
    'tn_lake_pebble': pk.make_ramp(['#204068', '#2E5E7E', '#56828C', '#94A088', '#DAC68C', '#FFEAB0']),
    # the lake's bed seen through clear water: deep blue (0-2), teal (3-4), jade (5-6), gold (7-10)
    'tn_lake_bed': pk.make_ramp(['#1C2C60', '#1E5078', '#2A8090', '#74AE92', '#E2C884', '#FFE6A0']),
    # pale trout: teal shade (0-3), shell (4-6), cream (7-10)
    'tn_lake_trout': pk.make_ramp(['#2C5C74', '#6E9C9C', '#C8C4A8', '#F6DCC0', '#FFF0D8', '#FFF8E8']),
    # the boat's boards: plum-brown (0-2), chestnut (3-5), honey (6-8), lamplit (9-10)
    'tn_lake_wood': pk.make_ramp(['#2A1A3C', '#56303E', '#8E5238', '#C88444', '#F0BC6C', '#FFE8AC']),
    # jackets, warm and cool, and skin: each from shade to lamplight
    'tn_lake_red': pk.make_ramp(['#3C1644', '#7A2048', '#BE3C40', '#EC6E48', '#FFAC70', '#FFDCA8']),
    'tn_lake_blue': pk.make_ramp(['#1A2050', '#24487C', '#2E7C9C', '#5CB4A8', '#B4DCA0', '#FFF0B0']),
    'tn_lake_skin': pk.make_ramp(['#3A2040', '#74403E', '#AC6A4C', '#DC9C6C', '#FFCC94', '#FFECC0']),
    # the lantern's flame through glass
    'tn_lake_flame': pk.make_ramp(['#4A2040', '#A04830', '#EC8830', '#FFC050', '#FFE48C', '#FFF8DC']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)
S = 4                                 # sub-samples a pixel each way
SY, SX = np.mgrid[0:N * S, 0:N * S].astype(float)
SY, SX = (SY + 0.5) / S - 0.5, (SX + 0.5) / S - 0.5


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


# ---- the plan

# ribs of rock: (column and row of the root, column and row of the end, half width at the root and at the end, how much
# of the light reaches it); an end half width of 0 is a hanging point. Far ones first; the last few are near us and dark.
PLAN = {
    True: dict(
        eye=2.4, focal=64.0, level=18.0, mid=31.5, deep=1.5, lamp=(1.25, 1.35, 8.0), pool=44, wall=2.6, glow=(15, 3.0),
        shore=[(0, 32), (9, 31), (20, 30), (34, 30), (46, 30), (55, 31), (63, 33)],
        ribs=[(3, 0, 4, 20, 8, 6, .6), (15, 0, 16, 16, 7, 5.4, .65), (28, 0, 28, 18, 6.5, 4.6, .7), (39, 0, 38.5, 17, 6.5, 5, .7),
              (50, 0, 49, 20, 7, 5, .65), (61, 0, 60, 17, 7, 5, .6),
              (21, 9, 21.5, 22, 2.8, 0, .85), (53, 12, 52.5, 26, 3.0, 0, .8), (44, 13, 44, 20, 1.8, 0, .8),
              (34, 5, 33.6, 21, 3.0, 0, 1), (49, 6, 49, 15, 2.2, 0, 1),
              (8, 0, 10, 10, 8.5, 6.4, .95), (22, 0, 23.5, 13, 7.5, 6, 1), (34, 0, 34, 9, 6.5, 5, 1), (44, 0, 43.5, 13, 7, 5.8, 1),
              (56, 0, 54.5, 10, 7.5, 6, .95),
              (2, -2, 1, 13, 8, 6, .28), (-1, 6, 0, 26, 4.5, 0, .3),
              (61, -2, 61, 8, 8, 6, .28), (59, 2, 59.5, 21, 3.4, 0, .3)],
        mounds=[(8, 33, 11, 8, .5), (24, 33, 9, 4.6, .6), (52, 34, 8.5, 9.5, .6), (61, 36, 8, 12, .5)]),
    False: dict(
        eye=2.4, focal=52.0, level=26.0, mid=31.5, deep=1.5, lamp=(0.75, 1.3, 8.4), pool=47, wall=2.75, glow=(12, 2.6),
        shore=[(0, 38), (9, 37), (20, 36), (34, 36), (46, 36), (55, 37), (63, 39)],
        ribs=[(7, 9, 7.6, 27, 2.6, 0, 1), (58.4, 10, 58.4, 29, 2.7, 0, 1), (1, -2, 3, 19, 8, 5, .9), (63, -2, 61, 16, 8, 5, .9),
              (-1, 8, 1, 31, 4.5, 0, .5), (64, 6, 62.4, 33, 4.5, 0, .5)],
        mounds=[(5, 39, 11, 12, .5), (19, 39, 8, 5, .6), (51, 40, 8, 8, .6), (61, 41, 8, 13, .5)]),
}
# stones on the bed, as they show: (column, row, half width, half height, how pale)
STONES = {
    True: [(8, 41, 4, 1.6, 0.6), (19, 47, 5, 2.0, 1.0), (36, 46, 5, 1.9, 1.2), (47, 43, 4.4, 1.6, 0.9),
           (58, 47, 5, 2.0, 0.8), (4, 52, 5.4, 2.4, 0.8), (17, 57, 6, 2.6, 0.7), (31, 53, 5.6, 2.3, 1.1),
           (52, 60, 7, 2.9, 1.0), (33, 62, 6, 2.4, 0.7)],
    False: [(7, 44, 4, 1.4, 0.6), (18, 50, 4.6, 1.7, 1.0), (37, 49, 4.6, 1.6, 1.2), (48, 46, 4, 1.4, 0.9),
            (58, 50, 4.6, 1.8, 0.8), (4, 54, 5, 2.0, 0.8), (16, 59, 5.4, 2.2, 0.7), (31, 55, 5, 2.0, 1.1),
            (53, 61, 6, 2.4, 1.0), (33, 62, 5, 2.0, 0.7)],
}


def curve(pts, x):
    """A line through (x, row) points."""
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the rock, lit from below by the lantern

def facing(nx, ny, spot, gain):
    """Steps of light on rock whose slope on the panel is (nx, ny), from a lamp that shows at `spot`."""
    dx, dy = spot[0] - XX, spot[1] - YY
    d = np.hypot(dx, dy) + 1e-6
    nz = np.sqrt(np.clip(1 - nx ** 2 - ny ** 2, 0, 1))
    face = np.clip(0.80 * (nx * dx + ny * dy) / d + 0.45 * nz, 0, 1.1)
    return gain * 12.5 * face / (1 + (d / 22) ** 2)


def rib(s, r, spot, dim):
    """One rounded fold of rock hanging from the ceiling, or a hanging point, over the steps s."""
    x0, y0, x1, y1, w0, w1, gain = r
    v = np.clip((YY - y0) / (y1 - y0), 0, 1)
    cx = x0 + (x1 - x0) * v + 0.5 * np.sin(YY * 0.45 + x0)
    if w1 == 0:
        w = w0 * (1 - v) ** 0.75 + 0.35
        end = 0 * v
    else:
        left = np.clip((y1 - YY) / (1.15 * w1), 0, 1)                         # its end is round
        w = (w0 + (w1 - w0) * v) * np.sqrt(1 - (1 - left) ** 2)
        end = 1 - left
    on = (np.abs(XX - cx) <= w) & (YY <= y1) & (YY >= y0)
    near = np.zeros((N, N), bool)                                            # the shade it throws on what is behind
    for dx, dy in ((1, 0), (-1, 0), (0, 1)):
        near |= np.roll(on, (dy, dx), (0, 1))
    s = np.where(near & ~on, np.minimum(s - (1.2 if gain > 0.5 else 0.6), dim + 0.4), s)
    q = np.clip((XX - cx) / np.maximum(w, 0.6), -1, 1)
    light = facing(0.95 * q * (1 - 0.5 * end), 0.95 * end, spot, gain)
    return np.where(on, dim - 0.4 + 0.4 * gain + light, s)


def mound(s, m, spot, dim):
    """A rounded shoulder of rock on the far shore."""
    cx, cy, rx, ry, gain = m
    a, b = (XX - cx) / rx, (YY - cy) / ry
    d = np.abs(a) ** 2.4 + np.abs(b) ** 2.4 + 0.22 * (vn(XX, YY, 3.2, int(cx)) - 0.5)
    on = (d <= 1) & (YY <= cy)
    s = np.where((np.roll(on, -1, 0) | np.roll(on, 1, 1) | np.roll(on, -1, 1)) & ~on, np.minimum(s, dim - 0.6), s)
    return np.where(on, dim - 0.3 + facing(0.8 * a, 0.8 * b, spot, gain), s)


def cave(art, spot):
    """The cave's rock with the lantern showing at `spot`, in steps."""
    P = PLAN[art]
    d = np.hypot(XX - spot[0], 1.15 * (YY - spot[1]))
    fold = vn(XX + 3 * np.sin(YY * 0.16), 0.55 * YY, 11, 8) - 0.5
    reach, up = P['glow']
    g = up * np.exp(-(d / reach) ** 2)
    if not art:
        g = g * ease((YY - 27) / 4)
    s = P['wall'] + (1.1 if art else 0.4) * fold + g
    for m in P['mounds']:
        s = mound(s, m, spot, P['wall'])
    for r in P['ribs']:
        s = rib(s, r, spot, P['wall'])
    return s


# ---- the lake

_BED = {}


def bed_places(art):
    """Where the ray of each pixel, bent at the surface, meets the bed: metres to the right and away from us."""
    if art not in _BED:
        P = PLAN[art]
        rx, ry = (XX - P['mid']) / P['focal'], np.maximum(YY - P['level'], 2.0) / P['focal']
        run = np.hypot(rx, 1)
        flat = run / np.hypot(run, ry) / 1.33
        far = P['eye'] / ry + P['deep'] * flat / np.sqrt(1 - flat ** 2) / run
        _BED[art] = rx * far, far
    return _BED[art]


def lake(art, lamp):
    """The lake's bed under the lantern at `lamp` (metres): (steps, which pixels are stones)."""
    P, (x, z) = PLAN[art], bed_places(art)
    h = lamp[1] + P['deep']
    d = np.hypot(x - lamp[0], 0.8 * (z - lamp[2]))
    w = 1.7 + 6.6 / (1 + (d / (0.78 * h)) ** 2) ** 1.1
    w = np.minimum(w, 7.6)
    stone = np.zeros((N, N), bool)
    lx, ly = P['mid'] + lamp[0] * P['focal'] / lamp[2], P['pool']
    for cx, cy, rx, ry, pale in STONES[art]:                  # each lit on the lamp's side, with its shade beyond it
        a, b = (XX - cx) / rx, (YY - cy) / ry
        k = math.hypot(lx - cx, 2.2 * (ly - cy)) + 4
        to = ((lx - cx) / k, 2.2 * (ly - cy) / k)
        edge = np.abs(a) ** 2.5 + np.abs(b) ** 2.5
        shade = (a + 0.25 * to[0]) ** 2 + (b - 0.5) ** 2 < 1.1
        w = np.where(shade & (edge > 1), w - 1.6, w)
        w = np.where(edge <= 1, w + 0.8 * pale + 0.9 * (a * to[0] + b * to[1] - 0.5 * b), w)
        stone |= edge <= 1
    return w, stone


# ---- the boat

def poly(pts):
    """The pixels of which a polygon fills at least half."""
    on = np.zeros(SX.shape, bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        if y0 != y1:
            on ^= ((SY >= min(y0, y1)) & (SY < max(y0, y1))) & (SX < x0 + (SY - y0) * (x1 - x0) / (y1 - y0))
    return on.reshape(N, S, N, S).mean((1, 3)) >= 0.5


LEGEND = {'h': ('tn_lake_wood', 0.6), 'H': ('tn_lake_wood', 3.6), 's': ('tn_lake_skin', 4.6), 'S': ('tn_lake_skin', 8.0),
          'r': ('tn_lake_red', 2.2), 'R': ('tn_lake_red', 4.6), 'Q': ('tn_lake_red', 7.4),
          'b': ('tn_lake_blue', 1.4), 'B': ('tn_lake_blue', 3.8), 'C': ('tn_lake_blue', 7.0),
          'k': ('tn_lake_rock', 1.0), 'K': ('tn_lake_rock', 2.6), 'y': ('tn_lake_flame', 5.6), 'Y': ('tn_lake_flame', 7.6),
          'i': ('tn_lake_wood', 0.2), 'f': ('tn_lake_flame', 5.2), 'F': ('tn_lake_flame', 7.4), 'W': ('tn_lake_flame', 10.0)}

# two people seated, seen from the side, the lantern ahead of them on the right
REAR = ["..hhh..",
        ".hhhHH.",
        ".hhsSS.",
        ".hhsSS.",
        "..rsS..",
        ".rrRRQ.",
        "rrrRRRQ",
        "rrrRRRQ",
        "rrrRrRRS",
        "rrrRRkkK"]
FRONT = ["..yyY..",
         ".yyyYY.",
         ".hhsSS.",
         ".hhsSS.",
         "..bsS..",
         ".bbBBC.",
         "bbbBBBC",
         "bbbBBBC",
         "bbbBbBBS",
         "bbbBBkkK"]
LANTERN = [".ii..",
           "iiii.",
           "fFFf.",
           "FWWF.",
           "FWWF.",
           "fFFf.",
           "iiii."]
SMALL_REAR = [".hhH.",
              "hhsS.",
              "hhsS.",
              "rrRQ.",
              "rrRRQ",
              "rrRRS",
              "rrRkK"]
SMALL_FRONT = [".yyY.",
               "hhsS.",
               "hhsS.",
               "bbBC.",
               "bbBBC",
               "bbBBS",
               "bbBkK"]
SMALL_LANTERN = [".ii.",
                 "fFFf",
                 "FWWF",
                 "fFFf",
                 "iiii"]


def stamp(im, rows, x0, y0, legend=LEGEND):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = x0 + i, y0 + j
            if ch in legend and 0 <= x < N and 0 <= y < N:
                im[y, x] = colours(legend[ch][0], np.array(legend[ch][1]))


def line(im, x0, y0, x1, y1, name, step):
    n = int(max(abs(x1 - x0), abs(y1 - y0)))
    for i in range(n + 1):
        x, y = int(round(x0 + (x1 - x0) * i / max(1, n))), int(round(y0 + (y1 - y0) * i / max(1, n)))
        if 0 <= x < N and 0 <= y < N:
            im[y, x] = colours(name, np.array(step, float))


BOAT = {True: dict(x=6, y=32, long=29, deep=4, rear=(11, 21), front=(20, 21), hook=[(34, 30), (35, 25), (37, 22), (39, 22)],
                   lantern=(38, 23)),
        False: dict(x=9, y=41, long=23, deep=3, rear=(13, 33), front=(20, 33), hook=[(31, 39), (32, 35), (33, 33), (35, 33)],
                    lantern=(34, 34))}


def boat(im, art, dx, swing):
    """The flat boat, its people and its lantern, dx pixels along."""
    B = BOAT[art]
    x, y, L, D = B['x'] + dx, B['y'], B['long'], B['deep']
    inside = poly([(x + 1.5, y - 2.4), (x + L - 1.5, y - 2.9), (x + L + 0.5, y + 0.2), (x - 0.5, y + 0.8)])
    im[inside] = colours('tn_lake_wood', np.array(1.2))
    line(im, x + 2, y - 2, x + L - 2, y - 2, 'tn_lake_wood', 5.6)
    stamp(im, REAR if art else SMALL_REAR, B['rear'][0] + dx, B['rear'][1])
    stamp(im, FRONT if art else SMALL_FRONT, B['front'][0] + dx, B['front'][1])
    side = poly([(x - 0.5, y + 0.0), (x + L + 0.5, y - 0.6), (x + L - 2.0, y + D), (x + 2.0, y + D + 0.5)])
    u = (XX - x) / L
    s = 2.2 + 4.6 * ease(u) ** 1.2 - 1.1 * ((YY - y) % 2 == 1)
    im[side] = colours('tn_lake_wood', whole(s))[side]
    for i in range(L + 1):                                   # the near gunwale, brighter toward the lantern
        yy = y if i < L - 5 else y - 1
        im[yy, x + i] = colours('tn_lake_wood', np.array(whole(5.0 + 4.0 * ease(i / L))))
    for (ax, ay), (bx, by) in zip(B['hook'], B['hook'][1:]):
        line(im, ax + dx, ay, bx + dx, by, 'tn_lake_wood', 2.0)
    stamp(im, LANTERN if art else SMALL_LANTERN, B['lantern'][0] + dx + swing, B['lantern'][1])


# ---- the trout

# each heading twice, the tail straight and bent: t fork, b back, f fin, w side, e eye
TROUT = {
    'E': ([".....f.....", "t..bbbbbbb.", ".bbbbwwweww", "t....wwww..",
           "..........."],
          [".....f.....", "...bbbbbbb.", "t.bbbwwweww", ".b...wwww..",
           "t.........."]),
    'SE': ([".t......", "tb......", "..bb....", "..wbbf..",
            "...wbbb.", "...wweb.", ".....ww.", ".......w"],
           ["........", ".t......", "tbbb....", "..wbbf..",
            "...wbbb.", "...wweb.", ".....ww.", ".......w"]),
    'S': ([".t.t.", "..b..", "..b..", "..bw.",
           "..bw.", ".bbw.", ".bfw.", ".bew.",
           "..bw.", "..w.."],
          ["t.t..", ".b...", "..b..", "..bw.",
           "..bw.", ".bbw.", ".bfw.", ".bew.",
           "..bw.", "..w.."]),
    'NE': ([".......w", ".....bw.", "...bbew.", "..fbbww.",
            "..bbww..", "..bb....", "tb......", ".t......"],
           [".......w", ".....bw.", "...bbew.", "..fbbww.",
            "..bbww..", "tbbb....", ".t......", "........"]),
    'N': (["..w..", "..bw.", ".bew.", ".bfw.",
           ".bbw.", "..bw.", "..bw.", "..b..",
           "..b..", ".t.t."],
          ["..w..", "..bw.", ".bew.", ".bfw.",
           ".bbw.", "..bw.", "..bw.", "..b..",
           "...b.", "..t.t"]),
}
SMALL_TROUT = {
    'E': (["....f....", "t..bbbbb.", ".bbbwweww", "t...www..",
           "........."],
          ["....f....", "...bbbbb.", "t.bbwweww", ".b..www..",
           "t........"]),
    'SE': ([".t.....", "tb.....", "..bbf..", "..wbbb.",
            "..wweb.", "....ww.", "......w"],
           [".......", ".t.....", "tbbbf..", "..wbbb.",
            "..wweb.", "....ww.", "......w"]),
    'S': ([".t.t.", "..b..", "..b..", "..bw.",
           ".bbw.", ".bfw.", ".bew.", "..bw.",
           "..w.."],
          ["t.t..", ".b...", "..b..", "..bw.",
           ".bbw.", ".bfw.", ".bew.", "..bw.",
           "..w.."]),
    'NE': (["......w", "....bw.", "..bbew.", ".fbbww.",
            "..bb...", "tb.....", ".t....."],
           ["......w", "....bw.", "..bbew.", ".fbbww.",
            "tbbb...", ".t.....", "......."]),
    'N': (["..w..", "..bw.", ".bew.", ".bfw.",
           ".bbw.", "..bw.", "..b..", "..b..",
           ".t.t."],
          ["..w..", "..bw.", ".bew.", ".bfw.",
           ".bbw.", "..bw.", "..b..", "...b.",
           "..t.t"]),
}
FISH = {'t': 5.2, 'b': 4.8, 'f': 4.0, 'w': 9.0, 'e': 0.0}
RING = {True: dict(at=(37, 52), size=(21, 6.8), off=4), False: dict(at=(36, 54), size=(19, 5.4), off=3)}
PLACES = (0.13, 0.40, 0.64, 0.86)     # along the ring, in turns; each trout goes to the place of the next but one
RISER, TOUCH = 0, 10                  # which trout rises, and the pose at which it touches the surface


def fish_at(i, p, art):
    """Trout i at pose p: (column, row, heading in turns, how far it has risen 0..1)."""
    R = RING[art]
    a, b = PLACES[i], PLACES[(i + 2) % 4] + (i + 2) // 4
    t = a + (b - a) * p / BEATS

    def at(t):
        w = 1 + 0.07 * math.sin(4 * math.pi * t + 0.8)
        return R['at'][0] + R['size'][0] * w * math.cos(2 * math.pi * t), R['at'][1] + R['size'][1] * w * math.sin(2 * math.pi * t)
    (x0, y0), (x1, y1) = at(t - 0.01), at(t + 0.01)
    up = float(ease(1 - abs(p - TOUCH) / 6)) if i == RISER else 0.0
    x, y = at(t)
    return x, y - up * R['off'] * 0.8, math.atan2((y1 - y0) * 1.1, x1 - x0) / (2 * math.pi) % 1, up


def sprite_for(turn, bend, art):
    """The drawing for a heading (eight, of which three are mirrored), its tail straight (0) or bent (1)."""
    k = int(round(turn * 8)) % 8
    name, flip = [('E', 0), ('SE', 0), ('S', 0), ('SE', 1), ('E', 1), ('NE', 1), ('N', 0), ('NE', 0)][k]
    rows = (TROUT if art else SMALL_TROUT)[name][bend]
    return [r[::-1] for r in rows] if flip else rows


def cells(rows, x, y):
    x0, y0 = int(round(x - (len(rows[0]) - 1) / 2)), int(round(y - (len(rows) - 1) / 2))
    return [(x0 + i, y0 + j, ch) for j, r in enumerate(rows) for i, ch in enumerate(r)
            if ch != '.' and 0 <= x0 + i < N and 0 <= y0 + j < N]


# ---- a frame

def swing_at(p):
    """The lantern's swing at pose p, -1..1: two slow swings, still at the ends of the loop."""
    return math.sin(4 * math.pi * p / BEATS) * math.sin(math.pi * p / BEATS) ** 2 * 1.3


def drift_at(p):
    return int(round(2 * ease(1 - abs(p - 17) / 13)))


def frame_at(p, art):
    P, B, R = PLAN[art], BOAT[art], RING[art]
    dx, sw = drift_at(p), swing_at(p)
    scale = P['focal'] / P['lamp'][2]
    lamp = (P['lamp'][0] + dx / scale + 0.35 * sw, P['lamp'][1], P['lamp'][2])
    spot = (P['mid'] + lamp[0] * scale, P['level'] + (P['eye'] - lamp[1]) * scale)
    s, (w, stone) = cave(art, spot), lake(art, lamp)
    wet = YY >= np.round(curve(P['shore'], XX))
    # shadows on the bed: the boat's, then the trout's
    x, y, L = B['x'] + dx, B['y'], B['long']
    under = poly([(x - 5, y + 10.2), (x + 2, y + 8.2), (x + L - 4, y + 6.4), (x + L - 3, y + 7.6), (x + L - 9, y + 10.8), (x + 1, y + 12.6)])
    w = np.where(under, w - 1.5, w)
    lx = B['lantern'][0] + 2 + dx
    fish = [fish_at(i, p, art) + (((p + i) // 4) % 2,) for i in range(4)]
    for fx, fy, turn, up, bend in fish:
        for cx, cy, ch in cells(sprite_for(turn, bend, art), fx + 0.12 * (fx - lx), fy + R['off'] * (1 + 0.9 * up)):
            w[cy, cx] -= 2.4
    # the surface: a pale edge along the far shore, the lantern's broken reflection, thin ripples by the hull
    shore = wet & ~np.roll(wet, 1, 0)
    w = np.where(shore, np.maximum(w, 4.4), w)
    glint = np.zeros((N, N))
    top = round(P['level'] + (P['eye'] + lamp[1]) * scale)
    for j, (a, b, up) in enumerate(((-1, 1, 1.0), (-3, 1, 1.6), (-1, 2, 2.0), (-2, 1, 1.6), (0, 2, 1.0))):
        c = lx + int(round(1.4 * math.sin(2 * math.pi * p / BEATS + 1.3 * j) * math.sin(math.pi * p / BEATS)))
        glint[top - 4 + 2 * j, c + a:c + b + 1] = up
    D = B['deep']
    for a, b, r in ((-4, 0, D - 1), (4, 13, D + 1), (17, L - 6, D + 1), (L - 1, L + 4, D - 1), (L + 2, L + 6, D - 3)):
        glint[y + r, max(0, x + a):x + b + 1] = 1.5
    age = (p - TOUCH) / 11
    if 0 <= age < 1:
        cx, cy, _, _ = fish_at(RISER, TOUCH, art)
        rr = 2.5 + (9 if art else 7) * age ** 0.8
        d = np.hypot(XX - cx, (YY - cy) / 0.42)
        ang = np.arctan2((YY - cy) / 0.42, XX - cx)
        on = (np.abs(d - rr) < np.where(np.abs(np.cos(ang)) > 0.75, 0.55, 1.2)) & (np.abs(np.sin(ang)) > 0.3)
        up = 4.2 + 3.6 * ease(1.1 * (1 - age))
        glint = np.where(on, np.maximum(1.2 * ease(2 * (1 - age)), up - w), glint)
    w = w + glint
    im = np.zeros((N, N, 3))
    im[:] = colours('tn_lake_rock', whole(np.clip(s, 0.3, 9.6), 1))
    im[wet] = colours('tn_lake_bed', whole(np.clip(w, 0.4, 9.4), 1))[wet]
    on = wet & stone & (glint == 0)
    im[on] = colours('tn_lake_pebble', whole(np.clip(w, 0.4, 9.4), 1))[on]
    for fx, fy, turn, up, bend in sorted(fish, key=lambda f: f[1]):
        for cx, cy, ch in cells(sprite_for(turn, bend, art), fx, fy):
            im[cy, cx] = colours('tn_lake_trout' if ch != 'e' else 'tn_lake_bed', np.array(FISH[ch]))
    boat(im, art, dx, int(round(sw)))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'lantern')


if __name__ == '__main__':
    skies = {'wall': [(y, pk.shade('tn_lake_rock', 3.0)) for y in (0, 14, 28)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=skies)
    pk.finish(problems, code)
