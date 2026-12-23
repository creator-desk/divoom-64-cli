"""stonehenge-frost: a cold bright winter morning at Stonehenge, the low sun coming through the stones over white grass; United Kingdom, on a 64x64 LED panel.

The picture. We stand on the turf just inside the north side of the ring and look east-south-east along it. On the left the best-kept stretch of the outer circle comes toward us, three uprights still joined
by their lintels, the last of which runs on out of the picture; it curves away past one bare upright and the next pair with a lintel; on the right stands the near trilithon of the inner setting, taller than the ring. A squat bluestone and fallen blocks
lie between. The sun, low in a pale winter sky, shows at the edge of the trilithon, so every face toward us is blue violet, the edges it rakes are pale gold, and the stones' shadows reach toward us over the
frost with strips of lit grass between them.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Three jackdaws queue along the lintels. The first flies out, circles back behind the stones and comes down at the end of the queue,
while the others hop one place on, one after another: at the end each place holds a bird in that place's own pose, which is frame 0 again. Meanwhile a thin cloud dims the sun and its strips and lets them warm
again, mist slides a whole number of its lengths, and frost glints here and there. The shadows lie still.

The face. The sky holds the clock and the date; the stones stand below row 28 and only the nearest lintel with its birds rises beside the text, in the side columns.

The place. Outer uprights as they stand today (numbers 1-7, 10, 11, 16, 21-23, 27-30), set 12 degrees apart on a ring about 30 m across, about 4.1 m tall with lintels to 4.9; six lintels in place
(29-30, 30-1, 1-2, 4-5, 6-7, 21-22); inside, the uprights and trilithons that stand, 6.2 to 6.7 m. The inner setting's places are read off written descriptions to within a metre or so. The bluestones and fallen
blocks are set by eye among the real ones' places, fewer than there are. Everything is traced from these measures, shadows included.

Scale. One pinhole camera per version, the eye 1.9 m up, 10.5 m from the ring's middle. Art: 50 px a metre at 1 m, horizon on row 33; the three near uprights are 9, 11 and 14 m
deep (5.4, 4.4 and 3.6 px a metre), the trilithon 13 m (3.8), the far pair with a lintel 19 m (2.7). Face: 46 px, horizon on row 46. A jackdaw is 0.34 m, about 2 px there; it is drawn 5 to 8 px long, larger the nearer it stands, so that it
reads as a bird.

The sun. Bearing 143 degrees, 12 degrees up: about ten in the morning in early January.

The ramps, `Tones` and the small helpers are those of cotswold_frost.py, the opener of the series. New here: `Stone` (a weathered block as a distance field: width, thickness, lean, slope, hollows), `ruin`
(the plan of the stones), `field` (what each pixel sees and whether the sun reaches it), `lone`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'stonehenge-frost'
FRAMES, SPEED = 48, 200
META = {"title": "Stonehenge", "category": "nature",
        "description": "A cold bright winter morning at Stonehenge: low sun through the great grey stones, long blue shadows over white grass, and jackdaws hopping along a lintel. "
                       "#stonehenge #england #pixelart"}
# the series' dark text pair, for pale winter skies
TEXT = ('#081640', '#4C0C2A')

pk.register_ramps({
    # ---- the series' ramps (cotswold_frost.py)
    # pale cold winter blue
    'uk_day': pk.make_ramp(['#2C4468', '#4C6E96', '#7698BA', '#A4BED2', '#D0DEE2', '#F4F2E8']),
    # mist: blue in shade, cream where the sun is in it
    'uk_mist': pk.make_ramp(['#4A5876', '#7082A0', '#98A8BE', '#C0C6CE', '#E6DCCC', '#FFF2DC']),
    # hoar frost: blue shade (0-4), pale blue (5), honey (7-8), honey white (9-10)
    'uk_frost': pk.make_ramp(['#24345C', '#45608E', '#7492BC', '#AFC2DA', '#F4D9A8', '#FFF3D4']),
    'uk_jackdaw': pk.make_ramp(['#06080E', '#141824', '#282E3C', '#484E5E', '#7C828E', '#BEBEBC']),
    # ---- this picture's own
    # sarsen with the sun behind it: blue violet in the shade (0-4), grey with lichen (5-6), pale gold where the sun rakes it (7-10)
    'uk_sarsen_shade': pk.make_ramp(['#1A2142', '#343F66', '#59668C', '#8E909E', '#E4C08C', '#FFF0C8']),
    # lichen on the shaded stone: grey green to pale ochre
    'uk_lichen': pk.make_ramp(['#262E48', '#464E62', '#6C7274', '#9A9478', '#D2C08A', '#F6E8BC']),
    # the air round the low sun: winter blue through pearl to pale gold
    'uk_sunhaze': pk.make_ramp(['#7698BA', '#A2BACE', '#CCD2D0', '#ECDCBC', '#FCE8BA', '#FFF8E0']),
})
FINE = ('uk_day', 'uk_mist', 'uk_frost', 'uk_sunhaze')   # quarter steps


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


def tidy(mask):
    """A shadow's mask without lone pixels and pinholes: a pixel with fewer than two of its four neighbours set goes, one with three or four set comes in."""
    m = mask.copy()
    for _ in range(2):
        n = shifted(m, 1, 0).astype(int) + shifted(m, -1, 0) + shifted(m, 0, 1) + shifted(m, 0, -1)
        m = (m & (n >= 2)) | (~m & (n >= 3))
    return m



# ---- the stones, as solid blocks in metres

class Camera:
    """A pinhole at the eye, looking level: f px a metre at 1 m; the horizon on row `horizon`; the eye `eye` m up, `far` m from the middle of the ring at compass bearing `at`, looking toward bearing
    `look`; the axis on column cx. World: X right, Y up, Z away, from the eye's foot. `place` turns metres east and north of the ring's middle into X and Z."""

    def __init__(self, f, horizon, eye, at, far, look, cx=31.5):
        self.f, self.h, self.eye, self.cx = f, horizon, eye, cx
        a = np.radians(at)
        self.e, self.n, self.a = far * np.sin(a), far * np.cos(a), np.radians(look)

    def turn(self, de, dn):
        """A direction given as metres east and north, as X and Z."""
        c, s = np.cos(self.a), np.sin(self.a)
        return de * c - dn * s, de * s + dn * c

    def place(self, e, n):
        return self.turn(e - self.e, n - self.n)

    def rays(self):
        return np.stack([(XX - self.cx) / self.f, (self.h - YY) / self.f, np.ones((N, N))], -1).reshape(-1, 3)

    def col(self, x, z):
        return self.cx + self.f * x / z

    def row(self, y, z):
        return self.h - self.f * (y - self.eye) / z


def lumps(p, seed):
    """Low swellings and hollows of weathered stone at points p (..., 3) in metres, about -1..1."""
    r = np.random.default_rng(seed)
    out = 0
    for size, amp in ((2.3, 0.55), (1.25, 0.36), (0.7, 0.24)):
        k = r.normal(size=(3, 3))
        k /= np.linalg.norm(k, axis=1)[:, None]
        out = out + amp * np.sin(p @ (k[0] * 6.28 / size) + r.uniform(0, 6)) * np.cos(p @ (k[1] * 6.28 / (size * 1.3)) + r.uniform(0, 6))
    return out


class Stone:
    """One block: its foot at (x, z), `w` wide, `t` thick, from height y0 to y1, its broad side facing `yaw` (radians, 0: square to us); `slim` how much narrower at the head, `lean` how far the head stands
    to the right and away (m), `slope` how the head falls from one side to the other, `rough` how deep the hollows go, `r` how round its edges are."""

    def __init__(self, x, z, yaw, w, t, y1, y0=-0.4, slim=0.18, lean=(0, 0), slope=0.0, rough=0.13, r=0.28, seed=1, tag=None):
        self.o, self.w, self.t, self.y0, self.y1 = np.array([x, 0.0, z]), w, t, y0, y1
        self.c, self.s, self.slim, self.lean, self.slope, self.rough, self.r, self.seed, self.tag = np.cos(yaw), np.sin(yaw), slim, lean, slope, rough, r, seed, tag
        self.mid = self.o + [lean[0] / 2, (y0 + y1) / 2, lean[1] / 2]
        self.reach = 0.5 * np.sqrt(w * w + t * t + (y1 - y0) ** 2) + 0.45 + 0.5 * np.hypot(*lean)

    def local(self, p):
        q = p - self.o
        up = np.clip(q[..., 1] / max(self.y1, 0.5), 0, 1) if self.y0 < 0.5 else 0 * q[..., 1]
        x, z = q[..., 0] - self.lean[0] * up, q[..., 2] - self.lean[1] * up
        return np.stack([x * self.c - z * self.s, q[..., 1], x * self.s + z * self.c], -1), up

    def dist(self, p):
        q, up = self.local(p)
        a, y, b = q[..., 0], q[..., 1] - self.slope * q[..., 0] * up, q[..., 2]
        half = 1 - self.slim * up ** 1.4
        r = self.r
        m = np.stack([np.abs(a) - self.w / 2 * half + r, np.abs(y - (self.y0 + self.y1) / 2) - (self.y1 - self.y0) / 2 + r, np.abs(b) - self.t / 2 * half + r], -1)
        d = np.linalg.norm(np.maximum(m, 0), axis=-1) + np.minimum(m.max(-1), 0) - r
        return d - self.rough * lumps(q, self.seed)

    def trace(self, o, v, steps=70, near=0.0):
        """How far along the unit rays o + v t the stone is met; 1e9 where it is missed."""
        k = self.mid - o
        along = (k * v).sum(-1)
        off2 = (k * k).sum(-1) - along ** 2
        out = np.full(len(v), 1e9)
        go = (off2 < self.reach ** 2) & (along + self.reach > near)
        if not go.any():
            return out
        i = np.nonzero(go)[0]
        half = np.sqrt(self.reach ** 2 - off2[i])
        t, end = np.maximum(along[i] - half, near), along[i] + half
        oo = np.broadcast_to(o, v.shape)[i]
        vv = v[i]
        live = np.ones(len(i), bool)
        hit = np.zeros(len(i), bool)
        for _ in range(steps):
            j = np.nonzero(live)[0]
            if not len(j):
                break
            d = self.dist(oo[j] + vv[j] * t[j, None])
            met = d < 0.012
            hit[j[met]] = True
            t[j] += np.where(met, 0, 0.72 * d)
            live[j] = ~met & (t[j] < end[j])
        out[i[hit]] = t[hit]
        return out

    def normal(self, p):
        h = 0.03
        g = np.stack([self.dist(p + np.eye(3)[k] * h) - self.dist(p - np.eye(3)[k] * h) for k in range(3)], -1)
        return g / np.linalg.norm(g, axis=-1, keepdims=True)


# the ruin as it stands, metres from the middle of the ring: outer uprights by number, 12 degrees apart, counted clockwise from the gap on the north-east axis (bearing 50)
RING = 14.9
ALIGN = 50.0
# outer uprights: number: (width, thickness, height, slim, lean (right, away), slope, seed)
UPRIGHTS = {29: (2.0, 1.0, 4.1, 0.10, (0.0, 0.0), 0, 3), 30: (1.85, 1.0, 4.1, 0.12, (0.05, 0.0), 0, 30), 1: (1.75, 0.95, 4.1, 0.06, (-0.05, 0.0), 0, 12), 2: (1.55, 0.95, 4.1, 0.14, (0.05, 0.0), 0, 7),
            3: (1.6, 1.0, 3.95, 0.34, (0.16, 0.0), -0.22, 42), 4: (1.7, 1.0, 4.1, 0.10, (0.0, 0.0), 0, 5), 5: (1.35, 0.95, 4.1, 0.05, (0.0, 0.0), 0, 26), 6: (1.6, 1.0, 4.1, 0.12, (0.0, 0.0), 0, 8),
            7: (1.7, 1.0, 4.1, 0.10, (0.0, 0.0), 0, 9), 10: (1.8, 1.0, 4.2, 0.3, (0.3, 0.0), 0.2, 10), 11: (1.1, 0.7, 2.4, 0.2, (0, 0), 0, 11), 16: (1.8, 1.4, 4.3, 0.3, (0, 0), 0, 16),
            21: (2.0, 1.1, 4.1, 0.1, (0, 0), 0, 21), 22: (2.0, 1.1, 4.1, 0.1, (0, 0), 0, 22), 23: (1.8, 1.0, 4.1, 0.2, (0, 0), 0, 23), 27: (2.0, 1.2, 4.1, 0.1, (0, 0), 0, 27),
            28: (2.0, 1.2, 4.1, 0.1, (0, 0), 0, 28)}
LINTELS = ((29, 30), (30, 1), (1, 2), (4, 5), (6, 7), (21, 22))
# the horseshoe inside: number: (metres along the axis to the north-east, metres to the south-east of it, bearing it faces, width, thickness, height, slim, lean, slope, seed)
INNER = {51: (4.7, 6.4, 140, 1.95, 1.3, 5.2, 0.10, (0.0, 0.0), 0, 51), 52: (1.7, 7.0, 140, 2.0, 1.4, 5.2, 0.14, (0.0, 0.0), 0, 6), 53: (-1.4, 6.9, 155, 2.4, 1.3, 5.5, 0.1, (0, 0), 0, 53),
         54: (-4.0, 6.0, 165, 2.3, 1.3, 5.5, 0.1, (0, 0), 0, 54), 56: (-7.6, -1.7, 230, 2.3, 1.1, 6.7, 0.25, (0, 0), 0, 56), 57: (-4.0, -6.0, 285, 2.4, 1.2, 5.4, 0.1, (0, 0), 0, 57),
         58: (-1.4, -6.9, 310, 2.4, 1.2, 5.4, 0.1, (0, 0), 0, 58), 60: (4.25, -6.4, 320, 2.3, 1.2, 4.6, 0.2, (0, 0), 0, 60)}
TRILITHONS = ((51, 52), (53, 54), (57, 58))
# bluestones: (bearing, metres from the middle, width, thickness, height, slim, lean, slope, seed)
BLUESTONES = ((51.2, 7.65, 0.7, 1.55, 1.26, 0.45, (0.15, 0.0), 0.8, 71), (74, 9.0, 0.8, 0.5, 0.85, 0.15, (-0.1, 0.0), -0.3, 72), (116, 9.6, 0.7, 0.5, 1.35, 0.3, (-0.16, 0.0), 0.25, 73),
              (96, 5.4, 1.4, 0.8, 0.65, 0.1, (0.0, 0.0), 0.1, 75))
# fallen blocks, sunk in the turf: (metres east, metres north, bearing they face, length, across, height, seed)
FALLEN = ((3.17, 5.85, 296, 1.8, 1.0, 0.45, 90), (5.0, 9.6, 326, 1.0, 0.7, 0.3, 91), (8.4, 1.2, 330, 1.7, 0.9, 0.42, 82))


def ruin(cam):
    """The stones standing and lying today that this view or its shadows can meet, each a `Stone`."""
    out, foot = [], {}

    def facing(b):
        x, z = cam.turn(np.sin(np.radians(b)), np.cos(np.radians(b)))
        return np.arctan2(x, z)

    def stand(tag, e, n, bearing, w, t, h, slim, lean, slope, seed, **k):
        x, z = cam.place(e, n)
        out.append(Stone(x, z, facing(bearing), w, t, h, slim=slim, lean=lean, slope=slope, seed=seed, tag=tag, **k))
        foot[tag] = (x, z, h)

    for i, u in UPRIGHTS.items():
        b = ALIGN + 6 + 12 * (i - 1)
        stand(i, RING * np.sin(np.radians(b)), RING * np.cos(np.radians(b)), b, *u)
    ax = np.radians(ALIGN)
    for i, (u, v, b, *rest) in INNER.items():
        stand(i, u * np.sin(ax) + v * np.cos(ax), u * np.cos(ax) - v * np.sin(ax), b, *rest)
    for a, b in LINTELS + TRILITHONS:                     # each lies on the heads of its two uprights and reaches the middle of the next one's
        (x0, z0, h), (x1, z1, _) = foot[a], foot[b]
        big = a > 50
        long = np.hypot(x1 - x0, z1 - z0) + (1.9 if big else -0.07)
        out.append(Stone((x0 + x1) / 2, (z0 + z1) / 2, np.arctan2(-(z1 - z0), x1 - x0), long, 1.25 if big else 1.0, h + (1.0 if big else 0.8), y0=h - 0.06, slim=0, r=0.13, rough=0.06, seed=100 + b, tag=100 + b))
    for i, (b, far, *rest) in enumerate(BLUESTONES):
        stand(200 + i, far * np.sin(np.radians(b)), far * np.cos(np.radians(b)), b, *rest, rough=0.06, r=0.14)
    for i, (e, n, b, long, across, h, seed) in enumerate(FALLEN):
        stand(300 + i, e, n, b, long, across, h, 0.05, (0.0, 0.0), 0.10, seed, rough=0.09, r=0.12)
    return out


# ---- the plan of each version. sun: (bearing, degrees up)
PLAN = {
    True: dict(cam=(50, 33, 1.9, 357, 10.5, 123), sun=(143.2, 12.0), sky=[(0, 2.7), (14, 4.1), (26, 6.0), (33, 7.4)], glow=22, calm=-1, trees=[(25.5, 1.7, 2.6), (47, 1.9, 2.4)],
               seats=(15, 8, 0), rest=('alert', 'peck', 'look'), air=[(0, 20, 15), (3, 29, 11), (6, 37, 11), (8, 40, 14), (10, 38, 18), (13, 29, 21), (16, 15, 28), (19, 3, 26), (20, 0, 15), (21, -1, 11)], hide=(9, 20)),
    False: dict(cam=(46, 46, 1.9, 357, 10.5, 121), sun=(143.2, 12.0), sky=[(0, 3.7), (24, 4.2), (34, 5.6), (46, 7.2)], glow=17, calm=28, trees=[(23.5, 4.2, 2.6), (47, 1.8, 2.2)],
                seats=(17, 9, 0), rest=('alert', 'peck', 'look'), air=[(0, 22, 32), (3, 29, 32), (6, 36, 33), (8, 39, 34), (10, 37, 34), (13, 28, 35), (16, 15, 41), (19, 3, 39), (20, 0, 29), (21, -1, 26)], hide=(9, 20)),
}
_FIELD = {}


def lone(reach):
    """Sunlight on the grass without its smallest scraps: a patch of under nine pixels is left out."""
    left, out = {(x, y) for y, x in zip(*np.nonzero(reach > 0))}, reach.copy()
    for y0 in range(N):
        for x0 in range(N):
            if (x0, y0) not in left:
                continue
            left.discard((x0, y0))
            patch, i = [(x0, y0)], 0
            while i < len(patch):
                x, y = patch[i]
                i += 1
                for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1), (x + 1, y + 1), (x - 1, y - 1), (x + 1, y - 1), (x - 1, y + 1)):
                    if q in left:
                        left.discard(q)
                        patch.append(q)
            if len(patch) < 9:
                for x, y in patch:
                    out[y, x] = 0
    return out


def field(art):
    """What each pixel of one version sees, traced once: the stone (-1: none), its distance, point and facing, and how much of the pixel the sun reaches."""
    if art in _FIELD:
        return _FIELD[art]
    P = PLAN[art]
    cam = Camera(*P['cam'])
    S = ruin(cam)
    ray = cam.rays()
    unit = ray / np.linalg.norm(ray, axis=1)[:, None]
    eye = np.array([0.0, cam.eye, 0.0])
    D = np.stack([s.trace(eye, unit, near=1.0) for s in S])
    who, d = D.argmin(0), D.min(0)
    fall = np.where(ray[:, 1] < -1e-6, cam.eye / np.maximum(-ray[:, 1], 1e-6), 1e9)
    down = np.where(ray[:, 1] < -1e-6, fall * np.linalg.norm(ray, axis=1), 1e9)
    land = (down < d) & (down < 1e8)
    on = (d < 1e8) & ~land
    pt = eye + unit * np.where(land, down, np.minimum(d, 1e4))[:, None]
    nrm = np.zeros_like(pt)
    nrm[:, 1] = 1
    grain = np.zeros((len(pt), 3))
    for i, s in enumerate(S):
        m = on & (who == i)
        if m.any():
            nrm[m] = s.normal(pt[m])
            grain[m] = s.local(pt[m])[0]
    b, up = np.radians(P['sun'][0]), np.radians(P['sun'][1])
    sx, sz = cam.turn(np.sin(b), np.cos(b))
    sun = np.array([sx * np.cos(up), np.sin(up), sz * np.cos(up)])

    def free(p):
        return np.min([s.trace(p, np.broadcast_to(sun, p.shape)) for s in S], 0) > 1e8

    reach = np.zeros(N * N)
    i = np.nonzero(on)[0]
    reach[i] = free(pt[i] + nrm[i] * 0.06)
    i = np.nonzero(land)[0]
    for ox, oy in ((-0.25, -0.25), (0.25, -0.25), (-0.25, 0.25), (0.25, 0.25)):      # four points a pixel on the grass, for a clean slanting edge
        r = ray[i] + [ox / cam.f, -oy / cam.f, 0]
        g = eye + r * (cam.eye / np.maximum(-r[:, 1], 1e-3))[:, None]
        g[:, 0] += 0.12 * (vn(g[:, 0] * 0.9, g[:, 2] * 0.6, 1.0, 61) - 0.5) + 0.08 * (vn(g[:, 0] * 3.1, g[:, 2] * 3.1, 1.0, 62) - 0.5)    # tussocky ground: a shadow's edge wanders
        reach[i] += free(g + [0, 0.02, 0]) / 4
    # where the sun passes just beside a stone's edge, that edge catches it
    edge = np.zeros(N * N)
    i = np.nonzero(on)[0]
    edge[i] = free(pt[i] + [0.25, 0.02, 0.1])
    crown = np.zeros(N * N)
    crown[i] = free(pt[i] + [0.0, 0.4, 0.25])
    reach = np.where(land, lone(reach.reshape(N, N)).ravel(), reach)
    sq = lambda a: a.reshape((N, N) + a.shape[1:])
    F = dict(cam=cam, S=S, who=np.where(sq(on), sq(who), -1), on=sq(on), land=sq(land), z=np.where(sq(on | land), sq(pt[:, 2]), 1e9), p=sq(pt), n=sq(nrm), own=sq(grain), reach=sq(reach), edge=sq(edge) > 0, crown=sq(crown) > 0,
             sun=sun, spot=(cam.col(sun[0], sun[2]), cam.h - cam.f * sun[1] / sun[2]), tag=np.where(sq(on), sq(np.array([s.tag for s in S])[who]), -1))
    _FIELD[art] = F
    return F


def sky(T, P, F, light):
    """Pale winter blue, warmer and paler toward the low sun, which stands half behind the edge of the tall trilithon."""
    sx, sy = F['spot']
    h = F['cam'].h
    s = np.interp(YY, *zip(*P['sky']))
    T.put(YY < N, 'uk_day', whole(s, 4))
    far = np.hypot((XX - sx) * 0.55, (YY - sy - 3) * np.where(YY < sy + 3, 1.25, 0.8))
    glow = np.clip(1 - far / P['glow'], 0, 1) ** 1.3 * (0.6 + 0.4 * light) + 0.30 * np.clip((YY - h + 12) / 12, 0, 1)
    T.put((glow > 0.05) & (YY > P['calm']), 'uk_sunhaze', whole(np.clip(np.interp(s, [3, 4, 5, 6, 7, 8], [-0.8, 0, 1.0, 2.0, 2.9, 3.6]) + 5.4 * glow, 0, 8.6), 4))
    disc = np.hypot(XX - sx, YY - sy)
    T.put(disc < 2.6, 'uk_sunhaze', whole(8.4 + 1.6 * light * (disc < 2.1), 4))
    # the plain: one low swell of ground, pale with distance, and three or four round-topped trees far off
    ridge = h - 1.6 - 0.8 * np.sin((XX + 9) / 17.0)
    wood = np.full((N, N), 99.0)
    for x, w, up in P['trees']:
        wood = np.minimum(wood, ridge - up * np.sqrt(np.clip(1 - ((XX - x) / w) ** 2, 0, 1)) + 90 * (np.abs(XX - x) >= w))
    T.put(YY >= np.round(wood), 'uk_mist', 3.0)
    T.put(YY >= np.round(ridge), 'uk_mist', whole(3.6 + 2.0 * np.clip(1 - np.abs(XX - sx) / 40, 0, 1) * light, 4))


def calm(s, who):
    """Tones as broad patches: each pixel takes the middle tone of its neighbours on the same stone."""
    g = np.stack([np.where(shifted(who + 2, dx, dy) - 2 == who, np.clip(np.roll(s, (dy, dx), (0, 1)), -5, 20), s) for dx in (-1, 0, 1) for dy in (-1, 0, 1)])
    return np.median(g, 0)


def stones(T, F, light):
    """The sarsens with the sun behind them: blue violet faces with hollows, cracks and lichen, a gold edge where the sun rakes past, frost along their heads."""
    on, n, q, z, who = F['on'], F['n'], F['own'], F['z'], F['who']
    a, y = q[..., 0], q[..., 1]
    k = who + 0.0
    capped = F['tag'] > 100
    capped &= F['tag'] < 200
    facing = (n * F['sun']).sum(-1)
    haze = np.clip((z - 9) / 14, 0, 1)
    blue = F['tag'] == 200
    for i in range(1, len(BLUESTONES)):
        blue |= F['tag'] == 200 + i
    s = 2.4 + 1.3 * haze + 1.0 * n[..., 1] + 1.3 * n[..., 0] + 1.1 * (_hash(k, 0 * k, 3) - 0.5) + 0.5 * capped + 1.3 * blue
    pit = vn(a * 1.0 + 7 * k, y * 0.6 + 0.5 * a, 1.0, 5)
    s = s - 1.1 * (pit < 0.34) + 0.8 * (pit > 0.64)
    s = calm(s, who)
    slant = _hash(k, 0 * k, 8) * 1.4 - 0.7
    foot = 3.0 * _hash(k, 0 * k, 10)
    crack = np.abs(a - slant * (y - 2.2) - 0.9 * (_hash(k, 0 * k, 9) - 0.5) - 0.2 * np.sin(2.3 * y + k)) < 0.5 * z / F['cam'].f
    crack &= (y > foot) & (y < foot + 1.7) & (z < 18) & ~blue & ~capped
    s = s - 1.3 * crack
    T.put(on, 'uk_sarsen_shade', whole(s, 2))
    lichen = vn(a * 2.2 + 3 * k, y * 2.0 + 11, 1.0, 9)
    T.put(on & (lichen > 0.69) & (vn(XX + 3 * k, YY, 1.25, 17) > 0.50) & (y > 0.6) & (z < 15) & ~crack, 'uk_lichen', whole(s + 0.6, 2))
    T.put(blue, 'uk_lichen', whole(s, 2))
    squat = on & (F['tag'] == 200)                          # the near bluestone in three planes, so it is a rock and not a plinth
    if squat.any():
        left, right, head_, base = XX[squat].min(), XX[squat].max(), YY[squat].min(), YY[squat].max()
        u, v = (XX - left) / (right - left), (YY - head_) / (base - head_)
        plane = 2.5 + 1.1 * (u < 0.62 - 0.45 * v) - 1.1 * (u > 0.86 - 0.30 * v) + 1.5 * (vn(XX, YY, 1.5, 41) - 0.5)
        T.put(squat, 'uk_sarsen_shade', whole(plane, 2))
        T.put(squat & (vn(XX, YY, 1.2, 52) > 0.66) & (v > 0.2) & (v < 0.9), 'uk_lichen', whole(plane + 0.5, 2))
    over = lambda m, dx, dy: shifted(m, dx, dy)
    lid = over(capped, 0, 1) & on & ~capped                  # the dark joint where a lintel lies on its upright
    T.lift(lid, -1.4)
    seam = capped & over(capped, 1, 0) & (who != over(who + 1, 1, 0) - 1)
    T.lift(seam, -1.6)
    nearer = lambda dx, dy: (over(np.where(on, z, 1e9) + 1, dx, dy) - 1 > z + 1.2) | (over(who + 2, dx, dy) - 2 == -1)
    lit = tidy(on & (F['reach'] > 0.5) & (facing > 0.02)) & on
    rim = on & nearer(-1, 0) & (F['edge'] | (blue & F['crown'])) & ~lit
    T.put(rim, 'uk_sarsen_shade', whole(3.6 + 3.4 * light, 2))
    T.put(lit, 'uk_sarsen_shade', whole(3.6 + (3.6 + 1.6 * np.clip(facing, 0, 0.8) + 0.8 * (pit - 0.5)) * light, 2))
    head = on & nearer(0, 1) & (n[..., 1] > 0.12)
    foot = on & over(F['land'], 0, -1) & (vn(XX, YY, 1.3, 14) > 0.42) & (z < 16) & (F['tag'] < 200)      # frosted turf grown up round the feet
    top = on & (n[..., 1] > 0.6) & (F['tag'] >= 300)       # frost lies along the fallen block
    T.put(top, 'uk_frost', whole(np.where(lit, 5.4 + 2.8 * light, 4.5 + 0.8 * (pit - 0.5)), 4))
    T.put(foot, 'uk_frost', whole(3.0 + 1.2 * vn(XX, YY, 1.2, 16), 4))
    T.put(head, 'uk_frost', whole(np.where(lit | rim | F['crown'], 5.2 + 3.4 * light, 5.4), 4))


def grass(T, F, light):
    """White frosted turf: blue in the stones' shadows, pale gold where the sun comes through between them, with darker tufts and thin places."""
    on, z, p = F['land'], F['z'], F['p']
    near = np.clip((26 - z) / 18, 0, 1)
    tuft = vn(p[..., 0] * 1.5, p[..., 2] * 0.8, 1.0, 21) - 0.5
    fine = vn(XX / 1.5, YY / 0.9, 1.0, 22) - 0.5
    shade = 2.6 + (1.5 * tuft + 0.7 * fine) * (0.4 + 0.6 * near) + 1.3 * np.clip((z - 7) / 25, 0, 1)
    bright = 7.7 + (1.2 * tuft + 1.0 * fine) * near - 0.9 * np.clip((z - 24) / 20, 0, 1)
    hump = vn(p[..., 0] * 0.9 - 0.5 * p[..., 2], p[..., 2] * 0.55, 1.0, 23)                 # low humps turn a flank away from the raking light
    r = F['reach'] * light * np.where(tidy((hump < 0.27) & (z < 16)), 0.15, 1.0)
    T.put(on, 'uk_frost', whole(shade + (bright - shade) * r, 4))


def light_at(p):
    """How bright the sun is for each column at pose p: full at frame 0, then a thin cloud passes from the left and it warms again before the loop ends."""
    q = p - 3.0 * XX / N
    return 1 - 0.54 * ease((q - 7) / 8) * (1 - ease((q - 19) / 9))


def mist(im, F, p, light):
    """Thin mist lying on the grass beyond the near stones, sliding a whole number of its own lengths a loop, so that it ends where it began. Whatever stands nearer hides it."""
    t = 2 * np.pi * p / BEATS
    h = F['cam'].h
    x = 2 * np.pi * XX / N
    drift = 0.5 + 0.26 * np.sin(2 * x + t + 0.5) + 0.24 * np.sin(3 * x + t + 2.1 + 0.25 * YY)
    lift = 3.2 + 2.6 * drift
    a = np.clip(1 - np.abs(YY - (h + 1.0)) / lift, 0, 1) * np.clip((drift - 0.18) * 1.2, 0, 1) * np.clip((F['z'] - 14) / 4, 0, 1)
    a = whole(np.where(F['on'], 0.42, 0.66) * a, 8)[..., None]
    tone = colours('uk_mist', whole(6.4 + 1.6 * np.clip(1 - np.abs(XX - F['spot'][0]) / 34, 0, 1) * light, 2))
    return im * (1 - a) + tone * a


# where frost catches the sun for a moment: (column, row, pose at its brightest)
GLINTS = {True: [(16, 57, 2), (29, 47, 5), (13, 62, 29), (2, 52, 31), (23, 51, 27), (12, 62, 7), (16, 46, 0)],
          False: [(31, 58, 2), (30, 59, 5), (5, 63, 30), (28, 61, 28), (26, 62, 7), (26, 55, 0)]}

# jackdaws seen from the side: k black body and cap, w the wing's lighter edge, r the cold rim toward the sun, g the grey nape, b the short bill, l the legs. One set for each place in the queue, the far
# one first; each pose is its rows and the columns of its two legs.
JACKDAWS = (
    {'alert': (['...kk.', '..gkkb', '.wwkr.', 'kwkkr.', '..kk..'], (2, 3)),
     'ready': (['...kk.', '..gkkb', '.wwkr.', 'kwkr..'], (2, 3)),
     'hop': (['w....', 'ww.kk.', '.wgkkb', 'kkkkr.', '..kk..'], (2, 3))},
    {'peck': (['kkww..', '.kwwk.', '..kkgk', '....kb'], (2,)),
     'ready': (['...kk.', '..gkkb', 'kwwkr.', '.kkkr.'], (2, 4)),
     'hop': (['.w.....', '.ww.kk.', '.kwgkkb', 'kkkkkr.'], (2, 3))},
    {'look': (['....kk.', '...bkkg', '....kkg', '.wwwkkr', 'kkkkkr.'], (2, 4)),
     'ready': (['....kk.', '...gkkb', '.kwwkr.', 'kkwwkr.', '..kkk..'], (2, 4)),
     'hop': (['.w......', '.ww..kk.', '..wwgkkb', '.kkwkkr.', 'kkkkkkr.', '...kkk..'], (3, 4))},
)
HOPS = (3, 10)                                             # how long after the first has flown each of the others starts its hop
# the bird in the air: rows, and how far below its middle row the last one lies
FLYING = {'up': (['.w......', '.www....', '..www...', '...wwkk.', 'kkkkkgkb', 'kkwkkr..'], 1), 'level': (['.www....', '..wwwkk.', 'kkkkkgkb', 'kkwkkr..'], 1),
          'down': (['.....kk.', 'kkkkkgkb', 'kkwwwr..', '..www...', '.ww.....'], 3)}
DAW = dict(k=('uk_jackdaw', 1.2), w=('uk_jackdaw', 3.8), r=('uk_jackdaw', 5.0), g=('uk_jackdaw', 7.0), b=('uk_jackdaw', 3.0), l=('uk_jackdaw', 4.6))
RUN = (130, 101, 102)                                      # the run of lintels they sit on


def perch(F, x):
    """The row a bird's feet stand on over the lintels, at column x."""
    on = np.isin(F['tag'], RUN)[:, int(np.clip(round(x), 0, N - 1))]
    return int(np.argmax(on)) - 1


def flight(P, F, q):
    """(x, row, pose, flying left, behind the stones) of the bird in the air, q poses after it lifts off: out over the field, round, back behind the lintelled stones, and up over their far end."""
    ks = P['air']
    x, y = (float(np.interp(q, [k[0] for k in ks], [k[j] for k in ks])) for j in (1, 2))
    ahead = float(np.interp(q + 0.5, [k[0] for k in ks], [k[1] for k in ks])) - float(np.interp(q - 0.5, [k[0] for k in ks], [k[1] for k in ks]))
    return round(x), round(y), ('up', 'level', 'down', 'level')[int(q) % 4], ahead < 0, P['hide'][0] <= q < P['hide'][1]


def daws(T, art, F, p):
    """Three jackdaws in a queue along the lintels, the nearest the largest. The first flies off and round and comes down at the back; the others hop one place on, one after another; so at the end each place
    has a bird in it again, in the same pose, and the loop closes."""
    P = PLAN[art]
    seats, rest = P['seats'], P['rest']                    # from the front of the queue to the back
    last = len(seats) - 1
    T.air = None
    go, land = 4, 4 + P['air'][-1][0]
    if p < go:
        put(T, F, 'ready' if p == go - 1 else rest[0], 0, seats[0])
    elif p < land:
        T.air = flight(P, F, p - go)
    else:
        put(T, F, 'ready' if p == land else rest[last], last, seats[last])
    for i in range(1, last + 1):
        q = p - (go + HOPS[i - 1])                         # bird i hops on into the place before it
        if q < 0:
            put(T, F, 'ready' if q == -1 else rest[i], i, seats[i])
        elif q < 3:
            put(T, F, 'hop', i if q == 0 else i - 1, seats[i] + (seats[i - 1] - seats[i]) * (q + 1) / 4, 1)
        else:
            put(T, F, 'ready' if q == 3 else rest[i - 1], i - 1, seats[i - 1])


def put(T, F, pose, size, x, up=0):
    """A jackdaw of one size and pose, its tail end at column x: each leg reaches down to the stone in its own column; in a hop both feet hang clear of it."""
    rows, legs = JACKDAWS[size][pose]
    x = int(round(x))
    ground = [perch(F, x + c) for c in legs]
    under = [max(j for j, row in enumerate(rows) if row[c] != '.') - len(rows) + 1 for c in legs]      # where the body ends over each leg, from the sprite's last row
    foot = min(g - u for g, u in zip(ground, under)) - 1 - up
    T.sprite(rows, x, foot, DAW)
    for c, g, u in zip(legs, ground, under):
        for y in range(foot + u + 1, foot + u + 2 if up else g + 1):
            T.dot(x + c, y, *DAW['l'])


def scene(art, p):
    P, F = PLAN[art], field(art)
    T = Tones()
    light = light_at(p)
    sky(T, P, F, light)
    grass(T, F, light)
    stones(T, F, light)
    for x, y, at in GLINTS[art]:
        away = min((p - at) % BEATS, (at - p) % BEATS)
        if away < 2 and F['reach'][y, x] == 1:
            T.dot(x, y, 'uk_frost', (10, 9)[away])
    im = np.zeros((N, N, 3))
    T.lay(im)
    im = mist(im, F, p, light)
    B = Tones()
    daws(B, art, F, p)
    if B.air:
        x, y, pose, left, hidden = B.air
        A = Tones()
        rows, below = FLYING[pose]
        A.sprite(rows, x, y + below, DAW, flip=left)
        run = np.maximum.accumulate(np.isin(F['tag'], RUN), 0)          # behind the lintelled stones it stays out of sight, their narrow gaps included: a scrap of wing there is only a blot
        show = (A.step >= 0) & (B.step < 0) & ~(hidden & (F['on'] | run))
        show &= not hidden or show.sum() >= 8          # the last few pixels of it going in are a blot too
        a = np.zeros((N, N, 3))
        A.lay(a)
        im[show] = a[show]
    b = np.zeros((N, N, 3))
    B.lay(b)
    im[B.step >= 0] = b[B.step >= 0]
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'morning')


if __name__ == '__main__':
    skies = {'winter morning': [(y, pk.shade('uk_day', s)) for y, s in PLAN[False]['sky'][:2]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
