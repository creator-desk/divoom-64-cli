"""niagara-falls-boat: Niagara Falls seen from the river, a small boat nosing into the spray. New York series.

The picture. We stand on the water inside the great horseshoe. Its lip sags across the panel like a bowl, low where it is farthest and climbing out of the picture on the right where the wall comes
round toward us: smooth blue-green glass at the edge, then streams of unlike width that break into white, shaded on the left and in warm June sun on the right. A cloud of mist stands where they land,
and a wide partial rainbow stands in it. On the left the gorge's wet wall with trees on its rim. Below, a sturdy double-decked boat in cream and raspberry heads away from us, its passengers in yellow
ponchos. No name, flag or livery, and not the blue or red ponchos of the real boats.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the boat at rest in the current. She pushes 5 px in, arms go up, a puff of spray bursts at the bow and rolls back
over the deck, and the current carries her back. The rainbow strengthens and fades a little; gulls circle and cross.

How the loop closes: the water slides 2 px a pose in a run of 16; the small gulls have a lap of 96 px, 6 px every second pose; all else is a sine or a path that returns.

The face. The sky inside the bowl is the clock's ground, the lip is redrawn lower, and the water beside the clock holds still.

Helpers: brink (the lip and the distance along it), falls (streams laid out along the brink), fog (the standing cloud), rainbow, push and rise (a boat that climbs a row in two halves), person, boat,
churn (wake and bow wave), spray (a veil in three strengths).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'niagara-falls-boat'
FRAMES, SPEED = 48, 200
META = {"title": "Niagara Falls", "category": "nature",
        "description": "A little boat full of yellow ponchos noses into the spray under the great curve of Niagara Falls, gulls wheeling, a rainbow across "
                       "the gorge. #newyork #niagarafalls #pixelart"}
TEXT = ('#43102A', '#062C3C')         # the series' day pair: a wine-brown clock, a harbour-teal date

# The series' ramps (from brooklyn_bridge_dawn.py): shadow .. full light, 11 steps (0-10); then this design's own.
pk.register_ramps({
    # sunrise and day sky: harbour blue (0-1), clear blue (2-3), lilac (4), rose (5-6), apricot (7-8), pale gold (9-10)
    'ny_sky': pk.make_ramp(['#6888CA', '#98B0E0', '#CCC0E0', '#F4BCC0', '#FFCC9C', '#FFEEBC']),
    # falling white water and foam: deep blue-green (0-1), blue (2-4), pale blue (5-6), white (7-8), sunlit white (9-10)
    'ny_foam': pk.make_ramp(['#2C6088', '#5490B4', '#8CBCD4', '#C0DEE8', '#E8F4F0', '#FFFBEA']),
    # wet dark gorge rock: ink (0-2), slate blue (3-4), blue-green slate (5-6), wet shine (7-8), pale glint (9-10)
    'ny_gorge': pk.make_ramp(['#10183C', '#22345C', '#38587C', '#5494A2', '#98CCB8', '#EEF6CE']),
    # deep upstate forest: blue-black (0-1), pine (2-4), forest green (5-6), sunlit green (7-8), gold edge (9-10)
    'ny_forest': pk.make_ramp(['#0A1C3C', '#0E3C48', '#14604C', '#34884A', '#84B850', '#ECE48C']),
    # weathered wood and planks: violet-brown (0-2), brown (3-4), warm plank (5-6), pale plank (7-8), cream (9-10)
    'ny_wood': pk.make_ramp(['#281844', '#4E2E52', '#844E54', '#B87E5E', '#E8B880', '#FFECBE']),
    # black iron, fire escapes and rails: ink (0-2), blue-violet iron (3-5), worn edge (6-7), warm edge (8-10)
    'ny_iron': pk.make_ramp(['#0E0E2C', '#1E2048', '#363C6C', '#625E90', '#B08894', '#FFD49C']),
    # white paint: blue shade (0-2), lilac-blue (3-5), lilac-white (6), warm white (7-10)
    'ny_white': pk.make_ramp(['#4A5C9C', '#7C90C8', '#AEBCE2', '#DCD8E8', '#FCE8D4', '#FFFAE8']),
    # pink and red flowers (geranium, rose): wine (0-2), crimson (3-4), geranium (5-6), pink (7-8), blush (9-10)
    'ny_geranium': pk.make_ramp(['#5C1448', '#A81C50', '#E83860', '#FF7488', '#FFB4B8', '#FFE8E0']),
    # yellow flowers (marigold, sunflower): russet (0-1), orange (2-4), marigold (5-6), yellow (7-8), pale (9-10)
    'ny_marigold': pk.make_ramp(['#8C3428', '#D8641C', '#FA961C', '#FFC42C', '#FFE468', '#FFF8C0']),
    # the falling water: deep blue-green glass at the lip (0-3), jade (4-5), pale foam (6-7), white (8), sunlit white (9-10)
    'ny_niagara_fall': pk.make_ramp(['#0C4A68', '#18728A', '#3E9CAA', '#8CCACC', '#DCECDC', '#FFF2D4']),
    # the river under the falls: deep teal (0-2), blue-green (3-5), jade (6-7), foam (8-10)
    'ny_niagara_river': pk.make_ramp(['#0A3450', '#12546E', '#1E7C8A', '#4CA8A8', '#A4DCD2', '#F6FCF0']),
    # the mist: violet shade (0-3), pale blue (4-6), white (7-8), sunlit cream (9-10)
    'ny_niagara_mist': pk.make_ramp(['#6C7CBC', '#92A6D6', '#B8CAE6', '#DAE4EE', '#F6EEE2', '#FFF0D2']),
})
FINE = ('ny_sky',)                    # laid in quarter steps; the others in half steps
BOW = ('#F2607C', '#FFA65C', '#FFE66E', '#78DC9C', '#62B4F0', '#A88CEC')       # the rainbow's bands, outside in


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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


YY, XX = np.mgrid[0:N, 0:N].astype(float)
BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
RUN = 16                              # rows in one run of falling water: 2 px a pose, so it closes the loop


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 1.0), (6, 2.0), (12, 3.6), (18, 5.0)],
        lip=[(0, 6), (9, 8.4), (16, 11.2), (25, 13.4), (33, 14), (41, 13), (48, 10.4), (54, 6.6), (59, 1.6), (64, -5)],
        foot=[(0, 47), (16, 46), (33, 45), (48, 46), (64, 50)],
        mist=[(52, 37, 8, 11), (31, 41, 9, 6), (60, 43, 8, 8), (42, 41, 10, 7), (20, 44, 10, 4.5), (51, 45, 10, 5), (34, 46, 12, 4)],
        bow=(37, 58, 28.5), shore=47, boat=(11, 60),
        gulls=[('big', 17, 26, 4, 1.4, 3), ('big', 37, 8, 8, 2, 18)], crossing=[(40, 18, 0), (58, 20, 1), (90, 17, 0)]),
    False: dict(
        sky=[(0, 0.75), (8, 1.25), (16, 2.0), (24, 3.25), (30, 4.75)],
        lip=[(0, 20), (9, 23), (16, 26.4), (25, 28.6), (33, 29.2), (41, 28.6), (47, 27), (53, 22.6), (58, 16), (61, 10), (64, 2)],
        foot=[(0, 49), (16, 48), (33, 47), (48, 48), (64, 52)],
        mist=[(52, 41, 8, 9), (31, 45, 9, 5), (60, 46, 8, 7), (42, 45, 10, 5.5), (20, 47, 10, 4), (51, 48, 10, 4), (34, 49, 12, 3.5)],
        bow=(39, 60, 24.5), shore=49, boat=(11, 62),
        gulls=[('big', 16, 37, 3, 1.4, 3), ('small', 5, 41, 1, 2, 16)], crossing=[(32, 31, 0), (47, 31, 1)]),
}
# the streams along the brink, left to right: (width in metres of brink, tone added, rows the green glass reaches below the lip)
_r = np.random.RandomState(8)
STREAMS = [(float(_r.choice([3, 4, 5, 7, 9, 13])), float(_r.choice([-1.1, -0.5, 0.0, 0.5, 0.9])), float(_r.uniform(1.5, 8))) for _ in range(60)]


def brink(art):
    """For every column: the lip's row, and how far along the brink it lies: the side walls run toward us, so that a pixel holds more of them."""
    lip = curve(PLAN[art]['lip'], XX[0])
    u = (XX[0] - 33) / 34
    per = 3.0 / np.sqrt(np.maximum(0.12, 1 - 0.86 * u * u))
    return np.round(lip + 1.5 * (vn(XX[0], 0 * XX[0], 4.0, 12) - 0.5)), np.cumsum(per)


def falls(T, art, p):
    P = PLAN[art]
    lip, s = brink(art)
    edges = np.cumsum([w for w, _, _ in STREAMS])
    i = np.searchsorted(edges, s)
    tone = np.array([STREAMS[q][1] for q in i])
    glass = np.array([STREAMS[q][2] for q in i])
    foot = curve(P['foot'], XX[0])
    on = (YY >= lip) & (YY <= foot)
    deep = YY - lip
    tall = np.maximum(1, foot - lip)
    side = np.interp(XX[0], [0, 12, 26, 40, 52, 63], [2.8, 3.5, 4.6, 5.9, 7.2, 7.7])          # shade on the left, sun on the right
    white = ease((deep - glass * 0.5) / (3 + glass * 0.8))
    phase = np.floor(_hash(XX[0], 0, 4) * RUN)
    q = np.where((YY < 28) & (XX > 9) & (XX < 55), 0, p) if not art else p              # on the face the water beside the clock holds still
    wave = np.cos(2 * math.pi * ((YY - 2 * q + phase) % RUN) / RUN)
    thin = 0.5 * (_hash(XX[0], 2, 5) - 0.5)
    v = (side - 3.4 + 0.3 * tone) * (1 - white) + (side + tone + thin + 0.65 * wave) * white + 0.8 * ease((deep / tall - 0.5) * 2)
    v = np.where(deep < 1, side - 1.2, v)
    T.put(on, 'ny_niagara_fall', whole(np.clip(v, 0.5, 9.6), 2))


def river(T, art, p):
    """The churning river: blue-green, pale where the falls land, with level foam that brightens and dims in its place."""
    top = PLAN[art]['shore']
    d = np.maximum(0, YY - top)
    s = 7.0 - 4.2 * ease(d / 15)
    reach = 3.5 + 0.45 * d
    f = vn(XX / reach, YY / (1 + 0.05 * d), 1.0, 31) + 0.35 * vn(XX / (0.4 * reach), YY, 1.0, 32)
    lift = 0.5 * np.sin(2 * math.pi * (p / BEATS + vn(XX / 9, YY / 2, 1.0, 33)))
    s = s + np.where(f > 0.98, 3.0, np.where(f > 0.82, 1.4, 0)) + np.where(f > 0.82, lift, 0)
    T.put(YY >= top, 'ny_niagara_river', whole(np.clip(s, 0.6, 9.4), 2))


def fog(T, art, p):
    """The cloud that stands where the water lands: big soft puffs, far ones first, each breathing once a loop; cream on the crown, blue at the foot."""
    for i, (x, y, rx, ry) in enumerate(PLAN[art]['mist']):
        a = 2 * math.pi * (p / BEATS + i * 0.37)
        g = 1 + 0.05 * math.sin(a)
        u, v = (XX - x - 0.8 * math.cos(a)) / (rx * g), (YY - y) / (ry * g)
        r = np.hypot(u, v) + 0.42 * (vn(XX, YY, 4.5, 50 + i) - 0.5)
        on = r < 0.94
        sun = np.interp(XX, [8, 30, 60], [-1.0, 0.2, 0.9])
        T.put(on, 'ny_niagara_mist', whole(np.clip(6.9 + sun - 3.6 * ease((v + 0.4) / 1.3) - 1.0 * ease((r - 0.55) / 0.4), 1.5, 9), 2))


def cliff(T, art):
    """The gorge's wet wall on the left with trees on its rim and boulders at its foot."""
    k = 0 if art else 13
    b = 0 if art else 2
    faces = [([(-1, 9 + k), (4, 8 + k), (5, 20 + k), (2, 30 + k), (-1, 30 + k)], 3.2), ([(4, 8 + k), (9, 10 + k), (8, 22 + k), (5, 20 + k)], 5.0),
             ([(-1, 27 + k), (3, 27 + k), (5, 40 + b), (-1, 42 + b)], 2.0), ([(2, 28 + k), (5, 18 + k), (8, 20 + k), (9, 33 + b), (6, 41 + b), (4, 40 + b)], 4.0),
             ([(-1, 39 + b), (6, 37 + b), (9, 33 + b), (12, 42 + b), (13, 48 + b), (-1, 52 + b)], 3.0), ([(8, 35 + b), (12, 41 + b), (14, 47 + b), (9, 46 + b)], 5.0)]
    for pts, step in faces:
        T.put(poly(pts), 'ny_gorge', whole(step + 1.2 * (vn(XX, YY, 3.0, 3) > 0.68), 1))
    for x, y, rx, ry, step in ((11, 48 + b, 4, 3, 4), (4, 50 + b, 5, 4, 3)):
        r = np.hypot((XX - x) / rx, (YY - y) / ry)
        T.put(r < 0.95, 'ny_gorge', whole(step + np.where(YY - y + 0.4 * (XX - x) < -0.8, 2.2, np.where(YY > y + 1, -1.4, 0)), 1))
    for x, y, rx, ry, step in ((0, 6, 4, 5, 4.2), (4, 4, 3.4, 4, 4.8), (7.6, 7, 3.2, 3.2, 5.4), (2, 9, 4, 2.6, 3.8)):
        y = y + k
        u, v = (XX - x) / rx, (YY - y) / ry
        T.put(np.hypot(u, v) < 0.86 + 0.6 * (vn(XX, YY, 1.6, int(x * 3)) - 0.5), 'ny_forest', whole(np.clip(step - 1.6 * v - 0.6 * u + 1.6 * (vn(XX, YY, 1.5, 9) - 0.5), 1, 8.6), 1))


def rainbow(im, art, p):
    """A wide partial bow in the mist, six soft bands, its right foot on the river; it strengthens once a loop and fades a little."""
    x0, y0, r0 = PLAN[art]['bow']
    r = np.hypot(XX - x0, YY - y0)
    a = np.degrees(np.arctan2(y0 - YY, XX - x0))
    reach = ease((a - 2) / 16) * ease((140 - a) / 45) * (YY < y0)
    power = (0.5 + 0.2 * 0.5 * (1 - math.cos(2 * math.pi * (p - 2) / BEATS))) * reach
    for i, c in enumerate(BOW):
        on = np.floor(r0 + 3 - r) == i
        im[on] = (im * (1 - 0.8 * power[..., None]) + np.array(rgb('#F0F2EC'), float) * 0.8 * power[..., None])[on]
        im[on] = (im * (1 - power[..., None]) + np.array(rgb(c), float) * power[..., None])[on]


# ---- the boat, seen from behind and to one side, heading away to the right

LONG, STERN = 26, 9
CREW = ((0, 0, 0, 0), (4, 1, 1, 1), (8, 2, 0, 0), (12, 0, 1, 0), (16, 1, 0, 1))      # on the upper deck: (column, look, arms up?, rows shorter)
BELOW = ((2, 2),)                                                     # on the lower one, at the stern: (column, look)


# when she makes way: (pose, pixels to the right, rows up), one or the other at a time; a row is climbed in two halves, first the bow's half of every step along
# the side, then the stern, so that no step changes much of the panel
WAY = ((0, 0, 0), (4, 1, 0), (5, 1, 0.5), (7, 1, 1), (8, 2, 1), (10, 3, 1), (11, 3, 1.5), (13, 3, 2), (14, 4, 2), (16, 5, 2), (22, 4, 2), (23, 4, 1.5), (24, 4, 1), (25, 3, 1),
       (26, 3, 0.5), (27, 2, 0.5), (28, 2, 0), (30, 1, 0))


def push(p):
    """How far the boat has nosed in at pose p: (pixels to the right, rows up)."""
    return [w[1:] for w in WAY if w[0] <= p][-1]


def rise(i, up=0):
    """How many rows column i of the boat stands above the stern's resting place: the side climbs away from us, a row every four columns."""
    return math.floor(up + ((i - STERN) / 4 + 1 if i >= STERN else 0))


def person(T, x, foot, look, up, rows=4):
    """One passenger in a hooded poncho: a 2 px hood with a face turned to the falls, shoulders 3 px wide; up: one arm or both raised."""
    tone = (7.2, 6.6, 7.6)[look]
    for j, row in enumerate(('.hh', '.hf', 'PPp', 'PPp')[:rows]):
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            ramp, step = dict(h=('ny_marigold', tone + 2.6 - 1.2 * i), f=('ny_wood', (6.4, 3.6, 5.2)[look]), P=('ny_marigold', tone - 0.6), p=('ny_marigold', tone - 2.6))[ch]
            T.dot(x + i, foot - rows + 1 + j, ramp, step)
    if up:
        for dx, dy, ramp, step in ((3, -1, 'ny_marigold', tone - 1), (3, -2, 'ny_marigold', tone - 1), (4, -3, 'ny_wood', 6.0)) + (((0, -2, 'ny_marigold', tone - 1), (-1, -3, 'ny_wood', 6.0)) if look == 0 else ()):
            T.dot(x + dx, foot - rows + 3 + dy, ramp, step)


def boat(T, art, p):
    x0, foot = PLAN[art]['boat']
    x0, up = x0 + push(p)[0], push(p)[1]
    for i, look, high, small in CREW:
        person(T, x0 + i, foot - rise(i + 1, up) - 9 + small, look, high and 12 <= p <= 23)
    for i in range(LONG):                                          # the hull and decks, a column at a time
        y, side = foot - rise(i, up), i >= STERN
        rake = max(0, i - (LONG - 4))
        tall = 2 if i > 18 else 3                                  # the open lower deck, lower toward the bow
        col = [('ny_iron', 0.8), ('ny_geranium', 2.2 if side else 3.6), ('ny_geranium', 3.2 if side else 5.0), ('ny_white', 5.6 if side else 8.4)]
        col += [('ny_iron', 1.6)] * tall + [('ny_geranium', 3.2 if side else 5.0), ('ny_white', 6.4 if side else 9.0)]
        for j, (ramp, step) in enumerate(col):
            if j >= rake and not (j > 3 and i > LONG - 3):
                T.dot(x0 + i, y - j, ramp, step)
        if side and (i - STERN) % 4 < 2 and i < LONG - 3:            # sky in the windows along the side
            T.dot(x0 + i, y - 3 - tall, 'ny_iron', 3.6)
        if i in (0, STERN - 1, STERN + 8):
            for j in range(4, 4 + tall):
                T.dot(x0 + i, y - j, 'ny_white', 5.2 if side else 8.0)
    for i, look in BELOW:
        person(T, x0 + i, foot - rise(i, up) - 4, look, False, rows=3)
    for i in range(19, 24):                                        # the wheelhouse, forward
        for j in range(7, 14):
            lit = i == 19
            T.dot(x0 + i, foot - rise(19, up) - j, 'ny_iron' if j in (11, 12) and not lit else 'ny_white', 2.2 if j in (11, 12) and not lit else 8.6 if lit else 5.6)
    for i in range(18, 25):
        T.dot(x0 + i, foot - rise(19, up) - 14, 'ny_geranium', 5.0 if i < 20 else 3.6)


def churn(T, art, p):
    """White water round the hull: the wake falling away astern, foam along the side, a curl at the bow, and the dark water under her."""
    x0, foot = PLAN[art]['boat']
    x, y, up = x0 + push(p)[0], foot, push(p)[1]
    for i in range(LONG - 1):
        T.dot(x + i, y + 1 - rise(i, up), 'ny_niagara_river', 1.2)
        if (i // 3) % 3:
            T.dot(x + i + 1, y + 2 - rise(i, up), 'ny_niagara_river', 1.6)
    for q in range(x + 3):                                         # the wake, still on the water, longer as she goes in
        far = x + 3 - q
        for k, r in ((0, 2 + far // 5), (1, 2 + far // 9)):
            if (q + 2 * k) % 6 < 5 - far // 5:
                T.dot(q, y - int(up) + r, 'ny_niagara_river', 9 - 0.16 * far)
    for dx, dy, v in ((0, 0, 9.4), (1, 0, 8.6), (-1, 1, 9), (-2, 1, 9.4), (-3, 2, 8.4), (2, 1, 8), (-5, 2, 8.8), (-6, 3, 8)):
        T.dot(x + LONG - 1 + dx, y - rise(LONG - 1, up) + 1 + dy, 'ny_niagara_river', v)


def spray(im, art, p):
    """A puff of spray that bursts at the bow and rolls back over the deck: a soft veil in three strengths, so that the people stay in sight behind it."""
    t = (p - 12) / 11
    if not 0 <= t <= 1:
        return
    x0, foot = PLAN[art]['boat']
    x, y = x0 + push(p)[0] + 25 - 23 * t, foot - int(push(p)[1]) - 12 + 5 * t
    thick = np.zeros((N, N))
    for dx, dy, r in ((8, 1, 3.5), (4, -1.5, 4.5), (0, 0.5, 4.8), (-4, 1.5, 3.6), (-7, 0, 2.6)):
        thick += np.exp(-1.6 * (((XX - x - dx) ** 2 + (YY - y - dy) ** 2) / r ** 2))
    thick = thick * (0.75 + 0.5 * vn(XX, YY, 2.5, 70)) * ease(t * 3.5) * ease((1 - t) * 2.6)
    veil = np.round(3 * np.clip(thick, 0, 0.9)) / 3 * 0.9
    c = colours('ny_niagara_mist', np.clip(8.8 - 0.35 * (YY - y), 6, 9.2))
    im[:] = im * (1 - veil[..., None]) + c * veil[..., None]


# ---- gulls: w white, g grey of the wing, k dark tip
GULL = {'big': [['k.......', '.gg....k', '..gwwgg.', '...www..', '..w.....'],
                ['........', '........', '.ggwwgg.', 'k..www.k', '..w.....']],
        'small': [['g...g', '.gwg.', '..w..'], ['.gwg.', 'g.w.g']]}
GULL_INKS = dict(w=('ny_foam', 9.4), g=('ny_foam', 7.0), k=('ny_iron', 3.4))


def gulls(T, art, p):
    for size, x, y, rx, ry, at in PLAN[art]['gulls']:
        a = 2 * math.pi * (p // 2 * 2 + at) / BEATS
        rows = GULL[size][(p + at) // 4 % 2]
        T.sprite(rows, int(round(x + rx * math.cos(a))) - 3, int(round(y + ry * math.sin(a))) + 2, GULL_INKS, flip=math.sin(a) > 0)
    for x, y, at in PLAN[art]['crossing']:                         # small ones that cross the gorge, 6 px every second pose
        q = (x - 6 * ((p + at) // 2)) % 96 - 8
        T.sprite(GULL['small'][(p + at) // 4 % 2], q, y + (q // 9) % 2, GULL_INKS if q < 44 else dict(w=('ny_foam', 3.4), g=('ny_foam', 4.6)), flip=True)      # in shade against the sunlit water


def frame_at(p, art):
    P = PLAN[art]
    T = Tones()
    sky = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    T.put(YY < N, 'ny_sky', whole(sky, 4))
    falls(T, art, p)
    river(T, art, p)
    fog(T, art, p)
    cliff(T, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    rainbow(im, art, p)
    B = Tones()
    gulls(B, art, p)
    churn(B, art, p)
    boat(B, art, p)
    B.lay(im)
    spray(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'water')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('ny_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
