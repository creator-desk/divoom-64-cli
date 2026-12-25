"""heavy-peonies: a row of peonies in an Indiana farmhouse garden, bowed to the grass by a night of rain, and an old man who lifts them one by one, for 19 May 2028, on a 64x64 LED panel.

The picture. Early and still, a dim wet sky with a band of pearl light over a dark hedge, the end of a white farmhouse with a lamp in its window. In front stands one row of five peonies, pink, white, pink, white and a big deep pink one at the right, with buds, cut leaves, thin water between the grass and a few lost petals. The gardener is a man of seventy with white hair, a straw hat, a blue work shirt and brown trousers.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The two flowers at the left are up already. He bends to the third, one hand on its stem and the other under its head, lifts it, gives it a small shake; drops fly, the stem springs, goes a pixel too far and stands. The fourth goes the same way, quicker. The fifth is the biggest and lies deepest. He holds out his hands, and before he touches it a drop runs out of it; it is lighter by that much, the stem slips up, and the rest follows by itself: it stands and shakes from side to side like a wet dog, all over him. He shuts his eyes and waits with drops falling from his hat. Then he laughs.

How the loop closes. All by the same water. What the big flower throws off lands in its two neighbours, and one after the other they sink back to the grass. What stood in the brim of his hat runs out when he tips it to the flower, straight back into the flower, and that bows down too. So three heads lie on the grass again, two stand, and he goes back to the third.

The face. The light text pair stands on the deep top of the sky, which pales only below the date. Hedge, man, flowers and every drop stay below row 28; the roof of the house stands still at the left, two rows under the date and beside it. The art version raises the garden by six rows, opens the sky and shows the porch, and in front the lawn with its puddles and the tips of the next row.

Facts, each from a page that was read. State of Indiana, questions and answers: the peony was adopted as state flower by the General Assembly in 1957 and blooms the last of May and early June. Purdue University, Indiana Yard and Garden: the zinnia was the state flower from 1931 to 1957; peonies blossom from as early as April to as late as June, by cultivar and weather, and stand 2 to 4 feet high; double ones get so top heavy that they fall over. Purdue Extension, HO-76: heavy flowers will likely droop to the ground without support. Longwood Gardens, Paeonia lactiflora: foliage 0.6 to 0.9 m high, flowers 7.6 to 15.2 cm across. Iowa State University Extension: double or triple the petals are too heavy for the stems; divided leaves with lance-shaped leaflets. Ask Extension: rain makes heavy blooms flop. BC Living: blooms fill up with rain, and stems bent that way do not straighten again. Sunrise in central Indiana on 19 May 2028, computed with the usual solar equations: 6:27 local daylight time at a bearing of 63 degrees; the sun is behind cloud.

Sizes. The man is 22 rows without his hat for about 1.72 m, 13 px to the metre. A flower is 9 px across, the big one 11, where life at his scale would give 2; so the heads are about five times too large against him, or nobody would see a petal. The plants stand 18 rows high, where 12 would do.

Where it departs from life. Beside the size: a stem bent by rain seldom stands up again by itself, and no flower shakes itself. That rain is shaken out of peonies by hand is common garden practice; no institution's page that says so was found.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'heavy-peonies'
FRAMES, SPEED = 48, 200
META = {"title": "Heavy Heads", "category": "nature",
        "description": "A farmhouse garden in Indiana, early in the morning after a night of rain. The peonies have drunk too much: a whole row of pink and white heads lies bowed to the wet grass. An old man in a straw hat lifts one after another and gives each a small shake, and up it stands. The last one is the biggest and does not wait for him. It shakes itself like a wet dog, all over the gardener. He tips his hat to it, and the water in the brim runs straight back into the flower. "
                       "#indiana #peonies #garden #rain #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'in_peony': pk.make_ramp(['#5A1E48', '#A43C70', '#E0709C', '#F6A8C0', '#FCD8DE', '#FFFAF6']),
    # ---- carried over through Maryland's opener from earlier series, colours unchanged
    'in_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'in_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'in_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'in_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'in_newleaf': pk.make_ramp(['#2C4A2E', '#558038', '#8CB446', '#BED668', '#E6F0A6', '#FDFEE4']),
    'in_pearlsky': pk.make_ramp(['#44526A', '#71818F', '#9DABB1', '#C3CCCA', '#E2E5DC', '#FAFAF0']),
    'in_rainlight': pk.make_ramp(['#263A40', '#48625F', '#7A928A', '#AABCAE', '#D4DECC', '#F6F8E8']),
    'in_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'in_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'in_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'in_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'in_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('in_pearlsky', 'in_rainlight',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan. UP: rows the whole garden stands higher in the art version. All rows below are the face's
UP = {False: 0, True: 6}
FOOT, BED = 57, 60                       # the row of his soles; the row in which the stems come out of the ground
#          column of the foot, length of the stem, colour, size, lean
PLANTS = ((5, 10, 'pink', 'small', .05), (15, 9, 'white', 'other', .0), (25, 9, 'pink', 'other', .04), (35, 9, 'white', 'small', .06), (48, 9, 'rose', 'big', .16))

# ---- what happens, pose by pose (32 poses). BOW: how far the stem of a plant is bent, 0 upright, 1 with the head on the grass
BOW = ({0: 0}, {0: 0},
       {0: 1, 1: .7, 2: .38, 3: .33, 4: .38, 5: -.06, 6: .05, 7: 0, 20: .3, 21: .65, 22: 1},
       {0: 1, 8: .7, 9: .38, 10: .33, 11: -.06, 12: 0, 17: .3, 18: .65, 19: 1},
       {0: 1, 14: .9, 15: .5, 16: -.1, 17: .1, 18: -.1, 19: .1, 20: -.08, 21: .06, 22: 0, 25: .1, 26: .22, 27: .6, 28: 1})
#      pose: (figure, column of his hips, 1 facing right or -1 left, how far his near and his far foot are ahead of their place under the hips, the foot whose heel is up).
#      In every change of pose one foot stays where it is: he gets up over his own shoes and steps on with one foot at a time
MAN = {0: ('low', 20, 1, 4, 4, ''), 1: ('lift', 20, 1, 4, 4, ''), 5: ('stand', 24, 1, 0, 0, ''), 6: ('walk', 28, 1, -4, 4, 'near'), 7: ('low', 30, 1, 2, 2, ''), 8: ('lift', 30, 1, 2, 2, ''), 11: ('stand', 32, 1, 0, 0, ''), 12: ('walk', 36, 1, -4, 4, 'near'),
       13: ('reach', 38, 1, -4, 2, 'near'), 14: ('start', 34, 1, 0, 0, ''), 17: ('shut', 34, 1, 0, 0, ''), 22: ('wet', 34, 1, 0, 0, ''), 23: ('laugh', 34, 1, 0, 0, ''), 24: ('hat', 34, 1, 0, 0, ''), 25: ('tip', 37, 1, -3, 3, 'near'),
       28: ('laugh', 35, 1, -1, -1, ''), 29: ('walk', 31, -1, -3, 2, 'near'), 30: ('walk', 29, -1, 0, 0, ''), 31: ('walk', 27, -1, -2, 3, 'near')}
#      drops: (pose of birth, column, row, columns a pose, rows a pose at first); each falls faster until it is in the grass
DROPS = ((3, 37, 49, .9, -2.6), (4, 38, 53, 1.8, -.4), (9, 47, 48, .8, -2.4), (10, 47, 54, 1.4, .1),
         (2, 36, 50, 1.5, -1.5), (2, 33, 54, .4, 0), (3, 38, 52, 1.6, -.6), (3, 35, 55, .7, .4), (3, 34, 48, .5, -2.2), (4, 37, 50, 1.2, -1.8), (4, 34, 55, .3, .5),
         (8, 45, 53, .8, .2), (9, 47, 50, 1.4, -1.4), (9, 43, 54, .3, .2), (9, 44, 48, .5, -2.0), (10, 48, 52, 1.5, -.8), (10, 45, 55, .6, .4), (13, 54, 60, 0, 1.5), (14, 52, 56, .2, .5),
         (15, 47, 45, -2.6, -3.4), (15, 53, 43, 1.6, -2.6), (16, 46, 43, -3.6, -3.6), (16, 48, 41, -1.6, -4.0), (16, 57, 46, 2.0, -2.2), (17, 45, 44, -3.2, -3.0), (17, 49, 41, -4.4, -4.2), (17, 55, 42, 1.4, -3.2),
         (18, 46, 45, -2.4, -3.2), (18, 47, 42, -5.0, -4.0), (18, 58, 45, 1.4, -1.6), (19, 46, 43, -3.8, -3.4), (19, 48, 41, -5.4, -3.6), (19, 56, 43, 1.8, -2.4), (20, 45, 45, -2.2, -2.8), (20, 57, 46, 1.2, -1.0), (21, 46, 46, -1.6, -1.6))
GRAVITY = 1.15


def garden(T, p, art):
    """Sky, farmhouse, hedge, lawn and bed; nothing in it moves."""
    d = UP[art]
    sky = {False: ((0, 0), (12, .2), (25, .7), (28, 2.4), (30, 5.6), (33, 6.8), (40, 7.2)), True: ((0, 1.6), (9, 3.0), (16, 4.6), (22, 6.0), (27, 7.0), (36, 7.4))}[art]
    T.put(YY < FOOT, 'in_rainlight', whole(np.interp(YY, *zip(*sky)), 4))
    for y, x0, x1 in ((12, 34, 58), (13, 28, 63), (19, 40, 63)) if art else ():      # the last of the rain clouds
        T.lift((YY == y) & (XX >= x0) & (XX <= x1), .5)
    farmhouse(T, d)
    # the hedge: dark, of round bushes that run together, each with a soft light on its shoulder
    top = 35 - d + np.round(1.6 * vn(XX / 6.0, 0 * XX, 1.0, 3) - .8)
    T.put(YY >= top, 'in_mosswool', 1.0)
    for i, (x, y, r) in enumerate(BUSHES):
        u, v = XX - x, YY - (y - d)
        T.put((YY >= top) & (u ** 2 + (1.3 * v) ** 2 < r * r), 'in_mosswool', 1.5)
    T.put((YY >= top) & (vn(XX / 1.7, YY / 1.3, 1.0, 21) > .70) & (T.step > 1.2), 'in_mosswool', 2.2)
    T.put(YY == top, 'in_mosswool', 3.0)
    # the wet lawn, dark under the hedge, and the bed
    T.put(YY >= 52 - d, 'in_youngleaf', whole(np.interp(YY, (52 - d, 55 - d, 63), (1.0, 1.8, 1.2)) + .5 * (vn(XX / 5.0, YY / 1.1, 1.0, 4) > .6), 2))

    # what the night has left: thin water between the grass, and a few petals
    for y, x0, x1 in PUDDLE[art]:
        T.put((YY == y) & (XX >= x0) & (XX <= x1), 'in_rainlight', 5.0)
    for x, y, c in PETALS[art]:
        T.dot(x, y, 'in_peony', c)
        T.dot(x + 1, y, 'in_peony', c + 1)


PUDDLE = {False: ((62, 22, 27), (63, 19, 33), (63, 52, 57)), True: ((59, 24, 33), (60, 19, 38), (61, 17, 36), (62, 22, 31), (58, 44, 49), (59, 42, 51))}
PETALS = {False: ((10, 63, 6.0), (44, 63, 8.0)), True: ((9, 60, 6.0), (13, 62, 7.6), (39, 58, 8.0), (28, 60, 7.0), (47, 62, 5.0))}
BUSHES = ((3, 41, 6), (12, 46, 5), (14, 38, 5), (23, 42, 6), (32, 47, 5), (33, 38, 5), (42, 42, 6), (51, 46, 5), (52, 38, 5), (60, 42, 6))


def farmhouse(T, d):
    """The end of a white farmhouse beyond the hedge: clapboards, a low roof, a window with a lamp, and in the art version its porch."""
    top = 10 if d else 24
    T.put((XX <= 11) & (YY >= top + 5) & (YY < 36), 'in_pearlsky', np.where((YY - top) % 2 == 0, 6.8, 5.8))
    for k in range(5):                                                      # the roof, falling toward us
        T.put((YY == top + k) & (XX <= 9 + k), 'in_greystone', 2.6 if k < 4 else 1.4)
    T.put((YY == top) & (XX <= 9), 'in_greystone', 4.0)
    T.put((XX >= 3) & (XX <= 7) & (YY >= top + 6) & (YY <= top + 9), 'in_pearlsky', 8.6)
    T.put((XX >= 4) & (XX <= 6) & (YY >= top + 7) & (YY <= top + 9), 'in_honeywood', 6.4)
    if d:
        T.put((YY >= 21) & (YY <= 22) & (XX <= 18), 'in_greystone', np.where(YY == 21, 4.0, 2.0))
        T.put((XX <= 16) & (YY > 22) & (YY < 36), 'in_pearlsky', np.where(YY % 2 == 0, 3.6, 3.0))
        T.put((XX >= 10) & (XX <= 13) & (YY > 22) & (YY < 36), 'in_greystone', 1.2)
        T.put(((XX == 16) | (XX == 8)) & (YY > 22) & (YY < 36), 'in_pearlsky', 7.4)
        T.put((XX <= 16) & (YY == 27), 'in_pearlsky', 6.0)


# the flower from three sides. l the light on the rims, b the petals, d the folds, D the depth between them, G the calyx.
# up: a ball of petals over a notch and a wide saucer of guard petals. side: lying over to the right, narrow at the calyx, open and ruffled away from the stem.
# down: bowed onto the grass, the guard petals a light edge at the stem. The four smaller flowers share two patterns of folds
HEADS = {('up', 'small'): ['..lll.l..', '.lbbdbbl.', 'lbbddbbbl', 'bbbbbbddb', 'bddbbbbb.', '.bbDddb..', 'llbbbbbll', '.dbbdbbd.', '...GGG...'],
         ('up', 'other'): ['..l.lll..', '.lbbdbbl.', 'lbbbbddbl', 'bddbbbbbb', '.bbbddbbd', '..bdDbb..', 'llbbbbbll', '.dbbbdbd.', '...GGG...'],
         ('side', 'small'): ['....lll..', '..bbbbdl.', '.bbdbbbbl', 'Gbbbdbbdl', 'Gbbbbdbl.', 'Gbddbbbbl', '.bbbdbbdl', '..bbbdbl.', '....dll..'],
         ('down', 'small'): ['...lll...', '.lbbbbll.', 'llbbbddbl', 'Glddbbbbb', 'Glbbddbbd', 'llbbbbddb', '.lbddbbbd', '..bb.bdd.'],
         ('down', 'other'): ['...lll...', '.lbbbbll.', 'llddbbbbl', 'Glbbbddbb', 'Glddbbbbd', 'llbbdDbbb', '.lbbbbddd', '..bdd.bb.'],
         ('up', 'big'): ['...lll.ll..', '..lbbblbbl.', '.lbbbbdbbdl', 'lbbdbbbddbb', 'bbbbddbbbbb', 'bdbbbbbbbdd', 'bbddbbbdDd.', '.dbbdddbb..', 'lbbbbbbbbbl', '.dbbbdbbbd.', '....GGG....'],
         ('side', 'big'): ['.....lll...', '...bbbbdll.', '..bbdbbbbbl', '.bbbbddbbdl', 'Gbbbbbbdbl.', 'Gbddbbbbbbl', 'Gbbbddbbbdl', '.bbbbbbdbl.', '..bdbbbbdbl', '...bddbbbl.', '.....ddll..'],
         ('down', 'big'): ['...lllll...', '..lbbbbbll.', '.lbbbbbbbbl', 'llbbbbdddbl', 'Glddbbbbbdb', 'Glbbdddbbbb', 'Glbbbbbddbb', 'llddbbbbbbd', '.lbbdDbbbd.', '...dd.bdd..']}
TONES = {'pink': {'l': ('in_peony', 7.4), 'b': ('in_peony', 5.8), 'd': ('in_peony', 4.4), 'D': ('in_peony', 3.0), 'G': ('in_youngleaf', 3.4)},
         'rose': {'l': ('in_peony', 6.8), 'b': ('in_peony', 5.0), 'd': ('in_peony', 3.6), 'D': ('in_peony', 2.2), 'G': ('in_youngleaf', 3.4)},
         'white': {'l': ('in_peony', 9.6), 'b': ('in_peony', 8.4), 'd': ('in_peony', 7.0), 'D': ('in_newleaf', 7.0), 'G': ('in_youngleaf', 3.4)}}


def stem(plant, bow):
    """The stem as one clean arch of constant length: points from the ground to the flower, and the way it looks at its end."""
    x, L, _, size, lean = plant
    turn = lean + bow * 2.75
    s = np.linspace(0, 1, 40)
    a = turn * s ** 1.7                      # stiff at the foot, giving way toward the flower
    ds = L / (len(s) - 1)
    px = x + np.concatenate([[0], np.cumsum(np.sin(a[1:]) * ds)])
    py = BED - np.concatenate([[0], np.cumsum(np.cos(a[1:]) * ds)])
    return px, py, turn


def flower(T, i, p, art, part):
    d = UP[art]
    plant = PLANTS[i]
    px, py, turn = stem(plant, at_pose(BOW[i], p))
    if part == 'stem':
        for x, y in zip(px, py):
            T.dot(x, y - d, 'in_youngleaf', 4.4)
        return
    size = plant[3]
    big = size == 'big'
    if turn < .85:
        rows, ax, ay = HEADS['up', size], (5 if big else 4), (9 if big else 7)
    elif turn < 2.2:
        rows, ax, ay = HEADS['side', 'big' if big else 'small'], 1, (5 if big else 4)
    else:
        rows, ax, ay = HEADS['down', size], 1, (5 if big else 3)
    x0, y0 = int(round(px[-1])) - ax, int(round(py[-1])) - ay - d
    if turn >= 2.2:
        y0 = min(y0, BED + 1 - d - len(rows) + 1)
    T.sprite(rows, x0, y0 + len(rows) - 1, TONES[plant[2]])


# peony leaves are cut deep into pointed parts, three and three together
FOLIAGE = {'k': ('in_youngleaf', .2), 'm': ('in_youngleaf', 1.0), 'g': ('in_youngleaf', 2.8), 'h': ('in_youngleaf', 4.0)}
CLUMP = ['.....h.....', '..h..g..h..', '..gg.g.gg..', 'h..ggggg..h', 'gg.mggmm.gg', '.gggmmmggg.', '..mmmkmmm..']
BUD = ['ll..', 'lbb.', 'bbd.', '.G..', '.GG.', '..G.']                          # a round bud on a short stem of its own


def leaves(T, i, art):
    x, d = PLANTS[i][0], UP[art]
    T.sprite(CLUMP, x - 5, BED + 2 - d, FOLIAGE, flip=i % 2 == 1)


HE = {'c': ('in_straw', 7.0), 'C': ('in_straw', 5.4), 'k': ('in_denim', 2.0), 'r': ('in_straw', 6.2), 'w': ('in_hair', 9.8), 'W': ('in_hair', 8.8), 's': ('in_skinolive', 5.4), 'S': ('in_skinolive', 3.6),
      'e': ('in_hair', .4), 'n': ('in_skinolive', 4.4), 'm': ('in_skinolive', 4.2), 'N': ('in_skinolive', 4.0), 'M': ('in_skinolive', 3.2), 'B': ('in_shirtblue', 4.6), 'D': ('in_shirtblue', 3.0), 'L': ('in_shirtblue', 6.0),
      't': ('in_honeywood', 1.8), 'T': ('in_honeywood', .8), 'o': ('in_hair', 1.0), 'O': ('in_hair', 1.8)}
HAT = ['...cccC...', '...kkkk...', 'rrrrrrrrr.']
TIPPED = ['.....cccC....', '.....kkkk....', '..rrrrr......', '......rrrrr..']             # pushed forward by the brim, its front a row lower
#       hair and brow, eye, nose, lip, mouth, chin, neck
FACES = {'open': ['..Wwsss..', '..Wwses..', '..Wssssn.', '..sssss..', '..ssmms..', '...sss...', '...SS....'],
         'shut': ['..Wwsss..', '..WwsSs..', '..WssssN.', '..sssss..', '..ssmms..', '...sss...', '...SS....'],
         'laugh': ['..Wwsss..', '..WwsSs..', '..WssssN.', '..sssss..', '..ssMMs..', '...sss...', '...SS....']}
#        body: column 3 of a row is the column of his hips; in UPRIGHT the last row is the soles, the others end at the hips and get their legs from leg()
UPRIGHT = ['...LBB...', '..LBBBD..', '..LBBBBD.', '..LBBBBD.', '..LBBBBD.', '..LBBBBD.', '..LBBBBD.', '..ttttT..', '..tttTT..', '..tttTT..', '..tt.TT..', '..tt.TT..', '..tt.TT..', '..ooo.OO.']
LEAN = ['.....LBB...', '....LBBBB..', '....LBBBBD.', '...LBBBBD..', '...LBBBBD..', '..LBBBBD...', '..LBBBDD...']
STOOP = ['.......LBB...', '.....LBBBBB..', '...LLBBBBBD..', '..LBBBBBBD...', '.tLBBBBDD....', '.tttBBDD.....']
BEND = ['......LBB...', '....LBBBBB..', '...LBBBBBD..', '...LBBBBBD..', '..LBBBBDD...', '..LBBBDD....', '.tLBBDD.....']
#        hips, how high over the soles
HIPS = {'upright': 6.0, 'lean': 6.0, 'bend': 4.5, 'stoop': 4.5}
#        body, the head's shift from upright, near and far shoulder (columns from the hips, rows from the soles)
TRUNK = 7                                # rows of UPRIGHT above the legs
BODY = {'upright': (UPRIGHT, (0, 0), (1.5, -11.5), (3.0, -11.5)), 
        'lean': (LEAN, (3, 0), (4.0, -11.5), (5.5, -11.5)), 'bend': (BEND, (4, 3), (5.5, -8.5), (7.0, -8.5)), 'stoop': (STOOP, (5, 4), (6.5, -8.0), (7.6, -8.0))}
#        figure: body, face, near hand, far hand (None: at the flower he is lifting)
POSES = {'low': ('stoop', 'open', None, None), 'lift': ('bend', 'open', None, None), 'stand': ('upright', 'open', (7.5, -10.0), (8.5, -12.0)), 'walk': ('upright', 'open', (6.5, -8.5), (8.0, -10.5)),
         'reach': ('bend', 'open', (11.5, -4.5), (13.5, -6.5)), 'start': ('upright', 'open', (7.5, -14.5), (9.5, -11.5)), 'shut': ('upright', 'shut', (7.5, -9.5), (8.0, -12.5)), 'wet': ('upright', 'open', (7.5, -9.5), (8.0, -12.5)),
         'laugh': ('upright', 'laugh', (7.5, -9.5), (8.5, -12.0)), 'hat': ('upright', 'laugh', (7.5, -9.5), (6.2, -19.4)), 'tip': ('lean', 'laugh', (9.0, -10.5), (9.2, -18.2))}
BONE = 4.4
SHANK = 3.3                              # thigh and shin, one length each


def elbow(s, h):
    """The elbow between shoulder and hand, both bones BONE long, behind the line when the hand is low, below or in front of it when the hand is level or high. Raises when the hand is out of reach."""
    dx, dy = h[0] - s[0], h[1] - s[1]
    r = np.hypot(dx, dy)
    if not 3.0 <= r <= 2 * BONE:
        raise ValueError(f'hand {h} is {r:.2f} from the shoulder {s}')
    k = np.sqrt(BONE ** 2 - r * r / 4) / r
    a, b = (s[0] + dx / 2 - dy * k, s[1] + dy / 2 + dx * k), (s[0] + dx / 2 + dy * k, s[1] + dy / 2 - dx * k)
    return (min if dy > abs(dx) else max)(a, b, key=lambda q: q[0] if abs(dy) > abs(dx) else q[1])


def limb(T, s, h, x, y, face, tones):
    """One arm in a long sleeve, two pixels thick, with a hand of two by two."""
    e = elbow(s, h)
    for a, b in ((s, e), (e, h)):
        flat = abs(b[0] - a[0]) > abs(b[1] - a[1])
        for t in np.linspace(0, 1, 10):
            u, v = np.floor(a[0] + (b[0] - a[0]) * t), np.floor(a[1] + (b[1] - a[1]) * t)
            for k in (1, 0):
                T.dot(x + face * (u + (0 if flat else k)), y + v + (k if flat else 0), *tones[k])
    for i in (0, 1):
        for j in (0, 1):
            T.dot(x + face * (np.floor(h[0]) + i), y + np.floor(h[1]) + j, *(HE['s'] if j == 0 or i else HE['S']))


def leg(T, hip, ankle, x, y, face, cloth, shoe, heel):
    """One leg from hip to ankle, thigh and shin SHANK long, the knee forward, two pixels thick, with the shoes of UPRIGHT. Raises when the foot is out of reach."""
    dx, dy = ankle[0] - hip[0], ankle[1] - heel - hip[1]
    r = np.hypot(dx, dy)
    if r > 2 * SHANK:
        raise ValueError(f'foot {ankle} is {r:.2f} from the hip {hip}')
    k = np.sqrt(SHANK ** 2 - r * r / 4) / r
    knee = hip[0] + dx / 2 + dy * k, hip[1] + dy / 2 - dx * k
    for a, b in ((hip, knee), (knee, (ankle[0], ankle[1] - heel))):
        for t in np.linspace(0, 1, 12):
            u, v = np.floor(a[0] + (b[0] - a[0]) * t + .5), np.floor(a[1] + (b[1] - a[1]) * t + .5)
            for i in (0, 1):
                for j in range(1 + (abs(b[0] - a[0]) > 1.5 * abs(b[1] - a[1]))):
                    T.dot(x + face * (u + i), y + v + j, *HE[cloth])
    for i in range(3) if shoe == 'o' else (1, 2):
        T.dot(x + face * (ankle[0] + i), y - (heel and i == 0), *HE[shoe])


NEAR, FAR = (HE['L'], HE['B']), (HE['D'], HE['D'])
WORK = {0: 2, 1: 2, 2: 2, 3: 2, 4: 2, 7: 3, 8: 3, 9: 3, 10: 3}               # which flower he has in his hands


def grip(i, p, x):
    """Where his hands go: the near one on the stem of flower i, the far one under its head."""
    foot = PLANTS[i][0]
    (a, b), (c, e) = ((1.5, -6.5), (3.0, -3.5)) if p in (0, 7) else ((1.2, -4.5), (4.5, -3.8)) if p == 1 else ((1.2, -4.5), (3.5, -3.0)) if p == 8 else ((1.2, -4.5), (5.5, -4.0))
    shake = {2: .5, 3: -.5, 9: .5}.get(p, 0)
    return (foot + a - x, BED + b - FOOT), (foot + c + shake - x, BED + e - FOOT)


def man(T, p, art, part):
    """part 'body': he himself; 'arm': the near arm while it works, before the stem it holds. The other hand lies behind the petals it bears."""
    name, x, face, near_foot, far_foot, heel = at_pose(MAN, p)
    body, look, near, far = POSES[name]
    rows, (hx, hy), sn, sf = BODY[body]
    y = FOOT - UP[art]
    flip = face < 0
    if near is None:
        near, far = grip(WORK[p], p, x)
    x0 = x - 3 if not flip else x + 3 - len(rows[0]) + 1
    if part == 'body':
        limb(T, sf, far, x, y, face, FAR)
        if near_foot or far_foot or heel or len(rows) < len(UPRIGHT):
            high = HIPS[body]
            in_front = 0 if high > 5 else 1                                   # when he bends, his hips lie a little farther forward in the drawing
            leg(T, (2 - in_front / 2, -high), (2 + far_foot, -1), x, y, face, 'T', 'O', heel == 'far')
            leg(T, (in_front - 1, -high), (near_foot - 1, -1), x, y, face, 't', 'o', heel == 'near')
            rows = rows[:TRUNK]
            T.sprite(rows, x0, y - int(high + .5) - 1, HE, flip)
        else:
            T.sprite(rows, x0, y, HE, flip)
        T.sprite(FACES[look], x - 3 + hx if not flip else x + 3 - hx - 8, y - 14 + hy, HE, flip)
        if name == 'tip':
            T.sprite(TIPPED, x - 3 + hx, y - 20 + hy, HE)
            T.dot(x + 8 + hx, y - 20 + hy, 'in_rainlight', 8.4)
        else:
            T.sprite(HAT, x - 3 + hx if not flip else x + 3 - hx - 9, y - 21 + hy, HE, flip)
            if 19 <= p <= 24:                                                  # the shower stands in the brim
                T.dot(x + 3 + hx, y - 22 + hy, 'in_rainlight', 8.4)
                T.dot(x + 4 + hx, y - 22 + hy, 'in_rainlight', 7.4)
        if name not in ('low', 'lift'):
            limb(T, sn, near, x, y, face, NEAR)
    elif name in ('low', 'lift'):
        limb(T, sn, near, x, y, face, NEAR)


def drops(T, p, art):
    """Single drops on their arcs, those that run off the hat's brim, and the water that goes from the brim back into the flower."""
    d = UP[art]
    face = np.isin(T.name, [T.index('in_skinolive'), T.index('in_hair')])     # none crosses his face: they would be tears
    face |= np.roll(face, 1, 1) | np.roll(face, -1, 1)

    def dot(x, y, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N and not face[y, x]:
            T.dot(x, y, 'in_rainlight', step)

    for born, x, y, u, v in DROPS:
        t = p - born
        if 0 <= t < 4:
            r = y + v * t + GRAVITY * t * t / 2 * 1.6
            if (t or v < 0 or born > 12) and r < BED + 1:
                dot(x + u * t, r - d, 9.0)
    for born, x in BRIM:
        t = p - born
        if 0 <= t < 4:
            dot(x, 37 + (0, 3, 9, 18)[t] - d, 9.0)
    if p in POUR:
        for x, y in POUR[p]:
            dot(x, y - d, 8.6)


BRIM = ((18, 40), (19, 30), (20, 40), (21, 30), (22, 40))
POUR = {25: ((49, 38), (49, 39), (49, 40), (49, 41)), 26: ((49, 38), (49, 39), (49, 40), (49, 41), (50, 42), (50, 43)), 28: ((49, 44),), 29: ((49, 56),)}


def scene(p, art):
    p = p % BEATS
    T = Tones()
    garden(T, p, art)
    for i in range(5):
        leaves(T, i, art)
    T.sprite(BUD, 9, 57 - UP[art], TONES['pink'])
    if art:                                                                 # the tips of the next row, near us
        T.sprite(CLUMP, 52, 65, FOLIAGE)
        T.sprite(BUD, 58, 63, TONES['pink'])
    man(T, p, art, 'body')
    for i in range(5):
        flower(T, i, p, art, 'stem')
    for i in range(5):
        flower(T, i, p, art, 'head')
    man(T, p, art, 'arm')
    drops(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'heavy heads')


if __name__ == '__main__':
    skies = {'the wet sky': [(y, pk.shade('in_rainlight', s)) for y, s in ((0, 0), (24, .7))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
