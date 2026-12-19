"""Houseboat Bay: five small painted houses, each afloat on its own low float on a still bay at Yellowknife, under tall green rays of aurora.

The picture: deep blue dusk early in September, a band of lilac and peach still low in the sky. The houses are unlike in size, height, roof and paint (red, mustard, teal, blue, violet) and lie scattered at different distances, not in a row: boxes on flat decks with a dark waterline, as the bay's real houseboats are. The aurora stands as a curtain of upright rays, green with violet to rose tips, in two groups with sky between. The water doubles rays and houses in level bands with ragged breaks. One window is lit and lays a short amber path. A far low granite shore has a few spruces.

Scale: the eye is about 7 m above the water and its horizon lies at the far shore, so a float's row gives its distance: 2.9 px to the metre at the red house (its door 5 px, 1.7 m), about 2 at the mustard one, 1.2 at the blue one. The red canoe is 15 px, 5.2 m.

The story, one a loop: the light ebbs from the left side first, then from the right, and swells back the same way, its mirror with it; the red canoe drifts in, nudges its float and sends one quiet ring over the water; the smoke leans and straightens; someone passes the lit window. Pose 0 has every ray at its best.

The face: plain sky behind the digits, the rays stand at columns 0 to 16 and 47 to 63, and nothing changes at columns 10 to 54 above row 28.

The nt_ ramps and the helpers down to `smoke` come from the series' opener (virginia_falls_nahanni.py); nt_bay_sky and nt_bay_water are this design's own.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'yellowknife-houseboats-aurora'
FRAMES, SPEED = 48, 200
META = {"title": "Houseboat Bay", "category": "nature",
        "description": "Small painted houseboats float on a still bay at Yellowknife as tall green rays of aurora stand over the water, canoes tied up, one window lit. #yellowknife #northwestterritories #pixelart"}
# the series' light pair, for dusk and night: a clock in green-white and a date in birch gold
TEXT_LIGHT = ('#F4FFEE', '#FFD98A')

# The series' ramps (the opener's, virginia_falls_nahanni.py) and two of this bay's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # the bay's sky: deep blue (0-2), clear blue (3-4), periwinkle (5-6), lilac (7-8), peach at the very foot (9-10); safe behind the light pair to 3.0
    'nt_bay_sky': pk.make_ramp(['#0E1C60', '#1A3A92', '#3462B4', '#7290D0', '#CCB0D4', '#FFCFAC']),
    # the same sky in still water: a step deeper
    'nt_bay_water': pk.make_ramp(['#0A1650', '#142C78', '#26509C', '#5674B8', '#A48CBC', '#E8AC9C']),
    # strong aurora, its green body: indigo (0-1), deep teal (2-3), green (4-6), bright green (7-8), green white (9-10)
    'nt_aurora': pk.make_ramp(['#10144A', '#0E4C66', '#15966E', '#42D888', '#A6F8A8', '#F2FFDC']),
    # its upper edge: indigo (0-1), violet (2-4), orchid (5-6), rose (7-8), pale rose (9-10)
    'nt_aurora_edge': pk.make_ramp(['#10144A', '#372A80', '#7240AE', '#BC5CB8', '#F296C0', '#FFE0E6']),
    # woodsmoke: slate blue (0-2), dove blue (3-5), lilac grey (6-7), warm white (8-10)
    'nt_smoke': pk.make_ramp(['#465878', '#6E82A2', '#9AA8C0', '#C2C8D2', '#E6DFD8', '#FFF6E4']),
    # still water under an aurora: ink (0-1), indigo teal (2-3), teal (4-5), green (6-7), pale green (8-10)
    'nt_aurora_water': pk.make_ramp(['#060A2A', '#0E2A54', '#12606E', '#26A07A', '#7EDE9C', '#E6FED2']),
    # granite of the lakes: indigo (0-1), mauve grey (2-3), rose grey (4-5), pink grey (6-7), warm pale (8-10)
    'nt_granite': pk.make_ramp(['#302E58', '#625C80', '#988694', '#C8A69E', '#ECCCB4', '#FFF0D8']),
    # spruce, dark and lit: ink blue (0-1), spruce (2-3), green (4-5), sunlit olive (6-7), gold green (8-10)
    'nt_spruce': pk.make_ramp(['#0A1C3C', '#113A48', '#23583E', '#567C3C', '#A4AC4C', '#ECDC8A']),
    # red paint: violet shade (0-1), wine (2-3), red (4-5), warm red (6-7), in lamplight (8-10)
    'nt_red_paint': pk.make_ramp(['#30184C', '#782448', '#C83A3E', '#EE6A48', '#FFAC6C', '#FFE6AE']),
    # yellow paint: violet shade (0-1), ochre plum (2-3), mustard (4-5), yellow (6-7), in lamplight (8-10)
    'nt_yellow_paint': pk.make_ramp(['#3E2E5C', '#8C6048', '#D89C38', '#F8CA4A', '#FFE488', '#FFF8CC']),
    # teal paint: indigo shade (0-1), deep teal (2-3), teal (4-5), bright teal (6-7), in lamplight (8-10)
    'nt_teal_paint': pk.make_ramp(['#162452', '#17566E', '#22948E', '#5CC6A8', '#B8E6B0', '#FAFAD0']),
    # blue paint: indigo shade (0-1), deep blue (2-3), blue (4-5), sky blue (6-7), in lamplight (8-10)
    'nt_blue_paint': pk.make_ramp(['#161C54', '#26468C', '#3C78C8', '#78AAE2', '#C4D8E4', '#FFF6DA']),
    # violet paint: indigo shade (0-1), plum (2-3), violet (4-5), lilac (6-7), in lamplight (8-10)
    'nt_violet_paint': pk.make_ramp(['#221A54', '#4C3688', '#805ABA', '#B090DA', '#E6C8DC', '#FFF2DC']),
    # white paint, snow on far peaks: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nt_white': pk.make_ramp(['#4660A2', '#849CCC', '#C0CCE2', '#EEE8E2', '#FFF6E2', '#FFFFF8']),
    # boardwalk and dock, silvered: violet (0-1), brown grey (2-3), driftwood (4-5), warm silver (6-7), pale (8-10)
    'nt_board': pk.make_ramp(['#2C2648', '#5A4C5E', '#8E7A74', '#BEA68E', '#E6D0AC', '#FFF4D6']),
    # roofs, iron, boots, dark glass: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'nt_iron': pk.make_ramp(['#080A28', '#1C2446', '#3A466A', '#6E7E9A', '#B0BAC8', '#F2EEE0']),
    # lamp and lit window: indigo (0-1), plum (2-3), russet (4-5), amber (6-7), honey (8), cream (9-10)
    'nt_lamp': pk.make_ramp(['#1A1C58', '#583060', '#B85A48', '#FAA63E', '#FFDA78', '#FFFADC']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'nt_red_cloth': pk.make_ramp(['#3A1242', '#8C1E42', '#D63A3C', '#F86C50', '#FFAA86', '#FFE4CC']),
})
FINE = ('nt_bay_sky', 'nt_bay_water')          # ramps laid in quarter steps; the others in half steps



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


def sky(T, stops, glow=None, ramp='nt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def veil(im, much, tone, ramp='nt_spray', levels=10):
    """Lay a soft veil over the painted picture: how much of it shows (0 to 1, in tenths) and its step at each pixel."""
    a = whole(np.clip(much, 0, 0.9), levels)[..., None]
    return im * (1 - a) + colours(ramp, whole(tone, 1)) * a


def smoke(im, x, y, p, tall=14, lean=0.5, ramp='nt_smoke', much=0.85, keep=None):
    """A thread of woodsmoke from a small fire at (x, y): one unbroken line a pixel or two wide that leans with the wind, more in the middle of the loop, and wears away as it climbs."""
    a, tone = np.zeros((N, N)), np.zeros((N, N))
    lean = lean + 0.28 * math.sin(math.pi * p / BEATS) ** 2
    for j in range(tall):
        u = j / tall
        at = x + lean * j + 0.8 * u * math.sin(0.75 * j - 2 * math.pi * p / BEATS)
        for c in range(math.floor(at - 1), math.floor(at + 3)):
            cover = np.clip((0.95 + 0.9 * u) - abs(c - at), 0, 1)
            if 0 <= c < N and 0 <= y - j < N:
                a[y - j, c], tone[y - j, c] = max(a[y - j, c], much * cover * (1 - u) ** 0.5), 8.2 - 2.0 * u
    if keep is not None:
        a = a * keep
    return veil(im, a, tone, ramp)


# ---- the aurora

def swell(x, p, long=22, across=9.0):
    """How far the light at column x has ebbed at pose p, 0 to 1: it leaves the left side first, then the right, and comes back the same way; at pose 0 every ray is at its best."""
    u = np.clip((p - 0.5 - across * x / (N - 1)) / long, 0, 1)
    return 0.5 - 0.5 * np.cos(2 * math.pi * u)


def rays(curtains, p, ebb=0.45):
    """Upright rays: two pictures of levels from 0 to 1, the green body and the violet to rose tips. curtains: (hem as (column, row) points, height as (column, rows) points, strength, seed). Each column is part of one tall ray: bright just above a thin hem, fading upward into violet. Rays are broad and narrow by turns, in groups with sky between."""
    green, tip = np.zeros((N, N)), np.zeros((N, N))
    for hem, tall, much, seed in curtains:
        x = np.arange(N, dtype=float)
        foot = np.interp(x, *zip(*hem)) + 1.6 * (vn(x, 0 * x, 3.4, seed + 2) - 0.5)
        low = swell(x, p)
        group = np.clip(1.9 * vn(x, 0 * x, 6.5, seed + 4) - 0.28, 0.12, 1)
        ray = group * (0.62 + 0.55 * vn(x, 0 * x, 1.9, seed))
        high = np.interp(x, *zip(*tall)) * (0.68 + 0.5 * vn(x, 0 * x, 2.8, seed + 7)) * (1 - 0.16 * low)
        ends = np.clip(np.minimum(x - hem[0][0] + 1, hem[-1][0] - x + 1) / 5.0, 0, 1)
        on = much * ray * ends * (1 - ebb * low)
        u = (foot - YY) / np.maximum(high, 1)
        under = np.clip(1 + (foot - YY) / 2.2, 0, 1) * (YY > foot)
        body = np.where(YY > foot, under, np.clip(1.04 - 1.25 * u, 0, 1) ** 0.8)
        edge = np.where(YY > foot, 0, np.exp(-((u - 0.72) / 0.24) ** 2))
        green, tip = np.maximum(green, on * body), np.maximum(tip, on * edge)
    return green, tip


def light_up(im, green, tip, names=('nt_aurora', 'nt_aurora_edge'), reach=(7.2, 6.4)):
    """Lay the rays over the sky's own blue, in twelfths, so that nothing greys."""
    for level, name, far in ((tip, names[1], reach[1]), (green, names[0], reach[0])):
        a = whole(np.clip(level, 0, 1), 12)[..., None]
        im = im * (1 - a) + colours(name, 3.0 + far * a[..., 0]) * a
    return im


# ---- the floating houses: hand-drawn, one sprite each, deck, float and waterline included

PAINT = {
    't': ('nt_white', 3.6), 'g': ('nt_iron', 2.6), 'y': ('nt_lamp', 8.0), 'p': ('nt_iron', 5.4), 'P': ('nt_iron', 2.6), 'b': ('nt_board', 5.4), 'B': ('nt_board', 2.8), 'k': ('nt_iron', 0.6),
    'w': ('nt_red_paint', 4.8), 'v': ('nt_red_paint', 3.0), 'm': ('nt_yellow_paint', 5.0), 'M': ('nt_yellow_paint', 3.2), 'a': ('nt_teal_paint', 5.0), 'A': ('nt_teal_paint', 3.2),
    'u': ('nt_blue_paint', 5.4), 'U': ('nt_blue_paint', 3.4), 'i': ('nt_violet_paint', 5.2), 'I': ('nt_violet_paint', 3.4),
}
HOUSES = {
    'red': ['...........pP........',
            'iiii.......pP........',
            'IIIIiiii...pP........',
            '.wwwIIIIiiipP........',
            '.wwwwwwwIIIIiiii.....',
            '.wttttttwwwwIIIIii...',
            '.wtyyyytwwwwwwwvII...',
            '.wtyyyytwwaaaawvv....',
            '.wtyyyytwwaaaawvv....',
            '.wttttttwwaaaawvv....',
            '.wwwwwwwwwaaaawvv.uU.',
            '.wwwwwwwwwaaaawvv.uU.',
            'bbbbbbbbbbbbbbbbbbbbb',
            'BBBBBBBBBBBBBBBBBBBBB',
            'kkkkkkkkkkkkkkkkkkkkk'],
    'mustard': ['.....u.........',
                '....umu........',
                '...ummmuU......',
                '..ummmmmuUU....',
                '.ummggmmmuUUU..',
                'ummmggmmmmuUUU.',
                '.mmmmmmmmmMMM..',
                '.mggmmmmmmMMM..',
                '.mggmmmwwmMMM..',
                '.mmmmmmwwmMMM..',
                '.mmmmmmwwmMMM..',
                '.mmmmmmwwmMMM..',
                'bbbbbbbbbbbbbbb',
                'kkkkkkkkkkkkkkk'],
    'teal': ['..wwwwwww...',
             '.wwwwwwwwwv..',
             'wwwwwwwwwwwv.',
             '.aaaaaaaAAA..',
             '.aggattaAAA..',
             '.aggattaAAA..',
             '.aaaattaAAA..',
             'bbbbbbbbbbbbb',
             'kkkkkkkkkkkkk'],
    'violet': ['aaaaaaaaaa..',
               '.iiiiiiII...',
               '.iggiiiII...',
               '.iggiiiII...',
               '.iiiiiiII...',
               '.iiiiAAII...',
               '.iiiiAAII...',
               '.iiiiAAII...',
               'bbbbbbbbbbbb',
               'kkkkkkkkkkkk'],
    'blue': ['.mmmmm...',
             'mmmmmmM..',
             '.uuuuUU..',
             '.uguuUU..',
             '.uuuuUU..',
             'bbbbbbbbb',
             'kkkkkkkkk'],
}

BOARDS = {'red': 'wv', 'mustard': 'mM', 'teal': 'aA', 'violet': '', 'blue': ''}


def house(T, name, x, foot):
    T.sprite(HOUSES[name], x, foot, PAINT)
    rows = HOUSES[name]
    for j, row in enumerate(rows):          # level boards: every second row of a wall half a step darker
        for i, ch in enumerate(row):
            if j % 2 and ch in BOARDS[name]:
                T.dot(x + i, foot - len(rows) + 1 + j, PAINT[ch][0], PAINT[ch][1] - 0.5)


# in the water doors, windows and trim take the colour of the wall they are in
PLAIN = {'red': {'t': 'w', 'y': 'w', 'a': 'w', 'u': None, 'U': None, 'p': None, 'P': None}, 'mustard': {'g': 'm', 'w': 'm'}, 'teal': {'g': 'a', 't': 'a'}, 'violet': {'g': 'i', 'A': 'i'}, 'blue': {'g': 'u'}}


def mirror(T, name, x, foot, deep=0.60, seed=1):
    """The house turned over in still water about its own waterline: each paint on its own ramp, darker, in level bands: rows slip sideways, end raggedly, and more of them are missing toward us."""
    rows = HOUSES[name][::-1]
    floats = sum(set(r) <= set('bBk.') for r in rows)
    missed = 0
    for j, row in enumerate(rows[1:]):
        y, u = foot + 1 + j, j / len(rows)
        if y >= N or missed > 1 or (name == 'blue' and j > 3):
            break
        if j >= floats and float(_hash(float(j), 5.0, seed)) < 0.10 + 0.42 * u:
            missed += 1
            continue
        slip = round(3.0 * u * (float(_hash(float(j), 3.0, seed)) - 0.5) * 2)
        cols = [i for i, ch in enumerate(row) if ch in PAINT and PLAIN[name].get(ch, ch)]
        if len(cols) < 4:
            continue
        left = cols[0] + round((1 + 2.5 * u) * float(_hash(float(j), 7.0, seed)))
        right = cols[-1] - round((1 + 2.5 * u) * float(_hash(float(j), 9.0, seed)))
        for i in cols:
            if left <= i <= right:
                ramp, step = PAINT[PLAIN[name].get(row[i], row[i])]
                T.dot(x + i + slip, y, ramp, 1.2 if j < floats - 1 else step * (deep - 0.14 * u))


def canoe(T, x, row, long, ramp='nt_red_cloth', light=0.0):
    """A canoe afloat, side on: long and low, both ends raised, a dark inside row, a lit rail, a waterline on `row`."""
    for c in range(long):
        end = min(c, long - 1 - c)
        if end == 0:
            T.dot(x + c, row - 3 + (long < 12), ramp, 6.4 + light)
            T.dot(x + c, row - 2 + (long < 12), ramp, 4.6 + light)
            continue
        if end < (3 if long > 11 else 2):
            T.dot(x + c, row - 2, ramp, 6.4 + light)
        else:
            T.dot(x + c, row - 2, 'nt_iron' if long < 12 else ramp, 1.0)
        T.dot(x + c, row - 1, ramp, 5.4 + light)
        if end > 1:
            T.dot(x + c, row, ramp, 2.4 if end > 2 or long < 12 else 3.4)


# ---- the picture

PLAN = {
    True: dict(
        shore=32, sky=[(0, 0.5), (10, 1.6), (18, 3.0), (24, 5.0), (28, 7.4), (31, 9.2)],
        curtains=((((1, 24), (10, 21), (18, 18), (26, 17), (34, 20), (41, 23)), ((1, 20), (14, 24), (26, 22), (41, 22)), 1.0, 3), (((45, 21), (50, 17), (57, 14), (66, 16)), ((45, 12), (52, 18), (66, 22)), 1.0, 16)),
        houses=(('blue', 40, 36), ('violet', 54, 38), ('teal', 22, 38), ('mustard', 1, 44), ('red', 39, 54)),
        canoes=((17, 44, 10, 'nt_white'), (23, 55, 15, 'nt_red_cloth')),
        window=(42, 46), smoke=(50, 39, 17),
        spruces=((17, 6), (20, 3), (36, 4)),
    ),
    False: dict(
        shore=36, sky=[(0, 0.5), (14, 1.6), (24, 2.75), (28, 5.0), (32, 7.4), (35, 9.2)],
        curtains=((((-2, 28), (8, 29), (16, 27), (22, 30)), ((-2, 30), (8, 32), (16, 28), (22, 10)), 1.0, 3), (((44, 31), (49, 28), (56, 26), (66, 28)), ((44, 12), (49, 26), (56, 30), (66, 32)), 1.0, 16)),
        houses=(('blue', 40, 40), ('violet', 54, 42), ('teal', 0, 42), ('mustard', 13, 48), ('red', 39, 58)),
        canoes=((28, 48, 10, 'nt_white'), (23, 59, 15, 'nt_red_cloth')),
        window=(42, 50), smoke=(50, 43, 14),
        spruces=((16, 4), (35, 3), (38, 5)),
    ),
}
SPRUCE = {3: ['.s.', '.ss', 'sss'], 4: ['.s.', '.ss', '.ss', 'sss'], 5: ['.s.', '.s.', 'ss.', 'ss.', 'sss'], 6: ['.s.', '.s.', '.ss', '.ss', 'sss', 'sss']}
# the lit window's path on the water: (rows below the float, first column from the window's left edge, length, step)
PATH = ((1, 0, 4, 7.0), (2, 1, 3, 5.6), (3, -1, 4, 6.6), (5, 1, 4, 6.2), (6, 0, 2, 5.0), (7, 2, 3, 5.6), (9, -1, 3, 5.0))


def nudge(p):
    """The red canoe's place: it drifts in, rests against its float for a while and drifts off again."""
    return 1 if 9 <= p < 19 else 0


def ring(im, x, y, p, wet):
    """One quiet ring from where the canoe touched: two open arcs, nearly level, wider and fainter until they are gone."""
    u = (p - 10) / 14.0
    if not 0 <= u < 1:
        return im
    a, b = 3 + 17 * u, 1.2 + 5.2 * u
    for up, far in ((-1, 0.5), (1, 0.7)):
        row = int(math.floor(y + up * b + 0.5))
        for c in range(-int(far * a), int(far * a) + 1):
            col = x + c
            broken = a > 8 and abs(c - up * 3) < 2          # each arc is nearly level, with a gap to one side
            if 0 <= row < N and 0 <= col < N and wet[row, col] and not broken:
                im[row, col] = im[row, col] * (0.45 + 0.55 * u) + np.array(rgb('#9CC4E8'), float) * 0.55 * (1 - u)
    return im


def far_shore(T, P):
    """A far low shore of bare granite with a few spruces in unlike groups, dark where it meets the bay."""
    s, x = P['shore'], XX[0]
    top = np.floor(s - 1.6 - 2.0 * vn(x, 0 * x, 9.0, 6))
    T.put((YY >= top) & (YY < s), 'nt_granite', np.where(YY == top, 3.6, 2.4))
    T.put(YY == s, 'nt_granite', 0.6)
    for c, tall in P['spruces']:
        T.sprite(SPRUCE[tall], c - 1, s - 1, dict(s=('nt_spruce', 1.8)))


def heavens(P, art, p):
    """Sky levels: the green and the tips, still behind the digits on the face."""
    g, t = rays(P['curtains'], p)
    if not art:
        g0, t0 = rays(P['curtains'], 0)
        side = np.maximum(np.clip((9 - XX) / 5, 0, 1), np.clip((XX - 55) / 5, 0, 1))
        free = np.maximum(side, np.clip((YY - 27) / 6, 0, 1))
        clear = np.maximum(np.maximum(np.clip((17 - XX) / 5, 0, 1), np.clip((XX - 46) / 5, 0, 1)), np.clip((YY - 24) / 5, 0, 1))
        g, t = (g0 + (g - g0) * free) * clear, (t0 + (t - t0) * free) * clear
    return g, t


def scene(art, p=0):
    """One pose as a picture."""
    P = PLAN[art]
    s = P['shore']
    g, t = heavens(P, art, p)
    T = Tones()
    sky(T, P['sky'], ramp='nt_bay_sky')
    im = np.zeros((N, N, 3))
    T.lay(im)
    im = light_up(im, g, t)
    # the bay: the sky and its rays turned over, in level bands two rows deep with a dimmer row between, broken raggedly
    over = np.clip(2 * s - 1 - YY, 0, N - 1).astype(int)
    W = Tones()
    W.put(YY >= s, 'nt_bay_water', whole(np.interp(over, *zip(*P['sky'])) - 0.5 + 0.5 * (vn(XX / 7.0, YY, 1.0, 31) > 0.7), 4))
    wet = np.zeros((N, N, 3))
    W.lay(wet)
    col = np.clip(XX + np.round(3 * _hash(0 * XX, YY // 3, 8) - 1.5), 0, N - 1).astype(int)
    band = np.where(vn(XX / 6.0, YY // 3 + 0.0, 1.0, 35) < 0.22, 0.4, np.where(YY % 3 == 2, 0.5, 1.0)) * np.where(vn(XX / 3.0, YY, 1.0, 26) < 0.2, 0.7, 1)
    wet = light_up(wet, g[over, col] ** 0.75 * band, t[over, col] ** 0.85 * band, ('nt_aurora_water', 'nt_aurora_edge'), (6.8, 5.0))
    im = np.where((YY >= s)[..., None], wet, im)
    F = Tones()
    far_shore(F, P)
    for k, (name, x, foot) in enumerate(P['houses']):
        mirror(F, name, x, foot, seed=k + 1)
    dry = Tones()
    for name, x, foot in P['houses']:
        house(dry, name, x, foot)
    small, (x, y, long, ramp) = P['canoes']
    canoe(dry, *small, light=-2.0)
    dry.dot(small[0] - 1, small[1] - 1, 'nt_board', 4.0)
    canoe(dry, x + nudge(p), y, long, ramp)
    dry.dot(x + long, y - 2, 'nt_board', 4.0)
    x, y = P['window']
    who = p - 21
    if 0 <= who < 6:
        for c in (who - 1, who):
            if 0 <= c < 4:
                for r in range(3):
                    dry.dot(x + c, y + r, 'nt_lamp', 5.0)
    foot = P['houses'][-1][2]
    for down, c, long, step in PATH:
        for i in range(long):
            F.dot(x + c + i, foot + down, 'nt_lamp', step)
    F.lay(im)
    x, y, long, _ = P['canoes'][1]
    im = ring(im, x + long - 6, y + 1, p, (YY >= s) & (dry.step < 0) & (F.step < 0))
    dry.lay(im)
    x, y, tall = P['smoke']
    return smoke(im, x, y, p, tall, lean=-0.02, much=0.7)


def frame_at(p, art):
    return scene(art, p)

_CACHE = {}


def film(art):
    if art not in _CACHE:
        pose = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([pose[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'houseboats')

if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('nt_bay_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
