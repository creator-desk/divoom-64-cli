"""prairie-dog-town: a green prairie dog town at evening, for the South Dakota series on a 64x64 LED panel.

The picture. Unlike mounds of bare earth, each with a dark burrow in its top, come toward us across short green grass, the nearest one big and left of the middle. On it stands a sentry: an upright prairie dog, 14 px,
tan with a pale belly, its paws at its chest and a short black-tipped tail. Smaller ones stand, sit and feed beyond, and a burrowing owl stands on a low mound at the right. The Badlands are a low pale line, coral and
lilac, many miles off. The sun is low on the left, off the panel, and long violet shadows run to the right.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The sentry throws back its head in a jump-yip; the call passes from mound to mound as each one rises in turn; one pops down its burrow, peers
out and climbs back; the owl looks left and right and bobs; a breath of wind crosses the grass; the town is quiet again.

The face. The same town lies lower, under one even patch of evening sky. Nothing at x 10-54 above row 28 changes.

How it is built. Ramps and the general helpers are those of badlands_sunrise.py. Mound is a small height field, so its shade, its ragged foot and the level mouth of its burrow come from one model; shadow lays the long
evening shadows of the mounds and of what stands on them; badlands draws the far wall; the animals are drawn by hand, each pose whole."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'prairie-dog-town'
FRAMES, SPEED = 48, 200
META = {"title": "Prairie Dog Town", "category": "nature",
        "description": "Evening in a prairie dog town in South Dakota: one sentry throws back its head and calls, and the call passes from mound to mound while a burrowing owl "
                       "looks on. #southdakota #prairiedog #pixelart"}
TEXT = ('#1C1250', '#520A30')         # the series' day pair, dark on pale

# The series' ramps, as badlands_sunrise.py sets them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # long evening sky: violet blue (0-2), mauve (3-4), rose (5-6), apricot (7-8), gold (9-10)
    'sd_evening': pk.make_ramp(['#6474CC', '#9A8EDA', '#D49CCE', '#FAAEA4', '#FFCA7C', '#FFEAA0']),
    # thunderheads and haze: violet blue (0-2), lilac (3-4), mauve rose (5-6), peach (7-8), cream (9-10)
    'sd_cloud': pk.make_ramp(['#5A62B0', '#8484CC', '#B4A2DA', '#E8BCD2', '#FFD8C0', '#FFF6E0']),
    # badlands rose beds: violet shade (0-2), plum rose (3-4), coral rose (5-6), coral pink (7-8), sunlit peach (9-10)
    'sd_rose': pk.make_ramp(['#3C2470', '#6C3A8C', '#AC4C88', '#E86C78', '#FF9C88', '#FFD4B0']),
    # badlands cream beds, sand and gravel: violet shade (0-2), mauve (3-4), rose (5-6), peach cream (7-8), cream (9-10)
    'sd_cream': pk.make_ramp(['#544A9C', '#8672BC', '#BE92C2', '#F0B4AE', '#FFDCAE', '#FFF8DA']),
    # badlands lilac beds: deep violet (0-2), violet (3-4), lilac (5-6), rose lilac (7-8), pale (9-10)
    'sd_lilac': pk.make_ramp(['#40327E', '#6650A4', '#9474C4', '#CC9CCE', '#F4C4C8', '#FFECD4']),
    # June grass: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), evening gold green (8-10)
    'sd_grass': pk.make_ramp(['#1C2C64', '#1A5C6C', '#2E905C', '#70BA50', '#BCDC62', '#FAF4A0']),
    # far prairie in haze: blue (0-2), blue green (3-4), sea green (5-6), soft green (7-8), pale gold (9-10)
    'sd_prairie': pk.make_ramp(['#44609C', '#4E86A4', '#66A890', '#9CC884', '#D2E28C', '#FFF2B8']),
    # sweet clover and other yellow flowers: teal green (0-1), leaf green (2-3), gold green (4), gold (5-6), yellow (7-8), pale (9-10)
    'sd_clover': pk.make_ramp(['#1E5C68', '#4C9C54', '#C2D040', '#FCCE30', '#FFE65C', '#FFFAC0']),
    # cream paint and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), cream (7-8), white (9-10)
    'sd_white': pk.make_ramp(['#5468B4', '#8698D4', '#BAC4EC', '#E6E0F2', '#FFF0DE', '#FFFEF4']),
    # steel, rails, roofs, tyres: ink (0-2), blue slate (3-4), steel blue (5-6), pale steel (7-8), sunlit (9-10)
    'sd_steel': pk.make_ramp(['#10163E', '#26326C', '#4A5A9C', '#7C90C6', '#B8C4E4', '#FFE8CC']),
    # coats of bison, deer and prairie dog, brown hair: ink plum (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-9), cream (10)
    'sd_hide': pk.make_ramp(['#24143C', '#52284A', '#8C4A4A', '#C07C5C', '#E8B484', '#FFEACA']),
})
FINE = ('sd_evening',)                # the ramp laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='sd_evening'):
    """The sky: stops of (row, step of the ramp); glow: (column, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def thunderhead(T, lobes, base, ramp='sd_cloud', lit=8.0, dark=3.4, sun=-1):
    """A far thunderhead on a level base row: lobes of (column, row, radius across, radius up), back ones first, few, large and unlike. Each is shaded as its own ball, lit on the sun's side (-1 left, 1 right), and
    every lobe away from the sun lies a tone lower."""
    cols = [x for x, _, _, _ in lobes]
    for x, y, a, b in lobes:
        u, v = (XX - x) / a, (YY - y) / b
        on = (u * u + v * v <= 0.98 + 0.55 * (vn(XX, YY, 2.6, 41) - 0.5)) & (YY <= base)        # a little ragged, or it is a ball
        far = (x - min(cols)) / max(1, max(cols) - min(cols))
        far = far if sun < 0 else 1 - far
        ball = 1.25 - np.hypot(u - 0.45 * sun, v + 0.5)          # 1.25 at the brightest spot, high on the sunny side, falling evenly round it
        tone = np.select([ball > 0.62, ball > 0.2, ball > -0.2], [lit, lit - 1.2, (lit + dark) / 2], dark)
        T.put(on, ramp, np.clip(tone - 1.5 * far - 1.0 * (YY >= base), 0, 9.5))


# ---- the town

pk.register_ramps({
    # the bare earth of the mounds: violet shade (0-2), mauve brown (3-4), clay (5-6), pale tan (7-8), cream (9-10)
    'sd_town_earth': pk.make_ramp(['#463A7C', '#78588E', '#B4808A', '#DCAA84', '#F6D6A0', '#FFF2CC']),
    # the Badlands many miles off: blue lilac (0-3), lilac (4-5), rose (6-7), pale coral (8-10)
    'sd_town_far': pk.make_ramp(['#8C8AD4', '#A092D6', '#BE9ED6', '#DEA6C8', '#FAB2B4', '#FFD2BC']),
})
TILT = 0.36                           # rows that a pixel of depth goes up the panel
RISE = 0.40                           # the sun's height: a shadow is two and a half times as long as the thing that throws it
AWAY = 0.22                           # shadows run to the right and this much away from us


class Mound:
    """A low cone of bare earth with a burrow in its top, as a small height field in panel pixels. x, foot: its middle on the ground; wide: half its width; high: its height; hole: (columns off the middle, half its width);
    lean: the summit's offset, so that no two slopes are alike; rough: how ragged its foot is;
    blunt: the share of its height at which the top is worn flat."""

    def __init__(self, x, foot, wide, high, hole=(0, 3), lean=0.0, seed=1, rough=0.34, blunt=0.76):
        self.x, self.foot, self.wide, self.high, self.hole, self.lean, self.seed, self.rough, self.blunt = x, foot, wide, high, hole, lean, seed, rough, blunt

    def height(self, X, Z):
        """The ground's height at X columns right of the middle and Z pixels behind it."""
        u, v = X, Z
        r = np.hypot((u - self.lean * self.wide * np.clip(1 - np.hypot(u, v) / self.wide, 0, 1)) / self.wide, v / self.wide)
        r = r * (1 + self.rough * (vn(X + 50, Z + 50, max(2.0, self.wide / 3.2), self.seed) - 0.5))
        h = self.high * np.clip(1 - r, 0, 1) ** 1.5
        top = self.high * self.blunt                                   # a blunt top, where the burrow opens
        return np.minimum(h, top) + 0.08 * self.wide ** 0.5 * (vn(X + 50, Z + 50, 1.7, self.seed + 4) - 0.5) * (h > 0.2)

    def paint(self, T):
        Q = 4
        W = int(self.wide * 1.15) + 2
        X, Z = np.meshgrid((np.arange(2 * W * Q) + 0.5) / Q - W, (np.arange(2 * W * 2) + 0.5) / 2 - W)
        H = self.height(X, Z)
        gz, gx = np.gradient(H, 0.5, 1 / Q)
        face = (gx * 0.80 + gz * 0.35 + 0.42) / np.sqrt(gx ** 2 + gz ** 2 + 1)      # toward a low sun on the left, a little toward us
        dx, r = self.hole
        pit = ((X - dx) / r) ** 2 + ((Z + 0.10 * self.wide) / (r * 0.95)) ** 2 < 1
        H[pit] = float(np.percentile(H[pit], 30))                     # the burrow's mouth lies level
        row = self.foot - H - TILT * Z
        seen = {}
        for i in range(X.shape[1]):                              # nearest first: each column keeps what rises above all before it
            low = 1e9
            col = int(math.floor(self.x + X[0, i] + 0.5))
            for j in range(X.shape[0]):
                a = row[j, i]
                if a >= low:
                    continue
                if H[j, i] > 0.25 and 0 <= col < N:
                    for y in np.arange(math.ceil(a * Q) / Q, min(low, a + 4.0 if low < 1e8 else a + 1.0), 1 / Q):
                        q = int(math.floor(y))
                        if 0 <= q < N:
                            seen.setdefault((col, q), []).append((float(face[j, i]), bool(pit[j, i])))
                low = a
        for (x, y), s in sorted(seen.items()):
            if len(s) < 7:
                continue
            if sum(p for _, p in s) * 2 > len(s):
                T.dot(x, y, 'sd_hide', 0.6)
                continue
            f = sum(v for v, _ in s) / len(s)
            g = float(vn(x, y * 1.6, 2.3, self.seed + 9)) - 0.5
            T.dot(x, y, 'sd_town_earth', float(whole(np.clip(2.8 + 6.6 * (f - 0.05), 2.4, 8.0) + 1.2 * g, 1)))


def shadow(mounds, posts):
    """Where the long evening shadows of the mounds and of the animals on them lie on the grass, 0 to 1. posts: (column, foot row, half its width, height) of what stands upright."""
    dark = np.zeros((N, N))
    for m in mounds:
        for s in np.arange(0.5, m.high / RISE + m.wide, 0.75):
            X = XX - m.x - s * math.cos(AWAY)
            Z = (m.foot - YY) / TILT - s * math.sin(AWAY)
            dark = np.maximum(dark, (m.height(X, Z) > s * RISE) & (XX > m.x))
    for x, foot, half, high in posts:
        for s in np.arange(0.5, high / RISE, 0.5):
            X = XX - x - s * math.cos(AWAY)
            Z = (foot - YY) / TILT - s * math.sin(AWAY)
            dark = np.maximum(dark, (np.abs(X) < half) & (np.abs(Z) < 1.6))
    return dark


def badlands(T, peaks, foot, low=2.0):
    """The far line of the Badlands, one long broken wall: peaks of (column, height, columns to the left foot, columns to the right foot) over a low bench, coral pink toward the sun and lilac away from it, with faint
    level beds. All pale: it is many miles off."""
    best, side = np.zeros((N, N)) - 9, np.zeros((N, N))
    for x, h, a, b in peaks:
        u = np.where(XX <= x, (x - XX) / a, (XX - x) / b)
        hh = h * np.clip(1 - u, 0, 1) ** 1.2
        side = np.where(hh > best, XX <= x + 0.4 * (h - (foot - YY)), side)        # the edge between sun and shade leans, or the peaks are towers
        best = np.maximum(best, hh)
    lone = np.zeros((N, N), bool)                                # no slivers of sun or shade one pixel wide
    lone[:, 1:-1] = (side[:, 1:-1] != side[:, :-2]) & (side[:, 1:-1] != side[:, 2:])
    side = np.where(lone, 1 - side, side)
    best = np.maximum(best, low + 1.3 * (vn(XX, 0 * XX, 5.0, 3) - 0.5))
    up = foot - YY
    on = (up <= np.round(best)) & (up > 0)
    bed = up.astype(int) % 3 == 1
    T.put(on & (side > 0), 'sd_town_far', whole(8.6 - 1.6 * bed, 2))
    T.put(on & (side == 0), 'sd_town_far', whole(4.2 - 1.0 * bed, 2))


# ---- the animals, all drawn by hand. Letters j to s are steps 0 to 9 of sd_hide; light from the left

INK = dict({ch: ('sd_hide', i) for i, ch in enumerate('jklmnopqrs')}, W=('sd_hide', 9.6))
# the near sentry, 14 px: a blunt round head with a small ear on its side, a thick body with a pale belly, paws at the chest, a short tail with a black tip
SENTRY = {
    'stand': ['...rqqp....', '..rqqqqmo..', '.rqjqqqmo..', 'kqqqqqqpo..', '.sWqqqpo...', '.rWWqqppo..', '.rWWWqqppo.', 'rqrWWpqqpo.', '.nqqopqqppo', '.rWnWWqqppo', '.rWWWWqqppo', '.qWWWWpqqpo', '.qqWWnqqqppnkk', '.rrrn.rrqqo.k'],
    # the jump-yip: the nose goes up, the arms fly out, the body is at full stretch
    'rise': ['..kqq......', '..rqqqp....', '..sqjqqno..', '..sWqqqno..', '...WWqqpo..', 'r..WWqqpo..', 'qr.WWqqppo.', '.qqWWpqqpo.', '..qqWWqqpo.', '..WWWWqqppo', '.rWWWWqqppo', '.rWWWWqqppo', '.qWWWWpqqpo', '.qqWWnqqqppnkk', '.rrrn.rrqqo.k'],
    'yip': ['...k.......', '...rq......', '..rqqq.....', '..sqjqp....', '..sWqqno...', 'r..WWqpo...', 'qr.WWqqpo..', '.qqWWqqpo..', '..qqWpqppo.', '..WWWWqppo.', '..WWWWqqppo', '.rWWWWqqppo', '.rWWWWqqppo', '.qWWWWpqqpo', '.qqWWnqqqppnkk', '.rrrn.rrqqo.k'],
}
# a smaller one, 9 px, standing, calling, sitting up and feeding, the little ones beyond, and the far ones
MIDDLE = {
    'stand': ['..rqp..', '.rjqno.', 'kqqqpo.', '.sWqpo.', '.rWWqpo', 'mqWWqpo', '.rWWqpo', '.rWWqppkk', '.rrq.qp'],
    'feed': ['.....rqqp...', '.rqmrqqqqpo.', 'rjqqqqqqqppo', 'kqqsqqqqqppnkk', '...WWWWqqpo.', '...nn...no..'],
    'sit': ['..rqp...', '.rjqno..', 'kqqqqpo.', '.sqqqqpo', '.WWWqqpo', '.rWWqqpokk', '.rrq.qqp'],
    'yip': ['..k....', '..rq...', '..sjqo.', 'r.WWqo.', 'qqWWqpo', '.qWWqpo', '.rWWqpo', '.rWWqpo', '.rWWqppkk', '.rrq.qp'],
}
SMALL = {
    'stand': ['.rqo.', 'njqo.', '.Wqpo', 'rWqpo', 'rWqpo', '.q.ppk'],
    'yip': ['.n...', '.rq..', '.jqo.', 'qWqo.', '.Wqpo', 'rWqpo', '.q.ppk'],
    'sit': ['.rqo..', 'njqpo.', '.rqqpo.', '.WWqpok', '.rq.po.'],
}
FAR_ONE = {'stand': ['qq.', 'jqo', 'Wq.', 'Wqo', 'Wqo'], 'yip': ['n..', 'qq.', 'jq.', 'Wqo', 'Wqo', 'Wqo'], 'sit': ['qq.', 'jqo', 'Wqpo', 'qqpo']}
# the burrowing owl, 9 px: a flat brown crown, pale brows and chin, yellow eyes, a spotted coat and long bare legs
OWL_INK = dict(b=('sd_hide', 3.4), B=('sd_hide', 4.6), d=('sd_hide', 1.8), w=('sd_hide', 9.6), y=('sd_clover', 6.6), o=('sd_hide', 5.6), c=('sd_hide', 8.0), l=('sd_hide', 7.0))
OWL = {
    'front': ['.Bbbbd.', 'Bwwbwwd', 'Bybobyd', '.wwwww.', '.ocowbd', '.cocobd', '..cobd.', '..l.l..', '..l.l..'],
    'left': ['.Bbbbd.', 'wwBbbbd', 'yBbbbbd', 'owwBbd.', '.cocbbd', '.ocobbd', '..cobd.', '..l.l..', '..l.l..'],
    'right': ['.Bbbbd.', 'BBbbbww', 'BBbbbby', '.Bbbwwo', '.ocowbd', '.cocobd', '..cobd.', '..l.l..', '..l.l..'],
}
# a tuft of longer grass, upright and leaning in a breath of wind; letters g to i from dark to light
TUFT = {'a': (['...i...', 'i..h.i.', 'h.hh.h.', 'ghhghg.', '.gggg..'], ['....i..', '.i..h.i', 'h.hh.h.', 'ghhghg.', '.gggg..']), 'b': (['.i...', '.h.i.', 'hhgh.', '.ggg.'], ['..i..', '.h..i', 'hhgh.', '.ggg.'])}
TUFT_INK = dict(g=('sd_grass', 3.0), h=('sd_grass', 6.0), i=('sd_grass', 8.0))


def grass(T, top):
    """Short cropped grass, as a town keeps it: smooth level patches, hazy far off and deep green near us, gold where the low sun rakes it."""
    far = np.clip((YY - top) / (N - top), 0, 1)
    size = 2.0 + 5.5 * far
    n = vn(XX / (3.0 * size), YY / (0.55 * size), 1.0, 12) - 0.5
    m = vn(XX / (1.1 * size), YY / (0.30 * size), 1.0, 22) - 0.5
    s = 5.7 - 1.1 * far + 1.9 * n + 0.8 * m - 0.9 * np.clip((XX - 30) / 40, -0.4, 1)
    T.put(YY >= top, 'sd_grass', whole(s, 1))
    T.put((YY >= top) & (YY < top + 2), 'sd_prairie', whole(6.6 + 1.2 * n - 0.6 * (XX > 40), 1))


# the two pictures. sentry, popper, small, far, feed, owl: (column, foot row); mouth: the popper's burrow as (column of the sprite in it, lowest row that shows)
PLAN = {
    True: dict(
        sky=[(0, 0.5), (7, 2.0), (13, 4.5), (18, 7.0), (21, 8.5)], glow=(-4, 20, 24, 1.8, 0.5), top=20, cloud=[(61, 6, 9, 6), (51, 9, 6, 3.6), (44, 10.5, 4, 2)], cloud_base=12,
        wall=[(-3, 6, 8, 12), (7, 4, 9, 7), (12, 7, 7, 12), (30, 6, 9, 6), (34, 9, 7, 13), (43, 6, 7, 9), (50, 4, 8, 7), (57, 6, 10, 8), (62, 5, 6, 10)],
        mounds=[Mound(13, 23.6, 5, 2.4, (1.6, 1.0), 0.2, 3), Mound(53, 24.5, 6, 3.2, (1.8, 1.2), 0.15, 7), Mound(4, 34, 10, 6.0, (2.6, 1.9), 0.25, 11),
                Mound(34, 31, 8.5, 4.8, (2, 1.6), -0.15, 13), Mound(52, 43, 13, 8, (3.5, 3.0), -0.05, 17), Mound(24, 55, 22, 18, (5.0, 3.2), -0.03, 24, 0.36, 0.62), Mound(59, 60, 10, 5.5, (3, 1.8), -0.1, 29)],
        posts=[(19, 49, 3, 15), (50, 41, 2, 10)], sentry=(13, 46), owl=(54, 55), popper=(47, 38), mouth=(53, 39), small=[(1, 30, 'stand'), (31, 28, 'sit')], far=[(52, 22, 'stand'), (12, 22, 'sit')], feed=(30, 43),
        tufts=[(-1, 63, 'a'), (8, 63, 'b'), (43, 62, 'a'), (33, 63, 'b'), (2, 47, 'b')]),
    False: dict(
        sky=[(0, 1.75), (12, 2.75), (22, 4.5), (27, 6.25), (32, 8.5)], glow=(-4, 31, 22, 1.4, 0.4), top=31, cloud=None,
        wall=[(-3, 5, 8, 12), (7, 3, 9, 7), (12, 5, 7, 12), (30, 4, 9, 6), (34, 5, 7, 13), (43, 4, 7, 9), (50, 3, 8, 7), (57, 6, 10, 8), (62, 4, 6, 10)],
        mounds=[Mound(24, 34.6, 5, 2.4, (1.6, 1.0), 0.2, 3), Mound(60, 35.2, 6, 3.0, (1.8, 1.2), 0.15, 7), Mound(3, 43, 8.5, 5.2, (2.6, 1.7), 0.25, 11),
                Mound(36, 39.5, 7.5, 4.2, (2, 1.5), -0.15, 13), Mound(49, 48.5, 11.5, 7, (3.5, 3.0), -0.05, 17), Mound(22, 58, 20, 15.5, (6.0, 2.8), -0.03, 24, 0.36, 0.62), Mound(61, 62, 9.5, 5.2, (3, 1.8), -0.1, 29)],
        posts=[(17, 52, 3, 15), (47, 46, 2, 10)], sentry=(11, 50), owl=(56, 57), popper=(44, 44), mouth=(50, 45), small=[(0, 39, 'stand'), (33, 37, 'sit')], far=[(59, 33, 'stand'), (22, 33, 'sit')], feed=(27, 48),
        tufts=[(-1, 63, 'a'), (41, 63, 'a'), (1, 53, 'b')]),
}

# the story, by pose (32 a loop): {pose: drawing}; what is not named stays as it is at rest
CALL = {5: 'rise', 6: 'yip', 7: 'yip', 8: 'yip', 9: 'yip', 10: 'rise'}
ANSWER = {9: 'yip', 10: 'yip', 11: 'yip'}                       # the middle mound on the right
SMALL_ANSWER = [{11: 'yip', 12: 'yip', 13: 'yip'}, {12: 'stand', 13: 'yip', 14: 'yip', 15: 'yip', 16: 'stand', 17: 'stand'}]
FAR_ANSWER = [{14: 'yip', 15: 'yip', 16: 'yip'}, {15: 'stand', 16: 'yip', 17: 'yip', 18: 'stand'}]
FEED = {8: 'sit', 9: 'sit', 10: 'sit', 11: 'stand', 12: 'stand', 13: 'yip', 14: 'yip', 15: 'stand', 16: 'stand', 17: 'sit', 18: 'sit', 19: 'sit'}
# how many rows the popper has sunk into its burrow (99: out of sight); it peers out with its head alone, then climbs out
DIVE = {15: 2, 16: 5, 17: 99, 18: 99, 19: 99, 20: 99, 21: 6, 22: 5, 23: 5, 24: 5, 25: 5, 26: 2}
LOOK = {12: 'left', 13: 'left', 14: 'left', 15: 'left', 18: 'right', 19: 'right', 20: 'right', 21: 'right'}
BOB = (23, 25, 27)
WIND = dict(start=17, cross=7.0, rise=2.0, fall=4.0)


def breath(p, x):
    """A breath of wind at pose p in column x, 0 to 1: one a loop, from left to right, up quickly and back slowly."""
    t = p - WIND['start'] - WIND['cross'] * np.asarray(x, float) / N
    return np.where(t < WIND['rise'], ease(t / WIND['rise']), 1 - ease((t - WIND['rise']) / WIND['fall']))


_GROUND = {}


def ground(art):
    """Everything that never moves: sky, far wall, grass, shadows and mounds."""
    if art not in _GROUND:
        P = PLAN[art]
        T = Tones()
        sky(T, P['sky'], P['glow'])
        if P['cloud']:
            thunderhead(T, P['cloud'], P['cloud_base'], lit=7.6, dark=4.2)
        badlands(T, P['wall'], P['top'])
        grass(T, P['top'])
        on = (shadow(P['mounds'], P['posts']) > 0) & (YY >= P['top'])
        T.step[on] = np.maximum(T.step[on] - 4.0, 1.6)
        for m in P['mounds']:
            m.paint(T)
        uncross(T)
        _GROUND[art] = T
    return _GROUND[art]


def scene(art, p=0):
    P = PLAN[art]
    G = ground(art)
    T = Tones()
    T.step, T.name, T.names = G.step.copy(), G.name.copy(), list(G.names)
    on = T.name == T.index('sd_grass')
    T.step[on] += np.round(breath(p, XX + 0.5 * (YY - 40) + 14 * (vn(XX / 2, YY, 3.0, 51) - 0.5)))[on]
    for (x, y, rest), act in zip(P['far'], FAR_ANSWER):
        T.sprite(FAR_ONE[act.get(p, rest)], x, y, INK)
    for (x, y, rest), act in zip(P['small'], SMALL_ANSWER):
        T.sprite(SMALL[act.get(p, rest)], x, y, INK)
    T.sprite(MIDDLE[FEED.get(p, 'feed')], *P['feed'], INK)
    sunk = DIVE.get(p, 0)
    if not sunk:
        T.sprite(MIDDLE[ANSWER.get(p, 'stand')], *P['popper'], INK)
    elif sunk < 9:
        x, y = P['mouth']
        rows = MIDDLE['stand'][:9 - sunk]
        T.sprite([r[:7] for r in rows], x, y, INK)
    pose = CALL.get(p, 'stand')
    T.sprite(SENTRY[pose], P['sentry'][0], P['sentry'][1] - (p == 6), INK)
    for x, y, kind in P['tufts']:
        T.sprite(TUFT[kind][int(float(breath(p, x)) > 0.5)], x, y, TUFT_INK)
    owl = OWL[LOOK.get(p, 'front')]
    T.sprite(owl[:-2] + owl[-1:] if p in BOB else owl, *P['owl'], OWL_INK)
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im)
    return im


def film(art):
    poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
    return np.stack([poses[beat(k)] for k in range(FRAMES)])


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'town')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('sd_evening', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
