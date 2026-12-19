"""storm-chasers: a turquoise pickup races down a dirt road through windblown wheat as a tornado crosses the field behind it, on a 64x64 LED panel.

The picture. A still from a disaster movie that never existed. A wide dark storm cloud roofs the panel, its anvil edge lit gold at the upper right. From its lowered base at the left hangs the tornado: slate blue and violet-grey, tan along the
side that faces the light, leaning a little, narrow at the foot, where it stands in a skirt of dust. Under the cloud the sky is clear in a strip of sea green, gold and orange along the horizon. A pickup of our own design, turquoise with a cream roof and
a cream sill, comes toward us and to the right on a pale dirt road, with a spare wheel in its bed, a driver, a passenger and a tail of dust. The far farm's roof is the only red.

The camera travels with the truck, a little ahead of it and to its side. The two heroes then stay whole and well placed in every frame, and the loop closes by construction: the ground, the fence posts and the dust run back down the road by exactly
four post gaps a loop.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The passenger points back at the funnel out of the open window, then draws the arm in. A light wakes inside the anvil and one fine branch grows in it and fades,
while a torn scrap and two straws blow past toward the storm. It is quiet, the funnel sways back to where it stood, and the arm comes out again. The truck rides up a pixel on its springs four times. Nobody is hurt and the far farm stands.

The face. The cloud behind the clock and the date is one even dark tone, so a light text pair is used. The funnel hangs below row 28; the lightning stays in the side column. Nothing at x 10-54 above row 28 changes.

Helpers to copy: Camera (a ground plane seen from beside a road: distance along and across it, for any pixel), funnel (a turning tornado), skirt (its dust), truck (a small vehicle built from flat faces in metres), plume (dust behind it)."""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'storm-chasers'
FRAMES, SPEED = 48, 200
META = {"title": "Storm Chasers", "category": "creative",
        "description": "A turquoise pickup races down a dirt road through windblown wheat as a tornado crosses the field behind it and lightning glows inside the storm. #storm #tornado #pixelart"}
# a light pair for a dark cloud: a straw-white clock and an amber date
TEXT = ('#FFF6DC', '#FFCB6E')

# Ramps of this picture, shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # storm cloud: blue black (0-1), slate blue (2-3), violet slate (4-5), mauve (6), apricot (7-8), pale gold (9-10)
    'fm_storm_cloud': pk.make_ramp(['#141C3C', '#2A3A62', '#4C5684', '#8A7498', '#EEA468', '#FFE9A4']),
    # the funnel: ink blue (0-1), slate (2-3), violet grey (4-5), dusky rose (6), tan (7-8), cream (9-10)
    'fm_storm_funnel': pk.make_ramp(['#1A2444', '#34446C', '#5E6690', '#93809C', '#D8A67C', '#FFE2AC']),
    # the clear strip under the cloud: slate (0-1), sea green (2-4), straw green (5-6), gold (7-8), orange at the horizon (9-10)
    'fm_storm_strip': pk.make_ramp(['#2C4468', '#3E7480', '#7EA888', '#DCCB78', '#FFC254', '#FF9A48']),
    # clear evening sky beyond the anvil: deep teal (0-2), sea blue (3-5), pale green (6-7), cream (8-10)
    'fm_storm_clear': pk.make_ramp(['#1E4A74', '#34789A', '#6CB0AE', '#C4D8A4', '#FFE6A0']),
    # ripe wheat under a storm: plum (0-1), umber (2-3), bronze (4-5), gold (6-7), straw (8-9), cream (10)
    'fm_storm_wheat': pk.make_ramp(['#452A4C', '#7A4844', '#B27634', '#E0A638', '#F8D064', '#FFF0B4']),
    # the dirt road and its dust: plum (0-1), mauve brown (2-3), clay (4-5), sand (6-7), pale cream (8-10)
    'fm_storm_road': pk.make_ramp(['#4E3650', '#80605E', '#B48C70', '#DCB88E', '#F6DEB4', '#FFF4DA']),
    # dust round the funnel's foot: plum (0-2), mauve (3-5), clay (6-7), tan (8-10)
    'fm_storm_murk': pk.make_ramp(['#3E3452', '#6A5468', '#957264', '#C69A74', '#ECC894']),
    # the truck's paint: deep sea (0-1), turquoise (3-5), clean aqua (6-8), pale (9-10)
    'fm_storm_turquoise': pk.make_ramp(['#0E3450', '#127488', '#1AA8AC', '#4CCFC2', '#96E8D2', '#F0FFF2']),
    # the passenger's sleeve: wine (0-1), coral (4-6), light coral (7-9)
    'fm_storm_coral': pk.make_ramp(['#5A1638', '#A83244', '#F0583C', '#FF9068', '#FFD0AC']),
    # the farm's red roof: wine (0-1), crimson (2-3), red (4-5), vermilion (6-7), orange light (8-10)
    'fm_storm_red': pk.make_ramp(['#3A0C2C', '#86162E', '#CC2428', '#F24A30', '#FF8E58', '#FFD4A4']),
    # cream paint: slate (0-2), lilac grey (3-5), cream (6-8), white (9-10)
    'fm_storm_cream': pk.make_ramp(['#3E4468', '#76789A', '#B8AEB4', '#EEDCBE', '#FFF6DC']),
    # tyres, window glass, boots: ink (0-2), slate (3-5), glass blue (6-8), pale (9-10)
    'fm_storm_dark': pk.make_ramp(['#15142A', '#2C2C46', '#4C5872', '#7C9CAA', '#C4DCD2']),
    # headlamps and the light they throw
    'fm_storm_lamp': pk.make_ramp(['#80503C', '#D88C40', '#FFC85A', '#FFEAA0', '#FFFCE8']),
    # lightning inside the cloud, from the cloud's own slate to lilac white
    'fm_storm_bolt': pk.make_ramp(['#1C2648', '#3E4C86', '#7C7CC4', '#C0B8F0', '#F4F0FF']),
    # skin, dark (2) to fair (8), and hair
    'fm_storm_skin': pk.make_ramp(['#3A1C20', '#74402E', '#AE6C48', '#E0A274', '#FFD8B0']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


FINE = ('fm_storm_cloud', 'fm_storm_strip', 'fm_storm_clear')              # ramps laid in quarter steps; the others in half steps
BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0, round_x=None):
    """Smooth value noise in 0..1 on arrays, features about `scale` long in x (1 in y when round_x is given). round_x: the noise repeats after this many features along x."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / (1.0 if round_x else scale)
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    x1 = x0 + 1
    if round_x:
        x0, x1 = np.mod(x0, round_x), np.mod(x1, round_x)
    a, b = _hash(x0, y0, seed), _hash(x1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x1, y0 + 1, seed)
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
    """A painting kept as ramp and step for each pixel instead of colour, so that light can be laid on afterwards along each material's own ramp and never turns grey."""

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
        x, y = int(math.floor(x + 0.5)), int(math.floor(y + 0.5))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, *legend[ch])

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the ground, seen from beside the road

class Camera:
    """A level camera over a straight road. Everything is in metres from the truck's middle: s along the road, forward positive; t across it, our side positive; z up. turn: the angle between the road and our line of sight."""

    def __init__(self, horizon, middle, focal, eye, away, turn=40.0):
        self.horizon, self.middle, self.focal, self.eye, self.away = horizon, middle, focal, eye, away
        a = math.radians(turn)
        self.along, self.across = (math.sin(a), -math.cos(a)), (-math.cos(a), -math.sin(a))      # (right, away from us)

    def at(self, s, t, z):
        """The panel place (column, row) of a point."""
        right = s * self.along[0] + t * self.across[0]
        deep = self.away + s * self.along[1] + t * self.across[1]
        return self.middle + self.focal * right / deep, self.horizon + self.focal * (self.eye - z) / deep

    def plane(self, z):
        """s and t of every pixel of the panel on a level plane at height z; NaN above the horizon."""
        with np.errstate(divide='ignore', invalid='ignore'):
            deep = np.where(YY + 0.5 > self.horizon, self.focal * (self.eye - z) / (YY + 0.5 - self.horizon), np.nan)
        right = (XX + 0.5 - self.middle) * deep / self.focal
        deep = deep - self.away
        return right * self.along[0] + deep * self.along[1], right * self.across[0] + deep * self.across[1]


GAP = 4.0                             # metres between fence posts
LAP = 4 * GAP                         # metres the ground runs back in one loop
ROAD = 2.5                            # half the road's width


def field(T, C, p):
    """Wheat on both sides and the road between. All of it runs back along the road by LAP a loop; its folds lie along the road, so only the soft bands of wind and the darker clods cross a pixel."""
    run = LAP * p / BEATS
    far = YY + 0.5 > C.horizon
    for side, z in (('far', 0.0), ('road', 0.0), ('near', 0.9)):
        s, t = C.plane(z)
        g = s + run
        deep = np.nan_to_num(C.focal * (C.eye - z) / np.maximum(YY + 0.5 - C.horizon, 0.3))
        if side == 'road':
            on = far & (np.abs(t) < ROAD + 0.30 * (vn(g, 0 * g, 2.0, 41, 8) - 0.5))
            rut = np.abs(np.abs(t + 0.1) - 0.85)
            tone = 6.6 - 1.3 * (rut < 0.32) + 0.7 * ((np.abs(t) < 0.38)) - 0.9 * (np.abs(t) > ROAD - 0.45)
            tone = tone + 1.0 * np.clip(1.4 - deep / 14, -0.6, 0) - 0.9 * (vn(g, t * 2.2, 2.0, 43, 8) > 0.70)
            T.put(on, 'fm_storm_road', whole(tone, 2))
            continue
        on = far & ((t < -ROAD + 0.2) if side == 'far' else (t > ROAD + 0.45 + 0.5 * (vn(g, 0 * g, 2.0, 45, 8) - 0.5)))
        lean = g + 0.5 * np.abs(t)                                         # combed over by the wind
        comb = vn(lean, np.abs(t) / (0.32 + 0.035 * deep), 2.0, 47, 8)
        comb = 0.65 * comb + 0.35 * vn(lean, np.abs(t) / (0.16 + 0.018 * deep), 1.0, 48, 16)
        wind = np.sin(2 * math.pi * ((g + 0.8 * t) / 16.0 - 2 * p / BEATS) + 1.3 * np.sin(t / 5.0))
        wide = np.sin(2 * math.pi * (XX / 46.0 + (YY - C.horizon) / 12.0 - p / BEATS))
        tone = 5.0 + 5.2 * (comb - 0.5) * np.clip(1.5 - deep / 60, 0.3, 1) + 1.0 * np.clip(wind, -0.6, 1) + 0.7 * wide * np.clip(deep / 40 - 0.3, 0, 1)
        tone = tone - (0.75 if side == 'near' else 0.0) - 0.8 * ease((YY - 54) / 12) + 0.8 * ease((XX - 20) / 44)
        T.put(on, 'fm_storm_wheat', whole(np.clip(tone, 3.0 if side == 'far' else 2.0, 8.4), 1))
        if side == 'far':                                                  # the wheat's shaded foot along the verge
            T.put(on & (t > -ROAD - 0.45), 'fm_storm_wheat', 3.0)
    T.put((YY + 0.5 > C.horizon) & (YY - 0.5 < C.horizon), 'fm_storm_wheat', whole(4.0 + 1.6 * ease((XX - 14) / 40), 1))


# bent wheat near us, hand drawn in pairs at two sizes, the heavy heads blown over toward the storm
EARS = {2: ('Y.............', '.YY...Y.......', '.YYy...YY.....', '..yYy..YYy....', '..b.yg..yYy...', '.....g..b.yg..', '.....g.....g..', '......g....g..', '......g.....g.'), 1: ('Y........', '.YY.Y....', '.yYy.YY..', '..b.gyYy.', '....gb.g.', '.....g.g.')}


def ears(T, C, p):
    """A few ears that stand up out of the field near us. They are fixed to the ground and run back with it; each row of them repeats once a loop."""
    run = LAP * p / BEATS
    for i, (t, many, kind) in enumerate(NEAR):
        for lap in range(-3, 3):
            for n in range(many):
                j = float(_hash(float(n), float(i), 61))
                s = (n + 0.6 * j) * LAP / many - run + lap * LAP
                x, y = C.at(s, t, 0.5)
                T.sprite(EARS[kind], int(math.floor(x)) - 6, int(math.floor(y)), WHEAT)


NEAR = ((3.6, 5, 1), (4.4, 4, 2), (5.3, 4, 2))                            # rows of ears on our side: metres from the road's middle, how many a loop, size
WHEAT = dict(Y=('fm_storm_wheat', 7.5), y=('fm_storm_wheat', 6.0), g=('fm_storm_wheat', 5.5), b=('fm_storm_wheat', 3.0))


def fence(T, C, p):
    """Even posts along the far side of the road, each running back to the next one's place four times a loop."""
    run = (LAP * p / BEATS) % GAP
    for i in range(16, -6, -1):
        s = -i * GAP + 2.0 - run
        x, y = C.at(s, -ROAD - 0.9, 0)
        _, top = C.at(s, -ROAD - 0.9, 1.5)
        if not -1 <= x <= N or y - top < 2.0:
            continue
        x, top, y = (int(math.floor(v + 0.5)) for v in (x, top, y))
        for yy in range(top, y + 1):
            T.dot(x, yy, 'fm_storm_wheat', 2.0 if yy > top else 4.0)


# ---- the storm

def cloud(T, P):
    """The cloud: one even step above its base line, then hand-laid lobes hanging from it, lit from the lower right, where the light is; last the gold rim of the anvil. lumps: (column, row, half width, half height, light)."""
    low = np.interp(XX, *zip(*P['base'])) + 1.6 * (vn(XX, 0 * XX, 4.0, 4) - 0.5)
    edge = np.interp(YY, *zip(*P['edge'])) + 1.5 * (vn(YY, 0 * YY, 3.0, 8) - 0.5)
    inside = (YY <= low) & (XX <= edge)
    T.put(inside, 'fm_storm_cloud', P['plain'])
    for x, y, w, h, light in P['lumps']:
        u, v = (XX - x) / w, (YY - y) / h
        on = (np.hypot(u, v) + 0.14 * (vn(XX, YY, 3.2, int(x) + 80) - 0.5) < 1) & inside
        own = np.hypot(u - 0.42, v - 0.46) + 0.16 * (vn(XX, YY * 1.4, 4.0, int(x) + 90) - 0.5)
        T.put(on, 'fm_storm_cloud', np.maximum(P['floor'], np.select([own < 0.45, own < 0.85, own < 1.2], [3.6, 2.6, 1.8], 1.0) + light))
    rim = edge - XX
    for a, step in ((4.6, 5.0), (3.0, 6.75), (1.7, 8.25), (0.9, 9.5)):
        T.put(inside & (rim <= a + 0.7 * (vn(XX, YY, 2.6, 12) - 0.5)) & (YY <= P['gold']), 'fm_storm_cloud', step)
    return inside


def sky(T, P):
    """Behind it all: clear evening sky past the anvil, and the bright strip from under the cloud to the horizon."""
    T.put(YY < 64, 'fm_storm_clear', whole(np.interp(YY, *zip(*P['clear'])) - 0.03 * (64 - XX), 4))
    s = np.interp(YY - 0.05 * (XX - 32), *zip(*P['strip']))
    on = YY > np.interp(XX, *zip(*P['base'])) - 4
    T.put(on & (XX <= np.interp(YY, *zip(*P['edge'])) + 1), 'fm_storm_strip', whole(s, 4))


def light_up(T, P, power, still):
    """The soft glow and one fine branch inside the cloud, at a strength of 0 to 1; still: pixels that may not change."""
    if power <= 0:
        return
    x, y, w, h, up = P['glow']
    d = np.hypot((XX - x) / w, (YY - y) / h) + 0.45 * (vn(XX, YY, 3.6, 22) - 0.5)
    on = (T.name == T.index('fm_storm_cloud')) & (T.step < 4.6) & ~still
    T.step = np.where(on, np.minimum(4.9, T.step + whole(up * power * np.clip(1.3 - 1.3 * d, 0, 1), 2)), T.step)
    reach = ease(power * 1.5)
    for i, path in enumerate(P['bolt']):
        dots = []
        for a, b in zip(path, path[1:]):
            dots += [q for q in pk.line(*a, *b) if not dots or q != dots[-1]]
        for q in dots[:int(round(len(dots) * reach))]:
            if not still[q[1], q[0]]:
                T.dot(*q, 'fm_storm_bolt', (9.4 if i == 0 else 6.6) * power ** 0.7 + 0.6)


def spine(P, y, p):
    """The funnel's middle column and half width at a row."""
    top, foot = P['top'], P['foot']
    h = np.clip((y - top) / (foot - top), 0, 1)                            # 0 at the cloud, 1 on the ground
    x = np.interp(h, *zip(*P['lean'])) + P['sway'] * np.sin(2 * math.pi * p / BEATS - 1.1 * h) * h ** 1.3
    return x, np.interp(h, *zip(*P['wide'])), h


def funnel(T, P, p):
    """The tornado: long streaks of cloud wound round it on a slant travel across its front, one turn a loop, in tones a step apart. Slate to the left, tan along the right, where the light is."""
    x, w, h = spine(P, YY, p)
    low = np.interp(XX, *zip(*P['base'])) + 1.6 * (vn(XX, 0 * XX, 4.0, 4) - 0.5)
    rows = (YY > low - 1.5) & (YY <= P['foot'])
    u = (XX + 0.0 - x) / w
    round_ = np.arcsin(np.clip(u, -1, 1))
    turn = (round_ / (2 * math.pi) + p / BEATS + 0.80 * h) * 8                # eight streaks round it
    streak = vn(turn, h * 2.6, 1.0, 31, 8)
    fine = vn(turn * 2, h * 9.0, 1.0, 33, 16)
    rag = (0.9 * (vn(turn * 1.0, h * 8.0, 1.0, 35, 8) - 0.5)) / np.maximum(w, 1) * 1.6
    on = rows & (np.abs(u) < 1 + rag)
    tone = np.interp(u, (-1.0, -0.72, -0.35, 0.1, 0.42, 0.66, 0.84, 1.05), (3.2, 2.0, 1.6, 2.5, 3.9, 5.8, 7.4, 8.2))
    tone = tone + 4.0 * (streak - 0.5) + 0.8 * (fine - 0.5)
    tone = np.minimum(tone, 1.2 + 22 * np.clip((YY - low) / (P['foot'] - P['top']), 0, 1) + 3.0 * np.clip(u, 0, 1))      # dark where it leaves the cloud
    T.put(on, 'fm_storm_funnel', whole(np.clip(tone, 0.5, 8.5), 1))


def puff(im, cx, cy, r, ramp, tone, strength, seed, keep=None):
    """One soft ball of dust over the picture, in four strengths, lit from the upper right."""
    u, v = (XX + 0.5 - cx) / (1.3 * r), (YY + 0.5 - cy) / r
    q = u * u + v * v + 1.1 * (vn(XX - round(cx), YY - round(cy), 2.0, seed) - 0.5)
    thick = np.clip(2.4 * (1.0 - q), 0, 1) * strength
    thick = np.ceil(thick * 4 - 0.4) / 4
    if keep is not None:
        thick = thick * keep
    c = colours(ramp, whole(np.clip(tone + 1.1 * u - 1.6 * v, 0, 9.6), 1))
    im[:] = im + (c - im) * np.clip(thick, 0, 1)[..., None]


def skirt(im, P, p, front):
    """Dust flung up round the foot: unlike puffs on a flat ring, going round once a loop; the far half is laid before the funnel and the near half after it."""
    x, _, _ = spine(P, np.array([P['foot']], float), p)
    rx, ry, size = P['skirt']
    for i in range(13):
        a = 2 * math.pi * (i / 13 - p / BEATS) + 0.25 * math.sin(i * 2.4)
        if (math.sin(a) >= 0) != front:
            continue
        j, r = (float(_hash(float(i), k, 5)) for k in (3.0, 4.0))
        puff(im, float(x[0]) + 0.5 + rx * math.cos(a) * (0.8 + 0.4 * j), P['foot'] + ry * math.sin(a) - size * (0.1 + 0.8 * j), size * (0.8 + 0.6 * r), 'fm_storm_murk', (4.6 if front else 3.2) + 1.2 * math.cos(a), 1.0, 50 + i,
             YY <= P['foot'] + 2)


def plume(im, C, p, P):
    """The truck's tail of dust. Every pose a puff leaves the back wheels and stays where it was raised, so it runs back down the road as the truck goes on, swells, climbs and thins; a puff's looks repeat once a loop."""
    step = LAP / BEATS
    for age in range(18, -1, -1):
        born = (p - age) % BEATS
        a, b, c = (float(_hash(float(born), k, 7)) for k in (1.0, 2.0, 3.0))
        big = (0.30 + 0.42 * ease(age / 12.0)) * (0.75 + 0.5 * a)                # metres
        s, t = -2.3 - step * age, 2.0 * (b - 0.5) + 0.2
        x, y = C.at(s, t, big * 0.55 + 0.02 * age * c)
        scale = C.focal / (C.away + s * C.along[1] + t * C.across[1])
        puff(im, x, y, max(1.2, big * scale), 'fm_storm_road', 7.6, 0.95 * (1 - ease((age - 5) / 14.0)), 70 + born)


FARM = ('...k......', '..krr.cc..', '.krrrrccC.', '.wWWwwccC.', '.wWgwwccC.')


def farm(T, x, foot):
    """A far farmhouse and a grain bin, out of the storm's way."""
    T.sprite(FARM, x, foot, dict(k=('fm_storm_red', 2.0), r=('fm_storm_red', 3.0), w=('fm_storm_cream', 4.0), W=('fm_storm_cream', 6.5), g=('fm_storm_lamp', 6.0), c=('fm_storm_cream', 3.5), C=('fm_storm_cream', 7.0)))


# ---- the truck

LAMP = dict(L=('fm_storm_lamp', 9.6), l=('fm_storm_lamp', 7.6), o=('fm_storm_lamp', 5.0))
PAINT = 'fm_storm_turquoise'
SPARE = ('.kkk.', 'krrrk', 'krHrk', 'krrrk')
# the two in the cab: the driver behind the windscreen, the passenger at the open window, who leans out and points back at the storm
CREW = dict(h=('fm_storm_skin', 0.4), H=('fm_storm_skin', 5.0), s=('fm_storm_skin', 8.0), S=('fm_storm_skin', 6.4), b=('fm_storm_skin', 4.2), B=('fm_storm_skin', 3.0), t=('fm_storm_coral', 3.5), T=('fm_storm_coral', 5.5), w=('fm_storm_cream', 7.0))
DRIVER = ('HHH', 'SsH', '.ww')
PASSENGER = {0: ('hhh', 'hbb', 'TTt'), 1: ('...hhh', '..Tbbh', '.TTTTt'), 2: ('BB.......', '.TT......', '..TT..hhh', '...TTTbbh', '.....TTTt')}

S = 12                                # sub-samples along a pixel's side


def truck(T, C, p, lift=0, point=0):
    """The pickup, built in metres from flat faces and drawn back to front; each pixel takes the one tone that covers most of it. Our side is its right side, so the passenger is the nearer head. lift: rows the body rides up on its springs;
    point: the passenger's pose, 0 looking ahead, 1 turning, 2 pointing."""
    tones, img = [], Image.new('L', (N * S, N * S), 0)
    d = ImageDraw.Draw(img)

    def label(ramp, step):
        if (ramp, step) not in tones:
            tones.append((ramp, step))
        return tones.index((ramp, step)) + 1

    def face(pts, ramp, step, up=lift):
        d.polygon([((x) * S, (y - up) * S) for x, y in (C.at(*q) for q in pts)], fill=label(ramp, step))

    def side(outline, t, ramp, step, up=lift):
        face([(s, t, z) for s, z in outline], ramp, step, up)

    cream, dark = 'fm_storm_cream', 'fm_storm_dark'
    W = 0.95                                                               # half the body's width

    def wheel(s, t, lit):
        r = 0.48
        ring = [(s + r * math.cos(a), r + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 28, endpoint=False)]
        if lit:
            side(ring, t - 0.28, dark, 0.5, 0)
        side(ring, t, dark, 1.0, 0)
        if lit:
            side([(s + 0.30 * math.cos(a), r + 0.30 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 20, endpoint=False)], t, dark, 5.0, 0)
            a = 0.5 - 2 * math.pi * p / 8                                  # two slanted spokes in one line, never a cross: an eighth of a turn a pose
            side([(s + q * math.cos(a + b), r + q * math.sin(a + b)) for q, b in ((0.34, -0.34), (0.34, 0.10), (0.34, math.pi - 0.34), (0.34, math.pi + 0.10))], t, cream, 6.0, 0)

    face([(-2.3, -W - 0.2, 0), (2.2, -W - 0.2, 0), (2.2, W + 0.35, 0), (-2.3, W + 0.35, 0)], 'fm_storm_road', 1.5, 0)      # its shadow
    # the bed: far wall, dark floor
    face([(-2.5, -W, 1.2), (-0.4, -W, 1.2), (-0.4, W, 1.0), (-2.5, W, 1.0)], dark, 1.5)
    face([(-2.5, -W, 1.2), (-0.4, -W, 1.2), (-0.4, -W, 0.9), (-2.5, -W, 0.9)], PAINT, 2.0)
    # the cab: windscreen, our side with its window, the cream roof
    face([(1.15, -W + 0.1, 1.05), (1.15, W - 0.02, 1.05), (0.80, W - 0.14, 2.10), (0.80, -W + 0.14, 2.10)], dark, 6.5)
    side([(-0.42, 1.1), (1.18, 1.1), (0.80, 2.15), (-0.40, 2.15)], W - 0.08, PAINT, 4.0)
    side([(-0.20, 1.30), (0.88, 1.30), (0.62, 2.00), (-0.18, 2.00)], W - 0.06, dark, 5.5)
    face([(-0.48, -W + 0.12, 2.28), (0.84, -W + 0.12, 2.28), (0.84, W - 0.08, 2.28), (-0.48, W - 0.08, 2.28)], cream, 8.5)
    side([(-0.48, 2.08), (0.86, 2.08), (0.84, 2.28), (-0.48, 2.28)], W - 0.06, cream, 6.5)
    face([(0.86, -W + 0.12, 2.28), (0.86, W - 0.06, 2.28), (0.86, W - 0.06, 2.10), (0.86, -W + 0.12, 2.10)], cream, 8.0)
    # bonnet, side with its cream sill, front, bumper
    face([(1.05, -W + 0.03, 1.28), (2.3, -W + 0.05, 1.20), (2.3, W - 0.05, 1.20), (1.05, W, 1.28)], PAINT, 7.0)
    side([(-2.55, 1.22), (2.3, 1.20), (2.3, 0.52), (-2.55, 0.52)], W, PAINT, 4.5)
    side([(-2.55, 1.24), (-0.42, 1.24), (-0.42, 1.12), (-2.55, 1.12)], W, PAINT, 7.0)
    side([(-2.55, 0.68), (2.3, 0.68), (2.3, 0.50), (-2.55, 0.50)], W, cream, 6.5)
    face([(2.32, -W, 1.20), (2.32, W, 1.20), (2.32, W, 0.5), (2.32, -W, 0.5)], PAINT, 6.0)
    face([(2.40, -W - 0.02, 0.70), (2.40, W + 0.02, 0.70), (2.40, W + 0.02, 0.46), (2.40, -W - 0.02, 0.46)], cream, 8.0)
    for s in (-1.55, 1.50):
        side([(s + 0.58 * math.cos(a), 0.5 + 0.62 * math.sin(a)) for a in np.linspace(0, math.pi, 12)], W + 0.01, dark, 0.0)
    wheel(-1.55, W, True)
    wheel(1.50, W, True)
    big = np.asarray(img).reshape(N, S, N, S).swapaxes(1, 2).reshape(N, N, S * S)
    count = np.stack([(big == i).sum(-1) for i in range(len(tones) + 1)], -1)
    solid = count[..., 0] < 0.5 * S * S
    best = np.argmax(count[..., 1:], -1)
    for i, (ramp, step) in enumerate(tones):
        T.put(solid & (best == i), ramp, step)

    def spot(s, t, z):
        x, y = C.at(s, t, z)
        return int(math.floor(x)), int(math.floor(y + 0.5)) - lift

    x, y = spot(2.36, W - 0.22, 1.0)                                       # two round lamps, warm, with plain paint between them
    T.sprite(('Ll', 'lo'), x, y, LAMP)
    x, y = spot(2.36, -W + 0.30, 1.0)
    T.sprite(('L', 'l'), x, y, LAMP)
    x, y = spot(-1.75, W, 1.24)                                            # the spare wheel stands in the bed behind our side wall
    T.sprite(SPARE, x - 2, y - 1, dict(k=(dark, 1.0), r=(dark, 4.5), H=(cream, 7.0)))
    x, y = spot(0.82, -0.36, 1.62)
    T.sprite(DRIVER, x - 1, y + 1, CREW)
    x, y = spot(0.22, W, 1.55)
    T.sprite(PASSENGER[point], x - len(PASSENGER[point][0]) + 3, y + 1, CREW)


SCRAP = (('kl.', '.kk'), ('lkk',), ('.lk', 'kk.'), ('l', 'k', 'k'))               # one torn leaf-like scrap, tumbling


def flying(T, P, p):
    """What the wind carries toward the storm: one tumbling scrap that crosses the sky once, and two straws."""
    if 8 <= p < 8 + 14:
        u = p - 8
        T.sprite(SCRAP[u // 2 % 4], 64 - 3 * u, P['scrap'] - int(round(2.5 * math.sin(u / 3.2))), dict(k=('fm_storm_dark', 1.5), l=('fm_storm_dark', 3.5)))
    for x0, y0, start in P['straws']:
        u = (p - start) % BEATS
        if u < 20:
            x, y = 63 - 2 * u - x0, y0 - int(round(0.12 * u + math.sin(u / 2.5)))
            for i in (0, 1):
                T.dot(x + i, y + (i if (u // 2) % 2 else 0), 'fm_storm_wheat', 7.5 - 2 * i)


PLAN = {
    True: dict(
        plain=1.0, floor=0.5, gold=14,
        base=((0, 16), (6, 18), (20, 19), (30, 18), (36, 15), (44, 13), (54, 12), (63, 9)),
        edge=((0, 47), (3, 52), (6, 58), (9, 66), (64, 99)),
        lumps=((12, -2, 26, 12, -0.3), (45, 1, 26, 11, 0.2), (59, 7, 9, 5, 1.4), (49, 10, 9, 4, 1.1), (37, 13, 9, 4, 0.8), (17, 16, 17, 5, -1.1), (4, 10, 9, 4, -0.3)),
        clear=((0, 2.5), (8, 6), (14, 9)),
        strip=((10, 0.6), (19, 1.5), (26, 2.7), (31, 4.1), (35, 6.2), (40, 9.4)),
        glow=(32, 5, 15, 8, 3.6), bolt=(((21, 2), (24, 4), (28, 3), (32, 6), (37, 5), (41, 8), (45, 8)), ((32, 6), (34, 9), (33, 12)), ((28, 3), (31, 1))),
        top=17, foot=41, lean=((0, 19), (0.3, 17.5), (0.65, 14.5), (1, 13)), wide=((0, 13), (0.12, 10), (0.35, 7.6), (0.65, 5.0), (1, 3.0)), sway=2.0, skirt=(7.5, 1.6, 2.4), scrap=30, straws=((0, 21, 3), (0, 27, 26)),
        farm=(53, 40), cam=(40.0, 41, 64, 2.45, 8.9, 51),
    ),
    False: dict(
        plain=1.25, floor=1.25, gold=30,
        base=((0, 26), (8, 28), (20, 30), (30, 29), (40, 28), (52, 26), (63, 24)),
        edge=((0, 56), (6, 58), (14, 61), (20, 66), (64, 99)),
        lumps=((70, 22, 13, 7, 1.2), (52, 29, 12, 4, 1.0), (36, 31, 10, 4, 0.6), (18, 30, 16, 4, 0.2), (-4, 20, 13, 9, 0.2)),
        clear=((0, 2.5), (12, 6), (24, 9)),
        strip=((24, 1.0), (29, 1.8), (34, 3.0), (38, 4.6), (42, 6.8), (46, 9.4)),
        glow=(2, 12, 8, 12, 3.4), bolt=(((6, 3), (4, 6), (5, 9), (2, 13), (3, 17)), ((5, 9), (7, 11), (7, 14))),
        top=28, foot=47, lean=((0, 17), (0.3, 16), (0.65, 14), (1, 13)), wide=((0, 13), (0.12, 9.5), (0.35, 6.6), (0.65, 4.4), (1, 2.8)), sway=1.6, skirt=(6.5, 1.4, 2.0), scrap=38, straws=((0, 33, 3), (0, 36, 26)),
        farm=(53, 46), cam=(46.0, 43, 64, 2.2, 10.4, 51),
    ),
}
# the story, pose by pose
FLASH = {9: 0.12, 10: 0.28, 11: 0.46, 12: 0.64, 13: 0.82, 14: 1.0, 15: 1.0, 16: 0.86, 17: 0.72, 18: 0.58, 19: 0.44, 20: 0.3, 21: 0.16}
POINT = {**{p: 2 for p in (*range(0, 7), *range(25, 32))}, 7: 1, 8: 1, 23: 1, 24: 1}
BUMP = (5, 6, 13, 14, 21, 22, 29, 30)
CALM = (XX >= 10) & (XX <= 54) & (YY <= 28)                              # beside the clock and the date: nothing here changes on the face
OPEN = np.zeros((N, N), bool)


def scene(im, art, p):
    P = PLAN[art]
    T = Tones()
    C = Camera(*P['cam'])
    sky(T, P)
    cloud(T, P)
    light_up(T, P, FLASH.get(p, 0), OPEN if art else CALM)
    T.lay(im)
    skirt(im, P, p, False)
    T = Tones()
    funnel(T, P, p)
    field(T, C, p)
    farm(T, *P['farm'])
    T.lay(im)
    skirt(im, P, p, True)
    T = Tones()
    ears(T, C, p)
    fence(T, C, p)
    T.lay(im)
    plume(im, C, p, P)
    T = Tones()
    flying(T, P, p)
    truck(T, C, p, int(p in BUMP), POINT.get(p, 0))
    T.lay(im)


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'storm and truck')


if __name__ == '__main__':
    skies = {'cloud': [(y, pk.shade('fm_storm_cloud', PLAN[False]['plain'])) for y in (0, 28)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
