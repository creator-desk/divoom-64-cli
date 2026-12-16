"""battle-harbour: an arctic fox on the boardwalk of an old fishing station on a bare Labrador island.

The picture. A cold, clear, very early morning, the sun low on the left under a pale green and lemon sky. A broad boardwalk of weathered silver-brown planks, with no rail, sweeps in an S from the near left corner over bare rock up
to three plain white wooden fishing buildings with red trim and dark roofs, each turned its own way, cream to the sun and blue in shade. Low green-gold and wine-red plants grow in the hollows, and long violet shadows
lie over the stone. Past the buildings is a narrow dark blue harbour with a low far shore, and outside its mouth stand two small icebergs, one tall and split, one low and slanting, pale blue and lilac. A small arctic
fox in the last of its white winter coat trots along the planks, its brush as long as its body.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The fox trots up the near planks, stops with one forepaw raised and looks out at the ice; a small piece slides from the tall berg and a
ring spreads; the fox lifts its nose to sniff and trots on, round both bends, smaller each time, and out of sight behind the second building. Wind crosses the grasses. The fox comes again from the near edge.

How the loop closes: the fox is gone before it enters again, so there is never a second one, and its last step brings it to the place and the pose of frame 0.

The face. Clock and date lie on plain sky; the first building stands in the left side column, the tall berg in the right one, and the harbour is below row 35. Nothing at x 10-54 above row 28 changes.

The ground is one slanting plane in metres (Ground), so the walk keeps its true width round both bends; the fox is drawn by hand in three sizes to the same scale.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'battle-harbour'
FRAMES, SPEED = 48, 200
META = {"title": "Battle Harbour", "category": "nature",
        "description": "An arctic fox trots up the boardwalk past the white fishing buildings of Battle Harbour, Labrador, and stops to look at the icebergs "
                       "beyond the harbour. #labrador #arcticfox #pixelart"}
# the series' day pair, set by iceberg_alley.py: dark on pale
TEXT = ('#4C0C1E', '#0A2460')

# The ramps from iceberg_alley.py that this picture uses, then its own (nl_battle_*): shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # iceberg ice in shade: cobalt (0-2), blue (3), turquoise (4-5), pale aqua (6-7), cold white (8-10)
    'nl_ice': pk.make_ramp(['#163E94', '#1C6CBC', '#2EA4CC', '#7CD0DC', '#C4ECEE', '#F4FCF8']),
    # ice under water, shallows over sand: deep teal (0-2), teal (3-4), turquoise (5-6), glowing aqua (7-8), pale mint (9-10)
    'nl_glow': pk.make_ramp(['#0C3A60', '#0E6484', '#1498A8', '#3CCCC4', '#90ECD8', '#E0FFF0']),
    # sea by day: deep blue-green (0-2), sea blue-green (3-4), clear teal (5-6), pale aqua (7-8), peach shine (9-10)
    'nl_sea': pk.make_ramp(['#0C2C54', '#124C70', '#237894', '#68AEBC', '#C0DCD8', '#FFE2BC']),
    # fog, silver and not grey: blue shade (0-2), silver blue (3-5), silver (6-7), pearl (8-10)
    'nl_fog': pk.make_ramp(['#6C98C4', '#94B8D8', '#B8D2E6', '#D6E6EE', '#ECF2F0', '#FFFAEC']),
    # house red: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'nl_red': pk.make_ramp(['#3C1038', '#801C3C', '#C42C38', '#F0503C', '#FF9468', '#FFDCB0']),
    # white paint: blue shade (0-2), pale blue (3-5), cold white (6-7), warm white (8-10)
    'nl_white': pk.make_ramp(['#4C74B0', '#80A4D0', '#B4CCE4', '#DCE6EE', '#FCF0E0', '#FFFCF0']),
    # weathered wood, stages and wharves: plum (0-2), silver brown (3-5), driftwood (6-7), sunlit (8-10)
    'nl_wood': pk.make_ramp(['#281C44', '#54405C', '#846870', '#B4948C', '#E4C4A8', '#FFECCC']),
    # roofs, tar paper, iron and dark boots: ink (0-2), blue slate (3-5), worn edge (6-8), sunlit (9-10)
    'nl_roof': pk.make_ramp(['#0E1434', '#202C54', '#3C4C78', '#6C7CA0', '#ACACBC', '#FFDCBC']),
    # early morning sky: cold blue-green (0-2), pale green (3-5), lemon (6-8), pale apricot gold (9-10)
    'nl_battle_sky': pk.make_ramp(['#5FA0BE', '#86C2C4', '#BCE0C6', '#E2EEB4', '#FFF0A8', '#FFDCA0']),
    # bare gneiss: violet shade (0-3), mauve (4-5), rose stone (6-7), sunlit cream (8-10)
    'nl_battle_rock': pk.make_ramp(['#241C50', '#443C7C', '#745E98', '#B08EA4', '#E6C2AC', '#FFF0CC']),
    # crowberry and sedge, green-gold: deep teal (0-1), moss (2-4), olive gold (5-6), gold (7-8), pale (9-10)
    'nl_battle_heath': pk.make_ramp(['#17384C', '#33604E', '#688A3A', '#A8AA36', '#DCCA54', '#FFF2A4']),
    # bearberry leaves, wine red: plum (0-2), wine (3-5), crimson rose (6-7), sunlit (8-10)
    'nl_battle_wine': pk.make_ramp(['#30143E', '#5C1C48', '#942E50', '#C85054', '#F09468', '#FFDEA4']),
    # small icebergs in cold morning light: periwinkle shade (0-2), lilac blue (3-5), pale lilac (6-7), lemon white (8-10)
    'nl_battle_ice': pk.make_ramp(['#4A68B8', '#7C98DC', '#A8BCEE', '#D0D0F6', '#EEE8F6', '#FFFCE6']),
    # the fox's winter coat: near black (0), blue shade (2-5), pale blue (6-7), cream white (9-10)
    'nl_battle_fox': pk.make_ramp(['#1A1630', '#5C6CB4', '#98AEE4', '#B8C8F2', '#E6EAFA', '#FFFDF4']),
    # worn planks: plum (0-2), violet brown (3-4), silver brown (5-6), pale driftwood (7-8), lemon cream (9-10)
    'nl_battle_plank': pk.make_ramp(['#34265A', '#66546A', '#A08C84', '#D0B89E', '#F0D8B4', '#FFF6D4']),
})
FINE = ('nl_battle_sky',)          # ramps laid in quarter steps; the others in half steps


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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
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


def trace(pts, ease_=True):
    """The pixels of a thin line through (x, row) points, once each and in order, with no doubled corners."""
    P = np.array(pts, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    s = np.linspace(0, at[-1], int(at[-1] * 12) + 2)
    f = curve if ease_ else lambda p, q: np.interp(q, [i for i, _ in p], [j for _, j in p])
    xs, ys = f(list(zip(at, P[:, 0])), s), f(list(zip(at, P[:, 1])), s)
    out = []
    for q in zip(np.floor(xs + 0.5).astype(int).tolist(), np.floor(ys + 0.5).astype(int).tolist()):
        if not out or out[-1] != q:
            out.append(q)
            while len(out) > 2 and abs(out[-1][0] - out[-3][0]) == 1 and abs(out[-1][1] - out[-3][1]) == 1:
                out.pop(-2)
    return out


def sky(T, stops, glow):
    """The sky: stops of (row, step); glow: (x, row, reach, lift, how flat it lies) round the low sun off the panel."""
    x, y, r, up, flat = glow
    s = np.interp(YY, [a for a, _ in stops], [b for _, b in stops]) + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, 'nl_battle_sky', whole(np.clip(s, 0, 9.8), 4))


def berg(T, B):
    """A small iceberg: flat planes laid by hand, (step, corners), inside its outline."""
    body = poly(B['outline'])
    T.put(body, 'nl_battle_ice', 4)
    for step, pts in B['planes']:
        T.put(body & poly(pts), 'nl_battle_ice', step)


def slab(T, crest, cuts, low=None):
    """Bare rock from a crest line of (column, row) points down to the panel's foot (or to the line `low`): hand-laid cuts (column at the crest, columns it leans by over ten rows, step of the face to its right),
    a sunlit rim on the crest."""
    top = np.round(np.interp(XX, *zip(*crest)))
    on = (XX >= crest[0][0]) & (XX <= crest[-1][0]) & (YY >= top)
    if low:
        on &= YY <= np.round(np.interp(XX, *zip(*low)))
    s = np.zeros((N, N))
    for a, lean, tone in cuts:
        s = np.where(XX >= a + lean * (YY - top) / 10, tone, s)
    T.put(on, 'nl_battle_rock', whole(s + 1.4 * (YY == top) - 0.5 * ((YY - top) > 5), 2))


def heath(T, patches, seed=0):
    """Low plants in the hollows: (x, row of the middle, half width, half height, ramp letter g or w, step), flat lumpy cushions with a ragged edge, lit on the crown and to the left."""
    for i, (x, y, rx, ry, kind, step) in enumerate(patches):
        u, v = (XX - x) / rx, (YY - y) / ry
        edge = 0.72 + 0.5 * vn(XX, YY * 1.6, 2.2, seed + i)
        on = (u * u + v * v < edge) & (T.step >= 0)
        tuft = vn(XX * 0.8, YY * 1.5, 1.7, seed + 40 + i)
        T.put(on, 'nl_battle_heath' if kind == 'g' else 'nl_battle_wine', whole(np.clip(step - 1.3 * v - 0.5 * u + 2.4 * (tuft - 0.5), 1, 9), 1))


class Ground:
    """The island's slope as one plane in metres, seen by a small camera: row = v + h x scale, scale in pixels a metre. It carries the walk, so that the planks keep their width round the bends."""

    def __init__(self, v, h, f=64.0):
        self.v, self.h, self.f = v, h, f

    def metres(self, x, row):
        z = self.f * self.h / np.maximum(0.8, np.asarray(row, float) - self.v)
        return (np.asarray(x, float) - 32) * z / self.f, z

    def scale(self, row):
        return (row - self.v) / self.h


def walk(T, G, path, wide=1.12, high=0.2):
    """The boardwalk: cross planks of a pale worn wood along a hand-laid middle line of (column, row) points, each plank one tone; a dark edge below it on the near side, and no rail. Returns its mask."""
    mx, mz = G.metres([p[0] for p in path], [p[1] for p in path])
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(mx), np.diff(mz)))])
    s = np.arange(0, at[-1], 0.03)
    px, pz = curve(list(zip(at, mx)), s), curve(list(zip(at, mz)), s)

    def lie(rows):
        gx, gz = G.metres(XX, rows)
        far = np.hypot(gx[..., None] - px, gz[..., None] - pz)
        i = far.argmin(2)
        return np.take_along_axis(far, i[..., None], 2)[..., 0], s[i]
    d, u = lie(YY)
    sc = G.scale(YY)
    pitch = np.where(sc > 11.5, 0.24, np.where(sc > 8.6, 0.36, 0.5))
    n = np.floor(u / pitch)
    half = wide / 2 * (1 + 0.07 * (_hash(n, 0 * n, 8) - 0.5))        # no two planks quite the same length
    on = (d < half) & (YY > G.v + 2)
    tone = 5.3 + 1.1 * (_hash(n, 0 * n, 5) - 0.5)
    seam = (u / pitch - n) * pitch * sc < 1.0
    tone = np.where(seam & (sc > 8.6), tone - np.where(sc > 11.5, 1.6, 1.3), tone)
    for t in range(1, 4):                                   # the near edge: the planks' ends and the dark under them
        below = (lie(YY - t)[0] < wide / 2 * 1.02) & ~on & (YY - t > G.v + 2) & (t <= np.where(sc < 8.6, 1, np.round(high * sc)))
        T.put(below, 'nl_battle_plank', 1.6 if t == 1 else 0.4)
    T.put(on, 'nl_battle_plank', whole(tone, 2))
    return on


def house(T, H):
    """A plain white wooden building turned by `turn` degrees: x and base place its middle on the ground, s is pixels a metre, wide the gable's width, long its length, wall and roof their heights in metres.
    Faces toward the sun are cream, faces away blue; red corner boards and gable boards. Doors and windows are laid by hand in `marks`: (ramp, step, column, row, columns, rows)."""
    a = math.radians(H['turn'])
    s, w, l, h, r = H['s'], H['wide'] / 2, H['long'] / 2, H['wall'], H['roof']
    L, W = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))

    def at(i, j, up):
        gx, gz = L[0] * i + W[0] * j, L[1] * i + W[1] * j
        return H['x'] + s * gx, H['base'] - s * up - s * 0.16 * gz
    near = -1 if W[1] > 0 else 1                             # the long side that faces us
    end = -1 if L[1] > 0 else 1                             # the gable that faces us
    sun = lambda nx: 8.6 if nx < -0.35 else 5.6 if nx < 0.1 else 3.0  # noqa: E731
    o = 0.22
    T.put(poly([at(end * (l + o), -near * (w + o), h - 0.15), at(end * (l + o), 0, h + r), at(-end * (l + o), 0, h + r), at(-end * (l + o), -near * (w + o), h - 0.15)]), 'nl_roof', 2.0)
    side = poly([at(-l, near * w, 0), at(l, near * w, 0), at(l, near * w, h), at(-l, near * w, h)])
    T.put(side, 'nl_white', sun(W[0] * near) - 0.8 * (np.round(YY) % 2) * H.get('boards', 1))
    gable = poly([at(end * l, -w, 0), at(end * l, w, 0), at(end * l, w, h), at(end * l, 0, h + r), at(end * l, -w, h)])
    T.put(gable, 'nl_white', sun(L[0] * end) - 0.8 * (np.round(YY) % 2) * H.get('boards', 1))
    lit = W[0] * near < -0.1
    roof = poly([at(end * (l + o), near * (w + o), h - 0.2), at(end * (l + o), 0, h + r + 0.1), at(-end * (l + o), 0, h + r + 0.1), at(-end * (l + o), near * (w + o), h - 0.2)])
    T.put(roof, 'nl_roof', 4.4 if lit else 2.6)
    for p, q in ((at(end * (l + o), near * (w + o), h - 0.2), at(end * (l + o), 0, h + r + 0.1)), (at(end * (l + o), -near * (w + o), h - 0.2), at(end * (l + o), 0, h + r + 0.1))):
        for x, y in trace([p, q], False):
            T.dot(x, y, 'nl_red', 5.4 if L[0] * end < 0.1 else 4.0)
    for ramp, step, x, y, c, d in H.get('marks', ()):
        for i in range(c):
            for j in range(d):
                T.dot(x + i, y + j, ramp, step)


# ---- what is alive, all drawn by hand

# the fox, facing right, at three sizes: w white winter coat, s its blue shade, e small round ears, k eye and nose. The brush is as long as the body, low and level behind, clear of the hind legs
_HEAD = ['........e..e.', '........wwww.', '.......wwwkw.', '.ww.wwwwwwwwk']
_LOOK = ['........e..e.', '........wwww.', '........wwkw.', '.......wwwwwk', '.ww.wwwwwwww.']
_SNIFF = ['.......e..e.k', '........wwwww', '........wkww.', '.......wwwww.', '.ww.wwwwwwww.']
_BODY = ['wwwwwswwwwws.', 'wwwwwwswwws..']
_PAW = ['wwwwwswwwwws.', 'wwwwwwswwwww.', '.ssss.w..s.ww', '......w..s...']
FOX = {'a': _HEAD + _BODY + ['.ssss.ws.sw..', '.....w..s..w.'], 'b': _HEAD + _BODY + ['.ssss..w.sw..', '.......w..w..'],
       'c': _HEAD + _BODY + ['.ssss.sw.ws..', '.....s..w..s.'], 'd': _HEAD + _BODY + ['.ssss..w.ws..', '......w...w..'],
       'paw': _HEAD + _PAW, 'look': _LOOK + _PAW, 'sniff': _SNIFF + _PAW}
_MID = ['.....e..e.', '.....wwww.', '.....wwkw.', '.w.wwwwwwk', 'wwwwswwww.', 'wwwwwsws..']
MID = {'a': _MID + ['.ss.w.s.w.'], 'b': _MID + ['.ss..w.w..']}
_SMALL = ['....e..e', '....wwkw', '.w.wwwwk', 'wwwswww.']
SMALL = {'a': _SMALL + ['ss.w.sw.'], 'b': _SMALL + ['ss..ww..']}
COAT = dict(w=('nl_battle_fox', 10.0), s=('nl_battle_fox', 5.4), e=('nl_battle_fox', 6.6), k=('nl_battle_fox', 0.0))


def fox(T, P, p):
    """The fox at pose p: P['trot'] lists (pose, column of its middle, row of its feet, size, drawing, facing right). Its long shadow lies to the right on the planks."""
    if p not in P['trot']:
        return
    x, foot, size, pose, right = P['trot'][p]
    rows = {'big': FOX, 'mid': MID, 'small': SMALL}[size][pose]
    w = max(len(r) for r in rows)
    rows = [r.ljust(w, '.') for r in rows]
    n = {'big': 5, 'mid': 4, 'small': 2}[size]
    wood, rock_ = T.index('nl_battle_plank'), T.index('nl_battle_rock')
    for j, dark in ((1, 2.4), (2, 1.4))[:2 if size == 'big' else 1]:
        for q in range(x - w // 2 + 1 + j, x - w // 2 + w + n - 3 * j):
            y = foot + j
            if 0 <= q < N and 0 <= y < N and T.name[y, q] in (wood, rock_) and T.step[y, q] > 3:
                T.step[y, q] -= dark
    coat = COAT if size != 'small' else {c: (r, max(0, v - 1.8)) for c, (r, v) in COAT.items()}          # in the first building's shadow
    T.sprite(rows, x - w // 2, foot, coat, flip=not right)


def ice(T, P, p):
    """A small piece slides from the tall berg at poses 6 to 9, a low splash, and a ring that spreads and fades."""
    x, y, line = P['drop']
    down = {5: 0, 6: 1, 7: 2, 8: 4, 9: 7}
    if p in down and y + down[p] <= line:
        T.sprite(['sr.', 'rqo'], x - 1 - down[p] // 3, y + down[p], {ch: ('nl_battle_ice', i) for i, ch in enumerate('jklmnopqrs')})
    if p in (10, 11):
        T.sprite([['..s.', 'srsr'], ['.r..s', 'rqrsq']][p - 10], x - 4, line, {ch: ('nl_battle_ice', i) for i, ch in enumerate('jklmnopqrs')})
    if p >= 11:
        r = 2.0 + 1.3 * (p - 11)
        up = 3.2 * max(0.0, 1 - (p - 11) / 13)
        sea_ = T.index('nl_sea')
        if up > 0.4:
            for t in np.linspace(0, 2 * math.pi, int(16 * r) + 8, endpoint=False):
                if 0.2 < (t / math.pi) % 2 < 0.8 or 1.3 < (t / math.pi) % 2 < 1.66:
                    q, w = int(math.floor(x - 2 + r * math.cos(t) + 0.5)), int(math.floor(line + 1 + 0.3 * r * math.sin(t) + 0.5))
                    if 0 <= q < N and 0 <= w < N and T.name[w, q] == sea_:
                        T.step[w, q] = np.clip(A_STEP(w, q, P) + up, 0, 9)


def A_STEP(y, x, P):
    return still(P['art'])[0].step[y, x]


def grass(T, P, p):
    """Tufts of sedge: thin separate blades (columns from the root, height, lean at the tip, step), all leaning one way and 2 px or more apart at the foot, since a fan from one root is a cactus; the tips bend further as one gust passes from left to right."""
    for x, y, blades in P['sedge']:
        g = 3.0 * math.exp(-((p - 20 - x / 14) / 3.0) ** 2)
        for dx, tall, lean, step in blades:
            tip = lean + g * tall / 8
            line = trace([(x + dx + tip * (j / tall) ** 1.5, y - j) for j in range(tall)], False)
            for i, (q, w) in enumerate(line):
                T.dot(q, w, 'nl_battle_heath', step + 2.5 * i / len(line))



PLAN = {
    True: dict(art=True,
        sky=[(0, 0.0), (8, 2.0), (14, 4.5), (20, 7.0)], glow=(0, 20, 26, 1.2, 0.5),
        bergs=[dict(outline=[(45.6, 21), (45.6, 18), (47.4, 16.6), (48.4, 12), (50, 9), (51, 5.4), (52.6, 4.6), (54.4, 8), (55, 12), (57, 13.4), (59.4, 14), (60.4, 16.6), (62.4, 18.4), (63, 21)],
                    planes=[(9.5, [(44, 22), (45, 16), (48, 10), (51, 3), (52.4, 4), (52, 10), (50, 16), (49, 22)]), (8, [(44, 22), (45, 17), (48, 16), (49.6, 18), (48, 22)]), (6.5, [(49, 22), (50, 16), (52, 10), (52.4, 4), (54, 6), (54, 13), (52.6, 22)]),
                            (3.5, [(52.6, 22), (54, 13), (54, 5), (56, 12), (57, 15), (55.6, 22)]), (9.5, [(55.4, 11), (60, 13), (60, 16), (57.4, 18), (56, 15)]), (5.5, [(55.6, 22), (56, 15), (57.4, 18), (58.6, 22)]), (2.5, [(58.6, 22), (57.4, 18), (60.4, 15), (64, 18), (64, 22)])]),
               dict(outline=[(39, 21), (39.4, 18.4), (40.6, 15.6), (42, 16.4), (43.6, 19), (44, 21)], planes=[(8.5, [(38, 22), (38, 15), (41.4, 14), (41.6, 22)]), (4, [(41.4, 14), (46, 18), (46, 22), (41.6, 22)])])],
        bands=[(21, 3.5), (22, 2.5), (24, 1.5), (27, 0.5)],
        gleams=[(46, 22, 4, 'nl_battle_ice', 6), (54, 22, 5, 'nl_battle_ice', 3.5), (49, 24, 3, 'nl_battle_ice', 3), (40, 22, 2, 'nl_battle_ice', 4)],
        far=[([(55, 26), (57, 24.6), (61, 24), (64, 23)], [(50, 0, 3), (60, 0, 1.5)], [(55, 26), (64, 27)])],
        slabs=[([(-1, 27), (20, 27), (36, 27), (42, 28), (46, 30), (52, 31), (57, 33), (64, 34)], [(-2, 0, 3.5), (40, 8, 3), (45, -4, 6), (49, 10, 2.5), (55, -3, 6.5), (59, 4, 3)]),
               ([(34, 40), (40, 38), (46, 36), (49, 36), (53, 39), (58, 38), (61, 38), (64, 40)], [(30, 0, 5), (44, -6, 6.5), (49, 8, 2.5), (57, -6, 6.5), (61, 8, 3)]),
               ([(43, 47), (47, 44), (51, 44), (55, 46), (60, 45), (64, 46)], [(40, 0, 6), (50, 7, 2.5), (57, -5, 6), (61, 6, 3)]),
               ([(-1, 38), (4, 36), (9, 37), (14, 39), (19, 38), (24, 40), (30, 43)], [(-2, 0, 6), (5, 8, 3), (16, -5, 6), (21, 9, 2.5)]),
               ([(-1, 45), (4, 43), (9, 43), (15, 46), (22, 44), (27, 45), (40, 48), (64, 48)], [(-2, 0, 6), (6, 8, 2.5), (18, -5, 5.5), (24, 8, 2.5), (46, 5, 5.5), (56, 8, 3)]),
               ([(12, 63), (24, 60), (34, 57), (44, 54), (50, 51), (55, 51), (64, 54)], [(10, 0, 3), (30, 6, 5), (40, 8, 2), (48, -4, 3.5), (54, 9, 2.0)])],
        cracks=[([(57, 39), (54, 43)], 1.5), ([(12, 39), (9, 43)], 1.5), ([(50, 52), (47, 57)], 1.5), ([(22, 45), (20, 48)], 1.5)],
        heath=[(5, 41.4, 5, 2.0, 'g', 6), (13, 42.6, 4, 2.0, 'w', 5), (25, 42, 4, 1.8, 'g', 5), (54, 36, 4, 1.6, 'g', 6), (61, 42, 4, 2.4, 'w', 5), (52, 47, 4, 2.0, 'g', 6), (43, 60, 5, 2.4, 'w', 5), (57, 63, 8, 1.6, 'g', 4.5), (32, 62.6, 8, 2.4, 'g', 5), (60, 49, 3, 1.4, 'w', 5)],
        shade=[([(38, 31), (60, 35), (64, 37), (48, 36), (36, 33)], 2.0)],
        ground=(6.0, 3.27),
        path=[(-12, 60), (-2, 59), (10, 57.4), (22, 54.6), (34, 50.6), (42, 46.4), (43.5, 42.4), (38, 39), (29, 37), (20, 35), (15.5, 32.6), (18, 30), (24, 28.4), (29, 27.6)],
        houses=[dict(x=11, base=27.6, s=3.4, wide=3.4, long=4.6, wall=2.6, roof=1.9, turn=28, behind=1, marks=[('nl_red', 4.0, 15, 23, 2, 5), ('nl_red', 4.0, 8, 22, 4, 5), ('nl_roof', 1.0, 9, 23, 2, 3)]),
                dict(x=32, base=32.4, s=3.2, wide=3, long=3.6, wall=2.4, roof=1.5, turn=-32, marks=[('nl_red', 5.4, 32, 29, 2, 5), ('nl_roof', 1.0, 28, 28, 2, 2)]),
                dict(x=47, base=33, s=2.6, wide=2.2, long=2.8, wall=1.8, roof=1.3, turn=56, marks=[])],
        touch=[],
        trot={0: (23, 57, 'big', 'a', True), 1: (27, 55, 'big', 'b', True), 2: (31, 54, 'big', 'c', True), 3: (31, 54, 'big', 'paw', True), 4: (31, 54, 'big', 'look', True), 5: (31, 54, 'big', 'look', True), 6: (31, 54, 'big', 'look', True), 7: (31, 54, 'big', 'look', True), 8: (31, 54, 'big', 'sniff', True), 9: (31, 54, 'big', 'sniff', True), 10: (31, 54, 'big', 'look', True), 11: (31, 54, 'big', 'paw', True), 12: (35, 52, 'big', 'a', True), 13: (39, 51, 'big', 'b', True), 14: (43, 48, 'big', 'c', True), 15: (43, 45, 'mid', 'b', False), 16: (40, 43, 'mid', 'a', False), 17: (36, 41, 'mid', 'b', False), 18: (31, 40, 'mid', 'a', False), 19: (27, 39, 'mid', 'b', False), 20: (22, 38, 'mid', 'a', False), 21: (18, 37, 'mid', 'b', False), 22: (16, 34, 'small', 'a', True), 23: (20, 32, 'small', 'b', True), 24: (24, 31, 'small', 'a', True), 25: (-5, 61, 'big', 'b', True), 26: (-1, 61, 'big', 'c', True), 27: (3, 61, 'big', 'd', True), 28: (7, 60, 'big', 'a', True), 29: (11, 60, 'big', 'b', True), 30: (16, 59, 'big', 'c', True), 31: (20, 58, 'big', 'd', True)},
        drop=(49, 14, 21),
        sedge=[(50, 62, [(0, 5, 1.2, 4), (2, 8, 2, 5), (5, 6, 1.6, 4), (7, 10, 2.6, 5.5), (9, 7, 2, 4.5), (12, 9, 2.4, 5)])]),
    False: dict(art=False,
        sky=[(0, 0.0), (12, 1.0), (24, 2.75), (30, 5.0), (35, 7.0)], glow=(0, 35, 24, 1.2, 0.45),
        bergs=[dict(outline=[(47.0, 36), (47.8, 34), (50.0, 33), (51.4, 30), (53.0, 28), (54.4, 25), (56.0, 22.6), (57.4, 22.4), (59.0, 26), (59.8, 29), (64, 32), (65, 36)],
                    planes=[(9.5, [(45.4, 37), (47.4, 32), (51.4, 28), (54.4, 22), (57.4, 21.4), (56.8, 27), (54.4, 32), (52.8, 37)]), (8, [(46.4, 37), (47.4, 33), (51.4, 32), (52.8, 34), (51.4, 37)]), (6.5, [(52.8, 37), (54.4, 32), (56.8, 27), (57.4, 21), (59.4, 25), (58.4, 30), (57.0, 37)]),
                            (3.5, [(57.0, 37), (58.4, 30), (58.8, 23), (60.4, 28), (61.0, 31), (59.8, 37)]), (9, [(59.8, 28), (63.4, 28), (63.4, 32), (61.0, 33)]), (4, [(59.8, 37), (61.0, 32), (63.4, 32), (63.4, 37)])]),
               dict(outline=[(40, 36), (40.4, 33.6), (42, 31), (44, 31.8), (46, 34), (46.6, 36)], planes=[(8.5, [(39, 37), (39, 30), (42.6, 29), (43, 37)]), (4, [(42.6, 29), (48, 33), (48, 37), (43, 37)])])],
        bands=[(36, 3.5), (37, 2.5), (39, 1.5), (41, 0.5)],
        gleams=[(51, 37, 4, 'nl_battle_ice', 6), (58, 37, 5, 'nl_battle_ice', 3.5), (54, 39, 3, 'nl_battle_ice', 3), (42, 37, 3, 'nl_battle_ice', 4)],
        far=[([(57, 40), (59, 39), (64, 38)], [(50, 0, 3), (61, 0, 1.5)], [(57, 40), (64, 41)])],
        slabs=[([(-1, 39), (20, 39), (36, 39), (42, 40), (46, 41), (52, 42), (57, 43), (64, 44)], [(-2, 0, 3.5), (40, 8, 3), (45, -4, 6), (49, 10, 2.5), (55, -3, 6.5), (59, 4, 3)]),
               ([(42, 50), (46, 46), (50, 46), (54, 49), (58, 47), (61, 47), (64, 49)], [(30, 0, 5), (44, -6, 6.5), (50, 8, 2.5), (57, -6, 6.5), (61, 8, 3)]),
               ([(43, 54), (48, 52), (52, 52), (56, 54), (60, 53), (64, 54)], [(40, 0, 6), (51, 7, 2.5), (57, -5, 6), (61, 6, 3)]),
               ([(-1, 47), (4, 45), (9, 46), (14, 48), (19, 47), (24, 49), (30, 52)], [(-2, 0, 6), (5, 8, 3), (16, -5, 6), (21, 9, 2.5)]),
               ([(-1, 51), (4, 50), (9, 50), (15, 52), (22, 50), (27, 51), (40, 55), (64, 55)], [(-2, 0, 6), (6, 8, 2.5), (18, -5, 5.5), (24, 8, 2.5), (46, 5, 5.5), (56, 8, 3)]),
               ([(26, 64), (34, 62), (44, 59), (50, 57), (55, 57), (64, 59)], [(10, 0, 3), (30, 6, 5), (40, 8, 2), (48, -4, 3.5), (54, 9, 2.0)])],
        cracks=[([(57, 48), (54, 52)], 1.5), ([(50, 58), (47, 62)], 1.5)],
        heath=[(4, 48.6, 5, 1.8, 'g', 6), (12, 49.6, 4, 1.8, 'w', 5), (54, 45, 4, 1.6, 'g', 6), (61, 50, 4, 2.0, 'w', 5), (53, 55, 4, 1.8, 'g', 6), (45, 62.4, 4, 1.8, 'w', 5), (57, 64, 7, 1.4, 'g', 4.5)],
        shade=[([(38, 41), (60, 44), (64, 46), (48, 45), (36, 43)], 2.0)],
        ground=(20.0, 2.55),
        path=[(-12, 62), (-2, 61), (10, 59.8), (22, 57.6), (34, 54.8), (42, 51.8), (44, 48.8), (38.6, 46.4), (30, 45), (21, 43.8), (17, 42.2), (19.6, 40.5), (25, 39.4), (30, 38.8)],
        houses=[dict(x=8, base=40, s=2.75, wide=3.4, long=4.8, wall=2.6, roof=1.7, turn=28, behind=1, marks=[('nl_red', 4.0, 12, 37, 2, 4), ('nl_roof', 1.0, 7, 36, 2, 2)]),
                dict(x=31, base=40.6, s=2.9, wide=3, long=3.6, wall=2.3, roof=1.5, turn=-32, marks=[('nl_red', 5.4, 31, 37, 2, 5), ('nl_roof', 1.0, 27, 37, 2, 2)]),
                dict(x=47, base=42.9, s=2.4, wide=2.2, long=2.8, wall=1.7, roof=1.3, turn=56, marks=[])],
        touch=[],
        trot={0: (23, 60, 'big', 'a', True), 1: (27, 59, 'big', 'b', True), 2: (31, 58, 'big', 'c', True), 3: (31, 58, 'big', 'paw', True), 4: (31, 58, 'big', 'look', True), 5: (31, 58, 'big', 'look', True), 6: (31, 58, 'big', 'look', True), 7: (31, 58, 'big', 'look', True), 8: (31, 58, 'big', 'sniff', True), 9: (31, 58, 'big', 'sniff', True), 10: (31, 58, 'big', 'look', True), 11: (31, 58, 'big', 'paw', True), 12: (35, 57, 'big', 'a', True), 13: (39, 56, 'big', 'b', True), 14: (43, 54, 'big', 'c', True), 15: (44, 51, 'mid', 'b', False), 16: (40, 50, 'mid', 'a', False), 17: (36, 49, 'mid', 'b', False), 18: (32, 48, 'mid', 'a', False), 19: (28, 47, 'mid', 'b', False), 20: (23, 47, 'mid', 'a', False), 21: (19, 46, 'mid', 'b', False), 22: (18, 44, 'small', 'a', True), 23: (22, 42, 'small', 'b', True), 24: (26, 42, 'small', 'a', True), 25: (-5, 63, 'big', 'b', True), 26: (-2, 63, 'big', 'c', True), 27: (3, 63, 'big', 'd', True), 28: (7, 63, 'big', 'a', True), 29: (11, 62, 'big', 'b', True), 30: (15, 61, 'big', 'c', True), 31: (19, 61, 'big', 'd', True)},
        drop=(53, 29, 36),
        sedge=[(51, 63, [(0, 4, 1, 4), (2, 7, 2, 5), (5, 5, 1.4, 4), (7, 8, 2.4, 5.5), (9, 6, 1.8, 4.5), (12, 7, 2, 5)])]),
}


_STILL = {}


def still(art):
    """What never moves: (sky, bergs and sea, the island with its walk, the buildings, the walk's mask)."""
    if art in _STILL:
        return _STILL[art]
    P, A, B = PLAN[art], Tones(), Tones()
    sky(A, P['sky'], P['glow'])
    for b in P['bergs']:
        berg(A, b)
    s = np.full((N, N), P['bands'][0][1])
    for row, step in P['bands'][1:]:
        s = np.where(YY >= row + (vn(XX / 7.0, YY, 1.0, 2) > 0.55), step, s)
    A.put(YY >= P['bands'][0][0], 'nl_sea', s)
    for x, y, n, name, step in P['gleams']:
        for q in range(x, x + n):
            A.dot(q, y, name, step)
    for z in P['far']:
        slab(A, *z)
    for z in P['slabs']:
        slab(B, *z)
    for pts, step in P['cracks']:
        for x, y in trace(pts, False):
            if 0 <= x < N and 0 <= y < N and B.step[y, x] >= 0:
                B.step[y, x] = step
    heath(B, P['heath'])
    for pts, dark in P['shade']:
        on = poly(pts) & (B.step >= 0)
        B.step = np.where(on, np.maximum(0.5, B.step - dark), B.step)
    G = Ground(*P['ground'])
    for h in P['houses']:
        if h.get('behind'):
            house(B, h)
    walk(B, G, P['path'])
    for pts, dark in P['shade']:
        on = poly(pts) & (B.name == B.index('nl_battle_plank'))
        B.step = np.where(on, np.maximum(2, B.step - dark), B.step)
    C = Tones()
    for h in P['houses']:
        if not h.get('behind'):
            house(C, h)
    for x, y, n, name, step in P['touch']:
        for q in range(x, x + n):
            C.dot(q, y, name, step)
    _STILL[art] = A, B, C
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    A, B, C = still(art)
    T = Tones()
    over(T, A)
    ice(T, P, p)
    over(T, B)
    behind = P['trot'].get(p, (0, 0, ''))[2] == 'small'          # only the small fox, on the last bend, goes behind the second building
    if behind:
        fox(T, P, p)
    over(T, C)
    if not behind:
        fox(T, P, p)
    grass(T, P, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harbour')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('nl_battle_sky', i / 10))) for t in TEXT for i in range(0, 101)) >= 4.6
    skies = {'morning': [(y, pk.shade('nl_battle_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
