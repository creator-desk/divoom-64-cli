"""hay-bales-shore: round hay bales on a shorn gold field above the sea, for the Prince Edward Island series on a 64x64 LED panel.

The picture. One near bale lies a little turned, so that its wound end and its sunlit round side both show; four more stand farther off at unlike distances and angles. The sun is low on the right, and every bale throws a
long violet shadow to the left. The field is mown in stripes of gold and pale green-gold that narrow toward the land's edge, where long grass and wild flowers stand above a red cliff and the blue sea. A red barn with a
slate roof and a few spruces stand at the far left, and a female northern harrier, brown with a white rump, quarters the stubble.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A vole looks out from behind the near bale. The harrier glides in, tilts, hangs a moment and drops behind the bale just after the vole has
whisked back; she rises without it and flies off over the sea, and comes in again from the left. Meanwhile a cloud's shadow slides over the stripes and one breath of wind leans the grass and the loose straws.

The face. The same field lies lower under plain sky; the bird stays below row 27.

How it is drawn. One small camera over the sloping field (View) gives each pixel its place on the ground in metres. bale() sends rays to a cylinder with a flat foot, so each bale has its true turn and size, and shadow()
looks from the ground toward the sun past the same cylinders. Text pair, ramps and the helpers down to uncross() are the series' own, from red_cliffs_cavendish.py."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hay-bales-shore'
FRAMES, SPEED = 48, 200
META = {"title": "Hay by the Sea", "category": "nature",
        "description": "Round hay bales cast long shadows on a shorn gold field above the sea on Prince Edward Island, while a harrier hunts low over the stubble near a red barn. "
                       "#pei #farm #pixelart"}
# the series' dark pair, for pale skies: a clock in deep field green and a date in red clay
TEXT = ('#08342C', '#5C120E')

# Ramps: shadow .. full light, 11 steps (0-10). The series' own first, then this picture's.
pk.register_ramps({
    # cream cloud: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'pe_cloud': pk.make_ramp(['#8A9CD4', '#B0BAE4', '#D6D2E8', '#F4E0DE', '#FFF0DA', '#FFFCF0']),
    # pale blue sea: deep (0-2), blue (3-4), clear blue (5-6), pale blue (7-8), shine (9-10)
    'pe_sea': pk.make_ramp(['#144E8E', '#2476B4', '#48A0D2', '#82C8E4', '#BCE4EE', '#F8F8EC']),
    # white paint, most of it in shade, foam and sails: blue (0-2), pale blue (3-5), cool white (6-7), warm white (8-10)
    'pe_white': pk.make_ramp(['#4A72B8', '#7E9ED8', '#B2CAEC', '#DCE6F4', '#FFF6E6', '#FFFFF8']),
    # red sandstone: violet plum (0-1), plum (2-3), brick (4-5), red rose (6), rose (7-8), lit edge (9-10)
    'pe_cliff': pk.make_ramp(['#38124C', '#6E2050', '#AA3044', '#DC5046', '#F28472', '#FFC8B0']),
    # mint grass: blue shade (0-1), deep mint (2-3), green mint (4-5), mint (6-7), sunlit mint (8-10)
    'pe_grass': pk.make_ramp(['#0E4658', '#147660', '#36AA6E', '#76D28A', '#B8ECA4', '#F2FCC8']),
    # deep green field and potato leaf: blue shade (0-1), deep green (2-3), leaf green (4-6), light leaf (7-8), sunlit (9-10)
    'pe_field': pk.make_ramp(['#0A2A46', '#0E4C4E', '#1A7048', '#3C9A4C', '#86C45C', '#DEEE94']),
    # potato blossom, white and mauve: violet (0-2), mauve (3-5), pale mauve (6-7), white (8-10)
    'pe_blossom': pk.make_ramp(['#4E468C', '#8470BC', '#B8A0DE', '#DEC8F2', '#F8ECF6', '#FFFFFA']),
    # strawberries, red paint and red cloth: wine (0-1), dark red (2-3), berry red (4-5), coral (6-7), pale (8-10)
    'pe_berry': pk.make_ramp(['#480C3E', '#8C1444', '#CC1E40', '#F44C4A', '#FF8E80', '#FFD6C6']),
    # yellow paint, boats and cloth: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'pe_butter': pk.make_ramp(['#6A2C46', '#B86242', '#F29E3A', '#FFCC48', '#FFE88A', '#FFFAD4']),
    # mussel shells, cormorants, roofs and anything blue-black: ink (0-2), blue black (3-4), slate blue (5-6), sheen (7-8), pale (9-10)
    'pe_mussel': pk.make_ramp(['#080C26', '#161E48', '#2C3A70', '#5464A0', '#949ED0', '#DEDEF2']),
    # late golden sky: soft blue (0-2), pale blue (3-4), cream (5-6), peach cream (7-8), peach (9-10); safe behind the dark pair from 0.5
    'pe_hayfield_sky': pk.make_ramp(['#3E7CCE', '#76AEE8', '#B6D4F0', '#EEE4DA', '#FFDCB4', '#FFC49A']),
    # wound straw: violet plum (0-1), russet plum (2-3), honey (4-5), gold (6-7), pale straw (8-10)
    'pe_hayfield_straw': pk.make_ramp(['#46306A', '#824A60', '#BC7638', '#E8A83E', '#FCD46E', '#FFF2BC']),
    # shorn stubble, gold: violet (0-1), mauve plum (2-3), honey (4-5), gold (6-7), pale (8-10)
    'pe_hayfield_gold': pk.make_ramp(['#4C3C7C', '#82547A', '#C88842', '#E0A63E', '#F4C660', '#FFE8A0']),
    # shorn stubble, the swaths between: blue violet (0-1), slate green (2-3), olive (4-5), pale green-gold (6-7), pale (8-10)
    'pe_hayfield_green': pk.make_ramp(['#443E7C', '#7C5F6C', '#9C8A40', '#C2AE44', '#E2CC68', '#F4ECAE']),
    # the harrier: near black (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'pe_hayfield_hawk': pk.make_ramp(['#22142E', '#4C2C34', '#7E5238', '#AC7E4C', '#DCB474', '#F8E4B8']),
})
FINE = ('pe_hayfield_sky',)            # the ramp laid in quarter steps; the others in half steps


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


def over(A, B, on=None):
    """Lay the painting B over A, where `on` is true."""
    on = (B.step >= 0) if on is None else (B.step >= 0) & on
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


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


def sky(T, stops, glow=None, ramp='pe_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- the field in metres

SUN_DIR = (0.97, 0.24)                # toward the sun along the ground: right, and a little behind us (so shadows run left and slightly away)
SUN_TAN = 0.44                        # the sun's height: a shadow is a little over twice as long as the bale is high
RADIUS, LONG, CENTRE = 0.75, 1.20, 0.69          # a bale: radius, length, and its middle above the ground (less than the radius: it has settled on a flat foot)


class View:
    """The field seen by one small camera: vanish is the row its plane runs to (below the sea's horizon, as the land slopes down toward the cliff), high the eye above it in metres, zoom the pixels to a metre at 1 m."""

    def __init__(self, vanish, high, zoom=70.0, middle=32.0):
        self.vanish, self.high, self.zoom, self.middle = vanish, high, zoom, middle

    def place(self, x, y):
        """The place on the ground (right, away) of a point of the panel, and the pixels to a metre there."""
        s = np.maximum(np.asarray(y, float) - self.vanish, 0.05) / self.high
        return (np.asarray(x, float) - self.middle) / s, self.zoom / s, s


def hit(gx, gz, h, spot):
    """Whether a point at height h over (gx, gz) lies in the bale at spot (right, away, turn in degrees)."""
    a = math.radians(spot[2])
    u = (gx - spot[0]) * math.cos(a) + (gz - spot[1]) * math.sin(a)
    v = -(gx - spot[0]) * math.sin(a) + (gz - spot[1]) * math.cos(a)
    return (np.abs(u) < LONG / 2) & (v * v + (h - CENTRE) ** 2 < RADIUS ** 2)


def shadow(V, spots, per=3):
    """How much of each pixel's ground lies in the shade of the bales (0..1)."""
    out = np.zeros((N, N))
    for j in range(per):
        for i in range(per):
            gx, gz, _ = V.place(XX + (i + 0.5) / per - 0.5, YY + (j + 0.5) / per - 0.5)
            dark = np.zeros((N, N), bool)
            for t in np.linspace(0.02, 1.46 / SUN_TAN, 44):
                for spot in spots:
                    dark |= hit(gx + t * SUN_DIR[0], gz - t * SUN_DIR[1], t * SUN_TAN, spot)
            out += dark
    return out / per ** 2


def bale(T, V, spot, light=0.0, seed=1, big=False):
    """A round bale lying on its side. Each pixel sends 16 rays to a cylinder; the wound end gets a loose broken spiral, the round side strands that run round it, both in flat steps, with a shaggy edge on the big one."""
    per = 4
    a = math.radians(spot[2])
    ax, az = math.cos(a), math.sin(a)
    tone, count = np.zeros((N, N)), np.zeros((N, N))
    rough = (vn(XX, YY, 1.6, seed) - 0.5) * (0.085 if big else 0.0)
    for j in range(per):
        for i in range(per):
            dx = (XX + (i + 0.5) / per - 0.5 - V.middle) / V.zoom
            dy = -(YY + (j + 0.5) / per - 0.5 - V.vanish) / V.zoom
            du, dv = dx * ax + az, ax - dx * az
            ou, ov, oh = -spot[0] * ax - spot[1] * az, spot[0] * az - spot[1] * ax, V.high - CENTRE
            best, own = np.full((N, N), 1e9), np.full((N, N), np.nan)
            R = RADIUS * (1 + rough)
            for end in (-1, 1):                                                  # the two wound ends
                t = (end * LONG / 2 - ou) / np.where(np.abs(du) < 1e-6, 1e-6, du)
                v, h = ov + t * dv, oh + t * dy
                on = (t > 0) & (np.hypot(v, h) < R) & (h > -CENTRE) & (end * du < 0)
                r, th = np.hypot(v, h) / RADIUS, np.arctan2(h, v * end)
                own = np.where(on & (t < best), wound(r, th, big, seed), own)
                best = np.where(on & (t < best), t, best)
            A, B, C = dv ** 2 + dy ** 2, ov * dv + oh * dy, ov ** 2 + oh ** 2 - R ** 2
            t = (-B - np.sqrt(np.maximum(B * B - A * C, 0))) / A
            u, v, h = ou + t * du, ov + t * dv, oh + t * dy
            on = (B * B > A * C) & (t > 0) & (np.abs(u) < LONG / 2) & (h > -CENTRE)
            own = np.where(on & (t < best), strands(u / LONG, v / RADIUS, h / RADIUS, (ax, az), big, seed), own)
            ok = ~np.isnan(own)
            tone += np.where(ok, np.nan_to_num(own), 0)
            count += ok
    on = count > per * per * 0.45
    T.put(on, 'pe_hayfield_straw', whole(tone / np.maximum(count, 1) + light, 1))
    return on


# the winding on the near bale's end, laid by hand as pieces of one loose spiral: (turns from its heart where the piece starts, where it ends, how far it has slipped outward, steps darker or lighter)
WINDING = [(0.10, 0.62, 0.00, -1.6), (0.80, 1.28, 0.02, -2.0), (1.42, 1.60, 0.00, -1.2), (1.70, 2.22, -0.02, -2.0), (2.34, 2.50, 0.03, -1.2), (2.62, 2.95, 0.00, -2.0), (3.04, 3.36, 0.03, -1.8), (3.46, 3.62, 0.0, -1.2),
           (0.50, 0.90, 0.12, 1.0), (1.20, 1.55, 0.13, 1.2), (1.95, 2.30, 0.12, 1.2), (2.50, 2.66, 0.12, 1.0), (2.80, 3.10, 0.12, 1.2)]


def wound(r, th, big, seed):
    """The end's tone at r (0 middle .. 1 edge) and angle th: honey in half light, paler toward the sky; the winding shows as unlike pieces of one loose spiral, never a whole ring."""
    base = 5.1 + 0.4 * np.cos(th) * r + 1.2 * np.sin(th) * r
    if not big:
        return base - 1.3 * ((r > 0.30) & (r < 0.62) & (np.sin(th + seed) > -0.2)) + 0.6 * (r > 0.8)
    x, y = r * np.cos(th) + 0.08, r * np.sin(th) - 0.06
    out = np.hypot(x, y) + 0.10 * (vn(x * 3 + 9, y * 3 + 9, 1.0, seed + 3) - 0.5)
    part = np.mod(-np.arctan2(y, x) / (2 * math.pi) + 0.1, 1.0)
    add = 0 * base
    for a, b, slip, step in WINDING:
        for turn in range(4):
            at = part + turn
            add = np.where((at >= a) & (at <= b) & (np.abs(out - 0.06 - 0.255 * at - slip) < 0.062), step, add)
    straw = vn(x * 8 + 20, y * 8 + 20, 1.0, seed + 6)                                # single straws that lie across the winding
    return base + add + np.where(straw > 0.84, 0.9, np.where(straw < 0.13, -0.9, 0))


def strands(u, v, h, axis, big, seed):
    """The round side's tone: brightest where it faces the sun, russet under the belly, with strands running round it."""
    face = -v * axis[1] * SUN_DIR[0] - v * axis[0] * SUN_DIR[1] + 0.62 * h
    base = 6.0 + 2.0 * face - 2.2 * np.clip(0.1 - h, 0, 1) - 0.5 * (u < -0.40)
    q = (u + 0.5) * (6.0 if big else 3.0) + 0.5 * vn(np.arctan2(h, v) * 2, u * 3, 1.0, seed + 7)
    f = np.mod(q, 1.0)
    gap = vn(np.floor(q) * 5.3 + np.arctan2(h, v) * 2.6, 0 * u, 1.0, seed + 8)
    return base + np.where((f < 0.5) & (gap > 0.40), -1.6 if big else -1.2, 0.3)


# ---- land's edge, barn, trees

def below(pts):
    return YY >= np.round(curve(pts, XX))


def stubble(T, V, edge, lift=0.0):
    """The shorn field: swaths in two tones that follow the slope and narrow with distance, with short streaks of cut straw along them."""
    gx, gz, s = V.place(XX, YY)
    lean = 0.50
    q = (gx + lean * gz + 0.010 * gz ** 2 + 0.5) / 1.9
    along_ = gz - lean * gx
    k, f = np.floor(q), np.mod(q, 1.0)
    wide = 1.9 * s
    on = below(edge)
    streak = vn(q * 7.0, along_ * 0.55, 1.0, 11) - 0.5
    grain = np.where(wide > 9, 2.4, np.where(wide > 5, 1.0, 0.0)) * streak
    far = np.clip((gz - 12) / 22, 0, 1)
    ridge = (f > 0.84) & (wide > 6)                                              # the last row of each swath, where a little straw was left lying
    T.put(on, 'pe_hayfield_gold', whole(np.where(ridge, 6.6 + grain, 4.45 + 0.4 * far + grain) + lift, 1))
    T.put(on & (np.mod(k, 2) == 0), 'pe_hayfield_green', whole(np.where(ridge, 6.0 + grain, 4.1 + 0.3 * far + grain) + lift, 1))


# the far point of the coast by hand: g pale grass, f grass in shade hanging over the rim, l m d p red rock from sunlit to plum; clefts of unlike length lean through it
POINT = ['..........ggggg.................',
         'ggggggggggffggggggg.............',
         'fffgfffgffmffmffffggggg.........',
         'mmfmmpmmlllmdlmmfmmffgggg.......',
         'lmmlmppmlllmdllmmpdmmfffgg......',
         'mlmmldpmmlmmdmllmpdllmmdffg.....',
         'llmlmdpddmddpddmmpdmllmdpmm.....',
         'mmdmmdpmlllmpllllpdlllmdpmmd....',
         'ddpddppddmddpddmdppddmddpdmd....',
         'ppdppdppdpppppdppppdpppdppdp....']
POINT_INK = dict(g=('pe_grass', 5.4), f=('pe_field', 4.4), l=('pe_cliff', 7.2), m=('pe_cliff', 5.8), d=('pe_cliff', 4.0), p=('pe_cliff', 2.2))


def point(T, foot):
    """The far point: turf over broken red sandstone, its last row on row foot, with broken foam below."""
    T.sprite(POINT, 21, foot, POINT_INK)
    for x, n in ((34, 4), (40, 2), (44, 5), (51, 2)):
        for i in range(n):
            T.dot(x + i, foot + 1, 'pe_white', 7.4)


# the long grass at the land's edge: (column, blades' height, leaf step), and the flowers in it: (column, rows above the edge, ramp, step)
def verge(T, edge, first, lean):
    """Long uncut grass along the edge of the land from the column `first`: ragged blades, each with its own height, whose tips go over by lean(column) pixels, and wild flowers at unlike gaps."""
    row = np.round(curve(edge, np.arange(N, dtype=float))).astype(int)
    for x in range(first, N):
        tall = int(2.7 * float(_hash(float(x), 2.0, 5)))
        step = 3.0 + 2.4 * float(_hash(float(x), 7.0, 5))
        for j in range(0, tall + 1):
            y = row[x] - j
            T.dot(x - (lean(x) if j == tall and j > 1 else 0), y, 'pe_field', step + (2.2 if j == tall else 0) - (1.0 if j < 1 else 0))
    for x, up, ramp, step in FLOWERS:
        T.dot(x - (lean(x) if up > 1 else 0), row[x] - up, ramp, step)


FLOWERS = [(26, 1, 'pe_butter', 6.4), (33, 1, 'pe_butter', 6.6), (45, 1, 'pe_butter', 6.4), (49, 1, 'pe_blossom', 9.0), (50, 1, 'pe_blossom', 7.4), (54, 3, 'pe_berry', 7.2), (54, 2, 'pe_berry', 5.8), (57, 1, 'pe_blossom', 9.0)]


BARN = ['...rrrrrrrrr..',
        '..rrrrrrrrrRe.',
        '.rrrrrrrrrRfle',
        'rrrrrrrrrRfllf',
        'ddddddddddffll',
        'bbbbbbbbbbflll',
        'bcbbcbbcbbfkkl',
        'bbbbbbbbbbfkkl',
        'bcbbcbbcbbfkkl']
BARN_INK = dict(r=('pe_mussel', 4.6), R=('pe_mussel', 6.6), d=('pe_mussel', 1.4), b=('pe_berry', 2.6), c=('pe_berry', 2.0), f=('pe_berry', 4.0), l=('pe_berry', 4.9), e=('pe_berry', 6.0), k=('pe_berry', 1.0))

# spruces by hand: d shaded side, g body, l lit side
SPRUCES = {'tall': ['...g...', '...gl..', '..dg...', '..dgl..', '.ddgll.', '..dgg..', '.ddggl.', 'dddggll', '.ddggl.', 'ddggggl', '..dgg..'],
           'mid': ['..g..', '..gl.', '.dg..', '.dgl.', 'ddgll', '.dgg.', 'ddggl', 'ddggl'], 'low': ['.g..', '.gl.', 'dgl.', 'dggl', 'dggl']}
SPRUCE_INK = dict(d=('pe_field', 1.6), g=('pe_field', 3.2), l=('pe_field', 5.2))

# ---- the harrier, flying right: k dark wing tip, b brown, u upper wing toward the sun, W white rump, t tail, h head, y buff breast
HARRIER = {
    'glide': ['kk...........',
              '.kbbb......kk',
              '...bbbb..bbk.',
              '.....bbbbbb..',
              '......ubbbho.',
              '..tttWbbbbbok',
              '......yyy....'],
    'tilt': ['.kk..........',
             '.kbbb........',
             '...bbbb...kk.',
             '.....ubbbbb..',
             '......ubbbho.',
             '..tttWbbbbbok',
             '......yyy....'],
    'hang': ['k..........k.',
             'kb........bk.',
             '.bbb....bbb..',
             '..bbbb.bbb...',
             '....ubbbb....',
             '....ubbbho...',
             '.tttWbbbbok..',
             '.tkt..yy.....'],
    'drop': ['kk......',
             '.bbk....',
             '..bbb...',
             '...ubb..',
             '..Wbbho.',
             '.tt.bbok',
             'tt......'],
    'beat': ['.....bbbb....',
             'tttWbbbbbbho.',
             '...ubbbbbbbok',
             '..bbb........',
             '.kb..........',
             'kk...........'],
}
HARRIER_INK = dict(k=('pe_hayfield_hawk', 0.4), b=('pe_hayfield_hawk', 2.4), u=('pe_hayfield_hawk', 4.6), W=('pe_white', 9.6), t=('pe_hayfield_hawk', 3.0), h=('pe_hayfield_hawk', 1.8), y=('pe_hayfield_hawk', 7.0), o=('pe_hayfield_hawk', 5.6))
# pose by pose: drawing, column of its left edge, row of its lowest row (art version)
FLIGHT = [('glide', 17, 39), ('glide', 19, 39), ('tilt', 20, 40), ('tilt', 21, 41), ('tilt', 21, 41), ('hang', 20, 41), ('hang', 20, 41), ('hang', 20, 40), ('hang', 20, 40), ('hang', 20, 41), ('hang', 21, 42), ('drop', 24, 44),
          ('drop', 27, 46), ('drop', 29, 47), None, None, ('beat', 38, 41), ('glide', 42, 36), ('beat', 47, 31), ('glide', 50, 29), ('glide', 52, 28), ('beat', 55, 27), ('glide', 58, 26), ('glide', 62, 25),
          None, None, None, ('glide', -10, 34), ('glide', -5, 35), ('glide', 1, 36), ('glide', 7, 37), ('glide', 12, 38)]

# the vole at the bale's left foot, b coat, e dark nose, t tail; pose by pose: drawing and how many columns it has come out
VOLE = {'out': ['.bb.', 'ebbt'], 'up': ['bb..', 'ebb.', '.bbt'], 'back': ['.bb.', 'tbbe']}
VOLE_AT = {2: ('out', 2), 3: ('out', 4), 4: ('out', 5), 5: ('out', 5), 6: ('up', 5), 7: ('up', 5), 8: ('up', 5), 9: ('back', 4), 10: ('back', 2)}


PLAN = {
    True: dict(H=20, V=View(27.5, 2.5), sky=[(0, 0.0), (8, 1.0), (13, 2.75), (17, 5.75), (20, 9.5)],
               edge=[(0, 30), (12, 30), (26, 31), (40, 33), (50, 36), (63, 41)],
               near=(43.5, 56.5), far=[(7, 45.5, 50), (60, 42, 42), (40, 36.3, 68), (20.5, 32.8, 30)], barn=(3, 30), bird=0, point=33, verge=25, near_tall=1.0),
    False: dict(H=29, V=View(34.0, 2.45), sky=[(0, 1.0), (14, 1.5), (23, 2.75), (26, 5.0), (29, 8.5)],
                edge=[(0, 36), (12, 36), (26, 37), (40, 39), (50, 41.5), (63, 46)],
                near=(43.5, 59.5), far=[(7, 50.5, 50), (60, 47.5, 42), (40, 42.3, 68), (20.5, 38.8, 30)], barn=(2, 36), bird=6, point=39, verge=25, near_tall=0.86),
}
TURN = 33                                                                        # degrees the near bale is turned: its end looks at us and a little to the left


def spots(P):
    """The bales' places on the ground: (right, away, turn), the near one first, from where their middles stand on the panel."""
    out = []
    for x, y, turn in [P['near'] + (90 - TURN,)] + P['far']:
        gx, gz, _ = P['V'].place(x, y)
        out.append((float(gx), float(gz), turn))
    return out


def streaks(T, rows):
    """Long low clouds laid by hand: (first column, row, length, step), cream above and lilac beneath."""
    for x, y, n, s in rows:
        for i in range(n):
            T.dot(x + i, y, 'pe_cloud', s)


CLOUDS = {True: [(36, 3, 8, 8.6), (30, 4, 24, 8.0), (20, 5, 39, 7.0), (24, 6, 17, 5.6), (47, 6, 9, 6.0), (0, 9, 11, 8.2), (0, 10, 17, 6.8), (0, 11, 9, 5.6), (50, 12, 14, 8.0), (44, 13, 20, 6.6)],
          False: [(0, 10, 9, 8.2), (0, 11, 14, 6.8), (0, 12, 7, 5.6), (55, 4, 9, 8.2), (49, 5, 15, 6.8), (56, 6, 8, 5.6)]}


def still(art):
    """Everything that holds still, and where the field lies."""
    P = PLAN[art]
    T = Tones()
    H, V = P['H'], P['V']
    sky(T, P['sky'], ramp='pe_hayfield_sky')
    streaks(T, CLOUDS[art])
    water = YY >= H
    T.put(water, 'pe_sea', whole(np.clip(4.2 - 0.2 * (YY - H), 2.0, 7) + 0.8 * (vn(XX / 5.0, YY, 1.0, 4) > 0.62) - 0.5 * (YY == H), 2))
    point(T, P['point'])
    stubble(T, V, P['edge'])
    land = below(P['edge'])
    S = spots(P)
    dark = shadow(V, S)
    tone = np.where(dark > 0.7, 1.4, np.where(dark > 0.3, 2.8, 99.0)) + 0.5 * (T.name == T.index('pe_hayfield_green'))
    T.put(land & (tone < T.step), 'pe_hayfield_gold', tone)
    bx, by = P['barn']
    for kind, x, d in (('mid', bx - 4, 0), ('tall', bx + 13, 0), ('low', bx + 19, 1), ('mid', bx + 22, 0)):
        T.sprite(SPRUCES[kind], x, by + d - 1, SPRUCE_INK)
    T.sprite(BARN, bx, by, BARN_INK)
    uncross(T)
    return T


def far_bales(P):
    """The far bales on their own, to lay over the grass behind them."""
    T, S = Tones(), spots(P)
    for i in sorted(range(1, len(S)), key=lambda i: -S[i][1]):
        bale(T, P['V'], S[i], seed=i)
    return T


_STILL = {}


# loose stalks on the near bale, from the middle of its foot: (column, row of the root, step), then where its tip lies at rest and in the wind
STALKS = [((-9, -17, 6), (-1, -1), (-2, 0)), ((-3, -20, 7), (0, -1), (-1, -1)), ((4, -20, 8), (1, -1), (0, -1)), ((-12, -10, 6), (-1, 0), (-1, 1)), ((-9, -2, 6), (-1, 1), (-1, 1)), ((2, 1, 8), (1, 0), (1, 0)), ((8, -1, 8), (1, 0), (1, 0))]


def gust(p, x):
    """Whether the one breath of wind is passing the column x at pose p (0 or 1); it comes from the sea on the right."""
    u = (p - 15) - (63 - x) / 9.0
    return 1 if 0 <= u < 4 else 0


def cloud_shade(p):
    """The steps that a small cloud's shadow takes from the field as it slides over it from left to right between poses 3 and 27; nothing before and after."""
    u = (p - 3) / 24.0
    if not 0 < u < 1:
        return 0 * XX
    x = -26 + 116 * u
    return -1.1 * np.exp(-((XX - 0.9 * (YY - 40) - x) / 15.0) ** 2)


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art), far_bales(P)
    A, B = _STILL[art]
    T = Tones()
    T.step, T.name, T.names = A.step.copy(), A.name.copy(), list(A.names)
    verge(T, P['edge'], P['verge'], lambda x: gust(p, x))
    over(T, B)
    ground = np.isin(T.name, [T.index(n) for n in ('pe_hayfield_gold', 'pe_hayfield_green', 'pe_hayfield_straw')])
    T.step = np.where(ground & (T.step > 3.5), np.maximum(T.step + cloud_shade(p), 3.5), T.step)
    x, y = (int(math.floor(q)) for q in P['near'])
    if p in VOLE_AT:
        pose, at = VOLE_AT[p]
        T.sprite(VOLE[pose], x - 9 - at, y - 7, dict(b=('pe_hayfield_hawk', 3.2), e=('pe_hayfield_hawk', 0.4), t=('pe_hayfield_hawk', 4.6)))
    f = FLIGHT[p]
    if f:
        T.sprite(HARRIER[f[0]], f[1], f[2] + P['bird'], HARRIER_INK)
    bale(T, P['V'], spots(P)[0], seed=1, big=True)
    for (a, b, s), rest, blown in STALKS:
        b = int(round(b * P['near_tall']))
        a = int(round(a * P['near_tall']))
        T.dot(x + a, y + b, 'pe_hayfield_straw', s)
        i, j = blown if gust(p, x + a) else rest
        T.dot(x + a + i, y + b + j, 'pe_hayfield_straw', s + 1)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'hayfield')


if __name__ == '__main__':
    skies = {'late gold': [(y, pk.shade('pe_hayfield_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
