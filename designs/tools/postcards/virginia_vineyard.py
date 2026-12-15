"""virginia-vineyard: Vineyard in Bud, in the Virginia series.

The picture. Just after sunrise in April on a vineyard hill near Charlottesville. A few bold rows of vines in first leaf
sweep from the near grass up over the brow of the hill. The sun is low on the right, so each row is gold on that side and
cool blue-green on the other, and lays a scalloped shadow on the grass between. Dark trunks stand under the leaves of the
near rows. Two frost fans, tall steel towers with one long two-bladed rotor each, turn over the vines. Behind the hill lie
a hazy wood with a redbud or two, thin mist and three layers of the Blue Ridge, the farthest edged with the first sun.

The story, once a loop (48 frames at 200 ms), on the series' three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Two ewes graze in the grass between two rows, a lamb beside the near
one. The lamb turns, trots across and slips under the vines; the ewe lifts her head and looks while the leaves stir where
it went. Then it trots back to where it began and she grazes again. Meanwhile the fans turn, mist slides through the
valley and one soft breath of air crosses the rows. Frame 0: the lamb beside the ewe.

The face. The same hill, lower: the ridges keep below the date, the large fan stands in the right-hand column and the
small one in the left. Nothing at x 10-54 above row 28 moves.

How it is made. `Land` is a small landscape in metres: a hill, and rows of vines that follow a bent line across it
(`across`). One ray at a time finds the ground, the leaves or a trunk, and each pixel takes the one most of its rays find,
so rows cover each other and bend over the brow as real ones do. `leaves` then sets single young leaves along the near
rows. Tones are kept as ramp steps, so the breeze (`stir`) moves along the leaves' own ramp. `stand` hides an animal
behind any vine nearer than its feet. The rotors turn 22.5 degrees a pose from an angle that never comes out level or
upright on the tower.

Text, sky, ridge, redbud, bark and white ramps and the small helpers are the series' own, from virginia_bluebells.py.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'virginia-vineyard'
FRAMES, SPEED = 48, 200
META = {"title": "Vineyard in Bud", "category": "nature",
        "description": "Rows of vines in first leaf sweep over a hill below the Blue Ridge at dawn, frost fans turning "
                       "and sheep grazing between the rows. #virginia #vineyard #pixelart"}
# the series' pair: a deep leaf-green clock and a dark redbud date, on the pale sky
TEXT = ('#083624', '#600840')

pk.register_ramps({
    'va_sky': pk.make_ramp(['#34408C', '#5674C4', '#86ACE4', '#B8D2F0', '#D8D8F0', '#FADADC', '#FFDDB4', '#FFF0CC']),
    'va_ridge': pk.make_ramp(['#22306E', '#3C5298', '#6480BE', '#94ACDA', '#C2CCEA', '#EADCE8', '#FFE6D2']),
    'va_bark': pk.make_ramp(['#30243A', '#5E4848', '#8A7E5C', '#A9B08A', '#DCDABE', '#FCF7E4']),
    'va_white': pk.make_ramp(['#4C5284', '#7E88B8', '#B0BADC', '#DCE0EE', '#F8F0E6', '#FFFCF2']),
    'va_redbud': pk.make_ramp(['#4E1650', '#8C2A78', '#C84A9C', '#EC7CB8', '#FAB2D2', '#FFE2EC']),
    # the valley's wood in new leaf, through haze
    'va_vineyard_wood': pk.make_ramp(['#1E4A68', '#2E6878', '#4C8C88', '#84B494', '#C0D8A8']),
    # the frost fans' steel: slate (0-2), lilac (4-6), cream (8-10)
    'va_vineyard_steel': pk.make_ramp(['#2A2E58', '#4A5484', '#8A94BC', '#CCD0E2', '#FFF4E0']),
    # vines in first leaf: blue-green shade (0-3), leaf (4-6), low sun through new leaves (7-10)
    'va_vineyard_leaf': pk.make_ramp(['#123C58', '#1C5C60', '#2E8058', '#78AE3C', '#C8D648', '#FFF08C']),
    # the grass between: rime in the shade (0-4), dew (5-6), low sun (7-10)
    'va_vineyard_grass': pk.make_ramp(['#1E5664', '#2E7666', '#4A9666', '#70B25A', '#AACE5C', '#E6E288']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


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
SUN = (0.80, -0.60)                   # toward the sun: low on the right, over the river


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a breath of air, a lamp, a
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
            im[on] = colours(name, whole(s, 2))[on]



# ---- the hill and its rows, as a small landscape in metres

class Land:
    """A hill planted with rows: x to the right, y away from us, heights in metres. Each ray finds the ground, a vine's
    leaves or a trunk; a pixel takes whichever most of its rays find."""
    SUB = 4

    def __init__(self, P):
        self.P = P
        self.render()

    def ground(self, x, y):
        P = self.P
        z = 0 * x
        for hx, hy, rx, ry, h in P['hills']:
            z = z + h * np.exp(-((x - hx) / rx) ** 2 - ((y - hy) / ry) ** 2)
        return z

    def across(self, x, y):
        """Which row a place is nearest, and how far it lies from that row's middle (positive: the sunny side)."""
        P = self.P
        a, b, c = P['rows']
        u = (x * math.cos(a) + y * math.sin(a) + b * (y / 40.0) ** 2) / P['gap'] + c
        n = np.round(u)
        return n, (u - n) * P['gap']

    def render(self):
        P, S = self.P, self.SUB
        n = N * S
        py, px = np.mgrid[0:n, 0:n].astype(float)
        sx, sy = (px + 0.5) / S, (py + 0.5) / S
        f = P['focal']
        ez = P['eye'] + float(self.ground(np.array(0.0), np.array(0.0)))
        dx, dz = (sx - P['centre']) / f, (P['horizon'] - sy) / f
        t = np.full((n, n), P['near'])
        kind = np.zeros((n, n), int)          # 0 sky, 1 ground, 2 leaf, 3 trunk
        prev = t.copy()
        for _ in range(900):
            go = (kind == 0) & (t < 130)
            if not go.any():
                break
            x, y, z = dx * t, t, ez + dz * t
            g = self.ground(x, y)
            h = z - g
            hit = np.where(h <= 0, 1, 0)
            row, off = self.across(x, y)
            s = y / P['vine'] + 0.37 * row
            bush = np.cos(math.pi * (s - np.round(s))) ** 0.8          # 1 at each vine's middle, 0 between two vines
            rag = vn(y * 1.9 + 7 * row, row, 1.0, 5)
            top = P['tall'] * (0.66 + 0.24 * bush + 0.30 * rag)
            under = P['tall'] * (0.62 - 0.20 * bush + 0.14 * (rag - 0.5))
            wide = P['wide'] * (0.45 + 0.55 * bush + 0.3 * (vn(y * 1.6, row, 1.0, 12) - 0.5))
            ok = (row >= P['span'][0]) & (row <= P['span'][1]) & (y > P['start'])
            leaf = ok & (h > under) & (h < top) & (np.abs(off) < wide)
            trunk = ok & (h > 0) & (h <= under + 0.2) & (np.abs(s - np.round(s)) * P['vine'] < 0.05 + 0.003 * y) \
                & (np.abs(off) < 0.06 + 0.004 * y) & (y < 34)
            hit = np.where(leaf, 2, np.where(trunk, 3, hit))
            kind = np.where(go, hit, kind)
            t = np.where(go & (kind == 0), t + 0.02 + 0.0045 * t, t)
        x, y, z = dx * t, t, ez + dz * t
        row, off = self.across(x, y)
        h = z - self.ground(x, y)
        self.floor = self.bare(dx, dz, ez)
        # tones per ray
        e = 0.3
        gx = (self.ground(x + e, y) - self.ground(x - e, y)) / (2 * e)
        lit = 0.45 * np.clip(-gx * 4, -1, 1)
        far = np.clip(y / 60, 0, 1)
        leaf = np.where(off > 0.1, 7.6, 2.6) + 1.6 * np.clip((h / P['tall'] - 0.55) / 0.45, -0.5, 1)
        s = y / P['vine'] + 0.37 * row
        bush = np.cos(math.pi * (s - np.round(s)))
        leaf = leaf + 1.5 * (bush - 0.75) * np.clip(1.4 - y / 40, 0.3, 1)
        leaf = leaf + 3.0 * (vn(y * 2.6 + 5 * row, h * 3.0 + row, 1.0, 21) - 0.5) * np.clip(1.3 - y / 40, 0.2, 1) + lit
        s = (y + 0.8) / P['vine'] + 0.37 * row
        long = P['shade'] * (0.72 + 0.42 * np.cos(math.pi * (s - np.round(s))) + 0.3 * (vn(y * 2, row, 1.0, 41) - 0.5))
        shade = (off < 0) & (off > -long)
        grass = np.where(shade, 2.2, 6.6) + lit + 1.6 * (vn(off * 1.6, y * 0.8, 1.0, 31) - 0.5) + 0.8 * far
        tone = np.where(kind == 1, grass, np.where(kind == 2, leaf, 1.0))
        # one thing to a pixel
        K = kind.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, -1)
        T = tone.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, -1)
        D = t.reshape(N, S, N, S).transpose(0, 2, 1, 3).reshape(N, N, -1)
        count = np.stack([(K == k).sum(-1) for k in range(4)], -1).astype(float)
        count[..., 3] *= 1.5
        self.kind = count.argmax(-1)
        mine = K == self.kind[..., None]
        self.tone = (T * mine).sum(-1) / np.maximum(1, mine.sum(-1))
        self.depth = np.where(self.kind == 0, 999, (D * mine).sum(-1) / np.maximum(1, mine.sum(-1)))

    def bare(self, dx, dz, ez):
        """How far away the bare ground is at each pixel, the rows left out: where an animal standing there would be."""
        k = self.SUB
        dx, dz = dx[k // 2::k, k // 2::k], dz[k // 2::k, k // 2::k]
        t = np.full((N, N), self.P['near'])
        for _ in range(900):
            t = np.where((t < 130) & (ez + dz * t > self.ground(dx * t, t)), t + 0.02 + 0.0045 * t, t)
        return t


def at(L, x, y, h):
    """Where a place in metres falls on the panel: column, row, and pixels to a metre."""
    P = L.P
    ez = P['eye'] + float(L.ground(np.array(0.0), np.array(0.0)))
    z = float(L.ground(np.array(float(x)), np.array(float(y)))) + h
    return P['centre'] + P['focal'] * x / y, P['horizon'] - P['focal'] * (z - ez) / y, P['focal'] / y


def leaves(T, L, seed=3):
    """First leaves along the rows near us: single small leaves on their shoots, gold on the sun's side and mid-green on
    the cool one, with a dark gap beside the larger ones. Placed in metres along each row, the farthest first."""
    P = L.P
    a, b, c = P['rows']
    rnd = np.random.RandomState(seed)
    out = []
    for row in range(P['span'][0], P['span'][1] + 1):
        y = P['start'] + 0.5
        while y < 30:
            for _ in range(3):
                off, h, d = rnd.uniform(-0.7, 0.7), rnd.uniform(0.45, 1.02), rnd.uniform(-0.2, 0.2)
                yy = y + d
                x = ((row - c) * P['gap'] + off - b * (yy / 40.0) ** 2 - yy * math.sin(a)) / math.cos(a)
                out.append((yy, x, off, h * P['tall'], rnd.rand()))
            y += 0.34 + 0.012 * y
    for y, x, off, h, pick in sorted(out, reverse=True):
        px, py, size = at(L, x, y, h)
        ix, iy = int(round(px)), int(round(py))
        if not (0 <= ix < N and 0 <= iy < N) or L.depth[iy, ix] < y - 0.9:
            continue
        sun = off > -0.1
        if sun and L.kind[iy, ix] != 2 and h < 0.8 * P['tall']:
            continue
        hi, mid, low = ((9.6, 8.0, 5.2) if sun else (6.2, 4.6, 1.6))
        hi += 1.2 * (pick - 0.5)
        way = 1 if pick > 0.5 else -1
        if size > 4.6:
            for dx, dy, t in ((0, 0, hi), (way, 0, mid), (0, 1, mid), (way, 1, low), (way, -1, hi if pick > 0.75 else None)):
                if t is not None:
                    T.dot(ix + dx, iy + dy, 'va_vineyard_leaf', t)
        elif size > 2.6:
            T.dot(ix, iy, 'va_vineyard_leaf', hi)
            T.dot(ix + way, iy + 1, 'va_vineyard_leaf', mid if pick > 0.3 else low)
        elif pick > 0.6:
            T.dot(ix, iy, 'va_vineyard_leaf', hi)


# ---- sky and the Blue Ridge

def sky(P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, r = P['warm']
    s = s + 1.8 * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.4 * r)) ** 2)
    return colours('va_sky', whole(s, 3))


def ridges(im, P):
    """The Blue Ridge, far to near: each ridge one flat blue, with the first sun on the far crests."""
    for i, (line, tone, rim) in enumerate(P['ridges']):
        top = np.round(curve(line, XX))
        on = YY >= top
        im[on] = colours('va_ridge', tone + 0 * XX)[on]
        if rim:
            sun = YY == top
            im[sun] = colours('va_ridge', rim + 0 * XX)[sun]


def woods(im, P):
    """The wood in the valley behind the hill: rounded crowns in new leaf, hazy, with a few redbuds."""
    for line, tone, seed in P['woods']:
        top = np.round(curve(line, XX) - 2.0 * np.abs(np.sin(XX / 4.6 * math.pi / 1.6 + 2.6 * vn(XX, 0 * XX, 6, seed))))
        on = YY >= top
        s = tone + 1.5 * (vn(XX - 0.7 * YY, YY, 2.6, seed + 2) - 0.5) + 1.0 * (YY <= top + 1)
        im[on] = colours('va_vineyard_wood', whole(s, 2))[on]
    for x, y, r in P['redbuds']:
        ball = np.hypot(XX - x, 1.25 * (YY - y)) < r * (0.8 + 0.4 * _hash(XX, YY, 3))
        im[ball] = colours('va_redbud', whole(5.6 + 1.5 * ((XX - x) - (YY - y)) / r, 2))[ball]


# ---- the sheep

SHEEP = {'w': ('va_white', 8.4), 'l': ('va_white', 10), 's': ('va_white', 5.2), 'u': ('va_white', 2.6),
         'k': ('va_bark', 0.6), 'e': ('va_bark', 2.4), 'g': ('va_bark', 1.4)}
EWE = {'graze': ['...wwwwl...',
                 '..swwwwwwl.',
                 '..swwwwwwl.',
                 '.essswwwws.',
                 'kkk.uuuuu..',
                 'kk..g..g...',
                 '....g..g...'],
       'chew': ['...wwwwl...',
                '..swwwwwwl.',
                '..swwwwwwl.',
                '.essswwwws.',
                '.kk.uuuuu..',
                'kk..g..g...',
                '....g..g...'],
       'up': ['..e........',
              'kkk........',
              '.kkwwwwwl..',
              '..swwwwwwl.',
              '..swwwwwwl.',
              '..ssswwwws.',
              '....uuuuu..',
              '....g..g...',
              '....g..g...']}
SMALL = {'graze': ['..wwwl.', '.swwwwl', 'esswwws', 'kk.uuu.', 'k..g.g.'],
         'up': ['.e.....', 'kkwwwl.', '.swwwwl', '.ssswws', '...uuu.', '...g.g.']}
LAMB = {'stand': ['.e....', 'kkwwl.', '.swwwl', '.s.uu.', '.g..g.'],
        'a': ['.e....', 'kkwwl.', '.swwwl', '..ugu.', '..gg..'],
        'b': ['.e....', 'kkwwl.', '.swwwl', '.gu.ug', 'g....g']}


def stand(im, L, rows, x, foot, flip=False):
    """An animal on the grass, its first column at x and its feet on row `foot`; nearer vines hide it. A low sun from the
    right lays its shadow to the left."""
    rows = [r[::-1] for r in rows] if flip else rows
    wide = len(rows[0])
    far = L.floor[min(N - 1, foot), int(np.clip(x + wide // 2, 0, N - 1))]
    free = (L.kind < 2) | (L.depth > far + 0.25)
    body = [(foot - len(rows) + 1 + j, x + i) for j, row in enumerate(rows) for i, ch in enumerate(row) if ch in SHEEP]
    if sum(q[0] < N and 0 <= q[1] < N and bool(free[q]) for q in body) < 0.85 * len(body):
        return                        # partly hidden: no scraps between the leaves
    for i in range(-3, wide - 1):
        q = (foot + (i < 0), x + i)
        if 0 <= q[0] < N and 0 <= q[1] < N and L.kind[q] == 1:
            im[q] = colours('va_vineyard_grass', np.array([1.6]))[0]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            px, py = x + i, foot - len(rows) + 1 + j
            if ch in SHEEP and 0 <= px < N and 0 <= py < N and free[py, px]:
                name, step = SHEEP[ch]
                im[py, px] = arr(ramp(name, step))


# ---- the frost fans

def fan(im, hub, foot, reach, turn, wide=1.3, tower=2):
    """A frost fan: a steel tower and one long two-bladed rotor on its head, seen a little from the side. turn: in
    half-turns. The rotor's middle is level with the tower's top, so that the two never cross; a faint
    trail behind each blade shows that it turns."""
    x, y = hub
    for r in range(int(y), foot + 1):
        for i in range(tower):
            im[r, int(x) - tower + i] = arr(ramp('va_vineyard_steel', 1.6 if i == 0 else 5.6))
    k = 6
    g = (np.arange(N * k) + 0.5) / k
    gx, gy = np.meshgrid(g, g)
    u, v = (gx - x) / 0.84, gy - (y + 0.5)
    for back, strong in ((0.36, 0.22), (0.18, 0.40), (0.0, 1.0)):
        a = math.pi * (turn + 5 / 16) - back
        along, side = u * math.cos(a) + v * math.sin(a), -u * math.sin(a) + v * math.cos(a)
        on = (np.abs(along) < reach) & (np.abs(side) < wide / 2 * (1.3 - 0.5 * np.abs(along) / reach))
        c = on.reshape(N, k, N, k).mean((1, 3))
        c = strong * np.clip(np.round(c * 1.5 * 4) / 4, 0, 1)[..., None]
        im[:] = im * (1 - c) + arr(ramp('va_vineyard_steel', 0.6)) * c
    im[int(y), int(x) - 1] = arr(ramp('va_vineyard_steel', 7.0 if tower > 1 else 3.0))


# ---- the story

def lamb_at(p, path):
    """The lamb at pose p: (pose, column, foot row, facing right), or None while it is behind the vines."""
    n = len(path) - 1
    if p <= 4 or p >= 28:
        return 'stand', *path[0], False
    if p == 5:
        return 'stand', *path[0], True
    if p <= 5 + n:
        return 'ab'[p % 2], *path[p - 5], True
    if 28 - n <= p:
        return 'ab'[p % 2], *path[28 - p], False
    return None


def stir(p, spot):
    """The leaves' movement at pose p, in ramp steps: the fans' slow breath, one soft band that crosses the rows once a
    loop, and a small stir where the lamb is."""
    d = (XX + 0.5 * (YY - 40) - (-30 + 5.6 * p)) / 22.0
    air = 1.2 * np.where(np.abs(d) < 1, 0.5 + 0.5 * np.cos(np.pi * d), 0.0)
    here = ease((p - 10) / 4.0) * ease((24 - p) / 4.0)
    return air + 1.6 * here * np.exp(-((XX - spot[0]) / 6.0) ** 2 - ((YY - spot[1]) / 5.0) ** 2)


def mist(im, row, deep, p, strength):
    """Thin mist in the valley behind the hill, drifting one panel's width a loop."""
    u = 2 * math.pi * (XX / 64.0 - p / BEATS)
    r = row + 1.2 * np.sin(u)
    m = strength * (0.75 + 0.25 * np.sin(u + 2)) * ease(1 - np.abs(YY - r) / deep)
    m = whole(m, 8)[..., None]
    im[:] = im * (1 - m) + arr(ramp('va_sky', 5.4)) * m


# ---- the plan

PLAN = {
    True: dict(
        land=dict(eye=7, horizon=23, centre=32, focal=60, near=5.0, gap=6.2, tall=2.2, wide=0.75, shade=2.3,
                  rows=(0.7, -14, 0.3), span=(-9, 9), start=5.0, vine=2.3, hills=[(14, 40, 30, 18, 7.0)]),
        sky=[(0, 2.6), (5, 3.4), (11, 5.2), (17, 7.4)], warm=(46, 15, 22),
        ridges=[([(0, 11.8), (8, 10.2), (15, 11.2), (24, 8.6), (31, 7.8), (38, 10), (46, 9.4), (55, 11.6), (64, 10.6)], 5.4, 8.8),
                ([(0, 15.4), (10, 13.8), (24, 16.4), (36, 14.8), (48, 16.2), (64, 13.8)], 4.1, 0),
                ([(0, 19.4), (14, 18.2), (30, 20.4), (46, 19.4), (64, 18)], 2.7, 0)],
        woods=[([(0, 25), (20, 26), (40, 25), (64, 25)], 3.6, 5)], redbuds=[(4, 26, 1.8), (26, 26, 1.6)], mist=(22.5, 3.0),
        fans=[((13, 11), 35, 8.6, 1.4, 2), ((54, 8), 26, 4.8, 1.1, 1)],
        sheep=[('small', 23, 37, True), ('ewe', 25, 50, False)],
        lamb=[(38, 57), (41, 56), (44, 54), (47, 52), (50, 50), (53, 48)], spot=(55, 46)),
    False: dict(
        land=dict(eye=7, horizon=34, centre=30, focal=54, near=5.0, gap=6.2, tall=2.2, wide=0.75, shade=2.3,
                  rows=(0.7, -14, 0.3), span=(-9, 9), start=5.0, vine=2.3, hills=[(14, 40, 30, 18, 6.4)]),
        sky=[(0, 2.5), (8, 2.7), (18, 4.0), (27, 6.6)], warm=(40, 27, 22),
        ridges=[([(0, 28.6), (9, 27.4), (17, 28.6), (27, 27), (35, 28.6), (46, 27.4), (55, 29.2), (64, 28)], 5.4, 8.8),
                ([(0, 31.4), (12, 30), (26, 32), (40, 30.6), (52, 32), (64, 30)], 4.1, 0),
                ([(0, 34), (14, 33.2), (30, 34.6), (46, 33.8), (64, 33)], 2.7, 0)],
        woods=[([(0, 38), (20, 38.4), (40, 37), (64, 37)], 3.6, 5)], redbuds=[(11, 38, 1.8), (25, 38, 1.4)], mist=(36, 2.6),
        fans=[((60, 18), 39, 4.2, 1.2, 2), ((5, 27), 39, 3.4, 1.0, 1)],
        sheep=[('small', 20, 45, True), ('ewe', 25, 58, False)],
        lamb=[(38, 62), (41, 62), (44, 62), (47, 62), (50, 61), (53, 60)], spot=(56, 54)),
}
_STILL = {}
TURNS = 4                             # half-turns of the rotors a loop: 22.5 degrees a pose, never level or upright


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        L = Land(P['land'])
        im = sky(P)
        ridges(im, P)
        T = Tones()
        T.put(L.kind == 1, 'va_vineyard_grass', whole(L.tone, 2))
        T.put(L.kind == 2, 'va_vineyard_leaf', whole(L.tone, 2))
        T.put(L.kind == 3, 'va_bark', 0.8)
        leaves(T, L)
        _STILL[art] = im, L, T
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    back, L, T = still(art)
    im = back.copy()
    mist(im, *P['mist'], p, 0.6)
    woods(im, P)
    fans = [(f, TURNS * p / BEATS + q) for f, q in zip(P['fans'], (0.0, 0.375))]
    hub, foot, reach, wide, tower = fans[1][0]
    fan(im, hub, foot, reach, fans[1][1], wide, tower)
    T.lay(im, stir(p, P['spot']), ('va_vineyard_leaf',))
    hub, foot, reach, wide, tower = fans[0][0]
    fan(im, hub, foot, reach, fans[0][1], wide, tower)
    for kind, x, foot, right in P['sheep']:
        if kind == 'small':
            stand(im, L, SMALL['up' if 21 <= p <= 26 else 'graze'], x, foot, right)
        else:
            stand(im, L, EWE['up' if 11 <= p <= 22 else 'chew' if p in (3, 4, 7, 8, 26, 27) else 'graze'], x, foot, right)
    q = lamb_at(p, P['lamb'])
    if q:
        stand(im, L, LAMB[q[0]], *q[1:])
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'vineyard')


if __name__ == '__main__':
    skies = {'dawn': [(y, ramp('va_sky', s)) for y, s in PLAN[False]['sky']]}
    keep = {hexc(c) for c in sky(PLAN[False])[0:27, 32]} | {ramp(*SHEEP[c]) for c in sorted(SHEEP)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
