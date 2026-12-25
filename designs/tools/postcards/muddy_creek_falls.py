"""muddy-creek-falls: a creek drops over a rock step among old hemlocks, brown at the top and white at the foot, and the wind of the fall takes a hiker's big hat over her friend's ready hands and onto his head; for 4 May 2029, the held week of the Maryland series, on a 64x64 LED panel.

The picture. Swallow Falls State Park in the mountains of western Maryland, under hemlocks that were never cut. The creek comes out of a gap in the trees and goes over a long ledge in four nearly level pieces: dull tea-brown for the first few rows, running out in single threads, with a few threads white from the lip on. Two blunt blocks stand in the ledge and the water closes again below them. The same rock, wet and dark, in long uneven layers, stands on both sides up to the ledge, and juts into the water twice on each side, where it splashes. The pool is one grey-green brown water, foam under the fall and darker toward us. New ferns stand at both front corners, arched fronds and a few still rolled at the tip. A woman in a rust jacket and a wide sand-coloured hat looks up at the fall; her friend in blue stands behind her on the same flat rock.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The fall breathes out: a grey puff rolls from its foot to the right, the ferns lean, her ponytail flies out, the hat goes up. The friend has seen it coming and holds out both hands. The hat sails over them, rocking, and sits down on his head. She turns round after it. He stands there with the hat on and his hands still out, then turns to us with a hand at the brim, for it suits him. He takes it off and holds it out level, from below, she steps up, and for two poses each has an end of it. She sets it on her head and keeps a hand there: the second puff comes, her hair flies, the brim flaps, the hat stays.

How the loop closes. The air goes quiet and the ferns stand up again, so she steps back to her place, looks at the fall and lets go of the hat. He sees her let go, and puts out both hands. Then the fall breathes out. Nothing has to be brought back: the hat has gone over and been handed back in view, and she has walked three columns there and three back.

The falling water. Each column of the sheet belongs to a thread with its own brightness, its own row where brown turns to white, and its own speed: light stretches of four rows, sixteen apart, move down two or three rows a pose. Sixteen rows go into the loop a whole number of times, so the water closes by itself.

The face. The light text pair stands on the hemlock shade; the lip is eleven rows lower there, fourteen rows high instead of twenty-five, and as broad as before. Pool, people, hat and ferns are the same in both versions, pixel for pixel. Boughs come in from the sides and stop short of the digits. The art version opens a gap with sky light over the creek.

Facts, each from a page that was read. Maryland Department of Natural Resources, park page, Natural Areas pages and guide, and Centennial Notes: Muddy Creek Falls is 53 feet high; the oldest grove of eastern hemlock and white pine in the state, some of the trees reported to be at least 360 years old; decaying plants and tannins from Cranesville Swamp give the creek its colour and its name. Maryland Geological Survey: 54 feet on its list of waterfalls and about 60 on its tour page, the state's highest free-falling waterfall, and few falls there have been measured by survey; the rock is the Pottsville Formation, mainly cross-bedded sandstone with softer siltstone and shale, about 300 million years old. US Forest Service, silvics of eastern hemlock: stands near 400 years old commonly exceed 100 feet. Harvard Forest, a paper in the Canadian Journal of Botany: the leading shoot of the eastern hemlock does not stand up but droops. The Nature Conservancy: fiddleheads of the ostrich fern come up in May in damp woods of the north-eastern states. University of Maine Cooperative Extension: from late April in the south of that state, and picked at two to six inches.

Sizes. The fall is 53 feet, 16 m: 25 rows in the art, 1.5 px to the metre, and 14 rows on the face, 0.9. No page read gives its breadth; 42 columns are what the picture needs, not a measurement. The two friends stand far in front of it, 16 rows for about 1.7 m, 9.4 px to the metre. The hat is 11 columns wide: a wide one of 0.4 m would be 4, so it is almost three times too large, or nobody could follow it. The young ferns stand 8 to 10 rows, about a metre at the scale of the people; nearer to us or not, that is several times the height of a fiddlehead, or its curl would not be seen.

Where it departs from them. The hemlocks are cut by the frame, as a tree of 100 feet has to be. The pool, the flat rock, the two blocks and the banks are arranged for the story. The puffs are larger than the breath of a fall this size on a calm day.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'muddy-creek-falls'
FRAMES, SPEED = 48, 200
META = {"title": "Muddy Creek Falls", "category": "nature",
        "description": "Deep in the old hemlocks of western Maryland, Muddy Creek drops over a rock step in one broad sheet, brown as tea at the top and white at the foot. Two friends stand on the flat rock below. The fall breathes out, the new ferns lean, and her big pale hat takes off, right over the hands her friend holds ready, and lands on his head. "
                       "#maryland #waterfall #hemlock #hiking #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    # ---- carried over through Missouri's opener from earlier series, colours unchanged
    'md_hollowshade': pk.make_ramp(['#08242C', '#123C40', '#2A5C50', '#5A8A60', '#A6BE78', '#F0F2B8']),
    'md_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'md_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'md_newleaf': pk.make_ramp(['#2C4A2E', '#558038', '#8CB446', '#BED668', '#E6F0A6', '#FDFEE4']),
    'md_hollowrock': pk.make_ramp(['#12141C', '#28282E', '#484442', '#766A5A', '#B2A284', '#EEE2C2']),
    'md_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'md_thatch': pk.make_ramp(['#262030', '#4E4244', '#7E6C5A', '#B09C7A', '#DCCCA2', '#FAF2D2']),
    'md_floodbrown': pk.make_ramp(['#1C1C24', '#3A3830', '#665C44', '#988A66', '#C6BC9A', '#F0EAD2']),
    'md_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'md_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'md_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'md_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'md_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'md_spray': pk.make_ramp(['#4A6474', '#7690A0', '#A2B8C2', '#CAD8DA', '#E8EEEA', '#FCFCF4']),
    'md_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'md_planebark': pk.make_ramp(['#2C2E34', '#4C5048', '#747660', '#A09E80', '#CCC6A6', '#F2ECD4']),
})
# drawn in quarter steps
FINE = ('md_hollowshade', 'md_hollowrock', 'md_floodbrown', 'md_spray',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version: the row of the lip, the row where the water meets the pool
LIP, FOOT = {True: 17, False: 28}, {True: 42, False: 42}
LEFT, RIGHT = 6, 47                                                          # the columns of the sheet
SKY = {True: ((0, 5.4), (8, 5.0), (14, 4.2), (20, 3.4)), False: ((0, 1.0), (12, 1.5), (24, 2.4), (28, 4.2))}


def wood(T, art):
    """The old wood behind the fall: shade with a patch of sky light in the gap, and far trunks in it."""
    T.put(YY < 50, 'md_hollowshade', sky_steps(SKY[art], YY))
    if art:
        gap = np.abs(XX - 27 - .3 * YY) + 3 * vn(XX, YY, 5, 3)
        T.lift(YY < 24, -np.clip((gap - 8) * .5, 0, 4.2))
        for x, w, s in ((13, 2, 2.0), (20, 1, 3.2), (33, 1, 3.4), (39, 2, 2.2), (45, 1, 2.6)):
            T.put((XX >= x) & (XX < x + w) & (YY < 19), 'md_hollowshade', s)
    else:
        for x, w in ((14, 2), (27, 1), (36, 1), (49, 2)):
            T.lift((XX >= x) & (XX < x + w) & (YY < 28), -.35)


#       the lip: a long ledge in four nearly level pieces: first column, how many rows it lies below the highest
LEDGE = ((6, 1), (17, 0), (30, 2), (40, 1))
#       threads: first column, brightness, rows it falls a pose
THREADS = ((6, -.7, 2), (7, .4, 2), (10, .8, 3), (13, -.7, 2), (14, .1, 2), (16, .5, 2), (19, 1.0, 3), (24, -.8, 2), (25, .2, 2), (26, .9, 3), (31, -.4, 2), (32, .3, 2), (35, -.2, 2), (37, .8, 2),
           (41, -.9, 2), (42, .5, 3), (45, -.1, 2), (46, .4, 2))
#       how many rows each column of the sheet stays brown below the lip: from 6 on a single thread that fades over its last three rows, 0 white from the lip on
TEA = (4, 7, 4, 0, 4, 5, 8, 5, 6, 5, 5, 8, 4, 6, 4, 3, 3, 4, 8, 4, 0, 5, 4, 8, 5, 4, 7, 4, 8, 5, 4, 7, 0, 5, 4, 8, 4, 3, 7, 0, 4, 6)
#       where the bank's rock juts into the water, in the art and on the face: side, first row below the lip, rows, columns
JUTS = {True: ((-1, 9, 5, 2), (-1, 18, 4, 1), (1, 13, 5, 2), (1, 6, 3, 1)), False: ((-1, 5, 3, 2), (-1, 10, 3, 1), (1, 8, 3, 2), (1, 4, 3, 1))}
#       rock standing in the ledge, blunt, the water closing again below: first column, first row above the lip there, its rows as (inset at the left, width)
BLOCKS = ((13, 1, ((1, 3), (0, 5), (0, 5), (1, 3))), (33, 1, ((0, 3), (0, 4), (1, 3))))


def ledge(x):
    """How many rows the lip at column x lies below its highest piece."""
    return max((k, d) for k, d in LEDGE if k <= max(x, LEFT))[1]


def fall(T, p, art):
    lip, foot = LIP[art], FOOT[art]
    short = 1 if art else .7
    for x in range(LEFT, RIGHT + 1):
        top = lip + ledge(x)
        low = foot + round(1.5 * float(vn(x, 0, 4, 21)) - .5)
        for y in range(top, low + 1):
            d = y - top
            aside = LEFT < x < RIGHT and d > 9 * short and vn(x, y, 6, 31) > .62   # a thread does not fall ruler-straight
            k, b, v = max(q for q in THREADS if q[0] <= x - aside)
            brown = TEA[x - LEFT]
            single = brown > 5
            brown = int(brown * short + .5)
            fallen = (y - v * p + int(16 * _hash(k, 0, 5)) + int(3 * _hash(x, 2, 5))) % 16
            glint = (.5, 1, 1, .5)[fallen] if fallen < 4 and _hash(x, 1, 9) > .3 else 0
            if d < brown:
                fade = max(0, 3 - (brown - d) + 1) if single else 0          # 1, 2, 3 over the last three rows
                T.dot(x, y, 'md_floodbrown', 2.8 + .5 * b + .5 * glint + .8 * fade + (.9 if d == 0 else 0))
            else:
                T.dot(x, y, 'md_spray', 4.5 + 1.1 * b + 1.5 * glint + 1.5 * (y - lip) / (foot - lip) - (1.0 if d == brown and brown else 0))
    for side, first, rows, w in JUTS[art]:
        x = LEFT if side < 0 else RIGHT
        for j in range(rows):
            for k in range(w - (w > 1 and j == rows - 1)):
                T.dot(x - side * k, lip + first + j, 'md_hollowrock', (4.8 if j == 0 else 2.6 - .3 * k))
        for k in range(w + 1):                                               # the water strikes it and splashes
            T.dot(x - side * k, lip + first - 1, 'md_spray', 8.8 - .6 * (k == w))
        if art:
            T.dot(x - side * w, lip + first, 'md_spray', 8.4)
    for x, up, rows in BLOCKS:
        rows = rows if art else rows[:-1]
        y0 = lip + ledge(x) - up
        for j, (inset, w) in enumerate(rows):
            for k in range(x + inset, x + inset + w):
                T.dot(k, y0 + j, 'md_hollowrock', (5.4, 3.6, 2.8, 2.4)[j] + .5 * (k == x + inset))
        for k in range(x + inset, x + inset + w):                            # wet shade under it, the water closing from the sides
            T.dot(k, y0 + len(rows), 'md_floodbrown', 2.6)


def creek(T, art):
    """The creek arriving behind the ledge: two rows of dark water with one glint."""
    lip = LIP[art]
    T.put((YY >= lip - 2 + (XX > 36)) & (YY < lip + 4) & (XX >= LEFT) & (XX <= RIGHT), 'md_floodbrown', 1.4 + .7 * vn(XX, YY * 5, 7, 14))
    T.put((YY == lip - 1) & (XX >= 18) & (XX < 24), 'md_planebark', 5.0)


#       the rock step in long uneven layers: rows thick, tone, and the column where the layer drops or rises by a row
LAYERS = ((2, 3.4, 57, 1), (1, 1.6, 53, 1), (3, 2.7, 60, -1), (2, 1.8, 55, 1), (1, 3.6, 51, -1), (3, 2.2, 58, 1), (2, 3.1, 54, -1), (1, 1.5, 61, 1), (3, 2.6, 56, 1), (2, 1.9, 52, -1), (2, 3.2, 59, 1), (3, 2.2, 55, -1), (3, 2.8, 57, 1), (3, 2.0, 53, 1))


def step(T, art):
    """The wet dark rock that belongs to the lip: a bank on both sides, up to the ledge and a little over it."""
    lip = LIP[art]
    for x in [*range(LEFT), *range(RIGHT + 1, N)]:
        left = x < LEFT
        top = lip - 2 - (x < 4) - (50 <= x < 59) - (52 <= x < 56)
        y = lip - 5
        for i, (h, tone, turn, by) in enumerate(LAYERS):
            j = (turn - 48) % 6 if left else turn
            y0 = y + (by if x >= j else 0)
            for r in range(y0, y + h + 3):
                if top <= r <= FOOT[art] + 1:
                    wet = r == y0 and _hash((x + 5 * i) // 5, i, 7) > .35     # the top edge catches the light in stretches
                    T.dot(x, r, 'md_hollowrock', tone + (1.7 if wet else 0) - .5 * (left and x == LEFT - 1))
            y += h
        T.dot(x, top, 'md_hemlock', 4.6)
        if _hash(x // 3, 0, 9) > .5:
            T.dot(x, top + 1, 'md_hemlock', 3.6)


#       level glints on the pool: column, row, length, step, which way each drifts first
DASHES = ((1, 48, 5, 5.6, 1), (29, 47, 6, 5.8, 1), (53, 49, 7, 5.6, -1), (30, 52, 5, 4.6, -1), (12, 55, 6, 3.6, 1), (52, 54, 6, 4.2, 1), (31, 56, 5, 3.4, 1))


def pool(T, p, art):
    """One water from edge to edge: foam under the fall, a middle grey-green brown, darker toward us."""
    f = FOOT[art]
    on = (YY > f) & (YY < 60)
    T.put(on, 'md_planebark', np.interp(YY, (43, 47, 52, 58), (5.4, 4.8, 3.9, 1.8)) + .7 * (vn(XX, YY * 4, 9, 4) - .5) - np.clip((XX - 48) / 8, 0, 1) * np.clip((47 - YY) / 4, 0, 1))
    for x, y, w, v, way in DASHES:
        k = x + way * (1 if 4 <= (p + y) % 16 < 12 else 0)
        T.put(on & (YY == y) & (XX >= k) & (XX < k + w), 'md_planebark', v + .8)


def adrift(p, speed, row, scale, seed):
    """Noise that drifts to the right by `speed` columns a pose and is the same again after one loop."""
    w = p / BEATS
    return (1 - w) * vn(XX - speed * p, row, scale, seed) + w * vn(XX - speed * (p - BEATS), row, scale, seed)


def mist(im, p, art):
    """What stands at the foot of the fall: billows and foam that take the edge off the pool, and the puff when the fall breathes out."""
    f, g = FOOT[art], gust(p)
    up = (2.6 + 3.6 * adrift(p, .5, XX * 0, 5, 11)) * (1 + .5 * g)
    down = 2.2 + 4.0 * vn(XX, XX * 0, 5, 12) + g
    q = np.where(YY <= f, 1 - (f - YY) / up, 1.1 - (YY - f) / down)
    side = np.clip(np.minimum(XX - 1, 53 - XX) / 6, 0, 1)
    a = whole(np.clip(q, 0, 1) * side * .85, 10)[..., None]
    im[:] = im * (1 - a) + colours('md_spray', np.full((N, N), 6.6)) * a
    if g:                                                                    # the puff: grey spray that rolls out to the right along the pool
        x = 16 + 5.2 * ((p - 2) % 18)
        puff = np.clip(1.25 - np.hypot((XX - x) / 13, (YY - 40) / (7 + 2 * vn(XX - 2 * p, XX * 0, 4, 17))), 0, 1) * g
        b = whole(np.clip(1.3 * puff, 0, .72), 10)[..., None]
        im[:] = im * (1 - b) + colours('md_spray', np.full((N, N), 4.6)) * b


SLABTOP = 58


def slab(T):
    top = SLABTOP + np.round(.8 * vn(XX, XX * 0, 9, 3))
    on = YY >= top
    T.put(on, 'md_hollowrock', 4.8 - .22 * (YY - SLABTOP) + .8 * vn(XX, YY * 2.5, 6, 5))
    T.put(on & (YY < top + 1), 'md_hollowrock', 6.4)


# ---- hemlocks: layered boughs that hang at their ends, and a leading shoot that nods
def bough(T, x, y, way, long, s, seed, sag=2.6):
    """One bough from (x, y) to the side `way`: flat, lit on top, hanging at the tip, a ragged fringe below."""
    for d in range(int(round(long)) + 1):
        q = d / max(1.0, long)
        r = y + .1 * d + sag * q * q
        k = x + way * d
        thick = 2 if q < .75 else 1
        for j in range(thick + 1):
            T.dot(k, r + j, 'md_hemlock', s + (1.5 if j == 0 else .2) - .5 * (j == thick) + .8 * (_hash(k, y, seed) - .5))
        if _hash(d, y, seed + 1) > .55:
            T.dot(k, r + thick + 1, 'md_hemlock', s - .5)


def hemlock(T, x, top, foot, reach, nod, s, seed):
    for y in range(top + 3, foot + 1):
        T.dot(x, y, 'md_hemlock', 1.0)
    y, k, way = top + 2.0, 0, 1
    while y < foot - 1:
        q = (y - top) / (foot - top)
        long = reach * min(1, .22 + 1.0 * q) * (.72 + .5 * _hash(k, 1, seed))
        bough(T, x, y, way, long, s - .7 * (k % 2), seed + k, 1.2 + 1.6 * q)
        way, k, y = -way, k + 1, y + 1.5 + 1.3 * _hash(k, 2, seed)
    for d, r in ((0, 2), (nod, 1), (2 * nod, 0)):                            # the leading shoot leans over
        T.dot(x + d, top + r, 'md_hemlock', s + 1.0)


def trees(T, art):
    if art:
        hemlock(T, 57, 1, 18, 8, -1, 3.0, 4)
        hemlock(T, 48, 7, 17, 5, 1, 2.4, 9)
        for y, w in ((0, 17), (4, 12), (9, 14), (15, 9), (21, 6)):
            bough(T, 0, y, 1, w, 2.7, y + 2, 3.4)
    else:
        hemlock(T, 60, 3, 28, 6, -1, 3.0, 4)
        for y, w in ((-1, 11), (4, 8), (10, 10), (16, 7), (22, 9), (29, 5)):
            bough(T, 0, y, 1, w, 2.7, y + 2, 3.0)


# ---- new ferns: arched fronds with small leaflets, and one or two still rolled at the tip
#       column of the root, how many poses later the air reaches it, open fronds and rolled ones as (bend, tip), columns from the root and rows above it
CLUMPS = ((5, 0, (((-3, 8), (-7, 3)), ((4, 9), (8, 3)), ((-1, 9), (-4, 7))), (((0, 6), (3, 8)),)),
          (57, 2, (((-3, 9), (-7, 3)), ((3, 8), (7, 3))), (((-1, 6), (-2, 8)), ((2, 6), (4, 9)))))


def stem(x, y, bend, tip):
    """The pixels of a bowed stem from its root (x, y), in order."""
    out = []
    for t in np.linspace(0, 1, 60):
        q = (int(round(x + 2 * t * (1 - t) * bend[0] + t * t * tip[0])), int(round(y - 2 * t * (1 - t) * bend[1] - t * t * tip[1])))
        if q not in out:
            out.append(q)
    return out


def ferns(T, p, gust):
    for x, late, fronds, rolled in CLUMPS:
        g = gust(p - late)
        T.put((np.hypot((XX - x) / 7.5, (YY - 63.5) / 2.2) < 1), 'md_hemlock', 2.4)
        lean = lambda q, k: (q[0] + k * g, q[1])
        for bend, tip in fronds:
            rib = stem(x, 62, lean(bend, .6), lean(tip, 1.4))
            for i, (a, b) in enumerate(rib[2:], 2):
                if i % 2 == 0 and i < len(rib) - 1:                          # a pair of leaflets
                    T.dot(a, b + 1, 'md_newleaf', .8)
                    T.dot(a, b - 1, 'md_newleaf', 1.8)
            for a, b in rib:
                T.dot(a, b, 'md_newleaf', 3.2)
        for bend, tip in rolled:
            rib = stem(x, 62, lean(bend, .6), lean(tip, 1.6))
            for a, b in rib:
                T.dot(a, b, 'md_newleaf', 2.6)
            a, b = rib[-1]
            way = 1 if tip[0] > 0 else -1
            for i, j, t in ((0, 0, 3.4), (way, 0, 4.4), (0, -1, 4.4), (way, -1, 4.4)):
                T.dot(a + i, b + j, 'md_newleaf', t)
            if g > .5:                                                       # the air opens the roll by a pixel
                T.dot(a + 2 * way, b - 1, 'md_newleaf', 4.4)


# ---- the two friends. Sprites look to the right; column 4 is the middle of the body, the last row stands on the slab
HEADS = {'her': ['..hhhh..', '.hhhsss.', '.hhsses.', '.hhsssss', '..hssmm.', '...ssss.', '...nn...'],
         'front': ['.hhhhhh.', '.hssssh.', '.hesseh.', '.hssssh.', '.ssmmss.', '..ssss..', '...nn...'],
         'his front': ['.hhhhhh.', '.ssssss.', '.sesses.', '.ssssss.', '.ssmmss.', '..ssss..', '...nn...'],
         'him': ['..hhhh..', '.hhhsss.', '.hhsses.', '.hhsssss', '..sssmm.', '...ssss.', '...nn...']}
BODY = ['..jjjj..', '.jjjjj..', '.jjjjj..', '.jjjjj..', '.jjjjj..']
FRONT = ['.jjjjjj.', '.jjJjjj.', '.jjJjjj.', '.jjJjjj.', '.jjJjjj.']
LEGS = {'stand': ['..tttT..', '..ttTT..', '..tt.T..', '..bbbB..'], 'step': ['..tttT..', '..tt.TT.', '.tt...T.', '.bb...BB'], 'front': ['.tttTTT.', '..tt.TT.', '..tt.TT.', '.bbb.BBB']}
HER = {'h': ('md_greystone', 6.2), 's': ('md_skinlight', 5.4), 'e': ('md_hair', 1.2), 'm': ('md_skinlight', 4.8), 'n': ('md_skinlight', 4.8), 'j': ('md_cloth_rust', 4.8), 'J': ('md_cloth_rust', 3.4), 't': ('md_denim', 3.0), 'T': ('md_denim', 1.8),
       'b': ('md_darkwood', 3.4), 'B': ('md_darkwood', 2.4)}
HIM = {'h': ('md_hair', .6), 's': ('md_skincoffee', 5.0), 'e': ('md_hair', 0), 'm': ('md_skincoffee', 4.4), 'n': ('md_skincoffee', 4.4), 'j': ('md_shirtblue', 3.4), 'J': ('md_shirtblue', 2.2), 't': ('md_greystone', 2.4), 'T': ('md_greystone', 1.2),
       'b': ('md_darkwood', 4.0), 'B': ('md_darkwood', 2.8)}
BONE = 3.0                                                                   # each of the two bones of an arm, in pixels; the hand is centred on its end


def joint(a, c, side):
    """The elbow between shoulder a and hand c, both bones BONE long; side 1 or -1 says which way it bends."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = np.hypot(dx, dy)
    if d > 2 * BONE + .01:
        raise ValueError(f'arm out of reach: {d:.2f}')
    h = np.sqrt(max(0, BONE ** 2 - d * d / 4))
    return (a[0] + c[0]) / 2 - side * h * dy / max(d, .1), (a[1] + c[1]) / 2 + side * h * dx / max(d, .1)


def bar(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    q = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / max(dx * dx + dy * dy, .01), 0, 1)
    return np.hypot(XX - a[0] - q * dx, YY - a[1] - q * dy) <= r


def arm(T, who, a, c, side, far, way, grip=''):
    e = joint(a, c, side)
    name, step = who['j']
    if grip == 'folded':                                                     # the arm folded over the belly: one plain sleeve, two pixels of hand, a dark edge below
        for d, r in ((-1, 0), (0, 0), (-1, 1), (0, 1), (-1, 2), (0, 2)):
            T.dot(np.floor(a[0]) + way * d, np.ceil(a[1]) + r, name, step + .9)
        for d in (1, 2):
            T.dot(np.floor(a[0]) + way * d, np.ceil(a[1]) + 2, *who['s'])
        for d in (-1, 0, 1):
            T.dot(np.floor(a[0]) + way * d, np.ceil(a[1]) + 3, name, step - 1.4)
        return
    s = step - 1.2 if far else step + 1.2
    if not far:
        T.put((bar(a, e, 1.29) | bar(e, c, 1.24)) & (T.name == T.index(name)), name, step - 1.6)
    T.put(bar(a, e, .74) | bar(e, c, .74), name, s)
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    skin, tone = who['s']
    if grip == 'open':                                                       # a cupped hand, palm up, the finger tips a row higher
        o = x - 1 if way < 0 else x + 2
        T.dot(o, y - 1, skin, tone + .4)
        for k in {x, x + 1, o}:
            T.dot(k, y, skin, tone + .9)
        T.dot(x, y + 1, skin, tone - .5)
        T.dot(x + 1, y + 1, skin, tone - .5)
        return
    for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):
        T.dot(x + i, y + j, skin, tone - (.7 if far else 0) - .3 * j)


def figure(T, who, head, x, foot, way, legs='stand', arms=(), tail=0, bob=0):
    """A person with the middle of the body at column x, looking right (way 1) or left (-1). arms: (shoulder, hand, side, far, grip), in columns before the middle and rows above the foot."""
    P = Tones()
    rows = HEADS[head] + (FRONT if head.endswith('front') else BODY) + LEGS['front' if head.endswith('front') else legs]
    at = lambda q: (x + way * q[0], foot - q[1])
    for a, c, side, far, grip in arms:
        if far:
            arm(P, who, at(a), at(c), side * way, True, way, grip)
    P.sprite(rows, x - 4 if way > 0 else x - 3, foot, who, way < 0)
    if who is HER and not (head.endswith('front') and tail == 0):                                                        # her ponytail: hanging at the nape, or blown out from the face
        for d, r, t in (((3, 13, 4.8), (3, 12, 4.8), (4, 12, 4.4), (4, 11, 4.4), (4, 10, 4.0)), ((3, 13, 5.0), (4, 13, 5.0), (5, 13, 4.6), (5, 12, 4.4), (6, 12, 4.2)), ((3, 13, 5.0), (4, 14, 5.2), (5, 14, 5.0), (6, 14, 4.8), (7, 13, 4.4)))[tail]:
            P.dot(x + (d if head.endswith('front') else -way * d), foot - r, 'md_greystone', t + .8)
    for a, c, side, far, grip in arms:
        if not far:
            arm(P, who, at(a), at(c), side * way, False, way, grip)
    over(T, P)


def over(T, P):
    """Lay one painting over another."""
    on = P.step >= 0
    for i, n in enumerate(P.names):
        m = on & (P.name == i)
        T.step[m], T.name[m] = P.step[m], T.index(n)


# ---- the hat, in the views it has on its way: c crown, C its shaded side, d band, b brim, B the brim's shaded underside
HAT = {'c': ('md_thatch', 7.2), 'C': ('md_thatch', 5.4), 'd': ('md_darkwood', 2.4), 'b': ('md_thatch', 7.6), 'B': ('md_thatch', 3.6)}
VIEWS = {'worn': ['....ccC....', '...ccccC...', '...ddddd...', 'bbbbbbbbbbb'],
         'lift': ['.....ccC...', '...ccccCC..', '...ccccCC..', 'bb.ddcccC..', '..bbbdddC..', '.....bbbd..', '.......Bbbb'],
         'tip': ['....ccC....', '...cccCC...', '...ddccC...', 'bbbbbddd...', '.BBB.bbbbbb'],
         'soar': ['....cccC...', '...ccccCC..', '...ddddd...', 'bbbbbbbbbbb', '.BBBBBBB...'],
         'down': ['...ccC.....', '..ccccCC...', '..ccccCC...', '..ccccdd.bb', '..cdddbbb..', '..dbbb.....', 'bbbB.......'],
         'front': ['....ccC....', '...ccccC...', '...ddddd...', 'bbbbbbbbbbb'],
         'held': ['....ccC....', '...ccccC...', '...ccccC...', '...ddddd...', 'bbbbbbbbbbb'],
         'flap': ['....ccC....', '...ccccC...', '...ddddd..b', 'bbbbbbbbbb.'],
         'land': ['....ccC...', '...ccccC..', '...ccccCbb', '...dddbbb.', '..bbbbb...', 'bbbb......'],
         'give': ['....ccC....', '...cccCC...', '...cccdd...', '...dddbbbbb', 'bbbbbb.BBB.']}


def hat(T, view, x, y, flip=False):
    """The hat with the middle of its box at column x and its last row on row y."""
    rows = VIEWS[view]
    T.sprite(rows, x - len(rows[0]) // 2, y, HAT, flip)


def at_pose(table, p):
    """The entry of a {pose: value} table that holds at pose p, going round the loop."""
    ks = [k for k in table if k <= p]
    return table[max(ks) if ks else max(table)]


GROUND = 62
START = 6
#       the fall breathes out twice in a loop; how strong the air is at a pose
BREATH = {2: .5, 3: 1, 9: .5, 10: 0, 20: .5, 21: 1, 25: .5, 26: 0}


def gust(p):
    return at_pose(BREATH, p % BEATS)


#       arms as (shoulder, hand, side the elbow bends to, far, grip); columns before the middle of the body, rows above the foot
FOLDED = ((-1.0, 8.4), (.6, 5.4), 1, False, 'folded')
NEAR, AWAY = (0, 8.4), (1.6, 8.4)
OUT = ((NEAR, (5.4, 7.8), 1, False, ''),)
REACH = ((NEAR, (5.6, 8.2), 1, False, 'open'),)
HOLD = dict(way=1, head='front', arms=(((-2.4, 8.8), (-5.4, 13.8), -1, False, ''), ((2.0, 8.4), (3.2, 5.0), -1, False, '')))
SHE = {0: dict(x=20, way=-1), 6: dict(x=20, way=1, arms=REACH), 9: dict(x=20, way=1, arms=((NEAR, (4.6, 5.8), 1, False, 'open'),)), 10: dict(x=20, way=1), 13: dict(x=21, way=1, legs='step'), 14: dict(x=22, way=1, legs='step'), 15: dict(x=23, way=1), 16: dict(x=23, way=1, arms=OUT), 18: dict(x=23, way=1, arms=((NEAR, (4.4, 6.8), 1, False, ''),)),
       19: dict(x=23, way=1, head='front', arms=(((-2.4, 8.8), (-5.4, 13.8), -1, False, ''), ((1.4, 8.8), (4.4, 13.8), 1, False, ''))),
       20: dict(x=23, **HOLD), 27: dict(x=22, **HOLD), 28: dict(x=21, **HOLD), 29: dict(x=20, way=-1)}
READY = ((AWAY, (6.6, 8.4), 1, True, 'open'), (NEAR, (4.6, 5.6), 1, False, 'open'))
HIS = {0: READY, 13: HOLD['arms'], 15: ((NEAR, (5.4, 7.8), 1, False, ''),), 18: (FOLDED,), 30: READY}
#       the hat: view, column of its middle, its last row, mirrored
FLIGHT = {0: ('worn', 20, 47, 1), 4: ('tip', 23, 46, 0), 5: ('lift', 26, 45, 0), 6: ('soar', 30, 41, 0), 7: ('down', 35, 41, 0), 8: ('give', 39, 42, 0), 9: ('land', 42, 45, 0), 10: ('land', 43, 48, 0), 13: ('front', 43, 47, 0), 15: ('held', 33, 53, 0),
          18: ('held', 32, 54, 0), 19: ('front', 23, 47, 0), 20: ('front', 23, 47, 0), 21: ('flap', 23, 47, 0), 22: ('front', 23, 47, 0), 23: ('flap', 23, 47, 0), 24: ('front', 23, 47, 0), 27: ('front', 22, 47, 0), 28: ('front', 21, 47, 0), 29: ('worn', 20, 47, 1)}


def she(T, p):
    q = {'head': 'her', 'arms': (FOLDED,), **at_pose(SHE, p)}
    blown = gust(p) > 0 and (q['way'] < 0 or q['head'] == 'front')
    figure(T, HER, q.pop('head'), q.pop('x'), GROUND, q.pop('way'), tail=1 + p % 2 if blown else 0, **q)


def he(T, p):
    front = 13 <= p < 15                                                     # he turns to us, a hand at the brim: it suits him
    figure(T, HIM, 'his front' if front else 'him', 43, GROUND, 1 if front else -1, arms=at_pose(HIS, p))


def scene(p, art):
    p = (p + START) % BEATS
    T = Tones()
    wood(T, art)
    creek(T, art)
    step(T, art)
    trees(T, art)
    pool(T, p, art)
    fall(T, p, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    mist(im, p, art)
    T = Tones()
    slab(T)
    view, x, y, turned = at_pose(FLIGHT, p)
    body(T, p)
    hat(T, view, x, y, turned)
    if 13 <= p < 29:                                                         # hands lie over the brim they hold
        hands(T, p)
    ferns(T, p, gust)
    T.lay(im)
    return im


def body(T, p):
    she(T, p)
    he(T, p)


def hands(T, p):
    """The fingers that lie over the brim of the hat they hold."""
    q = at_pose(SHE, p)
    for who, x, way, arms in ((HER, q['x'], q['way'], q.get('arms', ())), (HIM, 43, 1 if p < 15 else -1, at_pose(HIS, p))):
        for a, c, side, far, grip in arms:
            if grip != 'folded':
                k, r = int(np.floor(x + way * c[0])), int(np.floor(GROUND - c[1]))
                for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):
                    T.dot(k + i, r + j, who['s'][0], who['s'][1] - .3 * j)
                if 15 <= p < 19:                                             # held from below, the thumb over the edge
                    T.dot(k + (way < 0), r - 1, *who['s'])


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'muddy creek falls')


if __name__ == '__main__':
    skies = {'the shade under the hemlocks': [(y, pk.shade('md_hollowshade', s)) for y, s in ((0, 1.0), (24, 2.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
