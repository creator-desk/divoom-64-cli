"""partnach-torches: the Partnach Gorge near Garmisch-Partenkirchen at blue dusk in winter, a small party with torches on the ledge path, ice hanging taller than houses above them and the river ice-green far
below; Germany, on a 64x64 LED panel.

The picture. Two dark limestone walls lean toward each other with a strip of evening sky between and two spruces on the rim. Down the right wall hangs a great curtain of ice, merged sheets with tips of unlike
length, some broken off. Under it a ledge with a steel rail is cut into the rock beneath a low overhang; it runs from near us back into the gorge, behind a rib of rock, and on along the far wall where
the gorge bends. The river comes out from under the far ledge and widens toward us, green, with white water, stones under snow and shelves of ice.

The people. Three far in, the guide with the yellow cap first; near us a mother with a torch and her child by the hand, one in a red cap and one in a green cap. Bright modern jackets, well apart.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The line walks on into the gorge. Each torch lights the rock round it and the ice over it, blue going by lilac to gold, so the glow
travels up the gorge with the walkers. The one in the red cap has stopped to look up at the ice, sees the gap, hurries after the others and is gone behind the rib; later the one in the green cap looks back to say
something. Three drops fall off the ice and one small slip of snow slides off the near wall into the water.

How the loop closes. Nobody walks backwards and nobody jumps: who goes behind the rib does not come out of it again. The walkers who come in at the right later in the loop are the next of a longer
line, drawn the same as the ones who left, and they reach the places of frame 0 as the loop ends. The three on the far ledge do the same in a line of their own, 18 columns long. The river slides by
whole periods of its noise; drops, snow and rings are gone before the end.

The face. Plain dusk sky holds the clock and date and nothing changes at columns 10-54 above row 28: torchlight fades out over rows 28-32 there and reaches up the ice only at the right edge.

The place, from written sources: about 700 m long, a little over 80 m deep, hard limestone, a narrow path cut along the rock and through short tunnels, frozen falls and great icicles in winter, guided torch walks.
The view, the light and the people are invented, and so is the bend.

Scale. The near ledge: a grown-up is 9 rows tall at the rib and 16 at the right edge (5 to 9 px a metre); the ice curtain, up to 26 rows, hangs in the wall above the ledge about 5 m by the scale
at the rib: the low end of the 5 to 15 m the brief gives, and three times a grown-up. Far walkers 5 rows, drawn about half as tall again as they would be, so that they read. The rail is drawn a third as high as a grown-up, lower than a true one, so that it does not cut the figures.

Helpers: `facets` (leaning limestone slabs), `curtain` (hanging ice), `drift`, `shine` and `three` (torchlight that turns each material along three ramps), `water`, `grown` (a walker at four sizes)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'partnach-torches'
FRAMES, SPEED = 48, 200
META = {"title": "Torches in the Gorge", "category": "nature",
        "description": "Blue dusk in the Partnach Gorge: a small party follows a ledge along the rock with torches, and the ice above them turns gold as they go by; the river runs green below. "
                       "#germany #winter #pixelart"}
TEXT = ('#FFF6EA', '#FFD482')          # the series' light pair

pk.register_ramps({
    # from the opener of the series, rhine_castle.py
    'de_blue': pk.make_ramp(['#0A1230', '#142250', '#243C72', '#3F6190', '#7C9CB4', '#C8D8D6']),
    'de_snow': pk.make_ramp(['#33487A', '#5E7CAE', '#92AACE', '#C2CCDE', '#EEDFD8', '#FFF4E6']),
    'de_gorge': pk.make_ramp(['#0C2A3A', '#144C5A', '#2A7A7C', '#5AA89E', '#A0D2C4', '#E4F4E8']),
    'de_foam': pk.make_ramp(['#3C546A', '#6C8898', '#A0B6BA', '#CEDAD4', '#EEECDE', '#FFFAEC']),
    'de_ice': pk.make_ramp(['#1E4468', '#3A729A', '#6AA2C0', '#A2C8D8', '#D4E6E8', '#F8FAF2']),
    'de_cliff': pk.make_ramp(['#24304A', '#465470', '#707C90', '#9CA0A2', '#CCC4B0', '#F2E6CA']),
    'de_bark': pk.make_ramp(['#1A1626', '#362E3A', '#5A4A48', '#84705C', '#B4997A', '#E8D2AC']),
    'de_spruce': pk.make_ramp(['#0A1A2A', '#142E3E', '#24484C', '#426654', '#789068', '#C0C498']),
    'de_timber': pk.make_ramp(['#1A1420', '#38282E', '#5E4238', '#8C664A', '#BE946A', '#EECC9C']),
    'de_steel': pk.make_ramp(['#182234', '#364458', '#5E6E80', '#8E9CA6', '#C0C6C4', '#F0ECDC']),
    'de_torch': pk.make_ramp(['#3A1626', '#86282A', '#D4502A', '#FA9234', '#FFCF62', '#FFF6C8']),
    'de_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'de_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'de_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'de_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'de_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'de_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'de_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'de_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    # torchlight on limestone: the half-way ramp (plum) and the full one (umber to honey)
    'pt_rock_rose': pk.make_ramp(['#24244A', '#46395F', '#745268', '#A47A78', '#D0A890', '#F4DCB8']),
    'pt_rock_gold': pk.make_ramp(['#2C1A34', '#5E3038', '#985038', '#CC8444', '#F0BC6C', '#FFE8B0']),
    # torchlight in ice and on snow: lilac half-way, honey at the full
    'pt_ice_rose': pk.make_ramp(['#2E3A6C', '#60639A', '#957FAE', '#CBA0AC', '#EFCDB8', '#FFF2DC']),
    'pt_ice_gold': pk.make_ramp(['#4A2C58', '#94505A', '#D4824C', '#F6B250', '#FFDC8E', '#FFF7D6']),
})
FINE = ('de_blue', 'de_snow', 'de_gorge', 'de_foam')   # quarter steps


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


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# drop: how many rows lower the ledge and all under it lie; right, left, far: the edge of each mass against the sky, as (row, column) or (column, row) points
PLAN = {
    True: dict(drop=0, sky=[(0, 4.2), (8, 5.6), (16, 7.6), (24, 8.6)],
               left=[(-1, 17), (4, 19), (8, 17), (14, 14), (20, 14.5), (26, 11), (32, 12), (38, 9.5), (44, 10), (50, 6), (57, 2), (63, -2)],
               right=[(-2, 33), (4, 30), (9, 31), (15, 28), (22, 26), (28, 27), (34, 25), (42, 24), (50, 24), (56, 27), (60, 33), (64, 39)],
               far=[(8, 17), (13, 19), (17, 22), (21, 20), (26, 23), (32, 21)]),
    False: dict(drop=2, sky=[(0, 3.4), (10, 4.0), (25, 5.1), (30, 6.6), (36, 8.0)],
                left=[(-1, 9), (5, 11), (10, 9.5), (16, 10.5), (22, 8), (28, 11), (34, 12), (40, 9.5), (46, 10), (52, 6), (59, 2), (65, -2)],
                right=[(-2, 55), (4, 52), (10, 53), (16, 50), (21, 50), (25, 45), (28, 37), (30, 29), (33, 26), (38, 25), (44, 24), (52, 25), (58, 29), (62, 34), (66, 39)],
                far=[(8, 30), (13, 32), (17, 34), (21, 32), (26, 33), (32, 32)]),
}
RIB = 30 + np.round(2.2 * np.sin((np.arange(64) - 24) / 7.0) + 1.6 * (np.abs(np.arange(64) - 44) / 14.0))[:, None]      # by row: the ledge runs behind a rib of rock left of this column


def tall(x):
    """How tall a grown-up on the near ledge is, in rows, by column: the ledge runs back into the gorge to the left."""
    return 9.0 + (np.asarray(x, float) - 28) * 8.0 / 36


def floor_row(x, drop):
    """The row a walker's feet stand on at column x of the near ledge."""
    return 43.0 + drop + (np.asarray(x, float) - 28) * 14.0 / 36


# ---- rock, snow and ice: each keeps what it is made of, so that torchlight can turn it

def far_floor(x, q):
    """The row the far walkers' feet stand on: the ledge climbs away from us to the left."""
    return np.round(38.4 + q + (np.asarray(x, float) - 16) * 0.22)


def facets(T, on, step, seed, wide=5.0, high=15.0, tilt=0.35, rough=1.0):
    """A limestone face: tall leaning slabs of unlike width, each in its own tone, worn smooth by water, a pale edge toward the sky and here and there a dark joint."""
    def cell(x, y):
        u = (x + tilt * y + 3.0 * (vn(y, 0 * y, 9.0, seed + 5) - 0.5)) / wide
        u = u + 0.35 * np.sin(u * 2.1 + seed)
        a = np.floor(u)
        v = (y + 0.35 * x) / high + 5.0 * _hash(a, 0 * a, seed)
        return a * 57 + np.floor(v) * 131, u - a
    me, part = cell(XX, YY)
    up = cell(XX, YY - 1.0)[0]
    lt = cell(XX - 1.0, YY)[0]
    tone = _hash(me, 0 * me, seed + 2) - 0.5
    joint = (me != lt) & (_hash(me, 0 * me, seed + 3) > 0.45)
    s = step + rough * (2.3 * tone + 0.9 * (vn(XX / 3.2, YY / 9.0, 1.0, seed + 6) - 0.5) + 1.0 * ((me != up) & (me == lt)) - 1.0 * joint)
    s = np.round(s / 0.75) * 0.75
    around = np.stack([np.roll(s, d, (0, 1)) for d in ((0, 1), (0, -1), (1, 0), (-1, 0))])
    s = np.where((np.abs(around - s) > 0.1).sum(0) >= 3, np.median(around, 0), s)      # no lone pixels
    T.put(on, 'de_cliff', np.clip(np.round((s - 0.65) * 4) / 4, 0.2, 9))


def drift(T, pts, thick=2, step=6.4, on=None):
    """Snow lying on a ledge along (column, row) points: a rounded pillow, pale on top, blue under."""
    x0, x1 = pts[0][0], pts[-1][0]
    n = x1 - x0
    for x in range(x0, x1 + 1):
        t = np.sin(np.pi * (x - x0 + 0.7) / (n + 1.4)) ** 0.6 * thick * (0.75 + 0.5 * float(_hash(x // 2, pts[0][1], 3)))
        r = int(round(float(curve(pts, x))))
        for j in range(max(1, int(round(t)))):
            if on is None or (0 <= r - j < N and 0 <= x < N and on[r - j, x]):
                T.dot(x, r - j, 'de_snow', step - (1.3 if j == 0 and t > 1.4 else 0))


def curtain(T, tongues, lip, step=5.4, keep=None):
    """Ice hanging from the row lip(x): tongues (column, half width at the root, length, broken) that run together at the root; each has a pale spine and blue sides, a broken one a flat end."""
    best, tone = np.zeros((N, N)), np.zeros((N, N))
    for i, (cx, w, long, broken) in enumerate(tongues):
        d = (YY - lip(XX)) / long
        lean = cx + 0.7 * np.sin(i * 2.1 + d * 2.4)
        half = w * (1 - 0.72 * d if broken else (1 - np.clip(d, 0, 1)) ** 0.62) + 0.28
        q = (XX - lean) / np.maximum(half, 0.3)
        m = (d >= 0) & (d <= 1) & (np.abs(q) <= 1)
        s = step + 1.7 - 2.6 * np.abs(q + 0.25) - 1.3 * d + 0.5 * np.sin(YY / 2.3 + i * 1.7) + 0.5 * (_hash(i, 1, 9) - 0.5)
        f = np.where(m, 1 + (i % 3) * 0.1 - 0.3 * np.abs(q), 0)
        new = f > best
        best, tone = np.where(new, f, best), np.where(new, s, tone)
    on = best > 0
    if keep is not None:
        on &= keep
    T.put(on, 'de_ice', whole(np.clip(tone, 1.6, 8.4), 2))
    return on


def spruces(T, spots):
    """Small snowed spruces on the gorge's rim, against the sky."""
    for x, foot, h in spots:
        for j in range(h):
            w = int((j + 1) * 0.42 + (j % 2) * 0.7)
            for i in range(-w, w + 1):
                T.dot(x + i, foot - h + 1 + j, 'de_spruce', 1.6)
            if j % 2 and w:
                T.dot(x - w, foot - h + 1 + j, 'de_snow', 5.4)
        T.dot(x, foot - h, 'de_spruce', 2.2)


_STILL = {}


def still(art):
    """Everything that keeps its place: Tones, and the masks the light and the water need."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    q = P['drop']
    T = Tones()
    T.put(YY < N, 'de_blue', whole(sky_steps(P['sky'], YY), 4))
    lx, rx = np.round(curve(P['left'], YY)), np.round(curve(P['right'], YY))
    left, right = XX <= lx, XX >= rx
    # the far wall, where the gorge bends away to the left, and the banks under it
    top = np.round(curve(P['far'], XX))
    far = (YY >= top) & (YY < 41 + q)
    facets(T, far, 2.5, 21, 5.0, 8.0, 0.3, 0.7)
    facets(T, (YY >= 41 + q), 1.5, 23, 4.0, 5.0, -0.5, 1.0)
    # the far ledge: a shallow cut that climbs away from us, snow along its floor
    fl = far_floor(XX, q)
    T.put((YY > fl - 7) & (YY <= fl), 'de_cliff', whole(2.0 + 0.6 * (vn(XX, YY, 3.0, 25) - 0.5), 2))
    T.put(YY == fl + 1, 'de_snow', 4.6)
    T.put((YY == fl + 2) & (vn(XX, 0 * XX, 2.0, 27) > 0.35), 'de_cliff', 1.2)
    lipf = lambda x: np.interp(x, [8, 14, 18, 25], [(24, 22, 25, 23)[i] + (6 + q if not art else 0) for i in range(4)])
    curtain(T, [(12, 1.4, 7, 0), (18, 1.6, 7, 0), (20.5, 1.2, 4, 1), (23.5, 1.4, 8, 0)] if art else [(13, 1.2, 3, 0), (18.5, 1.6, 4, 0), (23.5, 1.3, 4, 0)], lipf, 4.0, YY < fl - 4)
    curtain(T, [(12, 1.0, 5, 0), (14, 1.2, 3, 1), (21.5, 1.4, 6, 0)], lambda x: far_floor(x, q) + 2, 3.8)
    if art:
        spruces(T, [(17, 20, 7), (23, 21, 5)])
    # the right wall over the ledge
    facets(T, right, 1.3, 5 if art else 8, 6.0, 15.0, 0.35, 0.9)
    foot = floor_row(XX, q)
    h = tall(XX)
    lip = np.round(foot - 1.5 * h - 1.5 + 1.2 * (vn(XX, 0 * XX, 4.0, 31) - 0.5))         # the edge of the low overhang
    back, edge = np.round(foot - 0.22 * h), np.round(foot + 0.36 * h)
    cut = (XX >= RIB) & (YY > lip) & (YY < back)
    facets(T, cut, 1.7, 33, 5.0, 9.0, -0.3, 0.8)
    T.lift(cut & (YY - lip < 2.5), -0.9)
    path = (XX >= RIB) & (YY >= back) & (YY <= edge)
    T.put(path, 'de_snow', whole(1.5 + 1.0 * (vn(XX / 3.0, YY, 1.0, 35) - 0.5), 4))
    T.put(path & (YY == edge), 'de_snow', 3.4)
    under = right & (YY > edge) & (XX >= RIB)
    facets(T, under, 1.2, 11, 5.0, 8.0, -0.3, 0.8)
    T.put(under & (YY == edge + 1), 'de_cliff', 1.0)
    # ice under the ledge's edge
    curtain(T, [(32.5, 1.3, 5, 0), (35, 1.8, 10, 0), (38, 1.6, 6, 1), (46, 1.5, 7, 0), (48.5, 1.3, 4, 0)], lambda x: floor_row(x, q) + 0.36 * tall(x) + 1, 4.0, under)
    if art:
        roof = lambda x: np.interp(x, [30, 36, 44, 52, 64], [11, 7, 4, 6, 2])
        big = [(32, 1.6, 9, 0), (35, 2.4, 20, 0), (38.5, 1.8, 13, 1), (42, 2.8, 26, 0), (46, 2.2, 17, 0), (49.5, 2.4, 23, 0), (53, 1.8, 11, 1), (56.5, 2.9, 25, 0), (60.5, 2.0, 16, 0), (63.5, 2.4, 27, 0)]
        shelf = [(30, 11), (36, 7), (44, 4), (52, 6), (66, 2)]
    else:
        roof = lambda x: np.interp(x, [30, 37, 45, 50, 53, 56, 64], [32, 29, 26.5, 20, 12, 6, 4])
        big = [(33, 1.4, 3.5, 0), (36, 1.8, 6, 0), (39.5, 1.3, 4, 1), (43, 2.2, 8, 0), (47, 1.8, 6, 0), (50.5, 1.8, 13, 0), (54, 1.6, 15, 1), (57, 2.2, 27, 0), (60.5, 1.6, 18, 0), (63.5, 2.2, 29, 0)]
        shelf = [(29, 32), (37, 29), (45, 26), (50, 20)]
    ice = curtain(T, big, roof, 3.25, right & (YY < back))
    drift(T, shelf, 3, 4.4, right)
    # the rib the ledge goes behind, standing out from the wall
    rib = right & (XX < RIB) & (YY > (18 if art else 33))
    facets(T, rib, 1.5, 17, 4.0, 12.0, 0.25, 0.9)
    T.put(rib & (XX == rx) & (vn(YY, 0 * YY, 3.0, 19) > 0.35), 'de_cliff', 3.2)
    for pts in ([(26, 28), (30, 28)], [(24, 40), (28, 40)], [(26, 52), (31, 53)]) if art else ([(25, 42), (29, 42)], [(26, 54), (31, 55)]):
        drift(T, pts, 2, 5.2, rib)
    # the near wall on the left, in deep shade
    facets(T, left, 1.0, 3, 6.0, 14.0, -0.35, 0.8)
    T.put(left & (XX == lx) & (vn(YY, 0 * YY, 4.0, 13) > 0.3), 'de_cliff', 2.2)
    if art:
        curtain(T, [(9, 1.6, 9, 0), (12, 2.0, 13, 0), (15.5, 1.7, 7, 1)], lambda x: 0 * x + 8, 3.2, left)
        curtain(T, [(1, 1.6, 12, 0), (4, 1.6, 7, 0)], lambda x: 0 * x + 25, 3.4, left)
        for pts in ([(7, 9), (12, 7), (17, 8)], [(0, 24), (3, 26), (6, 25)], [(8, 32), (12, 32)], [(1, 46), (4, 45), (8, 45)]):
            drift(T, pts, 2, 5.0, left)
    else:
        curtain(T, [(1, 1.6, 11, 0), (4, 1.8, 16, 0), (7, 1.5, 8, 1)], lambda x: 0 * x + 10, 3.2, left)
        for pts in ([(0, 10), (4, 9), (9, 10)], [(3, 31), (8, 30), (11, 31)], [(1, 48), (4, 47), (8, 47)]):
            drift(T, pts, 2, 5.0, left)
    return _STILL.setdefault(art, (T, dict(left=left, right=right, far=far, ice=ice, path=path, edge=edge, rib=rib, lx=lx, rx=rx)))


# ---- the walkers

LEGS = {15: (['..qq.p..', '..q..p..', '.bb.bb..'], ['..qpp...', '..qpp...', '..bbb...']), 13: (['..q.p..', '.bb.bb.'], ['..qp...', '..bbb..']),
        11: (['.q.p..', '.b.bb.'], ['.qpp..', '.bbb..']), 9: (['.q.p.', '.b.b.'], ['..p..', '..bb.'])}
GROWN = {15: ['..cccc..', '.cccccc.', '.kkkkkk.', '.Seskkk.', '.Sssrhh.', '..Sssh..', '..gggg..', '..Jjjj..', 'JJJjjji.', '..Jjjii.', '..Jjji..', '..qppp..'],
         13: ['..cccc.', '.ccccc.', '.kkkkk.', '.Seskk.', '.Sssrh.', '..Ssh..', '..gggg.', '..Jjjj.', 'JJJjji.', '..Jjii.', '..qpp..'],
         11: ['.cccc.', '.kkkk.', '.Sesk.', '.Sssh.', '.gggg.', '.Jjjj.', 'JJjji.', '.Jjii.', '.qpp..'],
         9: ['.ccc.', '.kkk.', '.Ssh.', '.Ssh.', '.Jjj.', '.Jji.', '.qp..']}
CHILD = {10: (['.cccc.', 'cccccc', 'Sesscc', 'Sssrh.', '.gggg.', 'Jjjjj.', 'Jjjji.', '.qqp..'], ['.q.p..', '.b.bb.'], ['.qpp..', '.bbb..']),
         8: (['.ccc.', 'ccccc', 'Sescc', '.Sss.', '.Jjj.', '.Jji.'], ['.q.p.', '.b.b.'], ['.qp..', '.bb..']),
         6: (['.ccc', '.Ssh', '.Jjj', '.Jji'], ['.qp.', '.b.b'], ['.qp.', '.bb.'])}
UP = ['...ccc.', '.Skcccc', '.SSkccc', 'SSeskcc', '.SSSsrh', '..Ssshh', '..gggg.', '..Jjjj.', 'JJJjji.', '..Jjii.', '..qpp..']      # looking up at the ice, 13 rows with the legs


def look(skin, hair, cap, cuff, coat, legs=('de_denim', 3.4), scarf=None):
    """What a walker wears, as a sprite's legend. skin, hair: steps; the rest (ramp, step). The front of face and coat is lit by the torch held before them."""
    n, s = coat
    return dict(c=cap, k=cuff, S=('de_skin', skin + 1.4), s=('de_skin', skin), h=('de_hair', hair), r=('de_skin', skin - 0.6), e=('de_hair', 0.0), g=scarf or cuff, J=(n, s + 1.6), j=(n, s), i=(n, s - 1.8),
                q=(legs[0], legs[1] + 1.4), p=legs, b=('de_bark', 2.0))


# near walkers: MOTHER (deep brown skin, curly black hair and no cap) with her CHILD by the hand, LAST who stops, AHEAD who goes before
MOTHER = look(3.0, 1.0, ('de_hair', 1.2), ('de_hair', 1.8), ('de_cloth_yellow', 5.4), scarf=('de_cloth_plum', 5.6))
KID = look(3.8, 0.8, ('de_cloth_teal', 6.0), ('de_cloth_teal', 7.6), ('de_cloth_red', 5.4))
LAST = look(8.0, 4.6, ('de_cloth_red', 5.0), ('de_cloth_yellow', 7.8), ('de_cloth_teal', 5.4), legs=('de_hair', 3.2))
AHEAD = look(6.0, 1.8, ('de_cloth_green', 3.8), ('de_cloth_green', 7.2), ('de_cloth_plum', 6.0))
# (pose, column) points; a loop is 32 poses and each walker who leaves behind the rib is followed in from the right by the same one of the next party
TRACK = {'mother': [(0, 49), (6, 43), (12, 35), (18, 27), (20, 24), (21, 82), (32, 49)],
         'last': [(0, 37), (1, 37), (4, 32), (7, 26), (8, 24), (9, 78), (18, 56), (26, 37), (32, 37)],
         'ahead': [(0, 24), (1, 80), (8, 62), (16, 45), (23, 33), (27, 26), (28, 24), (32, 24)]}
STOP = [p for p in range(32) if p < 2 or p >= 26]
TALK = range(16, 21)                   # the one ahead looks back and says something to the one who follows
FLAMES = {5: (['..o', '.yo', 'oyy', 'oWy', 'yWo'], ['.o.', '.yo', 'oyo', 'yWy', 'oWy'], ['o..', 'oy.', 'yyo', 'yWo', 'oWy']),
          4: (['.o', 'oy', 'yW', 'oy'], ['o.', 'yo', 'yW', 'oy']), 2: (['o', 'y'],)}
FIRE = dict(o=('de_torch', 5.8), y=('de_torch', 8.0), W=('de_torch', 9.8), t=('de_timber', 5.0), m=('de_timber', 3.0))


def where(who, p):
    pts = TRACK[who]
    return int(round(float(np.interp(p, [a for a, _ in pts], [b for _, b in pts]))))


def near_party(p):
    """The walkers on the near ledge at pose p, farthest first: (who, column of the body's left edge, stopped)."""
    out = [(w, where(w, p), w == 'last' and p in STOP) for w in TRACK]
    return sorted((o for o in out if 24 < o[1] < 72), key=lambda o: o[1])


# the front of the line, far in: the guide, then two more; the three keep their gaps and move on by one whole line a loop
FAR = [(1.5, ('de_cloth_red', 5.6), 4.4, ('de_cloth_yellow', 7.0)), (6.5, ('de_cloth_teal', 6.0), 7.6, ('de_hair', 3.6)), (12.0, ('de_cloth_yellow', 6.0), 3.0, ('de_cloth_plum', 5.6))]
LINE = 18.0


def far_party(p):
    out = []
    for u, coat, skin, cap in FAR:
        x = 9.0 + (u - LINE * p / BEATS) % LINE
        out.append((int(np.floor(x)), coat, skin, cap))
    return out


def torch_at(who, x, h, foot):
    """Where a near walker's flame stands: the column and row of its foot, before the face."""
    return x - (4 if h >= 13 else 3), foot - h + (4 if h >= 13 else 3)


def size(x):
    return int(min((9, 11, 13, 15), key=lambda s: abs(s - float(tall(x + 3)))))


def flames(art, p):
    """Every torch at pose p: (column, row, the bearer's height), in the light's own fractions."""
    q = PLAN[art]['drop']
    out = []
    for who, x, _ in near_party(p):
        h, foot = size(x), int(round(float(floor_row(x + 3, q))))
        fx, fy = torch_at(who, x, h, foot)
        out.append((fx + 0.0, fy - 1.5, float(tall(x + 3))))
    for x, *_ in far_party(p):
        out.append((x - 1.0, float(far_floor(x, q)) - 3.5, 5.0))
    return out


def shine(art, p):
    """Torchlight at every pixel, 0..1: near things round each flame, and far up into the ice above it. Two fields: (rock and snow, ice)."""
    a, b = np.zeros((N, N)), np.zeros((N, N))
    for x, y, h in flames(art, p):
        side = (XX >= RIB - 1) if h > 6 else (XX < RIB - 1)                      # the rib stands between the two parts of the ledge
        dim_ = float(ease((x - 25) / 6.0)) * float(ease((74 - x) / 10.0)) if h > 6 else float(ease((x - 5) / 4.0) * ease((26 - x) / 4.0))
        d = np.hypot((XX - x) / (1.25 * h), (YY - y - 0.2 * h) / (1.15 * h))
        a = a + dim_ * np.exp(-1.5 * d ** 2) * side * (0.85 if h > 6 else 0.55)
        up = np.where(YY < y, 1.75 * h, 0.8 * h)
        d = np.hypot((XX - x) / (0.62 * h), (YY - y) / up)
        b = b + dim_ * 1.1 * np.exp(-0.85 * d ** 2) * side
    out = []
    for w in (a, b):
        w = np.clip(w, 0, 1)
        if not art:                                                      # nothing changes behind the clock: the light dies away before row 28
            hush = np.clip((YY - 27) / 5.0, 0, 1)
            w = w * np.where((XX >= 10) & (XX <= 54), hush, np.maximum(hush, np.clip((XX - 54) / 4.0, 0, 1)))
        out.append(np.round(w * 12) / 12)
    return out


def three(cold, mid, hot, step, w):
    """A material by torchlight w: its own ramp, the half-way one, the full one."""
    c, m, h = colours(cold, step), colours(mid, step), colours(hot, step)
    w = w[..., None]
    return np.where(w < 0.5, c + (m - c) * 2 * w, m + (h - m) * (2 * w - 1))


def lit(art, p):
    """The still picture by the light of the torches at pose p."""
    T, K = still(art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    a, b = shine(art, p)
    for name, w, mid, hot, up in (('de_cliff', a, 'pt_rock_rose', 'pt_rock_gold', 2.7), ('de_snow', a, 'pt_ice_rose', 'pt_ice_gold', 1.6), ('de_ice', b, 'pt_ice_rose', 'pt_ice_gold', 1.7)):
        on = T.isa(name) & (w > 0)
        im[on] = three(name, mid, hot, np.clip(whole(T.step + up * w, 2), 0, 10), w)[on]
    return im


# ---- the river

def banks(q):
    """The river's edges by row: (left, right)."""
    y = YY - q
    e = 2.2 * (vn(YY, 0 * YY, 2.2, 51) - 0.5)
    g = 2.2 * (vn(YY, 0 * YY, 2.6, 53) - 0.5)
    return np.interp(y, [47, 49, 52, 55, 58, 61, 64], [17, 13, 10.5, 9, 4.5, 2, -4]) + e, np.interp(y, [47, 49, 52, 55, 58, 61, 64], [22, 22.5, 21.5, 23, 28, 34, 37]) + g


def water(art, p, im):
    """The Partnach far below: ice-green, running toward us in slow tongues, white where it breaks over stones, with shelves of ice along both banks and the far torches broken in it."""
    q = PLAN[art]['drop']
    l, r = banks(q)
    on = (YY >= 47 + q) & (XX > l) & (XX < r)
    u = (XX - l) / np.maximum(r - l, 1)
    d = np.clip((YY - 47 - q) / 16.0, 0, 1.2)
    v = 7.0 * np.log1p(1.6 * d)                                          # cells of water, longer toward us
    bend = u * 5 + 0.8 * np.sin(v * 0.8)
    n = pvn(v * 1.0 - 8.0 * p / BEATS, bend, 8, 41)
    m = pvn(v * 1.9 - 8.0 * p / BEATS + 3, bend * 1.5, 8, 43)
    step = 3.3 + 0.7 * d + (1.2 + 1.8 * d) * (n - 0.5) + 1.3 * d * (m - 0.5) - 1.6 * np.exp(-((u - 0.05) / 0.16) ** 2)
    out = colours('de_gorge', np.clip(whole(step, 2), 0, 10))
    # white water: a broken rapid at one place, and tongues down the middle of the stream
    fall = np.exp(-((v - 3.0 - 0.7 * np.sin(u * 5)) / 0.55) ** 2)
    w = ease((0.62 * n + 0.38 * m + 0.42 * fall - 0.63) / 0.18) * ease((d - 0.12) / 0.2)
    w = np.round(w * 5)[..., None] / 5
    out = out * (1 - 0.85 * w) + colours('de_foam', whole(4.6 + 1.4 * d, 2)) * 0.85 * w
    # the far torches in it: a soft column of light under each flame, dying away toward us
    glow = np.zeros((N, N))
    for x, y, h in flames(art, p):
        if h > 6:
            continue
        g = float(ease((x - 6) / 4.0) * ease((25 - x) / 4.0))
        j = YY - 47 - q
        slide = x + 0.5 + 0.8 * np.sin(j * 1.3 + 2 * np.pi * p / 16.0)
        c = np.exp(-((XX - slide) / 1.1) ** 2) * np.clip(1.1 - j / 8.0, 0, 1) * g * (j >= 0) * (0.75 + 0.25 * (j % 2 == 0))
        glow = np.maximum(glow, np.round(c * 6) / 6)
    k = glow[..., None]
    rose, gold = colours('pt_ice_rose', whole(3.4 + 0 * step, 2)), colours('pt_ice_gold', whole(4.8 + 0 * step, 2))
    out = np.where(k < 0.5, out + (rose - out) * 2 * k, rose + (gold - rose) * (2 * k - 1))      # by way of lilac: gold laid on green is khaki
    im[on] = out[on]
    # broken shelves of ice along the banks, and stones with caps of snow
    e = vn(YY, 0 * YY, 1.6, 47)
    for a, k in ((on & (XX < l + 1.0 + 2.6 * (e - 0.4)), e), (on & (XX > r - 1.0 - 3.0 * (0.6 - e)), 1 - e)):
        im[a & (k > 0.4)] = colours('de_ice', whole(3.0 + 2.8 * d, 2))[a & (k > 0.4)]
    T = Tones()
    for rows, x, y in ((['.ww', 'wcc', '.cf'], 17, 53), (['..www.', '.wwwwc', 'wwcccc', '.cccff'], 9, 60), (['.www', 'wwcc', 'ccff'], 25, 62)):
        T.sprite(rows, x, y + q, dict(w=('de_snow', 5.4), c=('de_cliff', 1.6), f=('de_foam', 5.0)))
    T.lay(im)


# ---- people

def grown(T, who, x, p, stopped, q):
    ink = {'mother': MOTHER, 'last': LAST, 'ahead': AHEAD}[who]
    h, foot = size(x), int(round(float(floor_row(x + 3, q))))
    legs = LEGS[h][0 if stopped else (p // 2 + len(who)) % 2]
    rows = (UP if stopped else GROWN[h]) + legs
    if who == 'mother':                                                  # her own hair, no cap: a forehead under it
        rows = [r.replace('kkk', 'Ssk', 1) if 'kkkk' in r else r for r in rows]
    if who == 'ahead' and p in TALK:
        n = 6 if h >= 13 else 4
        rows = [r[::-1] for r in rows[:n]] + rows[n:]
    T.sprite(rows, x, foot, ink)
    fx, fy = torch_at(who, x, h, foot)
    # the arm goes out to the shaft, and the flame stands on it
    hand = foot - h + (9 if h >= 13 else 7)
    T.dot(x - 1, hand, *ink['J'])
    T.dot(x - 2, hand - 1, *ink['S'])
    for j in range(fy, hand + 1):
        T.dot(x - (3 if h >= 13 else 2), j, 'de_timber', 5.0)
    f = FLAMES[5 if h >= 13 else 4]
    form = f[(p // 3 + len(who)) % len(f)]
    T.sprite(form, fx, fy - 1, FIRE)
    if who == 'mother':
        ch = min(CHILD, key=lambda s: abs(s - 0.66 * h))
        top, a, b = CHILD[ch]
        cx = x + h - 6
        cf = int(round(float(floor_row(cx + 2, q))))
        T.dot(x + (7 if h >= 13 else 5), foot - h // 2 + 2, *ink['i'])
        T.dot(x + (8 if h >= 13 else 6), foot - h // 2 + 3, *KID['s'])
        T.sprite(top + ((a, b)[(p // 2 + 1) % 2]), cx, cf, KID)


def far_people(T, art, p):
    q = PLAN[art]['drop']
    for i, (x, coat, skin, cap) in enumerate(far_party(p)):
        foot = int(far_floor(x, q))
        T.sprite(['c.', 's.', 'jj', 'jj', 'p.' if (p // 3 + i) % 2 else '.p'], x, foot, dict(c=cap, s=('de_skin', skin + 0.8), j=coat, p=('de_denim', 2.6)))
        T.dot(x - 1, foot - 2, 'de_timber', 5.0)
        T.dot(x - 1, foot - 3, 'de_torch', 9.0)
        T.dot(x - 1, foot - 4, 'de_torch', 6.6)


def rail(T, art):
    """One thin steel rail along the ledge's edge; its posts end at it."""
    q = PLAN[art]['drop']
    xs = np.arange(30, N)
    row = lambda x: int(round(float(floor_row(x, q) + 0.36 * tall(x)))) - int(round(0.34 * float(tall(x))))
    for x in xs:
        T.dot(x, row(x), 'de_steel', 4.0)
    for x in (33, 38, 44, 51, 60):
        for y in range(row(x) + 1, int(round(float(floor_row(x, q) + 0.36 * tall(x)))) + 1):
            T.dot(x, y, 'de_steel', 2.6)


# ---- small things that fall

DROPS = ((12, 45, 54, 3), (21, 46, 51, 12), (7, 41, 58, 25))             # column, row it leaves, row it meets the water, pose it leaves


SLIP = (17, 8, 33, 57)                                                   # a small slip of snow: pose, column, the rows it leaves and lands on


def falling(im, art, p):
    """A few drops off the ice, and one small slip of snow off the near wall; each breaks the water and is gone."""
    q = PLAN[art]['drop']
    snow = lambda x, y, s, g=1.0: im.__setitem__((y, x), im[y, x] * (1 - g) + colours('de_snow', np.array(s)) * g)
    start, sx, a, b = SLIP
    t = p - start
    if 0 <= t < 5:
        y = int(round(a + (b - a) * ((t + 0.4) / 5.0) ** 1.8)) + q
        for i, j, s in ((0, 0, 6.4), (1, 0, 6.0), (2, 0, 5.4), (0, 1, 5.2), (1, 1, 4.8), (1, -2 - t // 2, 5.4), (0, -3 - t // 2, 4.8)):
            snow(sx + i, y + j, s)
    elif 5 <= t < 9:
        g = (0.95, 0.75, 0.5, 0.25)[t - 5]
        r = t - 4
        for i in range(-r, r + 2):
            if t == 5 or abs(i) >= r - 1 or i > r - 1:
                snow(sx + i, b + q, 7.0, g)
        if t < 7:
            for i, j in ((-1, -2), (1, -3), (2, -1)):
                snow(sx + i, b + q + j + (t - 5), 6.4, g)
    for x, a, b, start in DROPS:
        t = p - start
        if 0 <= t < 4:
            y = a + (b - a) * ((t + 0.6) / 4.0) ** 2
            for j in range(2):
                r = int(round(y)) - j + q
                im[r, x] = colours('de_ice', np.array(8.0 - 1.5 * j))
        elif 4 <= t < 8:
            g = (0.8, 0.6, 0.4, 0.2)[t - 4]
            w = 1 + (t - 4) // 2
            for i in (-w, w) if t > 4 else (0,):
                if 0 <= x + i < N:
                    im[b + q, x + i] = im[b + q, x + i] * (1 - g) + colours('de_foam', np.array(8.0)) * g


def scene(art, p):
    T, K = still(art)
    q = PLAN[art]['drop']
    im = lit(art, p)
    base = im.copy()
    water(art, p, im)
    im[K['rib']] = base[K['rib']]                                       # the foot of the rib stands before the river
    F = Tones()
    far_people(F, art, p)
    F.step[K['left'] | (XX >= K['rx'])] = -1
    F.name[F.step < 0] = -1
    F.lay(im)
    G = Tones()
    for who, x, stopped in near_party(p):
        grown(G, who, x, p, stopped, q)
    rail(G, art)
    G.name[XX < RIB] = -1
    G.lay(im)
    falling(im, art, p)
    return im


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'gorge')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('de_blue', i / 10))) for t in TEXT for i in range(0, 58)) >= 4.55
    skies = {'gorge dusk': [(y, pk.shade('de_blue', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
