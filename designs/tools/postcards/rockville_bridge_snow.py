"""rockville-bridge-snow: a freight train crosses a long stone arch bridge over an icy river, and a heron fishing below it gets a hat of snow; Pennsylvania, on a 64x64 LED panel.

The picture. A pewter December day at the water's edge. The Rockville Bridge runs from close by at the left away over the wide, shallow Susquehanna, arch after arch, all alike, until they are only a row of dark notches under a line of snow. Behind lies a low wooded ridge, in front broken plates of ice and dark open water that holds the arches upside down. A great blue heron stands in the shallows under a snowy bough.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The heron stands hunched on one leg. An engine comes over the near arches with its wagons and shakes powder off the parapet; the bough dips and drops its load, and the lump settles on the heron's head. The bird does not move, only its eye goes up. Then it bends, strikes, and comes up with a small fish and the hat still on; it swallows, shakes itself in a cloud of snow and hunches down again.

How the loop closes. The last pose is the first one: the same hunch on the same leg. The snowfall lays the bough's load on again, pixel by pixel, over 23 poses. The train is 167 m long and runs 6 m a pose, 192 m a loop, and the next one follows 192 m behind the first, so its engine stands where this one stood. Real trains are far more than ten seconds apart. Flakes fall a whole number of rounds.

The camera. One pinhole camera for each version, level, 1.7 m over the water, and one set of measures: 48 arches 24.25 m apart, 21.2 m clear, the parapet 14 m up. `masonry` follows the ray of each sample to the front of the bridge and on through the vault, so every arch is the same round arch seen from here; 36 samples a pixel are decided by majority where an arch is wider than five pixels and averaged where it is narrower, so that the far ones melt into one tone and never into a comb. The reflection is the same ray turned up at the water. The train is drawn on an upright plane over the track and goes through the same camera.
At column 0 the art shows 2.3 pixels a metre and the face 1.15: the bridge is 32 rows high there in the art and 16 on the face, the opening of the first arch 22 and 12 rows, of the fifth 7 and 6.

The face. Clock and date stand on plain cloud with the light text pair; the bridge lies lower and flatter, the bough hangs from row 25 down, and nothing changes between columns 10 and 54 above row 28.

Facts, from written sources (the articles on the bridge at Wikipedia, american-rails.com and pennlive.com): opened in 1902, 48 spans of 70 feet (21 m), 3,820 feet (1,164 m) long, 52 feet (16 m) wide; heights over the water are given as 43 to 52 feet.

Where it departs from them. The vaults are 9 m deep here and not 16, so that some light comes through the nearest arch. The heron, 1.2 m tall, stands hunched at 20 rows, about one and a half to two times its size in that camera, so that its eye can be read. Engine and wagons are invented, plain, without names, numbers or colours of a railway.

New here: the ramps pa_pewter, pa_snowwood, pa_wagon_red, pa_wagon_green, pa_wagon_blue and pa_wagon_ochre; `View`, `masonry`, `bridge`, `parapet`, `ice`, `bough`, `side`, `ends`, `train`, `lump` and `heron`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rockville-bridge-snow'
FRAMES, SPEED = 48, 200
META = {"title": "The Stone Bridge", "category": "creative",
        "description": "A freight train crosses the long stone arches of the Rockville Bridge over the icy Susquehanna in snow. A great blue heron fishing in the shallows gets a hat of snow, and goes on fishing. "
                       "#pennsylvania #heron #pixelart"}
# the series' light text pair: a dark pewter sky
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')


pk.register_ramps({
    # ---- from the opener, unchanged
    'pa_river': pk.make_ramp(['#101C34', '#1E3150', '#34506E', '#5F7890', '#A09CAA', '#F0C8B4']),
    'pa_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'pa_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'pa_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'pa_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
    'pa_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'pa_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'pa_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'pa_stone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'pa_barn': pk.make_ramp(['#2A1428', '#561E2C', '#8C2E2E', '#B85240', '#DE8E6E', '#F8D2B0']),
    'pa_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'pa_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'pa_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'pa_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'pa_heron': pk.make_ramp(['#1A2038', '#364460', '#5C7088', '#8C9EAC', '#C0C8C8', '#F2F0E4']),
    'pa_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    # ---- new here
    'pa_pewter': pk.make_ramp(['#333C4A', '#545F6C', '#7C868E', '#A6ACAD', '#CDCEC7', '#F1EBDC']),
    'pa_snowwood': pk.make_ramp(['#282C40', '#464B5E', '#6B7180', '#959BA5', '#C0C4C6', '#E8E6DE']),
    'pa_wagon_red': pk.make_ramp(['#26162A', '#4C2832', '#7E423E', '#A8685A', '#CDA090', '#EEDCCC']),
    'pa_wagon_green': pk.make_ramp(['#16222E', '#2C403F', '#4C6457', '#788B77', '#AEB9A2', '#E0E2CE']),
    'pa_wagon_blue': pk.make_ramp(['#182038', '#30405E', '#546B8A', '#8296AA', '#B2C0C6', '#E4E6E0']),
    'pa_wagon_ochre': pk.make_ramp(['#2C2430', '#5A4640', '#8E7050', '#B89A6C', '#D8C49C', '#F2E8D0']),
})
FINE = ('pa_pewter', 'pa_river', 'pa_ice', 'pa_snowshade', 'pa_stone')   # quarter steps


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m



def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased: rises from `up` to `full`, falls from `down` to `end`."""
    return float(ease((p - up) / (full - up)) * (1 - ease((p - down) / (end - down))))




# ---- the plan of each version: one pinhole camera, level, at the eye of somebody standing at the water's edge

# hor: the horizon's row; van: the column where the bridge would vanish; near: pixels a metre at column 0; f: the focal length in pixels; eye: metres over the water
PLAN = {
    True: dict(hor=42.0, van=61.0, near=2.3, f=96.0, eye=1.7, foot=62, heron=52, bough=13, sky=[(0, 1.6), (10, 2.4), (24, 3.6), (37, 5.0), (42, 5.6)]),
    False: dict(hor=45.0, van=61.0, near=1.15, f=96.0, eye=1.7, foot=62, heron=52, bough=25, sky=[(0, 1.2), (10, 1.6), (25, 1.95), (32, 3.4), (42, 5.2), (45, 5.6)]),
}
# the bridge in metres: its deck over the water, the pitch and half width of an arch, where the round begins and how far it rises, how deep the vault is, how long it all is
TOP, PITCH, HALF, SPRING, RISE, DEEP, LONG = 14.0, 24.25, 10.6, 1.4, 10.4, 9.0, 1164.0
MID = 32.0


class View:
    """The camera, and the line of the bridge over the ground: u metres along it from the column 0 of the picture."""

    def __init__(self, art):
        P = PLAN[art]
        self.f, self.eye, self.hor = P['f'], P['eye'], P['hor']
        self.z0 = self.f / P['near']
        self.x0 = (0 - MID) / self.f * self.z0
        a = np.arctan2(self.f, P['van'] - MID)
        self.c, self.s = np.cos(a), np.sin(a)

    def along(self, x, back=0.0):
        """Metres along the bridge seen at a column, and its distance, on a plane `back` metres behind the front."""
        dx = (np.asarray(x, float) - MID) / self.f
        x0, z0 = self.x0 - back * self.s, self.z0 + back * self.c
        with np.errstate(divide='ignore', invalid='ignore'):
            u = (z0 * dx - x0) / (self.c - self.s * dx)
        u = np.where(self.c - self.s * dx > 1e-6, u, 1e9)
        return u, z0 + u * self.s

    def column(self, u):
        return MID + self.f * (self.x0 + u * self.c) / (self.z0 + u * self.s)

    def row(self, up, z):
        """The row of something `up` metres over the water at a distance."""
        return self.hor + self.f * (self.eye - up) / z


def inside(k, y):
    """Whether a point of the front lies in the opening of an arch: k metres from the arch's axis, y metres over the water."""
    return (np.abs(k) < HALF) & (y > -1) & (y < SPRING + RISE * np.sqrt(np.clip(1 - (k / HALF) ** 2, 0, 1)))


def masonry(V, x, y, flip=False):
    """What a ray through the point (x, y) of the picture meets: 0 nothing, 1 the front, 2 the ring of stones round an arch, 3 the vault, 4 the open air through an arch; and metres along, metres up, distance. With `flip` the ray goes down and comes up off the water."""
    u, z = V.along(x)
    slope = (V.hor - y) / V.f
    up = V.eye + slope * z
    if flip:
        up, slope = -up, -slope
    k = (u % PITCH) - PITCH / 2
    kind = np.where((up <= TOP) & (up >= 0) & (u < LONG), 1, 0)
    hole = inside(k, up) & (kind == 1)
    ring = ~hole & (kind == 1) & (np.hypot(k / (HALF + 1.1), np.maximum(up - SPRING, 0) / (RISE + 1.1)) < 1) & (up > SPRING)
    kind = np.where(ring, 2, kind)
    dx = (x - MID) / V.f
    du, dw = dx * V.c + V.s, -dx * V.s + V.c
    air = hole.copy()
    for w in np.linspace(0.5, DEEP, 18):                                    # step by step through the vault
        air &= inside(k + du / np.maximum(dw, 1e-6) * w, up + slope / np.maximum(dw, 1e-6) * w)
    kind = np.where(hole, np.where(air, 4, 3), kind)
    return kind, u, up, z


def bridge(art, flip=False):
    """The bridge at every pixel, sampled 6 x 6: its step on pa_stone (nan where there is none), and how wide a pitch is there."""
    V, n = View(art), 6
    kinds, steps = [], []
    for j in range(n):
        for i in range(n):
            x, y = XX + (i + 0.5) / n, YY + (j + 0.5) / n
            kind, u, up, z = masonry(V, x, y, flip)
            stain = 1.3 * (vn(u / 5.0, up / 2.2, 1.0, 5) - 0.5) + 0.9 * (vn(np.floor(u / PITCH), 0 * u, 1.0, 9) - 0.5)
            front = 4.7 + stain - 0.9 * np.clip((3.0 - up) / 3.0, 0, 1)
            st = np.select([kind == 1, kind == 2, kind == 3, kind == 4], [front, 5.7 + 0.5 * stain, 1.3 + 1.5 * np.clip(1 - up / 11.0, 0, 1), 3.6], np.nan)
            kinds.append(kind), steps.append(st)
    kinds, steps = np.stack(kinds), np.stack(steps)
    count = np.stack([(kinds == k).sum(0) for k in range(5)])
    top = count.argmax(0)
    own = np.where(kinds == top, steps, np.nan)
    solid = count[1:].sum(0) >= n * n / 2.0
    with np.errstate(invalid='ignore'):
        crisp = np.nansum(own, 0) / np.maximum(1, (~np.isnan(own)).sum(0))
        soft = np.nansum(steps, 0) / np.maximum(1, (~np.isnan(steps)).sum(0))
    u, z = V.along(XX + 0.5)
    wide = V.column(np.minimum(u, 9e3) + PITCH / 2) - V.column(np.minimum(u, 9e3) - PITCH / 2)
    far = np.clip((5.0 - wide) / 2.5, 0, 1)                                 # where a pitch is under five pixels the stones and the dark melt together
    st = crisp * (1 - far) + (0.72 * soft + 0.28 * 3.6) * far
    best = np.where(solid, np.where(top == 0, count[1:].argmax(0) + 1, top), 0)
    best = np.where((best == 4) & (far > 0), 3, best)
    return best, st, z, wide


def sky(T, art):
    n = 0.7 * (vn(XX / 17.0, YY / 3.2, 1.0, 71) - 0.5) * np.clip(YY / 14, 0.25, 1)
    T.put(YY < N, 'pa_pewter', whole(sky_steps(PLAN[art]['sky'], YY) + n, 4))


def ridge(T, art):
    """The long wooded ridge behind the river, hazed by the snow, with its one gap."""
    h = PLAN[art]['hor']
    crest = h - curve([(0, 7.4), (10, 8.2), (22, 7.0), (31, 4.6), (35, 3.2), (40, 4.8), (50, 7.4), (58, 8.4), (64, 7.8)], XX) + 1.2 * (vn(XX, 0 * XX, 3.0, 3) - 0.5)
    on = (YY >= crest) & (YY <= h)
    T.put(on, 'pa_snowwood', whole(3.6 + 1.2 * (vn((XX + YY) / 3.0, YY / 1.6, 1.0, 8) - 0.5) - 0.10 * (h - YY), 2))
    T.put(on & (YY > h - 1.2), 'pa_ice', 4.0)


def water(T, art):
    """The river: open water with the arches in it, a far field of ice."""
    P = PLAN[art]
    d = YY - P['hor']
    on = d > 0
    st = 3.0 + 1.0 * (vn(XX / 9.0, YY / 1.1, 1.0, 21) - 0.5)
    T.put(on, 'pa_river', whole(st, 4))
    best, s, z, wide = bridge(art, True)
    st = np.where(best > 0, np.where(best >= 3, 1.9, 4.4), st) + 0.6 * (vn(XX / 7.0, YY / 1.1, 1.0, 22) - 0.5)
    for y in range(int(P['hor']) + 1, N):                                   # small swells push whole rows of the image a little to and fro
        k = int(round(2.4 * (float(_hash(y, 3, 23)) - 0.5) * min(1, (y - P['hor']) / 3.0)))
        st[y] = np.roll(st[y], k)
    lane = (vn((XX + 3 * YY) / 7.0, YY / 1.0, 1.0, 26) > 0.76) & (d > 2)       # and level strokes of the pale sky lie across it
    T.put(on, 'pa_river', whole(np.where(lane, 3.9, st), 4))


# plates of ice as corners (column, row), far ones first; the last number of each is how much snow lies on it
ICE = {
    True: [([(4, 48), (24, 48), (20, 50), (8, 50)], 0.0), ([(30, 47), (41, 46), (64, 45.6), (64, 54), (55, 56), (43, 55), (37, 52), (28, 50)], 0.8),
           ([(-1, 52), (6, 50.6), (19, 51), (25, 53), (31, 54), (26, 57), (14, 58), (-1, 57)], 0.5), ([(-1, 60), (7, 59), (18, 60), (29, 62), (31, 65), (-1, 65)], 1.0)],
    False: [([(3, 50), (21, 50), (17, 52), (8, 52)], 0.0), ([(28, 50), (40, 49), (64, 48.6), (64, 56), (55, 58), (43, 57), (36, 55), (26, 53)], 0.8),
            ([(-1, 55), (6, 53.6), (18, 54), (24, 56), (30, 57), (25, 60), (13, 61), (-1, 60)], 0.5), ([(-1, 63), (8, 62), (20, 63), (28, 65), (-1, 65)], 1.0)],
}
CRACKS = {True: [[(36, 46), (33, 48), (37, 50), (36, 52)], [(15, 50), (19, 52), (17, 55), (22, 58)]], False: [[(35, 49), (32, 51), (36, 53), (35, 55)], [(14, 53), (18, 55), (16, 58), (21, 61)]]}


def ice(T, art):
    """Broken plates of river ice: flat, sharp-cornered, a lit far edge, snow in drifts on them, a dark side toward us, cracks."""
    all_ = np.zeros((N, N), bool)
    for i, (pts, snow) in enumerate(ICE[art]):
        on = poly(pts)
        all_ |= on
        T.put(shifted(on, 0, 1) & ~on, 'pa_ice', 1.2)
        n = vn((XX + 1.5 * YY) / 9.0, YY / 1.7, 1.0, 40 + i)
        T.put(on, 'pa_ice', whole(4.4 + 1.0 * (n - 0.5), 4))
        T.put(on & (n > 0.62 - 0.3 * snow), 'pa_ice', whole(6.0 + 1.0 * (n - 0.5), 4))
        T.put(on & ~shifted(on, 0, 1), 'pa_ice', 7.0)
    for pts in CRACKS[art]:
        for (a, b), (c, d) in zip(pts, pts[1:]):
            m = int(max(abs(c - a), abs(d - b))) * 2
            for t in np.linspace(0, 1, m + 1):
                x, y = int(a + (c - a) * t), int(b + (d - b) * t)
                if 0 <= x < N and 0 <= y < N and all_[y, x]:
                    T.dot(x, y, 'pa_ice', 2.2)


# the bough that hangs in from the right: snow (s, S in shade), bark (B, lighter b) and twigs; its tip carries the load that comes down
BOUGH = ['....................ss',
         '..................sssB',
         '................ssSBBb',
         '................SBBb..',
         '..........sss.sssBb...',
         '........ssssSssBBb....',
         '........SSSBBBBBb.t...',
         '......BBBBBBbbt..t....',
         '...BBBBbb.t....t......',
         '.BBBb..t...t...t......',
         'Bb..t...t.............',
         'b...t.................']
LOAD = ['......sss..',
        '....ssssss.',
        '..sssssssS.',
        '.ssssssSS..',
        'ssssSSS....',
        'sSSS.......']
TIP = 10                                   # the columns of the bough that dip and spring


def bough(T, art, full, dy):
    """The bough with its load grown to `full` (0 to 1), its tip moved by `dy` rows."""
    x0, y0 = 42, PLAN[art]['bough']
    look = {'s': ('pa_ice', 8.0), 'S': ('pa_ice', 3.5), 'B': ('pa_bark', 2.0), 'b': ('pa_bark', 3.5), 't': ('pa_bark', 3.0)}
    for j, row in enumerate(BOUGH):
        for i, ch in enumerate(row):
            if ch in look:
                T.dot(x0 + i, y0 + j + (dy if i < TIP else 0), *look[ch])
    for i in range(len(LOAD[0])):                                            # it grows from the bark up, each pixel at its own time
        rows = [j for j, row in enumerate(LOAD) if row[i] != '.']
        for k, j in enumerate(rows[::-1]):
            if full >= (k + 0.2 + 0.8 * float(_hash(i, k, 6))) / 4.0:
                T.dot(x0 + i, y0 + 4 + j + dy, *look[LOAD[j][i]])


def stones(T, art):
    V = View(art)
    best, st, z, wide = bridge(art)
    haze = np.clip((z - 80) / 500.0, 0, 1)
    st = st * (1 - 0.55 * haze) + 3.8 * 0.55 * haze
    on = (best > 0) & (best != 4)
    foot = on & (best == 3)
    for _ in range(3):                                                      # the last row of a vault ends in one line, without crumbs
        foot = foot & (shifted(foot, 1, 0) | shifted(foot, -1, 0)) & (shifted(foot, 2, 0) & shifted(foot, 1, 0) | shifted(foot, -2, 0) & shifted(foot, -1, 0) | shifted(foot, 1, 0) & shifted(foot, -1, 0))
    on &= (best != 3) | foot | (YY < V.hor - 1)
    T.put(on, 'pa_stone', whole(st, 4))
    u, zc = V.along(np.arange(N) + 0.5)
    for x in range(N):                                                      # a collar of ice round each pier
        w = min(N - 1, int(round(V.row(0, zc[x]))))
        if u[x] < LONG and best[w - 1, x] in (1, 2):
            T.dot(x, w, 'pa_ice', 6.0)


def parapet(T, art):
    """The snow along the parapet: one clean line."""
    V = View(art)
    u, z = V.along(np.arange(N) + 0.5)
    for x in range(N):
        if u[x] < LONG:
            T.dot(x, int(np.floor(V.row(TOP, z[x]))), 'pa_ice', 7.5 - 2.5 * min(1, z[x] / 500))


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        ridge(T, art)
        water(T, art)
        stones(T, art)
        ice(T, art)
        _STILL[art] = T
    return _STILL[art]


_STILL = {}


# ---- the freight train, in metres: every wagon is drawn on one upright plane over the track and seen by the bridge's own camera

STEP = 6.0                                 # metres the train runs a pose: 20 m a second
LAP = BEATS * STEP                         # the next train follows 192 m behind
NOSE = 15.0                                # metres along the bridge where the engine's nose stands at pose 0
TRACK, WIDE, BED = 3.0, 3.0, 14.2          # the train's side stands 3 m behind the parapet, it is 3 m wide, the rails lie 14.2 m over the water
GAP = 1.3
# kind, length, ramp and step of its paint, a second paint
CARS = [('engine', 21.0, 'pa_barn', 4.0, None), ('box', 17.0, 'pa_wagon_green', 4.0, None), ('tank', 14.0, 'pa_wagon_ochre', 5.0, None), ('hopper', 13.0, 'pa_slateroof', 3.0, None),
        ('flat', 18.0, 'pa_wagon_blue', 4.0, 'pa_wagon_ochre'), ('box', 16.0, 'pa_wagon_red', 4.0, None), ('hopper', 13.0, 'pa_slateroof', 3.5, None), ('tank', 14.0, 'pa_wagon_green', 4.5, None),
        ('box', 17.0, 'pa_wagon_red', 4.5, None), ('hopper', 13.0, 'pa_wagon_blue', 4.5, None)]
PARTS = []                                 # (ramp, step) of each code
_CODE = {}


def part(ramp, step):
    if (ramp, step) not in _CODE:
        PARTS.append((ramp, step))
        _CODE[ramp, step] = len(PARTS)
    return _CODE[ramp, step]


def side(kind, long, ramp, step, other, a, v):
    """The code of a wagon's side `a` metres behind its front end and `v` metres over the rail; 0 where one looks past it."""
    dark, snow = part('pa_shutter_black', 3.0), part('pa_ice', 3.5)
    body, shade, lit = part(ramp, step), part(ramp, step - 1.0), part(ramp, step + 1.0)
    out = np.zeros(a.shape, int)
    wheels = (np.abs(a - 2.6) < 1.7) | (np.abs(a - long + 2.6) < 1.7)
    out[(v > 0.8) & (v < 1.25)] = dark
    out[(v <= 0.8) & wheels] = dark
    if kind == 'box':
        out[(v >= 1.2) & (v < 4.3)] = body
        out[(v >= 1.2) & (v < 2.0)] = shade
        out[(v >= 1.2) & (v < 4.0) & (np.abs(a - long / 2) < 1.6)] = lit             # the sliding door
        out[(v >= 4.3) & (v < 4.9)] = snow
    elif kind == 'hopper':
        slope = np.clip((v - 1.0) / 1.3, 0, 1) * 2.6
        in_ = (a > 2.8 - slope) & (a < long - 2.8 + slope)
        out[(v >= 1.0) & (v < 4.1) & in_] = body
        out[(v >= 1.0) & (v < 2.3) & in_] = shade
        heap = 4.1 + 0.8 * np.sqrt(np.clip(1 - ((a - long / 2) / (long / 2 - 0.4)) ** 2, 0, 1))
        out[(v >= 4.1) & (v < heap)] = snow
    elif kind == 'tank':
        end = 0.6 + 0.7 * (np.abs(v - 2.7) / 1.4) ** 3
        in_ = (a > end) & (a < long - end) & (v > 1.3) & (v < 4.1)
        out[in_] = body
        out[in_ & (v < 2.1)] = shade
        out[in_ & (v > 3.6)] = snow
        out[(np.abs(a - long / 2) < 0.9) & (v >= 4.1) & (v < 4.7)] = shade
    elif kind == 'flat':
        for lo, hi, r, s in ((0.5, long / 2 - 0.25, ramp, step), (long / 2 + 0.25, long - 0.5, other, 4.0)):
            in_ = (a > lo) & (a < hi)
            out[in_ & (v >= 1.2) & (v < 4.0)] = part(r, s)
            out[in_ & (v >= 1.2) & (v < 2.0)] = part(r, s - 1.0)
            out[in_ & (v >= 4.0) & (v < 4.5)] = snow
    else:
        out[(v >= 1.0) & (v < 4.7) & (a < 5.2)] = body                                  # the cab, with one lit window
        out[(v >= 2.9) & (v < 4.0) & (a >= 1.6) & (a < 3.8)] = part('pa_lamp', 5.0)
        out[(v >= 1.6) & (v < 4.2) & (a >= 5.2) & (a < long - 0.6)] = body
        out[(v >= 1.6) & (v < 2.4) & (a >= 5.2) & (a < long - 0.6)] = part('pa_paint_cream', 4.5)
        out[(v >= 3.0) & (v < 3.9) & (a >= 14.0) & (a < 19.0)] = shade                   # the radiator
        out[(v >= 4.2) & (v < 4.7) & (a >= 5.2) & (a < long - 0.6)] = part('pa_shutter_black', 4.5)
        out[(v >= 4.7) & (v < 5.1) & (a < 5.4)] = snow
    return out


def ends(kind, ramp, step, v, w):
    """The code of a wagon's front end, `w` metres across from the near side."""
    out = np.where((v > 0.8) & (v < 4.2), part(ramp, step - 1.5), 0)
    if kind == 'engine':
        out = np.where((v > 0.8) & (v < 4.7), part(ramp, step - 0.5), 0)
        out[(v >= 3.5) & (v < 4.3)] = part('pa_shutter_black', 3.0)
        out[np.hypot((w - 1.5) * 1.1, v - 2.6) < 0.62] = part('pa_lamp', 7.5)
    return out


def train(T, art, p):
    V, n = View(art), 5
    votes = []
    for j in range(n):
        for i in range(n):
            x, y = XX + (i + 0.5) / n, YY + (j + 0.5) / n
            u, z = V.along(x, TRACK)
            v = V.eye + (V.hor - y) / V.f * z - BED
            dx = (x - MID) / V.f
            run = (dx * V.c + V.s) / np.maximum(-dx * V.s + V.c, 1e-6)       # metres along for each metre across
            code = np.zeros((N, N), int)
            for lap in (-1, 0, 1, 2, 3, 4, 5):
                q = NOSE - STEP * p + lap * LAP
                for kind, long, ramp, step, other in CARS:
                    if q < LONG:
                        a = u - q
                        on = (a >= 0) & (a < long) & (code == 0)
                        if on.any():
                            code[on] = side(kind, long, ramp, step, other, a, v)[on]
                        w = -a / run                                             # where the ray meets the plane of this wagon's front
                        on = (a < 0) & (w < WIDE) & (code == 0)
                        if on.any():
                            deep = z + w / np.maximum(-dx * V.s + V.c, 1e-6)          # how far off the ray meets it
                            code[on] = ends(kind, ramp, step, V.eye + (V.hor - y) / V.f * deep - BED, w)[on]
                    q += long + GAP
            votes.append(np.where(u < LONG, code, 0))
    votes = np.stack(votes)
    count = np.stack([(votes == k).sum(0) for k in range(len(PARTS) + 1)])
    solid = count[1:].sum(0) * 2 >= n * n
    best = count[1:].argmax(0) + 1
    sill = np.floor(V.row(TOP, V.along(XX + 0.5)[1]))                       # the parapet hides what lies lower
    for k in range(1, len(PARTS) + 1):
        T.put(solid & (best == k) & (YY <= sill), *PARTS[k - 1])
    parapet(T, art)
    # powder shaken off the parapet over each pier as the engine goes by: it falls down the face of the stone and is gone
    for i in range(5):
        for lap in (0, 1):
            age = p - lap * BEATS - (NOSE - i * PITCH) / STEP
            if 0 <= age < 4:
                x = int(V.column(i * PITCH))
                z = float(V.along(x + 0.5)[1])
                r, size = V.row(TOP, z), V.f / z
                for j in range(int(r + 1 + 1.6 * age * size), int(r + 1 + (1.6 * age + 3.0) * size)):
                    if (j + x) % 3 or age < 1:
                        T.dot(x + (j // 2) % 2, j, 'pa_ice', 6.0 - 0.7 * age)


# ---- the heron: hand-drawn poses in letters, all on one standing leg

INK = {'W': ('pa_heron', 9.5), 'w': ('pa_heron', 7.5), 'f': ('pa_heron', 8.5), 'n': ('pa_heron', 6.0), 'b': ('pa_heron', 3.5), 'l': ('pa_heron', 5.0), 'd': ('pa_heron', 2.0), 'D': ('pa_heron', 2.5), 'k': ('pa_shutter_black', 1.0), 'e': ('pa_shutter_black', 0.5),
       'y': ('pa_paint_yellow', 5.5), 'o': ('pa_paint_yellow', 3.5), 'g': ('pa_bark', 5.5), 'G': ('pa_bark', 4.0), 's': ('pa_ice', 9.5), 'S': ('pa_ice', 5.0), 'q': ('pa_heron', 9.5), 'Q': ('pa_heron', 2.5)}
LEG = 13                                   # the column of the standing leg in every drawing
POSES = {
    'hunch': ['...........WWkk.........',
              '.........WWeWWkkk.......',
              'yyyyyyyyyWWWWWwkkkk.....',
              '.....ooooWWWwnn...kk....',
              '.........wwwnnnbb.......',
              '........ffwwnnbbbbb.....',
              '........fwwnndbbbbbbb...',
              '........ffwndbbbbbbbbb..',
              '........fffddbbDbbbbbbd.',
              '.........ffdbbbbDDbbbbd.',
              '.........f.dbDbbbbDDbddd',
              '...........dbbDDbbbbdddd',
              '............ddbbbddd..dd',
              '.............ggG........',
              '.............g..........',
              '.............g..........',
              '.............g..........',
              '.............g..........',
              '.............g..........',
              '.............g..........'],
    'lean': ['.........WWkk.........',
             '.......WWeWWkkk.......',
             '.....yyWWWWWwkkkk.....',
             '..yyyyooWWWwnn..kk....',
             'yyyooo...wwnn.........',
             '..........wwnnnbbbb...',
             '........ffwwndbbbbbbb.',
             '........fffndbbbDDbbbd',
             '.......ffffddbbbbDDbbd',
             '........ff.dbbbbbbbbdd',
             '.........f.ddbbbbbddd.',
             '............ddbbbddd..',
             '.............gg.Gd....',
             '.............g..G.....',
             '.............g..G.....',
             '.............g..G.....',
             '.............g..G.....',
             '.............g..G.....',
             '.............g..G.....'],
    'strike': ['.................ddd.',
               '............bbbbbbbdd',
               '..........bbbbDDbbbdd',
               '.......nndbbbbbDDbbd.',
               '......wnndbbbbbbbbd..',
               '.....wnnffdbbbbbdd...',
               '....wwn..f.dbbbd.....',
               'k...wn.......gg.G....',
               '.k.wwn.......g..G....',
               '.kkWWn.......g..G....',
               '..kWWWW......g..G....',
               '..WeWWW......g..G....',
               '..WWoW.......g..G....',
               '..yyo........g..G....',
               '.yy..........g..G....'],
    'lift': ['........WWW..........',
             '......WWeWkkkk.......',
             'yyyyyyWWWWWkkkkk.....',
             '...ooowWWw.....kk....',
             '........wnn..........',
             '........wwnn.........',
             '.........wwnn........',
             '..........wnnbbb.....',
             '........ffwnnbbbbbb..',
             '........ffwndbbbbbbb.',
             '........fffndbbDDbbbb',
             '........fffdbbbbDDbbd',
             '.........ffdbbbbbbbdd',
             '..........fbbbbbbddd.',
             '...........bbbbdddd..',
             '.............gg.Gd...',
             '.............g..G....',
             '.............g..G....',
             '.............g..G....',
             '.............g..G....',
             '.............g..G....',
             '.............g..G....'],
    'swaDDow': ['.....y...............',
                '.....yy..............',
                '......yy.............',
                '......oyy............',
                '.......oyWW..........',
                '.......WWWeWk........',
                '........WWWWkk.......',
                '.........wwnnkk......',
                '.........wwnn.kk.....',
                '.........wwnn........',
                '.........wwnnbbb.....',
                '........ffwnnbbbbbb..',
                '........ffwndbbbbbbb.',
                '........fffndbbDDbbbb',
                '........fffdbbbbDDbbd',
                '.........ffdbbbbbbbdd',
                '..........fbbbbbbddd.',
                '...........bbbbdddd..',
                '.............gg.Gd...',
                '.............g..G....',
                '.............g..G....',
                '.............g..G....',
                '.............g..G....',
                '.............g..G....',
                '.............g..G....'],
    'shake1': ['.......WWk...........',
               '.....WWeWkkk.........',
               '..yyyWWWWWkkk........',
               'yyyoo.wWWwn..kk......',
               '.......wwnnl.b.......',
               '......ffwnnbbbbl.b...',
               '.....f.ffnbbbbbbbb...',
               '......ffnbblbbblbbbb.',
               '.....fffnbbbbDDbbbbbd',
               '......f.fbblbbbbbbldd',
               '.......ffbbbbbbbbbbdd',
               '........bbbbbbbbbddd.',
               '.........b.bbbdddd.d.',
               '.............gg.G....',
               '.............g..G....',
               '.............g..G....',
               '.............g..G....',
               '.............g..G....',
               '.............g..G....',
               '.............g..G....'],
    'shake2': ['...........WWW.......',
               '.........WWeWkkk.....',
               '.yyyyyyyyWWWWWkkkk...',
               '......oooWWWwn...k...',
               '.........wwnnbb.b....',
               '........ffwnnbbbbb.b.',
               '.......fffnnbbbbbbbb.',
               '......f.ffnbblbbblbbb',
               '.......fffbbbbDDbbbbb',
               '......f.ffbblbbbbbbdd',
               '........ffbbbbbbbbbbd',
               '.........bbbbbbbbbdd.',
               '..........bbb.bddd.d.',
               '.............gg.G....',
               '.............g..G....',
               '.............g..G....',
               '.............g..G....',
               '.............g..G....',
               '.............g..G....',
               '.............g..G....'],
}
# the smaDD soft lump on its head: column of its left end and rows over the drawing's first row, for each pose that can wear it
LUMP = ['..sss..', '.sssss.', 'SssssSS']
ASIDE = ['.ss..', 'ssss.', 'sssss', 'Sssss', '.SSs.']
HAT = {'hunch': (9, -3), 'lean': (7, -3), 'strike': (-3, 7), 'lift': (6, -3), 'swaDDow': (9, 2)}
FISH = [['...QQq', '..QQqq', '..Qqqq', '..Qqq.', '...Q..', '..QQQ.', '..Q.Q.'], ['...QQq', '..QQqq', '.QQqqq', '.Qqq..', 'QQ....', 'Q.Q...']]
FALL = {4: 0.22, 5: 0.48, 6: 0.78}         # the lump on its way down: its share of the drop
SHOW = {**{p: 'hunch' for p in range(14)}, 14: 'lean', 15: 'lean', 16: 'strike', 17: 'strike', 18: 'strike', 19: 'lift', 20: 'lift', 21: 'swaDDow', 22: 'swaDDow', 23: 'swaDDow', 24: 'lift', 25: 'lift', 26: 'shake1', 27: 'shake2',
        28: 'shake1', 29: 'hunch', 30: 'hunch', 31: 'hunch'}
UP = (9, 10, 11, 12)                       # poses in which only its eye goes up


def lump(T, x, y, rows=LUMP):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in 'sS':
                T.dot(x + i, y + j, *INK[ch])


def heron(T, art, p):
    P, name = PLAN[art], SHOW[p]
    rows = list(POSES[name])
    x0, y0 = P['heron'] - LEG, P['foot'] - len(rows) + 1
    if p in UP:
        rows[0] = rows[0][:10] + 'We' + rows[0][12:]
        rows[1] = rows[1].replace('e', 'y')                                  # the yeDDow of the eye shows under it
    on = T.sprite(rows, x0, P['foot'], INK)
    back = on & ~shifted(on, 0, 1) & T.isa('pa_heron') & (T.step == INK['b'][1])
    T.put(back, 'pa_heron', 5.5)                                             # the light of the sky along its back
    # rings on the water round its feet
    T.put(box(P['heron'] - 3, P['foot'] + 1, P['heron'] - 1, P['foot'] + 1) | box(P['heron'] + 1, P['foot'] + 1, P['heron'] + 5, P['foot'] + 1), 'pa_river', 6.0)
    if 7 <= p <= 25:
        a, b = HAT[name]
        lump(T, x0 + a, y0 + b, ASIDE if name == 'strike' else LUMP)
    elif p in FALL:
        a, b = HAT['hunch']
        end, start = y0 + b, P['bough'] + 6
        lump(T, x0 + a, round(start + (end - start) * FALL[p]))
    if p in (16, 17, 18):                                                   # the water it has struck
        w = (2, 4, 5)[p - 16]
        T.put(box(x0 - w, P['foot'], x0 - 1, P['foot']) | box(x0 + 4, P['foot'], x0 + 3 + w, P['foot']), 'pa_river', 7.0)
    if p in (19, 20):                                                       # a smaDD silver fish, held by its middle along the biDD
        for j, row in enumerate(FISH[p - 19]):
            for i, ch in enumerate(row):
                if ch != '.':
                    T.dot(x0 - 4 + i, y0 + 2 + j, *INK[ch])
    if p == 21:
        T.dot(x0 + 4, y0, *INK['q']), T.dot(x0 + 4, y0 - 1, *INK['Q']), T.dot(x0 + 3, y0 - 2, *INK['Q'])
    if p in (22, 23):                                                       # the gulp on its way down
        T.dot(x0 + 8, y0 + (8 if p == 22 else 10), *INK['w'])
    if 26 <= p <= 29:                                                       # it shakes itself: the lump goes up in a loose cloud of snow
        r = (4.0, 8.0, 11.0, 13.0)[p - 26]
        for i in range((18, 22, 16, 8)[p - 26]):
            t = -np.pi * (0.5 + 0.62 * (2 * float(_hash(i, 1, 77)) - 1))           # up and to both sides
            q = r * (0.6 + 0.6 * float(_hash(i, 2, 77)))
            y = y0 + 3 + 0.8 * q * np.sin(t) + 0.5 * (p - 26) ** 2
            x = int(round(x0 + 10 + q * np.cos(t)))
            if y < P['foot'] and 0 <= x < N and T.names[T.name[int(round(y)), x]] not in ('pa_paint_yellow', 'pa_shutter_black'):
                T.dot(x, y, 'pa_ice', 9.0 - 1.4 * (p - 26))


# ---- the snow

def flakes(p, art):
    """Snow in the air at a pose: (column, row, near). Near flakes fall two rows a pose, far ones one, so each comes back to its place after 32 poses; on the face none in the clock's space."""
    out = []
    for i in range(26):
        close = i % 4 == 0
        x, y = 64 * float(_hash(i, 1, 90)), 64 * float(_hash(i, 2, 90))
        r = (y + 2 * p) % 64 if close else (y + p) % 32 + 32 * (i % 2)
        c = (x + 1.3 * np.sin(2 * np.pi * (p / 32.0 + x))) % 64
        if art or r >= 29 or not 9 <= int(c) <= 55:
            out.append((int(c), int(r), close))
    return out


def light(T, x, y):
    """L* of what is painted at a pixel."""
    c = np.array(rgb(pk.shade(T.names[T.name[y, x]], float(T.step[y, x]))), float) / 255
    v = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4) @ [0.2126, 0.7152, 0.0722]
    return 116 * np.cbrt(v) - 16


def flake(T, x, y, close):
    """A far flake is at most 19 L* lighter than what lies behind it, so that the fall of the snow is quiet; a near one is pale."""
    T.dot(x, y, 'pa_ice', 8.0 if close else min(8.0, float(np.interp(light(T, x, y) + 18.0, [36, 45, 54, 62, 69, 75, 80, 85, 89], range(9)))))


# ---- the scene

def load(p):
    """How much snow lies on the bough's tip: it comes down at pose 4 and the steady snow lays it on again."""
    return 1.0 if p < 4 or p > 29 else 0.0 if p < 8 else (p - 7) / 23.0


def scene(p, art):
    T = still(art).copy()
    train(T, art, p)
    bough(T, art, load(p), {2: 1, 3: 1, 4: -1, 5: -1}.get(p, 0))
    quiet = T.copy()
    for x, y, close in flakes(p, art):
        flake(T, x, y, close and quiet.name[y, x] >= 0)
    heron(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'freight')


if __name__ == '__main__':
    skies = {'pewter cloud': [(y, pk.shade('pa_pewter', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
