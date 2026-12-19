"""bylot-seabird-cliffs: thick-billed murres swinging off a tall dark cliff above a green sea with floating ice, for the Nunavut series on a 64x64 LED panel.

The picture. A banded sea cliff fills the left side, its beds level, its gullies violet, its outer faces warm: the sun is low and far out on the right, over the sea, so the side with the birds is the lit one. Short level ledges, whitened and
streaked by the birds, carry murres standing upright, dark backs and white fronts, most of them looking out to sea. A loose ring of murres is out over the water. The sea is grey-green, with a broad low swell in level bands, one larger low floe,
a middling one and some small ones, and two murres sitting on it. Far off the low pale edge of a glacier, blue at its foot, meets the sea between low brown hills. The birds are drawn far larger against the cliff than they are, so that they
can be read. The cliff is invented from what such colonies have in common.

The story, once a loop (48 frames at 200 ms). Frame 0 has the most birds in the air. They come round high over the sea and settle one after another, until every place on the ledges is full; then they drop off again one by one, swing out low
over the water, rise at the far side and the ring is as it was. Each murre flies one clear path from its own place back to it, and its place stands empty meanwhile. PLAN's `gone` holds who leaves when, and how far each one's way lies from the
shared loop; these were searched for, so that no two birds in the air ever touch and no pixel flickers.

The face. The cliff stands left of the clock and the cloud right of it. The birds keep below the sky behind the digits: nothing at x 10-54 above row 28 changes."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'bylot-seabird-cliffs'
FRAMES, SPEED = 48, 200
META = {"title": "Bylot Island", "category": "nature",
        "description": "Thick-billed murres drop off the ledges of a tall dark cliff on Bylot Island in Nunavut, swing out over a green sea with floating ice and come home again, a glacier shining far off. #nunavut #seabirds #pixelart"}
# the series' dark pair, for pale skies: a clock in deep sound blue and a date in tundra wine
TEXT = ('#0A2856', '#5E1A20')

# The series' ramps used here, from its opener (narwhal_sound.py), then this picture's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # low-sun day: clear cool blue (0-2), pale blue (3-4), pearl (5-6), apricot cream (7-8), pale gold over the horizon (9-10)
    'nu_day': pk.make_ramp(['#4E8CD2', '#7EB2E6', '#B4D6F0', '#EBE6E4', '#FFE0B4', '#FFF0C6']),
    # white cloud in low sun: blue shade (0-2), lilac (3-4), rose pearl (5-6), cream (7-8), white (9-10)
    'nu_cloud': pk.make_ramp(['#7896CE', '#A6B4DE', '#D4CCE0', '#F6DED2', '#FFF2DC', '#FFFFF8']),
    # grey-green sea: ink teal (0-1), sea green (2-4), grey green (5-6), pale (7-8), shine (9-10)
    'nu_sea': pk.make_ramp(['#0C2E4A', '#1C5462', '#3F8482', '#80B2A6', '#C6DACA', '#FFF2D6']),
    # ice in low sun: glacier blue (0-1), clear blue (2-3), pale blue (4-5), lilac rose (6), amber cream (7-8), warm white (9-10)
    'nu_ice': pk.make_ramp(['#1C5AA0', '#4894D0', '#94C6E8', '#D6D0E0', '#FFDAB2', '#FFF8E4']),
    # the drowned foot of ice: deep teal (0-1), teal (2-4), pale green (5-7), mint (8-10)
    'nu_foot': pk.make_ramp(['#0E4A74', '#1A7C94', '#42B0AC', '#86D6C0', '#C4F0D6', '#F2FFEE']),
    # banded cliff rock: violet (0-1), maroon grey (2-3), russet (4-5), ochre (6-7), buff (8-10)
    'nu_cliff': pk.make_ramp(['#231F4C', '#4A3C62', '#7E5A66', '#B48464', '#E4B884', '#FFE8BE']),
    # black-and-white seabirds: ink (0-1), blue black (2-3), slate (4-5), silver (6-7), white (8-10)
    'nu_bird': pk.make_ramp(['#080C26', '#182044', '#3C4870', '#8A98BC', '#DCE0EA', '#FFFDF4']),
    # ---- this picture's own
    # a ledge whitened by birds: plum shade (0-1), mauve (2-3), rose grey (4-5), shell (6-7), cream (8-10)
    'nu_bylot_ledge': pk.make_ramp(['#4A3C62', '#86707E', '#BC9C98', '#E2C6B2', '#F8E6CC', '#FFFAEA']),
    # low hills far off: blue violet (0-1), mauve (2-3), rose brown (4-5), tan (6-7), peach (8-10)
    'nu_bylot_hill': pk.make_ramp(['#5A6496', '#78749A', '#987F92', '#BC9A8C', '#DEBC9A', '#F8DEB8']),
})
FINE = ('nu_day',)          # ramps laid in quarter steps; the others in half steps
BEATS = 32                  # poses of the sea in a loop, on the shared beat of three frames
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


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
    """Break every small plus of five pixels that stands out from its four corners: its left arm takes the tone of the corner above it. Run it on the still picture only."""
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


def sky(T, stops, glow=None, ramp='nu_day'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def cloud(T, heads, base, light=0.0, ramp='nu_cloud', sun=-1, seed=3):
    """A clean white cloud. heads: hand-laid (column, row, radius), unlike sizes, far ones first; each is shaded as its own flat ball, white toward the sun (1 right, -1 left) and pale blue away from it; everything
    is cut off level at the row `base`, its last row in soft shade and a little ragged."""
    low = base - (vn(XX, 0 * XX, 4.0, seed) > 0.66)
    for x, y, r in heads:
        u, v = (XX - x) / r, (YY - y) / (0.80 * r)
        own = np.hypot(u - 0.40 * sun, v + 0.45)                          # distance from its lit brow
        T.put((np.hypot(u, v) < 1) & (YY <= low), ramp, whole(np.select([own < 0.62, own < 0.98, own < 1.28], [8.6, 7.2, 5.6], 4.0) + light, 1))
    for x in range(N):
        y = int(low[0, x])
        if 0 <= y < N and T.names[T.name[y, x]] == ramp:
            T.dot(x, y, ramp, 4.4 + light)


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# ---- the sea, the ice and the far shore

def sea(T, top, p, far, near, ramp='nu_sea', seed=2):
    """Grey-green water from the row `top`: broad low swells in level bands, narrow far off and deep near us, each rolling into the next one's place once a loop."""
    q = np.clip(YY - top, 0, None)
    deep = 4.4 * np.log(q / 3.4 + 1)
    wander = 1.1 * (vn(XX / 11.0, YY / 3.0, 1.0, seed) - 0.5) + 0.35 * (vn(XX / 4.0, YY, 1.0, seed + 1) - 0.5)
    roll = np.sin(2 * math.pi * (deep * 0.55 + wander * 0.6 - p / BEATS))
    s = far + (near - far) * np.clip(q / (N - top), 0, 1) ** 0.7
    s = s + np.select([roll > 0.80, roll > 0.30, roll > -0.45], [1.5, 0.8, 0.0], -0.7)
    T.put(YY >= top, ramp, whole(s, 2))


def glacier(T, foot, hills, tongue, front, splits):
    """The edge of a glacier far off between low brown hills: hills: (outline as (column, row) points, step), each standing on the row `foot`; tongue: the ice coming down between them, as corners; front: (first column, last column, rows); splits: blue cracks in the front, (column, rows above its foot)."""
    T.put(poly(tongue) & (YY <= foot), 'nu_ice', 5.5)
    a, b, tall = front
    for x in range(a, b + 1):
        high = tall - (min(x - a, b - x) < 3) + (float(vn(float(x), 1.0, 6.0, 12)) > 0.5)
        for j in range(high):
            T.dot(x, foot - j, 'nu_ice', 2.0 if j == 0 else 4.0 if j == 1 else 9.8)
    for x, up in splits:
        T.dot(x, foot - up, 'nu_ice', 2.6)
    for pts, step in hills:
        top = np.floor(np.interp(XX, *zip(*pts)) + 0.5)
        on = (YY >= top) & (YY <= foot) & (XX >= pts[0][0]) & (XX <= pts[-1][0])
        T.put(on, 'nu_bylot_hill', whole(step + 1.2 * (YY == top) - 1.0 * (vn(XX + YY, YY, 3.0, 6) > 0.6), 1))


FLOES = {
    # W lit top, w softer top, b blue side, d deep blue at the water, g pale green foot under water
    'big': ['......WWw..........', '..wWWWWWWWWww..WWw.', 'wWWWWWWWWWWWWWWWWWW', 'bbwbbbbwwbbbbbwbbbb', '.dbbddbbbbddbbbbdd.', '..ggg.gggggg.gggg..'],
    'mid': ['...wWW.....', '.wWWWWWWww.', 'bbbbwbbbbbb', '.ddbbbddb..', '..gggg.gg..'],
    'small': ['..WWw..', 'wWWWWWw', '.bbdbb.', '..gg.g.'],
    'bit': ['.WW.', 'bwbb', '.gg.'],
}


def floe(T, kind, x, foot, flip=False):
    """One loose floe, whole, its last row (the green foot) on the row `foot`."""
    T.sprite(FLOES[kind], x, foot, dict(W=('nu_ice', 9.4), w=('nu_ice', 7.0), b=('nu_ice', 3.4), d=('nu_ice', 1.4), g=('nu_foot', 4.6)), flip=flip)


# ---- the cliff

def cliff(T, edge, foot, faces, beds, cracks, ledges, light=0.0, ramp='nu_cliff', seed=3):
    """A tall banded sea cliff at the left edge of the panel, the sun low on the right. edge: its right outline as (row, column) steps; faces: (corners, step), hand-laid planes, the ones turned to the sun warm and the gullies violet; beds:
    (first row, lift), level strata that run through every plane; cracks: (path, step); ledges: (row, first column, last column, stain), short level shelves whitened by birds, the rock above each one stained pale for `stain` rows."""
    R = np.zeros(N)
    for r, x in edge:
        R[max(0, r):] = x
    R = R[YY.astype(int)]
    on = (XX <= R) & (YY <= foot)
    jog = np.round(1.6 * (vn(0 * XX, YY, 2.6, seed) - 0.5))
    s = np.full((N, N), 3.0)
    for pts, step in faces:
        s = np.where(poly(pts, jog), step, s)
    own = s.copy()
    for r, lift in beds:
        s = np.where(YY >= r, own + lift, s)
        s = np.where((YY == r) & (vn(XX, YY * 5.0, 3.4, seed + 2) > 0.36), own - 1.1, s)            # a thin dark joint, broken, where one bed lies on the next
    grain = vn(XX * 1.1, YY * 1.5, 2.4, seed + 4)
    s = s + 0.8 * (grain > 0.74) - 0.8 * (grain < 0.22)
    s = np.where((XX >= R) & (own > 3), s + 1.2, s)
    T.put(on, ramp, whole(np.clip(s + light, 0.8, 7.6), 1))
    for x in range(int(R[foot, 0]) + 2):                                          # the sea lapping at its foot, on one level row
        T.dot(x, foot + 1, 'nu_sea', 5.0 if float(vn(float(x), 2.0, 4.0, seed + 6)) > 0.5 else 1.6)
    for pts, step in cracks:
        for x, y in pts:
            if on[y, x]:
                T.dot(x, y, ramp, step)
    for y, a, b, stain in ledges:
        for x in range(a, b + 1):
            n = float(vn(float(x), float(y), 2.2, seed + 5))
            ends = min(x - a, b - x)
            for j in range(1, stain + 1):
                if on[y - j, x] and ends >= j * 0.5 and float(vn(float(x), float(y - j), 1.7, seed + 9)) > 0.24 + 0.10 * j:
                    T.dot(x, y - j, ramp, 5.4 if own[y - j, x] > 3 else 4.0)
            T.dot(x, y, 'nu_bylot_ledge', (8.4 if n > 0.3 else 7.0) if own[y, min(x, 63)] > 3 else 6.0)
            run = int(5.4 * max(0.0, float(vn(float(x), float(y), 1.4, seed + 8)) - 0.34))       # pale streaks running down from the ledge
            for j in range(1, 5):
                if y + j < N and on[y + j, x]:
                    if j <= run:
                        T.dot(x, y + j, 'nu_bylot_ledge', 5.6 - 1.1 * j)
                    elif j == 1:
                        T.dot(x, y + 1, ramp, 1.0)


# ---- the murres: k black, w white

SIT = {
    'M': ['.kk', '.k.', 'kkw', 'kkw', '.k.'],                               # side on, its white front to the right
    'Mb': ['kk.', '.k.', 'kkk', 'kkk', '.k.'],                               # its back to us, looking round
    'S': ['.k', 'kw', 'kw', 'k.'],
    'Sb': ['k.', 'kk', 'kk', '.k'],
}
FLY = {
    # near, 9 px from wing tip to wing tip, going right and half turned to us, so that both wings show: raised in a V, or bowed down on either side of the body. One wing from the side is a fin or a sail.
    'up': ['s......s.', 'ss....ss.', '.sss.ss..', '..sskkkk.', '...kwww..'],
    'down': ['...kkkkk.', '..skkkkkk', '.ssswwwss', 'ss..www.s', 's........'],
    'dive': ['..s.....', '..ss....', 'k..sss..', '.kkkkk..', '..wwkkk.', '...wwkkk', '......k.'],
    # farther out, 7 px
    'up far': ['s....s.', 'ss..ss.', '.ss.s..', '..kkkk.', '...ww..'],
    'down far': ['..kkkk.', '.skkkkk', 'ss.wwss', 's.....s'],
    'dive far': ['..s....', '..ss...', 'k..ss..', '.kkkkk.', '..wwkk.', '...wwkk'],
    'turn': ['s.....s', 'ss...ss', '.sskss.', '..kkk..', '...w...'],               # coming round, seen from in front
}
AFLOAT = ['....kk.', 'k...kw.', '.kkkkw.', '..kkww.']
INK = dict(k=('nu_bird', 0.8), s=('nu_bird', 2.0), w=('nu_bird', 9.4))


def stations(points, count):
    """`count` + 1 places along a hand-laid path of (column, row) points, all the same distance apart."""
    P = along(points, 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    at = np.linspace(0, d[-1], count + 1)
    return np.stack([np.interp(at, d, P[:, 0]), np.interp(at, d, P[:, 1])], 1)


DROP, LAND = (5, 6), (9, -5)         # from a bird's place on the ledge: where it drops to first, and where it comes in from


def flight(home, lane, loop, count, near, roof):
    """One murre's way round: from its place on the ledge, down and out along the shared loop moved by `lane`, and back from above: [(column, row, pose, going left), ...], the places it is in on each step of its flight, the ledge itself left
    out. Below the row `near` it is closer to us and drawn larger; it comes in no higher than the row `roof`."""
    (x0, y0), (a, b), (c, d) = home, DROP, LAND
    S = stations([home, (x0 + a, y0 + b)] + [(x + lane[0], y + lane[1]) for x, y in loop] + [(x0 + c, max(roof, y0 + d)), home], count)
    out = []
    for i in range(1, count):
        (x0, y0), (x1, y1) = S[i - 1], S[i + 1]
        dx, dy = x1 - x0, y1 - y0
        far = '' if S[i][1] > near else ' far'
        if dy > 1.25 * abs(dx):
            pose = 'dive' + far
        elif -dy > 1.25 * abs(dx):
            pose = 'turn'
        else:
            pose = ('up', 'down')[(i // 2) % 2] + far
        out.append((S[i][0], S[i][1], pose, dx < 0))
    return out


def fly(T, x, y, pose, left):
    """A murre in the air, its middle at (x, y)."""
    rows = FLY[pose]
    T.sprite(rows, int(math.floor(x - len(rows[0]) / 2 + 0.5)), int(math.floor(y + 2.5)), INK, flip=left)


PLAN = {
    True: dict(
        sky=[(0, 0.75), (7, 2.5), (14, 4.75), (20, 7.0), (27, 8.75)],
        horizon=27, water=(6.4, 3.0),
        clouds=(((60, 5, 5), (53, 4, 6), (45, 6, 4.5), (39, 7, 3)), 8),
        ice=dict(hills=((((22, 23), (27, 22.8), (31, 23), (35, 24.4), (38, 25.6), (40, 26)), 4.0), (((54, 26), (56, 24.4), (59, 22.6), (63, 22)), 4.6)), tongue=((34, 24), (39, 22.6), (45, 21.4), (51, 20.6), (55, 20.8), (61, 23), (61, 27), (36, 27)), front=(38, 55, 3), splits=((43, 1), (44, 1), (50, 1))),
        cliff=dict(
            edge=((0, 19), (3, 20), (8, 21), (13, 20), (17, 22), (21, 23), (28, 27), (33, 26), (39, 25), (43, 29), (46, 31), (52, 33)), foot=55,
            faces=((((-2, -1), (6, -1), (7, 14), (5, 25), (7, 40), (6, 56), (-2, 56)), 4.2), (((6, -1), (9, -1), (10, 12), (8, 24), (10, 38), (10, 56), (6, 56), (7, 40), (5, 25), (7, 14)), 0.9),
                   (((8, -1), (13, -1), (15, 10), (13, 21), (16, 34), (14, 46), (16, 56), (9, 56), (10, 38), (8, 24), (10, 12)), 2.4),
                   (((13, -1), (40, -1), (40, 56), (16, 56), (14, 46), (16, 34), (13, 21), (15, 10)), 4.8),
                   (((21, 56), (20, 49), (22, 42), (25, 38), (27, 44), (26, 50), (27, 56)), 2.2)),
            beds=((0, 0.0), (4, -0.8), (11, 0.4), (15, -0.6), (22, 0.5), (29, -0.9), (32, 0.3), (40, -0.8), (43, 0.2), (49, -0.7)),
            cracks=((((18, 1), (18, 2), (17, 3), (17, 4), (17, 5)), 2), (((19, 30), (19, 31), (20, 32), (20, 33), (20, 34)), 2), (((3, 28), (3, 29), (2, 30), (2, 31)), 2)),
            ledges=((8, 11, 22, 5), (13, 0, 7, 5), (18, 9, 17, 5), (27, 12, 29, 6), (32, 0, 9, 5), (38, 10, 25, 6), (46, 22, 32, 6), (48, 0, 12, 5)), seed=3),
        floes=(('big', 42, 62, False, 8), ('mid', 43, 34, False, 20), ('small', 5, 62, False, 14), ('bit', 44, 52, False, 2), ('bit', 34, 31, True, 26)),
        afloat=((32, 61, False, 10), (56, 51, True, 16)),
        sitting=((13, 26, 'M'), (17, 26, 'M'), (22, 26, 'Mb'), (26, 26, 'M'), (0, 31, 'Mb'), (5, 31, 'M'), (11, 37, 'M'), (16, 37, 'Mb'), (21, 37, 'M'), (24, 45, 'Mb'), (29, 45, 'M'), (2, 47, 'M'), (8, 47, 'M'),
                 (12, 7, 'S'), (15, 7, 'Sb'), (19, 7, 'S'), (0, 12, 'S'), (4, 12, 'Sb'), (10, 17, 'S'), (13, 17, 'S')),
        loop=((42, 42), (52, 39), (58, 29), (57, 16), (46, 11.6)), steps=15, near=28, roof=5,
        gone=((3, (-1, -1), 0), (16, (1, -2), 6), (7, (-3, -5), 6), (15, (1, -5), 9), (1, (1, -2), 17), (10, (-2, 3), 15), (8, (0, 4), 19), (2, (-1, 5), 24), (19, (-2, -3), 24)), start=24,
    ),
    False: dict(
        sky=[(0, 0.5), (5, 1.0), (14, 2.0), (22, 3.5), (27, 5.5), (36, 8.75)],
        horizon=37, water=(6.0, 3.0),
        clouds=(((63, 11, 6), (56, 13, 4.6), (50, 14.6, 2.6)), 15),
        ice=dict(hills=((((20, 33), (25, 32.8), (29, 33), (33, 34.4), (36, 35.6), (38, 36)), 4.0), (((53, 36), (55, 34.4), (58, 32.8), (63, 32)), 4.6)), tongue=((32, 34), (37, 32.6), (43, 31.4), (49, 30.6), (54, 30.8), (60, 33), (60, 37), (34, 37)), front=(36, 54, 3), splits=((41, 1), (42, 1), (48, 1))),
        cliff=dict(
            edge=((0, 13), (6, 14), (11, 15), (17, 14), (21, 15), (26, 18), (30, 21), (35, 25), (40, 24), (45, 23), (48, 27), (51, 29), (56, 31)), foot=58,
            faces=((((-2, -1), (3, -1), (4, 14), (2, 25), (5, 40), (4, 59), (-2, 59)), 4.2), (((3, -1), (5, -1), (6, 12), (5, 24), (8, 38), (8, 59), (4, 59), (5, 40), (2, 25), (4, 14)), 0.9),
                   (((5, -1), (8, -1), (9, 10), (8, 21), (13, 36), (12, 48), (14, 59), (8, 59), (8, 38), (5, 24), (6, 12)), 2.4),
                   (((8, -1), (40, -1), (40, 59), (14, 59), (12, 48), (13, 36), (8, 21), (9, 10)), 4.8),
                   (((19, 59), (18, 52), (20, 46), (23, 43), (25, 48), (24, 54), (25, 59)), 2.2)),
            beds=((0, 0.0), (5, -0.8), (12, 0.4), (17, -0.6), (25, 0.5), (36, -0.9), (39, 0.3), (46, -0.8), (48, 0.2), (53, -0.7)),
            cracks=((((12, 2), (12, 3), (11, 4), (11, 5)), 2), (((17, 37), (17, 38), (18, 39), (18, 40), (18, 41)), 2), (((2, 30), (2, 31), (1, 32), (1, 33)), 2)),
            ledges=((9, 6, 16, 5), (17, 0, 5, 5), (22, 7, 16, 5), (34, 10, 27, 6), (38, 0, 7, 5), (44, 9, 23, 6), (51, 20, 30, 6), (53, 0, 11, 5)), seed=3),
        floes=(('big', 43, 62, False, 8), ('mid', 41, 43, False, 20), ('small', 4, 63, False, 14), ('bit', 46, 55, False, 2), ('bit', 33, 40, True, 26)),
        afloat=((34, 62, False, 10), (56, 56, True, 16)),
        sitting=((11, 33, 'M'), (15, 33, 'M'), (20, 33, 'Mb'), (24, 33, 'M'), (0, 37, 'Mb'), (4, 37, 'M'), (10, 43, 'M'), (15, 43, 'Mb'), (19, 43, 'M'), (22, 50, 'Mb'), (27, 50, 'M'), (3, 52, 'M'), (8, 52, 'M'),
                 (7, 8, 'S'), (10, 8, 'Sb'), (14, 8, 'S'), (0, 16, 'S'), (3, 16, 'Sb'), (9, 21, 'S'), (13, 21, 'S')),
        loop=((40, 48), (51, 47), (59, 39), (59, 30), (47, 32)), steps=14, near=37, roof=31,
        gone=((10, (-2, 1), 0), (2, (-3, 1), 2), (9, (-2, 2), 9), (1, (0, 0), 11), (8, (-2, 2), 15), (7, (1, 5), 19), (3, (0, 2), 24)), start=24,
    ),
}


def ride(p, start):
    """Whether the swell holds a floating thing 1 px higher at the pose p: it lifts it whole at the pose `start` and lets it down 13 poses later."""
    return -1 if (p - start) % BEATS < 13 else 0


def scene(art, k=0):
    P, p = PLAN[art], beat(k)
    T = Tones()
    sky(T, P['sky'])
    cloud(T, *P['clouds'], sun=1)
    glacier(T, P['horizon'] - 1, **P['ice'])
    sea(T, P['horizon'], p, *P['water'])
    cliff(T, **P['cliff'])
    for kind, x, y, flip, start in P['floes']:
        floe(T, kind, x, y + ride(p, start), flip)
    for x, y, flip, start in P['afloat']:
        y += ride(p, start)
        T.sprite(AFLOAT, x, y, INK, flip=flip)
        for i in range(1, 7):
            T.dot(x + i, y + 1, 'nu_sea', 1.0)
    air, away = [], set()
    for who, lane, leaves in P['gone']:
        x, y, _ = P['sitting'][who]
        i = (k + P['start'] - leaves) % FRAMES // 2
        way = flight((x + 2, y - 2), lane, P['loop'], P['steps'], P['near'], P['roof'])
        if i < len(way):
            away.add(who)
            air.append(way[i])
    for who, (x, y, kind) in enumerate(P['sitting']):
        if who not in away:
            T.sprite(SIT[kind], x, y, INK)
    for bird in air:
        fly(T, *bird)
    return T


def frame_at(k, art):
    im = np.zeros((N, N, 3))
    scene(art, k).lay(im)
    return im


def film(art):
    return np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'murres')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('nu_day', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
