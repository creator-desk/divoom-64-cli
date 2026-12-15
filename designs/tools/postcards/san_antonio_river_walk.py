"""san-antonio-river-walk: River Walk, in the Texas series.

The picture. Dusk on San Antonio's River Walk, from the next bridge down the river. One low arch of limestone crosses
the water, lamplit at its left end, and its broken reflection closes the shape below. An open, flat river boat in plain
fuchsia has just slid out from under it, six small people aboard. Tall bald cypresses frame the view, wound with
small lights, and loose strings of warm and coloured lights hang between them. Stone walks run along the water with two
plain umbrellas, a potted plant and two people out for a stroll; more lights show on the far bank through the arch.

The story, once a loop (48 frames at 200 ms), on the series' three-frame beat (`beat`): the boat turns down the river
and passes out on the left; its wake spreads, tears the lights on the water apart and dies away; the lights settle; and
the boat comes round again, dark under the bridge at first, to where it began. The lights glow in slow waves, one a loop.
Frame 0: the boat just clear of the arch.

How it is drawn. The bridge, the walks and the boat are one small place in metres (`put`, `level`, `upright`) seen from
EYE above the water, so the arch shows its lining, the boat turns and grows as it comes, and each part of it is hidden by
the stone in front of it (`boat`, `picture`). Trees, umbrellas and people are drawn on the panel. The water mirrors what
stands above it, each column about its own waterline, with each light as a train of short level bars (`lights_on_water`);
`wake` says how stirred each pixel is.

The face. The same place, lower: the bridge's top starts at row 29 under the open sky, the trees keep to the side
columns, and the one string of lights, in rows 23-29, glows without changing. The art version comes closer and adds a second
string.

Ramps, text pair and helpers are the series' own, from `bluebonnets_hill_country.py`. tx_river_stone (limestone from
evening violet to lamplit cream) and tx_river_boat (fuchsia) are this design's.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'san-antonio-river-walk'
FRAMES, SPEED = 48, 200
META = {"title": "River Walk", "category": "creative",
        "description": "An open river boat slides out from under a stone footbridge on San Antonio's River Walk at "
                       "dusk, and its wake breaks the string lights on the water. #texas #sanantonio #pixelart"}
# the series' pair: a warm white clock and a gold date, for deep blue-violet upper skies
TEXT = ('#FFF6E0', '#FFD080')
# the highest step of each ramp that may stand behind the text at 4.5:1
SAFE = {'tx_sky': 3.7}

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # evening sky: 0-2 deep blue-violet, 3-4 violet, 5-6 rose, 7-8 peach to gold, 9-10 pale gold
    'tx_sky': pk.make_ramp(['#1A1650', '#2C2880', '#4C3C9E', '#8A529E', '#D6748C', '#F9A070', '#FFD07E', '#FFEDBA']),
    # bluebonnet and other violet-blue flowers: indigo shade, clear violet-blue, pale tips
    'tx_bluebonnet': pk.make_ramp(['#1A1450', '#28268C', '#3A42C6', '#5570F0', '#8FA6FA', '#CDD2FC', '#FCF8F0']),
    # gold grass: plains, desert scrub, dust, ploughed edges
    'tx_grass': pk.make_ramp(['#33243C', '#684638', '#A4743A', '#DCA646', '#F8D274', '#FFF2B8']),
    # live oak, cedar, cypress, agave: blue-black to olive gold
    'tx_oak': pk.make_ramp(['#0C1632', '#132E38', '#20483A', '#3E6A38', '#7E8E3C', '#D8C466']),
    # limestone, adobe, concrete, white paint, steel: violet in shade, cream in the sun
    'tx_limestone': pk.make_ramp(['#33305E', '#625C88', '#9A8CA2', '#D2BCAA', '#F5E0BE', '#FFF9E4']),
    # red canyon rock, ploughed red earth, brick
    'tx_canyon': pk.make_ramp(['#2C133A', '#62203E', '#A23A3A', '#D8603E', '#F59A64', '#FFD6A6']),
    # river, spring and Gulf water: night blue, river blue, spring turquoise, pale shine
    'tx_water': pk.make_ramp(['#0C1A48', '#123E74', '#18729A', '#2EAEB4', '#86DCC8', '#F4F2D6']),
    # weathered wood, bark, dark animals: plum-black to bleached cedar
    'tx_wood': pk.make_ramp(['#1B142E', '#3A2C40', '#645056', '#947E78', '#C8B29C', '#F2E2C6']),
    # distance, smoke and dust: blue hills, mauve, rose, peach haze
    'tx_haze': pk.make_ramp(['#302E70', '#544E96', '#8A6CA8', '#C48EA4', '#ECB69C', '#FFDEB0']),
    # lamplight, embers, a lit window: plum, rust, orange, amber, cream
    'tx_lamp': pk.make_ramp(['#3A1440', '#862C40', '#D65A30', '#FD9836', '#FFD068', '#FFF6CE']),
    # this design's own: limestone from evening violet through rose to lamplit cream, and the boat's fuchsia
    'tx_river_stone': pk.make_ramp(['#2A2654', '#564874', '#94667A', '#D0906C', '#F2C684', '#FFF0C4']),
    'tx_river_boat': pk.make_ramp(['#4A1048', '#9A1A5C', '#E8306C', '#FF6A8C', '#FFC2C4']),
})


# ---- helpers copied from the series' opener

def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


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
SUN = (-0.80, -0.60)                  # toward the afterglow: low on the left


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a breeze, a lamp, a cloud's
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

    def sprite(self, rows, x0, foot, legend, lean=0, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. lean: the top
        rows shift that many pixels, the middle rows half as many."""
        for j, row in enumerate(rows):
            up = 1 - (j + 0.5) / len(rows)
            dx = int(math.copysign(math.floor(abs(lean) * min(1.0, 1.7 * up) + 0.35), lean)) if lean else 0
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i + dx, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def copy(self):
        t = Tones()
        t.step, t.name, t.names = self.step.copy(), self.name.copy(), list(self.names)
        return t

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 2))[on]


def clumps(t, name, blobs, seed=0, base=3.0, lift=2.4, rag=0.4, top=8.6, low=0.4, flat=1.25, whole_form=0.0):
    """Leaves as overlapping ragged rounds, back to front, each lit from the sun's side. blobs: (x, y, radius, brighter
    by). whole_form > 0 also shades the whole crown as one round form."""
    mx, my = np.mean([b[0] for b in blobs]), np.mean([b[1] for b in blobs])
    for i, (cx, cy, r, more) in enumerate(blobs):
        ux, uy = XX - cx, YY - cy
        g = _hash(XX, YY, seed + 13.0 * (i % 7))
        on = np.hypot(ux, uy * flat) < r * (1 - rag / 2 + rag * g)
        s = base + more + lift * (ux * SUN[0] + uy * SUN[1]) / r + 0.9 * (g - 0.5)
        s = s + whole_form * ((XX - mx) * SUN[0] + 1.6 * (YY - my) * SUN[1])
        t.put(on, name, whole(np.clip(s, low, top)))


def close_pinholes(t, name, step, above):
    """Fill the specks of sky inside a crown: one lone pale pixel among leaves reads as a fault."""
    for _ in range(2):
        full = np.pad(t.step >= 0, 1, mode='edge').astype(int)
        around = sum(np.roll(np.roll(full, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1))[1:-1, 1:-1]
        t.put((t.step < 0) & (around >= 6) & (YY < above), name, step)


def sky(stops, low):
    """The evening sky: stops of (row, step of tx_sky), and the glow where the sun has gone down, left, at row low."""
    im = np.zeros((N, N, 3))
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    glow = 1.5 * np.exp(-(XX / 34) ** 2 - ((YY - low) / 6.0) ** 2) * ease((YY - low + 9) / 4)
    im[:] = colours('tx_sky', whole(s + glow, 4))
    return im


def stroke(t, pts, name, step, wide=1.0, edge=None):
    """A tapering limb, trunk or post: pts (x, y, width); lit on the sun's side by `edge` steps."""
    for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]):
        n = int(3 * max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1):
            u = i / n
            x, y, w = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, (w0 + (w1 - w0) * u) * wide
            k = max(1, int(round(w)))
            a = int(round(x - (k - 1) / 2))
            for j in range(k):
                lit = edge if edge and j == 0 else 0
                t.dot(a + j, y, name, step + lit - (0.8 if k > 2 and j == k - 1 else 0))


# ---- the place, in metres: X to the right, Z away from us, h above the water; the eye is at X = 0, Z = 0

EYE = 4.0                             # the eye's height: we stand on the next bridge down the river
WALK = 0.5                            # the height of the stone walks
SKEW, NEAR_FACE, THICK = 0.22, 13.5, 4.2   # the bridge's near face lies on Z = NEAR_FACE + SKEW * X
MID, HALF = 2.2, 5.0                  # the arch's middle and half its span

PLAN = {
    True: dict(cx=30, hz=25, f=46,
               sky=[(0, 1.2), (7, 2.6), (13, 4.2), (19, 5.8), (24, 7.2), (30, 8.2)]),
    False: dict(cx=30, hz=33, f=42,
                sky=[(0, 0.5), (12, 1.8), (24, 3.4), (28, 4.6), (33, 6.2), (38, 7.6)]),
}


def put(P, x, z, h=0.0):
    """Where a point of the place falls on the panel."""
    return P['cx'] + P['f'] * x / z, P['hz'] + P['f'] * (EYE - h) / z


def level(P, h):
    """The place (X, Z) each pixel sees on a level plane at height h; Z is huge above the horizon."""
    down = (YY + 0.5 - P['hz']) / P['f']
    z = np.where(down > 1e-3, (EYE - h) / np.maximum(down, 1e-3), 1e6)
    return (XX + 0.5 - P['cx']) / P['f'] * z, z


def upright(P, back=0.0):
    """The place (u along the bridge from its middle, height) each pixel sees on an upright face of the bridge."""
    dx = (XX + 0.5 - P['cx']) / P['f']
    z = (NEAR_FACE + back) / (1 - SKEW * dx)
    return dx * z - MID, EYE - (YY + 0.5 - P['hz']) / P['f'] * z


def under(u, h):
    """Inside the arch's opening."""
    return (np.abs(u) < HALF) & (h < 0.9 + 2.75 * np.sqrt(np.maximum(0, 1 - (u / HALF) ** 2)))


def parapet(u):
    """The top of the bridge: a low hump."""
    return 5.15 - 0.016 * u ** 2


def left_bank(x, z):
    return (x < MID - HALF) & (z > np.interp(x, [-14, -9, -6, -2.8], [10.2, 10.9, 12.0, 12.9]))


def right_bank(x, z):
    return x > np.interp(z, [3.5, 4.8, 6.2, 8, 10.5, 14.5], [0.6, 1.9, 3.1, 4.5, 6.0, 7.2])


def blob(im, x, y, r, c, strength):
    """A soft round glow."""
    a = strength * np.exp(-((XX - x) ** 2 + (YY - y) ** 2) / (r * r))
    im += (arr(c) - im) * np.clip(a, 0, 1)[..., None]


# ---- the still picture

def bridge(P):
    """The stone footbridge: (masks of its face, of the arch's lining, of the opening seen through it), stone steps."""
    u, h = upright(P)
    ub, hb = upright(P, THICK)
    face = (np.abs(u) < 7.9) & (h < parapet(u)) & (h > -0.02) & ~under(u, h)
    hole = under(u, h) & (h > 0)
    through = hole & under(ub, hb)
    lining = hole & ~through
    # courses of limestone, each cut at its own places
    course = np.floor(h / 0.62)
    block = np.floor((u + 3.1 * _hash(course, 0, 5)) / (1.15 + 0.5 * _hash(course, 1, 6)))
    lamp = 3.6 * np.exp(-((u + 6.2) / 3.6) ** 2 - ((h - 4.8) / 3.0) ** 2)
    glow = 2.2 * np.exp(-((u - 5.6) / 3.0) ** 2 - ((h - 1.4) / 2.6) ** 2)
    s = 3.1 + lamp + glow + 1.5 * (_hash(block, course, 3) - 0.5)
    # the ring of the arch, a pale coping and the shade under it
    ring = face & under(u / 1.13, (h - 0.1) / 1.14) & (h > 0.5)
    s = np.where(ring, 5.4 + 0.45 * lamp + 0.5 * glow + 1.2 * (_hash(np.floor(np.arctan2(h - 0.9, u) * 5.2), 0, 9) - 0.5), s)
    top = parapet(u)
    s = np.where(face & (h > top - 0.36), 6.6 + 0.5 * lamp, s)
    s = np.where(face & (h <= top - 0.36) & (h > top - 0.66), 2.2 + 0.5 * lamp, s)
    s = np.where(face & (h < 0.28), 1.0, s)
    inner = np.where(u < 0, 2.0 - 0.3 * h, 5.6 - 1.1 * h) + 0.8 * (_hash(np.floor(XX / 2), np.floor(h / 0.6), 4) - 0.5)
    inner = np.where(h < 0.28, 0.6, inner)
    return face, lining, through, np.where(lining, inner, s)


# the lights: (x, row, colour letter)
LIGHT = {'w': ramp('tx_lamp', 9.4), 'a': ramp('tx_lamp', 7.3),
         'r': '#FF6450', 'g': '#6CE8A0', 'b': '#6CC4FF', 'p': '#FF8AC8'}


def swag(x0, y0, x1, y1, sag, gaps, letters):
    """Lights on a loose string: a hanging curve between two points, unevenly spaced."""
    out, wire = [], []
    n = int(3 * max(abs(x1 - x0), abs(y1 - y0), 1))
    for i in range(n + 1):
        t = i / n
        wire.append((int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)))))
    wire = list(dict.fromkeys(wire))
    i, j = 1, 0
    while i < len(wire) - 1:
        out.append(wire[i] + (letters[j % len(letters)],))
        i += gaps[j % len(gaps)]
        j += 1
    return out, wire


TREES = {
    True: dict(
        trunks=[[(3, 0, 2.6), (3.4, 20, 3.4), (3, 33, 4.2), (2.6, 36, 6)],
                [(58.6, -2, 4.6), (59, 24, 5.6), (58.6, 48, 7), (58, 55, 10)]],
        crowns=[(-1, 2, 6, 0), (5, 1, 6, 0.4), (11, 4, 4.6, 0.3), (1, 10, 5, 0.2), (8, 11, 4, 0), (-1, 18, 4, 0),
                (64, 1, 7, -0.6), (55, 1, 6, 0), (48, 3, 4.6, 0.3), (63, 11, 5, -0.4), (53.5, 10, 4, 0), (64, 20, 4, -0.5)],
        far=[(27, 28, 'a'), (33, 27, 'w'), (41, 28, 'a'), (45, 30, 'w')],
        swags=[((8, 12), (55, 9), 7.5, 'h', 'wawarwawgwa'), ((9, 5), (51, 2), 4.0, 'k', 'awwbwapww')]),
    False: dict(
        trunks=[[(2, 0, 2.2), (2.4, 26, 3), (2.4, 40, 4), (2.2, 43, 5.4)],
                [(60.6, -2, 3.6), (60.6, 28, 4.6), (60.4, 50, 6), (60, 57, 8)]],
        crowns=[(-1, 3, 5.5, 0), (4, 5, 4.4, 0.3), (0, 12, 4.6, 0), (5, 15, 3.4, 0.2), (0, 22, 4.4, 0), (5, 24, 3.4, 0.3),
                (64, 2, 5.5, -0.4), (59, 6, 4, 0), (64, 13, 4.6, -0.4), (59, 17, 3.6, 0), (64, 24, 4, -0.4)],
        far=[(28, 36, 'a'), (33, 37, 'w'), (41, 36, 'a'), (45, 37, 'w')],
        swags=[((7, 24), (59, 23), 4.2, 'h', 'wawarwawgwa')]),
}
def bark(t, pts):
    """The long flutes of a cypress trunk: pale on the afterglow's side, dark on the other, warm toward the foot."""
    ys, xs, ws = [p[1] for p in pts], [p[0] for p in pts], [p[2] for p in pts]
    u = (XX - np.interp(YY, ys, xs)) / np.interp(YY, ys, ws)
    s = 3.4 - 3.2 * u + 2.4 * (vn(u * 9 + 20, YY / 9, 1.5, 50) - 0.5) + 1.1 * (YY - ys[0]) / (ys[-1] - ys[0])
    t.put(t.step >= 0, 'tx_wood', whole(np.clip(s, 0.8, 7.2), 2))


def crown(t, boughs):
    """A cypress's feathery crown: a dark body along each bough, then small flat sprays that droop at its edges."""
    clumps(t, 'tx_oak', [(x, y, rad + 0.6, 0) for x, y, rad, _ in boughs], 4, 1.5, 0.5, 0.5, 2.2, 0.8, 1.3)
    rnd = np.random.RandomState(12)
    sprays = []
    for x, y, rad, more in boughs:
        for _ in range(int(rad * 2.4)):
            a, q = rnd.uniform(0, 2 * math.pi), math.sqrt(rnd.uniform(0, 1)) * rad
            sprays.append((x + q * math.cos(a), y + 0.8 * q * math.sin(a), rnd.uniform(1.4, 2.5),
                           more + rnd.uniform(-0.4, 0.9)))
    clumps(t, 'tx_oak', sorted(sprays, key=lambda b: b[1]), 9, 3.0, 1.5, 0.45, 6.0, 1.0, 1.9)
    close_pinholes(t, 'tx_oak', 1.6, N)


GAPS = {'h': (3, 4, 3, 5, 3, 4, 4), 'k': (4, 3, 5, 4, 4, 3)}


def wound(pts, first, last, letters, seed):
    """Small lights wound up a trunk: one every second or third row, going round it."""
    ys, xs, ws = [p[1] for p in pts], [p[0] for p in pts], [p[2] for p in pts]
    out, y, j = [], first, 0
    while y < last:
        x, w = float(np.interp(y, ys, xs)), float(np.interp(y, ys, ws))
        side = (0.36, -0.1, -0.4, 0.2)[(j + seed) % 4]
        out.append((int(round(x + side * w)), int(round(y)), letters[j % len(letters)]))
        y += (2, 3, 2, 3, 3)[(j + seed) % 5]
        j += 1
    return out


def umbrella(im, x, foot, name, w, tall):
    """A plain umbrella, its panels and a scalloped edge, over a small table with a white cloth to the ground."""
    h = int(round(w * 0.33))
    for j in range(h + 1):
        half = (w / 2) * min(1, (j + 0.6) / (h - 0.4)) ** 0.62
        for i in range(int(round(x - half)), int(round(x + half)) + 1):
            u = (i - x) / max(half, 1)
            panel = min(4, max(0, int((u + 1) * 2.49)))
            s = (7.8, 7.0, 5.4, 4.2, 3.0)[panel] - (1.6 if j == h else 0)
            if j == h and (i - x) % 3 == 1:
                continue
            if 0 <= i < N:
                im[foot - tall + j, i] = arr(ramp(name, s))
    for y in range(foot - tall + h, foot - 1):
        im[y, x] = arr(ramp('tx_wood', 2.4))
    for y in range(foot - 1, foot + 1):
        for i in range(x - 2, x + 3):
            if 0 <= i < N:
                im[y, i] = arr(ramp('tx_limestone', (7 if y == foot - 1 else 5) - 1.8 * (i > x)))
    for y in range(foot - 2, foot + 1):                      # one chair, its back to the river
        im[y, x - 3] = arr(ramp('tx_wood', 1.6))


WALKERS = {'h': '#3A2030', 's': '#D89070', 'd': '#8A5040', 'w': '#F4E4CC', 't': '#3AA4B4', 'y': '#F2B43C', 'n': '#2C2C62',
           'm': '#5A3A6C', 'c': '#E86A4C'}


def pattern(im, rows, x, foot, legend):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend and 0 <= x + i < N and 0 <= foot - len(rows) + 1 + j < N:
                im[foot - len(rows) + 1 + j, x + i] = arr(legend[ch])


def pot(im, x, foot, flower, big=0):
    """A clay pot with a leafy plant and a few flowers."""
    rows = [('.gGf..', 'gfGgG.', 'GgGGfg', '.GgGG.', '..TTt.', '..Ttt.'), ('..gGf...', 'gfGGgGg.', 'GgGfGGfg', '.GGgGGG.',
             'GgGGGgG.', '..TTTt..', '..TTtt..', '...Tt...')][big]
    pattern(im, rows, x, foot, {'g': ramp('tx_oak', 7.2), 'G': ramp('tx_oak', 4.4), 'f': flower,
                                'T': ramp('tx_canyon', 6.4), 't': ramp('tx_canyon', 3.6)})


_STILL = {}


def still(art):
    """Everything that never moves: the picture above the water, the water's mask and what it mirrors, the lights."""
    if art in _STILL:
        return _STILL[art]
    P, T = PLAN[art], TREES[art]
    hz = P['hz']
    im = sky(P['sky'], hz)
    # the far bank: two unlike ranks of round crowns, hazy, with the afterglow between them
    for k, (name, lo, seed, row, amp) in enumerate((('tx_haze', 2.6, 3, hz - 1, 7), ('tx_oak', 2.0, 8, hz + 3, 8))):
        line = row - amp * vn(XX, 0 * XX, 7.5, seed) - 2.2 * vn(XX, 0 * XX, 2.6, seed + 1)
        on = YY >= np.round(line)
        s = lo + 1.5 * np.clip(1 - (YY - line) / 5, 0, 1) + 1.2 * (vn(XX, YY, 2.4, seed + 2) - 0.5)
        im[on] = colours(name, whole(s, 2))[on]
    # the far river, seen through the arch, is mirrored like the rest
    wx, wz = level(P, 0)
    gx, gz = level(P, WALK)
    face, lining, through, stone = bridge(P)
    u, h = upright(P)
    z_face = NEAR_FACE + SKEW * gx
    far_row = int(round(put(P, 0, 27)[1]))
    river = YY >= far_row
    # the far bank under the arch: shrubs, a pale walk, and the lights there
    on = (YY >= hz) & (YY < far_row)
    im[on] = colours('tx_oak', whole(2.2 + 2.6 * vn(XX, YY, 2.2, 40), 2))[on]
    im[far_row - 1] = colours('tx_river_stone', whole(4.4 + 1.6 * vn(XX[0], 0 * XX[0], 5.0, 41), 2))
    # stone walks
    lit = 4.6 + 1.6 * np.exp(-((XX - 8) / 12) ** 2) + 0.9 * (_hash(np.floor(gx / 0.9), np.floor(gz / 1.1), 7) - 0.5)
    lw = left_bank(gx, gz) & (gz < 17)
    lw0 = left_bank(wx, wz) & (wz < 20) & ~lw
    im[lw] = colours('tx_river_stone', whole(lit, 2))[lw]
    edge = lw & ~np.roll(lw, -1, 0)
    im[edge] = colours('tx_river_stone', 7.4 + 0 * XX)[edge]
    side = lw0 & ~lw & (np.cumsum(lw, 0) > 0)
    im[side] = colours('tx_river_stone', whole(2.2 + 0.9 * (_hash(np.floor(XX / 3 + YY), YY, 2) - 0.5), 2))[side]
    river &= ~(lw | side)
    behind = (YY < np.round(put(P, 0, 17, WALK)[1]) + 1) & (YY >= hz + 1) & (XX < put(P, MID - 7, 14)[0])
    if behind.any():
        im[behind] = colours('tx_oak', whole(2.2 + 2.4 * vn(XX, YY, 2.0, 21), 2))[behind]
    # the bridge over them
    solid = face | lining
    im[solid] = colours('tx_river_stone', whole(stone, 2))[solid]
    river &= ~solid
    river |= through & (YY >= far_row)
    # the left cypress and what stands on the walk
    W = Tones()
    stroke(W, T['trunks'][0], 'tx_wood', 3.0)
    bark(W, T['trunks'][0])
    W.lay(im)
    if art:
        umbrella(im, 9, 37, 'sp_lemon', 9, 10)
        pattern(im, ['h.', 's.', 'tt', 'tt', 'n.', 'nn'], 16, 38, WALKERS)
        pattern(im, ['.h', '.d', 'yy', 'yy', '.m', 'mm'], 19, 38, WALKERS)
    else:
        umbrella(im, 9, 44, 'sp_lemon', 8, 9)
        pattern(im, ['h.', 's.', 'tt', 'tt', 'n.', 'nn'], 15, 45, WALKERS)
        pattern(im, ['.h', '.d', 'yy', 'yy', '.m', 'mm'], 18, 45, WALKERS)
    # the mirror: each column about its own waterline
    front = np.round(hz + P['f'] * EYE * (1 - SKEW * (XX[0] + 0.5 - P['cx']) / P['f']) / NEAR_FACE).astype(int)
    bank = [int(np.argmax(river[:, x] & (YY[:, x] >= hz + 6))) for x in range(N)]
    arch_left = int(round(put(P, MID - HALF, NEAR_FACE + SKEW * (MID - HALF))[0]))
    feet = np.round(np.interp(XX[0], [0, arch_left], [bank[0], front[arch_left]])).astype(int)
    feet = np.where(XX[0] < arch_left, np.minimum(feet, bank), front)
    back = im.copy()
    drawn = np.abs(im - colours('tx_river_stone', whole(stone, 2))).sum(-1) < 1
    on = solid & drawn
    back[on] = colours('tx_river_stone', 0.4 + 0.62 * stone)[on]
    on = lw & (np.abs(im - colours('tx_river_stone', whole(lit, 2))).sum(-1) < 1) | edge | side
    back[on] = colours('tx_river_stone', 3.4 + 0 * XX)[on]
    # the water near the bridge mirrors the far shrubs under the arch, not the far river
    deep = through & (YY >= far_row - 1)
    back[deep] = colours('tx_oak', whole(1.6 + 3.0 * vn(XX + 9, YY, 2.6, 43), 2))[deep]
    # crowns and the near bank
    C = Tones()
    crown(C, T['crowns'])
    nw = right_bank(gx, gz) & (gz < z_face)
    C.lay(im)
    C.lay(back)
    near = 5.0 + 1.3 * (YY - hz) / 30 + 1.0 * (_hash(np.floor(gx / 0.8), np.floor(gz / 0.7), 17) - 0.5)
    im[nw] = colours('tx_river_stone', whole(near, 2))[nw]
    lip = nw & ~np.roll(nw, 1, 1)
    im[lip] = colours('tx_river_stone', 8.2 + 0 * XX)[lip]
    river &= ~nw
    bare = im.copy()
    W = Tones()
    stroke(W, T['trunks'][1], 'tx_wood', 3.0)
    bark(W, T['trunks'][1])
    W.lay(im)
    if art:
        pot(im, 56, 62, '#FF8AC8', 1)
        umbrella(im, 51, 61, 'sp_blue', 13, 14)
    else:
        pot(im, 56, 63, '#FF8AC8', 1)
        umbrella(im, 51, 62, 'sp_blue', 12, 13)
    things = np.abs(im - bare).sum(-1) > 1
    river &= ~things
    # the lights
    lights = []
    for (a, b, sag, gap, letters) in T['swags']:
        dots, wire = swag(*a, *b, sag, GAPS[gap], letters)
        for x, y in wire:
            if 0 <= x < N and 0 <= y < N and not (C.step[y, x] >= 0):
                im[y, x] = im[y, x] * 0.72
        lights += dots
    lights += wound(T['trunks'][0], 13 if art else 27, 34 if art else 41, 'waawa', 0)
    lights += wound(T['trunks'][1], 12 if art else 30, 50 if art else 53, 'awwaw', 2)
    lights += [q for q in T['far'] if through[q[1], q[0]]]
    _STILL[art] = dict(P=P, calm=not art, im=im, river=river, back=back, feet=feet, lights=lights,
                       hole=through | lining, through=through, far_row=far_row, wx=wx, wz=wz, near=nw | things)
    return _STILL[art]


# ---- the boat: a flat open hull, modelled in metres and turned to its heading

PATH = np.array([(13.0, 21.0), (9.0, 20.0), (4.6, 17.0), (1.6, 13.6), (-0.6, 11.4), (-3.4, 9.6), (-7.0, 8.6), (-12.0, 8.1),
                 (-17.0, 8.0)])


def _path():
    pts = []
    for i in range(len(PATH) - 1):
        p0, p1, p2, p3 = (PATH[min(max(j, 0), len(PATH) - 1)] for j in (i - 1, i, i + 1, i + 2))
        for t in np.linspace(0, 1, 40, endpoint=False):
            pts.append(0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                              + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    pts = np.array(pts)
    return pts, np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pts, axis=0).T))])


TRACK, ALONG = _path()
HERO = 17.0                           # how far along the path the boat is at frame 0
STEP = 0.78                           # metres a pose
BACK = 15                             # from this pose on it is the boat coming round again


def boat_at(p):
    """The boat's middle and heading at pose p (it leaves on the left, and comes back round from upstream)."""
    s = HERO + STEP * (p if p < BACK else p - BEATS)
    s = min(max(s, 0.0), ALONG[-1] - 0.01)
    i = int(np.searchsorted(ALONG, s, side='right')) - 1
    a, b = TRACK[max(0, i - 8)], TRACK[min(len(TRACK) - 1, i + 8)]
    d = (b - a) / np.hypot(*(b - a))
    return TRACK[i], d


HULL = [(-3.3, -1.25), (2.0, -1.35), (2.9, -1.05), (3.45, -0.45), (3.45, 0.45), (2.9, 1.05), (2.0, 1.35), (-3.3, 1.25)]
# passengers: metres along the boat and across it, shirt, hair, skin
SEATS = [(-2.6, 0.0, '#F4E8D0', '#3A2238', '#A8674A', 1), (-1.3, 0.85, '#FFC848', '#5A3430', '#E8A888', 0),
         (0.3, 0.85, '#58C8C0', '#241C34', '#8A5040', 0), (2.0, 0.8, '#F4E8D0', '#6A4030', '#F0B898', 0),
         (-1.1, -0.85, '#8C7CF0', '#241C34', '#C88468', 0), (0.8, -0.85, '#FF9C50', '#3A2238', '#E8A888', 0)]


def boat(S, p):
    """The boat at pose p: {(x, row): (colour, how far behind the bridge's near face)}, and its waterline by column."""
    P = S['P']
    c, d = boat_at(p)
    n = np.array([-d[1], d[0]])

    def place(a, b, h):
        q = c + d * a + n * b
        return put(P, q[0], q[1], h)

    up = 5
    im = Image.new('L', (N * up, N * up), 0)
    dr = ImageDraw.Draw(im)
    rim = [0.85 + (0.32 * max(0, (a - 1.6) / 1.8)) for a, _ in HULL]
    poly = lambda pts, v: dr.polygon([(x * up, y * up) for x, y in pts], fill=v)  # noqa: E731
    edges = []
    for i in range(len(HULL)):
        j = (i + 1) % len(HULL)
        (a0, b0), (a1, b1) = HULL[i], HULL[j]
        mid = c + d * (a0 + a1) / 2 + n * (b0 + b1) / 2
        out = d * (b1 - b0) - n * (a1 - a0)
        out = out / np.hypot(*out)
        seen = out @ mid < 0
        edges.append((seen, out, i, j))
    poly([place(a, b, r) for (a, b), r in zip(HULL, rim)], 1)                   # the inside, in shade
    poly([place(a * 0.9, b * 0.72, 0.3) for a, b in HULL], 2)                    # the deck
    cells, own = {}, {}

    def behind(x, z):
        return z - SKEW * x - NEAR_FACE

    def settle_cells(colour_of):
        g = np.asarray(im).reshape(N, up, N, up).transpose(0, 2, 1, 3).reshape(N, N, up * up)
        for y, x in zip(*np.nonzero((g > 0).sum(-1) * 2 > up * up)):
            v = np.bincount(g[y, x], minlength=40)
            v[0] = 0
            cells[(int(x), int(y))] = colour_of(int(np.argmax(v)))

    settle_cells(lambda v: (ramp('tx_river_boat', 2.4), 'in') if v == 1 else (ramp('tx_river_stone', 5.0), 'deck'))
    # the far rim, a line of light
    for seen, out, i, j in edges:
        if not seen:
            (x0, y0), (x1, y1) = place(*HULL[i], rim[i]), place(*HULL[j], rim[j])
            for q in pk.line(math.floor(x0), math.floor(y0), math.floor(x1), math.floor(y1)):
                cells[q] = (ramp('tx_river_boat', 5.6), 'rim')
    # the people, far ones first
    people = sorted(SEATS, key=lambda s: -(c + d * s[0] + n * s[1])[1])
    for a, b, shirt, hair, skin, stands in people:
        q = c + d * a + n * b
        k = P['f'] / q[1]
        x, y = put(P, q[0], q[1], 0.75 + 0.35 * stands)
        x, y = int(round(x - 0.5)), int(round(y))
        big = k > 4.3
        tall = (3 if big else 2)
        for j in range(tall):
            for i in (0, 1):
                cells[(x + i, y - j)] = (shirt if i == 0 or not big else hexc(arr(shirt) * 0.8), 'person')
        cells[(x, y - tall)] = cells[(x + 1, y - tall)] = (skin, 'person')
        cells[(x, y - tall - 1)] = cells[(x + 1, y - tall - 1)] = (hair, 'person')
        for j in range(tall + 2):
            own[(x, y - j)] = own[(x + 1, y - j)] = behind(*q)
    # the sides that face us, over the people's laps
    im.paste(0, (0, 0, N * up, N * up))
    tones = {}
    for seen, out, i, j in edges:
        if seen:
            v = 10 + i
            tones[v] = 4.6 - 2.2 * out[0] * 0.8 + (0.6 if out[1] < -0.8 else 0)
            poly([place(*HULL[i], rim[i]), place(*HULL[j], rim[j]), place(*HULL[j], 0), place(*HULL[i], 0)], v)
    settle_cells(lambda v: (ramp('tx_river_boat', round(2 * tones[v]) / 2), 'side'))
    for seen, out, i, j in edges:
        if seen:
            (x0, y0), (x1, y1) = place(*HULL[i], rim[i]), place(*HULL[j], rim[j])
            for q in pk.line(math.floor(x0), math.floor(y0), math.floor(x1), math.floor(y1)):
                cells[q] = (ramp('tx_river_boat', 8.2), 'rim')
    # a dark line where it meets the water
    low = {}
    for (x, y), (_, part) in cells.items():
        if part == 'side':
            low[x] = max(low.get(x, 0), y)
    for x, y in low.items():
        cells[(x, y)] = (ramp('tx_river_boat', 0.6), 'line')
    out = {}
    for (x, y), (col, part) in cells.items():
        if 0 <= x < N and 0 <= y < N:
            if part == 'person' and (x, y) in own:
                w = own[(x, y)]
            else:
                z = P['f'] * (EYE - {'rim': 0.85, 'line': 0.1, 'side': 0.4}.get(part, 0.6)) / (y + 0.5 - P['hz'])
                w = behind((x + 0.5 - P['cx']) / P['f'] * z, z)
            out[(x, y)] = (col, w)
    return out, low


# ---- the water

def wake(S, p):
    """How much each pixel of water is stirred (0..1), and where the wake's crests catch the light."""
    stir, crest = np.zeros((N, N)), np.zeros((N, N))
    for age in range(0, 12):
        q = p - age
        c, d = boat_at(q % BEATS)
        n = np.array([-d[1], d[0]])
        rx, rz = S['wx'] - c[0], S['wz'] - c[1]
        a, b = rx * d[0] + rz * d[1] + 2.6, np.abs(rx * n[0] + rz * n[1])
        on = np.abs(a) < 1.4
        fade = math.exp(-age / 4.2)
        stir = np.maximum(stir, on * fade * np.clip((2.2 + 0.42 * age - b) / 1.2, 0, 1))
        arm = on & (np.abs(b - (1.2 + 0.34 * age)) < 0.24)
        crest = np.maximum(crest, arm * fade)
    return stir, crest


def glows(S, p):
    """Each light's strength at pose p: slow waves of glow that cross the strings once a loop."""
    return [1 if S['calm'] and 3 < x < 61 and y < 33
            else 1 + 0.26 * math.sin(2 * math.pi * (p / BEATS - x / 46.0 - 0.13 * (y % 3))) for x, y, _ in S['lights']]


def frame_at(p, art):
    S = still(art)
    P = S['P']
    im = S['im'].copy()
    back = S['back'].copy()
    for (x, y, c), g in zip(S['lights'], glows(S, p)):
        blob(im, x, y, 1.6 if S['calm'] and y < 31 else 2.2, LIGHT[c], (0.15 if S['calm'] and y < 31 else 0.30) * g)
        blob(back, x, y, 2.2, LIGHT[c], 0.34 * g)
    top = im.copy()
    for (x, y, c), g in zip(S['lights'], glows(S, p)):
        if 0 <= x < N and 0 <= y < N:
            top[y, x] = np.clip(arr(LIGHT[c]) * (0.80 + 0.2 * g), 0, 255)
            back[y, x] = top[y, x]
    im = top
    # the water: what stands above it, turned over, sunk into the river's own blue-green
    stir, crest = wake(S, p)
    river = S['river']
    pair = np.floor(YY / 2)
    slide = np.round((1.0 + 1.6 * (YY - P['hz']) / 38) * (_hash(pair, 0 * pair, 31) - 0.5) * 2)
    sway = np.where((pair + p // 2) % 2 == 0, 1, -1)
    sx = np.clip(XX + slide + np.round(3.2 * stir) * sway, 0, N - 1).astype(int)
    feet = S['feet'][None, :].repeat(N, 0)
    feet = np.where(YY < feet, S['far_row'], feet)          # the river beyond the bridge, seen under the arch
    up = np.clip(2 * feet - 1 - YY, 0, N - 1)
    sy = np.clip(np.round(feet - 1 - (feet - 1 - up) * 1.12), 0, N - 1).astype(int)
    seen = back[sy, sx]
    luma = seen @ np.array([0.299, 0.587, 0.114])
    depth = (YY - P['hz']) / (N - P['hz'])
    body = colours('tx_water', whole(np.clip(1.0 + luma / 70.0 + 0.5 * depth - 0.6 * stir, 0.6, 4.6), 2))
    mixed = body * 0.34 + seen * 0.64 * np.array([1.0, 0.92, 1.04])
    im[river] = mixed[river]
    return im, S, stir, crest


def lights_on_water(im, S, p, stir):
    """Each light's broken bars below the mirror line: short level dashes, offset row by row, torn apart by the wake."""
    river = S['river']
    for i, ((x, y, c), g) in enumerate(zip(S['lights'], glows(S, p))):
        if not 0 <= x < N or S['feet'][x] >= N:
            continue
        foot = S['feet'][x]
        row = 2 * foot - 1 - y + int(round((foot - y) * 0.12))
        for j, (dy, wide, s) in enumerate(((0, 2, 0.8), (2, 3, 0.5), (4, 1, 0.5), (6, 2, 0.26))):
            yy = row + dy
            if not 0 <= yy < N:
                continue
            k = x + (0, 1, -1, 0, 1)[(i + j) % 5]
            a = stir[yy, min(N - 1, max(0, k))]
            k += int(round(2.4 * a)) * (1 if (yy // 2 + p // 2) % 2 else -1)
            for q in range(k, k + wide):
                if 0 <= q < N and river[yy, q]:
                    im[yy, q] = im[yy, q] + (arr(LIGHT[c]) - im[yy, q]) * s * g * (1 - 0.45 * a)


def picture(p, art):
    im, S, stir, crest = frame_at(p, art)
    lights_on_water(im, S, p, stir)
    river = S['river']
    on = river & (crest * (0.75 + 0.5 * _hash(np.floor(XX / 3), YY, 12)) > 0.30)
    im[on] = im[on] + (colours('tx_water', 7.4 + 0 * XX)[on] - im[on]) * np.clip(0.9 * crest[on], 0, 0.75)[:, None]
    cells, low = boat(S, p)

    def shows(x, y, w):
        """Not behind the near bank, and not behind the bridge's stone."""
        return not S['near'][y, x] and (w <= 0 or (S['hole'] if w < THICK else S['through'])[y, x])

    def dusk(w):
        """The shade under the bridge and beyond it."""
        return round(10 * min(1, max(0.5, 1 - 0.12 * max(0, w)))) / 10

    # the boat's own reflection: its colour in broken bars
    bars = {}
    for x, y in low.items():
        if (x, y) not in cells:
            continue
        w = cells[(x, y)][1]
        for j in range(1, 6):
            yy, xx = y + j, x + (0, 0, 0, 1, 1, -1)[j]
            if 0 <= xx < N and 0 <= yy < N and river[yy, xx] and shows(x, y, w) and (j < 4 or (xx // 3 + j) % 2):
                bars[(xx, yy)] = max(bars.get((xx, yy), 0), (0.8, 0.62, 0.5, 0.36, 0.24)[j - 1] * dusk(w))
    for (x, y), a in bars.items():
        im[y, x] += (arr(ramp('tx_river_boat', 2.4)) - im[y, x]) * a
    for (x, y), (col, w) in cells.items():
        if shows(x, y, w):
            im[y, x] = arr(col) * dusk(w) + arr('#1A1650') * (1 - dusk(w))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(picture(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'river')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(ramp(name, i / 10))) for t in TEXT
               for name, top in SAFE.items() for i in range(round(top * 10) + 1)) >= 4.5
    skies = {'dusk': [(y, ramp('tx_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = {hexc(c) for c in sky(PLAN[False]['sky'], PLAN[False]['hz'])[0:27, 40]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
