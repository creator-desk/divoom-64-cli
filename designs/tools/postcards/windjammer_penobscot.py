"""windjammer-penobscot: a two-masted schooner under full sail on Penobscot Bay, for the Maine series on a 64x64 LED panel.

The picture. A gaff schooner, dark green with a cream rail and a red bottom, crosses the bay toward the left with everything set: three headsails down to the bowsprit, foresail, the larger mainsail aft and, in the art
version, a topsail over each. Each sail is cream canvas, bright along its leading edge and lilac at its after edge. Seven small people stand at the rail. A spruce island on pink granite lies astern, a low blue one
ahead with a thread of silver fog at its foot, under a salt-blue sky with two small clouds. Harbour porpoises roll alongside.

The story, once a loop (48 frames at 200 ms). The ship rides one long swell: whole rows, up one, level, down one, level, every part of her together. Her bow wave heaps up as she dips, the light on her sails draws in
and opens out again as they ease and fill, and the sea runs aft past her. Three porpoises roll by one after another, then again, and are gone before the loop joins; one person points at them.

The water moves on the first two frames of the shared beat and the ship on the third, so the two never change in one step.

The face. The same ship drawn lower, without topsails, so that nothing at x 10-54 above row 28 changes.

Ramps and the helpers Tones, over, uncross, sky, fog_band, far_island and curve come from the series' opener, lobster_boat_dawn.py. New here: bowed, cover and sail (a sail from corners with swelling sides, toned from its
leading to its after edge), schooner, wood (a spruce island), bay, whitecaps, bow_wave and porpoise."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'windjammer-penobscot'
FRAMES, SPEED = 48, 200
META = {"title": "Windjammer", "category": "nature",
        "description": "A two-masted schooner under full sail crosses Penobscot Bay past a spruce island on a bright July morning, porpoises rolling alongside, in Maine. "
                       "#maine #sailing #pixelart"}
# the series' dark pair, for pale skies: a clock in deep sea blue and a date in lobster red
TEXT = ('#0C2450', '#5C0A2A')

# the series' ramps used here, from the opener (lobster_boat_dawn.py): shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # salt-blue morning sky: salt blue (0-2), clear blue (3-4), pale blue (5-6), silver (7-8), cream (9-10)
    'me_morning': pk.make_ramp(['#2F6AB8', '#5592D6', '#86B8EA', '#B6D8F2', '#DDEBF0', '#FFF6E0']),
    # silver fog: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'me_fog': pk.make_ramp(['#6C8CC0', '#94AED4', '#B8CAE4', '#D6E0EE', '#F0EEF2', '#FFFAEE']),
    # deep Atlantic water and the sun's path on it: deep blue-green (0-2), blue-green (3-5), pale aqua (6-7), rose (8), butter gold (9-10)
    'me_sea': pk.make_ramp(['#07283F', '#0D4A68', '#20748C', '#62AABA', '#F2C8B2', '#FFE492']),
    # foam and spray: blue shade (0-2), pale blue (3-4), pale aqua (5-6), white (7-10)
    'me_foam': pk.make_ramp(['#4A7CB0', '#7CAED0', '#ACD4E4', '#D4ECF0', '#F4F8F4', '#FFFFFA']),
    # pink granite: violet shade (0-2), mauve (3-4), rose (5-6), pink granite (7-8), sunlit (9-10)
    'me_granite': pk.make_ramp(['#3A3464', '#6C5486', '#A87896', '#DCA09E', '#F8C8B0', '#FFEAD4']),
    # spruce: ink blue (0-1), blue spruce (2-3), spruce green (4-5), light green (6-7), sunlit tips (8-10)
    'me_spruce': pk.make_ramp(['#071A34', '#0C3244', '#14504C', '#2C7650', '#74A85C', '#DCDC90']),
    # ripe blueberries, and denim or any blue cloth: ink (0-1), deep blue (2-3), blue (4-5), powder blue (6-8), bloom (9-10)
    'me_berry': pk.make_ramp(['#161C4A', '#2A3A80', '#4860B4', '#7C94D6', '#B4C8EE', '#EEF0FA']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'me_wood': pk.make_ramp(['#2A1C44', '#5C3852', '#94624E', '#C8945C', '#F0C88C', '#FFEECA']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-5), lilac white (6-7), warm white (8-10)
    'me_white': pk.make_ramp(['#3E5CA0', '#6E90C8', '#A4BEE4', '#D2DCF0', '#FFF0DC', '#FFFEF6']),
    # red and coral paint: wine (0-1), dark red (2-3), red (4-5), coral (6-7), sunlit (8-10)
    'me_red': pk.make_ramp(['#3A0E34', '#7C1A3C', '#C42C34', '#F0543E', '#FF9A78', '#FFDCC0']),
    # teal paint of boats and buoys, and green cloth: navy (0-1), deep teal (2-3), teal (4-5), aqua (6-7), pale (8-10)
    'me_teal': pk.make_ramp(['#0A2444', '#0E4C66', '#127C84', '#36AEA4', '#8CDCC8', '#E8FAEC']),
    # oilskins, orange and yellow paint, yellow trap wire, warm cloth: wine (0-1), rust (2-3), orange (4-5), amber (6), yellow (7-8), pale (9-10)
    'me_oilskin': pk.make_ramp(['#4E1A3A', '#A83428', '#EE6A1C', '#FFA81C', '#FFDC48', '#FFF6B0']),
    # sail canvas: violet shade (0-2), lilac (3-4), rose cream (5-6), cream (7-8), white (9-10)
    'me_canvas': pk.make_ramp(['#5A5C96', '#8C88B8', '#C4B4CC', '#EED2C4', '#FFEACC', '#FFFBEE']),
    # moose, beaver, dark fur and hair: ink (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'me_moose': pk.make_ramp(['#1A1230', '#3E2438', '#6E4440', '#A46E4E', '#D6A678', '#FAE0B8']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'me_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # a harbour porpoise's wet back: near-black (0-1), slate brown (2-4), grey side (5-6), wet shine (7-10)
    'me_bay_porpoise': pk.make_ramp(['#0B1026', '#1E2440', '#3C4560', '#707C94', '#AEBCCC', '#EEF4F4']),
    # cream sails broken up in blue-green water: deep (0-2), sea green (3-4), pale jade (5-6), cream (7-10)
    'me_bay_glint': pk.make_ramp(['#115A72', '#2F8794', '#6FB6B0', '#B6D9C0', '#F0E8C8', '#FFF6DE']),
})
FINE = ('me_morning',)          # ramps laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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


def sky(T, stops, glow=None, ramp='me_sunrise'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def fog_band(T, row, x0, x1, deep=2, light=0.0, seed=3, ramp='me_fog'):
    """A thin silver band of fog at an island's foot, from column x0 to x1, its lowest row on `row`: level, thickest low down, its ends and its top ragged. Never a wash."""
    for x in range(x0, x1 + 1):
        u = min(x - x0, x1 - x) / 5.0
        tall = min(deep, int(round(deep * min(1, u) + 1.1 * (float(vn(x, 0, 3.6, seed)) - 0.5))))
        for j in range(tall):
            T.dot(x, row - j, ramp, (6.0 if j == 0 else 7.5) + light)


def far_island(T, foot, outline, name='me_morning', step=1.8, seed=4):
    """A far island in one flat blue: outline, hand-laid (column, height) points of its low wooded back; its top is ragged by a single pixel, so it never reads as a row of towers."""
    tall = np.interp(np.arange(N), [a for a, _ in outline], [b for _, b in outline], left=0, right=0)
    for x in range(N):
        for j in range(int(round(tall[x] + (0.9 * float(_hash(float(x // 2), 1.0, seed)) - 0.3 if tall[x] > 1 else 0)))):
            T.dot(x, foot - 1 - j, name, step)


# ---- sky and islands

def cloud(T, x, base, lobes, light=0.0):
    """A small fair-weather cloud with a level base on row `base`: hand-laid (column from x, radius) lobes, each lit on its upper left, silver blue underneath; its edge a step of the sky's own ramp."""
    for dx, r in lobes:
        d = np.hypot((XX - x - dx), (YY - base) * 1.25)
        T.put((d < r + 0.7) & (YY <= base), 'me_morning', 6.0 + light)
    for dx, r in lobes:
        u, v = (XX - x - dx) / r, (base - YY) * 1.25 / r
        on = (np.hypot(u, v) < 1) & (YY <= base)
        own = v - 0.45 * u
        T.put(on, 'me_fog', whole(np.select([own > 0.75, own > 0.3], [9.4, 8.2], 6.6) - 1.2 * (YY == base) + light, 1))


def wood(T, foot, trees, rock):
    """A spruce island from the side: hand-laid (column, height above the foot, half width) crowns that widen downward and run together over one dark thicket, lit on the left; pink granite (column, height) along
    the shore with slanting breaks."""
    shore = np.round(np.interp(np.arange(N), [a for a, _ in rock], [b for _, b in rock], left=0, right=rock[-1][1])).astype(int)
    for x in range(N):
        if shore[x]:
            for j in range(shore[x], shore[x] + 3 + int(2 * _hash(float(x // 2), 2.0, 3))):
                T.dot(x, foot - 1 - j, 'me_spruce', 1.6)
    for k, (x, tall, half) in enumerate(trees):
        for j in range(tall):
            for side in (-1, 1):
                part = (j + k + (side > 0)) % 3                                     # drooping boughs, out of step on the two sides
                reach = 0 if j == 0 else half * (j / (tall - 1)) ** 0.85 * (0.60, 0.85, 1.15)[part]
                for q in range(int(round(reach)) + 1):
                    step = 3.4 if q == 0 else (5.2 if part == 2 else 4.4) if side < 0 else (2.6 if part == 2 else 1.8)
                    T.dot(x + side * q, foot - tall + j, 'me_spruce', step - 0.8 * (j > tall - 4))
    sp = T.index('me_spruce')
    for y in range(1, foot):                                                         # no lone specks of sky between the boughs
        for x in range(1, N - 1):
            if T.name[y, x] != sp and sum(T.name[b, a] == sp for a, b in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))) >= 3:
                T.dot(x, y, 'me_spruce', 2.0)
    for x in range(N):
        for j in range(shore[x]):
            y, top = foot - 1 - j, j == shore[x] - 1
            T.dot(x, y, 'me_granite', (8.0 if top else 5.8) - (2.6 if (x + j) % 7 == 3 else 1.0 if (x + j) % 7 == 4 else 0))


# ---- the schooner

SUB = 6                               # samples across a pixel: each pixel goes whole to what covers most of it
FY, FX = (np.mgrid[0:N * SUB, 0:N * SUB] + 0.5) / SUB
HEEL = 0.055                          # columns the rig leans aft for each row above the rail: she heels, and her masts are raked


def bowed(pts):
    """The outline through corners (x, row, bow): each side runs to the next corner and swells out by `bow` px in its middle."""
    out = []
    for i, (x0, y0, b) in enumerate(pts):
        x1, y1, _ = pts[(i + 1) % len(pts)]
        long = math.hypot(x1 - x0, y1 - y0) or 1
        for k in range(12):
            t = k / 12
            q = 4 * t * (1 - t) * b / long
            out.append((x0 + (x1 - x0) * t - (y1 - y0) * q, y0 + (y1 - y0) * t + (x1 - x0) * q))
    return out


def cover(pts):
    """How much of each pixel lies inside a polygon, 0 to 1."""
    on = np.zeros(FX.shape, bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > FY) != (yj > FY)) & (FX < (xj - xi) * (FY - yi) / (yj - yi) + xi)
        j = i
    return on.reshape(N, SUB, N, SUB).mean((1, 3))


# The ship in panel pixels at rest, bow to the left, before she heels. sails: corners (x, row, how far the side to the next corner swells out), luff (foot and head of its leading edge), leech (foot and head of
# its after edge), tone, share of its height that the next sail's shadow takes. spars: from, to, step. rail, stem, stern: hand-laid points. people: column, row of the lowest part that shows, look, pose.
SHIP = {
    True: dict(
        wl=53, deck=46,
        sails=[
            ([(0.6, 38.0, 0.7), (15.2, 11.4, 0), (17.2, 11.4, -0.3), (5.0, 40.0, 0)], (0.6, 38.0, 15.2, 11.4), (5.0, 40.0, 17.2, 11.4), 0.3),
            ([(6.0, 40.0, 0.5), (15.7, 19.4, 0), (17.5, 19.4, -0.3), (10.6, 41.0, 0)], (6.0, 40.0, 15.7, 19.4), (10.6, 41.0, 17.5, 19.4), 0.2),
            ([(11.8, 41.0, 0.3), (15.9, 25.0, 0), (17.3, 25.0, -0.2), (17.4, 41.0, 0)], (11.8, 41.0, 17.0, 25.0), (17.6, 41.0, 18.5, 25.0), 0.0),
            ([(19.8, 41.0, 0.3), (20.0, 19.2, 0), (28.6, 14.0, 1.0), (28.4, 41.0, 0)], (19.8, 41.0, 20.0, 20.0), (29.0, 41.0, 28.8, 14.8), 0.0),
            ([(20.2, 8.4, 0), (28.0, 14.0, 0.3), (28.0, 14.4, 0), (20.0, 19.6, 0)], (20.0, 19.6, 20.2, 8.4), (29.0, 19.6, 29.0, 8.4), -0.3),
            ([(32.8, 42.0, 0.3), (33.0, 17.0, 0), (45.4, 8.2, 1.3), (50.4, 42.0, 0)], (32.8, 42.0, 33.0, 18.0), (51.0, 41.0, 45.4, 9.0), 0.0),
            ([(33.2, 3.4, 0), (44.4, 8.6, 0.4), (33.0, 17.6, 0)], (33.0, 17.6, 33.2, 3.4), (45.0, 17.6, 45.0, 3.4), -0.3)],
        spars=[((8.0, 44.6), (0, 39.6), 6.0), ((18.6, 47), (18.8, 7), 4.6), ((31.6, 48), (31.8, 1), 4.6), ((19.6, 41.5), (28.0, 41.5), 5.4), ((32.6, 42.5), (51.0, 42.5), 5.4),
               ((19.6, 19.4), (29.0, 13.6), 7.0), ((32.6, 17.4), (45.8, 7.8), 7.0)],
        rail=[(6, 44.0), (9, 45.0), (14, 46.2), (22, 47.3), (30, 47.6), (38, 47.0), (43, 46.0), (47, 45.0)], stem=[(6.0, 43.6), (8.0, 46.0), (9.8, 49.4), (10.8, 53.0), (11.0, 56.0)],
        stern=[(48.4, 44.4), (47.6, 47.6), (45.0, 50.4), (43.0, 53.0), (42.0, 56.0)],
        people=[(10, 46, 0, 'stand'), (14, 46, 1, 'turn'), (23, 47, 2, 'point'), (26, 48, 3, 'turn'), (34, 47, 4, 'stand'), (37, 48, 5, 'turn'), (43, 47, 6, 'stand')]),
    False: dict(
        wl=58, deck=51,
        sails=[
            ([(8.0, 45.8, 0.5), (23.4, 29.6, 0), (25.4, 29.6, -0.2), (12.2, 47.4, 0)], (8.0, 45.8, 23.4, 29.6), (12.2, 47.4, 25.4, 29.6), 0.3),
            ([(13.4, 47.4, 0.4), (23.8, 35.4, 0), (25.6, 35.4, -0.2), (17.8, 48.0, 0)], (13.4, 47.4, 23.8, 35.4), (17.8, 48.0, 25.6, 35.4), 0.2),
            ([(19.0, 48.0, 0.2), (24.0, 40.0, 0), (25.5, 40.0, -0.1), (25.0, 48.0, 0)], (19.0, 48.0, 24.6, 40.0), (25.0, 48.0, 26.0, 40.0), 0.0),
            ([(27.8, 48.0, 0.2), (28.0, 35.0, 0), (37.0, 30.6, 0.8), (36.6, 48.0, 0)], (27.8, 48.0, 28.0, 35.2), (37.2, 48.0, 37.0, 30.6), 0.0),
            ([(41.8, 49.0, 0.2), (42.0, 35.6, 0), (54.2, 28.9, 1.1), (57.8, 49.0, 0)], (41.8, 49.0, 42.0, 33.4), (58.2, 48.0, 54.2, 26.4), 0.0)],
        spars=[((16.0, 51.6), (7.2, 47.0), 6.0), ((26.6, 53), (26.8, 30), 4.6), ((40.6, 54), (40.8, 30), 4.6), ((27.6, 48.5), (36.4, 48.5), 5.4), ((41.6, 49.5), (58.6, 49.5), 5.4),
               ((27.6, 35.4), (37.4, 30.4), 5.6), ((41.6, 35.6), (55.2, 28.4), 5.6)],
        rail=[(14, 50.4), (17, 51.2), (22, 52.3), (29, 53.2), (37, 53.4), (45, 52.8), (50, 51.8), (53, 51.0)], stem=[(14.0, 50.0), (16.0, 52.4), (17.6, 55.4), (18.4, 58.0), (18.6, 61.0)],
        stern=[(54.4, 50.4), (53.6, 53.4), (51.2, 55.8), (49.4, 58.0), (48.4, 61.0)],
        people=[(18, 52, 0, 'stand'), (22, 52, 1, 'turn'), (32, 53, 2, 'point'), (35, 54, 3, 'turn'), (43, 53, 4, 'stand'), (46, 54, 5, 'turn'), (51, 53, 6, 'stand')]),
}

# the people from the hair down to the rail, the bow on their left: h hair, s skin, c coat, d the coat's shade
CREW = {'stand': ['hh', 'sh', 'cd', 'cd', 'cd'], 'turn': ['hh', 'hs', 'cd', 'cd', 'cd'], 'point': ['..hh', '..sh', 's.cd', '.ccd', '..cd'], 'rest': ['..hh', '..sh', '..cd', '..cd', '..cd']}
LOOKS = [dict(h=('me_moose', 1.6), s=('me_skin', 7.0), c=('me_oilskin', 6.6), d=('me_oilskin', 4.4)), dict(h=('me_moose', 0.6), s=('me_skin', 4.2), c=('me_red', 5.4), d=('me_red', 3.6)),
         dict(h=('me_moose', 4.6), s=('me_skin', 8.0), c=('me_white', 8.6), d=('me_white', 5.0)), dict(h=('me_moose', 1.0), s=('me_skin', 6.0), c=('me_teal', 6.6), d=('me_teal', 4.4)),
         dict(h=('me_moose', 2.6), s=('me_skin', 7.4), c=('me_red', 6.6), d=('me_red', 4.6)), dict(h=('me_moose', 0.4), s=('me_skin', 3.6), c=('me_oilskin', 7.8), d=('me_oilskin', 5.6)),
         dict(h=('me_moose', 7.2), s=('me_skin', 7.6), c=('me_berry', 5.4), d=('me_berry', 3.4))]


def lean(x, y, deck):
    """The column of a point of the rig once she heels."""
    return x + HEEL * max(0.0, deck - y)


def sail(T, pts, luff, leech, tone, deck, dy, ease_):
    """One sail of cream canvas: brightest along its leading edge, rounding away through rose cream to lilac at its after edge, in shade along the foot. ease_: 0 full, 1 easing: its shade reaches further in."""
    pts = [(lean(x, y, deck), y + dy, b) for x, y, b in pts]
    on = cover(bowed(pts)) >= 0.5
    (fx, fy, hx, hy), (gx, gy, kx, ky) = luff, leech
    y = YY - dy
    x0 = np.interp(y, [hy, fy], [lean(hx, hy, deck), lean(fx, fy, deck)])
    x1 = np.interp(y, [ky, gy], [lean(kx, ky, deck), lean(gx, gy, deck)])
    s = (XX - x0) / np.maximum(2.0, x1 - x0)
    t = np.clip((fy - y) / (fy - hy), 0, 1)
    s = s - 0.22 * np.sin(math.pi * t) + 0.08 + 0.10 * ease_                    # the belly carries the light further back half-way up
    v = np.select([s < 0.20, s < 0.40, s < 0.58, s < 0.74, s < 0.88], [9.4, 8.4, 7.2, 5.6, 4.0], 3.0)
    T.put(on, 'me_canvas', whole(np.where(y > fy - 1.5, np.minimum(v, 4.5), v - 0.8 * (y > fy - 2.5)) + tone, 2))


def spar(T, a, b, step, deck, dy):
    """A mast, boom, gaff or bowsprit, one pixel thick."""
    a, b = (lean(*a, deck), a[1]), (lean(*b, deck), b[1])
    n = math.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1]), 1))
    for i in range(n + 1):
        T.dot(math.floor(a[0] + (b[0] - a[0]) * i / n), math.floor(a[1] + (b[1] - a[1]) * i / n) + dy, 'me_wood', step)


def schooner(T, art, dy=0, ease_=0.0, points=True):
    """The whole ship, moved by dy whole rows: every part of her goes together. The sea is laid over her foot afterwards."""
    S = SHIP[art]
    wl, deck = S['wl'], S['deck']
    for a, b, step in S['spars'][:3]:
        spar(T, a, b, step, deck, dy)
    for pts, luff, leech, tone in S['sails']:
        sail(T, pts, luff, leech, tone, deck, dy, ease_)
    for a, b, step in S['spars'][3:]:
        spar(T, a, b, step, deck, dy)
    for x, foot, look, pose in S['people']:
        if pose == 'point':
            T.sprite(CREW['point' if points else 'rest'], x - 2, foot + dy, LOOKS[look])
        else:
            T.sprite(CREW[pose], x, foot + dy, LOOKS[look])
    # the hull: a varnished rail, a cream band, green planks and a red bottom
    cols = np.arange(N)
    rail = np.floor(curve(S['rail'], cols) + 0.5).astype(int)
    edge = {k: [float(np.interp(y + 0.5, [b for _, b in S[k]], [a for a, _ in S[k]])) for y in range(N)] for k in ('stem', 'stern')}
    bow = S['stem'][0][0]
    for y in range(min(rail[int(bow)], rail[int(S['stern'][0][0])]), wl + 2):
        for x in range(int(math.floor(edge['stem'][y] + 0.5)), int(math.floor(edge['stern'][y] + 0.5))):
            j = y - rail[x]
            if j < 0:
                continue
            lit = 1.2 if x < bow + 7 else 0.5 if x < bow + 14 else 0
            if j == 0:
                ink = ('me_canvas', 8.4 if lit else 7.4)
            elif y >= wl - 1:
                ink = ('me_red', 2.6 + lit)
            else:
                ink = ('me_spruce', (2.0 if j == 1 else 3.2 if y < wl - 2 else 2.4) + 1.2 * lit)
            T.dot(x, y + dy, *ink)


# ---- the sea

def wavy(x, y, wide, seed, laps=64):
    """Smooth noise that repeats every `laps` columns, so that a whole lap of drift closes the loop."""
    x = np.asarray(x, float) % laps
    a = x / laps
    return vn(x / wide, y, 1.0, seed) * (1 - a) + vn((x - laps) / wide, y, 1.0, seed) * a


def bay(T, art, p, on=None):
    """The water: pale toward the horizon, deep blue-green near us, with long low swells that run aft past the ship, 64 columns a loop."""
    P = PLAN[art]
    top = P['top']
    q = YY - top
    base = np.interp(q, *zip(*P['sea']))
    run = wavy(XX - 2 * p, YY * 0.9, 9.0, 21)
    s = base + np.where(run > 0.70, 0.6, np.where(run < 0.30, -0.6, 0)) * np.clip(q / 5, 0.3, 1)
    T.put((q >= 0) if on is None else on & (q >= 0), 'me_sea', whole(s, 2))


def whitecaps(T, marks, p, keep=None):
    """Short whitecaps, hand-laid (column at its height, row, length, pose of its height): each rises, breaks and melts over 9 poses while the sea carries it aft, a pixel a pose."""
    for x, y, long, at in marks:
        t = (p - at + BEATS // 2) % BEATS - BEATS // 2
        if abs(t) > 4:
            continue
        n = long - abs(t) * long / 5.0
        a = x + t - n / 2
        for c in range(int(math.floor(a + 0.5)), int(math.floor(a + n + 0.5))):
            if 0 <= c < N and (keep is None or keep[y, c]):
                T.dot(c, y, 'me_foam', 8.4 - 0.9 * abs(t) if abs(t) < 4 else 4.0)


def mirrored(T, art, p):
    """Her reflection in broken water: hand-laid pieces of green, red and cream that slip a pixel with the swell."""
    S = SHIP[art]
    for i, (x, down, long, ramp, step) in enumerate(PLAN[art]['mirror']):
        slip = int(round(math.sin(2 * math.pi * (p / BEATS + 0.19 * down))))
        for c in range(x + slip, x + slip + long):
            if 0 <= c < N and S['wl'] + down < N:
                T.dot(c, S['wl'] + down, ramp, step)


def bow_wave(T, art, p, dy):
    """White water: a curl at the stem that heaps up as she dips, a broken line of foam slipping aft along her side, and the wake astern."""
    S = SHIP[art]
    wl = S['wl']
    x = int(round(np.interp(wl, [b for _, b in S['stem']], [a for a, _ in S['stem']])))
    for j, row in enumerate(CURL[1 + dy]):
        for i, ch in enumerate(row):
            if ch in 'abc':
                T.dot(x - 6 + i, wl - len(CURL[1 + dy]) + 2 + j, 'me_foam', dict(a=9.4, b=7.4, c=5.0)[ch])
    end = int(round(np.interp(wl, [b for _, b in S['stern']], [a for a, _ in S['stern']])))
    for c in range(x + 5, N):
        u = (c - 2 * p) % 16
        out = c - end
        if out < 0:
            if u < 6 or u in (9, 10):
                T.dot(c, wl, 'me_foam', 7.6 if u < 5 else 5.6)
        else:
            if u < 9:
                T.dot(c, wl, 'me_foam', 7.4 if u < 7 else 5.4)
            if (u + 8) % 16 < 6 and out > 2:
                T.dot(c, wl + 2, 'me_foam', 6.0)


# the curl at the stem as she rises, rides level and dips: a white, b pale, c pale blue
CURL = {0: ['.....ab.....', '..abaaabb...', '.cbbabaabbc.'], 1: ['....aab.....', '.abaaaabbb..', 'cbbaabbaabbc'], 2: ['...aaab.....', '.baaaaabb...', 'abaabaaabbbc', '.cbbc.cbb...']}


# ---- harbour porpoises

# facing left: k near-black, s slate back, g grey side, w wet shine, e pale broken water
PORPOISE = {
    'nose': ['.....wwss......', '...gsssssss....', '..ggsssssssss..', 'eee........eee.'],
    'rise': ['.........k.....', '.....wwkkk.....', '...gssssssss...', '..ggsssssssss..', '.ee.........ee.'],
    'arch': ['.........k......', '.......kkk......', '.....wwwsss.....', '...gsssssssss...', '..ggssssssssss..', 'eee.........eee.'],
    'roll': ['........k.....', '......kkk.....', '....wwwsss....', '..gsssssssss..', 'eee......eeee.'],
    'sink': ['.......k...', '.....kkk...', '...wwssss..', 'eee.....eee'],
    'gone': ['....eeee....', '.eee....eee.'],
}
PORPOISE_INK = dict(k=('me_bay_porpoise', 0.2), s=('me_bay_porpoise', 1.8), g=('me_bay_porpoise', 5.6), w=('me_bay_porpoise', 7.4), e=('me_bay_glint', 4.6))
ROLL = ['nose', 'rise', 'arch', 'arch', 'roll', 'sink', 'gone', 'gone']
FORWARD = [1, 1, 0, 0, 1, 3, 4, 5]                    # so that the fin goes one pixel a pose, whichever drawing shows


def porpoise(T, x, foot, age):
    """One roll of a porpoise, `age` poses after its nose breaks the water: it goes a pixel forward (left) a pose, its back curving out of the water and under again."""
    if 0 <= age < len(ROLL):
        T.sprite(PORPOISE[ROLL[age]], x - 2 - age + FORWARD[age], foot, PORPOISE_INK)


# ---- the picture

G, C = 'me_spruce', 'me_bay_glint'          # her green planks and her cream sails in the water
PLAN = {
    True: dict(sky=[(0, 0.75), (12, 1.75), (26, 3.25), (36, 5.0), (41, 6.5)], top=41, sea=[(0, 4.8), (3, 4.2), (8, 3.4), (13, 3.2), (22, 2.8)],
               clouds=[(60, 21, [(-4, 2.0), (-1, 3.4), (3, 5.0)]), (3, 13, [(-4, 4.4), (1, 2.8), (5, 1.6)])],
               far=[(-2, 2.5), (4, 3.4), (10, 2.6), (17, 1.4), (22, 0)],
               trees=[(46, 6, 2.4), (50, 9, 3), (54, 13, 3.8), (58, 10, 3.4), (62, 15, 4.2), (67, 12, 4)], rock=[(42, 0), (44, 1), (48, 2), (53, 3), (57, 2), (63, 3)],
               mirror=[(12, 1, 9, G, 2.0), (24, 1, 13, G, 1.6), (15, 2, 10, G, 1.8), (32, 2, 9, G, 1.6), (21, 3, 5, C, 7.4), (36, 3, 8, C, 8.0), (29, 4, 5, C, 6.4), (42, 4, 7, C, 7.0), (19, 5, 4, C, 5.6), (37, 5, 5, C, 5.6)],
               caps=[(57, 58, 6, 2), (4, 49, 5, 7), (55, 46, 4, 12), (8, 61, 6, 9), (60, 62, 6, 30), (50, 60, 5, 27), (3, 55, 5, 24), (59, 49, 4, 28), (3, 45, 3, 18), (57, 44, 3, 5), (61, 53, 5, 13)],
               pod=[(5, 61, 30), (26, 63, 0), (45, 62, 4), (9, 61, 14), (29, 63, 17), (46, 62, 20)]),
    False: dict(sky=[(0, 2.4), (24, 2.6), (34, 3.6), (42, 5.0), (47, 6.25)], top=47, sea=[(0, 4.8), (3, 4.2), (8, 3.4), (13, 3.2), (22, 2.8)],
                clouds=[(57, 19, [(-5, 2.6), (-1, 4.6), (4, 3.4), (8, 2.2)]), (4, 33, [(-4, 3.4), (1, 2.6), (4, 1.6)])],
                far=[(-2, 2.5), (3, 3.4), (9, 2.6), (16, 1.4), (21, 0)],
                trees=[(54, 7, 2.6), (58, 10, 3), (62, 14, 3.8), (67, 12, 4)], rock=[(49, 0), (51, 1), (55, 2), (59, 3), (63, 2)],
                mirror=[(19, 1, 9, G, 2.0), (31, 1, 13, G, 1.6), (25, 2, 9, G, 1.8), (41, 2, 7, G, 1.6), (18, 3, 5, C, 7.0), (41, 3, 6, C, 8.0), (17, 5, 4, C, 5.6), (42, 5, 5, C, 6.0)],
                caps=[(6, 54, 5, 7), (60, 53, 4, 12), (58, 62, 5, 15), (6, 61, 5, 25), (4, 50, 3, 26)],
                pod=[(3, 61, 30), (27, 63, 0), (49, 63, 4), (5, 61, 14), (29, 63, 17), (50, 63, 20)]),
}


def ride(k):
    """Where the long swell carries the ship at frame k: whole rows, up (-1), level and down (1), once each a loop. She moves on the beat's third frame, when the sea holds still."""
    return -1 if 8 <= k < 20 else 1 if 29 <= k < 41 else 0


def scene(art, k=0):
    P, S = PLAN[art], SHIP[art]
    T = Tones()
    p = beat(k)
    top, wl, dy = P['top'], S['wl'], ride(k)
    sky(T, P['sky'], ramp='me_morning')
    for c in P['clouds']:
        cloud(T, *c)
    far_island(T, top, P['far'])
    wood(T, top + 1, P['trees'], P['rock'])
    uncross(T)
    bay(T, art, p)
    fog_band(T, top - 1, -4, 14, 1)
    B = Tones()
    schooner(B, art, dy, 0.5 - 0.5 * math.cos(2 * math.pi * ((p - 3) % BEATS) / BEATS), p <= 13 or p >= 30)
    whitecaps(T, P['caps'], p)
    over(T, B, YY < wl)
    mirrored(T, art, p)
    bow_wave(T, art, p, dy)
    for x, foot, at in P['pod']:
        porpoise(T, x, foot, (p - at) % BEATS)
    return T


def frame_at(k, art):
    im = np.zeros((N, N, 3))
    scene(art, k).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'schooner')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('me_morning', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
