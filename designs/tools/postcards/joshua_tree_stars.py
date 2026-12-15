"""joshua-tree-stars: Joshua Tree, in the California series.

The picture. A clear May night in Joshua Tree National Park. One great Joshua tree stands almost black against the Milky Way: a
thick shaggy trunk that forks again and again into crooked, upswept arms, each ending in a round burst of short stiff leaves.
Beside it rounded boulders of monzogranite are heaped up, and between the two a small campfire burns in a ring of stones. The
fire is the only lamp: it lights the near faces of the boulders rose-tan and gold, the sand round it, and one thin edge along the
tree. All else is night, violet and Pacific blue. Smaller Joshua trees stand far off on the plain.

Something alive. A coyote trots along the ridge of the boulders.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: the coyote stands on the ridge, the fire
burns quietly. It lifts its head as one slow shooting star crosses, lowers it again, and trots on behind the highest boulder. The fire
swells once, by small steps, and its light with it. Another coyote, just like the first, comes along the ridge from the right
and stops in the same place, so the loop closes. A few stars brighten and ease, each once a loop.

The face. The same place from further back: the tree stands in the left column and opens its crown below the clock, and the Milky
Way climbs the right one. The clock and the date, in the series' dusk pair, sit on plain night sky; nothing at x 10-54 above row 28
changes.

How it is painted. `Tones` keeps every pixel as a ramp, a step by night and the steps the fire adds, so that the fire can breathe
without turning anything grey. This design's own helpers:
- galaxy: the Milky Way from a bent spine, in close steps, brightest at its foot and behind the crown;
- limb, burst, joshua: the tree from hand-laid limbs; small(): one far off;
- rocks: rounded blocks, each lit from the fire's own place in space, with cracks cut in;
- COYOTE and walk(); FLAMES.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'joshua-tree-stars'
FRAMES, SPEED = 48, 200
META = {"title": "Joshua Tree", "category": "nature",
        "description": "Joshua trees stand dark against the Milky Way while a campfire lights the rounded boulders and a coyote trots "
                       "along the ridge. #joshuatree #milkyway #pixelart"}
# the series' dusk and night pair, light on dark: a pale gold clock and a lilac date
TEXT = ('#FFE9B0', '#D2BEFF')

pk.register_ramps({
    # the opener's dusk and night sky
    'ca_dusk': pk.make_ramp(['#0C1230', '#1A2A5E', '#34488C', '#6A5CA8', '#B86CA0', '#F48A70', '#FFC878']),
    # the Milky Way: from the sky's own violet through jacaranda and lilac to rose, apricot and cream
    'ca_joshua_galaxy': pk.make_ramp(['#3A4690', '#5850AC', '#8066C6', '#B48CD2', '#E6B4C4', '#FFDAB0', '#FFF4DC']),
    # the Joshua tree: near-black violet (0-1), night blue-green (2-3), olive (4-5), firelit leaf and bark to gold (6-10)
    'ca_joshua_leaf': pk.make_ramp(['#100C28', '#1C2444', '#34464C', '#7A6440', '#D8923E', '#FFD884']),
    'ca_joshua_bark': pk.make_ramp(['#120C26', '#2A1C40', '#54304A', '#9C5440', '#E08E4A', '#FFD488']),
    # monzogranite by night and by firelight: violet shade (0-2), plum (3-4), rose-tan (5-6), amber (7-8), pale gold (9-10)
    'ca_joshua_rock': pk.make_ramp(['#241C4C', '#40366E', '#6C4E7E', '#B06C70', '#EE9E68', '#FFDC9C']),
    # the sand: violet by night, rose, then amber close to the fire
    'ca_joshua_sand': pk.make_ramp(['#2C2858', '#4A427A', '#785C86', '#B87874', '#F0A868', '#FFE0A0']),
    'ca_joshua_fire': pk.make_ramp(['#5A1C3A', '#B43430', '#F0662C', '#FFA63C', '#FFDC74', '#FFF8D4']),
})
FINE = ('ca_dusk',)                   # ramps laid in quarter steps; the others in half steps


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
    """A painting kept for each pixel as a ramp, its step by night and the steps the fire adds."""

    def __init__(self):
        self.step, self.fire = np.zeros((N, N)), np.zeros((N, N))
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step, fire=0.0):
        self.step[on] = np.broadcast_to(step, (N, N))[on]
        self.fire[on] = np.broadcast_to(fire, (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step, fire=0.0):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.fire[y, x], self.name[y, x] = step, fire, self.index(name)

    def lay(self, im, strength=1.0):
        """Colour it over im with the fire burning at `strength`."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(np.clip(self.step + self.fire * strength, 0, 10), 4 if name in FINE else 2))[on]


# ---- the night sky

def spine(P):
    """For every pixel: how far along the Milky Way's bent spine its nearest point lies (0 foot .. 1 top) and its signed distance."""
    q = np.array(P['spine'], float)
    t = np.linspace(0, 1, 160)
    k = np.linspace(0, 1, len(q))
    x, y = np.interp(t, k, q[:, 0]), np.interp(t, k, q[:, 1])
    for _ in range(40):                                  # smooth the corners away
        x[1:-1], y[1:-1] = (x[:-2] + 2 * x[1:-1] + x[2:]) / 4, (y[:-2] + 2 * y[1:-1] + y[2:]) / 4
    d = np.hypot(XX[..., None] - x, YY[..., None] - y)
    i = d.argmin(-1)
    dx, dy = np.gradient(x)[i], np.gradient(y)[i]
    return t[i], d.min(-1) * np.sign((XX - x[i]) * dy - (YY - y[i]) * dx)


def galaxy(P):
    """How bright the Milky Way is, 0..1: an even band with soft edges, unlike clouds of light along it and a dark lane that wanders."""
    t, d = spine(P)
    s = t * 78
    w = P['width'] * (0.84 + 0.36 * vn(s, 3 * np.sign(d), 9.0, 3))
    body = np.exp(-1.2 * (np.abs(d) / w) ** 2.2)
    cloud = 0.55 * vn(s, d * 1.1, 4.6, 5) + 0.45 * vn(s, d, 2.1, 6)
    heart = np.interp(t, *zip(*P['bright']))
    v = body * (0.24 + 0.26 * cloud) + np.exp(-((d + 0.8) / (0.5 * w)) ** 2) * heart * (0.02 + 0.66 * cloud ** 1.7)
    mid = 1.2 + 4.4 * (vn(s, 0, 9.0, 11) - 0.5) + 2.2 * (vn(s, 0, 3.4, 12) - 0.5)
    lane = np.clip(1.5 - np.abs(d - mid) / (0.5 + 2.0 * vn(s, 5, 6.0, 13)), 0, 1)
    return v * (1 - P['lane'] * lane)


def dust(g, seed=4):
    """The Milky Way's own small stars: single pixels, never two side by side, closer together where it is brighter."""
    rnd = np.random.RandomState(seed)
    out = []
    for _ in range(900):
        x, y, pick = rnd.randint(0, N), rnd.randint(0, 47), rnd.uniform()
        if pick < 1.5 * g[y, x] - 0.22 and all(max(abs(x - a), abs(y - b)) >= 2 and math.hypot(x - a, y - b) >= 2.3 for a, b in out):
            out.append((x, y))
    return out


def quiet(art):
    """1 where the sky must stay plain and dim for the clock and the date, easing to 0 over 5 px."""
    if art:
        return np.zeros((N, N))
    return np.clip(1 - np.hypot(np.maximum(0, np.maximum(15 - XX, XX - 47)), np.maximum(0, YY - 26)) / 5, 0, 1)


def sky(art):
    """The whole sky, still: night blue to violet, the Milky Way on its own ramp, and the stars."""
    P = PLAN[art]
    s = np.interp(YY, *zip(*P['sky']))
    im = colours('ca_dusk', whole(s, 4))
    g = galaxy(P) * (1 - ease(quiet(art)))
    a = whole(np.clip((g - 0.07) / 0.17, 0, 1), 5)[..., None]
    im = im + (colours('ca_joshua_galaxy', whole(0.4 + 11.6 * np.clip(g, 0, 0.84), 2)) - im) * a
    for x, y in dust(g):
        if any(max(abs(x - a), abs(y - b)) < 3 for a, b, _ in P['stars']):
            continue
        im[y, x] += (np.array(rgb('#FFF4E4'), float) - im[y, x]) * 0.62
    for x, y, c in P['stars']:                           # few, each one pixel, in three strengths
        im[y, x] += (np.array(rgb(STAR[c][0]), float) - im[y, x]) * STAR[c][1]
    return im


STAR = {'a': ('#FFF6E0', 1.0), 'b': ('#DDE4FF', 0.78), 'c': ('#B4BCF4', 0.55)}


# ---- the fire's light

def lamp(P, x, y, z, n, reach=15.0):
    """The steps the fire adds at a place (x, y, z toward us) whose surface looks along n."""
    fx, fy, fz = P['fire'][0], P['fire'][1] - 2.5, 5.0
    v = np.stack([fx - x, fy - y, fz - z])
    d = np.sqrt((v ** 2).sum(0)) + 1e-6
    face = np.clip((np.stack(np.broadcast_arrays(*n)) * v).sum(0) / d, 0, 1)
    return 12.0 * face / (1 + (d / reach) ** 2)


# ---- the boulders

def rocks(T, P, blocks):
    """Rounded blocks, far ones first: (x, row of the middle, half width, half height, lean, how far back, cracks). Each is one smooth
    squarish solid in the fire's light, in whole steps; a crack is a hand-laid line of (x, row) inside it."""
    for i, (cx, cy, rx, ry, lean, back, cracks) in enumerate(blocks):
        x, y = (XX - cx - lean * (YY - cy)) / rx, (YY - cy) / ry
        r = np.abs(x) ** 2.5 + np.abs(y) ** 2.3
        on = r <= 1
        nx, ny = np.sign(x) * np.abs(x) ** 1.7, np.sign(y) * np.abs(y) ** 1.5
        nz = np.sqrt(np.clip(1 - 0.92 * r, 0.03, 1))
        ln = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2)
        n = nx / ln, ny / ln, nz / ln
        grain = 0.9 * (vn(XX, YY * 1.4, 2.6, 40 + i) - 0.5)
        fire = lamp(P, XX, YY, -back + 0.5 * rx * nz, n, 19.0) + grain
        night = 2.5 - 1.6 * n[1] - 0.5 * n[0] + 0.5 * grain          # starlight from above
        T.put(on, 'ca_joshua_rock', whole(np.clip(night, 0.6, 4.5)), whole(np.clip(fire, 0, 8)))
        seam = on & (r > 0.80) & (y > 0.1)                   # the dark joint under and between the stones
        T.step[seam], T.fire[seam] = np.maximum(0.6, T.step[seam] - 1.0), 0.45 * T.fire[seam]
        rim = on & ~np.roll(on, 1, 0) & (fire < 2.5)
        T.step[rim] += 0.8
        for pts in cracks:
            for y0 in range(int(round(pts[0][1])), int(round(pts[-1][1])) + 1):
                x0 = int(round(np.interp(y0, [q[1] for q in pts], [q[0] for q in pts])))
                if 0 <= x0 < N and 0 <= y0 < N and on[y0, x0]:
                    T.step[y0, x0], T.fire[y0, x0] = 0.6, 0.18 * T.fire[y0, x0]


# ---- the Joshua trees

def limb(T, P, pts, seed):
    """One limb along hand-laid (x, row, half thickness) points, shaggy with old leaves that hang down; only its edge toward the fire
    is lit."""
    best = np.full((N, N), 9.0)
    ox, oy, at = np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N))
    run = 0.0
    for (x0, y0, r0), (x1, y1, r1) in zip(pts, pts[1:]):
        ln = math.hypot(x1 - x0, y1 - y0)
        t = np.clip(((XX - x0) * (x1 - x0) + (YY - y0) * (y1 - y0)) / ln ** 2, 0, 1)
        r = r0 + (r1 - r0) * t
        dx, dy = (XX - x0 - t * (x1 - x0)) / r, (YY - y0 - t * (y1 - y0)) / r
        d = np.hypot(dx, dy)
        near = d < best
        best = np.where(near, d, best)
        ox, oy, at = np.where(near, dx, ox), np.where(near, dy, oy), np.where(near, run + t * ln, at)
        run += ln
    shag = 0.34 * (_hash(np.floor(at / 2.0), np.sign(ox), seed) > 0.62)
    on = best <= 1 + shag
    nz = np.sqrt(np.clip(1 - np.minimum(best, 1) ** 2, 0.02, 1))
    fire = lamp(P, XX, YY, 2.0 + 2 * nz, (ox, oy, 0.55 * nz), 18.0)
    tuft = _hash(XX, np.floor((YY + XX) / 2), seed + 3)
    T.put(on, 'ca_joshua_bark', whole(0.7 + 1.5 * (tuft > 0.72) + 0.7 * (ox < -0.3)), whole(np.clip(fire - 1.2 * (tuft < 0.3), 0, 6)))


# the bursts of leaves, by hand: k the dark heart and the leaves in shade, l leaves that catch the starlight
BURSTS = [['....k...l..',
           '.l..kl.l...',
           '..lkklkl.l.',
           'l..lklkkl..',
           '.lkkkkklkkl',
           '..lklkkkk..',
           'kkkkkklkkk.',
           '..kkkkkk..k',
           '.k.kkkkkk..',
           'k...k...k..'],
          ['...l..l....',
           'l...l.k.l..',
           '.lkkllkl..l',
           '..kklkklkl.',
           'lklkkkklk..',
           '..kkklkkkkk',
           '.kklkkkkk..',
           'k.kkkkkk.k.',
           '..k.kkkk..k',
           '.k...k.k...'],
          ['...l.l..',
           '.l.lkl.l',
           '..kklkl.',
           'lkklkkk.',
           '.kkkkklk',
           'kklkkkk.',
           '..kkkk.k',
           '.k..k...'],
          ['..l..l...',
           'l..lkl.l.',
           '.lkklkl..',
           '..klkkklk',
           'kkkkkkk..',
           '.kklkkkkk',
           'k.kkkkk..',
           '..k.k..k.']]


def burst(T, P, kind, x, y, flip):
    """A round burst of short stiff leaves at a limb's end, its middle at (x, y); the leaves on the fire's side are lit."""
    rows = BURSTS[kind]
    wide, tall = len(rows[0]), len(rows)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch == '.':
                continue
            u, v = (i - (wide - 1) / 2) / (wide / 2), (j - (tall - 1) / 2) / (tall / 2)
            r = math.hypot(u, v) + 1e-6
            q = x + i - wide // 2, y + j - tall // 2
            f = float(lamp(P, np.array(float(q[0])), np.array(float(q[1])), np.array(3.0), (u / max(1, r), v / max(1, r), 0.2), 20.0))
            T.dot(*q, 'ca_joshua_leaf', 3.1 if ch == 'l' else 0.9, f * (0.5 if ch == 'k' and r < 0.6 else 1.0))


def joshua(T, P, tree):
    """The great tree: its limbs, far ones first, then the bursts, each over its own limb's end."""
    for i, pts in enumerate(tree['limbs']):
        limb(T, P, pts, 20 + i)
    for b in tree['bursts']:
        burst(T, P, *b)


# far ones, drawn by hand: k against the sky
SMALL = [['.k.k....',
          'kkkk....',
          '.kkkk.k.',
          'kkkk.kkk',
          '..k.kkkk',
          '..kk.kk.',
          '...kkk..',
          '...kk...',
          '...kk...',
          '...kk...'],
         ['...k.k.',
          '...kkkk',
          'k.kkkk.',
          'kkk.kk.',
          'kkkkk..',
          '.kkk...',
          '..kk...',
          '..kk...',
          '..kk...',
          '..kk...']]


def small(T, kind, x, foot):
    """A far one, hazed toward violet."""
    rows = SMALL[kind]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == 'k':
                T.dot(x + i, foot - len(rows) + 1 + j, 'ca_joshua_rock', 0.5 + 0.8 * (i + j > 9))


# ---- the ground

def ground(T, P):
    """The desert floor: violet sand by starlight, a warm pool round the fire, low swells that slope to the left."""
    top = np.round(np.interp(XX, *zip(*P['ground'])))
    on = YY >= top
    near = np.clip((YY - top) / 16, 0, 1)
    d = np.hypot((XX - P['fire'][0]) / 1.9, (YY - P['fire'][1] - 1.0) * 1.25)
    grain = vn(XX * 0.5 + YY * 0.18, YY, 1.6, 31) - 0.5
    night = 3.1 - 0.3 * near + 1.1 * grain
    fire = 6.6 / (1 + (d / 8.0) ** 2) + 1.0 * grain * (d < 16)
    T.put(on, 'ca_joshua_sand', whole(night, 2), whole(np.clip(fire, 0, 7), 2))
    for x, r, wide, slope in P['shadows']:               # what stands near the fire throws a long shadow away from it
        for i in range(wide):
            for w in range(2):
                q, y = int(round(x - i)), int(round(r + slope * i)) + w
                if 0 <= q < N and 0 <= y < N and on[y, q]:
                    T.fire[y, q] *= 0.6
                    T.step[y, q] -= 0.4


def bush(T, P, x, foot, wide, tall, seed):
    """A low desert shrub: a ragged dark mound with a few lit twigs toward the fire."""
    h = foot - YY
    top = tall * np.sqrt(np.clip(1 - ((XX - x) / (wide + 0.4)) ** 2, 0, 1)) * (0.8 + 0.4 * vn(XX, 0 * XX, 1.4, seed))
    on = (h >= 0) & (h < np.round(top))
    side = np.clip((XX - x) / wide * np.sign(P['fire'][0] - x), -1, 1)
    d = np.hypot(XX - P['fire'][0], YY - P['fire'][1])
    T.put(on, 'ca_joshua_leaf', whole(1.2 + 1.3 * h / max(1, tall)), whole(np.clip((3.4 + 3.0 * side) / (1 + (d / 20) ** 2) * (_hash(XX, YY, seed) > 0.3), 0, 6)))


# ---- the campfire: r deep red, o orange, a amber, y yellow, w the white heart

FLAMES = [['..o...',
           '..oo..',
           '.oao..',
           '.oaao.',
           'oaywao',
           'oaywyo',
           '.oywa.'],
          ['...o..',
           '..oo..',
           '.ooao.',
           '.oaao.',
           'oayyao',
           'oaywyo',
           '.oywa.'],
          ['......',
           '.o.o..',
           '.ooao.',
           '.oaaoo',
           'oayyao',
           'oywwyo',
           '.oywa.']]
FIRE = dict(r=2.0, o=4.2, a=6.0, y=7.8, w=9.8)
RING = [(-4, 1, 1.0), (-3, 1, 8.0), (-3, 2, 2.0), (-2, 2, 1.0), (0, 2, 6.0), (1, 2, 1.6), (3, 2, 2.0), (4, 1, 8.0), (4, 2, 1.0), (5, 1, 1.4)]


def fire(im, P, p, strength):
    x0, foot = P['fire']
    for x, y, r in RING:                                 # a ring of stones, lit on the inner side, with embers between
        im[foot + y, x0 + x] = colours('ca_joshua_rock', np.array(r))
    for dx in range(-2, 4):
        im[foot + 1, x0 + dx] = colours('ca_joshua_fire', np.array(1.0 if dx % 3 else 4.4))
    rows = FLAMES[(0, 1, 2, 1)[p // 2 % 4]]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in FIRE:
                im[foot - len(rows) + 1 + j, x0 - 2 + i] = colours('ca_joshua_fire', np.array(FIRE[ch]))


# ---- the coyote, facing left: e ear, g dark saddle, b coat, w pale muzzle and chest, o eye, n nose, c belly, d far legs, t tail, k its tip

COYOTE = dict(
    stand=['..e.e.......',
           '..bbb.......',
           'nwobbgggg...',
           '.wwbbbbbbbt.',
           '...wbbbbbbtt',
           '...wb.cbbb.k',
           '...b.d..b.dk',
           '...b.d..b.d.'],
    half=['..b.e.......',
          'nwobb.......',
          '.wwbbgggg...',
          '...bbbbbbbt.',
          '...wbbbbbbtt',
          '...wb.cbbb.k',
          '...b.d..b.dk',
          '...b.d..b.d.'],
    up=['.nw.........',
        '.wwbe.......',
        '..wobe......',
        '..wbbbgggg..',
        '...bbbbbbbt.',
        '...wbbbbbbtt',
        '...wb.cbbb.k',
        '...b.d..b.dk',
        '...b.d..b.d.'],
    trot1=['..e.e.......',
           '..bbb.......',
           'nwobbggggg..',
           '.wwbbbbbbbtt',
           '...wbbbbbbtk',
           '...bbccbb...',
           '..b.d..b.d..',
           '.b...d.b..d.'],
    trot2=['..e.e.......',
           '..bbb.......',
           'nwobbggggg..',
           '.wwbbbbbbbtt',
           '...wbbbbbbtk',
           '....bccbb...',
           '....bd..db..',
           '....db..bd..'],
)
COAT = dict(e='#4A3038', g='#33264A', b='#5E4450', w='#C89880', o='#120C20', n='#120C20', c='#8A6460', d='#33264A', t='#4E3A50', k='#1C1430')
# poses of the story: the coyote lifts its head, lowers it, goes on; the next one comes in from the right
LIFT, LOWER, LEAVE = 4, 14, 17


def walk(P, p):
    """The coyotes to draw at pose p: (left column, pose)."""
    x0 = P['coyote']
    out = []
    if p < LEAVE:
        out.append((x0, 'half' if p in (LIFT, LOWER - 1) else 'up' if LIFT < p < LOWER - 1 else 'stand'))
    elif x0 - 2 * (p - LEAVE + 1) >= P['hide']:
        out.append((x0 - 2 * (p - LEAVE + 1), 'trot1' if p % 2 else 'trot2'))
    left = BEATS - p                                     # the next one reaches the same place as the loop ends
    if x0 + 2 * left < N - 3 and p > LEAVE:
        out.append((x0 + 2 * left, 'trot1' if p % 2 else 'trot2'))
    return out


def coyote(im, P, p, front):
    for x, pose in walk(P, p):
        rows = COYOTE[pose]
        foot = int(round(np.interp(x + 6, *zip(*P['path']))))
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                q = x + i, foot - len(rows) + 1 + j
                if ch in COAT and 0 <= q[0] < N and not front[q[1], q[0]]:
                    im[q[1], q[0]] = rgb(COAT[ch])


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, 2.4), (14, 3.0), (30, 4.2), (42, 5.2), (50, 5.6)],
        spine=[(62, 50), (52, 36), (40, 25), (24, 13), (8, -10)], width=10.5, lane=0.66, bright=[(0, 1.0), (0.3, 0.75), (0.6, 1.1), (1, 0.8)],
        stars=[(3, 3, 'b'), (9, 12, 'a'), (2, 33, 'c'), (22, 2, 'b'), (40, 4, 'a'), (46, 13, 'c'), (50, 3, 'b'), (60, 3, 'c'), (59, 17, 'a'),
               (51, 21, 'c'), (44, 31, 'a'), (33, 33, 'b'), (62, 28, 'b'), (14, 37, 'b'), (35, 9, 'c'), (57, 33, 'c'), (28, 40, 'c')],
        ground=[(0, 48), (12, 47), (24, 48), (36, 49), (64, 52)], fire=(34, 57),
        shadows=[(14, 60, 16, 0.12)],
        far=[(0, 0, 48), (1, 25, 48)],
        bushes=[(27, 52, 4, 3, 8), (5, 60, 5, 4, 7), (46, 62, 4, 3, 9)],
        ridge=[(57, 47, 11, 7.6, 0.1, 9, [[(55, 40), (54, 45), (56, 52)]]), (44, 47, 6, 6, 0, 10, [])],
        rocks=[(39.5, 43, 6.4, 8.4, 0.10, 4, [[(43, 36), (41, 41), (42, 48)]]), (49.5, 50.4, 6.6, 5.8, -0.1, 3, [[(47, 45), (49, 50), (48, 56)]]),
               (60.5, 51, 6.6, 6.2, 0.12, 2, []), (43.4, 53.6, 4.6, 4.4, 0.0, 1, []), (55, 57.4, 6.4, 5.0, 0.0, -2, [[(53, 53), (54.6, 57), (53, 62)]]),
               (64, 60, 5.6, 5.0, 0, -4, [])],
        tree=dict(limbs=[[(19, 45, 2.2), (14.4, 42.4, 2.0), (10.6, 39, 1.9), (8.6, 35, 1.7), (5.6, 31, 1.5)], [(9.4, 37, 1.8), (11.6, 32, 1.7), (11.4, 27, 1.6), (12.4, 22, 1.5)],
                         [(20.5, 39, 2.2), (26, 37.4, 2.0), (30.2, 34.6, 1.8), (31.6, 30, 1.6)], [(29.6, 35, 1.7), (35.6, 34, 1.5), (41, 30.4, 1.4)],
                         [(16, 63, 4.0), (17, 58, 3.2), (18.4, 50, 2.8), (19, 43, 2.7), (20.6, 36, 2.4), (21.6, 30, 2.1), (23, 24, 1.9)],
                         [(22.6, 25, 1.8), (20.6, 19.6, 1.6), (21, 12, 1.5)], [(23, 24, 1.8), (28, 20, 1.6), (31.4, 14, 1.5)]],
                  bursts=[(3, 5, 28, False), (0, 12, 18, False), (2, 32, 26, True), (3, 42, 27, True), (1, 20, 7, False), (0, 33, 11, True)]),
        coyote=49, hide=35, path=[(38, 43), (47, 40), (64, 40)], meteor=((61, 5), (46, 13)), twinkle=[(9, 12, 22), (40, 4, 28), (59, 17, 4), (44, 31, 12)]),
    False: dict(
        sky=[(0, 2.6), (14, 3.1), (26, 3.5), (36, 4.4), (46, 5.4), (52, 5.6)],
        spine=[(40, 52), (48, 40), (56, 28), (60, 14), (61, -8)], width=8.5, lane=0.40, bright=[(0, 0.95), (0.4, 0.8), (1, 0.5)],
        stars=[(2, 3, 'b'), (12, 4, 'a'), (30, 2, 'c'), (55, 6, 'a'), (62, 12, 'b'), (58, 21, 'c'), (61, 31, 'a'), (50, 33, 'b'), (35, 29, 'a'),
               (34, 41, 'c'), (44, 2, 'c')],
        ground=[(0, 51), (12, 50), (24, 50), (36, 51), (64, 54)], fire=(32, 58),
        shadows=[(9, 61, 12, 0.1)],
        far=[(1, 22, 50)],
        bushes=[(20, 55, 4, 3, 8), (1, 62, 4, 3, 7), (44, 63, 4, 3, 9)],
        ridge=[(57, 50, 11, 6.6, 0.1, 9, [[(55, 44), (54, 48), (56, 54)]]), (44, 50, 6, 5, 0, 10, [])],
        rocks=[(39, 45.6, 6.4, 9.8, 0.10, 4, [[(42.4, 37), (40.6, 43), (41.4, 52)]]), (48, 53, 6.2, 5.2, -0.1, 3, [[(46, 48), (47.6, 53), (47, 58)]]),
               (60, 54, 6.4, 5.6, 0.12, 2, []), (42, 56, 4.2, 3.8, 0.0, 1, []), (54, 59, 6.2, 4.4, 0.0, -2, [[(52, 55), (53.4, 59), (52, 63)]])],
        tree=dict(limbs=[[(10.4, 44, 2.0), (6.6, 41, 1.9), (4, 37, 1.8), (3.4, 32, 1.6)],
                         [(11.6, 39, 2.0), (16, 37.6, 1.9), (19.4, 34.6, 1.8), (20.6, 31.6, 1.6)], [(18.6, 36, 1.7), (24, 36.4, 1.5), (27, 34.4, 1.4)],
                         [(8, 63, 3.8), (9, 58, 3.0), (10, 50, 2.7), (10.6, 44, 2.6), (11.8, 37, 2.3), (11, 30, 2.0), (9, 24, 1.8)],
                         [(9, 25, 1.7), (5.6, 20, 1.5), (4.8, 16, 1.4)], [(9.4, 25, 1.7), (12, 20, 1.5), (12, 15, 1.4)]],
                  bursts=[(2, 3, 29, False), (3, 20, 30, False), (2, 29, 33, True), (3, 3, 15, True), (2, 12, 10, False)]),
        coyote=50, hide=34, path=[(38, 47), (47, 44), (64, 44)], meteor=((50, 28), (37, 33)), twinkle=[(55, 6, 22), (61, 31, 5), (2, 3, 28), (35, 29, 25)]),
}
FALL = (6, 12)                        # the poses of the shooting star
SWELL = (8, 30)                       # the poses over which the fire swells and eases


def glow(p):
    """How strongly the fire burns at pose p: one swell a loop, by small steps."""
    t = (p - SWELL[0]) / (SWELL[1] - SWELL[0])
    return 1 + 0.16 * (math.sin(math.pi * t) ** 2 if 0 < t < 1 else 0)


def lights(im, P, p):
    """The stars that brighten once a loop and the shooting star, which crosses in six soft steps."""
    for x, y, c in P['twinkle']:
        d = abs((p - c + BEATS / 2) % BEATS - BEATS / 2)
        a = float(ease(1 - d / 5.0))
        im[y, x] += (np.array(rgb('#FFF6E0'), float) - im[y, x]) * (0.35 + 0.65 * a)
    if FALL[0] <= p < FALL[1]:
        (x0, y0), (x1, y1) = P['meteor']
        path = pk.line(x0, y0, x1, y1)
        head = (p - FALL[0] + 1) / (FALL[1] - FALL[0]) * (len(path) - 1)
        for i, (x, y) in enumerate(path):
            back = head - i
            if 0 <= back < 8:
                fade = (1 - back / 8) * min(1, (len(path) - head + 2) / 5, (i + 2) / 4)
                im[y, x] += (np.array(rgb('#FFF2D0'), float) - im[y, x]) * 0.9 * fade


_STILL = {}


def still(art):
    """The parts that never change: the sky, A the plain and the ridge the coyote walks on, B what stands before it."""
    if art not in _STILL:
        P = PLAN[art]
        A, B = Tones(), Tones()
        for kind, x, foot in P['far']:
            small(A, kind, x, foot)
        ground(A, P)
        rocks(A, P, P['ridge'])
        for b in P['bushes'][:1]:
            bush(A, P, *b)
        rocks(B, P, P['rocks'])
        for b in P['bushes'][1:]:
            bush(B, P, *b)
        joshua(B, P, P['tree'])
        if not art:
            B.fire *= np.clip((YY - 28) / 4, 0, 1)       # nothing beside the clock may change, so no firelight reaches up there
        _STILL[art] = sky(art), A, B
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    back, A, B = still(art)
    im = back.copy()
    lights(im, P, p)
    A.lay(im, glow(p))
    coyote(im, P, p, B.name >= 0)
    B.lay(im, glow(p))
    fire(im, P, p, glow(p))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'night')


if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('ca_dusk', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies,
                                 keep={c for c in COAT.values()})
    pk.finish(problems, code)
