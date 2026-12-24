"""swift-river-ledges: the Swift River in the White Mountains runs dark between snow-covered ledges, and an otter shoots down its slide on its belly, a little further than it meant to; New Hampshire, on a 64x64 LED panel.

The picture. A soft grey noon after snow. The river comes out of the hemlocks in two level bends, drops over three steps between ledges of warm granite, spreads its foam on a black pool and runs out past us at the right. On the near side a shoulder of snow comes down to the water, and down it goes a trough that a belly has polished, blue under its far rim, with lumps of pushed snow along the near one. At its foot a shelf of ice reaches out over the river.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The otter comes down the slide on its belly. The slide used to end in the water, but the river has built a shelf of ice there, and the otter glides on across it, paws spread, turning slowly: towards us, back to where it came from, away from us, once round. It stops with its nose over the water. It looks down at the water, looks back at the slide, looks down again, and slips in with a ring and no splash. Then it swims back, climbs out, hops up the bank and has another go.

How the loop closes. Everything is in view: the otter swims to the foot of the bank, comes out of the water, hops up the crest beside the slide, looks round at it, turns and lies down on it. The trough, the bare track across the ice and the footprints up the crest are there from the first frame, so this has happened before. The white water runs down 32 rows a loop, one round of its pattern; the pool, the shreds of foam and the river above run 32 or 64 columns, whole rounds as well.

The face. Clock and date stand on plain overcast sky with the dark text pair, `TEXT`. The far half of the picture is pushed together below row 28 and the bank is less steep; the otter and the ice keep their size, one row further down. Nothing changes at columns 10 to 54 above row 28.

Facts, from written sources (Mass Audubon and a page on New Hampshire's weasels for the otter; Wikipedia and American Whitewater for the river; the USGS unit description of the Conway Granite). The Swift River is 25.6 miles long, rises east of Kancamagus Pass and joins the Saco at Conway; it runs over smooth ledges and large boulders of granite, and the granite of the valley is coarse and pink or tan. An adult otter is about 0.9 to 1.3 m long with its tail, and slides on snow in winter.

Sizes. The otter is 21 columns long with its tail, about 18 px to the metre where it lies on the ice. The chute is 11 rows high; at the scale of its distance that is a little over a metre.

Where it departs from them. The channel is only about three metres wide as drawn, much narrower than the river mostly is, to keep both banks and the otter in one picture. The place is invented, not a portrait of the falls or the gorge people visit. An otter this heavy would hardly turn all the way round on so short a glide.

New here: the ramps nh_otter (the colours of Pennsylvania's) and nh_conway; `hemlock`, `block` (a ledge with its snow), `chute`, `pool`, `bank`, `ridge`, `groove`, `ring`, `wake`, and the otter's drawings in `OTTER`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'swift-river-ledges'
FRAMES, SPEED = 48, 200
META = {"title": "Swift River", "category": "nature",
        "description": "The Swift River runs dark between snow-covered granite ledges in the White Mountains, and an otter shoots down its slide a little further than it meant to. "
                       "#newhampshire #winter #pixelart"}
# the series' dark text pair, for pale skies
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new here
    'nh_otter': pk.make_ramp(['#120C16', '#2E1C20', '#54362A', '#85593C', '#C09A74', '#F0E0C4']),
    'nh_conway': pk.make_ramp(['#1A1722', '#3C3340', '#6E5F66', '#A08C88', '#CCB6A8', '#EEDFD0']),
    # ---- the series' own, from its opener
    'nh_overcast': pk.make_ramp(['#64758C', '#8896A6', '#AAB4BC', '#C8CCCA', '#E2E0D6', '#FAF4E6']),
    'nh_spruce': pk.make_ramp(['#08121E', '#10262E', '#1E3E42', '#3E6264', '#809CA6', '#DAE4EA']),
    'nh_hemlock': pk.make_ramp(['#0A1A28', '#14302E', '#26503E', '#4A7654', '#86A47C', '#D6E0BE']),
    'nh_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'nh_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'nh_snow': pk.make_ramp(['#48628E', '#7A96BA', '#AEC2D6', '#D8E0E2', '#F2EEE2', '#FFFAEE']),
    'nh_ice': pk.make_ramp(['#3E5874', '#6886A0', '#94B0C0', '#BCCFD6', '#DEE6E4', '#FAF8F0']),
    'nh_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'nh_blackriver': pk.make_ramp(['#04080F', '#0A151F', '#152634', '#2C4658', '#64808E', '#C2D4DA']),
    'nh_shoreice': pk.make_ramp(['#3A5478', '#6480A4', '#93AECA', '#BFD2DE', '#EAE4E0', '#FFF2DC']),
    'nh_bark': pk.make_ramp(['#161428', '#302A3A', '#524850', '#7C6E6C', '#AE9E90', '#E6DAC4']),
})
FINE = ('nh_overcast', 'nh_snowshade', 'nh_snow', 'nh_ice', 'nh_foam', 'nh_blackriver', 'nh_shoreice')   # quarter steps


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])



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



# ---- the otter, drawn by hand; every drawing faces right unless its name says otherwise

INK = {'B': ('nh_otter', 5.4), 'b': ('nh_otter', 4.0), 'k': ('nh_otter', 2.2), 't': ('nh_otter', 8.8), 'm': ('nh_otter', 7.4), 'n': ('nh_otter', 0.2), 'e': ('nh_otter', 0.0), 'c': ('nh_otter', 5.8), 'p': ('nh_otter', 1.4)}
OTTER = {
    'stand': '''
...............kBBB..
...............BBBBB.
......BBBBB....bBBeB.
....BBbbbbbBB.bbBBmmn
...BbbbbbbbbbBBbtttmm
..bbbbbbbbbbbbbbttt..
.bbbbbbbbbbbbbbbtt...
bbb.kbbb..kk.kbb.....
bb..kk....k..kk.kk...''',
    'flat': '''
...............kBBB..
.......BBBBB...BBBeB.
....BBBbbbbbBBBBBBmmn
.bbbbbbbbbbbbbbbtttmm
bbb.kkbbbbbbbbbbttt..
bb..kkkk..kkbbkkkkkk.''',
    'tilt': '''
bb...................
bbbb.................
.bbbbBB..............
...bbbbBBB...........
...kbbbbbbBB.........
...kkbbbbbbbBB.......
....k.bbbbbbbbBkBBB..
........bbbbbbBBBBBB.
.........kbbbbBBBBeB.
..........kbbbbttBBmn
...........kkkbttttmm
..............kkkkk..''',
    'bend': '''
bb...................
bbbb.................
.bbbbBBB.............
..bbbbbbBBB....kBBB..
..kkbbbbbbbBBB.BBBeB.
...kkkbbbbbbbbBBBBBmn
......kkbbbbbbbbtttmm
.........kkkkbbkkkkkk''',
    'quarter': '''
bb..............
bbbb............
..bbbbBBb.......
..kbbbbbBBk..k..
.kkbbbbbbbBBBBB.
.kk.bbbbbbeBBBeB
.....bbbbbBBnBBB
...kkkbbbbmmmmm.
..kkk..kkbbtmt..
........kkktttkk
.........k...kkk''',
    'front': '''
...........bb...
..........bbb...
.....bbbbbbb....
.kk.bbbbbbbb.kk.
.kkkbkBBBBkbkkk.
....bBBBBBBb....
...bbeBBBBebb...
...bbBBnnBBbb...
.kkkbmmmmmmbkkk.
kkkk.bmttmb.kkkk
......tttt......''',
    'away': '''
...........kBBk..
...........BBBB..
........bbBBBBBkk
......bBBBBBBBb.k
....bBBBBBBBBb...
.kkkbbbbbbbbb....
kk..bbbbbbbb.....
...bbbbkk.kkk....
.bbbb..kk..kk....
bbb..............''',
    'down': '''
.......BBBBB.........
....BBBbbbbbBBBB.....
.bbbbbbbbbbbbbBBBk...
bbb.kkbbbbbbbbBBBBB..
bb..kkkk..kkbbBBBeB..
............kktBBmm..
.............kttmmn..''',
    'back': '''
............BBBBk....
...........BBeBBB....
..........nmmBBBBb...
.......BBB.mmttbbb...
....BBBbbbbb.ttbbb...
.bbbbbbbbbbbbttbbb...
bbb.kkbbbbbbbbbttb...
bb..kkkk..kkbbkkkk...''',
    'dip': '''
.......BBBBB.........
....BBBbbbbbBBB......
.bbbbbbbbbbbbbbBB....
bbb.kkbbbbbbbbbbBB...
bb..kkkk....kbbbbBB..
.............kbbbBBk.
..............kbbbBB.
...............bBBeB.''',
    'tail': '''
.bb..................
.bbbb................
...bbbbbBBB..........
.....bbbbbbBB........
......kbbbbbbBB......
....kkkk.bbbbbbB.....
..........bbbbbbB....
...........bbbbbb....
............bbbbb....''',
    'tip': '''
..........bb.........
..........bbb........
...........bbb.......
............bb.......''',
    'swim_left': '''
..BBb..........
BeBBkb...BBBb..
nmmBBbb.bbbbbb.
mtttbbbbbbbbbbbb''',
    'swim_right': '''
..........bBB..
..bBBB...bkBBeB
.bbbbbb.bbBBmmn
bbbbbbbbbbbttt.''',
    'swim_front': '''
.kBBBk.
.BBBBB.
BeBBBeB
bBmnmBb
.bmmmb.''',
    'climb_left': '''
..BBBb..........
.BBBBbk.........
.BeBBbbBB.......
nmmBBbbbbBBB....
mmtttbbbbbbbBB..
..ttbbbbbbbbbbB.
..kbbkbbbbbbbbbb
.kkk...kbbbbbbbb''',
    'arch_left': '''
.........BBBB.......
..BBBb.BBbbbbB......
.BBBBbkbbbbbbbB.....
.BeBBbbbbbbbbbbB....
nmmBBbbbbbbbbbbb....
mmtttbbb.bbbbbbbb...
...bbbk...bbbbbbb...
..kkk....kbbbbbbb...
.........kkbbkkbbb..
........kkk.....bbb.
.................bbb''',
    'leap_left': '''
..BBBb..............
.BBBBbk.............
.BeBBbbBB...........
nmmBBbbbbBB.........
mmtttbbbbbbBB.......
...bbbbbbbbbbB......
..kkbbbbbbbbbbB.....
.kk..kbbbbbbbbbB....
.......kbbbbbbbbb...
.........kbbbbbbbb..
...........bbbk.bbb.
..........kkk....bbb
..................bb''',
    'turn_left': '''
...kBBB.............
..bBBBBB............
..bBBBeB............
..bbBBmmn...........
..btttmmBB..........
..bbttbbbbBB........
..bbbbbbbbbbB.......
..kkbbbbbbbbbB......
.kk..kbbbbbbbbB.....
.......kbbbbbbbbb...
...........bbbk.bbb.
..........kkk....bbb
..................bb''',
}
OTTER = {n: t.strip('\n').split('\n') for n, t in OTTER.items()}
for _n in ('flat', 'quarter'):
    OTTER[_n + '_left'] = [r[::-1] for r in OTTER[_n]]




# ---- the plan of each version: rows as (column, row) lines

PLAN = {
    True: dict(sky=[(0, 1.9), (8, 3.2), (15, 5.0)],
               hill=[(0, 8), (10, 10), (22, 12), (34, 12.6), (46, 11), (56, 9), (64, 7)], shore=18.0,
               crest=[(-6, 31), (5, 31), (10, 32.4), (18, 36.4), (26, 41), (33, 46), (38, 50)],
               slide=[(-8, 37), (6, 37.4), (12, 39.6), (20, 44.6), (27, 49.6), (33, 53), (39, 54.4), (64, 54.4)],
               lip=25, plunge=36, low=0),
    False: dict(sky=[(0, 1.7), (16, 2.1), (26, 2.9), (32, 4.6)],
                hill=[(0, 25), (10, 27), (22, 28.4), (34, 29), (46, 27.6), (56, 25), (64, 23)], shore=32.4,
                crest=[(-6, 37), (4, 37), (10, 38), (18, 41), (26, 44.8), (33, 48.4), (38, 51.4)],
                slide=[(-8, 42), (6, 42.4), (12, 44), (20, 47.8), (27, 51.8), (33, 54.6), (39, 55.4), (64, 55.4)],
                lip=35, plunge=42.6, low=1),
}
ICE = [(22, 49), (33, 49.6), (41, 48.6), (46, 49.6), (49.4, 49.4), (52.4, 50.6), (52, 52.2), (54, 53.0), (53.6, 55.6), (49, 55.8), (46, 56.6), (41, 57.4), (38, 59.4), (30, 59), (26, 61.4), (20, 61)]


def sky(T, art):
    n = 0.7 * (vn(XX / 21.0, YY / 4.0, 1.0, 71) - 0.5)
    T.put(YY < N, 'nh_overcast', whole(sky_steps(PLAN[art]['sky'], YY) + n, 4))


def hills(T, art):
    """The far slope: woods under snow, hazed, in soft clumps, and the snowy foot of it along the river."""
    P = PLAN[art]
    crest = curve(P['hill'], XX) + 1.8 * (vn(XX, 0 * XX, 2.1, 3) - 0.5)
    on = (YY >= crest) & (YY < P['shore'] + 4)
    d = (YY - crest) / np.maximum(P['shore'] - crest, 1)
    mass = vn(XX, YY * 1.3, 3.6, 11)
    T.put(on, 'nh_spruce', whole(6.4 - 1.6 * d + 1.8 * (mass - 0.5), 2))
    T.put(on & (vn(XX + 9, YY * 1.7, 2.6, 15) > 0.62) & (d > 0.1), 'nh_snowshade', whole(5.6 - 0.8 * d, 2))


def hemlock(T, x, foot, tall, wide, seed, up=0.0):
    """A hemlock: dark and narrow, its boughs drooping by turns to either side, each with one long cushion of snow."""
    rnd = np.random.RandomState(seed)
    top = foot - tall
    for j in range(int(tall)):
        w = wide * (j / tall) ** 0.85 * 0.72 + 0.4
        for i in range(int(np.ceil(x - w)), int(np.floor(x + w)) + 1):
            T.dot(i, top + j, 'nh_hemlock', 2.4 + up + (0.8 if i < x else 0.0))
    T.dot(x + 1, top - 1, 'nh_hemlock', 3.0 + up)
    j, side = 2.0, 1 if seed % 2 else -1
    while j < tall:
        n = int(round((wide * (j / tall) ** 0.85 + 0.8) * rnd.uniform(0.85, 1.2)))
        for i in range(-1, n + 1):
            y = int(round(top + j + 0.34 * i + 0.03 * i * i))
            T.dot(x + side * i, y, 'nh_hemlock', 3.8 + up - (0.6 if side > 0 else 0))
            T.dot(x + side * i, y + 1, 'nh_hemlock', 1.8 + up)
            if n > 1 and i < n - (n > 3) and i >= 0:
                T.dot(x + side * i, y - 1, 'nh_snow', 5.0 - 0.25 * i - (1.4 if side > 0 else 0))
        side = -side
        j += rnd.uniform(1.6, 2.3) * (1.0 if tall < 16 else 1.45)


TREES = {True: [(13, 25, 13, 4.0, 3), (21, 23, 9, 3.0, 6), (49, 23, 8, 3.0, 5), (61.0, 27, 27, 6.0, 9), (53.0, 26, 17, 4.6, 4), (3, 32, 33, 6.4, 7)],
         False: [(14, 34, 5, 2.0, 3), (48, 34, 5, 2.0, 6), (61.0, 36, 29, 4.6, 9), (55.0, 35, 9, 2.6, 4), (3, 37, 31, 4.6, 7)]}


def block(T, x0, x1, top, foot, cap, seed, tilt=0.0, wet=2):
    """A ledge of granite: a level pillow of snow with one square end, a face with a few joints, a wet dark foot."""
    x = XX + 0.5
    e = top + tilt * (x - x0)
    left = x0 + 0.8 * (vn(YY, 0 * YY, 2.2, seed) - 0.5)
    right = x1 + 1.4 * (vn(YY, 0 * YY, 2.6, seed + 1) - 0.5)
    face = (x >= left) & (x < right) & (YY >= e) & (YY <= foot)
    u = (x - x0) / max(x1 - x0, 1)
    st = 6.6 - 2.0 * u + 1.6 * (vn(XX / 2.0, YY / 3.0, 1.0, seed + 2) - 0.5)
    bed = np.floor((YY - 0.10 * XX + 1.2 * vn(XX, 0 * XX, 4.0, seed + 3)) / 3.0)
    st = st - 1.5 * ((YY - 0.10 * XX + 1.2 * vn(XX, 0 * XX, 4.0, seed + 3)) % 3.0 < 1.0) * (_hash(bed, np.floor(XX / 5), seed + 4) > 0.35)
    T.put(face, 'nh_conway', whole(st, 2))
    T.put(face & (YY > foot - wet), 'nh_conway', whole(1.4 + 0.8 * (vn(XX, YY, 2.0, seed) - 0.5), 2))
    # the snow on it: thick at the back, rounded only at one end
    h = cap * (0.55 + 0.85 * vn(XX, 0 * XX, 4.0, seed + 5)) * np.clip((x1 + 1.0 - x) / 2.2, 0, 1) ** 0.5
    lid = np.round(e - h)
    lid = np.median([np.roll(lid, 1, 1), lid, np.roll(lid, -1, 1)], axis=0)  # no bump one column wide: with the rim it makes a cross
    on = (x >= x0 - 0.3) & (x < x1 + 1) & (YY >= lid) & (YY < np.round(e + 0.6 * (vn(XX, 0 * XX, 2.4, seed + 6) > 0.5)))
    d = YY - lid
    T.put(on, 'nh_snow', whole(np.where(d < 1, 6.6, 4.6 - 0.7 * d), 4))


BLOCKS = {True: [(15, 27, 26.6, 30.6, 2.6, 21, 0.0), (7, 23, 31.0, 38, 3.4, 27, 0.02),
                 (42, 51, 25.6, 30, 2.4, 41, 0.0), (45, 58, 30.6, 36, 3.0, 47, -0.03), (53, 66, 35.0, 43.4, 4.0, 53, -0.06)],
          False: [(15, 27, 35.8, 38.6, 2.0, 21, 0.0), (7, 23, 38.6, 43, 2.0, 27, 0.02),
                  (42, 51, 35.0, 38.6, 2.0, 41, 0.0), (46, 58, 38.4, 42.4, 2.4, 47, -0.03), (54, 66, 40.4, 45.4, 2.8, 53, -0.04)]}


def upper(T, art, p):
    """The river above the chute: it comes out of the trees in two level bends between white banks."""
    P = PLAN[art]
    s, l = P['shore'], P['lip']
    T.put((YY >= s - 0.6 + 0.8 * vn(XX, 0 * XX, 4.0, 91)) & (YY < l + 6), 'nh_snow', whole(4.4 + 0.9 * (vn(XX, YY, 4.0, 92) - 0.5), 4))
    runs = [(37, 45), (30, 44), (27, 35), (27, 34), (29, 42), (35, 45), (38, 44)] if art else [(36, 41), (33, 40), (36, 44)]
    for j, (a, b) in enumerate(runs):
        on = (YY == int(s) + 1 + j) & (XX >= a) & (XX <= b)
        T.put(on, 'nh_blackriver', whole(max(3.2, 5.8 - 0.45 * j) + 1.2 * (pvn((XX - p) / 4.0, YY, 8, 93) > 0.62), 4))


def pool(T, art, p):
    """The river below the chute: black, with long level strokes of the grey sky, and foam that is carried away to the right."""
    P = PLAN[art]
    d = YY - P['plunge']
    on = YY > P['lip'] + 3
    st = 1.6 + 1.0 * (vn(XX / 9.0, YY / 1.3, 1.0, 81) - 0.5) + 2.2 * np.clip(1 - d / 12.0, 0, 1)
    st = st + np.clip((vn(XX / 12.0, YY, 1.0, 90) - 0.60) * 12, 0, 1) * 2.4
    far, near = pvn((XX - p) / 8.0, YY, 4, 83), pvn((XX - 2 * p) / 8.0, YY, 8, 84)
    st = st + np.clip((np.where(d < 8, far, near) - 0.72) * 12, 0, 1) * 2.0
    T.put(on, 'nh_blackriver', whole(st, 4))


def chute(T, art, p):
    """White water between the ledges: a tongue that swings to and fro as it comes down three steps of granite, dark and glassy above each step, torn white below it."""
    P = PLAN[art]
    a, b = P['lip'], P['plunge']
    v = np.clip((YY - a) / (b - a), 0, 1.6)
    mid = np.interp(v, [0, 0.26, 0.36, 0.60, 0.70, 1.0], [42.0, 40.6, 37.4, 35.8, 33.4, 33.0])
    half = np.interp(v, [0, 0.28, 0.34, 0.64, 0.70, 1.0], [2.6, 2.8, 4.0, 4.0, 5.2, 5.6])
    x = XX + 0.5 + 0.8 * (vn(XX, YY, 2.0, 35) - 0.5)
    u = (x - mid) / half
    on = (np.abs(u) < 1) & (YY >= a) & (YY <= b)
    T.put((YY >= a) & (YY <= b) & (XX > 26) & (XX < 47), 'nh_conway', whole(2.4 + 1.8 * (vn(XX / 2.4, YY / 1.2, 1.4, 36) - 0.5), 2))     # wet rock on both sides of it
    part = (v * 3.0 + 0.10 * u) % 1.0                                        # where a pixel lies between one step and the next
    strand = 0.6 * vn(u * half / 1.2, 0.2 * YY, 1.0, 42) + 0.4 * _hash(np.floor(u * half), np.floor(v * 3.0), 43)
    streak = pvn((YY - p) / 4.0, u * 4, 8, 41)
    st = 6.8 - 6.4 * np.clip(part - 0.2, 0, 1) + 4.6 * (strand - 0.5) + 1.6 * (streak - 0.5)
    T.put(on, 'nh_foam', whole(np.clip(st, 0.8, 7.2), 4))
    d = YY - b                                                               # the foam breaks up into level shreds that the current pulls out to the right
    shred = pvn((XX - p) / 4.0, YY, 8, 86)
    off = np.maximum(np.maximum((27.5 - XX) / 6.0, (XX - 39 - 2.2 * d) / 8.0), 0)
    need = 0.10 + (0.115 if art else 0.15) * d + off
    on = (d >= 0) & (d < 8) & (shred > need) & (XX < 53)
    on = on | (shifted(on, 1, 0) & shifted(on, -1, 0))                       # no lone dark hole in it
    T.put(on, 'nh_foam', whole(np.clip(5.8 - 0.75 * d + 2.6 * (shred - need - 0.3), 0.0, 6.8), 4))
    k = 1.0 if art else 0.72                                                 # a rock at its foot, under snow
    x0, w, h, y = 45.4, 3.0, 3.4, b + 1.4
    rock = poly([(x0 - w, y), (x0 - w * 0.8, y - h * k * 0.8), (x0 - w * 0.2, y - h * k), (x0 + w * 0.6, y - h * k * 0.8), (x0 + w, y - 1), (x0 + w, y)])
    T.put(rock, 'nh_conway', whole(4.0 - 0.4 * (XX - x0) - 1.6 * (YY > y - 2), 2))
    T.put(rock & ~shifted(rock, 0, 1), 'nh_snow', 5.2)
    T.put(rock & shifted(rock, 0, 1) & ~shifted(rock, 0, 2) & (XX < x0 + 0.6), 'nh_snow', 3.6)


def ridge(art, x):
    """The row of the near bank's crest: a shoulder of snow with a few soft bumps."""
    x = np.asarray(x, float)
    return curve(PLAN[art]['crest'], x) + 2.2 * (vn(x, 0 * x, 5.0, 25) - 0.5) * np.clip(x / 8, 0, 1)


def bank(T, art):
    """The near bank: one broad shoulder of snow that comes down from the left over two steps of granite, and the shelf of ice at its foot."""
    P = PLAN[art]
    low = P['low']
    c, g = ridge(art, XX), curve(P['slide'], XX)
    ice = poly([(x, y + low) for x, y in ICE])
    T.put(ice, 'nh_ice', whole(4.7 + 1.0 * (vn(XX / 2.4, YY, 3.0, 97) - 0.5), 4))
    T.put(ice & (vn(XX / 2.6, YY / 1.1, 2.4, 98) > 0.60), 'nh_snow', 5.2)      # thin snow the wind has left on it
    T.put(ice & ~shifted(ice, 0, 1), 'nh_ice', 7.6)
    for j, st in ((1, 2.4), (2, 1.0)):                                       # its thick edge over the water
        T.put(shifted(ice, 0, j) & ~shifted(ice, 0, j - 1) & (XX > 18), 'nh_ice', st)
    under = g + 7.5 - 0.30 * np.maximum(XX - 6, 0) + 1.2 * (vn(XX, 0 * XX, 4.0, 18) - 0.5)
    under = under + 5.0 * np.clip((XX - 11) / 4.0, 0, 1)
    snow = (YY >= np.round(c)) & (YY <= np.maximum(under, g + 1)) & (XX < 38)
    d = YY - c
    h = 6.2 - 0.05 * d + 0.9 * (vn(XX / 2.4, YY / 1.4, 5.0, 17) - 0.5) - 1.6 * np.clip(1 - (under - YY) / 3.0, 0, 1)
    T.put(snow, 'nh_snow', whole(h, 4))
    T.put(snow & (d < 1), 'nh_snow', 7.8)
    T.put(snow & (d >= 1) & (d < 2), 'nh_snow', 7.0)
    y = 56 + low + 0.06 * (XX - 10)                                          # the lower step begins
    T.put((XX > 9) & (XX < 22) & (YY > g) & (YY < y) & ~snow, 'nh_snow', 3.4)     # no gap behind the step
    face = (YY > under) & (YY < 65) & (XX < 21 - 0.4 * (YY - 56) + 1.5 * (vn(YY, 0 * YY, 2.0, 9) - 0.5)) & (YY > g + 1) & ((XX < 13) | (YY >= np.round(y - 3)))
    T.put(face, 'nh_conway', whole(6.0 - 0.09 * XX + 2.0 * (vn(XX / 2.0, YY / 2.0, 1.4, 19) - 0.5), 2))
    tread = face & (XX >= 11) & (YY >= np.round(y - 3)) & (YY < np.round(y))
    T.put(tread, 'nh_snow', whole(6.6 - 1.0 * (YY - np.round(y - 3)), 4))
    T.put(face & (YY == np.round(y)) & (XX >= 11), 'nh_conway', 2.8)
    crack = ((YY + np.floor(XX / 6) * 2 + 0.12 * XX) % 6 < 1) & (_hash(np.floor(YY / 3), np.floor(XX / 6), 77) > 0.35) & (YY > under + 2)
    T.put(face & crack & ~tread, 'nh_conway', 3.4)
    T.put(face & (YY > 61), 'nh_conway', whole(1.5 + 0.8 * (vn(XX, YY, 2.0, 23) - 0.5), 2))


def groove(T, art):
    """The slide: a trough its belly has polished, blue under the far rim, with lumps of pushed snow along the near lip, and the bare track it has left across the ice."""
    P = PLAN[art]
    d = YY - np.round(curve(P['slide'], XX))
    on = (XX >= 7) & (XX < 37)
    lump = vn(XX, 0 * XX, 2.2, 6)
    T.put(on & (d == -3) & (lump > 0.35), 'nh_snow', 3.6)
    for j, name, st in ((-2, 'nh_snow', 2.0), (-1, 'nh_ice', 3.2), (0, 'nh_ice', 4.6)):
        T.put(on & (d == j) & (XX > 7 - 2 * j), name, st)
    T.put(on & (d == 1), 'nh_snow', np.where(lump > 0.42, 7.6, 5.6))
    T.put(on & (d == 0) & (lump > 0.66), 'nh_snow', 7.8)
    T.put(on & (d == 2) & (lump > 0.42), 'nh_snow', 4.0)
    run = (XX >= 34) & (XX < 54)
    T.put(run & (d == 0), 'nh_ice', 3.0)
    T.put(run & (d == -1), 'nh_ice', 3.8)


def prints(T, art):
    """Pairs of footprints where it hops up."""
    for x in (32, 28, 27, 22, 21, 16, 15, 11):
        T.dot(x, np.round(ridge(art, x)) + 1, 'nh_snow', 2.8)


# ---- the story: (drawing, column of its nose) for each pose; the row follows from where it is

STORY = [('tilt', 25), ('tilt', 33), ('bend', 41), ('flat', 47), ('quarter', 48), ('front', 50), ('quarter_left', 52), ('flat_left', 55), ('away', 54), ('flat', 56), ('flat', 57), ('flat', 57),
         ('down', 57), ('down', 57), ('back', 57), ('back', 57), ('down', 57), ('dip', 58), ('tail', 59), ('tip', 60), ('ring', 58),
         ('swim_front', 60), ('swim_left', 49), ('swim_left', 43), ('swim_left', 37), ('climb_left', 29), ('leap_left', 23), ('arch_left', 18), ('leap_left', 11), ('arch_left', 5), ('turn_left', 3), ('stand', 18)]
assert len(STORY) == BEATS


def ring(T, x, y, r):
    """A ring on the water where it slips in: two arcs, no splash."""
    for i in range(-r, r + 1):
        for j in ((0,) if abs(i) == r else (-1, 1)):
            T.dot(x + i, y + j, 'nh_blackriver', 8.6 - 0.35 * r + 0.5 * j)


def wake(T, x, y):
    """The V it draws when it swims to the left."""
    T.put(box(x - 1, y + 1, x + 15, y + 1), 'nh_blackriver', 6.4)
    for i in range(7):
        T.dot(x + 15 + i, y + 1 + i // 3, 'nh_blackriver', 7.0 - 0.4 * i)
        T.dot(x + 16 + i, y - i // 3, 'nh_blackriver', 6.0 - 0.4 * i)


def otter(T, art, p):
    P = PLAN[art]
    low = P['low']
    name, nose = STORY[p]
    if name in ('dip', 'tail', 'tip', 'ring'):
        ring(T, 58, 57 + low, {'dip': 2, 'tail': 3, 'tip': 4, 'ring': 6}[name])
    if name == 'ring':
        return
    rows = OTTER[name]
    w = len(rows[0])
    x0 = nose - w + 1
    if name in ('tilt', 'bend'):
        foot = int(np.round(curve(P['slide'], nose - 4)))
    elif name == 'swim_left':
        x0, foot = nose, 46 + 2 * low
        wake(T, nose, foot)
    elif name in ('flat_left', 'quarter_left'):
        foot = 54 + 2 * (name == 'quarter_left') + low
    elif name == 'climb_left':
        x0, foot = nose, int(np.round(ridge(art, nose + 4)))
    elif name.endswith('_left'):                                            # the hind foot stands on the crest
        x0, foot = nose, int(np.round(ridge(art, nose + {'arch_left': 9, 'leap_left': 11, 'turn_left': 11}[name]))) + 1
    else:
        foot = low + {'stand': int(np.round(curve(P['slide'], 8))) - 1 - low, 'flat': 54, 'quarter': 56, 'front': 56, 'away': 56, 'down': 55, 'back': 54, 'dip': 57, 'tail': 57, 'tip': 57, 'swim_front': 51}[name]
    T.sprite(rows, x0, foot, INK)


_STILL = {}


def still(art):
    if art not in _STILL:
        B, F = Tones(), Tones()
        sky(B, art)
        hills(B, art)
        for t in TREES[art][:3 if art else 2]:
            hemlock(B, *t, up=1.0)
        bank(F, art)
        groove(F, art)
        prints(F, art)
        _STILL[art] = B, F
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    B, F = still(art)
    im = np.zeros((N, N, 3))
    B.lay(im)
    T = Tones()
    upper(T, art, p)
    pool(T, art, p)
    chute(T, art, p)
    for t in TREES[art][3 if art else 2:-1]:
        hemlock(T, *t)
    for b in BLOCKS[art]:
        block(T, *b)
    T.lay(im)
    F.lay(im)
    T = Tones()
    hemlock(T, *TREES[art][-1])
    otter(T, art, p)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    skies = {'overcast': [(y, pk.shade('nh_overcast', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
