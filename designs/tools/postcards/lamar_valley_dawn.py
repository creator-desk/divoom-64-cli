"""lamar-valley-dawn: dawn fog on the Lamar River in Wyoming, a bison herd grazing in it and a line of wolves small on the far ridge.

The picture. A wide open valley in layers: a sheet of low fog lies along the winding river and glows gold and rose where the light reaches it; long rounded ridges step back behind it in blue and violet under a pale gold
and rose sky. Dark bison with high shoulders and low heads stand in silver sagebrush near us, others knee-deep in the fog so that only their backs show. Five wolves, six pixels long, trot along the skyline.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The wolves pass one behind another behind the shoulder of a nearer hill. The fog slides slowly along the river and thins, showing the bending
water, a cow and her tan calf, then closes again. The wolves come back only as a new crossing, from the panel's edge; a near bison lifts its head toward the ridge, its breath showing in the cold, and grazes again.

The face. Even dawn sky lies behind the clock; the wolves' ridge is at row 34, below the still space.

Helpers: ridge (a long rounded hill in one flat tone with a lit rim), fog (low banks of overlapping domes, each moving to the place and the size of the next once a loop; thin= opens a hole in it), bison (laid) with BULL, COW, MID, FAR,
FAR_COW and CALF, WOLF with its STEPS and PACK, river, tuft, wisp (the fog round an animal's legs), crossing (where each wolf is).

The wy_* ramps without a place in their name and the helpers Tones, sky, uncross and curve are those of the series' opener, teton_meadow.py."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lamar-valley-dawn'
FRAMES, SPEED = 48, 200
META = {"title": "Lamar Valley", "category": "nature",
        "description": "Dawn fog slides along the Lamar River in Wyoming as a bison herd grazes in the silver sagebrush and a line of wolves trots along the far ridge. "
                       "#wyoming #bison #pixelart"}
# the series' day pair, dark on pale: a clock in night blue and a date in deep plum
TEXT = ('#0E1C52', '#520C3A')

# The series' ramps used here, shadow .. full light, 11 steps (0-10), and three of this valley's own.
pk.register_ramps({
    # dawn sky: clear morning blue (0-2), pale blue (3-4), lilac (5-6), alpenglow pink (7-8), peach cream (9-10)
    'wy_dawn': pk.make_ramp(['#4C84DE', '#78AAF0', '#A6CCF8', '#D2D2F2', '#F8C6D0', '#FFE0BC']),
    # cloud, mist and steam: blue shade (0-2), silver blue (3-5), pearl (6-7), rose white (8), warm white (9-10)
    'wy_cloud': pk.make_ramp(['#5C74BC', '#86A0DA', '#B2C2EC', '#DCDAF2', '#FBE4E2', '#FFFAEE']),
    # mountain rock, granite, grey stone, blue-grey: navy shade (0-2), slate blue (3-4), blue grey (5-6), pale (7-8), sunlit (9-10)
    'wy_rock': pk.make_ramp(['#18264E', '#2E4678', '#4E6CA0', '#7C98C2', '#B2C6DC', '#F2EEE6']),
    # sagebrush and silver leaves: blue shade (0-2), blue green (3-4), silver green (5-7), pale silver (8), sunlit (9-10)
    'wy_sage': pk.make_ramp(['#24406E', '#3E6A88', '#6494A0', '#96BEB4', '#CADECA', '#FFF6DC']),
    # canvas and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), canvas cream (7-8), white (9-10)
    'wy_white': pk.make_ramp(['#4C66B0', '#8098D2', '#B6C4EA', '#E6DEEE', '#FFEEDA', '#FFFEF4']),
    # animal coats and hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8), cream (9-10)
    'wy_coat': pk.make_ramp(['#1E143A', '#4C2844', '#8A4840', '#C27C4A', '#EAB47C', '#FFECCC']),
    # far ridges at dawn: indigo (0-1), slate violet (2-3), periwinkle (4-5), lilac (6-7), rose haze (8-10)
    'wy_lamar_ridge': pk.make_ramp(['#262C6A', '#424E98', '#6A78C0', '#9A9CD6', '#CCB6DE', '#F6D2D6']),
    # fog with the first sun on it: blue shade (0-1), lilac blue (2-3), lilac (4-5), rose (6-7), gold (8), cream (9-10)
    'wy_lamar_fog': pk.make_ramp(['#5C70BA', '#8292D2', '#AEA6DE', '#E8B2CE', '#FFD2AA', '#FFF2D0']),
    # grass and sagebrush flat at dawn: blue shade (0-1), blue green (2-3), silver green (4-6), pale (7-8), gold (9-10)
    'wy_lamar_flat': pk.make_ramp(['#22386C', '#2F6080', '#4E8494', '#82ACA8', '#C2D4B4', '#FFEDB6']),
})
FINE = ('wy_dawn',)          # laid in quarter steps; the others in half steps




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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


def sky(T, stops, glow=None, ramp='wy_dawn'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun or a fire."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


# ---- bison and wolves, all drawn by hand; letters j to s are the steps of the coat, dark to light

# a bison of 11 or 12 px facing right, body and legs: a lit hump well forward, the back dropping to small hindquarters. Its heads: (first column, first row, rows), near black with a beard and a tan horn (H)
BULL = ['.....qrrq...',
        '....qpponn..',
        '.qrqpoonnmm.',
        'qppppoonnmm.',
        'opooooonnmm.',
        'nooooonnmml.',
        'n.noonnmmml.',
        'm.nm..mmml..',
        '..nm...ml...',
        '..m.l..l.k..']
BULL_HEADS = {'graze': (8, 3, ['.mm.', 'mlHl', 'mllH', 'lkkk', 'lkkk', '.kkk', '.kk.'])}
COW = ['.....qrq....',
       '...qqponn...',
       '.qrpponnm...',
       'qppooonnmm..',
       'oooooonnmm..',
       'n.noonnmm...',
       'm.nm..mml...',
       '..n.m..n.l..',
       '..m.l..m.k..']
COW_HEADS = {'graze': (7, 3, ['.mm..', 'mmlH.', 'mlkkH', 'llkkk', '.lkkk', '..kk.']),
             'half': (7, 1, ['..nn.', '.mmlH', 'mmlHk', 'mllkk', '.lkkk', '..kk.', '..k..']),
             'up': (7, 0, ['.nnH.', 'nmmHl', 'mmllkk', 'mmlkkk', 'mllkk.', '.lkk..', '..k...'])}
MID = {'graze': ['.....qr...', '...qqpon..', '.qqpponnm.', 'qpooonnmmH', 'ooooonnmlk', 'n.onnm.mkk', 'm.nm.m.lkk', '..m..m..k.'],
       'stand': ['.....qr...', '...qqponnH', '.qqpponmmlk', 'qpooonnmlkk', 'ooooonnm.kk', 'n.onnm.m.k.', 'm.nm.m.m...', '..m..m.l...']}
FAR = {'graze': ['...qr.', '.ppon.', 'ooonnl', 'n.m.ml']}
# the cow that the fog uncovers, 8 px, and her calf, tan
FAR_COW = ['...qrq..', '.qponn..', 'qpoonnm.', 'ooonnmlH', 'n.nn.mlk', 'm.n.m.lk']
CALF = ['....o..', '.pqopo.', 'pooonpn', 'noooo.m', 'n.n.n..', 'm.m.m..']
# one wolf, 6 by 5 px, trotting to the right: one ear above a level head and back, a hanging tail, long legs in four drawings, so that each animal is in another step. w its coat, d the darker tail and muzzle
WOLF = ['....w.', '.wwwwd', 'dwwww.']
STEPS = [['.w..w.', 'w...w.'], ['..w.w.', '..w..w'], ['.w.w..', '.w..w.'], ['.w..w.', '..w.w.']]
PACK = [(0, 0.6, 0), (9, 3.4, 2), (17, 1.0, 1), (27, 2.4, 3), (35, 0.2, 2)]          # for each: pixels behind the leader, step of wy_rock, its place in the trot


def laid(T, body, x, foot, heads=None, pose=None, flip=False, light=0.0, foggy=0):
    """A bison, its lowest row on row foot; heads, pose: one of its drawn heads, laid over the body; foggy: how many of its lowest rows are left out, for one that stands in fog."""
    key = inks('wy_coat', light - 0.9, H=('wy_coat', 7.6))
    wide = max([len(body[0])] + [a + len(r[0]) for a, _, r in (heads or {}).values()])
    for rows, top in [(body, 0)] + ([(['.' * heads[pose][0] + r for r in heads[pose][2]], heads[pose][1])] if heads else []):
        rows = [r.ljust(wide, '.') for r in rows][:max(0, len(body) - foggy - top)]
        T.sprite(rows, x, foot - len(body) + top + len(rows), key, flip=flip)


# ---- the valley

def ridge(T, line, step, rim=1.2, seed=1, ramp='wy_lamar_ridge', foot=0.0, deep=14):
    """A long rounded hill in one flat tone, a lit rim 1 px deep along its crest; line: its crest as (column, row) points, each end outside the hill left off; foot: steps of haze added toward `deep` rows below the crest."""
    top = np.round(curve(line, XX))
    on = (YY >= top) & (XX >= line[0][0]) & (XX <= line[-1][0])
    d = YY - top
    fold = 0.5 * (vn(XX + 1.6 * d, d * 0.3, 7.0, seed) > 0.56) * (d > 1)
    T.put(on, ramp, whole(step - fold + foot * np.clip(d / deep, 0, 1) + rim * (d == 0), 2))


def river(T, path):
    """The bending water: path of (column, row, width across, height) points, a flat brush laid along it; morning blue from the sky with a few gold gleams, a dark line under its far bank."""
    on = np.zeros((N, N), bool)
    for (x0, y0, w0, h0), (x1, y1, w1, h1) in zip(path, path[1:]):
        for q in np.linspace(0, 1, 40):
            s = q * q * (3 - 2 * q)
            x, y, w, h = x0 + (x1 - x0) * q, y0 + (y1 - y0) * s, w0 + (w1 - w0) * q, h0 + (h1 - h0) * q
            on |= (np.abs(XX - x) <= w) & (np.abs(YY - y) <= h)
    T.put(np.roll(on, -1, 0) & ~on, 'wy_lamar_flat', 1.6)
    T.put(on, 'wy_dawn', np.where((vn(XX * 0.3 + 3, YY * 3.1, 2.0, 4) > 0.66) & (YY % 2 == 1), 8.5, np.where(vn(XX * 0.3, YY, 2.4, 7) > 0.5, 2.5, 1.5)))


def swap(p):
    """Fog moves on the third frame of each beat only, when the animals hold: 16 states a loop."""
    return p // 2 / (BEATS // 2)


def fog(T, lanes, p, thin=None, seed=5, light=0.0, deep=3.0):
    """Low fog, far lanes first. lanes: (row of its foot, pixels between two domes, half width, height, step of its crest). Once a loop each dome moves to the place and the size of the next one.
    thin(x, row): 0 to 1, how far the fog is gone there. Each dome is pale gold on its crest and falls through rose and lilac to blue below; a thin one shrinks."""
    u = swap(p)
    for n, (foot, gap, half, tall, crest) in enumerate(lanes):
        def form(i):
            a, b, c = (float(_hash(float(i), float(n), seed + q)) for q in (1, 2, 3))
            return np.array([(i + 0.5 * (n % 2) + 0.4 * (a - 0.5)) * gap, half * (0.8 + 0.5 * b), tall * (0.6 + 0.8 * c), 1.2 * (a - 0.5)])
        for i in sorted(range(-3, int(N / gap) + 3), key=lambda i: (i * 7) % 5):
            x, a, b, dy = form(i) * (1 - u) + form(i + 1) * u
            x, y = round(x), foot + dy
            k = 1 - (thin(x, y) if thin else 0)
            if k < 0.15:
                continue
            a, b = a * (0.45 + 0.55 * k), b * (0.25 + 0.75 * k)
            v = (XX - x) / a
            bow = np.sqrt(np.clip(1 - v * v, 0, 1))
            top = np.round(y - b * bow + 0.7 * (vn(XX - x, 0 * XX, 2.8, seed + i % 3) - 0.5))
            low = np.round(y + deep * bow * k)
            d = YY - top
            warm = light + np.clip((34 - x) / 34, -0.9, 1.0) - 1.1 * np.abs(v) ** 2.5
            T.put((np.abs(v) < 1) & (d >= 0) & (YY <= low), 'wy_lamar_fog', whole(np.clip(np.interp(d, range(7), (crest, crest - 1.8, crest - 3.0, crest - 4.0, crest - 4.8, crest - 5.4, crest - 5.8)) + warm - 0.9 * v - 0.4, 1.6, 9.4), 1))


def wisp(T, x, foot, wide, tall, p, n=0):
    """The fog round an animal's legs: two unlike low heaps, rising and falling by a row once a loop."""
    up = 0.5 * math.sin(2 * math.pi * (swap(p) + 0.37 * n))
    for q, (dx, a, b) in enumerate(((-0.22, 0.46, 1.0), (0.30, 0.40, 0.7))):
        cx, a, b = x + (0.5 + dx) * wide, a * wide, b * tall + up
        v = (XX - cx) / a
        bow = np.sqrt(np.clip(1 - v * v, 0, 1))
        top = np.round(foot + 1 - b * bow)
        T.put((np.abs(v) < 1) & (YY >= top) & (YY <= foot + 0.7 * bow), 'wy_lamar_fog', whole(7.0 - 1.4 * (YY - top) - 1.2 * np.abs(v) ** 3 + 0.5 * np.clip((34 - cx) / 30, -1, 1), 1))


# sagebrush near us, small tufts of unlike shape: L lit silver, l silver green, d shade
TUFTS = [['...LL...', '.LLllL..', 'LllLllld', 'lLldlldd', '.dldd.d.'], ['..LL..', '.LlllL', 'Lldlld', '.dd.d.'], ['.LLl.LL.', 'LlllLlld', 'ldlldldd', '.d.dd...'], ['.LL.', 'Llld', '.dd.'], ['LL.', 'lld'], ['.L..', 'LlLl', 'dld.']]


def tuft(T, kind, x, foot, flip=False, light=0.0):
    T.sprite(TUFTS[kind], x, foot, dict(L=('wy_sage', 8.0), l=('wy_sage', 6.0), d=('wy_sage', 2.4)), flip=flip, light=light)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.0), (5, 1.25), (9, 3.0), (14, 6.75), (19, 9.25)],
        far=[(0, 20), (12, 18), (26, 18.6), (40, 20.4), (63, 23)], near_hill=[(38, 33), (44, 27), (50, 19.5), (56, 14), (63, 11.5)], low_hill=[(0, 24), (10, 25), (22, 28.5), (36, 32), (48, 34)],
        floor=30, flat=[(0, 47), (14, 48), (30, 49), (46, 48), (63, 47)], shoulder=49,
        river=[(70, 35, 4, 0.5), (50, 35.4, 5, 0.6), (34, 38, 3, 1.0), (40, 43, 5, 1.4), (58, 44.6, 6, 1.5), (72, 45, 6, 1.5)],
        fog=[(33, 19, 11, 3.2, 8.0), (38, 23, 13, 4.6, 8.0), (44, 20, 12, 5.0, 7.8), (48, 14, 8.5, 2.4, 6.6)], hole=(36, 40, 25, 8.5),
        bull=(4, 61), cow=(39, 59), mids=[('stand', 24, 49, False, 0, 2), ('stand', 3, 47, True, 0, 2), ('graze', 52, 49, True, 1, 2)], far_one=('graze', 48, 37, False), calf=(22, 41), mother=(13, 40),
        tufts=[(3, 29, 54, 1), (4, 0, 52, 0), (1, 55, 56, 1), (5, 18, 55, 0), (0, 25, 60, 0), (1, -2, 58, 0), (2, 15, 64, 0), (0, 55, 65, 1), (3, 33, 65, 0), (4, 38, 62, 0), (4, 52, 61, 0)]),
}
PLAN[False] = dict(
    PLAN[True], sky=[(0, 1.0), (11, 1.75), (19, 3.0), (25, 5.0), (30, 7.5), (35, 9.25)],
    far=[(0, 35), (12, 33.4), (26, 33.8), (40, 35), (63, 37)], near_hill=[(40, 43), (46, 39), (51, 33.5), (57, 28), (63, 25.5)], low_hill=[(0, 38), (10, 38.8), (22, 41), (36, 43), (48, 45)],
    floor=41, flat=[(0, 54), (14, 55), (30, 56), (46, 55), (63, 54)], shoulder=50,
    river=[(70, 43, 4, 0.5), (50, 43.4, 5, 0.6), (34, 46, 3, 1.0), (40, 50, 5, 1.3), (58, 51.6, 6, 1.4), (72, 52, 6, 1.4)],
    fog=[(43, 19, 11, 2.4, 8.0), (47, 23, 13, 4.0, 8.0), (52, 20, 12, 4.4, 7.8), (54.5, 14, 8.5, 2.2, 6.6)], hole=(36, 48, 25, 7.5),
    bull=(4, 63), cow=(41, 63), mids=[('stand', 25, 56, False, 0, 2), ('stand', 1, 53, True, 0, 2), ('graze', 53, 54, True, 1, 2)], far_one=('graze', 48, 46, False), calf=(22, 48), mother=(13, 47),
    tufts=[(3, 28, 59, 1), (1, 17, 60, 0), (1, 56, 59, 1), (5, 32, 62, 0), (2, 18, 65, 0), (0, 56, 66, 1), (3, 35, 65, 0), (4, -1, 57, 0)])

LAP, PACE, LEAD = 96, 3, 43          # the wolves' lap in pixels, their pixels a pose, the leader's column at pose 0
THIN = [(0, 0), (2, 0), (9, 1), (14, 1), (21, 0), (32, 0)]          # how far the fog is open, by pose
HEAD = [(0, 'graze'), (18, 'half'), (19, 'up'), (28, 'half'), (29, 'graze')]
DEW = [(3, 1), (11, 4), (18, 0), (24, 5), (29, 3), (7, 2), (14, 6), (21, 7)]          # the pose at which a drop of dew is brightest, and the tuft it hangs on
BREATH = {20: 0, 21: 1, 22: 2, 23: 3, 24: 0, 25: 1, 26: 2, 27: 3}
PUFFS = [['aa'], ['.aa', 'aaa'], ['.aab', 'aabb', '.bb.'], ['.bb..', 'bb.bb', '..bb.']]


def crossing(p, shoulder):
    """Where the wolves are at pose p: (column, step of the coat, place in the trot). The lap is longer than the ridge and the line together, so the first comes back only when the last is behind the hill."""
    out = []
    for back, tone, at in PACK:
        x = (LEAD - back + PACE * p + 8) % LAP - 8
        if -4 < x < shoulder:
            out.append((x, tone, (p + at) % 4))
    return out


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'])
    far = np.round(curve(P['far'], XX))[0]
    for x, tone, step in crossing(p, P['shoulder']):
        rows = WOLF + STEPS[step]
        T.sprite(rows, x, int(far[max(0, x):x + 6].max()) - 1, dict(w=('wy_rock', tone), d=('wy_rock', max(0, tone - 1))))
    ridge(T, P['far'], 3.8, 1.0, 2, foot=2.0)
    ridge(T, P['near_hill'], 1.8, 1.5, 4, foot=2.4, deep=20)
    ridge(T, P['low_hill'], 2.6, 1.2, 6, foot=1.6)
    T.put(YY >= P['floor'] + 4, 'wy_lamar_flat', whole(3.6 + 1.4 * (vn(XX * 0.3, YY, 2.6, 8) - 0.5), 1))
    river(T, P['river'])
    hx, hy, ha, hb = P['hole']
    open_ = float(np.interp(p // 2 * 2, *zip(*THIN)))

    def thin(x, y):
        return open_ * float(ease(1.8 - 1.2 * math.hypot((x - hx) / ha, (y - hy) / hb)))
    lanes = P['fog']
    fog(T, lanes[:1], p, thin)
    fog(T, lanes[1:2], p, thin, seed=6)
    kind, x, y, flip = P['far_one']
    laid(T, FAR[kind], x, y, flip=flip, light=0.4)
    wisp(T, x - 2, y, 10, 1.6, p, 3)
    T.sprite(FAR_COW, *P['mother'], inks('wy_coat', -0.9, H=('wy_coat', 7.0)))
    if open_ > 0.2:
        T.sprite(CALF, *P['calf'], inks('wy_coat', 0.8, n=('wy_coat', 2.4), m=('wy_coat', 3.0)))
    fog(T, lanes[2:3], p, thin, seed=7)
    top = np.round(curve(P['flat'], XX) + 1.6 * (vn(XX, 0 * XX, 3.5, 3) - 0.5))
    d = (YY - top) / (N - top)
    T.put(YY >= top, 'wy_lamar_flat', whole(6.2 - 2.4 * d + 1.6 * (vn(XX * 0.35, YY * 1.2, 2.6, 9) - 0.5), 1))
    fog(T, lanes[3:], p, None, seed=9, deep=2.2)
    for n, (kind, x, y, flip, light, deep) in enumerate(P['mids']):
        laid(T, MID[kind], x, y, flip=flip, light=0.4 * light)
        wisp(T, x - 2, y, len(MID[kind][0]) + 4, deep, p, n)
    for kind, x, y, flip in P['tufts']:
        tuft(T, kind, x, y, bool(flip))
    for at, n in DEW:
        kind, x, y, flip = P['tufts'][n % len(P['tufts'])]
        far_ = abs((p - at + BEATS / 2) % BEATS - BEATS / 2)
        if far_ < 5:
            row = TUFTS[kind][0]
            q = row.index('L')
            T.dot(x + (len(row) - 1 - q if flip else q), y - len(TUFTS[kind]) + 1, 'wy_white', 6.5 + 3.4 * float(ease(1 - far_ / 5)))
    shade(T, *P['bull'], 12)
    laid(T, BULL, *P['bull'], BULL_HEADS, 'graze')
    shade(T, *P['cow'], 12)
    laid(T, COW, *P['cow'], COW_HEADS, [h for q, h in HEAD if p >= q][-1], flip=True)
    if p in BREATH:
        k = BREATH[p]
        T.sprite(PUFFS[k], P['cow'][0] - 1 - (k + 1) // 2 - len(PUFFS[k][0]), P['cow'][1] - 4 - k // 2, dict(a=('wy_cloud', 9.0), b=('wy_cloud', 7.0)))
    uncross(T)
    return T


def shade(T, x, foot, wide):
    on = (np.abs(YY - foot) < 1) & (XX >= x - 1) & (XX < x + wide + 2) & (T.step >= 0)
    T.put(on & (YY == foot), 'wy_lamar_flat', 2.4)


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dawn')


if __name__ == '__main__':
    ground = {'dawn': [(y, pk.shade('wy_dawn', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=ground)
    pk.finish(problems, code)
