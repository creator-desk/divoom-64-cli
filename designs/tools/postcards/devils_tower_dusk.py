"""devils-tower-dusk: the fluted column of Devils Tower at dusk, part of the Wyoming series on a 64x64 LED panel.

The picture. One huge flat-topped column of long stone ribs stands on a skirt of broken rock among dark ponderosa pines. The last light, low on the left, gives its left ribs a rose and copper edge; the right side falls into
blue-violet shade. Below run a low red river bluff with level beds, a reach of the river holding the evening sky, and a prairie dog town of short warm green grass with small earth mounds, a worn trail and silver sagebrush. The sky goes from deep blue through violet to an
ember rose at the horizon, with a few first stars far apart. It is a quiet landscape: nobody is on or near the rock.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The last light slides up the ribs toward the top and softly comes back down; meanwhile three more stars come out one after another and fade again, a
prairie dog stands up and calls, the others look, and one slips into its burrow and comes out again.

The face. The tower stands in the right side column with its whole flat top in view, its flare spreading below the date. Nothing at x 10-54 above row 28 changes. There the column keeps the sun at all times, and the light climbs only from the skirt of broken rock to the foot of the ribs. The text is the series' dusk pair, light on dark.

Helpers new here: Tower (ribs placed by their share of the width, so that one drawing serves both versions and the ribs flare with the outline), bluff, ponderosa, town (short dusk grass in upright tufts), dog."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'devils-tower-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Devils Tower", "category": "nature",
        "description": "The last light climbs the stone ribs of Devils Tower in Wyoming as the first stars come out over dark pines, a red river bluff and a prairie dog town. "
                       "#wyoming #nationalparks #pixelart"}
# the series' dusk and night pair, light on dark: a clock in canvas cream and a date in campfire amber
TEXT_DARK = ('#FFF6E0', '#FFC68C')
SAFE_NIGHT = 5.3                      # the highest step of wy_night that is safe behind TEXT_DARK

# Ramps of 11 steps, shadow (0) to full light (10). Those not named wy_tower_* are the series' own, from teton_meadow.py.
pk.register_ramps({
    # dusk and night sky: ink blue (0-2), night blue (3-4), blue (5-6), violet (7-8), ember rose (9-10)
    'wy_night': pk.make_ramp(['#08123A', '#12245E', '#244086', '#4C5CAC', '#9478BC', '#F29C94']),
    # pine and spruce: ink blue (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'wy_pine': pk.make_ramp(['#0E1C46', '#123C5A', '#1C6258', '#408C56', '#90BC60', '#F0E694']),
    # painted hills and red rock: wine shade (0-1), maroon (2-3), red (4-5), coral (6-7), sunlit (8-10)
    'wy_red': pk.make_ramp(['#3A1A52', '#7A2A58', '#BC4450', '#EA7450', '#FFAA78', '#FFE2BC']),
    # river and lake in low sun: deep blue (0-1), blue (2-3), periwinkle (4-5), lilac rose (6-7), peach (8), gold shine (9-10)
    'wy_water_evening': pk.make_ramp(['#203C88', '#3E62B8', '#7886D6', '#C498D2', '#FFB2AA', '#FFE6AC']),
    # animal coats and hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8), cream (9-10)
    'wy_coat': pk.make_ramp(['#1E143A', '#4C2844', '#8A4840', '#C27C4A', '#EAB47C', '#FFECCC']),
    # the tower's stone at dusk: ink violet (0-1), blue violet (2-3), mauve (4-5), copper rose (6-7), apricot (8), last gold (9-10)
    'wy_tower_stone': pk.make_ramp(['#141848', '#34346E', '#6A5490', '#BC627C', '#F08C66', '#FFD09A']),
    # short prairie grass at dusk: green shade (0-2), warm leaf green (3-4), yellow green (5-6), gold green of the last light (7-8), straw (9-10)
    'wy_tower_grass': pk.make_ramp(['#1C2E40', '#30533A', '#4A7840', '#7A9E44', '#B8BE58', '#F0DE8C']),
    # sagebrush and silver leaves: blue shade (0-2), blue green (3-4), silver green (5-7), pale silver (8), sunlit (9-10)
    'wy_sage': pk.make_ramp(['#24406E', '#3E6A88', '#6494A0', '#96BEB4', '#CADECA', '#FFF6DC']),
    # bare earth of the mounds at dusk: plum (0-2), rose brown (3-5), pale rose sand (6-8), cream (9-10)
    'wy_tower_earth': pk.make_ramp(['#3E2C62', '#785078', '#B48088', '#E2B49C', '#F8DCB8', '#FFF4DC']),
    # a first star coming out of the dusk: the sky's blue (0-2), lilac (4-6), cream (8-10)
    'wy_tower_star': pk.make_ramp(['#244086', '#4C5CAC', '#8C94D0', '#C8C8EC', '#F4ECF4', '#FFFAEE']),
})
FINE = ('wy_night',)                  # laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='wy_night'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or a fire."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the tower

# the ribs: where each one ends, as a share of the width from the left edge, how deep the groove on its right is, and how many rows its top is broken off
RIBS = [(0.06, 1.0, 1), (0.14, 0.5, 0), (0.20, 1.9, 0), (0.30, 0.6, 0), (0.36, 0.9, 5), (0.46, 2.0, 0), (0.52, 0.5, 0), (0.61, 1.1, 0), (0.66, 1.9, 3), (0.76, 0.6, 0), (0.83, 1.5, 0), (0.92, 0.7, 2), (1.01, 0.6, 1)]
# places where a length of a rib has fallen away: rib, first and last row as shares of the height
HOLLOWS = [(2, 0.42, 0.56), (7, 0.16, 0.30), (10, 0.50, 0.68)]
# where each rib ends above the broken rock, as a share of the height
FEET = [0.90, 0.97, 0.88, 0.93, 1.00, 0.95, 0.86, 0.90, 0.98, 0.93, 0.87, 0.95, 0.90]
# the same for the slimmer tower of the face: fewer, broader ribs
RIBS_SLIM = [(0.13, 0.6, 0), (0.28, 0.9, 0), (0.40, 1.9, 0), (0.54, 0.6, 2), (0.66, 1.8, 0), (0.78, 0.7, 0), (0.89, 1.5, 0), (1.01, 0.6, 1)]
HOLLOWS_SLIM = [(2, 0.34, 0.46), (5, 0.56, 0.68)]
FEET_SLIM = [0.90, 0.98, 0.89, 1.00, 0.91, 0.96, 0.88, 0.95]
# the boulders that stand out of the skirt: column as a share of its width, row as a share of its height, half width, half height
STONES = [(0.12, 0.55, 2.2, 1.3), (0.24, 0.30, 2.6, 1.6), (0.33, 0.66, 2.0, 1.4), (0.44, 0.34, 3.0, 1.7), (0.56, 0.62, 2.4, 1.5), (0.66, 0.28, 2.6, 1.6), (0.78, 0.58, 2.2, 1.4), (0.90, 0.74, 2.0, 1.3)]


class Tower:
    """Devils Tower kept as a painting in its evening shade (T) and the steps the last sun adds at each pixel (sun). left, right: its two edges as (row, column) points; top: the uneven summit as (column, row) points; foot: the row where
    the ribs end; base: the row where the skirt of broken rock goes under the trees. Ribs, hollows and feet are placed by their share of the width and height, so they flare with the outline at any size."""

    def __init__(self, left, right, top, foot, base, spread=1.1, slim=False):
        self.T, self.sun = Tones(), np.zeros((N, N))
        row = YY[:, 0]
        RIBS_, HOLLOWS_, FEET_ = (RIBS_SLIM, HOLLOWS_SLIM, FEET_SLIM) if slim else (RIBS, HOLLOWS, FEET)
        L, R = np.round(curve(left, row))[:, None], np.round(curve(right, row))[:, None]
        crest = np.round(np.interp(XX, [p[0] for p in top], [p[1] for p in top]))
        tall = foot - min(p[1] for p in top)
        h = (YY - crest) / tall
        u = (XX - L + 0.5) / (R - L + 1)
        body = (XX >= L) & (XX <= R) & (YY >= crest) & (YY <= base)
        ends = np.array([r[0] for r in RIBS_])
        bent = u + (0 if slim else 0.010) * np.sin(YY / 5.1) * (u > 0.05) * (u < 0.95)
        i = np.clip(np.searchsorted(ends, bent.ravel(), side='right').reshape(N, N), 0, len(RIBS_) - 1)
        cut, gone = np.array([r[1] for r in RIBS_])[i], np.array([r[2] for r in RIBS_])[i]
        first = np.ones((N, N), bool)
        first[:, 1:] = i[:, 1:] != i[:, :-1]
        last = np.ones((N, N), bool)
        last[:, :-1] = i[:, :-1] != i[:, 1:]
        one = first & last
        # shade: the whole column turns away from the light, then each rib has a lit edge, a face and a groove; its stone changes a little where it has cracked across
        crack = _hash(np.floor((YY + 7 * _hash(i, 3, 2)) / (6 + np.floor(5 * _hash(i, 1, 4)))), i, 8) - 0.5
        soft = np.clip(1.0 - 1.6 * (h - 0.68), 0.45, 1)                             # the flare is calmer than the column
        tone = 3.6 - 1.4 * u + 0.8 * crack * soft
        tone = tone + soft * np.where(one, -0.4 * cut, np.where(last, -0.75 * cut, np.where(first, 0.7, 0.0)))
        turn = np.clip(1.16 - 1.75 * u, 0, 1)                                     # how much sun a rib's face has
        edge = np.clip(1.30 - 1.50 * u, 0, 1)                                     # and its left edge, which still catches it further round
        sun = 5.2 * np.where(first, edge, np.where(last & ~one, turn * (1 - soft * (0.15 + 0.30 * cut)), turn))
        hollow = np.zeros((N, N), bool)
        for rib, a, b in HOLLOWS_:
            in_ = (i == rib) & (h > a) & (h < b)
            hollow |= in_
            sill = (i == rib) & (h >= b) & (h < b + 1.2 / tall)
            tone, sun = np.where(sill, tone + 0.8, tone), np.where(sill, sun * 1.15, sun)
        broken = (YY - crest < gone) & (YY - crest >= 1)
        ledge = (YY - crest == gone) & (gone > 1)
        tone = np.where(hollow | broken, np.maximum(0.9, tone - 1.3), tone)
        sun = np.where(hollow | broken, sun * 0.45, np.where(ledge, sun * 1.1, sun))
        rim = YY == crest
        tone, sun = np.where(rim, tone + 0.9, tone), np.where(rim, np.maximum(sun, 2.4), sun)
        self.T.put(body, 'wy_tower_stone', whole(tone, 2))
        self.sun[body] = sun[body]
        # the skirt: blocks fallen from the ribs, steep under them and spreading, each with a lit top edge
        ends = np.array(FEET_)[i] + 0.05 * (vn(XX, 0 * XX, 2.0, 5) - 0.5)
        mid = (L + R) / 2
        out = np.clip((YY - foot + 3) / (base - foot + 3), 0, 1.3)
        rough = 1.6 * (vn(YY, (XX > mid) * 9.0, 1.7, 12) - 0.5)
        reach = (R - L) / 2 + spread * (base - foot) * out ** 1.2 + rough * (out > 0.15)
        skirt = (YY <= base) & (((h >= ends) & body) | ((YY > foot - 3) & (np.abs(XX - mid) <= reach)))
        v = np.clip((XX - mid + reach) / (2 * reach + 1), 0, 1)
        n = vn(XX + 0.6 * YY, YY * 1.5, 2.2, 9) - 0.5
        tone, sun = 2.9 - 1.2 * v + 1.6 * n + 0.5 * (vn(XX, YY, 5.0, 2) - 0.5), 3.6 * np.clip(1.05 - 1.5 * v, 0, 1) * (0.8 + n)
        for a, b, rx, ry in STONES:
            cx, cy = np.round((mid + (2 * a - 1) * reach)[int(foot + b * (base - foot)), 0]), foot + b * (base - foot)
            q = (np.abs(XX - cx + 0.5 * (YY - cy)) / rx) ** 2.6 + (np.abs(YY - cy) / ry) ** 2.6
            lit = YY - cy < -0.4 + 0.25 * (XX - cx)
            tone = np.where(q <= 1, np.where(lit, 4.3, 2.6) - 1.3 * a, np.where((q < 2.4) & (YY > cy), 1.0, tone))
            sun = np.where(q <= 1, np.where(lit, 4.4, 2.0) * np.clip(1.1 - 1.5 * a, 0, 1), sun)
        self.T.put(skirt, 'wy_tower_stone', whole(tone, 2))
        self.sun[skirt] = sun[skirt]
        self.on = body | skirt

    def at(self, line, soft=6.0, low=0.16, lit=None):
        """The tower with the last sun above the row `line` only, its edge `soft` rows deep and a little uneven; below it stays the evening shade with a trace (`low`) of the glow from the sky. lit: a mask that has the sun at all times (beside the clock)."""
        edge = line + 2.4 * (vn(XX, 0 * XX, 3.4, 5) - 0.5)
        out = Tones()
        over(out, self.T)
        share = low + (1 - low) * ease((edge - YY) / soft + 0.5)
        if lit is not None:
            share = np.where(lit, 1.0, share)
        out.step = np.where(out.step >= 0, np.clip(whole(out.step + self.sun * share, 2), 0, 9.6), -1)
        return out


# ---- trees, bluff, river and ground

# ponderosa pines by hand: flat clumps on alternate sides of a bare trunk; l the edge toward the light, m needles, d dark needles, t trunk
PINES = {'tall': ['...m...', '..lmd..', '..mmdd.', '.lmdd..', 'lmmmdd.', '..lmddd', '.lmmdd.', '...td..', '...t...', '...t...'],
         'lean': ['..m...', '.lmd..', 'lmmdd.', '..mddd', '.lmmd.', '...td.', '...t..', '...t..'],
         'mid': ['..m..', '.lmd.', 'lmmd.', '.mmdd', '.lmd.', '..t..', '..t..'],
         'low': ['.m..', 'lmd.', 'mmdd', '.td.'],
         'far': ['.m.', 'lmd', '.d.']}


def ponderosa(T, x, foot, kind, light=0.0, flip=False):
    """One ponderosa pine at dusk, its trunk's foot on row foot."""
    T.sprite(PINES[kind], x, foot, dict(l=('wy_pine', 3.4), m=('wy_pine', 2.0), d=('wy_pine', 0.8), t=('wy_tower_stone', 2.4)), flip=flip, light=light)


def belt(T, line, foot, seed=3):
    """A closed belt of pines: line, its ragged top as (column, row) points; foot, the row under which something nearer hides it."""
    top = np.round(np.interp(XX, *zip(*line)) - 2.0 * (vn(XX, 0 * XX, 2.1, seed) - 0.4))
    clump = vn(XX, YY * 1.4, 2.0, seed + 4)
    T.put((YY >= top) & (YY <= foot), 'wy_pine', whole(1.3 + 1.5 * (clump - 0.45) + 1.2 * (YY == top) * (clump > 0.4), 1))


def bluff(T, line, foot, spurs, seed=6):
    """The low red river bluff: line, its uneven brow as (column, row) points, ending where it meets the foot; level beds counted from its foot, one of them pale and broken; spurs: (column at the brow, column at the foot) lines where a
    sunlit nose of rock turns into a shaded draw."""
    top = np.round(np.interp(XX, *zip(*line)))
    high = np.maximum(1, foot - top)
    bed = np.clip(foot - YY + np.round(1.2 * (vn(XX, 0 * XX, 11.0, seed) - 0.5)), 0, 11).astype(int)
    tone = np.array([1.8, 3.6, 4.0, 2.4, 5.2, 4.4, 2.6, 4.2, 4.6, 2.8, 4.2, 3.6])[bed]
    face = np.zeros((N, N))
    for (a, b), (c, d) in zip(spurs, spurs[1:] + [(99, 99)]):
        k = (YY - top) / high
        x0, x1 = a + (b - a) * k, c + (d - c) * k
        at = (XX - x0) / np.maximum(1, x1 - x0)
        face = np.where((XX >= np.round(x0)) & (XX < np.round(x1)), np.where(at < 0.4, 0.8, np.where(at < 0.75, 0.0, -1.1)), face)
    tone = tone + face + 0.5 * (vn(XX, YY * 1.6, 2.6, seed + 2) - 0.5) + 0.8 * (YY == top)
    T.put((YY >= top) & (YY <= foot), 'wy_red', whole(tone, 2))


def river(T, top, foot):
    """The reach of river under the bluff: the evening sky turned over in it, with a few broken level dashes."""
    u = (YY - top) / max(1, foot - top)
    T.put((YY >= top) & (YY <= foot), 'wy_water_evening', whole(6.4 - 2.2 * u + 1.2 * (vn(XX / 5.0, YY * 1.7, 1.0, 4) - 0.5), 2))


# tufts of short prairie grass by hand, small to large: h tips in the last light, l blades, m their shaded side, d the dark foot
TUFTS = [['l.', 'dm'], ['.l', 'lm'], ['l..', 'lm.', '.dm'], ['..l', 'lm.', 'dmd'], ['.h..', '.l.l', 'lmm.', '.dmd'], ['h...', '.l.h', '.lml', 'dmd.'], ['..h..', 'l.l..', '.lm.l', '.mlm.', '..dmd'], ['.h...', '.l..h', 'm.lm.', '.lmm.', '.ddm.']]
SAGE = {'near': ['..qr...', '.qpq.q.', 'rpopqqo', '.qooooo', '..nono.'], 'mid': ['.qr..', 'rpoqo', '.nnon'], 'far': ['.qq.', 'qnom']}


def town(T, bank, plain, trail, sage, seed=8):
    """The short grass of the prairie dog town, all of it still. bank: the river's near edge as (column, row) points, kept ragged and dark with blades against the water; plain: (column, row, half width, half height) soft places with
    few tufts, for the animals; trail: a worn path as (column, row) points, far end first; sage: (kind, column, foot) silver bushes."""
    top = np.round(np.interp(XX, *zip(*bank)) + 1.6 * (_hash(np.floor(XX / 1.7), 0 * XX, seed) - 0.5))
    d = np.clip((YY - top) / 11.0, 0, 1)
    # the ground: a grain of short upright strokes, broken every few rows, over broad uneven patches
    grain = _hash(XX, np.floor((YY + 5 * _hash(XX, 0 * XX, seed + 1)) / (1.6 + 1.6 * d)), seed + 2) - 0.5
    patch = vn(XX + 0.7 * YY, YY * 1.3 - 0.4 * XX, 6.5, seed + 3) - 0.5
    quiet = np.zeros((N, N))
    for x, y, a, c in plain:
        quiet = np.maximum(quiet, np.exp(-(((XX - x) / a) ** 2 + ((YY - y) / c) ** 2) ** 2))
    T.put(YY >= top, 'wy_tower_grass', whole(4.3 - 0.7 * d + 1.6 * patch + 0.8 * grain * (1 - 0.6 * quiet) - 0.7 * quiet, 2))
    edge = (YY >= top) & (YY <= top + (_hash(XX, 0 * XX, seed + 4) > 0.45))
    T.put(edge, 'wy_tower_grass', 1.6)
    for x in range(N):                                                           # blades standing up against the water
        a, y = float(_hash(float(x), 1.0, seed + 5)), int(top[0, x])
        if a > 0.66:
            for q in range(1 + (a > 0.88)):
                T.dot(x, y - 1 - q, 'wy_tower_grass', 2.0 + q)
    for (x0, y0), (x1, y1) in zip(trail, trail[1:]):                              # the trail, wider toward us, grass breaking in from its edges
        for q in range(2 * abs(x1 - x0) + 1):
            u = q / (2 * abs(x1 - x0))
            x, y = int(round(x0 + (x1 - x0) * u)), int(round(y0 + (y1 - y0) * u))
            T.dot(x, y, 'wy_tower_earth', 4.0 + 0.8 * (_hash(float(x), float(y), seed + 6) > 0.6))
            if _hash(float(x // 2), float(y), seed + 7) > 0.35 and y0 > trail[0][1]:
                T.dot(x, y + 1, 'wy_tower_earth', 3.0)
    y, row = float(top.min()) + 2.5, 0
    while y < N + 3:                                                              # tufts, larger and wider apart toward the foot
        u = min(1.0, (y - 53) / 11)
        gap = 3.4 + 3.6 * u
        for i in range(int(N / gap) + 2):
            a, b, c, e = (float(_hash(float(i), float(row), seed + q)) for q in (11, 12, 13, 14))
            x, r = int(round((i + 0.5 * (row % 2) + 1.1 * (a - 0.5)) * gap)), int(round(y + 2.4 * (b - 0.5)))
            if not (0 <= x < N) or r < top[0, x] + 1 or c < 0.22 or quiet[min(N - 1, r), x] > 0.45:
                continue
            kind = TUFTS[min(7, int(2 * min(3, int(3.2 * u + 0.9 * e)) + (a > 0.5)))]
            if np.any(T.name[max(0, r - 2):min(N, r + 1), x:x + len(kind[0])] == T.index('wy_tower_earth')):
                continue
            light = round(1.2 * (b - 0.4), 1)
            ink = {k: ('wy_tower_grass', v + light) for k, v in dict(h=7.0, l=5.6, m=4.6, d=2.0).items()}
            if e > 0.86:                                                          # a few seed heads keep the russet of the last light
                ink['h'], ink['l'] = ('wy_coat', 5.6), ('wy_coat', 4.8)
            T.sprite(kind, x, r, ink, flip=c > 0.6)
        y += 1.9 + 1.5 * u
        row += 1
    for kind, x, foot in sage:
        T.sprite(SAGE[kind], x, foot, inks('wy_sage', light=-1.0))


def scatter(T, x, foot, wide, seed=3):
    """Bare earth thrown out round the foot of a mound: a thin broken ring of crumbs that lets the grass in."""
    for q in range(-2, wide + 2):
        a = float(_hash(float(x + q), float(foot), seed))
        side = q < 0 or q >= wide
        if a > (0.55 if side else 0.4):
            T.dot(x + q, foot + (0 if side else 1), 'wy_tower_earth', 3.0 + 1.2 * (a > 0.75))
        if a > 0.8:
            T.dot(x + q, foot + (-1 if side else 2), 'wy_tower_earth', 3.4)


# mounds of bare earth, the burrow's mouth (k) toward one side; letters j to s are steps 0 to 9 of wy_tower_earth
MOUNDS = {'near': ['....qqp....', '..rqkkkpo..', '.rqqqqppoo.', 'rqqppqpoonn'], 'mid': ['...qqp..', '.rqkkpo.', 'rqqpppon'], 'far': ['.rqkp.', 'qqppon']}
# prairie dogs, 4 to 6 px, facing left: x the one dark eye, letters j to s steps of wy_coat, s the pale belly
DOGS = {'stand': ['.rq.', 'rxqp', '.sqp', 'rsqp', '.sqqo', '.rqqo', '.q.po'],
        'rise': ['.rr.', '.xqp', '.sqp', 'rsqp', '.sqp.', '.sqqo', '.rqqo', '.q.po'],
        'yip': ['.l..', '.rq.', '.sqp', '.sqp', 'rsqp', '.sqqo', '.rqqo', '.q.po'],
        'sit': ['.rq..', 'rxqp.', '.sqq.', '.sqqp', '.rqqpo'],
        'graze': ['.....qq..', '.rqqqqqp.', 'rxqqqqqpo', '.r.p..qpo'],
        'up': ['.rq......', 'rxqqqq...', '.sqqqqqp.', '..qqqqqpo', '..p..qp.o'],
        'far': ['.qq.', 'rxqp', '.sqp', '.sqp', '.q.p'], 'far yip': ['.l..', '.rq.', '.sqp', '.sqp', '.sqp', '.q.p']}
DOG_INK = inks('wy_coat', x=('wy_coat', 0.4), s=('wy_coat', 9.2))


def dog(T, x, foot, pose, flip=False, light=0.0, sunk=0):
    """A prairie dog with its feet on row foot; sunk: how many rows it has gone down into the burrow whose lip is that row."""
    rows = DOGS[pose][:len(DOGS[pose]) - sunk] if sunk else DOGS[pose]
    if rows:
        T.sprite(rows, x, foot, DOG_INK, flip=flip, light=light)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 2.0), (12, 3.75), (22, 5.5), (29, 7.5), (34, 9.0), (39, 10.0)],
        tower=dict(left=[(3, 27), (6, 25), (9, 24), (16, 22.5), (23, 20.5), (28, 17.5), (32, 13.5), (40, 6)], right=[(3, 45), (6, 47), (9, 48), (16, 49.5), (23, 51.5), (28, 54.5), (32, 58.5), (40, 66)],
                   top=[(0, 9), (24, 7), (25, 6), (27, 5), (30, 4), (34, 4), (35, 3), (40, 3), (41, 4), (45, 4), (46, 5), (47, 6), (48, 7), (63, 9)], foot=32, base=42),
        light=[(0, 32), (3, 32), (15, 10), (17, 10), (30, 32), (32, 32)],
        belt=[(0, 40), (9, 39), (18, 41), (30, 42), (42, 41), (52, 39), (63, 38)], foot=50,
        pines=[('far', 20, 37), ('far', 27, 39), ('low', 33, 41), ('far', 45, 38), ('low', 50, 40), ('far', 13, 38), ('far', 9, 37), ('far', 58, 34), ('far', 62, 36), ('far', 17, 35), ('mid', 2, 43), ('tall', 7, 45), ('low', 15, 44), ('mid', 22, 45), ('lean', 41, 45), ('tall', 55, 44), ('mid', 60, 43), ('low', 48, 45)],
        brow=[(0, 42), (10, 42), (11, 43), (14, 43), (15, 44), (17, 43), (27, 43), (28, 45), (31, 46), (33, 45), (43, 45), (44, 47), (47, 47), (48, 46), (56, 46), (57, 48), (63, 49)], bluff=50,
        spurs=[(-3, -8), (15, 12), (31, 34), (47, 44)],
        river=(51, 53), bank=[(0, 54), (7, 54), (13, 53), (20, 54), (27, 54), (33, 53), (39, 52), (47, 52), (54, 51), (63, 51)],
        plain=[(18, 55, 6, 5), (36, 60, 8, 4.4), (39, 52, 4, 4), (52, 53, 7, 5)], trail=[(38, 56), (35, 57), (31, 57), (28, 58), (26, 59), (24, 61), (21, 62)], sage=[('near', -2, 60), ('mid', 60, 55), ('near', 58, 63)],
        mounds=[('far', 36, 55), ('mid', 49, 57), ('near', 11, 61)], caller=(17, 58), burrow=(51, 55), feeder=(33, 61), far=(37, 53),
        stars=[(13, 21, 13, 3), (59, 20, 12, 7), (54, 3, 10, 10)], still=[(17, 4, 8.5), (61, 10, 7)]),
}
PLAN[False] = dict(
    PLAN[True],
    sky=[(0, 2.5), (12, 3.75), (24, 5.0), (28, 6.0), (32, 7.75), (36, 9.25), (40, 10.0)],
    tower=dict(left=[(3, 50), (6, 49), (11, 48), (18, 47), (24, 45.8), (28, 43.4), (32, 39.6), (36, 35), (42, 27)], right=[(3, 61), (6, 62), (12, 63), (16, 64), (23, 65.4), (28, 68), (32, 72), (40, 80)],
               top=[(0, 8), (47, 8), (48, 7), (49, 5), (50, 4), (53, 4), (54, 3), (58, 3), (59, 4), (61, 4), (62, 6), (63, 8)], foot=34, base=44, slim=True),
    light=[(0, 43), (3, 43), (15, 30), (17, 30), (30, 43), (32, 43)], soft=4.5,
    belt=[(0, 41), (9, 40), (18, 42), (30, 43), (42, 42), (52, 41), (63, 40)],
    pines=[('far', 47, 39), ('far', 40, 41), ('far', 34, 39), ('far', 30, 41), ('far', 52, 37), ('low', 55, 41), ('mid', 2, 44), ('tall', 8, 46), ('low', 16, 45), ('mid', 24, 46), ('lean', 41, 46), ('low', 33, 45), ('mid', 59, 45), ('low', 50, 46)],
    stars=[(8, 13, 13, 3), (2, 22, 12, 7), (13, 30, 10, 10)], still=[(4, 3, 8.5), (30, 1, 6)])

_TOWER = {}


def tower(art):
    if art not in _TOWER:
        _TOWER[art] = Tower(**PLAN[art]['tower'])
    return _TOWER[art]


# what each animal does: (first pose, drawing); poses are the 32 of the shared beat
CALLER = [(0, 'sit'), (6, 'stand'), (8, 'rise'), (9, 'yip'), (12, 'rise'), (13, 'stand'), (25, 'sit')]
FEEDER = [(0, 'graze'), (10, 'up'), (19, 'graze')]
FAR = [(0, 'far'), (12, 'far yip'), (14, 'far')]
DOWN = {17: 2, 18: 4, 19: 6, 20: 6, 21: 6, 22: 6, 23: 6, 24: 6, 25: 4, 26: 2}


def now(table, p):
    return [d for q, d in table if p >= q][-1]


def star(T, x, y, up, start, p):
    """One star: from pose `start` it comes out over four poses, stays and fades over four, `up` the poses from first to last light."""
    a = float(ease((p - start) / 4.0) * ease((start + up + 6 - p) / 4.0))
    if a > 0.06:
        T.dot(x, y, 'wy_tower_star', whole(2 + 7.5 * a, 1))


def scene(art, p=0, bare=False):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    for x, y, step in P['still']:
        T.dot(x, y, 'wy_tower_star', step)
    for s in P['stars']:
        star(T, *s, p)
    over(T, tower(art).at(float(np.interp(p, *zip(*P['light']))), P.get('soft', 6.0), lit=None if art else YY < 28))
    belt(T, P['belt'], P['foot'])
    for kind, x, foot in P['pines']:
        ponderosa(T, x, foot, kind, flip=x % 2 == 0 and kind != 'tall')
    bluff(T, P['brow'], P['bluff'], P['spurs'])
    river(T, *P['river'])
    town(T, P['bank'], P['plain'], P['trail'], P['sage'])
    if bare:
        return T
    for kind, x, foot in P['mounds']:
        scatter(T, x, foot, len(MOUNDS[kind][-1]))
        T.sprite(MOUNDS[kind], x, foot, inks('wy_tower_earth'))
    uncross(T)
    dog(T, *P['far'], now(FAR, p))
    dog(T, *P['burrow'], 'stand', sunk=DOWN.get(p, 0))
    dog(T, *P['feeder'], now(FEEDER, p), flip=False)
    dog(T, *P['caller'], now(CALLER, p), flip=False)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dusk')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('wy_night', i / 10))) for t in TEXT_DARK for i in range(round(SAFE_NIGHT * 10) + 1)) >= 4.55
    still = scene(False)                # nothing but safe sky within 2 px of any digit or date (columns 19-43, rows 6-22)
    near = (slice(4, 25), slice(17, 46))
    assert (still.name[near] == still.index('wy_night')).all() and still.step[near].max() <= SAFE_NIGHT
    skies = {'dusk': [(y, pk.shade('wy_night', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=skies)
    pk.finish(problems, code)
