"""custer-bison-road: bison stroll across a park road in the Black Hills while a short line of cars waits, for the South Dakota series on a 64x64 LED panel.

The picture. A pale park road comes toward us and bends away between pine hills. A bull, a cow and her calf walk across it close to us; three small plain cars of no real make wait in the bend behind them. Green June
meadow lies on both verges, ponderosas stand at the sides, and a rounded granite outcrop in grey-violet breaks out of the wooded hill. Warm afternoon light comes from the left; shade is violet green.

The story, once a loop (48 frames at 200 ms). The bull stands on the road, then walks on and leaves at the right; the cow follows; the calf stops to look at the cars, falls behind and trots to catch up. The road is
nearly clear: the first car's side lights glow softly and it creeps forward two pixels. Then the next bull steps onto the road, and the car dims its lights and eases back to leave him room. He ends where the loop began.

The walk. Every step moves an animal three pixels, and a hoof on the ground keeps its own pixels while the body passes over it. The animals take turns on the three-frame beat, so that no step changes much at once.

The face. The hills, the cars and the animals are a little smaller and lie below the date; pines rise in the side columns. Nothing at x 10-54 above row 28 changes."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'custer-bison-road'
FRAMES, SPEED = 48, 200
META = {"title": "Bison on the Road", "category": "nature",
        "description": "Bison stroll across a park road in the Black Hills of South Dakota while a short line of cars waits: a bull, a cow and a calf that trots to catch up. "
                       "#southdakota #bison #pixelart"}
TEXT = ('#1C1250', '#520A30')         # the series' day pair, dark on pale

# the opener's ramps (badlands_sunrise.py), those this picture uses: shadow .. full light, 11 steps (0-10)
pk.register_ramps({
    # clear June day sky: deep blue (0-2), sky blue (3-4), pale blue (5-6), lilac pearl (7-8), cream (9-10)
    'sd_day': pk.make_ramp(['#4488D8', '#6CAEEC', '#9CCEF6', '#CCE2F8', '#F2E6F0', '#FFF2D4']),
    # thunderheads and haze: violet blue (0-2), lilac (3-4), mauve rose (5-6), peach (7-8), cream (9-10)
    'sd_cloud': pk.make_ramp(['#5A62B0', '#8484CC', '#B4A2DA', '#E8BCD2', '#FFD8C0', '#FFF6E0']),
    # badlands cream beds, sand and gravel: violet shade (0-2), mauve (3-4), rose (5-6), peach cream (7-8), cream (9-10)
    'sd_cream': pk.make_ramp(['#544A9C', '#8672BC', '#BE92C2', '#F0B4AE', '#FFDCAE', '#FFF8DA']),
    # June grass: violet blue (0-1), teal (2-3), green (4-5), fresh green (6-7), evening gold green (8-10)
    'sd_grass': pk.make_ramp(['#1C2C64', '#1A5C6C', '#2E905C', '#70BA50', '#BCDC62', '#FAF4A0']),
    # far prairie in haze: blue (0-2), blue green (3-4), sea green (5-6), soft green (7-8), pale gold (9-10)
    'sd_prairie': pk.make_ramp(['#44609C', '#4E86A4', '#66A890', '#9CC884', '#D2E28C', '#FFF2B8']),
    # sweet clover and other yellow flowers: teal green (0-1), leaf green (2-3), gold green (4), gold (5-6), yellow (7-8), pale (9-10)
    'sd_clover': pk.make_ramp(['#1E5C68', '#4C9C54', '#C2D040', '#FCCE30', '#FFE65C', '#FFFAC0']),
    # pine and spruce: ink violet (0-1), blue spruce (2-3), pine (4-5), light green (6-7), sunlit (8-10)
    'sd_pine': pk.make_ramp(['#141C50', '#16405E', '#206660', '#468E58', '#98BE64', '#F2E494']),
    # Black Hills granite: deep violet (0-2), grey violet (3-4), lilac grey (5-6), rosy stone (7-8), sunlit (9-10)
    'sd_granite': pk.make_ramp(['#2A2860', '#50488C', '#8272B0', '#B89CC6', '#ECC4C4', '#FFEED0']),
    # red barn paint: wine (0-2), barn red (3-4), clear red (5-6), coral (7-8), sunlit edge (9-10)
    'sd_barn': pk.make_ramp(['#420E42', '#841A48', '#C82C40', '#F05844', '#FF9C70', '#FFDEB4']),
    # cream paint and white plumage: blue shade (0-2), pale blue (3-4), lilac white (5-6), cream (7-8), white (9-10)
    'sd_white': pk.make_ramp(['#5468B4', '#8698D4', '#BAC4EC', '#E6E0F2', '#FFF0DE', '#FFFEF4']),
    # wood, bark, posts: plum (0-2), violet brown (3-4), warm brown (5-6), honey (7-8), sunlit (9-10)
    'sd_wood': pk.make_ramp(['#2C1848', '#5C3458', '#945A5C', '#C88C70', '#F0C494', '#FFEEC6']),
    # steel, rails, roofs, tyres: ink (0-2), blue slate (3-4), steel blue (5-6), pale steel (7-8), sunlit (9-10)
    'sd_steel': pk.make_ramp(['#10163E', '#26326C', '#4A5A9C', '#7C90C6', '#B8C4E4', '#FFE8CC']),
    # coats of bison, deer and prairie dog, brown hair: ink plum (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-9), cream (10)
    'sd_hide': pk.make_ramp(['#24143C', '#52284A', '#8C4A4A', '#C07C5C', '#E8B484', '#FFEACA']),
    # lamps, lit windows, coals: plum (0-1), red rust (2-3), orange (4-5), amber (6-7), cream (8-10)
    'sd_lamp': pk.make_ramp(['#401A56', '#94305A', '#E4603C', '#FFA63A', '#FFD870', '#FFF8D4']),
    # plain warm cloth: wine (0-1), brick (2-4), orange (5-6), apricot (7-8), cream (9-10)
    'sd_warm': pk.make_ramp(['#44163E', '#8C3040', '#D25C3C', '#F69A50', '#FFD290', '#FFF6DE']),
    # plain cool cloth and denim: ink (0-2), navy (3-4), denim (5-6), pale denim (7-8), sunlit (9-10)
    'sd_cool': pk.make_ramp(['#12183E', '#1E3870', '#3666A4', '#669CCE', '#AED2EA', '#FCF6E8']),
})
FINE = ('sd_day',)                    # laid in quarter steps; the others in half steps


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


def inks(ramp, light=0.0, **more):
    """The legend of a sprite drawn in one ramp: j .. s its steps 0 .. 9; more: other letters, each (ramp, step)."""
    return dict({ch: (ramp, i + light) for i, ch in enumerate('jklmnopqrs')}, **more)


# ---- sky

def sky(T, stops, glow=None, ramp='sd_day'):
    """The sky: stops of (row, step of the ramp); glow: (column, row, reach, lift, how flat it lies) round a low sun or lamp."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def thunderhead(T, lobes, base, ramp='sd_cloud', lit=8.0, dark=3.4, sun=-1):
    """A far thunderhead on a level base row: lobes of (column, row, radius across, radius up), back ones first, few, large and unlike. Each is shaded as its own ball, lit on the sun's side (-1 left, 1 right), and
    every lobe away from the sun lies a tone lower."""
    cols = [x for x, _, _, _ in lobes]
    for x, y, a, b in lobes:
        u, v = (XX - x) / a, (YY - y) / b
        on = (u * u + v * v <= 0.98 + 0.55 * (vn(XX, YY, 2.6, 41) - 0.5)) & (YY <= base)        # a little ragged, or it is a ball
        far = (x - min(cols)) / max(1, max(cols) - min(cols))
        far = far if sun < 0 else 1 - far
        ball = 1.25 - np.hypot(u - 0.45 * sun, v + 0.5)          # 1.25 at the brightest spot, high on the sunny side, falling evenly round it
        tone = np.select([ball > 0.62, ball > 0.2, ball > -0.2], [lit, lit - 1.2, (lit + dark) / 2], dark)
        T.put(on, ramp, np.clip(tone - 1.5 * far - 1.0 * (YY >= base), 0, 9.5))


# ---- animals and cars. In every sprite the letters j k l m n o p q r s are steps 0 .. 9 of the sprite's own ramp.

# each animal walks to the right. body: its rows without the legs; hips: (column, last body row, near side?, place in the gait) for each leg, its column counted at the left of a 2 px leg (1 px for the calf); long: rows of leg
BULL = dict(body=['.............qqrp.......',
                  '...........rponnnn......',
                  '.........rqpnnnnnmm.....',
                  '........rqpnnnnnmmmm....',
                  '......rrqppnnnnmmmmml...',
                  '..rrrrrqqppnnnnnmmmmlH..',
                  '.rqqqqqpppponnnnmmmlkHk.',
                  'oqqqqpppppponnnmmmllHkk.',
                  'oqqpppppppponnnmmmlkkkk.',
                  'mqqpppppppponnmmmmlkkkkk',
                  'mpppppppppoonmmmmllkkekk',
                  'mppppppppoonnmmmmllkkkkk',
                  'l.oppppoooommmmmmllkkkkk',
                  'l.oooo....mmmmmmllkkkkkk',
                  'l..........mmmll..kkkkk.',
                  '............ll....kkkk..',
                  '..................jkk...',
                  '...................j....'], foot=18, hips=[(2, 12, 1, 0), (11, 13, 1, 1), (6, 12, 0, 2), (15, 13, 0, 3)], near='n', far='l', wide=2, reach=(3, 0, -3, 0), air=(3,))
BULL_SMALL = dict(body=['...........qrq......',
                        '.........rponnn.....',
                        '.......rqpnnnnmm....',
                        '.....rrqppnnnnmmm...',
                        '.rrrrqqpppnnnmmmml..',
                        'oqqqqppppponnmmmlkHk',
                        'oqqppppppponnmmmlHkk',
                        'mqpppppppponmmmlkkk.',
                        'mppppppppoonmmmlkkek',
                        'm.oppppooonmmmllkkkk',
                        'l.ooo...mmmmmmllkkkk',
                        'l........mmmll.kkkk.',
                        '..........ll...kkk..',
                        '...............jk...'], foot=15, hips=[(2, 9, 1, 0), (9, 10, 1, 1), (5, 9, 0, 2), (12, 10, 0, 3)], near='n', far='l', wide=2, reach=(3, 0, -3, 0), air=(3,))
COW = dict(body=['.......qrq.....',
                 '.....rponnn....',
                 '..rrrpponmmm...',
                 '.rqqqpponnmmkH.',
                 'oqqpppponmmlHk.',
                 'oqpppponnmmlkk.',
                 'mppppoonnmmlkek',
                 'm.oppoonmmmlkkk',
                 'l.oo...mmm.lkk.',
                 '...........kk..'], foot=12, hips=[(2, 7, 1, 0), (7, 8, 1, 1), (4, 7, 0, 2), (9, 7, 0, 3)], near='n', far='l', wide=1, reach=(2, -1, -2, 1), air=(2, 3))


def walker(T, A, x, foot, step, rest=False):
    """One bison with its first column at x and its hooves on row foot. step: how many steps it has taken. A leg's round takes four poses: reach is how far its hoof stands from the hip in each, air the poses in which it is off the ground. Between two poses on the ground the hoof keeps its pixels while the body passes over it."""
    key = inks('sd_hide', H=('sd_hide', 8.4), e=('sd_hide', 3.4))
    top = foot - A['foot']
    for near in (0, 1):
        for col, row, side, at in A['hips']:
            if side != near:
                continue
            q = (step + at) % 4
            dx, up = A['reach'][q], int(q in A['air'] and not rest)
            tone = key[A['near'] if near else A['far']]
            was = None
            for y in range(top + row, foot + 1 - up):
                u = (y - top - row) / max(1, foot - top - row)
                bend = int(round(dx * u)) + (1 if up and u > 0.3 else 0)
                if was is None:
                    was = bend
                if A['wide'] == 1 and bend != was:               # a thin leg stays joined where it leans
                    T.dot(x + col + bend, y - 1, *tone)
                was = bend
                for c in range(A['wide']):
                    last = y >= foot - up
                    T.dot(x + col + bend + c, y, tone[0], tone[1] - (1.6 if last else 0) - (0.8 if c else 0))
        if not near:
            T.sprite(A['body'], x, top + len(A['body']) - 1, key)


# the calf, orange-tan, walking to the right: standing, a trot in two drawings, looking round at the cars
CALF = {'stand': ['.....o...', '.pppoppp.', 'pooonojpo', 'nooooooom', 'm.nnno.m.', '..n..n...', '..m..m...', '..m..m...', '..l..l...'],
        'reach': ['.....o...', '.pppoppp.', 'pooonojpo', 'nooooooom', 'm.nnno.m.', '..n..n...', '.m...mm..', '.m....m..', 'l......l.'],
        'gather': ['.....o...', '.pppoppp.', 'pooonojpo', 'nooooooom', 'm.nnno.m.', '..n..n...', '..mm.m...', '...m.m...', '...l.l...'],
        'look': ['....n.pp.', '.ppponpjp', 'pooooooom', 'noooooo.m', 'm.nnno...', '..n..n...', '..m..m...', '..m..m...', '..l..l...']}


def calf(T, pose, x, foot):
    T.sprite(CALF[pose], x, foot, inks('sd_warm', 0.6, j=('sd_hide', 0.6), m=('sd_hide', 4.2), l=('sd_hide', 2.6)))


# a plain small car of no real make, coming toward us and a little to the left, in three sizes. c d e paint: roof and bonnet, front, shaded side; g glass, G its sunny corner, w lamp, a side light, k tyres and shade, b bumper
CARS = [['..dccccc..',
         '.dGGggge..',
         '.dGgggge e',
         'ccccccccee',
         'cwdddddwee',
         'dadddddaee',
         'bbbbbbbbek',
         'kkkkkkkkk.'],
        ['.dcccc..',
         '.dGggge.',
         'cccccce.',
         'wddddwee',
         'bbbbbbek',
         'kkkkkkk.'],
        ['.cccc..',
         '.Ggge..',
         'ccccce.',
         'wddwee.',
         'kkkkkk.']]
PAINT = [('sd_cool', 0.0), ('sd_clover', 0.6), ('sd_barn', 0.0)]


def car(T, i, x, foot, glow=0.0):
    """Car number i with its first column at x and its tyres on row foot; glow: how far its side lights are on, 0 to 1."""
    ramp, up = PAINT[i]
    key = dict(c=(ramp, 7.6 + up), d=(ramp, 5.8 + up), e=(ramp, 3.8 + up), g=('sd_steel', 2.4), G=('sd_steel', 5.4), w=('sd_white', 5.6 + 4.0 * glow), a=('sd_lamp', 5.0 + 3.6 * glow) if glow else (ramp, 4.6 + up), b=('sd_steel', 5.6), k=('sd_steel', 0.8))
    T.sprite(CARS[i], x, foot, key)

# ---- the land

def hill(T, line, ramp, lit, dark, scale=7.0, seed=1):
    """A smooth hill under a hand-laid skyline (column, row), in broad leaning patches of light and shade."""
    top = np.round(curve(line, XX))
    n = vn(XX + 0.9 * YY, YY * 0.7, scale, seed)
    T.put(YY >= top, ramp, whole(dark + (lit - dark) * np.clip((n - 0.35) * 3, 0, 1), 1))


def crown(T, x, foot, tall, light=0.0):
    """One pine of a far wood: a narrow pointed crown that widens downward, sunlit on the left and violet green on the right."""
    half = max(1.2, tall * 0.30)
    for j in range(tall):
        w = half * ((j + 1) / tall) ** 0.75 * (0.80 if j % 3 == 2 else 1.0)
        for c in range(-int(round(w)), int(round(w)) + 1):
            side = 6.4 if c < 0 else 4.6 if c == 0 else 2.4
            T.dot(x + c, foot - tall + 1 + j, 'sd_pine', side - 1.8 * (j / tall) + light)


def wood(T, inside, size, gap, seed, light=0.0):
    """A pine wood on a slope: crowns on a jittered lattice, far ones first. inside(x, row): does a tree stand there; size, gap: their height and spacing, each (far, near) over the rows 18 to 46."""
    rnd = np.random.RandomState(seed)
    y = 14.0
    while y < 52:
        t = min(1, max(0, (y - 18) / 28))
        s, g = size[0] + t * (size[1] - size[0]), gap[0] + t * (gap[1] - gap[0])
        x = -2 + rnd.uniform(0, g)
        while x < N + 2:
            xx, yy = x + rnd.uniform(-0.8, 0.8), y + rnd.uniform(-1.2, 1.2)
            tall = max(3, int(round(s * rnd.uniform(0.75, 1.3))))
            if inside(xx, yy):
                crown(T, int(round(xx)), int(round(yy)), tall, light + rnd.uniform(-0.7, 0.5))
            x += g
        y += 0.9 * g


def stone(T, lumps):
    """A low rounded granite outcrop, wider than tall: lumps of (column, foot row, half width, height), back ones first. Each is a worn dome in flat tones, sunlit on the left, split by one leaning crack and a level one."""
    for x, foot, a, h in lumps:
        u, v = (XX - x) / a, (foot + 0.5 - YY) / h
        on = (np.abs(u) ** 2.8 + np.clip(v, 0, 2) ** 2.8 <= 1) & (YY <= foot)
        s = np.where(u < -0.45, 7.6, np.where(u < 0.2, 6.2, np.where(u < 0.65, 4.4, 3.0))) + np.where(v > 0.78, 0.8, 0) - np.where(v < 0.3, 1.2, 0)
        T.put(on, 'sd_granite', whole(s + 1.2 * (vn(XX + 0.6 * YY, YY, 2.6, 5 + x) - 0.5), 1))
        if a >= 4:
            T.put(on & (XX == np.round(x + 0.15 * a + 0.5 * (foot - YY) * a / h * 0.5)) & (v > 0.2), 'sd_granite', 2.2)
            T.put(on & (YY == foot - round(0.45 * h)) & (u < 0.1) & (u > -0.75), 'sd_granite', 4.0)


# a ponderosa beside the road: clumps of needles as (columns from the trunk, rows above its foot, half width, half height), back ones first, on alternate sides of a tall bare trunk
PINES = {'tall': (44, [(0, 44, 2, 2), (-2, 41, 3, 2), (2, 39, 4, 2), (-3, 35, 4, 2), (3, 32, 5, 2), (-4, 28, 5, 2), (1, 26, 4, 2), (4, 23, 5, 2), (-3, 19, 5, 2), (2, 17, 4, 2), (5, 14, 3, 1)]),
         'mid': (32, [(0, 32, 1, 2), (2, 29, 3, 2), (-2, 27, 3, 2), (3, 24, 4, 2), (-3, 21, 4, 2), (1, 18, 4, 2), (4, 15, 4, 2), (-3, 12, 4, 2), (2, 9, 3, 1)])}


def ponderosa(T, kind, x, foot, flip=False):
    """One near ponderosa: a warm bare trunk, orange toward the sun, and flat ragged clumps with sky between them."""
    tall, clumps = PINES[kind]
    way = -1 if flip else 1
    for y in range(foot - min(up for _, up, _, _ in clumps) - 1, foot + 1):
        w = 3 if kind == 'tall' else 2
        for c in range(w):
            T.dot(x + c, y, 'sd_wood', (6.8, 4.8, 2.8)[c] - (0.8 if (y * 5 + c) % 7 == 0 else 0))
    for i, (dx, up, a, b) in enumerate(clumps):
        cx, cy = x + way * dx + 0.5, foot - up
        u, v = (XX - cx) / (a + 0.4), (YY - cy) / (b + 0.4)
        on = u * u + np.abs(v) ** 1.6 <= 1.02 + 0.8 * (vn(XX, YY, 1.6, 20 + i) - 0.5)
        s = 4.4 - 1.5 * u - 1.9 * v + 1.2 * (vn(XX, YY, 1.5, 40 + i) - 0.5)
        T.put(on, 'sd_pine', whole(np.clip(s, 1.6, 7.4), 1))


def meadow(T, on, seed=3):
    """June grass in long soft level sweeps, sunlit, with a little violet-green shade."""
    n = vn(XX * 0.28, YY * 1.1, 2.6, seed) + 0.3 * (vn(XX, YY, 1.4, seed + 2) - 0.5)
    T.put(on, 'sd_grass', whole(5.6 + 3.2 * np.clip(n, 0, 1), 1))


def road(T, path, dashes):
    """The road: path gives (row, left edge, right edge) by hand from far to near, dashes the worn yellow marks on its middle as (first row, last row, share of the way across, width). Pale, with a gravel edge and a
    1 px dark line on the side away from the sun."""
    rows = [p[0] for p in path]
    a, b = (np.round(np.interp(YY, rows, [p[i] for p in path])) for i in (1, 2))
    on = (YY >= rows[0]) & (XX >= a) & (XX <= b)
    T.put(on, 'sd_granite', whole(7.5 + 0.7 * (vn(XX * 0.30, YY, 3.6, 8) > 0.5), 2))
    T.put(on & (XX < a + np.clip((YY - 34) / 14, 0.6, 2)), 'sd_cream', 8.4)
    T.put(on & (XX > b - np.clip((YY - 34) / 14, 0.6, 2)), 'sd_cream', 6.2)
    T.put((YY >= rows[0]) & (XX == b + 1), 'sd_grass', 2.6)
    for y0, y1, at, w in dashes:
        m = np.round(a + (b - a) * at)
        T.put(on & (YY >= y0) & (YY <= y1) & (XX >= m) & (XX < m + w), 'sd_clover', 5.4)
    return on


PLAN = {
    True: dict(
        sky=[(0, 1.0), (8, 2.75), (15, 5.75), (22, 9.0)], glow=(-4, 18, 30, 0.8, 0.4),
        cloud=([(33, 13, 6, 5), (26, 15, 6, 3), (41, 15, 6, 3)], 17, 'sd_cloud', 9.2, 4.4),
        far=[(0, 17), (12, 15), (24, 18), (36, 16), (50, 18), (63, 17)],
        left=[(0, 14), (10, 16), (20, 20), (30, 25), (38, 28), (44, 29), (63, 30)], right=[(0, 40), (30, 30), (38, 24), (46, 17), (54, 13), (63, 11)],
        path=[(27, 44, 53), (28, 41, 51), (30, 36, 47), (33, 31, 44), (37, 27, 43), (42, 22, 45), (48, 17, 48), (55, 11, 53), (63, 3, 59)],
        dashes=[(30, 30, 0.5, 2), (33, 34, 0.52, 1), (37, 39, 0.52, 1), (43, 46, 0.52, 2), (51, 55, 0.52, 2), (60, 63, 0.52, 3)],
        stones=[(57, 25, 7, 9), (50, 27, 5, 6), (60, 28, 5, 5), (12, 39, 3, 4), (17, 40, 4, 3)],
        near=[('tall', 2, 49, False), ('mid', 62, 43, True)],
        cars=[(24, 43), (32, 35), (39, 30)], bull=BULL, bull_at=35, cow_at=14, calf_at=4, rows=dict(bull=61, cow=57, calf=60)),
}
PLAN[False] = dict(
    PLAN[True], sky=[(0, 1.25), (12, 2.75), (22, 5.25), (30, 8.75)], glow=(-4, 26, 26, 1.2, 0.4),
    cloud=None, far=[(0, 28), (12, 27), (24, 29), (36, 28), (50, 29), (63, 28)],
    left=[(0, 25), (8, 27), (18, 30), (28, 33), (38, 35), (63, 36)], right=[(0, 46), (34, 36), (42, 32), (50, 28), (57, 25), (63, 23)],
    path=[(34, 43, 52), (35, 39, 50), (37, 34, 46), (40, 30, 44), (44, 25, 44), (49, 19, 47), (55, 12, 52), (63, 3, 59)],
    dashes=[(41, 42, 0.52, 1), (44, 46, 0.52, 1), (50, 53, 0.52, 2), (58, 62, 0.52, 2)],
    stones=[(56, 34, 6, 7), (50, 35, 4, 4), (12, 43, 3, 4), (16, 44, 3, 3)],
    near=[('tall', 2, 52, False), ('mid', 62, 49, True)],
    cars=[(26, 47), (33, 40), (38, 35)], bull=BULL_SMALL, bull_at=35, cow_at=14, calf_at=4, rows=dict(bull=61, cow=58, calf=60))


_STILL = {}


def still(art):
    """Everything that never moves, painted once."""
    if art in _STILL:
        return _STILL[art]
    P, T = PLAN[art], Tones()
    sky(T, P['sky'], P['glow'])
    if P['cloud']:
        thunderhead(T, *P['cloud'])
    hill(T, P['far'], 'sd_prairie', 3.0, 1.4, 9.0, 4)
    for side, seed in (('left', 5), ('right', 6)):
        hill(T, P[side], 'sd_grass', 6.6, 4.4, 6.0, seed)
        line = P[side]
        base = P['path'][0][0]
        wood(T, lambda x, y: y > float(curve(line, x)) + 1 and y < base + 4 + 0.10 * abs(x - 34) and (x < 34 if side == 'left' else x > 40), (4, 7), (3.4, 5.0), seed)
        if side == 'left':
            meadow(T, YY >= base + 3 + 2 * vn(XX, 0 * XX, 6.0, 2))
    meadow(T, (YY >= base + 2 + 2 * vn(XX, 0 * XX, 6.0, 2)) & (XX > 36))
    road(T, P['path'], P['dashes'])
    stone(T, P['stones'])
    for kind, x, foot, flip in P['near']:
        ponderosa(T, kind, x, foot, flip)
    uncross(T)
    _STILL[art] = T
    return T


# ---- the story

REST = {'bull': 0, 'cow': 0}          # the place in the gait in which each stands at the start of the loop
TURN = {'bull': 2, 'cow': 1, 'calf': 0, 'car': 0}          # on which frame of the three-frame beat each begins, so that they step by turns


def pose_at(k, who):
    """The pose, 0 to 31, of one mover at frame k."""
    return (beat((k + TURN[who]) % FRAMES) - beat(TURN[who])) % BEATS


def walk(art, who, p):
    """Where the bull or the cow is at pose p: (first column, steps taken, standing), or None while it is off the panel. It stands, walks off on the right, and comes in again on the left in time to stand in its first place."""
    A = PLAN[art]['bull'] if who == 'bull' else COW
    x0, go, back = PLAN[art][who + '_at'], *{'bull': (1, 31), 'cow': (3, 31)}[who]
    if p < go:
        return x0, REST[who], True
    x = x0 + 3 * (p - go + 1)
    if x < N - 1:
        return x, REST[who] + p - go + 1, False
    x = x0 - 3 * (back - p)
    if x + len(A['body'][0]) < 3:
        return None
    return min(x0, x), (REST[who] - max(0, back - p)) % 4, p >= back


def calf_walk(art, p):
    """The calf at pose p: (drawing, first column). It looks at the cars, falls behind, trots four pixels a pose until it is at its mother's heels and walks on with her."""
    x0 = PLAN[art]['calf_at']
    if p < 6:
        return 'look' if 2 <= p < 5 else 'stand', x0
    x = x0 + 4 * min(p - 5, 5) + 3 * max(0, p - 10)
    if x < N - 1:
        return ('reach', 'gather')[p % 2], x
    x = x0 - 3 * (32 - p)
    return (('reach', 'gather')[p % 2], x) if x > -6 else None


CREEP = {13: 1, 14: 1, **{p: 2 for p in range(15, 23)}, 23: 1, 24: 1}          # how far the first car has crept forward
GLOW = [(0, 0), (8, 0), (12, 1), (19, 1), (25, 0), (32, 0)]          # its side lights


def shadow(T, x, wide, foot):
    """The soft shadow of an animal on the ground, long to the right, away from the sun."""
    on = (np.abs((XX - x - wide / 2 - 2) / (wide / 2 + 1)) ** 2 + ((YY - foot) / 1.6) ** 2 <= 1) & (T.name != T.index('sd_clover'))
    T.step[on] = np.maximum(1.5, T.step[on] - 1.2)


def frame_at(k, art):
    P, T = PLAN[art], Tones()
    S = still(art)
    T.step, T.name, T.names = S.step.copy(), S.name.copy(), list(S.names)
    p = pose_at(k, 'car')
    for i in (2, 1):
        car(T, i, *P['cars'][i])
    x, foot = P['cars'][0]
    on = CREEP.get(p, 0)
    car(T, 0, x - on // 2, foot + on, float(np.interp(p, *zip(*GLOW))))
    at = walk(art, 'cow', pose_at(k, 'cow'))
    if at:
        shadow(T, at[0], 15, P['rows']['cow'])
        walker(T, COW, at[0], P['rows']['cow'], at[1], at[2])
    at = calf_walk(art, pose_at(k, 'calf'))
    if at:
        shadow(T, at[1], 7, P['rows']['calf'])
        calf(T, at[0], at[1], P['rows']['calf'])
    at = walk(art, 'bull', pose_at(k, 'bull'))
    if at:
        shadow(T, at[0], len(P['bull']['body'][0]), P['rows']['bull'])
        walker(T, P['bull'], at[0], P['rows']['bull'], at[1], at[2])
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'road')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('sd_day', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
