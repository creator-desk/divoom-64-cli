"""dike-sledding: children sled down the flood dike, the only hill in Fargo, and glide on over the flat for as long as it takes; North Dakota, for 16 January 2028, on a 64x64 LED panel.

The picture. A bright afternoon beside the Red River. At the left stands the end of the dike, snow over dry grass, with a level top and one even slope in the sun. Everything else is flat to one level horizon: a few roofs, a water tower and bare cottonwoods stand on it, all of them far off. The river lies behind the dike, on the side nobody sleds on, and is not in the picture.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A child on a sled throws a scarf back over one shoulder, pulls the goggles down, leans back and pushes off. The hill lasts three poses. Then the sled glides out over the plain, on and on, smaller and smaller, past a friend who has stepped aside and looks after it, and stops far out by the trees. A long pause. The child stands up, looks round for the hill and lets both arms hang. Meanwhile the friend and the dog have climbed the dike, and up there the same great ceremony begins.

How the loop closes. Two children take turns, half a loop apart, each always in one of three places: on top, gliding, or walking home. Everybody comes back on foot, pulling the sled, and all of it is seen: at the end of the loop each child is where the other was in the middle of it. The dog makes its round twice: it waits on top, runs down when the sled is well away, meets the walker at the foot and leads the way up, always nearer to us than the sleds' run.

The face. The same place from a little lower, with the horizon on row 48 instead of 34 and a shorter slope, so that clock and date stand on plain blue sky with the dark text pair; nothing changes at x 10-54 above row 28.

Facts, from written sources. A travel page of a Seattle newspaper says that the slope of Fargo's dike away from the river is one of the best sledding hills of an otherwise flat town; Fargo's park district has a sledding hill on a flood levee. The Corps of Engineers' papers on the town's levees give up to 15 feet of height, a top 10 feet wide and one foot of rise in three.

Sizes. A child stands 18 px tall; at 1.2 m that is 15 px to the metre. The dog is 9 px tall and 13 long. The slope drops 21 rows in the art and 14 on the face, by that scale 1.4 and 0.9 m. Far out, where the sleds stop, a child is 7 px tall.

Where it departs from fact. The dike is about a third of its true height beside the children, and steeper: two in three instead of one in three. Heads are twice too large, so that goggles and faces can be read. A sled that glides so far on the flat would need hard, icy snow. The walk home would take minutes and lasts two seconds. The skyline is not that of any one street.

New here: the ramps `nd_clearday`, `nd_cherry`, `nd_pear`, `nd_candy` and `nd_caramel`; `run`, `dike`, `flat`, `glide` (a straight way over the plain by size), `tracks`, `skyline` with FAR, the children in four sizes (`on_sled`, `riding`, `walking`, `small`), `strand` (a scarf), `dog` and `child`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'dike-sledding'
FRAMES, SPEED = 48, 200
META = {"title": "The Only Hill in Town", "category": "creative",
        "description": "Fargo has one hill, and it is the flood dike: goggles down, scarf back, one second of ride. Then the sled glides on over the flat, and on, and on, and somebody has a long walk home. "
                       "#sledding #snow #pixelart"}
# the series' dark text pair, for pale winter days
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new here
    'nd_pear': pk.make_ramp(['#26301E', '#56602A', '#8C9A3A', '#BCC65C', '#E0E49A', '#FAF8D8']),
    'nd_cherry': pk.make_ramp(['#3A0E2C', '#7E1A36', '#C43244', '#EC6460', '#FAA894', '#FFE2D0']),
    'nd_candy': pk.make_ramp(['#4C1C44', '#963A6C', '#DC6C98', '#F49CB8', '#FCCCD6', '#FFF0EC']),
    'nd_caramel': pk.make_ramp(['#3A2230', '#7A4A34', '#BC7C44', '#DEA868', '#F2D4A4', '#FFF4DC']),
    'nd_clearday': pk.make_ramp(['#2F68AC', '#5698D0', '#88BAE2', '#B8D8EA', '#E4E8E0', '#FCF0D8']),
    # ---- the opener's
    'nd_drift': pk.make_ramp(['#4A5C90', '#7288B4', '#A2B4D0', '#CED6E0', '#F0EAE0', '#FFF9EA']),
    'nd_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'nd_drygrass': pk.make_ramp(['#342A3C', '#62503E', '#9A7C48', '#CCAA64', '#ECD094', '#FEF2CC']),
    'nd_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'nd_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'nd_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'nd_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'nd_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'nd_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nd_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nd_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nd_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('nd_clearday', 'nd_drift', 'nd_prairiesnow')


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


# ---- the plan of each version

# hor: the row of the horizon; crest: the row of the dike's level top; edge: the column where the slope starts; foot: the column where it ends; low: the row of the flat there; stop: where the sled comes to rest, column and row;
# wait: where the walker steps aside; mid: a place on the way home; climb: the walker's columns from the foot of the dike to its top; by: rows from the run to the climbers' path; dog: rows from the run to the dog's path
PLAN = {
    True: dict(hor=34, crest=30, edge=15, foot=45, low=51, stop=(57, 40.5), wait=(58, 46), mid=(59, 57), climb=(41, 33, 25, 17), by=4, dog=9, sky=[(0, .8), (12, 1.3), (22, 2.1), (29, 3.6), (33, 5.8)]),
    False: dict(hor=48, crest=45, edge=14, foot=36, low=59, stop=(57, 52.2), wait=(58, 55), mid=(58, 62), climb=(36, 30, 23, 17), by=3, dog=4, sky=[(0, 1.75), (25, 1.75), (36, 2.4), (43, 3.7), (47, 5.8)]),
}
SNOW, SKY = 'nd_drift', 'nd_clearday'


def run(art, x):
    """The row of the snow along the sleds' run: a level crest, one even slope of two rows in three columns, a short soft foot, the flat."""
    P = PLAN[art]
    x = np.asarray(x, float)
    y = P['crest'] + np.clip(x - P['edge'], 0, None) * 2 / 3
    soft = P['low'] - 2.5 * np.exp(-np.clip(x - P['foot'] + 5, 0, None) / 4.0)
    return np.where(y < P['low'] - 2.5, y, np.minimum(soft, P['low']))


# ---- the land

def sky(T, art):
    P = PLAN[art]
    T.put(YY < P['hor'], SKY, whole(sky_steps(P['sky'], YY), 4))


# far off on the horizon, drawn by hand, their last row on the horizon's: b bare twigs, B trunks, w a wall, W a wall in the sun, r a roof under snow, s its shaded side
FAR = {
    'tall': ['..b..bb..', '.bbb.bbb.', '.bBbbBbbb', 'bbBbBBbb.', '.bbBBbbBb', 'b.bbBbBb.', '...bBBb..', '....B....', '....B....', '...BB....'],
    'wide': ['...b.bb..', '.bbbbBbb.', 'bbBbBbbBb', '.bbBBbBb.', '..bbBBb..', '....B....', '....BB...'],
    'low': ['..bbb..', '.bbBbbb', 'bbbBbb.', '...B...'],
    'house': ['.rrrr.', 'rrrrrr', 'wwwWWW', 'wwwWWW'],
    'shed': ['.rrrrr', 'rrrrrr', 'wwwwWW'],
    'tower': ['..rrr..', '.rrrrr.', 'wwwWWWW', 'wwwWWWW', '.wwWWW.', '.w.w.W.', '.w.w.W.', '.w.w.W.', 'w..w..W', 'w..w..W', 'w..w..W'],
}
SKYLINE = [(38, 'house'), (50, 'shed'), (61, 'tall'), (54, 'wide'), (44, 'tower'), (30, 'shed')]


def skyline(T, art):
    P = PLAN[art]
    ink = dict(b=('nd_hillside', 7.4), B=('nd_hillside', 5.2), w=('nd_drift', 2.2), W=('nd_drift', 5.6), r=('nd_drift', 7.4), s=('nd_drift', 3.0))
    woods = .8 + 1.6 * vn(XX / 5.0, 0 * XX, 1.0, 21)
    T.put((YY < P['hor']) & (YY >= P['hor'] - np.round(woods)) & (XX > 20), 'nd_hillside', whole(6.6 + .8 * (vn(XX / 2.0, YY, 1.0, 5) - .5), 2))
    for x, kind in SKYLINE:
        T.sprite(FAR[kind], x - len(FAR[kind][0]) // 2, P['hor'] - 1, ink)


def flat(T, art):
    """The plain: snow to one level line, long blue shadows of trees that stand outside the picture on the right lying across it."""
    P = PLAN[art]
    d = YY - P['hor']
    deep = 63 - P['hor']
    base = np.interp(d / deep, [0, .06, .3, .7, 1], [4.6, 3.5, 2.7, 2.3, 1.9])
    T.put(d >= 0, SNOW, whole(base + .9 * (vn(XX / 16.0, d / 3.5, 1.0, 6) - .5), 4))
    y = P['hor'] + deep * .90 + (64 - XX) * .20                              # one near trunk's shadow: soft at its edges, thinner toward the tree's tip
    w = 2.4 * np.clip((XX - 30) / 26.0, 0, 1)
    T.lift((np.abs(YY - y) <= w) & (d > 2), -.6)
    T.lift((np.abs(YY - y) <= w * .5) & (d > 2), -.5)


def glide(art, s):
    """The point on the sleds' long way over the flat where things are s times their size at the foot of the dike."""
    P = PLAN[art]
    f = P['low'] - P['hor']
    e = (P['stop'][1] - P['hor']) / f
    return P['foot'] + (P['stop'][0] - P['foot']) * (1 - s) / (1 - e), P['hor'] + f * s


def dike(T, art):
    """The dike's near end: a level crest and one even slope, both in the sun; its flank, turned to us, goes blue toward the foot."""
    P = PLAN[art]
    top = np.round(run(art, XX))
    d = YY - top
    t = np.clip((YY - P['low']) / (64.0 - P['low'] + 4), 0, 1)
    end = P['foot'] + 1 - 16 * t ** 1.6 + 1.6 * (vn(YY / 3.0, 0 * YY, 1.0, 4) - .5)
    on = (d >= 0) & (XX <= end)
    lean = (XX - P['edge']) * .05                                            # the lower the slope, the more of it is seen in the sun
    fall = vn((XX + 1.5 * YY) / 11.0, (YY - .66 * XX) / 5.0, 1.0, 13) - .5   # swells that follow the slope
    v = np.interp(d - np.clip(lean, 0, 2), [0, 3, 8, 16, 34], [7.2, 6.0, 3.8, 2.3, 1.6]) + 1.5 * fall * np.clip(d / 5.0, 0, 1)
    melt = np.clip((XX - P['foot'] + 8) / 9.0, 0, 1)                         # the foot runs out into the flat
    T.put(on, SNOW, whole(np.where(d < 1, 8.0, v) * (1 - melt) + 3.4 * melt, 4))
    T.lift((XX > end) & (XX <= end + 2) & (YY > P['low']), -.6)              # a little shade where it meets the flat
    return on


def tracks(T, art, on):
    """What the afternoon has left in the snow: two lines of runners down the slope and out over the flat, and the footprints of everybody who walked back."""
    P = PLAN[art]
    d = YY - np.round(run(art, XX))
    T.lift(on & (XX > P['edge'] - 1) & (d == 2) & (vn(XX / 3.0, 0 * XX, 1.0, 31) > .3), -1.5)
    e = (P['stop'][1] - P['hor']) / (P['low'] - P['hor'])
    for off in (-.5, 3.0):                                                   # two thin grooves that run together with distance
        done = set()
        for s in np.linspace(1.04, e, 160):
            x, y = glide(art, s)
            i, j = int(round(x)), int(round(y + off * s))
            if i not in done and 0 <= i < N and j < N and T.name[j, i] == T.index(SNOW):
                T.step[j, i] -= 1.1 * s + .3
                done.add(i)
    for i, x in enumerate(range(P['edge'] - 4, P['foot'] + 2, 5)):
        y = int(round(float(run(art, x)))) + P['by'] + 1 + i % 2
        if y < N:
            T.lift((YY == y) & (XX >= x) & (XX <= x + 1), -1.3)


# dry grass that stands through the snow of the dike: column, rows under the run, drawing
TUFT = {'a': ['...g', 'g.g.', '.gG.', '.G..'], 'b': ['..g', '.g.', '.G.'], 'c': ['....g.', '.g.g..', '..ggg.', '..GG..']}
GRASS = {True: [(3, 26, 'c'), (13, 24, 'a'), (23, 21, 'b'), (7, 18, 'b'), (31, 14, 'a')], False: [(18, 12, 'a'), (12, 17, 'b')]}


def grass(T, art):
    for x, d, kind in GRASS[art]:
        T.sprite(TUFT[kind], x, round(float(run(art, x))) + d, dict(g=('nd_drygrass', 6.4), G=('nd_drygrass', 4.2)))


# ---- the children, drawn looking right in four sizes; everything of one child is in one ink
# b bobble, y Y hat, k strap, g G goggles, h hair, s l S n m e skin, f F scarf, c C L coat, w mitten, d D trousers, B boots

HEAD = {
    'up': ['...bb...',
           '..yyyy..',
           '.yyyygGo',
           '.kkkkggo',
           '.hhsssl.',
           '.hhssel.',
           '.hSssssn',
           '..ssssm.',
           '...sss..'],
    'down': ['...bb...',
             '..yyyy..',
             '.yyyyyy.',
             '.YYYYYY.',
             '.hkkogGo',
             '.hhsoggo',
             '.hSssssn',
             '..ssssm.',
             '...sss..'],
}
BODY = {
    'stand': ['..ffff...',
              '.cCccfL..',
              '.cCcccL..',
              '.cCcccL..',
              '.ccwccL..',
              '..ddDdd..',
              '..dd.dd..',
              '..dd.dd..',
              '..BBBBBB.'],
    'walk1': ['..ffff...',
              '.cCccfL..',
              'cCccccL..',
              'wcccccL..',
              '..ccccL..',
              '..ddDddd.',
              '.ddd..dd.',
              '.dd...ddB',
              '.BB....B.'],
    'walk2': ['..ffff...',
              '.cCccfL..',
              'cCccccL..',
              'wcccccL..',
              '..ccccL..',
              '..dddDd..',
              '...ddD...',
              '...ddD...',
              '...BBBB..'],
    'climb1': ['...ffff..',
               '..cCccfL.',
               '.cCccccL.',
               'wcccccL..',
               '..ccccLdd',
               '..dddDddB',
               '.ddd...B.',
               '.dd......',
               '.BB......'],
    'climb2': ['...ffff..',
               '..cCccfL.',
               '.cCccccL.',
               'wccccccL.',
               '..ccccL..',
               '..ddDdd..',
               '..dd.dd..',
               '..dd.BB..',
               '..BB.....'],
}
SIT = {
    'rest': ['..ffff........',
             '..cccfL.......',
             '..cCccL.......',
             '..cCcccww.....',
             '..cCccdddd..BB',
             '..ccdddddddDB.'],
    'reach': ['..ffff........',
              '..cccfL.......',
              '..cCccccc.....',
              '..cccccccww...',
              '..cccddddd..BB',
              '..ccdddddddDB.'],
    'hand': ['..ffff........',
             '..cccfLww.....',
             '..cCccccc.....',
             '..cCccL.......',
             '..cCccdddd..BB',
             '..ccdddddddDB.'],
    'back': ['..ffff........',
             '..cccfL.......',
             '..cCccccc.....',
             '..cCcccccww...',
             '..cCccdddd..BB',
             '..ccdddddddDB.'],
}
SLED = {
    'wood': ['tttttttttttttt', '.T...T....T..t', 'iiiiiiiiiiiii.'],
    'boat': ['p...........pp', 'pppppppppppppp', '.PPPPPPPPPPPP.'],
}
SMALL = {                                                                    # M, S and X: further and further off
    'M': {'sit': ['...bb......',
                  '..yyyy.....',
                  '.yyyyyy....',
                  '.hsggg.....',
                  '.hsssn.....',
                  '..ssm......',
                  '.ffffc.....',
                  '.cCcccw....',
                  '.cCddddd.B.',
                  '..cddddddB.'],
          'walk': ['...bb..',
                   '..yyyy.',
                   '.yyyygg',
                   '.hhses.',
                   '.hsssn.',
                   '..ssm..',
                   '..ffff.',
                   '.cCcccc',
                   'wcCcccL',
                   '..cccL.',
                   '..dddd.',
                   '..dd.dd',
                   '.BB..BB'],
          'step': ['...bb..',
                   '..yyyy.',
                   '.yyyygg',
                   '.hhses.',
                   '.hsssn.',
                   '..ssm..',
                   '..ffff.',
                   '.cCcccc',
                   'wcCcccL',
                   '..cccL.',
                   '..dddd.',
                   '...dD..',
                   '...BBB.']},
    'S': {'sit': ['..yy...',
                  '.yyyy..',
                  '.hsgg..',
                  '..sss..',
                  '.ffcc..',
                  '.cccdd.',
                  '.ccdddB'],
          'walk': ['..yy.',
                   '.yyyy',
                   '.hhss',
                   '.hsse',
                   '..sss',
                   '.fff.',
                   'wcccc',
                   '.cccc',
                   '.dddd',
                   '.dd.d'],
          'step': ['..yy.',
                   '.yyyy',
                   '.hhss',
                   '.hsse',
                   '..sss',
                   '.fff.',
                   'wcccc',
                   '.cccc',
                   '..ddd',
                   '..dd.']},
    'X': {'sit': ['.yy...',
                  '.yyy..',
                  '.ss...',
                  '.fc...',
                  '.ccddB'],
          'stand': ['.yy.',
                    '.yyy',
                    '.ss.',
                    '.fc.',
                    '.ccw',
                    '.dd.',
                    '.dd.'],
          'hang': ['.yy.',
                   '.yyy',
                   '.ss.',
                   'CfcC',
                   'CccC',
                   'wddw',
                   '.dd.']},
}
SMALLSLED = {'wood': {'M': ['tttttttttt', 'iiiiiiiii.'], 'S': ['ttttttt', 'iiiiii.'], 'X': ['ttttt']}, 'boat': {'M': ['pppppppppp', '.PPPPPPPP.'], 'S': ['ppppppp', '.PPPPP.'], 'X': ['ppppp']}}
SIZE = {'L': 14, 'M': 10, 'S': 7, 'X': 5}


def skin(v):
    return dict(s=('nd_skin', v), l=('nd_skin', v + .6), S=('nd_skin', v - .7), n=('nd_skin', v + .9), m=('nd_skin', max(v - 1.6, .6)), e=('nd_hair', 0))


INK = [
    dict(skin(3.0), b=('nd_paint_cream', 8.4), y=('nd_paint_yellow', 6.2), Y=('nd_paint_yellow', 4.8), h=('nd_hair', .6), k=('nd_shutter_black', 3.0), o=('nd_cloth_teal', 1.6), g=('nd_cloth_teal', 5.4), G=('nd_cloth_teal', 8.6),
         f=('nd_cloth_teal', 6.0), F=('nd_cloth_teal', 4.2), c=('nd_cherry', 4.8), C=('nd_cherry', 3.6), L=('nd_cherry', 6.4), w=('nd_paint_yellow', 5.6), d=('nd_cherry', 4.4), D=('nd_cherry', 3.2), B=('nd_shutter_black', 3.0)),
    dict(skin(7.0), b=('nd_paint_cream', 8.4), y=('nd_candy', 5.2), Y=('nd_candy', 4.0), h=('nd_hair', 4.4), k=('nd_shutter_black', 3.0), o=('nd_cloth_plum', 1.4), g=('nd_paint_blue', 4.8), G=('nd_paint_blue', 8.0),
         f=('nd_paint_yellow', 4.6), F=('nd_paint_yellow', 3.4), c=('nd_pear', 5.0), C=('nd_pear', 3.8), L=('nd_pear', 7.0), w=('nd_candy', 5.2), d=('nd_cloth_plum', 3.6), D=('nd_cloth_plum', 2.4), B=('nd_timber', 3.0)),
]
SLEDS = ['wood', 'boat']
WOOD = dict(t=('nd_timber', 7.2), T=('nd_timber', 4.4), i=('nd_shutter_black', 3.4), p=('nd_paint_blue', 5.0), P=('nd_paint_blue', 3.4))


def strand(T, pts, ink, wide=2):
    """A scarf's loose end through points, two rows deep, in its two tones."""
    pts = np.array(pts, float)
    for i in range(len(pts) - 1):
        n = int(max(abs(pts[i + 1] - pts[i]).max() * 2, 1))
        for t in np.linspace(0, 1, n + 1):
            x, y = pts[i] + (pts[i + 1] - pts[i]) * t
            for w in range(wide):
                T.dot(round(x), round(y) + w, *ink['f' if w == 0 else 'F'])


def thread(T, a, b, sag=1.0):
    """The sled's rope from a hand to the sled's nose."""
    n = int(max(abs(b[0] - a[0]), 1))
    for i in range(1, n):
        t = i / n
        T.dot(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + sag * 4 * t * (1 - t), 'nd_timber', 5.4)


def shadow(T, x, y, tall, wide):
    """A long blue shadow from what stands at (x, y), away from the sun: to the left and a little toward us."""
    t = (x - XX) / max(tall, 1)
    on = (t >= 0) & (t <= 1) & (np.abs(YY - y - .5 - (x - XX) * .22) <= wide * (1 - .3 * t)) & T.isa(SNOW)
    T.lift(on, -.9)


def on_sled(T, art, who, x, y, pose, look, scarf):
    """A child sitting on the sled on level snow; x the sled's last column at the back, y the row the runners stand on."""
    ink = INK[who]
    T.sprite(SLED[SLEDS[who]], x, y, WOOD)
    low = y - 2 - (SLEDS[who] == 'wood') + 1
    lean = -1 if pose == 'back' else 0
    strand(T, [(x + 3 + a, low - 6 + b) for a, b in scarf], ink)
    T.sprite(SIT[pose], x, low, ink)
    T.sprite(HEAD[look], x + 1 + lean, low - 5, ink)


def riding(T, art, who, x, wave):
    """A child going down the slope: the sled lies along it, the child leans back, scarf flying; x the sled's back end."""
    ink, kind = INK[who], SLEDS[who]
    y = [int(round(float(run(art, x + i)))) for i in range(15)]
    seat = y[4] - 2
    strand(T, [(x + 1, seat - 7), (x - 2, seat - 9 + wave), (x - 5, seat - 9 - wave), (x - 8, seat - 11 + wave)], ink)
    for i in range(14):
        if kind == 'wood':
            T.dot(x + i, y[i] - 1, *WOOD['i'])
            T.dot(x + i, y[i] - 2, *WOOD['t'])
        else:
            T.dot(x + i, y[i] - 1, *WOOD['P'])
            T.dot(x + i, y[i] - 2, *WOOD['p'])
    for i in range(3, 12):                                                   # the legs along the sled
        T.dot(x + i, y[i] - 3, *ink['d'])
        if i < 9:
            T.dot(x + i, y[i] - 4, *ink['d'])
    for a, b in ((11, 4), (12, 4), (12, 3), (12, 5)):
        T.dot(x + a, y[a] - b, *ink['B'])
    T.sprite(['..cccL...', '..cCccc..', '..cCccccw', '..cCcccLw', '..cccc...'], x - 1, seat - 1, ink)
    T.sprite(['.ffff.'], x, seat - 6, ink)
    T.sprite(HEAD['down'], x - 1, seat - 7, ink)


def walking(T, art, who, x, y, how, sled=True, flip=True, head='up'):
    """A child on foot, x the middle, y the row of the boots, walking to the left with the sled behind."""
    ink = INK[who]
    rows = BODY[how]
    if sled:
        sx = x + 8
        sy = [int(round(float(run(art, sx + i)))) - int(round(float(run(art, x)))) + y if how != 'walk1' else y for i in range(14)]
        for i in range(14):
            if SLEDS[who] == 'wood':
                T.dot(sx + i, sy[i], *WOOD['i'])
                T.dot(sx + i, sy[i] - 1, *WOOD['t'])
            else:
                T.dot(sx + i, sy[i], *WOOD['P'])
                T.dot(sx + i, sy[i] - 1, *WOOD['p'])
        thread(T, (x + 4, y - 5), (sx, sy[0] - 1))
    T.sprite(rows, x - 4, y, ink, flip=True)
    T.sprite(HEAD[head], x - (4 if how.startswith('climb') else 3), y - 9, ink, flip=flip)


def small(T, who, size, what, x, y, flip=False, sled=None):
    """A child further off; x the middle, y the lowest row. sled: None, 'under' or 'behind' (to the right and further off)."""
    x, y = int(round(x)), int(np.floor(y + .5))
    ink = dict(INK[who], e=INK[who]['e'] if size == 'M' else ('nd_hair', .8))
    rows = SMALL[size][what]
    w = len(rows[0])
    q = SMALLSLED[SLEDS[who]][size]
    if sled == 'under':
        T.sprite(q, x - w // 2, y, WOOD)
        y -= len(q)
    if sled == 'behind':
        T.sprite(q, x + (1 if size == 'S' else w // 2 + 1), y - 1, WOOD)
    if sled == 'beside':
        T.sprite(q, x + 2, y, WOOD)
    T.sprite(rows, x - w // 2, y, ink, flip=flip)


# ---- the dog, drawn looking right: a ear and saddle, A dark caramel, c cream, r neckerchief, e eye and nose
DOG = {
    'sit': ['......aa..', '.....Aaaa.', '.....Aaeac', '.....AcccE', '....rrrc..', '...aacc...', '..aaacc...', 'a.aaaacc..', 'aaaaac.cc.'],
    'look': ['.......aaE', '.....Aaeac', '.....Aaacc', '.....Aac..', '....rrrc..', '...aacc...', '..aaacc...', 'a.aaaacc..', 'aaaaac.cc.'],
    'trot1': ['.........aa...', 'a.......Aaea..', 'aa......AacccE', '.aaaaaarrcc...', '..aaaaaaac....', '..aaaaaacc....', '..aa...cc.....', '.aa.....cc....', '.c.......c....'],
    'stand': ['.a.......aa...', '.aa.....Aaea..', '..a.....AacccE', '.aaaaaarrcc...', '..aaaaaaac....', '..aaaaaacc....', '..aa....cc....', '..aa....cc....', '..cc....cc....'],
    'trot2': ['.........aa...', 'aa......Aaea..', '.a......AacccE', '.aaaaaarrcc...', '..aaaaaaac....', '..aaaaaacc....', '...aa.cc......', '...aacc.......', '...c..c.......'],
}
COAT = dict(a=('nd_caramel', 5.2), A=('nd_caramel', 3.2), c=('nd_caramel', 8.2), r=('nd_paint_blue', 4.0), e=('nd_hair', 0), E=('nd_hair', 0))


# ---- the tale: one child's round of 32 poses; the other child is half a round behind, and the dog goes twice as often

def child(T, art, who, r):
    P = PLAN[art]
    x0 = 2                                                                   # the sled's back end on the crest
    c = P['crest']
    if r >= 26:                                                              # on top: the great ceremony
        q = r - 26
        pose = ['rest', 'hand', 'hand', 'reach', 'back', 'reach'][q]
        look = ['up', 'up', 'up', 'down', 'down', 'down'][q]
        scarf = [[(2, 1), (4, 4)], [(3, 0), (5, 1)], [(-1, -1), (-4, -2), (-6, 1)], [(-1, 0), (-2, 5)], [(-1, 0), (-2, 5)], [(-1, 0), (-2, 5)]][q]
        shadow(T, x0 + 8, c, 12, 1.4)
        on_sled(T, art, who, x0 + (0, 0, 0, 0, -1, 1)[q], c, pose, look, scarf)
    elif r < 3:                                                              # the ride
        riding(T, art, who, [P['edge'] - 6, P['edge'] + (2 if not art else 5), P['foot'] - (10 if not art else 12)][r], (0, 1, -1)[r])
    elif r < 16:                                                             # the glide, and where it ends
        s = [1.0, .80, .66, .56, .49, .44, .40, .38][min(r - 3, 7)]
        e = (P['stop'][1] - P['hor']) / (P['low'] - P['hor'])
        s = e + (s - .38) * (1 - e) / .62
        x, y = glide(art, s)
        size = 'M' if r < 5 else 'S' if r < 8 else 'X'
        if r < 12:
            if size != 'X':
                a = -1 if r % 2 else 0
                long = 1.1 if size == 'M' else .8
                strand(T, [(x - SIZE[size] * .3, y - SIZE[size] * .55), (x - SIZE[size] * .7 * long, y - SIZE[size] * .7 + a), (x - SIZE[size] * long, y - SIZE[size] * .7 - a)], INK[who], 1)
            small(T, who, size, 'sit', x, y, sled='under')
        else:
            small(T, who, 'X', 'stand' if r < 14 else 'hang', x - 2, y, flip=r > 12, sled='beside')
    else:                                                                    # the long walk home
        q = r - 16
        W, S, U = P['wait'], P['stop'], P['mid']
        if q == 0:
            small(T, who, 'X', 'hang', S[0] - 2, S[1], True, 'beside')
        elif q == 1:
            small(T, who, 'S', 'step', W[0], W[1] - 1, True, 'behind')
        elif q < 5:                                                          # steps aside, looks up at the one who comes, looks after them
            small(T, who, 'S', 'walk', W[0], W[1], q < 4, 'behind')
        elif q == 5:
            small(T, who, 'M', 'walk', *U, True, 'behind')
        else:
            x = P['climb'][q - 6]
            y = min(int(round(float(run(art, x)))) + P['by'], 63)
            walking(T, art, who, x, y, ['walk1', 'climb2', 'climb1', 'walk2'][q - 6])


def dog(T, art, r):
    """r: poses since a sled left the crest, 0 to 15. It waits on top, runs down when the sled is well away, meets the walker at the foot and leads the way up."""
    P = PLAN[art]
    top = 11
    if r < 3 or r >= 10:
        T.sprite(DOG['look' if r in (12, 13, 15) else 'sit'], 0, P['crest'] + top, COAT)
        return
    C = P['climb']
    x = [P['edge'] - 5, P['edge'] + 6, C[0] - 14, C[0] - 15, C[1] - 15, C[2] - 15, 6][r - 3]
    down = np.interp(x, [P['edge'], P['foot'] - 8], [top, P['dog']])
    y = min(int(round(float(run(art, x)) + down)), 63)
    T.sprite(DOG[['trot1', 'trot2', 'stand', 'trot1', 'trot2', 'trot1', 'trot2'][r - 3]], x - 6, y, COAT, flip=r > 5)


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art)
    skyline(T, art)
    flat(T, art)
    on = dike(T, art)
    tracks(T, art, on)
    grass(T, art)
    rounds = [(p + START) % BEATS, (p + START + 16) % BEATS]
    for who in sorted((0, 1), key=lambda w: (rounds[w] >= 16) and rounds[w] < 26):          # whoever walks is nearer than whoever rides
        child(T, art, who, rounds[who])
    dog(T, art, (p + START) % 16)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


START = 1


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dike sledding')


if __name__ == '__main__':
    skies = {'pale day': [(y, pk.shade(SKY, s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
