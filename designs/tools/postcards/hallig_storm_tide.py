"""hallig-storm-tide: a farm on its mound in a storm tide, the meadows of its Hallig under the North Sea, every lamp lit, brent geese low over the waves; Germany, held for 2029, on a 64x64 LED panel.

The picture. A stormy dusk in winter, an ordinary event out here: the grey-green sea has covered the salt meadow to the horizon and only the Warft, the raised mound, stands clear. On it a long farmhouse under deep reed thatch, brick walls,
a white end gable toward the west and a white gable over the door, amber in every window, smoke laid flat by the wind; a barn, two trees bent by years of west wind, two sheep by the fold, a dog, and somebody with a steaming mug on the
track just below the open door, wide dry grass all round them. Torn banks of slate and plum cloud, one low rift in the west, rose to cold lemon, rain far off at the right. The tops of a drowned fence lead in from the left. Five brent geese (four on the face) pass
close to us in a ragged slanting line: a long black neck stretched out with a white collar, slate back, long bent wings, a white wedge under the dark tail.

The story, once a loop (24 poses in 48 frames of 200 ms). The geese come up from the lower edge, right of the fence, one after another on one slanting path and fly away to the right past the end of the mound, two or three in view at once; the dog barks at
them and the mug goes up to them. As the last of them go the rift opens (poses 3 to 10) and lays a path of light over the waves to the foot of the track and up it to the door; small and dark against it the skein crosses the west, behind the trees and out to the left; the
rift closes again (13 to 20).

How the loop closes. The geese fly round the mound: out at the right, small behind it, out at the left, and in again below, near us, for the next round. The turns themselves lie outside the picture. The sea is a sum of four waves, each
with a whole number of beats a loop; the smoke's noise slides one whole period; rift, mug and dog are back where they were.

Comfort. No pixel steps faster than every second frame, and the geese with the water along their path step on the even frames, everything else on the odd ones, so never all of it at once. The
bars of light on the water keep their places and only their brightness moves. Nothing flashes: there is no lightning.

The face. Clock and date on plain sky, de_tide_sky 1.7 to 3.1, still above row 28; horizon, house and geese are drawn again lower and a little smaller.

The place, from written sources: farms on the Halligen stand on mounds four to five metres above the meadow, and the sea covers the meadow (Landunter) several times a winter. This is an invented mound in that manner: no real one, no name.

Scale. One eye 3.5 m over the water, 90 px to a radian (80 on the face), so a slope of about one in ten shows as thirteen rows of grass. The house, 60 m off at 1.5 px a metre, is about 20 m by 10 m: 30 columns by 15 rows (face 24 by 12). The
person on the track is 6 rows, the door 7, the dog 4 rows, a sheep 4 rows by 6 columns: people, beasts and door about twice as large as the house would have them, so that they read, and all by the same
measure. A goose 0.6 m long is 14 columns, some 4 m from us. The waves are 3 to 7 m long and up to about a metre high,
drawn through the same camera.

From the series' opener (rhine_castle.py): the de_* ramps, the light text pair, vn, pvn, ease, whole, colours, Tones, box, shifted. Its own: `sea` (waves in metres through a camera, crests found where one wave hides the water behind it),
`mound`, `farm`, `smoke`, `geese`, `sky` on de_tide_sky, and de_tide."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hallig-storm-tide'
FRAMES, SPEED = 48, 200
META = {"title": "Hallig", "category": "nature",
        "description": "A storm tide has covered the meadows of a Hallig in the North Sea, as it does a few times each winter: the farm stands dry on its mound with every lamp lit, somebody watches the water with a warm mug, "
                       "and brent geese pass low over the waves. #hallig #northsea #pixelart"}
# the series' light text pair, for dusk, storm and lamplight
TEXT = ('#FFF6EA', '#FFD482')

pk.register_ramps({                     # copied from rhine_castle.py, the series' opener
    'de_meadow': pk.make_ramp(['#1E2A34', '#3C4C48', '#66705A', '#94946C', '#C2B88A', '#EADEB8']),
    'de_sand': pk.make_ramp(['#3A3E50', '#6C6868', '#9E8E78', '#C8B08A', '#E8D2A6', '#FFF0CC']),
    'de_foam': pk.make_ramp(['#3C546A', '#6C8898', '#A0B6BA', '#CEDAD4', '#EEECDE', '#FFFAEC']),
    'de_brick': pk.make_ramp(['#22142A', '#4A2236', '#7C363A', '#AA5442', '#D68A62', '#F6C89C']),
    'de_plaster': pk.make_ramp(['#42547E', '#7288B0', '#A2B4CE', '#D2D0CC', '#F6E3BC', '#FFF5DE']),
    'de_tile': pk.make_ramp(['#2C1A30', '#5A2E3C', '#904A40', '#BC6E4C', '#E0A070', '#FAD8AC']),
    'de_thatch': pk.make_ramp(['#26222E', '#4A4040', '#74644E', '#A08C64', '#CCB88A', '#F0E2BC']),
    'de_twig': pk.make_ramp(['#2A2440', '#4A3A54', '#6E5464', '#967470', '#C29E86', '#EACCAA']),
    'de_bark': pk.make_ramp(['#1A1626', '#362E3A', '#5A4A48', '#84705C', '#B4997A', '#E8D2AC']),
    'de_timber': pk.make_ramp(['#1A1420', '#38282E', '#5E4238', '#8C664A', '#BE946A', '#EECC9C']),
    'de_lamp': pk.make_ramp(['#3A2234', '#7E4434', '#C87C34', '#F8B44A', '#FFDC8C', '#FFF7DC']),
    'de_smoke': pk.make_ramp(['#3A4666', '#5E6E8C', '#8A98AC', '#B4BCC2', '#DAD8CC', '#F6EEDC']),
    'de_goose': pk.make_ramp(['#10141E', '#262C38', '#484C54', '#74746E', '#ACA696', '#ECE6D4']),
    'de_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'de_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'de_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'de_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'de_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    # ---- this picture's own
    # the whole sky on one ramp, so that the rift and the cloud turn into each other cleanly: slate (0-3), plum (4-5), rose (6-8), cold lemon (9-10)
    'de_tide_sky': pk.make_ramp(['#1C2438', '#363F57', '#585C76', '#8E7288', '#E0A492', '#FBF0A4']),
    # the drowned meadow: grey-green sea, deep (0-3), lit (5-7), the sky in it (8-10)
    'de_tide': pk.make_ramp(['#13262F', '#25424A', '#406266', '#64857F', '#9CB4A6', '#DDE2CC']),
})
FINE = ('de_tide_sky', 'de_tide', 'de_foam', 'de_smoke')                 # quarter steps


BEATS = FRAMES // 2                    # 24 poses a loop, one every second frame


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


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the plan of each version

# horizon: its row; eye: metres over the water; focal: pixels to a radian; top, foot: the skyline of the mound's grass and its waterline, (column, row) from left to right; sky: (row, step) stops;
# rift: its middle's column and row, half width and half depth; bend: how fast the light's path swings to the right; track: from the door to the water; posts: (column, row of its foot, height)
PLAN = {
    True: dict(horizon=30, eye=3.5, focal=90.0,
               top=[(9, 37), (12, 34.4), (16, 32.2), (21, 30.6), (30, 30.0), (55, 30.0), (58, 31.4), (60, 33.4), (62, 36)],
               foot=[(9, 37), (12, 39.4), (17, 41.6), (24, 43.6), (33, 45.2), (43, 45.6), (52, 43.6), (58, 40.4), (62, 36)],
               sky=[(0, 2.7), (8, 3.3), (16, 3.8), (24, 4.3), (30, 4.7)], rift=(5, 27.6, 24, 2.3), bend=0.075, track=((41.5, 33), (38.0, 46)),
               posts=[(1, 62, 12), (7, 57, 8), (12, 53, 8), (16, 50, 5), (19, 48, 5), (22, 47, 3)]),
    False: dict(horizon=41, eye=3.5, focal=80.0,
                top=[(9, 46), (12, 44.2), (16, 42.6), (21, 41.4), (30, 41.0), (53, 41.0), (56, 42), (58, 43.6), (60, 45.4)],
                foot=[(9, 46), (13, 48), (19, 49.8), (26, 51), (35, 52), (44, 52), (51, 50.6), (56, 48.4), (60, 45.4)],
                sky=[(0, 1.7), (8, 2.2), (17, 2.7), (27, 3.1), (34, 3.8), (41, 4.6)], rift=(5, 38.6, 24, 2.3), bend=0.17, track=((37.0, 43), (39.5, 52)),
                posts=[(1, 63, 9), (7, 59, 6), (11, 56, 6), (15, 54, 3), (18, 53, 3)]),
}


def line_at(pts, x):
    return np.interp(x, [a for a, _ in pts], [b for _, b in pts])


def swell(p, up, full, down, end):
    """0 to 1 and back over poses, eased, round the loop: rises from `up` to `full`, falls from `down` to `end`."""
    q = (p - up) % BEATS
    return float(ease(q / (full - up)) * (1 - ease((q - (down - up)) / (end - down))))


def opening(p):
    """How far the rift in the cloud has opened, 0..1."""
    return round(swell(p, 3, 10, 13, 20) * 12) / 12


# ---- the sky

def sky(art, w):
    """Slate cloud in long torn banks over plum, the rift low in the west (at the left) and a rain curtain far off at the right. w: how far the rift is open. Returns steps on de_tide_sky."""
    P = PLAN[art]
    h = P['horizon']
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    cx, cy, wide, thick = P['rift']
    warm = np.clip(1 - np.abs(XX - cx) / (wide * 1.7), 0, 1)
    # banks: (row of the base at the left, slope, depth, seed, how dark), each with a ragged base and a soft torn top
    banks = [(3.5, 0.04, 6, 11, 1.7), (11.0, 0.05, 6, 12, 1.8), (17.5, 0.00, 5, 13, 1.7), (23.5, 0.02, 4, 14, 1.4)] if art else [(33.0, 0.02, 4, 13, 1.0), (36.0, -0.01, 3, 14, 1.2)]
    for base, slope, deep, seed, dark in banks:
        b = base + slope * XX + 4.0 * (vn(XX / 11.0, 0 * XX, 1.0, seed) - 0.5) + 2.2 * (vn(XX / 3.3, 0 * XX, 1.0, seed + 40) - 0.5)
        t = b - deep * (0.25 + 1.3 * vn(XX / 12.0, 0 * XX, 1.0, seed + 80)) - 1.2 * (vn(XX / 2.6, 0 * XX, 1.0, seed + 60) - 0.5)
        inside = (YY <= b) & (YY > t)
        k = np.clip((YY - t) / np.maximum(b - t, 1), 0, 1)
        s = np.where(inside, s - dark * (0.45 + 0.55 * k), s)
        crown = inside & (YY <= t + 1.0) & (vn(XX / 5.0, 0 * XX, 1.0, seed + 90) > 0.35)      # a paler torn top
        s = np.where(crown, s + 0.5 * dark, s)
        rim = (YY <= b) & (YY > b - 1.2) & inside                      # the base catches the rift's light
        s = np.where(rim, s + (1.4 + 1.8 * w) * warm ** 1.2 * np.clip((YY - (h - 22)) / 16.0, 0, 1), s)
    # the rift: a long uneven split, lemon at its heart, rose round it
    lift = 1.6 * w
    mid = cy - 0.5 * lift
    half = (thick + 1.1 * w) * np.clip(1 - ((XX - cx) / (wide * (0.85 + 0.25 * w))) ** 2, 0.02, 1) ** 0.7 * (0.72 + 0.5 * vn(XX / 5.0, 0 * XX, 1.0, 21))
    d = np.abs(YY - mid) / np.maximum(half, 0.2)
    glow = 5.0 * np.clip(1.25 - np.hypot((XX - cx) / (wide * 1.35), (YY - cy) / (6.0 + 1.5 * w)), 0, 1) * (0.45 + 0.35 * w)
    s = s + np.where(YY < h, glow, 0)
    core = 8.3 + 1.5 * w - 1.7 * np.clip(np.abs(XX - cx) / wide, 0, 1) ** 1.3
    s = np.where((d < 1) & (YY < h), np.maximum(s, core - 1.1 * d ** 2), s)
    # rain far off: a slanting veil from the lowest bank to the sea
    a = 47 if art else 49
    u = XX + 0.45 * (YY - h)
    veil = ease((u - a) / 5.0) * (1 - ease((u - a - 12) / 6.0)) * ease((YY - (h - (17 if art else 11))) / 5.0)
    s = s - veil * (1.1 + 1.5 * (vn(u / 1.5, YY / 14.0, 1.0, 31) - 0.5))
    if not art:
        s = np.where(YY < 28, np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]), s)
    return np.clip(s, 0, 10)


# ---- the sea

WAVES = [(5.6, 0.62, 0.55, 3, 0.0), (4.4, 0.40, -0.35, 3, 1.9), (7.5, 0.34, 1.05, 2, 4.0), (2.9, 0.14, 0.15, 4, 0.7)]     # length and height in metres, heading (0: straight toward us, + to the right), beats a loop, phase


def sea_at(x, z, p):
    """The height of the sea in metres over the ground at (x, z), and how near it is to the top of a crest, 0..1. Whole numbers of beats a loop, so it closes."""
    y, top, all_ = 0.0, 0.0, 0.0
    wander = 2.4 * vn(x / 6.0, z / 7.0, 1.0, 51)
    for length, high, head, beats, phase in WAVES:
        a = 2 * np.pi * ((x * np.sin(head) - z * np.cos(head)) / length - beats * p / BEATS) + phase + wander
        c = 0.5 + 0.5 * np.cos(a + 0.45 * np.sin(a))                     # steeper in front than behind
        y = y + high * (c ** 2.0 - 0.36)
        top, all_ = top + high * c ** 1.5, all_ + high
    return y, top / all_


def sea(art, p, w):
    """The waves through the picture's own camera, far to near, each hiding what lies behind it. Returns Tones; w: how far the rift is open."""
    P = PLAN[art]
    h, eye, focal = P['horizon'], P['eye'], P['focal']
    cx = P['rift'][0]
    T = Tones()
    T.put(YY >= h, 'de_tide', 5.6)
    xs = np.arange(N) + 0.5
    far, high, gx = np.full((N, N), 300.0), np.zeros((N, N)), np.zeros((N, N))
    z = 300.0
    while z > 5.0:
        x = (xs - 32.0) * z / focal
        y, top = sea_at(x, z, p)
        front = y - sea_at(x, z - 0.35, p)[0]                            # over 0: the front of a wave, toward us
        left = sea_at(x + 0.35, z, p)[0] - y                             # over 0: it faces the rift, at the left
        near = np.clip((42.0 - z) / 30.0, 0, 1)                          # far waves flatten into tone
        r = h + focal * (eye - y * (0.3 + 0.7 * near)) / z
        d = np.maximum(r - h, 0)
        front, left = np.clip(front / 0.22, -1, 1), np.clip(left / 0.22, -1, 1)
        patch = vn(x / 7.0, z / 5.0, 1.0, 55) - 0.5
        rough = 0.35 + 0.65 * near
        s = 4.7 + rough * (-1.5 * front + 0.7 * left + 2.6 * (top - 0.45)) + 0.6 * patch - 0.3 * near + 1.0 * np.clip((z - 40) / 100.0, 0, 1)
        r0 = np.maximum(np.round(r).astype(int), h)
        below = YY >= r0[None, :]
        T.step = np.where(below, np.clip(s, 0.8, 8)[None, :], T.step)
        for m, v in ((far, z), (high, top), (gx, x)):
            m[below] = np.broadcast_to(v, (N, N))[below]
        z *= 0.988
    # crests: where a wave stands in front of the water behind it. Each has a pale lip; the highest are broken, white along the lip with a few streaks running down the front
    ridge = (YY > h + 2) & (shifted_z(far) - far > 0.6 + 0.09 * far)
    near = np.clip((42.0 - far) / 30.0, 0, 1)
    along = vn(gx / 0.8, far / 2.0, 1.0, 57)
    T.step = np.where(ridge, np.clip(T.step + 1.3, 0, 8.5), T.step)
    # light from the rift: a path from under it round to the foot of the track. Its bars keep their places and only their brightness moves
    d = np.maximum(YY - h, 0)
    mid = cx + 1 + 1.5 * np.sin(YY * 2.1) + P['bend'] * d ** 2
    end = P['track'][1][1] - h + 2.0
    q = np.clip(1.2 - np.abs(XX - mid) / ((3.2 if art else 4.4) + 0.36 * d + 3.0 * w), 0, 1) * (1 - ease((d - end + 1) / 3.0)) * (0.34 + 0.66 * w) * (YY >= h)
    bar = vn(XX / (2.0 + 0.10 * d if art else 1.7), YY * 1.0, 1.0, 59 if art else 60)
    lit = q * (0.30 + 1.05 * bar) > 0.42
    lit &= shifted(lit, 1, 0) | shifted(lit, -1, 0)
    T.put(lit, 'de_tide_sky', 5.6 + 4.2 * np.clip(1.5 * (q * (0.30 + 1.05 * bar) - 0.30) + 0.25 * (high - 0.45), 0, 0.95))
    broken = ridge & ~lit & (high > (0.57 if art else 0.59) + 0.14 * (1 - near)) & (along > 0.40 + 0.15 * (1 - near))
    T.put(broken, 'de_foam', 3.4 + 2.6 * near)
    fall = shifted(broken, 0, 1) & ~ridge & (vn(gx / 0.45, far / 3.0, 1.0, 58) > 0.48) & (near > 0.25)
    T.put(fall & ~lit, 'de_foam', 1.8 + 1.2 * near)
    return T


def shifted_z(m):
    """A map moved down by one row: what lies just above each pixel."""
    return np.vstack([m[:1], m[:-1]])


# ---- the mound

def mound(T, art, w, p):
    P = PLAN[art]
    top, foot = line_at(P['top'], XX), line_at(P['foot'], XX)
    foot = foot + 0.9 * (vn(XX / 3.0, 0 * XX, 1.0, 61) - 0.5)
    a, b = P['top'][0][0], P['top'][-1][0]
    on = (YY >= np.round(top)) & (YY <= np.round(foot)) & (XX >= a) & (XX <= b)
    west = np.clip(1 - (XX - a) / 30.0, 0, 1)
    down = np.clip((YY - top) / np.maximum(foot - top, 1), 0, 1)
    g = vn((XX + 1.5 * YY) / 5.0, YY / 1.6, 1.0, 63) - 0.5
    tuft = vn(XX / 1.7, YY * 1.0, 1.0, 64) - 0.5
    s = 4.1 + 0.5 * west - 0.9 * down + 1.7 * g + 0.8 * tuft + (0.5 + 1.0 * w) * west * (1 - 0.5 * down)
    T.put(on, 'de_meadow', whole(s, 2))
    # the track from the door down to the water, trodden pale; the rift's light runs up it
    door, end = P['track']
    k = np.clip((YY - door[1]) / (end[1] - door[1]), 0, 1)
    mid = door[0] + (end[0] - door[0]) * ease(k)
    way = on & (YY >= door[1]) & (np.abs(XX + 0.5 - mid) < 0.8 + 0.5 * k + 0.6 * tuft)
    T.put(way, 'de_sand', whole(3.0 + 1.6 * g + 2.0 * w, 2))
    # the edge: a line of straw left by the last wave, wet grass, then the water running up and back, white where it breaks on the side toward the wind
    edge = np.round(foot)
    run = 0.5 + 0.5 * np.sin(2 * np.pi * (4.0 * p / BEATS - XX / 13.0) + 2.5 * vn(XX / 7.0, 0 * XX, 1.0, 66))
    T.put(on & (YY == edge - 2) & (tuft > -0.15), 'de_meadow', whole(5.4 + g, 2))
    T.put(on & (YY == edge - 1), 'de_meadow', 3.0)
    wet = on & (YY >= edge) | on & (YY == edge - 1) & (run > 0.72)
    T.put(wet, 'de_tide', whole(4.6 + 1.0 * run, 4))
    lace = vn(XX / 2.3, 0 * XX + 7 * (run > 0.5), 1.0, 67)
    white = (np.where(run > 0.72, edge - 1, edge) == YY) & (XX >= a) & (XX <= b) & (lace + 0.40 * west + 0.2 * run > 0.70)
    T.put(white, 'de_foam', whole(3.8 + 0.8 * run + 1.2 * west, 4))
    return on


# ---- the farm

HOUSE = {
    # end: the white end gable's columns and the column of its apex; wall: the last column of the long wall; ridge, eave, foot: rows; ridge_to, eave_to: where ridge and eave end; bay: the gable over the door,
    # its columns and its apex's row; door: columns and top row; panes: (column, top row, width, height); chimney: column, top row; barn: first and last column, ridge, eave, door's first column
    True: dict(end=(22, 29, 26), wall=49, ridge=18, eave=26, foot=32, ridge_to=45, eave_to=51, bay=(37, 43, 21), door=(39, 41, 26), panes=[(31, 29, 2, 2), (34, 29, 2, 2), (45, 29, 2, 2), (48, 29, 1, 2), (26, 29, 2, 2), (40, 23, 1, 2)],
               lamp=(43, 27), chimney=(46, 14), barn=(52, 58, 23, 28, 54), trees=[('tall', 8, 36), ('small', 15, 32)]),
    False: dict(end=(23, 28, 26), wall=44, ridge=31, eave=37, foot=42, ridge_to=41, eave_to=46, bay=(34, 38, 32), door=(35, 37, 36), panes=[(30, 39, 2, 2), (40, 39, 2, 2), (43, 39, 1, 2), (25, 39, 2, 2)],
                lamp=(38, 37), chimney=(39, 29), barn=(47, 53, 35, 39, 49), trees=[('tall', 7, 46), ('low', 16, 42)]),
}
TREE = {
    'tall': ['.....tt.tt.',
             '...tTtTtt.t',
             '.ttTtTtT...',
             '..tTt.tTtt.',
             '...ttTb.t..',
             '....tb.t...',
             '....bt.....',
             '....b......',
             '...bb......',
             '...b.......',
             '...b.......',
             '..bb.......',
             '..b........',
             '.bb........'],
    'small': ['...tt.tt',
              '.ttTtt..',
              '..tTtTtt',
              '...tb.t.',
              '...b....',
              '...b....',
              '..bb....',
              '..b.....'],
    'low': ['..tt.tt',
            '.tTtTt.',
            '..tbt.t',
            '..b....',
            '..b....',
            '.bb....'],
}
TREE_INK = dict(t=('de_twig', 2.6), T=('de_twig', 1.6), b=('de_bark', 1.6))


def farm(T, art, w):
    """The long low farmhouse seen from its front with its white end gable to the west, and the barn behind its other end. w: how far the rift is open; its light reaches the end gable."""
    H = HOUSE[art]
    ft, ev, rd = H['foot'], H['eave'], H['ridge']
    grain = vn(XX / 1.3, YY / 5.0, 1.0, 71) - 0.5
    # the barn: tarred boards under dull red tiles, its door open on a lit threshing floor
    a, b, r0, e0, dx = H['barn']
    T.put(box(a, e0, b, ft), 'de_timber', whole(2.6 + 0.7 * grain, 2))
    for y in range(r0, e0 + 1):
        k = (y - r0) / (e0 - r0)
        T.put(box(a - 1, y, round(b - 2 + 3 * k), y), 'de_tile', 2.6 + (0.5 if (y - r0) % 2 else 0))
    T.put(box(a - 1, e0, b + 1, e0), 'de_tile', 1.4)
    T.put(box(dx, ft - 3, dx + 2, ft), 'de_lamp', 3.4)
    T.put(box(dx + 1, ft - 2, dx + 2, ft), 'de_lamp', 4.2)
    # the long wall: brick
    g0, g1, ga = H['end']
    T.put(box(g1 + 1, ev, H['wall'], ft), 'de_brick', whole(3.5 + 0.9 * (vn(XX / 2.2, YY * 1.0, 1.0, 72) - 0.5), 2))
    T.put(box(g1 + 1, ev + 1, H['wall'], ev + 1), 'de_brick', 2.2)
    # the thatch: deep, straight, a dark cap along the ridge and a thick eave
    for y in range(rd, ev + 1):
        k = (y - rd) / (ev - rd)
        x0, x1 = round(ga + (g1 + 1 - ga) * k), round(H['ridge_to'] + (H['eave_to'] - H['ridge_to']) * k)
        T.put(box(x0, y, x1, y), 'de_thatch', whole(4.3 - 0.9 * k + 1.0 * grain + 0.4 * (y == rd + 1), 2))
        T.put(box(x1 - 1, y, x1, y), 'de_thatch', 2.6)
    T.put(box(ga, rd, H['ridge_to'], rd), 'de_thatch', 2.4)
    T.put(box(g1 + 1, ev, H['eave_to'], ev), 'de_thatch', 1.8)
    # the end gable, white, toward the light
    for y in range(rd + 1, ft + 1):
        k = min(1.0, (y - rd) / (ev - rd))
        x0, x1 = round(ga - (ga - g0) * k), round(ga + (g1 - ga) * k)
        T.put(box(x0, y, x1, y), 'de_plaster', 5.4 + 1.6 * w)
        if y <= ev:
            T.dot(x0 - 1, y, 'de_thatch', 4.6 + 1.6 * w)
            T.dot(x1, y, 'de_thatch', 2.6)
    T.put(box(g0, ft, g1, ft), 'de_plaster', 3.6)
    # the white gable over the door
    b0, b1, by = H['bay']
    bc = (b0 + b1) // 2
    for y in range(by, ft + 1):
        q = min(b1 - bc, round((y - by) * (b1 - bc) / (ev - 2 - by)))
        T.put(box(bc - q, y, bc + q, y), 'de_plaster', 4.4)
        if y < ev - 1:
            T.dot(bc - q - 1, y, 'de_thatch', 5.4)
            T.dot(bc + q + 1, y, 'de_thatch', 2.2)
    T.dot(bc, by - 1, 'de_thatch', 5.0)
    # lamps and windows
    for x, y, pw, ph in H['panes']:
        T.put(box(x, y, x + pw - 1, y + ph - 1), 'de_lamp', 6.0)
        T.put(box(x, y + ph - 1, x + pw - 1, y + ph - 1), 'de_lamp', 5.0)
    d0, d1, dy = H['door']
    T.put(box(d0, dy, d1, ft), 'de_lamp', 5.4)
    T.put(box(d0, dy, d0, ft), 'de_timber', 2.6)
    T.put(box(d0, ft, d1, ft), 'de_lamp', 3.6)
    lx, ly = H['lamp']
    T.lift(T.isa('de_brick', 'de_meadow') & (np.hypot(XX - lx, YY - ly) < 2.6), 1.0)
    T.dot(lx, ly, 'de_lamp', 8.8)
    cx, cy = H['chimney']
    T.put(box(cx, cy, cx + 1, rd), 'de_brick', 3.4)
    T.put(box(cx, cy, cx, rd), 'de_brick', 4.4)
    for kind, x, y in H['trees']:
        T.sprite(TREE[kind], x, y, TREE_INK)


def smoke(im, art, p):
    """Smoke from the chimney, laid flat by the wind: one unbroken ribbon, widening and thinning to the right, its billows sliding whole periods."""
    cx, cy = HOUSE[art]['chimney']
    u = XX - cx
    long = 20.0 if art else 22.0
    line = cy - 1.2 - (2.6 * (1 - np.exp(-u / 6.0)) if art else -0.5) + 0.7 * np.sin((u - 2 * p) * 2 * np.pi / 16.0) * np.clip(u / 8.0, 0, 1) * (1 if art else 0.5)
    half = 0.7 + (0.11 if art else 0.05) * u
    d = np.abs(YY - line) / half
    n = pvn((u - p) / 4.0, YY / 2.0, 6, 75)
    k = np.clip(1.4 - d, 0, 1) * np.clip(1 - u / long, 0, 1) * (0.6 + 0.8 * n) * (u >= 0) * (YY >= (0 if art else 28))
    k = np.round(np.clip(k, 0, 0.8) * 8)[..., None] / 8
    return im * (1 - k) + colours('de_smoke', np.full((N, N), 4.6)) * k


# ---- who lives there

PERSON = {
    'rest': ['..hhh',
             'v.nsh',
             '..cc.',
             'maRRr',
             '..RRr',
             '..dDd'],
    'half': ['..hhh',
             '..nsh',
             'm.cc.',
             '.aRRr',
             '..RRr',
             '..dDd'],
    'lift': ['m.hhh',
             'a.nsh',
             '.acc.',
             '..RRr',
             '..RRr',
             '..dDd'],
}
PERSON_INK = dict(D=('de_denim', 0.6), h=('de_hair', 1.0), s=('de_skin', 6.0), n=('de_skin', 7.0), c=('de_cloth_teal', 5.4), R=('de_cloth_red', 5.0), r=('de_cloth_red', 3.4), a=('de_cloth_red', 6.4), m=('de_foam', 7.6),
                  d=('de_denim', 2.4), v=('de_smoke', 5.0))
DOG = {
    'stand': ['.kk..k',
              'wwkkk.',
              '.wkkk.',
              '.w..k.'],
    'bark': ['wkk...',
             '.tk..k',
             '.wkkk.',
             '.w..k.'],
}
DOG_INK = dict(k=('de_goose', 1.0), n=('de_goose', 0.0), w=('de_foam', 6.4), t=('de_cloth_red', 3.6))
SHEEP = {
    'graze': ['..www.',
              '.wwwwg',
              'kwwwgg',
              'k.l.l.'],
    'look': ['kkwww.',
             'kwwwwg',
             '.wwwgg',
             '..l.l.'],
}
SHEEP_INK = dict(w=('de_plaster', 6.4), g=('de_smoke', 5.0), k=('de_goose', 1.4), l=('de_goose', 2.0))
FOLK = {
    True: dict(person=(38, 38), dog=(28, 40), sheep=[('look', 47, 39, False), ('graze', 54, 38, True)], fold=[(45, 34), (61, 34)]),
    False: dict(person=(35, 48), dog=(25, 48), sheep=[('look', 42, 48, False), ('graze', 50, 47, True)], fold=[(42, 44), (58, 44)]),
}


def folk(T, art, p):
    F = FOLK[art]
    (a, r), (b, _) = F['fold']
    T.put(box(a, r, b, r), 'de_bark', 5.6)
    for x in range(a, b + 1, 4):
        T.put(box(x, r, x, r + 2), 'de_bark', 4.6)
    for kind, x, y, flip in F['sheep']:
        T.sprite(SHEEP[kind], x, y, SHEEP_INK, flip)
    T.sprite(PERSON['lift' if p == 23 or p < 5 else 'half' if p in (22, 5) else 'rest'], *F['person'], PERSON_INK)
    T.sprite(DOG['bark' if p in (20, 21, 23, 0, 2, 3) else 'stand'], *F['dog'], DOG_INK)


def posts(T, art, p):
    """The tops of a fence out in the drowned meadow, of unequal height, smaller toward the mound."""
    for i, (x, y, tall) in enumerate(PLAN[art]['posts']):
        T.put(box(x - 3, y - tall + 1, x + 4, y + 1) & T.isa('de_foam'), 'de_tide', 5.0)      # no white bar across a post
        T.put(box(x, y - tall + 1, x + (i < 2), y), 'de_bark', 2.6)
        T.put(box(x, y - tall + 1, x, y - 1), 'de_bark', 5.0)
        T.dot(x, y - tall + 1, 'de_bark', 6.6)
        T.put(box(x, y, x + (i < 2), y), 'de_bark', 0.8)


# ---- the geese

# a brent goose flying to the right: the neck stretched out, one white pixel in the middle of it, a small head a row higher, a slate back, the belly paler toward the back, a white wedge under the dark tail tip;
# long bent wings with a pale leading edge
GOOSE = {
    'up': ['W.............',
           '.WW...........',
           '..WWL.........',
           '...WWL........',
           '....WWL....hhk',
           '...BWWLBhhch..',
           'ttsBBBBBB.....',
           '..sspggG......'],
    'mid': ['WWWLL.........',
            '..WWWWLL...hhk',
            '...BWWWLhhch..',
            'ttsBBBBBB.....',
            '..sspggG......'],
    'down': ['...........hhk',
             '...BBBBLhhch..',
             'ttsBBWWLB.....',
             '..sspWWLG.....',
             '.....WWL......',
             '....WWL.......',
             '....WW........',
             '....W.........'],
}
NECK = {'up': 5, 'mid': 2, 'down': 1}             # the row of the sprite that lies on the bird's path, so that the body stays put as the wings beat
GOOSE_INK = dict(h=('de_goose', 0.2), k=('de_goose', 1.4), c=('de_foam', 8.0), B=('de_goose', 3.4), g=('de_goose', 5.0), G=('de_goose', 4.2), p=('de_goose', 6.4), s=('de_foam', 4.8), t=('de_goose', 0.6), W=('de_goose', 2.0),
                 L=('de_goose', 6.6))
BEAT = ('up', 'mid', 'down')
# path: (column of the tail, row of the neck), one path for all; of: how far each goose flies behind the first, where in its wingbeat it is, and how many rows it flies off the path; lead: the first one's column at pose 0
FLOCK = {True: dict(path=[(12, 71), (24, 62), (60, 48), (66, 46)], of=[(0, 1, 0), (13, 0, 0), (25, 2, 1), (39, 0, 0), (52, 1, 1)], lead=49),
         False: dict(path=[(10, 71), (20, 63), (60, 54), (66, 53)], of=[(0, 1, 0), (16, 0, 0), (32, 2, 0), (49, 0, 0)], lead=49)}
FAST = 5


def geese(T, art, p):
    """The skein, near us and low, five pixels a pose: up from behind the nearest wave at the lower left, one after another along one path, and away past the end of the mound."""
    G = FLOCK[art]
    q = p if p < BEATS // 2 else p - BEATS
    for back, phase, dy in G['of']:
        x = G['lead'] + FAST * q - back
        if -14 < x < N:
            kind = BEAT[(p + phase) % 3]
            rows = GOOSE[kind]
            T.sprite(rows, x, round(line_at(G['path'], x)) + dy - NECK[kind] + len(rows) - 1, GOOSE_INK)


def far_geese(T, art, p):
    """The same line, small, once it has come round behind the mound: out from behind the trees and away to the left over the horizon."""
    h = PLAN[art]['horizon']
    for i in range(5 if art else 4):
        x = 22 - 5 * (p - 11) + 3 * i
        if 10 <= p < 20 and -3 < x < 20:
            y = h - 6 - (i * 5) % 3
            T.dot(x, y, 'de_goose', 0.6)
            T.dot(x + 1, y, 'de_goose', 0.8)
            T.dot(x + 1, y - 1 if (p + i) % 2 else y + 1, 'de_goose', 1.6)


def scene(p, art):
    """Everything but the near geese, at pose p."""
    P = PLAN[art]
    w = opening(p)
    im = np.zeros((N, N, 3))
    S = Tones()
    S.put(YY < P['horizon'], 'de_tide_sky', sky(art, w))
    far_geese(S, art, p)
    S.lay(im)
    T = sea(art, p, w)
    birds = Tones()
    geese(birds, art, p)
    near = birds.step >= 0
    for _ in range(2):
        near = near | shifted(near, 1, 0) | shifted(near, -1, 0) | shifted(near, 0, 1) | shifted(near, 0, -1)
    T.put(near & T.isa('de_foam'), 'de_tide', 4.6)      # no white crest right behind a bird
    mound(T, art, w, p)
    farm(T, art, w)
    folk(T, art, p)
    posts(T, art, p)
    T.lay(im)
    return smoke(im, art, p)


_CACHE = {}


def film(art):
    """The 48 frames. Every pixel steps at most every second frame: the geese, and the water in the band they fly through, on the even frames, everything else on the odd ones, so that never everything
    moves at once."""
    if art not in _CACHE:
        poses = [scene(p, art) for p in range(BEATS)]
        on_path = line_at(FLOCK[art]['path'], XX - 6)
        band = (YY >= on_path - 8) & (YY <= on_path + 10) & (YY >= PLAN[art]['horizon'] + 6)
        out = []
        for k in range(FRAMES):
            p = k // 2
            im = np.where(band[..., None], poses[p], poses[(k + 1) // 2 % BEATS])
            T = Tones()
            geese(T, art, p)
            T.lay(im)
            out.append(np.clip(im, 0, 255).round())
        _CACHE[art] = np.stack(out)
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tide')


if __name__ == '__main__':
    skies = {'storm dusk': [(y, pk.shade('de_tide_sky', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    assert min(pk.contrast(rgb(t), rgb(pk.shade('de_tide_sky', i / 10))) for t in TEXT for i in range(0, 36)) >= 4.55
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
