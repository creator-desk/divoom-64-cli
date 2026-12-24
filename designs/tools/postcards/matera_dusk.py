"""matera-dusk: small falcons fly home to an old wall above the stacked cave houses of Matera at dusk, and the windows of the town come on one by one; Italy, for 25 May 2028, on a 64x64 LED panel.

The picture. The Sassi of Matera in the last rose light, seen across a gully: four depths of pale stone houses stand on each other like steps, mauve far up against the sky and honey-coloured near us, with flat roofs, a few tiled ones, outside stairs, and dark cave mouths in the raw rock at the foot. The light comes low from the left: roof edges and fronts are lit, right-hand sides lie in plum shade. At the right, a few steps away, rises an old wall with caper plants and holes where stones have fallen out, and lesser kestrels live in the holes.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A falcon glides home and throws up its wings before its hole: a hen's head already looks out of it. It turns away, wheels round over the roofs, growing smaller and larger again, and tries once more. The hen draws in to make room, it slips inside, and window after window lights in the town, as if the birds switched them on. Then two heads look out of one hole. Farther off other falcons slip into walls of the town, and a window follows each of them, too.

How the loop closes. The falcon drops out of the hole again in full view and flies the round that brings it back to where it began; the far birds come out of the walls they went into. Behind them the windows go dark one at a time, each over three poses, while others stay lit all evening. No bird and no lamp appears or vanishes in one step.

Facts and sources, for shape and habit only. The Sassi are houses dug into and built out from soft calcarenite, locally called tufo, on the slope of a ravine, and streets run over the roofs of other houses (UNESCO World Heritage Centre: The Sassi and the Park of the Rupestrian Churches of Matera; Wikipedia: Sassi di Matera). Matera has a colony of about a thousand pairs of lesser kestrels, which nest in cavities of roofs and walls in the old town (Ibis, Wiley Online Library). Their wings measure about 70 cm across (a wildlife rescue association in Matera, associazionecerm.it). Departures: the old wall and its view are invented; church and bell tower are left out; many real birds spend the night together in tall trees, not in the holes; windows light and go dark within seconds.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'matera-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Falcons over Matera", "category": "creative",
        "description": "Pale cave houses stand on each other like steps in the rose dusk of Matera. A small falcon comes home and finds a head looking out of its hole. It wheels round and tries again, the other makes room, and windows light one by one. "
                       "#matera #falcon #pixelart"}
# the series' text pairs: light for evening, dusk, night and lamplight; dark for gold skies, pale mornings and lit walls
TEXT = ('#0A1844', '#4A0C28')
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this design
    'it_farstone': pk.make_ramp(['#3A2C5C', '#5E4678', '#8C6690', '#B88A9C', '#DEB0A4', '#F8D8B8']),  # far stone houses in the last rose light: violet slate (0-2), mauve rose (4-6), pale peach (8-10)
    'it_kestrel': pk.make_ramp(['#1C1022', '#4A2228', '#8A4028', '#BC6636', '#E29C5C', '#F8D8A0']),  # the chestnut back of a small falcon: near black (0), russet (3-5), pale rufous (8)
    'it_kestrelbuff': pk.make_ramp(['#3A2434', '#7A5448', '#B88C60', '#DEB87C', '#F6DEAA', '#FFF6DC']),  # its buff breast and pale underwing: umber (0-1), tan (4), cream (8-10)
    'it_kestrelgrey': pk.make_ramp(['#14142C', '#2E3658', '#506488', '#7E94B0', '#B2C2D0', '#E6EEF0']),  # its blue-grey head and tail: ink (0-1), slate blue (3-5), pale grey (8)
    'it_nearwall': pk.make_ramp(['#1E1430', '#40284A', '#6E4A5C', '#9C7068', '#D2A080', '#F8D8AA']),  # an old wall close to us in the shade of dusk: plum ink (0-1), rose brown (4), warm edge light (8-10)
    # ---- the series' own, from dolomites_meadow.py
    'it_dandelion': pk.make_ramp(['#44481E', '#8A6C18', '#D09414', '#F6C420', '#FFE250', '#FFF6B0']),
    'it_tufa': pk.make_ramp(['#38284A', '#6E4E5E', '#A67E70', '#D2AA84', '#EED0A2', '#FFF0D0']),
    'it_tile': pk.make_ramp(['#3A1C34', '#6E3440', '#A65440', '#CE7C54', '#EAAA7E', '#FCDCB6']),
    'it_umbrellapine': pk.make_ramp(['#0E1E2C', '#1A3A3A', '#34583A', '#64803E', '#AAA650', '#F0D488']),
    'it_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'it_dusk': pk.make_ramp(['#221E4C', '#463A78', '#7E5694', '#C07E92', '#EEB08C', '#FFE2B0']),
})
# drawn in quarter steps
FINE = ('it_dusk',)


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


# ---- the falcons, drawn by hand. c chestnut back, C lit back, g and G grey-blue head, band and tail, k dark flight feathers, K their paler shade, b and B buff breast and underwing, T dark band at the tail's end, e eye, y bill and feet, h the hen's bars
BIRD = {
    'glide': ['k.................',
              'kk................',
              '.kkk.........k....',
              '.Kkkkg......kk....',
              '..KKkkgg...kKk....',
              '...KKkggc.kKKb....',
              '.....KggcccKBb....',
              '.......gcCCcBBGG..',
              '.TGgggcccCCCcGGeg.',
              'TGGgg..bbBBBbbGgy.',
              '.........bbBBb....'],  # flying right, both wings up
    'press': ['..............GG..',
              'Tgg.......cccGGeg.',
              'TGGggcccccCCCcGgy.',
              '.Tg.ggccCCCCCbb...',
              '......gcccCcbBb...',
              '.....kggccc.bBK...',
              '....kkKggc...KKk..',
              '...kkKKg......kk..',
              '..kkkK.........k..',
              '.kkk..............',
              'kk................'],  # the downstroke, the near wing pushed down and back
    'bank': ['.......kkk.....GG.',
             '....kkkkggcc..GGeg',
             '..kkkKKgccccccGGgy',
             '.kkkK..gcccCCccb..',
             'kk......ccCCCccg..',
             'k......gcccccccgg.',
             '.....gGgg...cccgK.',
             '...gGGg......cgKK.',
             '.TGGg.........gKk.',
             'TTG...........Kkk.',
             '.T............kk..',
             '..............k...',
             '.............k....'],  # seen from above in a turn, both wings swept back
    'away': ['kk.................',
             '.kkk...........kk..',
             '..kkkg..GG...gkkkk.',
             '...kKKgcGGccgKKk.kk',
             '....KKgccCcccgK....',
             '......ggcCccg......',
             '........gGg........',
             '........gGg........',
             '........gGg........',
             '........TTT........'],  # from behind, one wing higher than the other
    'brake': ['...kk.......k..',
              '...kkk.....kk..',
              '...kKkk...kKk..',
              '....KKkg.kKKb..',
              '....gKKgckKBb..',
              '.....gggccBbGG.',
              '......gcCCcGGeg',
              '......ccCCcbGgy',
              '.....cccCBBBb..',
              '....gccbBBBb...',
              '...gGg.bbBbyy..',
              '..gGGg...b..y..',
              '.TGGg..........',
              'TTTg...........',
              '.TT............'],  # before the hole: wings thrown up, tail down, feet forward
    'drop': ['...........kk..',
             '........kkkkTT.',
             '......kkkKgGT..',
             '.....kKKggGg...',
             '....gKggcGg.k..',
             '....ggcccc.kk..',
             '..GGcccCcgkk...',
             '.GGGcCCCcgKk...',
             'geGgbbCccgKk...',
             'ygGbBBbb.gk....',
             '..bbbb....k....'],  # leaving to the left: head first, wings half shut
    'cling': ['.....kgcGG',
              '....kgcCCG',
              '....kgcCcb',
              '...kkgccbb',
              '...kgccbbb',
              '..kk.gGb.y',
              '.kk.gGg...',
              '...gGg....',
              '...TT.....'],  # on the sill, its head already in the dark
    'tail': ['...kc',
             '..kkc',
             '.kgGg',
             'TGg..',
             'T....'],  # only tail and wing tips are left outside
    'peek': ['..GGG..',
             '.GGGGg.',
             '.GGGGg.',
             'ygbkGg.',
             '..Bbgc.',
             '..BBbcc',
             '..bBbcc'],  # a head in a hole, looking out to the left
    'hen': ['..GhG..',                                                      # the same for the hen
            '.GGGhg.',
            '.GGGGg.',
            'ygbkGg.',
            '..Bbgh.',
            '..BBbcc',
            '..bBbhc'],
    'mid1': ['k..........',
             'kkk.....k..',
             '.kKg...kk..',
             '..Kggc.Kb..',
             '....ccCcbGG',
             'TGggcCCcbGy',
             'T....bbb...'],  # farther off: wings up
    'mid2': ['.........GG',
             'TGggcccCcGy',
             '.T..gccCb..',
             '...kgcc.K..',
             '..kkKg..kk.',
             '.kkk.....k.',
             'kk.........'],  # wings down
    'mid3': ['...kkk..GG.',
             '.kkKgccGGGy',
             'kk..cCCcc..',
             'k..gccCcg..',
             '.gGg..cgK..',
             'TG.....Kk..',
             'T......k...',
             '......k....'],  # turning
    'far1': ['k......k',
             'kk....k.',
             '.kkc.kk.',
             '..kccc..',
             'TggcCcG.'],  # far off
    'far2': ['..k.....',
             '..kkc...',
             '...kccG.',
             '.ggcCcG.',
             'T.kkc...',
             '.kk.....',
             'kk......'],
    'far3': ['kk...G',
             '.kkcCG',
             '..cCc.',
             '.gck..',
             'T..k..',
             '...k..'],
}
INK = dict(c=('it_kestrel', 5.2), C=('it_kestrel', 6.6), g=('it_kestrelgrey', 4.4), G=('it_kestrelgrey', 6.6), k=('it_kestrel', .3), K=('it_kestrelgrey', 2.2), b=('it_kestrelbuff', 5.6), B=('it_kestrelbuff', 8.0),
           T=('it_kestrelgrey', .4), e=('it_kestrel', 0), y=('it_dandelion', 6.6))


# ---- the plan of each version

# sky: steps by row; tier: how many rows each depth of the town lies lower than in the art, from the skyline to the caves
PLAN = {
    True: dict(sky=[(0, 1.6), (7, 3.2), (13, 5.4), (19, 8.0), (26, 9.0)], tier=(0, 0, 0, 0, 0)),
    False: dict(sky=[(0, 0.9), (12, 2.0), (25, 3.4), (29, 5.4), (33, 7.4), (40, 9.0)], tier=(17, 15, 12, 9, 7)),
}


def at_pose(table, p):
    """The last entry of a {pose: value} table at or before pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the town: five depths, drawn from the back. A house: first and last column of its front, row of its roof, columns of its shaded side at the right, tone, roof (f flat, t tiles, v round vault)
TOWN = [
    [(0, 5, 20, 1, .0, 'f'), (6, 9, 17, 1, .5, 'f'), (10, 14, 18, 0, -.4, 't'), (14, 18, 14, 1, .3, 'f'), (19, 22, 11, 1, .6, 'f'), (23, 29, 10, 2, .3, 'f'), (31, 35, 12, 1, .5, 'f'),
     (36, 40, 14, 1, -.2, 'f'), (41, 47, 16, 1, .4, 't'), (48, 52, 15, 1, .0, 'f'), (53, 63, 19, 0, .3, 'f')],
    [(0, 3, 27, 1, .2, 'f'), (4, 10, 24, 2, .7, 'f'), (12, 16, 22, 1, -.1, 'f'), (17, 23, 19, 2, .8, 't'), (25, 29, 16, 1, .2, 'f'), (30, 36, 20, 2, .9, 'f'), (38, 43, 21, 1, .0, 'v'), (44, 50, 24, 2, .6, 'f'),
     (52, 63, 26, 0, .1, 'f')],
    [(0, 5, 33, 2, .8, 'f'), (7, 13, 30, 1, .1, 't'), (14, 19, 28, 2, 1.0, 'f'), (21, 26, 25, 2, .4, 'f'), (28, 34, 28, 2, .9, 'v'), (36, 41, 27, 1, .3, 'f'), (42, 63, 31, 1, .8, 'f')],
    [(0, 8, 40, 2, .5, 'f'), (10, 14, 37, 2, 1.2, 'f'), (16, 23, 34, 2, .6, 'f'), (25, 29, 37, 1, .1, 't'), (30, 37, 35, 2, 1.2, 'f'), (39, 46, 38, 2, .5, 'f'), (47, 63, 40, 0, .9, 'f')],
]
STONE = [('it_farstone', 4.6), ('it_tufa', 3.5), ('it_tufa', 4.0), ('it_tufa', 4.5)]
DEEP = [8, 11, 11, 12]                     # how far down a front is painted


def house(T, tier, d, x0, x1, top, side, tone, roof):
    """One house: a front that darkens toward its foot, a side in violet shade, a light edge along the roof."""
    name, base = STONE[tier]
    y = top + d
    foot = y + DEEP[tier]
    grain = .5 * (vn(XX / 2.6, YY / 1.6, 1.0, 40 + tier) - .5)
    front, flank = box(x0, y, x1, foot), box(x1 + 1, y + (tier > 1), x1 + side, foot)
    if roof == 'v':
        c, r = (x0 + x1) / 2, (x1 - x0 + 1) / 2
        front = box(x0, y, x1, foot) & (YY >= y + r * .55 * (1 - np.sqrt(np.clip(1 - ((XX - c) / r) ** 2, 0, 1))))
    v = base + tone - .13 * (YY - y) + grain
    T.put(front, name, whole(v, 2))
    T.put(flank, name, whole(base - 2.2 - .08 * (YY - y), 2))
    rim = front & ~shifted(front, 0, 1)
    if roof == 't':
        T.put(box(x0 - (tier > 1), y - 1, x1 + side, y - 1), 'it_tile', 5.6 - (tier == 0))
        T.put(box(x0 + 1, y - 2, x1 + side - 1, y - 2), 'it_tile', 6.8 - (tier == 0))
        T.put(rim, name, base - 1.2)
    else:
        T.put(rim, name, base + 2.4 + tone * .5)
        if roof == 'f' and tier > 1:                                          # the flat roof itself, seen a little from above
            T.put(box(x0 + 1, y - 1, x1 + side, y - 1), name, base + .6)


def rock(T, art):
    """The raw rock under the lowest houses, the caves in it, the path along them and the dark ravine."""
    d = PLAN[art]['tier'][4]
    top = curve([(0, 47), (8, 45), (15, 46), (24, 44), (33, 46), (41, 45), (50, 47), (63, 48)], XX) + d
    T.put(YY >= top, 'it_tufa', whole(3.5 + 1.5 * (vn(XX / 4.0, YY / 2.2, 1.0, 60) - .5) - .10 * (YY - top), 2))
    T.put((YY >= top) & (YY < top + 1), 'it_tufa', 6.0)
    for x, y, rows in CAVES:
        on = T.sprite(rows, x, y + d, {'#': ('it_nearwall', 1.0), '+': ('it_nearwall', 2.0)})
        T.put(shifted(on, 1, 0) & ~on, 'it_tufa', 5.6)
        T.put(shifted(on, 0, -1) & ~on & (YY < y + d - 2), 'it_tufa', 2.2)
    low = curve([(0, 54), (12, 53), (26, 54), (40, 53), (63, 55)], XX).round() + d
    T.put(YY >= low, 'it_tufa', 5.6)
    T.put(YY >= low + 1, 'it_nearwall', whole(2.6 + 1.6 * (vn(XX / 3.0, YY / 1.7, 1.0, 61) - .5) - .16 * (YY - low), 2))
    for x, y, w in ((3, 58, 5), (13, 57, 4), (22, 59, 6), (34, 57, 5), (41, 60, 5), (8, 62, 6), (29, 62, 5)):
        bush = ((XX - x) / w) ** 2 + ((YY - y - d) / 2.2) ** 2 < 1
        T.put(bush, 'it_umbrellapine', whole(2.4 + 1.6 * (bush & ~shifted(bush, 0, 1)) + (vn(XX, YY, 1.4, 62) - .5), 2))


# cave mouths: first column, foot row, and the opening by hand (+: a little light just inside)
CAVES = [(1, 52, ['..###..', '.#####.', '######+', '######+', '#####++']), (12, 52, ['.##.', '###+', '##++']), (19, 52, ['....###..', '..######.', '.#######.', '#######++', '#######++', '######+++']), (32, 51, ['##.', '##+', '##+']),
         (38, 52, ['..###...', '.#####+.', '.#####++', '.####+++'])]
STAIRS = [(3, 9, 47, 8, 1), (1, 26, 30, 5, 1)]            # tier, first column, foot row, treads, direction
# dark openings: tier, column, row, columns, rows
HOLES = [(0, 7, 19, 1, 2), (0, 24, 12, 1, 2), (0, 38, 16, 1, 2), (0, 3, 22, 1, 2), (0, 50, 17, 1, 2),
         (1, 14, 24, 1, 2), (1, 19, 21, 1, 2), (1, 27, 18, 1, 2), (1, 40, 24, 2, 3), (1, 9, 28, 1, 2),
         (2, 11, 32, 1, 2), (2, 15, 31, 1, 2), (2, 30, 32, 2, 3),
         (3, 2, 43, 2, 3), (3, 17, 37, 1, 2), (3, 27, 40, 1, 3), (3, 32, 40, 2, 3), (3, 44, 41, 2, 3)]
# windows with a lamp behind them: tier, column, row, columns, rows, the poses at which the lamp comes on and is put out (None: it burns all evening)
LAMPS = [(2, 23, 28, 2, 2, None), (3, 6, 42, 2, 2, None), (0, 28, 12, 1, 2, (24, 1)), (3, 36, 37, 2, 2, (20, 29)), (3, 11, 40, 2, 2, None), (2, 45, 32, 2, 2, (22, 30)),
         (1, 32, 23, 2, 2, (12, 25)), (3, 20, 38, 2, 2, (28, 17)), (0, 45, 18, 1, 2, (14, 27)), (2, 38, 30, 2, 2, (19, 29)),
         (3, 41, 40, 2, 2, (18, 28)), (0, 16, 15, 1, 2, (30, 18)), (0, 32, 14, 1, 2, (23, 0)), (2, 2, 34, 2, 2, (21, 31))]
# a window that the nearer roofs hide on the face
LAMPS_ART = [(1, 6, 26, 2, 2, None)]


def lit(p, when):
    """How bright a lamp burns at a pose, 0 to 1: up over three poses, down over three."""
    if when is None:
        return 1.0
    on, off = when
    since = (p - on) % BEATS
    return min(1.0, (since + 1) / 3) if since < (off - on) % BEATS else max(0.0, 1 - ((p - off) % BEATS + 1) / 3)


def town(T, art, p):
    d = PLAN[art]['tier']
    for k, row in enumerate(TOWN):
        for h in row:
            house(T, k, d[k], *h)
        for t, x, foot, n, s in STAIRS:
            if t == k:
                for j in range(n):
                    a, b, r = x + 2 * j * s, x + 2 * j * s + 1, foot + d[k] - j
                    T.put(box(a, r + 1, b, r + 3), 'it_tufa', 2.6)
                    T.put(box(a, r, b, r), 'it_tufa', 7.6)
        for t, x, y, w, h in HOLES:
            if t == k:
                T.put(box(x, y + d[k], x + w - 1, y + d[k] + h - 1), *(('it_farstone', 1.6) if k == 0 else ('it_nearwall', 1.4)))
        for t, x, y, w, h, when in LAMPS + LAMPS_ART * art:
            if t == k:
                on = box(x, y + d[k], x + w - 1, y + d[k] + h - 1)
                a = lit(p, when)
                halo = box(x - 1, y + d[k] - 1, x + w, y + d[k] + h) & ~on
                T.lift(halo, 1.1 * a)
                T.put(on, 'it_window', a * (7.4 + .8 * (YY == y + d[k])))
    rock(T, art)
    gap = (T.step < 0) & (np.cumsum(T.step >= 0, 0) > 0)
    T.put(gap, 'it_tufa', 2.0)                                                # no sky between the houses


# ---- the near wall, where the falcons live
WALL = {True: dict(top=27, holes=((49, 36, 11, 8), (54, 51, 8, 8))), False: dict(top=33, holes=((49, 38, 11, 8), (54, 53, 8, 8)))}
COURSES = ((0, (53, 60)), (5, (51, 57, 62)), (9, (55, 61)), (18, (52, 58)), (22, (49, 56, 61)), (31, (51, 59)), (36, (55,)))


def nearwall(T, art):
    """An old wall a few steps away: big worn blocks, a ragged edge with the last light on it, caper bushes, and holes where stones fell out."""
    top = WALL[art]['top']
    r = YY - top
    edge = np.interp(r, [0, 5, 11, 17, 23, 29, 37], [50, 48.6, 48.8, 47.4, 47.8, 46.4, 46]) + 1.0 * (vn(YY / 2.3, 0 * YY, 1.0, 71) - .5)
    crest = curve([(46, 3), (50, .5), (55, 0), (59, -1.5), (64, -2)], XX) + top
    on = (XX >= edge) & (YY >= crest)
    v = 4.0 + 1.3 * (vn(XX / 3.0, YY / 2.4, 1.0, 72) - .5)
    ends = [a for a, _ in COURSES[1:]] + [99]
    for i, ((a, joints), b) in enumerate(zip(COURSES, ends)):
        inside = (r > a) & (r <= b)
        v = v + inside * (vn(np.searchsorted(joints, XX) * 3.7, i * 5.1 + 0 * XX, 1.0, 73) - .5) * 1.6
        if a:
            v = v - 1.3 * ((r == a) & (vn(XX / 3.0, YY, 1.0, 74) > .3))
        for x in joints:
            v = v - 1.2 * (inside & (XX == x + (r > (a + min(b, a + 9)) / 2)) & (r < b - 1))
    T.put(on, 'it_nearwall', whole(v, 2))
    T.put(on & ~shifted(on, 1, 0), 'it_nearwall', 7.6)
    T.put(on & ~shifted(on, 0, 1), 'it_nearwall', 8.0)
    for x, y, w, h in WALL[art]['holes']:
        hole = box(x, y, x + w - 1, y + h - 1) & ~box(x, y, x, y) & ~box(x + w - 1, y, x + w - 1, y) & ~box(x + w - 1, y + h - 1, x + w - 1, y + h - 1)
        T.put(hole, 'it_nearwall', .4)
        T.put(box(x + 1, y - 1, x + w - 2, y - 1), 'it_nearwall', 2.4)
        T.put(box(x, y + h, x + w - 1, y + h), 'it_nearwall', 7.0)
        T.put(box(x + w, y + 2, x + w, y + h - 2), 'it_nearwall', 5.8)
    for x, y, rows in ((58, 20 if art else 18, ['.ll..', 'lmml.', '.mdmm', '..d..']), (48, 25, ['.ll.', 'lmml', 'mdm.', '.d..'])):
        T.sprite(rows, x, y + top, {'l': ('it_umbrellapine', 6.0), 'm': ('it_umbrellapine', 4.0), 'd': ('it_umbrellapine', 2.0)})


# ---- who flies where. A view, its middle, and whether it is mirrored (True: it flies to the left)
HERO = {
    True: {0: ('glide', 11, 8, 0), 1: ('press', 18, 11, 0), 2: ('glide', 24, 14, 0), 3: ('press', 31, 19, 0), 4: ('glide', 37, 26, 0), 5: ('brake', 43, 35, 0), 6: ('brake', 43, 34, 0), 7: ('bank', 36, 29, 1),
           8: ('press', 28, 23, 1), 9: ('mid1', 20, 17, 1), 10: ('mid2', 13, 14, 1), 11: ('mid3', 8, 17, 0), 12: ('mid1', 14, 21, 0), 13: ('mid2', 20, 23, 0), 14: ('press', 28, 26, 0), 15: ('glide', 36, 30, 0),
           16: ('brake', 43, 35, 0), 17: ('cling', 49, 41, 0), 18: ('tail', 50, 42, 0), 19: None, 26: ('drop', 43, 44, 0), 27: ('press', 33, 44, 1), 28: ('glide', 23, 38, 1), 29: ('press', 13, 30, 1),
           30: ('bank', 8, 21, 0), 31: ('press', 9, 13, 0)},
    False: {0: ('glide', 14, 39, 0), 1: ('press', 20, 39, 0), 2: ('glide', 26, 37, 0), 3: ('press', 32, 38, 0), 4: ('glide', 38, 38, 0), 5: ('brake', 43, 39, 0), 6: ('brake', 43, 38, 0), 7: ('bank', 36, 38, 1),
            8: ('press', 28, 38, 1), 9: ('mid1', 20, 36, 1), 10: ('mid2', 13, 35, 1), 11: ('mid3', 8, 36, 0), 12: ('mid1', 14, 38, 0), 13: ('mid2', 20, 39, 0), 14: ('press', 28, 39, 0), 15: ('glide', 36, 38, 0),
            16: ('brake', 43, 39, 0), 17: ('cling', 49, 44, 0), 18: ('tail', 50, 45, 0), 19: None, 26: ('drop', 43, 47, 0), 27: ('press', 34, 50, 1), 28: ('glide', 24, 49, 1), 29: ('press', 14, 47, 1),
            30: ('bank', 8, 44, 0), 31: ('press', 9, 41, 0)},
}
# the hen's head and back are brown with dark bars
HER = dict(INK)
HER.update(G=('it_kestrel', 7.4), g=('it_kestrel', 5.8), c=('it_kestrel', 5.0), h=('it_kestrel', 4.2))
# who looks out of the upper hole
HEADS = {0: 'she', 14: '', 19: '', 20: 'he', 21: 'both', 26: 'she'}
# the neighbour below: drawn in, or looking out
SECOND = {0: 1, 5: 0, 8: 1, 27: 0, 30: 1}


def bird(T, view, x, y, flip, ink=INK):
    rows = BIRD[view]
    return T.sprite(rows, round(x - (len(rows[0]) - 1) / 2), round(y + (len(rows) - 1) / 2), ink, bool(flip))


def heads(T, art, p):
    (x, y, w, h), (u, v, _, k) = WALL[art]['holes']
    who = at_pose(HEADS, p)
    if who in ('she', 'both'):
        T.sprite(BIRD['hen'], x + (5 if who == 'both' else 2), y + h - 1 - (who == 'both'), HER)
    if who in ('he', 'both'):
        T.sprite(BIRD['peek'], x - 1, y + h - 1, INK)
    if at_pose(SECOND, p):
        T.sprite(BIRD['peek'], u + 1, v + k - 1, INK)


# more falcons over the town, far off (two in the art, one on the face, where they would cover each other): corners of the round each flies, from its hole and back to it; the poses at which it comes out and slips in
FAR = {
    True: [(((14, 24), (6, 18), (8, 9), (20, 5), (33, 5), (36, 11), (26, 17), (15, 24)), 17, 28), (((37, 31), (42, 25), (50, 20), (56, 12), (50, 7), (44, 12), (42, 22), (38, 30)), 25, 12)],
    False: [(((14, 40), (7, 37), (10, 32), (22, 32), (34, 33), (36, 37), (25, 38), (15, 40)), 17, 28)],
}


def small(T, art, p):
    for i, (way, out, home) in enumerate(FAR[art]):
        n = (home - out) % BEATS
        k = (p - out) % BEATS
        if k > n:
            continue
        at = lambda q: tuple(np.interp(q / n * (len(way) - 1), range(len(way)), [c[j] for c in way]) for j in (0, 1))
        (x, y), (x1, _), (x0, _) = at(k), at(min(n, k + 1)), at(max(0, k - 1))
        view = 'far3' if 0 < k < n and (x1 - x) * (x - x0) < 0 else ('far1', 'far2')[k % 2]
        bird(T, view, x, y, x1 < x0)


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    im[:] = colours('it_dusk', whole(sky_steps(PLAN[art]['sky'], YY), 4))
    T = Tones()
    town(T, art, p)
    small(T, art, p)
    nearwall(T, art)
    heads(T, art, p)
    he = at_pose(HERO[art], p)
    if he:
        bird(T, *he)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'falcons and lit windows')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('it_dusk', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
