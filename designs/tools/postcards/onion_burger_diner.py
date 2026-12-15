"""onion-burger-diner: Onion Burger, a diner griddle at noon, for the Oklahoma series.

The picture. We sit at the counter of a small-town diner and look over a wide dark steel griddle with a bright worn edge. Five onion burgers fry on it, each at another stage: a raw patty under a heap
of thin pale onion, one under a soft golden bun, one under melting orange cheese, one that the spatula presses, and one just flipped, with its lacy crust of browned onion. The cook's forearm comes in
from the right in a plain blue sleeve. Behind runs a long window on a main street of old brick shopfronts with a pale parked car, its glass fogged by the steam. On the counter in front stand a napkin
holder, a finished burger on a plate and a red squeeze bottle. There is no name, number or writing anywhere.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, so 32 poses). Frame 0: the spatula rests on the middle burger. It presses down in three poses, juice jumps, steam swells.
It lifts, slides under the cheese burger beside it, raises it to look at the brown onions below, sets it down again and comes back. Nothing is turned over for good, so the food at the loop's end is
the food it began with.

The face. The same griddle lies lower; the window behind the clock is fogged pale and even, the street shows only at its two ends, and nothing at x 10-54 above row 28 changes.

How it is made. `patty`, `mound`, `slices`, `fringe`, `cheese` and `bun` build each burger up from a `Spot`, which can be squashed, raised and tilted, so a pressed or lifted burger is the same burger.
Onion is single 1 px arcs (`curl`), each with a darker pixel under it, on one ramp from brown through gold to white; the raw heap (`RAW`) and the served burger are drawn by hand. `arm` and `spatula`
are laid from the place of the hand and of the blade, and no step moves them more than 4 px, which keeps the loop inside the flash limit.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'onion-burger-diner'
FRAMES, SPEED = 48, 200
META = {"title": "Onion Burger", "category": "creative",
        "description": "Onion burgers hiss on a diner griddle at noon: a spatula presses one, cheese melts on the next, and steam fogs the window on "
                       "a small Oklahoma main street. #oklahoma #burger #pixelart"}
# the series' day pair (tallgrass_bison.py), dark on pale
TEXT = ('#0B3A22', '#6A0E1C')

pk.register_ramps({
    # the series' ramps (tallgrass_bison.py)
    # sunrise and day sky: slate blue (0-1), soft blue (2-3), lilac (4), peach (5-6), soft gold (7-8), pale gold (9-10)
    'ok_sky': pk.make_ramp(['#587CB2', '#8CAACE', '#C6C0D4', '#F6C0A6', '#FFD090', '#FFEEB8']),
    # mist and far hills: slate (0-2), lilac-blue (3-5), lilac (6), rose cream (7-8), cream (9-10)
    'ok_mist': pk.make_ramp(['#5670A0', '#7E90BE', '#AAB0D4', '#D2C8DE', '#F2DAD2', '#FFF0D8']),
    # blue-green pool: deep teal (0-2), teal (3-4), clear blue-green (5-6), pale jade (7-8), foam (9-10)
    'ok_pool': pk.make_ramp(['#0A2C44', '#0E5466', '#1C8888', '#52B8A4', '#A6DEC0', '#F2FADC']),
    # white-painted concrete, boards and paint: slate-blue shade (0-2), blue-grey (3-5), lilac-white (6), cream (7-10)
    'ok_white': pk.make_ramp(['#44548A', '#7486B4', '#A6B2D0', '#D6D4DE', '#F8E6CE', '#FFF8E4']),
    # terracotta and brick: plum shade (0-2), brick (3-4), terracotta (5-6), warm buff (7-8), cream (9-10)
    'ok_brick': pk.make_ramp(['#2C183C', '#5E2C42', '#944440', '#BE6C50', '#E2A276', '#FEDEAE']),
    # painted steel, trucks, boats, grain bins: navy (0-2), slate paint (3-5), pale blue-green (6-7), warm edge (8-10)
    'ok_steel': pk.make_ramp(['#151E40', '#2A4266', '#4A6E8E', '#82A2B0', '#C6D0C4', '#FFF2CC']),
    # woodland leaf and fern: blue shade (0-2), deep leaf (3-4), leaf (5-6), new leaf (7-8), lit edge (9-10)
    'ok_leaf': pk.make_ramp(['#0A263C', '#0F483C', '#1E7040', '#4C9C42', '#9EC850', '#ECEE98']),
    # this design's own. The griddle: plum-black (0-2), slate steel (3-5), a worn shine (6-8), its bright edge (9-10)
    'ok_diner_griddle': pk.make_ramp(['#1A1428', '#2A2438', '#454058', '#75748A', '#B8B8BC', '#FFF4DC']),
    # onion: burnt edge (0-1), brown (2-3), gold (4-6), translucent cream (7-8), raw white (9-10)
    'ok_diner_onion': pk.make_ramp(['#4A1A14', '#8A4218', '#C87A22', '#EDB44C', '#FAE29C', '#FFFDF0']),
    # beef on the heat: near black (0-1), seared brown (2-4), brown (5-6), juicy edge (7-10)
    'ok_diner_beef': pk.make_ramp(['#2A0E18', '#4E1E1C', '#7C3826', '#A85A34', '#D48C50', '#F8CC8C']),
    # raw beef: wine (0-2), red (3-5), pink (6-8), pale (9-10)
    'ok_diner_raw': pk.make_ramp(['#5A1830', '#983444', '#CC5858', '#E88880', '#F8B8A4', '#FFE0CC']),
    # cheese: rust shade (0-2), orange (3-5), orange-yellow (6-8), shine (9-10)
    'ok_diner_cheese': pk.make_ramp(['#A04410', '#DA7010', '#F89A18', '#FFBE2C', '#FFDC60', '#FFF4B8']),
    # a soft bun: crust shade (0-2), brown gold (3-4), gold (5-7), sheen (8-10)
    'ok_diner_bun': pk.make_ramp(['#6E2E1C', '#A4521E', '#D07E28', '#EAA644', '#F9CE7C', '#FFF0C4']),
    # skin: plum shade (0-2), brown (3-4), tan (5-7), light (8-10)
    'ok_diner_skin': pk.make_ramp(['#6A3034', '#9C5240', '#C87C58', '#E4A278', '#F6C8A0', '#FFE8CC']),
    # red squeeze bottle and tomato: wine (0-2), red (3-5), bright red (6-7), shine (8-10)
    'ok_diner_red': pk.make_ramp(['#5C1028', '#981C2C', '#D02C2C', '#F0503C', '#FF9478', '#FFE0CC']),
    # denim sleeve: ink (0-2), blue (3-6), light (7-10)
    'ok_diner_blue': pk.make_ramp(['#1C2A58', '#2C4680', '#44689E', '#6C92BC', '#A4C0D4', '#E4ECE4']),
})
FINE = ('ok_sky',)          # ramps laid in quarter steps; the others in half steps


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


# ---- the food

class Spot:
    """Where a burger lies: the middle of its foot (column, row), its half width, its squash (1 whole, less when pressed) and its tilt (rows its right side is raised per pixel)."""

    def __init__(self, x, foot, half, squash=1.0, tilt=0.0, up=0.0):
        self.x, self.foot, self.half, self.squash, self.tilt, self.up = x, foot, half, squash, tilt, up

    def row(self, u, v):
        """The panel row of a point u columns from the middle and v rows above the griddle (measured at the middle of the disc)."""
        return self.foot - self.half * 0.36 - v * self.squash - self.up - self.tilt * (u + self.half)

    def ellipse(self, v, grow=0.0):
        """How far each pixel lies from the middle of a level disc v rows up: 1 on its rim."""
        r = self.half + grow
        return np.hypot((XX - self.x) / r, (YY - self.row(XX - self.x, v)) / (0.36 * r))


def patty(T, s, ramp='ok_diner_beef', step=4.0, high=3.0, seed=0):
    """The meat: a ragged disc with a side `high` rows deep, lit from the left, a juicy rim on top."""
    rough = 0.10 * (vn(XX, 0 * XX, 2.0, seed) - 0.5)
    for v in np.arange(0, high + 0.1, 0.5):
        on = s.ellipse(v) + rough < 1
        T.put(on, ramp, whole(step - 2.2 + 1.5 * v / high - 1.6 * (XX - s.x) / s.half + 2.2 * (vn(XX, YY, 1.7, seed + 4) - 0.5)))
    d = s.ellipse(high) + rough
    T.put(d < 1, ramp, whole(step + 1.2 - 1.2 * (XX - s.x) / s.half + 2.0 * (vn(XX, YY, 1.6, seed + 7) - 0.5)))
    T.put((d < 1) & (d > 0.8) & (YY > s.row(0, high)) & (XX < s.x + s.half * 0.6), ramp, step + 3.0)


def curl(T, x, y, rx, ry, a0, a1, step, shade=3.0, turn=0):
    """One slice of onion: a 1 px arc of an ellipse round (x, y) from angle a0 to a1 (degrees, 0 to the right, 90 toward us), a darker pixel under it, its ends a little duller."""
    pts = []
    for a in np.radians(np.linspace(a0, a1, 40)):
        u, w, c, d = rx * math.cos(a), ry * math.sin(a), math.cos(math.radians(turn)), math.sin(math.radians(turn))
        q = math.floor(x + u * c - w * d + 0.5), math.floor(y + u * d + w * c + 0.5)
        if not pts or pts[-1] != q:
            pts.append(q)
    pts = [q for i, q in enumerate(pts) if not (0 < i < len(pts) - 1 and abs(pts[i - 1][0] - pts[i + 1][0]) == 1 and abs(pts[i - 1][1] - pts[i + 1][1]) == 1)]
    for i, j in pts:
        T.dot(i, j + 1, 'ok_diner_onion', step - shade)
    for n, (i, j) in enumerate(pts):
        T.dot(i, j, 'ok_diner_onion', step - 1.0 * (n in (0, len(pts) - 1)) - 0.06 * (i - x))


def mound(T, s, v, high, body, spread=1.0):
    """The mass of a heap of onion on the disc v rows up, `high` rows deep at its middle, in its shade tone."""
    for k in np.arange(0, high + 0.1, 0.5):
        r = s.half * spread * math.sqrt(max(0.02, 1 - (k / (high + 0.8)) ** 2))
        d = np.hypot((XX - s.x) / r, (YY - s.row(XX - s.x, v + k)) / (0.36 * r)) + 0.16 * (vn(XX, YY, 1.8, 11) - 0.5)
        T.put(d < 0.97, 'ok_diner_onion', whole(body - 0.8 * (XX - s.x) / s.half))


def slices(T, s, v, rows, light=0.0, shade=3.0):
    """Onion slices laid by hand: (column and row from the middle of the disc v rows up, half width, half height, from angle, to angle, step, turn)."""
    for u, w, rx, ry, a0, a1, step, *turn in rows:
        curl(T, s.x + u, s.row(u, v) + w * s.squash, rx, ry, a0, a1, step + light, shade, *turn)


# the slices of each burger, far ones first
CRUST = [(0, -2.6, 5.0, 1.6, 185, 345, 6.4, 6), (-5, -0.4, 3.2, 1.8, 120, 300, 6.8, 0), (4.6, -0.6, 3.6, 1.8, 220, 420, 5.8, 8), (-0.6, 1.0, 4.4, 1.6, 190, 340, 7.0, -12), (2.2, 2.4, 4.4, 1.4, 25, 150, 6.0, -10), (-5.6, 2.6, 2.8, 1.2, 20, 190, 5.8, 10)]
SOFT = [(-1, -2.0, 3.6, 1.4, 190, 350, 8.0), (-6, -0.6, 2.6, 1.6, 140, 320, 8.2), (5, -1.0, 3.0, 1.5, 200, 385, 7.4), (1.4, 0.2, 3.4, 1.4, 180, 340, 8.4), (-3, 1.6, 3.0, 1.3, 170, 330, 7.8),
        (6, 1.6, 2.6, 1.5, 190, 390, 7.0), (2, 2.4, 3.2, 1.1, 15, 165, 7.6), (-5, 2.8, 2.4, 1.0, 30, 200, 7.2)]
# the curls that stick out at a burger's foot: (angle round it, how far out, half width, half height, from, to, step)
FRINGE = [(200, 0.4, 2.4, 1.4, 90, 260, 5.4), (172, 0.6, 2.2, 1.2, 100, 280, 4.6), (148, 0.2, 2.6, 1.2, 60, 220, 6.0), (122, 0.0, 2.6, 1.1, 20, 170, 5.0), (96, 0.1, 2.8, 1.0, 10, 160, 6.0),
          (68, 0.0, 2.6, 1.1, 10, 170, 4.8), (40, 0.2, 2.6, 1.2, -40, 130, 5.6), (12, 0.6, 2.2, 1.3, -90, 90, 4.6), (340, 0.4, 2.4, 1.4, -100, 80, 5.0)]


def fringe(T, s, v, light=0.0, only=None):
    """Browned onion that curls out all round the foot of a burger, v rows up."""
    for i, (a, out, rx, ry, a0, a1, step) in enumerate(FRINGE):
        a = math.radians(a)
        u = (s.half - 1.4 + out) * math.cos(a)
        curl(T, s.x + u, s.row(u, v) + 0.36 * (s.half - 1.4 + out) * math.sin(a), rx, ry, a0, a1, step + light, 2.4)


def cheese(T, s, v, light=0.0):
    """A square slice laid cornerwise and melting: one flat bright top, a soft front edge and three tongues of unlike length down the side."""
    d = np.abs(XX - s.x) / (s.half * 1.04) + np.abs(YY - s.row(XX - s.x, v)) / (s.half * 0.40)
    d2 = s.ellipse(v)
    top = (d < 1.12) & (d2 < 1.06)
    for dx, long_ in ((-5, 2), (-4, 2), (-3, 1), (-2, 2), (-1, 3), (0, 4), (1, 3), (2, 2), (3, 2), (4, 3), (5, 2), (6, 1)):
        x = int(round(s.x + dx))
        col = np.nonzero(top[:, x])[0] if 0 <= x < N else []
        if len(col):
            for j in range(1, long_ + 1):
                T.dot(x, col[-1] + j, 'ok_diner_cheese', 4.6 - 0.5 * (dx > 1) - 0.9 * (j == long_) + light)
    T.put(top, 'ok_diner_cheese', whole(6.6 + light - 0.9 * (XX - s.x) / s.half))
    low = top & ~np.roll(top, -1, 0)
    T.put(low, 'ok_diner_cheese', 7.8 + light)
    T.put(top & (np.hypot((XX - s.x + 2.5) / 2.6, (YY - s.row(0, v) + 0.8) / 0.8) < 1), 'ok_diner_cheese', 9.2)


def bun(T, s, v, high=5.0, light=0.0, half=None):
    """The soft top half of a bun: a low dome on the disc v rows up, gold with a sheen toward the window and a browner foot."""
    r = half or s.half * 0.94
    cy = s.row(0, v)
    dome = np.hypot((XX - s.x) / r, np.where(YY < cy, (YY - cy) / (high + 0.36 * r * 0.4), (YY - cy) / (0.36 * r)))
    on = dome < 1
    nx, ny = (XX - s.x) / r, (YY - cy) / (high + 1)
    T.put(on, 'ok_diner_bun', whole(np.clip(5.8 - 1.9 * nx - 2.2 * ny - 2.0 * np.clip(dome - 0.72, 0, 1) * 3 * (nx + ny > -0.2), 1.6, 8.2) + light))
    T.put(on & (np.hypot((nx + 0.34) / 0.30, (ny + 0.52) / 0.17) < 1), 'ok_diner_bun', 9.4)


def pool(T, s, seed, grow=2.0):
    """The fat round a burger: a darker wet patch with a broken shining edge."""
    d = s.ellipse(0, grow) + 0.22 * (vn(XX, YY, 2.6, seed) - 0.5)
    T.put(d < 1, 'ok_diner_griddle', 1.0)
    T.put((d < 1) & (d > 0.86) & (vn(XX, YY, 1.5, seed + 3) > 0.52) & (YY > s.foot - 3), 'ok_diner_onion', 3.4)


O, M, R, C, U = 'ok_diner_onion', 'ok_diner_beef', 'ok_diner_raw', 'ok_diner_cheese', 'ok_diner_bun'
# w c t n raw onion from white to its shade; G g b d browned onion; A B D raw beef; x X seared beef; H h m k bun; Y y cheese; P p pickle; r tomato; 1 2 3 4 plate
FOOD_INK = {'w': (O, 9.7), 'c': (O, 8.0), 't': (O, 6.4), 'n': (O, 5.2), 'G': (O, 6.6), 'g': (O, 5.0), 'b': (O, 3.0), 'd': (O, 1.2), 'A': (R, 1.6), 'B': (R, 3.8), 'D': (R, 6.0), 'x': (M, 1.4), 'X': (M, 4.4),
            'H': (U, 9.4), 'h': (U, 6.8), 'm': (U, 5.0), 'k': (U, 2.6), 'Y': (C, 7.6), 'y': (C, 4.6), 'P': ('ok_leaf', 7.0), 'p': ('ok_leaf', 4.6), 'r': ('ok_diner_red', 5.6),
            'J': ('ok_white', 9.6), 'K': ('ok_white', 7.0), 'L': ('ok_white', 4.2), 'N': ('ok_pool', 1.8)}
# onion strands hanging over a raw patty, by hand: each runs from the top of the heap down its side
RAW = ['......wwwww.......',
       '....wwccctcww.w...',
       '...wcctwwwwcctwcw.',
       '..wcctwwccctwcctww',
       '.wcctwwctwwwctwcw.',
       '.wctwwctwwccwwctcw',
       'wcctwctwwctttwwctw',
       'wctcwtwcctwwwccwtw',
       '.wtcwwwwwwwcctwwcw',
       '.wwwwctDtccwwwwBw.',
       '.BDwtcBDwwwctDBBw.',
       '..BBDDBBwDDBBBBA..',
       '...AAABBBBBBAAA...']
SERVED = ['.........HHHHhhhm.........',
          '......hHHHHhhhhhhmm.......',
          '.....hhHHhhhhhhhhhmmm.....',
          '....hhhhhhhhhhhhhmmmmk....',
          '....mhhhhhhhhhhhmmmmkk....',
          '...GPPPgGrrrrGPPPPGrrrg...',
          '...gYYYYYYYYYYYYYYYYyyG...',
          '..JgxXXyyXXXXXXyYXxxxgGJ..',
          'JJKLmhhhhyhhhhhmmmmmkLLKKK',
          'KJJJLkmmmmmmmmmmkkkLLKKKKL',
          '.LKJJJJKKKKKKKKKKKKKKKLLN.',
          '...NLLLLLLLLLLLLLLLLNNN...']
BOTTLE = ['..q..', '..q..', '.pqm.', '.kkk.', 'qrqpn', 'qrpon', 'qrpon', 'qrpon', 'qrpon', 'qqpon', 'qrpon', 'qrpon', 'qqpom', 'oppnm', '.nmm.']
NAPKINS = ['...JJ..J....', '..JJKJJKJJ..', '.JJKKJKKJKL.', '.JJKJJKKJKL.', '.JKKJJKJJKL.', 'FEEEEEEEEEEe', 'EfffeffggffG', 'EfffeeggggfG', 'EffeeegggffG', 'Eggggggggggd', '.dddddddddd.']


def burger(T, kind, s):
    if kind == 'raw':
        T.sprite(RAW, int(s.x) - 9, int(s.foot), FOOD_INK)
    elif kind == 'lace':
        fringe(T, s, 0.2)
        patty(T, s, 'ok_diner_beef', 4.4, 2.4, 6)
        slices(T, s, 2.4, CRUST, shade=3.4)
    elif kind == 'bun':
        fringe(T, s, 0.6)
        patty(T, s, 'ok_diner_beef', 4.4, 1.6, 2)
        mound(T, s, 2.0, 0.4, 3.0, 1.02)
        fringe(T, s, 2.0, 0.8)
        bun(T, s, 2.8, 4.0)
    elif kind == 'cheese':
        fringe(T, s, 0.2)
        patty(T, s, 'ok_diner_beef', 3.6, 2.6, 3)
        cheese(T, s, 3.0)
    elif kind == 'press':
        fringe(T, s, 0.2, 1.0)
        patty(T, s, 'ok_diner_beef', 4.4, 2.6, 5)
        mound(T, s, 2.4, 1.2, 5.0, 1.0)
        slices(T, s, 3.2, SOFT)


# ---- the cook

def limb(T, a, b, ra, rb, ramp, step):
    """A round limb from a to b (column, row), its radius going from ra to rb, lit from above and left."""
    ax, ay, bx, by = *a, *b
    long2 = (bx - ax) ** 2 + (by - ay) ** 2
    t = np.clip(((XX - ax) * (bx - ax) + (YY - ay) * (by - ay)) / long2, 0, 1)
    off = (XX - ax) * (by - ay) / math.sqrt(long2) - (YY - ay) * (bx - ax) / math.sqrt(long2)
    d = np.hypot(XX - ax - t * (bx - ax), YY - ay - t * (by - ay))
    r = ra + t * (rb - ra)
    T.put(d < r, ramp, whole(step + 2.4 * np.clip(off / r, -1, 1) * np.sign(bx - ax)))
    return d < r, t


# the hand closed on the grip: the thumb lies along the top, four fingers wrap round below it. Letters j .. s: steps 0 .. 9 of the skin
HAND = ['....qrrrq...',
        '..srrrqqqqp.',
        '.srrrqqqqqpo',
        '.nmmnqqqqqpo',
        'rqmqqmqpmppo',
        'qqmqpmqpmpon',
        'qpmppmpomon.',
        '.n..oo.nn...']


def spatula(T, x, y, hx, hy):
    """A broad steel spatula. (x, y): the middle of the blade's front edge; (hx, hy): the first column and row of the hand on its grip."""
    w, deep, lean = 7.0, 4.0, 2.5
    on = poly([(x - w, y + 0.6), (x - w + lean, y - deep), (x + w + lean, y - deep), (x + w, y + 0.6)])
    T.put(on, 'ok_diner_griddle', whole(7.2 - 0.10 * (XX - x) + 1.2 * (np.abs(XX - x + 2 + 0.7 * (YY - y)) < 1.4)))
    for dx in (-3, 0, 3):
        for j in (1, 2):
            T.dot(x + dx + 1 + (j > 1), y - j, 'ok_diner_griddle', 3.0)
    T.put(on & ~np.roll(on, -1, 0), 'ok_diner_griddle', 9.6)
    way = pk.line(x + w - 1, y - deep + 2, hx + 2, hy + 4)
    for dy in (1, 0):
        for a, b in way:
            T.dot(a, b + dy, 'ok_diner_griddle', (8.6, 4.4)[dy])


def arm(T, hx, hy, elbow):
    """The forearm and the rolled sleeve behind a hand whose first column and row are (hx, hy), from an elbow off the panel."""
    wrist = hx + 8.0, hy + 3.4
    on, t = limb(T, wrist, elbow, 2.7, 4.6, 'ok_diner_skin', 5.6)
    far = np.hypot(XX - wrist[0], YY - wrist[1])
    ex, ey = elbow
    n = math.hypot(ex - wrist[0], ey - wrist[1])
    cut = lambda u: (wrist[0] + (ex - wrist[0]) * u / n, wrist[1] + (ey - wrist[1]) * u / n)
    limb(T, cut(12), elbow, 4.6, 5.6, 'ok_diner_blue', 4.4)
    limb(T, cut(9.5), cut(10.5), 4.6, 4.8, 'ok_diner_blue', 6.4)
    for j, row in enumerate(HAND):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(hx + i, hy + j, 'ok_diner_skin', 'jklmnopqrs'.index(ch))


# ---- the place

PLAN = {
    True: dict(sill=22, back=26, front=51, lip=53, counter=55, elbow=(84, 12),
               burgers=dict(raw=(13, 36, 7.5), bun=(33, 35, 7.5), cheese=(11, 48, 8.5), press=(31, 48, 8.5), lace=(53, 50, 8.0)),
               served=(6, 63), bottle=(42, 60), napkins=(51, 63)),
    False: dict(sill=26, back=30, front=53, lip=55, counter=57, elbow=(84, 29),
                burgers=dict(raw=(13, 40, 7.2), bun=(33, 39, 7.2), cheese=(11, 51, 8.5), press=(31, 51, 8.5), lace=(53, 53, 8.0)),
                served=(6, 64), bottle=(42, 62), napkins=(51, 64)),
}
# the parked car, side on, of no make: b body, l its lit edge, d its shade, g glass, v bright glass, k tyres, x hubs
CAR = ['.....lllllll........',
       '....lvgglvggl.......',
       '...lvgggbvgggl......',
       'lllllllllblllllllll.',
       'obbbbbbbbdbbbbbbbbbb',
       'bbbkkbbbbdbbbbkkbbbd',
       'ddkkkkddddddddkkkkd.',
       '...kk.........kk....']
CAR_INK = {'l': ('ok_white', 9.4), 'b': ('ok_pool', 7.4), 'd': ('ok_pool', 5.2), 'g': ('ok_steel', 3.4), 'v': ('ok_steel', 6.4), 'k': ('ok_steel', 1.0), 'o': ('ok_sky', 9.0)}


def front(T, x0, x1, top, foot, ramp, step, awning, rooms):
    """One old brick shopfront: a pale stone cornice, upper windows at the given columns, a plain awning and a dark shop window under it."""
    on = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY < foot)
    T.put(on, ramp, whole(step + 0.9 * (vn(np.floor(XX / 2), YY, 1.2, x0) - 0.5) - 0.8 * (XX > x1 - 1.5)))
    T.put(on & (YY < top + 1), 'ok_white', 8.6)
    T.put(on & (YY == top + 1), ramp, step - 1.6)
    for x, w, r, h in rooms:
        T.put((XX >= x) & (XX < x + w) & (YY >= r) & (YY < r + h), 'ok_steel', whole(3.0 + 1.6 * (YY - r < 1)))
        T.put((XX >= x) & (XX < x + w) & (YY == r + h), 'ok_white', 7.6)
    a, hue = awning
    T.put(on & (YY > a + 2), 'ok_steel', whole(2.6 + 1.8 * (vn(XX, YY, 3.0, 3) > 0.55)))
    for j in range(3):
        T.put(on & (YY == a + j) & (XX > x0) & (XX < x1), hue, whole(6.4 - 0.9 * j))


def street(T, P, art):
    """The long window: the main street at noon behind the glass."""
    foot = P['sill']
    T.put(YY < foot, 'ok_sky', whole(2.0 + 0.16 * YY, 4))
    T.put((YY >= foot - 6) & (YY < foot), 'ok_mist', whole(4.2 - 1.0 * (YY - foot + 6 < 2)))
    if art:
        front(T, 0, 15, 2, foot - 6, 'ok_brick', 4.6, (9, 'ok_leaf'), [(2, 2, 5, 3), (6, 2, 5, 3), (11, 3, 5, 3)])
        front(T, 16, 29, 5, foot - 6, 'ok_diner_bun', 6.6, (10, 'ok_diner_blue'), [(21, 3, 7, 2)])
        front(T, 30, 49, 1, foot - 6, 'ok_brick', 5.6, (9, 'ok_diner_cheese'), [(34, 2, 4, 3), (39, 2, 4, 3), (44, 2, 4, 3)])
        front(T, 50, 63, 4, foot - 6, 'ok_diner_red', 3.4, (10, 'ok_white'), [(55, 3, 7, 2)])
        T.sprite(CAR, 22, foot - 4, CAR_INK)
    else:
        front(T, 0, 8, -2, foot - 6, 'ok_brick', 4.6, (16, 'ok_leaf'), [(3, 2, 6, 4)])
        front(T, 56, 63, 2, foot - 6, 'ok_brick', 5.6, (17, 'ok_diner_cheese'), [(59, 2, 10, 3)])


def glass(im, P, art):
    """The fog on the window: cream where it is thick, along the foot of the glass and, on the face, over the whole middle pane."""
    foot = P['sill']
    lump = 5.0 * (vn(XX, 0 * XX, 6.0, 4) - 0.5) + 1.6 * (vn(XX, YY, 2.4, 6) - 0.5)
    thick = np.clip((YY - (foot - 7.5) - lump) / 5, 0, 1) * 0.66 + 0.24
    if art:                                                 # a clearer patch before the car
        thick = thick - 0.5 * np.exp(-((XX - 32) / 11) ** 2) * np.clip((YY - foot + 12) / 4, 0, 1)
    thick = whole(np.clip(thick, 0.12, 0.9), 8)
    if art:                                                 # banks of steam on the glass at both sides of the clearer patch, with a lumpy upper edge
        bank = np.full((N, N), -9.0)
        for x, r, h in ((2, 8, 8.4), (12, 6, 5.6), (21, 5, 3.2), (40, 6, 3.4), (51, 6, 5.4), (61, 7, 7.6)):
            bank = np.maximum(bank, h * np.sqrt(np.clip(1 - ((XX - x) / r) ** 2, 0, 1)) - (foot - 0.5 - YY))
        thick = np.maximum(thick, whole(0.62 * np.clip(bank / 2 + 0.5, 0, 1) + 0.2 * np.clip(bank / 5, 0, 1), 8))
    pale = colours('ok_mist', np.full((N, N), 6.0 if art else 3.2))
    on = YY < foot
    im[on] = (im * (1 - thick[..., None]) + pale * thick[..., None])[on]
    if not art:
        pane = on & (XX >= 10) & (XX <= 54)
        im[pane] = colours('ok_mist', whole(3.05 + 0.5 * ease(YY / 27), 4))[pane]
        # beside and below the text the fog lies thicker, in soft lumps
        deep = np.maximum(np.maximum(15.5 - XX, XX - 46.5) / 5 - (27 - YY) / 16, (YY - 24.4) / 3) + 0.9 * (vn(XX, YY, 3.4, 8) - 0.5)
        more = pane & (deep > 0.05) & ((XX <= 15) | (XX >= 47) | (YY >= 25))
        im[more] = colours('ok_mist', whole(np.clip(3.6 + 1.0 * deep, 3.6, 4.6), 2))[more]


def frame(T, P, art):
    """The window's cream posts and its sill."""
    for x in ((46,) if art else (8, 55)):
        T.put((XX >= x) & (XX < x + 2) & (YY < P['sill']), 'ok_white', whole(7.6 - 3.0 * (XX > x)))


def griddle(T, P):
    b, f = P['back'], P['front']
    plate = poly([(3, b - 0.5), (60, b - 0.5), (65, f + 0.5), (-2, f + 0.5)])
    T.put((YY >= P['sill']) & (YY < P['counter']), 'ok_diner_griddle', 1.0)
    T.put((YY >= P['sill']) & (YY < P['sill'] + 2), 'ok_white', whole(7.6 - 3.8 * (YY - P['sill'])))
    T.put((YY >= P['sill'] + 2) & (YY < b), 'ok_diner_griddle', whole(4.4 - 1.4 * (YY - P['sill'] - 2)))
    shine = 2.4 + 1.8 * np.exp(-((XX - 22 + 0.7 * (YY - b)) / 7) ** 2) + 1.4 * np.exp(-((XX - 47 + 0.7 * (YY - b)) / 5) ** 2) + 1.2 * (vn(XX * 0.35, YY * 1.2, 2.2, 5) - 0.5)
    T.put(plate, 'ok_diner_griddle', whole(shine))
    T.put((YY > f) & (YY <= P['lip']), 'ok_diner_griddle', whole(9.4 - 1.8 * (YY - f - 1) - 1.2 * (vn(XX, YY, 3.0, 2) - 0.3)))
    T.put((YY > P['lip']) & (YY < P['counter']), 'ok_diner_griddle', 2.0)


def counter(T, P):
    """The counter in front of us: teal laminate, a burger on a plate, a red squeeze bottle and a napkin holder."""
    c = P['counter']
    T.put(YY >= c, 'ok_pool', whole(3.5 - 0.10 * (YY - c) - 0.6 * (vn(XX, YY, 5, 1) > 0.6)))
    T.put(YY == c, 'ok_pool', 6.2)
    x, f = P['served']
    T.sprite(SERVED, x, f, FOOD_INK)
    x, f = P['bottle']
    T.put(np.hypot((XX - x - 4) / 4.5, (YY - f) / 1.2) < 1, 'ok_pool', 2.0)
    T.sprite(BOTTLE, x, f, {ch: ('ok_diner_red', i) for i, ch in enumerate('jklmnopqrs')})
    x, f = P['napkins']
    steel = {ch: ('ok_steel', v) for ch, v in (('E', 8.2), ('e', 6.6), ('f', 5.2), ('F', 9.2), ('g', 3.8), ('d', 2.6), ('G', 3.6))}
    T.sprite(NAPKINS, x, f, dict(FOOD_INK, **steel))


# ---- the story: at each pose the blade's place from the middle burger (columns, rows up), how far that burger is pressed (0 .. 2), and how high the cheese burger is raised (rows; None: the blade is not under it)
REST = (0, 0, 0, None)
WAY = {3: (0, 0, 1, None), 4: (0, 0, 2, None), 5: (0, 0, 2, None), 6: (0, 0, 2, None), 7: (0, 0, 1, None), 9: (0, 2, 0, None), 10: (-3, 3, 0, None), 11: (-7, 3, 0, None), 12: (-10, 0, 0, None),
       13: (-12, 3, 0, 0), 14: (-14, 0, 0, 0), 15: (-17, 0, 0, 0), 16: (-17, 0, 0, 1), 17: (-17, 0, 0, 2), 18: (-17, 0, 0, 3), 19: (-17, 0, 0, 3), 20: (-17, 0, 0, 3), 21: (-17, 0, 0, 3), 22: (-17, 0, 0, 2),
       23: (-17, 0, 0, 1), 24: (-17, 0, 0, 0), 25: (-14, 0, 0, 0), 26: (-12, 3, 0, 0), 27: (-10, 0, 0, None), 28: (-7, 3, 0, None), 29: (-3, 3, 0, None), 30: (0, 2, 0, None)}
# the juice at each pose: (columns from the middle of the burger, rows above its foot)
JUICE = {4: [(-9, 4), (10, 4), (-6, 0)], 5: [(-11, 7), (11, 6), (12, 2)], 6: [(-12, 5), (12, 4)], 7: [(-13, 2)]}


def steam(P, p, art):
    """Soft puffs off the hot plate, their thickness 0 .. 1 in tenths: from each place (column, row, drift, rows it climbs, size, when it swells) eight unlike puffs a loop rise, spread and thin."""
    amount = np.zeros((N, N))
    b = P['burgers']
    for v, (x0, y0, drift, climb, size, at) in enumerate([(22, b['raw'][1] - 3, 4, 20, 1.0, 8), (44, b['bun'][1] - 4, 4, 22, 0.9, 12), (4, b['raw'][1] + 3, -2, 24, 0.8, 18)]):
        for i in range(8):
            t = ((p - 4 * i - 2 * v) % BEATS) / 20
            if t >= 1:
                continue
            born = (4 * i + 2 * v) % BEATS
            big = 1 + 0.5 * math.exp(-(((born - at + 16) % 32 - 16) / 4) ** 2)
            x, y = x0 + drift * t ** 1.4 + 1.2 * math.sin(5 * t + math.pi * (i % 4) / 2) * t, y0 - climb * t
            rad = size * big * (1.6 + (2.8 + 0.8 * (i % 2)) * t)
            wob = 1 + 0.9 * (vn(XX - x + 30, YY - y + 30, 2.6, 5 + i) - 0.5)
            far = np.hypot((XX - x) / (1.05 * rad * wob), (YY - y) / (1.2 * rad * wob))
            amount = np.maximum(amount, np.clip(2.2 * (1 - far), 0, 1) * min(1, 6 * t) * (1 - t) ** 0.6)
    if not art:
        amount = amount * np.where((XX < 7) | (XX > 57), 1, np.clip((YY - 28) / 4, 0, 1))
    return whole(np.clip(0.75 * amount, 0, 0.64), 10)


def hiss(m, p):
    """The burst of steam from under the pressed burger: two unlike puffs that swell, climb and thin."""
    amount = np.zeros((N, N))
    for x0, at, size, drift in ((-9, 4, 1.3, -2.5), (10, 5, 1.1, 2.0), (-5, 7, 0.9, -1.5)):
        t = (p - at) / 9
        if 0 <= t < 1:
            rad = size * (1.8 + 3.0 * t)
            x, y = m.x + x0 + drift * t, m.foot - 3 - 9 * t
            wob = 1 + 0.8 * (vn(XX - x + 30, YY - y + 30, 2.2, at) - 0.5)
            amount = np.maximum(amount, np.clip(1.5 * (1 - np.hypot(XX - x, YY - y) / (rad * wob)), 0, 1) * min(1, 0.5 + 3 * t) * (1 - t) ** 0.7)
    return whole(np.clip(0.9 * amount, 0, 0.8), 10)


def vapour(im, a):
    a = a[..., None]
    return im * (1 - a) + colours('ok_mist', 6.6 + 3.0 * a[..., 0]) * a


_STILL = {}


def still(art):
    """What never moves behind the food: the street in its fogged glass, and the griddle."""
    if art not in _STILL:
        P = PLAN[art]
        im, S, F = np.zeros((N, N, 3)), Tones(), Tones()
        street(S, P, art)
        S.lay(im)
        glass(im, P, art)
        frame(F, P, art)
        griddle(F, P)
        for k, v in P['burgers'].items():
            pool(F, Spot(*v), len(k))
        F.lay(im)
        _STILL[art] = im
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    im = still(art).copy()
    dx, up, press, raised = WAY.get(p, REST)
    T = Tones()
    B = {k: Spot(*v) for k, v in P['burgers'].items()}
    for k in ('raw', 'bun'):
        burger(T, k, B[k])
    T.lay(im)
    im = vapour(im, steam(P, p, art))
    T = Tones()
    m, c = B['press'], B['cheese']
    m.half, m.squash = m.half + (0, 0.5, 1)[press], (1, 0.72, 0.45)[press]
    x, y = m.x + dx, m.foot - (5, 4, 3)[press] - up
    if raised is not None:                                  # the blade lies under the cheese burger
        y = c.foot - raised + 1 - up
        c.up, c.tilt = raised, raised * 0.03
    hand = (int(x + 15), int(y - 12)) if raised is None else (int(x + 19 - 2 * (up > 0)), int(y - 13))
    elbow = P['elbow'][0] + 0.6 * dx, P['elbow'][1] + (-0.5 if art else 0.7) * max(0, up)
    burger(T, 'press', m)
    if raised is not None:
        spatula(T, x, y, *hand)
    burger(T, 'cheese', c)
    burger(T, 'lace', B['lace'])
    if raised is None:
        spatula(T, x, y, *hand)
    arm(T, *hand, elbow)
    for a, b in JUICE.get(p, ()):
        T.dot(m.x + a, m.foot - b, 'ok_diner_onion', 8.0)
    T.lay(im)
    im = vapour(im, hiss(m, p))
    F = Tones()
    counter(F, P)
    F.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'griddle')


if __name__ == '__main__':
    skies = {'fogged glass': [(y, hexc(still(False)[y, 30])) for y in range(0, 26)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
