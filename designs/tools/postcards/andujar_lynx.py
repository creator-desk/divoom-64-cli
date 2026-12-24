"""andujar-lynx: a lynx wants the one warm patch of sun on its boulder, and three rabbits hold still until it has shut its eyes; Spain, held for 17 February 2029, on a 64x64 LED panel.

The picture. The Sierra Morena above Andújar at first light. Round granite boulders lie across the middle, violet grey in the shade; a cork oak stands at the left, its lower trunk stripped to rust red, the old grey cork above. The sun is low at the left behind the tree. It has reached the top of the slope, where a second lynx sits on a boulder, and nothing else but one patch on the long boulder: that comes through a gap in the oak. In front is grass with rosemary in blue flower at both sides.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A lynx pads along the boulder toward the patch of sun. Below it three rabbits have frozen, each in a pose it cannot keep: one on its hind legs with a flower in its mouth, one with a forefoot in the air, one with a hind foot at its ear. The lynx stops in the sun, looks out with half shut eyes, turns round once and lies down: it is not hungry, it is cold.
The forefoot begins to tremble. A flower of rosemary comes over on the wind and lands on that rabbit's nose, and it tips back. The lynx opens an eye, yawns and shuts it again. One after another the rabbits put down foot and flower and eat.

How the loop closes. The wind lifts the low bough of the oak, and the gap with it: the patch of sun slides along the boulder to its other end. The lynx, now in the shade, looks up, gets up and pads after it, and the rabbits freeze again as they are. As it arrives the bough sinks back and the patch slides away to where it was; the lynx turns and pads back after it. That is the first frame. Nothing leaves the picture. The other lynx, high on the slope, has had the sun the whole time and washes a paw.

The face. The skyline lies on row 26 and below instead of row 10, the oak stays left of column 11 above row 28 and the second lynx sits at the right edge, columns 55 to 63, so clock and date have plain sky and the dark text pair; nothing changes at x 10-54 above row 28. The story is the same in both versions.

Facts, from written sources (Wild Cat Conservation, Animal Diversity Web and the IUCN's cat group on the Iberian lynx; the Junta de Andalucía's and Spain's tourism pages on the Sierra de Andújar; Wikipedia on the cork oak and on the European rabbit; the Cádiz provincial plant guide on rosemary). The Iberian lynx has black ear tufts, a ruff, a spotted tawny coat and a short tail with a dark tip; it is 0.45 to 0.7 m at the shoulder and 0.65 to 0.92 m long without the tail.
Its mating season peaks in January and February, which is when two may be seen near each other. The park has rounded outcrops of granite, holm, cork and Portuguese oaks and many rabbits, the lynx's food. A stripped trunk is reddish brown at first and darkens later; the cork is taken every nine to twelve years and does the tree no harm. Rosemary can flower at any time of the year.

Sizes. The near lynx is 21 px from nose to rump, about 23 px to the metre, and 13 px at the shoulder. The one on the slope is 10 px high seated, tufts included. The rabbits, nearer to us, are 10 px long and up to 12 px high on their hind legs. The long boulder is 35 px, about 1.5 m.

Where it departs from them. The far lynx is drawn about twice as large as its distance would make it, so that ears, ruff and pale chest can be seen. The patch of sun moves farther than a bough would send it. Rabbits that see a lynx this close would run.

New here: `sp_firstlight`, `sp_dawngranite`, `sp_dawnscrub`, `sp_wildrabbit`, `sp_rosemary`; `HEAD`, `BODY`, `CAT` and `cat_rows` (a lynx put together from body and head), `lynx`, `sitter`, `rock` with `PIECES`, `stone`, `oak`, `slope`, `sunpatch`, `cork_oak`, `leaves`, `rosemary`, `rabbits`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'andujar-lynx'
FRAMES, SPEED = 48, 200
META = {"title": "Lynx Country", "category": "nature",
        "description": "First light on the granite of the Sierra Morena, among cork oaks and rosemary in flower. An Iberian lynx only wants the one warm patch of sun on its boulder; three rabbits stand like statues until it shuts its eyes. "
                       "#iberianlynx #rabbits #pixelart"}
# the series' text pairs: dark for clear mornings, low sun and whitewashed walls; light for dusk, the blue before dawn, lamplight and shaded walls
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this design
    'sp_firstlight': pk.make_ramp(['#38507E', '#6A8CAE', '#A2C2C6', '#D4DCC2', '#F8E2A8', '#FFF2D0']),      # the sky before and at first light: slate blue (0-2), pale sea green (4-5), lemon (7-8), cream (10)
    'sp_dawngranite': pk.make_ramp(['#2A2A52', '#50507A', '#827EA0', '#C0A8A4', '#F2C894', '#FFEEC2']),      # granite: ink violet shade (0-2), lilac grey (4), rose cream (6), first sun, gold (8-10)
    'sp_dawnscrub': pk.make_ramp(['#1C2444', '#34465E', '#54705E', '#8A9850', '#CDBC66', '#F6E6A8']),      # grass and scrub on a slope at dawn: ink green (0-1), blue green in the shade (2-4), olive gold in the sun (6-10)
    'sp_wildrabbit': pk.make_ramp(['#221A2A', '#4C3C42', '#806A60', '#B2967A', '#DCC6A2', '#FBF2DE']),      # a wild rabbit: plum brown (0-2), grey brown (4-5), fawn (7-8), white of the tail (10)
    'sp_rosemary': pk.make_ramp(['#34307A', '#4C54AE', '#7280D2', '#9CB0EA', '#C8D6F8', '#EEF2FE']),      # flowers of rosemary: violet blue (0-3), blue (5), pale blue (8-10)
    # ---- the series' own, unchanged
    'sp_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'sp_corkoak': pk.make_ramp(['#141C24', '#283630', '#445440', '#6E7A52', '#A2A870', '#DCDCA8']),
    'sp_corkbark': pk.make_ramp(['#2A1626', '#562C2E', '#8A4A38', '#B87454', '#D8A684', '#F2DAC0']),
    'sp_lynx': pk.make_ramp(['#1E1620', '#563626', '#936232', '#C08E50', '#E0BE88', '#FAECD0']),
    'sp_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
    'sp_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'sp_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
})
# drawn in quarter steps
FINE = ('sp_firstlight',)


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the lynx, drawn looking right. l coat, s spot, w white of belly, chin and ruff, k black (ear tufts, bars of the ruff, tip of the tail), e eye, i lid, n nose, f far legs, d far ear, m inside of the mouth, t tongue
HEAD = {
    'on': ['.k..k...',
           '.k..k...',
           '.ll.d...',
           '.lllll..',
           'lsllsll.',
           'llllwel.',
           'lslllwwn',
           'wwlwwwww',
           'wkwwww..',
           '.wkw....',
           '..k.....'],
    'yawn': ['k..k....',
             'k..k....',
             'll.d..wn',
             '.lllllww',
             'lslliww.',
             'llllwmm.',
             'lslllmmt',
             'wwlwwttw',
             'wkwwwww.',
             '.wkw....',
             '..k.....'],
}
HEAD['half'] = HEAD['on'][:5] + ['llllwil.'] + HEAD['on'][6:]
HEAD['shut'] = HEAD['on'][:4] + ['lslllll.'] + ['lllliil.'] + HEAD['on'][6:]
BODY = {                                # rows, and where the head's upper left corner goes
    'walk1': (['......lllll.........',
               '...lllllllsllll.....',
               '.lllsslllllllsllll..',
               'llllllllsllsllllll..',
               'k.lsllslllllllslsl..',
               'k.lllllllsslllllll..',
               '..lsllsllllllslll...',
               '..llllwwwwwlllsll...',
               '..lsl..wwwfflsll....',
               '.lll.ff...ff.lll....',
               '.ll...ff.ff...ll....',
               'll....ff.ff...ll....',
               'll....ff.ff....ll...',
               'lll...ffffff...lll..'], 12, -5),
    'walk2': (['.....lllll..........',
               '...lllllsllllll.....',
               '.llllsslllllllllll..',
               'lllsllllllssllslll..',
               'k.llllsllllllllllsl.',
               'k.lsllllllsllllsll..',
               '..llllsllllllsllll..',
               '..lsllwwwwwllllsl...',
               '...lll..wwwlslll....',
               '...llff...lllff.....',
               '...ll.ff..ll..ff....',
               '...ll..ff.ll..ff....',
               '...ll...f.ll...f....',
               '...lll....lll.......'], 12, -5),
    'walk3': (['......lllll.........',
               '...lllllllsllll.....',
               '.lllsslllllllsllll..',
               'llllllllsllsllllll..',
               'k.lsllslllllllslsl..',
               'k.lllllllsslllllll..',
               '..lsllsllllllslll...',
               '..llllwwwwwlllsll...',
               '..flsll.wwwllllff...',
               '.ff..lll..lsl..ff...',
               '.ff...ll..ll...ff...',
               'ff....ll.ll.....ff..',
               'ff....ll.ll.....ff..',
               'fff...lllll.....fff.'], 12, -5),
    'walk4': (['.....lllll..........',
               '...lllllsllllll.....',
               '.llllsslllllllllll..',
               'lllsllllllssllslll..',
               'k.llllsllllllllllsl.',
               'k.lsllllllsllllsll..',
               '..llllsllllllsllll..',
               '..lsllwwwwwllllsll..',
               '..llll..wwffllsll...',
               '..lsff....ff..lll...',
               '..ll.ff...ff...ll...',
               '.ll..ff...ff...lll..',
               '.ll..ff...ff........',
               '.lll.fff..fff.......'], 12, -5),
    'stand': (['.....llll...........',
               '...llllllsllll......',
               '.llsslllllllllll....',
               'llllllslllslllll....',
               'k.lllllllllllsll....',
               'k.lslllsslllllll....',
               '..llllllllllslll....',
               '..lsllwwwwllllsl....',
               '..llll.wwwfflsl.....',
               '..llsff...ff.ll.....',
               '..ll..ff..ff.ll.....',
               '..ll..ff..ff.ll.....',
               '..ll..ff..ff.ll.....',
               '..lll.ffffffllll....'], 11, -5),
    'sink': (['......................',
              '....llllll............',
              '..lllllllslllll.......',
              '.lllsslllllllllllll...',
              'klllllllslllsllllll...',
              'k.lsllllllsllllllsl...',
              '..lllsllllllllslll....',
              '..llllllwwwwlllll.....',
              '.lllll...wwfflll......',
              '.llll....fff.lll......',
              '..llll..fff..lllll....'], 12, -5),
    'loaf': (['....llllllll..........',
              '..lllllsllllllll......',
              '.llsslllllssllllll....',
              '.lllllllllllllllll....',
              'lllllslllsllllslll....',
              'llsllllsllllllllll....',
              'kkllllllllwwwllwllll..',
              'kklllllllllllwwwwwlll.'], 12, -7),
}
CAT = {'walk1': ('walk1', 'on'), 'walk2': ('walk2', 'on'), 'walk3': ('walk3', 'on'), 'walk4': ('walk4', 'on'), 'stand': ('stand', 'half'), 'sink': ('sink', 'half'), 'loaf': ('loaf', 'on'), 'doze': ('loaf', 'shut'), 'yawn': ('loaf', 'yawn')}


def cat_rows(kind, dy=0):
    """A lynx as one letter drawing, body and head put together."""
    b, h = CAT[kind]
    body, hx, hy = BODY[b]
    hy += dy
    head = HEAD[h]
    top = max(0, -hy)
    g = [['.'] * 24 for _ in range(len(body) + top)]
    for rows, x0, y0 in ((body, 0, top), (head, hx, top + hy)):
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                if c != '.' and y0 + j < len(g):
                    g[y0 + j][x0 + i] = c
    return [''.join(r) for r in g]


# ---- the plan of each version
# foot: the row of the boulder's top, on which the lynx walks; sky: steps by row; crest: the skyline of the slope; far: the hills behind it; sitter: where the second lynx sits (left column, row); meadow: the row the grass in front begins
PLAN = {
    True: dict(foot=37, sky=[(0, 2.0), (8, 3.6), (15, 5.6), (22, 7.6)],
               crest=[(0, 25), (10, 23.5), (20, 21), (30, 17.5), (38, 14.5), (46, 12), (54, 11), (64, 10)],
               far=[(0, 18), (8, 16.6), (15, 17.6), (24, 15.4), (31, 16.4), (40, 14.6)],
               sitter=(49, 10), meadow=49),
    False: dict(foot=47, sky=[(0, 3.3), (12, 3.9), (24, 5.2), (31, 7.4)],
                crest=[(0, 34), (12, 33), (24, 31.4), (36, 30.4), (46, 29.4), (53, 28.6), (57, 27), (64, 26)],
                far=[(0, 27), (9, 26), (13, 26.4), (19, 28), (24, 27), (29, 25.6), (33, 26), (39, 28), (50, 28.4)],
                sitter=(55, 25), meadow=56),
}


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


# ---- the tale, by pose
RIGHT, LEFT = 30, 16                                                          # the lynx's left column in the right patch of sun and at the left end
LYNX = {0: (22, 'walk1', 0, 0), 1: (25, 'walk2', 0, 0), 2: (28, 'walk3', 0, 0), 3: (29, 'walk4', 0, 0), 4: (RIGHT, 'stand', 0, 0), 6: (RIGHT, 'stand', 1, 0), 7: (RIGHT, 'sink', 1, 0), 8: (RIGHT, 'loaf', 1, 0), 9: (RIGHT, 'doze', 1, 0),
        10: (RIGHT, 'doze', 1, 3), 13: (RIGHT, 'loaf', 1, 0), 14: (RIGHT, 'yawn', 1, 0), 16: (RIGHT, 'doze', 1, 0), 17: (RIGHT, 'doze', 1, 3), 22: (RIGHT, 'loaf', 1, 0), 23: (RIGHT, 'sink', 1, 0), 24: (29, 'walk1', 1, 0), 25: (26, 'walk2', 1, 0),
        26: (23, 'walk3', 1, 0), 27: (20, 'walk4', 1, 0), 28: (17, 'walk1', 1, 0), 29: (LEFT, 'stand', 1, 0), 30: (LEFT + 1, 'stand', 0, 0), 31: (19, 'walk4', 0, 0)}
SUN = {0: 47, 18: 46, 19: 42, 20: 37, 21: 31, 22: 26, 23: 24, 27: 27, 28: 32, 29: 38, 30: 43, 31: 46}     # the middle of the patch of sun
BOUGH = {0: 0, 17: 1, 18: 2, 24: 1, 25: 2, 26: 1, 27: 0}                          # how far the wind lifts the low bough, which moves the gap the sun comes through


# ---- sky, hills, slope
def sky(T, art):
    st = sky_steps(PLAN[art]['sky'], YY) + .5 * np.clip(1 - XX / 44.0, 0, 1) * np.clip((YY - (4 if art else 25)) / 10.0, 0, 1)
    T.put(YY < N, 'sp_firstlight', whole(st, 4))


def oak(T, x, y, r, sun, dim=0.0):
    """A small round oak far off: a flat uneven crown, a short trunk and a bar of shade to the right."""
    on = np.hypot((XX - x) / r, (YY - y) / (r * .72)) + .5 * (vn(XX / 1.7, YY / 1.5, 1.0, int(x * 3 + y)) - .5) < 1
    v = -((XX - x) / r * .7 + (YY - y) / r)
    T.lift(box(x, y + r * .8, x + 2.2 * r, y + r * .8 + .9), -1.2)
    T.dot(x, y + r * .8, 'sp_bark', 1.6)
    T.put(on, 'sp_corkoak', whole(3.3 + 2.0 * sun + 1.5 * v - dim, 2))


def stone(T, cx, top, half, high, sun, seed=1, cut=2.4):
    """A rounded boulder: a blunt dome on a level foot, lit at the upper left; `sun` 0 to 1 (a number or an array) lays first light on it."""
    u, v = (XX - cx) / half, np.clip((YY - top + .5) / high, 0, 1)
    on = (np.abs(u) ** cut + (1 - v) ** 2.2 < 1) & (YY >= top) & (YY <= top + high - 1)
    lean = -.75 * np.sign(u) * np.abs(u) ** 1.4 + .8 * (1 - v)
    grain = .5 * (vn(XX / 1.5, YY / 1.3, 1.0, seed) - .5)
    lit, dull = 6.3 + 2.3 * lean, 2.9 + 1.2 * lean
    T.put(on, 'sp_dawngranite', whole(dull + (lit - dull) * np.where(np.broadcast_to(sun, (N, N)) * (lean > -.42), sun, 0) + grain, 2))
    return on


# oaks (column, row, radius) and boulders (column, top row, half width, height) up the slope
SLOPE = {
    True: dict(oaks=[(35, 15.5, 2.6), (42, 15.5, 2.2), (28, 20, 2.6), (61, 13, 3.4), (59, 22, 3.6), (46, 20.5, 2.8), (36, 23, 2.6), (24, 26, 3.0), (56, 28, 3.0), (15, 27, 3.0)],
               rocks=[(53, 11, 5.4, 6), (50, 31, 3.4, 5), (20, 31, 3.6, 5), (62, 27, 4.4, 6)]),
    False: dict(oaks=[(44, 31, 1.9), (36, 32, 2.0), (27, 33, 2.0), (52, 32, 2.2), (47, 36, 2.6), (32, 37, 2.4), (20, 36, 2.6)],
                rocks=[(60, 26, 5.2, 9), (21, 41, 3.2, 4), (57, 36, 4.4, 5)]),
}


def slope(T, art):
    P = PLAN[art]
    far = np.round(curve(P['far'], XX))
    far = np.median([np.roll(far, k, 1) for k in (-2, -1, 0, 1, 2)], 0)
    far[:, :2], far[:, -2:] = far[:, 2:3], far[:, -3:-2]
    T.put(YY >= far, 'sp_hillside', whole(7.0 + .25 * (YY - far), 2))
    T.put(YY >= np.round(far + 2.6 + 1.8 * vn(XX / 9.0, 0 * XX, 1.0, 4)), 'sp_hillside', 5.5)
    top = curve(P['crest'], XX)
    on = YY >= np.round(top + .8 * (vn(XX / 2.5, 0 * XX, 1.0, 5) - .5))
    low = P['foot'] - 14 + (64 - XX) * -.16 if art else P['foot'] - 11 - (64 - XX) * .14     # the edge of the sunlight on the slope
    sun = np.clip((low - YY) / 3.0 + 1.1 * (vn(XX / 3.0, YY / 1.6, 1.0, 6) - .5) + .5, 0, 1)
    T.put(on, 'sp_dawnscrub', whole(3.0 + 3.0 * sun + 1.1 * (vn(XX / 3.2, YY / 1.3, 1.0, 7) - .5), 2))
    S = SLOPE[art]
    things = [(y + r, 'oak', (x, y, r)) for x, y, r in S['oaks']] + [(t + h, 'rock', (x, t, w, h)) for x, t, w, h in S['rocks']]
    for _, kind, a in sorted(things):
        s = float(sun[min(63, int(a[1] + 1)), min(63, int(a[0]))])
        if kind == 'oak':
            oak(T, *a, sun=s, dim=.5 * (1 - s))
        else:
            stone(T, *a, sun=s, seed=int(a[0]))


# ---- the long boulder and the light on it
def sunpatch(art, p):
    """How much sun falls on each pixel, 0 to 1: one ragged patch that has come through the gap in the oak."""
    foot = PLAN[art]['foot']
    x = at_pose(SUN, p)
    d = np.hypot((XX - x - (YY - foot) * .35) / 14.0, (YY - foot + 2) / np.where(YY > foot, 9.5 if art else 7.5, 19)) + .30 * (vn(XX / 2.4, YY / 1.8, 1.0, 14) - .5)
    return np.clip((1.0 - d) / .16, 0, 1)


# the boulders that lie side by side: left and right end, how far the joint at the right leans, how much the left and right shoulders fall away, rows its top lies lower
PIECES = [(8, 22, 4, 6.0, 2.4, 0), (22, 59, -4, 3.0, 5.5, 0), (59, 74, 0, 3.4, 6.0, 4)]


def rock(T, art, p):
    """Three great boulders side by side, worn round, their tops nearly level: each has its own lit shoulder and its own shaded side, and a dark joint parts it from the next."""
    P = PLAN[art]
    y0, foot = P['foot'], P['meadow'] + 1
    s = sunpatch(art, p)
    v = (YY - y0) / (foot - y0)
    grain = .9 * (vn(XX / 4.5, YY / 2.2, 1.0, 11) - .5) + .5 * (vn(XX / 1.3, YY / 1.1, 1.0, 12) - .5)
    left = 8.0 + 0 * v
    all_on, joints = np.zeros((N, N), bool), np.zeros((N, N), bool)
    for i, (a, b, lean, fall_l, fall_r, down) in enumerate(PIECES):
        right = b + lean * (v - .4)
        u = np.clip((XX - left) / np.maximum(right - left, 1), 0, 1) * 2 - 1
        gone = np.where(u < 0, fall_l, fall_r)
        round_ = np.where(gone > 5, .7, .24 if i == 1 else .45)                       # the share of the half width over which the shoulder rounds off
        top = np.round(y0 + down + gone * np.clip((np.abs(u) - 1 + round_) / round_, 0, 1) ** 1.9)
        on = (XX >= left) & (XX < right) & (YY >= top) & (YY <= foot)
        d = np.clip((YY - top) / (foot - y0), 0, 1)
        form = 1.2 * (1 - d) ** 1.6 - 1.0 * np.sign(u) * np.abs(u) ** 1.5 * (.4 + d) - .7 * d
        dull, lit = 2.9 + 1.4 * form + grain, 6.9 + 1.7 * form + .6 * grain
        T.put(on, 'sp_dawngranite', whole(dull + (lit - dull) * s, 2))
        T.lift(on & (YY >= foot - 1), -.9)
        all_on |= on
        if i < 2:
            joints |= (np.abs(XX + .5 - right) < .8) & (YY > y0 + 1) & (YY <= foot)
        left = right
    T.put(joints & all_on & shifted(all_on, 0, 1), 'sp_dawngranite', whole(.8 + .8 * s, 2))
    for pts in ([(30, 7), (34, 8), (38, 7), (43, 9)], [(12, 5), (14, 8)]):                                   # short weathered cracks
        for (a, b), (c, d) in zip(pts, pts[1:]):
            for i in range(9):
                x, y = int(round(a + (c - a) * i / 8.0)), int(round(y0 + b + (d - b) * i / 8.0))
                if y < foot - 1:
                    T.step[y, x] = min(T.step[y, x], 2.0 + 2.4 * s[y, x])


# ---- the cork oak: its lower trunk stripped and red, the old grey cork above, a dark crown
def limb(T, pts, wide, name='sp_bark', step=2.6, dim=0.0):
    """A crooked limb through (column, row) points, `wide` px thick at its start and thinner toward its end, lit on its left."""
    n = 0
    total = sum(max(abs(b[0] - a[0]), abs(b[1] - a[1])) for a, b in zip(pts, pts[1:]))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        long = max(abs(x1 - x0), abs(y1 - y0), 1)
        level = abs(x1 - x0) > abs(y1 - y0) * 1.3
        for i in range(int(long * 2) + 1):
            t = i / (long * 2)
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            w = max(1, int(round(wide * (1 - .75 * (n + long * t) / total))))
            for k in range(w):
                s = step + (2.6 if k == 0 and w > 1 else -.5 * k)
                if level:
                    T.dot(x, y + k, name, s - dim)
                else:
                    T.dot(x - w // 2 + k, y, name, s - dim)
        n += long


CROWN = {
    True: [(2, 3, 5), (9, 1, 5), (16, 3, 4.6), (4, 9, 5), (12, 8, 4.6), (22, 4, 3.6), (0, 14, 4), (18, 10, 3.6), (8, 14, 3.6), (8, 11, 2.2), (7, 4, 2.2)],
    False: [(1, 5, 4.4), (5, 8, 3.8), (0, 11, 4.4), (6, 13.5, 3.8), (1, 17, 4.4), (6, 19, 3.4), (2, 22, 4), (5, 25, 3)],
}
LOW = {True: [(20, 14, 3.4), (25, 11, 2.8), (15, 16, 2.8)], False: [(8, 31, 3.0), (13, 32, 2.4), (4, 30, 3.0)]}


def leaves(T, spots, seed, dy=0):
    for i, (x, y, r) in enumerate(spots):
        y = y + dy
        for k in range(7):
            a, q = _hash(i, k, seed) * 6.28, _hash(k, i, seed + 1) ** .5 * r * .8
            cx, cy, c = x + q * np.cos(a), y + q * np.sin(a) * .8, r * .42 + .5
            on = np.hypot(XX - cx, (YY - cy) * 1.2) < c + .5 * (vn(XX, YY, 1.0, seed + 5) - .5)
            v = -((XX - cx) * .8 + (YY - cy)) / c
            T.put(on, 'sp_corkoak', whole(np.clip(3.2 + 1.9 * v - .10 * (cy - y) - .06 * cx, 1.0, 7.4), 2))


def cork_oak(T, art, p):
    P = PLAN[art]
    foot = P['meadow'] + 5
    x, bare, high = (5, 30, 12) if art else (3, 43, 28)
    for q in ([(x, high + 10), (x - 3, high + 4), (x - 6, high - 4)], [(x + 1, high + 10), (x + 6, high + 4), (x + 13, high + 1 if art else high + 3)]):
        limb(T, q, 3, step=2.4)
    half = np.interp(YY, [high, bare, foot - 4, foot], [2.6, 3.0, 3.6, 4.8])
    mid = x + 1.0 * np.sin((YY - high) / 9.0)
    trunk = (np.abs(XX - mid) <= half) & (YY >= high + 6) & (YY <= foot)
    u = (XX - mid) / half
    T.put(trunk, 'sp_corkbark', whole(4.5 - 2.3 * u + .8 * (vn(XX / 1.2, YY / 5.0, 1.0, 41) - .5), 2))
    old = (np.abs(XX - mid) <= half + .9) & (YY >= high + 1) & (YY <= bare + (XX % 3 == 1))
    T.put(old, 'sp_bark', whole(4.8 - 2.1 * u + 2.6 * (vn(XX / 1.1, YY / 2.6, 1.0, 42) - .5), 2))
    leaves(T, CROWN[art], 51)
    leaves(T, LOW[art], 57, -at_pose(BOUGH, p) * .7)


# ---- grass and rosemary in front
def meadow(T, art):
    P = PLAN[art]
    top = P['meadow'] + 1.6 * (vn(XX / 9.0, 0 * XX, 1.0, 61) - .5)
    on = YY >= np.round(top)
    d = YY - top
    T.put(on, 'sp_dawnscrub', whole(3.9 + .10 * d + 1.0 * (vn(XX / 4.0, YY / 1.3, 1.0, 62) - .5) + .6 * (vn(XX / 1.1, YY / 1.6, 1.0, 63) - .5), 2))


# bushes of rosemary: the column of the root, the row of the foot, how far it reaches to the side and upward
BUSH = {True: [(2, 64, 12, 12), (63, 64, 12, 15)], False: [(1, 64, 9, 9), (63, 64, 9, 12)]}


def rosemary(T, art):
    """Rosemary: stiff stems that fan out from one root, short needles on both sides, small blue flowers in ones and twos among them."""
    for n, (cx, foot, wide, tall) in enumerate(BUSH[art]):
        d = np.hypot((XX - cx) / (wide * .86 * (.55 + .6 * np.clip((foot - YY) / tall, 0, 1))), (YY - foot) / (tall * .80)) + .35 * (vn(XX / 1.6, YY / 1.8, 1.0, 71 + n) - .5)
        T.put(d < 1, 'sp_corkoak', whole(1.5 + 1.0 * vn(XX / 1.2, YY / 1.6, 1.0, 72), 2))
        m = 9
        for i in range(m):
            a = (i / (m - 1.0) - .5) * 2.3 + .12 * (float(_hash(i, n, 73)) - .5)
            far = .80 + .34 * float(_hash(i, n, 74))
            ex, ey = cx + np.sin(a) * wide * far * 1.12, foot - np.cos(a * .8) * tall * far
            long = int(max(abs(ex - cx), abs(ey - foot)))
            for k in range(long // 3, long + 1):
                t = k / float(long)
                x, y = cx + (ex - cx) * t ** 1.15, foot + (ey - foot) * t
                T.dot(x, y, 'sp_corkoak', 4.0 + 2.6 * t)
                if k < long:
                    T.dot(x + (1 if k % 2 else -1), y, 'sp_corkoak', 2.9 + 1.6 * t)
                if k % 4 == (i * 3) % 4 and t > .4:
                    T.dot(x + (1 if i % 2 else -1), y, 'sp_rosemary', 5.6 + 2.0 * float(_hash(i, k, 75)))
                    if (i + k) % 3:
                        T.dot(x + (1 if i % 2 else -1), y - 1, 'sp_rosemary', 4.2)


# ---- rabbits: r coat, d inside of the ear and shade, w pale belly and tail, k eye, n nose, g stalk, G its flower, f far legs, v petal; drawn looking right
RABBIT = {
    'reach': ['..r.r....',
              '..r.r....',
              '..rdr....',
              '..rrrr...',
              '.rrrkrr..',
              '.rrrrng..',
              '..rrw.g..',
              '.rrrwrgG.',
              '.rrrww.G.',
              'rrrrww...',
              'wrrrrr...',
              '.rrddd...'],
    'hop': ['....r.r...',
            '....r.r...',
            '....rdr...',
            '....rrrr..',
            '.rrrrrkrr.',
            'rrrrrrrrn.',
            'rrrrrrw...',
            'wrrrrr.rr.',
            '.rrrfr..d.',
            '.dd.f.....'],
    'shake': ['....r.r...',
              '....r.r...',
              '....rdr...',
              '....rrrr..',
              '.rrrrrkrr.',
              'rrrrrrrrn.',
              'rrrrrrwrr.',
              'wrrrrr..d.',
              '.rrrfr....',
              '.dd.f.....'],
    'tilt': ['...r.r....',
             '...r.r....',
             '...rdr....',
             '...rrrrvv.',
             'rrrrrkrrn.',
             'rrrrrrrr..',
             'rrrrrrwrr.',
             'wrrrrr...d',
             '.rrrfr....',
             '..dd.f....'],
    'scratch': ['..r.r.....',
                '..r.r.....',
                '..rdrd....',
                '.rkrrdr...',
                '.nrrr.rr..',
                '..wrrrrr..',
                '..wrrrrrr.',
                '..rrrrrrrw',
                '..r.rrrrr.',
                '..d..ddd..'],
    'eat': ['..rr......',
            '...rrr....',
            '....drrrr.',
            '.rrrrrkrr.',
            'rrrrrrrrn.',
            'rrrrrrrwg.',
            'wrrrrrw.g.',
            '.ddd.dd...'],
    'chew': ['..........',
             '..rrr.....',
             '...rdrrrr.',
             '.rrrrrkrr.',
             'rrrrrrrrn.',
             'rrrrrrrw..',
             'wrrrrrw...',
             '.ddd.dd...'],
}
WHERE = {True: dict(reach=(14, 62), hop=(26, 60), scratch=(44, 61)), False: dict(reach=(11, 63), hop=(25, 62), scratch=(43, 63))}
# what each of them does, by pose, and whether it looks left; between the two calm spells they hold still
ACT = {'reach': {0: ('reach', 0), 19: ('eat', 0), 20: ('chew', 0), 21: ('eat', 0), 22: ('reach', 0)},
       'hop': {0: ('hop', 0), 9: ('shake', 0), 10: ('hop', 0), 11: ('shake', 0), 12: ('tilt', 0), 13: ('hop', 0), 16: ('shake', 0), 17: ('hop', 0), 18: ('eat', 0), 19: ('chew', 0), 20: ('eat', 0), 21: ('chew', 0), 22: ('eat', 0), 23: ('hop', 0)},
       'scratch': {0: ('scratch', 0), 20: ('chew', 1), 21: ('eat', 1), 22: ('scratch', 0)}}
PETAL = {7: (17, -6), 8: (13, -8), 9: (9, -6), 10: (4, -4), 11: (0, 0)}         # a flower of rosemary comes over on the wind from the bush at the right: columns and rows from the hopper's nose
RINK = dict(r=('sp_wildrabbit', 5.0), d=('sp_wildrabbit', 2.8), f=('sp_wildrabbit', 3.0), w=('sp_wildrabbit', 9.0), k=('sp_wildrabbit', 0), n=('sp_wildrabbit', 1.4), g=('sp_dawnscrub', 7.4), G=('sp_paint_yellow', 7.0), v=('sp_rosemary', 7.0))


def rabbits(T, art, p):
    for who, (x, foot) in WHERE[art].items():
        kind, left = at_pose(ACT[who], p)
        A = Tones()
        A.sprite(RABBIT[kind], x, foot, RINK, bool(left))
        m = A.step >= 0
        coat = m & (A.step == 5.0)
        A.lift(coat & ~shifted(m, 0, 1), 1.6)
        A.lift(coat & ~shifted(m, 1, 0) & shifted(m, 0, 1), 1.0)
        A.lift(coat & ~shifted(m, 0, -1), -1.0)
        T.lift(box(x + 1, foot, x + 10, foot + 1), -1.3)
        paste(T, A)
        if who == 'hop' and 7 <= p <= 17 and p != 12:
            dx, dy = at_pose(PETAL, p)
            T.dot(x + 8 + dx, foot - 6 + dy, 'sp_rosemary', 7.6)
            T.dot(x + 9 + dx, foot - 6 + dy, 'sp_rosemary', 5.6)


def paste(T, A, lift=0.0):
    on = A.step >= 0
    for i, name in enumerate(A.names):
        m = on & (A.name == i)
        T.put(m, name, A.step + lift)
    return on


# ---- the two lynxes
def lynx(T, art, p):
    x, kind, left, dy = at_pose(LYNX, p)
    foot = PLAN[art]['foot'] - 1
    ink = dict(l=('sp_lynx', 5.0), s=('sp_lynx', 1.4), w=('sp_lynx', 8.4), k=('sp_lynx', 0), e=('sp_lynx', 0), i=('sp_lynx', 2.0), n=('sp_flesh', 2.6), f=('sp_lynx', 3.0), d=('sp_lynx', 3.0), m=('sp_flesh', 1.4), t=('sp_flesh', 5.4))
    A = Tones()
    rows = cat_rows(kind, dy)
    A.sprite(rows, x, foot, ink, bool(left))
    m = A.step >= 0
    coat = m & (A.step == 5.0)
    A.lift(coat & ~shifted(m, 0, 1), 1.2)
    A.lift(coat & ~shifted(m, 1, 0) & shifted(m, 0, 1), .8)
    A.lift(coat & ~shifted(m, 0, -1), -1.0)
    s = sunpatch(art, p)
    A.lift(m & (A.step > 2.2), 1.3 * s - .5)
    T.lift(box(x + 2, foot + 1, x + 21, foot + 1), -1.6)
    paste(T, A)


SITTER = {
    'sit': ['..k..k..',
            '..l..l..',
            '..llll..',
            '.lelll..',
            '.wwlllk.',
            '..wwkll.',
            '..wwlsll',
            '..wllllsl',
            '..wlsllll',
            '..ll.lllk'],
    'wash': ['..k..k..',
             '..l..l..',
             '..llll..',
             '.lilll..',
             '.llwllk.',
             '.lwwkll.',
             '..lwlsll',
             '..wllllsl',
             '..wlsllll',
             '..ll.lllk'],
    'lick': ['..k..k..',
             '..l..l..',
             '..llll..',
             '.lilll..',
             'wwwlllk.',
             '.lwwkll.',
             '..lwlsll',
             '..wllllsl',
             '..wlsllll',
             '..ll.lllk'],
}


BASK = {0: 'sit', 20: 'wash', 21: 'lick', 22: 'wash', 23: 'lick', 24: 'wash', 25: 'lick', 26: 'wash', 27: 'sit'}                    # it has had the sun all the time, and washes a paw


def sitter(T, art, p):
    x, foot = PLAN[art]['sitter']
    ink = dict(l=('sp_lynx', 5.8), s=('sp_lynx', 2.0), w=('sp_lynx', 9.6), k=('sp_lynx', 0), e=('sp_lynx', .6), i=('sp_lynx', 3.0))
    T.sprite(SITTER[at_pose(BASK, p)], x, foot, ink)


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art)
    slope(T, art)
    sitter(T, art, p)
    rock(T, art, p)
    lynx(T, art, p)
    meadow(T, art)
    cork_oak(T, art, p)
    rosemary(T, art)
    rabbits(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lynx country')


if __name__ == '__main__':
    skies = {'first light': [(y, pk.shade('sp_firstlight', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
