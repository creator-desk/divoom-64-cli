"""nashville-neon: Nashville Neon, in the Tennessee series.

The picture. A street of old brick fronts in Nashville at violet dusk, just after rain. Two big neon signs lead: a
tilted guitar in pink tube with two gold strings on the tall front at the left, and a teal cowboy boot on the front at
the right, both invented. Between them, under a lit awning, a busker strums a guitar. Shop windows glow below, and the
wet road takes nearly the lower half: every sign runs down it in long broken streaks of its own colour.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: everything lit. The guitar's strings ease down to dull tube
and then light one after another while the busker strums; the boot warms and dims; a late drip falls from the awning and
makes one ring in the puddle by the kerb; the streaks tremble and settle. Every change of light is a slow swell.

How it is drawn. `Tones` keeps ramp and step for each pixel. `tube` turns a smooth line into a clean tube one pixel
wide; the guitar is drawn by hand (`GUITARS`), its neck three rows to a column, so its two strings stay clear. A dark painted board inside each
tube gives the sign a solid shape from far off. `halo` is the soft light a tube throws on the brick. `road` finds how
much of each colour stands over every column and draws it down the wet road, in strands that slide and dim where a band
of ripples crosses them.

The face. The same street lower down, with plain evening sky behind the clock and date (the series' light-on-dark
pair): the guitar's neck climbs the left column beside the text. Nothing at x 10-54 above row 28 changes.

The tn_* ramps, the text pairs and the small helpers (Tones, beat, vn, ease, colours, whole) are the series' own, from
Trillium Creek. The tn_nashville_* ramps are this design's.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'nashville-neon'
FRAMES, SPEED = 48, 200
META = {"title": "Nashville Neon", "category": "creative",
        "description": "A neon guitar and a neon cowboy boot glow over a Nashville street after rain, their colours "
                       "running in the wet road, while a busker plays under an awning. #tennessee #nashville #pixelart"}
# the series' pair for dusk and night, light on dark: a lamp-cream clock and a peach date
TEXT_DARK = ('#FFEFC4', '#FFBE88')

# Ramps: shadow .. full light, 11 steps (0-10). The first six are the series' own.
pk.register_ramps({
    'tn_dusk': pk.make_ramp(['#1C1C52', '#3C3284', '#7448A0', '#BE5E9C', '#F08478', '#FFB868', '#FFE2A0']),
    'tn_timber': pk.make_ramp(['#2C1A38', '#5A3038', '#8E5638', '#BE8448', '#E2B470', '#FAE2AC']),
    'tn_rust': pk.make_ramp(['#3A1238', '#7A1E34', '#C03A28', '#EE6A30', '#FFA45C', '#FFDCA4']),
    'tn_lamp': pk.make_ramp(['#3E1A48', '#8A3040', '#D4602C', '#F89C34', '#FFCE6C', '#FFF2C6']),
    'tn_pink': pk.make_ramp(['#2E1050', '#6E1A78', '#C02A90', '#FA4CA0', '#FF8CBC', '#FFD4DC']),
    'tn_teal': pk.make_ramp(['#0C1E4C', '#0C4A78', '#0C8A9C', '#1CCCBC', '#74F0D0', '#D8FCE0']),
    # old red brick at dusk: violet shade (0-2), plum (3-5), rose brick (6-7), lamplit (8-10)
    'tn_nashville_brick': pk.make_ramp(['#281C50', '#482A6C', '#74407C', '#A2567C', '#D07C74', '#F8B47C']),
    # blue-violet painted brick, trim and paving: shade (0-2), slate violet (3-5), lilac (6-7), lamplit (8-10)
    'tn_nashville_slate': pk.make_ramp(['#22225A', '#3A3C80', '#5C5CA4', '#8A80BC', '#BCA0C0', '#F4CCAA']),
    # wet asphalt: deep blue (0-2), violet sheen (3-5), the pale sky in it (6-10)
    'tn_nashville_road': pk.make_ramp(['#18204C', '#282E68', '#403F86', '#6256A0', '#9078B4', '#C8A6C4']),
})


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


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
    """A painting kept as ramp and step for each pixel instead of colour. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, *legend[ch])

    def lay(self, im, per=2):
        """Colour it over im, its tones rounded to 1/per of a step."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, per))[on]


def box(x0, y0, x1, y1):
    """The pixels of columns x0..x1 and rows y0..y1, ends included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


# ---- neon

def tube(line, closed=False):
    """The pixels of a tube one pixel wide along a dense line, with no doubled corners."""
    path = []
    for x, y in line:
        q = (int(math.floor(x + 0.5)), int(math.floor(y + 0.5)))
        if not path or path[-1] != q:
            path.append(q)
    if closed and path[0] == path[-1]:
        path.pop()
    i = 0
    while i < len(path) and len(path) > 3:
        a, b = path[i - 1], path[(i + 1) % len(path)]
        if (closed or 0 < i < len(path) - 1) and max(abs(a[0] - b[0]), abs(a[1] - b[1])) == 1:
            path.pop(i)
            i = max(0, i - 1)
        else:
            i += 1
    return path


# The guitar sign, worked out upright (bouts, waist, round end), leaned one column in three rows, then cleaned by hand:
# '#' tube, 'o' the painted board inside it. Each part: (column, row) of its top left pixel, and its rows.
# axis: the column of the guitar's middle line at row 0; strings: the first row of each; hole: its row and radius;
# bridge: its runs of (first column, last column, row), square to the neck; pegs: two a side, touching the head.
GUITARS = {
    'large': dict(
        axis=5.13, strings=(8, 8), hole=(17.5, 3.5), bridge=[(11, 13, 28), (14, 17, 27)],
        pegs=[(2, 2), (3, 4), (10, 2), (10, 4)],
        head=((3, 1), ['#######',
                        '#ooooo#',
                        '#ooooo#',
                        '.#oooo#',
                        '.#oooo#',
                        '..#ooo#',
                        '..#####']),
        body=((4, 11), ['.......####.........',
                        '....###oooo##.......',
                        '..##ooooooooo#......',
                        '.#ooooooooooo#......',
                        '.#ooooooooooo#......',
                        '#oooooooooooo#......',
                        '#ooooooooooo#.......',
                        '#oooooooooo#........',
                        '.#ooooooooo#........',
                        '..##ooooooo#........',
                        '....#ooooooo##......',
                        '....#ooooooooo##....',
                        '....#ooooooooooo#...',
                        '...#ooooooooooooo#..',
                        '...#oooooooooooooo#.',
                        '..#ooooooooooooooo#.',
                        '.#oooooooooooooooo#.',
                        '.#ooooooooooooooo#..',
                        '.#oooooooooooooo#...',
                        '..#oooooooooooo#....',
                        '...##oooooooo##.....',
                        '.....########.......'])),
    'small': dict(
        axis=-0.6, strings=(21, 21), hole=(32, 2.6), bridge=[(9, 11, 41), (12, 15, 40)],
        pegs=[(1, 16), (2, 18), (8, 16), (8, 18)],
        head=((2, 15), ['######',
                        '#oooo#',
                        '#oooo#',
                        '.#ooo#',
                        '..#oo#',
                        '..####']),
        body=((4, 27), ['.....#####.....',
                        '...##ooooo#....',
                        '..#oooooooo#...',
                        '.#ooooooooo#...',
                        '.#ooooooooo#...',
                        '#ooooooooo#....',
                        '#oooooooo#.....',
                        '.##oooooo#.....',
                        '...#ooooo#.....',
                        '....#ooooo##...',
                        '....#ooooooo##.',
                        '....#ooooooooo#',
                        '...#oooooooooo#',
                        '..#ooooooooooo#',
                        '.#oooooooooooo#',
                        '.#ooooooooooo#.',
                        '..#ooooooooo#..',
                        '...##ooooo##...',
                        '.....#####.....'])),
}


def cells(part, ch):
    """The pixels of one letter in a hand-drawn part."""
    (x0, y0), rows = part
    return [(x0 + i, y0 + j) for j, row in enumerate(rows) for i, c in enumerate(row) if c == ch]


def mask(pixels):
    on = np.zeros((N, N), bool)
    for x, y in pixels:
        on[y, x] = True
    return on


def guitar(size):
    """The guitar sign: {part: pixels or mask}. `board`: the dark sound hole; `neck`: the head and the neck."""
    q = GUITARS[size]
    at = lambda row: q['axis'] + row / 3                     # noqa: E731
    strings = []
    for first, side in zip(q['strings'], (-1, 1)):
        col = [(int(math.floor(at(v) + side + 0.5)), v) for v in range(first, 64)]
        stop = {(x, row) for a, b, row in q['bridge'] for x in range(a, b + 1)}
        strings.append(col[:next(i for i, c in enumerate(col) if c in stop)])
    row, radius = q['hole']
    board = np.hypot(XX - at(row), YY - row) <= radius
    neck = np.zeros((N, N), bool)
    for (x0, y0), (x1, _) in zip(strings[0], strings[1][strings[0][0][1] - strings[1][0][1]:]):
        if y0 <= row:
            neck |= box(x0 - 1, y0, x1 + 1, y0)              # from the head to the hole
    return {'body': [c for c in cells(q['body'], '#') if not neck[c[1], c[0]]], 'glass': mask(cells(q['body'], 'o')),
            'head': cells(q['head'], '#'), 'board': board, 'neck': neck & ~board | mask(cells(q['head'], 'o')), 'strings': strings,
            'bridge': [(x, v) for a, b, v in q['bridge'] for x in range(a, b + 1)], 'pegs': q['pegs']}


def inside(loop):
    """The pixels a closed tube shuts in."""
    wall = np.zeros((N + 8, N + 8), bool)
    for x, y in loop:
        if -4 <= x < N + 4 and -4 <= y < N + 4:
            wall[y + 4, x + 4] = True
    out = np.zeros_like(wall)
    out[0, 0] = True
    while True:
        p = np.pad(out, 1)
        more = out | ((p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]) & ~wall)
        if (more == out).all():
            return (~out & ~wall)[4:-4, 4:-4]
        out = more


BOOT = {
    20: [(8, 0), (10, 0), (12, 2), (14, 2), (16, 0), (18, 0), (18, 6), (17, 11), (18, 15), (17, 19), (14, 19), (14, 16.4), (12, 16.4),
         (9, 19), (1, 19), (0, 17), (2, 15), (6, 13.4), (8.4, 10.4), (8.4, 6)],
    16: [(7, 1), (10, 1), (15, 0), (15, 5), (14, 9), (15, 13), (14, 16), (12, 16), (12, 14), (10, 14), (7, 16), (1, 16),
         (0, 14.6), (2, 12.8), (5, 11.4), (7.2, 9), (7, 5)],
}


# the seam between a boot's foot and its shaft, in a duller tube
SEAM = {20: [(9, 10), (10, 11), (11, 12), (12, 12), (13, 12), (14, 11), (15, 11), (16, 10)],
        16: [(8, 9), (9, 10), (10, 10), (11, 10), (12, 9), (13, 9)]}


def boot(x, y, tall):
    """The boot sign, its toe to the left: (x, y) is its top left corner."""
    return tube(poly_line([(x + a, y + b) for a, b in BOOT[tall]]), True)


def poly_line(pts):
    """A dense line through points with straight sides, closed."""
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        for t in np.linspace(0, 1, 40, endpoint=False):
            out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
    return out


def halo(cells, reach):
    """How much light a set of tubes throws on each pixel of the wall, 0..1."""
    d = np.full((N, N), 99.0)
    for x, y in cells:
        d = np.minimum(d, np.hypot(XX - x, YY - y))
    return np.round(np.exp(-d / reach) * (d < 4.5 * reach) * 14) / 14


# ---- the street

def wall(T, q):
    """One brick front: x0, x1, top, foot, ramp, tone, with its cornice and soft single bricks."""
    x0, x1, top, foot, name, tone = q['wall']
    course = np.floor(YY / 2)
    b = _hash(np.floor((XX + 2 * np.mod(course, 2)) / 4), course, q['seed'])
    s = tone + 0.5 * (b > 0.72) - 0.5 * (b < 0.22) - 0.7 * ease((YY - top) / (foot - top))
    T.put(box(x0, top, x1, foot), name, s)
    T.put(box(x1, top, x1, foot), name, tone - 1.4)
    T.put(box(x0, top, x1, top), 'tn_nashville_slate', q['trim'] + 1.4)
    T.put(box(x0, top + 1, x1, top + 1), 'tn_nashville_slate', q['trim'])
    T.put(box(x0, top + 2, x1, top + 2), name, tone - 1.8)
    for x, w, h in q.get('stacks', ()):
        T.put(box(x, top - h, x + w - 1, top - 1), name, tone - 0.6)
        T.put(box(x + w - 1, top - h, x + w - 1, top - 1), name, tone - 1.8)
        T.put(box(x, top - h, x + w - 1, top - h), 'tn_nashville_slate', q['trim'])
    for x, y, w, h, lit in q.get('panes', ()):
        half = y + h // 2
        if lit:
            T.put(box(x, y, x + w - 1, y + h - 1), 'tn_lamp', np.where(YY < half, lit + 1, lit))
        else:
            T.put(box(x, y, x + w - 1, y + h - 1), 'tn_nashville_road', np.where(YY < half, 4.0, 2.0))
        T.put(box(x, y + h, x + w - 1, y + h), 'tn_nashville_slate', q['trim'])
    for x, y, w, low, lit in q.get('shops', ()):
        T.put(box(x - 1, y - 1, x + w, low), 'tn_nashville_slate', 1.4)
        T.put(box(x, y, x + w - 1, low - 2), 'tn_lamp', np.where(YY < y + 2, lit + 1, lit))
        for i in range(x + 1, x + w - 1):                       # goods on the sill, of unlike heights
            h = int(2.6 * _hash(i // 2, y, 6))
            T.put(box(i, low - 1 - h, i, low - 2), 'tn_lamp', 4.2)
        if w > 8:
            T.put(box(x + 4, y, x + 4, low - 2), 'tn_nashville_slate', 2.0)
    for x, y, w, low, name2, tone2 in q.get('doors', ()):
        T.put(box(x, y, x + w - 1, low), name2, tone2)
        T.put(box(x, y, x + w - 1, y + 1), 'tn_lamp', 6.4)


def awning(T, P):
    """The busker's awning: a slanting striped cloth with a scalloped hem, and the warm light under it."""
    x0, x1, top, deep = P['awning']
    T.put(box(x0 - 1, top + deep, x1 + 1, P['foot'] - 1) & (T.name != T.index('tn_lamp')), 'tn_nashville_brick',
          7.6 - 2.2 * (YY - top - deep) / (P['foot'] - top - deep))
    for j in range(deep):
        a, b = x0 - (j + 1) // 2, x1 + (j + 1) // 2
        stripe = np.mod(np.floor((XX - x0 + 30) / 3), 2)
        T.put(box(a, top + j, b, top + j), 'tn_rust', np.where(stripe > 0, 5.0, 8.4) - 0.5 * j)
    a, b = x0 - deep // 2, x1 + deep // 2
    hem = (np.mod(XX - x0 + 30, 3) == 1) & box(a, top + deep, b, top + deep)
    T.put(hem, 'tn_rust', np.where(np.mod(np.floor((XX - x0 + 30) / 3), 2) > 0, 3.6, 7.0))


BUSKER = {
    'down': ['..hhh....',
             '.hhhhh...',
             '.hssss...',
             '..sss....',
             '.jjjj..ws',
             'jjjjjjws.',
             'jjgggwj..',
             'jjggkg...',
             '.jsgg....',
             '..ggbb...',
             '..bbbb...',
             '..bb.bb..',
             '..bb.bb..',
             '..dd.dd..'],
}
BUSKER['up'] = BUSKER['down'][:6] + ['jjsggwj..', 'jgggkg...', '.gggg....'] + BUSKER['down'][9:]
INK = {'h': ('tn_timber', 1.0), 's': ('tn_timber', 4.4), 'j': ('tn_teal', 2.6), 'w': ('tn_timber', 1.6),
       'g': ('tn_rust', 5.4), 'k': ('tn_timber', 0.6), 'b': ('tn_nashville_slate', 1.0), 'd': ('tn_timber', 0.4)}


# ---- the plan

PLAN = {
    True: dict(
        sky=[(0, 2.8), (5, 4.0), (10, 5.4), (15, 6.6)], clouds=[(33, 4, 6), (58, 2, 5)],
        walls=[dict(wall=(0, 25, -4, 38, 'tn_nashville_brick', 4.6), seed=3, trim=4.4,
                    shops=[(2, 34, 14, 38, 6.4)], doors=[(20, 31, 4, 38, 'tn_nashville_road', 2.4)]),
               dict(wall=(26, 41, 13, 38, 'tn_nashville_slate', 4.4), seed=5, trim=5.6, stacks=[(29, 3, 3)],
                    panes=[(33, 16, 6, 4, 6.2)], shops=[(37, 29, 4, 37, 5.6)]),
               dict(wall=(42, 63, 8, 38, 'tn_nashville_brick', 5.0), seed=9, trim=4.6, stacks=[(57, 4, 4)],
                    shops=[(50, 33, 12, 38, 6.6)], doors=[(44, 32, 4, 38, 'tn_nashville_road', 2.2)])],
        guitar='large', boot=(43, 11, 20), awning=(28, 39, 22, 3), busker=(27, 39),
        foot=39, kerb=41, drip=(41, 26)),
    False: dict(
        sky=[(0, 1.6), (12, 2.2), (25, 2.9), (27, 3.4), (30, 4.6), (36, 6.4)], clouds=[],
        walls=[dict(wall=(0, 20, 27, 46, 'tn_nashville_brick', 4.6), seed=3, trim=4.4),
               dict(wall=(0, 9, -4, 46, 'tn_nashville_brick', 4.6), seed=3, trim=4.4),
               dict(wall=(21, 42, 29, 46, 'tn_nashville_slate', 4.4), seed=5, trim=5.6, shops=[(37, 37, 4, 45, 5.6)]),
               dict(wall=(43, 63, 26, 46, 'tn_nashville_brick', 5.0), seed=9, trim=4.6),
               ],
        guitar='small', boot=(46, 29, 16), awning=(25, 39, 31, 2), busker=(27, 47),
        foot=47, kerb=49, drip=(41, 34)),
}


def swell(p, a, b, c, d):
    """0..1 by pose: up from a to b, held, down from c to d."""
    return float(ease((p - a) / (b - a)) * (1 - ease((p - c) / (d - c))))


def levels(p):
    """How lit each string and the boot are at pose p, 0..1."""
    down = [ease((p - 2 - 0.6 * i) / 5.0) for i in range(2)]
    up = [ease((p - 9 - 5 * i) / 5.5) for i in range(2)]
    return [float(1 - d + d * u) for d, u in zip(down, up)], swell(p, 12, 18, 21, 28)


DROP = {24: 0.0, 25: 0.12, 26: 0.5, 27: 1.0}            # how far the late drip has fallen, by pose
RING = {28: (['oo'], 8.0), 29: (['.oo', 'o..', '.oo'], 7.6), 30: (['..ooo', 'oo...', '..ooo'], 6.8),
        31: (['...ooo', '.oo...', 'o.....', '.oo...', '...ooo'], 5.8)}     # the ring's left half, and its tone


CALM = (XX >= 10) & (XX <= 54) & (YY <= 27)
_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    S, B = Tones(), Tones()
    S.put(YY < N, 'tn_dusk', whole(np.interp(YY, [a for a, _ in P['sky']], [b for _, b in P['sky']]), 8))
    for x, y, w in P['clouds']:
        S.put(box(x - w, y, x + w, y) | box(x - w + 3, y + 1, x + w + 2, y + 1), 'tn_dusk', np.where(YY == y, 6.4, 5.6))
    for q in P['walls']:
        wall(B, q)
    foot, kerb = P['foot'], P['kerb']
    B.put(box(0, foot, 63, kerb - 1), 'tn_nashville_slate', 3.2 + 0.8 * (_hash(np.floor((XX + 3 * np.mod(YY, 2)) / 5), YY, 4) > 0.6))
    B.put(box(0, kerb, 63, kerb), 'tn_nashville_slate', 5.6)
    awning(B, P)
    G = guitar(P['guitar'])
    G['boot'] = boot(*P['boot'])
    bx, by, tall = P['boot']
    G['seam'] = [(bx + a, by + b) for a, b in SEAM[tall]]
    G['boot glass'] = inside(G['boot'])
    H = {'pink': halo(G['body'] + G['head'] + G['bridge'], 2.4), 'teal': halo(G['boot'], 2.4),
         'gold': [halo(s, 1.5) for s in G['strings']]}
    _STILL[art] = S, B, G, H
    return _STILL[art]


def ink(im, cells, name, step):
    for x, y in cells:
        if 0 <= x < N and 0 <= y < N:
            im[y, x] = colours(name, np.array(step))


def column(cells, width=1.2):
    """How much of a sign stands over each column, 0..1, softened."""
    c = np.zeros(N)
    for x, _ in cells:
        c += np.exp(-((np.arange(N) - x) / width) ** 2)
    return np.clip(c / 5.0, 0, 1)


RIPPLES = [2, 4, 7, 9, 12, 15, 19]     # rows below the kerb where one band of ripples ends and the next begins


def road(im, P, p, G, strings, warm):
    """The wet road: violet sheen, then each light's streaks down its own columns."""
    top = P['kerb'] + 1
    on = YY >= top
    d = YY - top
    s = 2.6 + 0.9 * np.exp(-d / 5.0) + 0.9 * (vn(XX * 0.35, YY * 1.4, 2.2, 31) - 0.5) - 0.5 * d / 22
    im[on] = colours('tn_nashville_road', whole(s, 2))[on]
    # rows of ripples deepen toward us; each row of them slides its strands a little and breaks some of them
    d = np.maximum(d, 0)
    band = np.searchsorted(RIPPLES, d, side='right').astype(float)
    shift = np.round((0.7 + 0.035 * d) * 2.0 * (_hash(0 * XX, band, 12) - 0.5))
    if 22 <= p <= 27:                                       # the streaks tremble once and settle
        shift = shift + np.where(np.mod(band, 3) == 1, 1, 0)
    xs = np.clip(XX + shift, 0, N - 1).astype(int)
    fade = np.clip(1.15 - d / (N - top) * 0.70, 0, 1)
    strands = {v: np.clip(-0.30 + 2.3 * vn(XX, 0 * XX, 1.9, v), 0.10, 1)[YY.astype(int), xs] for v in (41, 46)}
    broken = _hash(np.floor(xs / 3.0), band, 19) < 0.16 + 0.018 * d
    kinds = [('tn_lamp', column(P['warm'], 0.8) * 0.9, 1.0), ('tn_pink', column(G['body'] + G['head'], 1.5), 1.0),
             ('tn_teal', column(G['boot'], 1.5), 0.86 + 0.28 * warm)]
    kinds += [('tn_lamp', column(G['strings'][i][-9:], 0.6) * 0.75, strings[i]) for i in range(len(G['strings']))]
    px, py = P['drip'][0], top + 3                          # a still puddle by the kerb, where the late drip lands
    pool = ((XX - px) / 6.6) ** 2 + ((YY - py) / 2.6) ** 2 <= 1
    for name, c, level in kinds:
        strand = strands[46 if name == 'tn_teal' else 41]
        w = np.clip(c[xs] * fade * strand * np.where(broken, 0.62, 1.0) * np.where(pool, 0.12, 1.0), 0, 1)
        w = np.round(w * 8) / 8
        col = colours(name, whole(1.4 + 5.2 * w * level, 2))
        a = ease(w / 0.5)[..., None] * (0.35 + 0.65 * min(1, level))
        im[on] = (im * (1 - a) + col * a)[on]
    im[pool] = 0.45 * im[pool] + 0.55 * colours('tn_nashville_road', np.array(5.0))


def frame_at(p, art):
    P = PLAN[art]
    S, B, G, H = still(art)
    strings, warm = levels(p)
    im = np.zeros((N, N, 3))
    S.lay(im, 8)
    B.lay(im)
    bricks = np.isin(B.name, [B.index(n) for n in ('tn_nashville_brick', 'tn_nashville_slate', 'tn_nashville_road')])[..., None]
    for h, tint, k in [(H['pink'], '#E0509C', 0.66), (H['teal'], '#3C94B8', 0.56 + 0.20 * warm)] \
            + [(h, '#FF9050', 0.10 * v) for h, v in zip(H['gold'], strings)]:
        im = np.where(bricks, im + (arr(tint) - im) * k * h[..., None], im)
    x0, x1, top, deep = P['awning']
    ax = (x0 + x1) / 2
    under = np.exp(-((XX - ax) / (0.62 * (x1 - x0))) ** 2) * ease(1 - (YY - top - deep) / (P['foot'] + 5 - top - deep)) \
        * (YY >= top + deep) * (YY <= P['kerb'])
    under = np.round(under * 8) / 8
    im = np.where(bricks, im * (1 - 0.5 * under[..., None]) + arr('#FFC080') * 0.5 * under[..., None], im)
    P.setdefault('warm', [(x + i, 0) for q in P['walls'] for x, y, w, low, lit in q.get('shops', ()) for i in range(w) for _ in range(2)]
                 + [(x, 0) for x in range(x0, x1 + 1) for _ in range(3)])
    top_of_road = P['kerb'] + 1
    road(im, P, p, G, strings, warm)
    for glass, name, step in ((G['glass'], 'tn_pink', 2.5), (G['neck'], 'tn_pink', 1.4), (G['board'], 'tn_pink', 0.2),
                              (G['boot glass'], 'tn_teal', 1.2 + 0.6 * warm)):
        im[glass] = colours(name, np.array(whole(step, 4)))
    ink(im, G['body'] + G['head'] + G['bridge'], 'tn_pink', 7.4)
    ink(im, G['boot'], 'tn_teal', 6.8 + 1.4 * warm)
    ink(im, G['pegs'], 'tn_lamp', 6.0)
    ink(im, G['seam'], 'tn_teal', 4.2 + 0.8 * warm)
    for s, v in zip(G['strings'], strings):
        ink(im, s, 'tn_lamp', 3.0 + 4.8 * round(v * 8) / 8)
    F = Tones()
    x, y0 = P['drip']
    if p in DROP:
        y = int(round(y0 + (top_of_road + 2 - y0) * DROP[p]))
        F.dot(x, y, 'tn_nashville_slate', 9.0)
        F.dot(x, y - 1, 'tn_nashville_slate', 7.4)
    if p in RING:                                           # one ring in the puddle where it lands
        rows, step = RING[p]
        F.sprite([q + q[-2::-1] for q in rows], x - len(rows[0]) + 1, top_of_road + 3 + len(rows) // 2, {'o': ('tn_nashville_road', step)})
    pose = 'up' if 6 <= p < 24 and (p // 2) % 2 else 'down'
    F.sprite(BUSKER[pose], P['busker'][0], P['busker'][1], INK)
    F.lay(im)
    if not art and p:                                       # nothing beside the clock changes
        im[CALM] = frame_at(0, art)[CALM]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'neon')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('tn_dusk', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_DARK, skies=skies)
    pk.finish(problems, code)
