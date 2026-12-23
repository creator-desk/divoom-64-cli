"""oberbaum-bridge: the Oberbaum Bridge over the Spree in Berlin on a February evening after rain, a small train between its brick towers, cyclists in the lit arcade, a swan on the river; Germany, on a 64x64 LED panel.

The picture. We look across the river from the upstream quay on the north bank, south-west into the afterglow. The bridge comes toward us at a slant: the near tower large at the right, the far one a little more than half its size at the left,
the arcade between them in one spacing, its openings and the train growing toward us column by column. One low broad arch joins the towers, with rose water beyond it. Under a deep blue sky with the first star, rose and apricot lie behind the
railway. The river takes the lamps as long level dashes, gold and rose, and teal and gold where the train goes by.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat: 32 poses). The train comes from behind the near tower, crosses, and goes behind the far one; its light goes along the water with it. Three cyclists ride the other way
behind the pillars, each with a small steady lamp. Somebody walks a dog under the lamps. A swan crosses close to us; its wake puts the dashes out, and they join again behind it.

How the loop closes. The train leaves the panel at the left before the next one, drawn the same, comes in at the right. The cyclists come out from behind the far tower and leave at the right edge; each comes out again, a loop later, from
behind the same tower. The walker goes about one opening along, stops, turns round and walks back. The swan that comes in at the left near the end is the next one, drawn the same, 80 columns behind the first; the wake of the first is still dying
away before it. The ripples lie still, and what little moves in them slides whole periods.

The face. Clock and date stand on plain sky, de_dusk 1.8 to 4.7. The towers stand in the side columns; the train, the cyclists and the river are whole below row 28.

The place, from written sources, and photographs looked at for facts of shape only: about 150 m long, seven low arches with the widest, 22 m, in the middle, two brick towers 34 m high beside it, each with a jutting gallery, a slimmer round
shaft, a notched parapet and a steep cone of brick; the railway on the upstream side over a vaulted arcade. This view keeps to the side away from the riverside wall and looks away from it. Different from the place: the arcade runs on between the
towers, where the real bridge has an open steel arch; the towers stand 35 m apart in the art and 46 m on the face, not about 28; their finials are plain points; no lettering and no mast on the skyline.

Scale. One pinhole camera for each version, 4 m over the water: 1.9 pixels a metre at the near tower and 1.15 at the far one in the art, 1.68 and 1.05 on the face. The bridge is drawn at about seven tenths of its height (towers 24 m, not 34),
the train true to its own size in that camera: two coaches of 12.5 m, 3.4 m showing over the parapet. People and bicycles are about one and a half times their true size and the swan nearly twice, so that they read.

From the series' opener (rhine_castle.py): the de_* ramps, the light text pair, beat, vn, pvn, ease, whole, colours, Tones, box, shifted. Its own: `View` (a slanting front, column by column), `tower`, `wall`, `openings`, `train`,
`in_arcade` (figures behind pillars), `pieces` and `water` (still level dashes that light comes to), `wake`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'oberbaum-bridge'
FRAMES, SPEED = 48, 200
META = {"title": "Oberbaum Bridge", "category": "creative",
        "description": "Dusk on the Spree in Berlin: a small train crosses between the brick towers of the Oberbaum Bridge, cyclists thread the lit arcade beneath it, and a swan draws its wake through the gold on the river. "
                       "#berlin #oberbaumbruecke #pixelart"}
# the series' light text pair, for dusk and the blue hour
TEXT = ('#FFF6EA', '#FFD482')

pk.register_ramps({                     # copied from rhine_castle.py, the series' opener
    'de_dusk': pk.make_ramp(['#151B40', '#26315F', '#454B7E', '#79648E', '#CB7F82', '#FAB98E']),
    'de_canal': pk.make_ramp(['#070C20', '#101B38', '#1E3252', '#3A5470', '#7A8C98', '#D2CDB8']),
    'de_foam': pk.make_ramp(['#3C546A', '#6C8898', '#A0B6BA', '#CEDAD4', '#EEECDE', '#FFFAEC']),
    'de_slate': pk.make_ramp(['#141A2E', '#2A3248', '#485268', '#727E90', '#A6AEB2', '#DEDCCC']),
    'de_sandstone': pk.make_ramp(['#2A2840', '#524E62', '#807472', '#AE9678', '#DABD90', '#FBE6BE']),
    'de_brick': pk.make_ramp(['#22142A', '#4A2236', '#7C363A', '#AA5442', '#D68A62', '#F6C89C']),
    'de_plaster': pk.make_ramp(['#42547E', '#7288B0', '#A2B4CE', '#D2D0CC', '#F6E3BC', '#FFF5DE']),
    'de_twig': pk.make_ramp(['#2A2440', '#4A3A54', '#6E5464', '#967470', '#C29E86', '#EACCAA']),
    'de_iron': pk.make_ramp(['#0C1020', '#1E2434', '#363E4E', '#5A626C', '#8E9090', '#D0C8B4']),
    'de_steel': pk.make_ramp(['#182234', '#364458', '#5E6E80', '#8E9CA6', '#C0C6C4', '#F0ECDC']),
    'de_lamp': pk.make_ramp(['#3A2234', '#7E4434', '#C87C34', '#F8B44A', '#FFDC8C', '#FFF7DC']),
    'de_paint_yellow': pk.make_ramp(['#4E3038', '#966430', '#DA9C2C', '#FCCB46', '#FFE78C', '#FFF9D4']),
    'de_heron': pk.make_ramp(['#141A2C', '#303C54', '#56687E', '#8496A6', '#BEC8CA', '#F8F2E4']),
    'de_cat': pk.make_ramp(['#1C1820', '#40363A', '#6C5A52', '#98826E', '#C6B094', '#F2E4CA']),
    'de_skin': pk.make_ramp(['#30162A', '#66342E', '#A05C3C', '#D69262', '#F6C29A', '#FFE8D2']),
    'de_hair': pk.make_ramp(['#120E16', '#2C1E22', '#563628', '#885A38', '#C0905C', '#ECD8B0']),
    'de_denim': pk.make_ramp(['#141C34', '#263654', '#42587C', '#6C84A0', '#A2B4C0', '#DEE4DE']),
    'de_cloth_red': pk.make_ramp(['#34122E', '#701A32', '#AC2A32', '#DA4E3E', '#F6906E', '#FFD8BE']),
    'de_cloth_yellow': pk.make_ramp(['#4C303A', '#926232', '#D49A30', '#F8C84C', '#FFE692', '#FFF8D6']),
    'de_cloth_green': pk.make_ramp(['#10262A', '#1C4A3A', '#306E44', '#5C9A54', '#A0C680', '#E4F0C8']),
    'de_cloth_teal': pk.make_ramp(['#0E2A48', '#125870', '#1C8C92', '#4EC0B4', '#A2E2CE', '#EAF8EA']),
    'de_cloth_navy': pk.make_ramp(['#0E1430', '#1C284E', '#344672', '#6076A0', '#9EB2CA', '#E4EAEC']),
    'de_cloth_plum': pk.make_ramp(['#22143E', '#482A66', '#76468C', '#A67CB6', '#D6B6D8', '#F6ECF0']),
    'de_timber': pk.make_ramp(['#1A1420', '#38282E', '#5E4238', '#8C664A', '#BE946A', '#EECC9C']),
})
FINE = ('de_dusk', 'de_canal', 'de_foam')                 # quarter steps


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


def pvn(x, y, period, seed=0):
    """Smooth value noise that repeats every `period` cells in x, so that what drifts by whole periods closes its loop."""
    x0, y0 = np.floor(x), np.floor(y)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0 % period, y0, seed), _hash((x0 + 1) % period, y0, seed)
    c, d = _hash(x0 % period, y0 + 1, seed), _hash((x0 + 1) % period, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


# ---- the bridge in metres, through one pinhole camera for each version

# f: pixels; h: the horizon's row; e: the eye over the water, m; near, far: (column, pixels a metre) of the two towers' middles; sky: (row, step) on de_dusk
PLAN = {
    True: dict(f=64.0, h=38.4, e=4.0, near=(50.5, 1.9), far=(12.5, 1.15), sky=[(0, 1.6), (8, 3.0), (14, 4.8), (20, 6.8), (26, 9.0), (32, 10.0)]),
    False: dict(f=64.0, h=43.6, e=4.0, near=(57.5, 1.68), far=(6.0, 1.05), sky=[(0, 1.8), (12, 2.9), (25, 4.7), (29, 6.6), (34, 8.9), (39, 10.0)]),
}
ROAD, SPRING, PARAPET = 4.4, 8.6, 9.8      # heights over the water, m: the arcade's floor, the crown of its openings, the top of the wall the railway runs behind
PITCH = 5.3                               # from one opening of the arcade to the next, m


class View:
    """What each column of the panel sees of the bridge: how far along it (u, metres from the near tower toward the far one) and at what scale (s, pixels a metre)."""

    def __init__(self, art):
        P = PLAN[art]
        self.P, self.f, self.h, self.e = P, P['f'], P['h'], P['e']
        (xn, sn), (xf, sf) = P['near'], P['far']
        self.a = np.array([(xn - 32) / sn, self.f / sn])
        b = np.array([(xf - 32) / sf, self.f / sf])
        self.long = float(np.hypot(*(b - self.a)))
        self.d = (b - self.a) / self.long
        q = (np.arange(N) + 0.5 - 32) / self.f
        self.u = (self.a[0] - q * self.a[1]) / (q * self.d[1] - self.d[0])
        self.s = self.f / (self.a[1] + self.u * self.d[1])
        self.foot = np.round(self.h + self.e * self.s).astype(int)          # the first row of water in each column

    def col(self, u):
        g = self.a + self.d * u
        return 32 + self.f * g[0] / g[1]

    def scale(self, u):
        return self.f / (self.a[1] + self.d[1] * u)

    def row(self, u, high):
        return self.h + (self.e - high) * self.scale(u)

    def rows(self, high):
        """The row position of a height in every column."""
        return self.h + (self.e - high) * self.s


VIEW = {k: View(k) for k in PLAN}


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def openings(V):
    """The arcade: [(first column, last column, top row, floor row, scale)], whole openings at one spacing in metres."""
    out = []
    for i in range(-6, 16):
        c = (i + 0.5) * PITCH + 0.6
        a, b = V.col(c + PITCH / 2), V.col(c - PITCH / 2)       # its left and right piers' middles
        s = V.scale(c)
        if b < -8 or a > N + 8 or s < 0.3:
            continue
        x0, x1 = int(round(a + 0.5)), int(round(b - 0.5)) - 1
        if s > 1.5:
            x0, x1 = x0 + 0, x1 - 1
        out.append((x0, x1, int(round(V.row(c, SPRING))), int(round(V.row(c, ROAD))) - 1, s))
    return out


TOWERS = ((0.0, 0), (1.0, 1))
# a tower's outline: (height, half width), metres; the gallery juts out under the slimmer round shaft
LINE = [(0, 3.1), (1.2, 3.1), (1.21, 2.75), (10.6, 2.6), (11.6, 3.3), (13.7, 3.3), (13.71, 2.25), (17.6, 2.2), (17.61, 2.6), (18.7, 2.6), (18.71, 1.75), (24.2, 0.1)]


def tower(T, V, u, tone):
    """A brick tower: a stone foot in the river, a shaft, a gallery jutting out on corbels, a slimmer round shaft, a parapet and a steep cone of brick. Laid as whole columns about its own middle."""
    s = V.scale(u)
    mid = int(round(V.col(u)))                                   # the boundary column: as many columns to its left as to its right, and one more
    top, foot = V.row(u, 24.2), int(round(V.row(u, 0)))
    for y in range(max(0, int(round(top))), foot):
        high = V.e - (y + 0.5 - V.h) / s
        half = float(np.interp(high, [q[0] for q in LINE], [q[1] for q in LINE])) * s
        w = max(0, int(round(half - 0.5)))
        for x in range(mid - w, mid + w + 1):
            t = (x - mid) / max(w, 0.6)
            shade = 1.5 * (t < -0.55) + 0.5 * (-0.55 <= t < -0.1) - 0.9 * (t > 0.45) - 0.5 * (t > 0.85)     # the afterglow on its left
            warm = 1.5 * np.exp(-((high - PARAPET - 1.0) / 2.6) ** 2)                                     # lamps along the railway from below
            if high < 1.2:
                T.dot(x, y, 'de_slate', 2.6 + 0.6 * shade)
                continue
            step = tone + shade + warm * (high > PARAPET)
            if high > 18.7:
                step += 0.3
            T.dot(x, y, 'de_brick', whole(step, 2))
    return mid, s, foot


def tower_marks(T, V, u, tone):
    """Its bands, corbels, blind arches and one lit slit of the stair, each on whole rows."""
    s, mid = V.scale(u), int(round(V.col(u)))

    def r(high):
        return int(round(V.row(u, high)))

    def w(high):
        return max(0, int(round(float(np.interp(high, [q[0] for q in LINE], [q[1] for q in LINE])) * s - 0.5)))
    big = s > 1.4
    for x in range(mid - w(12.8), mid + w(12.8) + 1):                 # the gallery: a lit upper edge, a shadow under it, small dark openings close together
        T.dot(x, r(13.5), 'de_brick', 6.2 - 1.6 * (x > mid + 1))
        T.dot(x, r(11.5) + (1 if big else 0), 'de_brick', 1.2 + 0.8 * (x < mid))
        if big and (x - mid) % 2 == 0:
            T.dot(x, r(12.5), 'de_brick', 1.4)
    k = w(18.2)
    for x in range(mid - k, mid + k + 1):                         # the parapet round the cone's foot, notched
        T.dot(x, r(17.7), 'de_brick', 1.8)
        if (x - mid - k) % 2 == 0 and big:
            T.dot(x, r(18.7) - 1, 'de_brick', 5.4 - 1.6 * (x > mid))
    y = r(16.2)
    T.dot(mid - 1, y, 'de_lamp', 6.0)                             # the stair's slit window, left of the middle
    if big:
        T.dot(mid - 1, y + 1, 'de_lamp', 5.0)
        for i, x in enumerate(range(mid - 2, mid + 3, 2)):         # tall blind arches in the lower shaft
            for q in range(r(9.0), r(9.0) + 5):
                T.dot(x, q, 'de_brick', 2.0 + 0.5 * (i == 0))


def wall(T, V):
    """The bridge itself: low broad arches over the water, the road's edge, the arcade and the parapet the railway runs behind."""
    s, foot = V.s, V.foot
    top = np.round(V.rows(PARAPET)).astype(int)
    road = np.round(V.rows(ROAD)).astype(int)
    for x in range(N):
        if V.u[x] < -60 or V.u[x] > 75:
            continue
        for y in range(top[x], foot[x]):
            high = V.e - (y + 0.5 - V.h) / s[x]
            grain = 0.7 * (float(vn(np.array(V.u[x] / 1.1), np.array(high / 0.6), 1.0, 5)) - 0.5)
            T.dot(x, y, 'de_brick', whole(3.0 + grain + 0.7 * (high > SPRING), 2))
        T.dot(x, top[x], 'de_brick', 6.0)
        T.dot(x, top[x] + 1, 'de_brick', 4.0)
        if 0 <= road[x] < N:
            T.dot(x, road[x], 'de_sandstone', 4.2)
        arch = arch_over(V, x)
        if arch is not None:
            a = int(round(V.h + (V.e - arch) * s[x]))
            for y in range(a, foot[x]):
                T.dot(x, y, 'de_brick', 0.6)                       # the vault from below
            T.dot(x, a - 1, 'de_brick', 4.6)                       # the ring of the arch


def arch_over(V, x):
    """The underside of the arch in column x, in metres over the water, or None in a pier: one broad span between the towers, others beyond them."""
    u = V.u[x]
    for a, b in ((3.0, V.long - 3.0), (V.long + 3.0, V.long + 20), (V.long + 23, V.long + 38), (-20, -3.0)):
        if a < u < b:
            t = (2 * u - a - b) / (b - a)
            return 0.5 + 2.9 * np.sqrt(max(0.0, 1 - t * t))
    return None


def through(T, V):
    """The river beyond, seen under the arches: rose light on the water as far as the shadow of the vault lets it."""
    for x in range(N):
        arch = arch_over(V, x)
        if arch is None:
            continue
        a = int(round(V.h + (V.e - arch) * V.s[x]))
        for y in range(a + 1, V.foot[x]):
            T.dot(x, y, 'de_dusk', 5.0 + 0.7 * (y - a) + 0.8 * (vn(x / 5.0, y * 1.0, 1.0, 8) > 0.5))


def arcade(T, V):
    """The openings of the arcade, the lamplit vault within."""
    on = np.zeros((N, N), bool)
    for x0, x1, y0, y1, s in openings(V):
        w = x1 - x0 + 1
        for y in range(y0, y1 + 1):
            cut = 0
            if y == y0:
                cut = 1 if w < 6 else 2
            elif y == y0 + 1 and w >= 6:
                cut = 1
            for x in range(x0 + cut, x1 + 1 - cut):
                if 0 <= x < N and 0 <= y < N:
                    t = (y - y0) / max(1, y1 - y0)
                    T.dot(x, y, 'de_lamp', whole(5.6 - 1.5 * t - 0.6 * (x == x1 - cut), 2))
                    on[y, x] = True
    return on


# ---- what moves

COACH = 12.5                              # metres, 3.4 m from the parapet's top to the roof
TRAIN = 2 * COACH
RUN = 2.8                                 # metres a pose
SEATS = [(2.4, 7.6, 3.6, 'de_cloth_red'), (6.7, 5.0, 2.0, 'de_cloth_plum'), (9.8, 8.4, 6.0, 'de_cloth_green'), (15.2, 3.4, 1.0, 'de_cloth_yellow'), (19.2, 7.0, 3.0, 'de_cloth_red'), (22.5, 4.4, 9.0, 'de_cloth_navy')]    # who sits where: metres from the front, skin, hair, coat
PANES = [(1.2, 4.0), (5.9, 7.7), (9.0, 11.3)]
DOORS = [(4.5, 5.4), (8.0, 8.7)]


def head_at(V, p):
    """Where the front of the train is at pose p, metres from the near tower toward the far one: it sets out just beyond the panel's right edge, and by its last pose the last coach is out at the left."""
    start = V.u[N - 1] - 0.6
    out = int(round((V.long / 2 + TRAIN / 2 + 1.0 - start) / RUN))         # so that at pose 0 it stands between the towers
    assert start + RUN * BEATS - TRAIN >= V.u[0]
    return start + RUN * ((p + out) % BEATS)


def train(T, V, p):
    """Two coaches of an invented light railway, teal and cream, drawn column by column along the line; the lamps are on and people sit in them."""
    front = head_at(V, p)
    for x in range(N):
        m = front - V.u[x]
        if not 0 <= m <= TRAIN:
            continue
        top, low = int(round(V.rows(13.2)[x])), int(round(V.rows(PARAPET)[x]))
        n = low - top
        q = m % COACH
        end = 1.0 < m and x + 1 < N and (m - COACH) * (front - V.u[x + 1] - COACH) <= 0      # the one column between the coaches
        k = 3 if n >= 6 else 2 if n >= 4 else 1
        rows = ['R'] + ['W'] * k + ['B'] * n
        pane, door = any(a <= q <= b for a, b in PANES), any(a <= q <= b for a, b in DOORS)
        tip = (V.u[x] > front - 0.75) or (m > TRAIN - 0.75)
        for j in range(int(tip), n):
            c = rows[j]
            y = top + j
            if c == 'R':
                T.dot(x, y, 'de_plaster', 5.4 if end else 7.6)
            elif end:
                T.dot(x, y, 'de_cloth_teal', 2.4)
            elif c == 'W':
                T.dot(x, y, *(('de_lamp', 7.0) if pane else ('de_lamp', 6.0) if door and j > 1 else ('de_plaster', 6.8)))
            else:
                T.dot(x, y, 'de_cloth_teal', 2.6 if door else 3.6 if j > k + 1 else 4.4)
        if V.u[x] > front - 0.75:
            T.dot(x, low - max(1, n - k - 1), 'de_lamp', 8.6)       # its lamp
    for m, skin, hair, coat in SEATS:
        u = front - m
        x = int(np.floor(V.col(u)))
        if not 0 <= x < N:
            continue
        top, low = int(round(V.rows(13.2)[x])), int(round(V.rows(PARAPET)[x]))
        n = low - top
        k = 3 if n >= 6 else 2 if n >= 4 else 1
        if k == 3:
            T.dot(x, top + 1, 'de_hair', hair)
            T.dot(x + 1, top + 1, 'de_hair', hair)
            T.dot(x, top + 2, 'de_skin', skin)
            T.dot(x + 1, top + 2, 'de_hair', hair)                  # in profile, looking ahead
            T.dot(x, top + 3, coat, 4.6)
            T.dot(x + 1, top + 3, coat, 4.6)
        elif k == 2:
            T.dot(x, top + 1, 'de_hair', hair)
            T.dot(x, top + 2, 'de_skin', skin)


RIDER = [['...HH..',
          '...hs..',
          '..CCaaL',
          'vwCpvwv',
          'wuwpwuw',
          'vwv.vwv'],
         ['...HH..',
          '...hs..',
          '..CCaaL',
          'vwCpvwv',
          'wuwbpuw',
          'vwv.vwv']]
MID = ['...Hs..',
       '..CCaaL']                           # its first two rows where the opening is a row lower
SMALL = [['.Hs..',
          'CCa.L',
          'wpbww',
          'w...w'],
         ['.Hs..',
          'CCa.L',
          'wbpww',
          'w...w']]
RIDERS = [(3.0, ('de_cloth_navy', 6.0), 1.0, 5.6, ('de_cloth_teal', 4.0)), (18.5, ('de_plaster', 5.0), 3.0, 8.0, ('de_cloth_plum', 3.4)), (43.0, ('de_cloth_teal', 5.0), 0.8, 3.0, ('de_cloth_red', 3.6))]
LAP, PACE = 60.8, 1.9                      # the riders' ring and what they ride in a pose, m


def in_arcade(T, V, on, u, big, mid, small):
    """Draw a sprite with its middle at u behind the pillars: in each opening at that opening's own size and on its own floor."""
    x = V.col(u)
    for x0, x1, y0, y1, s in openings(V):
        high = y1 - y0 + 1
        rows, ink = big if high >= 7 else mid if high == 6 else small     # a head clear of the arch's crown
        if x + 4 < x0 or x - 4 > x1:
            continue
        q = Tones()
        q.sprite(rows, int(round(x - len(rows[0]) / 2.0)), y1, ink)
        keep = on & (XX >= x0) & (XX <= x1) & (q.step >= 0)
        for i, name in enumerate(q.names):
            T.put(keep & (q.name == i), name, q.step)


def riders(T, V, on, p):
    """Three cyclists the other way, toward us, each with a small steady lamp."""
    for i, (u0, hat, hair, skin, coat) in enumerate(RIDERS):
        u = V.long - (u0 + V.long - 46.0 + PACE * p) % LAP     # out from behind the far tower, off the panel at the right
        ink = dict(H=hat, h=('de_hair', hair), s=('de_skin', skin), C=coat, a=(coat[0], coat[1] + 1), p=('de_denim', 3.4), b=('de_iron', 2.0), w=('de_iron', 1.4), v=('de_timber', 3.4), u=('de_lamp', 3.6), L=('de_lamp', 8.0))
        k = (p + i) % 2
        in_arcade(T, V, on, u, (RIDER[k], ink), (MID + RIDER[k][3:], ink), (SMALL[k], ink))


STROLL = [['....HH..',
           '....sh..',
           '....CCC.',
           'e..lCCC.',
           'ddddtpp.',
           'd..d.p.p'],
          ['....HH..',
           '....sh..',
           '....CCC.',
           'e..lCCC.',
           'ddddtpp.',
           '.dd..pp.']]
STROLL_AT = (10.5, 5.0)                  # metres from the near tower, and how far they stroll


def stroller(T, V, on, p):
    """Somebody walks a dog under the lamps: along the arcade toward the far tower, a stop to look, round, and back."""
    out = float(np.interp(p, [0, 1, 14, 17, 30, 32], [0, 0, 1, 1, 0, 0]))
    back = 15 <= p <= 30
    rows = STROLL[int(np.floor(out * 7)) % 2]
    if back:
        rows = [q[::-1] for q in rows]
    ink = dict(H=('de_cloth_red', 5.0), h=('de_hair', 1.0), s=('de_skin', 4.4), C=('de_cloth_green', 4.0), l=('de_cloth_navy', 1.6), p=('de_denim', 2.0), d=('de_timber', 2.0), e=('de_timber', 2.0), t=('de_timber', 1.4))
    in_arcade(T, V, on, STROLL_AT[0] + STROLL_AT[1] * out, (rows, ink), (rows[1:], ink), (rows[1:], ink))


SWAN = ['..........ww...',
        '..........wko..',
        '..........gw...',
        '...........w...',
        '..........gw...',
        '..www.....w....',
        'gwwwwwww.gw....',
        '.gwwwwwwwww....',
        '..ggwwwwwww....',
        '...bggggwb.....']
SINK = dict(w=('de_heron', 9.4), g=('de_heron', 7.2), b=('de_heron', 5.0), k=('de_heron', 0.6), o=('de_paint_yellow', 4.0))
RING = 80                                 # columns from one swan to the next
SWAN_AT = {True: (8, 60), False: (17, 61)}


def swan_x(art, p):
    return (SWAN_AT[art][0] + 15 + int(np.floor(2.5 * p + 0.25))) % RING - 15


def wake(art, p):
    """The swan's wake: (how much each pixel is stirred 0..1, how pale the two crests are). The one before leaves its own dying away while the next swims in."""
    stir, pale = np.zeros((N, N)), np.zeros((N, N))
    foot = SWAN_AT[art][1]
    for lap in (0, 1):
        x = swan_x(art, p) + RING * lap
        lag = x + 9 - (XX + 0.5)
        age = np.clip(1 - lap * 1.0 - lag / 62.0, 0, 1) if lap == 0 else np.clip(1 - lag / 62.0, 0, 1)
        for k, up in ((0.17, -1), (0.12, 1)):
            line = foot + up * k * lag
            d = np.abs(YY - np.round(line))
            pale = np.maximum(pale, (lag > 4) * (d < 0.6) * age * (vn(XX - x + 200, YY, 3.0, 12) > 0.34))
        inside = (lag > 2) & (YY > foot - 0.17 * lag) & (YY < foot + 0.12 * lag)
        stir = np.maximum(stir, inside * age ** 0.7)
    return stir, pale


def pieces():
    """The ripples that lie still: every row of the river is cut into level pieces of unlike length. For each pixel (first column, last column, three numbers in 0..1 that belong to its piece)."""
    out = np.zeros((5, N, N))
    for j in range(N):
        a, i = -int(9 * _hash(j, 0, 5)), 0
        while a < N:
            b = a + 4 + int(11 * _hash(j, i, 6))
            for q, v in enumerate((max(a, 0), min(b, N) - 1, _hash(j, i, 7), _hash(j, i, 8), _hash(j, i, 9))):
                out[q, j, max(a, 0):b] = v
            a, i = b, i + 1
    return out


def runs(on, least=3):
    """The mask without its level runs shorter than `least` pixels: no specks on the water."""
    out = np.zeros_like(on)
    for j in range(N):
        i = 0
        while i < N:
            k = i
            while k < N and on[j, k]:
                k += 1
            if k - i >= least:
                out[j, i:k] = True
            i = max(k, i + 1)
    return out


def thin(on, light):
    """Take away what would make the light on the water more than two rows thick, then the specks."""
    on, light = on.copy(), light | on
    for j in range(2, N):
        full = light[j] & light[j - 1] & light[j - 2]
        on[j] &= ~full
        light[j] &= ~full
    return runs(on)


def water(art, p, caps, quiet):
    """Calm water that holds the sky: rose under the bridge, deep blue toward us. The towers stand upside down in it, pressed to half their height; the lamps of the arcade and the lit train lie on it as long level dashes,
    each of them one still ripple that the light comes to and leaves. The swan's wake puts them out, and they join again behind it."""
    V = VIEW[art]
    foot, s = V.foot[None, :], V.s[None, :]
    deep = YY + 0.5 - foot
    x0, x1, r1, r2, r3 = RIPPLE
    mid = ((x0 + x1) // 2).astype(int)
    far = deep / s                                              # rows under the bridge's edge, as metres
    m = pvn((XX + p + YY * 3) / 8.0, YY * 1.0, 4, 17) - 0.5
    stir, pale = wake(art, p)
    calm = 1 - stir
    out = colours('de_dusk', whole(np.interp(deep, [0, 3, 8, 14, 21], [5.0, 5.4, 4.4, 3.0, 2.0]) + 0.5 * (r3 - 0.5) + 0.5 * m, 4))
    under = far < 4.2                                            # the brick of the bridge itself, dark
    tone = whole(1.6 + 1.0 * r3, 2)
    out[under] = (out * 0.45 + colours('de_brick', tone) * 0.55)[under]
    # the towers
    up = deep / 0.5
    yb = np.clip(np.floor(foot - 1 - np.maximum(up, 0)), 0, N - 1).astype(int)
    xs = np.clip(XX.astype(int) + np.round((_hash(0, YY, 31) - 0.5) * np.clip(deep / 5.0, 0, 3)).astype(int), 0, N - 1)
    hit = caps.step[yb, xs] >= 0
    hit &= ~((_hash(1, YY, 33) > 0.62) & (deep > 6) & (r3 > 0.5))          # and are broken by ripples further out
    out[hit] = (out * 0.35 + colours('de_brick', whole(np.clip(caps.step[yb, xs] * 0.62, 0.6, 2.6), 2)) * 0.65)[hit]
    # the lamps of the arcade
    chance = np.interp(far, [0.6, 1.6, 4.4, 6.5, 10.0], [0.0, 0.46, 0.58, 0.28, 0.0])
    gold = (r1 < chance * (0.35 + 1.15 * _hash(3, YY, GOLD))) & ~hit & ~quiet
    gold = thin(gold, gold)
    k = np.round(np.interp(far, [1.0, 5.0, 10.0], [0.85, 0.80, 0.5]) * calm * 6)[..., None] / 6
    out = np.where(gold[..., None], out * (1 - k) + colours('de_lamp', whole(4.0 + 1.4 * r2, 2)) * k, out)
    # the band of rose low in the sky, between the lamps
    rose = runs((r1 > 0.80) & (deep > 4) & ~hit & ~quiet)
    k = np.round(np.interp(deep, [4, 9, 20], [0.7, 0.6, 0.15]) * calm * 6)[..., None] / 6
    out = np.where(rose[..., None], out * (1 - k) + colours('de_dusk', np.array(8.0)) * k, out)
    # the train
    here = (head_at(V, p) - V.u[mid] > 0) & (head_at(V, p) - V.u[mid] < TRAIN)
    lit = (here & (r2 < np.interp(far, [4.4, 5.0, 8.0, 9.6], [0.0, 0.9, 0.7, 0.0]) * (0.3 + 0.8 * (1 - _hash(3, YY, GOLD)))) & ~hit & ~quiet)
    lit = thin(lit, gold)
    k = np.round(0.8 * calm * 6)[..., None] / 6
    out = np.where(lit[..., None], out * (1 - k) + np.where((r3 < 0.45)[..., None], colours('de_cloth_teal', np.array(5.0)), colours('de_lamp', np.array(6.0))) * k, out)
    k = np.round(pale * 0.6 * 8)[..., None] / 8
    return out * (1 - k) + colours('de_foam', np.array(5.0)) * k


RIPPLE = pieces()
GOLD = 6                                  # the seed of the rows that take more of the lamps' light than others
_STILL = {}


def still(art):
    if art not in _STILL:
        V = VIEW[art]
        back, front, caps = Tones(), Tones(), Tones()
        back.put(YY < N, 'de_dusk', whole(sky_steps(V.P['sky'], YY), 4))
        land = V.rows(PARAPET) - np.array([2, 4, 3, 5, 3, 2, 4])[np.floor(V.u / 7.0).astype(int) % 7]       # flat roofs on the far bank, hazed
        back.put((YY > land[None, :]) & (V.u[None, :] > V.long + 4), 'de_dusk', 5.0)
        wall(front, V)
        through(front, V)
        on = arcade(front, V)
        for u, tone in ((V.long, 3.0), (0.0, 3.0)):
            tower(caps, V, u, tone)
            tower_marks(caps, V, u, tone)
        on &= caps.step < 0
        _STILL[art] = (back, front, caps, on)
    return _STILL[art]


def scene(art, p=0):
    V = VIEW[art]
    back, front, caps, on = still(art)
    out = np.zeros((N, N, 3))
    back.lay(out)
    if art:                                                     # two thin clouds with the last light under them
        for y, a, b in ((15, 20, 33), (16, 17, 28), (19, 0, 7), (20, 2, 10), (20, 24, 38)):
            t = np.clip(np.minimum(np.arange(N) - a, b - np.arange(N)) / 2.0, 0, 1)
            out[y] = out[y] * (1 - 0.5 * t[:, None]) + colours('de_dusk', np.array(8.6)) * 0.5 * t[:, None]
        out[5, 26] = colours('de_lamp', np.array(9.0))
    else:
        out[9, 4] = colours('de_lamp', np.array(9.0))
    T = Tones()
    train(T, V, p)
    T.lay(out)
    T = front.copy()
    riders(T, V, on, p)
    stroller(T, V, on, p)
    T.lay(out)
    caps.lay(out)
    low = YY >= V.foot[None, :]
    x, foot = swan_x(art, p), SWAN_AT[art][1]
    T = Tones()
    bird = T.sprite(SWAN, x, foot, SINK)
    near = bird | shifted(bird, 1, 0) | shifted(bird, -1, 0) | shifted(bird, 2, 0) | shifted(bird, -2, 0) | shifted(bird, -3, 0) | shifted(bird, 0, -1)
    wet = water(art, p, caps, near)
    out[low] = wet[low]
    T.lay(out)
    return out


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('de_dusk', i / 10))) for t in TEXT for i in range(0, 51)) >= 4.55
    skies = {'dusk': [(y, pk.shade('de_dusk', s)) for y, s in PLAN[False]['sky'] if y < 28]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
