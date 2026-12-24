"""ash-cave: two walkers under an enormous sandstone roof, a thin thread of water that falls too far off for a held-out hand, a lump of ice that slides into the pool, and a gust that brings the water over; Ash Cave in the Hocking Hills, the opener of Ohio, for 6 March 2028, on a 64x64 LED panel.

The picture. We stand far back under the roof and look out. Uneven beds of honey, rust and rose sandstone follow the curve of the lip, which runs off both sides of the panel. Outside a pearl-grey wood stands in mist, with dark hemlocks near the edge. Right of the middle one thread of water leaves the lip, two pixels wide, thins out and breaks into drops, and lands on a low heap of melting ice beside a small pool. On the wide pale sand stand two walkers in a red and a blue-green coat.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). One walker holds out a hand for the drops, which fall out of reach on the ice. A lump at the foot of the heap tips, slides into the pool with a small splash, and both step back and look up to see what else is loose. Nothing is: a gust comes, the hemlocks lean by a pixel, and the thread of water swings over and lands on the hand after all, while the other one cheers.

How the loop closes. The wind drops and the thread hangs straight again. The lump of ice floats back to the heap on the eddy at the foot of the fall and comes to rest where it lay. Both have stepped forward to where they stood, and the hand is still out.

The face. The clock and the date stand on the shaded roof with the light text pair; round them the beds of rock are toned down, and nothing changes at columns 10-54 above row 28. The lip slopes up to the right, so that the fall leaves it at column 57, beside the digits. The art version lifts the lip and opens the wood.

Facts, each from a page that was read. The Ohio Division of Geological Survey, Information Circular 8: Ash Cave is shaped like a horseshoe, 700 feet round the bend, 100 feet from the front edge to the back wall and over 90 feet high; a small stream falls over the cliff into a small pool at the front; the way in is a narrow gorge with hemlocks; the roof is the hard, level-bedded upper part of the Black Hand sandstone and the recess is worn into the soft, cross-bedded middle part; a hemlock 149 feet high stood in the next valley. The survey's field guides: the stone is brown to tan with black, red and grey bands, and iron stains it red and orange. Showcaves: 213 m wide, 30 m deep, 27 m high. The visitor site hockinghills.com: a sandy floor and a small plunge pool. Trek Ohio: a cone of ice grows under the fall every winter, often with a blue cast. The USDA plant guide: eastern hemlocks reach 30 m, their branches often drooping at the ends. The National Center for Health Statistics: men in the United States stand 68.9 inches tall on average and women 63.5.

Sizes. Rock, fall and near hemlocks share one scale, set by the 27 m from lip to floor: 1.5 px to the metre on the art version, 1.3 on the face. The panel is then 42 and 49 m wide, about a fifth of the cave. The near hemlocks on the art version are about 21 and 29 m high, their tops behind the lip.

Where it departs from them. An adult would be 2 to 3 px there. The walkers are 10 px, 3.8 times life on the art version and 4.4 on the face, or a person would be a dot; the ice, the pool and the lump go with them. On the art version the fall is still four times as high as a walker; in truth it is about sixteen times. The mist and the state of the ice are guesses at a mild day in early March. The old ash heap is left out.

Set here for the series: the two text pairs, the ramps `oh_*` listed below as new, the light pair on shaded sandstone; the layered roof `roof`, `hemlock`, `fall` with its sway, `arm` and `walker` for people of ten rows.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ash-cave'
FRAMES, SPEED = 48, 200
META = {"title": "Ash Cave", "category": "nature",
        "description": "Early March in the Hocking Hills, Ohio. From deep under a huge sandstone roof two walkers look out at misty hemlocks, and a thin thread of water falls from the lip onto melting ice. One holds out a hand for the drops, but they fall too far off. A lump of ice slides into the pool, both step back and look up, and then the wind brings the water over. "
                       "#hockinghills #ohio #pixelart"}
# the series' text pairs: dark for pale mist, haze, noon and thaw skies; light for shaded rock, night, dusk, halls and workshops
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'oh_honeyrock': pk.make_ramp(['#2A1A2A', '#5E3A34', '#9C6A42', '#D0A062', '#F0D09A', '#FFF4DA']),
    'oh_ruststone': pk.make_ramp(['#2A1222', '#5C2A2A', '#98503A', '#CC7E56', '#EEB88C', '#FFEAD0']),
    'oh_rosestone': pk.make_ramp(['#261A30', '#54364A', '#8A5C5E', '#BC8C80', '#E2C0AA', '#FAEADA']),
    'oh_cavesand': pk.make_ramp(['#35283C', '#665054', '#987A6A', '#C6A788', '#E8D2AE', '#FFF6E0']),
    'oh_pearlsky': pk.make_ramp(['#44526A', '#71818F', '#9DABB1', '#C3CCCA', '#E2E5DC', '#FAFAF0']),
    'oh_hemlockdark': pk.make_ramp(['#0A1C22', '#1A3A38', '#345E4E', '#648A6C', '#A2BC9C', '#E2ECD8']),
    'oh_farwood': pk.make_ramp(['#2C3E48', '#4A6066', '#6E8584', '#96A8A2', '#BECAC0', '#E6EAE0']),
    'oh_meltice': pk.make_ramp(['#1A3A5E', '#34648E', '#6096B8', '#98C2D6', '#CCE4EA', '#F8FEFC']),
    'oh_meltpool': pk.make_ramp(['#142430', '#2C4650', '#4C6C74', '#7E9A9C', '#B4C8C4', '#EEF4EC']),
    # ---- carried over through the Netherlands's opener from earlier series, colours unchanged
    'oh_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'oh_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'oh_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'oh_tulipred': pk.make_ramp(['#42081E', '#8E1228', '#D8242C', '#F85A44', '#FFA48C', '#FFE2D4']),
    'oh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'oh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'oh_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('oh_pearlsky',)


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


# ---- the plan of each version
# lip: (column, row) of the roof's edge from the left frame to the right; fall: the column where the water leaves it; floor: the row where the sand begins; foot: the row the walkers stand on
PLAN = {True: dict(lip=[(-6, 31), (0, 27), (9, 21), (20, 15), (32, 10.5), (44, 8.6), (54, 9.4), (63, 12.5), (70, 16)], fall=46, floor=45, foot=59, glow=1.0),
        False: dict(lip=[(-6, 36.5), (0, 35.4), (12, 33.4), (26, 31.4), (38, 29.4), (46, 26.4), (52, 22.4), (58, 19.4), (63, 19), (70, 21)], fall=57, floor=48, foot=60, glow=1.0)}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- the roof
def edge(art):
    """The last row of rock at every column: a wide flat curve, broken in uneven blocks, that runs off both sides of the panel."""
    xs, ys = zip(*PLAN[art]['lip'])
    x = XX[0]
    y = np.interp(x + .5, xs, ys)
    y = (y + np.interp(x - 3.5, xs, ys) + np.interp(x + 4.5, xs, ys)) / 3
    return np.round(y + 2.2 * (_hash(np.floor((x + 2 * _hash(np.floor(x / 9), 0 * x, 4)) / 5.3), 0 * x, 12) - .5))


BEDS = np.cumsum([0, .9, .5, 1.3, .6, 1.0, .45, 1.5, .7, .5, 1.2, .6, 1.4, .8, .5, 1.1, 1.6, .7, 1.2, .9, 1.5])            # how thick each bed is, from the lip toward us


def roof(T, art):
    """Layered sandstone seen from below: uneven beds that follow the curve of the lip and grow thicker toward us, broken along their run, pale where a ledge catches the light."""
    P = PLAN[art]
    e = edge(art)[None, :]
    xs, ys = zip(*P['lip'])
    d = np.interp(XX + .5, xs, ys) - YY                                       # rows above the lip
    on = YY <= e
    v = 5.6 * np.log1p(np.maximum(d, 0) / 6.0) + 1.5 * (vn(XX / 11, YY / 11, 1.0, 21) - .5) + 1.1 * (vn(XX / 26, 0 * XX, 1.0, 22) - .5)
    v = np.maximum(v, 0)
    bed = np.searchsorted(BEDS, v, side='right') - 1
    part = np.floor((XX + 40 * _hash(bed, 0 * bed, 5)) / (9 + 15 * _hash(bed, 0 * bed, 6)))      # a bed is not one tone from end to end
    tint, tone = _hash(bed, part, 31), _hash(part, bed, 37)
    away = np.hypot((XX - 31) / 16, (YY - 14) / 13) + .25 * (vn(XX / 6, YY / 5, 1.0, 61) - .5)
    even = np.clip((2.15 - away) / .85, 0, 1) if not art else 0 * d           # the text stands on a calm part of the roof, which wakes up round it
    amp = 1.0 - .7 * even
    s = 4.0 + P['glow'] * 1.5 * np.exp(-((d - 6.0) / 6.5) ** 2) - .035 * np.maximum(d - 8, 0)
    s = s + amp * (1.5 * (tone - .5) + 1.3 * (vn(XX / 4.6, bed * 2.7, 1.0, 17) - .5))
    ledge = (v - BEDS[bed]) < .22
    s = s - amp * .9 * (ledge & (bed % 2 == 0)) + amp * .5 * (ledge & (bed % 2 == 1))
    s = np.where(d < 1.6, s - 1.6, s)
    s = s - 1.5 * np.exp(-((XX - P['fall'] - .5) / 2.6) ** 2) * np.clip(1 - d / 8, 0, 1)         # wet and dark where the water leaves the rock
    if not art:
        s = s - .45 * even - .7 * (1 - even) * np.clip((d - 6) / 5, 0, 1)
    for name, take, by, most in (('oh_honeyrock', tint >= 0, 0, 3.0), ('oh_ruststone', tint < .34, .1, 3.5), ('oh_rosestone', tint > .84, .1, 3.5)):
        T.put(on & take, name, whole(np.minimum(s - by, most + 4 * (1 - even)), 2))                # most: the light text is safe up to here


# ---- the wood outside
def hemlock(T, x0, top, foot, wide, tone, seed, name='oh_hemlockdark'):
    """An eastern hemlock: a nodding tip, long uneven boughs that droop at their ends, mist showing between them near the rim."""
    tall = foot - top
    T.put(along((x0 + .5, top + 3), (x0 + .5, foot), .5), name, max(.4, tone - 1.4))
    lean = 1 if seed % 2 else -1
    for x, y in ((lean, 0), (0, 1), (0, 2)):                                  # the tip leans over
        T.dot(x0 + x, top + y, name, tone + .4)
    y, i = top + 2.0, 0
    while y < foot - 1:
        for side in (-1, 1):
            r = _hash(i, side, seed)
            long = wide * min(1, .12 + 1.1 * (y - top) / tall) * (.42 + .75 * r)
            a = y + (1.1 if side > 0 else 0)
            for k in range(int(round(long)) + 1):
                u = k / max(long, 1)
                yy = a + .12 * k + 1.9 * u ** 1.9
                T.dot(x0 + side * k, yy, name, tone + 1.0 * (u > .3) + .5 * (r > .6))
                if u < .92:
                    T.dot(x0 + side * k, yy + 1, name, tone - .3)
                if u < .6:
                    T.dot(x0 + side * k, yy + 2, name, tone - .9)
        y += 2.3 + 1.5 * _hash(i, 5, seed)
        i += 1


def wood(T, art):
    P = PLAN[art]
    f = P['floor']
    T.put(YY >= 0, 'oh_pearlsky', whole(np.interp(YY, (f - 38, f - 20, f - 6, f) if art else (f - 20, f - 14, f - 6, f), (4.6, 5.6, 6.4, 6.0)), 4))
    far = f - (11 if art else 6) - 5 * vn(XX / 5.0, 0 * XX, 1.0, 3) - 3 * vn(XX / 1.7, 0 * XX, 1.0, 7)                 # bare hillside woods in the mist
    T.put(YY >= far, 'oh_farwood', whole(6.6 - .06 * (YY - far), 2))
    for x, wide, up, tone in ((2, 1, 14, 5.6), (13, 2, 17, 5.2), (19, 1, 12, 5.8), (24, 1, 18, 5.6), (31, 2, 13, 5.0), (39, 1, 19, 5.6), (42, 1, 13, 5.8), (53, 2, 16, 5.4)):
        up -= 0 if art else 5
        T.put(along((x + 1.5 * _hash(x, 1, 8), f - up), (x, f), .3 + .4 * wide), 'oh_farwood', tone)
    for x0, top, wide, tone, seed in ((27, 21, 4, 4.8, 3), (34, 17, 4, 5.2, 6), (15, 20, 5, 3.6, 9)) if art else ((18, 31, 4, 4.4, 3), (36, 30, 4, 4.6, 6), (28, 35, 3, 5.0, 9)):
        hemlock(T, x0, f - (45 - top), f + 1, wide, tone, seed, 'oh_farwood')


NEAR = {True: ((5, 14, 8, 2.2, 5), (59, 3, 8, 2.0, 8), (49, 4, 8, 2.4, 2)), False: ((4, 24, 6, 2.2, 5), (62, 5, 7, 2.0, 8), (51, 9, 8, 2.4, 2))}
GUST = ({0: 0, 15: 1, 21: 0}, {0: 0, 17: 1, 23: 0}, {0: 0})                    # the near hemlocks lean one pixel, one after the other


def near_trees(T, art, p):
    f = PLAN[art]['floor']
    for (x0, top, wide, tone, seed), table in zip(NEAR[art], GUST):
        hemlock(T, x0 - at_pose(table, p), top, f + 1, wide, tone, seed)
    on = T.isa('oh_hemlockdark')
    T.put(~on & shifted(on, 1, 0) & shifted(on, -1, 0) & shifted(on, 0, 1) & shifted(on, 0, -1), 'oh_hemlockdark', 1.6)       # no single specks of mist inside a tree


def boulder(T, x, y, a, b, seed):
    """A fallen block of the roof, its top pale, moss along its shoulder."""
    d = np.hypot((XX + .5 - x) / a, (YY + .5 - y) / b) + .22 * (vn(XX / 3, YY / 3, 1.0, seed) - .5)
    on = (d < 1) & (YY <= y + .45 * b)
    T.put(on, 'oh_honeyrock', whole(3.4 - 2.2 * (YY + .5 - y) / b + 1.2 * (vn(XX / 3, YY / 1.3, 1.0, seed + 1) - .5), 2))
    T.put(on & ~shifted(on, 0, 1), 'oh_hemlockdark', 4.6)


def ground(T, art):
    P = PLAN[art]
    f = P['floor']
    line = f - np.round(1.9 * np.exp(-((XX - 27) / 9.0) ** 2) + 1.4 * (vn(XX / 4.0, 0 * XX, 1.0, 43) - .5))
    on = YY >= line
    T.put(on, 'oh_cavesand', whole(np.interp(YY, (f, f + 5, 63), (6.6, 5.8, 4.0)) + .9 * (vn(XX / 9.0, YY / 1.3, 1.0, 44) - .5), 2))
    T.put((YY < line) & (YY >= line - np.round(2.2 * vn(XX / 2.0, 0 * XX, 1.0, 42))), 'oh_hemlockdark', 3.0)
    for x, y, a, b, seed in ((3, 47, 8, 5, 3), (13, 47.5, 4, 2.6, 5), (62, 48, 5, 4, 9)) if art else ((2, 50, 7, 5, 3), (11, 51, 3.6, 2.4, 5)):
        boulder(T, x, y, a, b, seed)


# ---- pool, ice and water
def pool(T, art, p):
    """A small clear pool on the sand: it holds the pale sky in level strokes and the dark of the hemlocks under the far bank."""
    P = PLAN[art]
    x, y = P['fall'] - 8, P['floor'] + 7.5
    d = np.hypot((XX + .5 - x) / 13.0, (YY + .5 - y) / 3.6) + .5 * (vn(XX / 5.0, YY / 1.6, 1.0, 13) - .5)
    T.put((d < 1.16) & (YY > P['floor'] + 1), 'oh_cavesand', 3.4)             # the wet edge
    on = (d < 1) & (YY > P['floor'] + 2)
    shine = vn(XX / 5.5, YY * 1.7, 1.0, 19)
    T.put(on, 'oh_meltpool', whole(3.2 + 1.8 * (shine > .5) + 1.4 * (shine > .72) - 1.0 * (YY < y - 1.6), 2))
    return on


ICE = ['......wwww.........',
       '....wwKKkkWw.......',
       '...wWkKKKkWWbw.....',
       '..wWWWkkkWWWWWb....',
       '.wWWWWkWWWbWWWWbw..',
       'wWWbWWkbWWWbbWWWWb.',
       'WWbbWWkkbWWWWbbWWbb',
       '.bbkbbbkbbb.bbbkbb.']


def mound(T, art):
    """A low rounded heap of blue-white ice on the far bank; the drops have eaten a dark wet hollow into its top, and a groove runs from it to the foot."""
    P = PLAN[art]
    T.sprite(ICE, P['fall'] - 7, P['floor'] + 7, dict(w=('oh_meltice', 8.4), W=('oh_meltice', 7.2), b=('oh_meltice', 5.2), k=('oh_meltice', 3.4), K=('oh_meltice', 1.8)))


# the lump: how far it has gone left and down from its place against the foot of the ice, by pose. It tips, slides, dips under, bobs out, and the eddy at the foot of the fall draws it back
LUMP = {0: (0, 0), 5: (-1, 0), 6: (-2, 1), 7: (-2, 3), 8: (-3, 3), 9: (-3, 2), 11: (-4, 2), 13: (-3, 2), 15: (-2, 2), 16: (-1, 2), 17: (0, 2), 26: (0, 1), 29: (0, 0)}


def lump(T, art, p):
    P = PLAN[art]
    dx, dy = at_pose(LUMP, p)
    x, y = P['fall'] - 10 + dx, P['floor'] + 4 + dy
    for j, row in enumerate(('.www.', 'wWWWb', '.bbb.')):
        if p == 7 and j == 2:
            continue
        for i, c in enumerate(row):
            if c != '.' and not (p in (7, 8) and j == 0):
                T.dot(x + i, y + j, 'oh_meltice', dict(w=9.0, W=7.6, b=4.2)[c])
    if dx == 0:                                                               # the crack that parts it from the heap
        for i, j in ((5, 0), (5, 1), (4, 2)):
            T.dot(x + i, y + j, 'oh_meltice', 2.2)


SPLASH = {7: ((2, 0), (7, 0), (3, -2), (6, -2)), 8: ((1, -3), (8, -1), (3, -4), (6, -4)), 9: ((1, -1), (9, 1), (6, -1))}
RINGS = {8: 3, 9: 5, 10: 6, 12: 8, 14: 0}


def ripples(T, art, p, water):
    """Loose drops thrown up where the lump goes in, then two level strokes that run outward and fade."""
    P = PLAN[art]
    x, y = P['fall'] - 13, P['floor'] + 7
    w = at_pose({0: 0, **RINGS}, p)
    if w:
        for side in (-1, 1):
            T.put(box(x + 2 + side * w - 1, y + 1, x + 2 + side * w + 1, y + 1) & water, 'oh_meltpool', 8.0 - .35 * w)
        T.put(box(x + 1 - w // 2, y + 2, x + 2 + w // 2, y + 2) & water, 'oh_meltpool', 7.4 - .35 * w)
    for u, v in SPLASH.get(p, ()):
        T.dot(x + u, y + v, 'oh_meltice', 9.0)


SWAY = {0: 0, 14: 1, 15: 3, 16: 8, 17: 13, 21: 8, 22: 3, 23: 1, 24: 0}


def fall(T, art, p):
    """The thread: whole and two pixels wide at the lip, thinning out, in single drops from half way down. The gust bends it, the light drops at the bottom most."""
    P = PLAN[art]
    x0, y0 = P['fall'], int(edge(art)[P['fall']]) + 1
    sway = at_pose(SWAY, p)
    ice, hand = P['floor'] + 1, P['foot'] - 5
    last = {0: ice, 1: ice, 3: ice + 2, 8: hand - 2, 13: hand - 1}[sway]
    for y in range(y0, last + 1):
        u = (y - y0) / (hand - y0)
        x = x0 + (0 if u < .3 else round(.8 * np.sin(5.0 * u + 1.0))) - round(sway * u ** 1.9)
        run = (y - 2 * p) % 8
        if u < .36:
            T.dot(x, y, 'oh_meltice', 9.4 - .8 * (run in (0, 1)))
            if u < .22:
                T.dot(x + 1, y, 'oh_meltice', 7.4)
        elif run in ((0, 1, 2, 3, 4) if u < .58 or sway > 7 else (0, 1, 2)):
            T.dot(x, y, 'oh_meltice', 9.2)
    if 17 <= p < 21:                                                          # the drops spring off the palm
        for u, v in ((-1, -1), (0, 1)) if p % 2 else ((-1, -3), (0, 2)):
            T.dot(x0 - 12 + u, hand + v, 'oh_meltice', 9.0)


# drops from the boughs and from the lip: column, first row, last row, the pose they let go
DRIPS = {True: ((1, 37, 47, 2), (11, 39, 46, 17), (42, 34, 46, 9), (60, 33, 46, 24), (27, 15, 43, 20), (13, 21, 43, 5)),
         False: ((1, 38, 47, 2), (9, 40, 49, 17), (44, 36, 48, 9), (15, 33, 47, 21), (24, 31, 47, 6))}


def drips(T, art, p):
    """Slow drops: each hangs for three poses, then falls."""
    dark = T.isa('oh_hemlockdark')
    for x, a, b, t in DRIPS[art]:
        q = (p - t) % BEATS
        y = a if q < 3 else a + 2 * (q - 2)
        if y <= b:
            T.dot(x, y, *(('oh_meltice', 8.6) if dark[min(63, y), x] else ('oh_farwood', 2.6)))
            if q > 3 and y > a + 2:
                T.dot(x, y - 1, *(('oh_meltice', 7.0) if dark[min(63, y - 1), x] else ('oh_farwood', 4.0)))


# ---- the walkers, written as letters: h hair, s skin, c coat, d its shaded side, t trousers, b boot
HEADS = {'ahead': ['.hhh', 'hhss', '.hss'], 'up': ['.hhs', 'hhss', 'hhs.']}
BODY = ['.ccc', 'cccc', 'cccd', 'cccd']
LEGS = {'stand': ['.tt.', '.tt.', '.bb.'], 'stride': ['.tt.', 't..t', 'b..b']}
WHO = {'red': dict(h=('oh_hair', .4), s=('oh_skindeep', 4.6), c=('oh_tulipred', 4.6), d=('oh_tulipred', 3.4), t=('oh_denim', 2.0), b=('oh_hair', 1.4)),
       'blue': dict(h=('oh_hair', 3.4), s=('oh_skinrose', 6.4), c=('oh_cloth_teal', 5.4), d=('oh_cloth_teal', 4.0), t=('oh_elmbark', 2.4), b=('oh_hair', 1.0))}
# an arm: shoulder to elbow and elbow to hand, one part (0, 2) long and one (1, 2), always 4.2 px together
ARM = {'palm': ((2, 1), (2, 0)), 'raise': ((2, 0), (1, -2)), 'pocket': ((-1, 2), (2, 0))}


def walker(T, who, x, foot, head, legs, near):
    """One walker of ten rows, facing right; x: the left column of the coat. The far arm hangs in front, its hand in the pocket."""
    C = WHO[who]
    ground = T.isa('oh_cavesand')
    for dy, a, b in ((1, 0, 4), (2, 0, 3), (3, 1, 3)):                        # the light comes from outside, so the shadow falls toward us
        T.lift(box(x + a, foot + dy, x + b, foot + dy) & ground, -1.4)
    T.sprite(HEADS[head] + BODY + LEGS[legs], x, foot, C)
    arm(T, who, x + 2, foot - 6, near)


ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand


def arm(T, who, x, y, how):
    """A sleeve of one pixel with an elbow, and a hand at its end."""
    C = WHO[who]
    (ax, ay), (bx, by) = ARM[how]
    long = float(np.hypot(ax, ay) + np.hypot(bx, by))
    assert abs(long - 4.24) < .05, (how, long)
    ARMS.setdefault(who, {})[how] = round(long, 2)
    for u, v in ((0, 0), (ax / 2, ay / 2), (ax, ay), (ax + bx / 2, ay + by / 2)):
        T.dot(np.floor(x + u + .5), np.floor(y + v + .5), C['c'][0], C['c'][1] + 1.2)
    if how == 'pocket':                                                       # only the cuff shows
        T.dot(x + ax + bx, y + ay + by, C['c'][0], C['c'][1] + 3.0)
    else:
        T.dot(x + ax + bx, y + ay + by, C['s'][0], C['s'][1] + .6)


# what each does, by pose: (columns stepped back, head, legs, near arm)
DOES = {'red': {0: (0, 'ahead', 'stand', 'palm'), 7: (1, 'ahead', 'stride', 'raise'), 8: (2, 'ahead', 'stand', 'raise'), 10: (2, 'up', 'stand', 'pocket'), 15: (1, 'ahead', 'stride', 'pocket'), 16: (0, 'ahead', 'stand', 'palm')},
        'blue': {0: (0, 'ahead', 'stand', 'pocket'), 8: (1, 'ahead', 'stride', 'pocket'), 9: (2, 'ahead', 'stand', 'pocket'), 11: (2, 'up', 'stand', 'raise'), 15: (2, 'ahead', 'stand', 'pocket'), 18: (1, 'ahead', 'stride', 'raise'), 19: (0, 'ahead', 'stand', 'raise'), 23: (0, 'ahead', 'stand', 'pocket')}}
PLACE = {'red': (-18, 0), 'blue': (-29, 1)}                                   # columns from the fall, rows from the walkers' row


def still(art):
    """What never moves: the mist and far woods, and over them the roof and the sand."""
    if art not in _STILL:
        T, C = Tones(), Tones()
        wood(T, art)
        roof(C, art)
        ground(C, art)
        _STILL[art] = T, C
    return _STILL[art]


_STILL = {}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T, C = still(art)
    T = T.copy()
    near_trees(T, art, p)
    drips(T, art, p)
    for i, n in enumerate(C.names):
        T.put((C.step >= 0) & (C.name == i), n, C.step)
    water = pool(T, art, p)
    mound(T, art)
    ripples(T, art, p, water)
    lump(T, art, p)
    who = {w: at_pose(DOES[w], p) for w in DOES}
    for w in ('blue', 'red'):
        back, head, legs, near = who[w]
        walker(T, w, P['fall'] + PLACE[w][0] - back, P['foot'] + PLACE[w][1], head, legs, near)
    fall(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ash cave')


if __name__ == '__main__':
    roofs = {'shaded roof': [(y, pk.shade('oh_rosestone', 3.5)) for y in (0, 27)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=roofs)
    pk.finish(problems, code)
