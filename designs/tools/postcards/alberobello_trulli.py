"""alberobello-trulli: a roof stone pushed home on one side of the cone comes out on the other, where a cat likes to rub its cheek; Italy, for 28 May 2028, on a 64x64 LED panel.

The picture. A lane in Alberobello on a clear, soft morning in May. Four trulli step back up a slight slope: low round whitewashed walls, steep cones of flat grey slabs laid in rings, each with a small plain finial, a ball or a flat disc. The sun stands behind us at the left; the shade on the walls is a soft blue-grey. The nearest house has one plank door in a plain round-headed opening, two steps and geraniums in clay pots. A ladder stands on the lane and leans on its eaves, seen a little from the side, and a man in an orange shirt stands on it, one hand on the rail and one on a stone of the roof. On the low wall at the other side of the house a chocolate brown cat with a cream muzzle, chest and paws dozes, its tail curled down the wall.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The man pushes the loose stone home. As it goes in, another stone of the same ring slides out on the far side, right over the cat. He puts his hand on his hip, shuts his eyes and is content. The cat looks up: just the thing to rub a cheek on. It gets up on its hind legs, forepaws against the eaves, sets its cheek to the end of the stone and pushes it in, and his stone comes out again under his nose. He looks, pushes it in once more, and this time keeps his hand on it; the cat rubs again, and the stone pushes his hand back.

How the loop closes. The second push of the cat brings the stone, the hand and the ring to where they stood in frame 0, and the cat sits down and dozes. The stone that was set comes out in view, for a cause that we see and he does not. The two stones always stick out five columns between them, and the joints of their ring move along by the same number.

Facts and sources, for shape and habit only. The walls of a trullo are of dry stone, whitewashed, 1.6 to 2 m high up to the spring of the vault; the plan is round or square, there are few openings besides the door; the roof has an inner vault and an outer skin of limestone slabs that tilt a little outward, and its stones can be taken off without harm to the rest; a worked pinnacle stands on top, a disc, a ball, a cone, a bowl or several of them (Wikipedia: Trullo). The slabs are thin and grey, the district climbs in stepped lanes (studiomatrx.org), and the old town is a World Heritage Site (unesco.cultura.gov.it). Departures: the man is drawn about twice as large as the house would have him, so that his head, his hands and the stone read; many houses of the town are square in plan, round ones are drawn because they are its image; no roof carries a painted sign, though some do there; a ring whose stones move round is the joke, since real slabs only lie on each other; the sizes of the cones, the ladder, the geraniums and the low walls are from general knowledge, and no house is a particular one.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'alberobello-trulli'
FRAMES, SPEED = 48, 200
META = {"title": "Stone Cones", "category": "creative",
        "description": "Morning in a lane of white round houses with grey stone cones in Alberobello, geraniums on the steps. A man on a ladder pushes a roof stone home, and another one slides out on the far side of the same ring, right beside a cat that likes to rub its cheek on things. "
                       "#alberobello #trulli #pixelart"}
# the series' text pair for pale skies and lit walls
TEXT = ('#0A1844', '#4A0C28')

# the ramps this picture uses: 0 shadow to 10 light
pk.register_ramps({
    # ---- new here
    'it_trullowhite': pk.make_ramp(['#34526A', '#7C92A0', '#B8BEBC', '#E0DCD0', '#F4EEDF', '#FFFCF2']),          #  whitewashed round walls: blue-grey shade (0-3), soft white (4-5), warm white in the sun (6-10)
    'it_chianca': pk.make_ramp(['#20283C', '#46505E', '#747C82', '#A0A298', '#CEC8B2', '#F4ECD0']),          # grey roof slabs: blue ink joints (0-1), slate (3-4), lichen grey (6), sunlit (8-10)
    # ---- from Italy's opener (italy-a), unchanged
    'it_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'it_limestone': pk.make_ramp(['#34526A', '#6A8A90', '#B0B8A8', '#D8CEB2', '#F0E4C6', '#FFFAEA']),
    'it_clearmorning': pk.make_ramp(['#2C5490', '#4F80BE', '#7CACDA', '#AFCFE4', '#DEE2D8', '#FBEED2']),
    'it_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'it_newgrass': pk.make_ramp(['#2C2652', '#48486A', '#5A7854', '#92A652', '#D0CA78', '#F6EAB6']),
    'it_tile': pk.make_ramp(['#3A1C34', '#6E3440', '#A65440', '#CE7C54', '#EAAA7E', '#FCDCB6']),
    'it_corkoak': pk.make_ramp(['#141C24', '#283630', '#445440', '#6E7A52', '#A2A870', '#DCDCA8']),
    'it_flesh': pk.make_ramp(['#3A1428', '#7A2C3C', '#B85C62', '#DE9490', '#F4C2B4', '#FFE8DC']),
    'it_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'it_cobble': pk.make_ramp(['#181C32', '#34384E', '#585C6C', '#828490', '#B2B0AE', '#E6E0D0']),
    'it_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'it_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'it_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'it_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'it_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'it_orange': pk.make_ramp(['#5A1E24', '#A63E1E', '#E0681C', '#F89028', '#FFBE5C', '#FFECB8']),
    'it_honeystone': pk.make_ramp(['#3E3040', '#6E5250', '#A27C5C', '#CEA66E', '#EACB90', '#FCEEC8']),
})
# drawn in quarter steps
FINE = ('it_trullowhite', 'it_clearmorning')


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


# ---- the plan of each version, in columns and rows
# near, far, left, top: the houses; each: middle of the cone, row of its tip, half its width at the eaves, row of the eaves, row of the wall's foot
# ring: which course of the near cone holds the loose stones; foot, head: the ladder's near rail on the ground and at its top; man: left column and top row of his head; tread: row of the rung he stands on; wall: row of the cat's wall
PLAN = {
    True: dict(near=(29.5, 6, 16, 33, 55), left=(5.0, 7, 12.0, 20, 36), far=(59.5, 24, 7.6, 37, 47), top=(63.0, 14, 4.6, 22, 28), ring=7, foot=(59, 61), head=(45.0, 31), man=(49, 12), tread=42, wall=42),
    False: dict(near=(28.5, 29, 15, 47, 58), left=(5.0, 20, 12.0, 31, 48), far=(59.5, 33, 7.4, 45, 54), top=(63.0, 25, 4.6, 33, 39), ring=3, foot=(55, 62), head=(43.6, 45), man=(47, 28), tread=55, wall=53),
}
COURSE = 3                                                                    # rows in a course of slabs


def at_pose(table, p):
    """The last entry at or before a pose."""
    return table[max(q for q in table if q <= p)]


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


SKY = {True: [(0, 2.0), (12, 3.0), (24, 4.8), (36, 7.0)], False: [(0, 2.95), (12, 3.2), (24, 3.7), (30, 4.4), (40, 5.4)]}


def round_of(house):
    """For every pixel, how far round the house it lies: -1 the left edge, 1 the right one."""
    cx, tip, half, eave, foot = house
    return np.clip((XX - cx + .0) / half, -1, 1)


def width(house, v):
    """Half the cone's width v rows under its tip: nearly straight sides, a little fuller in the middle."""
    return np.maximum(house[2] * np.clip(v / (house[3] - house[1]), 0, 1) ** .9, 1.7 if house[2] > 10 else 1.0)


def cone(T, house, seed, course=COURSE, ring=None, slide=0, dim=0.0, sag=2.6):
    """A roof of flat grey slabs in rings, each ring's edge over the next. ring: the course with the loose stones, slide: how many columns its stones have moved."""
    cx, tip, half, eave, foot = house
    high = eave - tip
    t = np.clip((YY - tip + .5) / high, .02, 1.0)
    u = np.clip((XX - cx) / width(house, YY - tip + .5), -1, 1)
    v = YY - tip + sag * t * np.sqrt(1 - u * u)
    k = np.floor(v / course)
    r = v - k * course
    wide = width(house, YY - tip + 1.0) + np.where((YY - tip) % course == course - 1, .5, -.2)
    on = (YY >= tip) & (v < high) & (np.abs(XX - cx) <= wide)
    a = np.arcsin(u)
    light = 1.7 * np.cos(a + .75)                                             # the sun stands at the left, behind us
    move = np.where(k == ring, slide, 0) if ring is not None else 0
    long = 4.6 if course > 2 else 3.6
    lot = lambda x: np.floor((x - cx - move) / long + _hash(k, 3, seed) * 4 + 40)
    stone = lot(XX)
    joint = stone != lot(XX - 1)
    tone = 3.7 + light + 1.1 * (_hash(stone, k, seed) - .5) + np.where(r < 1, .8, 0) - np.where(r >= course - 1, 1.5, 0) - np.where(joint & (r >= 1), .8, 0)
    if ring is not None:
        tone += np.where(k == ring, .9, 0)
    T.put(on, 'it_chianca', whole(tone + dim, 2))
    return on


def wall(T, house, dim=0.0, sag=2.6, dip=1.6):
    """A low round whitewashed wall, sun on its left half, blue-grey shade on the right, the eaves' shadow under the roof."""
    cx, tip, half, eave, foot = house
    w = half - 1.5
    u = np.clip((XX - cx) / w, -1, 1)
    c = np.sqrt(1 - u * u)
    on = (np.abs(XX - cx) <= w) & (YY >= eave - sag * c - 1) & (YY <= foot + dip * c)
    a = np.arcsin(u)
    T.put(on, 'it_trullowhite', whole(2.0 + 3.8 * np.clip(np.cos(a + .7), 0, 1) + .35 * (vn(XX / 2.0, YY, 2.4, 9) - .5) + dim, 2))
    under = on & (YY < eave - sag * c + 1.6)
    T.lift(under, -1.7)
    T.lift(on & (YY > foot + dip * c - 1), -.8)
    return on


def finial(T, house, kind):
    """A plain pale stone on the tip: a ball or a flat disc on a short foot."""
    cx, tip = house[0], house[1]
    x = int(cx - .5)
    rows = {'ball': ['.abbb.', 'abbbbc', 'abbbbc', 'bbbbcc', '.bccd.'], 'low': ['.abbb.', 'abbbbc', 'bbbbcc', '.bccd.'], 'disc': ['abbc', 'bccd'], 'small': ['ab', 'bc']}[kind]
    x0 = x - (len(rows[0]) - 2) // 2
    T.sprite(rows, x0, tip - 1, dict(a=('it_limestone', 7.4), b=('it_limestone', 5.8), c=('it_limestone', 4.6), d=('it_limestone', 2.6)))


def door(T, x0, x1, top, foot, name='it_haywood', v=3.6):
    """One plank door in a plain round-headed opening."""
    n = x1 - x0 + 1
    cut = {7: (2, 1)}.get(n, ())                                     # columns the arch takes off each side, from its crown down
    hole = np.zeros((N, N), bool)
    for y in range(top, foot + 1):
        c = cut[y - top] if y - top < len(cut) else 0
        hole |= box(x0 + c, y, x1 - c, y)
    if n > 4:
        ring = (shifted(hole, 1, 0) | shifted(hole, -1, 0) | shifted(hole, 0, -1)) & ~hole & (YY <= foot)
        T.put(ring, 'it_trullowhite', 7.0)
    T.put(hole, name, v)
    if n > 4:
        T.put(hole & ((XX - x0) % 2 == 1), name, v - .8)
        T.put(hole & ~(shifted(hole, 1, 0) & shifted(hole, 0, 1)), name, 1.2)
        T.dot(x1 - 1, (top + foot) // 2 + 2, 'it_paint_yellow', 6.0)


POTS = {'big': ['..r.R.', '.RrrgR', 'rRgRrr', 'grrRgg', '.gGgG.', '.oooq.', '.ooqq.', '..oq..'], 'mid': ['.rR..', 'rRrgR', 'gRrrg', '.gGg.', '.ooq.', '.oqq.'], 'small': ['rR.', 'Rrg', 'oq.'], 'low': ['.r.Rr..', 'rRrgrRr', 'gGrRgGg', '.ooooq.', '.oooqq.']}
POTINK = dict(r=('it_cloth_red', 6.2), R=('it_cloth_red', 4.8), g=('it_newgrass', 4.4), G=('it_newgrass', 2.8), o=('it_tile', 5.6), q=('it_tile', 4.0))


def pot(T, kind, x, foot):
    T.sprite(POTS[kind], x, foot, POTINK)


def lane(T, art):
    """Sky, the lane that climbs between the houses, and the houses from the farthest to the nearest."""
    P = PLAN[art]
    T.put(YY >= 0, 'it_clearmorning', sky_steps(SKY[art], YY))
    h = P['top']
    crest = h[4] - 3.6 + 3.4 * vn(XX, 0 * XX, 4.0, 4)                         # olive trees behind the houses
    T.put((YY >= crest) & (XX > 34), 'it_corkoak', whole(3.6 + 2.0 * vn(XX, YY, 2.2, 8) + 1.0 * (YY < crest + 1), 2))
    wall(T, h, -.2, 1.0, .5)
    cone(T, h, 5, 2, dim=.5, sag=1.0)
    finial(T, h, 'small')
    near, far = P['near'][4], P['far'][4]
    T.put((XX > 34) & (YY >= h[4]), 'it_trullowhite', 2.4)                    # a garden wall below them
    T.put((XX > 34) & (YY >= h[4]) & (YY < h[4] + 1), 'it_trullowhite', 5.4)
    on = poly([(38, near - 1), (43, far - 1), (49, far - 5), (56, far - 5), (66, far + 1), (66, 66), (-2, 66), (-2, near)]) | (YY >= near)
    T.put(on, 'it_cobble', 5.2)
    paving(T, art, on)
    h = P['far']
    wall(T, h, 0, 1.4, .9)
    door(T, int(h[0]) - 1, int(h[0]) + 1, h[3] + 3, h[4], 'it_shutter_green', 3.4)
    cone(T, h, 9, 2, dim=.3, sag=1.4)
    finial(T, h, 'small')
    pot(T, 'small', int(h[0]) + 2, h[4] + 1)
    h = P['left']
    w = P['wall']
    wall(T, h, -.6, 1.4, .8)
    cone(T, h, 14, 2, dim=.2, sag=1.4)
    finial(T, h, 'disc')
    T.put(box(12, h[3] + 5, 17, w) | box(0, h[4] + 1, 17, w), 'it_trullowhite', 1.4)                   # a yard wall in the shade closes the gap between the two
    # a low wall between that house and ours: the cat's seat
    T.put(box(0, w + 1, 17, near), 'it_trullowhite', whole(3.4 + .5 * (vn(XX, YY, 3.0, 2) - .5), 2))
    T.put(box(0, w + 1, 17, w + 1), 'it_trullowhite', 7.0)
    T.put(box(0, w + 2, 17, w + 2), 'it_trullowhite', 5.4)


def paving(T, art, on):
    """Worn slabs that climb away from us, their joints drawing together."""
    P = PLAN[art]
    y0 = P['far'][4] - 14
    d = 30.0 / np.maximum(YY - y0, 1)
    row = np.floor(d * 4.5)
    first = row != np.floor(30.0 / np.maximum(YY + 1 - y0, 1) * 4.5)
    across = np.floor((XX - 50) * d / 5.0 + _hash(row, 1, 4) * 3 + 60)
    side = across != np.floor((XX - 1 - 50) * d / 5.0 + _hash(row, 1, 4) * 3 + 60)
    T.lift(on, .8 * (_hash(row, across, 7) - .5))
    T.lift(on & first, -.7)
    T.lift(on & side & ~first, -.7)


def loose(T, art, right, left):
    """The two stones of one ring that stick out: columns each one shows beyond the cone. Returns the column of each tip and their top row."""
    h, k = PLAN[art]['near'], PLAN[art]['ring']
    y = h[1] + k * COURSE
    w = width(h, k * COURSE + 2.0) + .5
    a, b = int(np.ceil(h[0] - w)), int(np.floor(h[0] + w))
    for n, x0, x1 in ((right, b + 1, b + right), (left, a - left, a - 1)):
        if n:
            T.put(box(x0, y, x1, y + 2), 'it_honeystone', whole(np.where(YY == y, 9.4, 6.2), 2))
    return a - left, b + right, y


def ladder(T, art):
    """Two pale rails seen a little from the side, thin darker rungs between them; it stands on the lane and leans on the eaves."""
    (x0, y0), (x1, y1) = PLAN[art]['foot'], PLAN[art]['head']
    col = lambda y: x1 + (x0 - x1) * (y - y1) / (y0 - y1)
    for y in range(int(PLAN[art]['tread']) - 12, y0, 4):
        if y > y1:
            for i in (1, 2, 3):
                T.dot(np.floor(col(y)) + i, y, 'it_haywood', 3.6)
    for y in range(int(np.ceil(y1)), y0 + 1):
        T.dot(np.floor(col(y)) + 4, y, 'it_haywood', 7.4)
        T.dot(np.floor(col(y)), y, 'it_haywood', 9.0)
    return col
# ---- the man, about forty: short brown hair, tan skin. s skin, S its shade, l lit; h hair, H its light; e eye; n nose; m mouth; b brow; c a corner. Drawn looking right, set down mirrored
def skin(v):
    return dict(s=('it_skin', v), l=('it_skin', v + .6), S=('it_skin', v - .8), n=('it_skin', v + .9), m=('it_skin', v - 2.0), c=('it_skin', v - .8), d=('it_skin', v - 1.8), b=('it_skin', v - 1.6), e=('it_hair', 0))


HEAD = ['..hHhh...',
        '.hHhhhhh.',
        'hHhhhhhh.',
        'hhhhhsss.',
        'hhhhssss.',
        '.hSSssel.',
        '.hSSssssn',
        '..Sssssc.',
        '..Ssssm..',
        '...ssss..',
        '..SSs....']
INK = dict(skin(5.8), h=('it_hair', 4.0), H=('it_hair', 5.4))


def edge(T, on, up, down):
    """Light along the upper edge of a limb and shade along its lower one, in runs, never a lone dot."""
    a, b = on & ~shifted(on, 0, 1), on & ~shifted(on, 0, -1)
    T.lift(a & (shifted(a, 1, 0) | shifted(a, -1, 0)), up)
    T.lift(b & (shifted(b, 1, 0) | shifted(b, -1, 0)), down)


def limb(T, a, b, c, sleeve, arm, wide=1.7):
    """A bare arm with a short sleeve: shoulder a, elbow b, wrist c."""
    a, b, c = (np.array(q, float) for q in (a, b, c))
    low = thick(a, b, wide * .85, wide * .75) | thick(b, c, wide * .75, wide * .6)
    T.put(low, *arm)
    edge(T, low, .6, -.9)
    half = a + (b - a) * .6
    up = thick(a, half, wide * 1.05, wide * 1.05)
    T.put(up, *sleeve)
    edge(T, up, .7, -1.2)


def head(T, x, y, eye='on', mood='flat'):
    """His head in profile, looking left. Eye: on, down, shut; mood: flat, glad, oh."""
    r = [list(q) for q in HEAD]
    i = 6
    if eye == 'down':
        r[5][i], r[6][i] = 'c', 'e'
    elif eye == 'shut':
        r[5][i] = 'd'
    if mood == 'glad':
        r[8][5], r[7][6], r[8][6] = 'm', 'm', 's'
    elif mood == 'oh':
        r[8][6], r[9][6] = 'm', 'c'
    T.sprite([''.join(q) for q in r], x, y + len(r) - 1, INK, flip=True)


# ---- the cat: chocolate brown with a cream muzzle, chest and paws; it looks right. Head and body are pieces of their own. b coat, B its lit back, w cream, e eye, d closed eye, n nose
CATHEAD = {'look': ['.b...b..', '.bb.bb..', 'bbbbbbb.', 'bbbbbeb.', 'bbbbbwwn', 'bbbbwww.', '.bbbbb..'], 'up': ['.b...b..', '.bb.bb..', 'bbbbbeb.', 'bbbbbwwn', 'bbbbwww.', 'bbbbbbb.', '.bbbbb..'],
           'shut': ['.b...b..', '.bb.bb..', 'bbbbbbb.', 'bbbbddb.', 'bbbbbwwn', 'bbbbwww.', '.bbbbb..']}
SIT = ['..Bbbw..', '.Bbbbww.', '.Bbbbww.', 'Bbbbbww.', 'Bbbbb.w.', 'Bbbbb.w.', 'bbbbbbww']
STAND = ['...Bbbw.', '..Bbbbww', '..Bbbbww', '..Bbbbww', '..Bbbbw.', '.Bbbbbw.', '.Bbbbb..', '.Bbbbb..', 'Bbbbbb..', 'Bbbbbb..', 'bbb.bb..', 'bb..bb..', 'bww.bww.']
CATINK = dict(b=('it_hair', 3.4), B=('it_hair', 4.8), w=('it_limestone', 7.4), e=('it_paint_yellow', 6.4), d=('it_hair', .6), n=('it_flesh', 4.6))
# ---- the tale by pose. Frame 0: the stone sticks out, his hand is on it.
FULL = 5
OUT = {0: 5, 3: 4, 4: 3, 5: 2, 6: 0, 11: 2, 12: 3, 13: 4, 14: 5, 19: 4, 20: 3, 21: 2, 22: 0, 25: 2, 26: 3, 27: 4, 28: 5}          # columns his stone sticks out; the cat's one has the rest of the FULL
# the man: arm, eye, mood, how far he leans back
M_AT = {0: ('push', 'down', 'flat', 0), 3: ('push', 'on', 'flat', 0), 7: ('push', 'on', 'glad', 0), 8: ('hip', 'on', 'glad', 1), 9: ('hip', 'shut', 'glad', 1), 15: ('hip', 'down', 'oh', 1), 17: ('push', 'down', 'flat', 1), 18: ('push', 'down', 'flat', 0),
        19: ('push', 'on', 'flat', 0), 23: ('push', 'shut', 'glad', 0), 26: ('push', 'down', 'oh', 0), 30: ('push', 'down', 'flat', 0)}
# the cat: head, and how far it is up: 0 sitting, 1 rising, 2 on its hind legs, forepaws on the eaves, its cheek on the stone
C_AT = {0: ('shut', 0), 3: ('look', 0), 4: ('up', 0), 9: ('up', 1), 10: ('shut', 2), 16: ('look', 1), 17: ('look', 0), 20: ('up', 0), 23: ('up', 1), 24: ('shut', 2), 30: ('look', 1), 31: ('shut', 0)}


def cat(T, art, p, tip):
    """It sits on the wall by the eaves. To rub its cheek it gets up on its hind legs; its head stays at the stone's end all the way in, the feet follow by half."""
    kind, up = at_pose(C_AT, p)
    f = PLAN[art]['wall']
    home = 2 if art else 6                                                    # its left column when it sits
    if up == 2:
        x = tip - 8
        feet = min(home + (x - home) // 2, x - 2)
        n = len(STAND)
        for j, row in enumerate(STAND):
            T.sprite([row], int(round(x - 2 + (feet - x + 2) * j / (n - 1))), f - n + 1 + j, CATINK)
        T.sprite(CATHEAD[kind], x, f - n, CATINK)
        for i in range(x + 6, max(x + 9, 15 if art else 17)):                                     # the forelegs, to the eaves
            for j in (0, 1):
                T.dot(i, f - n + 4 + j, *(('it_hair', 3.4) if i < max(x + 7, 13 if art else 15) else ('it_limestone', 7.4)))
    else:
        rows = SIT[:3] + SIT[1:3] * up + SIT[3:]
        T.sprite(rows, home, f, CATINK)
        T.sprite(CATHEAD[kind], home, f - len(rows), CATINK)
        feet = home
    sway = at_pose({0: 0, 9: 1, 12: 0, 14: 1, 17: 0, 23: 1, 26: 0, 28: 1, 31: 0}, p)
    for i, (dx, dy) in enumerate([(1, 1), (1, 2), (1 + sway, 3), (2 + sway, 4), (3 + sway, 4), (4 + sway, 3)]):       # the tail hangs down the wall and curls
        T.dot(home + dx, f + dy, 'it_hair', 3.4)


def man(T, art, p, stone, col, part):
    P = PLAN[art]
    x, y = P['man']
    q = 0 if art else -1.6                                                    # on the face he is a little shorter in the body
    arm, eye, mood, back = at_pose(M_AT, p)
    f = P['tread']
    x += back
    shirt, bare = ('it_orange', 5.0), ('it_skin', 5.8)
    tip, row = stone
    fx = np.floor(col(f))
    if part == 'back':                                                        # the far leg, the far arm on the rail
        T.put(thick((x + 5.4, y + 20.5 + q), (x + 3.0 - back, (y + 20.5 + q + f) / 2), 1.9 if art else 1.5, 1.6 if art else 1.2) | thick((x + 3.0 - back, (y + 20.5 + q + f) / 2), (fx + 3.0, f - 2), 1.5, 1.2), 'it_denim', 2.2)
        T.put(box(fx + 0, f - 1, fx + 3, f - 1), 'it_bark', 2.0)
        limb(T, (x + 2.6, y + 12.6), (x + 1.4, y + 17), (np.floor(col(y + 20.0)) + 1.0, y + 20.0), ('it_orange', 4.0), ('it_skin', 4.8), 1.4)
        return
    hip = (x + 5.8, y + 20.5 + q)
    knee = (x + (4.6 if art else 4.8) - back * .6, (hip[1] + f) / 2 - .4)
    w = 1 if art else .8
    leg = thick(hip, knee, 2.2 * w, 1.8 * w) | thick(knee, (fx + 4.4, f - 2), 1.7 * w, 1.3 * w)
    T.put(leg, 'it_denim', 3.6)
    T.lift(leg & ~shifted(leg, 1, 0), 1.0)
    T.put(box(fx + 1, f - 1, fx + 5, f - 1), 'it_bark', 3.4)
    on = poly([(x + 1.6, y + 13), (x + 3, y + 10.6), (x + 8, y + 10.6), (x + 9.6, y + 13), (x + 9, y + 20.6 + q), (x + 3.4, y + 20.6 + q)])
    T.put(on, shirt[0], whole(shirt[1] + .7 * (on & ~shifted(on, 1, 0)) - 1.0 * (on & ~shifted(on, -1, 0)), 2))
    T.put(on & (YY == y + (20 if art else 18)), 'it_bark', 2.4)
    head(T, x, y, eye, mood)
    sh = (x + 5.0, y + 13)
    if arm == 'push':
        hand = (tip + 3.4, row + 1.4)
        d = sh[0] - hand[0]
        limb(T, sh, ((sh[0] + hand[0]) / 2 + .8, (sh[1] + hand[1]) / 2 + max(.6, 5.0 - .45 * d)), hand, shirt, bare, 1.6)
        T.put(box(tip + 2, row, tip + 3, row + 2), 'it_skin', whole(np.where(YY == row, 6.4, 5.8), 2))          # his flat hand on the end of the stone
        if at_pose(OUT, p):
            T.put(box(tip + 1, row + 1, tip + 1, row + 2), 'it_skin', 2.4)
    else:
        limb(T, sh, (x + 9.4, y + 16.4), (x + 5.4, y + 19), shirt, bare, 1.6)


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    T = Tones()
    out = at_pose(OUT, p)
    lane(T, art)
    h = P['near']
    wall(T, h)
    s = int(h[0] - 23.5)
    door(T, 17 + s, 23 + s, h[3] + (4 if art else 2), h[4])
    T.put(box(14 + s, h[4] + 1, 26 + s, h[4] + 1), 'it_trullowhite', 6.0)               # two steps
    T.put(box(14 + s, h[4] + 2, 26 + s, h[4] + 2), 'it_trullowhite', 2.6)
    T.put(box(12 + s, h[4] + 3, 28 + s, h[4] + 3), 'it_trullowhite', 5.4)
    T.put(box(12 + s, h[4] + 4, 28 + s, h[4] + 4), 'it_trullowhite', 2.2)
    cone(T, h, 21, ring=P['ring'], slide=out - FULL)
    finial(T, h, 'ball' if art else 'low')
    a, b, y = loose(T, art, out, FULL - out)
    pot(T, 'big', 8 + s, h[4] + 3)
    pot(T, 'mid', 26 + s, h[4] + 3)
    cat(T, art, p, a)
    col = ladder(T, art)
    man(T, art, p, (b, y), col, 'back')
    man(T, art, p, (b, y), col, 'front')
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the lane of stone cones')


if __name__ == '__main__':
    skies = {'morning': [(y, pk.shade('it_clearmorning', s)) for y, s in SKY[False] if y < 26]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
