"""black-mesa-stars: the Milky Way over Black Mesa, for the Oklahoma series.

The picture. A clear night at the far end of the Oklahoma panhandle. The mesa is one long black table, its top dead level from the panel's left edge until it steps down at the right, with a
thin cap of dark basalt over long slopes. Behind it the Milky Way climbs at a shallow slant right across the sky: a broad river of lilac, rose and pale gold, split by dark lanes. Past the end
of the mesa a last band of rose and old gold lies on the horizon, and a ranch windbreak, five trees bent by the wind, stands dark against it. On the open grass near us one small tent glows amber
from inside, and one person sits beside it, looking up.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A meteor draws a short slow line low in the sky past the end of the mesa, and its trail fades; the person lifts an arm
to point and lowers it. Then someone inside the tent carries the lamp to the back and to the front again, so the glow moves along the cloth and over the grass. A kangaroo rat hops into the
light, stops and hops away. Three stars swell and fade, one after another.

The face. The river of light passes below the date and up the right-hand side; plain night sky lies behind the clock and the date.

For copying: galaxy (the river in flat planes, from a spine, hand-laid clouds and lanes), mesa (a level table with a cap), TREES, TENT, SITTER, RAT, meteor.
Tones and the small helpers come from tallgrass_bison.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'black-mesa-stars'
FRAMES, SPEED = 48, 200
META = {"title": "Black Mesa", "category": "nature",
        "description": "The Milky Way climbs over the long flat top of Black Mesa in Oklahoma, one small tent glowing on the grass, a slow meteor. "
                       "#oklahoma #milkyway #pixelart"}
# the series' dusk and night pair, light on dark: an ice-blue clock and a wild-rose date
TEXT = ('#D4ECFF', '#FFBCCE')

# The first three ramps are the series' own (tallgrass_bison.py); the ok_mesa_ ones are this picture's.
pk.register_ramps({
    # dusk and night sky: night blue (0-2), slate indigo (3-4), violet (5-6), rose (7), peach ember (8-10)
    'ok_dusk': pk.make_ramp(['#0B1030', '#19244E', '#33407A', '#625896', '#A66C98', '#E6947A', '#FFCE8C']),
    # lamps, floodlights, lit windows: plum (0-1), rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'ok_lamp': pk.make_ramp(['#2C1842', '#6C2E4E', '#B8543E', '#F0923A', '#FFCE64', '#FFF6CC']),
    # ground and grass under a lamp at night: blue dark (0-2), dusky olive (3-4), old gold (5-7), warm light (8-10)
    'ok_lamplit': pk.make_ramp(['#101E40', '#263C50', '#5A5A46', '#A27E42', '#E6B25C', '#FFEAB0']),
    # the Milky Way: violet (0-2), lilac (3-4), rose (5-6), pale gold (7-8), cream (9-10)
    'ok_mesa_way': pk.make_ramp(['#4A4A8C', '#6C5EA4', '#9C7EBC', '#D09CBE', '#F4C8B0', '#FFF0CC']),
    # sandy fur in lamplight: brown (0-4), tan (5-7), cream (8-10)
    'ok_mesa_fur': pk.make_ramp(['#3A2438', '#70484A', '#B07C58', '#E8BC88', '#FFEED0']),
    # black basalt and the slopes below it by starlight: near black (0-2), ink violet (3-5), slate violet (6-8), lilac (9-10)
    'ok_mesa_rock': pk.make_ramp(['#080A20', '#10122E', '#1C2044', '#2E3060', '#4C4A80', '#7E70A0']),
})
FINE = ('ok_dusk',)                   # laid in quarter steps; the others in half steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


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
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


# ---- the sky

def galaxy(P):
    """How bright the Milky Way is, 0 .. 1: its spine is a straight slanting line; unlike clouds of light and dark lanes are laid on it by hand in (columns along it, rows off it). The grain
    runs along the river, so its edges are torn lengthways and never puff out like smoke."""
    (x0, y0), (x1, y1) = P['spine']
    long = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / long, (y1 - y0) / long
    s = (XX - x0) * ux + (YY - y0) * uy
    d = -(XX - x0) * uy + (YY - y0) * ux                    # plus below the spine
    d = d + 2.6 * (vn(s, d, 9.0, 1) - 0.5)
    grain = 0.6 * vn(s / 2.6, d, 2.2, 5) + 0.4 * vn(s / 1.8, d, 1.2, 6) - 0.5
    w = P['half'] * (1 + 0.16 * np.sin(s / 9.0 + 0.6))
    v = 0.46 * np.exp(-1.0 * (np.abs(d) / w) ** 2.2)
    for a, b, rs, rd, up in P['clouds']:
        v = v + up * np.exp(-(((s - a) / rs) ** 2 + ((d - b) / rd) ** 2))
    v = v * (1 + 0.75 * grain)
    for path, up in P['lanes']:
        at = np.interp(s, [q[0] for q in path], [q[1] for q in path]) + 2.2 * (vn(s, 0 * s, 4.0, 8) - 0.5)
        wide = np.interp(s, [q[0] for q in path], [q[2] for q in path]) * (1 + 0.9 * grain)
        v = v - up * np.exp(-(np.abs(d - at) / np.maximum(0.2, wide)) ** 2.4) * (wide > 0.2)
    return np.clip(v, 0, 1)


def planes(g, levels):
    """The field cut into flat planes; a pixel that stands alone takes the middle value of its neighbours."""
    q = np.round(g * levels)
    p = np.pad(q, 1, mode='edge')
    near = np.stack([p[1 + a:N + 1 + a, 1 + b:N + 1 + b] for a in (-1, 0, 1) for b in (-1, 0, 1)])
    same = (near == q).sum(0)
    return np.where(same < 3, np.median(near, 0), q) / levels


STAR = {'a': ('#FFF8E4', 0.96), 'b': ('#D8E6FF', 0.80), 'c': ('#F4CFE0', 0.62), 'd': ('#C4C8F4', 0.46)}


def sky(art):
    P = PLAN[art]
    s = np.interp(YY, *zip(*P['sky']))
    x, y, rx, ry, up = P['glow']
    s = s + up * np.exp(-((XX - x) / rx) ** 2 - ((YY - y) / ry) ** 2)
    g = galaxy(P)
    if not art:                                             # plain sky for the clock and the date: the river's upper edge is one ragged slant that clears the date's last corner
        g = g * ease((YY - 25.2 + np.where(XX > 46, 0.6, 0.16) * (XX - 46) - 2.4 * vn(XX, YY, 3.0, 17)) / 4.5)
    g = planes(g, 14)
    im = colours('ok_dusk', whole(np.clip(s + np.clip(g, 0, 0.3) / 0.3 * np.clip(5.0 - s, 0, 1.9), 0, 9.6), 4))
    core = g > 0.30
    im[core] = colours('ok_mesa_way', whole(np.clip(1.0 + 12.0 * (g - 0.30), 0, 9.6), 2))[core]
    for row in P['stars']:
        for x, y in row[1:]:
            c, a = STAR[row[0]]
            im[y, x] += (np.array(rgb(c), float) - im[y, x]) * a
    return im


# ---- the land

def mesa(T, P):
    """The level table: a cap of black basalt along its whole edge, and paler slopes of fallen rock below it that flare out at its end, cut by a few unlike gullies and dotted with junipers."""
    M = P['mesa']
    top, foot = M['top'], M['foot']
    for line, step in M['far']:
        T.put((YY >= np.round(np.interp(XX, *zip(*line), left=99, right=99))) & (YY <= foot), 'ok_mesa_rock', step)
    edge = np.round(np.interp(XX, *zip(*M['line'])))
    u = np.clip((YY - top - M['cap']) / (foot - top - M['cap']), 0, 1)
    s = 3.4 + 2.4 * u + 1.2 * (vn(XX - 0.5 * YY, YY * 0.5, 5.0, 4) - 0.5)
    for a, b, wide, down in M['gullies']:                   # each runs from a column under the cap to another at the foot; its sunless side is dark, the spur beside it paler
        v = np.clip((YY - top - down) / (foot - top - down), 0, 1)
        off, on = XX - a - (b - a) * v, YY >= top + down
        half = wide * (0.5 + 0.9 * v)
        s = np.where(on & (np.abs(off) < half), s - 1.6, np.where(on & (off >= half) & (off < half + 1.6 + v), s + 0.8, s))
    cap = YY - top < M['cap'] + (vn(XX, 0 * XX, 2.6, 12) > 0.62) + (vn(XX, 0 * XX, 3.4, 13) > 0.7)
    cap = np.where(XX > M['step'], (YY - edge < 2) & (XX <= M['end']), cap)
    s = np.where(cap, 0.3, s)
    T.put((YY >= edge) & (YY <= foot), 'ok_mesa_rock', whole(np.clip(s, 0, 9)))
    for x, y in M['junipers']:
        T.dot(x, y, 'ok_mesa_rock', 1)
        T.dot(x + 1, y, 'ok_mesa_rock', 2)


# the trees of the windbreak, by hand: every crown streams out to the left, its windward side cut sheer, over a trunk that leans the same way. k black, m ink violet
TREES = {'tall': ['..kkk....',
                  '.kkmkkk..',
                  'kkkkkmkk.',
                  '..kkkkkk.',
                  '.kkmkkkkk',
                  'kkkkkkkk.',
                  '...kkkkk.',
                  '.....kk..',
                  '......k..',
                  '......k..',
                  '.......k.',
                  '.......k.'],
         'mid': ['..kkk..',
                 'kkkmkk.',
                 '.kkkkkk',
                 'kkmkkk.',
                 '..kkkk.',
                 '....k..',
                 '....k..',
                 '.....k.',
                 '.....k.'],
         'low': ['.kkk..',
                 'kkmkk.',
                 '.kkkkk',
                 '..kkk.',
                 '...k..',
                 '...k..',
                 '....k.']}
TREE_INK = {'k': ('ok_mesa_rock', 0), 'm': ('ok_mesa_rock', 2.5)}


def grass(T, P):
    """Open grassland by starlight in broad calm bands, paler far off, with a few loose groups of tufts near us."""
    line = np.round(curve(P['plain'], XX))
    d = YY - line
    s = np.interp(d, [0, 2, 5, 9, 14], [3.0, 2.5, 2.1, 1.7, 1.2]) + 0.9 * (vn(XX * 0.30, YY, 2.2, 3) - 0.5)
    T.put(d >= 0, 'ok_lamplit', whole(s, 2))
    for x, foot, tall in P['tufts']:                        # each a fan of three unlike blades bowed one way
        for i, (a, h) in enumerate(((0, 0.7), (1, 1.0), (2, 0.6))):
            for j in range(max(1, int(round(tall * h)))):
                T.dot(x + a + (0.5 * i * j / tall), foot - j, 'ok_lamplit', 2.0 + 0.5 * j + 0.3 * i)
        T.dot(x, foot + 1, 'ok_lamplit', 0.8)
        T.dot(x + 1, foot + 1, 'ok_lamplit', 0.8)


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


# ---- the camp. The letters j .. s are steps 0 .. 9 of ok_lamp

# a low ridge tent seen from its front corner: its long side on the left, the open front on the right; its ridge is a level line, so it is no pyramid
TENT = ['...ooooooo....',
        '..nooppoomrq..',
        '..oopppoomrq..',
        '..opppoomrrrq.',
        '.ooppppomrsrq.',
        '.oppppomrssrq.',
        'nooppoomsssrrq',
        'kkkkkkkkkkkkkk']
# one person of today sitting on the grass, leaning back on a hand, face to the sky on the right: h hair, s skin, c coat, l its lit edge toward the tent, t trousers, b boots
SITTER = {'rest': ['.hhs...',
                   '.hss...',
                   '.lcc...',
                   'lccc...',
                   'l.cc.t.',
                   's.cttt.',
                   '..ttt.b'],
          'lift': ['.hhs...',
                   '.hss.s.',
                   '.lccc..',
                   'lccc...',
                   'l.cc.t.',
                   's.cttt.',
                   '..ttt.b'],
          'point': ['.hhs..s',
                    '.hss.c.',
                    '.lccc..',
                    'lccc...',
                    'l.cc.t.',
                    's.cttt.',
                    '..ttt.b']}
SITTER_INK = dict(h='#3C2430', s='#F0B48C', c='#3E7C98', l='#F0B878', t='#4A5290', b='#241C3C')
# a kangaroo rat facing right: a big round head, long hind feet, a tail longer than its body with a dark tuft
RAT = {'sit': ['....n...', '...ppqq.', '...pqmqr', 'jnnppqr.', '...on.q.'],
       'hop': ['....n...', 'jn.ppqq.', '..npqmqr', '...ppqr.', '..n..q..']}
RAT_INK = {'j': ('ok_mesa_rock', 1), 'm': ('ok_mesa_fur', 0.5), 'n': ('ok_mesa_fur', 3.5), 'o': ('ok_mesa_fur', 4.5), 'p': ('ok_mesa_fur', 5.5), 'q': ('ok_mesa_fur', 7), 'r': ('ok_mesa_fur', 9)}
# how far it has come at each pose, its drawing, and whether it faces back
RAT_WAY = {16: (4, 'hop', 0), 17: (7, 'sit', 0), 18: (10, 'hop', 0), 19: (12, 'sit', 0), 20: (12, 'sit', 0), 21: (12, 'sit', 0), 22: (12, 'sit', 0), 23: (12, 'sit', 0), 24: (11, 'sit', 1), 25: (8, 'hop', 1),
           26: (5, 'sit', 1)}


def lamp_at(p):
    """Where the lamp stands inside the tent at pose p: 0 by the door, 1 at the back."""
    return float(ease((p - 14) / 4) - ease((p - 25) / 4))


def glow_steps(P, p, foot):
    """The steps the tent's light adds to the grass: one soft pool, its middle moving with the lamp."""
    x, w = P['tent'][0], len(TENT[0])
    cx = x + w * (0.66 - 0.30 * lamp_at(p))
    r = np.hypot((XX - cx) / (1.45 * w), (YY - foot - 0.5) / (0.52 * w))
    return whole(4.8 * (1 - ease(r)) ** 1.1, 2)


def lay_tent(T, P, p):
    x, foot = P['tent']
    rows = TENT
    w, h = len(rows[0]), len(rows)
    cx = w * (0.66 - 0.42 * lamp_at(p))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            s = 'jklmnopqrs'.index(ch)
            if ch not in 'kj':
                s += 1.7 * math.exp(-((i - cx) / (0.30 * w)) ** 2 - ((j - 0.62 * h) / (0.5 * h)) ** 2) - 0.6
            T.dot(x + i, foot - h + 1 + j, 'ok_lamp', whole(s, 2))


def figure(im, rows, x, foot, ink, flip=False):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


# ---- what happens

def meteor(im, P, p):
    """A slow streak, one pixel to a column: its head moves along a short line, and each place it has passed fades over five poses."""
    (x0, y0), (x1, y1), at, n = P['meteor']
    for x in range(x0, x1 + 1):
        u = (x - x0) / (x1 - x0)
        age = p - at - u * n
        if 0 <= age < 6:
            y = int(math.floor(y0 + (y1 - y0) * u + 0.5))
            a = (1 - age / 6) * min(1, 0.4 + 2.0 * u) * min(1, 0.45 + 3 * (1 - u))
            im[y, x] += (np.array(rgb('#FFF6DC' if age < 1.5 else '#D8E0FF'), float) - im[y, x]) * round(a * 6) / 6


PLAN = {
    True: dict(
        sky=[(0, 1.75), (10, 2.25), (20, 3.0), (30, 4.0), (38, 5.2), (46, 6.8)], glow=(58, 49, 26, 8, 2.2),
        spine=((-4, 40), (68, 4)), half=10.5,
        clouds=[(6, 1, 9, 5, .26), (20, -2, 7, 4, .30), (30, 2, 9, 5, .42), (43, -3, 8, 4, .36), (54, 2.5, 8, 4.5, .34), (68, -1, 10, 5, .30)],
        lanes=[([(0, 2, 0), (12, 1.0, 1.0), (24, 0.5, 1.6), (34, -1.5, 1.2), (46, 0.6, 2.0), (58, -0.4, 1.3), (70, 1.5, 1.8), (84, 1, 1)], .46),
               ([(22, 0, 0), (26, 3, 1.0), (32, 5.4, 1.2), (38, 7, 0)], .34), ([(44, 0, 0), (48, -4, .9), (55, -6, 1.1), (60, -8, 0)], .34)],
        stars=[('a', (9, 5), (27, 11), (4, 18), (22, 31), (41, 21), (57, 14), (58, 23)), ('b', (17, 2), (33, 3), (13, 13), (60, 35), (40, 34), (2, 9), (8, 29), (19, 23), (31, 28), (39, 13), (50, 8), (58, 1)),
               ('c', (22, 7), (6, 25), (37, 8), (61, 28), (48, 37), (5, 33), (14, 27), (17, 33), (24, 21), (34, 15), (36, 25), (44, 11), (47, 22), (52, 19), (61, 17), (54, 4)),
               ('d', (12, 8), (30, 7), (20, 17), (1, 3), (44, 2), (36, 37), (52, 25), (8, 13), (62, 10), (27, 35), (11, 22))],
        mesa=dict(top=38, foot=52, cap=3, step=37, end=42, line=[(-1, 38), (37, 38), (38, 41), (42, 41), (43, 43), (45, 46), (48, 49), (53, 51), (64, 52)], far=[([(45, 51), (50, 50), (64, 50)], 5.5)],
                  gullies=[(5, 0, 1.0, 4), (15, 10, 1.5, 5), (31, 29, 1.4, 5)], junipers=[(2, 48), (36, 47)]),
        trees=[('low', 47, 51), ('tall', 60, 51), ('mid', 52, 51), ('low', 57, 51)],
        tufts=[(2, 62, 3), (6, 59, 2), (40, 62, 3), (44, 58, 2), (51, 61, 3), (57, 57, 2), (59, 63, 3), (47, 55, 1), (10, 55, 1)],
        plain=[(0, 51), (20, 51.4), (40, 51), (64, 51)], tent=(12, 57), sitter=(31, 58), rat=(-9, 62), meteor=((42, 25), (55, 33), 3, 7), wax=[(1, 3, 2), (61, 28, 13), (30, 7, 23)]),
    False: dict(
        sky=[(0, 1.75), (10, 2.25), (20, 3.0), (30, 4.0), (40, 5.2), (48, 6.8)], glow=(58, 51, 26, 8, 2.2),
        spine=((-4, 47.5), (68, 22)), half=9.0,
        clouds=[(8, -1, 9, 3.0, .30), (20, -2.4, 7, 2.0, .30), (32, 1.6, 8, 2.6, .42), (41, -3.0, 7, 2.0, .34), (51, 2.6, 8, 2.6, .40), (60, -2.6, 9, 2.6, .42), (73, 1.6, 8, 2.6, .34)],
        lanes=[([(0, 1, 0), (12, 1.6, .8), (24, 0.2, 1.1), (36, -0.8, 1.0), (46, -0.4, 1.2), (57, 1.0, 1.1), (68, 0.2, 1.2), (84, 1, 1)], .42),
               ([(30, 4, 0), (38, 4.6, .8), (46, 5.2, .9), (54, 7, 0)], .28)],
        stars=[('a', (6, 6), (55, 5), (22, 38), (53, 24), (2, 30)), ('b', (12, 14), (60, 11), (3, 18), (52, 1), (14, 35), (36, 33), (57, 18), (49, 13), (59, 28), (30, 39)),
               ('c', (9, 24), (20, 1), (62, 3), (27, 31), (44, 29), (8, 38), (62, 24), (40, 37), (54, 30), (20, 39), (50, 8), (46, 38)), ('d', (2, 2), (36, 2), (8, 11), (58, 32), (33, 40), (14, 4), (63, 15), (4, 25), (44, 1))],
        mesa=dict(top=42, foot=54, cap=3, step=37, end=42, line=[(-1, 42), (37, 42), (38, 45), (42, 45), (43, 47), (45, 49), (48, 52), (53, 53), (64, 54)], far=[([(45, 53), (50, 52), (64, 52)], 5.5)],
                  gullies=[(5, 0, 1.0, 4), (15, 10, 1.5, 5), (31, 29, 1.4, 5)], junipers=[(2, 51), (35, 50)]),
        trees=[('low', 47, 53), ('tall', 60, 53), ('mid', 52, 53), ('low', 57, 53)],
        tufts=[(1, 62, 3), (40, 62, 3), (44, 59, 2), (51, 62, 3), (57, 58, 2), (59, 63, 3), (47, 56, 1)],
        plain=[(0, 53), (20, 53.4), (40, 53), (64, 53)], tent=(12, 60), sitter=(30, 61), rat=(-9, 63), meteor=((49, 35), (59, 40), 3, 7), wax=[(2, 2, 2), (58, 32, 13), (4, 25, 23)]),
}
_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    S = sky(art)
    L, G = Tones(), Tones()
    mesa(L, P)
    for kind, x, foot in P['trees']:
        L.sprite(TREES[kind], x, foot, TREE_INK)
    grass(G, P)
    _STILL[art] = S, L, G
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    S, L, G = still(art)
    im = S.copy()
    meteor(im, P, p)
    for x, y, at in P['wax']:                               # a star that swells and fades once a loop
        u = ((p - at + BEATS / 2) % BEATS) - BEATS / 2
        a = math.cos(min(1, abs(u) / 6.0) * math.pi / 2) ** 2
        im[y, x] = S[y, x] + (np.array(rgb('#FFFCF0'), float) - S[y, x]) * round(0.9 * a * 6) / 6
    L.lay(im)
    G.lay(im, glow_steps(P, p, P['tent'][1]))
    T = Tones()
    lay_tent(T, P, p)
    T.lay(im)
    pose = 'rest' if p < 6 or p > 13 else 'lift' if p in (6, 13) else 'point'
    figure(im, SITTER[pose], *P['sitter'], SITTER_INK)
    if p in RAT_WAY:
        go, kind, back = RAT_WAY[p]
        R = Tones()
        R.sprite(RAT[kind], P['rat'][0] + go, P['rat'][1], RAT_INK, flip=bool(back))
        R.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'starlight')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('ok_dusk', s)) for y, s in PLAN[False]['sky'] if y <= 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
