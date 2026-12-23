"""ice-house-perch: two friends round a glowing green hole in a small hut on a frozen prairie lake, and a perch much smaller than the tale; North Dakota, for January 2028, on a 64x64 LED panel.

The picture. A tiny room of dark upright boards with ice for a floor. A small iron stove glows at the left, its pipe going up and out through the roof; snow falls past a small pale window. A woman in dungarees sits facing us on an upturned pail, her friend sideways on another, and in the ice between them a ragged hole glows green with the daylight that comes through the lake's ice. On the wall hang a spare rod, a thermos, a mug, an alarm and an open vent.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She holds her hands wide apart: so big. He holds what came up: a perch, fat and striped, no longer than a hand. She looks at it and her hands come together, smaller and smaller, until they fit it, and he laughs. He lets it down into the water, it dives with a flick of its tail, and he drops the line in again. She thinks, and her hands begin to go apart, further and further, while he nods with a straight face.
Behind the tale the bobber dips and goes under and the rod slides over the ice to the hole. Both dive for it, he takes the line, she lifts the rod, and up comes a perch.

How the loop closes. The perch that comes up at the end is the one in his hands at the start, and her hands are on their way apart when it does, so the last pose runs into the first. Rod and bobber are back on the ice by then.

The face. The same room and people, twelve rows lower and with shorter shins, so that every head stays under row 28; window and vent stand at the right edge, the stove's pipe at the left. Clock and date stand on plain boards with the light text pair, and nothing changes at x 10-54 above row 28. The bobber that lies on the ice while the fish is out is left off there for want of room.

Sizes. About 33 px to the metre at the people, whose heads are drawn large (12 rows with the hat). The perch is 13 px, the hole about 20 by 8, seen at a slant.

Where it departs from fact. At this scale the perch is about 0.35 m long and the hole 0.6 m wide; real ones are 0.15-0.3 m and mostly 0.2-0.25 m, and both are larger here so that they can be seen. A heated hut needs a vent low down as well as the one under the roof. A perch is put back only from shallow water, with wet bare hands and quickly: it is out for about four seconds.

New here: `stove` (small, on a board), `hole` (ragged lip, the lit wall of the ice, moving water), `firelight`, `greenlight` (green on the ice, on lower edges and chins only), `bucket`, `sleeve`, `head` (one face from the front and turned, one from the side, six looks), `teller`, `friend`, `perch` (level, rising and diving), `rod`, `tackle` (line, bobber, drops).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ice-house-perch'
FRAMES, SPEED = 48, 200
META = {"title": "Inside the Ice House", "category": "creative",
        "description": "A snug hut on a frozen prairie lake in North Dakota: one friend tells of the huge fish that got away, and up comes a small, fat, striped perch. "
                       "#northdakota #icefishing #pixelart"}
# the text pair for dark walls: clock, date
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- from the opener of the series
    'nd_drift': pk.make_ramp(['#4A5C90', '#7288B4', '#A2B4D0', '#CED6E0', '#F0EAE0', '#FFF9EA']),
    'nd_greenhole': pk.make_ramp(['#062420', '#0E4A3C', '#1E7A58', '#4CB07C', '#A0DCA8', '#ECFCDC']),
    'nd_griddle': pk.make_ramp(['#14141E', '#282A36', '#424652', '#666C76', '#9A9EA2', '#D8D6CE']),
    'nd_paleday': pk.make_ramp(['#4E6E9C', '#6F90B8', '#98B2CE', '#C0CEDA', '#E2E2DC', '#FAF0DC']),
    'nd_perch': pk.make_ramp(['#1E2418', '#46501E', '#7C8426', '#B8B040', '#E6D884', '#FCF6D0']),
    'nd_plank': pk.make_ramp(['#24182A', '#4C3030', '#7E5238', '#B07E4E', '#DCB07C', '#F8E2B8']),
    'nd_stove': pk.make_ramp(['#1C1420', '#5A1E22', '#B23C20', '#EC7A2C', '#FCC058', '#FFF2C0']),
    # ---- from France's opener (fr_*), colours unchanged
    'nd_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'nd_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nd_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'nd_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nd_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nd_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nd_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'nd_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'nd_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'nd_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'nd_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nd_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'nd_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'nd_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'nd_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'nd_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    # ---- from New Hampshire's store (nh_*), colours unchanged
    'nd_castiron': pk.make_ramp(['#0B0A16', '#1A1826', '#2C2A36', '#4E464C', '#8C7468', '#D8BC98']),
})
# drawn in quarter steps
FINE = ('nd_drift', 'nd_greenhole', 'nd_ice', 'nd_paleday', 'nd_snow', 'nd_snowshade',)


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


# ---- heads, 11 columns, drawn looking right. s skin, l lit, n nose, m mouth, c its corner, e eye, d a lid; h hair; w W the hat, b its band; x, put in for a mouth, the open mouth
TELLER = {
    'front': ['...WwwwW...',
              '..WwwwwwW..',
              '..wwwwwww..',
              '.bbbbbbbbb.',
              '.hsssssssh.',
              '.hsssssssh.',
              '.sseslsess.',
              '.sssslssss.',
              '.sssssssss.',
              '.sssssssss.',
              '..sssssss..',
              '...sssss...'],
    'turn': ['...WwwwW...',
             '..WwwwwwW..',
             '..wwwwwww..',
             '.bbbbbbbbb.',
             '.hhssssssh.',
             '.hhsssssss.',
             '.hsseslses.',
             '.sssssslss.',
             '.sssssssss.',
             '.sssssssss.',
             '..sssssss..',
             '...sssss...'],
}
FRIEND = ['...wwww....',
          '..WwwwwW...',
          '.Wwwwwwww..',
          '.bbbbbbbb..',
          '.hhhsssss..',
          '.hhhssssss.',
          '.hhsccsses.',
          '..hsscsssnn',
          '..ssssssss.',
          '..ssssssss.',
          '...sssssss.',
          '....sssss..']
# the perch, nose to the left, 13 columns: k the dark back and bars, g gold, y its light, w belly, o fins, d D the spiny fin, e the eye
PERCH = ['.....d.d.....',
         '...dDdDdDd...',
         '..kkkkkkkkk..',
         '.kggkggkggk..',
         'kgegkggkggktt',
         'gyyykyykyykt.',
         '.wwwwywwyww..',
         '...oowwwoo...',
         '....o...o....']
# the same fish on its way up through the hole, nose up
RISING = ['...kk..',
          '..kggy.',
          '.kgeyyw',
          'dkggyyw',
          'Dkkkkyw',
          'dgggyyo',
          'Dkkkkwo',
          'dgggyyw',
          'dkkkkwo',
          '.kggyw.',
          '..kkw..',
          '.tktt..',
          'tt..tt.']
# its tail as it dives
DIVING = ['tt..tt',
          '.tttt.',
          '..kk..',
          '.kggk.',
          '.kkkk.']

# ---- the plan of each version. B: the row the heads begin on; t, s: rows added to the bodies and to the shins; wall: the last row of the wall; hole: its middle and half axes
PLAN = {True: dict(B=16, t=2, s=2, wall=45, hole=(36, 57.6, 10.0, 4.0), rod=60), False: dict(B=28, t=0, s=-3, wall=52, hole=(38, 61.4, 8.8, 2.7), rod=62)}
CX = 24                               # the teller's middle column

# ---- the story, pose by pose (32 poses). Of the teller: how far her hands stand apart (or what else they do), her look and mouth
TELL = [(14, 'glad'), (14, 'glad'), (10, 'down'), (7, 'down'), ('fit', 'down'), ('fit', 'shy'), ('fit', 'glad'), ('lap', 'glad'), ('lap', 'glad'), ('lap', 'down'), ('lap', 'down'),
        ('lap', 'down'), ('lap', 'calm'), (5, 'say'), (8, 'say'), (11, 'say'), (14, 'glad'), (15, 'glad'), (15, 'glad'), (15, 'glad'), (15, 'glad'), (11, 'gape'), ('lap', 'gape'), ('lap', 'gape'),
        ('grab', 'gape'), ('grab', 'gape'), ('grab', 'gape'), ('rod', 'gape'), ('rod', 'gape'), ('rod', 'gape'), ('rod', 'down'), (11, 'glad')]
# Of the listener: what his hands do, and his look
FRIEND_AT = [('hold', 'down'), ('hold', 'down'), ('hold', 'down'), ('hold', 'calm'), ('hold', 'calm'), ('hold', 'laugh'), ('hold', 'laugh'), ('hold', 'laugh'), ('lower', 'down'), ('dip', 'down'), ('free', 'down'),
             ('lift', 'down'), ('drop', 'down'), ('knee', 'calm'), ('knee', 'calm'), ('knee', 'nod'), ('knee', 'nod'), ('knee', 'calm'), ('back', 'nod'), ('back', 'nod'), ('knee', 'gape'), ('knee', 'gape'), ('knee', 'gape'),
             ('knee', 'gape'), ('knee', 'gape'), ('lift', 'gape'), ('line', 'gape'), ('line', 'gape'), ('line', 'gape'), ('take', 'gape'), ('mid', 'down'), ('mid', 'down')]
FISH = {28: 'nose', 29: 'nose', 30: 'mid', 31: 'mid', 8: 'lower', 9: 'low', 10: 'dive', **{p: 'hold' for p in range(8)}}
IN_WATER = range(12, 20)                           # the poses in which the bobber floats; at the last it dips
SLIDE = {20: 1, 21: 4, 22: 7, 23: 9, 24: 8, 25: 8, 26: 8}   # how far the rod has slid
BEND = {21: 2, 22: 4, 23: 7, 24: 9, 25: 11, 26: 9, 27: 7, 28: 3}  # how far she bends down after it
assert len(TELL) == len(FRIEND_AT) == BEATS, (len(TELL), len(FRIEND_AT))

# how far he leans forward and down for each of these
LEAN = {'dip': 3, 'lower': 1, 'lift': 2, 'free': 2, 'line': 3, 'take': 2, 'drop': 2, 'back': -1}
DOWN = {'dip': 3, 'lower': 1, 'lift': 1, 'free': 2, 'line': 3, 'take': 2, 'drop': 1}


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def room(T, art):
    """Upright boards, a low ceiling, and ice for a floor, a little snow blown in along the foot of the wall."""
    w = PLAN[art]['wall']
    k = np.floor((XX + 3) / 8)
    T.put(YY >= 0, 'nd_plank', whole(2.1 + 0.8 * (_hash(k, 0 * k, 4) - 0.5) - 0.9 * ((XX + 3) % 8 == 0), 4))
    T.put(YY <= 1, 'nd_plank', whole(3.6 - 1.4 * (YY == 1), 2))
    T.put(YY == 2, 'nd_plank', 1.2)
    T.put(YY > w, 'nd_snowshade', whole(1.1 + 0.03 * (YY - w) + 0.8 * (vn(XX / 9.0, YY / 2.6, 1.0, 5) - 0.5), 4))
    drift = w + 0.6 - 1.7 * vn(XX / 7.0, 0 * XX, 1.0, 8)
    T.put((YY > drift) & (YY <= w + 1), 'nd_snowshade', 3.0)
    T.put((YY == w + 2) & (vn(XX / 7.0, 0 * XX, 1.0, 8) > 0.35), 'nd_snowshade', 0.8)


FLAKES = {True: [(1, 1, 1), (4, 6, 1), (6, 3, 1), (9, 8, 1), (11, 0, 1), (3, 9, 1)], False: [(1, 2, 1), (3, 10, 1), (6, 6, 1), (4, 14, 1)]}


def window(T, art, p):
    """One small pane without bars: a white sky, the flat snow of the lake, falling flakes and frost in two corners."""
    x0, y0, x1, y1 = (32, 4, 44, 12) if art else (57, 6, 66, 19)
    T.put(box(x0 - 2, y0 - 2, x1 + 2, y1 + 2), 'nd_plank', 5.0)
    T.put(box(x0 - 2, y0 - 2, x1 + 2, y0 - 2), 'nd_plank', 6.0)
    T.put(box(x0 - 1, y0 - 1, x1 + 1, y0 - 1) | box(x0 - 1, y0, x0 - 1, y1), 'nd_plank', 3.0)
    on = box(x0, y0, x1, y1)
    T.put(on, 'nd_paleday', whole(3.0 + 2.1 * (YY - y0) / (y1 - y0), 4))
    T.put(on & (YY > y1 - (3 if art else 4)), 'nd_drift', whole(5.8 + 0.3 * (YY - y1 + 3), 4))
    high = y1 - y0 + 1
    for x, y, laps in FLAKES[art]:
        r = int((y + p * laps * high / BEATS) % high)
        T.dot(x0 + x + round(0.7 * np.sin(2 * np.pi * (p / BEATS + y / 7.0))), y0 + r, 'nd_snow', 8.6)
    c = np.minimum(np.abs(XX - x0) + np.abs(YY - y1), np.abs(XX - x1) + np.abs(YY - y0) + 1)
    T.put(on & (c <= 2), 'nd_drift', 7.6)
    T.put(box(x0 - 3, y1 + 2, x1 + 3, y1 + 2), 'nd_plank', 6.0)
    T.put(box(x0 - 2, y1 + 3, x1 + 2, y1 + 3), 'nd_plank', 1.4)
    T.put(box(x0, y1 + 1, x1, y1 + 1), 'nd_drift', 5.6)


def things(T, art):
    """On the wall: a spare rod on two pegs, a shelf with a thermos and a mug, an alarm, and the open vent under the roof."""
    if art:
        T.put(box(10, 9, 16, 9), 'nd_wool', 4.4)
        T.put(box(17, 9, 26, 9), 'nd_griddle', 6.4)
        T.put(box(14, 10, 15, 11), 'nd_cloth_teal', 4.6)
        T.put(box(52, 11, 63, 11), 'nd_plank', 5.0)
        T.put(box(52, 12, 63, 12), 'nd_plank', 1.0)
        T.put(box(54, 5, 56, 10), 'nd_cloth_teal', np.where(XX == 54, 5.4, 3.8))
        T.put(box(54, 4, 56, 5), 'nd_griddle', 6.4)
        T.put(box(48, 6, 50, 7), 'nd_wool', 6.0)                                      # the carbon monoxide alarm, its small green light on
        T.dot(49, 7, 'nd_greenhole', 7.0)
        T.put(box(59, 8, 61, 10), 'nd_paint_red', np.where(XX == 59, 5.4, 4.0))
    x, y = (20, 4) if art else (58, 24)
    T.put(box(x, y, x + 5, y + 3), 'nd_plank', 0.6)
    T.put(box(x, y + 1, x + 5, y + 1), 'nd_paleday', 3.0)


def stove(T, art, glow):
    """A small iron stove on a board, its pipe going up and out through the roof."""
    w = PLAN[art]['wall']
    T.put(box(0, w + 3, 9, w + 4), 'nd_plank', whole(3.2 - 1.4 * (YY == w + 4), 2))
    x = np.select([XX == 2, XX == 3, XX == 4], [2.4, 4.2, 2.6], 1.2)
    T.put(box(2, 0, 5, w - 10), 'nd_castiron', x)
    T.put(box(2, 14 if art else 24, 5, 14 if art else 24), 'nd_castiron', 0.6)
    body = box(0, w - 8, 7, w) & ~((XX == 7) & ((YY == w - 8) | (YY == w)))
    T.put(body, 'nd_castiron', whole(2.6 - 0.2 * np.abs(XX - 3), 2))
    T.put(box(0, w - 10, 8, w - 9), 'nd_castiron', np.where(YY == w - 10, 5.0, 1.6))
    T.put(box(0, w + 1, 1, w + 2) | box(6, w + 1, 7, w + 2), 'nd_castiron', 1.2)
    T.put(box(1, w - 6, 5, w - 2), 'nd_castiron', 3.8)
    T.put(box(2, w - 5, 4, w - 3), 'nd_stove', whole(np.select([YY == w - 5, YY == w - 4], [4.2, 5.8], 7.2) + glow - 0.8 * (XX == 4), 4))
    T.put(box(6, w - 4, 6, w - 3), 'nd_castiron', 7.0)


def hole(T, art, p):
    """The hole: a ragged lip of ice, the far side's thickness glowing, moving water, slush at the edge."""
    x, y, a, b = PLAN[art]['hole']
    rag = 0.36 * (vn(2.1 * np.cos(np.arctan2((YY - y) / b, (XX - x) / a)) + 9, 2.1 * np.sin(np.arctan2((YY - y) / b, (XX - x) / a)) + 9, 1.0, 5) - 0.5)
    d = np.hypot((XX - x) / a, (YY - y) / b) + rag
    chip = 2.2 * (vn(XX / 1.9, YY / 1.2, 1.0, 6) - 0.5)
    T.put(d < 1.24, 'nd_ice', whole(3.4 + chip + 1.4 * (YY < y), 2))                                        # the lip: broken ice and slush
    T.put(d < 1.10, 'nd_greenhole', whole(7.4 + chip, 2))
    inn = d < 0.98
    T.put(inn, 'nd_greenhole', whole(8.2 - 1.1 * (YY - y + b), 2))                     # the wall of the ice, seen at the far side
    low = inn & shifted(inn, 0, 1) & shifted(inn, 0, 2 if art else 1)
    wave = np.sin(XX / 2.6 + 2.4 * YY + 2 * np.pi * p / BEATS) + 0.8 * np.sin(XX / 4.3 - 1.7 * YY - 2 * np.pi * p / BEATS)
    T.put(low, 'nd_greenhole', whole(5.4 - 2.3 * np.hypot((XX - x + 1) / a, (YY - y) / b) + 1.2 * (wave > 0.9) - 0.9 * (wave < -0.9), 2))


def firelight(im, art, p):
    """The stove's light, stronger near it and in proportion to each pixel's own brightness; only the part below row 28 swells on the face."""
    w = PLAN[art]['wall']
    r = np.hypot((XX - 4) * 0.8, YY - w + 4)
    near = np.round(np.clip(1.1 - r / 46.0, 0, 1) * 10) / 10
    slow = 0.10 * np.round(4 * np.sin(2 * np.pi * p / BEATS)) / 4 * (1.0 if art else np.clip((YY - 29) / 8.0, 0, 1))
    k = near * (0.40 + slow) * (1 - 0.6 * im.max(2) / 255.0)
    return im * (1 + k[..., None] * np.array([1.2, 0.62, 0.12]))


def greenlight(im, art, on, chin, over):
    """The hole's light: on the ice round it, and on the lower edges of whoever sits over it."""
    x, y, a, b = PLAN[art]['hole']
    d = np.hypot((XX - x) / a, (YY - y) / (b * 1.25))
    g = np.clip(1 - (d - 1) / 1.1, 0, 1) * (YY > PLAN[art]['wall']) * ~over * 0.5
    edge = on & ~shifted(on, 0, -1)
    far = np.hypot(XX - x, YY - y)
    g = np.maximum(g, chin * 0.25)
    g = np.maximum(g, edge * 0.5 * np.clip(1.15 - far / 38.0, 0, 1) * (far > 4))
    g = (np.round(g * 10) / 10)[..., None]
    return im * (1 - g) + (0.35 * im + 0.65 * np.array([96, 196, 130.0])) * g


SKIN = {'teller': 3.4, 'friend': 7.4}


def ink(who):
    v = SKIN[who]
    out = dict(s=('nd_skin', v), l=('nd_skin', v + 0.8), n=('nd_skin', v + 0.9), m=('nd_skin', v - (1.7 if who == 'teller' else 2.4)), c=('nd_skin', v - 0.7), d=('nd_skin', v - 1.7), e=('nd_hair', 0.0), x=('nd_skin', 0.6))
    if who == 'teller':
        return dict(out, h=('nd_hair', 1.4), w=('nd_wool', 7.6), W=('nd_wool', 6.0), b=('nd_cloth_plum', 5.0))
    return dict(out, h=('nd_hair', 4.8), w=('nd_cloth_red', 4.2), W=('nd_cloth_red', 3.0), b=('nd_wool', 6.6))


def head(T, who, x, y, kind, look, left=False):
    """A head with its first row at y; the look moves the eyes and sets the mouth."""
    rows = [list(r) for r in (FRIEND if who == 'friend' else TELLER[kind])]
    eyes = [(i, j) for j, r in enumerate(rows) for i, c in enumerate(r) if c == 'e']
    j = eyes[0][1]
    if look in ('down', 'nod', 'shy'):
        for i, _ in eyes:
            rows[j][i] = 'd' if look == 'nod' else 'c'
            if look != 'nod':
                rows[j + 1][i] = 'e'
    if who == 'friend':
        if look in ('laugh', 'gape'):
            rows[j + 3][9] = rows[j + 3][8] = 'x'
            rows[j + 2][7 if look == 'laugh' else 8] = 'c'
        else:
            rows[j + 3][9] = 'm'
    else:
        m = 5 if kind == 'front' else 6
        for k in (m - 1, m, m + 1):
            rows[j + 3][k] = 'm' if k == m else 'c'
        if look == 'glad':
            rows[j + 3][m - 1] = rows[j + 3][m + 1] = 'm'
            rows[j + 2][m - 2] = rows[j + 2][m + 2] = 'c'
        if look in ('gape', 'say'):
            rows[j + 3][m] = 'x'
        if look == 'gape':
            rows[j + 4][m] = 'x'
    T.sprite([''.join(r) for r in rows], x, y + len(rows) - 1, ink(who), flip=left)


def solid(T, on, name, v):
    """A soft body: lit along its upper edge and on the side to the stove, darker at the far one."""
    T.put(on, name, whole(v + 0.7 * (on & ~shifted(on, 0, 1)) + 0.4 * (on & ~shifted(on, 1, 0)) - 0.8 * (on & ~shifted(on, -1, 0)), 2))


def bucket(T, x0, x1, y0, y1, name, v):
    """An upturned pail: narrower at the top, a rim, and the wire handle fallen to one side."""
    m = (x0 + x1) / 2
    on = (YY >= y0) & (YY <= y1) & (np.abs(XX - m) <= (x1 - x0) / 2 - 1.2 * (y1 - YY) / max(1, y1 - y0))
    T.put(on, name, whole(v + 0.9 * (XX < x0 + 3) - 0.8 * (XX > x1 - 2), 2))
    T.put(on & (YY == y1), name, v - 1.2)
    T.put(on & (YY == y1 - 3), name, v - 0.9)
    for i in range(7):                                                      # the handle
        T.dot(int(m) - 3 + i, y1 - (7 if y1 - y0 > 7 else 5) + (i + 1) // 2, 'nd_griddle', 7.6)


def sleeve(T, a, b, c, name, v):
    """A sleeve from shoulder a over elbow b to wrist c."""
    on = thick(a, b, 2.3, 2.0) | thick(b, c, 2.0, 1.6)
    on &= sum(shifted(on, *d).astype(int) for d in ((1, 0), (-1, 0), (0, 1), (0, -1))) > 1             # no single pixel sticks out at the elbow
    solid(T, on, name, v)


# a mitten held upright, its thumb inward
MITT = ['.mm.', '.mm.', '.mmM', '.mmM', '.mm.', '.cc.']


def teller(T, art, p):
    """She sits facing us behind the hole: bucket, knees apart, boots, dungarees over a thick jumper, mittens."""
    q = PLAN[art]
    b, t, foot = q['B'], q['t'], q['B'] + 33 + q['t'] + q['s']
    arms, look = TELL[p]
    k = b + 21 + t                                                          # the row of her knees
    bend = BEND.get(p, 0) if art else min(8, BEND.get(p, 0))
    bucket(T, CX - 6, CX + 6, k + 2, foot - 2, 'nd_paint_blue', 4.6)
    for s in (-1, 1):
        solid(T, thick((CX + 6.5 * s, k + 1), (CX + 7 * s, foot - 4), 2.6, 2.0), 'nd_cloth_plum', 2.4)
        x = CX + 7 * s
        T.put(box(x - 2, foot - 4, x + 2, foot - 4), 'nd_wool', 5.6)
        T.put(box(x - 2, foot - 3, x + 2, foot), 'nd_timber', whole(5.6 + 0.8 * (YY == foot - 3) - 3.0 * (YY == foot), 2))
    y = b + bend
    if bend > 6:
        for s in (-1, 1):
            solid(T, thick((CX + 3 * s, k + 1), (CX + 6.5 * s, k + 1.5), 2.6, 3.0), 'nd_cloth_plum', 3.0)
    solid(T, poly([(CX - 5, y + 12), (CX + 6, y + 12), (CX + 9, y + 14.5), (CX + 8.5, max(k + 1, y + 18)), (CX - 7.5, max(k + 1, y + 18)), (CX - 8, y + 14.5)]), 'nd_cloth_rust', 4.5)
    solid(T, poly([(CX - 4, y + 16), (CX + 5, y + 16), (CX + 7, k), (CX + 8, k + 3), (CX - 7, k + 3), (CX - 6, k)]), 'nd_cloth_plum', 2.9)
    if bend > 6:
        solid(T, thick((CX - 3, y + 14), (CX + 3, y + 14), 4.6, 4.6), 'nd_cloth_rust', 4.5)
    T.put(box(CX - 4, y + 12, CX - 3, y + 16) | box(CX + 3, y + 12, CX + 4, y + 16), 'nd_cloth_plum', 3.6)
    if bend < 7:
        T.put(box(CX - 1, y + 18, CX + 2, y + 18), 'nd_cloth_plum', 1.8)
    if bend <= 6:
        for s in (-1, 1):
            solid(T, thick((CX + 3 * s, k + 1), (CX + 6.5 * s, k + 1.5), 2.6, 3.0), 'nd_cloth_plum', 3.0)
    kind = 'front' if arms == 'grab' or look in ('glad', 'down') else 'turn'
    head(T, 'teller', CX - 5, y, kind, look)


def teller_arms(T, art, p):
    """Sleeves and mittens: held up to show a size, in her lap, or on the rod."""
    q = PLAN[art]
    b, t = q['B'], q['t']
    arms, _ = TELL[p]
    k = b + 21 + t
    name, v = 'nd_cloth_rust', 4.8
    mitt = dict(m=('nd_wool', 7.4), M=('nd_wool', 6.2), c=('nd_cloth_plum', 4.4))
    y = b + 15 + (BEND.get(p, 0) if art else min(8, BEND.get(p, 0)))
    if arms == 'lap':
        for s in (-1, 1):
            sleeve(T, (CX + 7.5 * s, y), (CX + 9 * s, y + 5), (CX + 6 * s, k - 1), name, v)
            solid(T, thick((CX + 5 * s, k), (CX + 4 * s, k + 1), 1.6, 1.5), 'nd_wool', 7.0)
        return
    if arms in ('grab', 'rod'):
        x, r = (15 + SLIDE.get(p, 0), q['rod'] - 2) if arms == 'grab' else (CX + 4, k - 1)
        sleeve(T, (CX - 7.5, y), (CX - 8, y + 6), (x - 5, r - 2), name, v)
        sleeve(T, (CX + 7.5, y), (CX + 8, y + 7), (x + 4.5, r - 2.6), name, v)
        if arms == 'rod':
            solid(T, thick((x - 1, r), (x + 2, r - 0.4), 1.9, 1.7), 'nd_wool', 7.2)
        else:
            solid(T, thick((x - 5, r), (x - 4, r), 1.7, 1.7), 'nd_wool', 7.2)
            solid(T, thick((x + 4, r - 1), (x + 5, r - 1), 1.7, 1.7), 'nd_wool', 7.2)
        return
    gl, gr, r = (min(arms, 13), arms, b + 19) if arms != 'fit' else (-3, 20, b + 18)
    for s, g in ((-1, gl), (1, gr)):
        sleeve(T, (CX + 7.5 * s, y), (CX + (max(9, g - 2) if arms != 'fit' else 9 if s < 0 else 12) * s, b + (21 if s < 0 else 20)), (CX + g * s, r), name, v)
        T.sprite(MITT if s < 0 else [w[::-1] for w in MITT], CX + g * s - (2 if s < 0 else 1), r + 1, mitt)


def friend(T, art, p):
    """He sits sideways on the right, his knees to the hole."""
    q = PLAN[art]
    b, t, foot = q['B'], q['t'], q['B'] + 33 + q['t'] + q['s']
    act, look = FRIEND_AT[p]
    k = b + 22 + t
    lean = LEAN.get(act, 0)
    down = DOWN.get(act, 0)
    solid(T, thick((58, k + 1), (49, k + 1), 3.0, 2.6) | thick((49, k + 1), (50, foot - 4), 2.6, 1.9), 'nd_denim', 3.4)
    T.put(box(48, foot - 4, 52, foot - 4), 'nd_wool', 5.6)
    T.put(box(48, foot - 3, 52, foot) | box(46, foot - 1, 52, foot), 'nd_timber', whole(5.6 + 0.6 * (YY == foot - 3) - 3.0 * (YY == foot), 2))
    bucket(T, 52, 62, k + 3, foot, 'nd_paint_yellow', 3.6)
    x, y = 46 - lean, b + down
    on = poly([(x + 3, y + 12), (x + 10, y + 12), (x + 14, y + 15), (63.5, k), (63, k + 3), (51, k + 3), (x + 4, k - 2), (x + 2, y + 15)])
    solid(T, on, 'nd_steel', 3.7)
    T.put(on & (YY == k), 'nd_steel', 2.4)
    T.put(on & (YY == y + 17) & (XX < x + 6) & (XX > x + 2), 'nd_steel', 2.6)
    T.put(box(x + 2, y + 11, x + 9, y + 12), 'nd_wool', whole(7.4 - 1.2 * (YY == y + 12), 2))
    up = -1 if look == 'laugh' and art else 1 if look == 'nod' else 0
    head(T, 'friend', x + (1 if look == 'laugh' else 0), y + up, 'side', look, left=True)


def perch(T, art, p):
    """The fish: held level, let down into the water to its back, or coming up nose first; the water hides what is under its line."""
    q = PLAN[art]
    at = FISH.get(p)
    if not at:
        return
    leg = dict(k=('nd_perch', 1.4), g=('nd_perch', 5.2), y=('nd_perch', 7.4), w=('nd_perch', 9.0), o=('nd_stove', 5.4), d=('nd_perch', 2.4), D=('nd_perch', 3.6), t=('nd_stove', 4.8), e=('nd_hair', 0.0))
    y = q['hole'][1]
    U = Tones()
    if at == 'nose':
        on = U.sprite(RISING, 32, y + 5, leg) & (YY < y + 1)
    elif at == 'dive':
        on = U.sprite(DIVING, 34, round(y) + 1, leg)
    else:
        foot = {'hold': q['B'] + 28 + q['t'], 'lower': y - 3, 'mid': round((q['B'] + 25 + q['t'] + y) / 2), 'low': y + 1.5}[at]
        on = U.sprite(PERCH, 30, round(foot), leg)
        if at == 'low':
            on &= YY < y + 0.6
    for n, name in enumerate(U.names):
        T.put(on & (U.name == n), name, U.step)


def friend_arms(T, art, p, front):
    """His sleeves and bare wet hands; front False: the far arm."""
    q = PLAN[art]
    b, t = q['B'], q['t']
    act, _ = FRIEND_AT[p]
    k = b + 22 + t
    lean = LEAN.get(act, 0)
    down = DOWN.get(act, 0)
    s = (56 - lean, b + 16 + down)
    y = q['hole'][1]
    name, v = 'nd_steel', 4.2
    if act in ('knee', 'back'):
        if front:
            sleeve(T, s, (55, b + 22 + t), (51, k - 1), name, v)
            T.put(thick((50, k - 2.4), (50, k - 0.4), 0.6, 0.6), 'nd_steel', 2.6)
            solid(T, thick((48, k - 0.6), (47, k), 1.5, 1.4), 'nd_skin', 7.5)
        return
    hx, hy = {'hold': (43, b + 25 + t), 'lower': (43, y - 6), 'mid': (43, round((b + 19 + t + y) / 2)), 'lift': (44, y - 10), 'free': (45, y - 5), 'dip': (43, y - 1), 'drop': (41, y - 8), 'line': (39, y - 9), 'take': (40, y - 8)}[act]
    if front:
        sleeve(T, s, (52 - lean / 2, (s[1] + hy) / 2 + 2), (hx + 3, hy), name, v)
        T.put(box(hx + 2, hy - 1, hx + 2, hy + 1), 'nd_steel', 1.8)
        solid(T, thick((hx, hy), (hx - 1.5, hy), 1.5, 1.4), 'nd_skin', 7.5)
        if act in ('hold', 'mid', 'lower'):
            T.put(box(hx - 7, hy + 2, hx - 2, hy + 2), 'nd_skin', 7.0)          # the other hand under its belly
    elif act in ('hold', 'mid', 'lower'):
        sleeve(T, (s[0] - 2, s[1] + 1), (50 - lean / 2, (s[1] + hy) / 2 + 4), (hx + 2, hy + 3), name, v - 1.4)


def rod(T, art, p):
    """The short rod: on the ice with its tip over the hole, or up in her mittens; returns the tip."""
    q = PLAN[art]
    k = q['B'] + 21 + q['t']
    if TELL[p][0] == 'rod':
        a, c = (CX + 5, k - 2), (CX + 14, k - 12)
    else:
        d = SLIDE.get(p, 0)
        a, c = (10 + d, q['rod']), (26 + d, q['rod'] - (4 if art else 2) + d * 0.2)
    n = int(max(abs(c[0] - a[0]), abs(c[1] - a[1]))) + 1
    for i in range(n):
        u = i / (n - 1)
        x, y = a[0] + (c[0] - a[0]) * u, a[1] + (c[1] - a[1]) * u
        T.dot(x, y, *(('nd_wool', 6.6) if u < 0.34 else ('nd_paint_red', 5.6)))
        if u < 0.3:
            T.dot(x, y + 1, 'nd_wool', 3.0)
    return c


def scene(p, art):
    p %= BEATS
    q = PLAN[art]
    T = Tones()
    room(T, art)
    window(T, art, p)
    things(T, art)
    glow = 0.5 * np.round(4 * np.sin(2 * np.pi * p / BEATS)) / 4
    stove(T, art, glow)
    hole(T, art, p)
    base = T.copy()
    teller(T, art, p)
    friend(T, art, p)
    friend_arms(T, art, p, False)
    if TELL[p][0] != 'fit':
        teller_arms(T, art, p)
    on = (T.name != base.name) | (T.step != base.step)
    skin = T.isa('nd_skin') & (YY < q['B'] + 26)
    chin = skin & ~(shifted(skin, 0, -1) | shifted(skin, 0, -2) | shifted(skin, 0, -3))          # the lowest row of each face
    tip = rod(T, art, p)
    if TELL[p][0] in ('grab', 'rod'):
        teller_arms(T, art, p)
    perch(T, art, p)
    if TELL[p][0] == 'fit':
        teller_arms(T, art, p)
    friend_arms(T, art, p, True)
    im = np.zeros((N, N, 3))
    T.lay(im)
    im = greenlight(im, art, on, chin, (T.name != base.name) | (T.step != base.step))
    im = tackle(im, art, p, tip)
    return firelight(im, art, p)


def tackle(im, art, p, tip):
    """Line and bobber. The line is thin and half clear; the bobber floats, dips and goes under, and lies on the ice while the fish is out."""
    x, y, a, b = PLAN[art]['hole']
    ends = None
    if p in IN_WATER:
        bob = (35, round(y) - 1 + (1 if p in (12, 19) else 0))
        ends = [tip, (bob[0] + 1, bob[1] - 2)]
    elif 20 <= p <= 26:
        bob = None
        ends = [tip, (37, y + 1)]
    elif p in (27, 28, 29):
        bob = None
        ends = [tip, (36, y - (4 if p > 27 else 0))]
    else:
        bob = (21, 61) if art else None                                  # on the ice beside the hole; the face has no room for it
        if p in FISH and p != 10:
            if p == 30:
                bob = None
            fy = {'hold': PLAN[art]['B'] + 23 + PLAN[art]['t'], 'mid': (PLAN[art]['B'] + 14 + PLAN[art]['t'] + y) / 2, 'lower': y - 8, 'low': y - 4}[FISH[p]]
            ends = [tip, (28, fy + 5), (30, fy + 1)] if p != 30 else [tip, (30, fy + 1)]
    if ends:
        for (xa, ya), (xb, yb) in zip(ends, ends[1:]):
            n = int(max(abs(xb - xa), abs(yb - ya))) + 1
            for i in range(n + 1):
                c, r = round(xa + (xb - xa) * i / n), round(ya + (yb - ya) * i / n)
                im[r, c] = 0.6 * im[r, c] + 0.4 * np.array([226, 226, 206.0])
    if bob:
        for i in range(3):
            for j, name, v in ((-1, 'nd_paint_red', 5.2), (0, 'nd_paint_red', 4.4), (1, 'nd_snow', 6.0)):
                if (i, j) not in ((0, -1), (2, -1)) and not (j == 1 and p == 19):
                    im[bob[1] + j, bob[0] + i] = colours(name, np.array(v))
    for dx, dy, v in {10: [(-6, -3, 8.4), (-5, -4, 8.4), (-6, 0, 8.4), (-5, 1, 8.4), (-4, 1, 8.4), (5, 0, 8.4), (4, 1, 8.4), (6, -3, 8.4)], 11: [(-5, 0, 7.6), (-4, 1, 7.6), (-3, 1, 7.6), (-2, 1, 7.6), (3, 1, 7.6), (4, 0, 7.6)],
                      28: [(-7, -3, 8.4), (-6, -4, 8.4), (6, -4, 8.4), (6, -3, 8.4)], 29: [(-3, 1, 8.0), (4, 2, 8.0)]}.get(p, ()):
        im[round(y) + dy, x + dx] = colours('nd_greenhole', np.array(v))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ice-house')


if __name__ == '__main__':
    skies = {'plank wall': [(y, pk.shade('nd_plank', s)) for y, s in ((4, 2.0), (25, 3.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
