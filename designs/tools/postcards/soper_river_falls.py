"""soper-river-falls: a broad waterfall in a green, treeless valley on southern Baffin Island, for the Nunavut series on a 64x64 LED panel.

The picture. The Soper River comes round from behind a green hill and pours over a ledge of pale and dark rock in three unlike falls: one clear leap on the left, a wide one broken half-way by a shelf in the middle, a narrow lower one on
the right. Each lip lies level on its own row. The water is clear green where it bends over, cream in the low sun from the left and blue in its folds; foam heaps at the foot and a deep blue-green pool runs out toward us. Behind lies a wide
valley of rounded hills with bare rock, some gold and the last old snow. There are no trees: the dwarf willow on the banks is knee high. On the gravel bar lies a red raft, tied to a stone, with two paddles side by side. One friend sits on its
tube with a mug, one stands behind it and points at the fall, one is at the water's edge. A cushion of purple saxifrage flowers on the ledge at our feet.

Scale. The eye is about 6 m above the pool. The fall is 5 m high: 3.2 px a metre in the art version, 2.4 on the face. The people are 9 to 10 px for 1.7 m, 5.5 px a metre, and the raft is 27 px, nearly 5 m.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The friend behind the raft lowers her arm; the one at the edge skims a stone that touches three times, and its three rings spread and fade; the one on the raft
drinks; the thrower bends for another stone; the arm goes up again. All the while the water falls in slow strands, foam turns round the pool and wears away, spray lifts and drifts, and a breath of wind stirs the willow.

The face. The hills are low and the clock has plain sky; nothing at x 10-54 above row 28 changes.
"""
import math
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'soper-river-falls'
FRAMES, SPEED = 48, 200
META = {"title": "Soper River", "category": "nature",
        "description": "The Soper River pours over a broad ledge in a green valley in Nunavut, where three friends have pulled up their raft among dwarf willow and purple saxifrage. #nunavut #waterfall #pixelart"}
# the series' dark pair, for pale skies
TEXT = ('#0A2856', '#5E1A20')

# The series' ramps (narwhal_sound.py), and this picture's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # low-sun day: clear cool blue (0-2), pale blue (3-4), pearl (5-6), apricot cream (7-8), pale gold over the horizon (9-10)
    'nu_day': pk.make_ramp(['#4E8CD2', '#7EB2E6', '#B4D6F0', '#EBE6E4', '#FFE0B4', '#FFF0C6']),
    # ice cap and old snow: blue shade (0-2), pale blue (3-5), lilac pearl (6), cream (7-8), white (9-10)
    'nu_cap': pk.make_ramp(['#4C7CC4', '#80ACE0', '#B4D0F0', '#E2DFEA', '#FFEFD8', '#FFFFF6']),
    # dark headland rock and granite: ink blue (0-1), slate violet (2-3), plum grey (4-5), rose brown (6-7), amber edge (8-10)
    'nu_granite': pk.make_ramp(['#141B42', '#30345E', '#585478', '#8E7680', '#CCA084', '#FFDCA6']),
    # gravel beach and pitch: violet grey (0-2), mauve (3-4), stone (5-6), sand (7-8), cream (9-10)
    'nu_gravel': pk.make_ramp(['#33365F', '#5E5A7E', '#8E8292', '#BCA69C', '#E6CDA8', '#FFF0CE']),
    # green tundra, moss, sedge: blue teal (0-1), moss (2-4), sage green (5-6), gold green (7-8), pale (9-10)
    'nu_tundra': pk.make_ramp(['#123E56', '#2A6450', '#5A8C48', '#9AB250', '#DCD27A', '#FFF4BE']),
    # tundra in gold, dwarf willow in autumn: umber violet (0-1), copper (2-3), gold (4-6), yellow (7-8), pale (9-10)
    'nu_gold': pk.make_ramp(['#4C2A50', '#96583E', '#D8963A', '#F8C44C', '#FFE48A', '#FFF8D0']),
    # purple saxifrage: ink violet (0-1), purple (2-3), magenta violet (4-5), orchid (6-7), pink (8-10)
    'nu_saxifrage': pk.make_ramp(['#2C1456', '#641E86', '#A634AC', '#DC68C4', '#F8AEDC', '#FFE8F2']),
    # red house paint: plum (0-1), deep red (2-3), red (4-5), warm red (6-7), coral edge (8-10)
    'nu_house_red': pk.make_ramp(['#3A1242', '#7E1C40', '#C42E38', '#EC5840', '#FF9A70', '#FFE0BC']),
    # yellow house paint: plum brown (0-1), ochre (2-3), mustard (4-5), yellow (6-7), butter (8-10)
    'nu_house_yellow': pk.make_ramp(['#54304E', '#A0623E', '#DC9C34', '#FBCB48', '#FFE78C', '#FFFAD8']),
    # white trim, doors, hulls: blue shade (0-1), lilac blue (2-3), pearl (4-5), cream (6-8), white (9-10)
    'nu_white': pk.make_ramp(['#4E6CB0', '#8CA2D4', '#C6CEE6', '#F2E6DC', '#FFF4DA', '#FFFFF8']),
    # roofs, steel, legs, tyres: ink (0-2), blue slate (3-4), slate (5-6), sheen (7-8), pale (9-10)
    'nu_steel': pk.make_ramp(['#0A1030', '#1E2A54', '#3E4E7C', '#7486AC', '#B4C0D4', '#F4ECDC']),
    # weathered wood, racks, planks, crates: plum (0-1), brown violet (2-3), driftwood (4-5), honey grey (6-7), cream (8-10)
    'nu_wood': pk.make_ramp(['#2A1C48', '#5C4058', '#927062', '#C8A07A', '#F0D0A0', '#FFF2D4']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'nu_skin': pk.make_ramp(['#3A1A32', '#703C38', '#A86A46', '#D89A68', '#F6C69A', '#FFEAD4']),
    # hair: black (0-1), dark brown (2-3), brown (4-5), grey silver (7-10)
    'nu_hair': pk.make_ramp(['#0C0A22', '#241A34', '#4A3040', '#76584E', '#AEA2A4', '#E8E2DE']),
    # jackets, life jackets, forklifts in orange: wine (0-1), red orange (2-3), orange (4-6), apricot (7-8), pale (9-10)
    'nu_orange': pk.make_ramp(['#4A1840', '#A4343A', '#EE622E', '#FF9844', '#FFC888', '#FFF0D6']),
    # jackets in teal: navy (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'nu_teal': pk.make_ramp(['#10305C', '#146E84', '#28A2A0', '#66D0C0', '#B6EEDA', '#F6FEEE']),
    # jackets in plum and lilac: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'nu_plum': pk.make_ramp(['#24165A', '#522E86', '#8854B4', '#BA90D6', '#E4C8EC', '#FFF4F8']),
    # jeans, blue cloth: navy (0-1), denim (2-3), blue (4-5), light denim (6-7), pale (8-10)
    'nu_denim': pk.make_ramp(['#111E54', '#244684', '#4272B2', '#7AA4D6', '#B8D4EE', '#F6F6F0']),
})
FINE = ('nu_day',)          # ramps laid in quarter steps; the others in half steps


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

pk.register_ramps({
    # clear blue-green river and its deep pool: deep teal (0-1), jade (2-4), clear green (5-6), pale jade (7-8), shine (9-10)
    'nu_soper_pool': pk.make_ramp(['#0C365E', '#15647C', '#2C97A0', '#74C6BE', '#CBEBDC', '#FFF8E4']),
    # falling water: clear blue shade (0-2), pale blue (3-5), pearl (6-7), cream in the sun (8-10)
    'nu_soper_fall': pk.make_ramp(['#2E7CA4', '#63A6C8', '#9CCBE0', '#CFE3EA', '#F8F0DE', '#FFFEF2']),
    # the far side of the valley, hazed: slate blue (0-1), blue green (2-4), sage (5-6), straw (7-8), cream (9-10)
    'nu_soper_far': pk.make_ramp(['#3F5C8C', '#5A7E9A', '#82A294', '#B4BE92', '#E6D7A2', '#FFF0CE']),
    # dwarf willow, narrow grey-green leaves: ink green (0-1), grey green (2-4), silver green (5-7), pale (8-10)
    'nu_soper_willow': pk.make_ramp(['#123A4C', '#2F5F58', '#5F8A68', '#98B184', '#D0D6A8', '#FBF6D4']),
})

TURN = 2 * math.pi


# ---- the valley

def hill(T, crest, foot, folds, ramp='nu_tundra', mid=4.4, relief=1.5, seed=3):
    """A wide rounded hill. crest: (column, row) points of its smooth top; foot: its last row; folds: shallow gullies, each (column at the crest, at the foot): the ground climbs out of each into the low sun on the left
    and turns away again before the next, the relief fading downhill. Returns its mask and how far down it each pixel lies."""
    top = np.floor(curve(crest, XX) + 0.5)
    on = (YY >= top) & (YY <= foot) & (XX >= crest[0][0]) & (XX <= crest[-1][0])
    t = np.clip((YY - top) / np.maximum(foot - top, 1), 0, 1)
    s = np.full((N, N), mid)
    wob = 1.6 * (vn(XX * 0, YY, 3.0, seed) - 0.5)
    for (a, b), (c, d) in zip(folds, folds[1:]):
        x0, x1 = a + (b - a) * t + wob, c + (d - c) * t + wob
        u = (XX - x0) / np.maximum(x1 - x0, 1)
        s = np.where((u >= 0) & (u < 1), mid + relief * (1 - 0.35 * t) * np.interp(u, (0, 0.12, 0.5, 0.82, 1), (0.2, 1, 0.45, -0.8, -1.2)), s)
    s = s + 0.8 * (YY == top) - 0.5 * t
    T.put(on, ramp, whole(s, 2))
    return on, t


def patches(T, on, ramp, step, much, scale=(5.0, 1.8), seed=5, relief=0.5, dip=0.0):
    """Wide low patches of another plant or of bare rock on a hill, keeping some of the hill's own light; dip: rows they fall a column, along the slope."""
    n = vn(XX / scale[0], (YY - dip * XX) / scale[1], 1.0, seed)
    at = on & (n > 1 - much)
    own = np.where(at, T.step, 0)
    T.put(at, ramp, whole(np.where(at, step + relief * (own - own[at].mean() if at.any() else 0), 0), 2))


def rocks(T, faces):
    """Hand-laid flat faces of rock: (corners, step) or (corners, step, ramp)."""
    for f in faces:
        T.put(poly(f[0]), f[2] if len(f) > 2 else 'nu_granite', f[1])


# ---- the fall. Everything is laid in the art version's rows; `at` carries them to the face.

def sheet(T, left, right, lip, foot, p, seed, light=0.0, first=True, at=lambda r: r, dim=0.0):
    """One sheet of falling water between two ragged edges ((row, column) points), its lip level on the row `lip`, its last row `foot`: clear green where it bends over, cream on the side toward the sun, blue in the folds
    and lower down. Broad strands, each with its own tone, carry soft lighter and darker stretches 16 rows long, sliding 2 rows a pose."""
    lip, foot = at(lip), at(foot)
    rows = [at(r) for r, _ in left], [at(r) for r, _ in right]
    a = np.floor(np.interp(YY, rows[0], [c for _, c in left]) + 0.5)
    b = np.floor(np.interp(YY, rows[1], [c for _, c in right]) + 0.5)
    on = (YY >= lip) & (YY <= foot) & (XX >= a) & (XX <= b)
    t = np.clip((YY - lip) / max(foot - lip, 1), 0, 1)
    u = (XX - a) / np.maximum(b - a, 1)
    col = np.floor(XX + 0.5 * np.sin(YY / 3.1 + seed))                       # strands waver by a pixel on their way down
    strand = vn(col, 0 * col, 1.7, seed)                                      # 0..1, broad and thin ones
    s = 3.7 + 6.4 * (strand - 0.5) + 1.8 * np.clip(1 - 3.2 * u, 0, 1) - 2.0 * t + light - dim
    s = s + 0.9 * np.cos(TURN * ((YY - 2 * p) / 16 + vn(col, 0 * col, 2.6, seed + 9) * 1.6))
    s = np.where(YY - lip < 1, 5.6 + 1.8 * (strand > 0.45), s)
    T.put(on, 'nu_soper_fall', np.clip(whole(s, 2), 1.5, 9.5))
    if first:
        T.put(on & (YY - lip < 1), 'nu_soper_pool', 7.0 + 1.0 * (strand > 0.5))
    return on


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    at = P['at']
    sky(T, P['sky'], P['glow'])
    land(T, P)
    rock_bed(T, at)
    banks(T, P)
    for f in FALL:
        sheet(T, p=p, at=at, dim=P['dim'], **f)
    rocks(T, [([(x, at(y)) for x, y in f[0]],) + tuple(f[1:]) for f in STONES])
    pool(T, P, p)
    near(T, P)
    uncross(T)
    blow = (0, 0, 1, 1, 1, 0, 0, 0)
    for i, w in enumerate(P['willows']):
        willow(T, *w[:3], push=blow[(p // 2 - 2 * i) % 16] if (p // 2 - 2 * i) % 16 < 8 else 0, flip=w[3])
    life(T, P, p)
    return T


def froth(T, P, p):
    """White water heaped along the foot of the fall in mounds of unlike size, blue in their shade and ragged below; they breathe slowly and stay in place."""
    f = P['at'](FOOT)
    x = np.arange(N, dtype=float)
    heap = P['heap'] * np.max([h * np.clip(1 - ((x - c - 0.5 * math.sin(TURN * (p / BEATS + c / 17))) / w) ** 2, 0, 1) for c, w, h in MOUNDS], axis=0)
    for c in range(5, 57):
        h = heap[c] + 0.6 * float(vn(np.array(c * 1.0), np.array(0.0), 1.5, 21))
        d = 0.4 + 0.55 * heap[c] + 1.2 * float(vn(np.array(c * 1.0), np.array(0.0), 3.0, 22)) + 0.4 * math.sin(TURN * (p / BEATS + c / 23))
        for y in range(math.floor(f - h + 0.5), math.floor(f + d + 0.5) + 1):
            under = (y - f + h) / (h + d + 1)                          # 0 on top of the mound, 1 at its lower edge
            T.dot(c, y, 'nu_soper_fall', 6.6 - 3.8 * under - 1.4 * (float(vn(np.array(c * 1.0), np.array(y * 1.5), 2.2, 23)) > 0.6))


def pool(T, P, p):
    """The deep pool under the fall, pale and stirred near the foam, deep blue-green toward us; foam rafts go round it once and wear away."""
    top = P['at'](FOOT)
    far, near = P['deep']
    s = np.interp(YY, [top, top + 3, top + 8, 63], [6.2, 4.8, far, near])
    s = s + 0.5 * (vn(XX / 6.0, YY * 1.2, 1.0, 31) > 0.66) - 0.5 * (vn(XX / 6.0, YY * 1.2, 1.0, 33) > 0.7)
    bare = np.isin(T.name, [T.index('nu_day')])
    T.put((YY > top) & ((XX > 4) | (YY > top + 4) | bare), 'nu_soper_pool', whole(s, 2))
    froth(T, P, p)
    path = P['round']
    k = len(path) - 1
    for lane in range(2):
        for i in range(k):
            f = i + p / BEATS
            j = int(f)
            x = path[j][0] + (path[j + 1][0] - path[j][0]) * (f - j)
            y = path[j][1] + (path[j + 1][1] - path[j][1]) * (f - j)
            size = math.sin(math.pi * min(1, (f + 0.4) / (k + 0.4))) * (5.2 - 1.8 * lane)
            y, x = y + 2 * lane, x - 3.5 * lane * math.cos(math.pi * f)
            n = int(round(size))
            x, y = int(math.floor(x + 0.5)), int(math.floor(y + 0.5))
            for c in range(-(n // 2), n - n // 2):
                if 0 <= x + c < N and 0 <= y < N and T.names[T.name[y, x + c]] == 'nu_soper_pool':
                    T.dot(x + c, y, 'nu_soper_pool', 7.6 - 0.9 * (abs(c) > n / 4) - 0.8 * lane)


# ---- near us

RAFT = [
    '.HR........................',
    'HRRr.......................',
    'RRRRr......................',
    '.RrrRRRRRRRRRRRRRRRRRRRr...',
    '.HRrKKKKRrKKKKKKRrKKKKrRr..',
    '.HRRkkkHRrkkkkkHRrkkkkkrRr.',
    '..RRHHHHHHHHHHHHHHHHHHHRRr.',
    '..rRRRRRRRRRRRRRRRRRRRRRRr.',
    '...rrrrrrrrrrrrrrrrrrrrrd..',
    '....ddddddddddddddddddd....',
]
RAFT_INK = dict(H=('nu_house_red', 8.0), R=('nu_house_red', 6.0), r=('nu_house_red', 4.2), d=('nu_house_red', 1.4), k=('nu_steel', 3.0), K=('nu_steel', 5.4))

# three people, all facing the water on the left. h hair or hat, g hat's shade, s lit skin, z shaded skin, c sleeve, v life jacket, w its shade, t trousers, q their shade, u boots
# An arm is three pixels from the shoulder in every pose, two of sleeve and the hand, 3.4 to 3.8 px along its bones; the elbow is on the side away from the water. The first columns are room for an arm held out.
STAND = ['....hh..', '...shh..', '...szh..', '....vvw.', '...cvvwc', '...cvvwc', '..s..tqs', '.....tq.', '.....t.q', '.....u.u']
POINT = ['.....hh.', '.s..shh.', '..c.szh.', '...cvvw.', '....vvwc', '....vvwc', '.....tqs', '.....tq.', '.....t.q', '.....u.u']
HALF = ['.....hh.', '....shh.', '....szh.', '.s..vvw.', '..ccvvwc', '....vvwc', '.....tqs', '.....tq.', '.....t.q', '.....u.u']
THROW = {
    'rest': ['.....hh..', '....shh..', '....szh..', '....vvw..', '...cvvwc.', '...cvvwc.', '...s.tqs.', '.....tq..', '.....t.q.', '.....u.u.'],
    'back': ['....hh....', '...shh....', '...szh..s.', '...vvwcc..', 'sccvvw....', '....vvw...', '.....tq...', '....t.q...', '....t..q..', '...u...u..'],
    'fling': ['......hh...', '.....shh...', '.....szh...', '.....vvwcc.', '..scccvvw.s', '......vvw..', '......tq...', '.....t.q...', '....t...q..', '....u...u..'],
    'bend': ['..........', '..........', '..........', '......vvw.', '....hhvvvq', '...shhvctq', '...sz..ctq', '......s.tq', '.......t.q', '.......u.u'],
}
SIT = ['..hh..', '..shh.', '..szh.', '..vvw.', 'mcvvwc', 'scvvwc', '.tttts', '.t..q.', '.t..q.', '.u.u..']
SIP = ['..hh..', '..shh.', '.mszh.', 's.vvw.', 'ccvvwc', '..vvwc', '.tttts', '.t..q.', '.t..q.', '.u.u..']


def wear(hat, skin, sleeve, jacket, legs):
    return dict(h=hat, s=('nu_skin', skin), z=('nu_skin', skin - 1.6), c=(sleeve[0], sleeve[1]), v=jacket, w=(jacket[0], jacket[1] - 2.2), t=legs, q=(legs[0], legs[1] - 1.4), u=('nu_steel', 2.0), m=('nu_white', 9.0))


LOOKS = {'point': wear(('nu_plum', 4.6), 5.6, ('nu_plum', 4.6), ('nu_house_yellow', 6.6), ('nu_denim', 3.4)),
         'throw': wear(('nu_hair', 0.8), 6.2, ('nu_teal', 6.0), ('nu_orange', 5.4), ('nu_steel', 3.8)),
         'sit': wear(('nu_hair', 1.8), 5.8, ('nu_denim', 6.4), ('nu_house_yellow', 6.6), ('nu_wood', 3.6))}


def shadow(T, x, y, long):
    """A long evening shadow on the gravel, away from the low sun: from the feet at (x, y) to the right, climbing a row in five columns."""
    for i in range(long):
        for r in (0, 1):
            px, py = x + i, y - i // 5 - r
            if 0 <= px < N and 0 <= py < N and T.names[T.name[py, px]] == 'nu_gravel' and (r == 0 or 2 < i < long - 2):
                T.dot(px, py, 'nu_gravel', T.step[py, px] - 1.6)


def life(T, P, p):
    """The people, the stone and its rings."""
    for i, (x, y) in enumerate(P['hops']):
        ring(T, x, y, p - 12 - 2 * i)
    if 11 <= p <= 16:                                                      # the stone: in the air on odd poses, touching the water on even ones
        a, b = P['hops'][(p - 12) // 2] if p > 11 else (P['thrower'][0] - 2, P['thrower'][1] - 5), P['hops'][(p - 11) // 2]
        x, y = (b if p % 2 == 0 else ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 1.5))
        T.dot(x, y, 'nu_soper_fall', 9.0)
    shadow(T, P['pointer'][0] + 3, P['pointer'][1] - 1, 12)
    x, y = P['pointer']                                                    # she stands behind the raft, her legs hidden by it
    up = p < 4 or p >= 28
    T.sprite(POINT if up else HALF if p in (4, 5, 26, 27) else STAND, x - 4, y, LOOKS['point'])
    shadow(T, P['raft'][0] + 22, P['raft'][1] + 1, 9)
    T.sprite(RAFT, *P['raft'], RAFT_INK)
    x, y = P['thrower']
    shadow(T, x + 3, y, 10)
    T.sprite(THROW['back' if p in (8, 9) else 'fling' if p in (10, 11, 12) else 'bend' if p in (22, 23) else 'rest'], x - 3, y, LOOKS['throw'])
    x, y = P['sitter']
    shadow(T, x + 4, y, 8)
    T.sprite(SIP if 17 <= p < 21 else SIT, x - 1, y, LOOKS['sit'])


def mist(im, P, p):
    """Spray lifting off the foot of the fall and drifting right: soft unlike puffs, each growing, climbing and thinning in its turn; seven steps of thickness, so nothing bands or blinks."""
    foot = P['at'](FOOT)
    thick = np.zeros((N, N))
    for i, (x, w, h, start) in enumerate(PUFFS):
        age = (p / BEATS + start) % 1.0
        x, y, w, h = x + 5 * age, foot - 1 - 7 * age, w * (0.7 + 0.5 * age), h * (0.6 + 0.7 * age)
        d = ((XX - x) / w) ** 2 + ((YY - y) / h) ** 2 + 0.5 * (vn(XX + i * 9, YY, 3.0, 51) - 0.5)
        thick = np.maximum(thick, 0.42 * math.sin(math.pi * age) * np.clip(1.25 - d, 0, 1))
    thick = np.where(YY < P['at'](FOOT) + 3, np.round(thick * 14) / 14, 0)[..., None]
    im[:] = im * (1 - thick) + colours('nu_soper_fall', np.clip(7.4 - 0.10 * (XX - 8), 5.6, 7.4)) * thick


SAX = {                                                                    # open flowers of five petals seen at a slant, cups from the side, a bud
    'a': ['.P.H.', 'PPcHH', '.p.p.'],
    'b': ['.HP.', 'HcPP', 'P.p.'],
    'c': ['H.P', 'HPp', '.p.'],
    'd': ['P.H.', 'PcHH', '.pp.'],
    'e': ['HP', '.p'],
}
SAX_INK = dict(H=('nu_saxifrage', 7.4), P=('nu_saxifrage', 5.8), p=('nu_saxifrage', 4.2), c=('nu_saxifrage', 10))


def cushion(T, x, y, w, h, flowers, seed=3):
    """A tight cushion of purple saxifrage: a low uneven dome of tiny dark leaves with its foot on the row y, and flowers (sprite, column, row of its foot) on it."""
    u = (XX - x) / w
    top = y - h * np.sqrt(np.clip(1 - u * u, 0, 1)) + 1.4 * (vn(XX, 0 * XX, 2.0, seed) - 0.5)
    on = (np.abs(u) < 1) & (YY >= np.floor(top + 0.5)) & (YY <= y)
    s = 3.4 - 1.6 * u - 1.2 * (YY - top) / h + 1.2 * (vn(XX, YY, 1.1, seed + 1) > 0.6)
    T.put(on, 'nu_tundra', whole(s, 1))
    for name, a, b in flowers:
        T.sprite(SAX[name], a, b, SAX_INK)


# dwarf willow by hand: a lit leaf tips, b and d leaves, k the dark heart, w the creeping stems; the upper rows have gaps between the narrow leaves
WILLOW = {
    'big': ['.....aa...b...', '.bb...ab..bb..', '..bbd..bdd.ba.', 'aa.ddbb.ddbb..', '.bbdkdbbdkdbbb', '..ddbbkddbbkdd', 'bbbkddbbkkddbb', '.kddbkkddbbkk.', '.kkwwkkkkwwkk.'],
    'small': ['..b.a..', 'a.bbab.', '.bdbbdb', 'bddkbdd', '.kwkkw.'],
}
STONE = ['...qqn..', '.qqpnml.', 'qppnmmlk', 'nnmmllkk']


def willow(T, x, y, kind='big', push=0, flip=False):
    """A low dwarf willow, knee high, its foot on the row y; push: the columns its upper leaves are blown over."""
    rows = WILLOW[kind]
    ink = dict(a=('nu_soper_willow', 8.2), b=('nu_soper_willow', 6.0), d=('nu_soper_willow', 4.0), k=('nu_soper_willow', 1.4), w=('nu_wood', 2.6))
    for j, row in enumerate(rows):
        T.sprite([row], x + (push if j < len(rows) // 2 else 0), y - len(rows) + 1 + j, ink, flip=flip)


def ring(T, x, y, age):
    """The ring a skimmed stone leaves: two unlike arcs of a flat ellipse, open at the sides, spreading and fading over eight poses."""
    if not 0 <= age < 8:
        return
    rx, ry, much = 1.4 + 0.75 * age, 0.5 + 0.32 * age, 1 - age / 8
    for c in range(-int(rx), int(rx) + 1):
        bow = math.sqrt(max(0.0, 1 - (c / (rx + 0.4)) ** 2)) * ry
        for r, lift in ((y + bow, 3.2), (y - bow, -1.2 if c > -rx * 0.6 else 2.2)):
            px, py = int(math.floor(x + c + 0.5)), int(math.floor(r + 0.5))
            if abs(c) < rx * (0.9 if lift > 0 else 0.7) and 0 <= px < N and 0 <= py < N and T.names[T.name[py, px]] == 'nu_soper_pool':
                T.dot(px, py, 'nu_soper_pool', T.step[py, px] + lift * much)


# ---- the picture

FOOT = 39                              # the row of the pool at the fall, in the art version
FALL = [
    dict(left=[(23, 7), (30, 6), (39, 5)], right=[(23, 20), (29, 20), (34, 21), (39, 22)], lip=23, foot=39, seed=4, light=0.5),
    dict(left=[(23, 25), (30, 25)], right=[(23, 41), (27, 41), (30, 43)], lip=23, foot=30, seed=12, light=0.2),
    dict(left=[(31, 24), (34, 23), (39, 23)], right=[(31, 44), (34, 47), (39, 47)], lip=31, foot=39, seed=17, light=0.0, first=False),
    dict(left=[(27, 48), (33, 48), (39, 47)], right=[(27, 55), (32, 54), (39, 56)], lip=27, foot=39, seed=25, light=-0.5),
]
# rock over the water, in the art version's rows: (corners, step)
STONES = [
    # the ledge that breaks the middle fall shows only at its left end, slanting down into the water
    ([(24, 30), (27, 30.8), (30, 33), (28, 34.6), (24, 35)], 2.8), ([(24, 30), (27, 30.8), (30, 33), (27, 32.4), (24, 31.6)], 6.4),
    # the tall rock between the left fall and the middle one
    ([(20, 21.4), (24.4, 21.4), (26, 24), (25, 30), (26, 34), (26, 39.6), (21, 39.6), (22, 33), (20.6, 28)], 2.6),
    ([(20, 21.4), (23, 21.4), (23.4, 27), (22.6, 33), (24, 39.6), (21, 39.6), (22, 33), (20.6, 28)], 5.4), ([(20, 21.4), (24.4, 21.4), (25, 22.6), (20, 22.6)], 7.6),
    # the rock on the right of it, broad at the top and gone under the spreading water half-way down
    ([(41, 21.4), (47, 20.6), (49, 24), (48.4, 30), (49, 33), (47, 35), (45, 33), (44.4, 30), (42.6, 28), (42, 25)], 2.8),
    ([(41, 21.4), (45, 21), (45.4, 25), (44.6, 29), (43, 28.4), (42, 25)], 5.8), ([(41, 21.4), (47, 20.6), (47.6, 22), (41, 22.6)], 7.6), ([(46, 30), (48.4, 29.6), (48.6, 31), (46, 31)], 6.0),
]


# puffs of spray: (column, half width, half height, when in the loop it starts)
PUFFS = ((6, 6, 4, 0.1), (16, 8, 5, 0.6), (24, 6, 4, 0.35), (36, 7, 4, 0.85), (42, 7, 5, 0.2), (49, 5, 3, 0.55))
# the mounds of foam at the foot: (column, half width, height)
MOUNDS = ((8, 5, 2.4), (15, 6, 4.2), (27, 5, 2.6), (34, 4, 1.6), (40, 6, 3.6), (51, 6, 2.8))


def streaks(T, ramp, step, lines):
    """Thin level-ish marks laid by hand: (first column, last column, row at the first, row at the last)."""
    for a, b, r0, r1 in lines:
        for x in range(a, b + 1):
            T.dot(x, math.floor(r0 + (r1 - r0) * (x - a) / max(b - a, 1) + 0.5), ramp, step)


def land(T, P):
    """The valley: hazed hills at its far end with the last of the old snow, a broad hill on the left with bare rock on its brow, a longer one on the right; patches of gold and grey rock lie along their slopes."""
    L = P['hills']
    hill(T, L['far'], L['foot'], ((2, -4), (24, 16), (41, 40), (58, 64), (72, 80)), 'nu_soper_far', 4.0, 1.5, 4)
    streaks(T, 'nu_cap', 8.4, L['snow'])
    for side, folds, dip, g, r in (('left', ((-14, -18), (5, 2), (19, 24), (34, 50), (60, 70)), 0.3, 8, 19), ('right', ((14, 4), (46, 34), (62, 56), (80, 80)), -0.28, 13, 27)):
        on, _ = hill(T, L[side], L['foot'] + 2, folds, mid=L['mid'], relief=1.5, seed=g)
        on &= YY > np.floor(curve(L[side], XX) + 0.5) + 1
        patches(T, on, 'nu_gold', 3.5, 0.25, (8.0, 2.0), g, 0.4, dip)
        patches(T, on, 'nu_granite', 5.2, 0.22, (6.0, 2.0), r, 0.5, dip)
    d = L['brow']
    under = YY >= np.floor(curve(L['left'], XX) + 0.5)
    for q, s in (([(2, 4), (14, 4), (15, 7), (13, 8.6), (8, 8), (4, 8.8)], 5.8), ([(2, 4), (6.4, 4), (7, 8), (4, 8.8)], 7.4), ([(10, 4), (11.4, 4), (12, 8.4), (10.6, 8.2)], 3.6), ([(14, 5), (15, 7), (13.6, 8.4), (13, 6.6)], 3.6)):
        T.put(under & poly([(x, y + d) for x, y in q]), 'nu_granite', s)
    streaks(T, 'nu_cap', 8.4, L['snow near'])


def rock_bed(T, at):
    f = lambda pts: [(x, at(y)) for x, y in pts]
    T.put((YY >= at(21)) & (YY <= at(40)), 'nu_granite', 2.6)
    # the river comes round from behind the left hill and widens to the lip
    T.put(poly(f([(34, 18.6), (46, 18.6), (52, 20.5), (58, 23.6), (4, 23.6), (12, 21.4), (24, 20.4), (36, 19.8)])) & (YY < at(23)), 'nu_soper_pool', whole(5.6 - 0.5 * (YY - at(18.6)), 2))
    for y, a, b in ((19, 38, 43), (20, 30, 34), (21, 17, 21), (21, 34, 41), (22, 10, 13), (22, 27, 31)):
        for x in range(a, b + 1):
            T.dot(x, at(y), 'nu_soper_pool', 8.4)
    rocks(T, [(f(q), s, *r) for q, s, *r in (
        ([(-1, 16.6), (4, 17), (9, 19.4), (12, 21), (8, 23), (8, 25), (-1, 25)], 5.4, 'nu_tundra'), ([(-1, 19), (5, 20), (8, 23), (8, 25), (-1, 25)], 3.6, 'nu_tundra'),
        ([(-1, 24), (4, 24.6), (7, 23.6), (7, 30), (5, 33), (-1, 32)], 4.0), ([(-1, 24), (3, 24.6), (3.4, 30), (-1, 31)], 5.2), ([(-1, 32), (5, 33), (6, 36), (4, 43), (-1, 43)], 2.8), ([(-1, 31.4), (4.6, 32.4), (5, 33.6), (-1, 33)], 6.4),
        ([(-1, 38), (2, 37.6), (4, 40), (3.6, 44), (-1, 44)], 4.6),
        ([(48, 19.6), (54, 17), (66, 15), (66, 27), (57, 28), (54, 26), (50, 23)], 5.6, 'nu_tundra'), ([(56, 20), (66, 18), (66, 27), (57, 28), (54, 26)], 4.2, 'nu_tundra'),
        ([(55, 26), (58, 27), (66, 25.4), (66, 43), (57, 43), (56, 37), (54.6, 31)], 4.0), ([(55, 26), (58, 27), (59, 33), (57, 36), (54.6, 31)], 6.6), ([(60, 27), (63, 26), (63, 34), (60.6, 35)], 5.8),
        ([(56, 37), (59.6, 35.6), (62, 38), (60, 43), (56, 43)], 6.2), ([(62, 36), (66, 35), (66, 43), (61, 43)], 5.0))])


def banks(T, P):
    """Gold and bare rock on the green shoulder to the right of the fall."""
    on = (T.name == T.index('nu_tundra')) & (XX > 47) & (YY > P['at'](18)) & (YY < P['at'](28))
    patches(T, on, 'nu_gold', 3.6, 0.24, (6.0, 1.8), 45, 0.4, -0.2)
    patches(T, on, 'nu_granite', 5.0, 0.22, (5.0, 1.8), 47, 0.4, -0.2)


def near(T, P):
    """The gravel bar the raft lies on and the ledge at our feet with its saxifrage."""
    bank = poly(P['bank'])
    T.put(bank, 'nu_gravel', whole(4.4 + 1.0 * (vn(XX, YY * 2.0, 2.6, 41) > 0.66) - 1.0 * (vn(XX, YY * 2.0, 2.6, 43) > 0.7), 1))
    wet = bank & ~np.roll(bank, 1, 1) | bank & ~np.roll(bank, 1, 0) & (YY > P['bank'][0][1])
    T.put(wet, 'nu_gravel', 3.0)
    d = P['ledge']
    q = lambda pts: [(x, 70 if y > 63 else y + d) for x, y in pts]
    T.put(poly(q([(-1, 50), (6, 49), (13, 51), (18, 55), (21, 60), (22, 65), (-1, 65)])), 'nu_granite', 5.0)
    rocks(T, ((q([(-1, 50), (6, 49), (13, 51), (15, 53), (6, 52), (-1, 53)]), 7.4), (q([(13, 51), (18, 55), (21, 60), (22, 65), (18, 65), (16, 58), (13, 54)]), 2.8), (q([(-1, 59), (3, 58), (4, 65), (-1, 65)]), 6.2)))
    for c in P['cushions']:
        cushion(T, *c)
    gear(T, *P['raft'], *P['paddles'])


def gear(T, x, y, px, py):
    """The stone the raft is tied to and its line, from the raft's first column and last row; the two paddles lying side by side on the gravel, from the first blade."""
    T.sprite(STONE, x - 8, y + 2, inks('nu_granite', -0.4))
    for a, r in ((0, -4), (-1, -3), (-2, -3), (-3, -2), (-4, -2)):
        T.dot(x + a, y + r, 'nu_teal', 5.4)
    for d in (0, 3):
        for i in range(10):
            r = py + d                                                     # each on one row: a shaft that steps is a staircase
            T.dot(px + i - d // 3, r, *(('nu_house_yellow', 7.2) if i < 3 else ('nu_wood', 6.0)))
            if i < 3:
                T.dot(px + i - d // 3, r + 1, 'nu_house_yellow', 5.0)


PLAN = {
    True: dict(
        heap=1.0, dim=0.0, at=lambda r: r, sky=[(0, 0.5), (5, 1.5), (9, 4.0), (14, 7.5)], glow=(-4, 12, 20, 1.2, 0.5),
        hills=dict(far=((10, 14), (22, 10), (33, 8.2), (43, 8.8), (54, 12), (66, 15)), left=((-1, 7), (6, 5), (13, 5), (20, 7), (28, 11.4), (36, 15.4), (46, 19), (52, 20)), right=((24, 21), (34, 18), (44, 13.6), (52, 10), (60, 8), (66, 7.6)),
                   foot=21, brow=0, mid=4.1, snow=((25, 29, 10, 10.6), (36, 41, 9.4, 10.4), (38, 40, 11.4, 11.6)), **{'snow near': ((52, 57, 12.4, 10.6), (58, 60, 11.6, 11))}),
        deep=(3.6, 2.2), round=((14, 43), (26, 43), (34, 44), (36, 46), (28, 47), (18, 49), (12, 47), (14, 45), (20, 46)),
        bank=[(66, 40), (58, 42), (48, 45), (39, 47.4), (30, 49.6), (23, 52.6), (20.6, 55.4), (24, 58.6), (33, 60), (37, 65), (66, 65)], ledge=0,
        cushions=((9, 63, 9, 9, (('a', 2, 60), ('b', 7, 57), ('d', 8, 62), ('e', 4, 63), ('e', 13, 59), ('e', 14, 63))),),
        raft=(36, 57), paddles=(37, 59), pointer=(43, 50), thrower=(24, 55), sitter=(47, 59), hops=((17, 51), (11, 48), (7, 46)), willows=((57, 45, 'small', False), (52, 63, 'big', False), (-1, 47, 'small', False))),
    False: dict(
        heap=0.6, dim=1.3, at=lambda r: 33 + (r - 23) * 0.75, sky=[(0, 0.25), (5, 1.0), (18, 1.25), (23, 2.5), (27, 5.0), (31, 8.0)], glow=(-4, 27, 18, 1.2, 0.5),
        hills=dict(far=((10, 31), (22, 27.4), (33, 26), (43, 26.4), (54, 28.6), (66, 31)), left=((-1, 21), (6, 19.6), (11, 19.8), (16, 23), (24, 26.8), (34, 29.6), (46, 31.5), (52, 32)), right=((24, 32.5), (34, 30.6), (44, 28), (52, 25), (60, 22.6), (66, 22)),
                   foot=32, brow=15.0, mid=3.7, snow=((25, 29, 27.6, 28), (36, 41, 27, 28)), **{'snow near': ((52, 57, 27.4, 25.6), )}),
        deep=(3.0, 2.0), round=((14, 49), (26, 49), (33, 50), (34, 51), (28, 52), (18, 53), (12, 52), (14, 50), (20, 51)),
        bank=[(66, 46), (58, 47.6), (48, 50), (39, 52), (30, 54), (24, 55.8), (21.6, 58.4), (25, 61.4), (33, 63), (36, 65), (66, 65)], ledge=5,
        cushions=((8, 63, 8, 6, (('a', 2, 62), ('d', 8, 61), ('e', 6, 58), ('e', 12, 63))),),
        raft=(36, 61), paddles=(54, 51), pointer=(43, 54), thrower=(25, 58), sitter=(48, 63), hops=((17, 56), (11, 54), (7, 52)), willows=((58, 49, 'small', False), (0, 52, 'small', True))),
}


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    S = scene(art, p)
    S.lay(im)
    clear = np.isin(S.name, [S.index(r) for r in ('nu_day', 'nu_gravel', 'nu_plum', 'nu_skin')])
    keep = im.copy()
    mist(im, PLAN[art], p)
    im[clear] = keep[clear]
    return im


# The 240 colours the picture was first fitted to, twelve digits each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([[int(c[i:i + 4], 16) for i in (0, 4, 8)] for c in re.findall('.{12}', '128058807480158064807C80188012802B801A80718085801B80228049801E802A8054801E805180538020807E808E8024801A803480248046808480268033805E8026808A80978028805680558029802E8057802A80648050802C809780A0802E803C806880338036805F8036806E804E803A803C8064803A806780A6803E804E807C803E80A280A880428078804C80448044806B80449348826E7D4D894F64746D4E8082804A804F0953FE77A25080508073805080AE80AF80538051A0768054809180D48056805A807D8056809C80BF805680C480B880588054807880591A5FB981805A808C8048805A809680D7805C80408058805C805C807C805DD5A0A8C2805F808A80688060806580868060809A80DA806280928053806280BA80B68062FA5F718078637F6B808A806380A680C8806480878098806580A580C58066805C807A8066807880A08066809F80DC806680D080C08068806880858868BEA6BCC543698070808F806A804C805A806A8096804A806AA0649383736AD3AAC0CA806C80A480DE806D801A8040806D806ACA87926D80AA80C8816DF1774094746E80908097806F807280908071A9ABA4C8607262AF60CE5E72807B8098807280A880E180738065807C80748074808D807480C680BE807580AF88CB9176806E80888077807B8098807834B2A8D023788075808F807880998096807880AD80E480789583289DA67A807B8091807A809F804C807A84B13BCB807B8C867CA17C7C806F8083807D81B399CE897E63B681D2117E80B280E6807F8BB280C98080806E807E808080B879D47281A880809614828078808D808280A2809480831AB674CE7C8379B979D4728480648060808553B883D1778580B680E7808620BB47D4E786807680868089EDB880CC808A0ABD11D69B8A80A8804E808A80B080DC808A80CF80C6808C1CBBE3D1D38C317E808D808C80BB80E8808D2A8B2A9E808D4DBEBFD6A98E80768080808E80828092808E80A98094808E80AC8059808E80C280DA808F89C059D7D291A08731958092807D8087809280B08064809280C080EA80932ABFC0D328935EC43CDB3C94806380BC809594C323D8649669C653DC53968085808F80974B8F809D8097809580A5809880B18084809980C480EB8099B5C6BDDB949A808C8096809A80B28050809ABDC87EDD2C9B80B08093809C80CB80E0809CA1C4C3D5099D469793A5339E3FC728D8EA9E80808081809E8094809E809E8FC9A2DDC39FB3CCB3E172A080C880EC80A080D880CD80A0D2879B8880A189CA9FDC78A240CDAFE0A7A2809B80A580A2A5A096AC89A3808E809080A43ED8FFCFFDA59FCA46D8D4A5C094C09780A624CF78E17DA6803480AC80A680CD80EE80A7F6CDF9DDA9A8806A804680A880B7809280A880D980D380A97AD173E27BA98090808F80A9809B809E80AA80BA805A80AB97D269E346AC80A280A680AD80D280EF80ADABCE80DA92ADCCD380E351ADDFD264E0B3AE8098809680AE80A980AD80AF34D11CDDA9B06BD4C5E41DB3AAD5FEE341B48076804E80B4809F809D80B480BE809280B480D680F080B5C3D427DE27B680E280D480B69BD79BE577B78077803C80B8A7D7CBE29AB96BD8E0E5CCBC64DA3DE5DDBC8096808380BD34D98DE23BBE809B808A80C034DB8BE54BC080C4809680C280DA80ED80C2DCDD7FE87BC4802E803880C539DE88E7E2C55EDD5EE472C88086803B80C880A0807A80C8CEDFE0E794C9804B803480CB70EB25DCE5CC79E0FDE694CC808E806080CCA1E239E9E8CF9FE388EA6AD080D680A880D16DE315E6B9D415E4D5E84DD7E3E605E79DD88096803A80D8809A806880D880EE80DE8EDA9EE6D0E745DC806880C480DF1EE86FE572E433EA48E41EE480A8803980E580F280E080E7B2EB80E30CEB80EC80E280EC8058804080EC80B4803E80EE7AED80E180F1809C80D680F865F096DE91FA808A803E80FC80D2805980FD80D9806A80FF09FA05E94DFF809A807080FF80E880F280FF80F380E080')])


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(frame_at(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'falls and friends')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('nu_day', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
