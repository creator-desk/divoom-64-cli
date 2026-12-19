"""cotton-grass-tundra: white cotton grass nodding on a wet green tundra, a snowy owl on a hummock behind it, for the Nunavut series on a 64x64 LED panel.

The picture. A wet green tundra in August, the sun low and far out on the left. Near us stand ten heads of cotton grass, each a soft lopsided tuft of silk that streams a little to the right from the top of a thin straight stem, cream toward the sun and
lilac in its own shade; farther off they are white flecks in loose drifts. Small still pools lie among mossy hummocks and hold the sky in level bands, with a spot of gold here and there. A snowy owl sits on a hummock in the middle distance, and behind
it stand low brown mountains with smooth ice caps on their flat tops. The place is invented from what such land has in common.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). It is still. The owl turns its head toward a breath of wind coming from the left; the wind crosses, the tufts bow one after another and lift back, the pools shiver as it passes
and go still, and a few threads of silk drift off and fade. The owl looks round at us again, half closes its eyes and opens them, which is where the loop began.

The face. The same land with a low horizon: the two near mountains stand beside the clock, which has plain sky. Nothing at x 10-54 above row 28 changes.

Helpers others may want: silk and tuft (cotton grass from strands, in three poses), mountain (a flat top with a smooth cap), swell, hummock, pool, drift, owl. The ramps and the painting helpers are the series' own, from narwhal_sound.py."""""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cotton-grass-tundra'
FRAMES, SPEED = 48, 200
META = {"title": "Cotton Grass", "category": "nature",
        "description": "White cotton grass nods in a breath of wind across the wet green tundra of Nunavut. A snowy owl looks round from its hummock, below brown mountains with ice caps. #nunavut #tundra #pixelart"}
# the series' dark pair, for pale skies: a clock in deep sound blue and a date in tundra wine
TEXT = ('#0A2856', '#5E1A20')

# Ramps: shadow .. full light, 11 steps (0-10). All but the last two are the series' own, from narwhal_sound.py.
pk.register_ramps({
    # low-sun day: clear cool blue (0-2), pale blue (3-4), pearl (5-6), apricot cream (7-8), pale gold over the horizon (9-10)
    'nu_day': pk.make_ramp(['#4E8CD2', '#7EB2E6', '#B4D6F0', '#EBE6E4', '#FFE0B4', '#FFF0C6']),
    # ice cap and old snow: blue shade (0-2), pale blue (3-5), lilac pearl (6), cream (7-8), white (9-10)
    'nu_cap': pk.make_ramp(['#4C7CC4', '#80ACE0', '#B4D0F0', '#E2DFEA', '#FFEFD8', '#FFFFF6']),
    # banded cliff rock: violet (0-1), maroon grey (2-3), russet (4-5), ochre (6-7), buff (8-10)
    'nu_cliff': pk.make_ramp(['#231F4C', '#4A3C62', '#7E5A66', '#B48464', '#E4B884', '#FFE8BE']),
    # green tundra, moss, sedge: blue teal (0-1), moss (2-4), sage green (5-6), gold green (7-8), pale (9-10)
    'nu_tundra': pk.make_ramp(['#123E56', '#2A6450', '#5A8C48', '#9AB250', '#DCD27A', '#FFF4BE']),
    # tundra in gold, dwarf willow in autumn: umber violet (0-1), copper (2-3), gold (4-6), yellow (7-8), pale (9-10)
    'nu_gold': pk.make_ramp(['#4C2A50', '#96583E', '#D8963A', '#F8C44C', '#FFE48A', '#FFF8D0']),
    # cotton grass heads, white fur: blue shade (0-2), lilac (3-4), pearl (5-6), cream (7-8), white (9-10)
    'nu_cotton': pk.make_ramp(['#5C7CBC', '#94A8D6', '#CCCEE6', '#F4E6DE', '#FFF6E4', '#FFFFFA']),
    # caribou, dog, brown fur and wood bark: ink plum (0-1), dark brown (2-3), brown (4-5), tan (6-7), buff (8-10)
    'nu_fur': pk.make_ramp(['#1E1436', '#4A2E42', '#7E5446', '#B4845E', '#E6BE90', '#FFF0D4']),
    # still tundra pools holding the sky: peat green (0-1), slate blue (2-3), clear blue (4-5), pale blue (6-7), pearl (8), cream (9-10)
    'nu_cotton_pool': pk.make_ramp(['#16424C', '#2E6A8C', '#5C9CCC', '#A4CCE8', '#E6E2DC', '#FFF0CC']),
    # the snowy owl: slate bars and shade (0-2), lilac blue (3-4), pearl (5-6), warm white (7-8), white (9-10)
    'nu_cotton_owl': pk.make_ramp(['#4A5A8C', '#7E90C0', '#B8C2E2', '#ECE6EA', '#FFF8EA', '#FFFFFC']),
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
SUN = (-0.96, -0.28)                  # toward the sun on the panel (right, down): far out on the left and low, off the panel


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


def along(pts, per=24):
    """Points every fraction of a pixel along a hand-laid path of (column, row) corners, rounded like a curve."""
    P = np.array(pts, float)
    out = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        t = np.linspace(0, 1, per, endpoint=False)[:, None]
        out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(out + [P[-1:]])


# ---- the mountains

def mountain(T, top, foot, rock, faces, cap=None, light=0.0, seed=3):
    """A low flat-topped mountain of brown rock. top: its outline as (column, row) points; foot: the row it stands on; rock: the step of its plain flank; faces: (polygon, step), hand-laid slopes, warm toward the sun and violet away from
    it; cap: the smooth ice on it, (its upper line, its lower line, the column where it turns from the sun): one dome, not a row of peaks, with tongues where the lower line dips."""
    line_ = np.floor(np.interp(XX, *zip(*top)) + 0.5)
    on = (YY >= line_) & (YY <= foot) & (XX >= top[0][0]) & (XX <= top[-1][0])
    jog = np.round(1.4 * (vn(0 * XX + seed, YY, 1.7, seed) - 0.5))
    T.put(on, 'nu_cliff', rock + light)
    for pts, step in faces:
        T.put(on & poly(pts, jog), 'nu_cliff', step + light)
    s = T.step - 0.8 * ((vn(XX, YY * 1.6, 2.6, seed) > 0.68) & on) + 0.7 * ((vn(XX, YY * 1.6, 2.6, seed + 4) > 0.74) & on)
    T.step = np.where(on, np.clip(s, 0.8, 8.6), T.step)
    if cap:
        up, low, turn = cap
        a, b = np.floor(np.interp(XX, *zip(*up)) + 0.5), np.floor(np.interp(XX, *zip(*low)) + 0.5)
        here = (YY >= a) & (YY <= b) & (XX >= up[0][0]) & (XX <= up[-1][0])
        s = np.where(XX + 1.2 * (YY - a) < turn, 8.2, 4.6) + 0.9 * (YY == a) - 1.8 * (YY == b)
        T.put(here, 'nu_cap', whole(s + light, 1))


# ---- the tundra

def swell(T, crest, steps, deep, seed=3, light=0.0, grain=1.0):
    """One long roll of wet green ground from its crest ((column, row) points) down to the bottom of the panel: steps at the crest and in the hollow `deep` rows below; low mats of moss lie on it, level and larger toward us."""
    top = np.floor(curve(crest, XX) + 0.5)
    on = YY >= top
    d = YY - top
    wide, high = 4.6 * grain, 1.5 * grain
    n = vn(XX / wide, YY / high, 1.0, seed)
    m = vn(XX / (wide * 2.2), YY / (high * 2.0), 1.0, seed + 5)
    s = np.interp(d, [0, 1, deep * 0.5, deep], [steps[0] + 1.0, steps[0], (steps[0] + steps[1]) / 2, steps[1]])
    s = s + 0.9 * (n > 0.72) - 0.9 * (n < 0.24) + 0.7 * (m > 0.64) - 0.7 * (m < 0.34)
    T.put(on, 'nu_tundra', whole(np.clip(s + light, 0.8, 7.5), 1))


def hummock(T, x, foot, half, high, step=5.0, seed=1, shade=9):
    """A mossy hummock: a low broad cushion, lit on its sunny left shoulder, deep green on the right, ragged with sedge on top, and a long soft shade on the ground to its right."""
    u = (XX - x) / half
    for j in range(3):                                                    # the shade first, thinner farther out
        here = (YY == foot - j) & (XX > x) & (XX < x + half + shade - 2.4 * j) & (T.name == T.index('nu_tundra'))
        T.step = np.where(here, np.clip(T.step - 1.6, 0.8, 10), T.step)
    top = np.floor(foot - high * np.clip(1 - np.abs(u) ** 2.4, 0, 1) ** 0.6 - 0.9 * (vn(XX, 0 * XX, 3.1, seed) > 0.62) * (np.abs(u) < 0.7) + 0.5)
    on = (np.abs(u) < 1) & (YY >= top) & (YY <= foot)
    lit = np.select([u < -0.45, u < 0.05, u < 0.5], [1.8, 0.9, -0.6], -1.9)
    v = (YY - top) / np.maximum(foot - top, 1)
    s = step + lit - 1.3 * v + 0.8 * ((YY == top) & (u < 0.2)) + 0.8 * (vn(XX, YY * 1.3, 1.7, seed + 3) > 0.66) - 0.8 * (vn(XX, YY * 1.3, 1.7, seed + 3) < 0.28)
    T.put(on, 'nu_tundra', whole(np.clip(s, 0.8, 7.6), 1))


def pool(T, rows, p=0, seed=2, tones=(7.0, 4.0), shiver=0.0, banks=True):
    """A small still pool laid by hand, row by row from its far bank: (row, first column, last column). It holds the sky in level bands, pale at the far side and blue near us; a dark bank over it, a broken wet lip below.
    shiver: 0 still, 1 the most: the bands break into short level pieces, each half a ramp step or so up or down."""
    y0, y1 = rows[0][0], rows[-1][0]
    for y, a, b in rows:
        here = (YY == y) & (XX >= a) & (XX <= b)
        if not banks:                                                     # only where the water still shows
            here &= T.name == T.index('nu_cotton_pool')
        s = tones[0] + (tones[1] - tones[0]) * (y - y0) / max(1, y1 - y0)
        n = vn(XX / 3.2 + 0.37 * y, 0 * XX + 2.0 * y, 1.0, seed)
        T.put(here, 'nu_cotton_pool', whole(s + 0.8 * (n > 0.70) + shiver * np.where((np.floor(XX / 2.0) + y + p) % 3 == 0, 1.2, -0.5), 2))
    if not banks:
        return
    for x in range(rows[0][1] - 1, rows[0][2] + 2):
        T.dot(x, y0 - 1, 'nu_tundra', 1.2 + 0.8 * (float(_hash(float(x // 2), float(y0), seed)) > 0.6))
    for (y, a, b), (_, c, d) in zip(rows, rows[1:] + ((y1 + 1, 99, -1),)):
        for x in range(a, b + 1):
            if not c <= x <= d and float(_hash(float(x // 3), float(y), seed + 1)) > 0.35:
                T.dot(x, y + 1, 'nu_tundra', 6.6)


def fleck(T, x, y, size, light=0.0):
    """Cotton grass far off: one white head (size 1), two px (2) or a small head with its shade (3)."""
    for i, j, s in (((0, 0, 8.4),), ((0, 0, 8.6), (1, 0, 6.6)), ((0, 0, 9.0), (1, 0, 8.0), (1, 1, 4.6), (2, 1, 5.4)))[size - 1]:
        T.dot(x + i, y + j, 'nu_cotton', s + light)


# ---- the near cotton grass

# heads: the strands of silk of each, from the sunny side round to the lee: (angle they leave the stem at, in degrees, 0 to the right and 90 up; length in px). Unlike heads: a full one, a hanging one, a long plume, a small one and a wisp.
HEADS = {
    'broad': ((200, 2.4), (172, 3.2), (148, 3.6), (124, 4.2), (102, 4.2), (80, 4.8), (60, 5.2), (42, 6.0), (24, 5.8), (6, 6.8), (-12, 6.0), (-32, 6.8), (-54, 5.2)),
    'tall': ((190, 2.2), (158, 2.8), (130, 3.8), (104, 4.6), (84, 4.6), (62, 5.2), (42, 5.2), (22, 5.8), (2, 5.8), (-20, 6.6), (-42, 6.8), (-64, 7.2)),
    'plume': ((180, 2.0), (146, 2.8), (116, 3.6), (88, 4.0), (64, 4.4), (42, 5.6), (22, 6.4), (2, 7.4), (-20, 6.2), (-44, 5.0)),
    'small': ((185, 1.8), (148, 2.4), (112, 3.0), (80, 3.4), (50, 4.0), (22, 4.8), (-6, 4.8), (-34, 5.0)),
    'wisp': ((170, 1.4), (120, 2.2), (78, 2.8), (42, 3.4), (10, 4.4), (-24, 4.2)),
}
# the poses: (degrees the silk is blown over, sideways pull, droop, columns and rows the top of the stem moves)
POSES = ((0, 0.9, 2.4, 0, 0), (22, 2.8, 2.0, 1, 0), (44, 5.0, 1.8, 2, 1))


def silk(kind, pose):
    """One head in one pose as {(column, row): step of nu_cotton} about the place where it leaves the stem: each strand rises, bends over with the wind and droops, the sunny ones cream and the lee ones lilac, so the head is streaky and ends in loose threads of unlike length."""
    strands = HEADS[kind]
    over, pull, sag, _, _ = POSES[pose]
    out = {}
    for k in range(len(strands) - 1, -1, -1):
        a, long = strands[k]
        a = math.radians(a - over * (a + 40) / 120.0)
        q = long / 7.0
        for i in range(25):
            t = i / 24
            x = long * 0.82 * t * math.cos(a) + pull * q * t * t
            y = -long * 0.82 * t * math.sin(a) + sag * q * t * t
            tone = 9.6 - 4.8 * (k / (len(strands) - 1)) ** 2.2 - 1.7 * (k % 3 == 2) - 2.0 * max(0, t - 0.6)
            out[(math.floor(x + 0.5), math.floor(y + 0.5))] = tone
    for x in range(-6, 14):                                               # no pinholes
        for y in range(-8, 10):
            if (x, y) not in out and all(q in out for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))):
                out[(x, y)] = out[(x, y - 1)] - 1.0
    return out


def tuft(T, kind, x, y, foot, lean=0.0, pose=0, light=0.0, stem=5.8):
    """One near cotton grass: the silk leaves its stem at (x, y) when at rest; the thin straight stem runs to the row `foot`, `lean` columns to the left of x there; pose: 0 at rest, 1 nodding, 2 bowed."""
    dx, dy = POSES[pose][3:]
    for r in range(y + dy, min(foot, N - 1) + 1):
        u = (foot - r) / max(1, foot - y)
        c = math.floor(x - lean * (1 - u) + dx * u ** 2.2 + 0.5)
        if 0 < c <= N and T.names[T.name[r, c - 1]] == 'nu_tundra':         # a deep green edge, so that no light streak of ground crosses the stem
            T.step[r, c - 1] = min(T.step[r, c - 1], 2.0)
        T.dot(c, r, 'nu_tundra', stem - 1.6 * (r > foot - 4))
    head = silk(kind, pose)
    low = y + dy + max(j for i, j in head if i == 0)
    T.dot(x + dx, low + 1, 'nu_fur', 3.4)                                  # the brown scales under the silk
    T.dot(x + dx, low + 2, 'nu_fur', 4.4)
    for (i, j), s in sorted(head.items()):
        T.dot(x + dx + i, y + dy + j, 'nu_cotton', whole(s + light, 1))


def blades(T, seed=4, top=54, n=30):
    """Dark sedge at our feet: single upright blades of unlike height in two tones, over a deep green ground; none is pale enough to compete with the silk."""
    for i in range(n):
        x = int(N * (i + float(_hash(float(i), 1.0, seed))) / n)
        tall = 3 + int(7 * float(_hash(float(i), 2.0, seed)))
        lean = 1 if float(_hash(float(i), 3.0, seed)) > 0.5 else 0
        s = (1.0, 2.4, 4.6)[int(3 * float(_hash(float(i), 4.0, seed)))]
        for j in range(tall):
            if N - 1 - j >= top:
                T.dot(x + (lean if j > tall * 0.55 else 0), N - 1 - j, 'nu_tundra', s)


# ---- the owl. W .. : letters j .. s are steps 0 .. 9 of nu_cotton_owl; Y the yellow eye, K the dark lid and bill.

OWL_BODY = {
    'art': [
        '.rssssqp..',
        'rsssssrqpn',
        'rsnnssnqom',
        'ssssssrqom',
        'rnnssnnqnl',
        'rssssssqnl',
        '.ssnnsqpnl',
        '.rsssssomm',
        '..rssqp.ml',
        '...pp...l.'],
    'face': [
        '.rsssqp..',
        'rssssrqpn',
        'rnnssnqom',
        'ssssssqnl',
        'rssnnsqnl',
        '.ssssspnl',
        '.rnnsqoml',
        '..rsqp.l.'],
}
# each way of holding the head: facing us, half turned to the wind, looking along it, and with the lids half down
OWL_HEAD = {
    'front': ['..rss...', '.rsssrq.', 'rskskrp.', 'rqYsYqp.', 'rrsKsqo.'],
    'half': ['..rss...', '.rsssrq.', 'rkssksp.', 'qYssYqp.', 'rsKssqo.'],
    'side': ['..rss...', '.rsssrq.', 'rsksrqp.', 'rqYssop.', 'rKrsoqo.'],
    'lids': ['..rss...', '.rsssrq.', 'rskskrp.', 'rqhshqp.', 'rrsKsqo.'],
}


def owl(T, size, x, foot, head='front'):
    """The snowy owl sitting upright, its body turned a little to our right: an egg-shaped white body with faint grey bars, the folded wing in lilac on the shaded side, a round head with no ear tufts. x: its left column; foot: its last row."""
    ink = inks('nu_cotton_owl', 0.0, Y=('nu_gold', 5.0), h=('nu_gold', 2.6), K=('nu_cliff', 0.6))
    body, face = OWL_BODY[size], OWL_HEAD[head]
    T.sprite(body, x, foot, ink)
    T.sprite(face, x + 1, foot - len(body), ink)
    for i, ch in enumerate('m.nlm.nl.m' if size == 'art' else 'm.nl.mn.l'):                                   # sedge in front of its feet
        if ch != '.':
            T.dot(x + i, foot, 'nu_tundra', 'jklmnopqrs'.index(ch) + 1.0)


# ---- the picture

PLAN = {
    True: dict(
        sky=[(0, 0.75), (5, 2.5), (10, 5.0), (15, 6.5), (21, 8.5)], glow=(-4, 15, 24, 1.4, 0.6),
        mountains=(
            dict(top=((17, 22), (20, 17), (24, 13.4), (28, 12.4), (39, 12), (43, 13.6), (47, 18), (52, 22)), foot=22, rock=4.6, light=0.8, seed=6,
                 faces=((((17, 22), (21, 16), (24, 13), (26, 13), (25, 22)), 5.6), (((31, 12), (34, 12), (36, 22), (30, 22)), 5.4), (((39, 12), (43, 13), (53, 22), (41, 22), (38, 16)), 3.6)),
                 cap=(((22, 14.4), (25, 12), (30, 10.4), (36, 10), (41, 11.4), (44, 14)), ((22, 14.6), (25, 13.6), (28, 14), (31, 13), (34, 15.6), (36, 13.4), (40, 14), (44, 14.4)), 36)),
            dict(top=((-2, 7), (7, 7), (13, 8), (17, 10.4), (20, 14), (25, 18), (31, 20.6), (36, 22)), foot=22, rock=3.4, seed=3,
                 faces=((((-2, 7), (5, 7), (3, 15), (6, 22), (-2, 22)), 5.2), (((9, 8), (12, 8), (12, 15), (15, 22), (9, 22), (8, 14)), 5.0), (((14, 8), (17, 10), (20, 14), (25, 18), (36, 22), (19, 22), (16, 15)), 2.2)),
                 cap=(((-2, 4.6), (4, 4.4), (9, 5), (14, 7), (18, 10.6)), ((-2, 9), (3, 8.4), (5, 11), (7, 14), (8, 9.4), (13, 10), (18, 11)), 11)),
            dict(top=((37, 22), (43, 18.4), (47, 15), (50, 11), (53, 9), (60, 8), (66, 8)), foot=22, rock=3.4, seed=9,
                 faces=((((37, 22), (43, 18), (47, 15), (50, 11), (53, 9), (54, 15), (50, 22)), 6.0), (((55, 9), (58, 8), (58, 15), (61, 22), (55, 22), (56, 15)), 5.4), (((60, 8), (66, 8), (66, 22), (62, 22), (60, 15)), 2.8)),
                 cap=(((50, 11), (53, 7.4), (57, 5.8), (62, 5), (66, 5)), ((50, 11), (53, 10.4), (56, 10), (58, 14.4), (60, 15), (61, 10.4), (66, 10.6)), 60)),
        ),
        swells=(dict(crest=((-2, 22), (10, 21), (24, 22.6), (40, 21.4), (54, 22.4), (66, 21)), steps=(4.8, 3.2), deep=5, seed=3, grain=0.6),
                dict(crest=((-2, 27), (12, 28.6), (26, 27), (44, 25.4), (66, 28)), steps=(4.0, 1.9), deep=11, seed=8, grain=1.0),
                dict(crest=((-2, 39), (14, 37.6), (30, 41), (48, 42.6), (66, 40)), steps=(3.2, 1.0), deep=13, seed=12, grain=1.5)),
        hummocks=((9, 27, 6, 2.6, 5.2, 2, 5), (27, 26, 5, 2.2, 5.0, 5, 4), (57, 27, 5, 2.4, 5.2, 7, 4), (20, 36, 7, 3.6, 5.0, 4, 8), (59, 37, 6, 3.4, 5.0, 8, 4), (42, 41, 11, 5.4, 5.2, 11, 10), (6, 47, 8, 4, 4.4, 14, 8), (30, 53, 9, 4, 4.0, 16, 9)),
        pools=(((24, 14, 22), (25, 12, 25), (26, 16, 23)), ((31, 0, 9), (32, 0, 13), (33, 0, 15), (34, 2, 12)), ((45, 45, 56), (46, 41, 61), (47, 43, 63), (48, 48, 63), (49, 53, 60))),
        drifts=((6, 23.6, 6, 1.0, 1, 2.4), (34, 23.8, 7, 1.0, 1, 2.4), (56, 24.4, 6, 1.0, 1, 2.6), (30, 30.4, 6, 1.8, 2, 3.4), (57, 31.5, 6, 1.8, 2, 3.4)),
        gold=((3, 29), (4, 29), (24, 35), (25, 35), (53, 35), (54, 34), (13, 37), (14, 37)),
        owl=('art', 38, 37),
        tufts=(('wisp', 31, 42, 60, 1), ('small', 18, 39, 63, 1), ('small', 57, 43, 66, -1), ('plume', 45, 48, 68, 1), ('tall', 5, 41, 70, 1), ('small', 37, 58, 72, 0), ('broad', 22, 48, 72, 1), ('plume', 10, 54, 74, -1),
               ('broad', 54, 59, 78, -1), ('wisp', 1, 57, 78, 0)),
    ),
    # the face: the same land with a low horizon, so that the clock has plain sky; the two near mountains stand beside it
    False: dict(
        sky=[(0, 0.25), (5, 1.0), (20, 1.25), (25, 2.75), (28, 5.0), (31, 7.5), (34, 8.5)], glow=(-4, 31, 18, 1.0, 0.5),
        mountains=(
            dict(top=((15, 35), (20, 31), (24, 29.4), (28, 28.4), (39, 28), (43, 29.4), (47, 32), (52, 35)), foot=35, rock=4.6, light=0.8, seed=6,
                 faces=((((15, 35), (21, 30), (24, 28), (26, 28), (25, 35)), 5.6), (((31, 28), (34, 28), (36, 35), (30, 35)), 5.4), (((39, 28), (43, 29), (53, 35), (41, 35), (38, 31)), 3.6)),
                 cap=(((22, 29.6), (25, 27.6), (30, 26.4), (36, 26), (41, 27.2), (44, 29.6)), ((22, 29.6), (25, 29), (28, 29.2), (31, 28.4), (34, 30.6), (36, 29), (40, 29.2), (44, 29.6)), 36)),
            dict(top=((-2, 20), (6, 20), (11, 21), (15, 24.4), (19, 28), (24, 31.4), (30, 34), (34, 35)), foot=35, rock=3.4, seed=3,
                 faces=((((-2, 20), (4, 20), (2, 28), (5, 35), (-2, 35)), 5.2), (((8, 20), (11, 21), (11, 28), (14, 35), (8, 35), (7, 27)), 5.0), (((13, 21), (15, 24), (19, 28), (24, 31), (34, 35), (18, 35), (15, 28)), 2.2)),
                 cap=(((-2, 17.6), (4, 17.4), (8, 18), (12, 20), (15, 24)), ((-2, 22), (3, 21.4), (4, 24), (6, 27), (7, 22.4), (11, 23), (15, 24)), 9)),
            dict(top=((37, 35), (43, 32), (47, 29), (50, 25), (53, 23), (60, 22), (66, 22)), foot=35, rock=3.4, seed=9,
                 faces=((((37, 35), (43, 32), (47, 29), (50, 25), (53, 23), (54, 28), (50, 35)), 6.0), (((55, 23), (58, 22), (58, 28), (61, 35), (55, 35), (56, 28)), 5.4), (((60, 22), (66, 22), (66, 35), (62, 35), (60, 28)), 2.8)),
                 cap=(((50, 25), (53, 21.4), (57, 19.8), (62, 19), (66, 19)), ((50, 25), (53, 24.4), (56, 24), (58, 28), (60, 28.6), (61, 24.4), (66, 24.6)), 60)),
        ),
        swells=(dict(crest=((-2, 35), (10, 34), (24, 35.6), (40, 34.4), (54, 35.4), (66, 34)), steps=(4.8, 3.4), deep=4, seed=3, grain=0.6),
                dict(crest=((-2, 39), (12, 40), (26, 39), (44, 37.4), (66, 40)), steps=(3.6, 1.6), deep=9, seed=8, grain=0.9),
                dict(crest=((-2, 48), (14, 47), (30, 49.6), (48, 51), (66, 49)), steps=(3.2, 1.0), deep=9, seed=12, grain=1.4)),
        hummocks=((8, 39, 6, 2.4, 5.2, 2, 4), (28, 38, 5, 2.0, 5.0, 5, 4), (58, 39, 5, 2.2, 5.2, 7, 4), (22, 47, 7, 3.2, 5.0, 4, 8), (40, 50, 9, 4.6, 5.2, 11, 9), (6, 55, 8, 4, 4.2, 14, 8)),
        pools=(((37, 15, 22), (38, 12, 25), (39, 17, 23)), ((43, 0, 8), (44, 0, 12), (45, 1, 11)), ((52, 47, 57), (53, 43, 62), (54, 45, 63), (55, 52, 61))),
        drifts=((5, 36.6, 5, 0.8, 1, 2.4), (33, 36.6, 5, 0.8, 1, 2.4), (57, 37, 6, 0.8, 1, 2.6), (27, 42.6, 6, 1.6, 2, 3.4), (56, 43.4, 6, 1.6, 2, 3.4)),
        gold=((3, 41), (4, 41), (17, 42), (18, 42), (50, 46), (51, 45), (45, 50), (46, 50)),
        owl=('face', 37, 48),
        tufts=(('wisp', 32, 52, 68, 1), ('small', 20, 46, 68, 1), ('small', 58, 46, 70, -1), ('plume', 46, 54, 74, 1), ('tall', 5, 46, 74, 1), ('small', 38, 60, 78, 0), ('broad', 20, 57, 78, 1), ('plume', 7, 59, 80, -1), ('wisp', 60, 61, 80, 0)),
    ),
}


def drift(T, cx, cy, hx, hy, size, gap, seed):
    """A lens-shaped drift of far cotton grass: heads on a jittered lattice, none touching another."""
    taken = []
    for j in range(int(-hy), int(hy) + 1):
        x = cx - hx
        while x <= cx + hx:
            a, b = float(_hash(float(x), float(j), seed)), float(_hash(float(x), float(j), seed + 1))
            px, py = int(round(x + 1.6 * a)), int(round(cy + j * 1.4 + 0.8 * (b - 0.5)))
            if ((px - cx) / hx) ** 2 + ((py - cy) / (hy + 0.6)) ** 2 <= 1.1 and all(abs(px - q) > size + 1 or abs(py - r) > 2 for q, r in taken) and 0 <= px < N and T.names[T.name[min(py, N - 1), px]] == 'nu_tundra':
                taken.append((px, py))
            x += gap * (0.7 + 0.7 * b)
    for q, r in taken:
        fleck(T, q, r, size if float(_hash(float(q), float(r), seed + 2)) > 0.3 else max(1, size - 1), -0.8 * (size == 1))


def still(art):
    P = PLAN[art]
    T = Tones()
    sky(T, P['sky'], P['glow'])
    for m in P['mountains']:
        mountain(T, **m)
    for s in P['swells']:
        swell(T, **s)
    for x, foot, half, high, step, seed, shade in P['hummocks']:
        hummock(T, x, foot, half, high, step, seed, shade)
    for i, rows in enumerate(P['pools']):
        pool(T, rows, seed=2 + i)
    for i, d in enumerate(P['drifts']):
        drift(T, *d, seed=20 + i)
    for x, y in P['gold']:
        T.dot(x, y, 'nu_gold', 5.6)
    blades(T)
    uncross(T)
    return T


# ---- the story: one breath of wind, from the left to the right, once a loop

FRONT, PACE = 4.0, 4.6                                                   # the pose at which the wind reaches the left edge, and the columns it crosses in a pose
NOD = (1, 2, 2, 2, 1, 1)                                                 # the pose of a tuft from the moment the wind reaches it; then it is at rest again
LOOK = {6: 'half', 7: 'side', 8: 'side', 9: 'side', 10: 'side', 11: 'side', 12: 'half', 23: 'lids', 24: 'lids', 25: 'lids'}
THREADS = ((0, 2.2, -0.5), (3, 1.8, -0.9), (6, 2.0, -0.4), (8, 1.9, -0.8))  # silk that drifts off: which tuft in turn from the left, and the columns and rows it moves a pose


def since(p, x):
    """Poses since the wind reached the column x; below 0 before it comes."""
    return p - (FRONT + x / PACE)


def breeze(p):
    """The steps the passing wind adds to the green ground at each pixel: one soft ragged band, gone before the loop ends."""
    d = since(p, XX + 3.0 * vn(XX, YY * 1.6, 3.4, 6)) - 1.0
    return whole(1.0 * np.clip(np.cos(np.clip(d / 2.6, -1, 1) * math.pi / 2), 0, 1), 2)


def scene(art, p=0):
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(art)
    T = Tones()
    T.step, T.name, T.names = _STILL[art].step.copy(), _STILL[art].name.copy(), list(_STILL[art].names)
    for i, rows in enumerate(P['pools']):
        q = since(p, (rows[0][1] + rows[0][2]) / 2)
        pool(T, rows, p, seed=2 + i, shiver=float(np.interp(q, [-1, 1, 4, 8], [0, 1, 0.8, 0])), banks=False)
    here = []
    for kind, x, y, foot, lean in P['tufts']:
        q = math.floor(since(p, x))
        tuft(T, kind, x, y, foot, lean, NOD[q] if 0 <= q < len(NOD) else 0)
        here.append((x, y, q))
    here.sort()
    for i, right, up in THREADS:
        x, y, q = here[i]
        age = q - 2
        if 0 <= age < 8:
            a, b = math.floor(x + 8 + right * age + 0.5), math.floor(y + up * age + 0.9 * math.sin(age * 0.9 + i) + 0.5)
            for c, (u, v) in enumerate(((0, 0), (1, -1 if (age + i) % 4 < 2 else 0))[:2 if age < 5 else 1]):
                if 0 <= a + u < N and b + v > 27:
                    T.dot(a + u, b + v, 'nu_cotton', 8.0 - 0.7 * age - c)
    size, x, foot = P['owl']
    owl(T, size, x, foot, LOOK.get(p, 'front'))
    return T


def frame_at(p, art):
    im = np.zeros((N, N, 3))
    scene(art, p).lay(im, breeze(p), ('nu_tundra',))
    return im


_STILL = {}
_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cotton grass')


if __name__ == '__main__':
    skies = {'low sun': [(y, pk.shade('nu_day', s)) for y, s in PLAN[False]['sky'][1:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
