"""The Echo: a wooden boat has stopped on the Koenigssee at a clear cold noon, and the boatman plays a trumpet to the cliffs.

A long varnished boat with a cream roof on four slim posts and open sides lies still on deep emerald water, its pointed bow away from us at the left, its low square stern near us at the right.
A rock wall climbs out of the picture behind it, grey limestone in blue shade with ledges of snow and small dark spruces; the sun reaches only its rim and the far mountain at the end of the lake.
A pair of mallards floats close to us.

Once a loop: three phrases leave the bell as faint broken arcs that spread over the rock and as rings on the water; he lowers the trumpet and listens; fainter arcs come back from the wall;
a bank of snow slips off a high ledge, slides down a gully and puffs out on the ledge below; ducks and passengers look up, he smiles and points; the wind sifts new snow down from the rim onto the ledge,
and he lifts the trumpet again. In life the ledge would take a snowfall to fill; here it takes about two seconds.

The boat is an invented one, shorter than its people would need: about half its true length beside them. No chapel is shown.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'koenigssee-echo'
FRAMES, SPEED = 48, 200
META = {"title": "The Echo", "category": "nature",
        "description": "A wooden boat stops on the deep green Königssee, and the boatman plays a trumpet to the cliffs. The echo comes back, a little snow slides off a ledge, "
                       "and everybody looks up, the ducks too. #koenigssee #trumpet #pixelart"}
# the series' dark text pair, for pale skies
TEXT = ('#081640', '#4C0C2A')

pk.register_ramps({                     # copied from rhine_castle.py, the series' opener
    'de_day': pk.make_ramp(['#3A6090', '#6594BE', '#92B9D3', '#BBD2DA', '#E4DFCB', '#FFF2DA']),
    'de_snow': pk.make_ramp(['#33487A', '#5E7CAE', '#92AACE', '#C2CCDE', '#EEDFD8', '#FFF4E6']),
    'de_foam': pk.make_ramp(['#3C546A', '#6C8898', '#A0B6BA', '#CEDAD4', '#EEECDE', '#FFFAEC']),
    'de_ice': pk.make_ramp(['#1E4468', '#3A729A', '#6AA2C0', '#A2C8D8', '#D4E6E8', '#F8FAF2']),
    'de_cliff': pk.make_ramp(['#24304A', '#465470', '#707C90', '#9CA0A2', '#CCC4B0', '#F2E6CA']),
    'de_plaster': pk.make_ramp(['#42547E', '#7288B0', '#A2B4CE', '#D2D0CC', '#F6E3BC', '#FFF5DE']),
    'de_bark': pk.make_ramp(['#1A1626', '#362E3A', '#5A4A48', '#84705C', '#B4997A', '#E8D2AC']),
    'de_spruce': pk.make_ramp(['#0A1A2A', '#142E3E', '#24484C', '#426654', '#789068', '#C0C498']),
    'de_timber': pk.make_ramp(['#1A1420', '#38282E', '#5E4238', '#8C664A', '#BE946A', '#EECC9C']),
    'de_iron': pk.make_ramp(['#0C1020', '#1E2434', '#363E4E', '#5A626C', '#8E9090', '#D0C8B4']),
    'de_smoke': pk.make_ramp(['#3A4666', '#5E6E8C', '#8A98AC', '#B4BCC2', '#DAD8CC', '#F6EEDC']),
    'de_paint_yellow': pk.make_ramp(['#4E3038', '#966430', '#DA9C2C', '#FCCB46', '#FFE78C', '#FFF9D4']),
    'de_duck': pk.make_ramp(['#141620', '#342C30', '#5E4C3E', '#8E7454', '#C2A884', '#F0E4C8']),
    'de_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'de_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'de_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'de_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'de_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'de_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'de_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'de_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'de_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    # ---- this picture's own
    # polished brass
    'de_echo_brass': pk.make_ramp(['#3A2230', '#7A4A24', '#B87A28', '#E8AE3C', '#FFDC7C', '#FFFBE0']),
    # varnished planks, honey brown
    'de_echo_varnish': pk.make_ramp(['#2A1620', '#5A2E22', '#94522A', '#C98238', '#EDB45E', '#FFE6AE']),
    # limestone where the sun reaches it: blue shade, a rose middle, gold
    'de_echo_sunrock': pk.make_ramp(['#3C4A70', '#7A7288', '#B98F84', '#E4B47C', '#F8D89C', '#FFF2D2']),
    # the lake: deep emerald (0-3), lit green (5-7), the sky in it (8-10)
    'de_echo_lake': pk.make_ramp(['#062830', '#0A4646', '#126A5C', '#2E9478', '#7CC4A0', '#D8EED4']),
    # a drake's head
    'de_echo_drake': pk.make_ramp(['#06201E', '#0C3C36', '#12644E', '#2A9468', '#74C890', '#D4F2CC']),
})
FINE = ('de_day', 'de_snow', 'de_echo_lake', 'de_foam')   # quarter steps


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

# drop: rows the boat and the ducks lie lower than drawn; shore: the waterline by column; wall: the great wall's edge against the sky as (row, column); far: the far mountain's as (column, row);
# sky: (row, step) stops; ledge: the snow that lets go: (left column, right column, row); run: the way it takes down, (column, row); from: where the echo comes back from
PLAN = {
    True: dict(drop=2, shore=[(-1, 38), (20, 38), (40, 39), (64, 42)], sky=[(0, 2.8), (8, 4.4), (16, 6.2), (26, 7.6)],
               wall=[(-2, 31), (1, 28), (4, 27), (7, 23), (11, 24), (14, 21), (18, 22), (21, 18), (26, 18), (29, 14), (33, 13), (36, 9), (40, 7)],
               far=[(-1, 11), (2, 8), (5, 10), (7, 9), (11, 14), (14, 15), (18, 21), (24, 28), (30, 33)],
               ledge=(45, 53, 13), run=[(50, 12), (50, 20), (49, 28)], back=(56, 14)),
    False: dict(drop=3, shore=[(-1, 41), (20, 41), (40, 42), (64, 45)], sky=[(0, 2.05), (12, 2.2), (25, 2.8), (30, 4.0), (40, 6.4)],
                wall=[(-2, 51), (3, 49), (7, 50), (12, 47), (18, 48), (23, 46), (26, 45), (28, 39), (31, 35), (33, 27), (36, 24), (38, 17), (43, 12)],
                far=[(-1, 17), (1, 14), (3, 11), (5, 14), (8, 21), (11, 24), (15, 30), (19, 33), (26, 38)],
                ledge=(56, 63, 11), run=[(60, 10), (60, 20), (59, 29)], back=(62, 16)),
}


def shore_at(art, x):
    return np.round(curve(PLAN[art]['shore'], x))


# ---- rock, snow and trees

def facets(step, seed, wide=5.0, high=15.0, tilt=0.35, rough=1.0):
    """A limestone face: tall leaning slabs of unlike width, each in its own tone, with here and there a dark joint. Returns the steps."""
    def cell(x, y):
        u = (x + tilt * y + 3.0 * (vn(y, 0 * y, 9.0, seed + 5) - 0.5)) / wide
        u = u + 0.35 * np.sin(u * 2.1 + seed)
        a = np.floor(u)
        v = (y + 0.35 * x) / high + 5.0 * _hash(a, 0 * a, seed)
        return a * 57 + np.floor(v) * 131, u - a
    me, _ = cell(XX, YY)
    up, lt = cell(XX, YY - 1.0)[0], cell(XX - 1.0, YY)[0]
    tone = _hash(me, 0 * me, seed + 2) - 0.5
    joint = (me != lt) & (_hash(me, 0 * me, seed + 3) > 0.45)
    s = step + rough * (2.3 * tone + 0.9 * (vn(XX / 3.2, YY / 9.0, 1.0, seed + 6) - 0.5) + 0.8 * ((me != up) & (me == lt)) - 1.0 * joint)
    s = np.round(s / 0.75) * 0.75
    around = np.stack([np.roll(s, d, (0, 1)) for d in ((0, 1), (0, -1), (1, 0), (-1, 0))])
    return np.where((np.abs(around - s) > 0.1).sum(0) >= 3, np.median(around, 0), s)      # no lone pixels


def drift(T, pts, thick, step, on=None):
    """Snow lying on a ledge along (column, row) points: a rounded pillow, paler on top, blue under."""
    x0, x1 = pts[0][0], pts[-1][0]
    for x in range(x0, x1 + 1):
        t = np.sin(np.pi * (x - x0 + 0.7) / (x1 - x0 + 1.4)) ** 0.6 * thick * (0.75 + 0.5 * float(_hash(x // 2, pts[0][1], 3)))
        r = int(round(float(curve(pts, x))))
        for j in range(max(1, int(round(t)))):
            if 0 <= r - j < N and 0 <= x < N and (on is None or on[r - j, x]):
                T.dot(x, r - j, 'de_snow', step - (1.2 if j == 0 and t > 1.4 else 0))


def grove(T, x, foot, tops):
    """Far spruces crowded on a ledge: tops gives how many rows each column stands, tips and gaps unlike."""
    for i, c in enumerate(tops):
        for j in range(int(c)):
            T.dot(x + i, foot - j, 'de_spruce', 3.2 if j == int(c) - 1 and c > '1' else 1.8)


# snow on the great wall's ledges: (points, thickness); trees: (column, foot, rows of each column)
LEDGES = {
    True: [([(29, 7), (36, 6)], 1), ([(38, 9), (43, 8)], 1), ([(56, 8), (63, 6)], 2), ([(25, 15), (31, 14)], 1), ([(34, 18), (42, 16)], 2), ([(56, 18), (63, 16)], 1), ([(22, 24), (29, 22)], 2), ([(33, 26), (38, 25)], 1),
           ([(47, 29), (55, 28)], 2), ([(17, 31), (23, 30)], 1), ([(58, 27), (63, 26)], 1), ([(27, 33), (34, 32)], 1)],
    False: [([(51, 7), (54, 6)], 1), ([(49, 16), (54, 15)], 1), ([(47, 25), (53, 23)], 2), ([(38, 31), (44, 30)], 1), ([(47, 33), (53, 32)], 1), ([(57, 31), (63, 30)], 2), ([(28, 36), (34, 35)], 1), ([(58, 38), (63, 37)], 1)],
}
TREES = {
    True: [(29, 5, '1243121'), (39, 7, '13421'), (57, 5, '1213421'), (25, 13, '2431321'), (34, 15, '12132431'), (57, 15, '1321243'), (22, 21, '1354213'), (33, 24, '12431'), (17, 29, '1243132'), (59, 25, '13421'), (27, 31, '21354213'), (11, 36, '1243121'),
           (48, 27, '1231')],
    False: [(51, 5, '1342'), (49, 14, '124312'), (47, 22, '1354213'), (39, 29, '13421'), (48, 31, '2134312'), (28, 34, '1243121'), (59, 36, '13421'), (19, 39, '1213421')],
}


def land(art):
    """Everything that stands still behind the water, and the mask of the great wall."""
    P = PLAN[art]
    T = Tones()
    T.put(YY < N, 'de_day', np.interp(YY, [r for r, _ in P['sky']], [s for _, s in P['sky']]))
    shore = shore_at(art, XX)
    # the far mountain at the end of the lake: sun on its upper snow and rock, blue below
    top = np.round(curve(P['far'], XX) + (1.4 if art else 2.0) * (vn(XX / 2.2, 0 * XX, 1.0, 41) - 0.5))
    far = (YY >= top) & (YY < shore)
    deep = YY - top
    s = facets(5.0, 11, 5.0, 9.0, -0.6, 0.7)
    T.put(far, 'de_cliff', s - (0.8 if art else 1.2))
    line = np.round((11 - 0.28 * XX if art else 9 - 0.16 * XX) + (5 if art else 7) * (vn(XX / 3.0, 0 * XX, 1.0, 43) - 0.5))                     # where the shade begins
    sun = far & (deep < line)
    rib = vn(XX / 2.9 - YY / 5.0, YY / 6.0, 1.0, 48)
    T.put(sun, 'de_snow', whole(8.6 - 1.4 * (rib > 0.40), 2))
    T.put(sun & (rib > (0.50 if art else 0.45)) & (deep > 1), 'de_echo_sunrock', whole(6.6 - 1.6 * (rib > 0.66), 2))
    T.put(far & ~sun & (vn(XX / 3.4 + YY / 3.0, YY / 2.2, 1.0, 45) > 0.60 + 0.012 * deep), 'de_snow', 4.6)
    # the great wall
    edge = curve(P['wall'], YY) + 1.3 * (vn(YY / 1.7, 0 * YY, 1.0, 47) - 0.5)
    wall = (XX >= np.round(edge)) & (YY < shore)
    s = facets(2.9 if art else 2.6, 21, 5.0, 15.0, 0.30, 0.95)
    T.put(wall, 'de_cliff', np.clip(s - 0.035 * (YY - 18), 0.8, 4.8))
    T.lift(wall & ~shifted(wall, 1, 0), 0.9)
    crack = wall & (vn(XX / 1.5 + YY * 0.18, YY / 9.0, 1.0, 53) > 0.83)                  # long dark cracks
    T.lift(crack, -0.9)
    # the sun just reaches its topmost edge
    high = 4.6 - 0.05 * (XX - 28) + 3.4 * (vn(XX / 3.4, 0 * XX, 1.0, 49) - 0.5)
    lit = wall & (YY < np.round(high))
    T.put(lit, 'de_echo_sunrock', whole(s * 0.8 + 3.8, 2))
    T.put(lit & (vn(XX / 3.0, YY / 1.2, 1.0, 51) > 0.62), 'de_snow', 8.6)
    for pts, thick in LEDGES[art]:
        drift(T, pts, thick, 5.0, wall)
    for x, foot, tops in TREES[art]:
        grove(T, x, foot, tops)
    a, b, r = P['ledge']
    for x in range(a - 1, b + 2):                                        # the shelf under the snow that will go
        T.dot(x, r + 2 - max(0, x - a) // 3, 'de_cliff', 1.6)
    rock = T.isa('de_cliff')                                             # no lone pixels in the rock
    st = whole(T.step, 2)
    near = np.stack([np.where(np.roll(rock, d, (0, 1)), np.roll(st, d, (0, 1)), np.nan) for d in ((0, 1), (0, -1), (1, 0), (-1, 0))])
    alone = rock & (np.nanmin(np.abs(np.where(np.isnan(near), 9, near) - st), 0) > 0.4)
    T.step[alone] = np.nanmedian(np.where(np.isnan(near), st, near), 0)[alone]
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im, wall


# ---- the water

def water(art, p, im):
    """Deep still water: the walls upside down in it, smeared, sunk into the lake's own green, in level pieces."""
    shore = shore_at(art, XX)
    wet = YY >= shore
    d = YY - shore
    piece = _hash(np.floor((XX + 23 * _hash(0 * XX, YY, 61)) / (5 + 9 * _hash(0 * XX, YY, 62))), YY, 63) - 0.5
    ys = np.clip(np.round(shore - 1 - d * 1.35 - 2.4 * piece), 0, N - 1).astype(int)
    xs = XX.astype(int)
    m = np.mean([im[np.clip(ys + k, 0, N - 1), np.clip(xs + j, 0, N - 1)] for k in (-2, -1, 0, 1, 2) for j in (-1, 0, 1)], 0)
    base = colours('de_echo_lake', whole(np.clip((5.6 if art else 5.2) - 0.34 * d, 2.0, 6) + 0.9 * piece, 4))
    keep = np.clip(0.26 - 0.006 * d, 0.10, 1)[..., None]
    out = base * (1 - keep) + m * keep
    im = im.copy()
    im[wet] = out[wet]
    foot = YY == shore
    im[foot] = im[foot] * 0.6 + colours('de_echo_lake', np.array(1.0)) * 0.4
    return im


# ---- the boat

GUN = [(1, 41), (3, 42), (9, 43.2), (20, 44.8), (34, 46.2), (46, 47), (54, 47)]        # the rail
SEA = [(5, 47.4), (12, 48.4), (24, 49.6), (38, 50.6), (48, 51), (54, 51)]                # the waterline
ROOF = [(4, 36.4), (20, 34.8), (40, 32.8)]                                            # the roof's lower edge


def hull(T, q):
    """The boat's near side: a pointed bow far off at the left, its stem rising; a low square stern with round corners close to us at the right."""
    for x in range(1, 54):
        a = int(round(float(curve(GUN, x)))) + q
        b = int(round(float(curve(SEA, x)))) + q if x >= 5 else a + 1 + int(round((x - 1) * 1.4))
        if x == 53:
            b -= 2
        for y in range(a, b + 1):
            u = (y - a) / max(1, b - a)
            if x > 48:                                                   # the stern, turned from the light
                T.dot(x, y, 'de_echo_varnish', 3.4 - 1.4 * u)
            else:
                T.dot(x, y, 'de_echo_varnish', 6.4 if y == a + 1 else 5.4 - 2.0 * u)
        T.dot(x, a, 'de_plaster', 7.4 if x <= 48 else 5.4)
        T.dot(x, b, 'de_echo_varnish', 0.8)
    T.dot(48, 48 + q, 'de_echo_varnish', 7.6)


def roof(T, q):
    for x in range(3, 41):
        r = int(round(float(curve(ROOF, x)))) + q
        t = 2 if x > 14 else 1
        for j in range(t + 1):
            T.dot(x, r - j, 'de_plaster', 8.2 if j == t else 6.0)
        T.dot(x, r + 1, 'de_echo_varnish', 2.0)


def posts(T, q):
    for x in (5, 12, 22, 38):
        a, b = int(round(float(curve(ROOF, x)))) + q + 2, int(round(float(curve(GUN, x)))) + q
        for y in range(a, b):
            T.dot(x, y, 'de_echo_varnish', 5.0)


HEADS = {   # facing right; rest and looking up, in three sizes
    5: (['.hhh.', 'hhssl', 'hHsel', 'hassl', '.ssl.'], ['.hhl.', 'hhsel', 'hHssl', '.assl', '..ss.']),
    4: (['.hh.', 'hhhl', 'hsel', '.sl.'], ['.hl.', 'hsel', 'hssl', '.ss.']),
    3: (['hhh', 'hel', '.sl'], ['hhl', 'hel', '.ss']),
}
# who sits where, nearest first: left column of the head, its size, skin, hair, coat, cap
FOLK = [(32, 5, 2.6, ('de_hair', 0.6), ('de_cloth_yellow', 5.0), None), (28, 3, 6.6, ('de_hair', 2.6), ('de_cloth_green', 5.4), ('de_cloth_red', 5.6)), (23, 5, 8.0, ('de_hair', 4.6), ('de_cloth_plum', 4.8), ('de_cloth_teal', 5.0)),
        (17, 4, 7.0, ('de_smoke', 7.6), ('de_cloth_green', 4.6), None), (13, 4, 4.4, ('de_hair', 0.8), ('de_cloth_navy', 5.6), None), (9, 3, 8.2, ('de_hair', 6.4), ('de_cloth_teal', 5.0), None), (6, 3, 3.0, ('de_hair', 0.4), ('de_cloth_red', 5.2), None)]


def folk(T, q, up):
    for x, n, skin, hair, coat, cap in reversed(FOLK):
        g = int(round(float(curve(GUN, x + n / 2)))) + q
        body = {5: 4, 4: 3, 3: 2}[n]
        y = g - body - n
        T.put(box(x, g - body, x + n - 1, g - 1), coat[0], coat[1])
        T.put(box(x, g - body, x, g - 1), coat[0], coat[1] - 1.2)
        T.put(box(x + n - 1, g - body, x + n - 1, g - 1), coat[0], coat[1] + 1.0)
        ink = {'h': cap or hair, 'H': hair, 's': ('de_skin', skin), 'l': ('de_skin', skin + 1.1), 'e': ('de_hair', 0.0 if skin < 5 else 0.8), 'a': ('de_skin', skin - 0.8)}
        if n == 3 and skin < 5:                                          # so far off, a dark eye would only darken the face
            ink['e'] = ink['s']
        T.sprite(HEADS[n][1 if up else 0], x, y + n - 1, ink)
        if cap and n == 5 and not up:                                    # a knitted cuff
            for i in range(4):
                T.dot(x + i, y + 1, cap[0], cap[1] + 1.8)


# ---- the boatman

HEAD = {'play': ['.cccc..', '.ccccCC', '.hhssl.', '.hasel.', '.hsssl.', '..sssl.'],
        'down': ['.cccc..', '.ccccCC', '.hhssl.', '.hssel.', '.hsmsl.', '..ssml.'],
        'point': ['.cccc..', '.ccccCC', '.hhsel.', '.hsssl.', '.hsmsl.', '..ssml.']}
HEAD['half'] = HEAD['play'][:4] + ['.hsssl.', '..sssl.']
COAT = ['.jjssj', 'jjjjjj', 'jjjjjj', 'jjjjjj', 'jjjjjj', 'jjjjjj', '.pppp.', '.pppp.', '.pppp.', '.pppp.']
HORN = {   # the trumpet, 13 to 14 px long, a quarter less when it hangs down, its bell tipped toward us so that the boat's side does not cut it off: its first row and its rows
    'play': (0, ['..................b',
                 '.................bB',
                 '..............TTTBB',
                 '..........v.vTTt.BB',
                 '......MTTTTTTttt..b',
                 '......ttttttt......']),
    'half': (5, ['........v.v......b.',
                 '......MTTTTTTTTTBBb',
                 '.......tttttttt.BBb',
                 '.................b.']),
    'down': (6, ['......M.....',
                 '......TT....',
                 '......tT....',
                 '.......tTv..',
                 '.......tTv..',
                 '........tT..',
                 '........tT..',
                 '........tTTb',
                 '.......tTTBb',
                 '.......BBBB.'])}
HANDS = {'play': ((12, 5.5), (8.5, 5.5)), 'half': ((12, 7.5), (8.5, 7.5)), 'down': ((9.5, 9.5), (7.5, 8.5)), 'point': ((10.5, 3.5), (7.5, 8.5))}        # the middle of the far hand and of the near one, in the sprites' columns and rows
MINK = {'c': ('de_cloth_navy', 4.6), 'C': ('de_cloth_navy', 6.0), 'h': ('de_hair', 1.0), 's': ('de_skin', 4.8), 'l': ('de_skin', 5.8), 'a': ('de_skin', 3.8), 'e': ('de_hair', 0.0), 'm': ('de_skin', 3.4),
        'j': ('de_cloth_red', 4.2), 'J': ('de_cloth_red', 5.6), 'p': ('de_denim', 3.0), 'H': ('de_skin', 6.0), 'M': ('de_echo_brass', 8.6),
        'T': ('de_echo_brass', 7.0), 't': ('de_echo_brass', 4.4), 'v': ('de_echo_brass', 8.8), 'b': ('de_echo_brass', 9.2), 'B': ('de_echo_brass', 6.0)}


BONE = 3.2                              # half an arm, shoulder to elbow and elbow to the middle of the hand, the same for both and in every pose


def elbow(a, b, side):
    """The elbow between shoulder a and hand b for an arm that goes to `side` (1 right, -1 left): below a hand held out, behind one held low; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = np.hypot(dx, dy)
    assert far <= 2 * BONE + 0.05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(BONE ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def limb(T, a, b, side, ramp, step, skin):
    """An arm from the shoulder a over its elbow to the hand, whose middle b lies between pixels: two pixels thick, darker beneath, one at the wrist, and a hand of two by two."""
    path = []
    pts = [a, elbow(a, b, side), b]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(np.ceil(max(abs(x1 - x0), abs(y1 - y0), 1)))
        path += [(int(round(x0 + (x1 - x0) * i / n)), int(round(y0 + (y1 - y0) * i / n)), abs(y1 - y0) > abs(x1 - x0)) for i in range(n + 1)]
    x, y = int(np.floor(b[0])), int(np.floor(b[1]))
    path = [q for q in path if not (0 <= q[0] - x <= 1 and 0 <= q[1] - y <= 1)]
    for u, v, steep in path[:-1]:                                               # the second pixel lies in front of a steep part and under a level one
        T.dot(u + steep * side, v + (not steep), ramp, step - 1.2)
    for u, v, _ in path:
        T.dot(u, v, ramp, step)
    if len(path) > 1 and path[-2][0] != u and path[-2][1] != v:                 # nor may the wrist hang on the sleeve by a corner
        T.dot(path[-2][0], v, ramp, step - 0.6)
    if not (0 <= u - x <= 1 or 0 <= v - y <= 1):                                # a wrist that would touch the hand by a corner only
        T.dot(min(max(u, x), x + 1), v, ramp, step - 0.6)
    for dx, dy, s in ((0, 0, 0.5), (1, 0, 0.5), (0, 1, 0), (1, 1, 0)):
        T.dot(x + dx, y + dy, 'de_skin', skin + s)


def boatman(T, q, p):
    how = 'play' if p <= 8 or p >= 30 else 'half' if p in (9, 28, 29) else 'point' if 16 <= p <= 21 else 'down'
    x, y = 40, 31 + q
    far, near = ((x + a, y + b) for a, b in HANDS[how])
    T.sprite(COAT, x, y + 15, MINK)
    T.sprite(HEAD[how], x, y + 5, MINK)
    if how != 'point':
        limb(T, (x + 6, y + 7), far, 1, 'de_cloth_red', 4.9, 5.6)
    top, rows = HORN['down' if how == 'point' else how]
    T.sprite(rows, x, y + top + len(rows) - 1, MINK)
    if how in ('play', 'half'):                                          # the far hand's fingers lie over the tube
        T.put(box(far[0] - 0.5, far[1] - 0.5, far[0] + 0.5, far[1] + 0.5), 'de_skin', 5.6)
    elif how == 'point':                                                 # the arm held out goes over the mouthpiece
        limb(T, (x + 6, y + 7), far, 1, 'de_cloth_red', 4.9, 5.6)
        T.dot(far[0] + 1.5, far[1] - 1.5, 'de_skin', 5.6)
    limb(T, (x + 4, y + 7), near, 1, 'de_cloth_red', 5.8, 6.0)


# ---- the ducks

DRAKE = (['.........GGG...',
          '........GgGGG..',
          '........GGeGGYY',
          '........GGGGyy.',
          'k........WWW...',
          'kkdd..dddbbb...',
          'wkrrddddrrbbbb.',
          '.wrrrrrrrrbbbb.',
          '..wwrrrrrrbbb..'],
         ['.............Y.',
          '.........GGGYy.',
          '........GgeGy..',
          '........GGGG...',
          'k........WWW...',
          'kkdd..dddbbb...',
          'wkrrddddrrbbbb.',
          '.wrrrrrrrrbbbb.',
          '..wwrrrrrrbbb..'])
HEN = (['.......nnn...',
        '......nnnnn..',
        '......mmeNoo.',
        '.......NNoo..',
        'N......nNN...',
        'NNnnnnnnNN...',
        '.nnNNnNNnNN..',
        '.NnnnnnnnNN..',
        '..NNNNNNNN...'],
       ['...........o.',
        '.......nnNo..',
        '......nmeNo..',
        '......nNNN...',
        'N......nNN...',
        'NNnnnnnnNN...',
        '.nnNNnNNnNN..',
        '.NnnnnnnnNN..',
        '..NNNNNNNN...'])
DINK = {'G': ('de_echo_drake', 3.6), 'g': ('de_echo_drake', 6.6), 'e': ('de_hair', 0.0), 'Y': ('de_paint_yellow', 6.4), 'y': ('de_paint_yellow', 4.6), 'W': ('de_plaster', 9.0), 'b': ('de_cloth_red', 2.0),
        'k': ('de_iron', 1.0), 'd': ('de_duck', 4.0), 'r': ('de_smoke', 6.0), 'w': ('de_plaster', 8.4),
        'n': ('de_duck', 4.6), 'N': ('de_duck', 6.6), 'm': ('de_duck', 2.6), 'o': ('de_cloth_yellow', 3.6)}


def ducks(T, p):
    up = 13 <= p <= 23
    T.sprite(DRAKE[1 if up else 0], 2, 62, DINK)
    T.sprite(HEN[1 if 14 <= p <= 24 else 0], 19 + (1 if 3 <= p <= 25 else 0), 63, DINK)


# ---- the echo, in light

CALLS = (-2, 1, 4)                     # the poses at which the trumpet's three phrases leave it
BACK = 9                               # how many poses later each comes back


def ring(on, cx, cy, r, squash, seed, wide=0.45, gap=0.36, level=0.0):
    """Broken arcs of a circle round (cx, cy): unequal pieces with wide gaps, wavering a little, never a whole ring. Returns 0..1."""
    a = np.arctan2((YY - cy) / squash, XX - cx)
    on = on & (np.abs(np.sin(a)) >= level)                               # on the water only the level parts show
    d = np.hypot(XX - cx, (YY - cy) / squash) - r - 0.8 * (vn(a * 2.0 + 20, 0 * a, 1.0, seed) - 0.5)
    return np.where(on & (vn(a * 2.3 + 20, 0 * a + r * 0.05, 1.0, seed + 1) > gap), np.clip(wide + 0.5 - np.abs(d), 0, 1), 0)


def sound(im, art, p, wall):
    """The sound as faint light: arcs spread from the bell over the shaded wall, and come back from it fainter; broken rings on the water go the same way."""
    P = PLAN[art]
    q = P['drop']
    lake = YY >= shore_at(art, XX)
    calm = wall & ((XX >= 55) | (YY > 28)) if not art else wall
    a, w = np.zeros((N, N)), np.zeros((N, N))
    for i, c in enumerate(CALLS):
        for lap in (-BEATS, 0, BEATS):
            t = p - c + lap
            if 0 <= t <= 8:                                              # out
                f = 1 - t / 9.0
                a = np.maximum(a, 0.62 * f ** 0.6 * ring(calm & (XX > 44) & (YY < 38 + q), 56, 34 + q, 6.6 + 3.6 * t, 1.0, 71 + i))
                w = np.maximum(w, 0.55 * f * ring(lake & (XX > 30), 50, 51 + q, 6 + 3.0 * t, 0.34, 75 + i, 0.8, level=0.55))
            t -= BACK + 1
            if 0 <= t <= 8:                                              # back
                f = 1 - t / 9.0
                a = np.maximum(a, 0.40 * f ** 0.6 * ring(calm & (YY > P['back'][1] - 3), P['back'][0], P['back'][1], 4 + 3.6 * t, 1.0, 81 + i))
                w = np.maximum(w, 0.34 * (1 - abs(t - 4) / 5.0) * ring(lake, 70, 40 + q, 8 + 4.6 * t, 0.42, 85 + i, 0.8, level=0.55))
    a, w = np.round(a * 16)[..., None] / 16, np.round(w * 16)[..., None] / 16
    im = im * (1 - a) + colours('de_snow', np.full((N, N), 6.0)) * a
    return im * (1 - w) + colours('de_echo_lake', np.full((N, N), 7.4)) * w


# ---- the snow on the ledge

LET_GO = 14                            # the pose at which it slips


def snow(im, art, p):
    """A pillow of snow on a high ledge lets go, slides down a gully as a small plume and puffs out on the ledge below; then the wind sifts new snow down from the sunlit rim, and the pillow is whole again."""
    P = PLAN[art]
    a, b, row = P['ledge']
    U = Tones()
    gone = np.clip((p - LET_GO + 1) / 3.0, 0, 1) if p < 22 else 1 - ease((p - 22) / 8.0)
    for i, h in enumerate((1, 2, 3, 3, 3, 3, 2, 2, 1)[:b - a + 1]):      # a thick bank along a ledge that climbs to the right
        x, foot = a + i, row + 1 - i // 3
        left = max(1.0, h * (1 - gone * (1.0 if 0 < i < 8 else 0.4)))
        for j in range(int(round(left))):
            U.dot(x, foot - j, 'de_snow', 4.2 if j == 0 else 7.0 if j == int(round(left)) - 1 else 5.8)
    U.lay(im)
    pts = P['run']
    t = p - LET_GO
    a_ = np.zeros((N, N))
    if 0 <= t <= 6:                                                      # the plume: a broad soft head, a thin tail
        head = pts[0][1] + (pts[-1][1] - pts[0][1]) * min(1.0, 0.10 + 0.045 * t * (t + 1.2))
        tail = pts[0][1] + (pts[-1][1] - pts[0][1]) * np.clip((t - 3.4) / 3.6, 0, 1)
        cx = np.interp(YY, [r for _, r in pts], [c for c, _ in pts])
        f = np.clip((YY - tail) / max(head - tail, 1), 0, 1)
        cx = cx + 4.0 * (vn(YY / 2.6, 0 * YY, 1.0, 96) - 0.5) - 1.2 * f                # it tumbles from side to side of the gully
        wide = 0.5 + 1.3 * f ** 0.5 * (0.6 + 0.8 * vn(YY / 1.6 - t, 0 * YY, 1.0, 97))
        on = (YY >= tail) & (YY <= head + 1.0 - 0.9 * np.abs(XX - cx + 1))
        a_ = np.where(on, np.clip(wide + 0.5 - np.abs(XX - cx), 0, 1) * (0.35 + 0.65 * f) * (0.55 + 0.35 * vn(XX / 1.8, (YY - 3 * t) / 2.6, 1.0, 91)), 0)
    if 4 <= t <= 11:                                                     # the puff, low and wide, thinning
        g = t - 4
        cx, cy = pts[-1][0] - 0.3 * g, pts[-1][1] - 0.5 - 0.25 * g
        e = np.hypot((XX - cx) / (2.6 + 0.75 * g), (YY - cy) / (1.4 + 0.36 * g)) + 0.7 * (vn(XX / 2.0 + g * 0.2, YY / 1.6, 1.0, 93) - 0.5)
        a_ = np.maximum(a_, np.where(YY <= pts[-1][1] + 1, np.clip(1.25 - e, 0, 0.7) / 0.7 * (0.75 if g < 2 else 0.75 * (1 - (g - 1) / 7.0)), 0))
    if 21 <= p <= 30:                                                    # the sift from the rim: a thin veil, leaning
        f = np.sin(np.pi * (p - 20) / 11.0)
        x0 = (a + b) / 2 + 3 - 0.35 * YY
        e = np.clip(1.2 - np.abs(XX - x0) / 4.0, 0, 1) * (vn(XX / 1.3 + YY * 0.3, (YY - 1.5 * p) / 3.0, 1.0, 95) > 0.45)
        a_ = np.maximum(a_, np.where((YY > 3) & (YY < row - 1), 0.42 * f * e, 0))
    if not art:
        a_ = np.where((XX >= 55) | (YY > 28), a_, 0)
    a_ = np.round(a_ * 12)[..., None] / 12
    return im * (1 - a_) + colours('de_snow', np.full((N, N), 6.4)) * a_


def double(im, U, q):
    """The boat upside down in the water just under it: a few long level pieces of its colours, soon sunk in green."""
    pic = np.zeros((N, N, 3))
    U.lay(pic)
    on = U.step >= 0
    for y in range(47 + q, min(N, 60 + q)):
        cut = float(_hash(0, y, 96)) * 9
        for x in range(3, 54):
            j = y - (int(round(float(curve(SEA, x)))) + q)
            k = int((x + cut) // (7 + 5 * float(_hash(1, y, 96))))
            if 1 <= j <= 5:
                src = y - 2 * j + 1
                cs = [c for c in range(x - 2, x + 3) if 0 <= c < N and on[src, c]]
                if len(cs) > 2 and (j < 3 or float(_hash(k, y, 98)) > 0.35):
                    a = 0.66 - 0.10 * j
                    m = np.mean([pic[src, c] for c in cs], 0)
                    im[y, x] = im[y, x] * (1 - a) + (m * 0.8 + colours('de_echo_lake', np.array(1.6)) * 0.2) * a


def ripples(im, p):
    """Soft level lines beside the ducks, breathing."""
    for i, (x, y, w) in enumerate(((0, 63, 4), (16, 61, 3), (34, 62, 6), (17, 58, 2))):
        a = 0.30 + 0.16 * np.cos(2 * np.pi * (p / BEATS + i * 0.3))
        im[y, x:x + w] = im[y, x:x + w] * (1 - a) + colours('de_echo_lake', np.array(7.0)) * a


def scene(art, p):
    q = PLAN[art]['drop']
    im, wall = LAND[art]
    im = snow(im.copy(), art, p)
    im = water(art, 0, LAND[art][0]) * (YY >= shore_at(art, XX))[..., None] + im * (YY < shore_at(art, XX))[..., None]
    im = sound(im, art, p, wall)
    U = Tones()
    posts(U, q)
    folk(U, q, 14 <= p <= 24)
    boatman(U, q, p)
    hull(U, q)
    roof(U, q)
    double(im, U, q)
    U.lay(im)
    ripples(im, p)
    U = Tones()
    ducks(U, p)
    U.lay(im)
    return im


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '1080 5A80 4880 1230 42C2 47D0 1251 44F1 4966 1280 0E80 1680 13BE 4703 4B3E 1459 4D59 4F05 1480 2E80 3E80 1514 4AAF 4DE2 1580 1A80 2A80 1627 457E 4AC6 1651 4870 4D43 179D 4C6F 502D 17CD 5598 5590 182F 507B 527F 1846 59BF 57A7 1880 1280 1980 1882 4FE7 565B 18DF 546B 5890 18E4 49E5 4F07 1A74 4CEA 51BB 1AB0 5CA0 5A4A 1ADD 57A8 5BBE 1B4A 5213 54BA 1C5E 61C6 5DE5 1C80 3B80 4580 1C80 8C80 9280 1CEB 5632 57E2 1E59 5DF7 5CC2 1ED4 5A3A 5A37 1F32 663D 6140 1F80 1680 1C80 1F80 3880 4880 1FC9 61C5 5F8E 20D5 54F0 560F 2201 68FE 63BB 2380 3C80 4B80 239B 6470 61C5 2438 6BB9 6600 2480 3080 4A80 256E 5E9B 5C5C 2655 6FA8 6832 2680 4480 4F80 283B 67DE 61AD 2950 37BF 3963 29E5 73EF 6B15 2A1A 5692 58EF 2A80 48FF 46FF 2AB1 4379 5280 2B80 6580 4280 2B89 6BCB 6549 2BEC 3C9A 3E00 2C11 57D2 546F 2C21 59E6 5C2C 2C8E 3987 5478 2CC7 3F8F 415B 2D5C 55C6 5019 2D6B 7858 6EA4 2E17 70B0 6854 2F88 4E91 4885 2F9F 4565 4194 2FDF 5D08 5BCC 3080 6E80 4480 312E 7E02 7186 3188 4D5D 5880 31A6 75E2 6B7B 31AA 573C 5380 3280 4980 4280 3345 6058 5FE0 3366 6085 5B6B 33EC 50DD 479D 343D 42E4 3E72 3480 4780 6880 34BC 6289 6472 34EC 7B31 6F34 357D 4D09 4411 3580 4280 5D7F 3580 4C80 5C80 3580 A680 A380 359C 6595 6771 37BC 45D0 401A 38D2 502F 45D9 38FE 58FC 5225 3A22 636D 5B2E 3A60 56CE 4B44 3B63 5663 6247 3B80 7980 4880 3B89 8130 7360 3BB8 4B2C 425F 3C06 6CEB 684A 3C80 A180 7280 3D2E 53B8 4795 3E80 3480 3480 3E85 4B85 6681 3E8E 56D6 4D4A 3F80 5280 7E80 3F9C 4E35 443C 3FCA 5211 4997 4033 5F68 5436 40B4 5680 6680 4131 74A7 6D13 4258 56CE 4AD7 4280 2280 2180 4521 4D78 417C 45AC 67E9 5880 4600 5101 4443 4602 7BA2 725D 4683 547D 7077 4786 5312 4790 487B 576D 4A94 48BC 5DE1 4F34 48FA 5FB3 6E19 4BC0 6F8A 5D2A 4E40 66C0 54C7 4E80 C080 B480 4EA5 5C0E 763E 5087 5E80 7887 5144 656C 73F6 5180 8F80 5080 52E0 77B5 60FF 5580 6A80 9480 5680 6B80 7AD5 573F 6426 7E1D 5797 6B51 55F4 5A80 2E80 2280 5B82 687B 8084 5E80 4C80 3E80 5FA4 6C8C 858C 6080 7680 A080 6280 3F80 2C80 6580 9480 BE80 6677 7279 8882 6680 3480 2E80 671A 7398 8BEE 6880 3780 2480 6A80 3F80 8280 6A80 5680 4480 6B80 9880 C080 6BD6 7840 8DAF 6D80 A580 5F80 6E58 7AA2 911F 707F 7C82 907D 7080 1A80 3280 7080 8580 AA80 7080 9D80 C380 70B3 8519 9233 7218 7D84 93E9 7480 3E80 3280 764C 8235 97C1 7680 A280 C680 7780 4080 2680 7880 D180 C180 79B6 8578 9A80 7B80 8580 9480 7C80 A680 C880 7D98 88DB 9E35 8280 AB80 CB80 82DA 8EA3 A365 8380 4880 3580 8680 8E80 9980 8735 919A A5A6 8780 B080 CE80 8961 94D6 A96E 8C80 A480 CA80 8C80 B480 D080 8E80 6180 A180 8FD2 99FF ACC8 911D A86A CC33 9280 5280 3880 9280 B980 D380 9480 5280 2A80 9680 6880 4180 975D A091 B2CC 9780 BC80 D480 9884 AE78 D069 9B80 8180 6080 9C80 C080 D480 9F10 B2EF D222 9F85 A828 B863 A080 5C80 3C80 A180 5E80 2E80 A180 C380 D580 A471 B75E D424 A616 AD6E BE16 A680 7C80 B680 A680 C680 D680 AA9A BB8F D684 AB71 B2FF C31C AC80 2A80 3280 AD95 CAC0 D7EA AE80 6A80 3180 AE80 6A80 4680 B144 BFF6 D86A B1ED B8DB C8A4 B480 BC80 C280 B8A4 D0C9 D9ED BA80 C080 CF80 BB80 7780 4F80 BC93 C86B DC53 C371 D4FF D780 C380 3C80 3880 C480 8780 2D80 C480 8C80 3080 C680 C980 CC80 C880 8480 5880 CE7E A285 808A CE80 4580 3B80 D145 D11D CB45 D280 8E80 4280 D480 9A80 3080 D680 9280 6280 D680 AF80 8A80 D82E D65C DB88 D880 AD80 8480 D980 AB80 7E80 DA80 4E80 3E80 DE80 9E80 7080 E06A B78A 88C0 E280 A880 3280 E280 B680 8280 E480 A880 5480 E480 B480 7C80 E680 AA80 7E80 E860 AEAE 3C9F E980 BD80 8480 EC44 E16C DC80 ED80 DE80 C080 EE80 B680 8C80 EE80 C680 8C80 F272 E47B DC80 F480 C580 5C80 F680 C280 9A80 F680 E380 BC80 F880 C880 4C80 F880 E880 C480 FA80 D580 B680 FA80 EC80 CD80 FC80 DE80 C480 FD80 D280 5880 FF80 E480 9580 FF80 EC80 AE80'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


LAND = {}
_CACHE = {}


def film(art):
    if art not in _CACHE:
        LAND[art] = land(art)
        poses = {p: hold(np.clip(scene(art, p), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'echo')


if __name__ == '__main__':
    skies = {'clear noon': [(y, pk.shade('de_day', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
