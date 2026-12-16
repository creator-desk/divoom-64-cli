"""hudson-bay-shore: a polar bear among summer flowers on the smooth rocks of Hudson Bay, for the Manitoba series on a 64x64 LED panel.

The picture. A low sun stands on the horizon at the left and lays a path of level broken pieces on the cold blue bay; two last scraps of ice float far out. A polar bear, cream toward the sun and lilac away from it, stands on a
long low back of slate and rose quartzite with stepped cracks, crusts of orange lichen and still pools in its hollows. Ragged drifts of magenta fireweed frame it left and right, with yellow and white flowers low between them, and
Arctic terns hang in the wind.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The bear walks five steps toward the sun, lifts its nose and sniffs as a breath of wind bends the fireweed from left to right, looks out over the bay, turns
its whole body and walks back; a tern folds its wings, dives with a tiny splash and climbs away from a fading ring; the bear turns again and stands as it began. The sun's path swells and dims slowly.

The face. The horizon is ten rows lower, the bear three columns and two rows smaller, and the terns stay over the water, so the dark pair of the series stands on plain blue sky. Nothing at x 10-54 above row 28 changes.

Helpers to copy: outline, coat, walk and bear (a walking polar bear in two sizes, lit from the left whichever way it faces); TERN, hover and dive; WEED and weed (fireweed in seven sizes, with nod); slab, crack, pool and lichen; bay and
sunpath."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hudson-bay-shore'
FRAMES, SPEED = 48, 200
META = {"title": "Hudson Bay Shore", "category": "nature",
        "description": "A polar bear wanders among pink fireweed on the smooth rocks of Hudson Bay in Manitoba, stops to sniff the wind, and Arctic terns dive in the calm water under a low sun. "
                       "#manitoba #polarbear #pixelart"}
# the series' pair for pale skies: a clock in storm blue and a date in deep berry
TEXT = ('#101E5A', '#5C0E34')
TEXT_MIN_LUMA = 0.315

# From the opener of the series, shadow (0) to full light (10), 11 steps.
pk.register_ramps({
    # lemon light, petals in the sun, yellow paint: amber (0-1), gold (2-3), yellow (4-5), lemon (6-7), pale (8-10)
    'mb_lemon': pk.make_ramp(['#C87C10', '#F2B414', '#FFD91C', '#FFEE3E', '#FFF888', '#FFFDD4']),
    # Hudson Bay water: deep blue (0-2), cold blue (3-4), blue (5-6), silver blue (7-8), rose silver (9-10)
    'mb_bay': pk.make_ramp(['#1A3878', '#305EA4', '#548CC6', '#88B6DE', '#C4D0EE', '#FCE0E2']),
    # prairie grass and canola leaf: night blue (0-1), blue green (2-3), green (4-5), fresh green (6-7), sunlit (8-10)
    'mb_prairie': pk.make_ramp(['#102C5A', '#145660', '#268450', '#62B042', '#B4D84C', '#FAF28C']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-4), lilac white (5-6), warm white (7-8), white (9-10)
    'mb_white': pk.make_ramp(['#4660B0', '#7A94D4', '#B2C2EC', '#E2DCF0', '#FFF0DA', '#FFFEF4']),
    # red paint: wine (0-1), dark red (2-3), red (4-5), coral red (6-7), sunlit edge (8-10)
    'mb_red': pk.make_ramp(['#38104A', '#7E1C4E', '#C62E3C', '#F05A3E', '#FF9C6E', '#FFDEB8']),
    # foam, spray and mist: blue shade (0-2), pale blue (3-4), silver (5-6), pearl (7-8), warm white (9-10)
    'mb_mist': pk.make_ramp(['#5070BC', '#80A0DC', '#AEC8EE', '#D6E0F4', '#F6ECEC', '#FFFCF0']),
    # bison, dark fur, dark hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-10)
    'mb_bison': pk.make_ramp(['#1C123C', '#4A2644', '#864840', '#BE7C48', '#EAB678', '#FFE8C0']),
})
pk.register_ramps({
    # sky over the bay: clear blue (0-3), pale blue (4), lilac (5-6), pink (7), peach (8), pale gold (9-10)
    'mb_shore_sky': pk.make_ramp(['#4A80CC', '#78A8E4', '#A8C0EC', '#E4BCDC', '#FFC8B8', '#FFEAA8']),
    # the low sun on the bay: the water's blue (0-2), lilac (3-4), rose (5-6), gold (7-8), pale gold (9-10)
    'mb_shore_sun': pk.make_ramp(['#3A64AC', '#7484C4', '#C090BC', '#F8A890', '#FFD070', '#FFF4B8']),
    # ice-smoothed quartzite: ink blue (0-1), slate blue (2-3), grey lilac (4-5), rose grey (6), rose (7-8), sunlit cream (9-10)
    'mb_shore_rock': pk.make_ramp(['#1C2450', '#3C4A7C', '#6C729C', '#A88C9C', '#DCB0A4', '#FFE4BC']),
    # fireweed: wine (0-1), deep magenta (2-3), magenta (4-5), pink (6-7), pale pink (8-10)
    'mb_shore_weed': pk.make_ramp(['#4C1458', '#981C78', '#DC2C90', '#FC60AC', '#FFA0CC', '#FFDCE8']),
    # orange lichen: plum (0-1), rust (2-4), orange (5-7), yellow orange (8-10)
    'mb_shore_lichen': pk.make_ramp(['#5C3054', '#984440', '#D06A34', '#F09438', '#FFC054', '#FFE08C']),
    # the bear's coat: blue shade (0-2), lilac (3-5), pearl (6), cream (7-8), sunlit (9-10)
    'mb_shore_bear': pk.make_ramp(['#5C70B4', '#8C98D0', '#BCB8DC', '#ECD8D0', '#FFF0C8', '#FFFCEC']),
})
FINE = ('mb_shore_sky',)               # laid in quarter steps; the other ramps in half steps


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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


def poly(pts, jog=0):
    """The pixels whose middles lie inside a polygon of (x, row) corners; jog: columns each pixel is moved by first (an array), which roughens the edges."""
    on, at = np.zeros((N, N), bool), XX + jog
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (at < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def uncross(T, lum=12, rounds=4):
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it."""
    for _ in range(rounds):
        im = np.zeros((N, N, 3))
        T.lay(im)
        g = im @ np.array([0.299, 0.587, 0.114])
        c = np.stack([g[1:-1, 1:-1], g[:-2, 1:-1], g[2:, 1:-1], g[1:-1, :-2], g[1:-1, 2:]])
        d = np.stack([g[:-2, :-2], g[:-2, 2:], g[2:, :-2], g[2:, 2:]])
        whole_ = (T.step[1:-1, 1:-1] >= 0) & (T.step[:-2, :-2] >= 0) & (T.step[1:-1, :-2] >= 0)
        hits = list(zip(*np.where(whole_ & ((c.min(0) > d.max(0) + lum) | (c.max(0) < d.min(0) - lum)))))
        if not hits:
            return
        for y, x in hits:
            T.step[y + 1, x], T.name[y + 1, x] = T.step[y, x], T.name[y, x]


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def trace(pts):
    """Every pixel along a bent line."""
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        out += [q for q in pk.line(x0, y0, x1, y1) if q not in out]
    return out


# ---- sky and water

def sky(T, stops, sun, top):
    """The evening sky, with the glow of the low sun at (column, row, reach, steps)."""
    x, y, r, up = sun
    s = np.interp(YY, [a for a, _ in stops], [b for _, b in stops])
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.36 * r)) ** 2)
    T.put(YY < top, 'mb_shore_sky', whole(np.clip(s, 0, 10), 4))


def bay(T, top, stops, seed=4):
    """Calm water to a level horizon: stops of (rows below it, step), with long level streaks a step either way, shorter and thinner far off."""
    q = YY - top
    s = np.interp(q, [a for a, _ in stops], [b for _, b in stops])
    long = 4.0 + 0.5 * np.clip(q, 0, 24)
    n = vn(XX / long, YY * 0.9, 1.0, seed)
    s = s + np.where(n > 0.72, 1.0, np.where(n < 0.25, -0.8, 0))
    T.put(q >= 0, 'mb_bay', whole(np.clip(s, 0.8, 9), 2))


def sunpath(T, rows, top, p):
    """The low sun's path: hand-laid level pieces, rows of (rows below the horizon, [(column, length, step), ...]); each swells and dims once a loop, one after another."""
    for i, (q, marks) in enumerate(rows):
        for j, (x, long, step) in enumerate(marks):
            up = 0.9 * math.sin(2 * math.pi * p / BEATS + 1.7 * i + 2.6 * j)
            for c in range(x, x + long):
                T.dot(c, top + q, 'mb_shore_sun', step + whole(np.array(up), 2))


# ---- rock

def slab(T, crest, top=7.0, fall=0.5, seed=0, low=1.6, planes=()):
    """A long low back of rock the ice has smoothed, laid by its crest line: pale along the top, going down in flat tones, warmer where it leans to the sun on the left and slate blue where it turns away.
    planes: (corners, steps), broad flat faces of it. A dark seam parts it from what lies behind."""
    y = np.round(curve(crest, XX))
    inside = (XX >= crest[0][0]) & (XX <= crest[-1][0])
    tilt = np.clip((curve(crest, XX + 2) - curve(crest, XX - 2)) / 4, -0.6, 0.6)                  # above 0 the back falls away from the sun
    d = YY - y
    s = np.where(d < 1, top + 1.0, top - fall * d) - 3.0 * tilt + 1.5 * (vn(XX * 0.30 + 0.3 * YY, YY * 0.9, 3.0, seed) - 0.5)
    for pts, up in planes:
        s = s + up * poly(pts)
    seam = inside & (d == -1) & (np.isin(T.name, [T.index('mb_shore_rock')]))
    T.step[seam] = np.minimum(T.step[seam], 1.4)
    T.put(inside & (d >= 0), 'mb_shore_rock', whole(np.clip(s, low, 9.4), 1))


def crack(T, pts, deep=3.0):
    """A straight stepped crack, one pixel wide, with a paler lip on the side away from the sun."""
    line = trace(pts)
    for x, y in line:
        if 0 <= x < N and 0 <= y < N and T.names[T.name[y, x]] == 'mb_shore_rock':
            T.step[y, x] = max(0.8, min(2.6, T.step[y, x] - deep))
            if x + 1 < N and (x + 1, y) not in line and T.names[T.name[y, x + 1]] == 'mb_shore_rock':
                T.step[y, x + 1] = min(8.6, T.step[y, x + 1] + 1.0)


def pool(T, rows, x, y, light=0.0):
    """Still water in a hollow of the rock, rows of (first column, length), far to near: a dark broken far bank, then the sky turned over, gold and rose far off and blue near us, a few bits of pale lip on the near side."""
    for j, (a, long) in enumerate(rows):
        for c in range(x + a, x + a + long):
            T.dot(c, y + j, 'mb_shore_sky', [6.6, 3.4, 1.4, 0.4, 0.2][min(j, 4)] + light + (1.0 if (c + 4 * j) % 9 < 4 else 0))
            if j == 0 and (c * 7) % 10 > 1:
                T.dot(c, y - 1, 'mb_shore_rock', 1.2)
    a, long = rows[-1]
    for c in range(x + a + 1, x + a + long - 1):
        if c % 5 < 3:
            T.dot(c, y + len(rows), 'mb_shore_rock', 7.6)


LICHEN = [['..oy.o..', 'oyoor.oo', '..r...r.'], ['.oy..o', 'oroo..'], ['yo.', '.oo'], ['..oyo...o', 'oo.rooy..', '...o..r..']]


def lichen(T, x, y, kind=0, flip=False):
    """A ragged crust of orange lichen."""
    T.sprite(LICHEN[kind], x, y, dict(o=('mb_shore_lichen', 5.0), y=('mb_shore_lichen', 6.4), r=('mb_shore_lichen', 3.2)), flip=flip)


# ---- flowers

# fireweed by hand: t bud tip, b bud, p petal in the sun, m petal, d petal in shade, g stem, l leaf in the sun, r leaf in shade
WEED = {
    'tall': ['...t..', '...b..', '..bb..', '..bd..', '.b.bd.', '.pb...', '..pmd.', 'ppm.d.', '.pmmdd', 'pp.md.', '.pmg.d', 'ppmmdd', '.p.gd.', '..lg.r', 'll.gr.', '.llg.r', '...grr', '..lg..'],
    'lean': ['....t.', '...bb.', '...b..', '..pbd.', '..p.d.', '.ppmd.', '.p.mdd', 'ppmm..', '..pmd.', '.p.gdd', '.l.g..', 'll.gr.', '..lg.r', '...g..'],
    'full': ['..t...', '..bb..', '.bb...', '.p.bd.', 'ppm.d.', '.pmdd.', 'p.mmd.', 'ppm.dd', '.pmgd.', '..pmdd', '.l.g..', 'l.lgr.', '.l.g.r', '..lgr.'],
    'small': ['..t.', '.bb.', '.pd.', 'ppm.', '.pmd', 'pm.d', '.gmd', 'l.g.', '.lgr', '..g.'],
    'wee': ['.b.', '.pd', 'pm.', '.pd', 'pmd', '.g.', 'lg.'],
    'far': ['.b', 'pm', 'md', 'pm', '.g'],
    'dot': ['b', 'p', 'm', 'g'],
}


def weed(T, x, foot, kind, nod=0, light=0.0, flip=False):
    """One stem of fireweed, its lowest row on row foot. nod: columns its tip leans in the wind; the foot stays."""
    ink = dict(t=('mb_shore_weed', 3.6), b=('mb_shore_weed', 5.0), p=('mb_shore_weed', 7.2), m=('mb_shore_weed', 5.2), d=('mb_shore_weed', 3.4),
               g=('mb_prairie', 4.4), l=('mb_prairie', 5.2), r=('mb_prairie', 2.8))
    rows = WEED[kind]
    if flip:                                                                                     # turned the other way, it still has the sun on its left
        rows = [r[::-1].translate(str.maketrans('pdlr', 'dprl')) for r in rows]
    for j, row in enumerate(rows):
        u = 1 - (j + 0.5) / len(rows)
        at = x + int(round(nod * ease(np.array((u - 0.25) / 0.6))))
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(at + i, foot - len(rows) + 1 + j, ink[ch][0], ink[ch][1] + light)


LOW = {'a': ['.y..', 'yo.y', 'r.go', '.grr'], 'b': ['y.y', 'oyo', '.gr'], 'c': ['yy', 'or'], 'd': ['.y', 'yo', 'gr']}


def low(T, x, foot, kind='a', white=False, light=0.0):
    """Low flowers, yellow or white, on their own dark leaves."""
    a, b = (('mb_white', 8.0), ('mb_white', 5.4)) if white else (('mb_lemon', 5.8), ('mb_lemon', 3.0))
    T.sprite(LOW[kind], x, foot, dict(y=a, o=b, g=('mb_prairie', 4.6), r=('mb_prairie', 2.8)), light=light)


def moss(T, pts, jag=1.4, seed=0, light=0.0):
    """Low tundra growth in a hollow of the rock: a ragged dark mat along a line of (column, row, depth) points, short blades along its upper edge."""
    xs = [a for a, _, _ in pts]
    y, deep = np.interp(XX, xs, [b for _, b, _ in pts]), np.interp(XX, xs, [c for _, _, c in pts])
    on = (XX >= xs[0]) & (XX <= xs[-1]) & (YY >= y - np.round(jag * 2 * (vn(XX, 0 * XX, 1.3, seed) - 0.3))) & (YY <= y + deep)
    T.put(on, 'mb_prairie', whole(np.clip(3.4 + light + 2.4 * (vn(XX, YY * 1.2, 1.7, seed + 2) - 0.5) - 0.12 * (YY - y), 1.6, 6), 1))


# ---- the bear

# the bear's outline by hand, facing left toward the sun: w coat, f a far leg, e the eye, k the nose, n the small round ear, h its shade
_HEAD = {'level': ['.........wwwwww...',
                   '....nwwwwwwwwwww..',
                   '..wwwhwwwwwwwwwww.',
                   '.wewwwwwwwwwwwwwww',
                   'kwwwwwwwwwwwwwwwww',
                   '.ww..wwwwwwwwwwwww',
                   '......wwwwwwwwwwww'],
         'look': ['....nn............',
                  '..wwwhw....wwww...',
                  '.wewwwwwwwwwwwww..',
                  'kwwwwwwwwwwwwwwww.',
                  '.wwwwwwwwwwwwwwwww',
                  '....wwwwwwwwwwwwww',
                  '.....wwwwwwwwwwwww',
                  '......wwwwwwwwwwww'],
         'up': ['.k................',
                '.wwwn.............',
                '..wewhw...........',
                '..wwwwww...wwww...',
                '...wwwwwwwwwwwww..',
                '...wwwwwwwwwwwwww.',
                '....wwwwwwwwwwwwww',
                '.....wwwwwwwwwwwww',
                '......wwwwwwwwwwww']}
# each leg by its hip and, at each step of the walk, where its foot is: (column, rows off the ground); on the ground a foot goes back 2 columns a pose while the bear goes forward 2, so it keeps its place
_GAIT = {'stand': ((6, 0), (9, 0), (14, 0), (12, 0)), 'a': ((4, 0), (8, 0), (14, 0), (12, 1)), 'b': ((6, 0), (6, 1), (16, 0), (11, 0)),
         'c': ((8, 0), (4, 0), (13, 1), (13, 0)), 'd': ((5, 1), (6, 0), (12, 0), (15, 0))}
LEG = 5                                                       # rows of leg
_HIPS = ((6, 3), (8, 2), (13, 4), (12, 2))                    # near fore, far fore, near hind, far hind: first column and width
_TURN = ['.......wwww...', '...nnwwwwwww..', '..wwhwwwwwwww.', '.wewwwwwwwwwww', 'kwwwwwwwwwwwww', '.ww..wwwwwwwww', '.....wwwwwwwww']


def outline(head, gait='stand', small=False):
    """The bear's whole outline: one of its heads on the same body, and four heavy legs, the far ones behind. small: two rows and three columns less, for the face."""
    turn = head == 'turn'
    rows = [list(r) for r in (_TURN if turn else _HEAD[head])]
    wide, top = len(rows[0]), len(rows)
    rows += [['.'] * wide for _ in range(LEG)]
    feet = ((5, 0), (8, 0), (10, 0), (9, 0)) if turn else _GAIT[gait]
    hips = ((5, 3), (8, 2), (10, 4), (9, 1)) if turn else _HIPS
    for (hip, w), (foot, up), ch in sorted(zip(hips, feet, 'wfwf'), key=lambda q: q[2]):
        for j in range(LEG - up):
            x = int(round(hip + (foot - hip) * (j + 1) / (LEG - up)))
            for i in range(max(3, w - (j > 1)) if ch == 'w' else 2):
                if 0 <= x + i < wide:
                    rows[top + j][x + i] = ch
            if j == LEG - 1 - up and ch == 'w' and x > 0:
                rows[top + j][x - 1] = ch                                                          # the broad paw
    if small:
        rows = [[c for i, c in enumerate(r) if i not in ((6, 11) if turn else (7, 11, 15))] for j, r in enumerate(rows) if j not in (top - 1, top + 2)]
    return [''.join(r) for r in rows]


def coat(rows, flip=False):
    """Turn a bear's outline into tones, with the sun low on the left whichever way it faces: cream along the back and on every edge toward the sun, lilac and blue low down and away from it."""
    rows = [r[::-1] if flip else r for r in rows]
    wide, tall = len(rows[0]), len(rows)
    legs = tall - (LEG if tall > 11 else LEG - 1)
    solid = lambda i, j: 0 <= j < tall and 0 <= i < wide and rows[j][i] in 'weknh'  # noqa: E731
    out = {}
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch == '.':
                continue
            if ch == 'f':
                out[i, j] = 2.0 if solid(i - 1, j) else 2.8
                continue
            if ch in 'ek':
                out[i, j] = ch
                continue
            if ch == 'h':
                out[i, j] = 4.4
                continue
            up = next((q for q in range(12) if not solid(i, j - q - 1)), 0)
            left = next((q for q in range(20) if not solid(i - q - 1, j)), 0)
            s = 9.2 - 0.55 * up - 0.16 * left
            if left == 0:
                s += 0.6
            if not solid(i + 1, j):
                s -= 1.6
            out[i, j] = max(3.6, s) if j < legs else max(s, 7.4 if solid(i + 1, j) else 5.4)
    return out, wide, tall


def bear(T, x, foot, head='level', gait='stand', flip=False, small=False):
    """The bear, the left edge of its outline at column x, its feet on row foot, with a short shadow on the rock on the side away from the sun."""
    tones, wide, tall = coat(outline(head, gait, small), flip)
    for q in range(x + 3, x + wide + 3):
        for y in (foot, foot + 1):
            if 0 <= q < N and T.names[T.name[y, q]] == 'mb_shore_rock' and (y == foot or q < x + wide + 1):
                T.step[y, q] = max(1.0, T.step[y, q] - 1.6)
    for (i, j), s in tones.items():
        T.dot(x + i, foot - tall + 1 + j, *(('mb_bison', 0.6) if s in ('e', 'k') else ('mb_shore_bear', whole(np.array(s), 1))))


def walk(p, small=False):
    """Where the bear is and what it does at pose p, as arguments for bear(): (columns from its first place, head, gait, flipped). It walks five steps toward the sun, lifts its nose to the wind, looks out over the bay,
    turns its whole body, walks back and turns again."""
    slim = 2                                                                          # a turning bear is shorter; it turns about its hind legs
    if p < 3:
        return 0, 'level', 'stand', False
    if p < 8:
        return -2 * (p - 2), 'level', 'abcd'[(p - 3) % 4], False
    if p < 18:
        return -10, {8: 'level', 9: 'look', 14: 'look', 15: 'look', 16: 'look', 17: 'level'}.get(p, 'up'), 'stand', False
    if p < 20:
        return -10 + slim, 'turn', 'stand', p == 19
    if p < 21:
        return -10, 'level', 'stand', True
    if p < 26:
        return -10 + 2 * (p - 20), 'level', 'abcd'[(p - 21) % 4], True
    if p < 29:
        return 0, 'look' if p == 27 else 'level', 'stand', True
    if p < 31:
        return slim, 'turn', 'stand', p == 29
    return 0, 'level', 'stand', False


# ---- the terns

# Arctic terns by hand, facing left: w white, g the far wing, s the streaming tail, k the black cap, r the red bill, d the wing in shade
TERN = {'hover': ['...w...g',
                  '...ww.g.',
                  '....wwg.',
                  '.kkwwws.',
                  'rwwwdwss',
                  '.......s'],
        'press': ['.....g..',
                  '.kkwwg..',
                  'rwwwwwss',
                  '...wwd.s',
                  '....ww..',
                  '.....w..'],
        'glide': ['......g.',
                  '....gg..',
                  '.kkwwwss',
                  'rwwwwd..',
                  '....ww.s',
                  '.....ww.'],
        'dive': ['...s.s',
                 '...ss.',
                 '.gwww.',
                 '..wwwd',
                 '..ww.d',
                 '..kw..',
                 '..r...'],
        'far': ['...g.', '.kwg.', 'rwwss', '..w..']}


def tern(T, x, y, pose, flip=False, light=0.0):
    """An Arctic tern of 5 to 8 px, the top left corner of its drawing at (x, y)."""
    rows = TERN[pose]
    T.sprite(rows, x, y + len(rows) - 1, dict(w=('mb_white', 9.0), g=('mb_white', 6.2), s=('mb_white', 7.6), d=('mb_white', 4.2), k=('mb_bison', 0.4), r=('mb_red', 4.6)), flip=flip, light=light)


def hover(p, phase=0):
    """A tern holding its place in the wind: its drawing and how far it has drifted, at pose p; everything returns once a loop."""
    q = (p + phase) % BEATS
    return 'hover' if q // 2 % 2 == 0 else 'press', int(round(1.4 * math.sin(2 * math.pi * q / BEATS))), int(round(1.2 * math.sin(4 * math.pi * q / BEATS + 1)))


def dive(T, x, y, drop, p, start=20):
    """The tern that fishes: it hovers with its drawing's corner at (x, y), drops `drop` rows with folded wings at pose `start`, goes in, and climbs away; a tiny splash and one fading ring stay behind."""
    t = p - start
    sea = y + drop + 6                                                                                # the row where it goes in
    if 2 <= t < 9:
        r = 1.6 + 0.8 * (t - 2)
        for side, step in ((1, 7.6), (-1, 5.6)):                                                      # the near arc pale, the far one dim, open at both ends
            for i in range(int(round(-0.8 * r)) - 1, int(round(0.8 * r)) + 1):
                row = sea + side * (1 if t < 5 else 2 if side > 0 and abs(i) < r * 0.5 else 1)
                T.dot(x + 3 + i, row, 'mb_bay', max(3.0, step - 0.65 * (t - 2)))
    if t in (2, 3):
        for dx, dy, s in ([(2, 0, 8), (3, 0, 9), (4, 0, 7), (1, -1, 7), (4, -2, 8), (2, -3, 7)] if t == 2 else [(3, 0, 7), (2, 0, 6), (5, -2, 7), (1, -3, 6)]):
            T.dot(x + dx, sea + dy, 'mb_mist', s)
    if t in (0, 1):
        tern(T, x, y + (drop // 3 if t == 0 else drop), 'dive')
    elif 3 <= t < 10:
        up = int(round(drop * (1 - ease(np.array((t - 3) / 6.5)))))
        tern(T, x + (0 if t < 5 else 1 if t < 8 else 0), y + min(up, drop - 3), 'hover' if t // 2 % 2 == 0 else 'press')
    elif t != 2:
        pose, _, dy = hover(p)
        tern(T, x, y + dy * (t < -1 or t > 10), pose)


def wind(p, x):
    """One breath of wind at pose p in column x, 0 to 1, from left to right, up quickly and back slowly."""
    t = p - 8 - 8.0 * x / N
    return float(ease(np.array(t / 2.5)) if t < 2.5 else 1 - ease(np.array((t - 2.5) / 5.0)))


def ice(T, x, y):
    """A last small remnant of ice far out, low and uneven, with its blue foot in the water."""
    T.sprite(['..www......', 'vwwvvv..wwv', 'uvvuuv.uvvu'], x, y, dict(w=('mb_white', 8.0), v=('mb_white', 4.6), u=('mb_white', 3.0)))


# ---- the picture

PLAN = {
    True: dict(
        top=20, sky=[(0, 0.25), (5, 1.25), (10, 3.25), (14, 5.5), (17, 7.0), (20, 8.5)], sun=(11.5, 18, 20, 1.8),
        bay=[(0, 6.0), (2, 4.8), (6, 3.6), (12, 2.6), (20, 1.8)],
        disc=[(10, 15, 3), (8, 16, 7), (7, 17, 9), (7, 18, 9), (7, 19, 9)], path=0,
        slabs=[dict(crest=[(10, 50), (16, 46), (24, 44), (36, 43), (48, 43), (58, 42), (66, 42)], top=5.8, fall=0.4, seed=3,
                    planes=[([(9, 51), (16, 45), (26, 43), (22, 51), (20, 56)], 1.0), ([(38, 47), (66, 46), (66, 56), (34, 56)], -0.8)]),
               dict(crest=[(-2, 55), (8, 53), (20, 54), (32, 57), (44, 61), (52, 64)], top=6.4, fall=0.5, seed=7, planes=[([(22, 56), (34, 58), (46, 64), (18, 64)], -1.0)]),
               dict(crest=[(26, 64), (34, 59), (44, 56), (54, 55), (66, 54)], top=6.4, fall=0.45, seed=12, planes=[([(25, 64), (36, 57), (44, 55), (40, 64)], 0.8)])],
        cracks=[(0, [(17, 48), (27, 50), (29, 53)]), (0, [(33, 50), (46, 47), (47, 49), (60, 46)]), (1, [(8, 56), (19, 58), (20, 60), (28, 61)]), (2, [(37, 61), (48, 58), (49, 60), (58, 58)])],
        pools=[([(4, 8), (0, 17), (1, 11)], 25, 53), ([(0, 9), (2, 5)], 45, 51)], ice=(30, 21),
        lichen=[(21, 49, 1), (50, 47, 0), (42, 61, 3), (13, 58, 2)],
        moss=[[(-1, 54, 11), (8, 57, 9), (15, 62, 4), (30, 63, 3)], [(47, 61, 5), (54, 57, 9), (65, 55, 10)], [(53, 44, 2), (60, 42, 4), (65, 41, 5)]],
        back=[(53, 45, 'wee', False), (56, 44, 'small', True), (61, 45, 'small', False)],
        near=[(6, 60, 'small', False), (-2, 60, 'tall', False), (12, 65, 'small', False), (3, 66, 'full', True), (55, 60, 'small', False), (60, 62, 'full', True), (49, 66, 'lean', False), (55, 67, 'tall', False)],
        low=[(17, 63, 'a'), (21, 61, 'd', True), (27, 63, 'b'), (44, 63, 'a', True), (39, 61, 'b'), (35, 63, 'd', True)],
        bear=(28, 47), fish=(46, 20, 9), terns=[(37, 4, 3), (24, 10, 17)], small=False,
        ),
    False: dict(
        top=30, sky=[(0, 1.25), (13, 1.5), (20, 3.0), (25, 5.5), (28, 7.5), (30, 8.5)], sun=(5.5, 28, 17, 1.6),
        bay=[(0, 5.6), (2, 4.4), (6, 3.2), (12, 2.2), (20, 1.4)],
        disc=[(4, 25, 3), (2, 26, 7), (1, 27, 9), (1, 28, 9), (1, 29, 9)], path=-6,
        slabs=[dict(crest=[(8, 59), (14, 55), (22, 53), (34, 52), (48, 52), (58, 51), (66, 51)], top=5.8, fall=0.4, seed=3,
                    planes=[([(9, 59), (14, 53), (24, 51), (20, 59), (18, 62)], 1.0), ([(38, 54), (66, 53), (66, 60), (34, 61)], -0.8)]),
               dict(crest=[(-2, 60), (8, 58), (20, 59), (32, 62), (40, 64)], top=6.4, fall=0.5, seed=7, planes=[]),
               dict(crest=[(26, 65), (36, 62), (46, 60), (56, 59), (66, 59)], top=6.4, fall=0.45, seed=12, planes=[])],
        cracks=[(0, [(15, 55), (24, 57), (26, 59)]), (0, [(31, 57), (44, 55), (45, 57), (58, 54)])],
        pools=[([(2, 9), (0, 15), (3, 8)], 27, 59)], ice=(34, 31),
        lichen=[(18, 58, 1), (50, 56, 1)],
        moss=[[(-1, 57, 9), (8, 60, 9), (15, 63, 4)], [(49, 63, 5), (54, 60, 9), (65, 58, 10)], [(54, 52, 2), (60, 51, 4), (65, 50, 5)]],
        back=[(54, 53, 'wee', False), (57, 52, 'small', True), (61, 53, 'small', False)],
        near=[(6, 63, 'small', False), (-2, 62, 'full', False), (12, 66, 'wee', False), (1, 66, 'small', True), (56, 63, 'small', False), (60, 65, 'full', True), (51, 66, 'small', True)],
        low=[(17, 64, 'a'), (22, 63, 'd', True), (46, 63, 'b', True), (40, 63, 'd')],
        bear=(29, 55), fish=(47, 31, 6), terns=[(24, 34, 17)], small=True,
        ),
}


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    top = P['top']
    sky(T, P['sky'], P['sun'], top)
    for x, y, long in P['disc']:
        for c in range(long):
            T.dot(x + c, y, 'mb_shore_sky', 10)
    bay(T, top, P['bay'])
    sunpath(T, [(q, [(x + P['path'], n, s) for x, n, s in m]) for q, m in PATH], top, p)
    ice(T, *P['ice'])
    T.index('mb_shore_rock')
    for i, one in enumerate(P['slabs']):                                     # far to near
        if i == 1:
            for rows, x, y in P['pools']:
                pool(T, rows, x, y)
        slab(T, **one)
        for k, pts in P['cracks']:
            if k == i:
                crack(T, pts)
        if i == 0:
            moss(T, P['moss'][2], seed=8, light=-0.6)
            for a, b, kind, flip in P['back']:
                weed(T, a, b, kind, nod=wind(p, a), flip=flip)
    for a in P['lichen']:
        lichen(T, *a)
    for i, m in enumerate(P['moss'][:2]):
        moss(T, m, seed=2 + 3 * i, light=-1.0)
    for a, b, kind, flip in P['near']:
        weed(T, a, b, kind, nod=(2 if kind in ('tall', 'full', 'lean') else 1) * wind(p, a), flip=flip)
    for a in P['low']:
        low(T, *a)
    uncross(T)
    x, foot = P['bear']
    far, head_, gait, flip = walk(p, P['small'])
    bear(T, x + far, foot, head_, gait, flip, P['small'])
    for x, y, phase in P['terns']:
        pose, dx, dy = hover(p, phase)
        tern(T, x + dx, y + dy, pose)
    dive(T, *P['fish'], p)
    return T


PATH = [(0, [(8, 6, 8.5)]), (1, [(5, 5, 7), (12, 4, 8.5)]), (2, [(9, 6, 9), (18, 3, 6)]), (3, [(6, 6, 8)]), (4, [(11, 5, 8.5), (3, 4, 5.5)]), (6, [(8, 6, 8), (17, 4, 5.5)]), (7, [(11, 5, 8.5)]), (9, [(6, 6, 7.5), (15, 4, 5)]),
        (10, [(10, 4, 8)]), (12, [(8, 7, 7.5), (2, 4, 5)]), (14, [(12, 5, 7.5), (2, 3, 5)]), (16, [(6, 6, 7)]), (18, [(10, 6, 7), (3, 3, 5)]), (21, [(7, 5, 6.5)]), (24, [(9, 5, 6)]), (27, [(5, 5, 6)])]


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'shore')


if __name__ == '__main__':
    ground = film(False)[:, 4:25, 12:53].reshape(-1, 3)                       # everything the clock and date can stand on
    assert min(pk.contrast(rgb(t), c) for t in TEXT for c in np.unique(ground, axis=0)) >= 4.55
    assert not np.ptp(film(False)[:, :28, 10:55], axis=0).any()               # and nothing there moves
    skies = {'shore': [(y, pk.shade('mb_shore_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
