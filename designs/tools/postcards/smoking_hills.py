"""Smoking Hills: striped red and yellow sea cliffs smoulder above a grey Arctic sea, a small plane passing. For the Northwest Territories series on a 64x64 LED panel.

The picture: an overcast day early in September at Cape Bathurst. A line of crumbling cliffs comes out of the haze on the left and grows toward us on the right: dark shale at the foot, then beds of brick red, rust, mustard, dark shale and pale ash, all dipping gently to the far end and broken at every gully, with rust and gold turf on top and a narrow grey beach below. The shale has burned underground for centuries. Pale sulphur-white smoke pours from cracks in the cliffs, drifts off the land to the left and wears away over the sea; one crack glows a dull orange.

The land is a small model in metres (COAST in plan, PROFILE up the slope, GULLIES cut into it, BEDS by height), seen from 42 m above the sea. Each pixel takes the one bed it shows most of and one of five tones of light. The near cliff is about 95 m high. The plane, 8.5 m long, flies between us and the cliffs: at 13 px it is about 115 m off in the art, half as far as the near cliff (75 m, a third, on the face).

The story, one a loop: the smoke rolls on, each puff living exactly one loop; the glow in the crack breathes once; the surf runs up the beach and back twice; the plane crosses from left to right, is wholly out for two seconds and comes in again on the left, since its lap is 96 columns at 3 px a pose.

The face: plain sky for the clock and date; the cliffs, the smoke and the plane stay below row 24 in the columns of the digits, and the plane passes low over the open water in front of the cliffs.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'smoking-hills'
FRAMES, SPEED = 48, 200
META = {"title": "Smoking Hills", "category": "nature",
        "description": "Striped red and yellow sea cliffs that have smouldered for centuries pour pale smoke over a grey Arctic sea in the Northwest Territories, a small bush plane passing. #arctic #northwestterritories #pixelart"}
TEXT = ('#101C54', '#680C34')          # the series' dark pair, for pale skies
SAFE = 2.6                             # the lowest step of nt_arctic_sky that may lie behind it

# The series' ramps used here: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # grey sky over the Arctic sea: slate blue (0-1), blue grey (2-4), silver (5-7), pale pearl (8-10)
    'nt_arctic_sky': pk.make_ramp(['#5A6C8E', '#8494AE', '#A8B4C6', '#C8CED6', '#E2E0DA', '#F8F0E0']),
    # grey Arctic sea: ink slate (0-1), slate (2-3), grey green (4-5), pale grey (6-7), foam (8-10)
    'nt_arctic_sea': pk.make_ramp(['#1C2C46', '#36506A', '#587888', '#8AA4A8', '#C4D0CC', '#F8F4E6']),
    # burnt shale, red: plum (0-1), maroon (2-3), brick red (4-5), coral brick (6-7), peach (8-10)
    'nt_red_shale': pk.make_ramp(['#2E1A40', '#682C42', '#AA443C', '#D87050', '#F4AA7A', '#FFE0B8']),
    # burnt shale, yellow: umber plum (0-1), ochre brown (2-3), ochre (4-5), sulphur gold (6-7), pale (8-10)
    'nt_yellow_shale': pk.make_ramp(['#44304C', '#82583E', '#C08C3E', '#E8BE56', '#FAE08E', '#FFF6CA']),
    # peat, turf cut open, mud: ink brown (0-1), peat (2-3), brown (4-5), dun (6-7), pale (8-10)
    'nt_peat': pk.make_ramp(['#1C1834', '#3E2C3A', '#664A40', '#947254', '#C6A47A', '#F2DEB4']),
    # gravel bar, stones of a clear bed: slate (0-1), blue grey (2-3), grey (4-5), warm grey (6-7), pale stone (8-10)
    'nt_gravel': pk.make_ramp(['#2C3C5A', '#586880', '#8A929C', '#B8B4AC', '#E0D4BE', '#FFF4DA']),
    # tundra rust: plum brown (0-1), russet (2-3), rust orange (4-5), amber (6-7), straw (8-10)
    'nt_rust': pk.make_ramp(['#34204A', '#743640', '#B85E34', '#E2923C', '#FAC86C', '#FFEFC0']),
    # sedge and tundra gold: teal brown (0-1), olive (2-3), old gold (4-5), gold (6-7), straw (8-10)
    'nt_sedge': pk.make_ramp(['#24384C', '#565C40', '#968A3C', '#D0B44A', '#F2DA80', '#FFF6CC']),
    # canvas, tents by day: violet brown (0-1), dun (2-3), canvas (4-5), pale canvas (6-7), sunlit (8-10)
    'nt_canvas': pk.make_ramp(['#423862', '#7E6C76', '#BC9E84', '#E6CC9C', '#FFECC0', '#FFFCE4']),
    # flame and coals: wine (0-1), red (2-3), orange (4-6), gold (7-8), white gold (9-10)
    'nt_flame': pk.make_ramp(['#46143E', '#A82A32', '#F45E26', '#FF9E30', '#FFD85E', '#FFFBD0']),
    # white paint, snow on far peaks: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nt_white': pk.make_ramp(['#4660A2', '#849CCC', '#C0CCE2', '#EEE8E2', '#FFF6E2', '#FFFFF8']),
    # roofs, iron, boots, dark glass: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'nt_iron': pk.make_ramp(['#080A28', '#1C2446', '#3A466A', '#6E7E9A', '#B0BAC8', '#F2EEE0']),
    # this design's smoke: slate shade (0-1), lilac grey (2-3), silver (4-5), sulphur white (6-8), warm white (9-10)
    'nt_smoking_smoke': pk.make_ramp(['#545C7C', '#848AA4', '#B2B4C2', '#DAD6CC', '#F6EFD2', '#FFFCEA']),
    # the plane's yellow paint: umber (0-2), mustard (3-5), yellow (6-8), pale (9-10)
    'nt_smoking_plane': pk.make_ramp(['#4C2C40', '#9A5C28', '#DE9A20', '#FFCC30', '#FFE678', '#FFF8C8']),
    # its blue paint: navy (0-2), blue (3-5), pale blue (6-10)
    'nt_smoking_blue': pk.make_ramp(['#0E1640', '#1C3468', '#2E5C9C', '#6C9CCC', '#B8D2E6', '#F4F6F2']),
})
FINE = ('nt_arctic_sky',)              # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='nt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# ---- the land, in metres: x to the right, y away from us, z up

# the foot of the cliffs in plan, (y, x) points: headlands stand out to the left
COAST = ((-400, 420), (120, 190), (170, 140), (225, 58), (262, 34), (300, 44), (340, 84), (420, 120), (500, 112), (560, 58), (610, 22), (680, 20), (760, 44), (880, 50), (980, -20), (1060, -70), (1150, -72), (1300, -30), (1500, -60), (1750, -210), (2100, -270), (2800, -420), (6000, -1300))
# the gullies that cut back into the slope: (y, half width, depth, lean, metres the beds beyond it are thrown up or down)
GULLIES = ((206, 13, 22, -0.2, 0), (246, 20, 36, 0.15, 5), (285, 8, 10, 0, -4), (316, 12, 26, -0.1, 3), (392, 22, 44, 0.1, -6), (455, 12, 16, -0.1, 2), (530, 16, 24, 0.1, 6), (588, 24, 40, -0.1, -3), (700, 30, 48, 0.1, 4), (800, 18, 20, 0, -5), (930, 30, 44, 0, 3), (1030, 26, 36, 0, 0), (1200, 50, 60, 0, 5), (1420, 50, 50, 0, -4), (1640, 50, 60, 0, 2), (1950, 80, 70, 0, 4))
# the slope: (metres inland from the foot, height): beach, scree, then steps of hard and soft beds up to the turf
PROFILE = ((-4000, -60), (-40, -2), (-14, 0), (0, 3), (16, 16), (24, 32), (34, 38), (44, 56), (52, 62), (60, 80), (70, 86), (76, 93), (140, 97), (5000, 130))
# the beds: (metres up to its foot, ramp, its tone in half light)
BEDS = ((-99, 'nt_gravel', 4.6), (5, 'nt_peat', 2.6), (13, 'nt_red_shale', 4.2), (22, 'nt_rust', 4.4), (27, 'nt_red_shale', 4.8), (37, 'nt_yellow_shale', 5.6), (45, 'nt_peat', 2.2), (50, 'nt_red_shale', 4.6), (62, 'nt_canvas', 5.6), (67, 'nt_yellow_shale', 5.2), (75, 'nt_red_shale', 3.8), (82, 'nt_peat', 2.4))
TURF, SEA, AIR = len(BEDS), len(BEDS) + 1, len(BEDS) + 2
SUB = 4                                # samples along each side of a pixel


def inland(x, y):
    """Metres inland from the foot of the cliffs."""
    return (x - np.interp(y, *zip(*COAST))) * 0.82


def slope(x, y):
    """How far up the slope a place lies, in metres of PROFILE: its distance inland less what the gullies and the weather have taken."""
    d = inland(x, y)
    cut = np.zeros_like(d)
    for at, wide, deep, lean, _ in GULLIES:
        cut = np.maximum(cut, deep * np.clip(1 - np.abs(y - at - lean * d) / wide, 0, 1))
    rough = 9 * (vn(x, y, 26, 3) - 0.5) + 7 * (vn(x, y, 11, 5) - 0.5)
    return d - cut * np.clip((d + 4) / 26, 0, 1) - rough * np.clip((d + 6) / 14, 0, 1)


def height(x, y):
    return np.interp(slope(x, y), *zip(*PROFILE))


def look(cam):
    """The place each sample of the panel sees: cam = (pixels per unit of slope, column straight ahead, row of the horizon, metres above the sea). Returns (x, y) in metres, nan in the sky."""
    f, ahead, horizon, eye = cam
    g = (np.arange(N * SUB) + 0.5) / SUB - 0.5
    c, r = np.meshgrid(g, g)
    tx, tz = (c - ahead) / f, (horizon - r) / f
    hit, todo = np.full(c.shape, np.nan), np.ones(c.shape, bool)
    for y in 160 * 1.0045 ** np.arange(720):
        i = np.nonzero(todo)
        under = np.maximum(height(tx[i] * y, np.full(len(i[0]), y)), 0) >= eye + tz[i] * y
        j = (i[0][under], i[1][under])
        hit[j], todo[j] = y, False
    near, far = hit / 1.0045, hit
    for _ in range(8):
        y = (near + far) / 2
        under = np.maximum(height(tx * y, y), 0) >= eye + tz * y
        far, near = np.where(under, y, far), np.where(under, near, y)
    return tx * far, far


def cells(q):
    """The samples of each pixel, side by side."""
    return q.reshape(N, SUB, N, SUB).transpose(0, 2, 1, 3).reshape(N, N, SUB * SUB)


_LAND = {}


def land(art):
    """What every pixel of the land shows: (bed, its light, how far off, metres from the foot for the beach and the sea), worked out once for each version."""
    if art not in _LAND:
        x, y = look(PLAN[art]['cam'])
        z = height(x, y)
        ex, ey = (height(x + 1.5, y) - height(x - 1.5, y)) / 3, (height(x, y + 1.5) - height(x, y - 1.5)) / 3
        light = (0.80 * ex + 0.22 * ey + 0.38) / np.sqrt(ex ** 2 + ey ** 2 + 1)          # a soft light from the open sky over the sea, on the left
        d, deep, throw = inland(x, y), np.zeros_like(x), np.zeros_like(x)
        for at, wide, cut, lean, thrown in GULLIES:
            deep = np.maximum(deep, np.clip(1 - np.abs(y - at - lean * d) / wide, 0, 1) * (cut > 14))
            throw = np.where(y > at, thrown, throw)
        light = light - 0.34 * np.clip(3 * (deep - 0.45), 0, 1)
        up = z - 0.045 * (y - 250) - throw + 3 * (vn(y, z, 9, 3) - 0.5)          # the beds dip gently one way and are thrown at every gully
        up = np.where(z < 4, -50, np.maximum(up, np.minimum(z, 6)))
        bed = np.zeros(x.shape, int)
        for k, (foot, _, _) in enumerate(BEDS):
            bed = np.where(up >= foot, k, bed)
        bed = np.where(z > 89 + 2 * (vn(y, x, 14, 8) - 0.5), TURF, bed)
        s = slope(x, y)
        bed = np.where(np.isnan(x), AIR, np.where((z <= 0) & (s < -13), SEA, bed))
        B = cells(bed)
        top = np.stack([(B == k).sum(2) for k in range(AIR + 1)]).argmax(0)
        own = B == top[..., None]

        def mean(q):
            return np.nansum(np.where(own, cells(q), 0), 2) / own.sum(2)
        _LAND[art] = top, mean(light), mean(y), mean(np.where(np.isnan(s), 0, s))
    return _LAND[art]


def lay_land(im, art, p):
    """The sea, the beach and the cliffs, with the haze that thickens toward the far end."""
    P = PLAN[art]
    bed, light, far, s = land(art)
    tone = np.select([light < 0.30, light < 0.50, light < 0.70, light < 0.86], [-2.8, -1.5, 0, 1.2], 2.2)
    haze = np.clip((far - 500) / 2600, 0, 1)
    T = Tones()
    sky(T, P['sky'], ramp='nt_arctic_sky')
    for x, y, a, b, down in P['cloud']:          # the darker undersides of the cloud, long and level
        n = vn(XX / 3.0, YY, 2.0, int(x + y)) - 0.5
        on = ((XX - x) / a) ** 2 + ((YY - y) / b) ** 2 + 0.8 * n < 1
        T.step[on] = np.maximum(T.step[on] - down, 0)
    for k, (_, ramp, step) in enumerate(BEDS):
        T.put(bed == k, ramp, np.clip(step + tone * (1 - haze), 0.4, 9))
    turf = vn(XX / 2.2, YY, 1.6, 12)
    T.put(bed == TURF, 'nt_rust', 3.8 + 0.5 * tone + 0.8 * (turf > 0.6))
    T.put((bed == TURF) & (turf < 0.36), 'nt_sedge', 5.6 + 0.5 * tone)
    for x, y, x1, y1 in P['tidy']:          # a lone dark pixel or two among pale beds is an eye: they take their neighbour's bed
        T.name[y, x], T.step[y, x] = T.name[y1, x1], T.step[y1, x1]
    uncross(T)
    # the sea: long low swells, closer together far off, that roll one place nearer in a loop
    h = P['cam'][2]
    q = np.clip(YY - h, 0, None)
    wander = 1.5 * (vn(XX / 9.0, YY / 2.2, 1.0, 2) - 0.5) + 0.5 * (vn(XX / 3.0, YY, 1.0, 3) - 0.5)
    roll = np.sin(2 * math.pi * (3.0 * np.log(q / 3.0 + 1) + 0.6 * wander - p / BEATS))
    T.put(bed == SEA, 'nt_arctic_sea', np.interp(q, *zip(*P['sea'])) + np.where(roll > 0.55, 0.7, np.where(roll < -0.6, -0.5, 0)))
    # the surf: where the water ends, a broken pale line that runs up the beach and back
    run = 0.5 - 0.5 * math.cos(4 * math.pi * p / BEATS)
    wet = bed == SEA
    land_by = np.zeros_like(wet)
    land_by[:, :-1] |= ~wet[:, 1:]
    land_by[:-1] |= ~wet[1:]
    land_by[1:] |= ~wet[:-1]
    gap = vn(XX / 1.6, YY, 1.7, 21)
    line = wet & land_by & (bed != AIR) & (YY > h)
    T.put(line & (gap > 0.30), 'nt_arctic_sea', 6.2 + 1.2 * run)
    beach = (bed == 0) & (np.roll(line, 1, 1) | np.roll(line, 1, 0) | np.roll(line, -1, 0)) & (gap > 0.42)
    T.put(beach, 'nt_gravel', 4.4 - 1.4 * run)
    T.lay(im)
    a = (np.round(haze * 6) / 6 * 0.85 * (bed <= TURF))[..., None]
    im[:] = im * (1 - a) + np.array(rgb('#A9B2C3'), float) * a


# ---- the smoke, the glow and the plane

def smoke(im, plume, p):
    """Smoke from one crack. Each puff lives exactly one loop, so the last pose runs into the first: it leaves the crack small and dense, drifts along the hand-laid path, spreads wider than tall, tears and wears away. The old puffs lie behind the young ones; each is pale on its crown and lilac grey below."""
    path, (r0, r1), much, many, seed = plume
    P = along(path, 24)
    run = np.linspace(0, 1, len(P))
    tone, thick = np.full((N, N), 5.0), np.zeros((N, N))
    for u, i in sorted((((p / BEATS + i / many) % 1, i) for i in range(many)), reverse=True):
        x, y = np.interp(u, run, P[:, 0]), np.interp(u, run, P[:, 1])
        r = (r0 + (r1 - r0) * u ** 0.7) * (0.7 + 0.65 * float(_hash(float(i), 3.0, seed)))
        a, b = XX - x, YY - y
        n = vn(a / 1.6, b * 1.1, 2.4, seed + i) - 0.5
        wide = (1.5 + 0.9 * u) * r
        d = np.hypot(a / wide, b / r) + 0.75 * n * min(1, r / 2)
        dense = much * min(1, u / 0.05) * min(1, (1 - u) / 0.6) * np.where(d < 0.72, 1, 0.6)
        own = b / r + 0.30 * a / wide + 0.8 * n
        tone = np.where((d < 1) & (dense > 0.5 * thick), np.select([own < -0.25, own < 0.35], [8.8, 7.0], 4.6) - 1.6 * max(0, u - 0.35), tone)
        thick = np.where(d < 1, np.maximum(thick, dense), thick)
    for _ in range(2):          # no dark pinholes inside it: two side by side are eyes
        z = np.pad(thick, 1)
        near = np.sort(np.stack([z[1:-1, :-2], z[1:-1, 2:], z[:-2, 1:-1], z[2:, 1:-1]]), 0)[1]
        t = np.pad(tone, 1, mode='edge')
        hole = near > thick + 0.3
        tone = np.where(hole, np.median(np.stack([t[1:-1, :-2], t[1:-1, 2:], t[:-2, 1:-1], t[2:, 1:-1]]), 0), tone)
        thick = np.where(hole, near, thick)
    a = np.select([thick > 0.80, thick > 0.55, thick > 0.36, thick > 0.16], [0.95, 0.85, 0.5, 0.25], 0)[..., None]
    tone = tone - np.select([thick > 0.80, thick > 0.55], [0, 1], 2.6)          # thin smoke is cooler, or it turns pink over red rock
    im[:] = im * (1 - a) + colours('nt_smoking_smoke', whole(tone, 1)) * a


def glow(im, spots, p):
    """The cracks that still burn: one or two pixels of dull orange each, breathing once a loop."""
    T = Tones()
    for k, (x, y, step) in enumerate(spots):
        T.dot(x, y, 'nt_flame', whole(step + 0.7 * math.sin(2 * math.pi * p / BEATS + 0.8 * k), 2))
    T.lay(im)


# A small bush plane on floats with its wing over the cabin, flying to the right, drawn by hand in two poses, level and banking: the wing is one long slanting slab.
# W w the wing, lit and shaded; b B the body, lit and shaded; t the fin and tailplane; g the windows; o the nose; p the blur of the propeller; l the struts; u the float
PLANE = {
    'level': [
        '.........WWW.',
        't......WWWw..',
        'tt...WWWw....',
        'ttbbWWWwggb..',
        '.tbWWwbbbbbop',
        '..WWwBBBBBB.p',
        '..w...l..l...',
        '.....uuuuuuu.'],
    'bank': [
        '........WW...',
        't......WWw...',
        'tt....WWw....',
        'ttbbbWWwggb..',
        '.tbbWWwbbbbop',
        '...WWwBBBBB.p',
        '...w..l..l...',
        '.....uuuuuuu.'],
}
INK = dict(W=('nt_smoking_plane', 7.4), w=('nt_smoking_plane', 5.0), b=('nt_white', 8.0), B=('nt_smoking_blue', 3.4), t=('nt_smoking_blue', 2.4), g=('nt_iron', 1.6), o=('nt_iron', 2.6), p=('nt_iron', 6.6), l=('nt_iron', 3.0), u=('nt_white', 3.0))
POSES = ('level',) * 9 + ('bank',) * 6 + ('level',) * 17


def plane(im, art, p):
    """The plane at the pose p. It flies 3 px a pose on a lap of 96 columns, so 32 poses bring it back exactly, wholly out of the picture for about six of them."""
    x0, foot, climb = PLAN[art]['plane']
    x = (x0 + 3 * p + 16) % 96 - 16
    y = foot + int(math.floor(climb * math.sin(2 * math.pi * p / BEATS) + 0.5))
    if -10 < x < N - 3:
        T = Tones()
        T.sprite(PLANE[POSES[p]], x, y, INK)
        T.lay(im)


# ---- the two versions

PLAN = {
    True: dict(
        cam=(176, 16, 35, 44),
        sky=[(0, 0.75), (10, 1.75), (20, 2.5), (24, 3.5), (28, 5), (33, 7)], cloud=((50, 3, 22, 2.2, 0.5), (8, 1, 16, 2.4, 0.5), (22, 17, 20, 1.8, 0.5), (60, 15, 14, 1.6, 0.5)),
        sea=((0, 4.8), (6, 3.2), (28, 1.6)),
        smoke=((((14, 39), (9, 35), (2, 31), (-9, 27)), (0.6, 2.2), 0.52, 7, 70),
               (((41, 31), (34, 28.5), (24, 25.5), (10, 23), (-12, 21.5)), (1.0, 4.6), 1.0, 9, 10),
               (((56, 45), (51, 41.5), (44, 39), (33, 37), (15, 36)), (0.8, 3.8), 1.0, 9, 50)),
        glow=((57, 43, 3.6), (58, 42, 3.0)),
        tidy=(), plane=(12, 14, 1.4)),
    False: dict(
        cam=(118, 19, 41, 42),
        sky=[(0, 0.5), (3, 1.5), (4, 2.75), (24, 2.75), (27, 1.5), (31, 2), (36, 4.5), (39, 7)], cloud=((2, 8, 13, 4, 0.75), (0, 10, 8, 2.4, 0.5), (1, 20, 12, 3, 0.75), (62, 7, 11, 2.4, 0.5), (61, 16, 13, 4.6, 0.75), (63, 17, 8, 2.4, 0.5)),
        sea=((0, 4.6), (6, 3), (22, 1.4)),
        smoke=((((14, 43), (9, 40), (2, 37), (-9, 34)), (0.5, 1.6), 0.52, 7, 70),
               (((38, 38), (31, 35.5), (21, 33.5), (8, 32), (-10, 31.5)), (0.8, 3.2), 1.0, 9, 10),
               (((55, 49), (50, 46), (43, 43), (33, 40.5), (17, 39)), (0.6, 3.0), 1.0, 9, 50)),
        glow=((56, 49, 3.6), (57, 48, 3.0)),
        tidy=((55, 39, 56, 39), (54, 40, 56, 40), (55, 40, 57, 40)), plane=(10, 61, 0.6)),
}


def scene(art, p=0):
    """One pose as a picture."""
    im = np.zeros((N, N, 3))
    lay_land(im, art, p)
    for q in PLAN[art]['smoke']:
        smoke(im, q, p)
    glow(im, PLAN[art]['glow'], p)
    plane(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        pose = {p: np.clip(scene(art, p), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([pose[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'smoke and plane')


if __name__ == '__main__':
    for text in TEXT:
        assert min(pk.contrast(rgb(text), rgb(pk.shade('nt_arctic_sky', i / 10))) for i in range(round(SAFE * 10), 101)) >= 4.55
    skies = {'overcast': [(y, pk.shade('nt_arctic_sky', s)) for y, s in PLAN[False]['sky'][1:3]] + [(25, pk.shade('nt_arctic_sky', SAFE))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
