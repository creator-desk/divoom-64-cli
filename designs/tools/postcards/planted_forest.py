"""planted-forest: at the tree nursery near Halsey two workers lift tiny pines from sandy beds and tie them, below a dark forest that people planted by hand, while a blue jay steals a label; Nebraska, for the held week, 23 March 2029, on a 64x64 LED panel

The picture. A cool grey morning. A high wall of pines stands on a dune, dark blue-green and quiet, with light on the ends of a few boughs. At its foot long beds of sand spread and bend toward us, small upright tufts in loose rows on them with gaps where trees have been lifted. A woman in a red jacket and a slate-blue woolly cap kneels upright on folded legs; a man in a yellow jacket has one knee on the ground. The trees beside them reach their ankles. Close by on the right stands a big old pine with one low bough, its needles hanging, and from the bough hang three pale strips, each at its own height and slant: labels.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She bends to the bed, lifts three seedlings, lets the sand fall off the roots and hands them over; he ties them with one pale band while she leans a hand on the corner of the box and waits. The jay comes a hop nearer each time nobody looks; when she straightens up it studies the sky. It pulls the label out of the end of the bed and turns round, and both people are looking at it. For five poses nobody moves. Then it flies up to its bough and pushes the label in.

How the loop closes. The bough has three places, and all are taken. The new label goes into the place of an old one, the old one is pushed out, turns over as it drops past the bough and stands in the sand at the end of the bed, where one was missing. So there are three in the tree and one in the bed again, and the jay comes back down for it. He lays the bundle in a low wooden box of bundles, where it sinks among the others, and she bends to the bed. What she lifts comes from behind the front row of tufts, so no tuft in view is lost and none grows back.

The face. The pines fill the picture from the first row, dark and even behind the light text pair; the crowns behind clock and date keep to two close steps. People, beds, bough and jay are all below row 28, so nothing near the text changes. The art version lifts the ground by four rows and opens a band of grey sky, with pointed crowns and old open ones on bare trunks.

Facts, each from a page that was read. The nursery dates from 1902 and its first seed was sown that November; ponderosa pine, jack pine and eastern redcedar did best, and seedlings were packed in the field behind the lifting bar and kept for planting in spring (history of the nursery in the proceedings of the Forest and Conservation Nursery Associations, 1995). Planting of the forest began in 1903, about 25,000 acres near Halsey, the largest hand-planted forest in the United States (University of Nebraska, Halsey wildfire research pages). The nursery still has 46 irrigated acres of beds, with a raised sand bed shown to visitors, and a gentle tug brings a seedling up with clean roots (Upper Big Blue Natural Resources District). Graded trees are often tied in counted bundles (Forest Nursery Manual); on request a band goes round about 25 (Native Plant Network). Young blue jays snatch bright things and carry them about until they lose interest (Wikipedia, Blue jay).

Sizes. The people are drawn at 16 px to the metre: kneeling, an adult is stature less the lower leg, 1.24 to 1.33 m by the 2012 survey tables (Ergonomics Center, North Carolina State), 20 to 21 px without the hat. A two-year ponderosa seedling has a shoot of at least 10 to 15 cm and roots cut to 23 to 30 (Native Plant Network): 2 px and 4 to 5 px, drawn 2 to 3 px in the bed and 7 px with roots in the hand. A bed is 4 feet wide (Food and Agriculture Organization, nursery practice): 19 px seen from above, 2 to 9 rows as we see it, lying flat.

Larger or smaller than life. A blue jay is 22 to 30 cm long, 4 to 5 px here; it is drawn 13 px from bill to tail, about two and a half times too large, or one could not tell what it is. The labels are enlarged in the same way. A ponderosa pine in Nebraska grows to 50 to 75 feet (Nebraska Forest Service), so the forest would stand six to ten times higher than the picture; it is drawn as if far off, at 1 to 1.5 px to the metre, though it stands close behind the beds. The bough of the near pine hangs lower than such an old tree would keep it. The jay's collection is invented.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'planted-forest'
FRAMES, SPEED = 48, 200
META = {"title": "The Planted Forest", "category": "nature",
        "description": "A cool grey morning at the tree nursery near Halsey, Nebraska. Two workers lift tiny pines from sandy beds and tie them in a bundle, small enough to hold in two hands. The dark forest on the dunes behind them was planted the same way, by hand. A blue jay has its eye on the label at the end of the bed. Its tree is full of labels already, so when a new one goes in, an old one falls out. "
                       "#pinetree #nebraska #pixelart"}
# the series' text pair for dark woods
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ne_dunegrass': pk.make_ramp(['#2A3440', '#525A48', '#84845A', '#B8AE76', '#E0D2A0', '#FCF4D4']),
    'ne_nurserygrey': pk.make_ramp(['#3C4C62', '#667A8E', '#94A6B0', '#BECACA', '#E0E4DC', '#FAFAF0']),
    'ne_nightpine': pk.make_ramp(['#0C1A2A', '#1C3440', '#345456', '#628078', '#A2B49C', '#E2E8CE']),
    'ne_seedbed': pk.make_ramp(['#382A36', '#6A5250', '#9C7E6A', '#C8AC8A', '#E8D4B0', '#FFF6DE']),
    'ne_seedling': pk.make_ramp(['#12302E', '#24563E', '#488246', '#84AE58', '#C4D484', '#F2F6C8']),
    # ---- carried over through Ohio's opener from earlier series, colours unchanged
    'ne_heronblue': pk.make_ramp(['#161E34', '#344460', '#5C7090', '#8E9EB4', '#C6CED2', '#F6F6EE']),
    'ne_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'ne_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'ne_wallblue': pk.make_ramp(['#1A2060', '#28429C', '#3E74C6', '#74A8DC', '#B4D4E4', '#F0F4E8']),
    'ne_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'ne_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'ne_corkbark': pk.make_ramp(['#2A1626', '#562C2E', '#8A4A38', '#B87454', '#D8A684', '#F2DAC0']),
    'ne_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ne_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ne_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ne_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ne_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ne_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ne_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('ne_nurserygrey',)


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


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


# ---- the plan, in the rows of the face version; the art version lifts the ground and everything on it
LIFT = {True: 4, False: 0}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- the forest: every crown is a loose pile of needle clumps on a trunk that is bare below
P = 'ne_nightpine'


PINES = (['......L.......',
          '.....Lm.......',
          '.....mmd......',
          '....mmmd......',
          '....dmmmm.....',
          '..mmmmdmmL....',
          '.LLmmmdmmmL...',
          '.Lmmdmmmdd....',
          '...ddmmmmmm...',
          '..mmmmdmmmmd..',
          '.mmmmmddmmmmm.',
          '.ddmmdmmmmmLL.',
          '...dmmmmmdmdL.',
          '.mmmmmmddmmm..',
          'LLmmmmmmdmmmm.',
          'Lmmddmmmmdddd.',
          '.dd..dt.dmmd..',
          '......tT.dd...',
          '......tT......'],
         ['...mmm....',
          '..mmmmd...',
          '.mmmmmmL..',
          '..dmmdmLL.',
          '.mmddmmmd.',
          'mmmmmmmmd.',
          'LLmmmdmmd.',
          'Lddmdmmmmm',
          '..dmmmmmmm',
          '.mmmmmmmdd',
          '.mmmmdmmd.',
          '.dmmd.tdd.',
          '..dd..tT..',
          '......tT..'],
         ['....m....',
          '...mmd...',
          '...mmm...',
          '..mmmdm..',
          '...mdmmm.',
          '..mmmmmL.',
          '.mmmmmdLL',
          '..dmdmmm.',
          '.mmdmmmmd',
          'mmmmmmmd.',
          'mdmmmdmm.',
          '..ddmmmmd',
          '.mmmmmmd.',
          'LLmmmdd..',
          'Lddd.tT..',
          '.....tT..'],
         ['.....mmmm...',                                                     # old and open, in loose shelves on a bare trunk
          '..mmmmmmmm..',
          '.mmmdmmmmmm.',
          '..dd.tmmdd..',
          '.....tT.....',
          '.....tT.mmm.',
          'mmmm.tmmmmmm',
          'mmmmmtTddmd.',
          '.dd..tT.....',
          '.....tT.....',
          '.....tT.....',
          '.....tT.....',
          '.....tT.....'],
         ['....mmm..',
          '..mmmmmm.',
          '.mmmddmmm',
          '..dd.tTd.',
          'mmm..tT..',
          'dmmmmtT..',
          '..dd.tmmm',
          '.....tTdd',
          '.....tT..',
          '.....tT..',
          '.....tT..'])


def pine(T, kind, x, top, tones, flip, bare=''):
    """One of the hand-drawn pines over a seam of shade. tones: shade, needles, needles beside a lit tip, lit tips on the ends of a few boughs. bare: its trunk is seen, and runs on down to the dune if it stands in front."""
    rows = PINES[kind]
    n = len(rows)
    B = Tones()
    mass = B.sprite([r.replace('t', '.').replace('T', '.') for r in rows], x, top + n - 1, {'d': (P, tones[0]), 'm': (P, tones[1]), 'L': (P, tones[3])}, flip)
    tip = mass & (B.step == tones[3]) if tones[3] > tones[2] else mass & False
    near = shifted(tip, 1, 0) | shifted(tip, -1, 0) | shifted(tip, 0, 1)
    T.put((shifted(mass, 1, 0) | shifted(mass, -1, 0)) & ~mass & (T.name == T.index(P)), P, tones[0])
    T.put(mass, P, np.where(near & ~tip, tones[2], B.step))
    if bare:
        trunk = T.sprite([r.translate(str.maketrans('Lmd', '...')) for r in rows], x, top + n - 1, {'t': ('ne_corkbark', 2.6 if bare == 'far' else 3.4), 'T': ('ne_corkbark', 1.8)}, flip)
        if bare != 'far':
            cols = np.nonzero(trunk.any(0))[0]
            T.put((XX >= cols.min()) & (XX <= cols.max()) & (YY >= top + n) & (YY < dune(XX + .5) - LIFT[bare == 'art']), 'ne_corkbark', 3.4 - 1.2 * (XX > cols.min()))


#        which pine, first column, first row, turned round
BACK = ((1, -3, 7, 0), (0, 4, 4, 1), (2, 14, 8, 0), (0, 20, 3, 0), (1, 31, 7, 1), (2, 38, 4, 1), (0, 44, 6, 1), (1, 53, 3, 0))
SKY = ((0, -4, 4, 0), (3, 7, 3, 0), (2, 19, 8, 1), (0, 24, 1, 1), (4, 37, 5, 0), (0, 44, 7, 0), (3, 50, 2, 1))         # the skyline of the art version
MID = ((2, -2, 16, 0), (1, 7, 17, 0), (0, 14, 13, 1), (2, 26, 15, 0), (1, 34, 18, 1), (0, 41, 14, 0), (2, 52, 16, 1), (1, 58, 13, 0))
EDGE = ((1, -2, 24, 1), (2, 9, 23, 0), (1, 18, 25, 0), (2, 27, 24, 1), (1, 37, 25, 1), (2, 46, 22, 0), (1, 54, 24, 0))


def dune(x):
    """The row where the trees stand: the line of the dune."""
    return 40.2 - 1.6 * np.exp(-((x - 44) / 13.0) ** 2) + .9 * np.sin(x / 9.0)


def forest(T, art):
    up = LIFT[art]
    T.put(YY >= 0, P, 1.0)
    if art:
        T.put(YY < 15, 'ne_nurserygrey', whole(4.4 + .11 * YY + .4 * (np.abs(YY - 3 - 1.4 * np.sin(XX / 13)) < 1), 4))
        for kind, x, top, flip in SKY:
            pine(T, kind, x, top, (1.8, 2.6, 2.6, 2.6), flip, 'far' if kind > 2 else '')
        for kind, x, top, flip in MID:
            pine(T, kind, x, top - 1, (1.0, 1.8, 1.8, 1.8), flip)
    else:
        for kind, x, top, flip in BACK:
            pine(T, kind, x, top - 6, (1.0, 1.7, 1.7, 1.7), flip)
        for kind, x, top, flip in MID:
            pine(T, kind, x, top - 3, (1.0, 2.0, 2.0, 2.0), flip)
    T.put(YY > 33 - up, P, .8)                                                # the shade under the trees
    for kind, x, top, flip in EDGE:
        pine(T, kind, x, top - up + (0 if art else 2), (1.0, 2.6, 3.4, 5.4), flip, 'art' if art else 'face')


# ---- the ground: the dune's slope, then beds of sand that spread and bend toward us
#       rows of a bed's far and near edge at columns 0, 21, 42 and 63
COLS = (0, 21, 42, 63)
BEDS = (((42.8, 44.2, 43.8, 42.8), (44.4, 46.2, 46.4, 45.6)),
        ((46.0, 48.8, 50.0, 48.8), (48.4, 52.6, 54.8, 54.4)),
        ((56.8, 58.0, 59.6, 62.6), (62.8, 64.6, 67.4, 73.0)),
        ((65.0, 67.0, 70.4, 76.0), (72.0, 76.0, 79.0, 84.0)))
END = 58.5                                                                     # the column where the nearest bed ends


def edge(rows, x):
    return np.interp(x, COLS, rows) + .5 * np.sin(x / 7.0 + rows[0])


TUFT = {'e': ['G', 'g'], 'f': ['Gg'], 'i': ['.G', 'gg'], 'k': ['G.', 'gG'],                       # far off
        'a': ['.G.', '.GG', 'Ggg', '.g.'], 'b': ['G.', 'GG', 'gg'], 'c': ['.G', '.G', 'Gg', 'gg'], 'd': ['.G.', 'GG.', '.gg', '.g.'], 'h': ['G', 'G', 'g'], 'm': ['G..', 'GG.', 'gGg', '.gg']}
#        kind, column, row of its foot
FAR = (('f', 2, 44), ('e', 8, 45), ('f', 13, 45), ('e', 21, 45), ('f', 35, 45), ('e', 40, 45), ('f', 45, 44), ('e', 49, 45), ('f', 55, 44),
       ('i', 0, 48), ('k', 16, 50), ('e', 21, 51), ('i', 58, 52), ('e', 62, 51), ('f', 58, 54))
#        bed, how far down it, kinds and columns: rows that bend with the bed, with gaps where trees were lifted
NEAR = ((2, .5, (('c', 0), ('h', 4), ('a', 19), ('b', 24), ('d', 27), ('h', 32), ('m', 35), ('c', 40), ('b', 44), ('a', 48), ('h', 53))),
        (2, .98, (('b', 2), ('a', 6), ('h', 11), ('m', 14), ('c', 19), ('d', 33), ('b', 38), ('c', 42), ('a', 46))),
        (3, .42, (('d', 0), ('c', 5), ('b', 9), ('m', 23), ('h', 28), ('a', 31))))


def ground(T, art):
    up = LIFT[art]
    y = YY + up
    x = XX + .5
    slope = y >= np.round(dune(x))
    g = 3.4 + 1.0 * (vn(XX * .7, YY * 1.7, 4, 5) - .5) + .9 * (vn(XX, YY * 2.6, 2.2, 7) > .74)
    T.put(slope, 'ne_dunegrass', whole(g, 2))
    T.put(slope & (y < np.round(dune(x)) + 1), 'ne_dunegrass', 2.2)
    T.put(y >= 42.4 + .8 * np.sin(x / 8), 'ne_seedbed', whole(3.6 + .7 * (vn(XX, YY * 2, 3.0, 11) - .5), 2))
    for k, (a, b) in enumerate(BEDS):
        a, b = edge(a, x), edge(b, x)
        f = (y + .5 - a) / (b - a)
        on = (f >= 0) & (f < 1)
        if k == 2:                                                            # its rounded end
            on &= (x < END) & ((x - END + 6) / 6 < np.sqrt(np.clip(1 - np.clip((a + 4 - y) / 4, 0, 1) ** 2, 0, 1)))
        lines = .35 * np.sin(f * np.pi * 2 * (1, 2, 3, 3)[k] + 1.2 * vn(XX, 0 * XX, 8, k))
        t = 5.7 + lines + .5 * (vn(XX, YY * 1.6, 3.4, 21 + k) - .5) - .8 * (f > .82)
        T.put(on, 'ne_seedbed', whole(t, 2))
        T.put(shifted(on, 0, 1) & ~on, 'ne_seedbed', 2.8)
    for kind, x0, foot in FAR:
        far = foot < 47
        T.sprite(TUFT[kind], x0, foot - up, {'G': ('ne_seedling', 4.2 if far else 5.4), 'g': ('ne_seedling', 2.6 if far else 3.2)})
    for k, f, them in NEAR:
        for kind, x0 in them:
            far_edge, near_edge = (edge(e, x0 + 1.5) for e in BEDS[k])
            T.sprite(TUFT[kind], x0, int(far_edge + f * (near_edge - far_edge)) - up, {'G': ('ne_seedling', 5.6), 'g': ('ne_seedling', 2.8)})


# ---- the jay's tree: a big pine close by at the edge, one bough, and what sits in it
BOUGH = ['................bbbb',                                                  # wood, needles and lit ends; its first letter at column 42, row 34
         '............bbbbbb..',
         '.......bbbbbbb.nmmnm',
         '.LmbbbbbmmmnmmmmmmLm',
         'LmmmmmmmbmmmnmnmmmmL',
         'mmmmnmmmbmnmmmmmnmmm',
         'LmmmmnmmmmmmmmmmmmmL',
         '.mLmmmmmmmmLmm.mmLm.',
         '..m.mmnmmmmm..Lm..m.',
         '.....mLmmmL....L....']
TWIG = ['...mm..', '.mmmmmm', 'mmmmmmb', '.mmmbb.', '..m.m..']                       # a lighter tuft above it, behind the bird's bill
STAKE = ['.wW', '.wW', 'wW.', 'wW.', 'p..']                                      # the label: a narrow stake, a little aslant, its point in the sand
STRIP = {'left': ['.wW', '.wW', 'wW.', 'sS.'], 'right': ['wW.', 'wW.', '.wW', '.sS'], 'straight': ['wW', 'wW', 'wW', 'sS'], 'level': ['swww', 'SWWW']}      # the same label hanging, and falling
STAND = (55, 53)                                                              # where it stands at the end of the bed: first column, first row
KEPT = (('left', 43, 37), ('right', 49, 39))                                  # those that stay in the tree, hanging from the branch
SLOT = ('straight', 55, 35)                                                   # the place of the third, where the new one goes in
PALE = {'w': ('ne_paint_cream', 7.4), 'W': ('ne_paint_cream', 8.6), 's': ('ne_paint_cream', 6.0), 'S': ('ne_paint_cream', 6.6), 'p': ('ne_elmbark', 5.6)}
DIM = {'w': ('ne_paint_cream', 6.2), 'W': ('ne_paint_cream', 7.2), 's': ('ne_paint_cream', 5.0), 'S': ('ne_paint_cream', 5.6)}
NEEDLES = {'b': ('ne_corkbark', 2.6), 'm': (P, 3.2), 'n': (P, 2.4), 'L': (P, 5.0)}


def tree(T, art):
    up = LIFT[art]
    y = YY + up
    foot = 54
    on = (XX >= 60 + (y < 46) + (y < 20)) & (y < foot + (XX - 60) * .4)
    plates = _hash(np.floor((XX + 2 * (np.floor(y / 4) % 2)) / 3), np.floor(y / 4 + .3 * XX), 5)
    T.sprite(TWIG, 54, 33 - up, {'b': ('ne_corkbark', 2.6), 'm': (P, 4.4)})
    T.put(on, 'ne_corkbark', whole(3.2 + 1.2 * (plates - .5) - .9 * (XX > 62) + 1.0 * ~shifted(on, 1, 0), 2))
    T.sprite(BOUGH, 42, 43 - up, NEEDLES)


def label(T, rows, x, top, up, tones=PALE, flip=False):
    T.sprite(rows, x, top + len(rows) - 1 - up, tones, flip)


# ---- the jay: a pixel is about 27 mm of bird
JAY = {'stand': ['.......B......',
                 '......BBb.....',
                 '......bBWe....',
                 '......kWWWkk..',
                 '...bbBbkWW....',
                 '..bBwBbwkk....',
                 '.tBwBbwwww....',
                 'tTt.bwwww.....',
                 'T.....j.j.....'],
       'away': ['..........k...',
                '......BBWk....',
                '.....BBeWW....',
                '.....BbWW.....',
                '...bbBbkk.....',
                '..bBwBbwkk....',
                '.tBwBbwwww....',
                'tTt.bwwww.....',
                'T.....j.j.....']}
JAY['hop'] = JAY['stand'][:8] + ['T...j.j.......']
JAY['grip'] = ['..............',
               '.......BB.....',
               '......BBb.....',
               't.....bBWe....',
               'Tt.bbBkWWWkk..',
               '.tbBwBbkWW....',
               '..BwBbwwkk....',
               '....bwwww.....',
               '.....j.j......']
JAY['pull'] = ['......BB......',
               '.....BBWe.....',
               '....BBWWWkk...',
               '....BkWWw.....',
               '...bBbkk......',
               '..BwBbwww.....',
               '.tBwbwwww.....',
               'tTt..wwjj.....',
               'T.....j..j....']
JAY['up1'] = ['..bBt..........',
              '.bBwBtT..B.....',
              '..bBwBtTBBb....',
              '...bBwBtbBWe...',
              '....bBBBkWWWkk.',
              '....bBbbbkWW...',
              '...tbbwwwkk....',
              '..tTwwwww......',
              '.tT....j.......',
              'tT.............']
JAY['up2'] = ['........B......',
              '.......BBb.....',
              '.......bBWe....',
              '.......kWWWkk..',
              '....bBBbkWW....',
              '...tBwBbwkk....',
              '..tTbBwBww.....',
              '.tT..bBwBtT....',
              'tT....bBwBt....',
              '.......bB......']
JAY['glide'] = ['....bbb........',
                '....bBwb.......',
                '.....bBwb......',
                '.....bBBbBBb...',
                '.....bBBBBBWe..',
                'tTtTtBBBbkWWWkk',
                '....bBwBBwkk...',
                '....bBwBw......',
                '...bBwBb.......',
                '...bBwb........',
                '..tBb..........']
JAY['brake'] = ['..bBbt.........',
                '.bBwBbtT.B.....',
                '.BwBwBtTBBb....',
                '..bBwBbtbBWe...',
                '....bBBBkWWWkk.',
                '...tbBbbbkWW...',
                '..tTbbwwwkk....',
                '.tT..wwww......',
                'tT....j.j......']
BLUE = {'b': ('ne_wallblue', 2.6), 'B': ('ne_wallblue', 4.4), 'w': ('ne_heronblue', 7.4), 'W': ('ne_heronblue', 9.6), 'k': ('ne_hair', .3), 'e': ('ne_hair', .3), 'j': ('ne_hair', 1.0),
        't': ('ne_wallblue', 2.0), 'T': ('ne_wallblue', 5.4)}


#       first pose: pose of the bird, the column of its first letter, the row of its feet, does it face left
FLIGHT = {0: ('stand', 39, 57, 0), 2: ('hop', 40, 56, 0), 3: ('stand', 41, 57, 0), 4: ('away', 41, 57, 0), 7: ('stand', 41, 57, 0), 8: ('hop', 42, 56, 0), 9: ('stand', 42, 57, 0), 12: ('grip', 44, 57, 0), 13: ('pull', 43, 57, 0),
          15: ('stand', 41, 57, 1), 20: ('up1', 39, 54, 0), 21: ('up2', 36, 50, 0), 22: ('up1', 35, 37, 0), 23: ('brake', 42, 38, 0), 24: ('stand', 43, 36, 0), 28: ('glide', 29, 38, 1), 29: ('glide', 37, 53, 1), 30: ('brake', 40, 55, 1), 31: ('stand', 39, 57, 1)}


def jay(T, p, up):
    how, x, foot, left = at_pose(FLIGHT, p)
    rows = JAY[how]
    T.sprite(rows, x, foot - up, BLUE, bool(left))
    if 13 <= p < 24:                                                          # the label hangs from its bill, held at the upper end
        i, j = next((r.rfind('kk') + 2, j) for j, r in enumerate(rows) if 'kk' in r[9:])
        label(T, STAKE, x + (len(rows[0]) - 2 - i if left else i - 1), foot - len(rows) + 1 + j, up, flip=bool(left))


#       sand that falls or flies: column, row, first pose, the pose after its last
SAND = ((55, 56, 13, 14), (57, 55, 13, 14), (58, 57, 13, 15), (53, 55, 28, 29), (59, 56, 28, 29), (53, 57, 29, 30), (58, 57, 28, 30),
        (17, 53, 4, 5), (19, 53, 6, 7), (18, 53, 7, 8), (16, 52, 6, 7))


def labels(T, p, up):
    if p < 13:
        label(T, STAKE, *STAND, up)
    elif p < 28:
        T.dot(STAND[0], STAND[1] + 4 - up, 'ne_seedbed', 2.0)                   # the hole it stood in
    for x, y, a, b in SAND:
        if a <= p < b:
            T.dot(x, y - up, 'ne_seedbed', 7.6)
    for how, x, top in KEPT + (SLOT,):
        label(T, STRIP[how], x, top, up, DIM)
    if p >= 24:                                                               # pushed out, the old one jumps up, turns over as it falls and stands in the sand again
        how, x, top = {24: ('right', 58, 29), 25: ('level', 56, 44), 26: ('left', 56, 48), 27: ('', 55, 51)}.get(p, ('', *STAND))
        label(T, STRIP.get(how, STAKE), x, top, up)


# ---- the two workers, 17 pixels to the metre
RED, YEL = 'ne_barnred', 'ne_cloth_yellow'
HER = {'h': ('ne_heronblue', 4.0), 'H': ('ne_heronblue', 5.4), 'k': ('ne_heronblue', 3.0), 'r': ('ne_hair', 1.0),
        's': ('ne_skin', 5.0), 'S': ('ne_skin', 5.6), 'n': ('ne_skin', 6.2), 'm': ('ne_skin', 4.4), 'e': ('ne_hair', 0.0),
        'c': (RED, 3.2), 'C': (RED, 4.4), 'd': (RED, 2.0), 'j': ('ne_denim', 3.0), 'J': ('ne_denim', 4.0), 'i': ('ne_denim', 1.8), 'o': ('ne_elmbark', 2.0), 'O': ('ne_elmbark', 3.4)}
HIM = {'r': ('ne_ginger', 3.0), 'R': ('ne_ginger', 4.4), 's': ('ne_skinrose', 6.4), 'S': ('ne_skinrose', 7.0), 'n': ('ne_skinrose', 7.6), 'm': ('ne_skinrose', 5.4), 'e': ('ne_hair', 0.0),
       'c': (YEL, 4.6), 'C': (YEL, 5.8), 'd': (YEL, 2.6), 'j': ('ne_cloth_green', 2.0), 'J': ('ne_cloth_green', 3.0), 'i': ('ne_cloth_green', 1.0), 'o': ('ne_elmbark', 2.0), 'O': ('ne_elmbark', 3.4)}
GLOVE = {'woman': ('ne_cloth_yellow', 6.4), 'man': ('ne_denim', 7.4)}

HAT = ['...hHH...',
       '..hhhHH..',
       '.hhhhhH..',
       '.kkkhhh..']
HER_HEAD = {'side': HAT + ['.rrrsSS..', 'rrrssSeS.', 'rr.sssSSn', 'r..ssmmS.', 'r...ssSS..'],
       'down': HAT + ['.rrrsSS..', 'rrrssSSS.', 'rr.sseSSn', 'r..ssmmS.', 'r...ssSS..']}
HAIR = ['..rRRRr..',
        '.rRRRRRr.',
        '.rrRRRRr.']
HIS_HEAD = HAIR + ['.rrrsSSS.', '.rrssSeS.', '.rrssssSn', '..rsssmm.', '...ssSS..']
BONE = 4.6                                                                    # both bones of all four arms


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(bone ** 2 - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def arm(T, who, a, c, bone, side, dark=0.0, hand=None):
    """A sleeve from shoulder a to glove c, both bones of one length, the elbow found; `who` chooses the colours of sleeve and glove."""
    b = elbow(a, c, bone, side)
    ramp, step, edge = (RED, 4.4, 2.4) if who[:3] == 'wom' else (YEL, 6.0, 3.0)
    on = along(a, b, 1.05) | along(b, c, 1.0)
    if dark <= 0:                                                             # a dark line where a near sleeve lies on the jacket
        T.put((shifted(on, 0, 1) | shifted(on, 1, 0) | shifted(on, -1, 0)) & ~on & T.isa(ramp), ramp, edge)
    T.put(on, ramp, step - dark)
    T.put(on & ~shifted(on, 0, 1), ramp, step + .8 - dark)
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    n, s = GLOVE[who.split()[0]]
    T.sprite(hand or ['gg.', 'ggg', 'gg.'] if who[-1] == 'r' else ['.gg', 'ggg', '.gg'], x - 1, y + 1, {'g': (n, s - dark * .6 - (who == 'man l')), 'G': (n, s - 1)})
    return b


#       first pose: how far she bends (columns, rows), her head, her right and left glove in the panel's columns and rows
HER_AT = {0: (4, 3, 'down', (14, 58)), 3: (3, 2, 'down', (13, 54)), 4: (0, 0, 'side', (15, 49)), 6: (0, 0, 'down', (15, 50)), 7: (0, 0, 'down', (15, 49)), 8: (1, 0, 'side', (16, 49)), 11: (1, 1, 'side', (14, 55)), 30: (3, 2, 'down', (14, 57))}
BUNCH = ['G..G.', 'gG.gG', '.gGgg', '.gGg.', '..oo.', '..oO.', 'o..o.']
TIED = ['G.G..', 'GgGgG', 'gGgGg', '.Gggg', '.yyy.', '.oOo.', '.ooo.', 'o.o.o']
GREEN = {'G': ('ne_seedling', 6.6), 'g': ('ne_seedling', 3.8), 'o': ('ne_bark', 2.0), 'O': ('ne_bark', 4.0), 'y': ('ne_paint_cream', 9.4)}


def woman(T, p, up):
    dx, dy, look, hand = at_pose(HER_AT, p)
    x, foot = 2, 60 - up
    waits = 11 <= p < 30                                                      # a hand on the corner of the box, the other arm hanging behind her
    # folded legs: thigh upright, shin along the ground, the boot behind
    T.sprite(['...jJJ..', '...jJJJ.', '...jJJJ.', '..ijJJJ.', 'ooiijjJJ', 'oOiiijjj'], x, foot, HER)
    a = (x + 5.5 + dx, foot - 11.5 + dy)
    if not waits:
        arm(T, 'woman far l', (a[0] + 1, a[1]), (hand[0] + .5, hand[1] - up + .5), BONE, 1, 1.4)
    for j, row in enumerate(['..cCCC..', '.dcCCCC.', '.dcCCCC.', '.dcCCCC.', '.dccCCC.', '.dcccCC.', '..dcccc.', '..ddccc.']):
        f = 1 - j / 7
        T.sprite([row], x + round(dx * f), foot - 12 + j + round(dy * f), HER)
    if waits:                                                                 # of the far arm only a strip of the darker sleeve shows, behind her back
        T.sprite(['D', 'D', 'D', 'D'], x + 1, foot - 9, {'D': (RED, 2.2)})
    if p < 11 and p >= 3:
        T.sprite(BUNCH, hand[0] + 1, hand[1] - up + 3, GREEN)
    arm(T, 'woman near r', a, (hand[0] + .5, hand[1] - up + .5), BONE, 1, hand=['..gg', '..gg', '.gG.'] if waits else None)
    T.sprite(HER_HEAD[look], x + dx + (look == 'down'), foot - 13 + dy, HER)


HIS_AT = {0: ('left', (23, 53), (32, 53)), 8: ('left', (22, 51), (32, 53)), 11: ('left', (23, 52), (25, 50)), 15: ('right', (23, 51), (32, 53)),
          29: ('left', (22, 53), (32, 53))}
LEGS = ['....jJJJJJ....',
        'jJJJJJJjJj....',
        'jJJJJJjjJj....',
        '.jJJ..ijJj....',
        '.jJ...ijJji...',
        '.jJ...iijjjjjO',
        'oOO....iiijjoO']


def crate(T, up):
    x, foot = 16, 59 - up
    T.sprite(['..G....', '.GG..G.', 'GgGG.GG', 'gGggGgg'], x, foot - 4, GREEN)
    T.sprite(['PPPPPPP', 'ppppppp', 'qqqqqqq', 'ppppppP'], x, foot, {'P': ('ne_corkbark', 6.0), 'p': ('ne_corkbark', 5.0), 'q': ('ne_corkbark', 4.0)})


def man(T, p, up):
    look, left, right = at_pose(HIS_AT, p)
    x, foot = 25, 60 - up
    T.sprite(LEGS, x - 3, foot, HIM)
    T.sprite(['..cCCCC..', '.cCCdCCc.', '.cCCdCCc.', '.cCCdCCc.', '.cCCdCCc.', '.cCCdCCc.', '.cccdccc.'], x, foot - 6, HIM)
    T.sprite(HIS_HEAD, x, foot - 13, HIM, look == 'left')
    if 11 <= p < 31:
        T.sprite(TIED if p >= 13 else BUNCH, 18 - (p >= 29), (54 if p < 29 else 56) - up, GREEN)
    arm(T, 'man l', (x + 2, foot - 11.5), (left[0] + .5, left[1] - up + .5), BONE, -1)
    arm(T, 'man r', (x + 7, foot - 11.5), (right[0] + .5, right[1] - up + .5), BONE, -1)


def still(art):
    T = Tones()
    forest(T, art)
    ground(T, art)
    tree(T, art)
    return T


_STILL = {}


def scene(p, art):
    p %= BEATS
    up = LIFT[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    T = _STILL[art].copy()
    labels(T, p, up)
    jay(T, p, up)
    man(T, p, up)
    crate(T, up)
    woman(T, p, up)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'a jay in the planted pines')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies={'pines': [(0, pk.shade(P, 1.8)), (32, pk.shade(P, 2.4))]})
    pk.finish(problems, code)
