"""vancouver-dusk: Vancouver at Dusk, the second design of the British Columbia series.

The picture. The last light of a May evening from across the water. Slim glass towers stand close along the far shore, unlike in
height, width and roof. Their west sides, on the left, still hold the pink of the sunset; their broad fronts are pale blue-green
with slanting reflections of sky and of one another; their east sides are deep blue, and there the warm windows show best.
Over them stand the North Shore mountains, close and big: slate-blue forest below, and snow on the crests with the last rose
light on it. A strip of trees and a few moored boats run along the foot of the towers. The calm water in front carries it all
again, long and soft.

The towers are our own: none is a portrait of a real building, and there is no sign anywhere.

Something alive. One tiny foot ferry, cream and coral, with a flat roof, warm cabin windows, a raked bow and one passenger in the
open stern, crosses with a small wake.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The ferry crosses to the right, two pixels a
pose. As it goes, windows come on one small group at a time, each over a second or more, and their reflections follow; later a
few go off again. When the ferry leaves on the right, its sister comes in on the left, and at the end she is where the first
one began.

The face. The same view with the shore lower: the crests and all but the outermost towers stay below row 28, so the clock and
the date sit on plain deep dusk sky. The tall towers stand in the side columns.

Ramps and helpers are the opener's (stanley_park_seawall.py); new here are bc_vancouver_* and the functions `mountains`,
`tower`, `mirror` and `strands`.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'vancouver-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Vancouver at Dusk", "category": "creative",
        "description": "Vancouver's glass towers light up along the water at dusk under snowy mountains, and a small foot ferry "
                       "crosses. #vancouver #skyline #pixelart"}
# the series' dusk and night pair, light on dark: a moonlit-blue clock and a blossom-pink date
TEXT = ('#DCEEFF', '#FFB9B4')

pk.register_ramps({
    # ---- the series' ramps, copied from the opener
    # dusk and night sky: night blue (0-2), violet (3-4), plum (5), rose (6-7), apricot (8), gold (9-10)
    'bc_dusk': pk.make_ramp(['#0E1638', '#1E2E66', '#464890', '#86589A', '#D4788C', '#FFB07A', '#FFE4AE']),
    # cedars and firs: blue shade (0-2), deep cedar green (3-5), lit needles (6-8), low sun on them (9-10)
    'bc_cedar': pk.make_ramp(['#0A1C36', '#0E3442', '#1A504A', '#387656', '#7CA462', '#E0D48C']),
    # slate mountains: near blue (0-3), middle slate (4-5), far lilac (6-8), rose haze or alpenglow (9-10)
    'bc_mount': pk.make_ramp(['#20304E', '#3A5274', '#627E9E', '#96A6C2', '#CCBED0', '#F8D6CA']),
    # granite and basalt: violet-black (0-2), slate grey (3-4), warm grey (5-6), grey-gold (7-8), sunlit (9-10)
    'bc_rock': pk.make_ramp(['#1C1A36', '#403C5A', '#6E6678', '#A2938E', '#D6C09C', '#FCE8BC']),
    # mist, spray, foam, snow: blue shade (0-2), silver (3-6), rose-white (7-8), warm white (9-10)
    'bc_mist': pk.make_ramp(['#4A5E82', '#7C92B0', '#AEBECE', '#D4DADE', '#F2E4DE', '#FFF6E6']),
    # weathered wood: drift logs, rails, bark: violet-brown (0-2), grey-brown (3-5), silver (6-8), bleached (9-10)
    'bc_wood': pk.make_ramp(['#221A32', '#48343E', '#7C5C54', '#AE8E78', '#DAC2A2', '#FAECD0']),
    # city windows, lamps, lanterns: plum (0-1), rust (2-4), amber (5-6), gold (7-8), cream (9-10)
    'bc_lamp': pk.make_ramp(['#3C1838', '#7C2C3A', '#C45432', '#F4923C', '#FFCA6A', '#FFF2C4']),
    # ---- this picture's own
    # glass that mirrors the evening sky: deep blue (0-2), teal blue (3-4), pale blue-green (5-7), the sky's shine (8-10)
    'bc_vancouver_glass': pk.make_ramp(['#1A2858', '#2A4A7C', '#42789C', '#6EAAB4', '#A6D4CC', '#E0F4E4']),
    # glass that faces the sunset: violet (0-2), rose (3-5), pink to peach (6-10)
    'bc_vancouver_glow': pk.make_ramp(['#4A3C78', '#845490', '#C66E98', '#F094A0', '#FFBEA8', '#FFE4C8']),
    # snow at dusk: blue shade (0-2), lilac (3-5), rose (6-7), the last light (8-10)
    'bc_vancouver_snow': pk.make_ramp(['#3C4C86', '#6470AC', '#9A90C6', '#D69CBC', '#FFB6B4', '#FFE2D0']),
    # the calm water: deep blue-violet (0-2), lilac blue (3-5), rose (6-8), pale rose (9-10)
    'bc_vancouver_water': pk.make_ramp(['#1C2A62', '#34488A', '#5A68AA', '#8C82BC', '#C898BE', '#F4BCC0']),
})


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


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name == 'bc_dusk' else 2))[on]


def person(im, rows, x, foot, ink):
    """Lay a hand-drawn figure on an image, its last row on row `foot`; returns its pixels."""
    mine = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                mine[q] = ink[ch]
                im[q[1], q[0]] = rgb(ink[ch])
    return mine

# ---- the mountains

def mountains(T, line, spurs, foot, snow, seed):
    """A snowy range at dusk. line: its skyline (column, row); spurs: ridges that fan from the summits, each a list of (column,
    row), lesser ones starting part-way down; foot: its last row; snow: rows below the crest to which the snow reaches, as
    points (column, rows). Snow left of a ridge faces the west and holds the light, right of it lies blue shade."""
    top = np.round(curve(line, XX) - 1.1 * (vn(XX, 0 * XX, 2.1, seed) - 0.5))
    on = (YY >= top) & (YY <= foot)
    best, side = np.full((N, N), 99.0), np.zeros((N, N))
    for i, pts in enumerate(spurs):
        ys = [q[1] for q in pts]
        sx = np.interp(YY, ys, [q[0] for q in pts]) + 1.3 * (vn(YY, 0 * YY + i, 2.7, seed + 5 + i) - 0.5)
        d = XX - np.round(sx)
        near = np.abs(d) + np.where(YY < ys[0], 40, 0) + np.where(YY > ys[-1] + 1, 40, 0)
        take = near < best
        best, side = np.where(take, near, best), np.where(take, d, side)
    lit = side <= 0
    deep = YY - top
    wood = np.where(lit, 3.1, 2.5) + 1.7 * np.clip((YY - top.min() - 12) / (foot - top.min() - 12), 0, 1) ** 1.5
    wood = wood + 0.5 * (vn(XX * 0.6 + 0.9 * YY * np.where(lit, 1, -1), YY * 0.6, 3.4, seed + 3) - 0.5)
    T.put(on, 'bc_mount', whole(np.clip(wood, 1.4, 5), 2))
    reach = np.interp(XX, *zip(*snow)) * np.where(lit, 1.0, 1.25) * (0.62 + 0.76 * vn(XX + 0.5 * YY, 0.35 * YY, 2.0, seed + 33))
    white = on & (deep <= reach)
    s = np.where(lit, 8.6 - 0.28 * best - 0.16 * deep, 3.4 - 0.12 * deep)
    T.put(white, 'bc_vancouver_snow', whole(np.clip(s + 0.7 * (vn(XX + YY, 1.4 * YY, 2.6, seed + 21) - 0.5), 1, 9.4)))


# ---- the towers

def tower(T, P, shore):
    """One glass tower, far to near in the order of the list. x: its first and last column; top: its first row; west and east:
    how many columns the pink side and the deep blue side take; tone: steps of light for the front; bands: what its front
    mirrors, as (row at the left edge, depth, slant in rows a column, steps); roof: 'flat', 'slant' (falls to the right),
    'left' (a setback on the left) or 'right'; step: how deep the setback is; haze: 0 near .. 1 far off."""
    x0, x1 = P['x']
    top, haze = P['top'], P.get('haze', 0.0)
    roof = P.get('roof', 'flat')
    head = np.full((N, N), float(top))
    if roof == 'slant':
        head = top + np.floor((XX - x0) * P.get('fall', 0.5))
    elif roof == 'left':
        head = np.where(XX < x0 + P.get('wide', 2), top + P['step'], top)
    elif roof == 'right':
        head = np.where(XX > x1 - P.get('wide', 2), top + P['step'], top)
    on = (XX >= x0) & (XX <= x1) & (YY >= head) & (YY <= shore)
    u, d = XX - x0, YY - head
    tall = max(1, shore - top)
    west, east = P.get('west', 1), P.get('east', 2)
    front = 7.0 + P.get('tone', 0.0) - 1.8 * (YY - top) / tall
    for row, deep, slant, up in P.get('bands', ()):
        r = row + np.floor(slant * u)
        front = front + up * ((YY >= r) & (YY < r + deep))
    front = front - 0.5 * ((P.get('floors', 0) > 0) & ((YY - top) % max(1, P.get('floors', 1)) == 0))
    T.put(on, 'bc_vancouver_glass', whole(np.clip(front * (1 - 0.35 * haze) + 3.2 * 0.35 * haze, 0, 9), 2))
    dark = on & (XX > x1 - east)
    T.put(dark, 'bc_vancouver_glass', whole(np.clip(1.6 + 0.8 * P.get('tone', 0.0) + 1.5 * haze + 0.6 * ((YY - top) / tall), 0, 4), 2))
    pink = on & (XX < x0 + west)
    T.put(pink, 'bc_vancouver_glow', whole(np.clip(7.4 - 3.6 * (YY - top) / tall - 1.8 * haze + P.get('warm', 0.0), 0, 9), 2))
    lip = on & (d < 1) & (XX <= x1 - east) & (haze < 0.5)
    T.put(lip & ~pink, 'bc_vancouver_glass', 7.6)


def grove(T, line, foot, seed):
    """The trees along the shore: round crowns and a few firs as one dark uneven mass. line: (column, rows high)."""
    high = np.interp(XX, *zip(*line)) + 1.6 * (vn(XX, 0 * XX, 2.3, seed) - 0.5)
    d = YY - np.round(foot - high)
    on = (d >= 0) & (YY <= foot)
    s = 3.0 - 0.8 * np.clip(d, 0, 2) + 1.6 * (vn(XX, YY, 1.7, seed + 1) - 0.4) + 0.8 * (d < 1)
    T.put(on, 'bc_cedar', whole(np.clip(s, 0.6, 5)))


# ---- the water

def mirror(im, hor, p, seed):
    """The calm water: everything above the shore turned over, a little longer than it is, each pair of rows slipped by a
    whole pixel, mixed into the water's own colours and more so toward us. One slow swell a loop moves the pairs."""
    out = np.zeros((N - hor, N, 3))
    for r in range(hor, N):
        d = r - hor
        pair = d // 2
        src = max(0, int(round(hor - 1 - d - 0.018 * d * d)))
        h = float(_hash(pair, 3, seed))
        slip = int(round((0.35 + 0.05 * pair) * 2 * (h - 0.5) + 0.75 * math.sin(2 * math.pi * (p / BEATS + 0.31 * pair)) * min(1, pair / 3)))
        row = np.roll(im[src], slip, axis=0)
        if slip > 0:
            row[:slip] = row[slip]
        elif slip < 0:
            row[slip:] = row[slip - 1]
        soft = (np.roll(row, 1, 0) + 4 * row + np.roll(row, -1, 0)) / 6
        soft[0], soft[-1] = row[0], row[-1]
        near = d / (N - hor)
        own = 4.9 - 3.4 * near
        mix = 0.18 + 0.10 * min(d, 3) / 3 + 0.32 * near
        out[d] = 0.9 * soft * (1 - mix) + colours('bc_vancouver_water', np.array(own)) * mix
    return out


def strands(im, hor, lights, level, p):
    """Window light on the water: one broken strand of short level dashes under each group. lights: (column, first row below
    the shore, dashes, width); level: how far that group is on, 0..1."""
    for (x, first, many, wide), a in zip(lights, level):
        if a <= 0:
            continue
        for n in range(many):
            h = float(_hash(x, n, 5))
            r = hor + first + 2 * n + (n > 2)
            slip = int(round(0.9 * (h - 0.5) * 2 + 0.6 * math.sin(2 * math.pi * (p / BEATS + 0.27 * n + 0.1 * x))))
            for i in range(wide if n % 3 != 2 else max(1, wide - 1)):
                q = x + slip + i
                if 0 <= q < N and r < N:
                    im[r, q] += (warmed(im[r, q], 6.8 - 0.35 * n, 3.6, a) - im[r, q]) * (0.86 - 0.09 * n)


# ---- the ferry: drawn by hand, sailing to the right, its nose round

# R cream roof, flat and overhanging, w cream posts and cabin, g lit windows, a b one passenger in the open stern, W the cream
# rail up to the raked bow, C coral hull, D its shade, k the dark waterline
FERRY = ['..RRRRRRRRRR..',
         '.a.wggwggwgw..',
         '.b.wggwggwgw..',
         '.b.wwwwwwwwwWW',
         'CCCCCCCCCCCCC.',
         'DDDDDDDDDDDD..',
         'kkkkkkkkkkk...']
FERRY_INK = dict(R='#FFF2DC', w='#EFD6C4', g='#FFC25E', a='#E8A07C', b='#2E6C9C', W='#FFE6CC', C='#F0705C', D='#B8445C', k='#2A2450')



def wake(im, x, foot, p, hor):
    """What the ferry leaves on the water: her colours turned over in two broken rows, a curl at the nose and two thin ripples
    that part behind her."""
    def on(q, r, name, step, a):
        if 0 <= q < N and hor <= r < N:
            c = colours(name, np.array(float(step)))
            im[r, q] += (c - im[r, q]) * a
    for q in range(0, 12):                               # her reflection
        on(x + q, foot + 1, 'bc_vancouver_glow', 4.4, 0.75)
        if (q + p // 2) % 5:
            on(x + q, foot + 2, 'bc_vancouver_glow', 7.6, 0.42)
        if 3 <= q <= 10 and (q + p // 2) % 4 > 1:
            on(x + q, foot + 3, 'bc_lamp', 6.4, 0.5)
    for q, r, a in ((12, 0, 0.8), (11, 0, 0.8), (13, 1, 0.55), (12, 1, 0.45)):
        on(x + q, foot + r, 'bc_mist', 7.6, a)
    for n in range(1, 15):                               # the two ripples
        a = 0.75 * (1 - n / 15)
        on(x - n, foot - (n > 5) - (n > 11), 'bc_mist', 7.0, a if n % 5 else 0)
        on(x - n, foot + 1 + (n > 7), 'bc_mist', 6.4, 0.8 * a if n % 6 else 0)


# small boats at their moorings, bows to the left: a low hull, its dark waterline, one cabin pixel, and on two of them a thin mast
BOAT_INK = dict(H='#E4D2D6', h='#A894BC', c='#C8B4CC', m='#8E86AC', k='#1C2248')


# ---- the plan, for the art version and the face

# the windows come in small groups: (tower, [(columns from its left edge, rows below its top)], 'on' always or (pose it starts to
# come on, pose it starts to go off)). The strand: (column, first row below the shore, dashes, width).
GROUPS_ART = [
    (4, [(7, 4), (7, 5), (8, 8)], 'on', (3, 4, 4, 2)), (4, [(4, 12), (5, 12), (5, 13)], (4, 25), (0, 5, 3, 1)),
    (5, [(5, 6), (5, 7), (6, 9)], 'on', (13, 5, 5, 2)), (5, [(3, 17), (4, 17), (2, 19)], (7, 23), (10, 4, 3, 1)),
    (6, [(2, 2), (3, 2), (5, 4)], 'on', (17, 3, 2, 2)), (7, [(5, 8), (6, 8), (5, 11)], 'on', (27, 5, 4, 2)), (7, [(3, 13), (3, 14), (4, 16)], (1, 22), (24, 4, 3, 1)),
    (8, [(5, 2), (6, 2), (3, 4)], (13, 26), (35, 4, 3, 2)), (9, [(6, 3), (7, 3), (7, 5), (8, 8)], 'on', (44, 4, 6, 2)), (9, [(6, 14), (7, 14), (6, 17)], (10, 24), (42, 5, 3, 1)),
    (10, [(1, 2), (3, 2)], 'on', (49, 3, 2, 1)), (11, [(4, 5), (5, 5), (5, 8)], 'on', (56, 4, 6, 2)), (11, [(3, 13), (4, 15), (4, 16), (4, 20)], (16, 27), (54, 5, 3, 1)),
    (12, [(2, 5), (3, 5)], 'on', (62, 5, 3, 2)), (12, [(1, 11), (2, 12)], (19, 25), (60, 4, 3, 1))]
GROUPS_FACE = [
    (4, [(4, 5), (5, 5), (5, 8)], 'on', (4, 3, 4, 2)), (4, [(3, 14), (3, 15), (5, 17)], (4, 25), (2, 4, 3, 1)), (3, [(3, 3), (4, 6)], (13, 26), (8, 3, 2, 1)),
    (5, [(4, 4), (5, 5)], 'on', (16, 3, 3, 2)), (7, [(6, 3), (7, 3), (6, 6)], 'on', (35, 3, 4, 2)), (7, [(3, 6), (4, 6)], (7, 23), (32, 3, 2, 1)),
    (6, [(2, 2)], (1, 22), (20, 4, 2, 1)), (8, [(4, 2), (4, 3)], (16, 24), (41, 3, 2, 1)), (9, [(3, 2), (4, 2), (5, 5)], 'on', (51, 3, 3, 1)),
    (10, [(4, 6), (4, 7), (4, 10)], 'on', (62, 3, 4, 2)), (10, [(2, 16), (3, 16)], (10, 27), (60, 4, 2, 1)), (11, [(4, 5), (3, 8)], 'on', (57, 3, 3, 1))]
PLAN = {
    True: dict(
        shore=42, sky=[(0, 1.4), (5, 2.4), (10, 3.6), (16, 5.0), (24, 6.0)],
        line=[(-1, 17), (4, 14), (9, 10), (13, 12), (17, 8.5), (22, 4.5), (26, 6.6), (31, 11.5), (36, 13.5), (41, 10.5), (46, 6.6), (50, 8.8), (55, 13),
              (60, 11), (65, 14)],
        spurs=[[(22, 4), (22.5, 10), (20, 20), (19, 34)], [(17, 8), (16, 14), (12, 24)], [(24, 8), (28, 15), (30, 28)], [(9, 10), (8, 16), (4, 28)],
               [(20, 12), (15, 22), (14, 34)], [(31, 12), (33, 18), (34, 30)], [(46, 6), (46, 13), (44, 24), (43, 34)], [(41, 10), (39, 17), (38, 30)],
               [(48, 10), (52, 17), (54, 30)], [(60, 11), (59, 18), (60, 30)], [(13, 13), (13, 18)], [(55, 13), (56, 24)]],
        snow=[(0, 5), (9, 7), (17, 8), (22, 13), (30, 7), (36, 5), (46, 12), (55, 5), (60, 7), (64, 5)],
        towers=[dict(x=(5, 9), top=29, west=1, east=1, haze=0.9), dict(x=(28, 32), top=27, west=1, east=1, haze=0.9, roof='slant'),
                dict(x=(45, 50), top=27, west=1, east=2, haze=0.9), dict(x=(57, 60), top=30, west=1, east=1, haze=0.9),
                dict(x=(-3, 5), top=24, west=4, east=2, tone=0.2, bands=[(31, 5, -0.6, -1.3)]),
                dict(x=(8, 14), top=16, west=1, east=2, roof='slant', fall=0.5, tone=0.5, bands=[(25, 5, -0.8, -1.5), (33, 3, -0.8, 1.2)]),
                dict(x=(15, 21), top=32, west=1, east=2, warm=-2.4, tone=-0.7, floors=2),
                dict(x=(22, 28), top=22, west=2, east=2, roof='right', step=4, wide=2, tone=0.3, bands=[(28, 5, -0.7, -1.3)]),
                dict(x=(31, 37), top=34, west=1, east=2, warm=-2, tone=0, floors=2),
                dict(x=(38, 46), top=19, west=1, east=3, roof='left', step=5, wide=3, tone=0.3, bands=[(27, 5, -0.8, -1.4), (35, 3, -0.8, 1.2)]),
                dict(x=(47, 51), top=33, west=0, east=2, tone=-0.8),
                dict(x=(52, 57), top=13, west=2, east=2, tone=0.4, bands=[(21, 6, -0.8, -1.3), (32, 4, -0.8, 1.0)]),
                dict(x=(60, 68), top=25, west=1, east=1, roof='slant', fall=0.34, tone=0.2, bands=[(34, 5, -0.6, -1.3)])],
        trees=[(0, 4), (6, 3), (12, 2.4), (18, 4.2), (25, 2.6), (30, 3.6), (37, 2.4), (44, 3.8), (50, 2.6), (57, 4.4), (64, 3)],
        boats=[(4, 6, 7), (15, 5, 0), (29, 6, 9), (49, 6, 0)],
        lamps=[(2, 41, (2, 2, 2, 1)), (25, 41, (25, 2, 3, 1)), (26, 41, None), (42, 40, (42, 2, 2, 1)), (59, 41, (59, 2, 3, 1))],
        ferry=(20, 56), groups=GROUPS_ART),
    False: dict(
        shore=49, sky=[(0, 1.8), (10, 2.4), (20, 3.2), (25, 3.6), (29, 4.6), (34, 5.8), (40, 6.4)],
        line=[(-1, 29), (4, 27), (9, 29.4), (14, 32.6), (19, 30.6), (24, 28.8), (28, 30.4), (33, 34), (38, 33), (43, 30.2), (47, 28.8), (51, 31), (56, 30),
              (60, 27), (65, 29)],
        spurs=[[(24, 28), (24, 33), (22, 42)], [(26, 31), (30, 40)], [(19, 31), (17, 40)], [(47, 28), (46, 34), (45, 42)], [(43, 31), (40, 40)],
               [(49, 31), (53, 40)], [(4, 27), (4, 34), (2, 42)], [(9, 30), (11, 40)], [(60, 27), (59, 34), (60, 42)], [(33, 34), (34, 42)], [(38, 33), (37, 42)]],
        snow=[(0, 6), (12, 4), (19, 5), (24, 8.5), (33, 4), (43, 6), (47, 8), (52, 4), (60, 7), (64, 5)],
        towers=[dict(x=(8, 13), top=40, west=1, east=1, haze=0.9), dict(x=(24, 28), top=42, west=1, east=1, haze=0.9), dict(x=(52, 56), top=41, west=1, east=1, haze=0.9),
                dict(x=(5, 9), top=32, west=1, east=2, warm=-1, tone=-0.4, bands=[(40, 4, -0.7, -1.2)]),
                dict(x=(-2, 4), top=18, west=3, east=2, roof='right', step=3, wide=2, tone=0.3, bands=[(26, 5, -0.7, -1.4), (38, 4, -0.7, 1.0)]),
                dict(x=(12, 17), top=36, west=1, east=2, roof='slant', fall=0.5, tone=0.4, bands=[(43, 4, -0.8, -1.3)]),
                dict(x=(18, 22), top=43, west=1, east=1, warm=-2, tone=-0.6),
                dict(x=(29, 36), top=35, west=1, east=2, roof='left', step=4, wide=3, tone=0.3, bands=[(42, 4, -0.7, -1.4)]),
                dict(x=(37, 42), top=42, west=0, east=2, tone=-0.4, floors=2),
                dict(x=(47, 52), top=39, west=1, east=2, tone=0.3),
                dict(x=(59, 66), top=15, west=1, east=4, roof='slant', fall=0.5, tone=0.4, bands=[(24, 5, -0.8, -1.4), (36, 4, -0.8, 1.1)]),
                dict(x=(54, 59), top=34, west=1, east=2, tone=0, roof='left', step=2, wide=2, bands=[(41, 4, -0.7, -1.2)])],
        trees=[(0, 3.6), (6, 2.6), (12, 2.4), (20, 3.6), (27, 2.4), (32, 3.2), (38, 2.4), (45, 3.8), (51, 2.6), (58, 4), (64, 3)],
        boats=[(9, 6, 6), (25, 6, 8), (45, 5, 0)],
        lamps=[(5, 48, (5, 2, 2, 1)), (20, 48, (20, 2, 3, 1)), (21, 48, None), (36, 47, (36, 2, 2, 1)), (55, 48, (55, 2, 3, 1))],
        ferry=(20, 60), groups=GROUPS_FACE),
}

_STILL = {}


def still(art):
    """Everything that never changes, above the water."""
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        T.put(YY < N, 'bc_dusk', whole(np.interp(YY, *zip(*P['sky'])), 4))
        mountains(T, P['line'], P['spurs'], P['shore'], P['snow'], 4)
        for t in P['towers']:
            tower(T, t, P['shore'])
        if P['trees']:
            grove(T, P['trees'], P['shore'], 12)
        _STILL[art] = T
    return _STILL[art]


def level_at(when, p):
    """How far a group of windows is on at pose p: it comes on, and goes off, over five poses, more than a second."""
    if when == 'on':
        return 1.0
    on, off = when
    return round(5 * float(min(np.clip((p - on) / 5, 0, 1), np.clip((off + 5 - p) / 5, 0, 1)))) / 5


def warmed(ground, step, rose, a):
    """A window's colour part-way from its glass (or the water) to full light: through rose, never through olive."""
    mid, full = colours('bc_vancouver_glow', np.array(rose)), colours('bc_lamp', np.array(step))
    return ground + (mid - ground) * 2 * a if a < 0.5 else mid + (full - mid) * (2 * a - 1)


def frame_at(p, art):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    still(art).lay(im)
    shore = P['shore']
    for x, long, high in P['boats']:
        for j in range(high):
            im[shore - 1 - j, x + 1] = rgb(BOAT_INK['m'])
        for i in range(long):
            im[shore, x + i] = rgb(BOAT_INK['H' if i < long - 1 else 'h'])
        im[shore - 1, x + 3] = rgb(BOAT_INK['c'])
    levels, light = [], [g[3] for g in P['groups']]
    for x, y, below in P['lamps']:                       # lamps on the shore path, always lit
        im[y, x] = colours('bc_lamp', np.array(7.4))
        if below:
            light.append(below)
    for t, cells, when, _ in P['groups']:
        a = level_at(when, p)
        levels.append(a)
        T = P['towers'][t]
        for dx, dy, *s in cells:
            x, y = T['x'][0] + dx, T['top'] + dy
            if 0 <= x < N:
                im[y, x] = warmed(im[y, x], s[0] if s else 7.8, 4.6, a)
    dry = im.copy()
    still(art).lay(dry)                                  # the strands stand for the windows in the water
    hor = shore + 1
    im[hor:] = mirror(dry, hor, p, 8)
    strands(im, hor, light, levels + [0.8] * (len(light) - len(levels)), p)
    for x, long, _ in P['boats']:
        for i in range(1, long):
            im[hor, x + i] = rgb(BOAT_INK['k'])
    fx, foot = P['ferry']
    for lap in (-N, 0, N):                               # the ferry, and her sister one panel's width behind
        x = fx + 2 * p + lap
        if x <= -20 or x >= N + 12:
            continue
        wake(im, x, foot, p, hor)
        person(im, FERRY, x, foot, FERRY_INK)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'vancouver')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('bc_dusk', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {c for ink in (FERRY_INK, BOAT_INK) for c in ink.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
