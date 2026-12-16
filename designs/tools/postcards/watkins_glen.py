"""watkins-glen: the stone path behind the waterfall in Watkins Glen. New York series.

The picture. We stand low in the gorge and look up it. Two walls of thin dark layers, worn by the water into smooth shelves and hollows, close in on both sides of a winding slot of pale green leaf light.
On the left a stream slides in over a shelf to a notch, bends over the lip, strikes a small ledge and opens into a loose veil in front of a deep hollow. The path, warm pale stone with a low parapet, comes in on the left, passes behind the ribbon, climbs a flight of steps
and turns out of sight in the light. On the right the stream steps down through round green pools. Ferns and moss hang from the ledges, new leaves catch the sun at the top, one soft shaft falls on the
steps.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: a walker in red is about to go behind the water, one in yellow climbs the steps. The red one passes behind the
ribbon, dimly seen through it, comes out on the other side and climbs; the yellow one follows. A drop lets go of a fern and rings the near pool; the shaft of light breathes.

How the loop closes: the water slides 2 px a pose in a run of 16; a walker's lap is two loops, 1 px a pose, with a double half a lap away; the rest is a sine.

The face. The slot is widened into the clock's ground, plain leaf light in quarter steps, and the ledge, the ribbon and the path are laid out again below it. Nothing at x 10-54 above row 28 changes.

Helpers: plates and wall (layered, water-worn rock from hand-laid lines), pool (round pools in rings of rock), fern, moss, leaves, lay_path (path, steps and parapet from one line), stream and threads
(falling water), ribbon (source, lip, ledge, veil with gaps, foot), walkers (three sizes along the path), ring and drops.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'watkins-glen'
FRAMES, SPEED = 48, 200
META = {"title": "Watkins Glen", "category": "nature",
        "description": "A stone path climbs through the narrow curves of Watkins Glen and slips behind a ribbon of falling water, ferns dripping, green "
                       "light on wet rock. #newyork #watkinsglen #pixelart"}
TEXT = ('#43102A', '#062C3C')         # the series' day pair: a wine-brown clock, a harbour-teal date

# The series' ramps (from brooklyn_bridge_dawn.py): shadow .. full light, 11 steps (0-10); then this design's own.
pk.register_ramps({
    # falling white water and foam: deep blue-green (0-1), blue (2-4), pale blue (5-6), white (7-8), sunlit white (9-10)
    'ny_foam': pk.make_ramp(['#2C6088', '#5490B4', '#8CBCD4', '#C0DEE8', '#E8F4F0', '#FFFBEA']),
    # pale stone and granite: violet shade (0-2), mauve (3-4), rose stone (5-6), honey (7-8), sunlit cream (9-10)
    'ny_stone': pk.make_ramp(['#3A2C64', '#64487E', '#9A688A', '#D0927E', '#F6C07C', '#FFECB4']),
    # fern and moss: deep teal (0-1), moss shade (2-3), moss (4-5), bright fern (6-8), wet light (9-10)
    'ny_fern': pk.make_ramp(['#0C2C40', '#185044', '#36803C', '#78B03C', '#C4DC5C', '#F6F6AC']),
    # new leaf, street trees in June: blue-green shade (0-2), leaf (3-5), new leaf (6-7), light through it (8-10)
    'ny_leaf': pk.make_ramp(['#0E3A4C', '#146450', '#2C9048', '#6CBC44', '#BCDC54', '#F8F2A0']),
    # weathered wood and planks: violet-brown (0-2), brown (3-4), warm plank (5-6), pale plank (7-8), cream (9-10)
    'ny_wood': pk.make_ramp(['#281844', '#4E2E52', '#844E54', '#B87E5E', '#E8B880', '#FFECBE']),
    # black iron, fire escapes and rails: ink (0-2), blue-violet iron (3-5), worn edge (6-7), warm edge (8-10)
    'ny_iron': pk.make_ramp(['#0E0E2C', '#1E2048', '#363C6C', '#625E90', '#B08894', '#FFD49C']),
    # painted steel and boat hulls: navy (0-2), harbour blue (3-5), pale blue (6-7), warm edge (8-10)
    'ny_steel': pk.make_ramp(['#14204C', '#244678', '#3C72A4', '#78AACC', '#C8D8E6', '#FFF4DA']),
    # tomato red: wine (0-1), deep red (2-3), tomato (4-6), orange-red light (7-8), shine (9-10)
    'ny_tomato': pk.make_ramp(['#4C1038', '#9A1C34', '#DC3028', '#FA5C34', '#FF9C64', '#FFE4C0']),
    # yellow flowers (marigold, sunflower): russet (0-1), orange (2-4), marigold (5-6), yellow (7-8), pale (9-10)
    'ny_marigold': pk.make_ramp(['#8C3428', '#D8641C', '#FA961C', '#FFC42C', '#FFE468', '#FFF8C0']),
    # the glen's wet layered rock in green light: ink blue (0-2), blue slate (3-4), wet blue-green (5-6), green light (7-8), pale glint (9-10)
    'ny_watkins_rock': pk.make_ramp(['#0E1A40', '#18365A', '#2A5E70', '#54987E', '#A8D08C', '#F2F6C4']),
    # leaf light in the slot: deep leaf (0-2), fresh green (3-5), pale green (6-8), cream (9-10)
    'ny_watkins_glow': pk.make_ramp(['#4C9460', '#80BE68', '#AEDA84', '#D0ECA4', '#E8F6C4', '#FAFADC']),
    # the path's warm pale stone: violet shade (0-2), mauve (3-4), rose-grey (5-6), honey (7-8), cream (9-10)
    'ny_watkins_path': pk.make_ramp(['#28305C', '#54507C', '#92808C', '#CCAE92', '#F2DCAC', '#FFF6D6']),
    # round pools: deep green-blue (0-2), bottle green (3-4), jade (5-6), pale shine (7-10)
    'ny_watkins_pool': pk.make_ramp(['#0A2444', '#0E4858', '#187468', '#48AC88', '#A4E0BC', '#F2FCE4']),
})
FINE = ('ny_watkins_glow',)           # laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)




# ---- the gorge

def plates(T, on, lines, body, light, deep=1.5, ramp='ny_watkins_rock', edge=2.1):
    """Rock in thin water-worn layers. lines: the upper edge of every layer, top first, each hand-laid (column, row) points right across the mask; body: one tone for each layer, the first for the rock
    above the first line. A layer has a lit wet edge, a body that darkens downward and a deep shade under it. light: steps added per pixel."""
    L = [np.full((N, N), -99.0)] + [np.round(curve(l, XX)) for l in lines] + [np.full((N, N), 99.0)]
    for i, (a, b) in enumerate(zip(L, L[1:])):
        here = on & (YY >= a) & (YY < b)
        d, h = YY - a, np.maximum(1, np.minimum(b, 70) - np.maximum(a, -6))
        s = body[i] + light - 1.3 * np.clip(d / h, 0, 1)
        s = np.where(d == 0, body[i] + edge + 1.25 * light, s)
        s = np.where((YY == b - 1) & (h > 2), body[i] - deep + 0.3 * light, s)
        T.put(here, ramp, whole(np.clip(s, 0.2, 9.4), 1))


def wall(edge, side, lines, jut):
    """The mask of a wall whose outline toward the slot is `edge`, hand-laid (row, column) points; side -1: the wall is on the left. Each layer ends at its own column (jut), its lower corner cut."""
    e = curve(edge, YY)
    L = [np.full((N, N), -99.0)] + [np.round(curve(l, XX)) for l in lines] + [np.full((N, N), 99.0)]
    for i, (a, b) in enumerate(zip(L, L[1:])):
        here = (YY >= a) & (YY < b)
        e = e + here * (-side * jut[i] + side * 1.0 * (YY == b - 1))
    return XX <= np.round(e) if side < 0 else XX >= np.round(e)


def scoops(marks):
    """The broad form of the rock: hollows worn by the water, each (x, row, half width, half height, depth): dark under its upper rim, light gathered on its lower one."""
    s = np.zeros((N, N))
    for x, y, rx, ry, deep in marks:
        u, v = (XX - x) / rx, (YY - y) / ry
        s = s - deep * np.exp(-u * u - v * v) + 0.8 * deep * np.exp(-u * u - ((YY - y - 1.5 * ry) / (0.6 * ry)) ** 2)
    return s


def pool(T, cx, cy, rx, ry, far, near, rings=2):
    """A round pool worn into the rock: rings of stepped stone about it, dark on the far side and lit on the near one; the water dark under its far rim and paler toward us."""
    for i in range(rings, 0, -1):
        r = np.hypot((XX - cx) / (rx + 0.6 + 2.6 * i), (YY - cy + 0.5 * i) / (ry + 0.2 + 1.5 * i))
        under = np.hypot((XX - cx) / (rx + 0.6 + 2.6 * i), (YY - cy + 0.5 * i - 1) / (ry + 0.2 + 1.5 * i))
        low = YY > cy
        T.put(r <= 1, 'ny_watkins_rock', np.where(low, 4.0, 2.0 + 0.6 * i))
        T.put((r > 1) & (under <= 1) & low, 'ny_watkins_rock', 6.4 - 0.8 * i)
        T.put((r <= 1) & (np.hypot((XX - cx) / (rx + 0.6 + 2.6 * i), (YY - cy + 0.5 * i + 1) / (ry + 0.2 + 1.5 * i)) > 1) & (YY < cy), 'ny_watkins_rock', 5.0)
    on = np.hypot((XX - cx) / rx, (YY - cy) / ry) <= 1
    u = (YY - cy) / ry
    T.put(on, 'ny_watkins_pool', whole(far + (near - far) * (u + 1) / 2, 1))
    return on


def fern(T, x, y, ribs, ramp='ny_fern'):
    """A clump of fern: fronds, far ones first, each (column and row of its tip from the crown, how high it arches, tone): one arching pale rib, pointed leaflets hanging below it on every second pixel
    and short ones above, shrinking toward the tip."""
    for dx, dy, arch, tone in ribs:
        n = int(6 * math.hypot(dx, dy)) + 6
        path = []
        for i in range(n + 1):
            t = i / n
            q = (int(round(x + dx * t)), int(round(y + dy * t - arch * 4 * t * (1 - t))))
            if not path or path[-1][0] != q:
                path.append((q, t))
        for j, (q, t) in enumerate(path):
            a, b = path[max(0, j - 1)][0], path[min(len(path) - 1, j + 1)][0]
            steep = abs(b[1] - a[1]) > 1.2 * abs(b[0] - a[0])
            out = 1 if dx > 0 else -1
            if j % 2 and 0.05 < t < 0.95:
                for k in range(1, 3 if t < 0.72 else 2):
                    T.dot(q[0] - (out * k if steep else 0), q[1] + (0 if steep else k), ramp, tone - 0.8 * k - 0.4)
            elif 0.12 < t < 0.8:
                T.dot(q[0] + (out if steep else 0), q[1] - (0 if steep else 1), ramp, tone - 0.4)
        for q, t in path:
            T.dot(q[0], q[1], ramp, tone + 1.0)


def moss(T, patches, ramp='ny_fern'):
    """Moss on the lips of the ledges: patches of (first column, last column, row of the lip, longest, tone, seed), ragged tongues of unlike length, bright on top and dark at their ends."""
    for a, b, row, long, tone, seed in patches:
        for x in range(a, b + 1):
            y0 = int(round(row[0] + (row[1] - row[0]) * (x - a) / max(1, b - a))) if isinstance(row, tuple) else row
            edge = min(1.0, (min(x - a, b - x) + 1) / 2.5)
            h = float(_hash(x, 0, seed))
            n = int(round(0.4 + (long - 0.4) * edge * h * h * 1.3)) if h > 0.16 else 0
            for j in range(n):
                T.dot(x, y0 + j, ramp, tone + float(_hash(x // 2, 1, seed)) - 1.5 * j)


def leaves(T, clumps, ramp='ny_leaf'):
    """New leaves with the sun in them: clumps of (x, row, half width, half height, tone), far ones first, each a ragged mass of 2 px dabs, lighter toward the slot's light above."""
    for i, (x, y, rx, ry, tone) in enumerate(clumps):
        u, v = (XX - x) / rx, (YY - y) / ry
        on = np.hypot(u, v) < 0.78 + 0.8 * (vn(XX, YY, 1.6, 60 + i) - 0.4)
        s = tone - 1.5 * v + 2.4 * (vn(XX, YY, 1.5, 80 + i) - 0.5)
        T.put(on, ramp, whole(np.clip(s, 1, 9.5), 1))


PLAN = {
    True: dict(
        glow=[(0, 9.4), (10, 8.4), (20, 7.0), (30, 5.0)],
        far=[(0, 28), (4, 29), (8, 34.6), (12, 38.4), (16, 39.4), (20, 38.6), (24, 39.6), (27, 42.4), (30, 44), (34, 46), (64, 46)],
        farlines=[[(20, 4), (34, 8), (48, 9)], [(20, 10), (34, 14), (48, 15)], [(20, 16), (34, 20), (48, 21)], [(20, 22), (34, 26), (48, 26)]],
        left=[(0, 24), (5, 25), (9, 31), (12, 33.5), (15, 33), (19, 30), (24, 32), (28, 36), (34, 41), (64, 41)],
        leftlines=[[(0, 0), (10, 4.6), (22, 5.6), (44, 2)], [(0, 6), (11, 10), (24, 10.2), (44, 7)], [(0, 13), (12, 15.4), (24, 14.2), (44, 11.6)], [(0, 60), (64, 60)]],
        leftbody=[3.4, 3.6, 4.4, 2.4, 3], leftjut=[0, 0, 1, 0, 0],
        hollow=dict(top=[(0, 20), (8, 18.6), (20, 17), (30, 17), (36, 22), (41, 31), (64, 31)], lines=[[(0, 27), (14, 23), (24, 23), (44, 30)], [(0, 34), (14, 30), (24, 29.6), (44, 33)]], body=[0.8, 1.2, 1.8]),
        right=[(0, 52), (5, 53), (10, 49), (14, 46), (18, 45), (21, 47), (25, 52), (30, 52), (34, 48), (39, 47), (44, 50), (50, 57), (56, 65), (64, 72)],
        rightlines=[[(40, 3), (52, 4.4), (63, 1)], [(40, 10), (48, 11), (56, 10), (63, 6)], [(40, 15), (48, 16.4), (56, 15.4), (63, 11)], [(40, 20), (48, 21), (56, 20), (63, 16)],
                    [(40, 26), (50, 27), (57, 26), (63, 22)], [(40, 32), (50, 32), (57, 32), (63, 28)], [(40, 37), (48, 37), (56, 38), (63, 35)], [(44, 43), (52, 44), (63, 43)], [(44, 50), (54, 51), (63, 50)]],
        rightbody=[3.6, 4.2, 5, 4.4, 1.6, 2.0, 4.6, 3.6, 2.6, 2.4], rightjut=[0, 0, 0, 1, 0, 0, 1, 0, 0, 0],
        scoops=[(12, 7, 14, 3, 0.8)],
        base=dict(top=[(0, 50), (12, 46), (26, 43), (36, 38), (42, 33), (50, 34), (64, 40)], lines=[[(0, 56), (12, 52), (24, 48), (42, 40), (64, 44)]], body=[4.4, 3.0]),
        path=[(-3, 49, 5), (4, 46.6, 4), (11, 43, 3.4), (17, 41, 3), (27, 40, 3), (37, 31.8, 2), (44, 27.6, 1.4)], stairs=(27, 38),
        fall=dict(source=[(5, 7, 10), (6, 8, 13), (7, 10, 16), (8, 13, 18), (9, 16, 20), (10, 17, 21)], leap=[(11, 18, 21), (12, 18, 20), (16, 18, 21), (20, 17, 21), (22, 18, 23)],
                  ledge=[(22, 12, 20, 6.4), (23, 11, 21, 4.0), (24, 14, 20, 2.4)],
                  veil=[(23, 19, 24), (25, 20, 24), (28, 20, 25), (31, 19, 25), (35, 19, 26), (39, 18, 26), (41, 18, 25), (44, 19, 25), (46, 18, 26), (48, 18, 27), (50, 17, 26), (51, 16, 26)],
                  gaps=[(22, 26, 32), (24, 30, 38), (20, 35, 37), (25, 47, 49)], foot=(21.4, 51.6)), pools=[(46, 38.6, 4.6, 1.5, 3, 6, 1), (40, 47, 8, 1.9, 3, 6, 1), (21, 52, 10, 2.4, 2, 5, 1), (45, 59.4, 15, 3.6, 1.4, 4.4, 2)],
        spills=[[(33, 47, 49), (37, 46.4, 49)], [(40, 43, 45), (42, 42.4, 45), (45, 42, 45)], [(49, 36, 38.4), (51, 35, 38.4), (55, 34.4, 38.4)]],
        ferns=[(5, 16, [(-6, 5, 1.6, 3.6), (3, 6, 0.6, 4), (10, 4, 2.6, 5.2)]), (24, 14, [(3, 7, 0.6, 4), (8, 3, 1.6, 5.2)]), (64, 19, [(-9, 9, 1.6, 3.8), (-16, 5, 3, 5.6)]),
               (1, 64, [(15, -2, 4, 4), (12, -8, 4, 5), (3, -13, 1, 4.6), (7, -11, 3, 6)])],
        moss=[(0, 4, 9, 3, 5.6, 1), (23, 28, 14, 2, 4.6, 11), (10, 14, 10, 3, 5.4, 2), (24, 31, (47, 44), 2, 4.6, 5), (52, 59, (39, 37), 3, 4.8, 6)],
        leaves=[(3, 1, 8, 4, 5), (14, 0, 7, 4, 6), (22, 1, 6, 3.4, 7.4), (62, 1, 7, 5, 5.4), (54, 0, 6, 4, 7.2), (28, -1, 5, 2.6, 8.2)],
        shaft=((45, -2), (26, 41), 2.6, 2.4, 4), drop=(51, 21, 59, 7), shine=[(58, 37, 5, 5.6), (60, 35, 7, 6.2), (62, 40, 4, 6.6), (47, 44, 3, 6.6)],
    ),
    False: dict(
        glow=[(0, 8.75), (12, 7.5), (24, 6.25), (32, 5.5), (38, 4.5)],
        far=[(0, 8), (22, 8), (25, 24), (28, 33), (32, 39.5), (35, 42), (38, 42), (42, 44), (64, 44)],
        farlines=[[(0, 22), (30, 24), (48, 25)], [(20, 27), (34, 30), (48, 31)], [(20, 32), (34, 35), (48, 36)]],
        left=[(0, 11), (6, 12), (11, 10), (16, 9.6), (21, 12), (24, 19), (27, 29), (29, 32), (32, 30.6), (36, 29), (40, 34), (44, 40), (64, 40)],
        leftlines=[[(0, 5), (8, 6.4), (16, 6)], [(0, 11), (8, 12.6), (16, 12)], [(0, 17), (8, 18.4), (16, 18), (34, 18)], [(0, 23), (10, 24.4), (20, 24), (34, 25)], [(0, 27), (12, 28), (24, 27), (34, 27)],
                   [(0, 64), (64, 64)]],
        leftbody=[3.4, 4, 3, 3, 3.6, 4.4, 3], leftjut=[0, 0, 0, 0, 0, 1, 0],
        hollow=dict(top=[(0, 33), (8, 32), (20, 31), (28, 31), (34, 34), (40, 39), (64, 39)], lines=[[(0, 37), (14, 35), (24, 35), (44, 39)], [(0, 42), (14, 39), (24, 39), (44, 42)]], body=[0.8, 1.2, 1.8]),
        right=[(0, 53), (5, 54), (10, 51), (14, 50), (19, 51), (23, 53), (27, 50), (31, 46.4), (34, 46), (38, 49), (42, 51), (47, 48), (51, 50), (56, 57), (60, 66), (64, 72)],
        rightlines=[[(46, 5), (54, 5.6), (63, 3)], [(46, 11.4), (54, 12), (63, 9)], [(46, 16.4), (54, 17.4), (63, 14)], [(46, 22), (54, 23), (63, 20)], [(44, 28.4), (50, 29), (57, 28), (63, 25)],
                    [(44, 33), (50, 33), (57, 32.4), (63, 30)], [(44, 37), (50, 38), (57, 36), (63, 33)], [(44, 44), (50, 44), (57, 43), (63, 40)], [(44, 49), (52, 50), (63, 48)], [(44, 55), (54, 56), (63, 55)]],
        rightbody=[3.6, 4.4, 3.4, 2.6, 2.4, 4.8, 4.4, 1.8, 4.2, 2.8, 2.4], rightjut=[0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
        scoops=[],
        base=dict(top=[(0, 54), (12, 51), (26, 49), (36, 44), (42, 39), (50, 40), (64, 46)], lines=[[(0, 60), (12, 57), (24, 53), (42, 46), (64, 50)]], body=[4.4, 3.0]),
        path=[(-3, 53, 4), (4, 51, 3.6), (11, 48.4, 3), (17, 47, 3), (26, 46, 2.6), (36, 38.4, 2), (43, 34.6, 1.4)], stairs=(26, 37),
        calm=28, fall=dict(source=[(23, 3, 8), (24, 5, 11), (25, 8, 15), (26, 12, 18), (27, 16, 20)], leap=[(28, 17, 20), (29, 17, 19), (32, 17, 20), (35, 16, 20), (36, 17, 22)],
                  ledge=[(36, 11, 19, 6.4), (37, 10, 20, 4.0), (38, 13, 19, 2.4)],
                  veil=[(37, 18, 23), (39, 19, 23), (42, 19, 24), (45, 18, 24), (47, 18, 25), (49, 17, 24), (52, 18, 25), (54, 17, 25), (56, 16, 24)],
                  gaps=[(21, 39, 42), (23, 43, 49), (19, 46, 48)], foot=(20.4, 56.6)), pools=[(46, 43.6, 4.4, 1.4, 3, 6, 1), (40, 51, 7.6, 1.8, 3, 6, 1), (20, 57, 10, 2.2, 2, 5, 1), (46, 61.4, 14, 2.8, 1.4, 4.4, 2)],
        spills=[[(39, 47, 49), (42, 46.4, 49)], [(44, 43, 45), (46, 42.4, 45), (49, 42, 45)], [(53, 36, 38.4), (55, 35, 38.4), (58, 34.4, 38.4)]],
        ferns=[(4, 30, [(-6, 5, 1.6, 3.6), (3, 6, 0.6, 4), (10, 4, 2.4, 5.2)]), (23, 29, [(3, 6, 0.6, 4), (8, 3, 1.4, 5.2)]), (64, 37, [(-8, 8, 1.4, 3.8), (-14, 4, 2.8, 5.6)]),
               (0, 65, [(13, -2, 3, 4), (9, -7, 3, 5), (3, -9, 1, 6)])],
        moss=[(0, 8, (11, 12), 3, 5.6, 1), (22, 27, 29, 2, 4.6, 11), (9, 14, (28, 28), 3, 5.4, 2), (55, 63, (17, 12), 3, 5.8, 3), (52, 59, (45, 43), 3, 4.8, 6)],
        leaves=[(3, 1, 8, 4, 5), (12, 0, 6, 2.6, 6.4), (62, 1, 7, 5, 5.4), (54, 0, 7, 3.4, 7), (19, -1, 5, 2.4, 7.8), (46, -1, 5, 2.4, 8.2)],
        shaft=((38, 20), (24, 48), 2.6, 2.4, 29), drop=(52, 39, 61, 7), shine=[(61, 38, 5, 5.6), (63, 41, 4, 6.2), (51, 44, 3, 6.6)],
    ),
}

# walkers heading right, at three sizes: h hair, s skin, c jacket, d its shade, t near leg, q far leg
WALK = {'near': [['.hh.', '.hs.', '.cc.', 'dcc.', 'dccs', '.qt.', '.qt.', 'q..t'], ['.hh.', '.hs.', '.cc.', 'dcc.', 'dcs.', '.tq.', '.tt.', '.t.q']],
        'mid': [['.hs', '.cc', 'dcc', '.tq', 't.q'], ['.hs', '.cc', 'dcc', '.tq', '.tq']],
        'far': [['h', 'c', 'c', 't']] * 2}
LOOKS = [dict(h=('ny_wood', 6.6), s=('ny_wood', 8.4), c=('ny_tomato', 5.4), d=('ny_tomato', 3), t=('ny_steel', 5.0), q=('ny_steel', 3.2)),
         dict(h=('ny_wood', 4.6), s=('ny_wood', 7.6), c=('ny_marigold', 7.6), d=('ny_marigold', 4.6), t=('ny_steel', 4.4), q=('ny_steel', 3.0))]


def path_at(P):
    """For every column: the back row of the path and how many rows deep it is."""
    s = P['path']
    return np.round(curve([(x, r) for x, r, _ in s], XX)), np.maximum(1, np.round(np.interp(XX, [x for x, _, _ in s], [q for _, _, q in s])))


def lay_path(T, P):
    """The path: pale worn stone, a flight of steps, a low parapet of plain blocks on the side of the drop."""
    top, w = path_at(P)
    on = XX <= P['path'][-1][0]
    a, b = P['stairs']
    st = (XX >= a) & (XX <= b)
    T.put(on & (YY >= top) & (YY < top + w), 'ny_watkins_path', np.where(YY == top, 5.4, 6.8))
    T.put(on & st & (YY >= top) & (YY < top + w), 'ny_watkins_path', np.where((XX - a) % 3 == 0, 4.0, 8.0))
    cap = top + w
    h = np.maximum(1, w - (w > 3))
    T.put(on & (YY == cap), 'ny_watkins_path', 9.0)
    T.put(on & (YY > cap) & (YY <= cap + h), 'ny_watkins_path', whole(4.2 + 2.4 * (_hash(np.floor((XX + 2 * ((YY - cap) % 2)) / 3), YY - cap, 3) - 0.5), 2))
    T.put(on & (YY == cap + h + 1), 'ny_watkins_rock', 0.8)


_STILL = {}


def still(art):
    """What never moves."""
    if art in _STILL:
        return _STILL[art]
    P, T = PLAN[art], Tones()
    T.put(YY < N, 'ny_watkins_glow', whole(np.interp(YY, *zip(*P['glow'])), 4))
    el, er, ef = curve(P['left'], YY), curve(P['right'], YY), curve(P['far'], YY)
    form = scoops(P['scoops'])

    def near(d, up=2.7, r=6.0):
        return up * np.exp(-np.maximum(0, d) / r)
    F = wall(P['far'], -1, P['farlines'], [0] * 6)
    plates(T, F, P['farlines'], [5] * 6, near(ef - XX, 1.6, 4) + 0.4, deep=1.0, edge=1.4)
    R = wall(P['right'], 1, P['rightlines'], P['rightjut'])
    plates(T, R, P['rightlines'], P['rightbody'], near(XX - er) * (YY < 46) + form)
    L = wall(P['left'], -1, P['leftlines'], P['leftjut'])
    plates(T, L, P['leftlines'], P['leftbody'], near(el - XX) + form)
    H = P['hollow']
    plates(T, L & (YY >= np.round(curve(H['top'], XX))), H['lines'], H['body'], 0.9 * near(el - XX) - 0.3, deep=0.6, edge=1.4)
    B = P['base']
    plates(T, (YY >= np.round(curve(B['top'], XX))) & (XX < er + 1), B['lines'], B['body'], 1.0 * np.exp(-((XX - 40) / 14) ** 2))
    leaves(T, P['leaves'])
    moss(T, P['moss'])
    for q in P['pools']:
        pool(T, *q)
    for row, x, long, tone in P['shine']:                  # the slot's light lying on the water
        for q in range(x, x + long):
            T.dot(q, row, 'ny_watkins_pool', tone)
    lay_path(T, P)
    for x, y, ribs in P['ferns']:
        fern(T, x, y, ribs)
    P['nolift'] = F & ~L & ~R
    _STILL[art] = T
    return T


def threads(T, on, x0, p, seed, light, ramp='ny_foam'):
    """Falling water inside a mask: threads one pixel wide of unlike tones, each with its own phase, sliding 2 px a pose in a run of 16."""
    lane = XX - x0
    wave = np.cos(2 * math.pi * ((YY - 2 * p + np.floor(_hash(lane, 0, seed) * 16)) % 16) / 16)
    T.put(on, ramp, whole(np.clip(light + 4.0 * (_hash(lane, 1, seed) - 0.5) + 0.9 * wave, 1, 9.6), 2))


def stream(T, edges, p, seed, light):
    """A small spill between hand-laid edges, rows of (row, first column, last column), and the pale water where it lands."""
    rows, lo, hi = zip(*edges)
    on = (YY >= rows[0]) & (YY <= rows[-1]) & (XX >= np.round(np.interp(YY, rows, lo))) & (XX <= np.round(np.interp(YY, rows, hi)))
    threads(T, on, math.floor(min(lo)), p, seed, light)
    c, wide = (lo[-1] + hi[-1]) / 2, hi[-1] - lo[-1]
    breathe = 0.5 * math.sin(2 * math.pi * p / BEATS + seed)
    T.put(np.hypot((XX - c + 0.35 * wide + 0.5) / (0.8 * wide), (YY - rows[-1] - 1) / 0.5) <= 1, 'ny_watkins_pool', whole(7.0 + breathe, 2))


def held(edges):
    """The mask between hand-laid edges, each (row, first, last column) holding until the next one, so that the two sides never step together more than they are drawn to."""
    on = np.zeros((N, N), bool)
    for (y, a, b), y1 in zip(edges, [e[0] for e in edges[1:]] + [edges[-1][0] + 1]):
        on[y:y1, a:b + 1] = True
    return on


def ribbon(T, F, p, calm):
    """The fall. A stream slides in over the shelf to a notch, bends over the lip, drops in a narrow tongue, strikes a small ledge and is thrown sideways, and opens into a loose veil with gaps in it; where it
    lands, a low ragged spread of foam and one ring. Returns the mask of the falling water."""
    q = np.where(YY < calm, 0, p)
    breathe = math.sin(2 * math.pi * p / BEATS)
    src, leap, veil = held(F['source']), held(F['leap']), held(F['veil'])
    for dy, tone in ((1, 1.2), (-1, 6.6)):                 # the bed it has cut: dark under it, a wet mossy bank above
        side = np.roll(src, dy, 0) & ~src & ~leap
        T.put(side, 'ny_watkins_rock' if dy > 0 else 'ny_fern', tone - 0.8 * (dy < 0) * (XX % 3 == 0))
    first = F['source'][0][1]
    T.put(src, 'ny_foam', whole(np.clip(4.0 + 0.24 * (XX - first) + 0.9 * np.cos(2 * math.pi * (XX - 2 * q) / 16), 1, 8), 2))
    for y, a, b, tone in F['ledge']:
        T.put((YY == y) & (XX >= a) & (XX <= b), 'ny_watkins_rock', tone)
    y, a, _, _ = F['ledge'][0]
    T.put((YY == y) & (XX >= a + 1) & (XX <= a + 2), 'ny_fern', 5.5)
    lip = F['leap'][0][0]
    lane = XX - F['leap'][0][1]
    wave = np.cos(2 * math.pi * ((YY - 2 * q + np.floor(_hash(lane, 0, 4) * 16)) % 16) / 16)
    s = 7.6 + np.array([-1.6, 0.8, 0.2, -1.2, -2.0, -2.4, -2.0])[np.clip(lane + 1, 0, 6).astype(int)] + 0.8 * wave + 0.9 * (YY <= lip + 1)
    T.put(leap, 'ny_foam', whole(np.clip(s, 2, 9.6), 2))
    for x, y0, y1 in F['gaps']:                            # the dark shows through, each gap a pixel wide and of its own length
        veil &= ~((XX == x) & (YY >= y0) & (YY <= y1))
    row0 = F['veil'][0][0]
    lane = np.clip(XX - min(e[1] for e in F['veil']), 0, 11).astype(int)      # upright threads of unlike tones, the edges thinner and bluer, calmer toward the foot
    wave = np.cos(2 * math.pi * ((YY - 2 * p + np.floor(_hash(lane, 3, 6) * 16)) % 16) / 16)
    tone = np.array([4.8, 5.6, 6.8, 8.4, 8.0, 6.0, 7.2, 6.4, 5.0, 4.6, 4.4, 4.2])[lane]
    low = ease((YY - row0 - 12) / 14)
    s = tone + low * 0.45 * (6.6 - tone) + 0.9 * wave
    T.put(veil, 'ny_foam', whole(np.clip(s, 2, 9.4), 2))
    cx, cy = F['foot']
    r = np.hypot((XX - cx - 0.8) / 7.4, (YY - cy - 0.6) / 1.9) + 0.75 * (vn(XX / 1.7, YY, 1.5, 31) - 0.5)
    T.put((r < 1) & (YY > cy - 0.5), 'ny_watkins_pool', whole(8.0 - 2.0 * np.clip(r, 0, 1) + 0.4 * breathe, 2))
    for i, (dx, dy, rx, ry, tone) in enumerate(((-3.6, -0.2, 2.0, 1.0, 5.2), (4.6, 0.2, 2.6, 0.9, 5.0), (2.4, -1.2, 1.7, 1.3, 6.2), (-1.0, 0.0, 2.2, 1.1, 7.4))):     # low mist, each puff its own size
        T.put(np.hypot((XX - cx - dx) / rx, (YY - cy - dy) / ry) <= 1, 'ny_foam', whole(tone + 0.5 * math.sin(2 * math.pi * p / BEATS + 2 * i), 2))
    for a, b, dy, tone in ((-8, -3, 2, 6.4), (-2, 5, 3, 7.0), (6, 9, 2, 6.0)):              # one ring, its near side only
        T.put((YY == math.floor(cy) + dy) & (XX >= round(cx) + a) & (XX <= round(cx) + b), 'ny_watkins_pool', whole(tone + 0.5 * breathe, 2))
    return leap | veil


def water(T, P, p):
    """The stream stepping down from pool to pool, then the fall in front of the path. Returns the fall's mask."""
    for i, edges in enumerate(P['spills']):
        stream(T, edges, p, 20 + i, 6.4)
    return ribbon(T, P['fall'], p, P.get('calm', 0))


def place(P, q):
    """Where a walker is at pose q of a lap of 64: column, row of the feet, size."""
    x = q - 4
    s = P['path']
    top = int(np.round(curve([(a, r) for a, r, _ in s], np.array(float(x + 1)))))
    w = max(1, int(round(np.interp(x + 1, [a for a, _, _ in s], [c for _, _, c in s]))))
    return x, top + w - 1, 'near' if x < P['stairs'][0] else 'mid' if x < P['stairs'][1] else 'far'


def walkers(T, P, p):
    for look, at in ((1, 33), (0, 13)):
        for q in ((p + at + 32) % 64, (p + at) % 64):
            x, foot, size = place(P, q)
            if x <= P['path'][-1][0]:
                T.sprite(WALK[size][q % 2], x - 1, foot, LOOKS[look])


def ring(T, x, y, age):
    """A ring spreading from a drop: a near and a far arc, open at both sides, fading as it grows."""
    rx = 1.2 + 0.62 * age
    for q in range(int(-rx), int(rx) + 1):
        if abs(q) < 0.8 * rx + 0.4:
            h = 0.3 * math.sqrt(max(0, rx * rx - q * q))
            for side, tone in ((-1, 6.2), (1, 7.2)):
                T.dot(x + q + (side < 0) * 0, y + side * max(1, round(h)), 'ny_watkins_pool', tone - 0.28 * age)


def drops(T, P, p):
    """A drop lets go of the fern, falls 3 px a pose and rings the pool."""
    x, y0, y1, start = P['drop']
    t = (p - start) % BEATS
    long = int(math.ceil((y1 - y0) / 3))
    if t < long:
        T.dot(x, y0 + 3 * t, 'ny_foam', 7.4)
        T.dot(x, y0 + 3 * t - 1, 'ny_foam', 4.6)
    elif t < long + 10:
        ring(T, x, y1, t - long)


def frame_at(p, art):
    P, T = PLAN[art], Tones()
    over(T, still(art))
    M = Tones()
    walkers(M, P, p)
    over(T, M)
    front = water(T, P, p)
    drops(T, P, p)
    im = np.zeros((N, N, 3))
    (x0, y0), (x1, y1), half, up, top = P['shaft']
    mid = x0 + (x1 - x0) * (YY - y0) / (y1 - y0)
    d = np.abs(XX - mid) / (half + 0.06 * (YY - y0))
    lift = up * (1 + 0.22 * math.sin(2 * math.pi * p / BEATS)) * ease((1.2 - d) / 0.4) * (YY <= y1 + 3) * np.clip((YY - top) / 4, 0, 1) * ~P['nolift']
    T.lay(im, lift=lift, only=('ny_watkins_rock', 'ny_watkins_path', 'ny_fern'))
    dim = np.zeros((N, N, 3))                              # whoever is behind the ribbon shows dimly through it
    M.lay(dim)
    hid = front & (M.step >= 0)
    im[hid] = 0.58 * im[hid] + 0.42 * dim[hid]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'glen')


if __name__ == '__main__':
    skies = {'leaf light': [(y, pk.shade('ny_watkins_glow', s)) for y, s in PLAN[False]['glow'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
