"""mabry-mill: Mabry Mill, on the Blue Ridge in Virginia.

The picture. A cool, bright April morning. A low weathered watermill of three joined parts stands at the far edge of its
pond: a small shed, the taller mill behind it and a lean-to, all in grey-brown upright boards under silver shake roofs.
A raised timber trough brings the water in from the right to the top of a big wooden wheel. New leaves and one redbud
stand behind, thin mist lies along the far shore, and the still pond mirrors it all in soft blue. A rhododendron with
tight pink buds fills the near corner on the right and young sedge the one on the left.

The story, once a loop (48 frames at 200 ms, 32 poses on the shared three-frame beat): the wheel turns throughout, water
gleams along the trough and falls down the wheel's outer boards in a broken line. A mallard hen leads four ducklings
across the reflection and behind the rhododendron; their ripples break the mirror and it settles; then she comes out
from the sedge with the brood behind her, back to where they were. Frame 0: the whole brood under the mill.

The face shows the same place from farther off, below the date; nothing at x 10-54 above row 28 moves.

How it is made. The mill is flat polygons textured by material (boards, shakes, stones) and kept as ramp and step (Tones).
The wheel is worked out on a 5x grid from two rims and a drum, and its spokes are drawn as single lines: an odd number,
each with at least a pixel of slant, so no pose makes a cross. A pose turns it a quarter of its paddles' spacing, and eight
poses repeat. The pond mirrors the finished picture above it, recoloured by brightness on one blue ramp (_cool) so
that timber never goes grey and the reflection never reads as a second building. The birds follow one path
of 80 pixels, each a fixed number of pixels behind the hen, and five pixels every two poses closes it.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mabry-mill'
FRAMES, SPEED = 48, 200
META = {"title": "Mabry Mill", "category": "nature",
        "description": "An old watermill turns beside its still pond on the Blue Ridge one spring morning, while a duck "
                       "leads her ducklings across the reflection. #virginia #watermill #pixelart"}
# the series' pair: a deep leaf-green clock and a dark redbud date
TEXT = ('#083624', '#600840')

# The series' ramps, as the opener (virginia_bluebells.py) sets them: shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # sky (safe from 2.4): dusk and dawn blue (0-1), morning blue (2-4), lilac mist (5-6), rose (7), peach evening (8-10)
    'va_sky': pk.make_ramp(['#34408C', '#5674C4', '#86ACE4', '#B8D2F0', '#D8D8F0', '#FADADC', '#FFDDB4', '#FFF0CC']),
    # mist and water (safe from 4.0): deep channel (0-2), river blue (3-5), silver (6-8), mist and foam (9-10)
    'va_mist': pk.make_ramp(['#1C3A66', '#386A98', '#6A9EC4', '#A2C8DE', '#D0E4EC', '#F8F7EE']),
    # ridge haze (safe from 4.3): near ridge (0-2), middle ridges (3-5), far lilac ones (6-8), sunrise on haze (9-10)
    'va_ridge': pk.make_ramp(['#22306E', '#3C5298', '#6480BE', '#94ACDA', '#C2CCEA', '#EADCE8', '#FFE6D2']),
    # bluebells, wisteria, blue paint (safe from 6.0): violet shade (0-3), violet-blue (4-5), sky blue (6-8), lip (9-10)
    'va_bluebell': pk.make_ramp(['#262066', '#4540A8', '#5A68DC', '#6E96F2', '#98C0FC', '#D8EAFF']),
    # redbud, rhododendron buds, dawn on water (safe from 5.6): plum shade (0-2), magenta (3-5), clear pink (6-8)
    'va_redbud': pk.make_ramp(['#4E1650', '#8C2A78', '#C84A9C', '#EC7CB8', '#FAB2D2', '#FFE2EC']),
    # new green: grass, first leaves, vines in bud (safe from 5.1): blue-green shade (0-2), grass (3-5), sunlit leaf (6-8)
    'va_green': pk.make_ramp(['#0E3A3C', '#1E6044', '#46903F', '#86BE48', '#C0E066', '#F0F8B0']),
    # deep woodland: pines, cypress, swamp shade (safe from 8.4, so keep it off the text): blue-black to grey-green
    'va_wood': pk.make_ramp(['#0A1C30', '#12343E', '#1E4E4A', '#3A6E54', '#6E9866', '#B6C890']),
    # bark and stone (safe from 5.1): plum-black rock (0-1), brown bark (2-4), lichen grey-green (5-6), cream (8-10)
    'va_bark': pk.make_ramp(['#30243A', '#5E4848', '#8A7E5C', '#A9B08A', '#DCDABE', '#FCF7E4']),
    # brick, tin roofs, red hulls and coats (safe from 6.9): plum dusk (0-2), brick (3-5), lit brick (6-8), glow (9-10)
    'va_brick': pk.make_ramp(['#34163A', '#6A2840', '#A2443E', '#CE6A4A', '#EE9C6C', '#FFD4A4']),
    # marsh grass, sand, dunes, dry timber (safe from 4.8): mud (0-2), olive-gold grass (3-5), sand (6-8), sun (9-10)
    'va_marsh': pk.make_ramp(['#2E3450', '#5C5A4E', '#968650', '#CDB468', '#EED69C', '#FFF2D2']),
    # white paint and feathers (safe from 2.6): blue-violet shade (0-3), pale lilac (4-6), cream sun (8-10)
    'va_white': pk.make_ramp(['#4C5284', '#7E88B8', '#B0BADC', '#DCE0EE', '#F8F0E6', '#FFFCF2']),
    # lamplight, lit windows, embers (safe from 4.6): plum and rust (0-3), orange (4-5), amber (6-7), cream bulb (9-10)
    'va_lamp': pk.make_ramp(['#46204E', '#96384A', '#DE6C34', '#FCA63E', '#FFD67C', '#FFF6D4']),
    # this design's own. Weathered boards: plum shade (0-2), grey-brown (3-5), sunlit silver-tan (6-10)
    'va_mabry_board': pk.make_ramp(['#2A2138', '#54424A', '#86705F', '#B59A7C', '#DDC6A2', '#F8EBD0']),
    # split-oak shakes: blue-violet shade (0-3), silver (4-7), morning light (8-10)
    'va_mabry_shake': pk.make_ramp(['#2E3058', '#565C88', '#858BAE', '#B3B7CC', '#DCDBE2', '#FCF4E8']),
    # the wood behind the mill, new leaves in haze: blue-green (0-3), young green (4-7), sun on mist (8-10)
    'va_mabry_wood': pk.make_ramp(['#235058', '#3F7A68', '#6FA473', '#A2C785', '#CFE0A6', '#EEF2D4']),
    # what the pond mirrors: deep slate blue (0-3), soft blue (4-6), silver sky (7-10)
    'va_mabry_mirror': pk.make_ramp(['#2A2E5C', '#48548A', '#6C84B4', '#9AB8D8', '#CCDFEE', '#F2F5F2']),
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
SUN = (0.80, -0.60)                   # toward the sun: low on the right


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


# ---- air

def sky(stops, warm):
    """The morning sky: stops of (row, step of va_sky); warm: (x, row, reach) of the first sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    x, y, r = warm
    s = s + 2.2 * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (0.42 * r)) ** 2)
    return colours('va_sky', whole(np.minimum(s, 7.0), 3))


def ridge(im, line, foot, top, low, seed=0):
    """One blue ridge: a smooth wooded skyline, hazier toward its foot (steps top to low of va_ridge)."""
    top_ = np.round(curve(line, XX) - 0.8 * vn(XX, 0 * XX, 2.4, seed))
    on = (YY >= top_) & (YY <= foot)
    d = np.clip((YY - top_) / np.maximum(1, foot - top_), 0, 1)
    im[on] = colours('va_ridge', whole(top + (low - top) * d + 0.8 * (vn(XX + 1.6 * YY, YY, 4, seed + 1) - 0.5), 2))[on]


def mist(p, row, deep, seed=0, way=1):
    """How thick the mist is at pose p, 0..1 per pixel: a band about `row` whose swells drift one length a loop."""
    u = 2 * math.pi * (XX / 64.0 - way * p / BEATS)
    r = row + 1.5 * np.sin(u + seed) + 0.7 * np.sin(2 * u + 1.7 * seed)
    d = deep * (1 + 0.30 * np.sin(u + 1.9 + seed))
    return ease(1 - np.abs(YY - r) / d)


def leaf(T, x0, y0, x1, y1, wide, step=5.6):
    """One broad oval leaf from its stalk (x0, y0) to its tip: the sun's half light, the other dark, a soft midrib."""
    dx, dy = x1 - x0, y1 - y0
    ln = math.hypot(dx, dy)
    a = ((XX - x0) * dx + (YY - y0) * dy) / ln ** 2
    b = ((XX - x0) * dy - (YY - y0) * dx) / ln
    on = (a >= -0.02) & (a <= 1.02) & (np.abs(b) <= wide / 2 * np.sin(np.clip(a, 0, 1) ** 0.8 * math.pi) ** 0.7 + 0.1)
    side = np.sign((dy * SUN[0] - dx * SUN[1]) or 1)
    up = b * side
    T.put(on, 'va_green', whole(step + np.where(up > 0.45, 1.6, np.where(up < -0.45, -1.8, 0)) - 0.8 * (1 - a)))


# ---- the wood and the mill

def inside(pts):
    """The pixels whose centres lie inside a polygon of (x, row) points."""
    x, y = XX + 0.5, YY + 0.5
    on = np.zeros((N, N), bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        if y0 != y1:
            on ^= ((y0 > y) != (y1 > y)) & (x < (x1 - x0) * (y - y0) / (y1 - y0) + x0)
    return on


def crowns(T, spots, name, seed=0):
    """Leafy crowns back to front, spots of (x, row, radius, step): each one round form lit from the right, in ragged
    clumps, that darkens the one behind it along its edge."""
    for i, (x, y, r, tone) in enumerate(spots):
        d = np.hypot(XX - x, 1.08 * (YY - y)) / r
        rag = 0.22 * (vn(XX, YY, 2.2, seed + i) - 0.5) + 0.12 * (_hash(XX, YY, seed + i) - 0.5)
        lit = ((XX - x) * SUN[0] + (YY - y) * SUN[1]) / r
        T.put((d < 1.14 + rag) & (T.step >= 0) & (T.name == T.index(name)), name, T.step - 0.8)
        T.put(d < 1 + rag, name, whole(tone + 1.5 * lit + 2.2 * (vn(XX + 3 * i, YY, 2.6, seed + 20 + i) - 0.5)))


def boards(T, pts, base, seed=0, dark=0.0):
    """A wall of upright weathered boards two pixels wide, each its own tone, stained toward the foot."""
    on = inside(pts)
    top, low = min(p[1] for p in pts), max(p[1] for p in pts)
    n = np.floor((XX - pts[0][0]) / 2 + 0.01)
    s = base + 2.2 * (_hash(n, 0 * n, seed) - 0.5) + 0.9 * (vn(XX * 2, YY, 3.2, seed + 1) - 0.5)
    s = s - 1.1 * ease((YY - low + 4) / 4) - dark * ease((YY - top) / (low - top))
    T.put(on, 'va_mabry_board', whole(s, 2))
    return on


def shakes(T, pts, base, seed=0):
    """A roof of split shakes: courses two rows deep, each shake two or three pixels wide, pale along the ridge."""
    on = inside(pts)
    top = min(p[1] for p in pts)
    row = np.floor((YY - np.ceil(top - 0.5)) / 2)
    foot = (YY - np.ceil(top - 0.5)) % 2
    lean = (pts[3][0] - pts[0][0]) / max(1, pts[3][1] - pts[0][1])
    n = np.floor((XX - lean * (YY - top) + 5 * _hash(row, 0 * row, seed)) / 2.6)
    s = base + 2.4 * (_hash(n, row, seed + 3) - 0.5) - 1.3 * foot
    s = np.where(YY < top + 0.6, base + 1.8, s)
    T.put(on, 'va_mabry_shake', whole(s, 2))
    under = np.roll(on, 1, 0) & ~on & (T.name == T.index('va_mabry_board'))
    T.put(under, 'va_mabry_board', 1.0)
    return on


def stones(T, pts, base, seed=0):
    """A low dry-stone footing: flat stones three by two in shifted courses."""
    row = np.floor(YY / 2)
    n = np.floor((XX + 3 * _hash(row, 0 * row, seed)) / 3)
    T.put(inside(pts), 'va_bark', whole(base + 3.0 * (_hash(n, row, seed + 1) - 0.5) - 1.0 * (YY % 2), 2))


def stick(T, x0, y0, x1, y1, step, name='va_mabry_board'):
    """A leaning timber one pixel wide."""
    for x, y in pk.line(x0, y0, x1, y1):
        T.dot(x, y, name, step)


# ---- the wheel

STEPS = 4                             # a pose turns the wheel a quarter of its paddles' spacing


def wheel(T, P, p):
    """The big wheel a little from the side, at pose p: the near rim, the drum's outer boards on the left, the far rim's
    inside on the right, an odd number of slanting spokes and a hub. Every spoke slants at least a pixel."""
    cx, cy, r = P['wheel']
    spokes = P['spokes']
    paddles = 2 * spokes                                    # so the wheel looks the same again after eight poses
    flat, deep, rim = 0.84, 0.30 * r, P['rim']
    turn = -2 * math.pi * (p % (2 * STEPS)) / (paddles * STEPS) - math.pi / (4 * paddles)
    q = 5
    g = (np.arange(N * q) + 0.5) / q
    X, Y = np.meshgrid(g, g)
    near = np.hypot((X - cx) / flat, Y - cy) / r
    far = np.hypot((X - cx + deep) / flat, Y - cy) / r
    band = (np.abs(Y - cy) <= r) & (X >= cx - deep - flat * np.sqrt(np.maximum(0, r * r - (Y - cy) ** 2))) & (X <= cx)
    drum = (near <= 1) | (far <= 1) | band
    ang = np.arctan2(Y - cy, (X - cx) / flat)
    back = np.arcsin(np.clip((Y - cy) / r, -1, 1))          # along the drum, by height: the left side, seen outside
    s = np.full(X.shape, np.nan)
    s[drum] = 1.0

    def teeth(a, wide):                                     # 1 on a paddle, 0 in the gap after it
        u = ((a - turn) / (2 * math.pi) * paddles) % 1.0
        return u < wide

    outer = drum & (near > 1)
    a_left = math.pi - back
    s[outer] = np.where(teeth(a_left, 0.5), 7.0, 1.6)[outer] - 1.0 * ((Y - cy) / r)[outer]
    inner = (near < rim + 0.02) & (far > 0.84) & (X > cx - 0.2 * r)
    s[inner] = np.where(teeth(back, 0.5), 3.0, 1.4)[inner]
    ring = (near <= 1) & (near >= rim)
    s[ring] = np.where(teeth(ang, 0.34), 4.6, 7.2)[ring] - 0.7 * ((Y - cy) / r)[ring]
    tone = np.full((N, N), np.nan)
    blocks = s.reshape(N, q, N, q).transpose(0, 2, 1, 3).reshape(N, N, q * q)
    share = np.isfinite(blocks).mean(-1)
    on = share >= 0.5
    tone[on] = np.nanmean(blocks[on], axis=-1)
    T.put(on, 'va_mabry_board', whole(np.where(on, tone, 0), 2))
    for i in range(spokes):                                 # straight from the hub to the rim
        a = turn + 2 * math.pi * i / spokes
        x1, y1 = cx - 0.5 + flat * rim * r * math.cos(a), cy - 0.5 + rim * r * math.sin(a)
        x0, y0 = cx - 0.5 + 0.8 * math.cos(a), cy - 0.5 + 0.8 * math.sin(a)
        if abs(round(x1) - round(x0)) < 1:
            x1 = round(x0) + (1 if math.cos(a) > 0 else -1)
        if abs(round(y1) - round(y0)) < 1:
            y1 = round(y0) + (1 if math.sin(a) > 0 else -1)
        for x, y in pk.line(x0, y0, x1, y1):
            T.dot(x, y, 'va_mabry_board', 6.4 - 0.8 * (y1 > y0))
    x, y = int(cx), int(cy)
    for dx, dy, v in ((0, 0, 3.2), (-1, 0, 4.4), (0, -1, 7.6), (-1, -1, 5.4)):
        T.dot(x + dx, y + dy, 'va_mabry_board', v)


def falling(P, p):
    """The water, as (column, row, step): along the trough, over the wheel's top, down its outer boards in a soft broken
    line and in drips to the pond."""
    cx, cy, r = P['wheel']
    x0, row = P['lip']
    out = []
    for x in range(x0, N):                                  # along the trough: long gleams moving left
        u = ((x + 2 * p) % 16) / 16
        out.append((x, row, 7.0 + 2.2 * (0.5 + 0.5 * math.cos(2 * math.pi * u))))
    n = int(round(2 * r)) + 1
    for j in range(n):                                      # down the drum: the line leans out, then in
        y = row + 1 + j
        e = max(-1.0, min(1.0, (y + 0.5 - cy) / r))
        edge = cx - 0.30 * r - 0.84 * r * math.sqrt(1 - e * e)
        x = max(edge + 0.6, min(x0 - 1.0 - 0.5 * j, cx - 0.1 * r)) if e < 0 else edge + 0.6 + 0.5 * e
        u = ((j - 2 * p) % 8) / 8
        thin = j / n
        v = 0.5 + 0.5 * math.cos(2 * math.pi * u)
        if v > 0.15 + 0.35 * thin:
            out.append((int(round(x)), y, 7.2 + 2.6 * v - 1.4 * thin))
            if j < 0.45 * n and v > 0.5:
                out.append((int(round(x)) + 1, y, 6.4 + 1.6 * v))
    return [(x, y, v) for x, y, v in out if y < P['shore']]


# ---- the ducks

HUES = {'h': '#5E3C34', 'b': '#8A5E3C', 't': '#C89A64', 'l': '#E8C890', 'o': '#DC8840', 'k': '#2C1E30',
        'y': '#F6D25C', 'c': '#FFEBA0', 'n': '#7A5632'}
HEN = ['.....hh.',
       '.....ktoo',
       'b....lt..',
       'hbhbhbtt.',
       '.tbtbtt..']
DUCKLING = ['..nn.',
            '..kyo',
            'nyyc.']


def path(P, p, lag):
    """Where a bird is at pose p, `lag` pixels of path behind the hen: (column, row), and whether she is on this lap."""
    s = (P['start'] + 5 * p // 2 - lag) % LAP
    x = P['from'] + s
    return x, P['swim'] + int(math.floor(P['slope'] * s))


LAP = 80                              # the path's length in pixels: five every two poses, once a loop
LINE = ((0, 0), (9, 1), (15, -1), (21, 1), (26, 0))          # the hen and four ducklings: (pixels behind, rows off)


def birds(P, p):
    """Each bird at pose p, farthest first: (sprite, column of its breast, row of its waterline)."""
    out = []
    for i, (lag, off) in enumerate(LINE):
        x, y = path(P, p, lag)
        out.append((HEN if i == 0 else DUCKLING, x, y + off))
    return sorted(out, key=lambda b: b[2])


def wakes(P, p):
    """How much the birds have stirred the pond at pose p, 0..1 per pixel: strong just behind each, then settling."""
    d = np.zeros((N, N))
    for rows, x, y in birds(P, p):
        if x > N + 30:
            continue
        back = x - XX
        m = np.where(back > -2, np.exp(-np.maximum(0, back) / (16 if rows is HEN else 9)), 0)
        d = np.maximum(d, m * ease(1.3 - np.abs(YY - y - 1) / (1.6 + 0.16 * np.maximum(0, back))) * (1 if rows is HEN else 0.8))
    return d


# ---- the pond

def _cool(c):
    """The pond's version of a colour: its brightness on one blue ramp, with some of their own hue left to new leaves
    and blossom (timber mixed into blue would go grey)."""
    luma = c @ np.array([0.299, 0.587, 0.114])
    leafy = np.clip((c[..., 1] - np.maximum(c[..., 0], c[..., 2])) / 30, 0, 1)
    own = (0.16 + 0.44 * leafy)[..., None]
    return (1 - own) * colours('va_mabry_mirror', np.clip(luma / 25.0 - 0.8, 0, 9.4)) + own * c * np.array([0.84, 0.88, 0.94])


def pond(P, up, p):
    """The still pond at pose p: what stands above it (up), mirrored softer and cooler, drawn out in level strokes, with a
    few quiet ripples, and broken where the birds have passed."""
    w = P['shore']
    d = wakes(P, p)
    pair = np.floor(YY / 2)
    sway = np.round(0.9 * np.sin(2 * math.pi * (pair * 0.37 + p / BEATS)) * ease((YY - w) / 14))
    j = YY - w
    src = np.clip(np.round(w - 1 - j * P['squash']), 0, w - 1).astype(int)
    col = np.clip(XX + sway + np.round(2.4 * d * np.sin(2.1 * YY + 0.4 * XX)), 0, N - 1).astype(int)
    soft = (np.roll(up, 1, 1) + 2 * up + np.roll(up, -1, 1)) / 4
    soft[:, 0], soft[:, -1] = up[:, 0], up[:, -1]
    ref = _cool(soft[src, col])
    deep = ease(j / 24)
    a = (0.92 - 0.26 * deep - 0.25 * d)[..., None]
    out = ref * a + colours('va_mist', 6.2 - 0.4 * deep) * (1 - a)
    for x, y, half, ph in P['ripples']:                     # quiet level ripples that come and go once a loop
        k = 0.32 + 0.22 * math.sin(2 * math.pi * (p / BEATS + ph))
        m = (k * ease(1.2 - np.abs(XX - x) / half) * (YY == y))[..., None]
        out = out * (1 - m) + colours('va_mist', 7.8 + 0 * XX) * m
    return out


def swim(im, P, p, cover):
    """Lay the birds and their short ripples over the pond. A bird with under a third of itself clear of the near leaves
    (cover) is left out, so that no lone speck shows."""
    for rows, x, y in birds(P, p):
        wide, hen = len(rows[0]), rows is HEN
        x0 = x - wide + 1
        at = [(x0 + i, y - len(rows) + 1 + jj, ch) for jj, row in enumerate(rows) for i, ch in enumerate(row) if ch in HUES]
        at = [q for q in at if 0 <= q[0] < N and not cover[q[1], q[0]]]
        if 3 * len(at) < sum(ch in HUES for row in rows for ch in row):
            continue
        for i in range(-5 if hen else -3, wide - 1):       # the waterline: a dark line under the bird, light behind it
            q = x0 + i
            if 0 <= q < N and y + 1 < N:
                light = i < (1 if hen else 0)
                c = arr(ramp('va_mist', 8.6 if light else 2.6))
                k = (0.75 if hen else 0.6) if light else 0.6
                im[y + 1, q] = im[y + 1, q] * (1 - k) + c * k
        for q, yy, ch in at:
            im[yy, q] = arr(HUES[ch])


# ---- the near leaves

def bud(T, x, y, big=True):
    """A tight rhododendron bud, lit on the right."""
    rows = ['.q.', 'pqr', 'pqs', 'pqr', '.p.'] if big else ['.r', 'qs', 'pq']
    T.sprite(rows, x, y, {'p': ('va_redbud', 2.8), 'q': ('va_redbud', 4.6), 'r': ('va_redbud', 6.6), 's': ('va_redbud', 8.2)})


def blade(T, x, foot, dx, high, tone):
    """One sedge blade: up from its foot, bending over toward dx at the tip."""
    at = [(x + dx * (i / high) ** 2, foot - i + (i == high) * (abs(dx) > 2)) for i in range(high + 1)]
    for i, (a, b) in enumerate(zip(at, at[1:])):
        stick(T, *a, *b, tone - 2.2 * (1 - i / high), 'va_green')


def rhododendron(T, P):
    """The bush in the near corner: a dark body, whorls of long leaves hanging round each bud, light on the upper ones."""
    x0, pts = P['bush']
    edge = curve(pts, XX)
    T.put((XX >= x0) & (YY >= edge + 2 + 2 * vn(XX, YY, 2.4, 5)), 'va_green', whole(0.8 + 1.2 * vn(XX, YY, 2.6, 6)))
    for x, y, r, big in P['whorls']:
        for a, f, st in ((200, 1.0, 3.4), (-20, 1.0, 4.4), (165, 0.95, 4.2), (15, 0.95, 3.4), (130, 0.85, 3.0), (48, 0.9, 2.8),
                         (92, 0.8, 3.8)):
            t = math.radians(a)
            tip = x + f * r * math.cos(t), y + 0.8 * f * r * math.sin(t)
            leaf(T, x, y + 0.7, tip[0], tip[1] + 0.9, 0.5 * r, -0.4)
            leaf(T, x, y, *tip, 0.46 * r, st)
        if big is not None:
            bud(T, x - 1, y + 1, big)


# ---- the plan

PLAN = {
    True: dict(
        shore=37, squash=1.28, sky=[(0, 3.4), (8, 4.6), (18, 6.4), (30, 7.4)], warm=(58, 10, 22),
        ridge=[(0, 9), (14, 11.5), (30, 10), (46, 7.5), (64, 5)],
        crowns=[(22, 10, 5, 5.8), (51, 8, 5.5, 5.6), (14, 13, 7, 5.2), (3, 13, 8, 4.6), (58, 7, 6.5, 5.2), (64, 12, 8, 4.4), (0, 22, 7, 3.6),
                (64, 22, 6, 3.4)],
        pink=[(13, 9.4, 3.2), (10, 11.6, 2.4), (15.6, 11.8, 2.2)],
        shed=dict(gable=[(8, 15), (14, 24), (14, 36), (3, 36), (3, 23)], wall=[(13, 24), (31, 24), (31, 36), (13, 36)],
                  roof=[(8, 14.5), (28, 14.5), (33, 24.5), (13, 24.5)], verge=(8, 14, 1, 24)),
        main=dict(gable=[(25, 3.4), (26.4, 3.4), (32, 13), (31, 26), (18, 26), (18, 13)],
                  wall=[(31, 12), (51, 12), (51, 36), (31, 36)],
                  roof=[(25, 3.5), (46, 3.5), (52, 12.5), (31, 12.5)], verge=(25, 3, 17, 14)),
        low=dict(wall=[(51, 14), (63, 14), (63, 34), (51, 34)], roof=[(47, 8.5), (60, 8.5), (64, 14), (51, 14)]),
        footing=[(3, 34), (31, 34), (31, 37), (3, 37)], window=(23, 11, 2, 3),
        wheel=(42.5, 26.6, 10.4), spokes=7, rim=0.80, lip=(38, 14), trough=15,
        legs=[(54, 16, 53, 33), (59, 16, 61, 32)],
        bank=[(0, 37), (33, 37), (49, 37), (54, 37.6), (60, 40), (64, 43)],
        grass=[(0, 33), (4, 35.6), (30, 36.4), (50, 35), (56, 32), (64, 29)],
        ripples=[(20, 43, 7, 0.0), (48, 46, 6, 0.4), (9, 49, 6, 0.7), (30, 58, 9, 0.2), (12, 61, 7, 0.55)],
        start=50, swim=50, slope=0.06, **{'from': -8},
        near=[(-1, 43), (4, 44.5), (7.4, 49), (10, 56), (13, 64)],
        blades=[(0, 44, 2, 5, 6.2), (2, 45, 4, 6, 7.4), (4, 46, 3, 4, 6.2), (0, 51, 4, 6, 6.6), (3, 53, 4, 6, 7.2), (6, 54, 3, 5, 6.0),
                (1, 58, 4, 5, 6.2), (5, 60, 4, 6, 7.0), (9, 62, 3, 5, 6.2), (2, 63, 3, 4, 6.8)],
        bush=(40, [(40, 64), (45, 57), (48.6, 49), (53, 46), (58, 45.5), (64, 43)]),
        whorls=[(60, 49, 8, True), (53, 49, 6, None), (51, 56, 7, False), (62, 59, 8, True), (54, 62, 8, True), (45, 63, 6, None)]),
    False: dict(
        shore=48, squash=1.36, sky=[(0, 2.7), (10, 3.6), (22, 5.1), (34, 6.8)], warm=(50, 26, 20),
        ridge=[(0, 25), (14, 27), (30, 27.5), (46, 26.5), (64, 23)],
        crowns=[(1, 26, 8, 4.8), (8, 34, 7, 5.6), (60, 26, 8, 5.6), (63, 34, 8, 4.8), (52, 34, 6, 5.2), (1, 41, 6.5, 3.8), (56, 40, 6, 4.4), (63, 43, 6, 4.0)],
        pink=[(7, 31, 3.0), (4, 33.4, 2.4)],
        shed=dict(gable=[(12, 34), (16, 40), (16, 47), (8, 47), (8, 40)], wall=[(15, 40), (28, 40), (28, 47), (15, 47)],
                  roof=[(12, 33.5), (25, 33.5), (29, 40.5), (15, 40.5)], verge=(12, 33, 7, 40)),
        main=dict(gable=[(23, 27.4), (24, 27.4), (28, 34), (27, 42), (18, 42), (18, 34)], wall=[(27, 33), (42, 33), (42, 47), (27, 47)],
                  roof=[(23, 27.5), (38, 27.5), (42, 33.5), (27, 33.5)], verge=(23, 27, 17, 34)),
        low=dict(wall=[(42, 35), (51, 35), (51, 46), (42, 46)], roof=[(39, 30.5), (48, 30.5), (52, 34.5), (42, 34.5)]),
        footing=[(8, 46), (28, 46), (28, 48), (8, 48)], window=(22, 30, 1, 2),
        wheel=(36.0, 41.5, 7.0), spokes=5, rim=0.79, lip=(33, 34), trough=35,
        legs=[(45, 36, 44, 45), (49, 36, 51, 45)],
        bank=[(0, 48), (33, 48), (42, 48), (48, 48.6), (56, 50), (64, 52)],
        grass=[(0, 45), (8, 46.6), (30, 47.4), (42, 46), (50, 44), (64, 41)],
        ripples=[(20, 52, 6, 0.0), (44, 53, 5, 0.4), (10, 56, 5, 0.7), (26, 61, 8, 0.2)],
        start=50, swim=57, slope=0.04, **{'from': -8},
        near=[(-1, 50.5), (4, 52), (7, 56), (9, 61), (11, 65)],
        blades=[(0, 51, 2, 4, 6.2), (2, 52, 4, 4, 7.4), (0, 57, 4, 5, 6.4), (4, 58, 3, 4, 7.2), (1, 63, 4, 5, 6.2), (6, 63, 3, 4, 6.8)],
        bush=(44, [(44, 65), (48, 60), (51, 54), (55, 52), (60, 51.5), (64, 50)]),
        whorls=[(60, 55, 7, True), (54, 55, 5, None), (52, 60, 6, False), (61, 63, 7, True)]),
}
_STILL = {}


def still(art):
    """What never changes: the sky, the wood and the mill (im), the near shore (S) and the near leaves (F)."""
    if art not in _STILL:
        P = PLAN[art]
        w = P['shore']
        im = sky(P['sky'], P['warm'])
        ridge(im, P['ridge'], w, 5.6, 8.2, 3)
        T = Tones()
        T.index('va_mabry_wood')
        T.index('va_mabry_board')
        T.put(YY >= w - 13, 'va_mabry_wood', whole(2.6 + 1.6 * (vn(XX, YY, 2.6, 41) - 0.5)))
        crowns(T, P['crowns'], 'va_mabry_wood', 11)
        for x, y, r in P['pink']:
            g = _hash(XX, YY, 9)
            on = np.hypot(XX - x, 1.2 * (YY - y)) < r * (0.75 + 0.45 * g)
            T.put(on, 'va_redbud', whole(6.6 + 1.6 * ((XX - x) * SUN[0] + (YY - y) * SUN[1]) / r))
        T.put(YY >= np.round(curve(P['grass'], XX)), 'va_green', whole(5.4 + 2.4 * (vn(XX, 2 * YY, 2.6, 31) - 0.5)))
        boards(T, P['low']['wall'], 2.4, 5)
        shakes(T, P['low']['roof'], 5.2, 8)
        for part, light, seed in (('main', 3.2, 2), ('shed', 5.6, 7)):
            B = P[part]
            boards(T, B['gable'], 3.0, seed)
            boards(T, B['wall'], light, seed + 1)
            shakes(T, B['roof'], 6.0 if part == 'main' else 6.6, seed + 2)
            stick(T, *B['verge'], 8.4, 'va_mabry_shake')
        x, y, a, b = P['window']
        T.put((XX >= x) & (XX < x + a) & (YY >= y) & (YY < y + b), 'va_mabry_board', 0.6)
        stones(T, P['footing'], 3.6, 4)
        T.put((YY >= np.round(curve(P['grass'], XX))) & (XX > P['wheel'][0] + 0.85 * P['wheel'][2]), 'va_green',
              whole(5.0 + 2.6 * (vn(XX, 2 * YY, 2.6, 31) - 0.5)))
        for leg in P['legs']:
            stick(T, *leg, 5.4)
        T.lay(im)
        S, F = Tones(), Tones()
        edge = np.round(curve(P['bank'], XX))
        clear = np.abs(XX + 1.5 - P['wheel'][0]) > 1.08 * P['wheel'][2]      # the wheel stands in its own dark race
        S.put(clear & (YY >= w) & (YY < edge), 'va_green', whole(4.6 + 2.4 * (vn(XX, 2 * YY, 2.4, 12) - 0.5)))
        S.put(clear & (YY >= w) & (YY == edge - 1) & (XX > 40), 'va_green', 1.6)
        F.put(YY >= curve(P['near'], XX) + 1.2 * vn(XX, 0 * XX, 1.5, 3), 'va_green', whole(1.4 + 2.4 * vn(XX, YY, 2.2, 17)))
        for x, foot, dx, h, tone in P['blades']:
            blade(F, x, foot, dx, h, tone)
        loose = (XX > curve([(y, x) for x, y in P['near']], YY) + 1) & (YY > P['swim'] - 14) & (YY < P['swim'] + 9) & (XX < 30)
        F.step[loose], F.name[loose] = -1, -1               # no thin blade crosses the birds: they leave a clean edge
        rhododendron(F, P)
        _STILL[art] = im, S, F
    return _STILL[art]


def trough(T, P):
    """The raised timber trough: a lit lip over a darker side, from the right edge to the wheel's top."""
    x0, y = P['lip'][0] + 1, P['trough']
    on = (XX >= x0)
    n = np.floor((XX + 2) / 7)
    T.put(on & (YY == y), 'va_mabry_board', whole(7.0 + 1.2 * (_hash(n, 0 * n, 3) - 0.5), 2))
    T.put(on & (YY == y + 1), 'va_mabry_board', 2.8)


def frame_at(p, art):
    P = PLAN[art]
    back, S, F = still(art)
    w = P['shore']
    T = Tones()
    wheel(T, P, p)
    trough(T, P)
    for x, y, v in falling(P, p):
        T.dot(x, y, 'va_mist', v)
    up = back.copy()
    T.lay(up)
    im = up.copy()
    im[w:] = pond(P, up, p)[w:]
    m = 0.5 * mist(p, w + 0.8, 2.6, 1, 1) * np.where(YY < w, 0.35, 1.0)
    cx, _, r = P['wheel']
    m = whole(m * (0.35 + 0.65 * ease((np.abs(XX - cx + 2) - 0.8 * r) / 6)), 8)[..., None]
    im = im * (1 - m) + colours('va_mist', 8.8 + 0 * XX) * m
    S.lay(im)
    swim(im, P, p, F.step >= 0)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'mill')


if __name__ == '__main__':
    skies = {'sky': [(y, ramp('va_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {hexc(c) for c in sky(PLAN[False]['sky'], PLAN[False]['warm'])[0:26, 32]} | set(HUES.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
