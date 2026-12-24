"""bari-orecchiette: a grandchild's first little ear is far too big, and gets the place of honour in the tray; Italy, for 24 May 2028, on a 64x64 LED panel.

The picture. A lane of white stone in the old town of Bari on a warm late morning in May. The sun is on the top of the wall and comes through an arch at the end of the lane, where bougainvillea hangs over the edge; the near wall lies in soft shade, round a dark green door. Two women work at a long wooden table that slants into the picture. The neighbour, about fifty, cuts a rope of dough with a short knife; the grandmother, about seventy, presses each piece with her thumb, drags it and turns it over. Trays with a blue cloth stand in the open, full of little cream domes with a dimple. A child stands at the end of the table. Under it a white and ginger cat stands on an old cushion.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The child holds up its first ear: huge and lopsided. The grandmother takes it, holds it before her eyes and studies it gravely, first straight, then from above. Then she lays it in the one free place in the middle of the tray, the place of honour, and only now she smiles, and the child beams. The cat has looked up all the while.

How the loop closes. The child wants to do it again and holds out a hand. The grandmother gives the ear back, the child squashes it to a ball and presses it anew, tongue out, while the women work on and the cat kneads its cushion in time with the thumbs. It grows into the same huge ear, and is held up once more. The dough is the same dough, the place in the tray stays free for it, and nothing vanishes or has to grow back. The small ears that the grandmother shows are pressed and turned at the edge of the table; the rows in the tray do not grow, which the loop leaves out.

Facts and sources, for shape and habit only. Women roll pasta by hand outside their doors by the Arco Basso in Bari Vecchia, on wooden boards, with a knife and ropes of dough, and let it dry in neat rows on wooden trays or screens in the sun (epicureandculture.com, Pasta Grannies of Bari). Wooden framed drying racks stand on chairs in the alleys, near a low stone arch (a food blog about Bari). An orecchietta is of durum wheat and water, about 2.5 cm wide; a piece is pressed with a knife, dragged over the board and turned inside out over the thumb (Wikipedia: Orecchiette). Departures: the pieces are drawn several times too large, 4 to 7 pixels where a true one would be less than one beside a child of 35; the grandmother presses with the thumb alone, without a knife, so that the knife stays with one grown-up; the blue cloth, the arch's shape and the bougainvillea are from general knowledge, and the lane is no particular one.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bari-orecchiette'
FRAMES, SPEED = 48, 200
META = {"title": "Pasta in the Street", "category": "creative",
        "description": "In a white stone lane in old Bari two women press little ears of pasta with their thumbs, and trays of it dry in the sun. A grandchild holds up a huge lopsided one, and a cat kneads along under the table. "
                       "#bari #pasta #pixelart"}
# the series' text pair for pale skies and lit walls
TEXT = ('#0A1844', '#4A0C28')

# the ramps this picture uses: 0 shadow to 10 light
pk.register_ramps({
    # ---- new here
    'it_silverhair': pk.make_ramp(['#34364E', '#5A5E74', '#878B9A', '#B0B4BC', '#D2D6D8', '#F2F2EC']),          # silver hair: slate shade (0-2), cool grey (4-6), light (8-10)
    'it_raspberry': pk.make_ramp(['#36103E', '#7A1C58', '#BC2C6C', '#E65C8E', '#F8A6BC', '#FFE6E2']),          # raspberry cotton: plum shade (0-2), raspberry (4-5), pink light (7-9)
    'it_whitelane': pk.make_ramp(['#4C446A', '#9A8894', '#C6B2A8', '#E2D0B6', '#F6E8CC', '#FFFAEC']),          # white limewashed stone in a lane's soft shade: mauve (0-1), rose grey (2-3), warm white (5-7), sun (8-10)
    'it_semola': pk.make_ramp(['#6A4A5C', '#AC8870', '#D6B482', '#EDD49E', '#FAEAC4', '#FFF9E6']),          # fresh semolina pasta: rose brown shade (0-1), wheat (3-4), golden cream (6-8), flour white (10)
    # ---- from Italy's opener (italy-a), unchanged
    'it_limestone': pk.make_ramp(['#34526A', '#6A8A90', '#B0B8A8', '#D8CEB2', '#F0E4C6', '#FFFAEA']),
    'it_neonrose': pk.make_ramp(['#240A34', '#6A1458', '#C82478', '#FF5C98', '#FFA8BC', '#FFECE8']),
    'it_clearmorning': pk.make_ramp(['#2C5490', '#4F80BE', '#7CACDA', '#AFCFE4', '#DEE2D8', '#FBEED2']),
    'it_newgrass': pk.make_ramp(['#2C2652', '#48486A', '#5A7854', '#92A652', '#D0CA78', '#F6EAB6']),
    'it_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
    'it_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'it_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'it_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'it_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'it_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'it_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'it_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'it_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'it_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'it_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'it_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'it_gravel': pk.make_ramp(['#4C4660', '#76687A', '#A28E88', '#C8B09A', '#E6D2B4', '#FCF0D8']),
    'it_plank': pk.make_ramp(['#24182A', '#4C3030', '#7E5238', '#B07E4E', '#DCB07C', '#F8E2B8']),
    'it_limesun': pk.make_ramp(['#64588A', '#A08EA8', '#CEB9B2', '#EADAC2', '#FAF0DC', '#FFFBF0']),
    'it_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'it_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('it_clearmorning', 'it_limesun')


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version. The table runs away up to the right, one row up for every `sl` columns.
# far: row of its far edge at column 0; deep: rows from there to its near edge; end: column where it ends; foot: row the lane's near things stand on;
# dough: right column and lowest row of the child's dough; near: the tray in front, its columns and row; tray: columns and rows of the one on the table, rows: its ranks
# a, b: left column of the neighbour's and the grandmother's head; high: rows from the far edge up to the top of a head; kid: left column and foot row
PLAN = {
    True: dict(sl=4, far=39, deep=15, end=42, a=2, b=22, high=21, kid=(51, 60), cat=(23, 61), tray=(0, 37, 4, 15), rows='SMM', dough=(44, 42), near=(-5, 17, 54)),
    False: dict(sl=8, far=48, deep=8, end=45, a=2, b=22, high=17, kid=(51, 62), cat=(23, 63), tray=(0, 37, 1, 8), rows='SM', dough=(47, 48), near=(-5, 17, 58)),
}


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def far(art, x):
    """The row of the table's far edge at a column."""
    return PLAN[art]['far'] - np.floor(np.asarray(x, float) / PLAN[art]['sl'])


# ---- the lane: a house in soft shade on the left, an arch across the lane, sun beyond it
SKY = {True: [(0, 2.4), (14, 3.8), (26, 6.4)], False: [(0, 2.95), (12, 3.2), (24, 3.9), (30, 5.6)]}


def lane(T, art):
    T.put(YY >= 0, 'it_clearmorning', sky_steps(SKY[art], YY))
    if art:
        beyond(T, 48, 33, 13)
        arch(T, 47, 4, 56.5, 17, 8)
        house(T, art, 46, -1)
    else:
        beyond(T, 48, 47, 27)
        arch(T, 47, 25, 56.5, 36, 8)
        T.put(box(0, 0, 7, 40), 'it_whitelane', 1.7 + .4 * (vn(XX, YY, 4.0, 6) - .5))          # a taller house at the left edge
        T.put(box(7, 0, 7, 40), 'it_limesun', 5.4)
        T.put(box(0, 9, 4, 20), 'it_shutter_green', whole(2.8 - .9 * (YY % 2), 2))
        T.put(box(0, 8, 5, 8), 'it_limestone', 3.4)
        T.put(box(0, 21, 5, 21), 'it_limestone', 4.0)
        house(T, art, 46, 26)
    vine(T, art)
    paving(T, art)


def beyond(T, x0, foot, eaves):
    """What the arch shows: a white house in the full sun further down the lane, a step, a little sky."""
    T.put(box(x0, eaves, 63, foot), 'it_limesun', 4.2)
    T.put(box(x0, eaves, 63, eaves), 'it_limesun', 7.0)
    T.put(box(x0, eaves + 3, x0 + 4, foot), 'it_limestone', 2.6)              # the house before it, in shade
    T.put(box(x0 + 5, foot - 3, 63, foot - 2), 'it_limestone', 3.4)


def arch(T, x0, top, cx, spring, r):
    """A plain stone arch from house to house."""
    band = box(x0, top, 63, spring + 14)
    d = np.hypot(XX - cx, YY - spring)
    hole = ((d <= r) & (YY < spring)) | ((np.abs(XX - cx) <= r) & (YY >= spring))
    T.put(band & ~hole, 'it_limestone', whole(3.0 + .7 * (vn(XX, YY, 4.0, 5) - .5), 2))
    T.put(band & ~hole & (d <= r + 2) & (YY < spring), 'it_limestone', whole(3.6 + .5 * (np.floor(np.arctan2(YY - spring, XX - cx) * 3.4) % 2), 2))          # its ring of long stones
    T.put(box(x0, top, 63, top), 'it_limesun', 7.4)
    T.put(box(x0, top + 1, 63, top + 1), 'it_limesun', 5.0)
    inner = hole & (d > r - 1.6) & (YY < spring) & (XX < cx + 4)
    T.put(inner, 'it_limestone', 1.4)                                         # under the arch, out of the sun


def vine(T, art):
    """Bougainvillea that spills over the arch from the terrace behind it."""
    top = 4 if art else 25
    for i, (x, y, r) in enumerate([(62, -3, 4.2), (58, -2, 2.8), (62.5, 2, 3.0), (54.6, -1, 1.7), (61.6, 6, 2.0), (63, 9, 1.8)]):
        on = np.hypot(XX - x, (YY - top - y) * 1.1) <= r + .9 * (vn(XX, YY, 2.0, 60 + i) - .5)
        T.put(on, 'it_newgrass', whole(2.4 + 2.2 * vn(XX, YY, 1.6, 21) - .16 * (YY - top - y + r), 2))
        T.put(on & (vn(XX / 1.5, YY, 1.5, 33) > .60), 'it_raspberry', whole(4.6 + 2.6 * vn(XX, YY, 1.7, 35), 2))


def house(T, art, x1, top):
    """The wall behind the table: pale stone in the morning's shade, a green door in a stone frame."""
    sl = PLAN[art]['sl']
    on = box(0, max(top, 0), x1, 63) if art else box(0, top, x1, 63)
    u = YY + np.floor(XX / sl)
    T.put(on, 'it_whitelane', 1.3 + .6 * (vn(XX / 6.0, u / 3.0, 1.0, 3) - .5))
    for i, j, n in BLOCKS[art]:                                               # a joint here and there between the blocks
        T.put(on & (u == j) & (XX >= i) & (XX < i + n), 'it_whitelane', 1.0)
    T.put(box(10, 20, 17, 29) if art else box(10, 34, 17, 44), 'it_whitelane', 1.6)          # plain wall before the neighbour's face
    if top > 0:
        T.put(box(0, top, x1, top), 'it_limesun', 6.8)
        T.put(box(0, top + 1, x1, top + 1), 'it_limesun', 4.6)
        T.put(box(0, top + 2, x1, top + 2), 'it_whitelane', .9)
    else:                                                                     # the sun comes over the roofs and lights the top of the wall
        sun = YY + .5 < 10.6 - XX * .23
        T.put(on & sun, 'it_whitelane', whole(5.2 + .9 * (vn(XX / 6.0, u / 3.0, 1.0, 3) - .5), 2))
    T.put(box(x1, max(top, 0), x1, 63), 'it_limesun', 5.6)                    # the corner has the sun
    d0, d1, dt = (20, 35, 7) if art else (20, 35, 30)
    b = lambda e: poly([(d0 - e, 63), (d0 - e, dt - e + 2), (d1 + e + 1, dt - e), (d1 + e + 1, 63)])
    T.put(b(2), 'it_limestone', 3.2)
    T.put(b(0), 'it_shutter_green', 2.8)
    x = (XX - d0)
    T.put(b(0) & (x % 4 == 0), 'it_shutter_green', 1.8)
    T.put(b(0) & (x % 4 == 1), 'it_shutter_green', 3.4)
    T.put(b(0) & ~shifted(b(0), 0, 1), 'it_shutter_green', 1.2)


BLOCKS = {True: [(0, 17, 6), (11, 17, 7), (0, 24, 3), (40, 21, 5), (38, 28, 6), (39, 35, 4)], False: [(0, 33, 7), (12, 36, 6), (39, 36, 6), (38, 42, 5)]}


def paving(T, art):
    """Worn pale slabs, seen aslant."""
    sl = PLAN[art]['sl']
    line = (32 if art else 46)
    on = np.where(XX > 46, YY >= line, YY >= far(art, XX) + 2)
    u = YY + np.floor(XX / sl)
    T.put(on, 'it_gravel', 4.1 + .6 * (vn(XX / 5.0, u / 3.0, 1.0, 14) - .5))
    k = np.floor(u / 5)
    on &= ~((XX > 45) & (XX < 53) & (YY < 41))                                # nothing drawn before the child's face
    T.put(on & (u % 5 == 0), 'it_gravel', 3.3)
    T.put(on & (u % 5 > 0) & ((XX + 7 * k + 40) % 13 == 0), 'it_gravel', 3.3)


# ---- the pasta. t lit, m middle, d the hollow or the under side, s its shade on the cloth
EARS = {'S': ['.tt/tdm', 'tt./mdt', 'ttt/tdm', 'ttt/tmm'],
        'M': ['.tt./tddt/ttm.', 'ttt./tttm/.mm.', '.ttt/tddt/tmm.', '.tt./tttm/tmm.', 'ttt./tddt/.tmm'],
        'L': ['..ttt./.tddDt/tmddmt/.tttt.', '.tttt./tmdDt./tmddmt/.ttt..', '.ttt../tdDmt./tmddmt/..tttt', '..ttt./.tttmt/tttmmm/.mmmm.', '.tttt./tddDDt/tmmdmt/..ttt.']}
# the child's: the first ball of dough, a thumb's hollow in it, a wider one, and the huge lopsided ear
DOUGH = {'ball': ['.ttt.', 'ttttm', 'ttttm', 'tttmm', '.mmm.'], 'dent': ['.tttt.', 'ttmDtt', 'ttmdmt', 'tttmmm', '.mmmm.'], 'cup': ['..tttt..', '.ttmDDt.', 'ttmmddtt', 'tmmmmtt.', '.tttmm..'],
         'great': ['....tttt..', '..ttdDDDt.', '.tmddDDDdt', 'ttmmdddDtt', 'tmmmmddtt.', 'ttmmttttm.', '.tttmm....']}


def ear(T, x, y, size, k, h=0.0):
    """One little ear and its shade on the cloth."""
    rows = EARS[size][k % len(EARS[size])].split('/')
    on = T.sprite(rows, x, y + len(rows) - 1, dict(t=('it_semola', 7.4 + h), m=('it_semola', 5.2 + h), d=('it_semola', 3.6 + h), D=('it_semola', 2.8 + h)))
    T.put(shifted(on, -1, 1) & ~on & T.isa('it_denim'), 'it_denim', 1.4)


def dough(T, x, y, kind='great', h=0.0):
    """The child's piece of dough, its left column and top row."""
    rows = DOUGH[kind]
    return T.sprite(rows, x, y + len(rows) - 1, dict(t=('it_semola', 8.4 + h), m=('it_semola', 5.8 + h), d=('it_semola', 4.4 + h), D=('it_semola', 3.2 + h)))


def tray(T, row, x0, x1, v0, v1, sizes, seed, gap=None):
    """A flat drying tray: a low wooden frame, a blue cloth, ears of pasta in uneven ranks. row(x): the row of v = 0 at a column. gap: columns left free, in which ranks."""
    v = YY - row(XX)
    lean = np.floor(np.maximum(v - v0, 0) / 3)
    on = (XX >= x0 + lean) & (XX <= x1 + lean) & (v >= v0) & (v <= v1)
    T.put(on, 'it_denim', 3.0)
    T.put(on & (~shifted(on, 1, 0) | ~shifted(on, -1, 0) | (v == v0)), 'it_honeywood', 5.0)
    T.put(on & (v == v1), 'it_honeywood', 6.6)
    y = v0 + 1
    for j, size in enumerate(sizes):
        w, high = {'S': (4, 3), 'M': (5, 4), 'L': (7, 5)}[size]
        off = (y - v0) // 3
        a, b = x0 + off + 1 + j % 2, x1 + off - 1 - (j + 1) % 2
        for a, b in [(a, b)] if gap is None or j not in gap[2] else [(a, gap[0] + off - 1), (gap[1] + off + 1, b)]:
            n = max(1, (b - a + 2) // w)
            for i in range(n):
                x = int(round(a + (b - a + 2 - w) * (i / max(1, n - 1))))
                k = i + 50 * (a > 10)
                ear(T, x, int(row(np.array(x + w // 2 - 1))) + y, size, (3 * i + 2 * j + (seed > 50) + int(_hash(k, j, seed) * 1.6)), 1.3 * (_hash(k, j, seed + 5) - .5))
        y += high


def table(T, art):
    P = PLAN[art]
    row = lambda x: far(art, x)
    v = YY - row(XX)
    lean = np.floor(np.maximum(v, 0) / 3)
    top = (XX <= P['end'] + lean) & (v >= 0) & (v <= P['deep'])
    T.put(top, 'it_plank', 6.4 + .5 * (vn(XX / 9.0, v / 1.2, 1.0, 31) - .5))
    T.put(top & (v == 0), 'it_plank', 5.0)
    e = P['end'] + P['deep'] // 3
    front = (XX <= e) & (v > P['deep']) & (v <= P['deep'] + 2)
    T.put(front, 'it_plank', whole(np.where(v == P['deep'] + 1, 7.4, 3.6), 2))


def under(T, art):
    """The shade below the table, and its legs."""
    P = PLAN[art]
    v = YY - far(art, XX)
    e = P['end'] + P['deep'] // 3
    dark = (v > P['deep'] - 4) & (XX <= e + 2) & (YY <= 62 - np.floor((XX - 8) / P['sl'] / 2))
    T.lift(dark, -2.7)
    for x in (e - 3,):
        T.put((XX >= x) & (XX <= x + 2) & (v > P['deep']) & (YY <= P['kid'][1] - 3), 'it_plank', 3.4)
        T.put((XX == x + 2) & (v > P['deep']) & (YY <= P['kid'][1] - 3), 'it_plank', 5.0)


# ---- people. s skin, S its shade, l lit; h hair, H its light; e eye; n nose; m mouth; b brow; c a corner; r a hair tie
def skin(v):
    return dict(s=('it_skin', v), l=('it_skin', v + .6), S=('it_skin', v - .8), n=('it_skin', v + .9), m=('it_skin', v - 2.0), c=('it_skin', v - .8), d=('it_skin', v - 1.8), b=('it_skin', v - 1.6), e=('it_hair', 0))


# the neighbour, about fifty: dark brown hair, a knot with a coral tie
AHEAD = ['....hhhh...',
         '...hHHhhh..',
         '..hhhhhhhh.',
         'hh.hhhhsss.',
         'hHrhhhssss.',
         'hhrhhSssss.',
         '.h.hSsssel.',
         '....Sssssln',
         '....Ssssss.',
         '....sssssm.',
         '.....sssss.',
         '.....SSs...']
AINK = dict(skin(5.6), h=('it_hair', 2.2), H=('it_hair', 3.0), r=('it_neonrose', 6.0))
# the grandmother, about seventy: short silver hair
BHEAD = ['....hhhh...',
         '..hhHHHhh..',
         '.hhHhhhHhh.',
         '.hHhhhhsss.',
         'hhhhhhssss.',
         'hHhhhsssss.',
         'hhhhSsssel.',
         '.hhhSsssssn',
         '..h.Ssssss.',
         '....sssssm.',
         '.....sssss.',
         '.....SSs...']
BINK = dict(skin(6.6), h=('it_silverhair', 5.4), H=('it_silverhair', 7.6))
# the child, about six, drawn looking right and set down mirrored
KHEAD = ['...hhhh...',
         '.hhHhhhh..',
         'hhhhhHhhh.',
         'hHhhhhhhh.',
         'hhhhhssss.',
         '.hhhSsssl.',
         '.hhSssesl.',
         '..hSsssssn',
         '...ssssss.',
         '...sssssm.',
         '....ssss..',
         '....Sss...']
KINK = dict(skin(4.4), h=('it_hair', .8), H=('it_hair', 2.4), T=('it_flesh', 5.4))


def edge(T, on, up, down):
    """Light along the upper edge of a limb and shade along its lower one, in runs, never a lone dot."""
    a, b = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(a & (shifted(a, 1, 0) | shifted(a, -1, 0)), up)
    T.lift(b & (shifted(b, 1, 0) | shifted(b, -1, 0)), down)


def limb(T, a, b, c, sleeve, arm, wide=1.7, hand=True):
    """A bare arm with a short sleeve: shoulder a, elbow b, wrist c; the sleeve ends halfway to the elbow. Returns where the hand is."""
    a, b, c = (np.array(q, float) for q in (a, b, c))
    low = thick(a, b, wide * .85, wide * .75) | thick(b, c, wide * .75, wide * .6)
    T.put(low, *arm)
    edge(T, low, .6, -.9)
    half = a + (b - a) * .6
    up = thick(a, half, wide * 1.05, wide * 1.05)
    T.put(up, *sleeve)
    edge(T, up, .7, -1.2)
    d = (c - b) / max(1e-6, np.hypot(*(c - b)))
    q = c + d * 1.4
    if hand:
        on = thick(q - d * .4, q + d * .4, 1.25, 1.2)
        T.put(on, *arm)
        T.lift(on & ~shifted(on, 0, 1), .7)
    return q


def body(T, pts, name, v):
    on = poly(pts)
    T.put(on, name, whole(v - .8 * (on & ~shifted(on, 1, 0)) + .8 * (on & ~shifted(on, -1, 0)) + .6 * (on & ~shifted(on, 0, 1)), 2))
    return on


def apron(T, x, b, f, name, v):
    """An apron over a seated figure whose head begins at column x and row b."""
    T.put(poly([(x + 4.5, b + 15), (x + 11, b + 15), (x + 12.6, f + 1), (x + 3.5, f + 1)]), name, v)
    T.put(poly([(x + 4.5, b + 15), (x + 6, b + 15), (x + 5, f + 1), (x + 3.5, f + 1)]), name, v - 1.2)
    T.put(box(x + 5, b + 12, x + 5, b + 14) | box(x + 10, b + 12, x + 10, b + 14), name, v)


def head(T, rows, ink, x, y, eye='down', mood='flat', left=False):
    """A head in profile. Eye: on, down, shut, up; mood: flat, glad, tongue, grave."""
    r = [list(q) for q in rows]
    i = next(k for k, c in enumerate(r[6]) if c == 'e')
    if eye == 'down':
        r[6][i], r[7][i] = 'c', 'e'
    elif eye == 'up':
        r[6][i], r[5][i] = 's', 'e'
    elif eye == 'shut':
        r[6][i] = r[6][i - 1] = 'd'
    j = max(k for k, c in enumerate(r[9]) if c != '.')
    if mood == 'glad':
        r[9][j - 1], r[8][j - 2] = 'm', 'c'
    elif mood == 'grave':
        r[4][i - 1] = r[4][i] = 'b'
        r[9][j - 1] = 'c'
    elif mood == 'tongue':
        r[9][j], r[9][j + 1 if j + 1 < len(r[9]) else j] = 'm', 'T'
    T.sprite([''.join(q) for q in r], x, y + len(r) - 1, ink, flip=left)


# ---- the tale by pose. Frame 0: the child holds up the huge ear.
# the child: what the hands do, eye, mood
K_AT = {0: ('up', 'on', 'glad'), 3: ('give', 'on', 'glad'), 4: ('rest', 'on', 'flat'), 11: ('rest', 'on', 'glad'), 15: ('ask', 'on', 'glad'), 19: ('take', 'on', 'glad'), 21: ('ball', 'down', 'flat'),
        22: ('press', 'down', 'tongue'), 23: ('dent', 'down', 'tongue'), 24: ('press', 'down', 'tongue'), 25: ('cup', 'down', 'tongue'), 26: ('press2', 'down', 'tongue'), 27: ('great', 'down', 'tongue'), 28: ('great', 'down', 'glad'),
        29: ('lift', 'on', 'glad'), 31: ('up', 'on', 'glad')}
# the grandmother
B_AT = {0: ('rest', 'on', 'flat'), 2: ('reach', 'on', 'flat'), 3: ('hold', 'on', 'flat'), 4: ('near', 'on', 'grave'), 5: ('look', 'on', 'grave'), 7: ('look', 'down', 'grave'), 9: ('lower', 'down', 'flat'), 10: ('lay', 'down', 'flat'),
        11: ('pat', 'down', 'glad'), 12: ('lay', 'down', 'glad'), 13: ('rest', 'on', 'glad'), 16: ('lay', 'down', 'glad'), 17: ('lower', 'down', 'glad'), 18: ('hold', 'on', 'glad'), 19: ('reach', 'on', 'glad'), 20: ('rest', 'on', 'glad'),
        21: ('pinch', 'down', 'flat'), 22: ('drag', 'down', 'flat'), 23: ('show', 'down', 'flat'), 24: ('pinch', 'down', 'flat'), 25: ('drag', 'down', 'flat'), 26: ('show', 'down', 'flat'), 27: ('pinch', 'down', 'flat'), 28: ('drag', 'down', 'flat'),
        29: ('show', 'down', 'flat'), 30: ('rest', 'on', 'flat')}
# the neighbour: knife up or down, eye, mood
A_AT = {0: ('stay', 'on', 'glad'), 14: ('cut', 'down', 'flat'), 15: ('raise', 'down', 'flat'), 17: ('cut', 'down', 'flat'), 18: ('raise', 'down', 'flat'), 20: ('cut', 'down', 'flat'), 21: ('raise', 'down', 'flat'),
        23: ('cut', 'down', 'flat'), 24: ('raise', 'down', 'flat'), 26: ('cut', 'down', 'flat'), 27: ('raise', 'down', 'flat'), 29: ('stay', 'down', 'flat'), 31: ('stay', 'on', 'glad')}
# the cat: treads with the left or the right paw, or looks up
C_AT = {0: 'look', 13: 'left', 14: 'right', 16: 'left', 17: 'right', 19: 'left', 20: 'right', 22: 'left', 23: 'right', 25: 'left', 26: 'right', 28: 'left', 29: 'right', 30: 'look'}
HONOUR = {True: (17, 3), False: (17, 1)}                                      # where the huge ear lies: column, rows below the table's far edge


def neighbour(T, art, p, part):
    P = PLAN[art]
    x, f = P['a'], int(far(art, P['a'] + 6))
    b = f - P['high']
    at, eye, mood = at_pose(A_AT, p)
    cloth, bare = ('it_raspberry', 4.4), ('it_skin', 5.6)
    if part == 'body':
        body(T, [(x - 1, f + 1), (x, b + 14), (x + 3, b + 11.5), (x + 9, b + 11.5), (x + 12, b + 14), (x + 12.5, f + 1)], *cloth)
        apron(T, x, b, f, 'it_cloth_white', 5.8)
        head(T, AHEAD, AINK, x, b, eye, mood)
        return
    f = int(far(art, x + 14))
    up = {'cut': 0, 'raise': 2, 'stay': 1}[at]
    # the rope of dough, and what the knife has cut off it
    v = 1 if art else 0
    for i in range(x + 9, x + 19):
        y = int(far(art, i)) + v
        T.dot(i, y, 'it_semola', 7.0)
        T.dot(i, y + 1, 'it_semola', 4.4)
    if at == 'cut':
        for j in (0, 1):
            T.dot(x + 16, int(far(art, x + 16)) + v + j, 'it_plank', 3.2)
    limb(T, (x + 3, b + 14.5), (x + 4.4, f - 1.4), (x + 7.4, f + .9), cloth, bare, 1.5)
    # the knife: its edge down on the rope, the handle in her fist
    kx, ky = x + 14, int(far(art, x + 16)) + v - 1 - up
    T.sprite(['kwwww.', '.sssss'], kx, ky + 1, dict(w=('it_steel', 9.0), s=('it_steel', 6.0), k=('it_plank', 2.0)))
    limb(T, (x + 10, b + 14.6), (x + 12, ky - 1.4), (kx - 1.4, ky - .4), cloth, bare, 1.4)


def grandmother(T, art, p, part):
    P = PLAN[art]
    x, f = P['b'], int(far(art, P['b'] + 6))
    b = f - P['high']
    at, eye, mood = at_pose(B_AT, p)
    cloth, bare = ('it_cloth_yellow', 5.4), ('it_skin', 6.6)
    if part == 'body':
        body(T, [(x - 1, f + 1), (x, b + 14), (x + 3, b + 11.5), (x + 9, b + 11.5), (x + 12, b + 14), (x + 12.5, f + 1)], *cloth)
        apron(T, x, b, f, 'it_paint_blue', 7.0)
        head(T, BHEAD, BINK, x, b + (p == 8), eye, mood)
        return
    near, away = (x + 4, b + 14.6), (x + 10, b + 14.6)
    ff = int(far(art, x + 14))
    hx, hy = HONOUR[art][0], int(far(art, HONOUR[art][0] + 4)) + HONOUR[art][1]
    if at not in ('pinch', 'drag', 'show', 'lay', 'pat', 'lower'):            # the near hand lies on the board
        limb(T, near, (x + 5, f - 1), (x + 9, f + 1), cloth, bare, 1.5)
    if at == 'rest':
        limb(T, away, (x + 12.6, ff - 2), (x + 12.8, ff + .8), cloth, bare, 1.4)
    elif at in ('reach', 'hold'):
        limb(T, away, (x + 14, b + 15.6), (x + 17.6 - (at == 'hold'), b + 15), cloth, bare, 1.4)
        if at == 'hold':
            dough(T, x + 16, b + 8)
    elif at in ('near', 'look'):
        limb(T, away, (x + 14, b + 15.6), (x + 16.4, b + 12.6), cloth, bare, 1.4)
        dough(T, x + 13, b + 5 - (p in (6, 7)))
    elif at == 'lower':
        dough(T, x + 7, f - 3)
        limb(T, near, (x + 5, f - 2), (x + 8, f - .6), cloth, bare, 1.5)
        limb(T, away, (x + 13.6, f - 3), (x + 15.4, f - .6), cloth, bare, 1.3)
    elif at in ('lay', 'pat'):
        limb(T, near, (x + 6.4, f - .8) if art else (x + 7.6, f - .6), (hx + 11, hy - .6 * art + .6 * (not art) - (at == 'pat')), cloth, bare, 1.5)
        limb(T, away, (x + 12.6, ff - 2), (x + 12.8, ff + .8), cloth, bare, 1.4)
    else:                                                                     # her thumb on the little pieces: laid on, drawn back, and the ear on its tip
        dx, dy = {'pinch': (0, 0), 'drag': (-2, 0), 'show': (1, -3)}[at]
        limb(T, near, (x + 5, f - 1), (x + 8.4, f + 1), cloth, bare, 1.5)
        dx -= 0 if art else 2                                                 # on the face the child's dough lies nearer
        if at == 'show':
            ear(T, x + 16 + dx, ff + dy - 1, 'M', 0, 1.0)
        else:
            T.sprite(['tt', 'mm'] if at == 'pinch' else ['ttt', 'dmm'], x + 15 - (0 if art else 2), ff + 3, dict(t=('it_semola', 7.6), m=('it_semola', 5.4), d=('it_semola', 3.6)))
        limb(T, away, (x + 13.4, ff - 2.6), (x + 14.6 + dx, ff + .2 + dy), cloth, bare, 1.4)


def child(T, art, p, part):
    P = PLAN[art]
    x, f = P['kid']
    b = f - 34
    at, eye, mood = at_pose(K_AT, p)
    cloth, bare = ('it_cloth_teal', 5.2), ('it_skin', 4.6)
    if part == 'body':
        T.lift(box(x - 4, f, x + 1, f) | box(x - 3, f - 1, x, f - 1), -1.6)          # a short shadow
        for a, v in ((x + 5, 4.0), (x + 2, 4.8)):                            # legs, shoes
            T.put(box(a, f - 12, a + 1, f - 2), 'it_skin', v)
            T.put(box(a + 1, f - 12, a + 1, f - 2), 'it_skin', v - .8)
            T.put(box(a - 1, f - 1, a + 1, f), 'it_cloth_white', 6.6)
            T.put(box(a - 1, f, a + 1, f), 'it_cloth_white', 4.4)
        body(T, [(x + 1, f - 8.5), (x + 1, f - 14), (x + 9, f - 14), (x + 9, f - 8.5)], 'it_cloth_red', 6.0)
        T.put(box(x + 5, f - 10, x + 5, f - 9), 'it_cloth_red', 3.6)
        body(T, [(x + 1, f - 13), (x + .5, b + 14), (x + 3, b + 11.5), (x + 7, b + 11.5), (x + 9.5, b + 14), (x + 9, f - 13)], *cloth)
        head(T, KHEAD, KINK, x, b, eye, mood, left=True)
        return
    sh, sh2 = (x + 4.6, b + 14.6), (x + 2, b + 14.4)
    tx, ty = P['dough']                                                        # the row the dough lies on, on the end of the table
    if at in ('up', 'give'):
        limb(T, sh, (x - 1, b + 14.6), (x - 5 - (at == 'give'), b + 10 + (at == 'give')), cloth, bare, 1.6)
        if at == 'up':
            dough(T, x - 12, b + 1)
    elif at == 'rest':
        limb(T, sh, (x + .6, b + 17.4), (x - 5, ty - 2), cloth, bare, 1.5)
    elif at in ('ask', 'take'):
        limb(T, sh, (x, b + 16), (x - 5, b + 13.6), cloth, bare, 1.4)
        if at == 'take':
            dough(T, x - 12, b + 5)
    elif at == 'lift':
        limb(T, sh, (x - 1, b + 16), (x - 4, b + 13), cloth, bare, 1.4)
        dough(T, x - 12, b + 5)
    else:
        kind = {'press': 'ball' if p < 23 else 'dent', 'press2': 'cup'}.get(at, at)
        rows = DOUGH[kind]
        dough(T, tx + 1 - len(rows[0]), ty - len(rows) + 1, kind)
        push = at in ('press', 'press2')
        limb(T, sh2, (x - 2, ty - 2.4), (tx, ty - 4 + push), cloth, bare, 1.2)
        limb(T, sh, (x, ty - .6), (tx + 2, ty - 2 + push), cloth, bare, 1.5)


CATS = {'left': ['...........g..w.', 'gg.........ggww.', '.g........ggggww', '.g..gggwwwggwwew', '.g.ggggwwwwwwwwp', '.gggggwwwwwwww..', '..gggwwwwwwwwW..', '..wwwwwwwwwwWW..', '..wwwwwW.wwW....', '..wwwwWW.ww.....'],
        'right': ['...........g..w.', 'gg.........ggww.', '.g........ggggww', '.g..gggwwwggwwew', '.g.ggggwwwwwwwwp', '.gggggwwwwwwww..', '..gggwwwwwwwwW..', '..wwwwwwwwwwww..', '..wwwwwW.WW.ww..', '..wwwwWW....ww..'],
        'look': ['...........g..w.', 'gg.........ggww.', '.g........gggwew', '.g..gggwwwggwwwp', '.g.ggggwwwwwwww.', '.gggggwwwwwwww..', '..gggwwwwwwwwW..', '..wwwwwwwwwwww..', '..wwwwwW.ww.ww..', '..wwwwWW.ww.ww..']}


def cat(T, art, p):
    x, f = PLAN[art]['cat']
    k = at_pose(C_AT, p)
    T.put(box(x + 7, f - 1, x + 15, f), 'it_cloth_plum', 4.2)                 # an old cushion
    T.put(box(x + 7, f, x + 15, f), 'it_cloth_plum', 2.6)
    rows = CATS[k] if art else CATS[k][:6] + CATS[k][8:]                       # under the lower table it crouches
    T.sprite(rows, x, f - 1, dict(w=('it_cloth_white', 5.8), W=('it_cloth_white', 4.0), g=('it_ginger', 4.8), e=('it_hair', 0), p=('it_flesh', 4.6)))


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T = Tones()
    lane(T, art)
    neighbour(T, art, p, 'body')
    grandmother(T, art, p, 'body')
    under(T, art)
    cat(T, art, p)
    child(T, art, p, 'body')
    table(T, art)
    x0, x1, v0, v1 = P['tray']
    tray(T, lambda x: far(art, x), x0, x1, v0, v1, P['rows'], 41, gap=(HONOUR[art][0], HONOUR[art][0] + 9, (0, 1)))
    if 10 <= p < 17:
        dough(T, HONOUR[art][0], int(far(art, HONOUR[art][0] + 4)) + HONOUR[art][1])
    neighbour(T, art, p, 'arm')
    child(T, art, p, 'arm')
    grandmother(T, art, p, 'arm')
    a, b, r = P['near']
    tray(T, lambda x: r - np.floor(np.asarray(x, float) / P['sl']), a, b, 0, 14, 'LLL', 77)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the pasta lane')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('it_clearmorning', s)) for y, s in SKY[False] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
