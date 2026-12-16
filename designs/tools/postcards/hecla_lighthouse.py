"""hecla-lighthouse: a small red and white wooden lighthouse on a limestone spit at Hecla Island on a calm dawn, for the Manitoba series on a 64x64 LED panel.

The picture. A small wooden light tower, white and shingled, tapers up from a red door to a bracketed gallery and a square red lantern under a pointed red roof: its left side warm in the dawn, its right side in lilac
shade. It stands on a long, low tongue of pale layered limestone that runs out from the right, with black spruce and a low willow at the root. Beyond it a wide, still lake meets a rose and peach sky under deep blue,
with thin mist along a far shore. On broken slabs in the near corner are white pelicans, one upright, one preening and one asleep, and a great blue heron stands in the shallows beside the tower's broken reflection.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The upright pelican opens its wings and folds them; another glides in low from the right, lands, rests a moment, turns and swims out the way it
came, drawing a small V; the heron takes one slow step, strikes, lifts a tiny fish, swallows it and stands as before. Meanwhile the lantern dims once as daylight grows and glows again at the loop's end, and the mist
drifts a few columns and back.

The face. The horizon is seven rows lower and the tower, drawn smaller, stands below the date, so the text has plain deep blue dawn sky. Nothing at x 10-54 above row 28 changes.

The shape of the tower follows the old wooden light at Gull Harbour (1898); the taller steel one beside it is left out.

Helpers to reuse: ledge (layered limestone between two hand-laid lines), PELICAN (ten poses of a white pelican), HERON (a heron's step, strike and catch), TOWER, IMAGE (a tower's reflection in level pieces), mist (a low far veil)."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hecla-lighthouse'
FRAMES, SPEED = 48, 200
META = {"title": "Hecla Island", "category": "nature",
        "description": "A small red and white wooden lighthouse stands on a limestone spit at Hecla Island on Lake Winnipeg at dawn, with white pelicans on the rocks and a great blue heron fishing in the shallows. "
                       "#manitoba #lighthouse #pixelart"}
TEXT = ('#FFF9E2', '#FFDC5E')          # the series' light pair: a clock in warm white and a date in canola yellow
TEXT_MAX_LUMA = 0.115

# The series' ramps, as set by its opener: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # storm sky, and night sky: ink blue (0-1), storm blue (2-4), blue (5-6), pale blue (7-8), silver (9-10)
    'mb_storm': pk.make_ramp(['#0C1848', '#18306E', '#284C94', '#4470B4', '#78A0D0', '#BCD4E8']),
    # big lake in low sun: deep blue (0-1), blue (2-3), periwinkle (4-5), rose (6-7), peach (8), gold (9-10)
    'mb_lake': pk.make_ramp(['#24468E', '#4672C0', '#8694D8', '#D8A2C6', '#FFC09A', '#FFE8A4']),
    # limestone and old stone: blue shade (0-2), lilac (3-4), pearl (5-6), cream (7-8), white (9-10)
    'mb_limestone': pk.make_ramp(['#505A9A', '#7E86BC', '#B2ACD0', '#DECCCC', '#F8E6C8', '#FFFAE8']),
    # aspen and willow leaf: blue shade (0-1), teal green (2-3), leaf green (4-5), yellow green (6-7), sunlit (8-10)
    'mb_aspen': pk.make_ramp(['#0E345C', '#186A66', '#40A256', '#92CC48', '#DEEA66', '#FFFAB6']),
    # black spruce: ink (0-2), blue spruce (3-4), spruce (5-6), light green (7-8), sunlit tips (9-10)
    'mb_spruce': pk.make_ramp(['#08163E', '#0E3250', '#165452', '#327C52', '#7CAE58', '#E2E08C']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'mb_wood': pk.make_ramp(['#281A48', '#58345A', '#945E50', '#CC925C', '#F2C686', '#FFEEC6']),
    # white paint, most of it in shade: blue (0-2), pale blue (3-4), lilac white (5-6), warm white (7-8), white (9-10)
    'mb_white': pk.make_ramp(['#4660B0', '#7A94D4', '#B2C2EC', '#E2DCF0', '#FFF0DA', '#FFFEF4']),
    # red paint: wine (0-1), dark red (2-3), red (4-5), coral red (6-7), sunlit edge (8-10)
    'mb_red': pk.make_ramp(['#38104A', '#7E1C4E', '#C62E3C', '#F05A3E', '#FF9C6E', '#FFDEB8']),
    # lamps, lit windows, and whatever stands in lamplight: night blue (0-1), plum (2), brick rose (3-4), orange (5-6), amber (7), yellow (8), cream (9-10)
    'mb_lamp': pk.make_ramp(['#1A2060', '#5A2E6C', '#C05054', '#FF9030', '#FFD05C', '#FFF6CC']),
    # foam, spray and mist: blue shade (0-2), pale blue (3-4), silver (5-6), pearl (7-8), warm white (9-10)
    'mb_mist': pk.make_ramp(['#5070BC', '#80A0DC', '#AEC8EE', '#D6E0F4', '#F6ECEC', '#FFFCF0']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'mb_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # this dawn's sky: storm blue (0-3), periwinkle (4), mauve (5), rose (6-7), peach (8), pale gold (9-10)
    'mb_hecla_sky': pk.make_ramp(['#1E3A82', '#3458A2', '#6A78C0', '#D48CB4', '#FFB88E', '#FFE6A0']),
    # thin mist on the far shore: violet (0-3), lilac (4-5), rose (6-7), peach (8-10)
    'mb_hecla_mist': pk.make_ramp(['#6E78C0', '#8C88CC', '#B09CD0', '#D4AACA', '#F0BEC0', '#FFD8C0']),
    # feathers in low sun: deep blue (0-1), blue (2-3), pale lilac (4-5), rose cream (6-7), white (8-10)
    'mb_hecla_feather': pk.make_ramp(['#3C5098', '#6E86C8', '#AAB6E2', '#E8D8E6', '#FFF4E0', '#FFFFF8']),
    # the heron: ink (0-1), slate blue (2-4), blue grey (5-6), pale (8-10)
    'mb_hecla_heron': pk.make_ramp(['#121A3E', '#2C3E70', '#4E669C', '#8296C4', '#C4CCE4', '#FFF6E8']),
    # bill, pouch and feet of a pelican: rust (0-2), orange (4-6), yellow orange (8-10)
    'mb_hecla_bill': pk.make_ramp(['#8A2C34', '#C8502C', '#F27C24', '#FF9C30', '#FFBE50', '#FFE08C']),
})
FINE = ('mb_hecla_sky', 'mb_lake')          # ramps laid in quarter steps; the others in half steps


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


def sky(T, stops, glow=None, ramp='mb_storm'):
    """The sky: stops of (row, step of the ramp), laid in quarter steps; glow: (column, row, reach, lift, how flat it lies) round a low sun."""
    s = np.interp(YY, [r for r, _ in stops], [v for _, v in stops])
    if glow:
        x, y, r, up, flat = glow
        s = s + up * np.exp(-((XX - x) / r) ** 2 - ((YY - y) / (flat * r)) ** 2)
    T.put(YY < N, ramp, whole(np.clip(s, 0, 10), 4))


def spruce(T, x, foot, tall, wide=None, seed=0, light=0.0, sun=-1, bare=0.14):
    """A narrow black spruce: drooping boughs on alternate sides at unlike heights round a hidden stem, lit toward the sun (-1 left, 1 right), a short bare trunk. light=-3 or so at dusk."""
    wide = wide or max(2, tall * 0.44)
    crown = int(round(tall * (1 - bare)))
    for j in range(tall):
        y = foot - tall + 1 + j
        if j >= crown:
            T.dot(x, y, 'mb_wood', max(0.6, 3.0 + light))
            continue
        u = (j + 1) / crown
        for side in (-1, 1):
            k, part = divmod(j + (2 if side > 0 else 0) + seed, 4)
            reach = wide / 2 * u ** 0.8 * (0.55 + 0.45 * part / 3) * (0.75 + 0.5 * float(_hash(float(k), float(side), seed)))
            for q in range(0, int(round(reach)) + 1):
                edge = q >= reach - 0.8
                T.dot(x + side * q, y, 'mb_spruce', whole(3.8 + (1.6 if side == sun else -1.0) + (0.9 if part == 1 else -0.7 if part == 3 else 0) + (0.7 if edge and side == sun else 0) + light, 1))



BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop

# ---- the lighthouse: white shingled boards, a warm side toward the dawn and a lilac one away from it, a gallery on brackets, a square lantern under a red roof
# a .. d the sunlit side bright to soft, w .. z the shaded side; r red in sun, R red in shade, e its bright edge; l L the lamp's panes; g a dark gap, k the underside of the gallery
TOWER = {
    'art': ['.......e.........',
            '......erR........',
            '.....errRR.......',
            '....errrRRR......',
            '...errrrRRRR.....',
            '....rlllrLR......',
            '....rlllrLR......',
            '....rlllrLR......',
            '....rrrrRRR......',
            '..aaaaaaxxxxx....',
            '..a.a.aax.x.x....',
            '..rrrrrrRRRRR....',
            '...a.kkkyy.x.....',
            '....abbbxxx......',
            '....abbbxxx......',
            '....abggxxxy.....',
            '...aabggxxxx.....',
            '...abbbbxxxx.....',
            '...acbbbyxxx.....',
            '...abbbbxxxxy....',
            '..aabbbbxxyxx....',
            '..aberrbxxxxx....',
            '..aerrrRxxxxx....',
            '..abrRrbxxxxxy...',
            '.aabrRrbyxxxxx...',
            '.abbrRrbxxxyxx...',
            '.abbrRrbxxxxxx...',
            '.ccbrRrbyyxxxyy..'],
    'face': ['......e.......',
             '.....erR......',
             '....errRR.....',
             '...errrRRR....',
             '...rlllrLR....',
             '...rlllrLR....',
             '...rrrrRRR....',
             '..aaaaaxxxx...',
             '..rrrrrRRRR...',
             '...a.kkyy.....',
             '...abbbxxx....',
             '...abggxxx....',
             '...abggxxxy...',
             '..aabbbxxxx...',
             '..abbbbxyxx...',
             '..aberrxxxx...',
             '..aerrrxxxxy..',
             '.aabrRrxxxxx..',
             '.abbrRryxxxx..',
             '.abbrRrxxxyx..',
             '.ccbrRryyxxyy.'],
}
TOWER_INK = dict(a=('mb_white', 8.6), b=('mb_white', 7.4), c=('mb_white', 6.4), w=('mb_white', 4.5), x=('mb_white', 3.4), y=('mb_white', 2.4),
                 e=('mb_red', 7.0), r=('mb_red', 5.2), R=('mb_red', 3.0), g=('mb_storm', 2.0), k=('mb_white', 1.0))


def tower(T, x, foot, kind, lamp):
    """The lighthouse, its left column at x; lamp: 1 at full glow, 0 at its dimmest."""
    T.sprite(TOWER[kind], x, foot, dict(TOWER_INK, l=('mb_lamp', 7.0 + 2.2 * lamp), L=('mb_lamp', 5.6 + 1.8 * lamp)))


# ---- limestone

def ledge(T, tops, foots, deep=2, light=0.0, face=3.0, seed=1):
    """Layered limestone between two hand-laid lines, tops and foots, each a list of (first column, row), which step from one row to the next: a pale sunlit top `deep` rows thick that leans back, level beds in shade below it
    with thin seams that break off, a block here and there a tone lighter, and a dark wet foot."""
    def row(line, x):
        return [r for c, r in line if c <= x][-1]
    for x in range(tops[0][0], N):
        top, foot = row(tops, x), row(foots, x)
        if foot < top:
            break
        step = top < row(tops, x - 1) if x > tops[0][0] else True                # a riser facing the light
        for y in range(top, foot + 1):
            d = y - top
            block = float(_hash(float((x + 3 * (d // 3)) // 6), float(d // 3), seed))
            if d == 0:
                s = 8.2 - 1.6 * (_hash(float(x // 3), 1.0, seed) > 0.72)
            elif d < deep:
                s = 7.0 - 1.8 * (_hash(float(x), float(y), seed + 2) > 0.80)
            elif y == foot and foot < 63:
                s = 0.6
            elif (d - deep) % 3 == 2 and block > 0.22:
                s = face - 1.6
            else:
                s = face + (1.2 if block > 0.66 else 0.0) + (1.6 if step else 0.0)
            T.dot(x, y, 'mb_limestone', s + light)


def cobbles(T, marks):
    """Loose stones at the water's edge: (column, row, length), a pale back over a dark foot."""
    for x, y, long in marks:
        for q in range(long):
            T.dot(x + q, y, 'mb_limestone', 7.4 if q < long - 1 else 4.0)
            T.dot(x + q, y + 1, 'mb_limestone', 1.6)


def willow(T, x, foot, dabs):
    """A low willow: hand-laid dabs of leaf (column, row above the foot, length, step), dark ones first."""
    for a, up, long, step in dabs:
        for q in range(long):
            T.dot(x + a + q, foot - up, 'mb_aspen', step)


WILLOW = [(0, 0, 9, 1.0), (-1, 1, 10, 1.6), (0, 2, 9, 2.0), (1, 3, 7, 2.2), (3, 4, 3, 2.6), (-1, 2, 2, 4.4), (0, 3, 3, 5.6), (3, 4, 2, 6.0), (2, 2, 3, 4.6), (5, 3, 2, 4.4), (4, 1, 2, 3.8), (7, 2, 1, 3.6), (0, 1, 2, 3.6)]


# ---- birds. Pelicans: j .. s feather steps 0 .. 9, A B bill, K black flight feathers, i the eye, f a foot
PELICAN = {
    'preen': ['....qrsr....',
              '...rsriso...',
              '..rsr..AA...',
              '..rs....AA..',
              '.rsr.qrrqAA.',
              '.rsssrrqqqBA',
              '.rssrrrqqqpB',
              '.rrsrrqqqpoK',
              '..rrrqqqpoK.',
              '...qrqqpoK..',
              '....qppoK...',
              '....f..f....'],
    'sleep': ['....rss......',
              '...rsrnAAA...',
              '..rssrrqqAAAq',
              '.rsssrrrqqqpo',
              '.rssrrrqqqpoK',
              '.qrrrrqqqpoKK',
              '..qqqqppooK..'],
    'tall': ['...rssr....',
             '...rsikA...',
             '...qsnoAA..',
             '....sr..AA.',
             '....rsq..AA',
             '...rsr...BA',
             '..rssr....B',
             '.rsssrq....',
             'qrrssrrq...',
             'oqrrsrrq...',
             'KoqrrrqK...',
             '.Koqqrqo...',
             '..Koppo....',
             '...f..f....'],
    'half': ['......rssr........',
             '......rsikA.......',
             '......qsnoA.......',
             'KK.....sr.A.....KK',
             'KKss...rsqA...qqKK',
             '.KrsssrrsrA.qqqpK.',
             '..KrrsssssAqqqpK..',
             '...KqrrsssBqqpK...',
             '....KqrsssqqK.....',
             '.....qrrssrrq.....',
             '.....oqrrsrrq.....',
             '.....KoqrrrqK.....',
             '......Koqqrqo.....',
             '.......Koppo......',
             '........f..f......'],
    'open': ['KK....rssr......KK',
             'KKs...rsikA....qKK',
             'KKss..qsnoA...qqKK',
             '.Krss..sr.A..qqpK.',
             '.KKrss.rsqA.qqqpK.',
             '..Krrssrsr.qqqpK..',
             '..KqrrsssrqqqpK...',
             '...KqrrsssBqpK....',
             '....KqrsssqqK.....',
             '.....qrrssrrq.....',
             '.....oqrrsrrq.....',
             '.....KoqrrrqK.....',
             '......Koqqrqo.....',
             '.......Koppo......',
             '........f..f......'],
    'glide': ['..........pKK....',
              '.........qqK.....',
              '........qqq......',
              '...ss..qqq.......',
              'AAAisrrrqrq......',
              '.BBosssrrrrqq....',
              '......rsssr......',
              '.......rsssr.....',
              '........rrssK....',
              '.........rrKKK...',
              '...........KKK...'],
    'glide2': ['..........qpKK...',
               '.........rqpK....',
               '...ss...rqq......',
               'AAAisrrrrqrr.....',
               '.BBosssrrrrrqq...',
               '......rsssrr.....',
               '.......rsssrr....',
               '.........rssrqK..',
               '...........rqKKK.',
               '.............KKKK'],
    'flare': ['.......KK....KK.',
              '.......KqK..rKK.',
              '..rss...qqKsrKK.',
              '.Aisrr..qqrsrK..',
              'AA.osr.qqrssrK..',
              'A...srrrrssrqK..',
              '....rssrrrrqpK..',
              '.....rssrrqpoK..',
              '....ff.qqppoK...',
              '...ff....KK.....'],
    'turn': ['..rssr..',
             '..isrr..',
             '..AAsr..',
             '..AA.r..',
             '.rAArrq.',
             'rsrBrrqq',
             'rssrrrqK',
             '.rrqqqpo',
             '..qqppo.'],
    'swim': ['...rssr......',
             '..Aisrr......',
             '.AAonsr......',
             '.AA..sr......',
             'AA..rsr.rrq..',
             'A..rssrrrrqqK',
             'B.rssrrrrqqpK',
             '..rsrrrqqqpo.',
             '...qrqqqppo..'],
}
FEATHER = dict(A=('mb_hecla_bill', 6.0), B=('mb_hecla_bill', 4.0), K=('mb_storm', 1.0), i=('mb_storm', 0.4), f=('mb_hecla_bill', 4.4), S=('mb_hecla_feather', 8.6))
LIFT = {c: v for c, v in zip('jklmnopqrs', [0.4, 1.0, 1.4, 1.8, 2.2, 3.0, 4.2, 5.4, 7.4, 8.8])}


def pelican(T, pose, x, foot, flip=False, light=0.0):
    rows = PELICAN[pose]
    ink = dict({c: ('mb_hecla_feather', s) for c, s in LIFT.items()}, **FEATHER)
    T.sprite(rows, x, foot, ink, flip=flip, light=light)


# The heron facing left; w pale neck, s its shade, d dark stripe, b crown plume, g h wing light and dark, t bill, e eye, l near leg, m far leg, F fish
HERON = {
    'stand': ['...wwd....',
              'ttteddd...',
              '...ws..d..',
              '...ws.....',
              '....ws....',
              '.....ws...',
              '....wsggg.',
              '....wggghh',
              '.....ggghhh',
              '......gghhk',
              '......l.m..',
              '......l.m..',
              '......l.m..',
              '......l.m..'],
    'step': ['...wwd....',
             'ttteddd...',
             '...ws..d..',
             '...ws.....',
             '....ws....',
             '.....ws...',
             '....wsggg.',
             '....wggghh',
             '.....ggghhh',
             '......gghhk',
             '.....l..m..',
             '....l...m..',
             '.....l..m..',
             '........m..'],
    'lean': ['...........',
             '...........',
             '..wwdd.....',
             'ttted.d....',
             '...ws......',
             '....ws.ggg.',
             '....wsggghh',
             '.....wgghhh',
             '......gghhk',
             '......gghk.',
             '.....l..m..',
             '.....l..m..',
             '....l...m..',
             '....l...m..'],
    'strike': ['...........',
               '...........',
               '...........',
               '...........',
               '.......ggg.',
               '.....wggghh',
               '....wwgghhh',
               '...ws.gghhk',
               '..wdd.gghk.',
               '.eww..l.m..',
               '.tt...l.m..',
               '.t...l..m..',
               't...l...m..',
               '....l...m..'],
    'lift': ['...wwd.....',
             'ttteddd....',
             'F..ws..d...',
             'FF.ws......',
             '....ws.....',
             '.....ws....',
             '....wsggg..',
             '....wggghh.',
             '.....ggghhh',
             '......gghhk',
             '.....l..m..',
             '.....l..m..',
             '....l...m..',
             '....l...m..'],
    'gulp': ['tt.........',
             '..twwd.....',
             '...eddd....',
             '...wws.....',
             '....wws....',
             '.....ws....',
             '....wsggg..',
             '....wggghh.',
             '.....ggghhh',
             '......gghhk',
             '.....l..m..',
             '.....l..m..',
             '....l...m..',
             '....l...m..'],
}
HERON_INK = dict(w=('mb_hecla_heron', 8.6), s=('mb_hecla_heron', 7.4), d=('mb_hecla_heron', 0.6), g=('mb_hecla_heron', 6.6), h=('mb_hecla_heron', 5.0), k=('mb_hecla_heron', 1.6), e=('mb_hecla_heron', 0.2),
                 t=('mb_hecla_bill', 7.4), l=('mb_wood', 6.4), m=('mb_wood', 4.6), F=('mb_mist', 8.8))
# what the heron does, pose by pose: the first pose of each drawing
FISHING = [(0, 'stand'), (19, 'step'), (21, 'lean'), (24, 'strike'), (26, 'lift'), (28, 'gulp'), (29, 'stand')]
STRETCH = [(0, 'tall'), (1, 'half'), (2, 'open'), (5, 'half'), (6, 'tall')]


def at(table, p):
    return [v for k, v in table if k <= p][-1]


# the visitor: pose: (drawing, columns from its landing place, rows above the water, flipped)
VISIT = {7: ('glide2', 12, 4, False), 8: ('glide', 7, 3, False), 9: ('glide2', 3, 2, False), 10: ('flare', 2, 1, False), 11: ('flare', 1, 0, False),
         12: ('swim', 0, 0, False), 13: ('swim', -1, 0, False), 14: ('swim', -1, 0, False), 15: ('turn', 1, 0, True)}
for _q in range(16, 28):
    VISIT[_q] = ('swim', int(round(1.9 * (_q - 15))) - 2, 0, True)

PLAN = {
    True: dict(
        sky=[(0, 1.0), (9, 2.5), (16, 4.0), (21, 5.25), (25, 6.75), (28, 8.0), (30, 8.75)], glow=(8, 29, 22, 1.1, 0.45), top=30,
        lake=[(30, 8.25), (32, 7.25), (34, 6), (36, 4.75), (38, 3.5), (41, 2.5), (46, 1.75), (54, 1.25), (60, 0.5)],
        tower=(37, 37, 'art'), image=45, gleams=((47, 29, 5, 4.4), (51, 53, 4, 4.4), (60, 55, 6, 4.8), (62, 42, 8, 4.6)),
        tops=[(23, 41), (25, 40), (28, 39), (31, 38), (51, 37), (58, 36)], foots=[(23, 41), (26, 42), (33, 43), (44, 44), (50, 43), (55, 44)],
        cobbles=[(28, 40, 2), (34, 39, 2), (53, 38, 3), (59, 38, 2), (49, 45, 3)],
        rocks=([(0, 51), (3, 50), (13, 54), (22, 57), (25, 60), (26, 62), (28, 64)], [(0, 63)]), shelf=([(0, 62), (12, 61), (26, 63), (28, 64)], [(0, 63)]),
        flock=[('tall', 3, 50, False), ('preen', 13, 54, False), ('sleep', 1, 62, False)],
        heron=(28, 59), land=(45, 57), trees=[(63, 37, 24, 9), (61, 37, 33, 10), (56, 37, 19, 8)], willow=(50, 37),
    ),
    False: dict(
        sky=[(0, 0.75), (14, 1.75), (24, 2.25), (27, 4.0), (30, 5.75), (33, 7.25), (37, 8.75)], glow=(8, 36, 20, 1.1, 0.35), top=37,
        lake=[(37, 8.25), (39, 7.0), (41, 5.25), (43, 3.75), (45, 2.75), (49, 2.0), (54, 1.5), (60, 0.75)],
        tower=(39, 45, 'face'), image=51, gleams=((61, 38, 6, 4.6), (59, 47, 5, 4.8), (63, 50, 8, 4.4)),
        tops=[(27, 48), (29, 47), (33, 46), (50, 45), (57, 44)], foots=[(27, 48), (32, 49), (44, 50), (51, 49), (56, 50)],
        cobbles=[(32, 47, 2), (53, 46, 3), (59, 46, 2), (50, 51, 3)],
        rocks=([(0, 55), (2, 54), (14, 57), (22, 60), (25, 62), (27, 64)], [(0, 63)]), shelf=None,
        flock=[('tall', 2, 54, False), ('preen', 13, 57, False), ('sleep', 0, 63, False)],
        heron=(28, 63), land=(45, 61), trees=[(63, 45, 22, 9), (61, 45, 30, 9), (56, 45, 17, 7)], willow=(50, 45),
    ),
}

# the tower in the water: level pieces by hand, (rows below the spit, columns from the tower's left edge, length, kind), kinds as in TOWER
IMAGE = [(0, 2, 5, 'a'), (0, 9, 4, 'x'), (1, 5, 2, 'r'), (2, 1, 4, 'a'), (2, 8, 5, 'x'), (4, 3, 2, 'a'), (4, 6, 2, 'r'), (4, 10, 2, 'x'), (5, 2, 3, 'a'), (6, 7, 4, 'x'), (7, 4, 4, 'a'), (9, 8, 3, 'x'), (9, 4, 2, 'a'),
         (11, 3, 5, 'r'), (12, 9, 2, 'R'), (13, 5, 3, 'l'), (15, 6, 2, 'l'), (15, 9, 1, 'R'), (16, 4, 3, 'r'), (18, 6, 2, 'r')]
IMAGE_INK = dict(a=('mb_white', 5.4), x=('mb_white', 2.2), r=('mb_red', 4.0), R=('mb_red', 2.4), l=('mb_lamp', 6.2))


def lake(T, P):
    """Still water in level bands that take the sky's colours far off and go deep toward us, the edges between them broken into long level dashes."""
    rows = P['lake']
    s = np.interp(YY, [r for r, _ in rows], [v for _, v in rows])
    s = s + 0.9 * (vn(XX / 9.0, YY, 1.0, 5) - 0.5)
    T.put(YY >= P['top'], 'mb_lake', whole(s, 2))


def dark_water(T, P, p):
    """The spruces and the willow in the water: level dark pieces under them, thinning out toward us."""
    first = P['image'] - 1
    for y in range(first, N):
        d = y - first
        sway = int(round(0.8 * math.sin(2 * math.pi * p / BEATS + (y // 2) * 1.7)))
        for x in range(46, N + 2):
            edge = 47 + 0.55 * d + 2.2 * _hash(float(y), 3.0, 4)
            if x > edge and _hash(float((x + 5 * (y % 3)) // 6), float(y), 8) > 0.10 + 0.034 * d and 0 <= x + sway < N:
                T.dot(x + sway, y, 'mb_spruce', 3.4 if _hash(float(x // 5), float(y), 2) > 0.6 else 2.2)


def gleams(T, P, p):
    """Dawn light on still water: a few level dashes, rose to gold, which swell and dim once a loop."""
    for i, (y, x, long, step) in enumerate(P.get('gleams', ())):
        for q in range(long):
            T.dot(x + q, y, 'mb_lake', step + 0.7 * math.sin(2 * math.pi * p / BEATS + 1.9 * i))


def mist(T, top, p):
    """A low veil far out: long flat puffs of unlike length over the foot of the far shore, thin at both ends, drifting a few columns and back."""
    for x, up, half, step, reach in ((6, 0, 15, 6.0, 3), (3, 1, 8, 5.0, 2), (31, 0, 10, 5.4, -3), (22, 1, 5, 4.6, 3), (52, 0, 9, 5.4, 2), (44, 1, 6, 4.6, -2)):
        shift = int(round(reach * math.sin(2 * math.pi * p / BEATS)))
        for q in range(-half, half + 1):
            T.dot(x + q + shift, top - 1 - up, 'mb_hecla_mist', step - (1.2 if abs(q) > half - 3 else 0))


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    top = P['top']
    sky(T, P['sky'], P['glow'], ramp='mb_hecla_sky')
    lake(T, P)
    far = np.round(top - 2.0 - 1.5 * np.sin(XX / 15 + 0.2) - 0.8 * np.sin(XX / 6.3))
    T.put((YY >= far) & (YY < top), 'mb_hecla_sky', 4.25)
    mist(T, top, p)
    lamp = 0.5 + 0.5 * math.cos(2 * math.pi * p / BEATS)
    x0, foot, kind = P['tower']
    lantern = foot - len(TOWER[kind]) + (7 if art else 6)
    halo = 1.3 * (0.35 + 0.65 * lamp) * np.exp(-(((XX - x0 - 7) / 6.5) ** 2 + ((YY - lantern) / 5.5) ** 2) ** 1.0) * ((YY > 28) | art)
    sky_at = T.name == T.index('mb_hecla_sky')
    T.step[sky_at] = whole(T.step + halo, 4)[sky_at]
    gleams(T, P, p)
    dark_water(T, P, p)
    for i, (x, f, tall, wide) in enumerate(P['trees']):
        spruce(T, x, f, tall, wide, seed=i + 2, light=-0.6, bare=0.04)
    for _ in range(2):
        wood = (T.name == T.index('mb_spruce')).astype(int)
        pad = np.pad(wood, 1)
        T.put((wood == 0) & (YY > 8) & (XX > 50) & (YY < foot + 1) & (pad[:-2, 1:-1] + pad[2:, 1:-1] + pad[1:-1, :-2] + pad[1:-1, 2:] >= 3), 'mb_spruce', 1.6)
    ledge(T, P['tops'], P['foots'], face=3.4)
    willow(T, *P['willow'], WILLOW)
    cobbles(T, P['cobbles'])
    tower(T, x0, foot, kind, lamp)
    for d, x, long, ch in IMAGE:
        y = P['image'] + d
        sway = int(round(0.9 * math.sin(2 * math.pi * p / BEATS + (y // 2) * 1.3)))
        if y < N and (art or d < 13):
            for q in range(long):
                T.dot(x0 + x + q + sway - (0 if art else 1), y, *IMAGE_INK[ch])
    ledge(T, *P['rocks'], face=2.4, light=-0.5, seed=4)
    for i, (pose, x, f, fl) in enumerate(P['flock']):
        if i == 2 and P['shelf']:
            ledge(T, *P['shelf'], face=2.6, light=-0.3, seed=6)
        if i == 0:
            pose = at(STRETCH, p)
            x -= dict(tall=0, half=4, open=4)[pose]
        pelican(T, pose, x, f, fl)
    hx, hf = P['heron']
    T.sprite(HERON[at(FISHING, p)], hx, hf, HERON_INK)
    for q in (3, 4, 9, 10, 11):
        T.dot(hx + q, hf + 1, 'mb_lake', 4.4)
    if p in VISIT and P['land'][0] + VISIT[p][1] < 60:             # no scrap of a tail at the edge
        pose, dx, up, fl = VISIT[p]
        x, f = P['land']
        x += dx
        if pose in ('swim', 'turn'):                                       # its reflection and the small V it draws
            for q in range(2, 10):
                T.dot(x + q, f + 1, 'mb_hecla_feather', 3.6 if q % 5 else 2.4)
            for k in range(min(5, max(0, p - 15) if fl else p - 11)):
                back = x + (1 - 2 * k if fl else 12 + 2 * k)
                for q in (0, 1):
                    T.dot(back + q, f - 1 - (k + 1) // 2, 'mb_lake', 5.6 - 0.4 * k)
                    T.dot(back + q, f + 1 + k // 2, 'mb_lake', 5.6 - 0.4 * k)
        elif up < 2:                                              # its feet touch
            for q in range(1, 13):
                T.dot(x + q, f + 1 - (q % 5 == 0), 'mb_mist', 5.5 + (q % 3))
        else:                                                     # its shadow on the water
            for q in range(4, 12):
                T.dot(x + q, f + 3, 'mb_lake', 0.2)
        pelican(T, pose, x, f - up, fl)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dawn')


if __name__ == '__main__':
    behind = frame_at(0, False)[4:25, 17:46] / 255                # the text's rows and columns and 2 px round them
    lin = np.where(behind <= 0.04045, behind / 12.92, ((behind + 0.055) / 1.055) ** 2.4)
    assert (lin @ np.array([0.2126, 0.7152, 0.0722])).max() <= TEXT_MAX_LUMA
    skies = {'dawn': [(y, pk.shade('mb_hecla_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
