"""alhambra-evening: a guitar is in tune at last, and just then the sun leaves the walls; Spain, for 20 February 2028, on a 64x64 LED panel.

The picture. The red walls and towers of the Alhambra on their wooded hill in Granada, seen from the hill of the Albaicín across the valley of the Darro, in the last sun of a winter day. The snow of the Sierra Nevada stands rose behind them. In front, on a low wall, sit two friends in everyday winter clothes, one with a guitar, and a ginger cat between them.
We look south-south-east. The sun is low in the west-south-west, outside the picture at the right: right sides are gold, fronts red, the snow in shade blue violet.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The player turns a peg, plucks a string, listens with closed eyes, turns the peg again. The friend waits, hands round one knee. At last it is right: a smile, the hand goes up to begin, the friend sits up. Then the light goes. Shade climbs out of the wood and up the walls, the friend turns and points, the player and the cat turn round too, and nobody thinks of the music.
The lamps under the walls come on, one after another. The player turns back and strikes the strings, and they are out of tune again: a guitar does not like the cold. The cat lays its ears flat, the friend covers one ear, and then grins. The hand goes back to the peg.

How the loop closes. It was only a strip of cloud in front of the sun. The sun comes out below it, the light climbs the wood and the walls the way the shade did, the lamps go out, and the player is at the peg as at the start. For a sun that sinks past a strip of cloud, low ground loses the light first and also gets it back first. The high snow keeps its sun all the while.

The face. Clock and date stand on the plain pale sky, which never changes; the range lies low behind them with its one high summit at the left edge, and walls and people stand lower. Nothing changes at x 10-54 above row 28. In the art the range fills the upper third. The tale is the same in both.

Facts, from written sources (guide pages on the Alcazaba and the tower of Comares; English Wikipedia on the Alcazaba; a study in the Cuadernos de la Alhambra on the wood of San Pedro; guides to the viewpoint of San Nicolás; guitar makers' and players' pages). The hill is about 740 m long and 205 m wide. The tower of Comares is 45 m high, the Torre de la Vela at the western end 16 m square and 26.8 m high; the shells of the walls are rammed earth. The wood on the north slope is two thirds nettle trees, bare in February, with elms, laurels and cypresses. The walls are floodlit in the evening. Strings change their pitch when the air cools.

Where it departs from them. Walls and towers stand about twice as tall as their true share of the hill's length, and closer together, and only about half of the hill is shown; which roof stands beside which tower is a likeness, not a survey. The round-courtyard palace of 1527 and the church behind the walls are left out. The north fronts are redder than the raking sun would make them. Peaks, roofs and the lamps' places are not measured.

Sizes. A head is 11 rows, so a head is near 45 px to the metre and the bodies half of that, as in the other designs of the set; the guitar is 24 px long, the cat 12 rows. The tower of Comares is 16 rows high in the art.

Set here: the ramps sp_lastlight, sp_rosesnow, sp_winterwood, sp_honeywood, sp_ginger, sp_berrywool; `sierra`, `fort`, `wood`, `haze`, `cypress`, `lamplight`, `sunlit`, `guitar`, `player`, `friend`, `cat`, `parapet`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'alhambra-evening'
FRAMES, SPEED = 48, 200
META = {"title": "The Alhambra", "category": "creative",
        "description": "The red walls of the Alhambra glow in the last sun below the snow of the Sierra Nevada. Across the valley a guitar is in tune at last, and then the light goes: two friends and a cat turn round to look. "
                       "#alhambra #granada #pixelart"}
# the series' dark text pair, for a clear sky before sunset
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this design
    'sp_lastlight': pk.make_ramp(['#274C82', '#4C7CAC', '#7FB2CA', '#B4D0D0', '#E0D6CC', '#F8D8C2']),      # clear winter sky away from the last sun: deep blue (0-2), blue (3-4), pale blue green (5-6), pearl (8), rose cream (10)
    'sp_rosesnow': pk.make_ramp(['#3E4A80', '#6872A8', '#A287B0', '#E09A9E', '#F8C0AC', '#FFE4CC']),      # snow far off in the last sun: blue violet shade (0-3), mauve (4), rose (6), pale rose (8), cream (10)
    'sp_winterwood': pk.make_ramp(['#101E2C', '#22323A', '#424638', '#75603E', '#B4804A', '#E8B676']),      # bare nettle trees and evergreens on a hillside: blue green shade (0-2), olive brown (3-5), russet in the sun (6-8)
    'sp_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),      # the top of a guitar: dark rim (0-2), amber (4), honey (6), pale spruce (8-10)
    'sp_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),      # a ginger cat: dark bars (0-3), ginger (5-6), cream (8-10)
    'sp_berrywool': pk.make_ramp(['#34123C', '#6A1E50', '#A8366C', '#D4648C', '#EEA2B4', '#FFE0DE']),      # a berry-red wool coat: wine violet shade (0-2), berry (4-5), pink edge (7-8)
    # ---- the series' own, unchanged
    'sp_drystone': pk.make_ramp(['#3A3454', '#645C7C', '#968C98', '#C2B4A8', '#E4D4B8', '#FCF2DA']),
    'sp_tile': pk.make_ramp(['#3A1C34', '#6E3440', '#A65440', '#CE7C54', '#EAAA7E', '#FCDCB6']),
    'sp_redfort': pk.make_ramp(['#3A1830', '#742E3A', '#AE4C3C', '#DA7A4C', '#F4AE72', '#FFE0B0']),
    'sp_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
    'sp_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'sp_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'sp_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'sp_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sp_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'sp_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'sp_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'sp_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'sp_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
})
# drawn in quarter steps
FINE = ('sp_slate', 'sp_lastlight')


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


# ---- the plan of each version

# fort: how many rows the far walls lie lower than in the art; player, friend: left column and seat row; cat: left column and foot row; seat: the row of the low wall's top
PLAN = {
    True: dict(fort=0, player=(3, 57), friend=(44, 57), cat=(34, 56), seat=57),
    False: dict(fort=14, player=(3, 62), friend=(44, 62), cat=(34, 61), seat=62),
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


# ---- the snowy range: one wandering ridge, its summits, and the gullies that lean away from them
RIDGE = {
    True: [(0, 12), (3, 10), (6, 9), (8, 9), (11, 6), (13, 4), (15, 4), (17, 6), (21, 7), (25, 8), (28, 8), (31, 6), (34, 5), (37, 6), (41, 8), (45, 9), (48, 11), (52, 10), (55, 11), (59, 13), (63, 13)],
    False: [(0, 22), (3, 20), (5, 18), (7, 19), (9, 22), (12, 25), (15, 26), (18, 25), (21, 27), (26, 27), (30, 26), (34, 25), (37, 26), (41, 27), (46, 27), (51, 26), (55, 27), (59, 27), (63, 28)],
}
SPURS = {
    True: [(14, 4, -.55, 13), (7, 9, -.8, 8), (33, 6, -.5, 11), (40, 8, .9, 9), (52, 11, -.45, 7), (59, 13, .6, 5)],
    False: [(6, 19, -.55, 12), (11, 24, .7, 7), (24, 27, -.8, 4), (35, 26, -.7, 5), (43, 27, .8, 4), (52, 27, -.7, 4), (60, 27, .6, 4)],
}


def sierra(T, art):
    top = curve(RIDGE[art], XX)
    on = YY >= np.round(top)
    d = YY - top
    side = np.zeros((N, N))                                                   # 1 where a spur turns its shaded side to us
    for x, y, lean, long in SPURS[art]:
        k = (YY - y) / long
        mid = x + lean * (YY - y)
        w = (1.2 + 3.6 * np.clip(k, 0, 1)) * (.7 + .6 * vn(XX, YY / 2.0, 3.0, 21))
        side = np.maximum(side, (k >= 0) & (k < 1.1) & (XX <= mid) & (XX > mid - w))
    v = 6.9 - .13 * d + 1.0 * (vn(XX / 3.0 + YY * .3, YY / 4.0, 1.0, 22) - .5)
    v = np.where(side > 0, 3.2 + .8 * (vn(XX, YY, 2.5, 23) - .5), v)
    T.put(on, 'sp_rosesnow', whole(v, 2))
    T.put(on & (d < 1) & (side == 0), 'sp_rosesnow', 8.0)
    # bare foothills in blue air, the snow line ragged above them
    low = curve(FOOT[art], XX) + 2.6 * (vn(XX / 2.6, YY / 3.0, 1.0, 25) - .5)
    T.put(YY >= low, 'sp_rosesnow', whole(1.5 - .06 * (YY - low) + .5 * (vn(XX / 5.0, YY / 2.0, 1.0, 26) - .5), 4))


FOOT = {True: [(0, 17), (12, 15), (24, 16), (36, 16), (50, 18), (63, 19)], False: [(0, 29), (8, 30), (20, 31), (40, 31), (52, 31), (63, 32)]}


# ---- the red walls. Each block: x0, x1, its top row, its foot row, what it is
FORT = [
    (0, 9, 23, 29, 'wall'), (3, 7, 20, 29, 'tower'), (8, 21, 22, 30, 'wall'), (12, 16, 19, 30, 'hut'),
    (29, 43, 21, 31, 'house'), (20, 28, 15, 31, 'tower'),
    (42, 53, 24, 32, 'wall'), (46, 49, 20, 32, 'tower'), (53, 63, 17, 33, 'tower'),
]
HILL = {True: [(0, 28), (10, 29), (24, 30), (40, 30), (52, 31), (63, 32)]}


def fort(T, art):
    """Walls and towers of rammed red earth: the side that faces the sun, at the right, gold; the front rosy red; merlons only here and there."""
    dy = PLAN[art]['fort']
    grain = vn(XX / 3.0, YY / 1.3, 1.0, 31) - .5
    for i, (x0, x1, top, foot, kind) in enumerate(FORT):
        top, foot = top + dy, foot + dy
        on = box(x0, top, x1, foot + 3)
        turn = {'tower': max(1, (x1 - x0) // 4), 'house': 2, 'hut': 1}.get(kind, 0)      # columns of the sunny side
        v = 5.0 + .9 * grain - .07 * (YY - top)
        T.put(on, 'sp_redfort', whole(v, 2))
        if turn:
            T.put(on & (XX > x1 - turn), 'sp_redfort', whole(7.2 + .7 * grain, 2))
            T.put(on & (XX == x0), 'sp_redfort', 4.2)
        if kind in ('tower', 'wall'):
            T.put(box(x0, top, x1, top), 'sp_redfort', whole(np.where(XX > x1 - turn, 8.0, 6.0), 2))
        if kind == 'tower':                                                   # a few merlons, worn, none alike
            for k, x in enumerate(range(x0, x1 + 1, 2)):
                if _hash(x, i, 33) > .28:
                    T.put(box(x, top - 1, x, top - 1), 'sp_redfort', 5.6 if x <= x1 - turn else 7.6)
        if kind in ('house', 'hut'):                                          # a hipped roof of old tiles
            for r in range(3 if kind == 'house' else 2):
                T.put(box(x0 - 1 + 2 * r, top - 1 - r, x1 + 1 - 2 * r, top - 1 - r), 'sp_tile', whole(np.where(XX > x1 - 1 - 2 * r, 7.4, 4.6 - .5 * r + .8 * grain), 2))
            T.put(box(x0, top, x1, top), 'sp_redfort', 3.0)
        for x, y, h in HOLES.get((x0, kind), ()):
            T.put(box(x, y + dy, x, y + dy + h - 1), 'sp_redfort', .8)


HOLES = {(20, 'tower'): [(22, 21, 2), (25, 21, 2)], (29, 'house'): [(32, 24, 2), (34, 24, 2), (36, 24, 2), (40, 26, 1)], (53, 'tower'): [(59, 21, 2)], (46, 'tower'): [(47, 24, 1)], (12, 'hut'): [(14, 22, 2)]}


def foot_row(x):
    return curve([(0, 28), (10, 29), (24, 30), (40, 30), (52, 31), (63, 32)], x)


def crown(T, x, y, r, name, v, seed):
    """A round tree from far off: lit at the upper right, its foot in its own shade."""
    e = np.hypot((XX - x) / r, (YY - y) / (r * .85)) + .5 * (vn(XX, YY, 1.6, seed) - .5)
    T.put(e < 1, name, whole(v + 1.5 * (XX - x) / r - 1.6 * (YY - y) / r, 2))


def cypress(T, x, foot, tall):
    """A slim dark cypress: a tip of one column, then two, then three with a sunny edge at the right."""
    for j in range(tall):
        k = j / tall
        for i in range(-1 if .15 < k < .62 else 0, 2 if k < .84 else 1):
            T.dot(x + i, foot - j, 'sp_winterwood', 3.6 if i == 1 else 1.0 if i < 0 else 1.5)


def wood(T, art):
    """The hill below the walls: bare nettle trees and evergreens in billows, paler and bluer down in the haze of the valley."""
    dy = PLAN[art]['fort']
    T.put(YY >= foot_row(XX) + dy + 1, 'sp_winterwood', 1.6)
    n = 0
    for row in range(12):
        for k in range(15):
            x = -1 + k * 4.7 + 2.2 * (row % 2) + 1.8 * (_hash(k, row, 41) - .5)
            y = foot_row(x) + dy + 2.0 + row * 2.6 + 1.4 * (_hash(k, row, 42) - .5)
            v = 3.9 - .45 * min(row, 4) + 1.3 * (_hash(k, row, 44) - .4)
            crown(T, x, y, 2.3 + 1.1 * _hash(k, row, 43), 'sp_winterwood', v, 50 + n)
            n += 1
    for x, up, tall in ((10, 1, 11), (21, 2, 7), (30, 2, 11), (44, 1, 13), (62, 1, 10)):
        cypress(T, x, int(foot_row(x)) + dy + 2 + up, tall)


def haze(art):
    """How much of the valley's blue air lies over the wood at each pixel: more the deeper down."""
    deep = YY - (foot_row(XX) + PLAN[art]['fort'] + 5.0) + 2.5 * (vn(XX / 7.0, YY / 2.0, 1.0, 45) - .5)
    return np.round(.6 * np.clip(deep / 16.0, 0, 1) * 12) / 12


# the lamps at the foot of the walls: column, row of the wall's foot, half the width that each washes, the pose when it comes on
LAMPS = [(57, 32, 12, 17), (24, 30, 11, 18), (37, 30, 11, 19), (47, 31, 9, 19), (4, 28, 9, 20), (14, 29, 9, 20)]


def lamplight(T, art, p):
    """Soft floodlight up the walls: an even amber wash, fading toward the top, with no bright heart."""
    dy = PLAN[art]['fort']
    red = T.isa('sp_redfort', 'sp_tile')
    glow = np.zeros((N, N))
    for x, y, r, on in LAMPS:
        k = lamp_at(p, on)
        if k > 0:
            glow = np.maximum(glow, k * ease(1.6 - 1.6 * np.abs(XX - x) / r) * np.clip(1.05 - (y + dy - YY) / 13.0, 0, .9))
    T.lift(red & (T.step > 1), 3.3 * glow)
    for x, y, r, on in LAMPS:                                                 # the lamps themselves, half hidden in the trees
        k = lamp_at(p, on)
        if k > 0:
            for i in (x - 2, x + 4) if r > 9 else (x - 2,):
                if art or not 43 < i < 59:                                    # none close to the friend's face
                    T.dot(i, y + dy + 1, 'sp_lamp', 2.4 + 5.0 * k)


def lamp_at(p, on):
    return float(np.clip((p - on + 1) / 3.0, 0, 1) * np.clip((31.5 - p) / 3.0, 0, 1))


# ---- the light: a strip of cloud in the west takes the sun away and gives it back. Shade climbs the hill, and later the light climbs after it
SHADE = {8: 0, 9: 3, 10: 7, 11: 10, 12: 13, 13: 16, 14: 20, 15: 40}
LIGHT = {26: 0, 27: 4, 28: 8, 29: 12, 30: 16, 31: 22}


def sunlit(art, p):
    """How much of the sun each pixel of the far side has at pose p, 0 to 1, in thirds."""
    dy = PLAN[art]['fort']
    ragged = 2.0 * (vn(XX / 5.0, YY / 2.0, 1.0, 61) - .5) + .035 * (XX - 32)
    h = 35 + dy - YY + ragged                                                 # rows above the foot of the hill
    a, b = (max((v for q, v in t.items() if q <= p), default=0) for t in (SHADE, LIGHT))
    s = np.ones((N, N))
    if p >= 8:
        s = np.clip((h - a) / 2.0 + .5, 0, 1)
    if p >= 26:
        s = np.maximum(s, np.clip((b - h) / 2.0 + .5, 0, 1))
    return np.round(s * 2) / 2


_STILL = {}


def far(art):
    """The view across the valley twice, in the sun and in the shade of the cloud."""
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'sp_lastlight', whole(np.interp(YY, *zip(*SKY[art])), 4))
        sierra(T, art)
        fort(T, art)
        wood(T, art)
        S = T.copy()
        S.lift(S.isa('sp_redfort'), -(2.5 + .25 * np.clip(S.step - 5, 0, 4)))
        S.lift(S.isa('sp_tile'), -1.6)
        S.lift(S.isa('sp_winterwood'), -.9 - .5 * np.clip(S.step - 3, 0, 4))
        _STILL[art] = T, S
    return _STILL[art]


SKY = {True: [(0, 4.2), (6, 5.0), (12, 6.4), (18, 7.4)], False: [(0, 3.7), (12, 4.2), (22, 5.4), (30, 7.2)]}


# ---- the people
def skin(v):
    return dict(s=('sp_skin', v), l=('sp_skin', v + .8), S=('sp_skin', v - .8), n=('sp_skin', v + 1.1), m=('sp_skin', v - 1.7), c=('sp_skin', v - .8), d=('sp_skin', v - 1.6), e=('sp_hair', 0))


PINK = dict(skin(3.3), h=('sp_hair', .4), H=('sp_hair', 2.2), t=('sp_cloth_yellow', 6.4))
FINK = dict(skin(6.9), y=('sp_cloth_yellow', 5.4), Y=('sp_cloth_yellow', 3.8), z=('sp_cloth_yellow', 7.4), h=('sp_hair', 4.0), H=('sp_hair', 5.4), b=('sp_berrywool', 3.6), B=('sp_berrywool', 7.6), C=('sp_berrywool', 5.2))
# the player, looking right: black hair drawn back into a puff with a red tie
PSIDE = ['.....hhhhh...',
         '...hhhHhhHh..',
         '.hh.hhhhhhhH.',
         'hhhthhhhssss.',
         'hhHthhssssll.',
         'hhh.hsSssesl.',
         '.h...sSssssln',
         '.....Sssssss.',
         '......sssssm.',
         '......Ssssl..',
         '.......sss...']
# from behind, the face turned away to the walls
PBACK = ['....hhhhhh...',
         '...hhHhhhHh..',
         '..hhhhhhhhhH.',
         '..hhhtthhhhH.',
         '..hhhhhhhhhs.',
         '..hhhHhhhhls.',
         '...hhhhhhhls.',
         '...hhhhhhsl..',
         '....SshhSs...',
         '.....SsSs....',
         '.....SSSs....']
# the friend, drawn looking right and mirrored: a knitted yellow hat with a violet band and a bobble
FSIDE = ['....BB......',
         '....BB......',
         '...yyyyyy...',
         '..yyYyyYyy..',
         '..zyYyyYyy..',
         '..CCCCCCCC..',
         '..bbbbbbbb..',
         '..HhhSssss..',
         '..HhhSssesl.',
         '..hhSSssssln',
         '..hh.sssssl.',
         '...h.ssssm..',
         '.....Ssss...',
         '.....SSs....']
FBACK = ['....BB......',
         '....BB......',
         '...yyyyyy...',
         '..yyYyyYyy..',
         '..zyYyyYyy..',
         '..CCCCCCCC..',
         '..bbbbbbbb..',
         '..HhhhhhhS..',
         '..Hhhhhhhss.',
         '..Hhhhhhhss.',
         '..HhhhhhhS..',
         '...hhhhhh...',
         '....SSss....',
         '....SSss....']


def limb(T, a, b, c, sleeve, cuff, hand, wide=1.6):
    """An arm from shoulder a over elbow b to wrist c: sleeve (ramp, step), cuff, hand; `hand` None leaves it out. Returns where the hand is."""
    a, b, c = (np.array(q, float) for q in (a, b, c))
    name, v = sleeve
    on = thick(a, b, wide, wide * .9) | thick(b, c, wide * .9, wide * .75)
    T.put(on, name, v)
    up, low = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(up & (shifted(up, 1, 0) | shifted(up, -1, 0)), .8)
    T.lift(low & (shifted(low, 1, 0) | shifted(low, -1, 0)), -1.0)
    d = (c - b) / max(1e-6, np.hypot(*(c - b)))
    T.put(thick(c - d * .3, c, wide * .75, wide * .75), *cuff)
    q = c + d * 1.9
    if hand:
        on = thick(q - d * .5, q + d * .4, wide * .75, wide * .7)
        T.put(on, *hand)
        T.lift(on & ~shifted(on, 0, 1), .6)
    return q


def body(T, pts, name, v):
    """A coat: lit at the right and on the shoulders."""
    on = poly(pts)
    T.put(on, name, whole(v - .8 * (on & ~shifted(on, 1, 0)) + .9 * (on & ~shifted(on, -1, 0)) + .7 * (on & ~shifted(on, 0, 1)), 2))
    return on


def guitar(T, x, y, hum=0):
    """A guitar held aslant, its neck rising to the right: (x, y) is the middle of the lower bout."""
    a = np.array((x, y), float)
    d = np.array((.90, -.436))                                                # along the neck
    q = np.array((.436, .90))                                                 # across it, downward
    lower = np.hypot(*[(XX - a[0]) * u[0] + (YY - a[1]) * u[1] for u in (d, q)]) < 4.9
    b = a + d * 7.2
    upper = np.hypot(XX - b[0], YY - b[1]) < 3.6
    on = lower | upper
    T.put(on, 'sp_honeywood', whole(6.0 + .35 * ((XX - a[0]) * -q[0] + (YY - a[1]) * -q[1]) / 2.0, 2))
    T.put(on & ~shifted(on, 0, -1), 'sp_honeywood', 2.0)
    T.put(on & ~shifted(on, 1, 0), 'sp_honeywood', 3.4)
    T.put(on & ~shifted(on, 0, 1), 'sp_honeywood', 7.6)
    n0, n1 = a + d * 7.0, a + d * 15.6
    T.put(thick(n0, n1, .95, .75), 'sp_darkwood', 2.4)                        # the fingerboard
    for i in range(19):
        z = n0 + (n1 - n0) * i / 18 - q * .75
        T.dot(z[0], z[1], 'sp_darkwood', 6.4)
    h = a + d * 17.8                                                          # the head, bent back a little, with its pegs
    T.put(thick(n1 + d * .6, h, 1.3, 1.4), 'sp_honeywood', 3.4)
    for i, s in ((0, -1), (2, -1), (1, 1)):
        z = n1 + d * (.8 + i) + q * s * 1.75
        T.dot(z[0], z[1], 'sp_cloth_white', 7.6)
    c = a + d * 4.8                                                           # the sound hole
    T.put(np.hypot(XX - c[0], YY - c[1]) < 1.5, 'sp_honeywood', .6)
    z = a - d * 1.2                                                           # the bridge
    T.put(thick(z - q * 1.3, z + q * 1.3, .5, .5), 'sp_honeywood', 1.6)
    if hum:
        z = a + d * 1.0
        T.dot(z[0], z[1] - hum, 'sp_honeywood', 9.6)
    return a, d, q


# the tale by pose. The player: pluck, hark (listens), turn (the peg), glad, lift (the hand goes up), hold, watch (looks round), sour (strikes it), frown
P_AT = {0: 'turn', 1: 'pluck', 2: 'hark', 4: 'turn', 5: 'turn2', 6: 'pluck', 7: 'hark', 8: 'glad', 9: 'lift', 12: 'awe', 14: 'awe2', 22: 'back', 23: 'strike', 24: 'sour', 27: 'frown', 29: 'reach', 30: 'turn2', 31: 'turn'}
F_AT = {0: 'wait', 4: 'wait2', 6: 'wait', 8: 'perk', 11: 'point', 14: 'view', 23: 'side', 24: 'wince', 27: 'grin', 30: 'wait'}
C_AT = {0: 'sit', 6: 'ear', 7: 'sit', 13: 'view', 23: 'sit', 24: 'flat', 28: 'sit'}

COAT, CUFF, HAND = ('sp_cloth_teal', 3.4), ('sp_cloth_teal', 6.0), ('sp_skin', 3.6)


def player(T, art, p):
    x, seat = PLAN[art]['player']
    at = at_pose(P_AT, p)
    y = seat - 13                                                             # the shoulders
    gx, gy = x + 11, seat - 5.4
    # legs over the front of the wall
    T.put(thick((x + 6, seat - 1), (x + 15, seat + .5), 2.4, 2.1) | thick((x + 15, seat + .5), (x + 14.6, seat + 9), 1.9, 1.7), 'sp_denim', 3.4)
    T.put(thick((x + 4, seat), (x + 9, seat + 1.4), 2.4, 2.1) | thick((x + 9, seat + 1.4), (x + 8, seat + 9), 1.9, 1.7), 'sp_denim', 2.4)
    body(T, [(x + 2, seat + 1), (x + 1.6, y + 6), (x + 3, y + 1), (x + 6, y - 1), (x + 12, y - 1), (x + 14.6, y + 1.4), (x + 15, y + 6), (x + 14, seat + 1)], *COAT)
    # the far arm goes under the neck to the pegs, or to a chord nearer the body
    high = at in ('turn', 'turn2', 'pluck', 'hark', 'reach', 'frown')
    end = (x + 24.8, y + 2.6) if high else (x + 20.5, y + 5.4)
    if at == 'turn2':
        end = (end[0], end[1] - .9)
    limb(T, (x + 13.4, y + 2), (x + 19, y + 9.4), end, (COAT[0], 2.6), CUFF, None, 1.6)
    guitar(T, gx, gy, hum=1 if at in ('pluck', 'strike') else 0)
    v = np.array(end) - np.array((x + 19, y + 9.4))
    v = v / np.hypot(*v)
    h = np.array(end) + v * 1.7
    on = thick(h - v * .5, h + v * .8, 1.25, 1.15)
    T.put(on, *HAND)
    T.lift(on & ~shifted(on, 0, 1), .6)
    # the near arm
    sh = (x + 3.6, y + 2.4)
    if at in ('lift',):
        limb(T, sh, (x + 9.8, y + 4.4), (x + 16.0, y - .9), COAT, CUFF, HAND)
    elif at in ('awe', 'awe2'):
        k = 0 if at == 'awe' else 2
        limb(T, sh, (x + 3.0, y + 8), (x + 10.6, y + 5 + k), COAT, CUFF, HAND)
    elif at in ('strike', 'sour'):
        limb(T, sh, (x + 2.6, y + 8.6), (x + 11, y + 9.4), COAT, CUFF, HAND)
    else:
        limb(T, sh, (x + 1.6, y + 8.2), (x + 9.2, y + 7.6 + (1 if at == 'pluck' else 0)), COAT, CUFF, HAND)
    # the head
    if at in ('awe', 'awe2'):
        T.sprite(PBACK, x + 2, y, PINK)
        return
    r = [list(q) for q in PSIDE]
    dx, dy = 0, 0
    if at in ('hark', 'turn', 'turn2', 'pluck', 'reach', 'frown', 'strike'):
        dx, dy = 1, 1
    if at in ('hark', 'glad'):
        r[5][9], r[5][8] = 'd', 'd'
    if at == 'glad':
        r[8][10], r[8][9] = 'm', 'm'
    if at in ('sour', 'frown'):
        r[4][9], r[4][10] = 'd', 'd'
    if at == 'sour':
        r[8][10] = 'm'
        r[9][10] = 'm'
    T.sprite([''.join(q) for q in r], x + 2 + dx, y + dy, PINK)


FCOAT, FCUFF, FHAND = ('sp_berrywool', 4.8), ('sp_berrywool', 7.4), ('sp_skin', 6.9)


def friend(T, art, p):
    """The friend, facing left: hands round one knee, waiting."""
    x, seat = PLAN[art]['friend']
    at = at_pose(F_AT, p)
    y = seat - 13
    T.put(thick((x + 13, seat - .5), (x + 7, seat + 1), 2.4, 2.0) | thick((x + 7, seat + 1), (x + 8, seat + 9), 1.9, 1.7), 'sp_slate', 2.6)
    up = {'wait2': 1}.get(at, 0)
    T.put(thick((x + 13, seat - 1), (x + 5, seat - 3 - up), 2.3, 1.9) | thick((x + 5, seat - 3 - up), (x + 4, seat + 8), 1.8, 1.6), 'sp_slate', 4.0)
    lean = {'wait': 1, 'wait2': 1, 'perk': 0, 'wince': 1}.get(at, 0)
    body(T, [(x + 7, seat + 1), (x + 5.6 + lean, y + 6), (x + 6 + lean, y + 1), (x + 8 + lean, y - 1), (x + 14 + lean, y - 1), (x + 16.6 + lean * .5, y + 2), (x + 17.4, y + 7), (x + 17, seat + 1)], 'sp_berrywool', 3.6)
    sh = (x + 14 + lean, y + 2.6)
    if at in ('wait', 'wait2'):
        limb(T, sh, (x + 13.6, y + 9), (x + 7.6, y + 9.4 - up), FCOAT, FCUFF, FHAND)
    elif at == 'perk':
        limb(T, sh, (x + 13.6, y + 9), (x + 8, y + 7), FCOAT, FCUFF, FHAND)
    elif at in ('point', 'view'):
        if at == 'point':
            limb(T, (x + 8, y + 2.4), (x + 4, y + 1), (x + .5, y - 5), (FCOAT[0], 3.0), FCUFF, FHAND, 1.4)
        limb(T, sh, (x + 14.6, y + 9), (x + 9, y + 10), FCOAT, FCUFF, FHAND)
    elif at == 'side' or at == 'grin':
        limb(T, sh, (x + 13.6, y + 9), (x + 8, y + 9.4), FCOAT, FCUFF, FHAND)
    if at in ('point', 'view'):
        T.sprite(FBACK, x + 5, y, FINK, flip=True)
    else:
        r = [list(q) for q in FSIDE]
        if at in ('wait2', 'wince', 'grin'):
            r[8][8], r[8][7] = 'd', 'd'
        if at == 'grin':
            r[11][9], r[11][8], r[10][10] = 'm', 'm', 'c'
        T.sprite([''.join(q) for q in r], x + 4 + lean, y + (1 if at == 'wince' else 0), FINK, flip=True)
    if at == 'wince':
        limb(T, sh, (x + 18, y + 3), (x + 14.8, y - 2.4), FCOAT, FCUFF, FHAND, 1.5)


CINK = dict(o=('sp_ginger', 5.4), O=('sp_ginger', 3.6), w=('sp_ginger', 9.4), W=('sp_ginger', 7.8), e=('sp_hair', 0), n=('sp_flesh', 5.0), k=('sp_ginger', 2.6), l=('sp_ginger', 6.8))
CAT = {
    'sit': ['.o..o.....',
            '.oOoo.....',
            'ooooOl....',
            'oeoool....',
            'nWooo.....',
            '.wwool....',
            '..woooO...',
            '..wooool..',
            '..woooOOl.',
            '..wooooll.',
            '..wwooOOl.',
            '.wwWoooool'],
    'view': ['..o..o....',
             '..oOOo....',
             '.oooOol...',
             '.oOooOl...',
             '.ooooOl...',
             '..oOol....',
             '..ooool...',
             '.oooooOl..',
             '.ooOoool..',
             '.ooOoooOl.',
             '.ooOooool.',
             '.oooooool.'],
}
CAT['ear'] = ['....o.....', 'oooOoo....'] + CAT['sit'][2:]
CAT['flat'] = ['..........', '..........', '..ooool...', 'OOooooolOO', '.kkoooo...', 'nWoool....'] + CAT['sit'][6:]


def cat(T, art, p):
    x, foot = PLAN[art]['cat']
    at = at_pose(C_AT, p)
    T.sprite(CAT[at], x, foot, CINK)
    for i, v in enumerate((4.4, 5.4, 3.8, 5.4, 3.6)):                         # the tail along the wall
        T.dot(x + 8 + i, foot, 'sp_ginger', v)
    T.dot(x + 12, foot - 1, 'sp_ginger', 5.6)
    T.dot(x + 13, foot - 1, 'sp_ginger', 4.0)


def parapet(T, art):
    """The low wall they sit on: old rubble under a worn coping."""
    y = PLAN[art]['seat']
    T.put(YY >= y, 'sp_drystone', whole(3.3 + 1.4 * (vn(XX / 4.2, YY / 2.6, 1.0, 71) - .5), 2))
    T.put(YY == y, 'sp_drystone', whole(6.0 + .8 * (vn(XX / 5.0, 0 * YY, 1.0, 72) - .5), 2))
    T.put(YY == y + 1, 'sp_drystone', whole(4.6 + .8 * (vn(XX / 5.0, 0 * YY, 1.0, 72) - .5), 2))


def near_sun(p):
    """The sun on this side of the valley: it goes a little before the walls and comes back with them."""
    return at_pose({0: 1.0, 9: .7, 10: .35, 11: 0.0, 27: .3, 28: .65, 29: 1.0}, p)


def scene(p, art):
    p %= BEATS
    T, S = far(art)
    S = S.copy()
    lamplight(S, art, p)
    a, b = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    T.lay(a)
    S.lay(b)
    w = sunlit(art, p)[..., None]
    im = a * w + b * (1 - w)
    g = np.where(T.isa('sp_winterwood'), haze(art), 0)[..., None]
    im = im * (1 - g) + np.array(rgb('#66789A')) * g
    F = Tones()
    parapet(F, art)
    friend(F, art, p)
    cat(F, art, p)
    player(F, art, p)
    F.lift(F.step >= 0, -.7 * (1 - near_sun(p)))
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the alhambra')


if __name__ == '__main__':
    skies = {'last light': [(y, pk.shade('sp_lastlight', float(np.interp(y, *zip(*SKY[False]))))) for y in (4, 24)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
