"""The Delta: the Mackenzie delta from the air at sunset, all its lakes and looping channels gold. Northwest Territories series.

The picture: we look out from high above dead-flat land to a real horizon, the sun touching it on the left under a violet to peach sky. One wide channel swings across the view in great loops and narrows away from us, two narrower ones leave it, and lakes of unlike shape and size lie between them, crowding into slivers of light far off. The water mirrors the sky: cream and gold toward the sun, then orange, copper and rose away from it. The land is dark spruce and willow with rust patches; the tall spruces on the levees draw a darker line round every shore.

The plane: a small white float plane with a teal body banks below us, flying right. Its soft shadow slides over land and water beside it. A shadow alone is lost on land this dark and breaks up at every shore, so the plane itself is shown; its wing lies on one slant, with the tail above it on one side and nose and floats below it on the other, and never makes a cross.

Scale: the plane is about 0.8 m to the pixel, a wing of 14 m; the geese are nearer to us, a bird of 4 px. The land is laid out in units of our own height, one set of shores for both versions; the face looks at it through a wider lens.

The story, one a loop: a V of geese flies steadily to the left against the sky, one arm longer than the other, their wing beats running back along both arms; the plane crosses the other way on its own slant; each is wholly gone before it comes in again; the brightest light goes from lake to lake along one path, as if our own eye moved.

The face: plain violet sky for the clock and date, the geese in the bright band below them, the delta from row 37. Nothing moves at columns 10 to 54 above row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mackenzie-delta-flight'
FRAMES, SPEED = 48, 200
META = {"title": "The Delta", "category": "nature",
        "description": "Thousands of lakes and looping channels of the Mackenzie Delta shine gold at sunset, seen from the air, as a float plane and a V of geese go by. #mackenziedelta #northwestterritories #pixelart"}
# the series' light pair, for dusk: a clock in green-white and a date in birch gold
TEXT_LIGHT = ('#F4FFEE', '#FFD98A')

# The series' ramps used here, as the opener set them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'nt_dusk': pk.make_ramp(['#1C2260', '#473F92', '#8260B2', '#CC84B0', '#FFAE92', '#FFE2AC']),
    'nt_channel': pk.make_ramp(['#26285E', '#6C4278', '#C4686C', '#F8A24C', '#FFD670', '#FFF6CA']),
    'nt_goose': pk.make_ramp(['#06081E', '#1A203E', '#464E6C', '#8C92A4', '#D4D4D4', '#FFFCF0']),
    'nt_teal_paint': pk.make_ramp(['#162452', '#17566E', '#22948E', '#5CC6A8', '#B8E6B0', '#FAFAD0']),
    'nt_white': pk.make_ramp(['#4660A2', '#849CCC', '#C0CCE2', '#EEE8E2', '#FFF6E2', '#FFFFF8']),
    # spruce and willow flats in the last light: plum ink (0-1), plum green (2-3), spruce (4-5), olive (6-7), gold green (8-10)
    'nt_delta_spruce': pk.make_ramp(['#1A1638', '#272846', '#2E4448', '#56603E', '#9C8C44', '#E4C468']),
    # willow and birch turned: wine plum (0-1), russet plum (2-3), rust (4-5), amber (6-7), gold (8-10)
    'nt_delta_willow': pk.make_ramp(['#2A1A40', '#502A46', '#8A4240', '#C06C3C', '#EAA44C', '#FFDC84']),
    # the same land far off in the haze: plum (0-2), mauve (3-5), rose (6-7), apricot (8-10)
    'nt_delta_far': pk.make_ramp(['#33274E', '#54395E', '#86506C', '#BE7470', '#EEA272', '#FFCF86']),
})
FINE = ('nt_dusk',)          # ramps laid in quarter steps; the others in half steps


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


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# ---- the land from the air

F, TOP, MID = 42.0, 17, 31.5          # the art's camera: columns across for one unit of depth (our height is the unit), the horizon's row, the middle column
SUB = 6                               # rays a pixel, each way
# The delta, laid by hand as (column, row) of the art's picture and carried to the flat ground, so that the face looks at the same land from a little further off.
# Channels: the middle line, and the half width on the ground at each corner.
CHANNELS = [
    ([(8, 76), (22, 63), (42, 56.5), (57, 49), (54, 41.5), (38, 38), (20, 36.5), (12, 32.5), (22, 28.8), (41, 27.6), (50, 25), (40, 22.8), (26, 21.4), (24, 19.8), (34, 18.6)],
     [.12, .12, .12, .125, .12, .12, .12, .125, .12, .13, .14, .15, .16, .2, .3]),
    ([(19, 36.5), (10, 38.5), (3, 43), (-8, 44.5), (-16, 48)], [.05, .055, .055, .06, .06]),
    ([(56, 47), (63, 43.5), (72, 44), (84, 41)], [.05, .055, .055, .05]),
    ([(74, 36), (64, 34.6), (54, 34.8), (51, 33), (58, 31.2), (66, 30.4), (74, 28.6)], [.05, .055, .055, .06, .065, .07, .08]),
]
# Lakes: (column, row, half length, half width, turn in degrees, bend, shape).
LAKES = [
    (4, 54.5, .19, .10, 24, 0, 1.0), (32, 47.6, .17, .08, -14, .2, 4.3), (20, 45.8, .11, .085, 50, 0, 3.4), (60, 61.5, .15, .05, -18, 0, 3.9), (43, 44.2, .13, .06, 14, 0, 4.4), (13, 48.6, .07, .05, 20, 0, 2.6),
    (6, 63, .10, .05, 10, 0, 0.4), (41, 49, .05, .035, 30, 0, 1.4),
    (30, 32.6, .24, .10, -10, 0, 3.8), (39, 34.6, .08, .06, 0, 0, 2.2), (24, 33.2, .08, .06, 0, 0, 1.2), (2, 35, .19, .10, 15, 0, 4.8), (4, 29.6, .24, .13, 0, 0, 2.9), (12, 41.5, .08, .05, 0, 0, 3.0),
    (33, 41, .10, .05, -20, 0, 0.9), (59, 33, .10, .05, 10, 0, 3.6), (43, 30.6, .20, .10, 0, 0, 5.2), (15, 45, .04, .04, 0, 0, 0.2),
    (-5, 39, .12, .08, 0, 0, 1.9), (70, 37, .16, .09, -20, 0, 0.3), (71, 52, .12, .08, 10, 0, 2.4), (-9, 52, .10, .07, 10, 0, 3.8), (-8, 31, .2, .1, 0, 0, 5.5), (74, 34, .2, .1, 0, 0, 1.1),
    (32, 25.2, .42, .15, 0, 0, 2.0), (16, 25.4, .34, .14, 0, 0, 4.0), (60, 28.4, .28, .12, 0, 0, 0.9), (58, 23.4, .40, .18, 0, 0, 0.9), (5, 25.4, .30, .14, 0, 0, 0.7), (-6, 26, .4, .14, 0, 0, 1.3), (72, 25, .5, .18, 0, 0, 2.7),
    (12, 22.9, .5, .2, 0, 0, 3.3), (-2, 22.6, .5, .2, 0, 0, 5.0), (64, 25.8, .3, .13, 0, 0, 4.4), (48, 21.2, .5, .2, 0, 0, 1.6), (64, 21.2, .6, .2, 0, 0, 2.1), (33, 23.4, .3, .1, 0, 0, 2.1),
]
# Wooded islands in the great channel: the same numbers.
ISLANDS = [(25, 61.2, .13, .022, 20, 0, 1.0), (54.6, 45, .05, .02, 70, 0, 2.0)]
# The furthest lakes, slivers of light laid by hand for each version: (rows below the horizon, first column, last column).
SLIVERS = {
    True: [(2, 3, 11), (2, 22, 27), (2, 41, 52), (2, 59, 63), (3, 15, 24), (3, 33, 37), (3, 54, 59), (4, 0, 5), (4, 28, 34), (4, 44, 50), (5, 9, 17), (5, 37, 41), (5, 56, 63), (6, 20, 25), (6, 47, 53), (7, 3, 8), (7, 30, 35), (7, 58, 61),
           (8, 12, 18), (8, 41, 46), (9, 0, 3), (9, 54, 60)],
    False: [(2, 2, 10), (2, 20, 26), (2, 38, 48), (2, 57, 62), (3, 13, 17), (3, 30, 35), (3, 51, 55), (4, 0, 6), (4, 22, 27), (4, 34, 39), (4, 59, 63), (5, 11, 16), (5, 43, 49), (5, 54, 58), (6, 2, 6), (6, 46, 50), (7, 17, 20), (7, 58, 62)],
}

# The float plane, flying to the right and a little toward us, its far wing up: the wing lies on a slant and the body shows in front of it and behind it. One pixel is about 0.8 m: a wing of 14 m, a body of 9 m.
PLANE = {
    'level': [
        '.t...............',
        '.tt..........WWW.',
        '.tTt......WWWWWw.',
        'TTTttb..WWWWWw...',
        '..TtbbWWWWWw.....',
        '....WWWWWwbbg....',
        '.WWWWWwbbbbggb...',
        'WWWw.l.BBBbbbbp..',
        '...uuuu.lBBBBB...',
        '....fUUUUu..l....',
        '.......fUUUUUu...'],
    'bank': [
        '..............WW.',
        '.t..........WWWw.',
        '.tt.......WWWWw..',
        '.tTt....WWWWWw...',
        'TTTttb.WWWWWw....',
        '..TtbbWWWWw......',
        '....WWWWwwbbg....',
        '..WWWWwbbbbggb...',
        '.WWWwl.BBBbbbbp..',
        '.WW.uuu.lBBBBB...',
        '....fUUUUu..l....',
        '.......fUUUUUu...'],
}
PLANE_INK = {'W': ('nt_white', 8.5), 'w': ('nt_white', 2.5), 't': ('nt_teal_paint', 5.5), 'T': ('nt_teal_paint', 3.5), 'b': ('nt_teal_paint', 6.0), 'B': ('nt_teal_paint', 3.0), 'g': ('nt_goose', 1.5), 'p': ('nt_goose', 7.0),
             'l': ('nt_goose', 2.0), 'u': ('nt_white', 3.0), 'U': ('nt_white', 6.5), 'f': ('nt_white', 1.5)}
# Its shadow on the ground: a full, b soft edge.
SHADOW = [
    '.b...........bb.',
    '.aa.......baab..',
    'baaab..baaab....',
    '...baaaaab......',
    '.baaaaaaaaaab...',
    'baaabaaaaaaaab..',
    '.....bbaaaaab...']
# The geese, flying to the left: wings up, wings down.
GOOSE = (['..ww.', 'hBBb.'], ['hBBb.', '..ww.'])
GOOSE_INK = {'h': ('nt_goose', 0.5), 'B': ('nt_goose', 1.0), 'b': ('nt_goose', 2.0), 'w': ('nt_goose', 3.5)}

# flock: each goose's place from the leader (columns, rows); lead: the leader's column in frame 0 and its body's row; plane: column of its tail in frame 0, row of its floats there; glint: the path of the brightest light.
PLAN = {
    True: dict(f=42.0, top=17, mid=31.5, sun=(8, 17), sky=[(0, 2.6), (5, 4.2), (10, 6.4), (14, 8), (17, 9.5)],
               flock=[(0, 0), (6, -2), (12, -4), (6, 2), (12, 4), (18, 6), (24, 8)], lead=(26, 5), plane=(7, 50),
               glint=[(6, 20), (14, 27), (13, 34), (28, 37), (33, 48), (22, 60), (12, 66)]),
    False: dict(f=28.5, top=36, mid=32.5, sun=(1, 36), sky=[(0, 0.75), (14, 2.0), (24, 3.0), (28, 4.75), (32, 7.25), (36, 9.5)],
                flock=[(0, 0), (6, -1), (12, -2), (6, 2), (12, 3), (18, 4), (24, 4)], lead=(27, 31), plane=(1, 57),
                glint=[(4, 39), (18, 43), (20, 48), (30, 50), (33, 56), (26, 63), (18, 67)]),
}


def ground(x, y, f=F, top=TOP, mid=MID):
    """The place on the flat land that a ray through (column, row) meets: (across, away), in units of our height."""
    z = f / np.maximum(y - top, 0.02)
    return (x - mid) * z / f, z


def path_gap(X, Z, pts, wide):
    """How far each ray lands from the edge of a channel, on the ground; below 0 it is in the water."""
    P, best = np.array(pts, float), np.full(X.shape, 99.0)
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for t in np.linspace(0, 1, 22, endpoint=False):
            q = 0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
            gx, gz = ground(*q)
            best = np.minimum(best, np.hypot(X - gx, Z - gz) - (wide[i] * (1 - t) + wide[i + 1] * t))
    return best


def lake_gap(X, Z, lake):
    """The same for a lake; its shape number sets the bays of its shore."""
    x, y, a, b, turn, bend, seed = lake
    gx, gz = ground(x, y)
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    u, v = (X - gx) * c + (Z - gz) * s, -(X - gx) * s + (Z - gz) * c
    v = v - bend * (u * u / a - 0.35 * a)
    an = np.arctan2(v / b, u / a)
    r = 1 + 0.16 * np.sin(2 * an + seed) + 0.14 * np.sin(3 * an + 2.3 * seed) + 0.06 * np.sin(5 * an + 4.1 * seed)
    return (np.hypot(u / a, v / b) - r) * min(a, b)


_LAND = {}


def land_of(art):
    """The share of each pixel that is water, and how far its middle lies from the nearest shore."""
    if art not in _LAND:
        P = PLAN[art]
        s = (np.arange(N * SUB) + 0.5) / SUB - 0.5
        x, y = np.meshgrid(s, s)
        X, Z = ground(x, y, P['f'], P['top'], P['mid'])
        gap = np.min([path_gap(X, Z, p, w) for p, w in CHANNELS] + [lake_gap(X, Z, k) for k in LAKES], axis=0)
        gap = np.maximum(gap, -np.min([lake_gap(X, Z, k) for k in ISLANDS], axis=0))
        gap[y <= P['top'] + 0.5] = 9
        _LAND[art] = (gap < 0).reshape(N, SUB, N, SUB).mean((1, 3)), gap.reshape(N, SUB, N, SUB).mean((1, 3))
    return _LAND[art]


def blots(scale, seed, deep):
    """Soft patches in 0..1 that lie flat far off and open out toward us."""
    t = np.clip((deep - 8) / 26, 0, 1)
    return vn(XX, YY * 3.0, 0.8 * scale, seed) * (1 - t) + vn(XX, YY * 1.5, 1.5 * scale, seed + 1) * t


def glint(P, p):
    """Steps of extra light on the water in pose p: one soft patch that goes from lake to lake along a single path, once a loop, and is out at both ends."""
    u = (p / BEATS + 0.36) % 1
    q = along(P['glint'])
    i = int(u * (len(q) - 1))
    up = 2.6 * ease(min(u, 1 - u) / 0.16)
    return up * np.exp(-((XX - q[i, 0]) / 8.5) ** 2 - ((YY - q[i, 1]) / 5.0) ** 2)


_STILL = {}


def land(T, art, p):
    """The delta in pose p: the still land and water, and the glint on the water."""
    if art not in _STILL:
        _STILL[art] = still_land(art)
    step, name, water, tone = _STILL[art]
    for i, n in enumerate(LAND_RAMPS):
        T.put(name == i, n, step)
    lit = np.where(water, np.clip(tone + glint(PLAN[art], p), 0, 9.6), 0)
    T.put(water, 'nt_channel', whole(lit, 1))


LAND_RAMPS = ('nt_delta_spruce', 'nt_delta_willow', 'nt_delta_far')


def only_large(on, least=4):
    """The mask without its scraps: pieces of fewer than `least` pixels joined by their sides."""
    left, out = set(zip(*np.where(on))), np.zeros_like(on)
    for start in sorted(left):
        if start not in left:
            continue
        piece, edge = [start], [start]
        left.discard(start)
        while edge:
            y, x = edge.pop()
            for q in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if q in left:
                    left.discard(q)
                    piece.append(q)
                    edge.append(q)
        if len(piece) >= least:
            for q in piece:
                out[q] = True
    return out


def still_land(art):
    P, T = PLAN[art], Tones()
    for n in LAND_RAMPS:
        T.index(n)
    top, k = P['top'], P['f'] / F
    wet, near = land_of(art)
    deep = (YY - top) / k               # rows below the horizon, in the art's own rows
    on = YY > top
    grain = _hash(XX, YY, 4)
    ragged = deep + 5 * (blots(6, 31, deep) - .5)
    levee = near < 0.05
    T.put(on, 'nt_delta_spruce', 2.4 + 1.6 * (blots(6, 8, deep) + .12 * (grain - .5) > .52) + .8 * ((grain > .86) & (deep > 16)))
    turned = blots(6, 5, deep) + .26 * (grain - .5) - (0 if art else .25 * ease((XX - 44) / 8))
    T.put(on & ~levee & (turned > (.58 if art else .62)), 'nt_delta_willow', 2.4 + (1.2 * (turned > .67) + 1.0 * (blots(4, 3, deep) > .62)) * (1 if art else .6))
    T.put(on & (ragged < 12), 'nt_delta_far', whole(np.where(YY == top + 1, 5.5, 5.2 - ragged * .36 - 1.0 * (blots(5, 13, deep) > .5)), 2))
    T.put(on & levee & (ragged >= 8), 'nt_delta_spruce', 1.0 + 1.0 * (grain > .6))
    xs, ys = P['sun']
    far = np.hypot((XX - xs) / 82, (YY - ys) / 78)
    tone = 8.9 - 6.2 * far ** 1.4 + 1.0 * (vn(XX, YY * 3.1, 5.0, 12) - .5)
    water = on & (wet >= (0.5 if art else 0.38))
    water = only_large(water)
    for r, x0, x1 in SLIVERS[art]:
        water |= (r == YY - top) & (XX >= x0) & (XX <= x1)
    tone = tone - 1.5 * (water & ~np.roll(water, 1, axis=0) & (deep > 12))      # the far bank's trees, mirrored along its foot
    T.put(water, 'nt_channel', whole(tone, 1))
    uncross(T)
    return T.step, T.name, water & (T.name == T.index('nt_channel')), np.where(whole(tone, 1) == T.step, tone, T.step)


def plane_at(P, p):
    """The plane's place in pose p, (column of its tail, row of its floats): 3 columns a pose on a lap of 96, a row down for every 8 columns."""
    x = (P['plane'][0] + 26 + 3 * p) % 96 - 26
    return x, P['plane'][1] + math.floor((x - P['plane'][0]) / 8 + 0.5)


def plane(T, P, p):
    x, y = plane_at(P, p)
    if not -12 <= x <= 59:            # no scraps of it at the edge
        return
    for j, row in enumerate(SHADOW):
        for i, c in enumerate(row):
            a, b = x + 12 + i, y + 3 + j
            if c in 'ab' and 0 <= a < N and P['top'] < b < N:
                T.step[b, a] = max(0, T.step[b, a] - ((2 if c == 'a' else 1) if T.name[b, a] == T.index('nt_channel') else 1.5))
    T.sprite(PLANE['bank' if 12 <= x <= 40 else 'level'], x, y, PLANE_INK)


def geese(T, P, p):
    """The V, 3 columns to the left a pose on a lap of 96; the beat of the wings, two poses up and two down, runs back along both arms."""
    for a, b in P['flock']:
        x = (P['lead'][0] - 3 * p + 36) % 96 - 36 + a
        down = (p + a // 6 * 3) // 2 % 2
        T.sprite(GOOSE[down], x, P['lead'][1] + b + down, GOOSE_INK)


def scene(art, p=0, birds=None):
    """One pose as a picture; birds: the geese's own pose, when it is not the plane's."""
    P, T = PLAN[art], Tones()
    xs, ys = P['sun']
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    s = s + 1.6 * np.exp(-((XX - xs) / 16) ** 2 - ((YY - ys) / 6) ** 2) * (1 if art else np.clip((YY - 27) / 4, 0, 1))
    T.put(YY < N, 'nt_dusk', whole(np.clip(s, 0, 9), 4))
    for j, w in enumerate((4, 6, 6, 6)):
        for i in range(w):
            T.dot(xs - w // 2 + i, ys - 3 + j, 'nt_channel', 10)
    land(T, art, p)
    plane(T, P, p)
    geese(T, P, p if birds is None else birds)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        # the geese keep the beat one frame behind the plane, so that both seldom step at once
        _CACHE[art] = np.stack([np.clip(scene(art, beat(k), beat(k + 1) - 1), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'delta')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('nt_dusk', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
