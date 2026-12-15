"""multnomah-falls: Multnomah Falls, in the Oregon series.

The picture. A clear gold evening in late May at the foot of the falls. One very tall, thin white leap drops from a notch in the wooded rim down a dark, curved wall
of wet basalt, green-black under its moss, into a pool we cannot see, where lilac mist stands. Below that and to the right a small pale concrete footbridge crosses the
gap between two mossy shoulders on one slim, shallow arch. Under it, further right again, the short, wider lower leap falls into a dark blue pool. The last sun touches
the top of the wall and the fall's brink. Vine maple leaves and a sword fern hang close to us in the lower right corner.

The bridge is arched, stands clear below the upper fall's foot with mist and dark rock between, and reaches out to one side of it, so the two never make a cross.

Something alive, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: two walkers stand on the bridge, one in a red-orange jacket and one in a
yellow one. They walk seven pixels toward the fall and stop, and the first points up. A soft swell of mist leaves the fall's foot, rolls over the bridge and thins out,
and the two walk back to where they began. The water slides down in whole steps of two pixels all the while.

How it is drawn. `slabs` breaks the basalt into long leaning slabs; `cliff` adds the evening light and the ledges; `buttress` is a near shoulder of rock with many small
tufts of moss and brush; `bridge` follows `deck`, one shallow curve; `fall` is a few threads of fixed unlike tones with soft edges; `lay_mist` colours spray by its thickness,
violet-blue where it is thin, so that it stays clean over dark rock.

The face. The same place: the wall stands in the left column with the fall at x 3-8, and its rim drops away to the right below row 28, so plain evening sky lies behind
the text. Nothing at x 10-54 above row 28 changes.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'multnomah-falls'
FRAMES, SPEED = 48, 200
META = {"title": "Multnomah Falls", "category": "nature",
        "description": "Multnomah Falls drops in two leaps past its small arched footbridge, between ferns and wet dark rock. Two walkers stop "
                       "on the bridge to look up. #oregon #waterfall #pixelart"}
# the series' day and sunset pair, dark on pale: a marionberry clock and a lake-blue date
TEXT = ('#4C0A2C', '#06325A')

# The series' ramps used here (from gorge_wildflowers.py) and the place's own (or_falls_*), 11 steps, shadow to light.
pk.register_ramps({
    # day to evening sky: clear blue (0-1), soft blue (2-3), pale blue (4-5), cream (6), clear gold (7-8), pale gold (9-10)
    'or_sky': pk.make_ramp(['#4C90CA', '#84BAE2', '#BCDAEA', '#F0E2CC', '#FFD48A', '#FFF0BC']),
    # river and lake: deep blue (0-2), lake blue (3-4), clear blue (5-6), silver (7), gold shine (8-10)
    'or_river': pk.make_ramp(['#0E2858', '#18528E', '#3484BE', '#7CB6DA', '#E6D8C0', '#FFE294']),
    # fir, pine and cedar: blue shade (0-2), deep evergreen (3-5), lit needles (6-7), evening gold (8-10)
    'or_fir': pk.make_ramp(['#0A1E38', '#0D3A48', '#185844', '#3E7C3E', '#92A63E', '#F4D468']),
    # meadow and new leaf: blue-green shade (0-2), leaf (3-5), new leaf (6-7), light through it (8-10)
    'or_meadow': pk.make_ramp(['#123E4C', '#1C6A4C', '#48983A', '#94BE3A', '#DCDA56', '#FFF2A0']),
    # mist, spray, haze on far hills: blue (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'or_mist': pk.make_ramp(['#44699E', '#6A8EC2', '#94ACD8', '#BEC4E4', '#EADCE0', '#FFF2DA']),
    # wet basalt under moss: ink blue (0-1), green-black (2-3), dark moss (4-5), grey-green (6-7), evening gold (8-10)
    'or_falls_wall': pk.make_ramp(['#0E1A38', '#163042', '#26484C', '#466A58', '#A08E58', '#F6CE7C']),
    # the bridge's old concrete: violet shade (0-3), lilac-grey (4-5), pale stone (6-8), evening light (9-10)
    # spray over dark rock: violet-blue where it is thin (0-3), lilac (4-6), rose cream where it is thick (7-10)
    'or_falls_spray': pk.make_ramp(['#3A4A90', '#6672C0', '#9A9ADE', '#C8C0EE', '#ECDCEC', '#FFF2E0']),
    'or_falls_bridge': pk.make_ramp(['#24264A', '#4C4C74', '#8680A0', '#C2B8C4', '#EEDFCC', '#FFF2D4']),
})
FINE = ('or_sky',)                     # laid in quarter steps; the other ramps in half steps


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
SUN = (0.90, -0.44)                   # toward the sun: low on the right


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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def sky(T, stops, warm=None, clouds=(), ramp='or_sky'):
    """The sky: stops of (row, step of the ramp); warm: (x, row, reach, lift) round the sun; clouds: (x, row, half length,
    depth), long thin drifts lit along their lower edge."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if warm:
        x, y, r, up = warm
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(clouds):
        u = (XX - cx) / half
        y0 = cy - 0.06 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.6 + 0.8 * vn(XX, 0 * XX, 5, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 1.2 + 1.2 * (YY >= np.round(y0)), s)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 9.8), 4))


def oaks(T, crowns, ramp='or_fir', seed=0):
    """Small round crowns of oak and brush seen from above, far ones first: (column, foot row, half width, half height, step), lit on the sun's side over a
    dark foot."""
    for i, (x, foot, rx, ry, step) in enumerate(crowns):
        ux, uy = (XX - x) / rx, (YY - foot + ry) / ry
        on = np.hypot(ux, uy) < 0.86 + 0.5 * (vn(XX, YY, 1.6, seed + i) - 0.5)
        s = step + 2.2 * (ux * SUN[0] + uy * SUN[1]) + 1.2 * (vn(XX, YY, 1.5, seed + 30 + i) - 0.5)
        T.put(on & (YY <= foot), ramp, whole(np.clip(s, 1, 8)))


def lay_mist(im, bank, most=1.0):
    """Lay spray over a picture: violet-blue where it is thin, so that it never greys over dark rock, lilac to cream where it is thick."""
    amount, tone = bank
    step = whole(np.clip(tone * (0.35 + 0.75 * amount), 0, 10), 2)
    a = (amount * most)[..., None]
    im[:] = im * (1 - a) + colours('or_falls_spray', step) * a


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


def figure(im, rows, x, foot, ink, flip=False):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


# ---- the place

def slabs(T, on, y, xf, tone, seed, wide=3.1, grain=2.3):
    """Wet basalt: long leaning slabs of one tone each with slanting breaks at unlike heights. y: rows below the rim; xf: the column they lean away from;
    tone: a step of or_falls_wall, a number or an array."""
    u = (XX - xf) * (1 - 0.004 * y) / wide + 1.1 * (vn(XX, YY, 7.0, seed) - 0.5)
    c = np.floor(u)
    v = y + 1.8 * (u - c) * np.where(_hash(c, 2, seed) > 0.5, 1, -1) + 30 * _hash(c, 1, seed)
    long = 6 + 8 * _hash(c, 3, seed)
    n = np.floor(v / long)
    s = tone + grain * (_hash(c, n, seed + 1) - 0.5) + 0.8 * (v - n * long < 1) * (_hash(c, n, seed + 2) > 0.4)
    T.put(on, 'or_falls_wall', whole(np.clip(s, 0.4, 9.4), 2))


def cliff(T, P):
    """The curved wall of wet basalt under its rim, gold at the top where the sun still reaches, darkest beside the water, with broken mossy ledges."""
    rim, xf = np.round(curve(P['rim'], XX)), P['fall'][0][0][1]
    y = YY - rim
    sunny = np.interp(XX, *zip(*P['sunny']))                # the share of evening light each column's top gets
    reach = P['gold'] * (0.5 + 1.0 * vn(XX, 0 * XX, 2.6, 5))
    tone = P['tone'] - 1.2 * np.exp(-np.abs(XX - xf) / 4.0) + 6.4 * sunny * np.clip(1 - y / reach, 0, 1) ** 0.7
    slabs(T, y >= 0, np.maximum(y, 0), xf, tone, 21, grain=2.9)
    for x0, x1, r0, r1, deep in P['ledges']:                # moss hangs from each ledge in uneven tongues, with bare rock between
        top = np.round(r0 + (r1 - r0) * (XX - x0) / (x1 - x0) + 2.0 * (vn(XX, 0 * XX, 2.6, x0 + 7) - 0.5))
        d = YY - top
        hang = deep * (2.2 * vn(XX, 0 * XX, 1.9, x0 + 31) - 0.55)
        T.put((XX >= x0) & (XX <= x1) & (d >= 0) & (d < hang) & (y >= 1), 'or_fir', whole(np.clip(5.4 - 0.8 * d + 0.8 * (vn(XX, YY, 1.5, 8) - 0.5), 2.4, 6.4)))


# firs of the rim, by hand: a the lit side, b the dark one
FIRS = [['..a..', '..a..', '.ab..', '..ab.', '.abb.', 'aabb.', '.aabb', 'aabbb', '.abb.'],
        ['..a.', '..b.', '.ab.', '.abb', 'aab.', '.abb', 'aabb'],
        ['.b..', '.ab.', 'ab..', '.abb', 'aabb'],
        ['..b...', '..a...', '..ab..', '.aab..', '..abb.', '.aab..', 'aabbb.', '.aabbb', 'aaabb.', '.aabbb']]


def rim_firs(T, P):
    """The firs on the rim, placed by hand: (drawing, column of its left edge, flip), each standing on the rim."""
    for kind, x, flip in P['firs']:
        rows = FIRS[kind]
        foot = int(round(float(curve(P['rim'], min(N - 1, max(0, x + 2)))))) + 1
        T.sprite(rows, x, foot, {'a': ('or_fir', 4.4), 'b': ('or_fir', 2.4)}, flip=flip)


def buttress(T, B):
    """One near shoulder of mossy rock inside its hand-laid outline: dark slabs, then many small tufts of moss, fern and brush, far ones first, thick and lit along
    its top, thin and dark toward the water."""
    on = poly(B['shape'])
    xs, ys = [q[0] for q in B['shape']], [q[1] for q in B['shape']]
    slabs(T, on, YY - min(ys), B['x'], B['step'], B['seed'], 3.6, 2.0)
    rnd = np.random.RandomState(B['seed'])
    tufts = []
    for y in np.arange(min(ys), N + 2, 2.3):
        for x in np.arange(max(0, min(xs)), min(N, max(xs)) + 2, 2.7):
            px, py = x + rnd.uniform(-1.2, 1.2), y + rnd.uniform(-1.0, 1.0)
            size, grow, tint = rnd.uniform(1.3, 2.7), rnd.rand(), rnd.uniform(-0.8, 0.8)
            i, j = int(np.clip(round(px), 0, N - 1)), int(np.clip(round(py), 0, N - 1))
            if not on[j, i]:
                continue
            column = np.where(on[:, i])[0]
            deep = py - column[0]
            if grow < 1.0 - 0.032 * deep:
                tufts.append((py, px, size, max(2.0, 4.9 - 0.15 * deep) + tint, grow))
    for py, px, size, s, grow in sorted(tufts):
        kind = 'or_meadow' if grow < 0.2 else 'or_fir'
        oaks(T, [(px, round(py + 1), size, size * 0.72, s - 0.6 * (kind == 'or_meadow'))], ramp=kind, seed=int(px * 7 + py))


def deck(P, x):
    """The row of the bridge's deck at column x."""
    a, b, row, rise = P['deck']
    t = (x - (a + b) / 2) / ((b - a) / 2)
    return int(round(row - rise * (1 - t * t)))


def bridge(T, P):
    """The small concrete footbridge: a pale rail over short balusters, a bright deck with its shaded edge, and one slim shallow arch that carries it on a few posts."""
    a, b, row, rise = P['deck']
    m, half = (a + b) / 2, (b - a) / 2
    R = 'or_falls_bridge'
    for x in range(a, b + 1):
        d, t = deck(P, x), (x - m) / half
        warm = 0.5 * t
        rib = int(round(row - rise + 2 + (P['spring'] + rise) * t * t))
        if rib > d + 1:
            if x in P['posts']:
                for y in range(d + 2, rib):
                    T.dot(x, y, R, 4.0)
            T.dot(x, rib, R, 6.6 + warm)
            T.dot(x, rib + 1, R, 2.6)
        T.dot(x, d - 2, R, 7.0 + warm)
        T.dot(x, d - 1, R, 4.4 if x % 2 else 2.4)
        T.dot(x, d, R, 8.6 + warm)
        T.dot(x, d + 1, R, 3.0)


def fall(im, F, p):
    """Lay one leap of falling water at pose p. F: (line, seed, tone): line is (row, middle, width) from lip to foot, by hand. It is a few threads of fixed unlike tones,
    each with long soft dashes that slide two pixels a pose; its ragged, half clear edges stay."""
    line, seed, tone = F
    rows = [q[0] for q in line]
    for y in range(int(rows[0]), int(rows[-1]) + 1):
        c, w = np.interp(y, rows, [q[1] for q in line]), np.interp(y, rows, [q[2] for q in line])
        down = (y - rows[0]) / max(1, rows[-1] - rows[0])
        for x in range(int(c - w / 2) - 2, int(c + w / 2) + 3):
            rag = (0.4 + 1.1 * down) * (float(vn(x * 3.1, y, 3.4, seed)) - 0.5)
            cover = w / 2 + 0.5 + rag - abs(x - c)
            if cover < 0.4 or not 0 <= x < N or y >= N:
                continue
            h = float(_hash(x, 3, seed))
            if y < rows[0] + 2.8 * h * (line[0][2] > 4.5):
                continue
            t = ((y - 2 * p) / 16 + h * 5.3 + 0.31 * x) % 1
            s = tone + 1.4 * (0.5 - 0.5 * math.cos(2 * math.pi * t)) + 1.2 * (h - 0.5) - 0.9 * (x < c - w / 4) + 0.9 * (down < 0.12) - 0.5 * down
            a = 1.0 if cover >= 0.95 else 0.8 if cover > 0.6 else 0.45
            im[y, x] = im[y, x] * (1 - a) + colours('or_mist', np.array(round(2 * min(9.8, max(3.0, s * (0.55 + 0.45 * a)))) / 2)) * a


def cloudlet(puffs, seed):
    """Soft mist of overlapping puffs (column, row, half width, half height, strength): how thick, 0..0.9 in eighths, and its tone, a step of or_mist."""
    amount, tone = np.zeros((N, N)), np.full((N, N), 6.0)
    for i, (cx, cy, rx, ry, a0) in enumerate(puffs):
        wob = 1 + 0.6 * (vn(XX - cx + 50, YY - cy + 50, 3.6, seed + i) - 0.5)
        x, y = (XX - cx) / (rx * wob), (YY - cy) / (ry * wob)
        a = a0 * np.clip(1.7 * (1 - np.sqrt(x ** 2 + y ** 2)), 0, 1)
        tone = np.where(a > amount, 7.6 - 2.4 * ease((y + 0.7) / 1.3), tone)
        amount = np.maximum(amount, a)
    return whole(np.clip(amount, 0, 0.9), 8), whole(tone, 2)


def swell(P, p):
    """The one swell of mist: three puffs that leave the upper fall's foot, roll over the bridge and thin out."""
    out = []
    (x0, y0), (x1, y1) = P['swell']
    for lag, off, big in ((0, 0.0, 1.0), (2.0, -3.0, 0.8), (3.6, 2.4, 0.85)):
        t = (p - 12 - lag) / 13
        if 0 < t < 1:
            e = ease(t) * 0.6 + 0.4 * t
            out.append((x0 + (x1 - x0) * e, y0 + (y1 - y0) * e + off, big * (6 + 6 * t), big * (3.6 + 2.4 * t), 0.72 * math.sin(math.pi * t) ** 0.8))
    return out


# the two walkers, 2 px wide: h hair, s skin, c jacket, d its shade, t legs. They look left, toward the fall
WALK = {'stand': ['sh', 'cd', 'cd', 'tt', 'tt'], 'step': ['sh', 'cd', 'cd', 'tt', 't.'],
        'point': ['s..', 'csh', '.cd', '.cd', '.tt', '.tt']}
INKS = (dict(h='#3A1C2C', s='#FFC89C', c='#FF6A3C', d='#C83A3C', t='#22244C'), dict(h='#5A2C20', s='#F0B080', c='#FFD23E', d='#E09A2C', t='#3A3C78'))


def walk(p):
    """How far the two have walked toward the fall at pose p, and their drawing: out, a stop, one points up, and back to where they began."""
    out = min(7, max(0, p - 2))
    back = min(7, max(0, p - 23))
    moving = 2 < p <= 9 or 23 < p <= 30
    return out - back, moving, p > 23 and p <= 30


def walkers(im, P, p):
    gone, moving, homeward = walk(p)
    for i, (x0, ink) in enumerate(zip(P['walkers'], INKS)):
        x = x0 - gone
        kind = 'step' if moving and (p + i) % 2 else 'stand'
        if i == 0 and 11 <= p <= 17:
            kind = 'point'
        rows = WALK[kind]
        figure(im, rows, x - (kind == 'point'), deck(P, x) - 2, ink, flip=homeward)


# ---- the near corner: vine maple leaves and a sword fern, by hand; the figures are steps of or_meadow

LEAVES = {
    'a': ['.....8...',
          '.8..88..9',
          '.78.88.89',
          '..7788899',
          '6.777889.',
          '66777788.',
          '.56677.88',
          '...56...7',
          '...4.....'],
    'b': ['...8...',
          '8..88.9',
          '78.8889',
          '.677889',
          '5667788',
          '..56.7.',
          '..4....'],
}


def leafage(T, what):
    for kind, x, y, flip, light in what:
        rows = LEAVES[kind]
        px = {}
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch != '.':
                    px[x + i, y + j] = int(ch)
        for a, b in px:
            for q in ((a + 1, b), (a, b + 1)):
                if q not in px:
                    T.dot(*q, 'or_meadow', 1.0)
        for (a, b), s in px.items():
            T.dot(a, b, 'or_meadow', s + light)


def frond(T, x, foot, side, n, rise, tone):
    """One frond of a sword fern: a pale rib of n pixels that climbs to one side (-1 left, 1 right) and arches over, with leaflets above and below it by turns, longest a third of the way up. rise: rows it climbs a pixel at its foot."""
    y = float(foot)
    for i in range(n):
        t = i / (n - 1)
        px, py = x + side * i, int(round(y))
        size = 4.6 * math.sin(math.pi * min(1.0, 0.16 + 0.84 * t)) ** 0.8
        if i % 2 == 0:
            for j in range(1, int(round(size)) + 1):
                T.dot(px + side * (j // 3), py - j, 'or_meadow', tone + 1.0 - 0.3 * j + 0.6 * (side > 0))
        else:
            for j in range(1, int(round(size * 0.8)) + 1):
                T.dot(px + side * (j // 2), py + j, 'or_meadow', tone - 0.8 - 0.3 * j)
        y -= rise * (1 - 1.25 * t)
        for r in range(int(round(y)), py + 1):
            T.dot(px, r, 'or_meadow', tone + 2.4)


PLAN = {
    True: dict(
        sky=[(0, 5.6), (4, 7.2), (9, 9.0)],
        rim=[(0, 11), (8, 9), (15, 9), (19, 8), (22, 10), (25, 10), (28, 7), (36, 6), (46, 8), (56, 6), (63, 7)],
        firs=[(1, 1, False), (0, 6, True), (2, 11, False), (3, -3, False), (1, 15, True), (1, 28, False), (3, 32, True), (2, 37, False), (0, 41, False), (1, 47, True), (2, 45, False), (3, 51, False), (2, 56, True), (0, 59, False)],
        tone=2.7, gold=9, sunny=[(0, 1.0), (20, 1.0), (28, 0.5), (40, 0.35), (64, 0.1)],
        ledges=[(0, 12, 19, 22, 2.6), (30, 44, 20, 17, 2.4), (50, 64, 24, 20, 2.6), (2, 17, 30, 32, 2.4), (32, 47, 29, 27, 2.2)],
        fall=([(9, 23, 2), (12, 23, 2), (21, 23, 2.8), (31, 23.5, 4)], 3, 8.0),
        low=([(47, 39, 5), (50, 39, 6), (52, 37.6, 8), (61, 37, 10)], 8, 6.8),
        pool=60,
        left=dict(x=4, shape=[(-1, 33), (8, 35), (15, 36.6), (19, 38), (21, 42), (22, 47), (25, 51), (29, 57), (29, 65), (-1, 65)], step=2.0, seed=3),
        right=dict(x=60, shape=[(46, 65), (45, 57), (46, 51), (46.6, 45), (49, 39), (54, 36), (65, 32), (65, 65)], step=2.0, seed=7),
        deck=(18, 50, 40, 2), spring=9, posts=(22, 26, 30, 39, 43, 47), walkers=(37, 41), gap=(41, 47),
        mist=[(25, 31.6, 7, 4, 0.85), (30, 33.6, 8, 3, 0.7), (37, 35, 5, 2, 0.4)], spray=[(37, 61, 9, 2.8, 0.85), (31, 61, 5, 2, 0.6), (43, 61, 6, 2, 0.6)],
        swell=((25, 33), (45, 40)),
        fern=[(57, 66, 1, 9, 1.5, 3.8), (52, 62, -1, 9, 0.9, 4.2), (60, 64, -1, 12, 1.3, 5.0)], shade=(22, 22), leaves=[('a', 55, 38, False, -0.4), ('a', 48, 46, True, -1.6), ('b', 58, 49, True, -0.8)]),
    False: dict(
        sky=[(0, 1.2), (10, 2.0), (18, 3.3), (24, 5.0), (30, 8.2)],
        rim=[(0, 4), (4, 6), (8, 6), (10, 4), (13, 6), (15, 14), (17, 24), (21, 29), (30, 31), (42, 31), (52, 29), (63, 26)],
        firs=[(1, 9, False), (2, 18, False), (2, 22, False), (2, 33, True), (1, 36, False), (2, 39, False), (2, 45, False), (0, 47, True), (3, 51, False), (1, 56, False), (3, 59, True)],
        tone=2.7, gold=8, sunny=[(0, 1.0), (14, 1.0), (24, 0.7), (40, 0.4), (64, 0.1)],
        ledges=[(8, 16, 20, 23, 2.4), (0, 4, 15, 15, 2), (20, 34, 36, 37, 2.2), (44, 63, 36, 33, 2.4)],
        fall=([(6, 5, 2), (9, 5, 2), (22, 5, 2.8), (35, 5.5, 4)], 3, 8.0),
        low=([(50, 28, 5), (53, 28, 6), (55, 26.8, 8), (62, 26, 9.4)], 8, 6.8),
        pool=60,
        left=dict(x=0, shape=[(-1, 38), (6, 39.6), (9, 42), (11, 46), (12, 51), (17, 56), (20, 60), (19, 65), (-1, 65)], step=2.0, seed=3),
        right=dict(x=60, shape=[(36, 65), (35, 59), (35, 54), (36, 48), (38, 43), (44, 40), (54, 37), (65, 34), (65, 65)], step=2.0, seed=7),
        deck=(8, 39, 44, 2), spring=9, posts=(12, 16, 20, 28, 32, 36), walkers=(26, 30), gap=(45, 50),
        mist=[(7, 35, 9, 4, 0.85), (15, 36, 7, 3, 0.6)], spray=[(26, 62, 9, 2.6, 0.85), (20, 62, 5, 2, 0.6), (32, 62, 6, 2, 0.6)],
        swell=((8, 36), (33, 44)),
        fern=[(57, 66, 1, 9, 1.5, 3.8), (52, 62, -1, 9, 0.9, 4.2), (60, 64, -1, 12, 1.3, 5.0)], shade=(22, 22), leaves=[('a', 55, 38, False, -0.4), ('a', 48, 46, True, -1.6), ('b', 58, 49, True, -0.8)]),
}
_STILL = {}


def still(art):
    """The parts that never change: the far wall; the dark gap with the lower rock and the pool; the bridge; the near shoulders and leaves."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    A, B, C, D, E, F = (Tones() for _ in range(6))
    sky(A, P['sky'])
    rim_firs(A, P)
    cliff(A, P)
    uncross(A)
    top, lip = P['gap']
    x0, x1 = P['deck'][:2]
    inside = (XX > x0) & (XX < x1)
    slabs(C, inside & (YY >= top), YY, (x0 + x1) / 2, np.where(YY < lip, 1.9, 2.6), 33, 2.8, 2.0)
    d = YY - P['pool']
    C.put(d >= 0, 'or_river', whole(np.clip(1.4 + 0.3 * d + 1.6 * (vn(XX * 0.3, YY, 1.2, 4) - 0.5), 0.6, 5), 2))
    bridge(B, P)
    buttress(D, P['left'])
    buttress(D, P['right'])
    uncross(D)
    d = YY - P['pool'] - np.where(XX < x0 + 4, 1 + 0.12 * (x0 + 4 - XX), 0)
    E.put(d >= 0, 'or_river', whole(np.clip(1.2 + 0.35 * d + 1.6 * (vn(XX * 0.3, YY, 1.2, 4) - 0.5), 0.6, 4), 2))
    near = np.hypot((XX - 66) / P['shade'][0], (YY - 66) / P['shade'][1]) + 0.22 * (vn(XX, YY, 3.0, 6) - 0.5)
    F.put(near < 1, 'or_fir', whole(1.2 + 1.2 * vn(XX, YY, 2.2, 12)))
    for q in P['fern']:
        frond(F, *q)
    leafage(F, P['leaves'])
    _STILL[art] = A, B, C, D, E, F
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, B, C, D, E, F = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    fall(im, P['fall'], p)
    lay_mist(im, cloudlet(P['mist'], 5))
    C.lay(im)
    bank = cloudlet(swell(P, p), 15)
    lay_mist(im, bank)                                      # most of the swell passes behind the two and the rail
    walkers(im, P, p)
    B.lay(im)
    lay_mist(im, bank, 0.5)
    D.lay(im)
    E.lay(im)
    fall(im, P['low'], p)
    lay_mist(im, cloudlet(P['spray'], 9))
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'gorge')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('or_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {c for ink in INKS for c in ink.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
