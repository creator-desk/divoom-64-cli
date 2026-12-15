"""venice-canals-california: a white arched footbridge over a garden canal in Venice, Los Angeles.

The picture. A still evening on the canals of Venice, the neighbourhood in Los Angeles. A small white-railed wooden footbridge
arches from one garden bank to the other on two stone piers, and beneath it the canal runs away between hedges to a point in the
haze, the light of the low sky on its water. Behind stand low cottages in white, aqua and blush with pitched roofs, porches and
gardens, a few tall thin palms over them, and bougainvillea spilling over low fences. The low sun lies gold on the fronts, the first
lamps are on in two windows, and the sky goes from apricot to soft blue. The water shows it in broken level bars, the bridge only
faintly, so that the arch is never closed into a ring. A coral rowing boat and a blue-green one are tied up at the garden steps.

Something alive. A mallard leads her five ducklings along the canal.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the family is out on the open water in one
line. The last duckling falls behind, paddles hard and catches up; they pass the coral boat, which rocks a pixel, and swim out of
the picture. Two petals drop from the bougainvillea to the water. Then the same family comes out from under the bridge, its rings
pushing the broken light aside, and swims to the first one's place, so that the loop has no join.

The face. The same canal, lower and a little smaller, with every roof below row 28 beside and under the date, and the palms in the
side columns. The clock and the date sit on plain evening sky, and nothing at x 10-54 above row 28 changes.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'venice-canals-california'
FRAMES, SPEED = 48, 200
META = {"title": "Venice Canals", "category": "creative",
        "description": "A white footbridge arches over a garden canal in Venice, Los Angeles, on a still evening, as a mallard leads "
                       "her ducklings past the little boats. #losangeles #ducks #pixelart"}
TEXT = ('#2C1660', '#581E08')         # the series' day and sunset pair, dark on pale

pk.register_ramps({
    # the series' evening sky, foliage, new leaf and bark (from yosemite_falls_spring.py)
    'ca_sky': pk.make_ramp(['#4F86C4', '#86AEDC', '#BCC8E4', '#E8D4D4', '#FFDCA6', '#FFF2C8']),
    'ca_pine': pk.make_ramp(['#0C1A3C', '#10324A', '#1A5048', '#3E7446', '#8EA048', '#F0D47C']),
    'ca_bark': pk.make_ramp(['#2A1238', '#5A2438', '#93402E', '#C46C3C', '#EAA468', '#FFE0A8']),
    # white paint (san_francisco_rowhouses.py): violet in shade, cream in the light
    'ca_row_trim': pk.make_ramp(['#5A4C84', '#8C7CA8', '#C0A8BC', '#E8D0C0', '#FCEACA', '#FFF8DC']),
    'ca_row_glass': pk.make_ramp(['#26356C', '#3C5A90', '#8A6A9C', '#E0806C', '#FFC05C', '#FFF6C8']),
    # the cottages' pastels: violet shade (0-2), the colour (3-6), in the evening sun (7-10)
    'ca_canal_aqua': pk.make_ramp(['#263668', '#34688C', '#54A0A4', '#8CCCB4', '#D0E4B8', '#FFF0BC']),
    'ca_canal_blush': pk.make_ramp(['#4C2460', '#8A4474', '#CC7080', '#F0A08C', '#FFCCA0', '#FFEEC4']),
    'ca_canal_butter': pk.make_ramp(['#583A66', '#946468', '#CC9664', '#F0C070', '#FFDE94', '#FFF6CC']),
    # shingle roofs: blue-violet shade to a rose-gold light
    'ca_canal_roof': pk.make_ramp(['#2A2454', '#46386E', '#6A5280', '#986E84', '#CC9884', '#F8CC98']),
    # bougainvillea: deep plum (0-2), magenta (3-6), pink in the light (7-10)
    'ca_canal_bloom': pk.make_ramp(['#3A1050', '#74186C', '#B82482', '#E84C94', '#FF8CA8', '#FFC8B8']),
    # what lies far down the canal, in the evening haze: blue-green shade, grey-green, dusty gold
    'ca_canal_haze': pk.make_ramp(['#22406A', '#38647E', '#648E94', '#A4AEA4', '#E0C4A4', '#FFE2B2']),
    # still canal water with the evening in it: deep teal-blue (0-3), blue (4-5), lilac (6-7), rose and apricot (8-10)
    'ca_canal_water': pk.make_ramp(['#0E2A50', '#1C4A74', '#3C7098', '#7C96BC', '#C8A8BC', '#FFCC9C']),
})
FINE = ('ca_sky',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


class Tones:
    """A painting kept as ramp and step for each pixel, so that its reflection can be laid along each material's own ramp."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def box(self, x0, y0, x1, y1, name, step):
        """Paint columns x0 to x1 and rows y0 to y1, all inclusive."""
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def rgb(self, scale=1.0):
        """Its colours, every step times `scale`, and the mask of what is painted."""
        im = np.zeros((N, N, 3))
        for i, name in enumerate(self.names):
            on = self.name == i
            per = 4 if name in FINE else 2
            im[on] = colours(name, np.round(self.step * scale * per) / per)[on]
        return im, self.name >= 0


TRIM, GLASS, LEAF, ROOF = 'ca_row_trim', 'ca_row_glass', 'ca_pine', 'ca_canal_roof'
BLOOM, WATER, BARK, HAZE = 'ca_canal_bloom', 'ca_canal_water', 'ca_bark', 'ca_canal_haze'


# ---- the gardens

def crowns(T, tufts, ramp=LEAF, grain=1.0):
    """Rounded leafy tufts, far ones first: (x, row, half width, half height, step), each lit on its upper left."""
    for i, (cx, cy, rx, ry, step) in enumerate(tufts):
        x, y = (XX - cx) / rx, (YY - cy) / ry
        r = np.hypot(x, y) + 0.45 * (vn(XX, YY, 1.7, 50 + i) - 0.5)
        s = step - 1.5 * x - 2.0 * y + grain * 1.6 * (_hash(XX // 2, YY, 60 + i) - 0.5)
        T.put(r <= 1, ramp, np.round(np.clip(s, 0.6, 8.6)))


def bloom(T, spots, seed):
    """Bougainvillea: ragged clusters, (x, row, half width, half height), dark leaf showing through, pink on top."""
    for i, (cx, cy, rx, ry) in enumerate(spots):
        x, y = (XX - cx) / rx, (YY - cy) / ry
        r = np.hypot(x, y) + 0.7 * (vn(XX, YY, 1.5, seed + i) - 0.5)
        h = _hash(XX, YY, seed + i)
        T.put(r <= 1.05, LEAF, 2.6)
        T.put((r <= 1) & (h > (0.13 if rx > 3 else 0)), BLOOM, np.round(np.clip(5.6 - 1.2 * x - 2.4 * y + 1.8 * (h - 0.5), 2.4, 8.4)))


# palm heads, seen from below in the low sun: g lit frond, d frond in shade, s the dead skirt under them
PALMS = {
    'big': ['...g..g....',
            '.gg.gg.gg..',
            'g..gggdd.d.',
            '.ggggdddd.d',
            'g.gdgdd.d..',
            'g.g.sd..dd.',
            '....s.....d'],
    'mid': ['..g..g..',
            'gg.gg.d.',
            '.gggddd.',
            'g.gsd..d',
            'g..s..d.'],
    'far': ['.g.g..',
            'g.gdd.',
            '.ggd.d',
            'g.s...'],
}


def palm(T, kind, x, top, foot, lean=0):
    """One tall thin palm: a hand-drawn head whose stem leaves it at column x, and a stem that leans `lean` columns down to its foot."""
    rows = PALMS[kind]
    stem = next(i for i, c in enumerate(rows[-1]) if c == 's') if 's' in rows[-1] else next(i for i, c in enumerate(rows[-2]) if c == 's')
    for y in range(top + len(rows) - 1, foot + 1):
        t = (y - top) / max(1, foot - top)
        T.dot(x + lean * t ** 1.6, y, ROOF, 3.0)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(x - stem + i, top + j, *{'g': (LEAF, 5.6), 'd': (LEAF, 3.0), 's': (BARK, 4.0)}[ch])


# ---- the cottages

def cottage(T, C):
    """One low cottage, its front to the canal. x: (first, last column of the wall); base: last row; eave: first row of the wall; peak: the
    roof's top row; gable: the ridge's column when the gable looks at us, or None for a long slope with its ridge level;
    paint; step; cut: (x0, y0, x1, y1, ramp, step), its porch, windows and door by hand."""
    x0, x1 = C['x']
    ramp, s = C['paint'], C['step']
    boards = s - 0.5 * ((YY - C['eave']) % 3 == 2)       # quiet clapboards
    T.box(x0, C['eave'], x1, C['base'], ramp, boards)
    T.box(x1, C['eave'], x1, C['base'], ramp, s - 2.0)
    if C.get('gable') is not None:
        g, up = C['gable'], C['eave'] - C['peak']
        edge = np.round(np.where(XX <= g, C['eave'] - up * (XX - x0 + 1) / (g - x0 + 1), C['eave'] - up * (x1 + 1 - XX) / (x1 + 1 - g)))
        on = (XX >= x0 - 1) & (XX <= x1 + 1) & (YY >= edge) & (YY <= C['eave'])
        T.put(on & (XX >= x0) & (XX <= x1), ramp, boards)
        T.put(on & (YY <= edge + 1), ramp, s - 2.4)      # the shade under the boards
        T.put(on & (YY == edge), TRIM if C.get('trim') else ROOF, np.where(XX <= g, 9.4, 6.4) if C.get('trim') else np.where(XX <= g, 8.4, 4.4))
    else:
        a, b = C.get('ridge', (x0 + 2, x1 - 2))
        roof = poly([(x0 - 1.6, C['eave'] - 0.4), (a - 0.4, C['peak'] - 0.5), (b + 0.6, C['peak'] - 0.5), (x1 + 1.6, C['eave'] - 0.4)])
        if C.get('chimney'):
            x, y = C['chimney']
            T.box(x, y, x + 1, C['peak'], TRIM, 8.0)
            T.box(x + 1, y, x + 1, C['peak'], TRIM, 4.6)
        T.put(roof, C.get('tile', ROOF), np.round(5.6 + 1.2 * (YY == C['peak']) - 0.8 * ((YY - C['peak']) % 2) - 0.8 * (XX > (a + b) / 2 + 3)))
        T.put((YY == C['eave']) & (XX >= x0 - 1) & (XX <= x1 + 1), TRIM, 8.4)
        T.put((YY == C['eave'] + 1) & (XX >= x0) & (XX <= x1), ramp, s - 2.6)
    for c in C['cut']:
        T.box(*c)


# ---- the bridge

def arcs(B):
    """The bridge's lines as rows at each column: the rail, the deck and the top of the opening (N where there is none)."""
    t = (np.arange(N) - B['x']) / B['half']
    deck = np.round(B['deck'] + B['rise'] * np.abs(t) ** 1.8)
    hole = np.where(np.abs(t) < 1, np.round(B['spring'] - B['open'] * np.clip(1 - t ** 2, 0, 1) ** 0.62), N)
    return deck - B['rail'], deck, hole


def bridge(T, B, pickets=True):
    """The white footbridge: a pale side that thickens toward its feet, with a strip of its shaded underside, upright pickets that end at the
    deck and under the rail, and one unbroken top rail. The white stops at the row `spring`, on two square stone piers with a dark
    waterline, so that the arch stands on land and its curve does not run on into the water."""
    rail, deck, hole = arcs(B)
    for x in range(B['ends'][0], B['ends'][1] + 1):
        u = (x - B['x']) / B['half']
        sun = 9.4 - 1.0 * ease((u + 0.2) / 1.1)
        low = int(min(hole[x], B['spring'])) - 1
        for y in range(int(deck[x]), low + 1):
            T.dot(x, y, TRIM, sun - (2.6 if y == low else 1.2 if y > deck[x] + 1 else 0))
        if hole[x] < B['spring'] and u > -0.75:          # the underside shows on its far side
            for y in range(int(hole[x]), min(B['spring'], int(hole[x]) + (2 if u > 0.45 else 1))):
                T.dot(x, y, TRIM, 1.4)
        if (x - B['x']) % 3 == 0 and B['ends'][0] < x < B['ends'][1]:
            for y in range(int(rail[x]) + 1, int(deck[x])):
                T.dot(x, y, TRIM, sun - (3.0 if pickets else 6.0))
        T.dot(x, rail[x], TRIM, sun + 0.4)
    for x in B['ends']:                                  # an end post, one wide
        for y in range(int(rail[x]), int(deck[x]) + 2):
            T.dot(x, y, TRIM, 8.0)
    for x0, x1 in B['piers']:                            # the piers: a lit cap, warm stone, its inner side and foot in shade
        for y in range(B['spring'], B['water']):
            for x in range(x0, x1 + 1):
                inner = x == (x1 if x0 < B['x'] else x0)
                T.dot(x, y, ROOF, 9.0 if y == B['spring'] else 0.4 if y == B['water'] - 1 else 3.2 if inner else 6.2)


# ---- the canal beyond the bridge

def vista(T, V, B):
    """The canal running away under the bridge to a point at V['at'], right of the arch's middle: two garden banks with a pale stone lip that
    narrow with distance, hedges that pass into haze, and between them the light of the low sky on the water."""
    vx, vy = V['at']
    left, right = B['piers'][0][1] + 1, B['piers'][1][0] - 1
    for x in range(left, right + 1):
        u = (vx - x) / (vx - left) if x <= vx else (x - vx) / (right - vx)
        near = u ** (0.72 if x <= vx else 0.85) * (B['water'] - vy)      # rows its bank stands nearer than the vanishing point
        edge = int(round(vy + near))
        for y in range(V['top'], B['water']):
            if y < edge - 1:
                far = near < V['haze']
                s = 4.4 - 0.5 * near if far else 3.0
                T.dot(x, y, HAZE if far else LEAF, round(s + 1.4 * float(vn(x, y, 1.6, 17)) + (1.2 if y == edge - 2 and not far else 0) - 0.4))
            elif y == edge - 1:
                if float(_hash(x // 3, edge, 23)) > 0.3:
                    T.dot(x, y, ROOF, 5.6 if x <= vx else 7.6)
                else:
                    T.dot(x, y, LEAF if near > 3 else HAZE, 4.0)   # leaves hang over the stone here and there
            elif y < edge + 1 + 0.45 * near:
                T.dot(x, y, WATER, 2.4 if near > 2 else 4.0)   # the bank's own dark in the water
            else:
                T.dot(x, y, WATER, 10.0 - 2.2 * (y - vy) / (B['water'] - vy))
    for y, x0, x1 in V['bars']:                          # dark level ripples lie across the light
        T.box(x0, y, x1, y, WATER, 4.4)


# ---- the boats, seen at a slant: w pale gunwale, i the inside in shade, t a plank seat, h lit hull, d hull in shade, k the dark waterline

BOATS = {
    'near': ['..........wwww.',
             '.......wwwiitw.',
             '....wwwttiiiwh.',
             '..wwiiittiwwhh.',
             '.wiiiiiiwwhhhd.',
             '.hwwwwwwhhhdd..',
             '..hhhhhhhddk...',
             '...kkkkkkk.....'],
    'far': ['.wwww.......',
            'wiiiwww.....',
            'hwittiiww...',
            'hhwwttiiiw..',
            'ddhhwwwwwwh.',
            '.kddhhhhhh..',
            '...kkkkkk...'],
}
HULLS = {'near': dict(h=('ca_canal_coral', 5.6), d=('ca_canal_coral', 3.2)), 'far': dict(h=('ca_canal_aqua', 4.4), d=('ca_canal_aqua', 2.2))}
pk.register_ramps({'ca_canal_coral': pk.make_ramp(['#46184C', '#8C2C54', '#D04C54', '#F47A60', '#FFB088', '#FFE0B4'])})


def boat(T, kind, x, y):
    """A small open rowing boat, its top left corner at (x, y)."""
    rows = BOATS[kind]
    ink = dict(HULLS[kind], w=(TRIM, 8.6), i=(BARK, 2.2), t=(BARK, 7.6), k=(WATER, 0.0))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(x + i, y + j, *ink[ch])


# ---- the near banks

def bank(T, B):
    """A garden bank beside the bridge. side: -1 left, 1 right; line: its waterline, (column, row); high: rows from the water to the lawn; a low
    stone edge, then the garden with its tufts and flowers, and a small pale step down to the boat."""
    foot = np.round(np.interp(XX, *zip(*B['line'])))
    inside = (XX <= B['line'][-1][0]) if B['side'] < 0 else (XX >= B['line'][0][0])
    d = foot - YY                                        # 1 is the row just above the water
    T.put(inside & (d >= 1) & (d <= B['high'] + 1), LEAF, np.round(3.0 + 1.6 * (vn(XX, YY, 1.6, 8) - 0.3)))
    T.put(inside & (d == B['high'] + 1), LEAF, 5.6)
    T.put(inside & (d >= 1) & (d <= 2), 'ca_canal_roof', np.where(d == 2, 8.4, 4.4) - 1.0 * (_hash(XX // 3, d, 4) > 0.6))
    crowns(T, B['tufts'])
    x0, x1, top = B['fence']                             # a low white fence: one solid band, flowers over it
    T.box(x0, top, x1, top, TRIM, 9.0)
    T.box(x0, top + 1, x1, top + 2, TRIM, 6.0)
    bloom(T, B['bloom'], B['seed'])
    for c in B['cut']:
        T.box(*c)


# ---- what is alive, drawn by hand, all facing left

# the mallard hen: k dark crown and eye stripe, f her face, o bill, b brown back, l tan side, s tail; a duckling: y down, d its shaded side
HEN = ['.kk....',
       'offk..s',
       '.fbbbbs',
       '..lllb.']
CHICK = ['.yy.',
         'oyyy',
         '.ddd']
SMALL_HEN = ['.k...',
             'ofb.s',
             '.lbbb']
SMALL_CHICK = ['.yy',
               'oyd']
INK = dict(k='#3A2030', f='#E0B080', o='#FF9A3C', b='#6E4438', l='#B07C54', s='#C49A74', y='#FFE07A', d='#C08A50')
PETAL = '#F05C9C'


def lay(im, rows, x, foot, ink=INK):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


STEP, LAP = 2, 64                      # pixels along the path a pose, and a loop
SPACE = [0, 9, 15, 21, 27, 33]         # each bird's place behind the hen


def along(way, s):
    """The place (x, row) at s pixels along a path of points."""
    d = [0.0]
    for (a, b), (c, e) in zip(way, way[1:]):
        d.append(d[-1] + math.hypot(c - a, e - b))
    if s < 0 or s > d[-1]:
        return None
    return float(np.interp(s, d, [q[0] for q in way])), float(np.interp(s, d, [q[1] for q in way]))


def lag(p):
    """How far the last duckling has fallen behind, in pixels."""
    return float(np.interp(p, [0, 1, 5, 9, 14, 32], [0, 0, 4, 6, 0, 0]))


def ducks(P, p):
    """The birds on the water at pose p: (kind, x, row, number), far ones first."""
    out = []
    for lap in (1, 0):
        for n, back in enumerate(SPACE):
            s = P['start'] + STEP * p - back - LAP * lap - (lag(p) if n == 5 and not lap else 0)
            q = along(P['way'], s)
            if q and q[0] <= P['bridge']['x'] + P['bridge']['half'] - (6 if n == 0 else 3):     # not before the whole bird is clear of the bridge's pier
                out.append((n == 0, int(round(q[0])), int(round(q[1])), n))
    return sorted(out, key=lambda q: q[2])


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, 1.3), (6, 2.8), (11, 4.6), (16, 6.6), (22, 8.4), (28, 9.2)], far=40,
        palms=[('mid', 18, 4, 26, 1), ('big', 38, 1, 27, -2), ('far', 45, 8, 24, 0)],
        back=[(16, 21, 3.4, 5, 3.4), (34, 23, 3.2, 3.4, 3.4), (45, 22, 2.6, 5, 2.8), (62, 24, 3, 6, 3.0)], gap=(36, 43, 25),
        cottages=[
            dict(x=(-2, 13), base=34, eave=18, peak=10, gable=5, trim=1, paint=TRIM, step=8.0, cut=[
                (6, 13, 8, 15, GLASS, 1.8), (-2, 22, 15, 22, ROOF, 7.4), (-2, 23, 14, 23, ROOF, 3.0), (2, 25, 7, 28, GLASS, 8.0), (14, 24, 14, 33, TRIM, 8.0), (10, 25, 12, 33, 'ca_canal_aqua', 3.4)]),
            dict(x=(20, 31), base=34, eave=17, peak=12, gable=None, paint='ca_canal_aqua', step=6.4, cut=[(22, 20, 25, 22, GLASS, 2.2)]),
            dict(x=(48, 61), base=34, eave=18, peak=12, gable=None, ridge=(50, 58), tile=BARK, chimney=(56, 9), paint='ca_canal_blush', step=7.0, cut=[
                (47, 23, 62, 23, ROOF, 7.4), (48, 24, 62, 24, 'ca_canal_blush', 3.4), (56, 25, 60, 28, GLASS, 8.0), (51, 25, 52, 33, BARK, 2.6), (50, 20, 53, 21, GLASS, 1.8)]),
        ],
        hedge=[(0, 29), (13, 29), (18, 25), (44, 25), (50, 28), (63, 29)], flowers=[(17, 23.4, 2.6, 3.2), (46, 25, 2.4, 2.2)],
        bridge=dict(x=34, half=16, spring=41, water=45, open=8, deck=30, rise=6, rail=4, ends=(12, 56), piers=[(13, 19), (49, 55)]),
        vista=dict(at=(39, 37), top=33, haze=3.4, bars=[(41, 34, 37), (43, 38, 43), (44, 27, 33)]),
        banks=[dict(side=-1, line=[(0, 48), (6, 47), (12, 45)], high=4, seed=21, tufts=[(1, 37, 4, 3.4, 3.6)], fence=(0, 10, 37), bloom=[(1, 39.2, 3.2, 3.2), (7.6, 39.4, 2.0, 1.6)],
                    cut=[(8, 45, 12, 45, BARK, 8.2), (8, 46, 12, 46, BARK, 1.6)]),
               dict(side=1, line=[(56, 45), (59, 46), (63, 47)], high=4, seed=31, tufts=[(57, 39, 3, 2.6, 3.0)], fence=(58, 63, 37), bloom=[(62.6, 39, 2.6, 3)], cut=[])],
        boats=[('far', 52, 47), ('near', 0, 47)],
        way=[(54, 43), (46, 44), (43, 50), (35, 56), (23, 60), (-12, 61)], start=49, tips=58, fade=15,
        petals=[(11, 41, 19, 62, 14), (9, 41, 27, 62, 17)],
        shine=[(45, 33, 44), (46, 30, 38), (47, 35, 42), (49, 31, 38), (51, 34, 37), (57, 43, 48), (59, 40, 49), (61, 44, 50), (63, 40, 47)],
        lamps=[(55, 56, 60), (57, 57, 60), (59, 55, 58)]),
}
PLAN[False] = dict(
    sky=[(0, 1.4), (10, 1.75), (20, 3.2), (26, 5.2), (31, 7.6), (35, 9.0)], far=45,
    palms=[('mid', 6, 3, 30, 1), ('big', 59, 2, 30, -1)],
    back=[(12, 32, 3, 3, 3.4), (28, 32.4, 3, 2.6, 3.4), (35, 33, 3, 3, 3.2), (44, 32, 2.4, 3, 2.8), (54, 31, 2.6, 3, 3.0), (62, 28, 3, 6, 3.0)], gap=(37, 43, 31),
    cottages=[
        dict(x=(-5, 8), base=39, eave=21, peak=14, gable=2, trim=1, paint=TRIM, step=8.0, cut=[
            (1, 17, 3, 19, GLASS, 1.8), (-2, 25, 9, 25, ROOF, 7.4), (-2, 26, 8, 26, ROOF, 3.0), (0, 28, 3, 31, GLASS, 8.0), (6, 28, 7, 38, 'ca_canal_aqua', 3.4)]),
        dict(x=(15, 25), base=39, eave=32, peak=29, gable=None, paint='ca_canal_aqua', step=6.4, cut=[(17, 34, 20, 35, GLASS, 2.2)]),
        dict(x=(46, 52), base=39, eave=33, peak=30, gable=None, ridge=(47, 51), paint='ca_canal_butter', step=6.6, cut=[]),
        dict(x=(56, 67), base=39, eave=21, peak=16, gable=None, ridge=(58, 66), tile=BARK, paint='ca_canal_blush', step=7.0, cut=[
            (55, 26, 63, 26, ROOF, 7.4), (56, 27, 63, 27, 'ca_canal_blush', 3.4), (60, 28, 63, 31, GLASS, 8.0), (57, 28, 58, 38, BARK, 2.6), (58, 23, 60, 24, GLASS, 1.8)]),
    ],
    hedge=[(0, 33), (9, 33), (13, 35), (24, 35), (28, 33), (44, 33), (54, 35), (63, 33)], flowers=[(11, 32, 2.2, 3.0), (54, 34, 2.2, 2.2)],
    bridge=dict(x=34, half=16, spring=46, water=50, open=6, deck=37, rise=5, rail=4, ends=(12, 56), piers=[(13, 19), (49, 55)]),
    vista=dict(at=(39, 43), top=40, haze=3.2, bars=[(47, 34, 37), (48, 39, 43)]),
    banks=[dict(side=-1, line=[(0, 53), (6, 52), (12, 50)], high=4, seed=21, tufts=[(1, 42, 4, 3.0, 3.6)], fence=(0, 10, 42), bloom=[(0.6, 44.4, 3.0, 2.6), (7.6, 44, 2.0, 1.4)],
                cut=[(8, 50, 12, 50, BARK, 8.2), (8, 51, 12, 51, BARK, 1.6)]),
           dict(side=1, line=[(56, 50), (59, 51), (63, 52)], high=4, seed=31, tufts=[(57, 44, 3, 2.4, 3.0)], fence=(58, 63, 42), bloom=[(62.6, 44, 2.6, 2.8)], cut=[])],
    boats=[('far', 52, 52), ('near', 0, 51)],
    way=[(54, 48), (46, 49), (43, 54), (36, 60), (25, 62), (-12, 62)], start=44, tips=64, fade=13,
    petals=[(11, 46, 18, 61, 14), (9, 46, 25, 62, 17)],
    shine=[(50, 32, 43), (51, 30, 37), (52, 35, 41), (54, 32, 37), (61, 43, 49), (63, 39, 47)],
    lamps=[(60, 56, 60), (62, 57, 61)])

_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    S, L, F, B, G, R, V = (Tones() for _ in range(7))
    S.put(YY < N, 'ca_sky', np.interp(YY, *zip(*P['sky'])))
    for q in P['palms']:
        palm(L, *q)
    crowns(F, P['back'])
    for C in P['cottages']:
        cottage(F, C)
    h = np.round(np.interp(XX, *zip(*P['hedge']))) + np.round(1.4 * (vn(XX, 0 * XX, 2.6, 5) - 0.5))      # the gardens on the far bank, down to a pale stone edge
    F.put((YY >= h) & (YY < P['bridge']['water']), LEAF, np.round(2.4 + 1.8 * (YY == h) + 1.4 * (vn(XX, YY, 1.5, 6) - 0.5)))
    x0, x1, top = P['gap']                               # the hedge opens over the canal, on far trees in the haze
    d = YY - top - np.round(1.2 * np.abs(vn(XX, 0 * XX, 1.8, 33) - 0.2))
    F.put((XX >= x0) & (XX <= x1) & (d >= 0) & (YY < P['bridge']['water']), HAZE, np.round(np.clip(4.4 - 0.3 * d + 1.4 * (vn(XX, YY, 1.6, 34) - 0.5), 2, 6)))
    bloom(F, P['flowers'], 12)
    vista(V, P['vista'], P['bridge'])
    bridge(B, P['bridge'])
    bridge(R, P['bridge'], False)                        # in the water the pickets are only a haze
    for b in P['banks']:
        bank(G, b)
    _STILL[art] = S, L, F, B, G, R, V
    return _STILL[art]


def mirror(T, w, scale):
    """A layer upside down about its waterline w (the first row of water, a number or one for each column)."""
    im, on = T.rgb(scale)
    if BARK in T.names:                                  # rust tiles sink to plum in the water, or they would float there as mud
        red = T.name == T.names.index(BARK)
        im[red] = 0.45 * im[red] + 0.55 * np.array(rgb('#5A4C8E'), float)
    w = np.broadcast_to(np.asarray(w, float), (N,))
    src = (2 * w[None, :] - 1 - YY).astype(int)
    ok = (src >= 0) & (src < N) & (YY >= w[None, :])
    src = np.clip(src, 0, N - 1)
    cols = XX.astype(int)
    return im[src, cols], on[src, cols] & ok


def mirrored_bloom(T, w):
    """Where the water would show the flowers of a layer."""
    src = (2 * w - 1 - YY).astype(int)
    return (src >= 0) & (T.name[np.clip(src, 0, N - 1), XX.astype(int)] == T.index(BLOOM))


def frame_at(p, art):
    P = PLAN[art]
    S, L, F, B, G, R, V = still(art)
    boats = Tones()
    for kind, x, y in P['boats']:
        boat(boats, kind, x, y + (kind == 'near' and p in (10, 11, 12, 15, 16)))     # the birds' wash lifts and drops it a row
    # what the water shows: the sky, the far bank, the bridge and the near banks, each turned over about its own waterline
    bw = P['bridge']['water']
    d = np.clip((YY - bw) / (N - bw), 0, 1)
    deep = colours(WATER, np.full((N, N), 2.5))          # calm and dark toward us, so that the birds stand out
    glass = colours(WATER, np.round(np.interp(YY - bw, [0, 4, 9], [4.6, 3.6, 2.5]) * 2) / 2)
    x0, x1 = P['bridge']['piers'][0][1], P['bridge']['piers'][1][0]
    foot = np.full(N, 99.0)
    for b in P['banks']:
        xs = np.arange(N)
        on = xs <= b['line'][-1][0] if b['side'] < 0 else xs >= b['line'][0][0]
        foot = np.where(on, np.round(np.interp(xs, *zip(*b['line']))), foot)
    for T, w, scale, keep in ((L, P['far'], 1.0, 0.45), (F, P['far'], 0.74, 0.66), (R, bw, 0.64, 0.95), (G, foot, 0.7, 0.8)):
        im, on = mirror(T, w, scale)
        k = keep - 0.16 * d
        if T is F:                                       # no loose scraps: the flowers over the hedge and the roofs' tips stay out
            im[mirrored_bloom(F, w)] = colours(LEAF, np.array(2.5))
            on = on & (YY < P['tips'])
        if T is F:                                       # dark leaf lets the evening's blue through, and more so toward us
            k = np.where(im.sum(-1) < 300, 0.62 - 0.9 * np.clip((YY - w) / 24, 0, 0.5), k)
        if T is R:                                       # the bridge lies faint and broken: every second row, gone before the rail
            k = k * ((YY - bw) % 2 == 0) * np.clip(1.2 - (YY - bw) / P['fade'], 0, 1)
        k = k[..., None]
        glass = np.where(on[..., None], im * k + (glass if T is R else np.array(rgb('#33609A'), float)) * (1 - k), glass)
    lane = np.full((N, N), 99.0)                         # the birds' way lies in plain dark water
    for s in range(8, 130):
        q = along(P['way'], s)
        if q:
            lane = np.minimum(lane, np.hypot((XX - q[0] - 2) / 1.3, YY - q[1] + 1))
    k = np.round(np.clip((6.0 - lane) / 3.0, 0, 1) * 3)[..., None] / 3 * 0.85
    glass = glass * (1 - k) + deep * k
    flock = ducks(P, p)
    # its long bars: pairs of rows slip a pixel to and fro, more toward us, and dashes of open water lie between
    pair = YY // 2
    slip = np.round((0.4 + 1.1 * d) * np.sin(2 * math.pi * (p / BEATS + _hash(pair, 0, 3))) + 0.8 * (_hash(pair, 1, 3) - 0.5))
    for _, x, y, n in flock:                             # the birds' rings push the reflection aside
        r = np.hypot((XX - x - 3) / 7, (YY - y) / 2.4)
        slip = slip + np.where(r < 1, np.where((YY - y + 8) // 2 % 2 == 0, 1, -1), 0)
    src = np.clip(XX + slip, 0, N - 1).astype(int)
    out = glass[YY.astype(int), src]
    dash = vn((XX + slip) * 0.20, YY, 1.1, 9) > 0.80 - 0.10 * d
    open_ = colours(WATER, np.round(np.interp(YY, [bw, bw + 6, 63], [4.4, 3.4, 3.0])))
    out = np.where((dash & (YY > bw))[..., None], 0.45 * out + 0.55 * open_, out)
    for y, x0, x1 in P['shine']:                         # the low sky's gold, broken, under the bridge
        k = int(slip[y, (x0 + x1) // 2])
        for x in range(x0 + k, x1 + k + 1):
            if 0 <= x < N:
                out[y, x] = colours(WATER, np.array(5.6 if x in (x0 + k, x1 + k) else 7.8 if y < bw + 3 else 7.0))
    for y, x0, x1 in P['lamps']:                         # and the lit windows' amber, in long broken bars
        k = int(slip[y, (x0 + x1) // 2])
        for x in range(x0 + k, x1 + k + 1):
            if 0 <= x < N:
                out[y, x] = colours(GLASS, np.array(6.6 if x == x1 + k else 7.6))
    above = YY < bw
    for T in (S, L, F, V):
        im, on = T.rgb()
        out = np.where((on & above)[..., None], im, out)
    def stand(out, *layers):
        for T in layers:
            im, on = T.rgb()
            out = np.where(on[..., None], im, out)
        return out
    under = bw                     # birds still under the bridge lie behind it
    swim(out, [q for q in flock if q[2] <= under], P)
    out = stand(out, B, G, boats)
    for x0, y0, x1, y1, begin in P['petals']:            # a petal falls, rests on the water, drifts with it and sinks
        q = p - begin
        if 0 <= q < 12:
            t = min(1, q / 5)
            x, y = int(round(x0 + (x1 - x0) * t - max(0, q - 5) // 3)), int(round(y0 + (y1 - y0) * t))
            out[y, x] = rgb(PETAL)
            if q > 5:
                out[y, x + 1] = rgb('#B82482')
    swim(out, [q for q in flock if q[2] > under], P)
    return out


def swim(out, flock, P):
    """Lay the birds on the water, each with its wake: a small V behind the hen, a short dash behind a duckling."""
    for hen, x, y, n in flock:
        small = y < P['bridge']['water'] + 5
        rows = (SMALL_HEN if small else HEN) if hen else (SMALL_CHICK if small else CHICK)
        wide = len(rows[0])
        wake = [(wide, 0), (wide + 1, 1), (1, 1), (2, 1)] + ([(wide + 2, 1), (wide + 1, -1), (wide + 3, 2)] if hen and not small else [])
        for i, j in wake:
            if 0 <= x + i < N and 0 <= y + j < N and (i > 2):
                out[y + j, x + i] = 0.4 * out[y + j, x + i] + 0.6 * colours(WATER, np.array(7.4))
            elif 0 <= x + i < N and 0 <= y + j < N:
                out[y + j, x + i] = colours(WATER, np.array(1.6))
        lay(out, rows, x, y)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'canal')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('ca_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {*INK.values(), PETAL}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
