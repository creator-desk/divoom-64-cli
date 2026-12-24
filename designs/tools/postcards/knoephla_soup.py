"""knoephla-soup: hands snip a rope of dough into a big blue pot of creamy potato soup, and a wooden spoon tries to steal a taste; North Dakota, for January 2028, on a 64x64 LED panel.

The picture. A speckled blue enamel pot stands on a black iron stove, seen a little from above, so that the soup is a wide oval: cream with potato, carrot and parsley, and a few plump dumplings half sunk in it. From the left come the cook's two hands in raspberry sleeves pushed up, one holding a floury rope of dough in an arc, the other scissors with teal handles. From the right comes a brown hand in a green sleeve with a yellow cuff, and a wooden spoon. A calico cat sits on a stool past the stove, under a green lamp, and steam clouds a frosted window with the blue night behind it.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Snip, plop, a ring. The spoon, which has been lying on the rim, lifts and creeps out over the finest dumpling; the scissors swing down and shut on the air before it, and it draws back. The next snip falls while the spoon comes in again, lower down. The cat looks at it out of half-shut eyes and gives it away. The cook's hands stop, think, move over and snip once more: the piece falls beside the finest dumpling and its splash pushes that one into the spoon. The spoon goes off with it, comes back empty with a wiggle, and lies down on the rim.

How the loop closes. The spoon lies empty on the rim at the start and at the end, and lifts again very slowly while the hands go on. Fresh dough sinks, and pieces that went in earlier bob up, crown first; three go in each time round, one is eaten, and others roll under. The rope is paid out of the fist after each snip. The steam climbs by whole repeats.

The face. The same stove from a little lower, with a flatter oval; the window stands at the left edge, the lamp in the right corner. Clock and date stand on plain wall with the light text pair, and nothing changes at x 10-54 above row 28: there the dough hand keeps its row and draws the rope in instead of lifting it.

Sizes. The soup is 50 px across; at 0.28 m that is about 180 px to the metre. The dumplings are 4 to 7 px.

Where it departs from fact. Recipes give a rope half an inch thick and pieces of a quarter to half an inch, 2 px here: the rope is 4 px and the pieces up to 7, so that they can be seen; they do swell as they cook. A true hand would be 15 px wide and is 10 here, so that it hides less. The cat stands further off than its size says. Raw dough is not for tasting, so the spoon gets a cooked one.

New here: the ramps `nd_lampwall`, `nd_enamel` and `nd_cloth_berry`; `pot`, `soup` with `rings`, `floating` (dumplings that rise and sink by a table), `rope`, `blades`, `arm`, `spoon`, `cat` (one drawing, five looks), `window` with fog that spreads and shrinks.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'knoephla-soup'
FRAMES, SPEED = 48, 200
META = {"title": "Knoephla Soup", "category": "creative",
        "description": "Scissors snip a rope of dough into a pot of creamy potato soup on a North Dakota farm stove, and a wooden spoon creeps in for a taste while the cat looks on. "
                       "#northdakota #soup #pixelart"}
# the text pair for dark walls: clock, date
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- made for this design
    'nd_cloth_berry': pk.make_ramp(['#2E0C2C', '#661640', '#A62A5C', '#D85A82', '#F2A0B0', '#FFE4E0']),
    'nd_enamel': pk.make_ramp(['#0C1238', '#1B2E6C', '#2E55A2', '#5E8CCC', '#A9CBE6', '#F4F8F2']),
    'nd_lampwall': pk.make_ramp(['#2C1A28', '#6A4420', '#9C6C24', '#CA9838', '#ECC468', '#FFECB4']),
    # ---- from the opener of the series
    'nd_bluedusk': pk.make_ramp(['#0E1A42', '#1E3468', '#3C5A92', '#6E86B4', '#AFB8CC', '#F2DEC2']),
    'nd_dough': pk.make_ramp(['#80664E', '#B09272', '#D8BE98', '#EEDCBC', '#FAF0DA', '#FFFCF2']),
    'nd_drift': pk.make_ramp(['#4A5C90', '#7288B4', '#A2B4D0', '#CED6E0', '#F0EAE0', '#FFF9EA']),
    'nd_fox': pk.make_ramp(['#2A1420', '#6A2A1E', '#B4501E', '#E4823A', '#F8BE80', '#FFF0D8']),
    'nd_greenhole': pk.make_ramp(['#062420', '#0E4A3C', '#1E7A58', '#4CB07C', '#A0DCA8', '#ECFCDC']),
    'nd_plank': pk.make_ramp(['#24182A', '#4C3030', '#7E5238', '#B07E4E', '#DCB07C', '#F8E2B8']),
    'nd_soup': pk.make_ramp(['#6A4830', '#9C7448', '#CCA468', '#E8CA90', '#F8E6BC', '#FFF8E4']),
    'nd_stove': pk.make_ramp(['#1C1420', '#5A1E22', '#B23C20', '#EC7A2C', '#FCC058', '#FFF2C0']),
    # ---- from France's opener (fr_*), colours unchanged
    'nd_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'nd_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nd_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'nd_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nd_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'nd_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'nd_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nd_steam': pk.make_ramp(['#3A4866', '#66748E', '#98A0AE', '#C8C6C4', '#EAE2D4', '#FFFAEE']),
    'nd_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'nd_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'nd_trim': pk.make_ramp(['#444A6E', '#7C82A0', '#B0B2BE', '#D8D4CC', '#F2EAD8', '#FFFAEC']),
    'nd_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    # ---- from New Hampshire's store (nh_*), colours unchanged
    'nd_castiron': pk.make_ramp(['#0B0A16', '#1A1826', '#2C2A36', '#4E464C', '#8C7468', '#D8BC98']),
})
# drawn in quarter steps
FINE = ('nd_bluedusk', 'nd_drift', 'nd_greenhole',)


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


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the plan of each version. pot: middle and half axes of the soup; foot: the pot's last row; back: the row where the wall ends; D, S: the dough fist and the scissors' fist; fall: rows from the cut to the soup
PLAN = {True: dict(pot=(29, 42, 25, 9.6), foot=61, back=34, D=(17, 21), S=(18, 32), end=33, cat=(52, 17), sy=1.0),
        False: dict(pot=(29, 52, 25, 6.7), foot=66, back=45, D=(14, 33), S=(17, 43), end=44, cat=(53, 28), sy=0.72)}

# ---- the story, pose by pose (32 poses)
# the scissors: how far they stand open (degrees either side), and where their fist is moved to
SNIP = [15, 2, 2, 2, 8, 15, 15, 15, 18, 0, 0, 0, 8, 15, 2, 2, 2, 9, 15, 9, 9, 15, 2, 2, 2, 8, 15, 15, 15, 15, 15, 15]
SHIFT = {6: (0, 2), 7: (1, 3), 8: (2, 5), 9: (3, 6), 10: (3, 6), 11: (2, 5), 12: (1, 3), 13: (0, 1), 18: (-1, 1), 19: (-1, 2), 20: (1, 1), 21: (3, 0), 22: (3, 0), 23: (3, 0), 24: (3, 0), 25: (2, 0), 26: (1, 0)}
LIFT = {5: (0, -1), 6: (0, -1), 7: (-1, -2), 8: (-1, -3), 9: (-1, -3), 10: (-1, -3), 11: (-1, -3), 12: (-1, -2), 13: (0, -1), 18: (0, -1), 19: (0, -1), 20: (1, -1), 21: (3, 0), 22: (3, 0), 23: (3, 0), 24: (3, 0), 25: (2, 0), 26: (1, 0)}         # the dough hand
CUT = (1, 14, 22)                                                     # the poses in which a piece comes off
# the spoon's bowl from the soup's middle, or None when it is out of the picture
SPOON = [(19, 1), (19, 1), (19, 0), (18, -2), (17, -3), (16, -4), (15, -4), (14, -4), (14, -4), (14, -4), (19, -6), (25, -6), (33, -5), None, (31, 5), (25, 5), (20, 5), (17, 4), (16, 4), (16, 4), (16, 4), (16, 4), (16, 4),
         (16, 4), (16, 4), (16, 3), (25, -4), None, None, (26, -7), (25, -4), (23, -7)]
FULL = (25, 26)                                                       # the finest dumpling lies in it
SHOVE = {23: (1, 0), 24: (3, 1)}                                      # the splash pushes that dumpling along
CAT = ['hand'] * 3 + ['spoon'] * 6 + ['wide'] * 3 + ['hand'] * 4 + ['low'] * 9 + ['spoon'] * 2 + ['shut'] * 3 + ['hand'] * 2
# dumplings: place from the soup's middle, which drawing, and how high it floats from a pose on (2 up, 1 its crown, 0 under)
FLOAT = [(9, 0, 'big', {25: 0, 28: 1, 30: 2}), (-9, 4, 'a', {6: 1, 9: 0, 21: 1, 24: 2}), (0, 5, 'b', {}), (-16, -1, 'c', {14: 1, 17: 0, 27: 1, 30: 2}), (-3, -3, 'd', {0: 0, 10: 1, 13: 2, 28: 1, 30: 0}),
         (17, -4, 'e', {}), (4, -5, 'c', {0: 0, 17: 1, 20: 2, 27: 1, 29: 0})]
assert len(SNIP) == len(SPOON) == len(CAT) == BEATS, (len(SNIP), len(SPOON), len(CAT))


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def solid(T, on, name, v, up=0.8, down=0.9):
    """A soft body: lit along its upper edge, darker along the lower one."""
    T.put(on, name, whole(v + up * (on & ~shifted(on, 0, 1)) - down * (on & ~shifted(on, 0, -1)), 2))


def room(T, art):
    """The wall in the lamp's light, and the black iron stove top round the pot."""
    lx, ly = (58, 6) if art else (62, 2)
    d = np.hypot(XX - lx, (YY - ly) * 1.1)
    T.put(YY >= 0, 'nd_lampwall', whole(1.4 + 1.8 * np.clip(1 - d / 42, 0, 1) ** 1.3, 2) if art else whole(1.4 + 1.0 * np.clip(1 - d / 62, 0, 1), 4))
    b = PLAN[art]['back']
    side = 58 + 0.10 * (YY - b)                                             # past the stove's right side: the dim floor and the cat's stool
    T.put(YY >= b, 'nd_lampwall', 0.8)
    T.put(box(61, b, 62, 63), 'nd_timber', 3.4)
    T.put((YY >= b) & (XX <= side), 'nd_castiron', 3.0)
    T.put((YY >= b) & (XX <= side) & (XX > side - 1), 'nd_castiron', 5.0)
    T.put((YY == b) & (XX <= side), 'nd_castiron', 6.0)
    T.put((YY == b + 1) & (XX <= side - 1), 'nd_castiron', 1.6)


def window(T, art, p):
    """A frosted window: blue night behind, ferns of frost in the corners, and the steam's fog that spreads and shrinks."""
    x0, y0, x1, y1, bar = (18, -2, 44, 12, 36) if art else (-3, 3, 7, 24, 20)
    T.put(box(x0 - 2, y0 - 2, x1 + 2, y1 + 2), 'nd_trim', 2.2)
    T.put(box(x0 - 1, y0 - 1, x1 + 1, y1 + 1), 'nd_trim', 1.4)
    on = box(x0, y0, x1, y1)
    T.put(on, 'nd_bluedusk', whole(1.8 + 1.6 * (YY - y0) / (y1 - y0), 4))
    fog = 0.5 + 0.5 * np.cos(2 * np.pi * (p - 12) / BEATS)                    # the steam's breath on the glass, most of it after the busy part
    T.lift(on & (y1 - YY + 3.0 * vn(XX / 5.0, YY / 3.0, 1.0, 9) < 2.0 + (6 if art else 9) * fog), 1.6)
    n = vn(XX * 0.9 + 0.8 * YY, YY * 0.9 - 0.7 * XX, 2.1, 3)
    edge = np.minimum(np.minimum(np.abs(XX - x0), np.abs(XX - x1)), np.abs(YY - y1) * 0.9)
    if art:
        edge = np.minimum(edge, np.abs(XX - bar) + 1)
    T.put(on & (edge < 1.2 + 3.4 * n), 'nd_drift', 1.4)
    T.put(on & (edge < 0.4 + 2.4 * n), 'nd_drift', 2.6)
    T.put(on & (edge < 1.4 * n), 'nd_drift', 3.8)
    if art:
        T.put(box(bar, y0, bar, y1), 'nd_trim', 2.2)
    T.put(box(x0 - 3, y1 + 2, x1 + 3, y1 + 2), 'nd_trim', 3.4)
    T.put(box(x0 - 2, y1 + 3, x1 + 2, y1 + 3), 'nd_lampwall', 1.0)
    return on


def lamp(T, art):
    x, y = (58, 0) if art else (61, 0)
    rows = ['....gg....', '..ggggGG..', '.gggggGGG.', 'gggggggGGG', '.yyyyyyyy.', '...yyyy...'] if art else ['..gggGG.', 'ggggggGG', '.yyyyyy.', '..yyyy..']
    T.sprite(rows, x - len(rows[0]) // 2, y + len(rows) - 1, dict(g=('nd_cloth_green', 5.0), G=('nd_cloth_green', 3.6), y=('nd_lamp', 9.0)))


HEAD = ['o.........k',
        'oo.......kk',
        'opo.www.kpk',
        'ooooowwkkkk',
        'ooooowwkkkk',
        'oEEowwwEEkk',
        'oFFwwwwFFwk',
        '.wwwwnwwww.',
        '.wwwmwmwww.',
        '..wwwwwww..']
BODY = ['..Wwwwwww..',
        '.oowwwwwwk.',
        'ooowwwwwkkk',
        'oowwwwwwkkk',
        'oowwwwwwwkk',
        'ooowwwwwkkk',
        'ooowwWwwkkk',
        '.oowwWwwkk.',
        '.oowwWwwkk.',
        '..wwwWwww..']


def cat(T, art, p):
    """A calico cat on a stool behind the stove. Its eyes follow the hands and the spoon."""
    x, y = PLAN[art]['cat']
    look = CAT[p]
    dy = 1 if look in ('low', 'spoon') else 0
    ink = dict(o=('nd_fox', 5.6), k=('nd_hair', 1.8), w=('nd_wool', 8.4), W=('nd_wool', 6.4), p=('nd_skin', 7.0), n=('nd_skin', 6.0), m=('nd_wool', 5.0))
    h = PLAN[art]['back']
    T.put(box(x - 2, h - 1, 63, h), 'nd_timber', whole(6.4 - 2.6 * (YY == h), 2))
    T.sprite(BODY, x, y + 16, ink)
    rows = [list(r) for r in HEAD]
    for c in (1, 7):
        for i in (0, 1):
            left = i == 0
            a, b = {'hand': ('e' if left else 'g', 'g'), 'spoon': ('g', 'e' if left else 'g'), 'low': ('d', 'e' if left else 'g'), 'wide': ('e' if left else 'g', 'e' if left else 'g'), 'shut': (None, 'd')}[look]
            rows[5][c + i], rows[6][c + i] = a or rows[4][c + i], b
    ink.update(e=('nd_hair', 0.0), g=('nd_greenhole', 7.6), d=('nd_hair', 3.0))
    T.sprite([''.join(r) for r in rows], x - (1 if look == 'low' else 0), y + 9 + dy, ink)


def pot(T, art):
    """A blue enamelled pot seen a little from above: a pale inner wall, a dark rim, speckles, one handle in sight."""
    x, y, a, b = PLAN[art]['pot']
    f = PLAN[art]['foot']
    d = np.hypot((XX - x) / (a + 2.2), (YY - y) / (b + 2.0))
    half = np.where(YY < y, 0, a + 1.6 - 1.6 * np.clip((YY - y - b * 0.4) / (f - y), 0, 1))
    e = 0.42 * b                                                          # the foot is seen from lower down than the soup, so its curve is flatter
    on = (YY >= y) & (YY < f) & (np.abs(XX - x) <= half) & ((YY <= f - e) | (np.hypot((XX - x) / (a + 0.6), (YY - f + e) / e) <= 1))
    T.put(np.hypot((XX - x) / (a + 4.5), (YY - f + 1.6) / (e + 0.6)) <= 1, 'nd_castiron', 4.6)
    T.put(np.hypot((XX - x) / (a + 3.6), (YY - f + 0.6) / (e + 0.6)) <= 1, 'nd_castiron', 1.0)
    u = (XX - x) / a
    T.put(on, 'nd_enamel', whole(3.6 + 1.2 * np.exp(-((u - 0.45) / 0.18) ** 2) - 2.2 * np.clip(np.abs(u + 0.1) - 0.55, 0, 1) - 0.09 * np.clip(YY - y - b, 0, 20), 2))
    for i, j in ((-19, 5), (-9, 2), (3, 5), (10, 3), (-13, 7), (18, 1), (-2, 8)):
        if on[round(y + b + 2 + j) % N, x + i] and y + b + 2 + j < N:
            T.dot(x + i, y + b + 2 + j, 'nd_enamel', 7.0)
    # the handle at the right
    hx, hy = x + a + 2, y + b * 0.9
    T.put(thick((hx - 2, hy), (hx + 4, hy + 1), 1.3, 1.3) | thick((hx + 4, hy + 1), (hx + 4, hy + 4), 1.3, 1.3) | thick((hx + 4, hy + 4), (hx - 2, hy + 5), 1.2, 1.2), 'nd_enamel', 3.0)
    T.put(d <= 1.0, 'nd_enamel', whole(2.0 + 1.5 * (YY > y), 2))
    T.put(np.hypot((XX - x) / (a + 1.3), (YY - y) / (b + 1.2)) <= 1, 'nd_enamel', whole(np.where(YY < y, 7.6, 6.4), 2))


def soup(T, art, p, rings):
    """Creamy soup: a wide oval, paler toward us, with potato, carrot and parsley, and rings where something fell in."""
    x, y, a, b = PLAN[art]['pot']
    k = PLAN[art]['sy']
    d = np.hypot((XX - x) / a, (YY - y) / b)
    on = d <= 1
    v = 5.0 + 0.5 * np.clip((YY - y) / b, -1, 1) + 1.2 * (vn(XX / 6.0, YY / 2.4 / k, 1.0, 12) - 0.5) - 1.6 * (d > 0.93) * (YY < y) - 0.8 * (YY < y - b + 2.6)
    T.put(on, 'nd_soup', whole(v, 2))
    for u, w in ((-22, 1), (-5, 2), (13, 6), (10, -6), (-12, -5)):
        T.sprite(['ll.', 'lhh', '.Sh'], round(x + u), round(y + w * k) + 1, dict(l=('nd_paint_yellow', 8.8), h=('nd_paint_yellow', 7.8), S=('nd_paint_yellow', 6.2)))
    for i, (u, w) in enumerate(((-12, 2), (3, 1), (20, 2), (-5, -5), (6, 7), (-19, -3), (-6, 7))):
        T.sprite(['cc', 'Cc'] if i % 3 else ['.cc', 'cCc'], round(x + u), round(y + w * k), dict(c=('nd_stove', 6.4), C=('nd_stove', 5.6)))
    for i, (u, w) in enumerate(((-7, 2), (9, -3), (15, 1), (-16, 4), (2, -2), (-10, -6), (4, 4), (-1, 3), (21, -2))):
        T.dot(x + u, y + w * k, 'nd_greens', 4.4)
        if i % 2:
            T.dot(x + u + 1, y + w * k - (i % 3 == 0), 'nd_greens', 5.4)
    for u, w, age in rings:
        r = (2.6, 4.6, 6.6, 8.6)[age]
        e = np.hypot((XX - x - u) / r, (YY - y - w * k) / (r * 0.42))
        T.lift(on & (np.abs(e - 1) < 0.24), 1.6 - 0.35 * age)
        T.lift(on & (e < 0.72), -0.9 + 0.2 * age)
    return on


DUMP = {'big': ['.lllll.', 'lllllss', 'llsssss', 'ssssSS.', '.SSS...'],
        'a': ['llll.', 'lllss', '.ssSS'],
        'b': ['.lll', 'llls', 'lssS', 'SSS.'],
        'c': ['lll.', 'llss', '.SSS'],
        'd': ['.llll', 'lllsS', 'SSS..'],
        'e': ['lll..', 'lllss', 'ssssS', '.SSS.']}
DOUGH = dict(l=('nd_dough', 8.6), s=('nd_dough', 6.6), S=('nd_dough', 3.4))


def level(plan, p):
    """How high a dumpling floats at a pose; the table holds from one entry to the next, round the loop."""
    if not plan:
        return 2
    ks = sorted(plan)
    return plan[max([k for k in ks if k <= p], default=ks[-1])]


def floating(T, art, p, on):
    x, y, _, _ = PLAN[art]['pot']
    k = PLAN[art]['sy']
    for u, w, kind, plan in FLOAT:
        h = level(plan, p)
        if not h:
            continue
        rows = DUMP[kind]
        if kind == 'big':
            u, w = u + SHOVE.get(p, (0, 0))[0], w + SHOVE.get(p, (0, 0))[1]
        n = len(rows) - 1 if h == 2 else 2
        foot = round(y + w * k) + 1 - (0 if h == 2 else 1)
        M = Tones()
        m = M.sprite(rows[:n], round(x + u) - 3, foot, DOUGH)
        T.lift(shifted(m, 0, 1) & on & ~m, -2.0)
        ink = DOUGH if h == 2 else dict(l=('nd_dough', 6.6), s=('nd_soup', 6.6), S=('nd_soup', 6.0))
        T.sprite(rows[:n], round(x + u) - 3, foot, ink)


def bow(pts, n=40):
    """Points along a smooth curve through four control points."""
    t = np.linspace(0, 1, n)[:, None]
    a, b, c, d = (np.array(q, float) for q in pts)
    return (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d


GRIP = ['..llll.....',
        '.lssslll.l.',
        'lsssslslslt',
        'sssssSsSsSs',
        'sssssSsSsSs',
        'SssssSsSsSs',
        '.SsssttttS.',
        '..SSstttt..']
FIST = ['.....HHHH...',
        '...llHttH...',
        '.lllssttHH..',
        'lssssSSttHH.',
        'lssslslsSHHH',
        'sssslslsHHH.',
        'SsssSsSsHH..',
        '.SssSsSHHH..',
        '..SS.SH..H..',
        '......HHH...']
COOK, TASTER = 7.0, 3.2


def rope(T, art, p):
    """The rope of dough: out of the fist, up in an arc and down to its free end; returns the end's middle."""
    q = PLAN[art]
    dx, dy = LIFT.get(p, (0, 0))
    x, y = q['D'][0] + dx, q['D'][1] + (dy if art else 0)                 # on the face the hand keeps its row and only draws the rope in: it stays below row 28
    since = min((p - c) % BEATS for c in CUT)
    short = 4 if since < 3 else 2 if since == 3 else 1 if since == 4 else 0
    ex, ey = 30 + dx, q['end'] + dy - short
    P = bow([(x + 3, y + 0.5), (x + 8, y - (6 if art else 4)), (ex - 1.5, y - (6 if art else 4)), (ex, ey)])
    on = np.zeros((N, N), bool)
    for i, (a, b) in enumerate(P):
        r = 2.0 + 0.36 * np.sin(i / 3.6 + 1.4) + 0.2 * np.sin(i / 1.7)
        on |= np.hypot(XX - a, YY - b) <= r
    on &= YY <= ey + 0.5
    on &= shifted(on, 1, 0) | shifted(on, -1, 0)                              # no lone pixel on the arc
    solid(T, on, 'nd_dough', 7.6, 1.4, 0)
    T.lift(on & ~shifted(on, -1, 0), -1.8)
    T.lift(on & ~shifted(on, 0, -1), -2.2)
    return ex, ey


def arm(T, a, b, art, split):
    """The cook's arm: a raspberry sleeve pushed up, its cuff, and a bare forearm. split: where the sleeve ends, 0 to 1."""
    c = (a[0] + (b[0] - a[0]) * split, a[1] + (b[1] - a[1]) * split)
    solid(T, thick(c, b, 2.5, 2.3), 'nd_skin', COOK - 0.3)
    on = thick(a, c, 4.2, 3.5)
    solid(T, on, 'nd_cloth_berry', 4.2)
    ln = np.hypot(b[0] - a[0], b[1] - a[1])
    along = ((XX - a[0]) * (b[0] - a[0]) + (YY - a[1]) * (b[1] - a[1])) / ln
    T.put(on & (np.floor(along) % 4 == 1), 'nd_cloth_berry', 6.2)
    T.put(on & (along > ln * split - 0.6), 'nd_cloth_berry', 7.4)


def blades(T, px, py, deg, half, front):
    """One blade of the scissors from the pivot; front: the upper one."""
    t = np.radians(deg + (-half if front else half))
    tip = (px + 10 * np.cos(t), py + 10 * np.sin(t))
    on = thick((px, py), tip, 1.15, 0.6)
    T.put(shifted(on, 0, 1), 'nd_steel', 2.6 if front else 2.0)
    T.put(on, 'nd_steel', 8.6 if front else 7.0)


def tongs(p, art):
    q = PLAN[art]
    dx, dy = SHIFT.get(p, (0, 0))
    return q['S'][0] + dx, q['S'][1] + (dy if art else round(dy * 0.6))


DEG = -14


def fall(T, art, p):
    """The piece that was cut off, on its way down; returns the rings it leaves."""
    q = PLAN[art]
    rings = []
    x, y, _, _ = q['pot']
    for c in CUT:
        age = (p - c) % BEATS
        dx = LIFT.get(c, (0, 0))[0]
        u, w = 30 + dx - x, -2
        a, b = q['end'] + (1 if art else 0), y + w * q['sy']
        if age < 2:
            r = round(a + (b - a) * (0.15 if age == 0 else 0.62))
            T.sprite(['.ll.', 'llls', 'lsss', '.sS.'], 29 + dx, r + 1, DOUGH)
        elif age < 6:
            rings.append((u, w, age - 2))
            if age == 2:
                for i, j in ((-4, -3), (4, -4), (6, -1), (-5, 0)):
                    T.dot(30 + dx + i, round(b) + j, 'nd_soup', 8.6)
    return rings


BOWL = ['..lllll...',
        '.lddddllw.',
        'lddddddlww',
        'WwddddlwW.',
        '.WWwwwWW..',
        '...DDD....']


def spoon(T, art, p):
    """A wooden spoon in the taster's hand: bowl, handle, brown fist, green sleeve."""
    s = SPOON[p]
    if s is None:
        return
    q = PLAN[art]
    x, y = q['pot'][0] + s[0], q['pot'][1] + s[1] * (1 if art else 0.8)
    x, y = round(x), round(y)
    g = (x + 12, y + 3)
    on = thick((x + 3, y + 0.4), (x + 20, y + 5.6), 0.9, 1.1)
    T.put(on, 'nd_plank', whole(4.6 + 2.0 * (on & ~shifted(on, 0, 1)), 2))
    T.sprite(BOWL, x - 5, y + 3, dict(l=('nd_plank', 7.6), w=('nd_plank', 6.4), W=('nd_plank', 4.0), d=('nd_plank', 5.0), D=('nd_plank', 2.6)))
    if p in FULL:
        T.sprite(DUMP['big'][:4], x - 5, y, DOUGH)
    arm_ = thick((g[0] + 5, g[1] + 1), (g[0] + 16, g[1] + 5), 3.3, 4.2)
    solid(T, arm_, 'nd_cloth_green', 4.6)
    T.put(arm_ & (XX - g[0] < 7), 'nd_paint_yellow', 5.4)
    T.sprite(['.lllll..', 'lllsssl.', 'sSsSsSss', 'sSsSsSss', 'sSsSsSss', '.ttttss.'], g[0] - 3, g[1] + 3, dict(l=('nd_skin', TASTER + 1.0), s=('nd_skin', TASTER), S=('nd_skin', TASTER - 0.9), t=('nd_skin', TASTER + 0.5)))


def steam(im, p, x, foot, high, half, seed_, much, keep, art):
    """A soft curl of steam over (x, foot) that climbs by whole periods, so that it closes with the loop; it stays off the pixels in `keep`."""
    up = foot - YY
    n = pvn((YY + 12 * p / BEATS) / 4.0, (XX - x + 0.4 * up) / 2.4 + 20, 3, seed_)
    mid = x + 1.6 * np.sin(up / 4.6 + 2 * np.pi * p / BEATS + seed_)
    a = np.exp(-((XX - mid) / (half + 0.10 * np.clip(up, 0, 20))) ** 2) * (0.35 + 1.0 * n) * np.clip((up + 1) / 3, 0, 1) * np.clip((high - up) / (high * 0.6), 0, 1)
    if not art:
        a = a * np.where((XX >= 9) & (XX <= 55), np.clip((YY - 28) / 6.0, 0, 1), 1)
    a = np.round(np.clip(a * much, 0, 0.6) * 10) / 10
    a[(up < 0) | keep] = 0
    im += (colours('nd_steam', 6.6 + 0 * XX) - im) * a[..., None]


def lamplight(im, art):
    """The lamp's warm light, falling off with distance, in proportion to each pixel."""
    lx, ly = (58, 4) if art else (62, 2)
    r = np.hypot(XX - lx, YY - ly)
    k = (np.round(np.clip(1.0 - r / 62.0, 0, 1) * 12) / 12 * 0.11) * (1 - 0.7 * im.max(2) / 255.0)
    return im * (1 + k[..., None] * np.array([1.2, 0.8, 0.2]))


def scene(p, art):
    p %= BEATS
    q = PLAN[art]
    T = Tones()
    room(T, art)
    window(T, art, p)
    lamp(T, art)
    cat(T, art, p)
    pot(T, art)
    U = Tones()
    rings = fall(U, art, p)
    on = soup(T, art, p, rings)
    floating(T, art, p, on)
    base = T.copy()
    x, y = q['D'][0] + LIFT.get(p, (0, 0))[0], q['D'][1] + (LIFT.get(p, (0, 0))[1] if art else 0)
    sx, sy = tongs(p, art)
    px, py = sx + 5, sy - 1.6
    spoon(T, art, p)
    blades(T, px, py, DEG, SNIP[p], False)
    arm(T, (-6, y - (9 if art else 3)), (x - 3, y), art, 0.62)
    rope(T, art, p)
    T.sprite(GRIP, x - 5, y + 4, dict(l=('nd_skin', COOK + 1.0), s=('nd_skin', COOK), S=('nd_skin', COOK - 1.4), t=('nd_skin', COOK + 0.5)))
    blades(T, px, py, DEG, SNIP[p], True)
    for n, name in enumerate(U.names):
        T.put((U.name == n), name, U.step)
    arm(T, (-7, sy - (3 if art else 1)), (sx - 3, sy), art, 0.60)
    T.sprite(FIST, sx - 5, sy + 5, dict(l=('nd_skin', COOK + 1.0), s=('nd_skin', COOK), S=('nd_skin', COOK - 1.4), t=('nd_skin', COOK + 0.5), H=('nd_cloth_teal', 4.6)))
    keep = (T.name != base.name) | (T.step != base.step)
    im = np.zeros((N, N, 3))
    T.lay(im)
    f = q['pot'][1] - 2
    for x_, h, w, s, m in ((44, 40, 2.6, 2, 0.62), (24, 40, 2.4, 5, 0.40), (12, 34, 2.2, 7, 0.40)) if art else ((48, 26, 2.4, 2, 0.5), (4, 44, 2.6, 5, 0.5), (38, 24, 2.0, 7, 0.35)):
        steam(im, p, x_, f, h, w, s, m, keep, art)
    return lamplight(im, art)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'knoephla')


if __name__ == '__main__':
    skies = {'kitchen wall': [(y, pk.shade('nd_lampwall', s)) for y, s in ((4, 2.0), (25, 3.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
