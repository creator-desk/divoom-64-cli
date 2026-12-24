"""blue-corn-tortillas: a hen ducks at every tortilla that puffs up, and when the last one swells into a balloon she makes herself just as round; Oaxaca, Mexico, for 17 March 2028, on a 64x64 LED panel.

The picture. A small courtyard early on a sunny morning: a sea green wall, bright above and in shade below, a vine at one corner, a blue plank door at the other. In front, a wide clay griddle, pale with lime, on stones over a low wood fire, with four rounds of blue maize dough on it. Behind it a cook of about fifty, dark hair in a knot, a violet blouse with the sleeves rolled up and a plain cream apron, pats the next one between two flat hands. A speckled brown hen stands in a patch of sun, away from the fire. Wood smoke leans up across the wall and turns gold where the sun falls through it.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). One tortilla after another gives a small hop and swells into a cushion; each time the hen stretches her neck to see and ducks. The fourth swells and swells until it is a balloon. The cook stops patting and smiles. It is a cushion, wider than high, inside a flat pale rim that never leaves the clay. The hen fluffs up her feathers until she is a cushion of the same size, and for a moment the two stand face to face. The tortilla sinks flat, the hen too, and she turns round and walks off.

How the loop closes. The cook lifts the finished tortilla by its edge with a folded cloth and lays it on the pile; the round she has patted goes on the empty place; a child's hand takes the top one from the pile, so that it stays as high as it was; the cook takes a new ball from the bowl of dough and begins to pat, and it grows wider and thinner up to the next time. The hen comes back the way she left. The new round lies pale on the clay and gets its toasted patches during the next loop, before it swells.

The face. The same scene pressed lower: the cook's head begins at row 26, the smoke stays below row 28 inside the clock's columns, and clock and date stand in the dark text pair on the sunlit part of the wall, one even tone. The tale is the same in both versions.

Facts, each from a page that was read. Mexico Desconocido on the comal: fired clay in the shape of a plate, resting on three or four stones with fire or embers under it, coated with water and lime before its first use so that nothing sticks. CooksInfo: clay ones are up to 35 cm wide, round and thin with a low rim, sinking a little toward the middle. Wikipedia on the corn tortilla: still shaped by hand in many parts of Mexico; about 6 to over 30 cm wide; white, yellow and blue dough. El Universal on San Antonio de la Cal in Oaxaca: the women there grow white, yellow and blue maize, and their large tortillas measure 35 to 45 cm. Seen only as search summaries: that steam shut in between the two sides makes a tortilla swell, after the second turn.

Sizes. The cook's head is 12 rows, about 0.22 m, so about 55 px to the metre there. The griddle is 35 px, about 0.6 m at that scale; a tortilla is 9 to 14 px, 0.16 to 0.25 m; the hen is 18 rows with her neck stretched, about 0.33 m. Her arms keep one length in every pose: two parts of 10 px and the hand in the art, two of 9 on the face. The sizes of cook, griddle and hen were assumed, not found.

Where it departs from them. The griddle is wider than the 35 cm that was read, to carry four rounds. The biggest cushion is about 14 px wide, 0.25 m, and swells higher than most real ones. Nobody turns the tortillas, and three of them stay on the clay for the whole loop, though they would be done and gone. Baking takes far longer than ten seconds. The third stone is hidden behind the fire.

Set here for the series: the ramps mx_wallgreen and mx_bluecorn in a finished picture, and the dark text pair on mx_wallgreen 5.0; `yard`, `vine`, `hearth`, `clay`, `tortilla` with `TOAST`, `cushion` with `MARKS` (any height above its flat rim), `wisp`, `smoke` (gold where the sun crosses it), `cook`, `arm`, `palm`, `hands`, `larder`, `hen` with `BODY`, `NECK` and `LEGS`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'blue-corn-tortillas'
FRAMES, SPEED = 48, 200
META = {"title": "Hot off the Griddle", "category": "creative",
        "description": "Blue corn tortillas puff up one after another on a round clay griddle over a wood fire, in the morning smoke of an Oaxaca courtyard. A passing hen ducks at every puff, and when the last one swells into a balloon she fluffs herself up to exactly the same size. #tortillas #oaxaca #mexico #pixelart"}
# the series' text pairs: dark for hazy mornings, late gold and pale walls; light for dusk, deep shade, fir woods and dim rooms
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'mx_willow': pk.make_ramp(['#0C2832', '#184840', '#38743C', '#78A03C', '#BCCA5C', '#F4F0A4']),
    'mx_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'mx_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'mx_wallblue': pk.make_ramp(['#1A2060', '#28429C', '#3E74C6', '#74A8DC', '#B4D4E4', '#F0F4E8']),
    'mx_wallgreen': pk.make_ramp(['#123A44', '#22665C', '#4A9A74', '#8AC48C', '#C6E0AE', '#F6F6D8']),
    'mx_dune': pk.make_ramp(['#5A4468', '#94727E', '#C8A08A', '#E6C69C', '#F8E4BC', '#FFF8E4']),
    'mx_bluecorn': pk.make_ramp(['#1A1636', '#34305A', '#565684', '#807EA6', '#B0AABE', '#E8DCD2']),
    'mx_clay': pk.make_ramp(['#34182A', '#6E3630', '#A86040', '#CE9062', '#ECC496', '#FFF0D2']),
    # ---- carried over from Italy's opener and through it from earlier series, colours unchanged
    'mx_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'mx_shingle': pk.make_ramp(['#1C2032', '#383E50', '#5E6672', '#8C9290', '#BEBCA8', '#F0E6C6']),
    'mx_plastercream': pk.make_ramp(['#5A4A74', '#967E98', '#C8ACA6', '#E6D0B2', '#F8E8C8', '#FFF9EA']),
    'mx_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'mx_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'mx_ember': pk.make_ramp(['#1C0C18', '#5A1A1C', '#B03A1C', '#EE7A24', '#FEC058', '#FFF4C4']),
    'mx_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'mx_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'mx_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'mx_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mx_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
})
# drawn in quarter steps
FINE = ('mx_wallgreen',)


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

# foot: first row of the ground; head: top row and left column of the cook's head; clay: middle row of the griddle, half its width and depth; hen: the row her feet stand on; sun: rows of the edge between sun and shade on the wall, at the left and right edges
PLAN = {
    True: dict(foot=39, head=(11, 9), clay=(47, 17.2, 6.3), hen=54, sun=(6, 13), stool=38),
    False: dict(foot=46, head=(11, 26), clay=(53, 17.2, 4.6), hen=59, sun=(30, 34), stool=46),
}
CLAY_X = 26.5
_CACHE, _STILL = {}, {}


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def edge(T, on, up, down):
    """Light along the upper edge of a shape and shade along its lower one, in runs, never a lone dot."""
    a, b = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(a & (shifted(a, 1, 0) | shifted(a, -1, 0)), up)
    T.lift(b & (shifted(b, 1, 0) | shifted(b, -1, 0)), down)


def disc(x, y, a, b):
    return ((XX - x) / a) ** 2 + ((YY - y) / b) ** 2 <= 1


# ---- the courtyard
def yard(T, art):
    P = PLAN[art]
    f = P['foot']
    line = np.interp(XX, [0, 63], P['sun'])
    lit = YY < line
    T.put(YY < f, 'mx_wallgreen', whole(np.where(lit, 5.0, 3.0 - .012 * (YY - line)), 2))
    T.put((YY < f) & (np.abs(YY - line) < .8), 'mx_wallgreen', 4.0)
    rough = vn(XX / 6.0, YY / 2.2, 1.0, 5)
    T.lift((YY < f - 4) & ~lit & (YY > line + 1) & (rough > .74), .5)
    T.put((YY >= f - 4) & (YY < f), 'mx_wallgreen', 1.9)                       # a darker painted foot
    T.put(YY == f - 5, 'mx_wallgreen', 3.6)
    # the open doorway at the right edge
    T.put(box(56, 0, 63, f - 1), 'mx_bark', 1.0)
    T.put(box(57, 0, 63, f - 1), 'mx_wallblue', whole(2.6 - 1.2 * np.clip((YY - line) / 24, 0, 1), 2))
    T.put(box(60, 0, 60, f - 1), 'mx_wallblue', 1.0)
    T.put(box(54, 0, 55, f - 1), 'mx_plastercream', 3.0)
    T.put(box(54, 0, 54, f - 1), 'mx_plastercream', 4.0)
    T.put(box(54, f, 63, f), 'mx_plastercream', 3.2)
    # packed earth, in shade, and a patch of sun where the hen walks
    n = vn(XX / 5.0, YY / 1.5, 1.0, 9)
    T.put(YY >= f, 'mx_bark', whole(3.4 + 1.0 * (n - .5) - .03 * (YY - f), 2))
    g = P['hen']
    sun = (YY > f + 1) & (YY < g + 5) & (XX > 43 + (g - YY) * .3)
    T.put(sun, 'mx_dune', whole(4.0 + .9 * (n - .5), 2))


VINE = {True: [(0, 0, 9), (3, 0, 7), (6, 0, 4), (9, 0, 2)], False: [(0, 0, 25), (3, 0, 19), (6, 0, 9)]}


def vine(T, art):
    """A climbing vine hanging in at the upper left corner: overlapping leaves, lit from above."""
    for x, y0, y1 in VINE[art]:
        for i, y in enumerate(range(y0, y1, 2)):
            u = x + round(1.1 * np.sin(y * 1.1 + x))
            v = 5.4 if (i + x) % 3 == 0 else 4.2 if (i + x) % 3 == 1 else 3.0
            T.put(box(u - 1, y, u + 1, y + 1), 'mx_willow', v)
            T.put(box(u, y + 2, u, y + 2), 'mx_willow', v - 1.2)
            T.dot(u - 1, y, 'mx_willow', v + 1.4)


# ---- the fire and the griddle
FIRE = [['......o.......', '..o..oyo...o..', '.oyo.oyyo.oyo.', 'oyyyoyywyoyyyo'],
        ['..............', '.o...oyo..o...', '.oyo.oyyo.oyo.', 'oyyyoyywyoyyyo'],
        ['.......o......', '.....oyo...o..', 'oyo.oyyo..oyo.', 'oyyoyywyyoyyyo'],
        ['..............', '..o..oyo...o..', '.oyooyyo.oyo..', 'oyyyoywyyoyyyo']]


def hearth(T, art, p):
    """Three stones, the embers between them and a few low tongues of flame under the clay."""
    cy, a, b = PLAN[art]['clay']
    lo = int(round(cy + b)) + 1
    T.put(box(11, lo, 42, lo + 7) & disc(26.5, lo + 2, 16, 6.5), 'mx_bark', 1.0)
    k = [0, 0, 1, 1, 2, 2, 3, 3][p % 8]
    y = min(lo + 6, 62)
    T.put(disc(26.5, y, 11, 2.0), 'mx_ember', whole(3.4 + 1.4 * vn(XX / 2.0, YY, 1.0, 3), 2))
    T.sprite(FIRE[k], 20, y - 1, dict(o=('mx_ember', 5.0), y=('mx_ember', 6.4), w=('mx_ember', 7.6)))
    for q, s in (((12, y + 1), (22, y - 1)), ((40, y + 1), (31, y))):         # two sticks pushed in from both sides
        T.put(thick(q, s, 1.0, .8), 'mx_bark', 4.2)
        T.put(thick(s, s, .8, .8), 'mx_ember', 5.0)
    for x, w, h in ((13, 4.2, 3.8), (39.6, 4.4, 3.8)):
        on = disc(x, lo + 3, w, h) & (YY >= lo - 1)
        T.put(on, 'mx_shingle', whole(4.0 - .35 * (YY - lo), 2))
        T.lift(on & (((XX > x + 1) & (x < 20)) | ((XX < x - 1) & (x > 20))), -1.0)


def clay(T, art):
    """The griddle: a wide shallow disc of clay, pale with lime, with a low rim."""
    cy, a, b = PLAN[art]['clay']
    under = disc(CLAY_X, cy + 1.6, a - .4, b + .5) & (YY > cy)
    T.put(under, 'mx_clay', whole(3.4 - .05 * np.abs(XX - CLAY_X), 2))
    T.put(under & (np.abs(XX - CLAY_X) < 9) & (YY > cy + b), 'mx_clay', 4.4)
    top = disc(CLAY_X, cy, a, b)
    T.put(top, 'mx_clay', 6.8)
    ins = disc(CLAY_X, cy + .4, a - 1.6, b - 1.0)
    T.put(ins, 'mx_plastercream', whole(4.4 + 1.0 * (vn(XX / 4.0, YY / 1.6, 1.0, 12) - .5) - .02 * (XX - CLAY_X), 2))
    T.put(ins & ~shifted(ins, 0, 1), 'mx_plastercream', 3.4)
    T.put(top & (YY > cy) & ~shifted(top, 0, -1), 'mx_clay', 7.6)


# ---- the tortillas: column and row beside the griddle's middle, half width, half depth, seed
SPOTS = {'A': (-9.6, .6, 4.9, 1.9, 1), 'B': (-1.6, -2.7, 4.2, 1.5, 2), 'D': (-.4, 2.8, 5.2, 1.7, 3), 'C': (9.4, -.4, 5.4, 1.9, 4)}
# how high each stands, by pose
PUFF = {'B': {0: 5, 1: 3, 2: 1, 3: 0, 29: 1, 30: 3, 31: 5}, 'A': {0: 0, 2: 1, 3: 3, 4: 5, 5: 4, 6: 2, 7: 0}, 'D': {0: 0, 6: 1, 7: 3, 8: 5, 9: 3, 10: 1, 11: 0}, 'C': {0: 0, 9: 1, 10: 3, 11: 4, 12: 5, 13: 6, 14: 7, 18: 4, 19: 2, 20: 0}}
HOP = {'B': 31, 'A': 4, 'D': 8, 'C': 11}


# toasted patches of each round: place in shares of its half width and depth, length less one
TOAST = {1: [(-.55, -.5, 2), (.3, .5, 1), (.45, -.6, 1)], 2: [(.1, -.4, 2), (-.6, .5, 1)], 3: [(-.4, .2, 2)], 4: [(.2, -.5, 2), (-.55, .1, 1), (.3, .72, 1)]}


# the small marks on a swollen one, near its top: place in shares of its half width and height, length
MARKS = {1: [(-.1, .7, 2)], 2: [(.15, .55, 2)], 3: [(-.3, .7, 2)], 4: [(.05, .8, 3), (-.55, .45, 2)]}


def tortilla(T, x, y, a, b, high, seed, raw=0.0, up=0):
    """A round of blue maize dough lying down, or swollen `high` rows into a cushion inside a flat rim that stays on the clay. raw 1: just laid, no toasted spots; up: rows it has hopped."""
    x, y = x, y - up
    if up:
        T.lift(disc(x, y + up + 1, a - .6, b) & T.isa('mx_plastercream'), -1.6)
    else:
        T.lift(disc(x + .8, y + 1, a, b) & T.isa('mx_plastercream'), -1.4)
    if high >= 1:
        cushion(T, x, y, a + max(0, high - 3) * .3, b, high, seed)
        return
    on = disc(x, y, a, b)
    T.put(on, 'mx_bluecorn', whole(5.4 + .4 * raw, 2))
    core = on & shifted(on, 1, 0) & shifted(on, -1, 0) & shifted(on, 0, 1) & shifted(on, 0, -1)
    if raw < 1:                                                                # toasted here and there, browner than the dough
        for i, (u, v, w) in enumerate(TOAST[seed]):
            if raw and i % 2:
                continue
            q, z = round(x + u * a), round(y + v * b * .7)
            T.put(core & box(q, z, q + w, z), 'mx_bark', 4.0)
    T.put(on & (~shifted(on, 0, 1) | ~shifted(on, 1, 0)), 'mx_bluecorn', 7.6)
    T.put(on & ~shifted(on, 0, -1), 'mx_bluecorn', 4.0)


def cushion(T, x, y, a, b, high, seed):
    """A swollen round: the flat rim, a light line all round, and inside it a pillow wider than high, pale and warm on top."""
    y = round(y)
    b = 2.6 if high >= 5 and a > 5.3 else max(b, 1.9)
    rim = np.abs((XX - x) / (a + .5)) ** 2.6 + np.abs((YY - y) / b) ** 2.6 <= 1 if b > 2 else disc(x, y, a + .5, b)
    T.put(shifted(rim, 0, 1) & ~rim & (np.abs(XX - x) < a - 1) & T.isa('mx_plastercream', 'mx_clay'), 'mx_plastercream', 1.8)
    T.put(rim, 'mx_bluecorn', 8.6)
    w = a - .6
    dome = (np.abs((XX - x) / w) ** 2.3 + np.clip((y - YY) / (high + (.7 if w < 5 else .4)), 0, 9) ** 2 <= 1) & (YY <= y) | disc(x, y, w, min(b, 2.3) - .9)
    T.put(rim & ~dome & (shifted(dome, 1, 0) | shifted(dome, -1, 0)), 'mx_bluecorn', 8.0)
    h = np.clip((y - YY) / high, 0, 1)                                         # 0 at the foot, 1 at the top
    side = (XX - x) / w
    T.put(dome, 'mx_bluecorn', whole(5.2 + 3.5 * h - 1.0 * np.clip(side, 0, 1) ** 2 + .4 * (side < -.1), 2))
    foot, tall = y, high
    if high >= 3:
        for u, v, n in MARKS[seed]:
            q, z = round(x + u * w), round(foot - v * tall)
            T.put(dome & shifted(dome, 0, 1) & box(q, z, q + n - 1, z), 'mx_bark', 5.4)


def wisp(im, x, y, tall, p, seed, much):
    """A thin curl of steam that leans and thins as it goes up from row y."""
    u = (y - YY) / tall
    mid = x + .9 * np.sin(4 * u + seed + np.pi * p / 8) + 1.5 * u
    k = np.clip(1.5 - np.abs(XX - mid), 0, 1) * np.clip(1 - u, 0, 1) * (u >= 0)
    k = np.round(k * 4) / 4 * much
    im += (np.array(rgb('#F2EEDC'), float) - im) * k[..., None]


def smoke(im, art, p):
    """Wood smoke: one slow column from the back of the hearth; blue in the shade, gold where the sun falls through it."""
    P = PLAN[art]
    foot = P['clay'][0] - P['clay'][2]
    t = 2 * np.pi * p / BEATS
    u = (foot - YY) / 40.0
    mid = 39.5 + (11.0 * u if art else 26.0 * u) + (1.0 + 1.6 * u) * np.sin(6.0 * u - t)
    half = 2.4 + 7.0 * u
    k = np.clip(1.3 - np.abs(XX - mid) / half, 0, 1) * np.clip(u * 8, 0, 1)
    k *= .72 + .28 * np.sin(XX / 2.4 + 9 * u - 2 * t)
    if not art:
        k *= np.clip((YY - 28) / 5.0, 0, 1)
    k = np.round(np.clip(k, 0, 1) * 6) / 6 * .5
    beam = np.clip(1.6 - np.abs((XX - 47) + (YY - foot + 14) * .8) / 5.0, 0, 1)
    c = np.array(rgb('#9DB0B4'), float) + (np.array(rgb('#FFF0C4'), float) - np.array(rgb('#9DB0B4'), float)) * np.round(np.maximum(beam, YY < np.interp(XX, [0, 63], P['sun'])) * 4)[..., None] / 4
    im += (c - im) * k[..., None]


# ---- the cook, about fifty, in profile, looking right: hair tied back in a knot
def skin(v):
    return dict(s=('mx_skin', v), l=('mx_skin', v + .5), S=('mx_skin', v - .5), n=('mx_skin', v + .7), m=('mx_skin', v - 1.0), k=('mx_skin', v - .6), e=('mx_hair', 0))


HEAD = ['....hhhhh..',
        '...hhHHhhh.',
        '..hhhhhhhh.',
        'hhhhhhhsss.',
        'hHhhhhssss.',
        'hhhhhSssss.',
        '.hhhSsssel.',
        '....Sssssln',
        '....Ssssss.',
        '....sssmms.',
        '....ssssss.',
        '.....SSsss.']
COOK = dict(skin(4.2), h=('mx_hair', .6), H=('mx_hair', 2.2))
BLOUSE, APRON, BARE = ('mx_jacaranda', 4.0), ('mx_paint_cream', 6.0), ('mx_skin', 4.4)
EYES = {0: 'down', 12: 'on', 19: 'down', 27: 'down'}
MOOD = {0: 'glad', 10: 'flat', 14: 'glad', 24: 'flat', 29: 'glad'}


def cook(T, art, p):
    x, y = PLAN[art]['head']
    f = int(PLAN[art]['clay'][0])
    n = y + 12
    on = poly([(x - 2, f), (x - 1.5, n + 5), (x + 1, n + 1), (x + 4, n - .5), (x + 10, n - .5), (x + 13, n + 2), (x + 14, n + 6), (x + 14.5, f)])
    T.put(on, BLOUSE[0], whole(BLOUSE[1] - .9 * (XX < x + 1) + .8 * (on & ~shifted(on, -1, 0)) + .7 * (on & ~shifted(on, 0, 1)), 2))
    T.put(poly([(x + 6, n + 4), (x + 13, n + 4), (x + 14.5, f), (x + 5, f)]), *APRON)
    T.put(poly([(x + 6, n + 4), (x + 7, n + 4), (x + 6, f), (x + 5, f)]), APRON[0], APRON[1] - 1.4)
    T.put(box(x + 7, n, x + 7, n + 3), *APRON)
    r = [list(q) for q in HEAD]
    eye, mood = at_pose(EYES, p), at_pose(MOOD, p)
    if eye == 'down':
        r[5][8] = 'k'
    if mood == 'glad':
        r[8][6], r[9][6], r[9][7] = 'm', 'S', 'm'
    T.sprite([''.join(q) for q in r], x, y + 11, COOK)


LONG = {True: 10.0, False: 9.0}                                                # her upper arm, and her forearm to the wrist: the same in every pose


def arm(T, a, c, long, dim=0.0):
    """An arm of one length from the shoulder a toward the wrist c, the elbow low where it bends: a sleeve rolled up to the elbow with its cuff, then the bare forearm. Returns the elbow and the wrist it reaches."""
    a, c = np.array(a, float), np.array(c, float)
    d = np.hypot(*(c - a))
    if d > 2 * long - .2:
        c = a + (c - a) * (2 * long - .2) / d
        d = 2 * long - .2
    u = (c - a) / d
    side = np.array([-u[1], u[0]]) * (1 if u[0] >= 0 else -1)
    b = (a + c) / 2 + side * np.sqrt(long ** 2 - d * d / 4)
    low = thick(b, c, 1.6, 1.1)
    T.put(low, BARE[0], BARE[1] - dim)
    edge(T, low, .5, -.8)
    up = thick(a, b, 2.3, 1.9)
    T.lift(shifted(up, -1, 0) & ~up & T.isa(BLOUSE[0]), -.9)
    T.put(up, BLOUSE[0], BLOUSE[1] + .4 - dim)
    edge(T, up, .8, -1.2)
    v = (c - b) / long
    T.put(thick(b + v * 1.4, b + v * 1.8, 1.8, 1.8), BLOUSE[0], BLOUSE[1] + 2.4 - dim)
    return b, c


def palm(T, x, y, over, dim=0.0, thumb=True):
    """A flat hand from the side. over: palm down, its heel at (x, y), filled, a thumb under the near end; else palm up, seven long, from (x, y)."""
    v = BARE[1] + .3 - dim
    if over:
        T.sprite(['.llll.', 'ssssss', 'ssSSS.', '.tt...'], x, y + 2, dict(l=('mx_skin', v + .6), s=('mx_skin', v), S=('mx_skin', v - .7), t=('mx_skin', v - .2)))
        return
    T.sprite(['.t.....' if thumb else '.......', 'sssssss', '.sSSs..'], x, y + 1, dict(s=('mx_skin', v), S=('mx_skin', v - .8), t=('mx_skin', v - .3)))


def fist(T, x, y, right):
    """A hand that holds something: four by four, the thumb on top."""
    v = BARE[1] + .4
    T.sprite(['.st.', 'ssss', 'ssss', '.SS.'], round(x) - (0 if right else 3), round(y) + 2, dict(s=('mx_skin', v), S=('mx_skin', v - .8), t=('mx_skin', v + .5)), not right)


# the dough in her hands, by pose: half width and half height; None: none there
DOUGH = {0: (3.2, 1.7), 3: (3.8, 1.4), 6: (4.4, 1.1), 9: (5.0, .9), 25: None, 28: (2.1, 2.1), 30: (2.6, 1.9)}
PATS = {0: 0, 1: 3, 2: 3, 3: 0, 4: 3, 5: 3, 6: 0, 7: 3, 8: 3, 9: 0, 10: 3, 11: 3, 12: 3, 18: 3, 19: 3, 28: 2, 29: 0, 30: 3, 31: 3}
HANDS = {0: 'pat', 19: 'reach', 20: 'lift', 21: 'mid', 22: 'over', 23: 'laid', 24: 'home', 25: 'put', 26: 'dip', 28: 'pat'}


def spot(art, k):
    cy = PLAN[art]['clay'][0]
    dx, dy, a, b, seed = SPOTS[k]
    return CLAY_X + dx, cy + dy * (1 if art else .8), a, b, seed


def hands(T, art, p):
    """Both arms with what they hold."""
    x, y = PLAN[art]['head']
    n, long = y + 12, LONG[art]
    do = at_pose(HANDS, p)
    back = 13 <= p <= 18                                                       # drawn back a little at the sight of the balloon
    hx, hy = x + 18 - back, n + (8 if art else 5) - back                  # where the dough is patted
    near, far = (x + 3, n + 4), (x + 11, n + 3)
    d = at_pose(DOUGH, p)
    cx, cy, a, b, seed = spot(art, 'C')
    stool = PLAN[art]['stool']
    lift = at_pose(PATS, p) if do == 'pat' else 4
    if do == 'put':
        arm(T, far, (cx - 8, cy - 7), long, .4)
        tortilla(T, cx, cy - 5, a, b, 0, seed, 1.0)
        palm(T, round(cx) - 7, round(cy) - 8, True, .4)
    else:
        arm(T, far, (hx, hy + 1), long, .4)
        palm(T, hx, hy + 1, False, .4, not d)
        if d:
            o = (np.abs((XX - hx - 4) / (d[0] + .4)) ** 3 + np.abs((YY - hy + d[1] - .4) / (d[1] + .4)) ** 3) <= 1
            T.put(o, 'mx_bluecorn', 6.0)
            T.put(o & ~shifted(o, 0, 1), 'mx_bluecorn', 7.8)
            if d[1] > 1.2:
                T.put(o & ~shifted(o, 0, -1), 'mx_bluecorn', 4.6)
    if do == 'pat':                                                            # the near hand comes down on it from above
        top = int(hy - 2 * d[1] - lift)
        arm(T, near, (hx + 1, top), long)
        palm(T, hx + 1, top, True)
        return
    q = {'reach': (cx - 9, cy - 4), 'lift': (cx - 11, cy - 8), 'mid': (x + 11, n + (11 if art else 7)), 'over': (x + 2, n + (11 if art else 7)), 'laid': (10, stool - 5), 'home': (x + (9 if art else 6), n + (12 if art else 8)), 'put': (x + (9 if art else 6), n + (12 if art else 8)), 'dip': (10, stool + (6 if art else 5))}[do]
    right = do in ('reach', 'lift', 'mid', 'home', 'put')
    way = 1 if right else -1
    if do in ('lift', 'mid', 'over'):
        tortilla(T, q[0] + way * (3 + a), q[1] + (do != 'lift'), a, b, 0, seed)
    if do in ('reach', 'lift'):
        T.put(box(x + 6, n + 2, x + 13, n + (11 if do == 'lift' and art else 9)), *BLOUSE)
    _, w = arm(T, near, q, long)
    fist(T, w[0], w[1], right)
    if do in ('reach', 'lift'):                                                # a folded cloth between fingers and hot edge
        u, v = round(w[0]) + 3, round(w[1]) + (do == 'reach')
        T.put(box(u, v, u + 2, v + 1), 'mx_paint_yellow', 6.6)


# ---- stool with the cloth and its pile, the bowl of dough, the child's hand
def larder(T, art, p):
    y = PLAN[art]['stool']
    T.put(box(0, y, 10, y + 1), 'mx_haywood', 5.4)
    T.put(box(0, y + 1, 10, y + 1), 'mx_haywood', 3.4)
    T.put(box(8, y + 2, 9, y + 9), 'mx_haywood', 2.8)
    more = 23 <= p < 26
    T.put(poly([(-1, y - 2), (12, y - 3), (11, y), (12, y + 5), (9, y + 3), (4, y + 2), (-1, y + 3)]), 'mx_paint_yellow', 6.4)          # the cloth, its corners hanging
    T.put(box(0, y - 1, 10, y - 1) | box(8, y, 8, y + 2) | box(3, y, 3, y + 1), 'mx_paint_yellow', 5.0)
    for i in range(4 + more):
        v = y - 2 - i
        T.put(box(0, v, 9 - (i % 2), v), 'mx_bluecorn', (3.4, 5.6)[i % 2])
    T.put(box(0, y - 6 - more, 7, y - 6 - more), 'mx_bluecorn', 7.0)
    # the bowl
    b = y + (9 if art else 8)
    T.put(disc(4, b + 1, 6.6, 6.4) & (YY >= b) & (YY < b + 6), 'mx_clay', whole(4.6 - .35 * (YY - b), 2))
    T.put(disc(4, b - .5, 4.8, 3.0) & (YY < b), 'mx_bluecorn', 5.6)
    T.put(box(1, b - 3, 5, b - 3), 'mx_bluecorn', 7.0)
    T.put(box(-1, b, 10, b), 'mx_clay', 6.6)
    s = {24: 0, 25: 4, 26: 3, 27: -1}.get(p)
    if s is not None:                                                          # the child's hand from the left edge
        v = y - 9
        if p > 25:                                                             # folded over once
            T.put(disc(s + 3.5, v + 1.5, 3.6, 2.2) & (YY <= v + 2), 'mx_bluecorn', 5.6)
            T.put(box(s + 1, v + 2, s + 6, v + 2), 'mx_bluecorn', 7.4)
        T.put(box(0, v - 1, s, v + 1), 'mx_wallpink', 4.6)
        T.put(box(s, v - 1, s, v + 1), 'mx_wallpink', 7.0)
        T.put(box(s + 1, v - 1, s + 3, v) | box(s + 1, v + 1, s + 2, v + 1), 'mx_skin', 5.2)


# ---- the hen
BODY = ['...........tt..',
        '..........tTTt.',
        '..bb.....tTTtt.',
        '.bbbbbbbbbtTt..',
        'lbbbbwwwwwbtt..',
        'lbobwwowwowb...',
        'lbbbwowwowwb...',
        '.lbobwwwwwbb...',
        '..lbbbobbbb....',
        '...dddddd......']
LEGS = {0: ['....y..y.......', '....y..y.......', '...yy.yy.......'], 1: ['....y...y......', '...y.....y.....', '..yy....yy.....'], 2: ['.....yy........', '.....yy........', '....yyy........']}
NECK = {'up': ['.rrr...', '.bbbr..', 'gbebb..', '.bbbb..', '.rbbb..', '..bbb..', '..bbbb.', '..bbbbb'],
        'high': ['.rrr...', '.bbbr..', 'gbebb..', '.bbbb..', '.rbbb..', '..bbb..', '..bbb..', '..bbb..', '..bbbb.', '..bbbb.', '..bbbbb'],
        'duck': ['.rrr.....', '.bbbr....', 'gbebbb...', '.bbbbbbb.', '.rbbbbbbb']}
PEN = dict(b=('mx_varnish', 3.6), l=('mx_varnish', 5.4), w=('mx_varnish', 2.8), o=('mx_paint_cream', 6.0), d=('mx_varnish', 2.0), t=('mx_hair', 1.4), T=('mx_hair', 3.0), y=('mx_paint_yellow', 4.2), g=('mx_paint_yellow', 5.4), r=('mx_cloth_red', 4.8), e=('mx_hair', 0))
HEN_X = {0: 47, 21: 50, 22: 54, 23: 59, 24: 64, 26: 62, 27: 58, 28: 54, 29: 51, 30: 48, 31: 47}
HEN = {0: 'high', 1: 'duck', 3: 'high', 5: 'duck', 7: 'high', 9: 'duck', 10: 'high', 12: 'puff1', 13: 'puff2', 14: 'round', 18: 'puff1', 19: 'up', 26: 'up', 31: 'high'}


def hen(T, art, p):
    g, x, do = PLAN[art]['hen'], at_pose(HEN_X, p), at_pose(HEN, p)
    if x > 63:
        return
    away = 20 <= p < 26
    walk = at_pose({0: 0, 21: 1, 22: 2, 23: 1, 24: 0, 26: 2, 27: 1, 28: 2, 29: 1, 30: 2, 31: 0}, p)
    T.lift(box(x + 2, g, x + 12, g + 1) & T.isa('mx_dune'), -1.6)
    T.sprite(LEGS[walk], x, g, PEN, away)
    if do in ('puff1', 'puff2', 'round'):
        r = {'puff1': 4.4, 'puff2': 5.4, 'round': 6.4}[do]
        flat = r * .86                                                         # a cushion like the tortilla's, a little wider than high
        cx, cy = x + 7, g - 2 - int(flat)
        T.sprite(['..tt', '.tTt', 'tTtt', 'tTt.'], round(cx + r - 1), int(cy), PEN)
        on = disc(cx, cy, r, flat)
        T.put(on, 'mx_varnish', whole(3.9 - .22 * (YY - cy), 2))
        T.put(on & ~shifted(on, 0, 1), 'mx_varnish', 6.0)
        for u, v in ((0, -3), (3, -4), (2, -1), (5, 0), (-1, 1), (4, 2), (1, 3), (-2, 4)):
            T.dot(cx + u * r / 6.5, cy + v * flat / 6.5, 'mx_paint_cream', 6.0)
        T.sprite(['.rrr.', '.bbbr', 'gbebb', '.bbbb', '.rbb.'], x - 1, cy - int(flat) + 5, PEN)
        return
    T.sprite(BODY, x, g - 3, PEN, away)
    N_ = NECK[do]
    if do == 'duck':
        T.sprite(N_, x - 3, g - 7, PEN)
    else:
        T.sprite(N_, x + (9 if away else -1), g - 8, PEN, away)


# ---- a frame
def still(art):
    if art not in _STILL:
        T = Tones()
        yard(T, art)
        vine(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    still(art).lay(im)
    smoke(im, art, p)
    T = Tones()
    base = still(art)
    hen(base, art, p)
    old = still(art)
    d = (base.step != old.step) | (base.name != old.name)                      # the hen and her shadow stand before the smoke
    tmp = im.copy()
    base.lay(tmp)
    im[d] = tmp[d]
    cook(T, art, p)
    larder(T, art, p)
    over = at_pose(HANDS, p) in ('reach', 'lift', 'put')                       # her arm goes out above the griddle
    if not over:
        hands(T, art, p)
    hearth(T, art, p)
    clay(T, art)
    for k in 'BACD':
        x, y, a, b, seed = spot(art, k)
        if k == 'C' and 20 <= p < 26:
            continue
        raw = 0.0 if k != 'C' or 9 <= p < 26 else 1.0 if p >= 26 or p < 4 else .5
        tortilla(T, x, y, a, b, at_pose(PUFF[k], p) * (1 if art or k == 'C' else .8), seed, raw, int(p == HOP[k]))
    if over:
        hands(T, art, p)
    T.lay(im)
    for k, q in (('B', 0), ('A', 5), ('D', 9), ('C', 14), ('C', 16)):          # a breath of steam where one has just swollen
        x, y, a, b, seed = spot(art, k)
        if q <= p <= q + 1:
            wisp(im, x + (4 if k == 'C' else 1), y - 1 - at_pose(PUFF[k], p), (8 if k == 'C' else 5) if art else 5 if k == 'C' else 2, p, seed, .6)
    return im


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'hot off the griddle')


if __name__ == '__main__':
    skies = {'wall in the sun': [(y, pk.shade('mx_wallgreen', 5.0)) for y in (0, 14, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
