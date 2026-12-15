"""black-barn: Black Barn, the Kentucky series.

The picture. Late afternoon in May. A tall, steep-gabled black tobacco barn stands in a wide field of yellow ragwort, big flower
heads near us and one smooth band of gold far away, with a blue-green tree line and soft hills behind. Its boards are near black:
warm brown on the gable end, which has the sun, and blue on the long side, which is in shade. Tall narrow vent doors stand ajar
along that side, each at its own angle. The gable end carries one painted quilt square of small triangles.

Something alive. Seven swallows (six on the face) stream out of the widest vent door, curl low over the flowers, climb at the
left, turn over in the sky and stream back in through a door further along.

The story, once a loop (48 frames at 200 ms). Frame 0: the stream is in the air. One after another the swallows go back in. A soft
wind crosses the field, the flower heads lean a pixel and stand up again, and one vent door swings out and back. Then the
swallows pour out once more, until the stream is as it was.

The face. The barn is drawn again, lower, with its ridge under the date; the clock and the date sit on open sky, and nothing at
x 10-54 above row 28 changes.

The ky_* ramps, TEXT and the helpers curve, vn, ease, whole, colours, beat, Tones, sky and ridge come from the series' opener,
bluegrass_foals.py. New here: the ky_barn_* ramps; barn (a gable end square to us and a long side running to one vanishing
point), vents, quilt, heads (a flower field as separate heads that grow with nearness) and swallows on one closed path.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'black-barn'
FRAMES, SPEED = 48, 200
META = {"title": "Black Barn", "category": "nature",
        "description": "A tall black tobacco barn with a painted quilt square stands in a Kentucky field of yellow ragwort, "
                       "swallows streaming out of one door and in at another. #kentucky #barn #pixelart"}
# the series' day pair, dark on pale
TEXT = ('#3C1A0A', '#06304A')

pk.register_ramps({
    'ky_sky': pk.make_ramp(['#4C74B4', '#86ACDA', '#C4C4E0', '#F4C6BC', '#FFDC9C', '#FFF3CC']),
    'ky_grass': pk.make_ramp(['#082A3C', '#0E4A54', '#1C7264', '#3E9C6C', '#8CC676', '#EEF0A4']),
    'ky_leaf': pk.make_ramp(['#10303A', '#1E5646', '#3C7E3E', '#74A83C', '#B8D058', '#F4EE9C']),
    'ky_hill': pk.make_ramp(['#234A6E', '#42708C', '#6E94AC', '#A0B2C4', '#D8CACC', '#FAE4C4']),
    'ky_ragwort': pk.make_ramp(['#3C3A14', '#74661A', '#B8941C', '#F0C428', '#FFE260', '#FFF8B8']),
    # black boards in shade: near black (0-1), blue-black (2-4), slate where the sky reaches (5-7), pale edge (8-10)
    'ky_barn_shade': pk.make_ramp(['#080A18', '#161A34', '#28304E', '#465474', '#7688A4', '#B4C0CC']),
    # black boards in low sun: near black (0-1), black-brown (2-4), umber (5-7), gold rim (8-10)
    'ky_barn_sun': pk.make_ramp(['#0C0814', '#24161E', '#3C2428', '#6A4032', '#BC7C44', '#FFD890']),
    # the old tin roof: slate violet (0-4), sky on it (5-7), worn bright edge (8-10)
    'ky_barn_tin': pk.make_ramp(['#1E2038', '#343A58', '#505C7C', '#7C88A0', '#BCB8BC', '#FFE8C0']),
})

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
            im[on] = colours(name, whole(s, 4 if name == 'ky_sky' else 2))[on]
def sky(T, stops, warm, clouds=()):
    """The sunrise: stops of (row, step of ky_sky); warm: (x, row, reach, lift) round the sun; clouds: (x, row, half length,
    depth), long thin drifts lit along their lower edge."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r, up = warm
    s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.55 * r)) ** 2)
    for i, (cx, cy, half, deep) in enumerate(clouds):
        u = (XX - cx) / half
        y0 = cy - 0.05 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.7 + 0.6 * vn(XX, 0 * XX, 6, 70 + i))
        on = (np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body))
        s = np.where(on, s + 1.0 + 1.2 * (YY >= np.round(y0)), s)
    T.put(YY < N, 'ky_sky', whole(np.clip(s, 0, 9.4), 4))


def sun_disc(T, x, y, r):
    """The sun itself, cut off below by whatever ridge is painted next."""
    d = np.hypot(XX - x, YY - y)
    T.put(d <= r, 'ky_sky', 10)


def ridge(T, line, step, rag, seed, gold=None):
    """One hazy far ridge, paler toward its foot; rag: the depth of its rounded tree crowns; gold: the sun's column, where
    its crest is warmest."""
    top = np.round(curve(line, XX) - rag * np.abs(np.sin(XX / 2.7 + 2.6 * vn(XX, 0 * XX, 6, seed))))
    d = YY - top
    s = step + 0.35 * np.clip(d, 0, 8)
    if gold is not None:
        s = s + 1.6 * np.exp(-((XX - gold) / 15) ** 2)
    T.put(d >= 0, 'ky_hill', whole(s, 2))


# ---- the barn

def barn(T, B):
    """The barn. B: the gable end's columns (left, right), the rows of its peak, eaves and foot; the far corner's column (far);
    the vanishing point (vp) of the long side, on the left. Returns the side's eaves and foot row for each column."""
    (x0, x1), peak, eave, foot, far, (vx, vy) = B['gable'], B['peak'], B['eave'], B['foot'], B['far'], B['vp']
    mid = (x0 + x1) / 2

    def back(x, row, at):
        """The row at column `at` of the line from (x, row) to the vanishing point."""
        return vy + (row - vy) * (at - vx) / (x - vx)

    # the long side, in shade: boards in soft uprights, paler toward the far end
    top, low = back(x0, eave, XX), back(x0, foot, XX)
    on = (XX >= far) & (XX < x0) & (YY >= np.round(top)) & (YY <= np.round(low))
    t = (x0 - XX) / (x0 - far)
    s = 2.5 + 0.9 * t + 0.9 * (vn(XX, 0 * YY, 1.2, 4) - 0.5) + 0.8 * ease((YY - top) / (low - top) * 2 - 1)
    T.put(on, 'ky_barn_shade', whole(s, 2))
    T.put(on & (YY <= np.round(top) + 1), 'ky_barn_shade', 0.5)           # under the eaves
    # the roof's near slope
    f = (far - vx) / (x0 - vx)
    ridge_far = (vx + (mid - vx) * f, vy + (peak - vy) * f)
    eave_x, eave_far = x0 - 1.2, far - 1.0
    corners = [(mid, peak), ridge_far, (eave_far, back(x0, eave, far) + 0.8), (eave_x, eave + 0.8)]
    inside = np.ones((N, N), bool)
    for (ax, ay), (bx, by) in zip(corners, corners[1:] + corners[:1]):
        inside &= (bx - ax) * (YY - ay) - (by - ay) * (XX - ax) <= 0.35 * math.hypot(bx - ax, by - ay)
    line = peak + (ridge_far[1] - peak) * (mid - XX) / (mid - ridge_far[0])
    d = YY - line
    seam = np.floor((XX - 0.72 * d * (1 - 0.2 * t)) / 4.0)                 # tin sheets, running down the slope
    s = 4.4 - 0.05 * d + 0.8 * (_hash(seam, 0 * seam, 3) - 0.5) + 0.5 * t
    T.put(inside, 'ky_barn_tin', whole(s, 2))
    T.put(inside & (d < 1.0), 'ky_barn_tin', 7.5)                         # light along the ridge
    # the gable end, in the sun
    rake = peak + (eave - peak) * (np.abs(XX - mid) - 0.5) / (mid - x0 - 0.5)
    g = (XX >= x0) & (XX <= x1) & (YY >= np.round(rake)) & (YY <= foot)
    s = 2.6 + 0.9 * (vn(XX, 0 * YY, 1.1, 9) - 0.5) + 0.9 * ease((XX - x0) / (x1 - x0)) + 0.7 * ease((YY - eave) / (foot - eave))
    T.put(g, 'ky_barn_sun', whole(s, 2))
    T.put(g & (YY <= np.round(rake) + 2) & (YY > np.round(rake)), 'ky_barn_sun', 0.8)     # shade under the rake boards
    edge = (np.abs(XX - mid) <= mid - x0 + 0.5) & (YY <= np.round(rake)) & (YY >= np.round(rake) - 1)
    T.put(edge & (XX < mid), 'ky_barn_tin', 5.0)
    T.put(edge & (XX > mid), 'ky_barn_sun', 8.6)
    T.put(edge & (XX > mid) & (YY == np.round(rake)), 'ky_barn_sun', 6.6)
    T.put(g & (XX == x1), 'ky_barn_sun', 8.0)                              # the corner that has the sun
    T.put(g & (XX == x0), 'ky_barn_sun', 1.0)
    return np.round(top).astype(int), np.round(low).astype(int)


def vents(T, V, rows, swing=0):
    """The vent doors along the side. V: (first and last column of the dark gap, width of the leaf to its left, its tone);
    rows: the side's eaves and foot rows. The leaf stands out from the wall, so its outer edge hangs a row lower. swing: the
    extra width of the leaf marked 'swing'."""
    top, low = rows
    for a, b, wide, tone, kind in V:
        wide += swing if kind == 'swing' else 0
        for x in range(a, b + 1):
            for y in range(top[0, x] + 3, low[0, x] - 1):
                T.dot(x, y, 'ky_barn_shade', 0)
        for i in range(wide):
            x, drop = a - 1 - i, (i + 1) // 2
            for y in range(top[0, a] + 3 + drop, low[0, a] - 1 + drop):
                T.dot(x, y, 'ky_barn_shade', tone + (2.0 if i == wide - 1 else 0.9 * (y - top[0, a] < 4)))


def quilt(T, x0, y0):
    """The painted quilt square, 11 px: three rows of three half-square triangles on deep blue, all split the same way, inside
    a thin pale border. Each row starts one colour further on, so it has no centre, no stripe and no coral beside the cream."""
    for j in range(11):
        for i in range(11):
            u, v = i - 1, j - 1
            c = 'c' if i in (0, 10) or j in (0, 10) else QUILT[v // 3][u // 3] if u % 3 + v % 3 <= 2 else 'b'
            T.paint[(x0 + i, y0 + j)] = PAINT[c]


PAINT = {'c': '#F8EAC8', 'b': '#22406E', 'r': '#E0603C', 'y': '#F4B430', 't': '#2A9C92'}
QUILT = ['ytr', 'try', 'ryt']


# ---- the field

def meadow(T, F):
    """The field under the flower heads: one smooth gold band far off, going down through olive to blue-green leaves near us."""
    top = np.round(curve(F['line'], XX))
    z = np.clip((YY - top) / (63 - F['line'][0][1]), 0, 1)
    on = YY >= top
    s = 7.4 - 4.6 * ease(z * 1.5) + 0.7 * (vn(XX, YY * 2.6, 7, 21) - 0.5) * 2
    T.put(on, 'ky_ragwort', whole(s, 2))
    leaf = on & (z > 0.34) & (vn(XX, YY * 1.6, 2.4 + 2 * z, 33) < 1.5 * z - 0.35)
    sx, sy, rx, ry = F['shadow']                                       # the barn's long shade, away from the sun
    u = (XX - sx) / rx + 0.5 * (vn(XX, YY * 2, 5, 44) - 0.5)
    T.step[on & (u > -1) & (XX < sx + 4) & (np.abs(YY - sy - 1.5 * u) < ry * (1 + np.minimum(u, 0)))] -= 1.8
    T.put(leaf, 'ky_grass', whole(5.2 - 2.6 * z + 1.2 * (vn(XX, YY * 0.5, 1.6, 5) - 0.5), 1))


# flower heads by size, lit from the right: H pale, L lit, M yellow, D old gold, o the amber heart
HEAD = {1: ['L'], 2: ['LH'], 3: ['MLH', '.DD'], 4: ['.LH.', 'MLLH', '.DD.'], 5: ['.LHH.', 'LLoHH', 'MLooL', '.MML.', '..D..'],
        7: ['..LHH..', '.LLLHHH', 'MLLooLH', 'MLLoooL', '.MLLLLM', '..DMMD.']}
HUE = {'H': 9.2, 'L': 8.0, 'M': 6.8, 'D': 4.2, 'o': 4.0}


def plan_heads(F):
    """Where every flower head stands, far to near: (column, row, size). Rows come closer together with distance; every head
    has its own place and size."""
    rnd = np.random.RandomState(F['seed'])
    out = []
    y, i = F['line'][0][1] + F['start'], 0
    while y < F['last']:
        z = (y - F['line'][0][1]) / (63 - F['line'][0][1])
        size = 1 if z < 0.22 else 2 if z < 0.36 else 3 if z < 0.52 else 4
        x = -2 + rnd.rand() * size * 2
        while x < N + 2:
            out.append((int(x), int(round(y + (rnd.rand() - 0.5) * (0.8 + 2.4 * z))), size))
            x += size * (1.2 + 0.9 * rnd.rand())
        y += 0.9 + 2.5 * z
    return sorted(out, key=lambda q: q[1])


def blow(x, y, p, F):
    """The wind at a place and pose, 0..1: one soft swell that crosses the field from left to right once a loop."""
    front = (p - F['wind'][0]) * F['wind'][1] - 14
    return 0.5 + 0.5 * math.cos(math.pi * min(1.0, abs(x + 0.5 * (y - 50) - front) / 15))


def heads(T, F, p):
    """The flower heads at pose p. Each leans one whole pixel while the wind is on it, the big ones a row down as well."""
    for x, y, size in F['heads'] + F['near']:
        w = blow(x, y, p, F)
        lean = 1 if w > 0.45 and size >= 3 else 0
        rows = HEAD[size]
        if F['foot'][min(N - 1, max(0, x + size // 2))] > y + len(rows):
            continue                                            # it grows behind the barn
        if size >= 5:
            for j in range(6):                                  # its stalk and a leaf, standing still at the foot
                T.dot(x + size // 2, y + len(rows) + j, 'ky_grass', 5.0)
            T.dot(x + size // 2 + 1, y + len(rows) + 1, 'ky_grass', 5.8)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    T.dot(x + i + lean, y + j, 'ky_ragwort', HUE[ch] - (0.7 if size < 3 and ch == 'L' else 0))


# ---- the swallows

# Drawn by hand, heading left. B wings and tail, b the solid body, r the rust throat, inside the head. The wings curve back from
# the shoulders, one of them always much the longer; the tail is a pixel or two behind the body.
LEVEL = [['....BB', '..BBB.', 'brbb..', '.bbbB.'],                     # wing up and swept back
         ['brbb..', '.bbbbB', '..BB..', '...BBB'],                     # wing down and swept back
         ['...BB.', '..BB..', 'brbbB.', '.bbb.B']]                     # gliding, tail open
CLIMB = [['...BBB', 'brBB..', 'bbbb..', '..bB..', '....B.'],           # up and to the left, one wing showing
         ['.....B', 'br.BB.', 'bbBB..', '.bbb..', '...BB.'],           # the same, the wing raised
         ['...BBB', 'brBB..', 'bbb...', '.BbB..', '.B....']]           # banking: a crescent with the body at its middle


def drawn(climb, right):
    """The three wing poses for a heading: level, or climbing (1) or diving (-1), and to the left or the right."""
    rows = CLIMB if climb else LEVEL
    rows = [r[::-1] if climb < 0 else r for r in rows]
    return [[q[::-1] for q in r] if right else r for r in rows]


INK = {'B': '#16244E', 'b': '#2A4A90', 'r': '#B4502E'}
PALE = {'B': '#6C86BC', 'b': '#90A8D4', 'r': '#D07850'}        # in front of the black boards


def glide(path, u):
    """The place and heading at u (0..1 of its length) along a smooth line through the points of path."""
    P = np.array([path[0]] + list(path) + [path[-1]], float)
    t = np.linspace(0, 1, 24, endpoint=False)[:, None]
    q = np.concatenate([0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
                        for a, b, c, d in zip(P, P[1:], P[2:], P[3:])] + [P[-1:]])
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))]) / 1.0
    at = u * s[-1]
    here = np.array([np.interp(at, s, q[:, i]) for i in (0, 1)])
    ahead = np.array([np.interp(min(s[-1], at + 2), s, q[:, i]) for i in (0, 1)]) - np.array([np.interp(max(0, at - 2), s, q[:, i]) for i in (0, 1)])
    return here, ahead


def swallows(S, p):
    """Every swallow in view at pose p: [(column, row, sprite)]. Each follows the one before at its own distance
    along one path, a little to its own side of it. The gaps are unlike and mostly over two poses: an even stream would seem to stand still or run backward."""
    out = []
    for n, (side, gap) in enumerate(S['birds']):
        u = ((p + S['lead'] - gap) % BEATS) / S['time']
        if not 0 <= u <= 1:
            continue
        (x, y), (dx, dy) = glide(S['path'], u)
        h = math.hypot(dx, dy) or 1
        off = side * math.sin(math.pi * u) ** 0.5
        x, y = x - dy / h * off, y + dx / h * off
        climb = 0 if abs(dx) > 1.3 * abs(dy) else 1 if dy < 0 else -1
        rows = drawn(climb, dx > 0)[(p // 2 + n) % 3]
        out.append((int(round(x - len(rows[0]) / 2)), int(round(y - len(rows) / 2)), rows))
    return out


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 2.4), (10, 3.9), (20, 5.6), (30, 7.4)], warm=(62, 30, 24, 1.0), clouds=[],
        ridges=[([(0, 25), (14, 23.4), (30, 25.4), (46, 24), (64, 25)], 6.0, 0.5, 30), ([(0, 28.6), (16, 27.6), (32, 28.2), (64, 27)], 3.4, 0.9, 31)],
        trees=(31, 34),
        barn=dict(gable=(41, 62), peak=7, eave=21, foot=47, far=21, vp=(-20, 34)),
        vents=[(37, 39, 3, 3.8, ''), (32, 32, 1, 4.6, 'swing'), (26, 27, 2, 4.2, '')],
        quilt=(46, 19), door=(45, 51, 34, 53),
        field=dict(line=[(0, 35), (30, 34.6), (64, 35)], start=3, last=54, seed=5, wind=(8, 6), shadow=(21, 42, 19, 4),
                   near=[(40, 45, 5), (59, 45, 5), (52, 46, 4), (47, 49, 5), (2, 50, 5), (12, 51, 5), (22, 49, 5), (31, 51, 5), (55, 51, 5),
                         (39, 52, 7), (-2, 56, 7), (6, 58, 7), (17, 55, 7), (27, 57, 7), (49, 56, 7), (58, 58, 7), (36, 60, 7), (14, 62, 5), (45, 62, 5), (23, 62, 5)]),
        swallows=dict(path=[(37, 33), (31, 38), (23, 41), (14, 42), (7, 38), (5, 30), (6, 19), (11, 9), (20, 7), (24, 13), (18, 20), (16, 27), (21, 33), (28, 34)],
                      time=16.5, lead=16.2, birds=[(0, 0), (1.5, 2.6), (-1.5, 4.2), (1, 7), (-1.5, 8.7), (1.5, 11.4), (0, 13.1)])),
    False: dict(
        sky=[(0, 2.0), (10, 3.5), (20, 5.2), (30, 7.4)], warm=(62, 34, 20, 0.8), clouds=[],
        ridges=[([(0, 36), (14, 34.6), (30, 36.2), (46, 35), (64, 36)], 6.0, 0.5, 30), ([(0, 39), (16, 38), (32, 38.8), (64, 38)], 3.4, 0.9, 31)],
        trees=(41, 44),
        barn=dict(gable=(43, 62), peak=29, eave=40, foot=57, far=21, vp=(-18, 47)),
        vents=[(39, 41, 3, 3.8, ''), (33, 33, 1, 4.6, 'swing'), (26, 27, 2, 4.2, '')],
        quilt=(47, 36), door=(46, 51, 48, 53),
        field=dict(line=[(0, 45), (30, 44.6), (64, 45)], start=2, last=56, seed=8, wind=(8, 6), shadow=(21, 52, 18, 3),
                   near=[(43, 55, 4), (59, 54, 5), (52, 55, 4), (1, 54, 5), (12, 55, 5), (24, 54, 5), (34, 56, 5), (46, 58, 7), (6, 59, 7), (18, 58, 7),
                         (29, 60, 7), (57, 59, 7), (-3, 60, 5), (39, 61, 5)]),
        swallows=dict(path=[(39, 46), (33, 49), (24, 51), (14, 51), (6, 48), (4, 41), (6, 34), (11, 31), (16, 34), (18, 40), (22, 45), (28, 46)],
                      time=16, lead=16.1, birds=[(0, 0), (0.5, 2.7), (-0.5, 4.8), (0, 7.8), (0.5, 9.9), (-0.5, 12.8)])),
}
for _P in PLAN.values():
    _P['field']['heads'] = plan_heads(_P['field'])


def trees(T, top, foot):
    """The far tree line: blue-green crowns of unlike size, one behind the next, over an even dark foot."""
    rnd = np.random.RandomState(12)
    x = -3.0
    while x < N + 3:
        r = 2.2 + 2.4 * rnd.rand()
        y = top + 1.5 * rnd.rand()
        d = np.hypot(XX - x, (YY - y - r) * 1.1) / r
        on = ((d <= 1) | ((np.abs(XX - x) <= r) & (YY > y + r))) & (YY <= foot + 1)
        s = 3.6 + 0.9 * (XX - x) / r - 0.45 * (YY - y) + 0.8 * rnd.rand()
        T.put(on, 'ky_leaf', whole(np.clip(s, 1, 5.5), 1))
        x += r * (1.0 + 0.5 * rnd.rand())


_STILL = {}


def still(art):
    """What stands behind the flowers and never changes: sky, hills and trees, then the field and the barn without vents."""
    if art not in _STILL:
        P = PLAN[art]
        S, B = Tones(), Tones()
        B.paint = {}
        sky(S, P['sky'], P['warm'], P['clouds'])
        for line, step, rag, seed in P['ridges']:
            ridge(S, line, step, rag, seed)
        trees(S, *P['trees'])
        meadow(B, P['field'])
        rows = barn(B, P['barn'])
        x0, x1 = P['barn']['gable']                                    # the row where the barn meets the field, by column
        P['field']['foot'] = [rows[1][0, x] if P['barn']['far'] <= x < x0 else P['barn']['foot'] if x0 <= x <= x1 else 0 for x in range(N)]
        a, b, top, gap = P['door']                                     # one tall door in the gable end, ajar on its right
        foot = P['barn']['foot']
        for y in range(top, foot + 1):
            for x in range(a, gap + 1):
                B.dot(x, y, 'ky_barn_sun', 0.4 if x > b else 4.8 if x == b else 1.6 if y == top else 3.6 + 0.5 * (x % 2))
        quilt(B, *P['quilt'])
        _STILL[art] = (S, B, rows)
    return _STILL[art]


def swing(p):
    """How far the loose vent door swings out: 0, 1 or 2 pixels, once, while the wind passes it."""
    return 2 if 17 <= p <= 20 else 1 if 14 <= p <= 23 else 0


def frame_at(p, art):
    P = PLAN[art]
    S, B, rows = still(art)
    im = np.zeros((N, N, 3))
    S.lay(im)
    lift = np.array([[blow(x, y, p, P['field']) for x in range(N)] for y in range(N)])
    B.lay(im, whole(0.9 * lift, 2), only=('ky_ragwort',))
    for (x, y), c in B.paint.items():
        im[y, x] = rgb(c)
    V = Tones()
    vents(V, P['vents'], rows, swing(p))
    H = Tones()
    heads(H, P['field'], p)
    on = H.step >= 0                                                   # no single dark board pixel shows between two heads
    hole = ~on & (np.roll(on, 1, 1) & np.roll(on, -1, 1)) & (B.name >= 0) & (B.name != B.names.index('ky_ragwort'))
    if 'ky_grass' in B.names:
        hole &= B.name != B.names.index('ky_grass')
    H.put(hole, 'ky_ragwort', HUE['D'])
    V.lay(im)
    H.lay(im, whole(0.5 * lift, 2))
    for x0, y0, sprite in swallows(P['swallows'], p):
        px = [(x0 + i, y0 + j, ch) for j, row in enumerate(sprite) for i, ch in enumerate(row)
              if ch != '.' and 0 <= x0 + i < N and 0 <= y0 + j < N]
        boards = B.name == B.names.index('ky_barn_shade')                # pale before the black boards; one tone for the whole bird
        pale = 2 * sum(boards[y, x] for x, y, _ in px) > len(px)
        for x, y, ch in px:
            im[y, x] = rgb((PALE if pale else INK)[ch])
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'swallows')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('ky_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = set(PAINT.values()) | set(INK.values()) | set(PALE.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=sorted(keep))
    pk.finish(problems, code)
