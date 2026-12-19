"""tahquamenon-falls: a wide waterfall the colour of tea in Michigan's northern forest, for the Michigan series on a 64x64 LED panel.

The picture. A clear day beside the Upper Falls, a little above the lip and downstream of it. The brown river comes out of the woods, blue where it still holds the sky, and bends over a long curved ledge that breaks at unlike heights.
Where the sheet is thin the sun shines through it, amber in a few long tongues; between them it breaks into cream threads with dark hollows behind, and it ends in spray along an uneven foot. Rafts of cream foam turn in a broken spiral on
the root-beer pool. Spruces, hemlocks and broadleaf trees close in all round. At the right two people and a child look on from a wooden lookout, and at the left a belted kingfisher sits on a snag.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The water slides down 2 px a pose in runs of 16 px, so the pattern comes back exactly. Each raft of foam drifts to the place, size and shape of the next one; the
first is born under the spray and the last wears away at the spiral's eye. The kingfisher looks down, dives beside the rafts, comes up with a small fish, flies back to its snag, swallows the fish and turns round again.

The face. The same place from further off: the woods stand up both side columns round plain sky for the clock, and the whole fall lies below row 33. Nothing above row 28 changes.

The light comes from the left. Pieces to copy: `cone` with `CONES` (hand-drawn conifers), `leafy`, `river`, `fall` with `GLASS` and `GAPS` (placed by share of the width, so one set serves face and art), `spray`, `rafts`, `lookout`,
`kingfisher` with `BIRD` and `SPLASH`."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tahquamenon-falls'
FRAMES, SPEED = 48, 200
META = {"title": "Tahquamenon Falls", "category": "nature",
        "description": "The wide brown Tahquamenon River pours over its curved sandstone lip in Michigan's deep forest, cream foam turns on the dark pool, and a kingfisher dives from its branch. "
                       "#michigan #waterfall #pixelart"}
TEXT = ('#06304C', '#66062C')         # the series' dark pair: a clock in deep lake blue and a date in dark cherry

# The series' ramps, as its opener sets them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # clear day sky, late afternoon: azure (0-2), soft azure (3-4), pale blue (5-6), pearl (7-8), honey cream (9-10)
    'mi_day': pk.make_ramp(['#3A94E2', '#64B2EE', '#94CEF4', '#C4E4F6', '#F2ECE2', '#FFF0C8']),
    # deep broadleaf forest: blue shade (0-1), forest green (2-4), leaf (5-7), sunlit (8-10)
    'mi_forest': pk.make_ramp(['#0A2A4A', '#0E5050', '#1E7C4C', '#52AA4C', '#A0D25C', '#EAF49C']),
    # spruce: ink blue (0-1), blue green (2-4), cool green (5-7), pale needles (8-10)
    'mi_spruce': pk.make_ramp(['#081C3C', '#0C3A50', '#146058', '#34886A', '#7AB88C', '#CCE8BE']),
    # cherry leaf, lily pads and lawns: teal shade (0-1), green (2-4), fresh leaf (5-7), lime light (8-10)
    'mi_leaf': pk.make_ramp(['#0C4452', '#127452', '#30A44E', '#78CE54', '#C2EA72', '#F6FCBE']),
    # cherry red, geraniums and cloth: wine (0-1), dark cherry (2-3), cherry (4-5), bright red (6), rose (7-8), pale (9-10)
    'mi_cherry': pk.make_ramp(['#440634', '#860C40', '#C8143E', '#F43C4C', '#FF8C8E', '#FFDCD4']),
    # weathered wood, docks and planks: ink violet (0-1), slate violet (2-3), silver mauve (4-5), silver rose (6-7), sunlit (8-10)
    'mi_wood': pk.make_ramp(['#2A2256', '#564A80', '#9270A0', '#CC9EA4', '#ECCCAE', '#FFF0D2']),
    # car paint and cloth, butter: plum (0-1), amber (2-4), yellow (5-7), butter (8-10)
    'mi_butter': pk.make_ramp(['#6A2A4C', '#BC6044', '#F29E3A', '#FFCC4C', '#FFE890', '#FFFBD8']),
    # car paint and cloth, aqua: navy teal (0-1), teal (2-3), aqua (4-6), pale aqua (7-8), shine (9-10)
    'mi_teal': pk.make_ramp(['#12305E', '#14688A', '#26A0AA', '#5ED0C6', '#AEEEDC', '#F2FEF2']),
    # brown fur, horses, moose, bark and hair: ink plum (0-1), dark brown (2-3), chestnut (4-5), russet (6), tan (7-8), pale (9-10)
    'mi_fur': pk.make_ramp(['#22102E', '#542430', '#8C4230', '#C26C3E', '#EEA870', '#FFE6C4']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mi_skin': pk.make_ramp(['#36162E', '#6A3234', '#A45A3C', '#DA9062', '#FAC09A', '#FFE8D4']),
    # denim and blue cloth: navy (0-1), denim (2-3), blue (4-5), sky blue (6-7), pale (8-10)
    'mi_denim': pk.make_ramp(['#121E58', '#224488', '#3A72BA', '#6CA4DE', '#AAD2F2', '#F0F8F6']),
    # this river, brown like tea: plum black (0-1), root beer (2-3), tea (4-5), amber with the sun in it (6-7), pale tea (8-10)
    'mi_falls_tea': pk.make_ramp(['#1C1228', '#402420', '#744428', '#A26A36', '#D4A25C', '#FBE6B4']),
    # the same water broken into threads and spray: blue plum shade (0-1), violet grey (2-3), dove mauve (4-5), oat (6), cream (7-8), white (9-10)
    'mi_falls_veil': pk.make_ramp(['#352C54', '#665474', '#A08A92', '#D4BEA2', '#F6E6C6', '#FFFEF6']),
    # wet dark sandstone beside and behind it: ink violet (0-1), plum slate (2-3), brown rose (4-5), buff (6-7), cream (8-10)
    'mi_falls_rock': pk.make_ramp(['#1C1838', '#43324E', '#7A5658', '#B4866C', '#E2BA8E', '#FBE8C4']),
    # sky and cool light on the dark river: brown violet (0-1), slate blue (2-3), clear blue (4-5), pale blue (6-7), pearl (8-10)
    'mi_falls_sheen': pk.make_ramp(['#2C2440', '#42507E', '#5C8AC4', '#9CCAEC', '#DCE8EE', '#FFFCF2']),
    # a belted kingfisher's back: navy (0-1), slate blue (2-4), blue grey (5-7), pale (8-10)
    'mi_falls_bird': pk.make_ramp(['#101A44', '#2A4A7C', '#4C7CB0', '#82AED2', '#C2DCEC', '#FFFFFF']),
})
FINE = ('mi_day',)                    # ramps laid in quarter steps; the others in half steps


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



def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# ---- the forest

# conifers by hand, from the tip down: (pixels left of the stem, pixels right of it) for each row
CONES = {
    'tall': [(0, 0), (0, 0), (0, 1), (1, 0), (0, 1), (1, 1), (2, 0), (1, 2), (0, 1), (2, 1), (3, 2), (1, 3), (1, 1), (3, 2), (2, 3), (1, 2), (3, 2), (4, 3), (2, 4), (3, 3), (4, 3)],
    'lean': [(0, 0), (1, 0), (0, 0), (1, 1), (0, 2), (2, 1), (1, 0), (1, 2), (3, 1), (2, 3), (1, 1), (2, 2), (4, 1), (2, 3), (3, 4), (3, 2)],
    'small': [(0, 0), (0, 1), (1, 0), (1, 1), (2, 1), (0, 2), (2, 1), (3, 2), (1, 3), (2, 2)],
    'thin': [(0, 0), (0, 0), (1, 0), (0, 1), (1, 0), (1, 1), (0, 1), (2, 1), (1, 1), (1, 2), (0, 1), (2, 1), (2, 2), (1, 1)],
    'hemlock': [(1, 0), (0, 1), (1, 1), (2, 1), (1, 3), (3, 2), (4, 1), (2, 3), (3, 4), (5, 2), (3, 3), (4, 5), (6, 3), (3, 4), (5, 5), (4, 3), (5, 4)],
}


def cone(T, x, foot, kind, light=0.0, ramp='mi_spruce', rows=None):
    """One conifer of CONES with its lowest row on `foot`: lit on the left, dark under each bough and on the right. rows: only so many from the tip."""
    shape = CONES[kind][:rows]
    for j, (a, b) in enumerate(shape):
        y = foot - len(shape) + 1 + j
        down = shape[j + 1] if j + 1 < len(shape) else (a, b)
        for i in range(-a, b + 1):
            s = 5.4 if i <= -a + (a > 2) and i < 1 else 3.9 if i <= 0 else 2.6
            if i < -down[0] or i > down[1]:
                s -= 1.3                                                # the drooping end hangs over its own shade
            T.dot(x + i, y, ramp, whole(s + light, 2))


def leafy(T, clumps, light=0.0, ramp='mi_leaf', seed=2):
    """A broadleaf crown: hand-laid clumps (column, row, radius across, radius up), far ones first, each pale toward the sun at the upper left and dark at its foot, its edge ragged."""
    for k, (x, y, a, b) in enumerate(clumps):
        u, v = (XX - x) / a, (YY - y) / b
        r = np.hypot(u, v) + 0.40 * (vn(XX, YY, 1.6, seed + k) - 0.5)
        own = -0.7 * u - 0.8 * v + 0.7 * (vn(XX, YY, 1.9, seed + 20 + k) - 0.5)
        T.put(r < 1, ramp, whole(3.0 + light + np.select([own > 0.62, own > 0.1, own > -0.45], [3.2, 1.6, 0.0], -1.2), 1))


def forest(T, P):
    """The woods behind the river, rank by rank, then their shaded foot along the far bank."""
    back = np.floor(curve(P['bank'], XX) + 0.5)
    for what, *a in P['woods']:
        if what == 'fill':                                              # the closed shade between the trunks
            top, ramp, s = a
            T.put((YY >= curve(top, XX) + 1.6 * (vn(XX, 0 * XX, 2.2, 5) - 0.5)) & (YY <= back), ramp, whole(s + 1.6 * (vn(XX, YY, 2.6, 9) - 0.5), 2))
        elif what == 'leafy':
            leafy(T, *a)
        else:
            cone(T, *a[:2], what, *a[2:])


# ---- the river, the fall and the pool

def river(T, P):
    """The brown river above the fall: a broad sheet seen from a little above, that bends away between the woods. Far off it holds the sky, under the far bank the dark trees; toward the lip the tea colour comes through and it bends over."""
    back, lip = np.floor(curve(P['bank'], XX) + 0.5), P['at'][0]
    right = curve([(y, x) for x, y in P['shore']], YY)
    on = (YY > back) & ((YY <= lip) | (XX > P['lip'][-1][0])) & (YY <= P['shore'][-1][1]) & (XX >= P['lip'][0][0] - 2) & (XX <= right)
    v = np.clip((YY - back) / np.maximum(lip - back, 1), 0, 1)
    T.put(on, 'mi_falls_tea', whole(np.clip(2.7 + 1.5 * v ** 2 + 1.8 * (vn(XX / 5.0, YY * 1.0, 1.0, 14) - 0.5), 1.4, 10), 2))
    T.put(on & (YY == back + 1), 'mi_spruce', 1.0)
    far = np.clip(1 - v / P['sky_to'], 0, 1) * np.clip((XX - P['reach'][0]) / (P['reach'][1] - P['reach'][0]), 0, 1) + 1.1 * (vn(XX / 8.0, YY * 1.0, 1.0, P['sheen']) - 0.5)
    T.put(on & (YY > back + 1) & (far > 0.34), 'mi_falls_sheen', whole(np.where(far > 0.80, 6.0, np.where(far > 0.55, 4.4, 2.8)), 1))
    for x, y, long in P['gleams']:
        for i in range(long):
            T.dot(x + i, y, 'mi_falls_sheen', 6.0 if 0 < i < long - 1 else 4.0)


# the fall by share of its width (0 left, 1 right): where the sheet stays whole and glassy (middle, half width, share of the drop it reaches, how clear the amber is)
GLASS = [(0.045, 0.030, 0.26, 0.6), (0.150, 0.045, 0.50, 1.0), (0.215, 0.018, 0.30, 0.6), (0.345, 0.030, 0.36, 0.8), (0.425, 0.016, 0.60, 1.0), (0.560, 0.060, 0.50, 1.1), (0.640, 0.016, 0.66, 0.9), (0.740, 0.022, 0.34, 0.7),
         (0.835, 0.044, 0.58, 0.9), (0.930, 0.020, 0.36, 0.5)]
# dark ledges and hollows behind it, seen between threads (middle, half width, from, to)
GAPS = [(0.100, 0.011, 0.30, 0.58), (0.272, 0.011, 0.14, 0.50), (0.296, 0.011, 0.26, 0.74), (0.490, 0.011, 0.14, 0.66), (0.690, 0.011, 0.24, 0.52), (0.712, 0.011, 0.30, 0.78), (0.890, 0.012, 0.24, 0.66), (0.912, 0.011, 0.34, 0.88), (0.985, 0.016, 0.10, 0.90)]


def drop(P):
    """The fall's lip and foot for every column, whole rows; the lip jogs by a row where the ledge is broken."""
    lip = curve(P['lip'], XX) + sum(np.where((XX >= a) & (XX <= b), d, 0) for a, b, d in P['jogs'])
    return np.floor(lip + 0.5), np.floor(curve(P['foot'], XX) + 1.4 * (vn(XX, 0 * XX, 2.6, 31) - 0.5) + 0.5)


def fall(T, P, p):
    """The broad curved fall. A smooth roll of tea with the sun through it at the lip, tongues of clear amber of unlike length, then 1 px threads of cream and oat, each with its own tone and phase, sliding 2 px a pose in a run of 16."""
    lip, foot = P['at']
    x0, x1 = P['lip'][0][0], P['lip'][-1][0]
    on = (XX >= x0) & (XX <= x1) & (YY >= lip) & (YY <= foot)
    v = (YY - lip) / np.maximum(foot - lip, 1)
    u = curve(P['turn'], XX)                                             # the face curves away at the left: its columns crowd there
    own = _hash(XX, 0 * XX, 41)
    reach, clear = 0.06 + 0.13 * vn(XX, 0 * XX, 1.1, 43) ** 1.4, np.zeros((N, N)) + 0.4
    for m, half, far, c in GLASS:
        k = np.clip(1.5 - np.abs(u - m) / half, 0, 1)
        clear = np.where(k * far > reach, c * k, clear)
        reach = np.maximum(reach, far * k * (0.82 + 0.36 * own))
    run = np.mod(YY - 2 * p + np.floor(16 * _hash(XX, 0 * XX, 47)), 16)
    pulse = np.select([run < 3, run < 7, run < 12], [0.9, 0.3, -0.7], 0.0)
    fold = 1.3 * (vn(u * 64, 0 * XX, 5.5, 50) - 0.5)                     # broad swells of the sheet
    side = -2.8 * np.clip((u - 0.78) / 0.22, 0, 1) ** 1.2 - 1.6 * np.clip((0.06 - u) / 0.06, 0, 1)
    w = v / np.maximum(reach, 0.02)                                      # 0 at the lip, 1 where the glassy water breaks up
    tea = 6.5 - 1.5 * w + 0.5 * clear + fold * 0.6 + 1.9 * (own - 0.5) + 0.8 * pulse + side
    veil = 6.1 + 1.3 * v + fold + 1.8 * (own - 0.5) + 1.0 * pulse + side
    T.put(on, 'mi_falls_veil', whole(np.clip(veil, 1.6, 8.8), 2))
    T.put(on & (w > 1) & (v <= reach + 0.12), 'mi_falls_veil', whole(np.clip(5.2 + 0.6 * pulse + side, 1.6, 9), 2))
    T.put(on & (w <= 1), 'mi_falls_tea', whole(np.clip(tea, 1.6, 8.0), 2))
    for m, half, a, b in GAPS:
        T.put(on & (np.abs(u - m) < half) & (v > a) & (v < b), 'mi_falls_tea', whole(np.clip(3.2 + 2.0 * (v - a) / (b - a) + 0.5 * pulse + 0.4 * side, 1.4, 6), 2))
    T.put(on & (YY == lip), 'mi_falls_tea', whole(np.clip(7.2 + 0.8 * clear + 0.6 * side + 0.8 * (own - 0.5), 1.6, 8.5), 2))
    T.put(on & (YY == lip + 1), 'mi_falls_tea', whole(np.clip(5.4 + 0.9 * clear + 0.7 * side + 0.8 * (own - 0.5), 1.6, 8), 2))


def ring_noise(x, d, lap, scale, seed):
    """Smooth noise that repeats every `lap` in d."""
    f = np.mod(d, lap) / lap
    return vn(x, f * lap, scale, seed) * (1 - f) + vn(x, (f - 1) * lap, scale, seed) * f


def spray(T, P, p):
    """Cream water thrown up along the uneven foot, and the white apron that breaks off it and drifts out over the pool."""
    lip, foot = P['at']
    x0, x1 = P['lip'][0][0] - 1, P['lip'][-1][0] + 1
    near = (XX >= x0) & (XX <= x1)
    side = -2.2 * np.clip((XX - x1 + 8) / 8, 0, 1)
    d = YY - foot
    for i, (x, r, lift) in enumerate(P['puffs']):                        # unlike puffs of spray, cream above and oat in their own shade
        y = np.interp(x, XX[0], foot[0]) - lift
        q = np.hypot((XX - x) / r, (YY - y) / (0.62 * r)) + 0.9 * (vn(XX, YY / 2.6, 1.2, 62 + i) - 0.5)
        own = -0.5 * (XX - x) / r - 0.8 * (YY - y) / r
        T.put(near & (q < 1) & (d <= 1), 'mi_falls_veil', whole(np.where(own > 0.1, 9.0, np.where(own > -0.35, 8.0, 6.6)) + side, 2))
    reach = P['apron'] * (0.55 + 0.9 * vn(XX, 0 * XX, 6.0, 64))
    lace = ring_noise(XX / 2.2, d - p / 4, 8.0, 1.5, 66) + 0.55 * (1 - np.clip(d / reach, 0, 1.6))
    T.put(near & (d > 0) & (lace > 0.66) & (d < reach * 1.5), 'mi_falls_veil', whole(np.clip(8.6 - 0.5 * d + side, 4, 9.2), 2))


def pool(T, P):
    """The pool: root beer, darkest under the near bank, with long level ripples."""
    lip, foot = P['at']
    left = curve(P['left'], YY)
    on = ((YY > foot) | (XX < P['lip'][0][0])) & (XX >= left) & (YY > P['pool'])
    s = 2.3 - 0.6 * (YY - P['pool']) / 20 + 1.5 * (vn(XX / 6.0, YY * 1.0, 1.0, 71) - 0.5)
    T.put(on, 'mi_falls_tea', whole(np.clip(s, 0.9, 10), 2))


def rafts(T, P, p):
    """Rafts of cream foam on a slow broken spiral: STATIONS are places by hand, (column, row, half width, half depth); in one loop every raft drifts to the next place and takes its size and its ragged edge, so the round closes exactly."""
    t = p / BEATS
    S = P['rafts']
    tea = T.name == T.index('mi_falls_tea')
    way = along([q[:2] for q in S], 24)
    for i in range(len(S) - 1):                                          # thin threads of froth drawn out between the rafts join them into arcs
        for j in range(int(24 * (i + t + 0.40)), int(24 * (i + t + 0.66))):
            if not 30 <= j <= 24 * (len(S) - 3):                         # they begin and end at fixed places on the way
                continue
            x, y = np.floor(way[j] + 0.5).astype(int)
            if 0 <= x < N and 0 <= y < N and tea[y, x] and y > P['pool']:
                T.dot(x, y, 'mi_falls_veil', 4.0)
    for i in range(len(S) - 1):
        a, b, c, d = (np.array(S[min(max(j, 0), len(S) - 1)], float) for j in (i - 1, i, i + 1, i + 2))
        x, y, w, h = 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
        w, h = max(w, 0), max(h, 0)
        if w < 0.6:
            continue
        x, y = math.floor(x * 2 + 0.5) / 2, math.floor(y * 2 + 0.5) / 2
        rag = (1 - t) * vn(XX - x + 40, (YY - y) * 2 + 40, 2.6, 80 + i) + t * vn(XX - x + 40, (YY - y) * 2 + 40, 2.6, 81 + i)
        r = np.hypot((XX - x) / w, (YY - y - 0.12 * (XX - x) * (1 if x < P['eye'][0] else -1)) / h) + 1.1 * (rag - 0.5)
        own = tea & (YY > P['pool'])
        T.put(own & (r < 1), 'mi_falls_veil', whole(np.where(r < 0.62, 8.4, 7.2), 1))
        T.put(own & (r >= 1) & (r < 1.22), 'mi_falls_veil', 3.4)


# ---- the banks and the lookout

def banks(T, P):
    for k, (pts, s) in enumerate(P['rocks']):
        T.put(poly(pts), 'mi_falls_rock', whole(s + 1.2 * (vn(XX / 3.0, YY, 1.3, 90 + k) - 0.5), 2))
    for what, *a in P['bushes']:
        leafy(T, *a) if what == 'leafy' else cone(T, *a[:2], what, *a[2:])


# people on the lookout, 6 px, seen from the side and half from behind; the rail crosses them at the waist
FOLK = {
    'lean': ['.hh.', '.hs.', '.cc.', '.ccs', '.cd.', '.tq.', '.tq.'],
    'stand': ['hh..', 'sh..', 'ccd.', 'ccd.', 'ccd.', 'tq..', 'tq..'],
    'child': ['.hh', '.sh', '.cc', '.cc', '.cc', '.tt'],
}
WEAR = [dict(h=('mi_fur', 1.2), s=('mi_skin', 7.4), c=('mi_cherry', 5.6), d=('mi_cherry', 4.2), t=('mi_denim', 3.0), q=('mi_denim', 2.0)),
        dict(h=('mi_butter', 4.4), s=('mi_skin', 8.0), c=('mi_teal', 7.0), d=('mi_teal', 5.4), t=('mi_denim', 2.4), q=('mi_denim', 1.6)),
        dict(h=('mi_fur', 0.6), s=('mi_skin', 5.6), c=('mi_butter', 7.2), d=('mi_butter', 5.6), t=('mi_wood', 3.4), q=('mi_wood', 2.6))]


def lookout(T, P, p):
    """The wooden lookout: one level deck, one level rail, posts that stop at the rail and legs that stand on the rock."""
    x0, x1, deck = P['deck']
    for x, foot in P['legs']:
        for y in range(deck + 2, foot + 1):
            T.dot(x, y, 'mi_falls_rock', 5.6)
            T.dot(x + 1, y, 'mi_falls_rock', 1.8)
    for pose, x, look in P['folk']:
        T.sprite(FOLK[pose], x, deck - 1, WEAR[look])
    for x in range(x0, x1 + 1):
        T.dot(x, deck, 'mi_falls_rock', 8.0)
        T.dot(x, deck + 1, 'mi_falls_rock', 1.4)
        T.dot(x, deck - 3, 'mi_falls_rock', 7.0)
    for x in P['posts']:
        for y in (deck - 2, deck - 1):
            T.dot(x, y, 'mi_falls_rock', 5.8)


# ---- the kingfisher

# a belted kingfisher about 8 px long, facing right: b back, l pale wing edge, n dark, w white, k bill, f foot, s the fish
BIRD = {
    'perch': ['b.bbb.....', '.bbbbb....', 'bbbnwkkkk.', '.bbbwwkk..', '.wwwww....', '.bbbbw....', 'lbbwww....', 'nlbbw.....', 'n..f......'],
    'look': ['..........', 'b.bbb.....', '.bbbbb....', 'bbbnwk....', '.wwwwkkk..', '.bbbbwkkk.', 'lbbwww..k.', 'nlbbw.....', 'n..f......'],
    'launch': ['..ll.......', '..lbb..bb..', '...lbbbbbb.', '..bbbbbnwkk', 'nnbbwwwwkkk', 'nn.www.....'],
    'dive': ['n.......', 'nn.l....', '.nbbl...', '..bbbb..', '...bbwb.', '....wbnb', '.....kkk', '......kk'],
    'rise': ['..l....bb..', '..lb..bbbbk', '..lbbbbnwkk', '...lbbbwwk.', '..bbbwww...', '.nbbww.....'],
    'up': ['l...........', 'lll.........', '.lbbl..bb...', '..lbbbbbbb..', '...bbbbbnwkk', 'nnbbwwwwwkks', 'nn..www....s'],
    'down': ['.......bb...', 'nnbbbbbbbb..', 'nnbbbbbbnwkk', '...lbbwwwkks', '..lbb.ww...s', '.llb........', '.l..........'],
    'fed': ['b.bbb.....', '.bbbbb....', 'bbbnwkkkk.', '.bbbwwkks.', '.wwwww..s.', '.bbbbw..s.', 'lbbwww....', 'nlbbw.....', 'n..f......'],
}
BIRD_INK = dict(b=('mi_falls_bird', 5.2), l=('mi_falls_bird', 7.0), n=('mi_falls_bird', 1.6), w=('mi_falls_bird', 9.6), k=('mi_falls_rock', 7.4), f=('mi_falls_rock', 6.0), s=('mi_falls_sheen', 7.6))
# its round: pose of the beat: (drawing, columns and rows from the perch, facing left)
ROUND = {6: ('look', 0, 0, 0), 7: ('look', 0, 0, 0), 8: ('launch', 5, -1, 0), 9: ('dive', 10, 3, 0), 14: ('rise', 7, 3, 1), 15: ('up', 6, 0, 1), 16: ('down', 3, -2, 1), 17: ('up', -1, -2, 1),
         18: ('fed', 0, 0, 1), 19: ('fed', 0, 0, 1), 20: ('fed', 0, 0, 1), 21: ('perch', 0, 0, 1), 22: ('perch', 0, 0, 1), 23: ('perch', 0, 0, 1)}
# the splash by age, from the pose the bird goes in: c cream, o oat
SPLASH = [['...c.....', '..cc.....', '..ccco...', '.occcco..'], ['..c......', '..c...c..', '.cc..cc..', '..ccccco.', 'occccccoo'], ['.c.......', '..c...c..', '..cc.....', '.occcco..', 'oocccccco'], ['......c..', '.c.......', '..occ.oc.', 'ooccccooo'],
          ['..occ.o..', 'o.......o', '..ooooo..'], ['.........', 'oo.....oo', '...ooo...']]


def kingfisher(T, P, p):
    """The bird on its snag, its dive into the pool, the splash, and the flight back with a small fish."""
    x, y = P['perch']
    for x0, y0, x1, y1, thick in P['snag']:
        n = abs(x1 - x0)
        for i in range(n + 1):
            a = math.floor(y0 + (y1 - y0) * i / n + 0.5)
            T.dot(x0 + i, a, 'mi_fur', 6.4)
            if thick > 1 and i < 0.75 * n:
                T.dot(x0 + i, a + 1, 'mi_fur', 3.4)
    k = p - 10
    if 0 <= k < len(SPLASH):
        T.sprite(SPLASH[k], x + P['entry'][0], y + P['entry'][1] , dict(c=('mi_falls_veil', 9.0), o=('mi_falls_veil', 5.6 if k > 2 else 7.0)))
    if p in (10, 11, 12, 13):
        return
    what, dx, dy, back = ROUND.get(p, ('perch', 0, 0, 0))
    T.sprite(BIRD[what], x + dx - (3 if back and dx == 0 else 0), y + dy + P.get('drop', 0) * (dy > 2), BIRD_INK, flip=bool(back))


# ---- the two pictures

PLAN = {
    True: dict(
        sky=[(0, 0.0), (6, 0.5), (12, 2.0), (18, 4.5)],
        bank=[(0, 21), (16, 20.4), (30, 20), (40, 18.6), (48, 17.4), (63, 17)], reach=(16, 46), sky_to=0.66, sheen=17,
        puffs=[(5, 2.2, 0.4), (11, 3.0, 0.8), (17, 2.2, 0.0), (22, 3.2, 1.0), (29, 2.6, 0.2), (34, 3.6, 1.0), (41, 2.8, 0.4), (46, 3.8, 1.0), (51, 2.6, 0.0)],
        woods=[('fill', [(0, 6), (10, 9), (22, 11), (34, 10), (44, 12.4), (49, 13), (63, 5)], 'mi_spruce', 2.2),
               ('thin', 13, 18, -0.8), ('tall', 21, 19, -1.0), ('small', 27, 15, -0.8), ('lean', 33, 18, -1.0), ('thin', 40, 16, -0.6), ('thin', 17, 20, -0.2), ('small', 45, 15, 0.4),
               ('leafy', [(26, 15, 4.5, 3.6), (29, 17.5, 4.0, 2.4), (23.5, 18, 3.4, 2.4)], 0.2, 'mi_forest'),
               ('lean', 36, 17, 0.4), ('small', 19, 21, 0.4), ('leafy', [(39, 14.5, 2.6, 2.0), (42, 15, 2.2, 1.6)], 0.0), ('hemlock', 10, 23, 0.2)],
        lip=[(4, 30), (6, 27.6), (10, 25.6), (18, 24.8), (28, 25.6), (38, 28.0), (46, 30.8), (52, 33.4)],
        foot=[(4, 39), (8, 41), (16, 42.6), (28, 45), (40, 48.6), (52, 53)],
        turn=[(4, 0.0), (7, 0.07), (12, 0.16), (28, 0.48), (52, 1.0)],
        jogs=[(13, 16, 1), (25, 27, 1), (35, 38, 1), (46, 47, 1)], shore=[(50, 17), (54, 19.5), (58, 22.5), (58, 27), (55, 31), (53, 33)],
        gleams=[(10, 23, 5), (21, 23, 7), (45, 27, 5)],
        left=[(36, 0), (63, 0)], pool=36, apron=3.2, eye=(31, 57),
        perch=(5, 56), entry=(8, 4), snag=[(0, 59, 7, 57, 2), (7, 57, 13, 55, 1), (3, 58, 6, 61, 1)],
        rafts=[(50, 56, 0, 0), (45, 59, 3.4, 1.2), (37.5, 61.4, 4.6, 1.3), (28.5, 61.6, 3.8, 1.2), (23, 57.4, 2.6, 1.1), (26, 52, 4.4, 1.2), (33.5, 52.6, 3.2, 1.1), (37.5, 55.8, 2.4, 0.9), (32, 57.4, 1.7, 0.7), (29, 56, 0, 0)],
        rocks=[([(53, 33), (64, 27), (64, 64), (46, 64), (53, 58)], 2.6), ([(0, 26), (4, 28), (4, 40), (0, 42)], 2.4)],
        bushes=[('leafy', [(1, 27, 5, 4.0), (0, 33, 4, 4), (1, 37, 3, 2.4)], -0.6, 'mi_forest'), ('hemlock', 2, 24, 0.6), ('tall', 54, 18, -0.4), ('lean', 59, 22, 0.0), ('leafy', [(63, 22, 5, 5), (62, 29, 5, 4), (57, 32, 2.6, 1.6)], 0.0, 'mi_forest'),
                ('leafy', [(62, 57, 5, 4), (57, 62, 6, 3.6), (49, 64, 4, 2)], 0.0)],
        deck=(52, 63, 43), legs=[(54, 53), (60, 54)], posts=(52, 56, 60), folk=[('lean', 52, 0), ('stand', 57, 1), ('child', 60, 2)]),
}
PLAN[False] = dict(
    sky=[(0, 0.8), (6, 1.0), (14, 1.75), (22, 3.0), (26, 4.5), (31, 6.5)],
    bank=[(0, 33), (12, 32.6), (22, 31.6), (34, 30.4), (44, 29.4), (63, 29)], reach=(10, 44), sky_to=0.8, sheen=19,
    puffs=[(3, 1.8, 0.2), (9, 2.4, 0.6), (15, 1.8, 0.0), (20, 2.6, 0.6), (27, 2.0, 0.0), (33, 2.8, 0.8), (40, 2.2, 0.2), (46, 3.0, 0.6), (51, 2.0, 0.0)],
    woods=[('fill', [(0, 4), (8, 12), (13, 22), (19, 27.4), (34, 28), (46, 27), (52, 20), (63, 4)], 'mi_spruce', 2.2),
           ('thin', 12, 26, -0.8), ('tall', 7, 24, -0.8), ('small', 18, 34, -0.6), ('small', 24, 34, -0.8), ('lean', 11, 31, 0.0), ('small', 33, 35, -0.4), ('small', 42, 34, -0.8), ('lean', 50, 30, -0.8),
           ('leafy', [(26, 30, 4.0, 2.4), (29.5, 31, 3.4, 2.0), (22, 31, 2.6, 1.8)], 0.2, 'mi_forest'), ('leafy', [(37.5, 29.4, 2.6, 1.8), (41, 29.8, 2.0, 1.4)], 0.0), ('hemlock', 5, 33, 0.2), ('thin', 14, 33, 0.4)],
    lip=[(2, 40), (4, 38), (8, 36.4), (18, 35.6), (28, 36.2), (38, 38.0), (46, 40.0), (52, 42)],
    foot=[(2, 46), (6, 47.4), (14, 48.6), (28, 50.6), (40, 53.4), (52, 57)],
    turn=[(2, 0.0), (5, 0.07), (10, 0.16), (27, 0.48), (52, 1.0)],
    jogs=[(12, 15, 1), (24, 26, 1), (35, 38, 1), (46, 47, 1)], shore=[(50, 29), (54, 31), (58, 33.5), (58, 37), (55, 40), (53, 42)],
    gleams=[(8, 34, 5), (20, 34, 7), (45, 37, 5)],
    left=[(36, 0), (63, 0)], pool=45, apron=2.6, eye=(29, 59),
    perch=(5, 60), entry=(8, 2), snag=[(0, 63, 7, 61, 2), (7, 61, 13, 59, 1)], drop=-2,
    rafts=[(49, 59.6, 0, 0), (44, 61.4, 3.0, 1.1), (36, 62.6, 4.6, 1.3), (28, 62.4, 3.2, 1.0), (23, 58.8, 2.4, 1.0), (25, 54.6, 4.0, 1.0), (33, 55.6, 2.8, 0.9), (37, 58.4, 2.2, 0.8), (31.5, 59.6, 1.5, 0.7), (29, 58, 0, 0)],
    rocks=[([(53, 42), (64, 37), (64, 64), (46, 64), (53, 61)], 2.6), ([(0, 37), (2, 38), (2, 47), (0, 49)], 2.4)],
    bushes=[('leafy', [(0, 36, 4, 4.0), (0, 42, 2.6, 4)], -0.6, 'mi_forest'), ('tall', 1, 33, 0.4), ('tall', 55, 30, -0.4), ('tall', 61, 24, -0.2), ('hemlock', 60, 34, 0.0), ('leafy', [(63, 33, 5, 5), (62, 39, 5, 3.4), (57, 41, 2.6, 1.6)], 0.0, 'mi_forest'),
            ('leafy', [(62, 60, 5, 3), (57, 63, 5, 2.6)], 0.0)],
    deck=(53, 63, 50), legs=[(55, 58), (61, 57)], posts=(53, 57, 61), folk=[('lean', 53, 0), ('stand', 58, 1), ('child', 61, 2)])
for P_ in PLAN.values():
    P_['at'] = drop(P_)


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    T.put(YY < N, 'mi_day', whole(np.interp(YY, *zip(*P['sky'])), 4))
    forest(T, P)
    T.put((YY >= P['shore'][0][1] - 1) & (XX > 48), 'mi_spruce', whole(1.6 + 1.2 * vn(XX, YY, 2.4, 19), 2))
    river(T, P)
    pool(T, P)
    banks(T, P)
    fall(T, P, p)
    spray(T, P, p)
    rafts(T, P, p)
    lookout(T, P, p)
    kingfisher(T, P, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'river')


if __name__ == '__main__':
    skies = {'clear day': [(y, pk.shade('mi_day', s)) for y, s in PLAN[False]['sky'][1:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
