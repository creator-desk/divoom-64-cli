"""talavera-painter: a potter in Puebla paints a blue swirl on a white tile, and the parrot that watches from a pile of plates adds the last dot itself; Mexico, for 14 March 2029, on a 64x64 LED panel.

The picture. A workshop with a deep blue wall. The door at the left stands open, and the sun lies in a slab across the red clay floor and over the bench. At the back a round-vaulted brick kiln glows, a jar, a bowl and tiles dark on its shelves. An older potter with grey hair in a knot, glasses, a teal shirt and a plain yellow apron sits behind the bench on the right. In front of the potter a white tile leans on a board; beside it stands a crate of tiles on edge. On the left a green parrot stands on a pile of blue and white plates with a lilac paint cloth over it.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The potter paints a dot in three corners and a swirl that begins as a short arc, then sits back and looks at the parrot. It shakes its head slowly. It steps to the edge of the plates, dips one toe in the jar of blue and sets the fourth dot, in the corner that was empty. The potter looks at the tile, then at the blue toe, and smiles. The parrot bobs and stands on its cloth again.

How the loop closes. The brush goes into the cup. The finished tile goes into the front of the crate, like a record, and a blank one comes out from behind; the crate holds as many as before, and its foremost tile always shows the finished pattern. The blank goes on the board and the corner dots begin again. The toe is wiped on the cloth, which is stained with blue already.

The face. The same tale, composed again round the potter: the bench is lower, the potter sits upright behind it with chest and apron in view, the free hand holds the tile's edge, and of the crate only a low corner stands at the right. Kiln, parrot and potter stay below row 28 inside the clock's columns, and clock and date stand in the light text pair on the plain blue wall, one even tone that never changes. Two plates hang to the right of the clock.

Facts, each from a page that was read. UNESCO's list of intangible heritage (Artisanal talavera of Puebla and Tlaxcala, 2019): thrown on a wheel or cast, each workshop with its own shapes, decoration and colours, the kiln a matter of great expertise. Wikipedia on Talavera pottery: a milky-white glaze, painted by hand after the glaze is applied and before the second firing; at first in cobalt blue only. A Mexican tile shop: Puebla tiles of 4 1/4 and 6 inches (0.11 and 0.15 m), 1/4 inch thick. The Smithsonian Folklife Festival's shop: blue and white plates from Puebla of 8.8 inches (0.22 m). Animal Diversity Web on the red-lored amazon: about 34 cm, green, red forehead, yellow cheeks, a grey bill, eastern Mexico; it handles its food with its feet. A kiln maker's page: a front-loading kiln of 0.43 by 0.66 m inside.

Sizes. The potter's head without the knot is 11 rows, taken as 0.22 m, so 50 px to the metre at the bench. The tile is 16 px, 0.32 m, twice the larger real one, so that the swirl can be read. A plate is 12 to 14 px, 0.24 to 0.28 m. The parrot is 18 rows from crown to tail, about 0.36 m. The kiln's mouth is 13 px wide and 15 high in the art; as it stands farther back that is at least 0.26 by 0.30 m, so smaller than the real one. The potter's arms keep one length in every pose, and the build stops when a hand, or the parrot's toes, would be out of reach.

Where it departs from them. Raw cobalt on unfired glaze looks dull, and the colour comes in the kiln; here it is blue from the first stroke. A kiln is closed while it fires; this one stands open so that the glow is seen. Painted tiles would be fired before anybody stacked them on edge. A real swirl takes far longer than the second or so it has here. The parrot's lilac crown is left out. The pattern belongs to this picture alone and copies no workshop's.

Set here for the series: the light text pair on mx_wallblue 2.7 on a built face; `kiln`, `tile` with `LINE`, `DOTS` and `STROKES` (a pattern that grows from the brush's tip), `crate`, `plates`, `potter` with `HEAD`, `arm`, `fist`, `parrot` with five drawn heads and a leg of one length.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'talavera-painter'
FRAMES, SPEED = 48, 200
META = {"title": "The Tile Painter", "category": "creative",
        "description": "In a sunny workshop in Puebla a potter paints a blue swirl on a white tile, stroke by stroke, while a kiln glows at the back. The parrot on the plates looks at it and shakes its head. Then it dips one toe in the blue and adds the missing dot itself. "
                       "#puebla #mexico #parrot #pixelart"}
# the series' text pairs: dark for hazy mornings, late gold and pale walls; light for dusk, deep shade, fir woods and dim rooms
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mx_willow': pk.make_ramp(['#0C2832', '#184840', '#38743C', '#78A03C', '#BCCA5C', '#F4F0A4']),
    'mx_marigold': pk.make_ramp(['#5A1E34', '#A8441E', '#E8820E', '#FFB220', '#FFD860', '#FFF4B8']),
    'mx_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'mx_wallblue': pk.make_ramp(['#1A2060', '#28429C', '#3E74C6', '#74A8DC', '#B4D4E4', '#F0F4E8']),
    'mx_wallochre': pk.make_ramp(['#4A2848', '#8A4838', '#CA8430', '#EEB44E', '#FADA8C', '#FFF4D0']),
    'mx_dune': pk.make_ramp(['#5A4468', '#94727E', '#C8A08A', '#E6C69C', '#F8E4BC', '#FFF8E4']),
    'mx_clay': pk.make_ramp(['#34182A', '#6E3630', '#A86040', '#CE9062', '#ECC496', '#FFF0D2']),
    'mx_talavera': pk.make_ramp(['#0E1A5C', '#1C3C9C', '#3E6CC4', '#8CA6D4', '#DCD8D4', '#FFF8E6']),
    # ---- carried over from Italy's opener and through it from earlier series, colours unchanged
    'mx_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'mx_shingle': pk.make_ramp(['#1C2032', '#383E50', '#5E6672', '#8C9290', '#BEBCA8', '#F0E6C6']),
    'mx_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'mx_ember': pk.make_ramp(['#1C0C18', '#5A1A1C', '#B03A1C', '#EE7A24', '#FEC058', '#FFF4C4']),
    'mx_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'mx_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'mx_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'mx_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'mx_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mx_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'mx_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
FINE = ()                                                                  # no ramp here is drawn in quarter steps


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


# ---- the plan of each version

# floor: first row of the floor; bench: first row of the bench's top; tile: left column and top row of the tile on its board; crate: left column, top row of the tile standing in it, and row of its rim; plates: row the parrot stands on, and the lowest row of the pile; neck: where the potter's head joins the body when leaning back; kiln: left, right, top row, and the rows of the mouth's top and foot; jar: left column and top row
PLAN = {
    True: dict(floor=30, bench=37, edge=61, tile=(19, 40), crate=(42, 43, 53), plates=(40, 50), neck=(48, 18), kiln=(13, 35, 10, 16, 30), jar=(13, 45), cup=(37, 49), bone=12.0),
    False: dict(floor=46, bench=54, edge=63, tile=(19, 47), crate=(50, 56, 59), plates=(50, 59), neck=(50, 41), kiln=(13, 34, 30, 35, 46), jar=(13, 54), cup=(38, 57), bone=7.5),
}
WALL = {True: 2.7, False: 2.7}
TW, TH = 16, 15                                                                # the tile


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r, tip=None):
    """The pixels within r of the line from a to b; tip: the radius at b, for what tapers."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= (r if tip is None else r + (tip - r) * t)


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and wrist; the build stops when the wrist is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def disc(x, y, a, b):
    return ((XX - x) / a) ** 2 + ((YY - y) / b) ** 2 <= 1


# ---- the workshop
def room(T, art):
    P = PLAN[art]
    f, b = P['floor'], P['bench']
    T.put(YY < f, 'mx_wallblue', WALL[art])
    T.put((YY < f) & (YY >= f - 2), 'mx_wallblue', 1.4)
    # the floor of red clay slabs, and the slab of sun that comes in at the door
    T.put((YY >= f) & (YY < b), 'mx_clay', 3.2)
    T.put((YY >= f) & (YY < b) & ((YY - f) % 3 == 2), 'mx_clay', 2.8)
    T.put(poly([(6, f), (15 if art else 24, f), (15 + 2.6 * (b - f) if art else 49, b), (6 + 1.6 * (b - f), b)]), 'mx_clay', 6.4)
    # the open door at the left: the lane outside, a wall in the sun, and the frame
    T.put(box(0, 0, 8, f - 1), 'mx_wallochre', 5.4)
    T.put(box(0, 0, 3, f - 12), 'mx_wallochre', 4.8)
    T.put(box(0, f - 11, 8, f - 1), 'mx_dune', 5.4)
    T.put(box(0, f, 8, b - 1), 'mx_dune', 6.8)
    T.put(box(9, 0, 10, f), 'mx_haywood', 6.6)
    T.put(box(10, 0, 10, f), 'mx_haywood', 3.4)


def kiln(T, art, p):
    """A brick kiln with a round vault, its loading mouth open: a warm glow, and shelves with ware dark against it."""
    x0, x1, y0, m, g = PLAN[art]['kiln']
    f = PLAN[art]['floor']
    cx, a = (x0 + x1) / 2, (x1 - x0) / 2 + .5
    rise = 9 if art else 7
    if art:
        T.put(box(x1 - 5, 0, x1 - 1, y0 + 8), 'mx_brick', 2.6)                                             # the flue, behind
        T.put(box(x1 - 5, 0, x1 - 5, y0 + 8), 'mx_brick', 4.0)

    def vault(half, top, up):
        return (((XX - cx) / half) ** 2 + ((YY - top - up) / (up + .4)) ** 2 <= 1) & (YY <= top + up) | (np.abs(XX - cx) <= half) & (YY > top + up) & (YY <= f)
    body = vault(a, y0, rise)
    T.put(body, 'mx_brick', whole(3.4 - .05 * (XX - cx), 2))
    for y in range(y0 + 3, f, 3):
        T.put(body & (YY == y), 'mx_brick', 2.4)
        for x in range(x0 + 1 + (y // 3 % 2) * 3, x1, 6):
            T.put(box(x, y + 1, x, y + 2) & body, 'mx_brick', 2.6)
    T.put(body & ~shifted(body, 0, 1) | body & ~shifted(body, 1, 0), 'mx_brick', 5.0)
    T.put(body & ~shifted(body, -1, 0), 'mx_brick', 1.8)
    T.put(vault(8.5, m - 2, 8) & (YY <= g), 'mx_brick', 5.4)
    glow = .5 * np.sin(2 * np.pi * p / BEATS)
    hole = vault(6.5, m, 6) & (YY <= g)
    T.put(hole, 'mx_ember', whole(6.8 + glow - .14 * np.abs(XX - cx) - .2 * np.clip(m + 7 - YY, 0, 9), 2))
    # two shelves: a jar and a bowl on the upper one, tiles on the lower
    s = g - 4
    T.put(hole & (YY == s), 'mx_ember', 1.6)
    T.put(hole & (disc(cx - 2.5, s - 3, 2.4, 2.4) | box(cx - 3.5, s - 7, cx - 1.6, s - 4)) & (YY < s), 'mx_ember', 2.6)
    T.put(hole & (box(cx + 1.5, s - 3, cx + 5, s - 2) | box(cx + 2.5, s - 1, cx + 4, s - 1)), 'mx_ember', 2.6)
    T.put(hole & (box(cx - 5, s + 2, cx, g) | box(cx + 2, s + 3, cx + 5, g)), 'mx_ember', 2.8)
    T.put(box(x0 + 3, f, x1 - 3, f + 1), 'mx_clay', 5.0 + .5 * glow)


def ware(T, art):
    """Finished plates on the wall, right of the clock's columns."""
    for x, y, q in ((58.5, 11, 0), (58.5, 23, 1)) if art else ((59, 9, 0), (59, 20, 1)):
        d = np.hypot(XX - x, YY - y)
        T.put(np.hypot(XX - x - 1, YY - y - 1) <= 4.4, 'mx_wallblue', 1.2)
        T.put(d <= 4.4, GLAZE, 7.4)
        T.put((d <= 3.6) & (d > 2.5), BLUE, 4.4 if q else 3.0)


GLAZE, BLUE = 'mx_talavera', 'mx_talavera'


def plates(T, art):
    """The pile of finished plates the parrot stands on, and the cloth on it, stained with blue."""
    top, foot = PLAN[art]['plates']
    T.lift(box(1, foot + 1, 16, foot + 1) & T.isa('mx_haywood'), -2)
    y, i = foot, 0
    while y > top:
        w = (1, 0, 1, 0, 1, 1)[i % 6]
        T.put(box(1 + w, y - 1, 14 - w, y - 1), GLAZE, 7.4)
        T.put(box(2 + w, y, 13 - w, y), BLUE, 3.0)
        T.dot(13 - w, y - 1, GLAZE, 8.4)
        y, i = y - 2, i + 1
    T.put(box(1, top, 14, top), 'mx_jacaranda', 6.4)
    T.put(box(8, top + 1, 11, top + 4) | box(9, top + 5, 11, top + 5), 'mx_jacaranda', 5.4)
    for x, y in ((8, 2), (10, 4)):
        T.dot(x, top + y, BLUE, 3.6)
        T.dot(x + 1, top + y, BLUE, 4.6)


# ---- the tile and its swirl: the brush leaves a block of 2 x 2 at each step of the line; columns and rows from the tile's corner
LINE = [(7, 5), (6, 6), (6, 7), (7, 8), (8, 9), (9, 9), (10, 8), (11, 7), (11, 6), (11, 5), (11, 4), (10, 3), (10, 2), (9, 1), (8, 1), (7, 1), (6, 1), (5, 1), (4, 2), (3, 3), (3, 4), (2, 5), (2, 6), (2, 7), (2, 8), (3, 9), (4, 10), (5, 11), (6, 12), (7, 12), (8, 12), (9, 12)]
DOTS = [(13, 1), (13, 12), (1, 12), (1, 1)]                                    # one in each corner: three from the brush, the last one from the parrot
STROKES = DOTS[:3] + LINE + DOTS[3:]                                           # in the order they are set
FULL = len(STROKES)
BEGUN = 19                                                                     # the swirl just begun: of its line only the short arc under the brush, as the whole line so far would read as a J or a 9
ARC = LINE[12:16]


def tile(T, x, y, done, clip=None, tall=TH):
    """A tile of 16 x 15 with its painting as far as it has come: the first `done` of the strokes. tall: its height as we see it, less when it is carried lying back."""
    if tall < TH:
        C = Tones()
        tile(C, 0, 0, done)
        for j in range(tall):
            k = round(j * (TH - 1) / (tall - 1))
            for i in range(TW):
                if clip is not None and not (0 <= x + i < N and clip[y + j, x + i]):
                    continue
                T.dot(x + i, y + j, C.names[C.name[k, i]], C.step[k, i])
        return
    B = Tones()
    B.put(box(x, y, x + TW - 1, y + TH - 1), GLAZE, 7.4)
    B.put(box(x, y, x + TW - 1, y), GLAZE, 8.6)
    B.put(box(x + TW - 1, y + 1, x + TW - 1, y + TH - 1) | box(x, y + TH - 1, x + TW - 1, y + TH - 1), GLAZE, 6.2)
    px = [(i + u, j + v) for i, j in (DOTS[:3] + ARC if done == BEGUN else STROKES[:done]) for u in (0, 1) for v in (0, 1)]
    for i, j in px:
        if i < TW and j < TH:
            B.dot(x + i, y + j, BLUE, 2.4)
    stack(T, B, clip)


def stack(T, B, on=None):
    """Lay the painted pixels of B over T, keeping ramp and step."""
    m = B.step >= 0 if on is None else (B.step >= 0) & on
    for i, n in enumerate(B.names):
        k = m & (B.name == i)
        if k.any():
            T.put(k, n, B.step)


def bench(T, art):
    b, e = PLAN[art]['bench'], PLAN[art]['edge']
    T.put(YY >= b, 'mx_haywood', 4.6)
    sun = poly([(16 if art else 12, b), (38, b), (38 + 1.2 * (e - b), e), (24, e)]) & (YY >= b)
    T.put(sun, 'mx_haywood', 6.4)
    grain = vn(XX / 9.0, YY / 1.2, 1.0, 4)
    T.lift((YY >= b) & (grain > .68), -.5)
    T.put(YY == b, 'mx_haywood', 6.4)
    T.put(YY >= e, 'mx_haywood', 2.8)
    T.put(YY == e, 'mx_haywood', 7.2)


def crate(T, art, p):
    """Tiles on edge in a crate, like records: the last finished one in front, the blank ones behind it."""
    x, y, rim = PLAN[art]['crate']
    more = p == 23
    for i in range((4 if art else 2) + (2 if art else 1) * more, 0, -1):
        T.put(box(x + i, y - i, x + TW - 1 + i, rim), GLAZE, 4.8 if i % 2 else 7.4)
        T.put(box(x + i, y - i, x + TW - 1 + i, y - i), GLAZE, 5.4 if i % 2 else 8.0)
    tile(T, x, y, FULL, YY < rim)
    e = PLAN[art]['edge']
    T.put(box(x - 2, rim, x + TW + 4, e - 1), 'mx_varnish', 4.6)
    T.put(box(x - 2, rim, x + TW + 4, rim), 'mx_varnish', 6.2)
    if e - rim > 5:
        T.put(box(x - 2, rim + 4, x + TW + 4, rim + 4), 'mx_varnish', 2.0)
    T.put(box(x - 2, e - 1, x + TW + 4, e - 1), 'mx_varnish', 2.6)


def jar(T, art):
    """The blue, in a small clay jar."""
    x, y = PLAN[art]['jar']
    T.put(box(x, y + 1, x + 4, y + 5), 'mx_clay', 4.6)
    T.put(box(x + 4, y + 1, x + 4, y + 5), 'mx_clay', 3.0)
    T.put(box(x, y, x + 4, y), 'mx_clay', 6.4)
    T.put(box(x + 1, y, x + 3, y), BLUE, 1.6)


def cup(T, art, brush):
    x, y = PLAN[art]['cup']
    if brush:
        for i in range(8):
            T.dot(x + 2 + i // 4, y - 1 - i, 'mx_varnish', 5.6 if i < 6 else 3.0)
    T.put(box(x, y, x + 4, y + 5), 'mx_clay', 5.0)
    T.put(box(x + 4, y, x + 4, y + 5), 'mx_clay', 3.0)
    T.put(box(x, y, x + 4, y), 'mx_clay', 6.6)
    T.put(box(x + 1, y, x + 3, y), BLUE, 1.6)


# ---- the potter: grey hair in a knot, glasses, a teal shirt and a plain apron. Drawn looking right, set down mirrored
SKIN = 4.2
HEAD = ['..hhh.......',
        '.hhHHh......',
        '.dhhHh......',
        '..ttdhHh....',
        '.hhdhHHhhh..',
        '.hhdhhhhss..',
        '.hhhdhhsss..',
        '.hhhdsssss..',
        '..hhsSkkeg..',
        '....Ssssssn.',
        '....Ssssss..',
        '....sssmms..',
        '....ssssss..',
        '.....SSss...']
FACE = dict(s=('mx_skin', SKIN), l=('mx_skin', SKIN + .4), S=('mx_skin', SKIN - .5), n=('mx_skin', SKIN + .7), m=('mx_skin', SKIN - 1.0), k=('mx_skin', SKIN - .9), K=('mx_skin', SKIN - 2.2), e=('mx_hair', 0), g=('mx_wallblue', 7.0), h=('mx_hair', 8.6), H=('mx_hair', 9.6), d=('mx_hair', 7.2), t=('mx_marigold', 3.6))
SHIRT, APRON = ('mx_cloth_teal', 5.4), ('mx_marigold', 6.4)


def potter(T, art, lean, look, mood):
    """Head and trunk behind the bench. lean 0: sitting back; 3: bent over the tile. Returns the two shoulders, far and near."""
    nx, ny = PLAN[art]['neck']
    b = PLAN[art]['bench']
    nx, ny = nx - lean, ny + (1 if lean > 1 else 0)
    B = Tones()
    on = poly([(nx - 3, ny), (nx + 5, ny), (nx + 9, ny + 3), (nx + 10 + lean * .5, b + 1), (nx - 5 + lean * .8, b + 1), (nx - 5.5, ny + 5)])
    B.put(on, SHIRT[0], SHIRT[1] - .4)
    B.put(on & ~shifted(on, -1, 0), SHIRT[0], SHIRT[1] - 1.6)
    B.put(on & ~shifted(on, 0, 1), SHIRT[0], SHIRT[1] + .8)
    B.put(on & poly([(nx - 5, ny + 5), (nx + 3, ny + 5), (nx + 5, b + 1), (nx - 6, b + 1)] if art else [(nx - 4, ny + 3), (nx + 4, ny + 3), (nx + 8, b + 1), (nx - 6, b + 1)]), *APRON)
    B.put(on & box(nx, ny, nx + 1, ny + 5), *APRON)
    stack(T, B, YY < b)
    rows = [list(q) for q in HEAD]
    if look == 'down':
        rows[8][8] = 'K'
    if mood == 'glad':
        rows[11][6], rows[10][6] = 'm', 'k'
    T.sprite([''.join(q) for q in rows], nx - 8, ny, FACE, True)
    return ((nx - 1.5, ny + 4), (nx + 4.5, ny + 4)) if art else ((nx - 3.5, ny + 3.5), (nx + 5.5, ny + 4))


def arm(T, art, a, c, dim=0.0, side=-1):
    """An arm of one length from the shoulder a to the wrist c: the sleeve to just below the elbow with a cuff, then the bare forearm."""
    e = elbow(a, c, PLAN[art]['bone'], side)
    assert art or e[1] <= PLAN[art]['bench'], ('the elbow is below the edge of the bench', a, c, e)
    low, up = along(e, c, 1.5 if art else 1.3, 1.1), along(a, e, 2.2 if art else 1.7, 1.9 if art else 1.5)
    over = YY < (N if art else PLAN[art]['bench'])                               # on the face the sleeves end at the bench's edge
    low, up = low & (over | shifted(over, 0, 1)), up & over
    T.put(low, 'mx_skin', SKIN + .2 - dim)
    T.put(low & ~shifted(low, 0, -1), 'mx_skin', SKIN - .6 - dim)
    ring = shifted(up, 1, 0) | shifted(up, -1, 0) | shifted(up, 0, 1)
    T.lift(ring & ~up & ~low & T.isa(SHIRT[0], APRON[0]), -1.2)
    T.put(up, SHIRT[0], SHIRT[1] + .4 - dim)
    T.put(up & ~shifted(up, 0, 1), SHIRT[0], SHIRT[1] + 1.4 - dim)
    u = (np.array(c) - e) / PLAN[art]['bone']
    T.put(along(e + u * 1.6, e + u * 2.2, 1.9 if art else 1.5) & over, SHIRT[0], SHIRT[1] + (2.6 if art else 1.8) - dim)
    return e


def fist(T, x, y, dim=0.0):
    """A hand closed round something at its left side: thumb on top."""
    v = SKIN + .8 - dim
    T.sprite(['.tt.', 'ssss', 'ssss', '.SS.'], round(x) - 2, round(y) + 2, dict(s=('mx_skin', v), t=('mx_skin', v + .5), S=('mx_skin', v - .8)))


# ---- the parrot, a red-lored amazon, looking right. u lilac crown, R red brow, Y yellow cheek, e eye, w its pale ring, k bill, K its dark tip
PAINT = dict(G=('mx_willow', 4.8), L=('mx_willow', 6.0), D=('mx_willow', 3.0), W=('mx_willow', 3.8), w=('mx_paint_cream', 7.6), R=('mx_cloth_red', 4.8), Y=('mx_paint_yellow', 6.6), B=('mx_wallblue', 3.6), k=('mx_shingle', 6.6), K=('mx_shingle', 2.6), e=('mx_hair', 0), o=('mx_shingle', 3.6))
BIRD = ['...GGGGG..',
        '..DGGGGLL.',
        '.WWDGGGLL.',
        'WWWWDGGLL.',
        'WWWWDGGGL.',
        'DWWRWDGGL.',
        'DWWRWDGG..',
        '.DWWBDGG..',
        '.DDWBBGG..',
        '..DDBB....']
TAIL = ['.DD.......', '.DDD......', 'DDD.......', 'DD........']
HEADS = {'right': ['...GGGRR..', '..GGGGRRk.', '.GGGGwwkkk', '.GGGGewkkK', '.GGGYYYKkK', '.GGYYYY.K.', '..GGYYG...'],
         'down': ['..........', '...GGGG...', '..GGGGRR..', '.GGGGwwRk.', '.GGGGewkkk', '.GGGYYYkkK', '..GYYYYKkK', '..GGYY..K.'],
         'tilt': ['....GGG...', '..GGGGRR..', '.GGGwwRR..', '.GGGewYkkk', '.GGYYYYkkK', '.GGGYYGKkK', '..GGGG..K.'],
         'front': ['...RRRR...', '..GRRRRG..', '.GwwkkwwG.', '.GewkkweG.', '.GYYkkYYG.', '..GYKKYG..', '...GGGG...'],
         'left': ['..RRGGG...', '.kRRGGGG..', 'kkkwwGGGG.', 'KkkweGGGG.', 'KkKYYYGGG.', '.K.YYYYGG.', '...GYYGG..']}
CLAW = 7.5                                                                      # the leg it lifts: hip to toes, the same in every pose


def parrot(T, art, head, at, claw, blue, crouch=0):
    """at: columns it has stepped to the right; claw: None or where the toes are."""
    top = PLAN[art]['plates'][0]
    x, y = 1 + at, top - 1
    T.sprite(TAIL, x, y + 3, PAINT)
    T.sprite(['...ooo.ooo' if claw is None else '...ooo....'], x, y, PAINT)
    T.sprite(BIRD, x, y - 1 + crouch, PAINT)
    T.sprite(HEADS[head], x + 1 + (head == 'down'), y - 11 + crouch + (head == 'down'), PAINT)
    if claw:
        hip = (x + 6.5, y - 2 + crouch)
        n = np.hypot(claw[0] - hip[0], claw[1] - hip[1])
        assert n <= CLAW + .05, ('the claw is out of reach', hip, claw, n)
        k = elbow(hip, claw, CLAW / 2, -1)
        T.put(along(hip, k, 1.6), PAINT['G'][0], 4.8)
        T.put(along(k, claw, .8), *PAINT['o'])
        cx, cy = round(claw[0]), round(claw[1])
        T.put(box(cx - 1, cy - 1, cx + 1, cy), *PAINT['o'])
        if blue:
            T.put(box(cx, cy, cx + 1, cy) | box(cx + 1, cy - 1, cx + 1, cy), BLUE, 2.4)


# ---- the tale, by pose
DONE = {0: 31, 1: 34, 2: FULL - 1, 13: FULL, 24: 0, 28: 1, 29: 2, 30: 3, 31: BEGUN}
HAND = {0: 'paint', 3: 'up', 18: 'cup', 19: 'hold', 23: 'drop', 24: 'hold', 28: 'paint'}
LEAN = {0: 4, 1: 5, 2: 4, 3: 2, 4: 0, 13: 1, 14: 2, 15: 1, 16: 0, 18: 1, 19: 3, 21: 2, 26: 3, 28: 4, 30: 6, 31: 4}
SITS = {0: 4, 3: 2, 4: 0, 13: 1, 14: 2, 15: 1, 16: 0, 17: 1, 18: 2, 19: 5, 21: 3, 22: 2, 26: 5, 28: 4}                 # the lean on the face
LOOK = {0: 'down', 3: 'on', 13: 'down', 15: 'on', 18: 'down'}
MOOD = {0: 'flat', 15: 'glad', 22: 'flat'}
ROUTE = {19: 0, 20: 1, 21: 2, 22: 3, 23: 4, 24: 3, 25: 2, 26: 1, 27: 0}
BIRD_HEAD = {0: 'tilt', 1: 'down', 3: 'right', 4: 'front', 5: 'left', 6: 'front', 7: 'right', 8: 'front', 9: 'down', 15: 'right', 16: 'down', 17: 'right', 25: 'down', 27: 'right', 30: 'tilt'}
STEP = {0: 0, 9: 3, 10: 6, 13: 7, 14: 6, 16: 3, 18: 0}


def travel(art, k):
    """Where a tile is on its way from the board (0) to the crate (4)."""
    (a, b), (c, d, _) = PLAN[art]['tile'], PLAN[art]['crate']
    if art:
        return [(a, b), (a + 7, b - 2), (a + 14, b - 2), (c, d - 5), (c, d)][k]
    return [(a, b), (a + 5, b - 1), (a + 13, b - 1), (c, d - 3), (c, d)][k]


def tip(done):
    """Where the brush touches the tile, from its corner."""
    i, j = STROKES[done - 1]
    return i + 1, j + .5


def toes(art, p):
    jx, jy = PLAN[art]['jar']
    tx, ty = PLAN[art]['tile']
    return {10: (jx + 6, jy - 6), 11: (jx + 2, jy), 12: (jx + 5, jy - 5), 13: (tx + 1, ty + 2), 14: (jx + 6, jy - 7), 15: (jx + 6, jy - 7)}.get(p)


def still(art):
    if art not in _STILL:
        T = Tones()
        room(T, art)
        ware(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_CACHE, _STILL = {}, {}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = still(art)
    kiln(T, art, p)
    do, done = at_pose(HAND, p), at_pose(DONE, p)
    lean = at_pose(LEAN if art else SITS, p)
    far, near = potter(T, art, lean, at_pose(LOOK, p), at_pose(MOOD, p))
    bench(T, art)
    crate(T, art, p)
    tx, ty = P['tile']
    # the board the tile leans on
    T.put(box(tx - 1, ty + 1, tx + TW, ty + TH), 'mx_varnish', 2.4)
    T.put(box(tx, ty + 2, tx + TW - 1, ty + TH - 1), 'mx_haywood', whole(6.6 + .5 * (vn(XX / 7.0, YY / 1.3, 1.0, 8) > .55), 2))
    T.put(box(tx - 1, ty + 1, tx + TW, ty + 1), 'mx_varnish', 4.4)
    T.put(box(tx - 1, ty + TH, tx + TW, ty + TH), 'mx_varnish', 5.4)
    way = ROUTE.get(p)
    if way is None:
        tile(T, tx, ty, done)
    # the other hand: on the tile's corner; on the face at the edge of the tile or of its board, the forearm along the bench
    if not art:
        front, name, step = T.isa(APRON[0]), T.name.copy(), T.step.copy()
        arm(T, art, far, (tx + TW + 3, ty + 7), .5)
        T.name[front], T.step[front] = name[front], step[front]                # it is the far arm: it passes behind the apron
        fist(T, tx + TW + 1, ty + 6, .3)
    elif way is None:
        hx, hy = tx + TW - 2, ty
        arm(T, art, far, (hx + 1.5, hy - 2.5), .5)
        fist(T, hx + 1, hy - 1, .3)
    cup(T, art, 18 <= p < 28)
    plates(T, art)
    jar(T, art)
    parrot(T, art, at_pose(BIRD_HEAD, p), at_pose(STEP, p), toes(art, p), p in (12, 13, 14, 15), int(p in (11, 13, 16)))
    if do in ('paint', 'up'):
        if do == 'paint':
            u, v = tip(done)
            bx, by = tx + u, ty + v
            wx, wy = ((bx + (12 if u < 4 else 10), by - 9) if by > ty + 11 else (bx + 10, by - 7)) if art else (np.clip(bx + 9, 40, 42), 48)
        else:                                                                  # sitting back: the brush held up and away
            wx, wy = (45 - lean, 31) if art else (46 - lean, 47)
            bx, by = wx - 8, wy - 7
        arm(T, art, near, (wx + 1.5, wy))
        n = int(max(abs(wx - bx), abs(wy - by)))
        for i in range(n):
            T.dot(bx + i * (wx - bx) / n, by + i * (wy - by) / n * .9, *(('mx_varnish', 5.8) if i > 2 else (BLUE, 1.4 if art or do == 'paint' else 5.8)))
        fist(T, wx, wy)
    elif do == 'cup':
        cx, cy = P['cup']
        arm(T, art, near, (cx + 5, cy - 7))
        fist(T, cx + 4, cy - 7)
    else:
        x, y = travel(art, way)
        clip = YY < P['crate'][2] if way >= (4 if art else 3) else None
        if way < 4:
            tile(T, x, y, done if p < 24 else 0, clip, 10 if 0 < way < 4 else TH)
        w = (x + ((TW - 2 if way < 2 else 8) if art else (TW + 1, TW - 2, TW - 2, 7, 7)[way]), y - 1 + (way == 0 and not art))
        arm(T, art, near, (w[0] + 1, w[1] - 1.5), 0, -1 if art or way < 3 else 1)
        fist(T, w[0], w[1])
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the tile painter')


if __name__ == '__main__':
    skies = {'wall in the shade': [(y, pk.shade('mx_wallblue', WALL[False])) for y in (0, 14, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
