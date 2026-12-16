"""wind-river-alpine-lake: last light on blocky granite towers over a high lake in the Wind River Range, for the Wyoming series on a 64x64 LED panel.

The picture. A bare bowl above the trees. Three massive, unlike granite towers stand shoulder to shoulder behind a long shelf of snow: a broad one with a slanting flat top, a narrower, taller one with its tip broken off, a low
one; coral and peach above, lilac and blue below, with grey-blue cracks. A dark blue-green lake holds them as broken upright bands. A low broken ridge runs on beside them. Near us lie slabs the ice has smoothed, two big
boulders, grass and a few small flowers, a little dome tent lit from inside and an angler with a fly rod. The towers are our own, in the manner of the range's granite, not portraits of named peaks.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A ring is spreading where a trout rose; the angler lifts the rod and casts toward it; the blue shade climbs the towers, the glow deepens in rock and
water and the tent's lamp brightens; a trout leaps elsewhere and its ring breaks the mirror; the light softly returns and the first trout rises again.

The face. One tower with a stepped, upright side fills the left column, the low ridge runs on to the right, and the text stands on plain evening sky. Nothing at x 10-54 above row 28 changes.

Helpers worth copying: towers (blocky granite: an outline of straight steps, tall planes lit or shaded, cracks, joints, ledges, and a shade line that climbs), shelf (snow), lake with GLASS (a mirror on one water ramp, made of
upright bands, fading by rows, broken by rings), rings, slab and crack (ice-smoothed granite), boulder, tent (11 px), angler with RODS and CAST."""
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
        "description": "Last light glows coral on granite towers and in the still lake below them, high in Wyoming's Wind River Range. A small tent is lit, a trout rises and an angler casts. "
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
    # bare granite at last light: grey-blue shade (0-2), lilac (3-4), ochre rose (5-6), coral (7-8), peach (9-10)
    'wy_wind_wall': pk.make_ramp(['#26385E', '#4E6092', '#887AAC', '#D0767E', '#F69A7E', '#FFD6B0']),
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


# ---- the granite towers

WALL = 'wy_wind_wall'


def rows_of(line):
    """The row of a hand-laid (column, row) line in each column, as a picture."""
    return np.broadcast_to(np.round(np.interp(XX[0], *zip(*line))), (N, N))


def towers(T, P, g, plain=False):
    """Massive upright blocks of granite standing shoulder to shoulder, far ones first. Each has an outline of straight lines that step and break, and is cut from top to foot into tall planes of unlike width, the ones turned to the
    sun lit and the others blue. g: how far the alpenglow has deepened, 0 to 1: the blue shade of the valley climbs from the foot along a soft edge. plain: the lake's own version of them,
    upright bands of one width with no tops, cracks, joints or ledges, so that the picture in the water never closes to a point."""
    climb = P['climb'] * (1 if P['art'] else np.interp(XX, [4, 10], [1.7, 1]))
    still_ = rows_of(P['edge']) + 2.0 * (vn(XX, 0 * XX, 3.0, 5) - 0.5)
    sun = ease((still_ - climb * g - YY) / P['soft'] + 0.5)
    deep = g * P['deepen'] * (np.ones((N, N)) if P['art'] else np.maximum(np.clip((YY - 27) / 3, 0, 1), np.clip((10 - XX) / 3, 0, 1)))
    for n, (outline, planes, cracks, joints, ledges) in enumerate(P['glass'] if plain else P['towers']):
        on = poly(outline)
        s = np.zeros((N, N))
        for i, (x0, x1, lit, low) in enumerate(planes):    # each plane from its left corner, a line from (x0, top) to (x1, foot) that steps aside by a pixel here and there, to the next one's
            corner = x0 + (x1 - x0) * YY / P['foot'] + (0 if plain else 1) * np.round(1.3 * (_hash(np.floor((YY + 3 * i + 5 * n) / 7), i, 11 + n) - 0.5))
            block = np.floor((YY + 4 * i + 2 * n) / (6 + i % 3))
            grain = (0 if plain else 0.9) * (_hash(block, i, 21 + n) - 0.5)
            tone = low + 0.5 * grain + (lit + grain * (lit > 4.5) - deep * (lit > 4.5) - low) * sun
            s = np.where(XX >= np.round(corner), tone, s)
        if not plain:
            for x, y0, y1 in cracks:                       # upright cracks, grey-blue even in the sun
                for y in range(y0, y1 + 1):
                    c = x + (y > (y0 + y1) / 2)
                    s[y, c] = 3.0 - 1.4 * (1 - sun[y, c])
            for x, y, long in joints:                      # short level joints between blocks
                s[y, x:x + long] -= 1.3
        T.put(on, WALL, whole(np.clip(s, 0.6, 9.6), 2))
        if not plain:
            for x, y, long in ledges:                      # thin snow on a ledge, broken and one row uneven
                for q in range(long):
                    if on[y, min(N - 1, x + q)]:
                        T.dot(x + q, y + (q >= long - 2), 'wy_snow', 7.6 if y < still_[y, x] - 3 else 4.4)
    for line, w in () if plain else P['gullies']:                           # snow lying between two towers, widening downward
        (_, y0), (_, y1) = line[0], line[-1]
        for y in range(int(y0), int(y1) + 1):
            x = np.interp(y, [q[1] for q in line], [q[0] for q in line])
            for q in range(1 + int((w - 1) * (y - y0) / (y1 - y0) + 0.5)):
                T.dot(x + q, y, 'wy_snow', (5.6 if y < still_[y, int(x)] - 3 else 3.8) - 1.4 * (q > 0))


def ridge(T, P, g):
    """The low broken ridge beside the towers: blunt crags, each with one hand-laid face toward the sun that still holds the rose light at its top; the rest lies in blue shade."""
    for outline, face, top in P['ridge']:
        on = poly(outline)
        s = 2.2 + 0.9 * (vn(XX + 0.6 * YY, YY * 0.8, 2.8, 8) - 0.5) - 0.5 * np.clip((YY - top) / 14, 0, 1)
        jog = np.round(1.4 * (_hash(np.floor((YY + 1) / 2), 0 * YY, 5) - 0.5))
        s = np.where(poly(face, jog), 6.6 - 1.0 * g - 3.0 * np.clip((YY - top) / (12 - 3 * g), 0, 1), s)
        T.put(on, 'wy_alpenglow', whole(s, 2))


def shelf(T, P, g):
    """The long level shelf of snow at the towers' foot, of uneven depth, and the broken rock between it and the water."""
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
GLASS = {'wy_wind_wall': ([0, 2, 4, 5, 6.5, 8, 10], [1.6, 2.6, 4.2, 5.0, 6.1, 7.0, 7.8]), 'wy_alpenglow': ([0, 2, 4, 6, 10], [0.8, 1.6, 3.0, 4.2, 5.6]), 'wy_snow': ([0, 2, 6, 8], [2.2, 3.2, 4.6, 5.2]), 'wy_evening': ([0, 3, 6, 9], [1.5, 2.0, 2.6, 3.3])}


def lake(T, above, P, p):
    """Still, dark blue-green water with all that stands above it turned over in it, pressed a little; its rows waver in pairs, and where a trout's ring passes they slip apart for a moment."""
    f = P['foot']
    tone = np.zeros((N, N))
    for i, name in enumerate(above.names):
        at, to = GLASS[name]
        tone = np.where(above.name == i, np.interp(above.step, at, to), tone)
    pair = np.floor(YY / 2)
    sway = 0.35 * np.sin(pair * 2.1) + 0.6 * np.sin(2 * math.pi * p / BEATS + pair * 1.3)
    d = YY - f
    for x, y, half, strong in rings_at(p, P):              # inside a ring the mirror breaks: rows slip by turns left and right
        far = np.hypot(XX - x, (YY - y) / TILT)
        sway = sway + 1.7 * strong * np.where(pair % 2 > 0, 1, -1) * ((far < half + 1) & (far > half - 6))
    col = np.clip(XX + np.round(sway * np.clip(d / 4, 0, 1)), 0, N - 1).astype(int)
    row = np.clip(f - 1 - np.floor(d * P['press']), 0, N - 1).astype(int)
    s = tone[row, col] - 0.5 * np.clip(d / 16, 0, 1)
    u = np.clip(d / P['reach'], 0, 1)                      # nearer us the water lets go of the picture: it pales row by row, and ragged level pieces of plain water open in it
    s = s + (1.8 - s) * 0.7 * np.clip((u - 0.5) / 0.5, 0, 1)
    gone = np.clip((u - 0.55) / 0.40, 0, 1) ** 1.4                # toward its end whole ragged rows of it are missing
    row_ = _hash(np.floor(d), 0 * d, 31)                   # some rows break far more than others
    open_ = vn((XX + 1.5 * np.round(sway)) / 4.0, YY, 1.6, 12) < (0.05 + 0.40 * u) * (0.2 + 1.3 * row_)
    open_ |= _hash(np.floor(d), np.floor((XX + 5 * _hash(d, 1, 3)) / 9), 41) < gone
    pad = np.pad(open_, ((0, 0), (3, 3)), mode='edge')
    run = sum((np.all([pad[:, 3 + a + b:3 + a + b + N] for b in range(4)], axis=0)).astype(int) for a in (-3, -2, -1, 0)) > 0          # no dark piece shorter than four pixels
    s = np.where(run & (d > 2), 1.5 + 0.18 * (s - 1.5), s)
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
            if 0 <= c < N and 0 <= r < N and T.names[T.name[r, c]] == LAKE and T.step[r, c] > 1.6:        # lost over a dark piece of water, where it would cross
                T.dot(c, r, LAKE, min(8.6, T.step[r, c] + 1.4))
    for c, r in pk.line(hx, hy, hx + tip[0], hy + tip[1])[1:]:
        T.dot(c, r, 'wy_log', 7.6)


# ---- the picture

PLAN = {
    True: dict(
        art=True, sky=[(0, 0.5), (10, 2.5), (20, 5.0), (28, 7.5)], foot=31, press=1.45, climb=4.0, deepen=0.8, soft=4.5, reach=26, edge=[(0, 23), (16, 22), (32, 18), (50, 18)],
        towers=[  # each: outline, planes (corner at the top, at the foot, sunlit tone, shaded tone), cracks (column, rows), joints (column, row, length), snow ledges (column, row, length)
            # the low one on the right
            ([(35, 34), (37, 16), (41, 14.6), (41.4, 13), (46.6, 11.4), (47, 17.4), (48.6, 18), (49, 25), (50.6, 25.6), (51.4, 34)], [(30, 30, 7.6, 3.6), (42.6, 43.4, 6.2, 3.0), (45.4, 46.6, 3.2, 2.0)], [(41, 17, 26), (44, 21, 28)], [(43, 19, 2)], [(37, 21, 5)]),
            # the narrow, tall one: its left side stepped, its right side sheer, the tip broken off aslant
            ([(19, 34), (20, 15), (23.4, 13.6), (23.8, 9), (27, 7.6), (27.4, 4), (30, 2.8), (34.4, 0.6), (35.6, 1.8), (36, 12), (37.2, 12.6), (37.6, 24), (38.8, 24.6), (39.4, 34)],
             [(17, 17, 8.0, 4.0), (26.6, 26, 6.4, 3.0), (29, 29.6, 8.4, 4.2), (33, 34, 4.0, 2.3), (35, 37, 2.8, 1.8)], [(28, 10, 21), (32, 5, 14), (31, 21, 28)], [(29, 12, 3), (24, 18, 2), (29, 18, 2)], [(29, 16, 5), (23, 15, 3)]),
            # the broad one with its slanting flat top and square shoulder
            ([(-2, 34), (-2, 15), (3.4, 13), (3.8, 8.4), (10, 6.4), (18.4, 3.8), (19, 9.6), (20.6, 10), (21, 21), (22.4, 21.4), (23.2, 34)],
             [(-3, -3, 8.2, 4.4), (3.6, 4, 8.6, 4.4), (8.6, 8, 6.8, 3.4), (11, 12, 8.0, 4.0), (16.4, 17, 4.2, 2.6), (19, 20.4, 3.0, 2.0)], [(2, 16, 26), (7, 10, 21), (13, 6, 13), (15, 17, 28)], [(5, 13, 3), (12, 15, 2), (12, 23, 3)], [(9, 11, 6), (4, 20, 4)])],
        glass=[  # the towers as the lake shows them: (outline, planes, and nothing more)
            ([(39, 34), (39, 12), (48, 12), (48, 34)], [(30, 30, 7.2, 3.6), (43, 43, 5.8, 3.0), (46, 46, 3.2, 2.0)], [], [], []),
            ([(25, 34), (25, -2), (37, -2), (37, 34)], [(20, 20, 7.6, 4.0), (28, 28, 6.4, 3.2), (30, 30, 8.2, 4.2), (34, 34, 3.8, 2.2)], [], [], []),
            ([(-2, 34), (-2, -2), (21, -2), (21, 34)], [(-3, -3, 8.2, 4.4), (8, 8, 6.8, 3.4), (11, 11, 7.8, 4.0), (17, 17, 4.0, 2.6)], [], [], [])],
        gullies=[([(21, 15), (22, 21), (22, 28)], 3)],
        ridge=[([(44, 34), (50, 28), (53, 25.4), (55, 25), (57, 27), (60, 34)], [(55, 24), (53, 25), (49, 28.6), (46, 33), (51, 33), (54, 28)], 25), ([(52, 34), (56, 27), (59, 23.4), (61, 20), (62.6, 19), (64, 20.6), (67, 22), (67, 34)], [(63.6, 18), (61, 18), (58, 23), (54, 31), (57, 33), (60, 27), (62, 23)], 19)],
        snow=[([(0, 27.6), (5, 26.4), (11, 26), (17, 27.4), (22, 28), (28, 27), (31, 27.4), (36, 28.4), (39, 29.4)], [(0, 29), (5, 30), (12, 29.4), (20, 29), (30, 29.6), (39, 29.4)]), ([(43, 29), (48, 27.6), (54, 28), (59, 27), (63, 27.6)], [(43, 29), (50, 29), (56, 30), (63, 29)])], tongues=[(60, 24, 27, 2)],
        rises=[((34, 43), 27, 13, 15), ((47, 40), 14, 12, 15)], leap=(47, 40), angler=(7, 47), tent=(47, 54),
        slabs=[([(0, 46), (6, 46.4), (14, 48), (20, 51), (25, 55)], 6.4, 0.5), ([(30, 64), (36, 56), (42, 53), (50, 51), (57, 50.4), (63, 51)], 6.4, 0.5), ([(0, 54), (8, 53), (17, 55), (26, 58), (34, 61), (40, 64)], 7.0, 0.5), ([(22, 64), (30, 60), (40, 58), (52, 59), (63, 57)], 6.8, 0.5)],
        cracks=[[(3, 48), (9, 51)], [(6, 55), (12, 59), (14, 63)], [(20, 57), (17, 61)], [(44, 60), (40, 63)], [(52, 60), (56, 63)]],
        grass=[(44, 54.6), (48, 53.6), (56, 53.4), (60, 54), (63, 53.6)], grass_foot=[(44, 55), (50, 57), (58, 57), (63, 56)], boulders=[(60, 49, 5.5, 5.0, 4, -0.1), (1, 60, 6, 4.6, 7, 0.1)],
        tufts=[(43, 56, 1, 0), (57, 57, 0, 0), (26, 60, 0, 0), (14, 54, 1, 0), (48, 63, 0, 0.4), (4, 63, 0, 0)], flowers=[(30, 58, 'wy_warm', 3), (53, 57, 'wy_snow', 3), (45, 62, 'wy_warm', 3), (10, 61, 'wy_snow', 3)]),
}
PLAN[False] = dict(
    PLAN[True], art=False, sky=[(0, 2.5), (12, 4.0), (22, 5.75), (30, 7.25), (38, 8.25)], foot=38, press=1.7, climb=2.0, soft=3.0, reach=19, edge=[(0, 27), (6, 30), (10, 32), (40, 32)],
    towers=[
        ([(13, 41), (15, 31), (18, 30.6), (18.4, 28.6), (23, 28), (23.4, 30.4), (26, 30.8), (26.4, 33.4), (29, 34), (30, 41)], [(10, 10, 6.6, 3.8), (20.6, 21, 4.6, 2.8), (23.4, 24.4, 3.2, 2.0)], [(19, 31, 36)], [], []),
        ([(-2, 41), (-2, 5), (1, 4.6), (1.4, 1.6), (4, 1), (7.4, 0.6), (7.8, 3.4), (9.6, 4), (10, 12), (11.8, 12.4), (12.2, 22), (13.8, 22.4), (14.2, 30), (15.8, 30.4), (16.4, 41)],
         [(-3, -3, 8.2, 4.4), (1.6, 2, 8.6, 4.4), (4.4, 4.6, 6.8, 3.4), (6, 7, 7.8, 4.0), (9, 10.4, 4.0, 2.4), (11, 13.4, 3.0, 1.9)], [(1, 7, 20), (3, 8, 15), (5, 19, 33), (8, 8, 17), (10, 20, 33)], [(2, 13, 2), (6, 23, 3), (2, 26, 2)], [(5, 15, 4), (0, 23, 3)])],
    glass=[([(-2, 41), (-2, -2), (14, -2), (14, 41)], [(-3, -3, 8.2, 4.4), (4, 4, 6.8, 3.4), (6, 6, 7.8, 4.0), (10, 10, 3.8, 2.4)], [], [], []), ([(17, 41), (17, 30), (25, 30), (25, 41)], [(10, 10, 5.6, 3.6), (21, 21, 4.0, 2.4)], [], [], [])],
    gullies=[],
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
    """All that stands beyond the water; plain: as the lake shows it, the towers as upright bands."""
    T = Tones()
    sky(T, P['sky'])
    ridge(T, P, g)
    towers(T, P, g, plain)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'granite')


if __name__ == '__main__':
    assert min(s for _, s in PLAN[False]['sky']) >= SAFE_EVENING
    skies = {'evening': [(y, pk.shade('wy_evening', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
