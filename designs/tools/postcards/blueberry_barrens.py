"""blueberry-barrens: cloud shadows over the wild blueberry barrens, for the Maine series on a 64x64 LED panel.

The picture. Clear midday in July. Wide low swells of ground run back to a far line of spruce and a blue hill under big fair-weather clouds. Knee-high blueberry plants cover them in patches of unlike green, with a little
russet, and never in rows. Boulders left by the ice lie about, pink-grey granite with lit tops and violet sides; the largest, with a slab split off it, rests the eye at mid distance. Two plants near us, larger than the
rest, carry the first berries: pale green, rose purple, and dusty blue with a pale bloom. A cedar waxwing sits on the left one. Nobody is about: the harvest starts later.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A cloud's shadow lies on the swell behind the large boulder; it comes on over the boulder and the near plants and leaves at the lower right,
while a second one rises over the far skyline and comes to lie where the first began, so the loop closes exactly. The waxwing looks up, bends to the plant, takes a berry, tosses it back, swallows and settles. Wind runs over
the barren and leans each near plant by a pixel.

The face. The horizon lies twelve rows lower, the clouds stand in the side columns and below the date, and the text has plain sky. Nothing at x 10-54 above row 28 changes.

Helpers. Tones, over, poly, sky, curve, vn, colours, whole and beat are the opener's (lobster_boat_dawn.py). Own: clouds; far_edge; field (each pixel's swell and its ground row, the row it would have on flat ground);
barren (patches as cells of a jittered lattice on the ground); boulder with BOULDERS and stone with STONES, both seated by seat; leaf, berry, sprig with SPRIGS; waxwing with BODY and HEADS; shadows with LIFE (laid by ground
row, so they bend over the swells); gust."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'blueberry-barrens'
FRAMES, SPEED = 48, 200
META = {"title": "Blueberry Barrens", "category": "nature",
        "description": "Cloud shadows slide over the wide wild blueberry barrens of Maine in July, past boulders left by the ice, while a cedar waxwing picks one of the first blue berries. "
                       "#maine #blueberries #pixelart"}
TEXT = ('#0C2450', '#5C0A2A')         # the series' dark pair, for pale skies

# The series' ramps used here (from lobster_boat_dawn.py), and this picture's own: shadow .. full light, 11 steps (0-10).

pk.register_ramps({
    # salt-blue morning sky: salt blue (0-2), clear blue (3-4), pale blue (5-6), silver (7-8), cream (9-10)
    'me_morning': pk.make_ramp(['#2F6AB8', '#5592D6', '#86B8EA', '#B6D8F2', '#DDEBF0', '#FFF6E0']),
    # spruce: ink blue (0-1), blue spruce (2-3), spruce green (4-5), light green (6-7), sunlit tips (8-10)
    'me_spruce': pk.make_ramp(['#071A34', '#0C3244', '#14504C', '#2C7650', '#74A85C', '#DCDC90']),
    # birch and maple leaf: blue shade (0-1), deep green (2-3), leaf green (4-5), yellow green (6-7), sunlit (8-10)
    'me_leaf': pk.make_ramp(['#0C3A4C', '#1A6C58', '#44A048', '#94CC4C', '#DCEA74', '#FFFAC0']),
    # fern, meadow and blueberry leaf: blue shade (0-1), blue green (2-3), fern green (4-5), fresh green (6-7), sunlit (8-10)
    'me_meadow': pk.make_ramp(['#103250', '#175C5C', '#2E8C5C', '#6CBA68', '#BCDC84', '#FAF4B4']),
    # ripe blueberries, and denim or any blue cloth: ink (0-1), deep blue (2-3), blue (4-5), powder blue (6-8), bloom (9-10)
    'me_berry': pk.make_ramp(['#161C4A', '#2A3A80', '#4860B4', '#7C94D6', '#B4C8EE', '#EEF0FA']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'me_wood': pk.make_ramp(['#2A1C44', '#5C3852', '#94624E', '#C8945C', '#F0C88C', '#FFEECA']),
    # russet leaves among the green: slate (0-1), plum (2-3), russet (4-5), coral (7-8), pale (9-10)
    'me_barrens_russet': pk.make_ramp(['#24304E', '#54384E', '#96504A', '#CC7052', '#F0A47C', '#FFDCB4']),
    # fair-weather cloud: blue-lilac base (0-2), lilac (3-5), pearl (6-7), cream (8-10)
    'me_barrens_cloud': pk.make_ramp(['#7C90CC', '#9CAADC', '#BEC4E8', '#DFDDF0', '#F8F0EA', '#FFFBEE']),
    # pink-grey granite at midday: violet shade (0-2), mauve grey (3-4), rose grey (5-6), pale rose (7-8), sunlit (9-10)
    'me_barrens_granite': pk.make_ramp(['#34305E', '#5E5486', '#90809E', '#C2A6AC', '#E8CDC0', '#FFF2E0']),
    # lichen on granite: slate violet (0-3), grey green (4-6), pale mint (7-10)
    'me_barrens_lichen': pk.make_ramp(['#3E4068', '#5E7490', '#8CB0A0', '#C4D8B4', '#EEF2D4']),
    # the waxwing's wing dot: wine (0-3), red (4-6), coral (7-10)
    'me_barrens_red': pk.make_ramp(['#4A1030', '#96203C', '#E0383C', '#F8705C', '#FFB49C']),
    # waxwing, head and breast: plum brown (0-2), cinnamon (3-5), tan (6-7), fawn (8-10)
    'me_waxwing_tan': pk.make_ramp(['#3A1E34', '#74403C', '#B0703E', '#DCA062', '#F6CC96', '#FFF0D0']),
    # waxwing, back, wing, mask and bill: ink (0-1), plum grey (2-4), grey brown (5-7), pale (8-10)
    'me_waxwing_grey': pk.make_ramp(['#10142C', '#3A3448', '#685E6E', '#9A8E96', '#C8BEC0', '#F4F0EC']),
    # berries half ripe: plum (0-3), rose purple (4-6), pink (7-10)
    'me_barrens_rose': pk.make_ramp(['#341C4C', '#663070', '#9C4C8E', '#C87CB0', '#E6B4D0', '#FAE6F0']),
    # waxwing, belly and tail tip: olive shade (0-2), gold (3-5), yellow (6-8), pale (9-10)
    'me_waxwing_yellow': pk.make_ramp(['#6C5A30', '#B08A28', '#E8BC30', '#FFDE50', '#FFEE8C', '#FFFAD0']),
})
FINE = ('me_morning',)                # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='me_sunrise'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- clouds and the far edge

def clouds(T, heaps):
    """Fair-weather clouds: each (row of the base, [(column, height above the base, radius), ...]), few and unequal heads, each shaded as its own ball in flat tones, cream toward the sun at the upper left,
    and one level lilac base."""
    for base, heads in heaps:
        s = np.full((N, N), -1.0)
        for x, up, r in heads:
            dx, dy = (XX - x) / r, (YY - base + up) / r
            on = (np.hypot(dx, dy) <= 1) & (YY <= base)
            sun = -0.5 * dx - 0.85 * dy + 0.16 * (vn(XX, YY, 3.0, 3) - 0.5)
            s = np.where(on, np.select([sun > 0.42, sun > 0.02, sun > -0.35], [9.6, 8.0, 5.8], 4.0), s)
        low = base - YY
        first, last = min(x - r * 0.8 for x, _, r in heads), max(x + r * 0.8 for x, _, r in heads)
        s = np.where((s < 0) & (low >= 0) & (low < 2 + (vn(XX, 0 * YY, 5.0, 4) > 0.5)) & (XX >= first) & (XX <= last), 4.0, s)
        s = np.where((s >= 0) & (low < 1), 2.2, np.where((s >= 0) & (low < 2), np.minimum(s, 3.6), np.where((s >= 0) & (low < 3), np.minimum(s, 5.4), s)))
        T.put(s >= 0, 'me_barrens_cloud', s)


def far_edge(T, hill, wood, foot):
    """The blue hill, one flat tone with a paler shoulder, and in front of it the far line of spruce: a low joined wood with a ragged top, never single posts."""
    top = np.round(curve(hill, XX))
    T.put((YY >= top) & (YY <= foot), 'me_morning', np.where(YY - top < 1, 2.75, 2.0))
    crowns = np.interp(XX, *zip(*wood)) + 1.5 * (vn(XX, 0 * XX, 4.4, 5) - 0.5)
    on = (YY > foot - np.round(crowns)) & (YY <= foot)
    T.put(on, 'me_spruce', np.where(YY < foot - np.round(crowns) + 2, 4.2, 3.0))


# ---- the barren

def field(art):
    """The lie of the land: for each pixel its swell (-1: none), how far it is below that swell's crest, and its ground row, the row it would have on flat ground, by which patches and cloud shadows are laid."""
    P = PLAN[art]
    part, down, ground = np.full((N, N), -1), np.zeros((N, N)), np.zeros((N, N))
    for i, (crest, at) in enumerate(P['swells']):
        top = np.round(curve(crest, XX))
        on = YY >= top
        part[on], down[on], ground[on] = i, (YY - top)[on], (at + 0.9 * (YY - top))[on]
    return part, down, ground


def barren(T, art):
    """Low wild blueberry plants in patches of unlike green, each patch one spreading plant: cells of a jittered lattice on the ground, flat and small far off, wider near us, with ragged edges and never in rows."""
    part, down, g = field(art)
    wide = 7.0 + 0.42 * g
    u = (XX - 30) / wide + 40
    v = 4.2 * np.log(g / 6.0 + 1) + 0.35 * part
    u = u + 0.55 * (vn(XX, YY * 2, 4.0, 11) - 0.5) + 0.10 * v
    v = v + 0.5 * (vn(XX, YY * 2, 5.0, 12) - 0.5)
    best, kind = np.full((N, N), 9.0), np.zeros((N, N))
    for du in (-1, 0, 1):
        for dv in (-1, 0, 1):
            a, b = np.floor(u) + du, np.floor(v) + dv
            far = np.hypot(u - a - 0.15 - 0.7 * _hash(a, b, 21), v - b - 0.15 - 0.7 * _hash(a, b, 22))
            near = far < best
            best, kind = np.where(near, far, best), np.where(near, _hash(a, b, P_SEED), kind)
    # light on the swells: bright along each crest, sinking into the hollow in front of the next one
    deep = np.ones((N, N))
    for c in range(N):
        for i in range(len(PLAN[art]['swells'])):
            rows = np.where(part[:, c] == i)[0]
            deep[rows, c] = max(4, len(rows))
    lit = np.interp(down / deep, [0, 0.2, 0.55, 1.0], [1.5, 0.9, -0.2, -1.8]) + 0.5 * (down < 1)
    kind = np.where(kind >= 0.9, 0.4, kind)
    for x, y, rx, ry in PLAN[art]['russet']:                # a few patches are turning russet: red tufts among green ones, since a solid red patch far off is a roof
        near = np.hypot((XX - x) / rx, (YY - y) / ry)
        tuft = _hash(np.floor(XX / 2 + 0.5 * (YY % 2) + 3 * _hash(0 * XX, YY, 8)), YY, 14 + x)
        kind = np.where((near < 1) & (tuft > 0.35 + 0.4 * near), 0.95, kind)
    quiet = np.zeros((N, N))
    for x, y, rx, ry, dark in PLAN[art]['quiet']:           # plain dark plants behind the waxwing and the near sprig
        on = np.hypot((XX - x) / rx, (YY - y) / ry) + 0.3 * (vn(XX, YY, 4.0, 13) - 0.5) < 1
        quiet[on], kind[on] = 1, dark
    tuft = vn(XX, YY * 1.7, 2.0, 31)
    fine = (0.6 * (tuft > 0.72) - 0.6 * (tuft < 0.26)) * np.clip((g - 4) / 14.0, 0, 1) * (1 - quiet)
    on = part >= 0
    for lo, hi, ramp, step in ((0, .30, 'me_meadow', 5.8), (.30, .52, 'me_meadow', 4.2), (.52, .74, 'me_leaf', 4.7), (.74, .90, 'me_meadow', 3.5), (.90, 1.01, 'me_barrens_russet', 4.9)):
        T.put(on & (kind >= lo) & (kind < hi), ramp, whole(step + lit * (0.6 if 'russet' in ramp else 1) + fine, 2))
    for x, y in PLAN[art]['blue']:                          # the first ripe berries farther off, a few in a cluster
        for a, b, step in ((0, 0, 5.6), (1, 0, 4.2), (2, 1, 5.2), (-1, 1, 4.6)):
            T.dot(x + a, y + b, 'me_berry', step)
    return part, down, g


# ---- boulders left by the ice: outlines and faces laid by hand, columns from the middle of the foot and rows above it

PLANE = dict(top=8.4, lit=6.6, side=5.2, turn=3.8, shade=2.6, deep=1.6)
BOULDERS = {
    # the large one: a high blunt shoulder on the left, a long broken slope to the right, a slab split off it
    'great': dict(planes=[('shade', [(-9, 0), (-10, -4), (-7.5, -7), (-6.5, -10.5), (-4, -12.5), (2, -13.5), (6, -10.5), (8, -7), (11, -5), (12, 0)]),
                          ('lit', [(-9, 0), (-10, -4), (-7.5, -7), (-6.5, -10.5), (-1, -9), (-2, -4), (-0.5, 0)]),
                          ('side', [(-9, 0), (-10, -4), (-6.5, -3), (-5, 0)]),
                          ('top', [(-6.5, -10.5), (-4, -12.5), (2, -13.5), (6, -10.8), (3.6, -9.4), (-1, -8.8)]),
                          ('turn', [(-1, -9), (3.6, -9.4), (2.6, -5), (3.6, 0), (-0.5, 0), (-2, -4)]),
                          ('deep', [(7, 0), (7, -4), (8, -6), (11, -4), (12, 0)]),
                          ('top', [(6.4, -6), (8, -7.6), (11, -5.6), (11.6, -4), (9, -3.8)])],
                  cracks=[[(3, -9), (2.4, -6), (3.6, -3), (3, -1)], [(-7, -7), (-4, -6), (-3, -4)]],
                  lichen=[(-5, -8), (-4, -8), (-5, -7), (0, -11), (1, -11), (1, -3), (-7, -2)]),
    # a long low slab, split across, its left half tipped up
    'slab': dict(planes=[('turn', [(-8, 0), (-8.6, -2), (-5, -5.4), (-0.6, -4), (-1.4, 0)]), ('lit', [(-8, 0), (-8.6, -2), (-5, -5.4), (-5.4, -2), (-4.6, 0)]),
                         ('top', [(-8.8, -2.4), (-5, -6), (-0.4, -4.4), (-2.4, -3)]),
                         ('side', [(-0.4, 0), (-0.2, -2.6), (3.6, -2), (4, 0)]), ('shade', [(3.6, -2.2), (7.6, -3.4), (8, 0), (3.8, 0)]), ('top', [(-0.4, -2.6), (2, -4.4), (7.6, -3.8), (3.8, -2)])],
                 cracks=[[(-0.9, -3), (-1, 0)]], lichen=[(-6, -3), (2, -3), (3, -3)]),
}


def boulder(T, G, name, x, foot, size=1.0):
    B = BOULDERS[name]
    place = lambda a, b: (x + a * size, foot + 0.5 + b * size)  # noqa: E731
    mine = np.zeros((N, N), bool)
    for kind, pts in B['planes']:
        on = poly([place(*q) for q in pts])
        mine |= on
        grain = vn(XX, YY * 1.4, 2.2, 60 + len(name))
        T.put(on, 'me_barrens_granite', PLANE[kind] + 0.8 * (grain > 0.8) - 0.8 * (grain < 0.2))
    for pts in B.get('cracks', ()):
        for a, b in zip(pts, pts[1:]):
            for q in pk.line(*(int(round(w)) for w in (*place(*a), *place(*b)))):
                if 0 <= q[0] < N and 0 <= q[1] < N and mine[q[1], q[0]]:
                    T.dot(*q, 'me_barrens_granite', max(0.6, T.step[q[1], q[0]] - 2.6))
    for a, b in B.get('lichen', ()):
        c, r = (int(round(w)) for w in place(a, b))
        if 0 <= c < N and 0 <= r < N and mine[r, c]:
            T.dot(c, r, 'me_barrens_lichen', T.step[r, c] - 1.0)
    seat(T, G, mine, foot)


# small ones by hand, in the steps of the granite (j to s: 0 to 9)
STONES = {
    'tooth': ['....ss', '..rrsn', '.qrrnm', '.qqrnm', 'pqqpml', 'ppqpml', 'oppolk'],
    'flat': ['..rrsrr..', 'pqrqqqpnm', '.oppponml'],
    'lump': ['...rr.', '.srrnm', 'qqrqnm', 'pqqoml', 'oppolk'],
    'bit': ['.rrr', 'qqnm', 'oonl'],
    'chip': ['rr.', 'qpm'],
}


def seat(T, G, mine, foot):
    """Sit a stone in the plants: a dark foot, a shadow on the plants at its right, and a few leaves in front of its lowest row."""
    G[mine] = G[min(N - 1, int(foot) + 1), np.clip(np.where(mine)[1], 0, N - 1)].mean() - 0.5
    shadow = np.roll(np.roll(mine, 2, 1), 1, 0) & ~mine & (YY > foot - 2) & (YY <= foot + 1)
    under = np.roll(mine, 1, 0) & ~mine & (YY >= foot)
    for on, less in ((shadow & ~under, 1.6), (under, 2.6)):
        T.step[on] = np.maximum(0.6, T.step[on] - less)
    for c in range(N):
        for j in range(int(round(2.6 * float(vn(c, foot, 2.7, 41)) - 0.3)) if mine[min(N - 1, int(foot)), c] else 0):
            T.dot(c, foot - j, 'me_meadow', 4.8 - 1.2 * (j == 0) + 0.8 * float(_hash(float(c), foot, 42)))


def stone(T, G, name, x, foot, flip=False):
    rows = STONES[name]
    mine = np.zeros((N, N), bool)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            c, r = x + i, foot - len(rows) + 1 + j
            if ch != '.' and 0 <= c < N and 0 <= r < N:
                mine[r, c] = True
                T.dot(c, r, 'me_barrens_granite', 'jklmnopqrs'.index(ch))
    seat(T, G, mine, foot)


# ---- the near sprigs

# small oval leaves by hand, pointing right, up and right, up, and up and left: h the half toward the light, m the other half; 5 px ones, and 7 px ones for the nearest plant
LEAVES = {
    'e': ['.hhh.', 'hhhhm', '.mmm.'], 'ne': ['...hh', '.hhhm', 'hhhm.', 'hmm..'], 'n': ['.h.', 'hhm', 'hhm', 'hhm', '.m.'], 'nw': ['hh...', 'hhhh.', '.mhhm', '..mmm'],
    'E': ['..hhhh.', 'hhhhhhm', 'hmmmmmm', '..mmm..'], 'NE': ['....hhh', '..hhhhm', '.hhhhmm', 'hhhmmm.', 'hmmm...'], 'N': ['..h..', '.hhm.', 'hhhmm', 'hhhmm', 'hhhmm', '.hhm.', '..m..'],
    'NW': ['hhh....', 'hhhhh..', 'mhhhhh.', '.mmhhhm', '...mmmm'],
}


def leaf(T, x, y, kind, step=6.4, ramp='me_meadow'):
    """A leaf of LEAVES, its upper left corner at (x, y): two flat halves and a dark edge below and to the right, which keeps it apart from what lies behind."""
    rows = LEAVES[kind]
    on = {(x + i, y + j): ch for j, row in enumerate(rows) for i, ch in enumerate(row) if ch != '.'}
    for q, r in sorted(on):
        for c in ((q, r + 1), (q + 1, r + 1)):
            if c not in on:
                T.dot(*c, 'me_spruce', 2.0)
    for (q, r), ch in sorted(on.items()):
        T.dot(q, r, ramp, step + (0.8 if ch == 'h' else -1.2))


BERRIES = {'b': ('me_berry', (6.2, 4.8, 3.2), 9.6, 1.0), 'p': ('me_barrens_rose', (6.4, 5.0, 3.6), 9.0, 1.6), 'g': ('me_meadow', (9.0, 8.2, 7.0), 10, 4.0)}


def berry(T, x, y, kind='b', size=3):
    """One berry, its upper left corner at (x, y): b ripe and dusty blue, p half ripe and rose purple, g pale green; 4, 3 or 2 px. A 4 px one is round, with a pixel of bloom, a tiny dark crown and a thin dark edge
    below and to the right, which keeps it apart from the berry behind."""
    ramp, tones, bloom, crown = BERRIES[kind]
    rows = {4: ['.ab.', 'aabb', 'abkc', '.cc.'], 3: ['aab', 'aWc', 'bcc'], 2: ['ab', 'bc']}[size]
    if size == 4:
        for i, j in ((4, 1), (4, 2), (3, 3), (1, 4), (2, 4)):
            T.dot(x + i, y + j, 'me_spruce', 1.4)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(x + i, y + j, ramp, dict(zip('abc', tones), k=crown, W=bloom)[ch])
    if size == 4:
        T.dot(x + 1, y + 1, ramp, bloom)


# the near plants, from the foot of each: stems as (column, row) points; parts, far ones first: ('leaf', column, row, kind, step, ramp) and ('berry', column, row, kind, size)
M, R = 'me_meadow', 'me_barrens_russet'
SPRIGS = {
    'perch': dict(stems=[[(0, 0), (-1, -8), (0, -15)], [(0, 0), (-7, -7)], [(1, 0), (5, -8), (7, -17)], [(1, 0), (12, -6)]], parts=[
        ('leaf', -10, -11, 'nw', 5.0, M), ('leaf', -6, -5, 'nw', 5.0, M), ('leaf', -9, -5, 'e', 4.8, R), ('leaf', 1, -6, 'ne', 4.8, M), ('leaf', -6, -14, 'nw', 6.2, M), ('leaf', 0, -11, 'ne', 5.6, M),
        ('leaf', 11, -9, 'ne', 5.8, M), ('leaf', 7, -4, 'e', 5.2, M), ('leaf', 1, -15, 'e', 7.0, M), ('leaf', 7, -13, 'e', 6.0, M), ('leaf', 7, -20, 'ne', 6.8, M), ('leaf', -4, -9, 'e', 6.4, M),
        ('berry', 9, -17, 'p', 2), ('berry', 6, -17, 'b', 3), ('berry', 8, -15, 'b', 3), ('berry', 12, -4, 'g', 3), ('berry', 15, -5, 'b', 3), ('berry', 14, -2, 'b', 3)]),
    'near': dict(stems=[[(2, 0), (-5, -7), (-11, -15)], [(2, 0), (0, -10), (1, -18)], [(0, 0), (-12, -4)]], parts=[
        ('leaf', -18, -7, 'NW', 4.8, M), ('leaf', -3, -20, 'NW', 4.8, M), ('leaf', -1, -13, 'NE', 5.2, M), ('leaf', -10, -20, 'N', 6.2, M), ('leaf', -18, -17, 'NW', 6.6, M), ('leaf', -8, -14, 'NE', 6.2, M),
        ('leaf', -5, -6, 'E', 5.4, M), ('leaf', -1, -9, 'NE', 5.0, R),
        ('berry', -12, -13, 'p', 4), ('berry', -8, -13, 'b', 4), ('berry', -15, -11, 'b', 4), ('berry', -5, -11, 'b', 4), ('berry', -17, -8, 'g', 4), ('berry', -12, -9, 'b', 4), ('berry', -8, -9, 'b', 4)]),
}


def sprig(T, name, x, y, bend=0.0):
    """One near plant of wild blueberry, its foot at (x, y); bend: how far the wind leans it, in whole pixels, more toward the tips."""
    S = SPRIGS[name]
    tall = max(-pts[-1][1] for pts in S['stems'])
    push = lambda r: int(round(bend * min(1, max(0, -r / tall)) ** 0.8))  # noqa: E731
    for pts in S['stems']:
        for (a, b), (c, d) in zip(pts, pts[1:]):
            for q in pk.line(x + a + push(b), y + b, x + c + push(d), y + d):
                T.dot(*q, 'me_wood', 3.4)
    for what, a, b, kind, *rest in S['parts']:
        (leaf if what == 'leaf' else berry)(T, x + a + push(b), y + b, kind, *rest)


# ---- the waxwing, facing right, 14 rows from crest to tail tip. T tan, t the crest, b breast, c its fade into y the belly, m k the mask, w the pale line under it, B bill, g back, G wing, d its dark edge and the tail,
# R the red dot, Y tail tip, l foot
BODY = [
    '....ggTTTT...',
    '...ggGTTTTT..',
    '..ggGGTTTTT..',
    '.ggGGGbTTTT..',
    '.gGGGGbbbT...',
    '.dGGGRccb....',
    'ddGGdyyc.....',
    'ddd.yyy......',
    'dd...l.l.....',
    'YY...........']
# each head: the sprite's row its first row lies on, then its rows; the bill is a lighter grey than the mask and stays on another row or a pixel away from it
HEADS = {
    'level': (0, ['....t........', '.....ttTT....', '.....TTTTTT..', '......TmkkT..', '......TTTwwBB', '......TTTT...']),
    'alert': (-1, ['.....t.......', '.....ttTT....', '.....TTTTTT..', '......TmkkT..', '......TTTwwBB', '......TTTT...', '.....TTTTT...']),
    'down': (2, ['....t........', '.....ttTTT...', '......TTTTT..', '......TmkkT..', '.......TTwwD.', '........TT..D']),
    'reach': (4, ['....tt.......', '.....ttTTT...', '......TTTTT..', '.......TmkT..', '.......TTwkT.', '........TTTD.', '...........D.']),
    'back': (0, ['.........D...', '.......TTD.D.', '......TTTTD..', '.....tTTTkT..', '....t.TmkwT..', '......TTTT...']),
}
BIRD_INK = dict(T=('me_waxwing_tan', 6.4), t=('me_waxwing_tan', 4.8), b=('me_waxwing_tan', 7.2), c=('me_waxwing_tan', 8.4), m=('me_waxwing_grey', 3.2), k=('me_waxwing_grey', 0.4), w=('me_waxwing_tan', 8.8),
                B=('me_waxwing_grey', 5.0), D=('me_waxwing_grey', 2.8), g=('me_waxwing_grey', 5.6), G=('me_waxwing_grey', 4.2), d=('me_waxwing_grey', 2.8), R=('me_barrens_red', 5), y=('me_waxwing_yellow', 8.0), Y=('me_waxwing_yellow', 6.6),
                l=('me_waxwing_grey', 1.0))


def waxwing(T, x, foot, pose='level'):
    """The cedar waxwing, its feet on row `foot`, the first column of the sprite at x: one fixed body and a head drawn for each pose."""
    T.sprite(BODY, x, foot + 1, BIRD_INK)
    at, rows = HEADS[pose]
    T.sprite(rows, x, foot - 13 + at + len(rows), BIRD_INK)


# ---- the picture

P_SEED = 7
PLAN = {
    True: dict(sky=[(0, 0.75), (10, 2.5), (18, 4.5), (24, 6.0)], hill=[(0, 22), (10, 20.4), (20, 18.6), (27, 18), (34, 19.4), (44, 21.5), (54, 22.6), (63, 23)],
               wood=[(0, 3), (12, 2.4), (24, 3), (36, 3.4), (50, 3.4), (63, 4)], foot=25,
               clouds=[(16, [(34, 2, 3.4), (41, 4.4, 5.4), (50, 8, 8.4), (59, 5, 6.4), (66, 7, 7.4)]), (9, [(-2, 3, 6.4), (6, 3.4, 4.4), (13, 1, 2.6)])],
               swells=[([(0, 26), (14, 25), (30, 23), (46, 24), (63, 26)], 1), ([(0, 27), (14, 26), (30, 29), (46, 33), (63, 35)], 4), ([(0, 38), (16, 37), (34, 33.5), (50, 30), (63, 28)], 8.5),
                       ([(0, 43), (18, 44), (36, 47.5), (52, 51), (63, 53)], 19), ([(0, 59), (20, 57), (36, 54), (50, 51), (63, 49)], 30)],
               quiet=[(11, 43, 13, 9, .4), (54, 56, 14, 10, .8), (8, 60, 16, 8, .8)], russet=[(15, 30, 15, 3.4), (46, 28, 12, 2.4)], blue=[(31, 51), (24, 49), (26, 60), (29, 62), (42, 51)],
               great=(41, 45, 1.0), stones=[('chip', 12, 29, False), ('bit', 27, 33, False), ('flat', 55, 32, False), ('lump', 22, 41, False), ('tooth', 56, 42, False), ('slab', 35, 59, 1.0)],
               perch=(9, 64), near=(62, 64), bird=(4, 48)),
    False: dict(sky=[(0, 2.5), (20, 2.75), (26, 3.75), (33, 5.5), (36, 6.0)], hill=[(0, 34), (10, 32.4), (20, 30.6), (27, 30), (34, 31.4), (44, 33.5), (54, 34.6), (63, 35)],
                wood=[(0, 3), (12, 2.4), (24, 3), (36, 3.4), (50, 3.4), (63, 4)], foot=37,
                clouds=[(32, [(43, 1, 3.4), (50, 2.4, 4.4), (57, 6, 6.4), (61, 2, 5.4), (65, 13, 8.4)]), (17, [(-2, 3, 6.4), (5, 1.4, 3.4)])],
                swells=[([(0, 38), (14, 37), (30, 35), (46, 36), (63, 38)], 1), ([(0, 39), (14, 38), (30, 40), (46, 43), (63, 45)], 4), ([(0, 47), (16, 46), (34, 43.5), (50, 41), (63, 39.5)], 8.5),
                        ([(0, 50), (18, 51), (36, 54), (52, 57), (63, 58)], 18), ([(0, 63), (20, 62), (36, 60), (50, 58), (63, 57)], 28)],
                quiet=[(11, 46, 13, 9, .4), (54, 60, 14, 9, .8), (8, 62, 16, 7, .8)], russet=[(21, 40, 8, 1.8), (48, 41, 12, 2.4)], blue=[(30, 57), (24, 61), (25, 54), (43, 57)],
                great=(39, 54, 1.0), stones=[('bit', 26, 43, False), ('flat', 54, 43, False), ('lump', 22, 50, False), ('tooth', 54, 50, False), ('slab', 34, 62, 0.9)],
                perch=(9, 67), near=(64, 69), bird=(4, 51)),
}


# a cloud shadow's life, two loops long: (age in poses, middle column, middle ground row, half width, half depth); the second shadow is a loop younger than the first, so the pattern closes
LIFE = [(0, 20, -6, 14, 3), (16, 24, 4, 22, 3.6), (32, 27, 10, 26, 5.6), (44, 40, 22, 29, 9), (54, 64, 35, 32, 12), (64, 112, 48, 30, 12)]


def shadows(p, ground):
    """The steps two cloud shadows take off the land at pose p, by ground row, so they bend over the swells: soft ragged edges in half steps, 2.8 steps in the heart."""
    f = np.zeros((N, N))
    for age in (p, p + BEATS):
        x, y, rx, ry = (np.interp(age, [k[0] for k in LIFE], [k[i] for k in LIFE]) for i in (1, 2, 3, 4))
        u, v = (XX - x) / rx, (ground - y) / ry
        lumps = 0.4 * (vn(u * 3.0 + 9, v * 2.2 + 9, 1.0, 51) - 0.5)
        f = np.maximum(f, 1.0 + lumps - np.hypot(u, v) ** 1.0)
    return -whole(2.8 * np.clip(f / 0.42, 0, 1), 2)


_STILL = {}


def still(art):
    """Everything that keeps its place: sky, clouds, hill, wood, barren, boulders, and each pixel's ground row (below 0: no shadow falls there)."""
    if art not in _STILL:
        P, T = PLAN[art], Tones()
        sky(T, P['sky'], ramp='me_morning')
        clouds(T, P['clouds'])
        far_edge(T, P['hill'], P['wood'], P['foot'])
        part, _, G = barren(T, art)
        G = np.where(part >= 0, G, -99.0)
        for s in sorted(P['stones'] + [('great',) + P['great']], key=lambda s: s[2]):
            boulder(T, G, *s) if s[0] in BOULDERS else stone(T, G, *s)
        _STILL[art] = T, G
    return _STILL[art]


# the waxwing's part, pose by pose: the head, and where the berry in or over its bill is, from the sprite's first column and the row of its feet (None: no berry)
ACT = {3: 'alert', 4: 'alert', 5: 'alert', 9: 'down', 10: 'reach', 11: 'reach', 12: 'down', 13: 'level', 14: 'back', 15: 'back', 16: 'back', 17: 'back', 19: 'alert', 20: 'alert'}
CARRY = {11: (11, -2), 12: (12, -5), 13: (12, -9), 14: (10, -14), 15: (11, -16), 16: (10, -14)}
# the wind at the two near plants: the poses during which each leans by a pixel
LEAN = {'near': (4, 5, 6, 7, 15, 16, 17, 18, 25, 26, 27), 'perch': (22, 23, 24, 25, 26, 27)}


def gust(p, ground):
    """The steps a breath of wind adds to the plants of the open barren: a soft slanting front that runs over it from left to right once a loop."""
    d = (XX - 0.8 * ground - 5.0 * p + 60) / 15.0 + 0.8 * (vn(XX, YY * 2, 6.0, 71) - 0.5)
    return whole(1.0 * np.clip(1 - np.abs(d), 0, 1), 2)


def scene(art, p=0, pose=None):
    P, T = PLAN[art], Tones()
    S, G = still(art)
    over(T, S)
    F = Tones()
    sprig(F, 'near', *P['near'], bend=p in LEAN['near'])
    push = int(p in LEAN['perch'])
    sprig(F, 'perch', *P['perch'], bend=push)
    x, foot = P['bird']
    waxwing(F, x + push, foot, pose or ACT.get(p, 'level'))
    if p in CARRY and pose is None:
        berry(F, x + CARRY[p][0], foot + CARRY[p][1], 'b', 2)
    plants = np.isin(S.name, [S.index(n) for n in ('me_meadow', 'me_leaf', 'me_barrens_russet')])
    dim = np.where(G > -50, shadows(p, G) + gust(p, G) * plants, 0.0)
    over(T, F)
    dim = np.where(F.step >= 0, shadows(p, np.full((N, N), 36.0)) * 0.6, dim)
    return T, dim


def frame_at(p, art):
    T, dim = scene(art, p)
    im = np.zeros((N, N, 3))
    T.lay(im, dim)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'barrens')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('me_morning', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
