"""golden-gate-fog: the Golden Gate Bridge above the fog, for the California series.

The picture. Sunrise at the Golden Gate, seen from a headland above the north end of the bridge. The strait is filled to the brim
with fog: a sea of broad billows, cream and gold on top, rose on their shoulders and lilac-blue in their hollows. Only the bridge
stands above it. The near tower is large, two legs that step in as they climb, joined by deep solid panels with open portals
between them; the deck runs away from us to the far tower, a quarter of its size, under the long sag of the cables. The steel is
international orange: coral where the low sun on the left catches it, plum-red in shade. Low blue hills lie beyond.

Something alive. Five brown pelicans glide in a slanting line above the fog, one behind another, the farthest the smallest.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the bridge above the fog, the whole line of
pelicans below it. The billows stream slowly to the left and pass under the deck; one slow swell comes in from the right, closes the
gap under the deck, laps over the foot of its truss and sinks again. The sunrise brightens the near tower a little from the top
down and eases back. The pelicans leave on the right, and later the next five come in on the left to the same places.

The face. The near tower stands in the left side column, its cable passes 2 px below the date's corner, and the clock and the date
have plain sky behind them. Nothing at x 10-54 above row 28 changes.

How the loop closes: every billow moves to the place and size of the one ahead of it.

Helpers worth copying: Span (a bridge in perspective from its two towers), tower, deck, heads with lay_head (a sea of fog), river
(where the sun lies on it), rise (one swell a loop), birds with PELICAN.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'golden-gate-fog'
FRAMES, SPEED = 48, 200
META = {"title": "Golden Gate", "category": "nature",
        "description": "Fog pours under the Golden Gate Bridge at sunrise, with only the red towers and the deck above it, while a line "
                       "of brown pelicans glides past. #goldengate #fog #pixelart"}
# the California series' day and sunset pair, dark on pale, as yosemite_falls_spring.py sets it
TEXT = ('#2C1660', '#581E08')

# The series' ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # day to evening sky: clear Pacific blue (0-1), soft blue (2-4), pale rose (5-6), apricot gold (7-8), cream gold (9-10)
    'ca_sky': pk.make_ramp(['#4F86C4', '#86AEDC', '#BCC8E4', '#E8D4D4', '#FFDCA6', '#FFF2C8']),
    # international orange: plum shade (0-2), brick red (3-4), the paint itself (5-6), coral in the sunrise (7-8), gold edge (9-10)
    'ca_gate_steel': pk.make_ramp(['#42184A', '#7C2448', '#BC3A3C', '#EC6442', '#FF9A68', '#FFD8A4']),
    # a sea of fog at sunrise: lilac-blue hollows (0-3), lilac to rose (4-6), peach gold (7-8), cream (9-10)
    'ca_gate_fog': pk.make_ramp(['#5C68A8', '#8484C0', '#B49CCC', '#E4B0C0', '#FFD2AC', '#FFF0CC']),
    # the roadway: plum shade to lilac-grey
    'ca_gate_road': pk.make_ramp(['#4A3A6C', '#74628C', '#A890AC', '#D8BCC0', '#FFE0C0']),
    # low hills far off: dusk blue (0-3), blue-violet (4-6), rose haze (7-10)
    'ca_gate_hill': pk.make_ramp(['#34508C', '#5A70AC', '#8C8CC0', '#C4A4C4', '#F0C0B8']),
})
FINE = ('ca_sky',)                    # ramps laid in quarter steps; the others in half steps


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

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


# ---- the bridge: everything on it is placed by how far along the main span it is, 0 at the near tower, 1 at the far one

class Span:
    """The bridge in perspective. near and far: (column, row of the deck, height of the tower above it in rows) of the two
    towers. The rest follows: the vanishing point, and with it the row of the horizon."""

    def __init__(self, near, far):
        self.near = near
        q = far[2] / near[2]
        self.q = q
        self.vx, self.vy = (far[0] - near[0] * q) / (1 - q), (far[1] - near[1] * q) / (1 - q)

    def size(self, t):
        """How large things look at t, 1 at the near tower."""
        return 1 / (1 + (1 / self.q - 1) * np.asarray(t, float))

    def at(self, t, h=0.0):
        """Where a point stands: t along the span, h above the deck in heights of a tower."""
        w = self.size(t)
        return self.vx + (self.near[0] - self.vx) * w, self.vy + (self.near[1] - self.vy) * w - h * self.near[2] * w

    def along(self, x):
        """The size of things where the bridge crosses column x."""
        return (np.asarray(x, float) - self.vx) / (self.near[0] - self.vx)


def cable(t):
    """Its height above the deck: a deep sag over the main span, nearly straight over the side span."""
    return np.where(t < 0, 1 + 3.2 * t, 0.035 + 0.965 * (2 * t - 1) ** 2)


def path(pts):
    """The pixels of a 1 px line through many (column, row) points, with no doubled corners."""
    out = []
    for x, y in pts:
        q = int(round(x)), int(round(y))
        if not out or q != out[-1]:
            if len(out) > 1 and abs(q[0] - out[-2][0]) <= 1 and abs(q[1] - out[-2][1]) <= 1:
                out.pop()
            out.append(q)
    return out


def tower(T, P):
    """One tower. legs: (first row, last row, left leg's columns, right leg's columns), stepping in as it climbs; struts: (first
    row, last row) of the solid panels between the legs, with open portals between them."""
    dim = P.get('dim', 0)
    for top, foot, left, right in P['legs']:
        for a, b in (left, right):
            for x in range(a, b + 1):
                u = (x - a) / max(1, b - a)
                step = (7.8 - dim if x == a else 2.6 + 0.6 * dim if x == b else 6.0 - 1.4 * (u > 0.5))
                T.put((XX == x) & (YY >= top) & (YY <= foot), 'ca_gate_steel', step)
    for top, foot in P['struts']:
        a, b = P['inside']
        for y in range(top, foot + 1):
            step = 7.0 - dim if y == top else 2.2 if y == foot else 5.0
            T.put((XX >= a) & (XX <= b) & (YY == y), 'ca_gate_steel', step)


def deck(T, S, P):
    """The deck seen from above: far rail, road, a lit near rail, the stiffening truss in shade and its lower chord. Returns the last row of its
    truss at each column."""
    under = np.zeros((N, N))
    for x in range(N):
        w = float(S.along(x))
        y = S.vy + (S.near[1] - S.vy) * w
        road, deep = P['road'] * w, P['truss'] * w
        r0, r1, r2 = int(round(y - road)), int(round(y)), int(round(y + deep))
        for r in range(r0, r1):
            T.dot(x, r, 'ca_gate_road', 3.0)
        if r1 - r0 >= 2:
            T.dot(x, r0, 'ca_gate_steel', 4.0)
        T.dot(x, r1, 'ca_gate_steel', 7.6)
        for r in range(r1 + 1, r2 + 1):
            T.dot(x, r, 'ca_gate_steel', 1.4)
        if w > 0.72:
            T.dot(x, r2, 'ca_gate_steel', 3.6)
        under[:, x] = r2
    return under


def bridge(S, P):
    """The still bridge as two paintings: what stands above the deck with the deck, and the near tower's feet in the fog."""
    B, F, H = Tones(), Tones(), Tones()
    for g, step, a, b in P['cables']:                    # the far plane first, then the near one
        ts = np.linspace(a, b, 900)
        x, y = S.at(ts, cable(ts))
        for q in path(zip(x + g * S.size(ts), y)):
            if q[0] > P['near']['legs'][1][3][1] - 1:
                B.dot(*q, 'ca_gate_steel', step)
    for a, b in [*zip(P['rise'], P['rise'][1:]), *zip(P['down'], P['down'][1:])]:           # up to the far tower and down beyond it
        for q in pk.line(*a, *b):
            B.dot(*q, 'ca_gate_steel', 3.6)
    for (x0, y0), (x1, y1) in P['side']:                 # the side span's cables, down to the left
        for q in pk.line(x0, y0, x1, y1):
            B.dot(*q, 'ca_gate_steel', 4.0)
    tower(B, P['far'])
    under = deck(B, S, P)
    for t, rows in P['hangers']:                         # a few hangers, only as faint broken lines
        x, y = S.at(t, 0.0)
        top = S.at(t, float(cable(t)))[1]
        x = int(round(x + 1.4 * S.size(t)))
        H.put((XX == x) & (YY >= round(top) + 2) & (YY < P['horizon'] - 1) & (np.mod(YY, rows) > 0), 'ca_gate_steel', 1)
    tower(B, P['near'])
    for a, b in P['feet'][2:]:
        for x in range(a, b + 1):
            F.put((XX == x) & (YY >= P['feet'][0]) & (YY <= P['feet'][1]), 'ca_gate_steel', 5.6 if x == a else 1.6 if x == b else 3.4)
    return B, F, under, H.step > 0


# ---- the fog

def rise(x, p):
    """How far the one slow swell has lifted the fog at column x, 0..1: it comes in from the right and sinks again before the loop ends."""
    u = np.clip(p / BEATS - 0.18 * (1 - np.asarray(x, float) / N), 0, 0.82) / 0.82
    return 0.5 - 0.5 * np.cos(2 * math.pi * u)


def heads(P, p):
    """Every billow of the fog at pose p, far to near: (column, foot row, half width, height, seed). They lie in lanes that stream to the left;
    in one loop each billow moves to the place and size of the one ahead of it, so the loop closes."""
    t = p / BEATS
    out = []
    for i, (row, half, high, gap) in enumerate(P['lanes']):
        def one(j):
            a, b, c = (float(_hash(j, i, s)) for s in (3, 4, 5))
            return np.array([(j + 0.5 * (a - 0.5) + 0.37 * i) * gap, row + (b - 0.5) * P['jitter'] * high, half * (0.66 + 0.8 * c), high * (0.6 + 0.8 * c + 0.2 * a)])
        for j in range(-2, int(N / gap) + 4):
            q = one(j) * (1 - t) + one(j - 1) * t
            lift = P['swell'] * float(rise(np.clip(q[0], 0, N), p)) * max(0, 1 - abs(row - P['crest']) / P['reach'])
            out.append((q[0], q[1] - lift, q[2], q[3], i * 40 + j, i))
    return sorted(out, key=lambda q: (q[1], q[0]))


FOG = 'ca_gate_fog'


def lay_head(T, x, foot, half, high, depth, seed, dusk):
    """One billow, two or three unlike domes grown together: a cream rim, then gold through rose to a lilac-blue hollow. The sun is low on the
    left, so the right flank is shaded. depth: how far the haze has lifted its hollow; dusk: steps off the ones near us."""
    a, b, c = (float(_hash(seed, 7, q)) for q in (1, 2, 3))
    domes = [(0, 0, 0.74, 1.0), (-0.46 - 0.1 * a, 0, 0.5, 0.55 + 0.25 * b), (0.44 + 0.12 * c, 0, 0.5, 0.45 + 0.3 * a)]
    top, u = np.full((N, N), 999.0), np.zeros((N, N))
    for dx, dy, w, h in domes:
        v = (XX - x - dx * half) / (w * half)
        y = np.where(np.abs(v) < 1, np.round(foot - h * high * np.sqrt(np.clip(1 - v ** 2, 0, 1))), 999)
        u = np.where(y < top, v, u)
        top = np.minimum(top, y)
    top = np.maximum(top, np.minimum(np.roll(top, 1, 1), np.roll(top, -1, 1)))       # no lone pixel on a crest
    d = YY - top
    on = (d >= 0) & (YY <= foot + high * 0.6)
    k = d / max(2.0, high * 1.0)
    s = 8.4 - 7.8 * np.clip(k, 0, 1) ** 0.9 - 2.4 * np.clip(u + 0.1, 0, 1)
    s = np.where(d == 0, 8.8 - 3.0 * np.clip((u - 0.1) / 0.8, 0, 1), s) - dusk
    T.put(on, FOG, whole(np.clip(depth + (1 - depth / 8) * s, 0, 9.4), 1))


def fog(T, P, p, near):
    """The billows beyond the near tower's foot (near False) or in front of it (near True)."""
    for x, foot, half, high, seed, i in heads(P, p):
        if (foot > P['split']) == near:
            lay_head(T, x, foot, half, high, P['haze'] * max(0, 1 - i / 4), seed, P['dusk'] * max(0.6, i / (len(P['lanes']) - 1)))


def river(P):
    """Where the sun lies on the fog, in steps: along one broad stream that comes up from the right and runs away under the deck, with the
    fog on both sides of it in shade."""
    mid = np.interp(XX, *zip(*P['stream']))
    off = (YY - mid) / P['broad']
    return np.where(YY > P['horizon'] + 6, whole(P['sunlit'] * np.exp(-off ** 2) - P['shaded'] * np.clip(np.abs(off) - 0.5, 0, 1)), 0.0)


# ---- the light and the birds

def sunrise(P, p):
    """Steps of light added to the near tower: it brightens from the top down and eases back, once a loop."""
    (x0, x1), (top, foot), up = P['glow']
    down = np.clip((YY - top) / (foot - top), 0, 1)
    u = np.clip((p / BEATS - 0.06 - 0.34 * down) / 0.56, 0, 1)
    on = (XX >= x0) & (XX <= x1) & (YY <= foot)
    return np.where(on, whole(up * (0.5 - 0.5 * np.cos(2 * math.pi * u)), 2), 0.0)


# brown pelicans flying to the right, seen a little from above: long bowed wings, the near one dark and two rows deep at the shoulder, the
# far one paler behind it, a cream head drawn back on the shoulders and a short bill pointing down. Three sizes, the nearest first; three
# poses each: gliding, wings up, wings down, with the head on the same pixels
PELICAN = [
    [['.ll......',
      '..lll....',
      '...lkkhh.',
      '.kkkkkbhy',
      'kkkk....y',
      'k........'],
     ['.kk......',
      '.kkk.ll..',
      '..kkklhh.',
      '...kkkbhy',
      '........y',
      '.........'],
     ['.........',
      '..ll.....',
      '...lkkhh.',
      '...kkkbhy',
      '..kkk...y',
      '..kk.....']],
    [['.ll....',
      '..lkhh.',
      '.kkkbhy',
      'kkk....',
      'k......'],
     ['kk..l..',
      '.kklhh.',
      '..kkbhy',
      '.......',
      '.......'],
     ['.......',
      '..lkhh.',
      '..kkbhy',
      '.kkk...',
      '.kk....']],
    [['.l....',
      '..lkh.',
      '.kkb.y',
      'kk....'],
     ['kk....',
      '.kklh.',
      '..kb.y',
      '......'],
     ['......',
      '..lkh.',
      '..kb.y',
      '.kk...']]]
PELICAN_INK = dict(k='#3E2440', b='#4E3040', l='#6A4658', h='#FFEBC8', y='#7C5050')


def birds(P, p):
    """The line of pelicans at pose p: (column, last row, size, pose). Each flies 128 columns a loop and comes back in from the left to its
    own place. One slow wingbeat passes down the line from the leader; otherwise they glide."""
    Q = P['birds']
    out = []
    for x0, row0, size, turn in Q['line']:
        x = (x0 + 4 * p + 12) % (4 * BEATS) - 12
        row = row0 - Q['climb'] * (x - x0)
        since = (p - Q['beat'] - turn) % BEATS
        out.append((int(x), int(round(row)), size, (1, 1, 0, 2, 2)[since] if since < 5 else 0))
    return out


def figure(im, rows, x, foot, ink):
    """Lay a hand-drawn sprite on an image, its last row on row `foot`."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = x + i, foot - len(rows) + 1 + j
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N:
                im[q[1], q[0]] = rgb(ink[ch])


PLAN = {
    True: dict(
        span=((17, 41, 39), (56, 34.5, 10)), road=2.6, truss=3.0, cables=[(-7, 5.4, 0.03, 0.46), (1.4, 3.0, 0, 0.5)], rise=[(44, 35), (48, 33), (50, 31), (51, 30), (51, 29), (52, 28), (52, 27), (53, 26), (53, 24)], down=[(58, 24), (58, 26), (59, 27), (59, 28), (60, 29), (60, 30), (61, 31), (63, 33)], side=[((9, 4), (0, 9)), ((8, 2), (0, 6))],
        near=dict(legs=[(1, 2, (10, 11), (16, 17)), (2, 13, (9, 11), (16, 18)), (14, 44, (8, 11), (16, 19))], inside=(12, 15),
                  struts=[(3, 5), (11, 13), (20, 22), (31, 33)]),
        far=dict(legs=[(24, 34, (54, 54), (57, 57))], inside=(55, 56), struts=[(27, 27), (31, 31)], dim=1.4),
        feet=(42, 54, (8, 11), (16, 19)),
        sky=[(0, 0.0), (10, 0.9), (18, 2.4), (25, 5.2), (31, 7.2)], warm=(30, 32, 22, 1.0),
        hills=[([(20, 32), (27, 30), (33, 28.4), (38, 29.6), (44, 31), (48, 32)], 5.4), ([(44, 32), (50, 30.4), (56, 28.6), (60, 27), (64, 26.4)], 4.0)],
        horizon=32, haze=2.4, jitter=0.9,
        lanes=[(34, 5, 1.6, 7), (36, 6, 2.2, 8), (38.6, 7, 3, 9.6), (42, 8, 3.8, 12), (46.6, 10, 5, 15), (52.6, 13, 6.6, 19), (60, 16, 8, 23), (69, 20, 10, 28)],
        split=50, dusk=2.3, stream=[(0, 38), (20, 43), (40, 47), (64, 55)], broad=8.0, sunlit=1.0, shaded=2.2, glow=((0, 19), (1, 44), 1.5),
        hangers=[(0.035, 4), (0.085, 3), (0.145, 4), (0.22, 3), (0.31, 4)],
        birds=dict(climb=0.13, beat=22, line=[(9, 59, 0, 4), (21, 56, 0, 3), (33, 53, 1, 2), (43, 49, 1, 1), (53, 46, 2, 0)]),
        swell=2.6, gap=4, crest=46, reach=12),
    False: dict(
        span=((8, 46, 31), (56, 39.5, 9)), road=2.4, truss=2.6, cables=[(-5, 5.4, 0.03, 0.46), (0.6, 3.0, 0, 0.5)],
        rise=[(45, 40), (48, 38), (50, 37), (51, 36), (51, 35), (52, 34), (52, 33), (53, 32), (53, 30)], down=[(58, 30), (58, 32), (59, 33), (59, 34), (60, 35), (60, 36), (61, 37), (63, 38)], side=[((1, 17), (0, 18))],
        near=dict(legs=[(15, 15, (2, 2), (7, 7)), (16, 24, (2, 3), (7, 8)), (25, 49, (1, 3), (7, 9))], inside=(4, 6),
                  struts=[(17, 18), (23, 24), (30, 31), (38, 40)]),
        far=dict(legs=[(30, 39, (54, 54), (57, 57))], inside=(55, 56), struts=[(33, 33), (36, 36)], dim=1.4),
        feet=(47, 58, (1, 3), (7, 9)),
        sky=[(0, 1.35), (16, 1.6), (25, 2.2), (30, 3.8), (36, 6.2)], warm=(28, 38, 20, 1.0),
        hills=[([(14, 37), (21, 35.6), (28, 33.6), (33, 34.6), (40, 36), (44, 37)], 5.4), ([(43, 37), (49, 35.6), (56, 34), (60, 32.6), (64, 32)], 4.0)],
        horizon=37, haze=2.4, jitter=0.9,
        lanes=[(39, 5, 1.6, 7), (41, 6, 2.2, 8), (43.6, 7, 3, 9.6), (47, 8, 3.8, 12), (51.6, 10, 5, 15), (57.6, 13, 6.4, 19), (65, 16, 8, 23), (74, 20, 10, 28)],
        split=53, dusk=3.1,  stream=[(0, 43), (20, 48), (40, 52), (64, 59)], broad=7.5, sunlit=1.0, shaded=2.4, glow=((0, 9), (15, 49), 1.5),
        hangers=[],
        birds=dict(climb=0.12, beat=22, line=[(9, 62, 0, 4), (21, 60, 0, 3), (33, 57, 1, 2), (43, 54, 1, 1), (53, 51, 2, 0)]),
        swell=2.4, gap=4, crest=51, reach=10),
}

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        S = Span(*P['span'])
        A = Tones()
        x, y, r, up = P['warm']
        s = np.interp(YY, *zip(*P['sky'])) + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.45 * r)) ** 2)
        A.put(YY < N, 'ca_sky', whole(np.clip(s, 0, 9.8), 4))
        for line, step in P['hills']:
            top = np.round(np.interp(XX, *zip(*line), left=99, right=99))
            A.put((YY >= top) & (YY < N), 'ca_gate_hill', step + 1.0 * (YY - top > 1))
        _STILL[art] = (S, A) + bridge(S, P)
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    S, A, B, F, under, hung = still(art)
    im = np.zeros((N, N, 3))
    A.lay(im)
    high = rise(XX, p)                                                # the swell closes the gap under the deck, and its shadow with it
    shade = river(P) + np.where((YY > under) & (YY <= under + np.round(P['gap'] * (1 - high))), -2.2, 0.0)
    W = Tones()
    W.put(YY >= P['horizon'], FOG, 5.0)
    fog(W, P, p, False)
    W.lay(im, shade)
    F.lay(im)
    W = Tones()
    fog(W, P, p, True)
    W.lay(im, shade)
    im[hung] = im[hung] * 0.72 + 0.28 * np.array(rgb('#A0406A'))
    B.lay(im, sunrise(P, p), ('ca_gate_steel',))
    wet = (high > 0.6 + 0.66 * vn(XX // 3 * 3, 0 * XX, 5.0, 9)) & (XX > P['near']['legs'][-1][3][1] + 1) & (XX < 48)
    for lift, step in ((1, 6.0), (0, 7.0)):              # at its height it laps over the foot of the truss
        on = wet & (YY == under - lift) & (under > P['near']['struts'][0][0]) & ((lift == 0) | (high > 0.82) & (XX < 40))
        im[on] = colours(FOG, np.array(step))
    for x, row, size, pose in birds(P, p):
        figure(im, PELICAN[size][pose], x, row, PELICAN_INK)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'fog')


if __name__ == '__main__':
    skies = {'sunrise': [(y, pk.shade('ca_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = set(PELICAN_INK.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
