"""ocean-springs-potter: a potter in Ocean Springs, Mississippi, pulls a tall jar up from the wheel in an open workshop, looks up once at the cat, loses the jar and pulls it up again; for 28 February 2028, on a 64x64 LED panel.

The picture. An open workshop in the rain, seen from inside. A woman in a straw-yellow shirt with rolled sleeves and a plum apron sits on a low stool at a steel wheel, her right hand outside the wall of a grey jar, her left hand over its lip and inside. Behind her stand sea-green pots on plain boards. Beyond the wheel lie the wet yard and a live oak in soft grey-green light; drops fall from the edge of the tin roof. On a stack of plain clay sacks sleeps a ginger cat.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The jar is nearly done. A cold drop falls between the cat's ears; it sits up and moves over one sack. The potter looks up for a moment and smiles, and the jar sways, sags and sinks into a wide heap. She presses it into a flat lump, opens it and pulls it up in three pulls, each higher than the last, then gives it a belly, a shoulder and a lip. Meanwhile a drop finds the cat in its new place as well, and it moves back. This time she smiles and keeps her eyes on the clay.

How the loop closes. Everything goes back in view: the same clay is a tall jar again under the same two hands, and the cat lies again on the first sack, where the next drop will find it. The pots on the boards never change.

The spin. A round thing turning looks still, so three things show it: finger rings that climb the wall one row every other pose, a wet light that wavers with them, and one dark mark on the wheel's edge that comes round the front from left to right (counterclockwise from above) every eight poses, about once in two and a half seconds.

The face. The same people and things, nine rows lower, so that clock and date stand on plain rain light with the dark text pair; above row 28 only drops right of column 54 move. The art version stands higher and shows the floor, the stool, the foot and the wheel's legs.

Facts, each from a page that was read. Our Mississippi Home on a pottery in Ocean Springs: rustic sheds and old throwing wheels under shading trees near the harbor. Ceramic Arts Network on throwing: a cylinder is pulled to full height in about three pulls, with the right hand outside and the left inside, and a belly is pressed out from inside. Wikipedia on the potter's wheel: in most cultures it turns counterclockwise with the right hand outside, and the clay is centred, then opened. Amaco's page for an electric wheel: a wheel head of 14 inches, with a splash pan. Creek Road Pottery's chart: its tallest vases and pitchers are 12 inches high. The health examination survey of the CDC, series 11 number 8: women sit 32.2 inches high on average, and the hollow of the knee is 15.6 inches above the floor.

Sizes. About 38 px to the metre by the potter, who is 33 px from seat to crown with a head that is a little too large. The jar is 16 px high, about 0.42 m, over the 12 inches of the chart: a large piece. Her arms are 18 px from shoulder to wrist in every pose, as long as her trunk.

Where it departs from them. Her head is a fifth larger than life. The wheel head is 17 px across, a quarter larger than a real one, so that a sunken pot stays on it. The stool and her lower leg are two fifths too short. The cat is 12 px long. A studio's guide advises a fresh ball of clay after a collapse, and real throwing takes minutes; here the same clay goes up again in six seconds.

Set here for the series: the dark text pair on ms_rainlight on a built face; `widths`, `mouth` and `clay` for a pot from a list of half widths; `drop`; `sack`; the sitting `body`; the cat of 12 px in four poses.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ocean-springs-potter'
FRAMES, SPEED = 48, 200
META = {"title": "The Potter's Wheel", "category": "creative",
        "description": "Rain drips off the eaves of an open workshop in Ocean Springs, Mississippi, where a potter pulls a tall grey jar up from the wheel. A cold drop wakes the cat on the clay sacks; the potter looks up for one moment, and the jar sinks into a heap. So it is pulled up again, and when the next drop falls, only the cat looks. "
                       "#pottery #mississippi #pixelart"}
# the series' dark text pair, on rain light
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'ms_papier': pk.make_ramp(['#3C3850', '#6E6674', '#A29488', '#CEBC9E', '#F0E0BC', '#FFF8E4']),
    'ms_rainlight': pk.make_ramp(['#263A40', '#48625F', '#7A928A', '#AABCAE', '#D4DECC', '#F6F8E8']),
    'ms_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'ms_wetclay': pk.make_ramp(['#2C2E3E', '#525462', '#82828A', '#AEACAA', '#D6D2C6', '#F8F4E6']),
    # ---- carried over through Mexico's opener from earlier series, colours unchanged
    'ms_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'ms_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ms_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ms_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ms_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ms_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ms_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'ms_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'ms_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('ms_rainlight',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version: the same people and things; the art version stands 9 rows higher and shows the floor
RISE = {True: 9, False: 0}
SKY = {True: [(0, 5.4), (20, 6.2), (40, 6.8)], False: [(0, 4.6), (12, 5.0), (25, 5.6), (36, 6.4)]}
WALL = {True: 14, False: 10}                                                  # the inner wall stands left of this column
CX, BASE = 38, 53                                                             # the wheel's middle column, the row the clay stands on
EAVE = 3
FLOOR = 61
BONE = 9.0
ARMS = {}                                                                     # reach and length of every arm drawn


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def edge(T, on, up, down):
    """Light along the upper edge of a shape and shade along its lower one, in runs, never a lone dot."""
    a, b = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(a & (shifted(a, 1, 0) | shifted(a, -1, 0)), up)
    T.lift(b & (shifted(b, 1, 0) | shifted(b, -1, 0)), down)


def disc(x, y, a, b):
    return ((XX - x) / a) ** 2 + ((YY - y) / b) ** 2 <= 1


# ---- the open side: rain light, a live oak, the wet yard; the eave above it, the inner wall on the left
OAK = ((50, 27, 9, 5.3), (62, 28, 9, 7.3), (41, 32, 8.4, 5.4), (54, 33, 9, 5.3), (35, 39.5, 6.4, 4.8), (45, 39, 9, 5.3), (60, 39, 9, 5.3), (52, 43, 9, 5.3), (33, 46, 5.4, 4.3), (41, 46, 7, 5.3), (61, 46, 8, 5.3))


def outside(T, art):
    r = -RISE[art]
    T.put(YY < N, 'ms_rainlight', whole(sky_steps(SKY[art], YY), 4))
    # a line of far trees, hardly darker than the sky
    far = 45 + r - 1.6 * vn(XX / 5.0, 0 * XX, 1.0, 3)
    T.put(YY >= far, 'ms_rainlight', 4.4)
    # the live oak on the right: a broad crown of rounded clumps, paler where the rain light lies on them
    top = 0 if art else 4                                                     # on the face it stays under the date
    oak = np.zeros((N, N), bool)
    for x, y, a, b in OAK:
        y = y + r + (top if y < 38 else 0)
        c = disc(x, y, a, b)
        T.put(c, 'ms_rainlight', whole(np.where(c & ~disc(x + 1, y + 2, a, b), 2.4, 1.7), 2))
        oak |= c
    T.put((YY > 40 + r) & (YY < 50 + r) & (XX > 33), 'ms_rainlight', 1.5)
    # the yard, wet: level dashes of sky in it
    g = 49 + r
    T.put(YY >= g, 'ms_rainlight', whole(2.9 + .2 * (YY - g) / 4, 2))
    m = vn(XX / 6.0, YY / 1.0, 1.0, 12)
    T.put((YY > g) & (m > .66), 'ms_rainlight', 4.0)


def eave(T, art):
    T.put(YY < EAVE, 'ms_haywood', 1.8)
    T.put((YY < EAVE - 1) & (XX % 12 >= 9), 'ms_haywood', 3.0)                # rafters
    T.put(YY == EAVE - 1, 'ms_steel', 4.6)                                    # the edge of the tin
    T.put((YY == EAVE) & (XX % 3 == 1), 'ms_steel', 3.4)


POTS = {'bowl': ([4.2, 4.0, 3.2, 2.0], 4), 'round': ([1.6, 1.5, 2.8, 3.4, 3.4, 2.6, 1.8], 7), 'mug': ([2.4, 2.4, 2.4, 2.2, 2.0], 5), 'tall': ([2.4, 1.8, 2.2, 2.8, 2.8, 2.8, 2.4, 2.2, 1.8], 9)}


def pot(T, x, foot, kind, tone):
    """A glazed pot from its half widths, lip first."""
    W = POTS[kind][0]
    for j, w in enumerate(W):
        y = foot - len(W) + 1 + j
        on = (YY == y) & (np.abs(XX - x) <= w)
        u = (XX - x) / w
        T.put(on, 'ms_seaglaze', whole(tone + np.where(u > .1, 1.0, 0) - np.where(u < -.5, 1.0, 0) + (1.4 if j == 0 else 0), 2))
        if j == len(W) - 1:
            T.put(on, 'ms_papier', 4.6)                                       # the bare foot


def wall(T, art):
    r = -RISE[art]
    on = XX < WALL[art]
    T.put(on, 'ms_haywood', 2.6)
    T.put(on & (XX % 4 == 3), 'ms_haywood', 2.0)
    T.put(on & (XX == WALL[art] - 1), 'ms_haywood', 4.6)
    for y in (15, 28, 41) if not art else (14, 27):
        T.put(box(0, y, WALL[art] - 1, y), 'ms_haywood', 6.4)
        T.put(box(0, y + 1, WALL[art] - 1, y + 1), 'ms_haywood', 1.2)
    P = [(4, 14, 'round', 4.4), (4, 27, 'mug', 5.2), (3, 40, 'tall', 4.0)] if not art else [(3, 13, 'tall', 4.2), (10, 13, 'mug', 5.2), (5, 26, 'bowl', 4.8)]
    for x, y, k, t in P:
        pot(T, x, y, k, t)
    # the floor
    f = FLOOR + r
    T.put(YY >= f, 'ms_haywood', whole(3.0 - .5 * ((YY - f) % 4 == 3), 2))
    T.put(YY == f, 'ms_haywood', 4.8)


# ---- the clay. Each state: height, half widths from foot to lip at equal steps, how far the lip leans
CLAY = {'lump': (5, [7.0, 7.4, 7.4, 7.0, 6.0], 0), 'press': (6, [7.0, 7.8, 8.0, 7.6, 7.0], 0),
        'dish': (6, [6.6, 7.0, 7.2, 7.0, 7.4], 0), 'low': (8, [6.0, 6.6, 6.6, 6.2, 6.6], 0),
        'half': (10, [5.0, 6.0, 6.4, 5.8, 6.0], 0), 'more': (13, [4.6, 5.6, 5.9, 5.4, 5.4], 0),
        'tall': (15, [4.2, 5.4, 5.8, 5.4, 4.4, 5.0], 0), 'jar': (16, [4.0, 4.8, 5.8, 6.6, 6.6, 5.4, 4.0, 5.0], 0),
        'sway': (16, [4.0, 5.0, 6.0, 6.8, 6.8, 5.6, 4.6, 5.4], 1.4), 'sag': (13, [4.4, 6.4, 7.0, 6.4, 5.4, 6.0], 2.2),
        'sink': (10, [5.6, 7.4, 7.6, 7.0, 6.4, 6.8], 1.6), 'heap': (7, [6.8, 8.0, 8.2, 7.8, 7.4, 7.4], .8)}
SOLID = ('lump', 'press')


def widths(state):
    """Row by row from the lip down: (row in the world, middle, half width)."""
    h, w, lean = CLAY[state]
    out = []
    for y in range(BASE - h + 1, BASE + 1):
        t = (BASE - y) / max(h - 1, 1)
        out.append((y, CX + lean * t ** 1.6, float(np.interp(t, np.linspace(0, 1, len(w)), w))))
    return out


def mouth(T, art, state):
    """The far lip and the dark inside, or the flat top of a solid lump."""
    r = -RISE[art]
    y, c, w = widths(state)[0]
    y += r
    if state in SOLID:
        T.put(disc(c, y, w, 1.5), 'ms_wetclay', 7.0)
        return
    T.put(disc(c, y, w + .2, 1.6), 'ms_wetclay', 6.4)
    T.put((np.abs(XX - c) <= w - 1.2) & (YY == y), 'ms_wetclay', 1.6)


def clay(T, art, state, p):
    """The wall of the pot, turning: soft finger rings that climb, a wet light that wavers."""
    r = -RISE[art]
    R = widths(state)
    for i, (y, c, w) in enumerate(R):
        if i == 0:
            continue
        on = (YY == y + r) & (np.abs(XX - c) <= w)
        u = (XX - c) / w
        s = np.select([u < -.55, u < .3, u < .78], [4.0, 5.2, 6.4], 4.8)
        s = s - .7 * ((y + p // 2) % 4 == 0)
        if (y + p // 2) % 4 == 2:                                             # the wet light wavers
            s = s + .8 * ((u >= .3) & (u < .78))
        T.put(on, 'ms_wetclay', whole(s, 2))
        if i == 1 and state not in SOLID:
            T.put(on, 'ms_wetclay', 7.4)
        if y == BASE:
            T.put(on, 'ms_wetclay', 3.0)


# ---- the wheel
def wheel_back(T, art, p):
    r = -RISE[art]
    y = BASE + r
    T.put(disc(CX, y + 1, 11.5, 3.2), 'ms_steel', 5.4)                        # the pan's far rim
    T.put(disc(CX, y + 1.4, 10.4, 2.6), 'ms_steel', 1.4)
    T.put(disc(CX, y + 1, 8.5, 1.5), 'ms_steel', 7.0)                         # the wheel head
    T.put(disc(CX, y + 1, 8.5, 1.5) & (YY > y + 1), 'ms_steel', 5.4)


def wheel_front(T, art, p):
    r = -RISE[art]
    y = BASE + r
    a = 2 * np.pi * (p % 8) / 8
    if np.sin(a) >= -.01:                                                     # one mark on the edge: it comes round the front from left to right
        x = CX - 7.8 * np.cos(a)
        T.put(box(np.floor(x), y + 1 + (np.sin(a) > .5), np.floor(x) + 1, y + 1 + (np.sin(a) > .5)), 'ms_steel', 1.6)
    pan = poly([(CX - 11, y + 3), (CX + 12, y + 3), (CX + 11, y + 8.6), (CX - 10, y + 8.6)])
    T.put(pan, 'ms_steel', whole(3.6 + .8 * (XX > CX + 2) - .8 * (XX < CX - 7), 2))
    T.put(pan & (YY == y + 3), 'ms_steel', 6.4)
    T.put(box(CX - 7, y + 9, CX + 7, y + 13), 'ms_steel', 1.8)
    for x in (CX - 7, CX + 6):
        T.put(box(x, y + 13, x + 1, y + 19), 'ms_steel', 2.6)


# ---- the sacks and the cat
def sack(T, x, y, tone):
    """A full paper sack lying on its side, 11 by 8: round shoulders, light from above, a sewn end."""
    c = (np.abs((XX - x - 5) / 5.7) ** 3.2 + np.abs((YY - y - 3.5) / 4.1) ** 3.2) <= 1
    T.put(shifted(c, 1, 0) | shifted(c, 0, 1), 'ms_papier', .8)
    T.put(c, 'ms_papier', whole(tone - .42 * (YY - y - 1), 2))
    T.put(c & ~shifted(c, 0, 1), 'ms_papier', tone + 1.2)
    T.put(c & (XX == x + 8) & (YY > y) & (YY < y + 7), 'ms_papier', tone - 2.4)    # the seam


TOP = 51                                                                      # the row the cat lies on


def sacks(T, art):
    r = TOP - RISE[art]
    T.put(box(50, r + 4, 63, r + (22 if art else 14)), 'ms_papier', .8)       # the dark between them
    for x, y, tone in ((45, 14, 4.4), (56, 14, 4.8), (50, 7, 5.0), (61, 7, 5.2), (46, 0, 5.8), (57, 0, 6.2)):
        if art or y < 14:
            sack(T, x, y + r, tone)


CATS = {'sleep': ['.......e..e.',
                  '..CCCC.cccc.',
                  '.CCCCCCscccc',
                  'CCsCsCsckkcc',
                  'cCsCsCscccwp',
                  'cccccccccww.',
                  '.ttttttwwww.'],
        'flick': ['.......e....',
                  '..CCCC.ccce.',
                  '.CCCCCCscccc',
                  'CCsCsCsckkcc',
                  'cCsCsCscccwp',
                  'cccccccccww.',
                  '.ttttttwwww.'],
        'up': ['.......e..e.',
               '.......cccc.',
               '.......ccgcc',
               '..CCCCscccwp',
               '.CCsCsCsccw.',
               'CCCsCsCsccc.',
               'cccccccccc..',
               '.ttttttwwww.'],
        'move': ['........e..e',
                 't.......cccc',
                 't.......ccgc',
                 '.tCCCCCsccwp',
                 '..CsCsCscww.',
                 '..cccccccc..',
                 '..cc.cc.cc..',
                 '..ww.ww.ww..']}
CAT = dict(c=('ms_ginger', 5.0), C=('ms_ginger', 6.2), s=('ms_ginger', 3.4), t=('ms_ginger', 3.8), e=('ms_ginger', 4.4), k=('ms_ginger', 1.0), g=('ms_hair', .3), w=('ms_ginger', 8.4), p=('ms_ginger', 2.0))


def cat(T, art, how, where):
    T.sprite(CATS[how], where, TOP - 1 - RISE[art], CAT)


# ---- the potter
SHIRT, APRON, JEANS, BARE = ('ms_straw', 6.4), ('ms_cloth_plum', 2.4), ('ms_denim', 3.6), 4.2
HEAD = ['..ppp..hhhh...',
        '.pPPpbhHHhhh..',
        'pPPpppbhhhhh..',
        'ppppppbhhhsss.',
        '.ppppphhhssss.',
        '..ppp.hsssses.',
        '......hssssssn',
        '......ssssmms.',
        '.......ssssss.',
        '.......sssss..']
LEGEND = dict(h=('ms_hair', .4), H=('ms_hair', 1.8), p=('ms_hair', .5), P=('ms_hair', 1.8), b=('ms_cloth_teal', 5.6), s=('ms_skin', BARE), n=('ms_skin', BARE + .7), m=('ms_skin', BARE - 1.0), o=('ms_skin', BARE - 2.0), e=('ms_hair', 0), k=('ms_skin', BARE - 1.6))


def face_of(mood):
    """mood: down (eyes on the clay), open, grin (open, with a smile), oh (eyes down, mouth open), smile (eyes on the clay)."""
    R = [list(q) for q in HEAD]
    if mood in ('down', 'smile', 'oh'):
        R[5][11] = 'k'
    if mood == 'oh':
        R[7][10] = R[7][11] = 'o'
    if mood in ('smile', 'grin'):
        R[7][10], R[7][9], R[6][9] = 'm', 'm', 'S'
    return [''.join(q) for q in R]


def arm(T, art, who, a, c, side, dim=0.0, over=None):
    """An arm of two equal bones from the shoulder a to the wrist of the hand c, the elbow solved between them; the build stops when a hand is out of reach. The sleeve is rolled up over the elbow, the forearm bare."""
    a, c = np.array(a, float) - (0, RISE[art]), np.array(c, float) - (0, RISE[art])
    d = float(np.hypot(*(c - a)))
    assert d <= 2 * BONE, (who, 'out of reach', a, c, round(d, 1))
    out = side * np.sqrt(BONE ** 2 - d * d / 4) / max(d, .1)
    e = np.array([(a[0] + c[0]) / 2 - (c[1] - a[1]) * out, (a[1] + c[1]) / 2 + (c[0] - a[0]) * out])
    ARMS.setdefault((art, who), []).append((round(d, 1), round(float(np.hypot(*(e - a)) + np.hypot(*(c - e))), 1)))
    v = (c - e) / BONE
    up, low = thick(a, e, 2.2, 1.7), thick(e, c, 1.5, 1.1)
    if over:
        T.lift((thick(a, e, 3.1, 2.6) | thick(e, c, 2.4, 2.0)) & T.isa(*over), -1.0)
    T.put(low, 'ms_skin', BARE - dim)
    edge(T, low, .6, -.6)
    T.put(up, SHIRT[0], SHIRT[1] + .2 - dim)
    edge(T, up, .8, -1.2)
    T.put(thick(e + v * .6, e + v * 1.2, 1.7, 1.7), SHIRT[0], SHIRT[1] + 1.8 - dim)
    return c


HANDS = {'wall': ['..l...',
                  '.sslg.',
                  'ssssgg',
                  'ssssSg',
                  '.ccgg.'],
         'in': ['.lls..',
                'ssssl.',
                '.sccg.',
                '..ggg.'],
         'top': ['.sll..',
                 'ssccgg',
                 '.SSggg']}


def hand(T, art, c, kind, dim=0.0):
    """A hand with its wrist at c, fingers to the right, wet clay on the fingers."""
    v = BARE + .3 - dim
    rows = HANDS[kind]
    T.sprite(rows, int(np.round(c[0])) - 1, int(np.round(c[1])) + len(rows) - 2 - (kind == 'wall'), dict(s=('ms_skin', v), l=('ms_skin', v + .7), S=('ms_skin', v - .8), g=('ms_wetclay', 2.8), c=('ms_wetclay', 4.4)))


def body(T, art, lean):
    r = -RISE[art]
    x, y = lean, r
    # stool, far leg, near leg
    T.put(box(7, 63 + y, 18, 64 + y), 'ms_haywood', 5.4)
    for u in (8, 16):
        T.put(box(u, 65 + y, u + 1, 71 + y), 'ms_haywood', 3.6)
    T.put(thick((28, 60 + y), (27, 70 + y), 2.4, 1.8), JEANS[0], JEANS[1])
    T.put(box(25, 71 + y, 31, 72 + y), 'ms_hair', 1.6)
    # the back bent a little over the wheel
    B = poly([(8, 62 + y), (7.4, 55 + y), (9 + x * .5, 47 + y), (12.5 + x, 42 + y), (17 + x, 39.4 + y), (23 + x, 39.4 + y), (25 + x, 42.4 + y), (24.6 + x * .7, 49 + y), (22, 56 + y), (22, 62 + y)])
    T.put(B, SHIRT[0], whole(SHIRT[1] - .8 - .8 * (XX < 11 + x * .7), 2))
    T.put(B & ~shifted(B, 1, 0), SHIRT[0], SHIRT[1] - 2.4)
    T.put(B & ~shifted(B, 0, 1), SHIRT[0], SHIRT[1] + .8)
    T.put(B & (YY >= 58 + y), JEANS[0], JEANS[1] - .4)
    ap = B & (XX + .5 > np.interp(YY, [42 + y, 47 + y, 54 + y, 62 + y], [21.5 + x, 19.6 + x, 17, 13]))
    T.put(ap & (YY >= 44 + y), *APRON)
    T.put(box(20 + x, 40 + y, 20 + x, 44 + y), *APRON)
    T.put(box(8, 56 + y, 17, 56 + y) & B, APRON[0], APRON[1] + .6)            # its string round the waist
    lap = thick((17, 60 + y), (28, 59.6 + y), 2.8, 2.7)
    T.put(lap, *APRON)
    edge(T, lap, 1.2, -.8)
    T.put(box(25, 60 + y, 29, 65 + y) & (XX <= 29), *APRON)


def head(T, art, lean, mood, up):
    T.put(box(18 + lean, 38 - RISE[art], 22 + lean, 40 - RISE[art]), 'ms_skin', BARE - .9)
    T.sprite(face_of(mood), 12 + lean, 39 - up - RISE[art], dict(LEGEND, S=('ms_skin', BARE - .5)))


# ---- the drops: column, row where it ends, pose at which it leaves the eave
FALL = 7
CATDROPS = ((57, 44, 29), (61, 44, 15))
DROPS = {True: ((31, 33, 24), (31, 33, 30), (31, 33, 9), (47, 42, 5), (47, 42, 14), (53, 41, 12), (53, 41, 26), (62, 41, 5), (62, 41, 23)), False: ((55, 48, 5), (63, 48, 9), (55, 48, 23), (63, 48, 26))}


def drop(T, x, end, t, cat=False):
    """One drop, t poses after it left the edge: first a bead, then a short stroke that falls, then a mark on the ground."""
    if t < 0:
        return
    if t < 2:
        T.put(box(x, EAVE, x, EAVE + t), 'ms_rainlight', 9.0)
        return
    y = EAVE + FALL * (t - 1)
    if y < end:
        T.put(box(x, y, x, min(y + 2, end)), 'ms_rainlight', 9.0)
    elif cat:                                                                 # it bursts between two ears
        if y < end + FALL:
            for a, b in ((-2, -3), (0, -1), (3, -2)):
                T.dot(x + a, end + b, 'ms_rainlight', 8.6)
    elif end > 34 and y < end + 2 * FALL:
        k = int((y - end) // FALL)
        T.put(box(x - 1 - k, end, x + 1 + k, end), 'ms_rainlight', 6.0 - k)


# ---- the tale, by pose
JAR = {0: 'jar', 5: 'sway', 6: 'sag', 7: 'sink', 8: 'heap', 11: 'press', 13: 'lump', 15: 'dish', 18: 'low', 20: 'half', 23: 'more', 26: 'tall', 29: 'jar'}
MOOD = {0: 'down', 4: 'open', 5: 'grin', 7: 'oh', 9: 'smile', 13: 'down', 22: 'smile', 26: 'down'}
UP = {0: 0, 4: 1, 7: 0}
LEAN = {0: -1}
RAISE = {0: .62, 1: .7, 2: .62, 5: .6, 15: .5, 18: .3, 19: .4, 20: .3, 21: .4, 22: .5, 23: .3, 24: .45, 25: .6, 26: .3, 27: .45, 28: .6, 29: .6}
CAT_IS = {0: 'sleep', 3: 'flick', 4: 'up', 6: 'move', 7: 'up', 9: 'sleep', 21: 'flick', 22: 'up', 24: 'move', 25: 'up', 27: 'sleep'}
CAT_AT = {0: 48, 6: 50, 7: 52, 24: 50, 25: 48}


def still(art):
    if art not in _STILL:
        T = Tones()
        outside(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def potter(T, art, p):
    state = at_pose(JAR, p)
    lean = at_pose(LEAN, p)
    R = widths(state)
    body(T, art, lean)
    # the far hand: inside the wall at the lip, or on top of the lump
    y, c, w = R[0]
    wheel_back(T, art, p)
    mouth(T, art, state)
    solid = state in SOLID
    far = (c - 1.5, y - 2) if solid else (c - 2.5, y - 2)
    clay(T, art, state, p)
    f = arm(T, art, 'far', (22 + lean, 43), far, 1, .7)
    hand(T, art, f, 'top' if solid else 'in', .3)
    if not solid:
        y1, c1, w1 = R[1]
        T.put((YY == y1 - RISE[art]) & (np.abs(XX - c1) <= w1), 'ms_wetclay', 7.4)
    wheel_front(T, art, p)
    # the near hand outside against the wall
    k = at_pose(RAISE, p)
    yy = BASE - round(k * (BASE - y))
    c, w = next((c, w) for q, c, w in R if q == yy)
    head(T, art, lean, at_pose(MOOD, p), at_pose(UP, p))
    n = arm(T, art, 'near', (17 + lean, 44), (round(c - w) - 1.6, yy), 1, 0, (SHIRT[0], APRON[0]))
    hand(T, art, n, 'wall')


def scene(p, art):
    p %= BEATS
    r = -RISE[art]
    T = still(art)
    for x, end, at in DROPS[art]:
        drop(T, x, end, (p - at) % BEATS)
    eave(T, art)
    wall(T, art)
    potter(T, art, p)
    sacks(T, art)
    cat(T, art, at_pose(CAT_IS, p), at_pose(CAT_AT, p))
    for x, end, at in CATDROPS:
        drop(T, x, end + r, (p - at + (not art)) % BEATS, True)             # on the face it falls 9 rows, one pose, farther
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'potter')


if __name__ == '__main__':
    skies = {'rain light': [(y, pk.shade('ms_rainlight', s)) for y, s in SKY[False]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
