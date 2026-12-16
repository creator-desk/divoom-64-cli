"""spearfish-canyon: someone fly fishing below a slanting waterfall in a pale limestone canyon, for the South Dakota series on a 64x64 LED panel.

The picture. A honey-cream limestone wall stands in low sun from the left; down its darker, wet apron a waterfall slides at a slant in thin white threads over broken ledges. The canyon's floor lies in cool blue-green shade. Dark
pointed spruce stand on the left bank, birches with white trunks and fresh light green leaves on the right one. A clear green creek runs toward us, a fly fisher knee-deep in it, and a round grey dipper stands on a wet stone near us.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The fisher lifts the rod, the pale line curls back overhead, rolls forward and lays itself out on the water; the fly drifts down with the creek and a
ring spreads where a trout rises. The dipper bobs, puts its head under and comes up. The falls slide all the while.

The face. The wall stands in the left side column, its rim falling away below the date, with even sky between it and the birches in the right side column. Nothing at x 10-54 above row 28 changes.

Helpers worth copying: wall (a bedded limestone cliff from hand-laid ribs), falls (threads that slide down hand-laid slanting courses), birch and leaves, fisher with RODS and CASTS, dipper.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'spearfish-canyon'
FRAMES, SPEED = 48, 200
META = {"title": "Spearfish Canyon", "category": "nature",
        "description": "A fly fisher casts below a slanting waterfall in the pale limestone of Spearfish Canyon, South Dakota, between dark spruce and new birch, while a dipper "
                       "bobs on a wet stone. #southdakota #flyfishing #pixelart"}
TEXT = ('#1C1250', '#520A30')          # the series' day pair, dark on pale

# The series' ramps used here, as the opener sets them, and six of this canyon's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # sweet clover and other yellow flowers: teal green (0-1), leaf green (2-3), gold green (4), gold (5-6), yellow (7-8), pale (9-10)
    'sd_clover': pk.make_ramp(['#1E5C68', '#4C9C54', '#C2D040', '#FCCE30', '#FFE65C', '#FFFAC0']),
    # clear June day sky: deep blue (0-2), sky blue (3-4), pale blue (5-6), lilac pearl (7-8), cream (9-10)
    'sd_day': pk.make_ramp(['#4488D8', '#6CAEEC', '#9CCEF6', '#CCE2F8', '#F2E6F0', '#FFF2D4']),
    # pine and spruce: ink violet (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'sd_pine': pk.make_ramp(['#141C50', '#16405E', '#206660', '#468E58', '#98BE64', '#F2E494']),
    # June grass: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), evening gold green (8-10)
    'sd_grass': pk.make_ramp(['#1C2C64', '#1A5C6C', '#2E905C', '#70BA50', '#BCDC62', '#FAF4A0']),
    # coats of bison, deer and prairie dog, brown hair: ink plum (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-9), cream (10)
    'sd_hide': pk.make_ramp(['#24143C', '#52284A', '#8C4A4A', '#C07C5C', '#E8B484', '#FFEACA']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'sd_skin': pk.make_ramp(['#3A1830', '#6E3436', '#A85C3E', '#DC9064', '#FCC09A', '#FFE8D4']),
    # plain warm cloth: wine (0-1), brick (2-4), orange (5-6), apricot (7-8), cream (9-10)
    'sd_warm': pk.make_ramp(['#44163E', '#8C3040', '#D25C3C', '#F69A50', '#FFD290', '#FFF6DE']),
    # plain cool cloth and denim: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'sd_cool': pk.make_ramp(['#12183E', '#1E3870', '#3666A4', '#669CCE', '#AED2EA', '#FCF6E8']),
    # cream paint and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), cream (7-8), white (9-10)
    'sd_white': pk.make_ramp(['#5468B4', '#8698D4', '#BAC4EC', '#E6E0F2', '#FFF0DE', '#FFFEF4']),
    # steel, rails, roofs, tyres: ink (0-2), blue slate (3-4), steel blue (5-6), pale steel (7-8), sunlit (9-10)
    'sd_steel': pk.make_ramp(['#10163E', '#26326C', '#4A5A9C', '#7C90C6', '#B8C4E4', '#FFE8CC']),
    # wood, bark, posts: plum (0-2), violet brown (3-4), warm brown (5-6), honey (7-8), sunlit (9-10)
    'sd_wood': pk.make_ramp(['#2C1848', '#5C3458', '#945A5C', '#C88C70', '#F0C494', '#FFEEC6']),
    # limestone from the canyon's shade into the sun: blue-green shade (0-3), violet stone (4-5), rose honey (6), honey (7-8), cream (9-10)
    'sd_spearfish_stone': pk.make_ramp(['#17345C', '#2E5C7C', '#6A7EA4', '#C49CA0', '#F8CC8C', '#FFF2CC']),
    # wet limestone under the falls: deep teal (0-2), slate (3-5), violet to ochre (6-8), pale (9-10)
    'sd_spearfish_wet': pk.make_ramp(['#12304E', '#23506A', '#4A6288', '#8E7890', '#D0A480', '#F4DCAC']),
    # falling water: blue (0-2), clear blue (3-5), silver (6-8), white (9-10)
    'sd_spearfish_fall': pk.make_ramp(['#3A70A8', '#62A0CC', '#9CCCE6', '#D2EAF4', '#F4FBFC', '#FFFFFF']),
    # the clear creek: deep blue (0-2), blue green (3-5), aqua (6-7), pale shine (8-10)
    'sd_spearfish_creek': pk.make_ramp(['#10305C', '#14567E', '#2486A0', '#58BABA', '#A8E2D8', '#F6FCF2']),
    # new birch leaves: blue green shade (0-2), green (3-5), light green (6-8), sunlit (9-10)
    'sd_spearfish_birch': pk.make_ramp(['#18505C', '#2A8458', '#5CB44C', '#98D44C', '#CCEC6C', '#F8FCB0']),
    # the dipper: slate grey, dark (0-3) to its lit back (6-7)
    'sd_spearfish_dipper': pk.make_ramp(['#1C2238', '#343E58', '#56627A', '#8692A8', '#C0C8D4', '#F2F0E8']),
    # white birch bark: violet (0-2), lilac (3-5), cream (6-8), white (9-10)
    'sd_spearfish_bark': pk.make_ramp(['#3A3468', '#7070A4', '#A8ACD0', '#DCDCE8', '#FFF4E0', '#FFFFF6']),
})
FINE = ('sd_day',)                     # ramps laid in quarter steps; the others in half steps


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


# ---- sky

def sky(T, stops, glow=None, ramp='sd_day'):
    """The sky: stops of (row, step of the ramp); glow: (column, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- rock

def edge(pts, along=None):
    """A hand-laid line of (row, column) points as a column for every row."""
    return np.interp(YY if along is None else along, [p[0] for p in pts], [p[1] for p in pts])


def wall(T, P):
    """The limestone cliff. rim: (column, row) points along its top; ribs: upright lines of (row, column), each starting a buttress whose left part faces the sun; beds: (row at column 0, depth) of unlike thickness that
    dip a little to the right; shade: (column, row) points of the line below which the canyon lies in shade."""
    rim = np.round(np.interp(XX, *zip(*P['rim'])) + 1.4 * (_hash(np.floor(XX / 3), 0 * XX, 5) - 0.5))
    on = YY >= rim
    i = np.zeros((N, N), int)
    left, right = np.full((N, N), -9.0), np.full((N, N), 73.0)
    jag = 1.6 * (_hash(0 * XX, np.floor((YY + 0.08 * XX) / 4.0), 8) - 0.5)
    for k, r in enumerate(P['ribs']):
        e = np.round(edge(r) + jag)
        past = (XX >= e) & (YY >= r[0][0])
        i, left = np.where(past, k + 1, i), np.where(past, e, left)
    for k, r in reversed(list(enumerate(P['ribs']))):
        e = np.round(edge(r) + jag)
        right = np.where((i < k + 1) & (YY >= r[0][0]), e, right)
    u = (XX - left) / np.maximum(right - left, 1)
    share = 0.62 + 0.3 * (_hash(i, np.floor(YY / 6.0), 3) - 0.5)
    b = YY - 0.10 * XX + 2.0 * (vn(XX, 0 * XX, 9.0, 6) - 0.5) + 1.5 * (_hash(i, 0 * i, 9) - 0.5)
    j = np.searchsorted(np.array(P['beds'], float), b)
    tops = np.concatenate([[-99], np.array(P['beds'], float)])[j]
    broken = vn(XX + 13 * i, 7.0 * j, 6.0, 12) > 0.5                # ledges break off along each buttress, or they are boards
    first = (b - tops < 1) & broken
    last = (np.concatenate([np.array(P['beds'], float), [999]])[j] - b <= 1) & broken
    sunny = u < share
    tone = np.where(sunny, 8.0, 5.6) + 1.3 * (_hash(i * 3 + np.floor(u * 2), j, 4) - 0.5)
    tone = tone + 0.8 * first - 1.1 * last - 0.8 * (right - XX <= 1)
    line = np.interp(XX, *zip(*P['shade'])) + 3.0 * (vn(XX, YY, 4.0, 15) - 0.5)
    up = np.clip((line - YY) / 4.0, 0, 1)
    dim = 2.9 + 0.36 * (tone - 7) - 0.035 * np.maximum(0, YY - 34)
    T.put(on, 'sd_spearfish_stone', whole(dim + (tone - dim) * up, 2))
    T.put(on & (YY - rim < 1), 'sd_spearfish_stone', whole(dim + (9.3 - dim) * up, 2))
    return on, up


def apron(T, P, up):
    """The wet rock under the falls: darker stone along their course, stepped at the ledges."""
    a, b = edge(P['apron'][0]), edge(P['apron'][1])
    jag = 2.2 * (_hash(0 * XX, np.floor(YY / 3.0), 21) - 0.5)
    on = (XX >= np.round(a + jag)) & (XX <= np.round(b - jag)) & (YY >= P['apron'][0][0][0]) & (YY <= P['apron'][0][-1][0])
    t = 2.4 + 2.6 * up + 1.4 * (_hash(np.floor((XX + 0.5 * YY) / 3), np.floor(YY / 3), 22) - 0.5)
    T.put(on, 'sd_spearfish_wet', whole(t, 1))


def falls(T, P, p):
    """White threads sliding down hand-laid slanting courses. Each course: (points of (row, left column), width in threads, tone). Each thread keeps its own tone and its own phase in a 16 px run that moves 2 px a pose."""
    for k, (pts, w, tone) in enumerate(P['falls']):
        a = np.round(edge(pts))
        for q in range(w):
            on = (XX == a + q) & (YY >= pts[0][0] + (q % 2)) & (YY <= pts[-1][0])
            ph = (YY - 2 * p + 16 * _hash(float(k), float(q), 31)) % 16
            run = np.where(ph < 5, 1.0, np.where(ph < 8, 0.3, np.where(ph < 13, -0.7, 0.0)))
            T.put(on, 'sd_spearfish_fall', np.clip(whole(tone + [0.6, -0.9, 0.9, -0.4, 0.5][(q + k) % 5] + run, 2), 3.5, 9.5))
    for x, y, w in P['ledges']:                                    # wet rock that stands out of the water
        for q in range(w):
            T.dot(x + q, y, 'sd_spearfish_wet', 4.0 if q < w - 1 else 2.4)
            T.dot(x + q, y + 1, 'sd_spearfish_wet', 1.6)


# ---- trees

# a spruce by hand: how far its boughs reach, row by row from the tip, on the left and on the right; the two sides are out of step
BOUGHS = ([0, 0, 1, 0, 1, 2, 1, 2, 3, 1, 2, 3, 2, 3, 4, 2, 3, 4, 5, 2, 3, 5, 3, 4, 5, 6, 3, 4, 6, 4, 5, 7, 4, 5, 6, 7, 4, 6, 7, 5], [0, 0, 0, 1, 1, 0, 2, 1, 1, 2, 3, 1, 3, 2, 2, 4, 2, 3, 3, 4, 2, 4, 5, 3, 3, 5, 6, 3, 4, 5, 6, 4, 5, 5, 7, 4, 5, 6, 6, 7])


def spruce(T, x, foot, tall, light=0.0, wide=1.0, skip=0):
    """A dark pointed spruce: its tip is one pixel, each bough droops to a ragged end, a little light lies on the ends toward the sun."""
    for j in range(tall):
        y = foot - tall + 1 + j
        for side, reach in zip((-1, 1), BOUGHS):
            at = reach[min(len(reach) - 1, j + (skip if j > 1 else 0))]
            long, ahead = int(round(at * wide)), reach[min(len(reach) - 1, j + 1 + (skip if j > 1 else 0))]
            for q in range(long + 1):
                end = q >= long - (1 if long > 3 else 0) and at > ahead      # the lowest, longest row of each bough
                T.dot(x + side * q, y, 'sd_pine', light + (2.0 if side > 0 else 2.8) + (1.4 if end and side < 0 else 0.5 if end else 0) - (0.9 if q < long and at < ahead and q > 0 else 0))


# small spruce far up on the rim, in two sizes
FIRS = (['..k..', '..k..', '.lk..', '..kk.', '.lkk.', 'llkk.', '.lkkk'], ['..k.', '.lk.', '..kk', '.lkk', 'llkk'])


def rim_firs(T, at):
    for x, foot, size in at:
        T.sprite(FIRS[size], x, foot, dict(k=('sd_pine', 2.6), l=('sd_pine', 4.6)))


def birch(T, pts, w, marks, light=0.0):
    """A birch trunk: a middle line of (row, column), w columns wide, cream toward the sun and lilac away from it; marks: (row, side, length), short dark scars on alternate sides."""
    a = np.round(edge(pts))
    on = (XX >= a) & (XX < a + w) & (YY >= pts[0][0]) & (YY <= pts[-1][0])
    T.put(on, 'sd_spearfish_bark', np.where(XX == a, 8.6, np.where(XX == a + w - 1, 5.0, 7.6)) + light)
    for row, side, long in marks:
        x0 = int(a[row, 0]) if side < 0 else int(a[row, 0]) + w - long
        for q in range(long):
            T.dot(x0 + q, row, 'sd_spearfish_bark', 0.8)


def leaves(T, clumps):
    """New leaves in ragged hanging sprays of (column, row, radius across, radius down, tone): many dabs of two or three pixels, dark ones first, the lit ones last and higher up."""
    for k, (x, y, a, b, t) in enumerate(clumps):
        n = int(a * b * 1.5)
        dabs = []
        for i in range(n):
            r, w, d = (float(_hash(float(i), float(k), q)) for q in (71, 72, 73))
            u, v = math.sqrt(r) * math.cos(6.283 * w), math.sqrt(r) * math.sin(6.283 * w)
            dabs.append((t - 2.0 * v - 0.9 * u + 1.6 * (d - 0.5), x + a * u, y + b * v + 0.25 * a * u * u, d))
        for s, u, v, d in sorted(dabs):
            for q, w in ((0, 0), (1, 0), (0, 1) if d < 0.5 else (1, 1)):
                T.dot(u + q, v + w, 'sd_spearfish_birch', round(min(9.2, max(1.6, s))))


# ---- the creek

def creek(T, P, p):
    """The creek from the foot of the falls toward us: broad level bands, jade where the falls land, deeper near us, a dark foot under each bank, still glints that swell once a loop."""
    a, b = edge(P['banks'][0]), edge(P['banks'][1])
    a, b = np.round(a + 1.2 * (vn(0 * XX, YY, 1.6, 3) - 0.5)), np.round(b + 1.2 * (vn(0 * XX, YY, 1.6, 4) - 0.5))
    on = (YY >= P['banks'][0][0][0]) & (XX >= a) & (XX <= b)
    d = YY + 1.6 * (vn(XX / 6.0, YY, 1.0, 5) - 0.5)
    s = np.interp(d, [r for r, _ in P['depth']], [v for _, v in P['depth']])
    s = whole(s + 0.8 * (vn(XX / 5.0, YY, 1.2, 6) > 0.6), 1)
    s = s + np.round(1.8 * np.exp(-((XX - 5) / 9) ** 2 - ((YY - P['dipper'][1] + 3) / 3.4) ** 2))      # the sky's light behind the dipper
    s = np.where((XX - a < 1.5) | (b - XX < 2.5), s - 1.5, s)
    T.put(on, 'sd_spearfish_creek', s)
    for i, (x, y, long, t) in enumerate(P['glints']):
        lift = 0.8 * math.sin(2 * math.pi * p / BEATS + 2.3 * i)
        for q in range(long):
            T.dot(x + q, y, 'sd_spearfish_creek', whole(t + lift, 2))
    x0, x1, y0 = P['foam']
    for x in range(x0, x1 + 1):
        u = abs(2 * (x - x0) / (x1 - x0) - 1)
        n = float(vn(x + 0.0, 0.0, 1.8, 90))
        for h in range(int(round((1 - u ** 2) * 1.2 + 1.8 * n))):
            T.dot(x, y0 - h, 'sd_spearfish_fall', 6.8 + 0.8 * h - 1.0 * u)
        if n > 0.45:
            T.dot(x, y0 + 1, 'sd_spearfish_creek', 8.6)
    return on


# the ring by its half width: rows from its middle, each a string from the left end (x water)
RINGS = {2: ['.xx.', 'x..x', '.xx.'], 3: ['..xxx..', 'x.....x', '.xxxxx.'], 4: ['..xxxxx..', '.........', 'x.......x', '.xxx.xxx.'], 5: ['...xxxxx...', 'x.........x', '...........', 'xx.......xx', '..xxxxxxx..']}


def ring(T, x, y, size, t):
    """A ring where a trout rises: a far and a near arc by hand, open at both sides."""
    rows = RINGS[size]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == 'x':
                T.dot(x - len(row) // 2 + i, y - len(rows) // 2 + j, 'sd_spearfish_creek', t - (0.6 if j < len(rows) / 2 else 0))


# ---- the fly fisher, 14 px from the hat to the knee, facing left. H h hat, b its band, s skin, k hair, v V vest, w W waders
BODY = ['..HHh..', '..HHhh.', '.HHHHhh', '..bssk.', '..sskk.', '..cvvVc', '.ccvvVV', '.ccvvVV', '..cvvVV', '..vvVVV', '..wwWW.', '..wwWW.', '..ww.WW', '..w..WW']
FISHER = dict(H=('sd_white', 8.0), h=('sd_white', 5.4), b=('sd_skin', 5.4), s=('sd_skin', 7.6), k=('sd_hide', 1.6), c=('sd_warm', 4.8), v=('sd_hide', 7.6), V=('sd_hide', 5.6), w=('sd_cool', 4.4), W=('sd_cool', 2.6))
# the rod: the hand and the tip as (columns from the body's left edge, rows from the hat's top row)
RODS = {'low': ((-3, 8), (-16, 0)), 'mid': ((-3, 7), (-13, -5)), 'up': ((-3, 5), (-9, -9)), 'high': ((-3, 4), (-6, -11))}
DOWN = [(-20, 1), (-23, 5), (-25.5, 11)]          # the line at rest, its fly downstream
LAID = [(-19, 0), (-23, 2), (-26, 6)]         # just laid out on the water, its fly upstream
# the cast by pose: the rod, then the line's points after the rod's tip; between LAID and DOWN the fly drifts with the creek
CASTS = {5: ('mid', [(-17, -4), (-22, 2), (-24, 9)]), 6: ('up', [(-13, -8), (-18, -2), (-20, 6)]), 7: ('high', [(-9, -10), (-14, -5), (-15, 2)]), 8: ('high', [(-1, -13), (5, -12), (9, -9), (8, -5)]),
         9: ('high', [(-1, -12), (4, -11), (9, -9)]), 10: ('up', [(-6, -12), (-1, -13), (4, -11), (6, -8)]), 11: ('mid', [(-18, -6), (-23, -4), (-24, 0), (-20, 2), (-16, 1)]), 12: ('low', [(-20, -1), (-24, 1), (-26, 4)])}
DRIFT = (13, 23)


def line_at(p):
    if p in CASTS:
        return CASTS[p]
    u = 1.0 if p < 5 else min(1.0, (p - DRIFT[0]) / (DRIFT[1] - DRIFT[0]))
    return 'low', [(a + (c - a) * u, b + (d - b) * u) for (a, b), (c, d) in zip(LAID, DOWN)]


def fisher(T, x, foot, rod='low'):
    top = foot - len(BODY) + 1
    T.sprite(BODY, x, foot, FISHER)
    (hx, hy), (tx, ty) = RODS[rod]
    for a, b in pk.line(x + 1, top + 6, x + hx + 1, top + hy):     # the arm, its sleeve two pixels deep
        T.dot(a, b, 'sd_warm', 6.4)
        T.dot(a, b + 1, 'sd_warm', 4.4)
    for a, b in pk.line(x + hx, top + hy, x + tx, top + ty):
        T.dot(a, b, 'sd_wood', 3.0 if rod in ('low', 'mid') else 8.4)      # dark over the pale water, pale over the shaded wall
    T.dot(x + hx, top + hy, 'sd_skin', 7.8)


def cast(T, x, foot, rod, pts, t=9.6):
    """The pale line: a smooth curve from the rod's tip through pts, one pixel wide."""
    top = foot - len(BODY) + 1
    q = np.array([RODS[rod][1]] + list(pts), float)
    q = np.vstack([2 * q[0] - q[1], q, 2 * q[-1] - q[-2]])
    out = []
    for i in range(1, len(q) - 2):
        for u in np.linspace(0, 1, 40, endpoint=False):
            c = 0.5 * (2 * q[i] + (q[i + 1] - q[i - 1]) * u + (2 * q[i - 1] - 5 * q[i] + 4 * q[i + 1] - q[i + 2]) * u * u + (3 * q[i] - q[i - 1] - 3 * q[i + 1] + q[i + 2]) * u ** 3)
            a = (int(math.floor(c[0] + 0.5)), int(math.floor(c[1] + 0.5)))
            if not out or a != out[-1]:
                if len(out) > 1 and abs(a[0] - out[-2][0]) <= 1 and abs(a[1] - out[-2][1]) <= 1:
                    out.pop()                                    # no corners: the line stays one pixel thin
                out.append(a)
    for a, b in out[1:]:
        T.dot(x + a, top + b, 'sd_clover', t)


# ---- the dipper, 6 px, round and slate grey, its short tail cocked. k body, m its lit back, t tail, e pale eyelid, b bill, l leg
DIPPER = {'stand': ['...mm..', 't.mkek.', 'tmmkkkb', '.mkkkk.', '..kkk..', '..l.l..'], 'bob': ['.......', '...mm..', 't.mkek.', 'tmmkkkb', '.mkkkk.', '..kkk..'],
          'dip': ['.......', 'tt.....', '.mmm...', '.mkkkk.', '..kkkkk', '..l.lkk']}
DIPPER_INKS = dict(k=('sd_spearfish_dipper', 2.0), m=('sd_spearfish_dipper', 4.0), t=('sd_spearfish_dipper', 1.4), e=('sd_spearfish_dipper', 7.0), b=('sd_spearfish_dipper', 0.4), l=('sd_warm', 6.4))


def stone(T, x0, x1, top, foot):
    """A low wet boulder in the creek, its flat top lit, its foot dark."""
    mid, half = (x0 + x1) / 2, (x1 - x0) / 2
    u = (XX - mid) / half
    crest = top + 0.6 + 2.6 * np.abs(u + 0.15) ** 3
    on = (np.abs(u) <= 1) & (YY >= np.round(crest)) & (YY <= foot)
    d = YY - np.round(crest)
    T.put(on, 'sd_spearfish_stone', whole(np.where(d < 1, 5.0, np.where(d < 2.2, 3.2, 1.8)) - 0.9 * (u > 0.35), 1))


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.75), (10, 2.25), (22, 4.5), (32, 6.5)],
        rim=[(0, 4), (4, 4), (5, 2), (12, 3), (13, 6), (17, 8), (22, 8), (23, 5), (30, 4), (33, 6), (34, 10), (39, 12), (40, 17), (46, 19), (47, 23), (54, 25), (63, 26)],
        ribs=[[(0, -4), (44, -6)], [(0, 4), (20, 6), (44, 6)], [(5, 12), (30, 13), (44, 14)], [(0, 24), (18, 28), (30, 31), (44, 34)], [(6, 31), (24, 34), (44, 39)], [(11, 37), (28, 41), (44, 45)], [(18, 45), (44, 50)], [(24, 51), (44, 56)]],
        pluses=[(57, 1), (61, 16), (10, 38), (3, 39)],
        beds=[2, 7, 10, 16, 19, 22, 29, 33, 36, 41], shade=[(0, 30), (16, 27), (32, 23), (44, 25), (63, 27)],
        apron=([(8, 13), (16, 15), (24, 17), (39, 20)], [(8, 21), (16, 26), (24, 31), (39, 37)]),
        falls=[([(8, 15), (12, 16), (13, 18), (20, 20), (21, 22), (29, 25), (30, 26), (39, 28)], 4, 7.4), ([(13, 16), (20, 17), (28, 19), (29, 21), (39, 23)], 2, 6.8), ([(17, 26), (30, 32), (39, 35)], 1, 7.0)],
        ledges=[(19, 13, 2), (20, 21, 3), (27, 30, 2)],
        banks=([(39, 19), (41, 17), (43, 17), (45, 11), (47, 7), (48, 2), (49, -3), (63, -6)], [(39, 33), (41, 35), (44, 38), (46, 45), (49, 47), (51, 49), (54, 50), (58, 53), (63, 57)]),
        depth=[(39, 7.4), (42, 6.4), (48, 5.2), (55, 4.0), (63, 2.6)],
        glints=[(22, 41, 5, 9), (27, 43, 4, 8.6), (23, 45, 4, 8), (30, 46, 3, 7.6), (25, 49, 4, 7.2), (30, 57, 6, 6.2), (19, 59, 5, 5.6), (40, 60, 6, 5.6), (31, 51, 3, 6.8), (13, 62, 6, 4.6)],
        foam=(21, 37, 40), fisher=(40, 54), dipper=(2, 56), stone=(-3, 9, 56, 60), ring=(15, 52), rocks=[(12, 18, 40, 43), (34, 41, 40, 44), (9, 14, 43, 46), (45, 50, 45, 49)],
        spruce=[(13, 45, 17, 0.2, 0.8, 0), (-1, 46, 39, 0.0, 1.0, 0), (6, 47, 30, 0.6, 0.85, 0)], **{'rim firs': [(23, 5, 1), (26, 4, 1), (41, 19, 0), (45, 20, 1), (48, 25, 0)]},
        birches=[([(0, 50), (24, 51), (49, 51)], 2, [(7, 1, 1), (15, -1, 1), (29, 1, 1), (36, -1, 1), (43, 1, 1)], -1.4),
                 ([(0, 62), (59, 62)], 2, [(9, 1, 1), (22, -1, 1), (34, 1, 1), (41, -1, 1), (50, 1, 1)], -0.8),
                 ([(0, 57), (13, 57), (14, 56), (60, 56)], 3, [(6, -1, 2), (13, 1, 1), (19, -1, 1), (25, 1, 2), (32, -1, 1), (38, 1, 1), (44, -1, 2), (51, 1, 1)], 0.0)],
        leaves=[(60, 3, 7, 6, 3.6), (49, 2, 6, 4, 4.2), (62, 20, 4, 7, 4.2), (55, 5, 6, 5, 6.0), (47, 8, 4, 4, 6.4), (61, 11, 5, 5, 6.0), (54, 14, 4, 4, 6.6), (49, 17, 2.6, 3, 6.4), (60, 24, 3, 4, 6.4)],
    ),
    False: dict(
        sky=[(0, 0.8), (12, 2.0), (22, 4.0), (30, 6.5)],
        rim=[(0, 2), (5, 2), (6, 5), (10, 6), (11, 12), (13, 13), (14, 21), (15, 25), (23, 25), (24, 26), (35, 26), (36, 27), (47, 28), (48, 30), (63, 31)],
        ribs=[[(0, -4), (44, -6)], [(0, 10), (27, 12), (44, 18)], [(20, 16), (44, 26)], [(25, 24), (44, 31)], [(26, 34), (44, 38)], [(27, 41), (44, 46)], [(29, 50), (44, 54)]],
        pluses=[],
        beds=[5, 8, 14, 17, 21, 27, 30, 33, 37, 41], shade=[(0, 27), (10, 31), (18, 31), (28, 29), (44, 31), (63, 34)],
        apron=([(6, -2), (27, 3), (39, 11)], [(6, 6), (24, 11), (30, 18), (39, 27)]),
        falls=[([(6, 0), (12, 1), (13, 3), (22, 5), (27, 6), (28, 8), (33, 12), (34, 14), (40, 18)], 4, 7.4), ([(14, 0), (27, 3), (28, 5), (40, 14)], 2, 6.8), ([(30, 17), (40, 25)], 1, 7.0)],
        ledges=[(2, 14, 2), (9, 29, 2)],
        banks=([(39, 11), (41, 9), (43, 10), (45, 7), (47, 6), (48, 2), (49, -3), (63, -6)], [(39, 25), (41, 28), (43, 34), (46, 42), (49, 46), (51, 49), (54, 50), (58, 53), (63, 57)]),
        depth=[(39, 7.4), (42, 6.4), (48, 5.2), (55, 4.0), (63, 2.6)],
        glints=[(14, 41, 5, 9), (20, 43, 4, 8.6), (16, 46, 4, 8), (26, 45, 4, 7.6), (27, 49, 4, 7.0), (30, 57, 6, 6.2), (19, 59, 5, 5.6), (40, 60, 6, 5.6), (31, 52, 3, 6.6), (13, 62, 6, 4.6)],
        foam=(12, 27, 40), fisher=(40, 55), dipper=(2, 57), stone=(-3, 9, 57, 61), ring=(15, 53), rocks=[(4, 9, 41, 45), (27, 34, 41, 44), (45, 50, 46, 49)],
        spruce=[(0, 49, 18, 0.2, 0.8, 0), (6, 47, 10, 0.6, 0.8, 0)], **{'rim firs': [(48, 30, 0), (51, 31, 1)]},
        birches=[([(6, 53), (24, 52), (49, 52)], 2, [(12, 1, 1), (19, -1, 1), (29, 1, 1), (36, -1, 1), (43, 1, 1)], -1.4),
                 ([(0, 62), (59, 62)], 2, [(9, 1, 1), (22, -1, 1), (34, 1, 1), (41, -1, 1), (50, 1, 1)], -0.8),
                 ([(0, 58), (20, 58), (21, 57), (60, 57)], 3, [(6, -1, 2), (13, 1, 1), (19, -1, 1), (25, 1, 2), (32, -1, 1), (38, 1, 1), (44, -1, 2), (51, 1, 1)], 0.0)],
        leaves=[(60, 3, 5, 5, 3.8), (62, 20, 3, 7, 4.2), (57, 5, 5, 4, 6.0), (53, 10, 3, 4, 6.4), (61, 12, 4, 4, 6.0), (55, 17, 3, 3, 6.6), (51, 21, 2, 2.6, 6.4), (60, 26, 3, 3.4, 6.4)],
    ),
}


BOBS = (2, 3, 6, 7, 24, 25, 28, 29)      # the poses in which the dipper bobs
DIPS = range(14, 18)                     # and those in which its head is under water
RISE = 19                                # the pose in which the trout rises


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    rim_firs(T, P['rim firs'])
    on, up = wall(T, P)
    apron(T, P, up)
    falls(T, P, p)
    low = YY >= 38 + 2.5 * vn(XX, 0 * XX, 3.0, 61)                 # dark brush along the foot of the wall
    side = (XX < edge(P['banks'][0]) + 2) | (XX > edge(P['banks'][1]) - 1)
    T.put(low & side, 'sd_pine', whole(2.2 + 2.0 * (vn(XX, YY, 2.0, 62) - 0.4), 1))
    bank = YY >= 46 + 2.0 * vn(XX, 0 * XX, 3.0, 63)
    T.put(bank & side, 'sd_grass', whole(2.6 + 2.2 * (vn(XX, YY, 2.0, 64) - 0.4), 1))
    for x, foot, tall, light, wide, skip in P['spruce']:
        spruce(T, x, foot, tall, light, wide, skip)
    creek(T, P, p)
    for r in P['rocks']:
        stone(T, *r)
    for b in P['birches']:
        birch(T, *b)
    for b, _, _, _ in P['birches'][1:]:                            # grass stands in front of the trunks' feet
        for q in range(-2, 5):
            for h in range(int(2 + 2.4 * _hash(float(q), float(b[0][1]), 66))):
                T.dot(b[-1][1] + q, b[-1][0] + 1 - h, 'sd_grass', 3.4 + h)
    leaves(T, P['leaves'])
    for x, y in P['pluses']:                                       # a small plus of leaves or needles loses its left arm
        T.step[y, x - 1], T.name[y, x - 1] = T.step[y - 1, x - 1], T.name[y - 1, x - 1]
    x, foot = P['fisher']
    q = p - RISE
    if 0 <= q < 9:
        rx, ry = P['ring']
        if q < 2:
            T.dot(rx, ry, 'sd_steel', 2.0 if q == 0 else 6.0)
            T.dot(rx + 1, ry, 'sd_white', 7.0)
        ring(T, rx, ry, (2, 2, 3, 3, 4, 4, 5, 5, 5)[q], (9.4, 9.4, 9.4, 9.2, 9.0, 8.8, 8.6, 7.8, 7.0)[q])
    rod, pts = line_at(p)
    cast(T, x, foot, rod, pts)
    fisher(T, x, foot, rod)
    for a, b, w in ((-1, 0, 3), (5, 1, 4), (0, 2, 3)):              # the creek closes round the knees
        for q in range(w):
            T.dot(x + a + q, foot + b, 'sd_spearfish_creek', 7.6 - 0.5 * b)
    stone(T, *P['stone'])
    T.sprite(DIPPER['dip' if p in DIPS else 'bob' if p in BOBS else 'stand'], *P['dipper'], DIPPER_INKS)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'canyon')


if __name__ == '__main__':
    skies = {'canyon': [(y, pk.shade('sd_day', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
