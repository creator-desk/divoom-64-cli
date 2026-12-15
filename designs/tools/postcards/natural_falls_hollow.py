"""natural-falls-hollow: Ozark Hollow, a deep green bowl in the foothills of northeastern Oklahoma, in late May.

The picture. We stand inside a round, shaded hollow of mossy rock. One slender white fall, 2 to 4 px wide, drops clear from the overhanging rim into a small dark green pool, a dim hollow behind it. The light is
all green: pale jade where the sky shows through the canopy, leaves from lit yellow-green to deep blue-green, three soft slanting shafts. On a dark mossy trunk at the right, close to us, rests a luna moth, pale mint
with long curving tails, a maroon front edge and one small eyespot on each wing. One person leans on the rail of a small wooden deck by the water. Four big ferns arch in the foreground.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The fall slides in whole steps, 2 px a pose, and repeats every 8 poses; the mist at its foot breathes once. A drop swells at the tip of a
fern frond and falls, and the frond nods. The moth half closes its wings, opens them, walks 2 px up the trunk and back. One shaft of light brightens and dims.

The face. The glowing gap in the canopy lies behind the clock and the date; the rim, the fall, the pool and the moth, drawn again at a smaller size, lie below. Nothing at x 10-54 above row 28 changes.

The series' shared ramps and the painting helpers are copies of those in tallgrass_bison.py, `leaves` is from turner_falls.py and the plates of `trunk` follow `giant` in cathedral_grove.py. New here: `bowl` (a rock
wall bending round us, its beds bowed about the eye's level), `frond` (one fern frond with separate leaflets), `puffs` (mist as steps of one ramp) and MOTH.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'natural-falls-hollow'
FRAMES, SPEED = 48, 200
META = {"title": "Ozark Hollow", "category": "nature",
        "description": "A luna moth rests on a mossy trunk in a green hollow of the Ozark foothills in Oklahoma, where a thin waterfall drops into a "
                       "ferny pool. #oklahoma #lunamoth #pixelart"}
# the series' day pair, dark on pale: a prairie-green clock and an oxblood date
TEXT = ('#0B3A22', '#6A0E1C')

# The series' ramps used here (from tallgrass_bison.py), then this picture's own: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # moss and mossy rock: blue-black (0-1), dark moss (2-3), moss (4-5), gold-green (6-8), light through it (9-10)
    'ok_moss': pk.make_ramp(['#14263E', '#234A40', '#466E36', '#7E943A', '#BEBC54', '#F2EA94']),
    # woodland leaf and fern: blue shade (0-2), deep leaf (3-4), leaf (5-6), new leaf (7-8), lit edge (9-10)
    'ok_leaf': pk.make_ramp(['#0A263C', '#0F483C', '#1E7040', '#4C9C42', '#9EC850', '#ECEE98']),
    # a shaded pool under leaves: ink green (0-2), bottle green (3-4), jade (5-6), pale jade (7-8), foam (9-10)
    'ok_hollow_pool': pk.make_ramp(['#062A38', '#0A4848', '#17705C', '#4AA67C', '#A4D8A8', '#F0FADA']),
    # weathered wood, posts, bark: violet-brown (0-2), brown (3-4), grey-tan (5-6), silver board (7-8), cream (9-10)
    'ok_wood': pk.make_ramp(['#22183C', '#46304C', '#70504E', '#9C7A66', '#CEB08E', '#F8E6C0']),
    # the sky through the canopy: jade (0-3), pale jade (4-6), pale lime (7-8), near white (9-10); every step is safe behind the day pair
    'ok_hollow_glow': pk.make_ramp(['#8CC8A4', '#A2D4A8', '#BAE0AE', '#D2EAB6', '#E8F4C4', '#FAFBDC']),
    # rock in green light: blue-green dark (0-2), green-grey (3-4), olive stone (5-6), lit stone (7-8), pale edge (9-10)
    'ok_hollow_rock': pk.make_ramp(['#082434', '#123C42', '#2E5850', '#5E7A5A', '#A0A66E', '#E0DCA0']),
    # old bark in deep shade: ink (0-1), blue-brown (2-3), olive-brown (4-5), mossy tan (6-7), lit edge (8-10)
    'ok_hollow_bark': pk.make_ramp(['#0E1A2A', '#202C38', '#3E443E', '#6A6248', '#9C8E5E', '#DCCC8C']),
    # falling water and its mist in green light: deep teal (0-2), jade (3-5), pale jade (6-8), white (9-10)
    'ok_hollow_fall': pk.make_ramp(['#124C4C', '#2A7C6C', '#68B492', '#AEDCB8', '#E0F4DA', '#FFFFF2']),
    # a luna moth's wings: teal shade (0-2), mint shade (3-4), mint (5-6), pale mint (7-8), near white (9-10)
    'ok_luna': pk.make_ramp(['#1C5A5C', '#4A9C86', '#84CC9C', '#B4EAAC', '#DCF8C4', '#FBFFE8']),
    # the maroon front edge of its wings: wine (0-3), maroon (4-6), rose (7-10)
    'ok_luna_edge': pk.make_ramp(['#3A1030', '#6E1E40', '#A23C58', '#D07C84', '#F0BCB0']),
    # the visitor's jacket: rust (0-2), orange (3-5), amber (6-8), pale (9-10)
    'ok_hollow_coat': pk.make_ramp(['#7A2A2C', '#C84A24', '#F4802A', '#FFB048', '#FFE08C']),
    # skin in green shade: plum (0-2), brown (3-5), tan (6-8), lit (9-10)
    'ok_hollow_skin': pk.make_ramp(['#4A2438', '#7E443C', '#B0704C', '#DC9C6C', '#F6C496', '#FFE2BC']),
    # the visitor's jeans: navy (0-2), blue (3-5), pale (6-10)
    'ok_hollow_denim': pk.make_ramp(['#142050', '#2C4C8C', '#5484BC', '#9CC0DC']),
})
FINE = ('ok_hollow_glow',)            # laid in quarter steps; the others in half steps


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


def leaves(T, crowns, ramp='ok_leaf', seed=0):
    """A bank of foliage, far crowns first: (x, row, half width, half height, step). Each crown is a ragged heap of leaf clumps 2 to 3 px across, laid from its top down so that every clump's lit top covers the
    shaded foot of the one above; the crown is then shaded as one round form."""
    rnd = np.random.RandomState(seed)
    for cx, cy, rx, ry, step in crowns:
        tufts = []
        for j in np.arange(-1, 1.01, 2.1 / ry):
            for i in np.arange(-1, 1.01, 2.6 / rx):
                u, v = i + rnd.uniform(-1, 1) / rx, j + rnd.uniform(-0.8, 0.8) / ry
                if u * u + v * v < 1:
                    tufts.append((v, u))
        for v, u in sorted(tufts):
            r, a, b = rnd.uniform(1.5, 2.5), cx + u * rx, cy + v * ry
            x, y = (XX - a) / (1.25 * r), (YY - b) / r
            on = x * x + y * y < 1
            form = step - 1.3 * u - 1.5 * v + rnd.uniform(-0.6, 0.6)
            s = form + np.where(-0.6 * x - y > 0.35, 1.5, np.where(-0.6 * x - y > -0.4, 0, -1.4))
            T.put(on, ramp, whole(np.clip(s, 0.3, 9.4)))


# ---- the hollow

def bowl(T, P):
    """The rock wall of the hollow, seen from inside it. Its beds are level rings about us, so on the panel they bow down toward the farthest point, more the higher they lie above the eye. A lit, mossy overhang hangs
    over a dim hollow."""
    rim, hem, eye = curve(P['rim'], XX), curve(P['hem'], XX), P['eye']
    rag = np.round(1.6 * (vn(XX, 0 * XX, 1.6, 4) - 0.5))
    on = (YY >= rim) & (YY < P['water'])
    v = (eye - YY) / np.maximum(1, eye - rim)                    # 1 at the rim, 0 at the eye's level: one value along one bed
    tall = eye - min(r for _, r in P['rim'])
    bed = np.floor(v * tall / 5.0 + 0.6 * (vn(XX, YY, 7, 11) - 0.5))
    col = np.floor((XX + 2.6 * _hash(bed, 3, 5) + 1.2 * (vn(XX, YY, 3, 12) - 0.5)) / (3.6 + 2.6 * _hash(bed, 4, 6)))
    tone = _hash(col, bed, 21)
    below = np.roll(bed, -1, 0) != bed                           # the last row of each bed
    side = np.roll(col, 1, 1) != col
    s = 1.0 + 1.3 * (tone > 0.6) - 0.7 * below + P['dim'] * np.clip((YY - hem) / 22, 0, 1)
    T.put(on, 'ok_hollow_rock', whole(np.clip(s, 0.2, 4)))
    up = on & (YY < hem + rag)
    deep = np.clip((YY - rim) / np.maximum(1, hem - rim), 0, 1)
    s = 5.6 + 2.2 * (tone - 0.5) - 2.6 * deep - 1.2 * below - 0.8 * side - 0.045 * np.abs(XX - P['fall'][0])
    T.put(up, 'ok_hollow_rock', whole(np.clip(s, 1, 8)))
    mossy = up & (deep + 0.5 * (vn(XX, YY, 3, 14) - 0.5) < 0.42)
    T.put(mossy, 'ok_moss', whole(np.clip(6.8 - 5 * deep + 2.4 * (vn(XX, YY, 1.8, 15) - 0.5), 1.5, 8)))


def trunk(T, left, seed, plate, long, tone):
    """The near trunk, running off the right and top edges: long dark plates of bark between wandering furrows, moss and a lit edge on the left, where the light is."""
    rnd = np.random.RandomState(seed)
    edges = np.cumsum(rnd.uniform(0.7, 1.4, 16) * plate)
    breaks = [np.cumsum(rnd.uniform(0.6, 1.4, 30) * long) - rnd.uniform(0, long) for _ in range(17)]
    tones = rnd.uniform(-1, 1, (17, 32))
    for y in range(N):
        a = int(round(float(curve(left, y)) + 1.8 * (float(vn(0, y, 5, seed + 6)) - 0.5)))
        for i in range(max(0, a), N):
            u = i - a + 1.6 * (float(vn(0, y, 9, seed)) - 0.5)
            n = int(np.searchsorted(edges, u))
            m = int(np.searchsorted(breaks[n], y + 0.6 * (i - a) * (1 if n % 2 else -1)))
            furrow = n > 0 and u - 1 < edges[n - 1]
            s = tone + 1.0 * tones[n, m] - 0.05 * (i - a) - (1.5 if furrow else 0)
            name = 'ok_hollow_bark'
            if i - a < 0.4 + 4.6 * float(vn(0, y, 4, seed + 1)):
                name, s = 'ok_moss', 5.2 - 0.9 * (i - a) + 1.8 * (float(vn(i, y, 1.6, seed + 3)) - 0.5)
            elif float(vn(i, y * 0.6, 4, seed + 4)) > 0.72:
                name, s = 'ok_moss', 2.4 + 0.8 * tones[n, m] - (0.8 if furrow else 0)
            T.dot(i, y, name, round(max(0.3, s)))


def frond(T, pts, long, tone, tip=(0, 0), ramp='ok_leaf'):
    """One fern frond. pts: its rib by hand, crown to tip (x, row); long: the longest leaflet. Separate leaflets leave both sides of the rib, leaning toward the tip, lit above and shaded below, over a dark line that parts
    the frond from what is behind it. tip: how far the tip has moved (columns, rows)."""
    P = np.array(pts, float)
    at = np.concatenate([[0], np.cumsum(np.hypot(np.diff(P[:, 0]), np.diff(P[:, 1])))])
    n = at[-1]
    s = np.arange(0, n, 0.25)
    bend = (s / n) ** 3
    x, y = curve(list(zip(at, P[:, 0])), s) + tip[0] * bend, curve(list(zip(at, P[:, 1])), s) + tip[1] * bend
    dx, dy = np.gradient(x), np.gradient(y)
    h = np.hypot(dx, dy)
    dx, dy = dx / h, dy / h
    marks = []
    for k, d in enumerate(np.arange(2.0, n - 0.5, 2.0)):
        i = int(d / 0.25)
        t = d / n
        size = long * min(1, 0.45 + t * 2.4) * (1 - t) ** 0.6
        for side in (-1, 1):
            a, b = -dy[i] * side + 0.85 * dx[i], dx[i] * side + 0.85 * dy[i]
            g = math.hypot(a, b)
            a, b = a / g, b / g
            over = b < 0 or (abs(b) < 0.2 and side < 0)
            for q in np.arange(0.6, size + 0.01, 0.5):
                marks.append((x[i] + a * q, y[i] + b * q + 0.03 * q * q, tone + (0.8 if over else -0.9) + 0.5 * (q > size * 0.6)))
    for a, b, _ in marks:
        T.dot(a, b + 1, ramp, 0.7)
    for a, b, c in marks:
        T.dot(a, b, ramp, round(c))
    for i in range(len(s)):
        T.dot(x[i], y[i], ramp, round(tone + 1.8 + 0.6 * s[i] / n))
    return x[-1], y[-1]


def stones(T, rows):
    """Wet stones: (x, row, half width, half height, step), each a rounded block with a lit top and a dark foot."""
    for i, (a, b, w, h, st) in enumerate(rows):
        u, v = (XX - a) / w, (YY - b) / h
        on = np.abs(u) ** 2.4 + np.abs(v) ** 2.4 < 1
        T.put(on, 'ok_hollow_rock', whole(np.clip(st + np.where(-0.5 * u - v > 0.45, 1.8, np.where(-0.5 * u - v > -0.3, 0, -1.8)), 0.5, 8.6)))


def deck(T, P):
    """A small plain deck on posts at the pool's left side: boards seen a little from above, one rail, and posts that stop under it."""
    x1, y = P['deck']
    for px in P['legs']:
        for yy in range(y + 2, y + 6):
            T.dot(px, yy, 'ok_wood', 2.0)
    T.put((XX <= x1 + 1) & (YY == y - 1), 'ok_wood', 6.0)
    T.put((XX <= x1 + 1) & (YY == y), 'ok_wood', 7.4)
    T.put((XX <= x1 + 1) & (YY == y + 1), 'ok_wood', 3.4)


def rail(T, P):
    x1, y = P['deck']
    for px in P['posts']:
        for yy in range(y - 4, y):
            T.dot(px, yy, 'ok_wood', 4.6)
    T.put((XX <= x1) & (YY == y - 5), 'ok_wood', 7.8)


# ---- what is alive

PERSON = ['.hh.',
          'hhs.',
          '.cc.',
          'kccs',
          'kc..',
          'kc..',
          'nn..',
          'n.n.']
PERSON_INK = dict(h=('ok_wood', 3.0), s=('ok_hollow_skin', 8.2), c=('ok_hollow_coat', 6.2), k=('ok_hollow_coat', 4.2), n=('ok_hollow_denim', 3.2))

# the luna moth, head up and tilted a little, its right wings a row higher; wings flat, half lifted and lifted. F f fore wings, H h hind wings (left, right), d the shade that parts them, g a pale edge, T t the deeper ends of
# the tails, m maroon, e w an eyespot that hangs from the edge, b body, c head, a feelers
MOTH = {
    0: ['............a............',
        '........a..a..mmmm.......',
        '...mmmm..a..mmffefmm.....',
        '.mmFeFFmm.cmffffwffmm....',
        'mmFFwFFFFmbfffffffffm....',
        '.mFFFFFFFFFbfffffffffm...',
        '.mFFFFFFFFFbdffffffffg...',
        '.gFFFFFFFFdbhddfffffgg...',
        '.ggFFFFFddHbhhhddfgg.....',
        '...ggFddHHHbhhhhd........',
        '......dHHHHbhhhhhh.......',
        '.....HHHHHHbhhhhhhh......',
        '....HHHHHHHbhhhhhhg......',
        '....gHHHHHHbhhhhhg.......',
        '......gHHHHHbhhhhg.......',
        '.......gHHHHbhhhg........',
        '........gHHHbhhh.........',
        '.........HHH..hh.........',
        '.........HH...hh.........',
        '........HH.....hh........',
        '........HH......t........',
        '.......TT.......t........',
        '.......T........t........',
        '.......T.......t.........',
        '........T......t.........',
        '........T................'],
    1: ['............a............',
        '........a..a..mmmm.......',
        '...mmmm..a..mmffefm......',
        '..mFeFFmm.cmffffwfmm.....',
        '.mmFwFFFFmbffffffffm.....',
        '..mFFFFFFFFbffffffffm....',
        '..mFFFFFFFFbdfffffffg....',
        '..gFFFFFFFdbhddffffgg....',
        '..ggFFFFddHbhhhddfg......',
        '....gFddHHHbhhhhd........',
        '......dHHHHbhhhhhh.......',
        '.....HHHHHHbhhhhhhh......',
        '....HHHHHHHbhhhhhhg......',
        '....gHHHHHHbhhhhhg.......',
        '......gHHHHHbhhhhg.......',
        '.......gHHHHbhhhg........',
        '........gHHHbhhh.........',
        '.........HHH..hh.........',
        '.........HH...hh.........',
        '........HH.....hh........',
        '........HH......t........',
        '.......TT.......t........',
        '.......T........t........',
        '.......T.......t.........',
        '........T......t.........',
        '........T................'],
    2: ['............a............',
        '........a..a..mm.........',
        '.....mm..a..mmfem........',
        '....meFmm.cmfffwmm.......',
        '...mmwFFFmbffffffm.......',
        '....mFFFFFFbffffffm......',
        '....mFFFFFFbdfffffg......',
        '....gFFFFFdbhddffgg......',
        '....ggFFddHbhhhdf........',
        '......FdHHHbhhhd.........',
        '.......dHHHbhhhhh........',
        '......HHHHHbhhhhh........',
        '......HHHHHbhhhhh........',
        '......HHHHHbhhhhg........',
        '.......gHHHHbhhhg........',
        '........gHHHbhhh.........',
        '.........HHHbhhh.........',
        '.........HHH..hh.........',
        '.........HH...hh.........',
        '........HH.....hh........',
        '........HH......t........',
        '.......TT.......t........',
        '.......T........t........',
        '.......T.......t.........',
        '........T......t.........',
        '........T................'],
}
MOTH_SMALL = {
    0: ['.........a.......',
        '.....a..a.mmm....',
        '..mmm.a.mmfefmm..',
        '.mmFeFmmcfffwffm.',
        '.mFFwFFFbffffffm.',
        '.mFFFFFFbdfffffg.',
        '.gFFFFFdbhddfffg.',
        '.gFFFddHbhhhddg..',
        '..gddHHHbhhh.....',
        '.....HHHbhhhhhg..',
        '..gHHHHHbhhhhg...',
        '...gHHHHbhhhg....',
        '....gHHHbhhh.....',
        '.....HHH..hh.....',
        '.....HH...hh.....',
        '....HH.....t.....',
        '....TT.....t.....',
        '....T.....t......',
        '....T.....t......',
        '.....T...........',
        '.....T...........'],
    1: ['.........a.......',
        '.....a..a.mmm....',
        '..mmm.a.mmfefm...',
        '..mFeFmmcfffwfm..',
        '..mFwFFFbfffffm..',
        '..mFFFFFbdffffg..',
        '..gFFFFdbhddffg..',
        '..gFFddHbhhhdd...',
        '...ddHHHbhhh.....',
        '.....HHHbhhhhh...',
        '...HHHHHbhhhhg...',
        '...gHHHHbhhhg....',
        '....gHHHbhhh.....',
        '.....HHH..hh.....',
        '.....HH...hh.....',
        '....HH.....t.....',
        '....TT.....t.....',
        '....T.....t......',
        '....T.....t......',
        '.....T...........',
        '.....T...........'],
    2: ['.........a.......',
        '.....a..a.mm.....',
        '...mm.a.mmefm....',
        '...mFemmcffwfm...',
        '...mFwFFbffffm...',
        '...mFFFFbdfffg...',
        '...gFFFdbhdffg...',
        '...gFFdHbhhdd....',
        '....ddHHbhh......',
        '......HHbhhhh....',
        '....HHHHbhhhg....',
        '....gHHHbhhg.....',
        '.....gHHbhh......',
        '......HH..hh.....',
        '.....HH...hh.....',
        '....HH.....t.....',
        '....TT.....t.....',
        '....T.....t......',
        '....T.....t......',
        '.....T...........',
        '.....T...........'],
}
MOTH_INK = dict(F=('ok_luna', 7.0), f=('ok_luna', 6.0), H=('ok_luna', 5.2), h=('ok_luna', 4.4), T=('ok_luna', 3.4), t=('ok_luna', 3.0), d=('ok_luna', 2.0), g=('ok_luna', 8.4),
                m=('ok_luna_edge', 4.6), e=('ok_luna_edge', 2.4), w=('ok_luna', 10), b=('ok_luna', 10), c=('ok_luna', 10), a=('ok_moss', 8.2))
WINGS = {6: 1, 7: 1, 8: 2, 9: 2, 10: 2, 11: 1, 12: 1}                       # pose of the loop: wings; flat otherwise
CLIMB = {17: 1, 18: 1, 19: 2, 20: 2, 21: 2, 22: 2, 23: 2, 24: 2, 25: 1, 26: 1}      # rows up the trunk
NOD = {20: 1, 21: 1, 22: 1, 23: -2, 24: -1, 25: 1, 26: 0}                       # rows the wet frond's tip hangs lower
DROP = {23: 2, 24: 5, 25: 10}                                               # rows below the tip


def moth(T, P, p):
    x, y = P['moth']
    rows = P['sprites'][WINGS.get(p, 0)]
    T.sprite(rows, x, y - CLIMB.get(p, 0) + len(rows) - 1, MOTH_INK)


PLAN = {
    True: dict(
        glow=[(0, 2.5), (6, 4.5), (14, 7), (20, 7)], eye=45, water=46, dim=1.6,
        rim=[(-1, 2), (6, 4.4), (12, 7.6), (18, 10), (24, 12.4), (31, 14.6), (37, 14.4), (46, 12), (64, 6)],
        hem=[(-1, 20), (6, 21), (13, 23), (19, 23.4), (28, 22.6), (36, 23), (46, 22), (64, 20)],
        fall=(21, 15, 47), wide=[(15, 1.6), (24, 2.0), (36, 2.6), (47, 3.4)],
        far=[(2, 3, 6, 4, 4.4), (11, 6.4, 4, 2.4, 6.2), (40, 12.2, 3.4, 2, 6.4)],
        near=[(0, 0, 10, 5.4, 2.4), (12, -1, 7, 4, 3.6), (22, -2, 5, 4.4, 4.4), (31, -2.6, 8, 4, 3.6), (41, -1, 7, 5.4, 2.8), (-1, 11, 6, 5.4, 3.0), (15.6, 11.6, 4.6, 2.0, 4.2), (26, 13.6, 4, 1.5, 5.4)],
        banks=[(2, 31, 8, 8, 3.0), (8, 38, 7, 6, 4.2), (2, 40, 9, 7, 2.6), (14, 42.5, 3.6, 3.4, 4.6), (37, 32, 7, 6, 2.6), (32, 40, 6, 5.4, 3.8), (41, 42, 7, 6, 2.8)],
        stones=[(31.4, 48.2, 3.4, 2.4, 6.0), (36.6, 50, 3.2, 2.4, 5.0), (29.4, 51.4, 2.0, 1.5, 6.2), (16.2, 50.8, 2.0, 1.5, 5.4)],
        sun=(58, -30), shafts=[(5, 3.4, 1.2, 3.4, None), (17.5, 2.6, 1.2, 3.0, None), (33.5, 3.6, 1.2, 2.5, 13)], land=46, shade_from=-99,
        deck=(13, 47), legs=(3, 11), posts=(1, 5, 9, 13), person=(7, 45),
        trunk=[(-1, 43.4), (12, 42.4), (30, 41.6), (44, 41), (54, 39), (64, 34)], plate=3.4, long=12.0, bark=3.4,
        moth=(41, 13), sprites=MOTH,
        ferns=[([(34, 68), (36, 61), (41, 56), (47, 55), (53, 58.6)], 5.2, 4.2), ([(7, 68), (6, 61), (3, 56.6), (-3, 56)], 4.2, 3.6), ([(9, 68), (13, 60), (19, 55), (25.6, 54.6), (31, 58)], 5.6, 5.8),
               ([(51, 68), (54, 62), (58, 59), (65, 59.6)], 4.8, 5.0)], wet=2),
    False: dict(
        glow=[(0, 2.5), (6, 3.5), (14, 4.75), (22, 6.0), (28, 7.0), (34, 7)], eye=52, water=52, dim=1.6,
        rim=[(-1, 8), (5, 13), (9, 19), (13, 24.4), (19, 26.6), (27, 28.6), (35, 30.4), (41, 30), (47, 28), (64, 22)],
        hem=[(-1, 30), (8, 33), (15, 35), (28, 35.6), (36, 35.6), (46, 34), (64, 32)],
        fall=(23, 31, 53), wide=[(31, 1.6), (36, 2.0), (45, 2.6), (53, 3.4)],
        far=[(3, 17, 7, 6, 4.6), (9, 25, 5, 4, 5.8), (46, 27, 4, 3, 5.0)],
        near=[(0, 0, 11, 5, 2.4), (14, -2, 8, 3.6, 3.4), (45, -2, 10, 4, 3.2), (21, -2.6, 5, 4, 4.2), (37, -3, 5, 4, 4.0), (-1, 9, 7, 7, 2.8), (4, 25, 4, 5, 3.6), (18, 28, 4.4, 1.6, 4.2), (28.6, 29.8, 3.8, 1.3, 5.2)],
        banks=[(1, 39, 7, 6, 3.0), (8, 44, 7, 5, 3.8), (15.6, 48.6, 4, 3.4, 4.6), (41, 41, 7, 5, 2.8), (35, 47.4, 6, 4.4, 3.8)],
        stones=[(33.4, 53.8, 3.2, 2.2, 6.0), (38.6, 55.2, 3.0, 2.2, 5.0), (18, 56, 2.0, 1.5, 5.4)],
        sun=(58, -14), shafts=[(7, 3.0, 1.2, 3.4, None), (19.5, 2.4, 1.2, 3.0, None), (36.5, 3.0, 1.2, 2.5, 13)], land=52, shade_from=29,
        deck=(14, 52), legs=(3, 12), posts=(2, 6, 10, 14), person=(8, 50),
        trunk=[(-1, 50), (12, 49.4), (24, 48.6), (32, 46.8), (40, 45.8), (52, 44.6), (64, 41)], plate=3.2, long=11.0, bark=3.4,
        moth=(46, 31), sprites=MOTH_SMALL,
        ferns=[([(34, 68), (36, 63), (41, 59.4), (46, 59), (51, 62)], 4.4, 4.2), ([(8, 67), (7, 61), (3, 57.6), (-3, 58)], 3.6, 3.6), ([(11, 68), (14, 63), (20, 58.6), (26.6, 58), (31.6, 60.6)], 4.8, 5.8),
               ([(51, 67), (54, 62), (58, 60), (65, 61)], 3.6, 5.0)], wet=2),
}
_STILL = {}


def still(art):
    """Everything that never moves and lies behind the fall."""
    if art not in _STILL:
        P, T = PLAN[art], Tones()
        T.put(YY < N, 'ok_hollow_glow', whole(np.interp(YY, *zip(*P['glow'])), 4))
        leaves(T, P['far'], seed=1)
        bowl(T, P)
        leaves(T, P['near'], seed=2)
        leaves(T, P['banks'], seed=3)
        _STILL[art] = T
    return _STILL[art]


def shafts(P, p):
    """The steps that the shafts of light add: each a soft band running out from one far sun. One of them swells once a loop."""
    sx, sy = P['sun']
    at = sx + (XX - sx) * (P['land'] - sy) / (YY - sy)
    out = np.zeros((N, N))
    for c, half, soft, power, phase in P['shafts']:
        band = ease((half + soft - np.abs(at - c)) / soft)
        if phase is not None:
            band = band * (0.55 + 0.75 * ease(0.5 + 0.5 * math.cos(2 * math.pi * (p - phase) / BEATS)))
        out = np.maximum(out, band * power)
    return out * ease((YY - P['shade_from']) / 6)


def pool(T, P, p):
    """The small dark pool: jade where the water lands, deep green near us, a broken pale mirror of the gap and a few level glints."""
    top, (fx, _, _) = P['water'], P['fall']
    d = YY - top
    off = np.abs(XX - fx) / 1.6
    s = 2.2 + 3.4 * np.clip(1 - np.hypot(off, d * 1.5) / 9, 0, 1) - 0.06 * d + 0.9 * (vn(XX * 0.25, YY, 1.3, 3) - 0.5)
    T.put(YY >= top, 'ok_hollow_pool', whole(np.clip(s, 1, 8), 2))
    for j, (y, x, n, up) in enumerate([(2, 5, 5, 1.8), (3, -9, 5, 1.6), (4, 1, 6, 2.2), (6, -6, 7, 1.8), (5, 9, 4, 1.4), (8, 0, 6, 1.6), (8, -13, 5, 1.2)]):
        u = 0.5 - 0.5 * math.cos(2 * math.pi * (p / BEATS - j * 0.37))
        on = (YY == top + y) & (XX >= fx + x) & (XX < fx + x + n)
        T.step[on] = np.clip(T.step[on] + up * (0.5 + 0.5 * round(2 * u) / 2), 0, 8)


# light and shade along a thread of the fall, 16 px, over and over
RUN = np.array([0, 0, 0, -1, -1, -2, -1, 0, 0, 0, 0, -1, -2, -2, -1, 0.0])


def fall(T, P, p):
    """The thin fall: 1 px threads, each with its own place in RUN, sliding 2 px a pose; its right edge feathers as it widens."""
    x, top, foot = P['fall']
    w = np.interp(YY, *zip(*P['wide']))
    col = XX - x
    on = (YY >= top) & (YY <= foot) & (col >= 0) & (col < w + 0.8 * (_hash(np.floor(YY / 3), col, 4) - 0.5))
    at = np.floor(YY - 2 * p + 16 * _hash(col, 2, 5)).astype(int) % 16
    base = np.select([col == 0, col == 1, col == 2], [9.8, 8.4, 7.4], 6.6)
    T.put(on, 'ok_hollow_fall', whole(np.clip(base + 0.9 * RUN[at], 4.5, 10)))


LUMAS = [float(np.dot(rgb(c), (0.299, 0.587, 0.114))) for c in pk.paint_kit.RAMPS['ok_hollow_fall']]


def puffs(T, P, p):
    """Fine mist at the foot of the fall: soft unlike puffs. Each pixel takes the step of the water's own ramp between the lightness of what lies behind and full mist, so it
    thins without turning grey."""
    x, _, foot = P['fall']
    u = 0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS)
    m = np.zeros((N, N))
    for dx, dy, rx, ry, st in ((1, 0.4, 4.4, 1.9, 0.9), (-4, 0, 5, 1.9, 0.5), (6, -0.4, 5, 2.2, 0.5), (-2, -3, 3.6, 2.6, 0.3), (4, -4.4, 3.4, 3, 0.24)):
        r = ((XX - x - dx) / rx) ** 2 + ((YY - foot - dy + 1.5 * u * (dy < 0)) / ry) ** 2
        m = np.maximum(m, st * np.clip(1.3 - r, 0, 1))
    m = m * (0.8 + 0.3 * u)
    on = (YY <= foot + 1.6) & (m > 0.1)
    im = np.zeros((N, N, 3))
    T.lay(im)
    under = np.interp(im @ np.array([0.299, 0.587, 0.114]), LUMAS, np.arange(11))     # the step of the mist's ramp that is as light as what lies behind
    m = np.clip(m, 0, 0.95)
    T.put(on, 'ok_hollow_fall', whole(under * (1 - m) + 9.2 * m, 2))


def frame_at(p, art):
    P, S, T = PLAN[art], still(art), Tones()
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    pool(T, P, p)
    beam = shafts(P, p) * np.where(YY >= P['water'], 0.35, 1)
    glow = T.index('ok_hollow_glow')
    T.step = np.where(T.name == glow, T.step, np.clip(T.step + beam, 0, 9.4))
    puffs(T, P, p)
    stones(T, P['stones'])
    fall(T, P, p)
    deck(T, P)
    x, y = P['person']
    T.sprite(PERSON, x, y, PERSON_INK)
    rail(T, P)
    trunk(T, P['trunk'], 5, P['plate'], P['long'], P['bark'])
    moth(T, P, p)
    for i, (pts, long, tone) in enumerate(P['ferns']):
        wet = i == P['wet']
        a, b = frond(T, pts, long, tone, (0, NOD.get(p, 0) if wet else 0))
        if wet and (p in DROP or 17 <= p < 23):
            T.dot(a, b + 1 + DROP.get(p, 0), 'ok_hollow_fall', 9.6)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'falls')


if __name__ == '__main__':
    skies = {'canopy glow': [(y, pk.shade('ok_hollow_glow', s)) for y, s in PLAN[False]['glow'][:5]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
