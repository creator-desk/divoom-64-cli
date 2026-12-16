"""big-sky-hay: long loaf-shaped haystacks throw violet shadows across a mown Montana valley below a blue mountain wall, for the Montana series on a 64x64 LED panel.

The picture. Late afternoon under a huge clear sky. Loaf-shaped stacks of loose hay, flat-sided with rounded, slightly sagging tops, stand about a hay field just cut for the second time; the near one is large, the others smaller with distance, all
gold toward the sun on the left and violet away from it, each with one long shadow to the right. The mown swaths, pale and deeper gold-green by turns, close together toward a strip of watered green, a line of willows and a long blue mountain wall
with a little old snow. A plain red tractor of no make, with an open seat and a driver in a cap, pulls a hay rake. Far off two big sprinklers stand in the green
and throw fine white arcs.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The tractor idles, sets off to the left, passes behind the near stack and on out of sight, and comes in again from the right to where it stood, on a lap of LAP
columns; its driver looks back at the rake twice. The arcs of water turn away and back once. A cloud's shadow slides over the field.

How it is built. The stacks are solids in metres, seen through one small camera (`Eye`), and every shadow is found by looking from the ground toward the sun past the same solids, so they all agree. The loose stalks and the settled layers of the
near stack are laid on by hand.

The face. The same valley lies seven rows lower. The clock stands on plain sky in the series' dark pair; nothing at x 10-54 above row 28 changes."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'big-sky-hay'
FRAMES, SPEED = 48, 200
META = {"title": "Second Cutting", "category": "nature",
        "description": "Big loaf-shaped haystacks throw long shadows over a mown Montana valley below blue mountains, as an old red tractor rakes past and sprinklers turn. "
                       "#montana #hay #pixelart"}
TEXT = ('#08244A', '#561804')             # the series' dark pair, for pale skies

# The series' ramps used here: shadow .. full light, 11 steps (0-10); the last ones are this design's own.
pk.register_ramps({
    # huge clear day: strong blue (0-2), azure (3-4), pale blue (5-6), pearl (7), apricot haze over the horizon (8-10)
    'mt_day': pk.make_ramp(['#2C7CDC', '#4C9EEC', '#7CC0F6', '#BEDCF4', '#FBDCC2', '#FFC890']),
    # fair-weather cloud: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'mt_cloud': pk.make_ramp(['#7494D8', '#A2B6EA', '#D0CEEE', '#F4DEDC', '#FFF0D6', '#FFFDF2']),
    # snow, spray and falling water: blue shade (0-2), ice blue (3-5), cool white (6-7), warm white (8-10)
    'mt_snow': pk.make_ramp(['#3C68B8', '#6C9CDC', '#A6CCF0', '#DAEAF6', '#FFF6E2', '#FFFFFA']),
    # yellow flowers, butter cloth, straw hats: plum brown (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mt_butter': pk.make_ramp(['#6C2E50', '#BE6444', '#F4A238', '#FFD04C', '#FFEA94', '#FFFBDC']),
    # fresh wood, crates, planks, log walls: plum (0-1), chestnut (2-3), honey brown (4-5), honey (6-7), pale (8-10)
    'mt_plank': pk.make_ramp(['#341640', '#6E3044', '#AE5C40', '#E29450', '#FCC884', '#FFEECA']),
    # black steel and tyres: ink (0-2), blue black (3-4), slate blue (5-6), steel sheen (7-8), pale (9-10)
    'mt_steel': pk.make_ramp(['#070920', '#141840', '#283262', '#50649C', '#92A6D4', '#E2EAF6']),
    # cherry-red paint of the bus, a tractor, a barn: plum (0-1), deep cherry (2-3), cherry (4-5), bright red (6), coral shine (7-8), pale (9-10)
    'mt_red': pk.make_ramp(['#3C0A3C', '#7E0E40', '#C2163C', '#F03E3C', '#FF8E72', '#FFDCC4']),
    # white and cream paint, aprons: blue violet (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'mt_white': pk.make_ramp(['#5066B4', '#8C9CD8', '#C6CAEC', '#F2E6E2', '#FFF4DC', '#FFFFF8']),
    # brown fur: bison, marmots, bark, brown hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mt_bison': pk.make_ramp(['#1E0E30', '#4E2434', '#844034', '#BC6A42', '#EEAA70', '#FFE8C6']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mt_skin': pk.make_ramp(['#34142E', '#683034', '#A2583A', '#DA9060', '#FAC098', '#FFE8D2']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mt_denim': pk.make_ramp(['#101C56', '#204288', '#3870BC', '#6AA4E0', '#AAD2F4', '#F0F8F6']),
    # loose hay in late sun: violet (0-1), mauve (2-3), dull straw (4-5), straw gold (6-7), pale straw (8-10); greener and paler than a crust
    'mt_hay_stack': pk.make_ramp(['#3E2F78', '#7C6490', '#B89A54', '#E4C04E', '#F9E288', '#FFFADA']),
    # the mown field: violet shade (0-1), dull green (2-3), hay green (4-5), gold-green (6-7), pale stubble (8-10)
    'mt_hay_field': pk.make_ramp(['#46407E', '#4A6E68', '#789A4A', '#AEB650', '#DCD076', '#FBEFB8']),
    # the watered green strip and the willows: ink teal (0-1), deep green (2-4), leaf (5-6), sunlit (7-10)
    'mt_hay_green': pk.make_ramp(['#153A62', '#1C6462', '#3A9052', '#86BC54', '#CEDE74', '#F6F6B4']),
    # wooded foothills in haze: deep blue (0-1), blue teal (2-4), soft teal (5-7), pale (8-10)
    'mt_hay_hills': pk.make_ramp(['#20407C', '#285E8E', '#3C7E96', '#68A6A4', '#A4CCB4', '#E0EACC']),
    # the blue mountain wall: deep blue (0-1), blue (2-3), periwinkle (4-5), lilac (6-7), rose pearl (8-10)
    'mt_hay_range': pk.make_ramp(['#28468E', '#3F66B6', '#6888CE', '#98A8DE', '#C8C0E0', '#F4DCD2']),
})
FINE = ('mt_day',)                    # laid in quarter steps; the others in half steps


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

    def copy(self):
        T = Tones()
        T.step, T.name, T.names = self.step.copy(), self.name.copy(), list(self.names)
        return T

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
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def sky(T, stops, glow=None, ramp='mt_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='mt_cloud', sun=-1, seed=3):
    """A fair-weather cloud. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, cream toward the sun (1 right, -1 left) and lilac away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = 0.75 * sun * u - 0.65 * v
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own > 0.42, own > -0.12, own > -0.6], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)


# ---- the valley in metres

SUN = np.array([-0.80, -0.24, 0.56])      # toward the sun: to the left, a little behind us, about 30 degrees up (right, away, up)
SUN = SUN / np.linalg.norm(SUN)
SKIN = np.array([-0.62, -0.28, 0.73])     # the same with the sky's light from above: it tones the hay itself


class Eye:
    """A small camera over the field. low: the horizon's row; high: our height in metres; far: pixels to a metre at one metre."""

    def __init__(self, low, high=5.0, far=70.0):
        self.low, self.high, self.far = low, high, far

    def ray(self, x, y):
        """The direction through a place on the panel, one metre deep."""
        return (x - N / 2) / self.far, (self.low - y) / self.far

    def ground(self, x, y):
        """Where that ray meets the ground: (metres to the right, metres away); very far above the horizon."""
        z = np.where(y > self.low + 0.05, self.high * self.far / np.maximum(y - self.low, 0.05), 9999.0)
        return (x - N / 2) / self.far * z, z

    def at(self, x, z, h=0.0):
        """The panel place (column, row) of a point in the valley."""
        return N / 2 + self.far * x / z, self.low + self.far * (self.high - h) / z


class Stack:
    """One loaf of loose hay: its middle (x, z) on the ground, how far it is turned (degrees), and its length, width and height in metres. Its sides are nearly upright, a little fuller half-way up and trodden out at the foot; its top is rounded
    across and sags a little in the middle."""

    def __init__(self, x, z, turn, long, wide, tall, sag=0.12, rough=1.0, seed=5):
        self.x, self.z, self.long, self.wide, self.tall, self.sag = x, z, long / 2, wide / 2, tall, sag
        self.rough, self.seed = rough, seed
        self.c, self.s = math.cos(math.radians(turn)), math.sin(math.radians(turn))

    def own(self, x, z):
        x, z = x - self.x, z - self.z
        return x * self.c + z * self.s, -x * self.s + z * self.c

    def depth(self, u, v, h):
        """Below 1 inside the hay."""
        top = self.tall * (1 - self.sag * np.exp(-(u / (0.42 * self.long) - 0.15) ** 2) + 0.04 * np.sin(2.6 * u + 0.6))
        t = np.clip(h / top, 0, 2)
        full = 0.94 + 0.06 * np.sin(np.clip(t, 0, 1) * math.pi) + 0.10 * np.exp(-h / 0.30)
        tuft = 0.46 * (vn(0.8 * u + 0.4 * h, 1.2 * h - 0.9 * v, 0.80, self.seed) - 0.5) + 0.12 * (vn(u - 0.3 * h, 1.8 * h + v, 0.34, self.seed + 1) - 0.5)
        return (np.abs(u / (self.long * full)) ** 4.0 + np.abs(v / (self.wide * full)) ** 3.6) + t ** 3.4 + tuft * self.rough + 9.0 * (h < 0)

    def out(self, u, v):
        """The valley place (x, z) of a point given in the stack's own directions."""
        return self.x + u * self.c - v * self.s, self.z + u * self.s + v * self.c

    def lit(self, u, v, h):
        """How squarely a place on its skin faces the sun, -1 to 1."""
        e = 0.09
        n = np.stack([self.depth(u + e, v, h) - self.depth(u - e, v, h), self.depth(u, v + e, h) - self.depth(u, v - e, h), self.depth(u, v, h + e) - self.depth(u, v, h - e)])
        n = n / np.maximum(np.linalg.norm(n, axis=0), 1e-9)
        sx, sz = SKIN[0] * self.c + SKIN[1] * self.s, -SKIN[0] * self.s + SKIN[1] * self.c
        return n[0] * sx + n[1] * sz + n[2] * SKIN[2]


GRID = 4                                                                # samples along a pixel's side


def see(eye, stack):
    """Which pixels a stack covers, and where on its skin each of them looks: (share covered, light, along it, height)."""
    sub = (np.arange(GRID) + 0.5) / GRID
    gy, gx = np.meshgrid((np.arange(N)[:, None] + sub).ravel(), (np.arange(N)[:, None] + sub).ravel(), indexing='ij')
    dx, dh = eye.ray(gx, gy)
    reach = math.hypot(stack.long, stack.wide) * 1.15
    hit, where = np.zeros(gx.shape, bool), np.zeros((3,) + gx.shape)
    for z in np.linspace(stack.z - reach, stack.z + reach, 160):
        u, v = stack.own(dx * z, z)
        h = eye.high + dh * z
        new = ~hit & (stack.depth(u, v, h) < 1)
        where[:, new] = np.stack([u + 0 * h, v + 0 * h, h])[:, new]
        hit |= new
    light = np.where(hit, stack.lit(where[0], where[1], np.maximum(where[2], 0.45)), 0)
    few = lambda a: a.reshape(N, GRID, N, GRID).sum((1, 3))             # noqa: E731
    n = few(hit)
    mean = lambda a: few(np.where(hit, a, 0)) / np.maximum(n, 1)        # noqa: E731
    return n / GRID ** 2, mean(light), mean(where[0]), mean(where[2])


def shaded(eye, stacks):
    """The share of each ground pixel that lies in some stack's shadow, seen from the same camera."""
    sub = (np.arange(GRID) + 0.5) / GRID
    gy, gx = np.meshgrid((np.arange(N)[:, None] + sub).ravel(), (np.arange(N)[:, None] + sub).ravel(), indexing='ij')
    x, z = eye.ground(gx, gy)
    dark = np.zeros(gx.shape, bool)
    for s in stacks:
        for h in np.linspace(0.05, s.tall * 1.02, 40):
            q = h / SUN[2]
            dark |= s.depth(*s.own(x + SUN[0] * q, z + SUN[1] * q), h) < 1
    return dark.reshape(N, GRID, N, GRID).mean((1, 3))


# ---- the picture

# the mountain wall by hand: its crest as (column, row), and its faces as polygons of (column, share of the way from crest to foot in tenths)
PLAN = {
    True: dict(
        sky=[(0, 0.0), (7, 0.75), (15, 2.5), (20, 4.75), (25, 7.5), (29, 8.5)], low=28.0, far=70.0,
        crest=[(-2, 18), (2, 16), (5, 14), (8, 13), (10, 14), (13, 15), (16, 12), (18, 10), (20, 8), (22, 9), (25, 12), (29, 14), (33, 15), (36, 14), (39, 12), (41, 12), (44, 13), (48, 16), (52, 16), (55, 14), (57, 13), (60, 15), (66, 18)], foot=27, spurs=((-6, 0, -13), (3, 0.25, -4), (8, 0, 4), (13, 0.3, 11), (20.5, 0, 18), (25, 0.2, 27), (30, 0.4, 33), (40.5, 0, 38), (44, 0.3, 47), (50, 0.45, 53), (56.5, 0, 58), (62, 0.3, 68)),
        snow=((21, 12, ('s..', 'ss.', '.s.', '.ss', '..s')), (40, 14, ('ss.', '.s.', '.ss', '..s')), (8, 15, ('s.', 'ss', '.s')), (16, 13, ('.s', 'ss', 's.'))), hills=[(-2, 25), (6, 24), (14, 26), (26, 27), (34, 26), (44, 24), (52, 23), (58, 22), (66, 23)], wet=(2, [(-1, 6), (20, 6.6), (46, 7), (64, 6)]),
        willows=[(-1, 27), (12, 26.4), (20, 27.6), (30, 27.8), (38, 26.6), (50, 27), (64, 26)],
        clouds=(([(44, 6, 3.4), (49, 4.4, 4.6), (55, 5, 4.0), (59.5, 7, 2.6)], 8), ([(8, 3.4, 2.4), (12, 2.6, 3.2), (16, 4, 2.2)], 5)),
        stacks=((-3.1, 13.4, -22, 5.6, 2.9, 3.15, 0.15), (10.0, 28.5, -27, 5.2, 3.0, 3.3, 0.04, 0.4), (-20.5, 46.0, -24, 6.0, 3.2, 3.4, 0.06, 0.5), (-4.2, 85.0, -24, 6.5, 3.2, 3.6)),
        swaths=(13.0, 2.9, 1.5), tractor=(35, 51), guns=((33, 34, 12, 6, 0), (12, 33, 9, 4, 5))),
    False: dict(
        sky=[(0, 1.25), (4, 1.75), (14, 2.25), (20, 3.25), (25, 5.5), (29, 8.0), (33, 9.25)], low=35.0, far=64.0,
        crest=[(-2, 22), (1, 18), (3, 16), (5, 17), (7, 21), (10, 25), (14, 28), (18, 28.5), (22, 27), (25, 28), (29, 29.5), (33, 28), (36, 27), (39, 28), (44, 29.5), (49, 28), (53, 25), (56, 21), (59, 18), (61, 17), (66, 20)], foot=34, spurs=((-4, 0, -10), (4, 0, 2), (7, 0.3, 10), (13, 0.5, 15), (22, 0, 20), (26, 0.4, 28), (36, 0, 34), (41, 0.3, 43), (52, 0.4, 49), (60.5, 0, 56), (64, 0.3, 67)),
        snow=((4, 18, ('s..', 'ss.', '.s.', '.ss', '..s', '..s')), (60, 19, ('ss.', '.s.', '.ss', '..s', '..s')), (57, 22, ('.s', 'ss', 's.'))), hills=[(-2, 31), (5, 31), (12, 33), (26, 34), (40, 34), (50, 32), (57, 30), (66, 29)], wet=(2, [(-1, 6), (20, 6.6), (46, 7), (64, 6)]),
        willows=[(-1, 34), (12, 33.4), (20, 34.6), (30, 34.8), (38, 33.6), (50, 34), (64, 33)],
        clouds=(([(0, 9, 3.0), (4, 8, 3.2), (7, 9.6, 2.0)], 11), ([(57, 5, 2.2), (61, 4, 3.4), (65, 5, 3.0)], 7)),
        stacks=((-3.1, 13.4, -22, 5.6, 2.9, 3.15, 0.15), (11.2, 28.5, -27, 5.2, 3.0, 3.3, 0.04, 0.4), (-20.5, 46.0, -24, 6.0, 3.2, 3.4, 0.06, 0.5), (-4.2, 85.0, -24, 6.5, 3.2, 3.6)),
        swaths=(13.0, 2.9, 1.5), tractor=(35, 57), guns=((33, 41, 12, 6, 0), (14, 40, 8, 4, 5))),
}


def mountains(T, P):
    """The long blue wall. spurs: ridge lines running down from the crest, (column at the crest, share of the way down where it starts, column at the foot); between two of them lies a gully, the side of each spur toward the sun lilac and the
    other blue, both paling into haze at the foot. Old snow lies in a few gullies."""
    xs, ys = zip(*P['crest'])
    crest, foot = np.round(np.interp(XX, xs, ys)), P['foot']
    on = (YY >= crest) & (YY <= foot)
    base = float(min(ys))
    u = np.clip((YY - crest) / np.maximum(foot - crest, 1), 0, 1)
    deep = np.clip((YY - base) / (foot - base), 0, 1)
    wob = 1.5 * (vn(XX * 0, YY, 2.3, 5) - 0.5)
    left, right = np.full((N, N), -60.0), np.full((N, N), 120.0)
    for k, (a, s0, b) in enumerate(P['spurs']):
        at = a + (b - a) * u + wob * (1 if k % 2 else -0.8)
        live = u >= s0
        left = np.where(live & (at <= XX + 0.5), np.maximum(left, at), left)
        right = np.where(live & (at > XX + 0.5), np.minimum(right, at), right)
    sunny = XX + 0.5 > left + 0.46 * (right - left)
    near = np.where(sunny, right - XX, XX - left) < 1.6                  # right beside the ridge line the light is strongest, and the shade deepest
    s = np.where(sunny, 5.4 + 0.9 * near, 1.8 - 0.5 * near) * (1 - 0.62 * deep ** 1.5) + 3.9 * 0.62 * deep ** 1.5
    T.put(on, 'mt_hay_range', whole(s, 2))
    for x, y, rows in P['snow']:
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == 's' and on[y + j, x + i]:
                    T.dot(x + i, y + j, 'mt_snow', 7.6 if sunny[y + j, x + i] else 5.4)
    low = np.interp(XX, *zip(*P['hills'])) + 1.2 * (vn(XX, 0 * XX, 2.2, 7) - 0.5)
    n = vn(XX - 0.8 * YY, YY, 3.4, 9)
    T.put((YY >= np.round(low)) & (YY <= foot + 1), 'mt_hay_hills', whole(2.2 + 2.2 * (n > 0.5) + 1.0 * (YY - low < 1), 1))


def trees(T, line_, ramp, lo, hi, size, seed, foot):
    """A ragged belt of growth: line_: (column, row of its top) points, down to the row `foot` (a number or such points too); round clumps, lit at the upper left."""
    top = np.interp(XX, *zip(*line_)) - 1.7 * (vn(XX, 0 * XX, size, seed) - 0.35) - 0.7 * (_hash(XX, 0 * XX, seed) > 0.7)
    low = foot if np.isscalar(foot) else np.interp(XX, *zip(*foot))
    on = (YY >= np.round(top)) & (YY <= low)
    n = vn(XX + 0.5 * YY, YY * 1.5, size * 0.8, seed + 2)
    T.put(on, ramp, whole(lo + (hi - lo) * np.clip(1.25 * n - 0.16 * (YY - top) + 0.1, 0, 1), 1))


def field(T, eye, P):
    """The mown valley floor: swaths laid in metres toward one place under the mountains, pale and deeper by turns, and beyond them the watered strip."""
    x, z = eye.ground(XX + 0.5, YY + 0.5)
    lean, wide = P['swaths'][:2]
    along_ = x - lean * z / 70.0 + 0.0016 * z ** 1.6
    over_ = along_ / wide + P['swaths'][2]
    odd = np.floor(over_) % 2 == 0
    far = np.clip((z - 34) / 40, 0, 1)
    s = np.where(odd, 6.2, 4.1) * (1 - far) + 5.1 * far
    edge = over_ - np.floor(over_)
    s = s + 0.9 * ((edge < 0.10) & (z < 34) & odd)                       # the brighter line where two swaths meet
    ticks = _hash(np.floor(over_ * 7), np.floor(z / 0.9), 5)              # stubble, only near us
    s = s + np.where(z < 24, np.select([ticks > 0.86, ticks < 0.12], [0.7, -0.6], 0.0), 0)
    T.put(YY > P['low'] - 1, 'mt_hay_field', whole(s, 2))
    wet = (YY >= P['low'] + P['wet'][0]) & (YY <= np.round(np.interp(XX, *zip(*P['wet'][1])) + P['low']))
    T.put(wet, 'mt_hay_green', whole(4.2 + 0.8 * (vn(XX / 5, YY, 1.6, 8) > 0.55), 2))


# loose stalks on the sunny side of the near stack, by hand: (metres along it, height, columns it runs, rows it falls, steps added)
STALKS = ((-2.2, 2.55, 3, -1, 1.6), (-1.5, 2.1, 4, -1, 1.3), (-0.7, 2.75, 3, 1, 1.4), (0.1, 2.3, 4, 1, 1.3), (1.0, 2.6, 3, -1, 1.3), (1.5, 1.95, 3, 1, 1.4), (-2.3, 1.5, 3, 1, 1.4), (-1.1, 1.25, 4, -1, 1.2), (-0.2, 1.6, 3, -1, 1.2), (0.8, 1.3, 4, 1, 1.3), (1.7, 1.0, 3, -1, 1.2),
          (-1.9, 0.7, 4, 1, 1.2), (-0.4, 0.65, 3, 1, 1.3), (1.1, 0.45, 3, -1, 1.2),
          (-1.9, 1.95, 3, 0, -1.6), (-0.4, 2.05, 4, 1, -1.5), (0.9, 1.9, 3, 0, -1.6), (-1.4, 0.95, 4, 0, -1.6), (0.3, 1.0, 3, 1, -1.6), (1.9, 1.5, 2, 1, -1.5), (-2.4, 1.1, 2, 0, -1.4), (0.6, 0.35, 4, 0, -1.4))


# wisps on its top: (column, how tall, step)
TUFTS = ((5, 1, 6.4), (9, 1, 7.4), (19, 1, 6.6), (24, 1, 5.6))
# hay trodden out round its foot: (metres along it, metres out from it, columns, step)
LITTER = ((-2.6, 0.25, 4, 5.6), (-1.5, 0.35, 5, 6.2), (-0.2, 0.3, 4, 5.4), (0.9, 0.4, 5, 6.2), (2.0, 0.3, 4, 5.2), (-1.9, 0.8, 2, 5.4), (0.3, 0.85, 2, 5.8), (1.7, 0.8, 2, 5.2))


def hay(T, eye, spec, stalks=False):
    """Lay one stack: flat tones from its light, gold toward the sun and violet away from it; the near one gets its loose stalks."""
    s = Stack(*spec)
    share, light, u, h = see(eye, s)
    on = share >= 0.5
    light = light - 0.16 * np.clip(1 - h / 0.9, 0, 1)
    tone = np.select([light > 0.93, light > 0.80, light > 0.62, light > 0.42, light > 0.20, light > 0.04, light > -0.2], [8.6, 7.6, 6.6, 5.8, 4.8, 3.2, 2.0], 1.0)
    tone = np.where(u < 0.55 * s.long, np.maximum(tone, 4.6), tone)
    straw = _hash(np.floor((XX + 0.5 * YY) / 2.6), YY, 11)               # short strands everywhere, a step or so either way
    tone = tone + np.select([straw > 0.84, straw < 0.15], [0.5, -0.5], 0.0) * (tone > 3)
    T.put(on, 'mt_hay_stack', np.clip(tone, 0, 9))
    if stalks:
        for x, tall, step in TUFTS:                                      # wisps that stand out from its top
            y = int(np.argmax(on[:, x]))
            for j in range(1, tall + 1):
                T.dot(x + (j > 1), y - j, 'mt_hay_stack', step)
        for a, high, run, fall_, more in STALKS:
            x, z = s.out(a, -s.wide)
            x, y = eye.at(x, z, high)
            for i in range(run):
                q = math.floor(x) + i, math.floor(y + fall_ * i / max(1, run - 1) + 0.5)
                if 0 <= q[0] < N and 0 <= q[1] < N and on[q[1], q[0]] and light[q[1], q[0]] > 0.3:
                    T.step[q[1], q[0]] = np.clip(T.step[q[1], q[0]] + more, 0, 9)
        for a, out, run, step in LITTER:
            x, y = eye.at(*s.out(a, -s.wide - out))
            for i in range(run):
                q = math.floor(x) + i, math.floor(y)
                if 0 <= q[0] < N and 0 <= q[1] < N and not on[q[1], q[0]]:
                    T.dot(*q, 'mt_hay_stack', step)
    return on


def still(art):
    """What never moves, and the mask of the near stack."""
    P = PLAN[art]
    eye = Eye(P['low'], far=P['far'])
    T = Tones()
    sky(T, P['sky'])
    for heads, base in P['clouds']:
        cloud(T, heads, base)
    mountains(T, P)
    field(T, eye, P)
    trees(T, P['willows'], 'mt_hay_green', 0.6, 4.2, 2.6, 4, P['low'] + 1)
    dark = shaded(eye, [Stack(*q) for q in P['stacks']])
    T.step = np.where((YY > P['low']) & (dark >= 0.5), 0.5, T.step)
    for k, q in sorted(enumerate(P['stacks']), key=lambda e: -e[1][1]):
        near = hay(T, eye, q, k == 0)
    uncross(T)
    return T, near


# how much of its reach the water has, pose by pose, as the sprinkler turns from broadside on toward us and back, in twelfths
SWING = [12] * 5 + [11] * 2 + [10] * 2 + [9] * 2 + [8] * 10 + [9] * 2 + [10] * 2 + [11] * 2 + [12] * 5


def sprinkler(T, x, foot, reach, high, late, p):
    """One big sprinkler on a low stand at (x, foot) in the watered strip, throwing its water to the right: a solid start, beads that part on the way, a soft fall, and a wet patch where it lands. The arc's top keeps to one row as it turns."""
    far = max(5, int(round(reach * SWING[(p - late) % BEATS] / 12)))
    nose = foot - 2
    for i in range(far - 3, far + 2):
        T.dot(x + i, foot + 1 - (i == far + 1), 'mt_hay_green', 2.6)
    T.dot(x, foot, 'mt_steel', 4.0)
    T.dot(x, foot - 1, 'mt_steel', 4.0)
    T.dot(x - 1, foot, 'mt_steel', 4.0)
    last = nose
    for i in range(1, far + 1):
        t = i / far
        y = int(round(nose - 4 * (high - 2) * t * (1 - t) + 1.5 * t * t))
        for q in sorted({y, *range(last + 1, y)}):
            T.dot(x + i, q, 'mt_snow', 9.0 if t < 0.5 else 7.6)
        if t > 0.55 and i % 2:
            for q in range(y + 2, min(foot, y + 4)):
                T.dot(x + i, q, 'mt_hay_green', 6.6)
        last = y


# how far the tractor rolls at each pose; the lap is wide enough for tractor and rake to be off the panel before they come in again
ROLL = [0, 0, 0, 1, 2, 3, 3, 3] + [4] * 14 + [3, 3, 3, 3, 3, 2, 2, 1, 0, 0]
LAP = sum(ROLL)


def rolled(p):
    return sum(ROLL[:p % BEATS])


def cloud_shade(T, low, p, first=5, last=27):
    """A cloud's soft shadow slides to the right over the field and the hay between the poses `first` and `last`, along each material's own ramp."""
    u = (p - first) / (last - first)
    if not 0 < u < 1:
        return
    at = -24 + 112 * u + 1.1 * (YY - low - 14)
    dim = 1.5 * np.exp(-np.abs((XX - at) / 13.0) ** 2.8) * (0.85 + 0.3 * vn(XX, YY, 7.0, 2)) * (YY > low)
    for n, floor_ in (('mt_hay_field', 3.0), ('mt_hay_green', 2.4), ('mt_hay_stack', 4.4)):
        on = T.name == T.index(n)
        T.step = np.where(on, np.maximum(T.step - whole(dim, 2), np.minimum(T.step, floor_)), T.step)


def machine(T, x, foot, p):
    """The tractor and its rake, their shadow on the ground first."""
    head = BACK if 4 <= p <= 6 or 26 <= p <= 28 else {}
    rows = [head.get(j, a) for j, a in enumerate(TRACTOR)]
    rows = [a + b for a, b in zip(rows, [' ' * 9] * (len(TRACTOR) - len(RAKE)) + RAKE)]
    for up, a, b in ((0, 1, 25), (1, 3, 28), (2, 14, 29)):               # three rows of shade, running away from the sun
        for i in range(a, b):
            if 0 <= x + i < N and T.names[T.name[foot - up, x + i]] == 'mt_hay_field':
                T.step[foot - up, x + i] = 0.5
    T.sprite(rows, x, foot, TRACTOR_INK)


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    T, near = _STILL[art][0].copy(), _STILL[art][1]
    cloud_shade(T, P['low'], p)
    for q in P['guns']:
        sprinkler(T, *q, p)
    x, foot = P['tractor']
    x -= rolled(p)
    if x < -25:
        x += LAP
    M = T.copy()
    machine(M, x, foot, p)
    over(T, M, ~near & (XX >= (25 if p < 10 else 30)))            # behind the near stack nothing of it shows, above the hay or past its far end
    return T


# the tractor from the side, going left, and its driver: h cap, b hair, s skin, c shirt, d its shade, j jeans, e exhaust, w steering wheel, L sunlit paint, R paint, D shade, g grille side, K tyre, k its lit edge, y hub, Y its shade
TRACTOR = ['.........hhh....',
           '........hhhh....',
           '...e.....ssb....',
           '...e.....ssb....',
           '...e....cccd....',
           '...e..wsccdd....',
           '.LLLLLLw.ccdKK..',
           'LRRRRRRDjjDKKKK.',
           'gRRRRRRDjDKKyyKK',
           'gRDDDDDDDDKyyYKK',
           '.KKDDDDDDDKKYYKK',
           'KyyK......KKKKKK',
           'KyYK.......KKKK.',
           '.KK.........KK..']
# the driver looking back at the rake: the rows that change
BACK = {0: '..........hh....', 1: '.........hhhh...', 2: '...e.....bss....', 3: '...e.....bss....'}
# the hay rake it pulls: f its frame, t its curved teeth, r a thin wheel with one slanted pair of spokes
RAKE = ['....ttt..',
        '...t.tt..',
        '...ft..t.',
        'fffrrrt.t',
        '..r..ur.t',
        '..r.u.r.t',
        '..ru..rt.',
        '...rrr...']
TRACTOR_INK = dict(h=('mt_denim', 2.0), b=('mt_bison', 1.0), s=('mt_skin', 7.0), c=('mt_white', 7.0), d=('mt_white', 4.4), j=('mt_denim', 3.0), e=('mt_steel', 2.0), w=('mt_steel', 1.4), L=('mt_red', 7.2), R=('mt_red', 5.4), D=('mt_red', 2.8),
                   g=('mt_steel', 3.0), K=('mt_steel', 1.0), k=('mt_steel', 3.4), y=('mt_butter', 7.4), Y=('mt_butter', 5.0), f=('mt_red', 2.0), t=('mt_plank', 3.0), r=('mt_steel', 2.4), u=('mt_steel', 4.4))
_STILL = {}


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'hayfield')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('mt_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
