"""wind-river-alpine-lake: last light on a huge granite wall over a high lake in the Wind River Range, for the Wyoming series on a 64x64 LED panel.

The picture. A bare bowl above the trees. One smooth, rounded dome of granite with a sheer, curved side stands straight out of a dark blue-green lake behind a long shelf of snow: coral and peach above, lilac and blue below,
and all of it turned over in the water. A low broken ridge runs on beside it. Near us lie slabs the ice has smoothed, two big boulders, grass and a few small flowers, a little dome tent lit from inside and an angler with a
fly rod. The wall is one of our own, in the manner of the range's granite, not a portrait of a named peak.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A ring is spreading where a trout rose; the angler lifts the rod and casts toward it; the blue shade climbs the wall, the glow deepens in rock and
water and the tent's lamp brightens; a trout leaps elsewhere and its ring breaks the mirror; the light softly returns and the first trout rises again.

The face. The dome's great curved side fills the left column and runs off the panel, a lower dome lies before it, and the text stands on plain evening sky. Nothing at x 10-54 above row 28 changes.

Helpers worth copying: wall (a rounded granite dome: tone bands that follow its own right edge, hand-laid planes, a shade line that climbs), shelf (snow), lake with GLASS (a mirror on one water ramp, broken by rings), rings,
slab and crack (ice-smoothed granite), boulder, tent (10 px), angler with RODS and CAST."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'wind-river-alpine-lake'
FRAMES, SPEED = 48, 200
META = {"title": "Wind River Range", "category": "nature",
        "description": "Last light glows coral on a huge granite wall and in the still lake below it, high in Wyoming's Wind River Range. A small tent is lit, a trout rises and an angler casts. "
                       "#wyoming #camping #pixelart"}
# the series' day pair, dark on pale: the clock in night blue, the date in deep plum
TEXT = ('#0E1C52', '#520C3A')
SAFE_EVENING = 2.4                    # the lowest step of wy_evening that is safe behind it

# The series' ramps used here, from teton_meadow.py: shadow .. full light, 11 steps (0-10); then four of this design's own.
pk.register_ramps({
    # evening sky: blue (0-1), periwinkle (2-3), lilac (4-5), rose (6-7), apricot (8), gold (9-10)
    'wy_evening': pk.make_ramp(['#5470CC', '#8488DE', '#B898DA', '#F0A2BC', '#FFBE96', '#FFE0A0']),
    # the same rock at first or last light: blue shade (0-3), mauve (4-5), rose (6), pink (7-8), peach (9-10)
    'wy_alpenglow': pk.make_ramp(['#20305C', '#465E90', '#7C7CB2', '#D8789E', '#FF9E94', '#FFDCBE']),
    # snow: blue shade (0-2), pale blue (3-4), lilac (5-6), pink (7-8), cream white (9-10)
    'wy_snow': pk.make_ramp(['#4A6CB8', '#7C9EDC', '#B0C6F2', '#E8C6E4', '#FFD6D2', '#FFFAF0']),
    # meadow grass: blue shade (0-1), teal (2-3), green (4-5), fresh green (6-7), sunlit (8-10)
    'wy_meadow': pk.make_ramp(['#14305E', '#17586A', '#2A8660', '#62B054', '#B4D666', '#FAF2A4']),
    # weathered logs, bark, boards, reins: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'wy_log': pk.make_ramp(['#2A1C4A', '#58345A', '#8E5850', '#C48A60', '#EEC088', '#FFECC4']),
    # animal coats and hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8), cream (9-10)
    'wy_coat': pk.make_ramp(['#1E143A', '#4C2844', '#8A4840', '#C27C4A', '#EAB47C', '#FFECCC']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'wy_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'wy_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'wy_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
    # bare granite at last light: blue shade (0-2), lilac (3-4), rose (5-6), coral (7-8), peach (9-10)
    'wy_wind_wall': pk.make_ramp(['#22345F', '#4A5C98', '#8276B4', '#DC7494', '#FF9A84', '#FFD4B0']),
    # the dark lake and all that is mirrored in it: deep blue-green (0-3), slate violet (4-5), rose (6-7), coral (8), peach (9-10)
    'wy_wind_lake': pk.make_ramp(['#0A2A4C', '#0E4868', '#22688A', '#6C6CAC', '#C0749C', '#EE9080', '#FFC89C']),
    # bare granite in evening shade: indigo (0-1), blue violet (2-3), lilac (4-5), pale lilac (6-7), rose cream (8-10)
    'wy_wind_slab': pk.make_ramp(['#262C60', '#465292', '#7478B6', '#A89CCC', '#D8BCD4', '#FCE2D2']),
    # a tent lit from inside: plum (0-1), rust (2-3), orange (4-5), amber (6-7), yellow (8), cream (9-10)
    'wy_wind_tent': pk.make_ramp(['#54204A', '#A83C3C', '#EE7428', '#FFAA38', '#FFD768', '#FFF6C8']),
})
FINE = ('wy_evening',)                # laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- sky, cloud and steam

def sky(T, stops, glow=None, ramp='wy_evening'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or a fire."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the granite wall

WALL = 'wy_wind_wall'


def rows_of(line):
    """The row of a hand-laid (column, row) line in each column, as a picture."""
    return np.broadcast_to(np.round(np.interp(XX[0], *zip(*line))), (N, N))


def wall(T, P, g):
    """One huge rounded dome of bare granite. g: how far the alpenglow has deepened, 0 to 1. Its tone runs across it from the sunny left to the shade on the right in flat bands that bend with the dome, and the blue
    shade of the valley climbs from its foot along a soft, slanting edge, so that the rock passes from blue and lilac through rose to coral and peach along one ramp."""
    on = poly(P['outline'])
    a = P['left']
    right = np.where(on.any(1), N - 1 - on[:, ::-1].argmax(1), N)[:, None]         # the wall's own right edge in each row, so that the shade follows its curve
    u = (XX - a) / (right + 1 - a)
    u = u + 0.035 * (vn(XX, YY, 5.0, 3) - 0.5)
    lit = np.interp(u, *zip(*[q for (a0, s), (a1, _) in zip(P['lit'], P['lit'][1:] + [(1.3, 0)]) for q in ((a0, s), (a1 - 0.001, s))]))
    low = np.interp(u, [0, 0.10, 0.11, 0.45, 0.46, 0.80, 0.81, 1.2], [4.4, 4.4, 3.9, 3.9, 3.3, 3.3, 2.2, 2.2])
    climb = P['climb'] * (1 if P['art'] else np.interp(XX, [4, 10], [1.7, 1]))
    edge = rows_of(P['edge']) - climb * g + 2.4 * (vn(XX, 0 * XX, 5.0, 5) - 0.5)
    sun = ease((edge - YY) / P['soft'] + 0.5)
    jog = np.round(1.6 * (_hash(np.floor((YY + 2) / 3), 0 * YY, 7) - 0.5))
    for i, (pts, a1, b1) in enumerate(P['faces']):         # the wall's great planes: what each adds to the sunlit tone and to the shade
        f = poly(pts, jog * (1 if i % 2 else -1))
        lit, low = np.where(f, lit + a1, lit), np.where(f, low + b1, low)
    deep = g * P['deepen'] * (np.ones((N, N)) if P['art'] else np.maximum(np.clip((YY - 27) / 3, 0, 1), np.clip((10 - XX) / 3, 0, 1)))
    s = low + (lit - deep - low) * sun
    for line, down in P['sheets']:                        # the edges of the great curved sheets the rock sheds: a dark line and the paler lip under it
        for (x0, y0), (x1, y1) in zip(line, line[1:]):
            for x, y in pk.line(x0, y0, x1, y1):
                if 0 <= x < N and 0 <= y < N:
                    s[y, x] -= down
                    if y + 1 < N:
                        s[y + 1, x] += 0.4
    for x, y0, y1, down in P['streaks']:                  # dark streaks where snow water runs down the rock
        for y in range(y0, y1 + 1):
            s[y, min(N - 1, x + (y - y0) // 9)] -= down
    T.put(on, WALL, whole(np.clip(s, 0.6, 9.6), 2))
    for x0, y0, long, drop in P['ledges']:                 # thin broken snow on a ledge or two, aslant
        for q in range(long):
            T.dot(x0 + q, y0 + q // drop, 'wy_snow', 7.6 - g if y0 + q // drop < edge[y0, x0] - 2 else 4.4)


def ridge(T, P, g):
    """The low broken ridge beside the wall: blunt crags, each with one hand-laid face toward the sun that still holds the rose light at its top; the rest lies in blue shade."""
    for outline, face, top in P['ridge']:
        on = poly(outline)
        s = 2.2 + 0.9 * (vn(XX + 0.6 * YY, YY * 0.8, 2.8, 8) - 0.5) - 0.5 * np.clip((YY - top) / 14, 0, 1)
        jog = np.round(1.4 * (_hash(np.floor((YY + 1) / 2), 0 * YY, 5) - 0.5))
        s = np.where(poly(face, jog), 6.6 - 1.0 * g - 3.0 * np.clip((YY - top) / (12 - 3 * g), 0, 1), s)
        T.put(on, 'wy_alpenglow', whole(s, 2))


def low_dome(T, line, g):
    """A second, lower dome of smooth rock before the wall on the face: a rose crest toward the sun, blue shade on its far side."""
    crest = np.interp(XX, *zip(*line))
    on = (YY >= np.round(crest)) & (XX >= line[0][0]) & (XX <= line[-1][0]) & (YY < 38)
    d, u = YY - np.round(crest), (XX - line[0][0]) / (line[-1][0] - line[0][0])
    s = np.where(u + 0.05 * d < 0.50, 6.6, np.where(u + 0.03 * d < 0.70, 4.8, 2.8)) - np.where(u < 0.70, (0.55 + 0.2 * g) * np.clip(d - 1 + g, 0, 5), 0.1 * d)
    T.put(on, WALL, whole(np.clip(s - 0.8 * poly([(22, 27), (26, 31), (25, 39), (20, 39), (22, 33)]), 2.4, 9), 2))


def shelf(T, P, g):
    """The long level shelf of snow at the wall's foot, of uneven depth, and the broken rock between it and the water."""
    f = P['foot']
    T.put((YY >= f - 1 - np.round(1.6 * vn(XX, 0 * XX, 3.0, 9))) & (YY < f), 'wy_alpenglow', whole(1.0 + 1.0 * (vn(XX, YY * 1.6, 2.0, 4) > 0.45) + 1.2 * (vn(XX, YY * 1.6, 2.0, 4) > 0.72), 2))
    for top, low in P['snow']:
        x0, x1 = top[0][0], top[-1][0]
        a, b = rows_of(top), rows_of(low)
        on = (YY >= a) & (YY <= b) & (XX >= x0) & (XX <= x1)
        T.put(on, 'wy_snow', whole(np.where(YY == a, 6.6 - g, np.where(YY == b, 2.6, 4.6)), 2))
    for x, y0, y1, w in P['tongues']:                      # a few gullies of snow running up from it
        for y in range(y0, y1 + 1):
            for q in range(w if y > (y0 + y1) / 2 else 1):
                T.dot(x + q - (y1 - y) // 3, y, 'wy_snow', 4.6 - 1.2 * (q > 0))


# ---- the lake

LAKE = 'wy_wind_lake'
# how each material's step stands in the water
GLASS = {'wy_wind_wall': ([0, 2, 4, 5, 6.5, 8, 10], [1.0, 2.0, 3.4, 4.8, 6.2, 7.6, 8.6]), 'wy_alpenglow': ([0, 2, 4, 6, 10], [0.8, 1.6, 3.0, 4.6, 7.0]), 'wy_snow': ([0, 2, 6, 8], [2.6, 3.8, 6.0, 6.6]), 'wy_evening': ([0, 3, 6, 9], [2.4, 3.2, 4.4, 5.6])}


def lake(T, above, P, p):
    """Still, dark blue-green water with all that stands above it turned over in it, pressed a little; its rows waver in pairs, and where a trout's ring passes they slip apart for a moment."""
    f = P['foot']
    tone = np.zeros((N, N))
    for i, name in enumerate(above.names):
        at, to = GLASS[name]
        tone = np.where(above.name == i, np.interp(above.step, at, to), tone)
    pair = np.floor(YY / 2)
    sway = 0.5 * np.sin(pair * 2.1) + 0.7 * np.sin(2 * math.pi * p / BEATS + pair * 1.3)
    d = YY - f
    for x, y, half, strong in rings_at(p, P):              # inside a ring the mirror breaks: rows slip by turns left and right
        far = np.hypot(XX - x, (YY - y) / TILT)
        sway = sway + 2.4 * strong * np.where(pair % 2 > 0, 1, -1) * ((far < half + 1) & (far > half - 6))
    col = np.clip(XX + np.round(sway * np.clip(d / 4, 0, 1)), 0, N - 1).astype(int)
    row = np.clip(f - 1 - np.floor(d * P['press']), 0, N - 1).astype(int)
    s = tone[row, col] - 0.5 * np.clip(d / 16, 0, 1)
    part = np.clip(d / P['reach'], 0, 1) ** 1.5            # nearer us the water lets go of the picture: level pieces of its own dark blue-green open in it
    open_ = vn((XX + 1.5 * np.round(sway)) / 3.2, YY, 2.0, 12) < 0.46 * part
    pad = np.pad(open_, ((0, 0), (3, 3)), mode='edge')
    run = sum((np.all([pad[:, 3 + a + b:3 + a + b + N] for b in range(4)], axis=0)).astype(int) for a in (-3, -2, -1, 0)) > 0          # no dark piece shorter than four pixels
    s = np.where(run, 1.4 + 0.22 * (s - 1.4), s)
    s = np.where((d < 1) & (vn(XX, 0 * XX, 4.0, 2) > 0.3), 1.0, s)                            # the dark waterline
    T.put(d >= 0, LAKE, whole(s, 2))


TILT = 0.33


def rings_at(p, P):
    """The trout's rings on the water at pose p: (column, row, half width, strength)."""
    out = []
    for (x, y), born, most, life in P['rises']:
        age = (p - born) % BEATS
        if age < life:
            out.append((x, y, 1.6 + (most - 1.6) * (age / life) ** 0.8, 1 - (age / life) ** 1.6))
    return out


def rings(T, p, P):
    """Each ring a thin flattened loop: its near arc pale, its far one dark, its two ends faint, so that it is never a pair of bars."""
    for x, y, half, strong in rings_at(p, P):
        for h, k in ((half, 1.0), (half - 5, 0.6)):
            if h < 2:
                continue
            h = math.floor(h)
            deep = max(1, int(round(TILT * h)))
            for q in range(-h, h + 1):
                r = int(round(deep * math.sqrt(max(0.0, 1 - (q / (h + 0.3)) ** 2))))
                for row, lift in ((y + r, 3.2 if r else 1.8), (y - r, -1.8 if r else 1.8)):
                    c = x + q
                    if 0 <= c < N and P['foot'] < row < N and T.name[row, c] == T.index(LAKE):
                        T.dot(c, row, LAKE, min(9.0, T.step[row, c] + lift * k * strong))


# a small trout leaping, 5 px: climbing, over the top, going in; b back, s side, r rose stripe, t tail
TROUT = {'up': ['..bb', '.bss', 'tr..', 't...'], 'top': ['.bb..', 'tssr.', 't...b'], 'down': ['tb..', '.srb', '..sb']}
TROUT_INK = dict(b=('wy_cool', 4.6), s=('wy_snow', 8.6), r=('wy_alpenglow', 7.6), t=('wy_cool', 6.6))


# ---- the near shore

def slab(T, line, top=6.4, fall=0.35, seed=1, low=2.2):
    """One wide whaleback of granite the ice has smoothed, laid by its crest line alone: pale where it catches the sky, falling away in flat tones, with a dark seam where it meets the slab behind."""
    crest = rows_of(line)
    on = (YY >= crest) & (XX >= line[0][0]) & (XX <= line[-1][0])
    seam = (YY == crest - 1) & (XX >= line[0][0]) & (XX <= line[-1][0]) & (T.name == T.index('wy_wind_slab'))
    T.put(seam, 'wy_wind_slab', 1.4)
    d = YY - crest
    s = np.where(d < 1, top + 1.2, top - fall * d) + 1.0 * (vn(XX * 0.5, YY * 1.3, 3.0, seed) - 0.5)
    T.put(on, 'wy_wind_slab', whole(np.clip(s, low, 9), 1))


def crack(T, pts, deep=2.4):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for x, y in pk.line(x0, y0, x1, y1):
            if 0 <= x < N and 0 <= y < N and T.names[T.name[y, x]] == 'wy_wind_slab':
                T.step[y, x] = max(1.0, T.step[y, x] - deep)


def boulder(T, x, y, rx, ry, seed=0, lean=0.0, top=7.6, low=2.0):
    """A big rounded boulder the ice left: a worn solid in five flat tones, its left side to the light."""
    u, v = (XX - x + lean * (YY - y)) / rx, (YY - y) / ry
    on = np.abs(u) ** 2.4 + np.abs(v) ** 2.4 <= 1 + 0.10 * (vn(XX, YY, 3.0, seed) - 0.5)
    light = -0.74 * u - 0.55 * v + 0.28 * np.sqrt(np.clip(1 - np.clip(u * u + v * v, 0, 1), 0, 1))
    s = np.where(light > 0.66, top, np.where(light > 0.36, top - 1.2, np.where(light > 0.04, top - 2.6, np.where(light > -0.36, low + 1, low))))
    T.put(on, 'wy_wind_slab', whole(s, 1))


def tuft(T, x, foot, kind=0, light=0.0):
    """A tuft of mountain grass, its blades leaning one way."""
    for dx, tall, s in ((0, 3, 3.4), (1, 2, 2.0), (2, 4, 4.2), (3, 2, 2.6), (4, 3, 3.6), (5, 1, 1.8))[:(6, 4, 3)[kind]]:
        for q in range(tall):
            T.dot(x + dx + (q > 1), foot - q, 'wy_meadow', s + light + 0.7 * (q == tall - 1))


def flower(T, x, y, ramp, n=3):
    """A low cushion of small flowers: two or three uneven pixels over its own dark leaves."""
    T.dot(x - 1, y + 1, 'wy_meadow', 2.0)
    for dx, dy, s in ((0, 0, 7.4), (1, 1, 5.4), (0, 1, 2.2), (2, 0, 6.6), (1, 2, 2.0))[:n + 2]:
        T.dot(x + dx, y + dy, *((ramp, s) if s > 4 else ('wy_meadow', s)))


TENT = ['....pon....', '..pponnml..', '.ppokqnnml.', '.poksrlnml.', 'ppokrslnnml', 'ooksrsrlnml', 'jkkmnnmkkjj']


def tent(T, x, foot, glow):
    """The little dome tent, 10 by 7 px, its lit front toward us and its side turned away; glow: steps the lamp inside adds."""
    for j, row in enumerate(TENT):
        for i, ch in enumerate(row):
            if ch != '.':
                s = 'jklmnopqrs'.index(ch)
                T.dot(x + i, foot - len(TENT) + 1 + j, 'wy_wind_tent', min(9.6, s + glow * (0.9 if s > 4 else 0.4 if s > 2 else 0)))


# the angler, 8 px tall, facing the lake; h cap, f hair, s skin, c coat, d its shade, t legs, q the far leg
ANGLER = ['.hhh', '.fs.', 'dcc.', 'dcc.', 'dccs', '.qt.', '.qt.', '.q.t']
ANGLER_INK = dict(h=('wy_wind_tent', 8.4), f=('wy_coat', 1.6), s=('wy_skin', 8.0), c=('wy_cool', 4.6), d=('wy_cool', 2.4), t=('wy_coat', 2.6), q=('wy_coat', 1.2))
# the rod by name: its tip from the hand (columns, rows), then the line's points after the tip
RODS = {'rest': ((8, -5), [(11, -3), (13, 1), (14, 5)]), 'lift': ((6, -8), [(9, -6), (11, -2), (11, 2)]), 'back': ((2, -9), [(-1, -11), (-4, -10), (-6, -7)]), 'out': ((8, -6), [(12, -7), (16, -5), (18, -1)]),
        'laid': ((8, -5), [(12, -3), (15, 1), (17, 5)])}
CAST = [(0, 'rest'), (3, 'lift'), (4, 'back'), (6, 'out'), (7, 'laid'), (19, 'lift'), (20, 'rest')]


def angler(T, x, foot, p):
    T.sprite(ANGLER, x, foot, ANGLER_INK)
    tip, line = RODS[[n for q, n in CAST if p >= q][-1]]
    hx, hy = x + 3, foot - 3
    pts = [(hx + tip[0], hy + tip[1])] + [(hx + a, hy + b) for a, b in line]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for c, r in pk.line(x0, y0, x1, y1):
            if 0 <= c < N and 0 <= r < N and T.names[T.name[r, c]] == LAKE and T.step[r, c] > 2.2:        # lost over a dark piece of water, where it would cross
                T.dot(c, r, LAKE, min(8.6, T.step[r, c] + 1.4))
    for c, r in pk.line(hx, hy, hx + tip[0], hy + tip[1])[1:]:
        T.dot(c, r, 'wy_log', 7.6)


# ---- the picture

PLAN = {
    True: dict(
        art=True, sky=[(0, 0.5), (10, 2.5), (20, 5.0), (28, 7.5)], foot=31, press=1.5, left=-4, climb=4.0, deepen=0.8, soft=4.5, reach=24, faces=[([(23, 0), (27, 10), (25, 19), (28, 36), (20, 36), (19, 22), (21, 10)], -1.2, -0.6), ([(27, 0), (29, 10), (27, 19), (30, 36), (28, 36), (25, 19), (27, 10)], 0.7, 0.6), ([(36, 0), (38, 11), (36, 21), (38, 36), (34, 36), (32.6, 22), (34.4, 9)], -1.0, -0.6), ([(-2, 16), (5, 10), (8, 19), (5, 27), (8, 36), (-2, 36)], -0.9, 0.5)],
        ledges=[(9, 18, 6, 3), (17, 20, 2, 3), (28, 12, 4, 3), (40, 18, 4, 2)],
        lit=[(0, 8.8), (0.22, 8.2), (0.52, 7.6), (0.74, 6.6), (0.83, 5.0), (0.90, 3.4), (0.96, 2.6)],
        outline=[(-2, 34), (-2, 14), (1, 11), (5, 8), (10, 5.4), (16, 3.4), (23, 2), (31, 1.4), (36, 1.6), (40, 3), (43, 5.6), (45, 9), (46.2, 14), (46.8, 20), (47.4, 26), (49, 34)],
        edge=[(0, 25), (16, 22), (32, 19), (50, 14)],
        sheets=[([(8, 13), (13, 10), (18, 8)], 1.0)],
        streaks=[(14, 10, 17, 0.6), (30, 6, 11, 0.6), (11, 21, 26, 0.5)],
        ridge=[([(44, 34), (50, 28), (53, 25.4), (55, 25), (57, 27), (60, 34)], [(55, 24), (53, 25), (49, 28.6), (46, 33), (51, 33), (54, 28)], 25), ([(52, 34), (56, 27), (59, 23.4), (61, 20), (62.6, 19), (64, 20.6), (67, 22), (67, 34)], [(63.6, 18), (61, 18), (58, 23), (54, 31), (57, 33), (60, 27), (62, 23)], 19)],
        snow=[([(0, 27.6), (5, 26.4), (11, 26), (17, 27.4), (22, 28), (28, 27), (31, 27.4), (36, 28.4), (39, 29.4)], [(0, 29), (5, 30), (12, 29.4), (20, 29), (30, 29.6), (39, 29.4)]), ([(43, 29), (48, 27.6), (54, 28), (59, 27), (63, 27.6)], [(43, 29), (50, 29), (56, 30), (63, 29)])], tongues=[(60, 24, 27, 2)],
        rises=[((34, 43), 27, 13, 15), ((47, 40), 14, 12, 15)], leap=(47, 40), angler=(7, 47), tent=(47, 54),
        slabs=[([(0, 46), (6, 46.4), (14, 48), (20, 51), (25, 55)], 6.4, 0.5), ([(30, 64), (36, 56), (42, 53), (50, 51), (57, 50.4), (63, 51)], 6.4, 0.5), ([(0, 54), (8, 53), (17, 55), (26, 58), (34, 61), (40, 64)], 7.0, 0.5), ([(22, 64), (30, 60), (40, 58), (52, 59), (63, 57)], 6.8, 0.5)],
        cracks=[[(3, 48), (9, 51)], [(6, 55), (12, 59), (14, 63)], [(20, 57), (17, 61)], [(44, 60), (40, 63)], [(52, 60), (56, 63)]],
        grass=[(44, 54.6), (48, 53.6), (56, 53.4), (60, 54), (63, 53.6)], grass_foot=[(44, 55), (50, 57), (58, 57), (63, 56)], boulders=[(60, 49, 5.5, 5.0, 4, -0.1), (1, 60, 6, 4.6, 7, 0.1)],
        tufts=[(43, 56, 1, 0), (57, 57, 0, 0), (26, 60, 0, 0), (14, 54, 1, 0), (48, 63, 0, 0.4), (4, 63, 0, 0)], flowers=[(30, 58, 'wy_warm', 3), (53, 57, 'wy_snow', 3), (45, 62, 'wy_warm', 3), (10, 61, 'wy_snow', 3)]),
}
PLAN[False] = dict(
    PLAN[True], art=False, sky=[(0, 2.5), (12, 4.0), (22, 5.75), (30, 7.25), (38, 8.25)], foot=38, left=-16, climb=2.0, soft=3.0, reach=22,
    faces=[([(4, -2), (6, 8), (4.4, 17), (7, 27), (6, 41), (1, 41), (2, 27), (0.6, 16), (2, 6)], -1.5, -0.7), ([(6, -2), (7.4, 8), (6, 17), (8.4, 27), (7.4, 41), (6, 41), (7, 27), (4.4, 17), (6, 8)], 0.5, 0.5), ([(9, 2), (11, 12), (10, 20), (12.4, 30), (12, 41), (10, 41), (10, 30), (8.4, 20), (9.4, 12)], -1.2, -0.5)],
    ledges=[(6, 12, 4, 3), (0, 20, 3, 2), (9, 29, 4, 3)], sheets=[], streaks=[(6, 3, 9, 0.5)],
    lit=[(0, 8.4), (0.60, 7.8), (0.80, 6.8), (0.88, 5.2), (0.93, 3.6), (0.97, 2.8)],
    outline=[(-2, 41), (-2, -2), (2, -1), (5, 0.4), (8, 2.6), (10.6, 5.4), (12.6, 9), (14.2, 13), (15.4, 18), (16, 24), (17, 32), (18.6, 41)],
    dome=[(13, 33), (16, 31), (20, 29), (25, 28), (30, 28.6), (34, 30.6), (37, 34), (39, 41)],
    edge=[(0, 27), (6, 30), (10, 32), (40, 32)],
    ridge=[([(34, 41), (40, 35), (43, 32.4), (45, 32), (47, 34), (49, 35), (53, 41)], [(45, 31), (43, 32), (39, 36), (37, 39), (42, 39), (44.6, 35)], 32),
           ([(46, 41), (52, 33), (55, 29), (57, 26), (59, 25), (61, 27), (62, 27.4), (64, 30), (67, 31), (67, 41)], [(59, 24), (57, 25), (54, 30), (49, 37), (53, 39), (56, 33), (58.6, 29)], 25)],
    snow=[([(0, 34.6), (5, 33.4), (11, 33), (17, 34.4), (22, 35), (28, 34), (31, 34.4), (36, 35.4), (39, 36.4)], [(0, 36), (5, 37), (12, 36.4), (20, 36), (30, 36.6), (39, 36.4)]), ([(43, 36), (48, 34.6), (54, 35), (59, 34), (63, 34.6)], [(43, 36), (50, 36), (56, 37), (63, 36)])], tongues=[(57, 30, 34, 2)],
    rises=[((33, 48), 27, 13, 15), ((45, 45), 14, 12, 15)], leap=(45, 45), angler=(7, 51), tent=(48, 56),
    slabs=[([(0, 50), (6, 50.4), (14, 52), (20, 54), (25, 58)], 6.4, 0.5), ([(30, 64), (36, 59), (42, 56), (50, 54), (57, 53.4), (63, 54)], 6.4, 0.5), ([(0, 57), (8, 56), (17, 58), (26, 61), (34, 64)], 7.0, 0.5), ([(22, 64), (30, 62.4), (40, 60.6), (52, 61), (63, 59)], 6.8, 0.5)],
    cracks=[[(3, 52), (9, 54)], [(6, 58), (12, 62)], [(44, 62), (42, 63)]],
    grass=[(45, 56.6), (49, 55.6), (56, 55.4), (60, 56), (63, 55.6)], grass_foot=[(45, 57), (50, 59), (58, 59), (63, 58)], boulders=[(61, 51, 5.5, 5.0, 4, -0.1), (1, 62, 6, 4.6, 7, 0.1)],
    tufts=[(43, 58, 1, 0), (58, 59, 0, 0), (26, 63, 0, 0), (14, 57, 1, 0)], flowers=[(30, 61, 'wy_warm', 3), (54, 59, 'wy_snow', 3)])


def story(p):
    """How far the glow has deepened at pose p: none at the loop's ends."""
    return float(ease((p - 3) / 13) * (1 - ease((p - 18) / 12)))


def far(P, g, plain=False):
    """All that stands beyond the water; plain: without the wall's cracks and streaks, as the lake shows it."""
    T = Tones()
    sky(T, P['sky'])
    ridge(T, P, g)
    wall(T, dict(P, sheets=[], streaks=[], ledges=[], faces=P['faces'][:1]) if plain else P, g)
    if 'dome' in P:
        low_dome(T, P['dome'], g)
    shelf(T, P, g)
    return T


def scene(art, p=0):
    P, g = PLAN[art], whole(story(p), 8)
    T = Tones()
    over(T, far(P, g))
    lake(T, far(P, g, plain=True), P, p)
    rings(T, p, P)
    x, y = P['leap']
    for q, pose, dx, dy in ((12, 'up', -5, -1), (13, 'top', -2, -3), (14, 'down', 1, 0)):
        if p == q:
            T.sprite(TROUT[pose], x + dx, y + dy, TROUT_INK)
    for line, top, fall in P['slabs']:
        slab(T, line, top, fall, seed=int(line[0][1]))
    for c in P['cracks']:
        crack(T, c)
    for bx, by, rx, ry, s, lean in P['boulders']:
        boulder(T, bx, by, rx, ry, s, lean)
    a, b = P['grass'], P['grass_foot']
    on = (YY >= rows_of(a)) & (YY <= rows_of(b)) & (XX >= a[0][0]) & (XX <= a[-1][0])
    T.put(on, 'wy_meadow', whole(2.4 + 1.6 * (vn(XX, YY, 2.0, 6) - 0.4), 1))
    tx, ty = P['tent']
    glow = 1.4 * g
    warm = (3.0 + 1.6 * g) * np.exp(-((XX - tx - 3) / 8) ** 2 - ((YY - ty - 1.5) / 2.6) ** 2)
    T.step = np.where((T.step >= 0) & (YY > ty - 1) & (T.name == T.index('wy_meadow')), np.clip(T.step + whole(warm, 1), 0, 9), T.step)
    for q in P['tufts']:
        tuft(T, *q)
    for q in P['flowers']:
        flower(T, *q)
    uncross(T)
    tent(T, tx, ty, glow)
    angler(T, *P['angler'], p)
    return T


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'wall')


if __name__ == '__main__':
    assert min(s for _, s in PLAN[False]['sky']) >= SAFE_EVENING
    skies = {'evening': [(y, pk.shade('wy_evening', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
