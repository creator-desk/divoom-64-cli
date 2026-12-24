"""copper-canyon-rail: a small train comes out of a tunnel onto a ledge high in the Copper Canyon, passengers leaning from the open window; Chihuahua, Mexico, for 17 March 2029, on a 64x64 LED panel.

The picture. At the left a rust-red wall with a rough tunnel mouth, seen from the side, so that it is a tall narrow opening with a lit rim. A thin ledge carries the track to the right edge, and rock hangs under it only at the left: above and below the ledge the canyon opens. Six spurs come down by turns from the right and from the left toward a thread of river, green on their backs, rust on their cut faces, with a mesa line behind them; each is hazier than the one before it and hazier at its foot than at its crest. The sun is low at the right, so the spurs of the left side are lit and those of the right side lie in shade, with a lit rib here and there. A small engine and one open coach, cream above and violet below, run on the ledge. At the long window without glass: a man in a straw hat and a blue shirt, a child in yellow, a grey-haired woman in green.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A lamp shows in the dark, the engine comes out, then the passengers one after another. The woman shades her eyes against the sun and then points down into the drop. The child looks down where she points, and takes hold of the man's sleeve. The train gathers speed, the wind gets under the brim of the hat, and the man claps a hand on it just in time. The woman puts a hand to her hair too, and so does the child, who has no hat to lose. Then all elbows are back on the sill and the train runs on.

How the loop closes. The train leaves along the ledge by the right edge; for a moment there is only the canyon. Then the next lamp comes up in the tunnel and the next train eases out, as the first one did. Nothing goes backward and nobody is lost.

The face. Clock and date stand on plain sky, dark text pair. The ledge lies seven rows lower than in the art version, the roof of the coach on row 29, and the wall ends at the left of the digits, so nothing changes at x 10-54 above row 28. The canyon begins on row 24, under the date.

Moving without a flash. The coach and the engine are drawn in tones within about 20 L* of the hazy canyon behind them, the shade inside the coach within about 20 L* of skin and clothes, and the window posts are violet, not cream. With a dark inside and cream posts 11% of the panel jumped 20 L* in a step; now it is under 5%.

Facts, each from a page that was read. Wikipedia on the canyon: six distinct canyons, walls of a copper and green colour, Douglas fir on the high plateaus, oak below. MexConnect: depths greater than 6000 feet. Wikipedia on the railway: 37 bridges and 86 tunnels, standard gauge, highest point about 2400 m. Wikipedia on the loading gauge: a North American passenger car 25.9 m long and 4.42 m high. Railway Association of Canada, Standard Respecting Railway Clearances: a tunnel at least 6.7 m high above the rail and 4.9 m wide.

Sizes. The coach is 24 px high for 4.42 m, 5.4 px to the metre. At that scale its length would be 141 px: it is 39, a toy's proportions. The tunnel is 30 px high, 5.6 m, lower than the standard asks. The passengers are at another scale: a head of 8 rows for about 0.25 m is 32 px to the metre, six times the coach's, or they could not be people with arms. The canyon has no scale in common with the train: its 1800 m stand in about 55 rows.

Where it departs from the place. No page read describes a coach with an open window there; the window is the plan's. It is drawn long and without glass, so that the faces show. The colours, the engine and the coach are invented. The rock under the ledge is cut away more than rock would stand, to show the drop.

Set here: the ramps mx_ridgegreen, mx_ridgerust and mx_trainviolet, and mx_workhat from Blue Agave; the dark text pair on the blue part of mx_lateafternoon; `spur`, `river`, `wall`, `mouth`, `jamb`, `pine`, `passengers`, `arm`, `coach`, `engine`, `train`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'copper-canyon-rail'
FRAMES, SPEED = 48, 200
META = {"title": "Copper Canyon", "category": "nature",
        "description": "A small train eases out of a tunnel onto a ledge high in Mexico's Copper Canyon, green and rust ridges folding away below. Three passengers lean from the open window; then a gust takes hold of a hat, and three hands go up to three heads. "
                       "#coppercanyon #mexico #pixelart"}
# the series' text pair for pale skies
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'mx_lateafternoon': pk.make_ramp(['#3C5A9C', '#6C8ABC', '#A8B2C2', '#E2C6A4', '#F8DEA4', '#FFF2CC']),
    'mx_willow': pk.make_ramp(['#0C2832', '#184840', '#38743C', '#78A03C', '#BCCA5C', '#F4F0A4']),
    'mx_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'mx_wallblue': pk.make_ramp(['#1A2060', '#28429C', '#3E74C6', '#74A8DC', '#B4D4E4', '#F0F4E8']),
    'mx_ridgegreen': pk.make_ramp(['#14283C', '#1E4644', '#3C6A48', '#7A9448', '#BCBC66', '#F0E4A4']),
    'mx_ridgerust': pk.make_ramp(['#2C1838', '#642C3C', '#A04C34', '#D47C44', '#F0B276', '#FFE4B8']),
    'mx_trainviolet': pk.make_ramp(['#20163C', '#42286C', '#6C46A0', '#9C78C8', '#CCB2E4', '#F4E8F8']),
    'mx_workhat': pk.make_ramp(['#4A2E38', '#8E6240', '#C89A54', '#ECCA7C', '#FCE6AC', '#FFF8DC']),
    # ---- carried over from Italy's opener and through it from earlier series, colours unchanged
    'mx_shingle': pk.make_ramp(['#1C2032', '#383E50', '#5E6672', '#8C9290', '#BEBCA8', '#F0E6C6']),
    'mx_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'mx_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'mx_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'mx_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'mx_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'mx_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'mx_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
})
# drawn in quarter steps
FINE = ('mx_lateafternoon',)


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

# rail: the row the wheels stand on; spurs: from the farthest to the nearest, coming down by turns from the right and from the left: the crest as (column, row), sun: whether its side faces the
# sun at the right, folds: spines p and gullies v by column, haze: how much of the air's colour lies on it at its crest and at its foot, cut: rows of bare rock under the crest
PLAN = {
    True: dict(rail=46, sky=[(0, 3.4), (5, 5.0), (12, 7.0), (18, 7.6)], jamb=7, spurs=[
        dict(crest=[(0, 9), (22, 9), (24, 8), (34, 8), (36, 10), (45, 10), (48, 8), (56, 8), (58, 10), (63, 10)], sun=False, folds=[(31, 'p'), (34, 'v'), (54, 'p'), (56, 'v')], haze=(.72, .86), cut=(0, 2)),
        dict(crest=[(20, 24), (36, 21), (41, 17), (46, 15), (49, 12), (57, 11), (63, 9)], sun=False, folds=[(47, 'p'), (50, 'v'), (57, 'p'), (61, 'v')], haze=(.50, .80), cut=(1, 4)),
        dict(crest=[(0, 9), (18, 13), (24, 13), (27, 17), (32, 18), (35, 23), (41, 27), (47, 31)], sun=True, folds=[(24, 'v'), (28, 'p'), (34, 'v'), (37, 'p')], haze=(.36, .74), cut=(1, 5)),
        dict(crest=[(26, 42), (36, 37), (41, 32), (46, 30), (49, 24), (53, 23), (55, 19), (63, 17)], sun=False, folds=[(44, 'p'), (48, 'v'), (54, 'p'), (58, 'v')], haze=(.24, .66), cut=(1, 6)),
        dict(crest=[(0, 24), (18, 26), (23, 27), (26, 31), (31, 32), (34, 38), (40, 43), (44, 49), (50, 55)], sun=True, folds=[(23, 'v'), (27, 'p'), (33, 'v'), (36, 'p')], haze=(.14, .60), cut=(1, 7)),
        dict(crest=[(36, 64), (42, 57), (46, 52), (51, 48), (54, 40), (58, 38), (60, 33), (63, 32)], sun=False, folds=[(49, 'p'), (53, 'v'), (59, 'p'), (62, 'v'), (67, 'p'), (68, 'v')], haze=(.10, .50), cut=(2, 8)),
        dict(crest=[(0, 50), (22, 52), (28, 53), (32, 58), (37, 60), (41, 66)], sun=True, folds=[(27, 'v'), (31, 'p')], haze=(.12, .40), cut=(9, 5)),
    ]),
    False: dict(rail=53, sky=[(0, 2.6), (12, 3.2), (24, 5.0), (32, 7.0)], jamb=7, spurs=[
        dict(crest=[(0, 25), (22, 25), (24, 24), (34, 24), (36, 26), (45, 26), (48, 24), (56, 24), (58, 26), (63, 26)], sun=False, folds=[(31, 'p'), (34, 'v'), (54, 'p'), (56, 'v')], haze=(.72, .86), cut=(0, 2)),
        dict(crest=[(20, 36), (36, 34), (41, 31), (46, 30), (49, 27), (57, 27), (63, 25)], sun=False, folds=[(47, 'p'), (50, 'v'), (57, 'p'), (61, 'v')], haze=(.50, .80), cut=(1, 4)),
        dict(crest=[(0, 25), (14, 27), (22, 28), (26, 31), (32, 32), (35, 36), (41, 39), (47, 42)], sun=True, folds=[(24, 'v'), (28, 'p'), (34, 'v'), (37, 'p')], haze=(.36, .74), cut=(1, 5)),
        dict(crest=[(26, 52), (36, 47), (41, 43), (46, 41), (49, 36), (53, 35), (55, 32), (63, 31)], sun=False, folds=[(44, 'p'), (48, 'v'), (54, 'p'), (58, 'v')], haze=(.22, .64), cut=(1, 6)),
        dict(crest=[(0, 38), (18, 39), (23, 40), (26, 43), (31, 44), (34, 49), (40, 53), (44, 58), (50, 63)], sun=True, folds=[(23, 'v'), (27, 'p'), (33, 'v'), (36, 'p')], haze=(.14, .56), cut=(1, 7)),
        dict(crest=[(38, 68), (44, 62), (50, 57), (54, 50), (58, 48), (60, 43), (63, 42)], sun=False, folds=[(50, 'p'), (54, 'v'), (59, 'p'), (62, 'v'), (67, 'p'), (68, 'v')], haze=(.10, .46), cut=(2, 8)),
        dict(crest=[(0, 57), (22, 57), (28, 58), (33, 62), (38, 66)], sun=True, folds=[(27, 'v'), (31, 'p')], haze=(.12, .36), cut=(9, 5)),
    ]),
}
AIR = '#C6B6CC'                                                               # the colour of the haze


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def stack(T, B, on=None):
    """Lay the painted pixels of B over T, keeping ramp and step."""
    m = B.step >= 0 if on is None else (B.step >= 0) & on
    for i, n in enumerate(B.names):
        k = m & (B.name == i)
        if k.any():
            T.put(k, n, B.step)


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - ax - t * dx, YY - ay - t * dy) <= r


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; side 1 bends it below the line of a reach to the right."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


# ---- the canyon
def spur(im, R, seed):
    """One spur of the canyon's sides, coloured straight onto im. Its crest comes down from one side toward the river; spines (p) and gullies (v) run down from the crest, and what lies right of a
    spine is in the sun, what lies right of a gully in shade. Green on its back, a rust cut face under the crest; the air lies over it, thicker toward its foot."""
    T = Tones()
    xs, ys = [c[0] for c in R['crest']], [c[1] for c in R['crest']]
    crest = np.round(np.interp(XX, xs, ys, left=99, right=99) + 1.0 * (vn(XX / 1.9, 0 * XX, 1.0, seed) - .5))
    on = YY >= crest
    d = YY - crest
    way = 1 if R['sun'] else -1
    lit = np.full((N, N), R['sun'])
    near = np.full((N, N), -99.0)
    for i, (x, k) in enumerate(R['folds']):
        y = np.interp(x, xs, ys)
        line = x + way * .34 * (YY - y) + 2.2 * (vn(0 * XX + i * 7, YY / 3.4, 1.0, seed + 5) - .5) * np.clip((YY - y) / 3, 0, 1)
        m = (XX >= line) & (line > near)
        near[m] = line[m]
        lit[m] = k == 'p'
    grain = vn(XX / 1.5, YY / 2.6, 1.0, seed + 9) - .5
    a, b = R['cut']
    rock = (d >= a + 1.6 * (vn(XX / 3.0, 0 * XX, 1.0, seed + 11) - .3)) & (d <= b + 3 * (vn(XX / 2.4, 0 * XX, 1.0, seed + 12) - .5))
    T.put(on, 'mx_ridgegreen', np.where(lit, 6.0, 2.2) + 1.0 * grain)
    T.put(on & rock, 'mx_ridgerust', np.where(lit, 6.2, 2.8) + 1.6 * grain)
    T.lift(on & (d == 0) & lit, 1.0)
    own = im.copy()
    T.lay(own)
    h = np.round(np.interp(d, [0, 14], R['haze']) * 16) / 16
    im[on] = (own + (np.array(rgb(AIR), float) - own) * h[..., None])[on]


def river(im, art):
    """A thread of river at the bottom of the drop, in two bends."""
    pts = [(45, 57), (42, 59), (41, 61), (41, 63)] if art else [(46, 61), (43, 62), (42, 63)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0))
        for i in range(n + 1):
            im[round(y0 + (y1 - y0) * i / n), round(x0 + (x1 - x0) * i / n)] = rgb('#C8E0DC')


# ---- the wall, the tunnel and the ledge
def mouth(art):
    """The dark of the tunnel: tall, rough, leaning; we see it from the side, so it is narrow."""
    r = PLAN[art]['rail']
    return poly([(6, r + 1), (6, r - 25), (8, r - 29), (11, r - 30.5), (13.5, r - 28), (15, r - 23), (15.6, r - 15), (17, r - 9), (17, r + 1)])


def wall(T, art):
    """The red wall with its lit side toward the sun, and the ledge: a shelf of rock standing out over the drop."""
    r = PLAN[art]['rail']
    top = -1 if art else 14
    edge = np.interp(YY, [top, top + 6, r - 32, r - 26, r - 14, r], [8, 12, 17, 18, 19, 21] if art else [5, 8, 11, 18, 19, 21]) + 2.2 * (vn(0 * XX, YY / 2.6, 1.0, 71) - .5)
    crown = top + np.round(.25 * XX + 2.5 * (vn(XX / 2.6, 0 * XX, 1.0, 72) - .5))
    on = (XX <= edge) & (YY >= crown) & (YY <= r + 1)
    joint = vn(XX / 2.4 + YY / 9.0, YY / 5.5, 1.0, 73) - .5
    face = XX > edge - 5
    T.put(on, 'mx_ridgerust', np.where(face, 6.2, 3.2) + 2.4 * joint)
    under = r + 2 + np.interp(XX, [0, 14, 20, 27, 36, 48, 63], [30, 24, 11, 7, 5, 4, 4] if art else [30, 14, 7, 5, 4, 3, 3]) + 2.4 * (vn(XX / 2.3, 0 * XX, 1.0, 74) - .5)
    shelf = (YY >= r + 1) & (YY <= under)
    deep = (YY - r - 1) / np.maximum(under - r, 1)
    T.put(shelf, 'mx_ridgerust', 5.4 - 3.0 * deep + 2.0 * (vn(XX / 2.0 + 30, YY / 4.0, 1.0, 75) - .5))
    T.put((YY == r + 1), 'mx_greystone', 5.4)
    T.put((YY == r + 1) & (np.mod(XX, 7) < 2), 'mx_bark', 2.4)
    T.put(YY == r, 'mx_shingle', 7.0)
    hole = mouth(art)
    rim = (shifted(hole, 1, 0) | shifted(hole, 0, -1) | shifted(hole, 1, -1)) & ~hole & (YY < r)
    T.put(rim, 'mx_ridgerust', 7.6)
    T.put(hole & (YY < r), 'mx_ridgerust', .6)


def jamb(T, art):
    """The near side of the tunnel mouth, in front of the train."""
    r = PLAN[art]['rail']
    edge = PLAN[art]['jamb'] + 1.6 * (vn(0 * XX, YY / 3.0, 1.0, 76) - .5)
    on = (XX <= edge) & (YY <= r + 2) & (YY > r - 27)
    T.put(on, 'mx_ridgerust', 3.4 + 2.0 * (vn(XX / 2.4 + YY / 9.0, YY / 5.5, 1.0, 73) - .5))
    T.put(on & (XX > edge - 1), 'mx_ridgerust', 5.4)


TREES = {True: [(24, 63, 1), (28, 62, 0), (58, 38, 0), (61, 34, 0)], False: [(4, 18, 1), (61, 43, 0), (57, 48, 0)]}
PINES = (['.a.', 'da.', 'daa', 'dda'], ['..a..', '.da..', '.daa.', 'ddaa.', '.ddaa', 'dddaa', '..t..'])


def pine(T, x, foot, size):
    """A small pine, dark, lit from the right."""
    T.sprite(PINES[size], x - 1 - size, foot, dict(a=('mx_ridgegreen', 4.6), d=('mx_ridgegreen', 1.8), t=('mx_bark', 3.0)))


# ---- the passengers. Letters: h hair, H lit hair, s skin, l a soft nose from the front, n nose in profile, m mouth, k corner of a smile, e eye
def ink(skin, hair):
    return dict(h=('mx_hair', hair), H=('mx_hair', hair + 1.2), s=('mx_skin', skin), l=('mx_skin', skin + .5), n=('mx_skin', skin + .7), m=('mx_skin', skin - .9), k=('mx_skin', skin - .6), e=('mx_hair', 0))


SIDE = ['.hhhh..',
        'hhHHhh.',
        'hhhhss.',
        'hhhsss.',
        'hhsses.',
        'hhssssn',
        '.hsmms.',
        '..ssss.']
BUN = ['...hhhh..',
       '..hhHHhh.',
       '..hhhhss.',
       'hhhhhsss.',
       'hHhhsses.',
       'hhhssssn.',
       '..hsmms..',
       '...ssss..']
FRONT = ['.hhhhh.',
         'hhHHhhh',
         'hsssssh',
         'hsssssh',
         'hsesesh',
         'ssslsss',
         '.ssmms.',
         '..sss..']
CHILD_SIDE = ['.hhhh..',
              'hhHHhh.',
              'hhhhss.',
              'hhsses.',
              'hhssssn',
              '.ssmms.',
              '..sss..']
WOMAN, CHILD, MAN = ink(4.9, 6.8), dict(ink(3.6, 1.4), m=('mx_skin', 2.9)), ink(4.4, 1.9)
GREEN, YELLOW, BLUE = ('mx_willow', 4.8), ('mx_paint_yellow', 4.6), ('mx_wallblue', 4.7)
HAT = ['..ccccc..',
       '..bbbbb..',
       'CCCCCCCCC']
TIPPED = ['.cccc....',
          '.ccbbb.CC',
          '.bbbCCCC.',
          'CCCCC....']
STRAW = dict(c=('mx_workhat', 7.6), b=('mx_wallpink', 3.0), C=('mx_workhat', 6.6))
BONE = {'woman': 4.7, 'child': 4.0, 'man': 4.7}
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand


def arm(B, who, a, c, side, cloth, skin, sill, dim=0.0):
    """An arm of two bones of one length, sleeve to the wrist, and a hand a pixel wider than the wrist."""
    e = elbow(a, c, BONE[who], side)
    B.put((along(a, e, .95) | along(e, c, .95)) & (YY <= max(sill, c[1])), cloth[0], cloth[1] - dim)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    hand(B, c, skin)


def hand(B, c, skin):
    x, y = int(round(c[0] - .5)), int(round(c[1] - .5))
    B.put(box(x, y, x + 1, y + 1), 'mx_skin', skin + .5)
    B.dot(x - 1, y, 'mx_skin', skin)


def torso(B, x, top, sill, half, cloth):
    on = box(x - half, top, x + half, sill) & ~((YY == top) & (np.abs(XX - x) == half))
    B.put(on, cloth[0], cloth[1] - 1.0)
    B.put(on & (XX == x - half), cloth[0], cloth[1] - 2.0)


# what each does: far hand and near hand as offsets from (middle column, sill row), and the head
REST = ((-1.6, .4), (1.6, .4))
WOMAN_DOES = {'rest': REST, 'shade': (REST[0], (4.6, -10.4)), 'half': (REST[0], (5.6, .8)), 'point': (REST[0], (6.8, 2.8)), 'hold': ((-2.2, -12.0), REST[1])}
CHILD_DOES = {'rest': ((-1.4, .4), (1.4, .4), 'side'), 'down': ((-1.4, .4), (1.4, .4), 'down'), 'grip': ((-6.8, -4.8), (1.4, .4), 'back'), 'hold': ((-6.8, -4.8), (3.6, -9.4), 'back')}
MAN_DOES = {'rest': (*REST, 'front'), 'side': (*REST, 'side'), 'hold': ((-4.6, -11.6), REST[1], 'front')}


def passengers(B, x, sill, p):
    """The three at the open window: x is the coach's left end."""
    w, c, m = at_pose(WOMAN_IS, p), at_pose(CHILD_IS, p), at_pose(MAN_IS, p)
    lift = at_pose(HAT_UP, p)
    # the man, at the back
    u = x + 8
    l, r, head = MAN_DOES[m]
    torso(B, u, sill - 5, sill, 3, BLUE)
    rows = FRONT if head == 'front' else SIDE
    B.sprite(rows if lift else ['.' * 7] * 2 + rows[2:], u - 3, sill - 6, MAN)             # hair on top shows only when the hat is off it
    if lift:
        B.sprite(TIPPED, u - 5, sill - 11, STRAW)                             # the wind has got under its brim
    else:
        B.sprite(HAT, u - 4, sill - 11, STRAW)
    arm(B, 'man', (u + 3, sill - 4.4), (u + r[0], sill + r[1]), -1, BLUE, 4.6, sill, -.6)
    arm(B, 'man', (u - 3, sill - 4.4), (u + l[0], sill + l[1]), 1 if m != 'hold' else -1, BLUE, 4.6, sill, -.6)
    # the woman, at the front
    u = x + 30
    l, r = WOMAN_DOES[w]
    torso(B, u, sill - 5, sill, 3, GREEN)
    arm(B, 'woman', (u - 3, sill - 4.4), (u + l[0], sill + l[1]), 1 if w != 'hold' else -1, GREEN, 4.9, sill, -.4)
    B.sprite(BUN, u - 4, sill - 6, WOMAN)
    if w == 'hold':
        hand(B, (u + l[0], sill + l[1]), 5.1)
    arm(B, 'woman', (u + 3, sill - 4.4), (u + r[0], sill + r[1]), 1 if w == 'shade' else -1, GREEN, 4.9, sill, -.8)
    if w == 'point':
        B.dot(u + 8, sill + 3, 'mx_skin', 5.9)
    # the child between them
    u = x + 19
    l, r, head = CHILD_DOES[c]
    torso(B, u, sill - 3, sill, 2, YELLOW)
    B.sprite(CHILD_SIDE, u - 3 + (head == 'down'), sill - 4 + (head == 'down'), CHILD, head == 'back')
    arm(B, 'child', (u - 2, sill - 2.6), (u + l[0], sill + l[1]), 1 if c in ('rest', 'down') else -1, YELLOW, 3.6, sill, -.6)
    arm(B, 'child', (u + 2, sill - 2.6), (u + r[0], sill + r[1]), 1 if c == 'hold' else -1, YELLOW, 3.6, sill, -.6)


# ---- the train: cream and violet, in tones that lie near those of the canyon, so that it may move fast without a flash
VIOLET, INSIDE = ('mx_trainviolet', 4.4), ('mx_shingle', 3.4)


def wheels(B, x, r):
    """Two wheels on the rail in one dark frame."""
    B.put(box(x, r - 3, x + 7, r - 1), 'mx_shingle', 3.4)
    for u in (x, x + 5):
        B.put(box(u, r - 2, u + 2, r - 1), 'mx_shingle', 4.6)


def coach(B, x, r, p):
    """The open coach: cream above, violet below, one long window without glass."""
    a, b, top, sill = x, x + 38, r - 24, r - 8
    B.put(box(a, top + 3, b, r - 4), *VIOLET)
    B.put(box(a + 1, top, b - 1, top), 'mx_paint_cream', 6.2)
    B.put(box(a, top + 1, b, top + 1), 'mx_paint_cream', 4.8)
    B.put(box(a, top + 2, b, top + 2), 'mx_paint_cream', 3.4)
    B.put(box(a + 1, top + 3, b - 1, sill - 1), *INSIDE)
    B.put(box(a, sill, b, sill), 'mx_trainviolet', 5.8)
    B.put(box(a, r - 4, b, r - 4), 'mx_trainviolet', 2.8)
    wheels(B, a + 3, r)
    wheels(B, b - 10, r)
    B.put(box(b + 1, r - 4, b + 2, r - 4), 'mx_shingle', 1.0)
    passengers(B, x, sill, p)


def engine(B, x, r):
    """A small diesel engine: the cab behind, a long hood with louvres, a lamp high in front, a plough near the rail."""
    a, b = x, x + 15
    B.put(box(a, r - 21, a + 6, r - 4), 'mx_paint_cream', 4.6)
    B.put(box(a - 1, r - 22, a + 7, r - 22), 'mx_paint_cream', 6.2)
    B.put(box(a, r - 21, a + 6, r - 21), 'mx_paint_cream', 3.4)
    B.put(box(a + 1, r - 19, a + 5, r - 15), 'mx_shingle', 4.8)
    B.put(box(a + 4, r - 19, a + 5, r - 18), 'mx_shingle', 6.2)
    B.put(box(a + 7, r - 17, b - 2, r - 4), 'mx_paint_cream', 4.6)
    B.put(box(a + 7, r - 18, b - 3, r - 18), 'mx_paint_cream', 6.2)
    B.put(box(a + 8, r - 15, a + 11, r - 15) | box(a + 8, r - 13, a + 11, r - 13), 'mx_paint_cream', 3.2)
    B.put(box(a + 9, r - 19, a + 10, r - 19), 'mx_shingle', 2.0)
    B.put(box(a, r - 10, b - 2, r - 4), *VIOLET)
    B.put(box(a + 7, r - 9, b, r - 9), 'mx_trainviolet', 5.4)
    B.put(box(b - 1, r - 8, b, r - 4), 'mx_trainviolet', 4.0)
    B.put(box(b - 1, r - 17, b - 1, r - 16), 'mx_lamp', 8.6)
    B.put(box(a, r - 4, b, r - 4), 'mx_trainviolet', 2.8)
    wheels(B, a, r)
    B.put(box(b - 1, r - 3, b, r - 2) | box(b, r - 1, b + 1, r - 1), 'mx_shingle', 3.4)
    wheels(B, b - 7, r)


def train(T, art, p):
    r = PLAN[art]['rail']
    B = Tones()
    x = RUN[p]
    engine(B, x + 41, r)
    coach(B, x, r, p)
    dark = np.clip((15 - XX) / 6.0, 0, 1)
    B.lift(B.step >= 0, -5.0 * dark * ~B.isa('mx_lamp'))
    stack(T, B, XX > PLAN[art]['jamb'] - 1)


# ---- the tale, by pose
RUN = [6, 7, 8, 9, 10, 12, 14, 16, 18, 20, 22, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60, 64, -51, -42, -35, -28, -21, -15, -10, -5, -1, 3]
WOMAN_IS = {0: 'point', 3: 'half', 4: 'rest', 8: 'hold', 13: 'rest', 28: 'shade', 31: 'half'}
CHILD_IS = {0: 'rest', 1: 'down', 4: 'grip', 9: 'hold', 13: 'rest'}
MAN_IS = {0: 'side', 4: 'rest', 7: 'hold', 12: 'rest', 13: 'side'}
HAT_UP = {0: 0, 5: 1, 7: 0}


def still(art):
    if art not in _STILL:
        T = Tones()
        T.put(YY >= 0, 'mx_lateafternoon', whole(sky_steps(PLAN[art]['sky'], YY), 4))
        im = np.zeros((N, N, 3))
        T.lay(im)
        for i, R in enumerate(PLAN[art]['spurs']):
            spur(im, R, 100 + 20 * i)
        river(im, art)
        W = Tones()
        wall(W, art)
        for x, foot, tall in TREES[art]:
            pine(W, x, foot, tall)
        J = Tones()
        jamb(J, art)
        _STILL[art] = im, W, J
    im, W, J = _STILL[art]
    return im.copy(), W.copy(), J


_STILL = {}


def scene(p, art):
    p %= BEATS
    im, T, J = still(art)
    train(T, art, p)
    stack(T, J)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'copper canyon')


if __name__ == '__main__':
    skies = {'late afternoon': [(y, pk.shade('mx_lateafternoon', s)) for y, s in PLAN[False]['sky'] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
