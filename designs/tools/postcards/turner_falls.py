"""turner-falls: Turner Falls in the Arbuckle Mountains of Oklahoma, in early summer.

The picture. Honey Creek leaves a narrow lip among oaks and cottonwoods and spreads, wider and wider, over a great bulging apron of travertine: cushions of gold-green moss and cream stone with white
strands of unlike width between them. On the left the apron overhangs a dark hollow, and one strand drops straight down in front of it. Below lies a broad pool, pale jade where the water lands and deep
teal near us. The sun comes from the upper left, through the leaves; the right bank is in cool shade. Two people swim, one lies in a yellow ring, and a child sits on a warm rock with both feet in the water.
Two dragonflies, a blue one and a green one, keep to the reeds at the right.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The water slides down every strand in whole steps, 2 px a pose, and repeats every 8 poses. The floating swimmer
turns half round, drifts a few pixels, and turns back. The child kicks once, and a ring spreads. The blue dragonfly darts out, hovers and settles on its reed again.

The face. Plain pale sky lies behind the clock and the date; the fall, drawn again lower and flatter (`place`), and the pool lie below. Nothing at x 10-54 above row 28 changes.

The series' ramps and the painting helpers (Tones, along, curve, vn) are copies of those in tallgrass_bison.py. New here: ok_turner_water (falling water, from blue shade to warm white), `lobes` (moss and
stone cushions, each lit on its own), `strand` (one sliding strand of water), `leaves` (a bank of foliage from hand-placed crowns) and `pool` (clear water from jade to teal with level broken ripples).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'turner-falls'
FRAMES, SPEED = 48, 200
META = {"title": "Turner Falls", "category": "nature",
        "description": "Swimmers float in a blue-green pool below a wide waterfall on mossy travertine in the Arbuckle Mountains of Oklahoma, "
                       "dragonflies over the reeds. #oklahoma #waterfall #pixelart"}
# the series' day pair, dark on pale: a prairie-green clock and an oxblood date
TEXT = ('#0B3A22', '#6A0E1C')

# The series' ramps used here (from tallgrass_bison.py), then this picture's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sunrise and day sky: slate blue (0-1), soft blue (2-3), lilac (4), peach (5-6), soft gold (7-8), pale gold (9-10)
    'ok_sky': pk.make_ramp(['#587CB2', '#8CAACE', '#C6C0D4', '#F6C0A6', '#FFD090', '#FFEEB8']),
    # blue-green pool: deep teal (0-2), teal (3-4), clear blue-green (5-6), pale jade (7-8), foam (9-10)
    'ok_pool': pk.make_ramp(['#0A2C44', '#0E5466', '#1C8888', '#52B8A4', '#A6DEC0', '#F2FADC']),
    # travertine: slate shade (0-2), grey-brown (3-4), buff (5-6), cream stone (7-8), white water edge (9-10)
    'ok_travertine': pk.make_ramp(['#363450', '#625A6A', '#948678', '#C0AE8C', '#E2D2A6', '#FCF4D0']),
    # moss and mossy rock: blue-black (0-1), dark moss (2-3), moss (4-5), gold-green (6-8), light through it (9-10)
    'ok_moss': pk.make_ramp(['#14263E', '#234A40', '#466E36', '#7E943A', '#BEBC54', '#F2EA94']),
    # woodland leaf and fern: blue shade (0-2), deep leaf (3-4), leaf (5-6), new leaf (7-8), lit edge (9-10)
    'ok_leaf': pk.make_ramp(['#0A263C', '#0F483C', '#1E7040', '#4C9C42', '#9EC850', '#ECEE98']),
    # weathered wood, posts, bark: violet-brown (0-2), brown (3-4), grey-tan (5-6), silver board (7-8), cream (9-10)
    'ok_wood': pk.make_ramp(['#22183C', '#46304C', '#70504E', '#9C7A66', '#CEB08E', '#F8E6C0']),
    # yellow flowers and a meadowlark's breast: bronze (0-1), ochre (2-3), gold (4-5), yellow (6-8), pale (9-10)
    'ok_gold': pk.make_ramp(['#6A3A28', '#A8641E', '#DC9614', '#FAC820', '#FFE45C', '#FFF6BC']),
    # falling water over moss: blue shade (0-2), pale blue (3-5), cool white (6-8), warm white in the sun (9-10)
    'ok_turner_water': pk.make_ramp(['#4E86A8', '#7DB0C2', '#AED4D6', '#D8ECE2', '#F2F8EA', '#FFFDF2']),
    # swimmers' skin: plum shade (0-2), brown (3-5), tan (6-8), lit (9-10)
    'ok_turner_skin': pk.make_ramp(['#4A2438', '#7E443C', '#B0704C', '#DC9C6C', '#F6C496', '#FFE2BC']),
    # swimwear and the blue dragonfly: navy (0-2), blue (3-5), bright blue (6-8), pale (9-10)
    'ok_turner_blue': pk.make_ramp(['#14245C', '#1E48A0', '#2C78D8', '#58AEF4', '#A4DAFC', '#EAFAFF']),
    # swimwear: wine (0-2), coral red (3-6), pink edge (7-10)
    'ok_turner_coral': pk.make_ramp(['#5C1438', '#A02840', '#E04C48', '#FA7C64', '#FFB494', '#FFE0CC']),
})
FINE = ('ok_sky',)                    # laid in quarter steps; the others in half steps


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
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def along(path):
    """For every pixel: how far along a hand-laid path of (x, row, width) its nearest point lies, how far off it is (minus on the
    left of the way), and the path's width there."""
    P = np.array(path, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = np.arange(0, at[-1], 0.2)
    x, y, w = (curve(list(zip(at, P[:, i])), s) for i in range(3))
    far = np.hypot(XX[..., None] - x, YY[..., None] - y)
    i = far.argmin(2)
    dx, dy = np.gradient(x), np.gradient(y)
    side = np.sign((XX - x[i]) * -dy[i] + (YY - y[i]) * dx[i])
    return s[i], side * np.take_along_axis(far, i[..., None], 2)[..., 0], w[i], (s, x, y, w)


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it."""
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




# ---- what is alive. In every sprite the letters j k l m n o p q r s are steps 0 .. 9 of the sprite's own ramp.


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- the land

def place(art, x, y):
    """A point of the art version's fall, for the version drawn: the face shows it lower down and flatter."""
    return (x, y) if art else (31 + (x - 30) * 0.94, 29.5 + (y - 12) * 0.625)


def leaves(T, crowns, ramp='ok_leaf', seed=0):
    """A bank of foliage, far crowns first: (x, row, half width, half height, step). Each crown is a ragged heap of leaf clumps 2 to 3 px across, laid from its top down so that every clump's lit top covers the
    shaded foot of the one above; the crown is then shaded as one round form."""
    rnd = np.random.RandomState(seed)
    for cx, cy, rx, ry, step in crowns:
        tufts = []
        for j in np.arange(-1, 1.01, 2.1 / ry):
            for i in np.arange(-1, 1.01, 2.6 / rx):
                u, v = i + rnd.uniform(-1, 1) / rx, j + rnd.uniform(-0.8, 0.8) / ry
                if u * u + v * v < 1:
                    tufts.append((v, u))
        for v, u in sorted(tufts):
            r, a, b = rnd.uniform(1.5, 2.5), cx + u * rx, cy + v * ry
            x, y = (XX - a) / (1.25 * r), (YY - b) / r
            on = x * x + y * y < 1
            form = step - 1.3 * u - 1.5 * v + rnd.uniform(-0.6, 0.6)
            s = form + np.where(-0.6 * x - y > 0.35, 1.5, np.where(-0.6 * x - y > -0.4, 0, -1.4))
            T.put(on, ramp, whole(np.clip(s, 0.3, 9.4)))


def lobes(T, art, rows):
    """The cushions of the apron, top ones first: (x, row, half width, half height, ramp, step). Each hangs like a thick tongue, its crown lit toward the sun, its ragged foot in shade."""
    for i, (cx, cy, rx, ry, ramp, step) in enumerate(rows):
        a, b = place(art, cx, cy)
        ry = ry if art else ry * 0.66
        x, y = (XX - a) / rx, (YY - b) / ry
        x = x * (1 + 0.28 * np.clip(y, 0, 1))
        rag = 0.30 * (vn(XX, 0 * XX, 1.3, 60 + i) - 0.5) * (y > 0)
        on = np.abs(x) ** 2.4 + np.abs(y + rag) ** 2.4 < 1
        s = step - 1.5 * x - 1.9 * y + 1.3 * (vn(XX, YY * 0.35, 1.4, 20 + i) - 0.5)
        s = np.where(y < -0.55, s + 0.8, s) if rx > 2 else step - 2.2 * y
        T.put(on, ramp, whole(np.clip(s, 0.6, 8.6)))


def crag(T, x0, x1, top, foot, light, seed):
    """A wall of grey limestone: leaning slabs 3 to 5 px wide and broken at unlike heights, one tone to each, darker away from the sun."""
    lean = XX + 0.25 * (YY - top)
    col = np.floor(lean / 3.4 + 0.5 * vn(XX, YY, 5, seed))
    row = np.floor(YY / 5.5 + 2 * _hash(col, 0, seed))
    edge = top + 2.4 * _hash(col, 1, seed)
    on = (XX >= x0) & (XX <= x1) & (YY >= edge) & (YY <= foot)
    T.put(on, 'ok_travertine', whole(np.clip(light + 2.2 * (_hash(col, row, seed) - 0.5) - 1.4 * (XX - x0) / (x1 - x0), 0.6, 8)))


# one strand's light and shade along its length, 16 px, over and over
RUN = np.array([0, 0, 0, -1, -1, -2, -1, 0, 0, 0, 0, -1, -2, -2, -1, 0.0])


def strand(T, path, p, light, seed, sill):
    """One strand of falling water along a path of (x, row, width): threads 1 px wide, each with its own place in RUN, sliding 2 px a pose; blue on the side away from the sun. sill: the row of the lip, cut off level."""
    s, off, w, _ = along(path)
    thread = np.round(off)
    ragged = 0.9 * (_hash(np.floor(s / 4 + 3 * _hash(thread, seed, 2)), thread, seed + 9) > 0.66) * (w > 2.4)
    on = np.abs(off) <= w / 2 - ragged + 0.1
    at = np.floor(s - 2 * p + 16 * _hash(thread, seed, 5)).astype(int) % 16
    away = np.clip(-off / np.maximum(1, w / 2), -1, 1)
    fixed = np.where(_hash(thread, seed, 12) > 0.62, -1.8, 0)      # some threads run thinner and show blue
    on &= YY >= sill
    T.put(on, 'ok_turner_water', whole(np.clip(light - 1.6 * np.clip(away, 0, 1) + fixed + 1.2 * RUN[at], 2.0, 10)))


PLAN = {
    True: dict(sky=[(0, 2.0), (4, 3.6), (9, 7.0)], water=41, back=[(6, 9, 13, 8, 3.2), (54, 8, 14, 8, 2.8), (17, 8, 8, 5, 4.2), (43, 9, 9, 6, 3.0), (30, 10, 8, 5, 2.6), (36, 13, 6, 5, 2.2), (23, 13, 6, 4, 3.4)],
               left=[(2, 17, 10, 9, 5.8), (13, 14, 7, 6, 5.2), (5, 29, 9, 9, 5.0), (0, 37, 7, 6, 3.8)],
               right=[(48, 15, 9, 6, 2.9), (60, 19, 10, 9, 3.0), (60, 31, 8, 9, 2.2), (63, 39, 6, 5, 1.6)],
               cliff=[(6, 24, 17, 41, 3.6, 3), (38, 60, 14, 41, 2.8, 5)], over=[(5, 36, 8, 6, 4.4), (12, 22, 6, 5, 5.2), (58, 35, 7, 7, 3.2), (46, 17, 6, 4, 3.4), (61, 24, 6, 6, 3.4), (53, 23, 5, 3.4, 3.8)],
               rock=(1, 56), child=(4, 45), kick=(11, 56), ring=(24, 51), swim=[('red', 17, 45), ('dark', 37, 44)], sit=(54, 49), green=(44, 56)),
    False: dict(sky=[(0, 1.75), (12, 2.0), (20, 2.75), (25, 4.2), (29, 6.0), (34, 8.0)], water=47,
                back=[(8, 30, 14, 6, 4.0), (56, 29, 14, 6, 3.4), (24, 31, 8, 4, 4.4), (40, 31, 9, 4, 3.4), (32, 31, 7, 3.4, 3.0)],
                left=[(1, 25, 8, 9, 5.2), (4, 38, 8, 7, 4.2)], right=[(62, 25, 7, 9, 3.0), (60, 38, 7, 8, 2.0)],
                cliff=[(4, 24, 33, 47, 3.6, 3), (38, 61, 31, 47, 2.8, 5)], over=[(4, 43, 7, 5, 4.4), (12, 35, 6, 4, 4.4), (60, 42, 6, 6, 3.2), (47, 33, 5, 2.6, 3.4), (54, 36.4, 4, 2.4, 3.8)],
                rock=(1, 60), child=(4, 49), kick=(11, 60), ring=(24, 56), swim=[('red', 17, 50), ('dark', 37, 49)], sit=(54, 51), green=(44, 57)),
}
EDGE_L = [(12, 23.5), (15, 21), (18, 16), (22, 12.5), (27, 11), (32, 11.5), (37, 13), (42, 12)]      # the apron's edges: (row, x)
EDGE_R = [(12, 32), (15, 35), (18, 39.5), (21, 42.4), (23, 47), (27, 50), (30.4, 51.4), (32, 55), (37, 56.6), (42, 57)]
HEM = [(8, 32), (12, 32.5), (16, 34), (20, 33), (23, 37), (27, 39.5), (31, 41), (40, 41), (44, 38.5), (48, 40.5), (58, 41)]   # its foot (x, row): an overhang on the left
CUSHIONS = [
    (24, 15.5, 4.5, 3.4, 'ok_travertine', 6.8), (36.5, 18, 4.2, 3.2, 'ok_moss', 6.2),
    (17.5, 20.5, 5.4, 4.4, 'ok_moss', 7.2), (25.5, 21.5, 3.6, 5, 'ok_moss', 6.2), (42.5, 23, 4.4, 3.6, 'ok_travertine', 5.8), (34, 23, 3.6, 4, 'ok_travertine', 6.6),
    (13.6, 26, 3.2, 5, 'ok_travertine', 6.6), (20, 27.5, 3.8, 5, 'ok_travertine', 6.2), (27.5, 28.5, 3.4, 5, 'ok_moss', 6.6), (40.5, 29, 3.6, 4.6, 'ok_moss', 6.2), (48, 29, 4, 4, 'ok_moss', 5.4),
    (13.5, 31, 3.0, 3, 'ok_moss', 5.8), (22.5, 33, 3, 3.4, 'ok_moss', 5.4), (30.5, 35.5, 2.8, 5, 'ok_travertine', 5.8), (43.5, 35, 3, 4.6, 'ok_travertine', 5.8), (51, 35.5, 4, 4, 'ok_travertine', 4.8),
    (54, 39, 3.6, 3, 'ok_moss', 4.4), (26.5, 36.5, 2.4, 3, 'ok_moss', 5.0),
]
STRANDS = [                                                       # (x, row, width), light: the farther and thinner ones first
    ([(26, 17, 1), (24.6, 22, 1.2), (24.8, 27, 1.2), (24, 33, 1.6), (23.8, 41, 2.2)], 8.2),
    ([(41, 22.6, 1), (46.6, 25.4, 1.2), (48.6, 28, 1.6), (50.6, 34, 1.8), (51.6, 41, 2.6)], 7.0),
    ([(52.6, 31.6, 1), (54.4, 35, 1.2), (55, 41, 1.8)], 6.4),
    ([(28.6, 25, 1), (28.4, 30, 1), (28, 35, 1.2), (27.8, 41, 1.8)], 7.6),
    ([(37, 23, 1), (38.4, 28, 1), (38.8, 34, 1.2), (39, 41, 1.8)], 7.4),
    ([(44.4, 25, 1), (46.8, 30, 1), (47.4, 35, 1.2), (47.6, 41, 1.6)], 6.8),
    ([(30, 14, 2.4), (35, 18.4, 3), (39.4, 23.6, 3.4), (42, 30, 3.8), (43, 36, 4.4), (43.2, 41, 5.4)], 8.0),
    ([(26.6, 13.5, 2), (21.5, 16.5, 3), (18, 22, 3.2), (16.8, 29, 3.6), (16.4, 35, 4), (16.2, 41, 5)], 9.4),
    ([(28, 7, 6), (28.2, 13, 5.2), (29.6, 18, 5.4), (32, 24, 5.8), (33.4, 31, 6.4), (33.8, 41, 7.6)], 9.5),
]
TUFTS = [                                                         # moss and stone that stand out through the water: (x, row, half width, half height, ramp, step)
    (25.4, 17.8, 1.9, 1.7, 'ok_moss', 7), (32.6, 20.4, 1.7, 2, 'ok_moss', 6.6), (19.2, 20.6, 1.5, 1.5, 'ok_moss', 7.4), (37.4, 24.2, 1.8, 3, 'ok_moss', 6.6), (30.8, 25.8, 1.5, 2.4, 'ok_moss', 6.8),
    (18, 28, 1.2, 1.6, 'ok_moss', 6.4), (38.4, 32.4, 1.9, 4, 'ok_moss', 6.2), (34.6, 33, 1.3, 2.4, 'ok_travertine', 6.4), (43.2, 31, 1.2, 2, 'ok_moss', 5.6),
]
_STILL = {}


def still(art):
    """Everything that never moves, behind the falling water."""
    if art in _STILL:
        return _STILL[art]
    P, T = PLAN[art], Tones()
    T.put(YY < N, 'ok_sky', whole(np.interp(YY, *zip(*P['sky'])), 4))
    leaves(T, P['back'], seed=1)
    leaves(T, P['left'], seed=2)
    leaves(T, P['right'], seed=3)
    for q in P['cliff']:                                         # grey limestone between the trees
        crag(T, *q)
    leaves(T, P['over'], seed=4)
    top = P['water']
    T.put((YY >= top - 2 - 1.6 * vn(XX, 0 * XX, 3, 8)) & (YY < top), 'ok_leaf', 0.9)
    for a, w, h, st in ((3.5, 2.6, 2.4, 4.6), (8.4, 2, 1.6, 5.6), (59.6, 2.6, 2, 3.4)):      # stones on the far shore
        u, v = (XX - a) / w, (YY - top + 0.6) / h
        T.put((u * u + v * v < 1) & (YY < top), 'ok_travertine', whole(st - u - 1.5 * v))
    # the hollow and the apron
    L, R = ([place(art, x, y) for y, x in e] for e in (EDGE_L, EDGE_R))
    left, right = (curve([(y, x) for x, y in e], YY) for e in (L, R))
    inside = (XX >= left) & (XX <= right) & (YY >= L[0][1]) & (YY < P['water'])
    hem = np.round(curve([place(art, x, y) for x, y in HEM], XX) + 1.6 * (vn(XX, 0 * XX, 1.5, 4) - 0.5))
    T.put(inside, 'ok_travertine', whole(0.8 + 1.2 * (vn(XX, YY, 2.4, 6) > 0.62)))
    A = Tones()
    A.put(inside, 'ok_travertine', whole(np.clip(5.2 - 3.4 * (XX - left) / (right - left) + 1.6 * (vn(XX, YY * 0.3, 1.5, 7) - 0.5), 1, 8)))
    lobes(A, art, CUSHIONS)
    A.step[~(inside & (YY <= hem))] = -1
    on = A.step >= 0
    for i, name in enumerate(A.names):
        T.put(on & (A.name == i), name, A.step)
    x, y = place(art, 28, 10)                                    # two low stones beside the lip
    for i, (a, c, w, h, st) in enumerate([(-5.6, 3.6, 3.4, 2.4, 6.4), (5.2, 4.2, 2.8, 2.2, 4.4)]):
        u, v = (XX - x - a) / w, (YY - y - c) / h
        T.put(np.abs(u) ** 2.4 + np.abs(v) ** 2.4 < 1, 'ok_travertine', whole(np.clip(st - 1.2 * u - 1.6 * v, 1, 8.6)))
    leaves(T, [(x + 6.5, y - 0.5, 4, 3, 2.8), (x - 7, y - 1, 4.5, 3, 4.2)], seed=9)
    _STILL[art] = T
    return T


DASH = {}


def pool(T, art, p):
    """The pool: jade at the fall, deep teal near us, with level broken ripples that brighten and fade once a loop, and a short mirror of the strands."""
    top = PLAN[art]['water']
    d = (YY - top) * (23 / (63 - top))
    s = np.interp(d, [0, 2, 6, 12, 18, 23], [7.8, 7.0, 5.6, 4.2, 3.0, 2.0]) - 0.8 * ease((XX - 34) / 30)
    out = np.maximum(0, np.abs(XX - 34) - 21) / 13               # away from the fall the trees darken the far water
    s = s - 2.2 * np.clip(out, 0, 1) * np.clip(1 - d / 7, 0, 1)
    s = whole(s + 0.5 * (vn(XX * 0.22, YY, 1.3, 3) - 0.5), 2)
    if art not in DASH:
        rnd, marks = np.random.RandomState(8), []
        for y in range(top + 1, N):
            near = (y - top) / (63 - top)
            x = rnd.uniform(-4, 4)
            while x < N:
                n = int(rnd.uniform(3, 6) + 5 * near)
                if rnd.uniform() < 0.24 + 0.16 * near:
                    marks.append((y, int(x), n, rnd.choice([1.0, 1.0, -1.0]), rnd.uniform(0, 32)))
                x += n + rnd.uniform(2, 7) + 4 * near
        DASH[art] = marks
    for y, x, n, up, ph in DASH[art]:
        u = 0.5 - 0.5 * math.cos(2 * math.pi * (p - ph) / BEATS)
        s[y, max(0, x):x + n] += up * (0.5 + 0.5 * round(2 * u) / 2 * 2)
    T.put(YY >= top, 'ok_pool', np.clip(s, 1, 9))
    for path, _ in STRANDS:                                      # where each strand lands, and its broken mirror
        x, y = place(art, *path[-1][:2])
        w = path[-1][2]
        for j in range(0, 9):
            slip = [0, 0, 1, 1, -1, -1, 0, 0, 1][j]
            half = w / 2 + (1.6 if j < 2 else 0.4) - 0.12 * j
            on = (YY == top + j) & (np.abs(XX - x - slip) <= half) & ((j < 2) | (j % 2 == 1))
            T.step[on] = np.clip(T.step[on] + (1.8 if j < 2 else 1.3), 0, 10)


# ---- what is alive. Letters j .. s are steps 0 .. 9 of a sprite's first ramp.

def key(skin=0.0):
    k = {}
    for ch, r, st in (('h', 'ok_wood', 0.6), ('H', 'ok_wood', 2.4), ('t', 'ok_turner_skin', 8.2), ('T', 'ok_turner_skin', 6.2), ('u', 'ok_turner_skin', 4.2),
                      ('r', 'ok_turner_coral', 5.6), ('R', 'ok_turner_coral', 3.4), ('b', 'ok_turner_blue', 4.4), ('B', 'ok_turner_blue', 2.4),
                      ('Y', 'ok_gold', 7.6), ('y', 'ok_gold', 5.4), ('g', 'ok_gold', 3.0), ('w', 'ok_pool', 8.6), ('d', 'ok_pool', 2.2)):
        k[ch] = (r, st + (skin if ch in 'tTu' else 0))
    return k


SWIMMERS = {'red': ['.HH.', 'HHt.', '.Tt.', 'TrrT', 'wrrTw', '.ddww'], 'dark': ['.hh.', '.Tuh', '.uT.', 'uTTu', 'wuTuw', 'wwdd.']}
RING = {                                                          # head to the left, half away, away from us; the other poses are these turned over
    0: ['....YYYYY....',
        '.hhYyyyyyYYY.',
        'hhhT.......YY',
        'hTbbbbbTT.tYY',
        'YTbbbbBTTTTTt',
        'gYYuuu..uuTTT',
        '.ggYYYYYYYYg.',
        '...dddddddd..'],
    1: ['...hhYYYY....',
        '.YhhhyyyYYY..',
        'YYyhTb....YY.',
        'YYy.bbbb..yYY',
        'gYYy.bBTTTYYg',
        '.ggYYYYuTTtg.',
        '...dddddduTt.'],
    2: ['.....hhh.....',
        '..YYYhhhYYY..',
        '.YYyTbbbTyYY.',
        'YYy.TbbbT.yYY',
        'gYYy.TTuT.YYg',
        '.ggYYTTuTYgg.',
        '...ddTduTdd..'],
}
CHILD = ['.hh...', 'hhhh..', 'hhTt..', '.TTt..', '.bbT..', 'bbbT..', 'BbbTT.', 'TBTTTt', '...uuT', '....uT', '....uT']
KICK = ['.hh...', 'hhhh..', 'hhTt..', '.TTt..', '.bb...', 'bbb..t', 'BbbTTT', 'TBTTTT', '...uT.', '....u.', '....u.']


# the drops of the one kick: pose: (step, (columns right, rows up))
SPLASH = {14: [(9, (0, 2)), (9, (2, 3)), (8, (1, 1)), (8.6, (3, 1))], 15: [(9, (2, 6)), (9, (4, 5)), (8.6, (5, 3)), (8, (1, 4)), (8, (3, 1))],
          16: [(8.8, (3, 7)), (8.8, (6, 5)), (7.6, (4, 4))], 17: [(8, (4, 5)), (8, (8, 3))]}


def figures(T, art, p):
    P = PLAN[art]
    k = key()
    for who, x, y in P['swim']:
        T.sprite(SWIMMERS[who], x, y + 5, key(-1.6 if who == 'dark' else 0))
    x, y = P['ring']
    turn = [(0, 4), (1, 7), (2, 10), (3, 13), (4, 20), (3, 23), (2, 26), (1, 29), (0, 32)]      # (pose of the ring, until this pose of the loop)
    q = next(a for a, b in turn if p < b)
    T.sprite(RING[min(q, 4 - q)], x + q, y + 6, k, flip=q > 2)
    rx, ry = P['rock']
    for i, (a, b, w, h, st) in enumerate([(-1, 4, 9.4, 7, 6.4), (5, 9, 6, 3.4, 5.6)]):
        u, v = (XX - rx - a) / w, (YY - ry - b) / h
        on = np.abs(u) ** 2.6 + np.abs(v) ** 2.6 < 0.95 + 0.2 * (vn(XX, YY, 2, i) - 0.5)
        T.put(on, 'ok_travertine', whole(np.clip(st + np.where(-0.5 * u - v > 0.55, 1.8, np.where(-0.5 * u - v > -0.2, 0, -2.4)), 0.5, 8.6)))
    x, y = P['child']
    cx, cy = P['kick']
    for a, (dx, dy) in SPLASH.get(p, ()):
        T.dot(cx + dx, cy - dy, 'ok_pool', a)
    if 16 <= p <= 23:                                            # the ring that spreads from the kick: a near arc and a shorter far one, both fading
        r = 3.5 + 1.5 * (p - 16)
        for t in np.arange(0, 2 * math.pi, 0.5 / r):
            if 0.5 < t < 1.9 or (p > 16 and 4.7 < t < 5.5):
                q, w = int(round(cx + 1 + r * math.cos(t))), int(round(cy + 0.36 * r * math.sin(t)))
                if 0 <= q < N and w < N and T.names[T.name[w, q]] == 'ok_pool':
                    T.step[w, q] = min(9, T.step[w, q] + 3.4 - 0.42 * (p - 16))
    T.sprite(KICK if p in (14, 15) else CHILD, x, y + 10, k)


# a dragonfly: e eyes, b body, B its darker bands, w wing, v wing's shaded edge. Perched with its wings raised behind it, and flying
FLY = {'sit': ['.....ww..', '...wwwvw.', '..wwvww..', 'eewvw....', 'ebbb.....', '...Bbb...', '.....Bb..', '......Bb.'],
       'fly': ['.....ww..', '...wwwvw.', '..wwvww..', 'eewvw....', 'ebbbb....', '....bBb..', '.......bB']}


DART = {22: (-4, -3), 23: (-8, -4), 24: (-8, -4), 25: (-8, -4), 26: (-8, -4), 27: (-5, -6), 28: (-2, -3)}
GLIDE = {2: -2, 3: -4, 4: -4, 5: -4, 6: -4, 7: -4, 8: -2}


def flies(T, art, p):
    blue = dict(e=('ok_turner_blue', 8.4), b=('ok_turner_blue', 6.6), B=('ok_turner_blue', 4.6), w=('ok_pool', 9.4), v=('ok_pool', 7.6))
    green = dict(e=('ok_leaf', 9.4), b=('ok_leaf', 8), B=('ok_leaf', 6.6), w=('ok_pool', 9.4), v=('ok_pool', 7.6))
    x, y = PLAN[art]['sit']
    for (a, c), (e, f), st in (((x + 8, y + 7), (x + 7, 66), 4.4), ((x + 1, y + 5), (x + 4, 66), 5.4), ((x + 9, y - 3), (x + 6, 66), 6)):
        for yy in range(c, N):
            u = (yy - c) / (f - c)
            T.dot(a + (e - a) * u ** 0.5, yy, 'ok_leaf', st)
    dx, dy = DART.get(p, (0, 0))
    T.sprite(FLY['fly' if p in DART else 'sit'], x + dx, y + (dy if art else dy // 3 + 1) + 7, blue)
    a, c = PLAN[art]['green']
    T.sprite(FLY['fly'], a + GLIDE.get(p, 0), c + 6, green)


def frame_at(p, art):
    T, S = Tones(), still(art)
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    pool(T, art, p)
    for i, (path, light) in enumerate(STRANDS):
        strand(T, [place(art, x, y) + (w * (1 if art else 0.9),) for x, y, w in path], p, light, i, round(place(art, 28, 10.6)[1]))
    lobes(T, art, TUFTS)
    figures(T, art, p)
    flies(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'falls')


if __name__ == '__main__':
    skies = {'early summer': [(y, pk.shade('ok_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
