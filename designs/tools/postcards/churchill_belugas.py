"""churchill-belugas: white whales round a small boat in a northern river, for the Manitoba series on a 64x64 LED panel.

The picture. We look down from a little height into clear blue-green water. Two large belugas lie in front of us, one with its round forehead and long back out of the water and the rest of it pale green below a broken dark
water line, the other wholly under the surface; two smaller ones swim behind. Between them a grey inflatable with three people and, farther off, a yellow and a red kayak sit still. The far water holds the long pink and
peach light of a northern evening, and on the low dark shore stands one level grey line of wall: the old stone fort at the river's mouth.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). The near whale breathes a soft puff, puts its head down, rolls its long back over and slides under while a ring spreads; the pair passes under the
red kayak, behind the inflatable and out at the left; the second whale turns on its side and looks up, then turns back; the first one rises to its place again as the pair comes back in from the right.

The face. The horizon is 19 rows lower, so that the text has plain pink sky, and the two near whales are two columns shorter. Nothing at x 10-54 above row 28 changes.

The whales are drawn by hand in WHALE, each pose a whole animal: letters j to s are tones under water, A to J what is out of it. whale() makes one lie deeper by stepping down the ramp `mb_beluga_under`, which starts at the
river's own colour, so that a whale under water never greys. `mb_beluga_sea` runs from the cold near water to the pink far water."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'churchill-belugas'
FRAMES, SPEED = 48, 200
META = {"title": "Churchill Belugas", "category": "nature",
        "description": "White belugas surface and turn under the clear water around a small inflatable and two kayaks in the Churchill River on a pink northern evening, an old stone fort far off. "
                       "#manitoba #beluga #pixelart"}
# the series' dark pair, for pale skies: a clock in storm blue and a date in deep berry
TEXT = ('#101E5A', '#5C0E34')
FINE = ('mb_pink', 'mb_beluga_sea')                # ramps laid in quarter steps; the others in half steps

# The series' ramps (from canola_horizon.py): shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # canola in bloom, gold: russet (0-1), amber (2-3), gold (4-5), canola yellow (6-7), lemon (8), pale (9-10)
    'mb_canola': pk.make_ramp(['#9A4420', '#DC7C16', '#F8AC10', '#FFCE12', '#FFE63C', '#FFF8A4']),
    # lemon light, petals in the sun, yellow paint: amber (0-1), gold (2-3), yellow (4-5), lemon (6-7), pale (8-10)
    'mb_lemon': pk.make_ramp(['#C87C10', '#F2B414', '#FFD91C', '#FFEE3E', '#FFF888', '#FFFDD4']),
    # storm cloud: blue-violet shade (0-2), slate violet (3-4), violet (5-6), lilac (7-8), rose white (9-10)
    'mb_cloud': pk.make_ramp(['#182054', '#2E3874', '#4C5292', '#7876B0', '#ACA2CC', '#E6D4E2']),
    # northern pink dusk: blue violet (0-1), violet (2-3), lilac (4-5), pink (6-7), rose peach (8), pale peach (9-10)
    'mb_pink': pk.make_ramp(['#3A489C', '#6E66BE', '#B288CE', '#F09CC0', '#FFB8B2', '#FFDEC4']),
    # river water: deep teal blue (0-2), teal (3-4), green blue (5-6), pale jade (7-8), cream shine (9-10)
    'mb_river': pk.make_ramp(['#103458', '#185C7C', '#328A9C', '#6CB8B8', '#B4DECC', '#FCF6D6']),
    # limestone and old stone: blue shade (0-2), lilac (3-4), pearl (5-6), cream (7-8), white (9-10)
    'mb_limestone': pk.make_ramp(['#505A9A', '#7E86BC', '#B2ACD0', '#DECCCC', '#F8E6C8', '#FFFAE8']),
    # black spruce: ink (0-2), blue spruce (3-4), spruce (5-6), light green (7-8), sunlit tips (9-10)
    'mb_spruce': pk.make_ramp(['#08163E', '#0E3250', '#165452', '#327C52', '#7CAE58', '#E2E08C']),
    # planks, docks, bark: plum (0-1), violet brown (2-3), warm brown (4-5), honey (6-7), sunlit (8-10)
    'mb_wood': pk.make_ramp(['#281A48', '#58345A', '#945E50', '#CC925C', '#F2C686', '#FFEEC6']),
    # red paint: wine (0-1), dark red (2-3), red (4-5), coral red (6-7), sunlit edge (8-10)
    'mb_red': pk.make_ramp(['#38104A', '#7E1C4E', '#C62E3C', '#F05A3E', '#FF9C6E', '#FFDEB8']),
    # old concrete, steel: navy shade (0-2), blue slate (3-4), blue grey (5-6), silver lilac (7-8), cream (9-10)
    'mb_concrete': pk.make_ramp(['#26306A', '#4C5C94', '#7A8AB4', '#AAB2CE', '#DCD4D4', '#FAF0DA']),
    # foam, spray and mist: blue shade (0-2), pale blue (3-4), silver (5-6), pearl (7-8), warm white (9-10)
    'mb_mist': pk.make_ramp(['#5070BC', '#80A0DC', '#AEC8EE', '#D6E0F4', '#F6ECEC', '#FFFCF0']),
    # bison, dark fur, dark hair: ink brown (0-1), dark brown (2-3), russet (4-5), tan (6-7), buff (8-10)
    'mb_bison': pk.make_ramp(['#1C123C', '#4A2644', '#864840', '#BE7C48', '#EAB678', '#FFE8C0']),
    # white animals, beluga and polar bear: blue shade (0-2), pale blue (3-4), pearl lilac (5-6), cream (7-8), white (9-10)
    'mb_whale': pk.make_ramp(['#5E78C4', '#94AAE2', '#CACEF0', '#F4DCE4', '#FFF0DC', '#FFFFF6']),
    # skin, every tone: deep brown (1-3), brown (4-5), tan (6-7), fair (8-9)
    'mb_skin': pk.make_ramp(['#38182E', '#6C3434', '#A65C3C', '#DA9062', '#FAC098', '#FFE8D2']),
    # plain warm cloth: wine (0-1), brick (2-3), red orange (4-5), orange (6), apricot (7-8), cream (9-10)
    'mb_warm': pk.make_ramp(['#40143C', '#8E2C42', '#D6543C', '#F8944C', '#FFCE8C', '#FFF4DA']),
    # plain cool cloth and denim: ink (0-1), navy (2-3), denim (4-5), light blue (6-7), pale (8-10)
    'mb_cool': pk.make_ramp(['#101A42', '#1C3E76', '#3270AA', '#62A4D0', '#AAD6EA', '#FAF6E6']),
    # the river from above, near to far: cold blue-green (0-3), slate blue (4-5), lilac (6), rose (7-8), peach (9-10)
    'mb_beluga_sea': pk.make_ramp(['#0C3C56', '#145C70', '#2A8694', '#7C98C6', '#E8A2C4', '#FFC8B4']),
    # a white whale under clear water: the deep (0-1), sea green (2-4), pale green (5-7), green-white (8-10)
    'mb_beluga_under': pk.make_ramp(['#0A3450', '#1E6A80', '#56A6A8', '#9CD4C4', '#D2F0DC', '#FBFFF0']),
})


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


def sea(T, stops, seed=4):
    """The river: stops of (row, step), in level bands whose edges break into long dashes, longer toward us."""
    at = YY + (0.6 + 0.055 * (YY - stops[0][0])) * 2 * (vn(XX / (5.0 + 0.12 * (YY - stops[0][0])), YY, 1.0, seed) - 0.5)
    s = np.interp(at, [r for r, _ in stops], [v for _, v in stops])
    T.put(YY >= stops[0][0], 'mb_beluga_sea', whole(s, 2))


def dashes(T, marks, p=0, swell=0.5):
    """Level dashes of light on the water, laid by hand: (column, row, length, step); each swells and dims by `swell` of a step once a loop."""
    for i, (x, y, long, step) in enumerate(marks):
        lift = swell * math.sin(2 * math.pi * p / BEATS + 1.9 * i)
        for q in range(x, x + long):
            T.dot(q, y, 'mb_beluga_sea', step + lift)


def shore(T, crest, foot, fort):
    """The far shore: crest, (column, row) points; foot, the first row of water; fort: (first column, lowest row, lengths of its faces by turns lit and shaded): one level wall, two rows high."""
    top = np.round(np.interp(XX, *zip(*crest)))
    T.put((YY >= top) & (YY < foot), 'mb_cloud', whole(2.6 - 0.9 * (YY > top) + 0.8 * (vn(XX, YY * 2, 5.0, 8) > 0.62), 2))
    x, y, faces = fort
    for i, long in enumerate(faces):
        for q in range(x, x + long):
            T.dot(q, y - 1, 'mb_limestone', 6.4 if i % 2 == 0 else 4.2)
            T.dot(q, y, 'mb_limestone', 4.4 if i % 2 == 0 else 2.6)
        x += long


# ---- the whales by hand, whole animals seen from above at a slant, facing left. j to s: steps 0 to 9 of the body under water; A to J: steps 0 to 9 of what is out of it; - the dark water line at its foot; K the eye
WHALE = {
    'up': ['.....................pp..',
           '....................pqp..',
           '....................pqo..',
           '...........JJJJJ....pqo..',
           '........JJJJIIIIII.qpqo..',
           '......JJJIIIIIIHHHGqqppno',
           '..JJJJIIIIIIHHHHGG-qpp.op',
           '.JJIIIIIIIHHHGGF-.ppo...o',
           '.JIIIIHHHHGGF--.opon.....',
           '.IIHKHGGGF--.qpqoo.......',
           'HHHGGHGG--.qqppo.........',
           '.--GG--...oqpp...........',
           '...--......opp...........',
           '............no...........'],
    'rise': ['.....................pp..',
             '....................pqp..',
             '....................pqo..',
             '...........rrrrq....pqo..',
             '........rrrrrrqqqq.qpqo..',
             '......rrrrrrrqqqqpqqppno.',
             '..JJJJrrrrrqqqqpppppp.op.',
             '.JJIIIIHrqqqqppppoo....o.',
             '.JIIIIHH-qqpppoo.........',
             '.IIHKHG-pppooo...........',
             'HHHGGH-.oo.po............',
             '.--GG-....oqpp...........',
             '...--......opp...........',
             '............no...........'],
    'level': ['.....................pp..',
              '....................pqp..',
              '....................pqo..',
              '...........rrrrq....pqo..',
              '........rrrrrrqqqq.qpqo..',
              '......rrrrrrrqqqqpqqppno.',
              '..rsssrrrrrqqqqpppppp.op.',
              '.rsssrrrrqqqqppppoo....o.',
              '.rssrrrqqqqpppoo.........',
              '.rrqKqqqpppooo...........',
              'qqqppqppoo.po............',
              '...pop....oqpo...........',
              '...........opp...........',
              '............no...........'],
    'arch': ['.....................pp..',
             '....................pqp..',
             '...........JJJJJJ...pqo..',
             '........JJJJIIIIIII.pqo..',
             '......-JJIIIIIIHHHHGqqo..',
             '....rrrqJIIIIHHHHGG-qppno',
             '..rrrrrq-IIHHHHGGF-.pp.op',
             '.rrrrqqqqHHHGGF--.opo...o',
             '.rrrqqqqq-GF--.oppn......',
             '.qqqKqqqpp--.qpqo........',
             'qqqppqppo.oqqpp..........',
             '...pop....oqpo...........',
             '...........opp...........',
             '............no...........'],
    'slide': ['.....................pp..',
              '..............JJJJ..pqp..',
              '...........JJJJIIIII.qo..',
              '.........q-JIIIIHHHHHqo..',
              '.......qqqqIIIHHHHGGGqo..',
              '......qqqqq-HHHHGGF-qppno',
              '....qqqqpppp-GGF--.opp.op',
              '..qqqqqppppo---.ooo.....o',
              '.qqqqqppppoo.oo..........',
              '.qqqqqpppoo..............',
              '.qqpKppooo.po............',
              'pppoopoo..ppo............',
              '...ono....oo.............',
              '..........n..............'],
    # the second whale, its head up and to the left; it turns on its side and looks up
    'swim': ['..qrrq................',
             '.qrssrrq..............',
             '.rrrrrrrrrq...........',
             'qqqrrrrrrrrrrq........',
             '.opKqqrrrrrrrrq......p',
             '...nppqqqqrrrrrq....pp',
             '......ppoqqqqqqqqq.opo',
             '.......opo.oppqqqqqqp.',
             '.......noo....oopppqo.',
             '........no........ppo.',
             '.................npp..',
             '.................oo...'],
    'turn': ['..qrrq................',
             '.qrsrrrq..............',
             'qrrrrrrrrrq...........',
             'qqqKrrsssrrrrq........',
             '.qoorrrsssrrrrq......p',
             '...qqqprrsssrrrq....pp',
             '......oppprrrrrrrq.opo',
             '.......ooppqqqqqqqqqp.',
             '........no..ooppppqqo.',
             '..................ppo.',
             '.................npp..',
             '.................oo...'],
    'side': ['..qrrq................',
             '.rrsssrrq.............',
             'qrrKrsssrrrq..........',
             'rrrrrssssssrrrq.......',
             '.qporrssssssssrrq...p.',
             '..qrrrpqssssssrrrq..pp',
             '...qqrrppqrsssrrrqqqpo',
             '.......qpp.qqrrrqqqqp.',
             '.........p....oopppqo.',
             '...................po.',
             '...................p..',
             '......................'],
    # two smaller ones farther off
    'far': ['............qp.',
            '............po.',
            '..qrrrrq...opo.',
            '.qsrrrrqqqqpo..',
            'qrrrrqqqpppopp.',
            '.opqqqppo....o.',
            '....opo........'],
    'far2': ['...............',
             '............qo.',
             '..qrrrrq...pp..',
             '.qsrrrrqqqqpo..',
             'qrrrrqqqpppopo.',
             '.opqqqppo....po',
             '....opo........'],
}


def whale(T, pose, x, y, flip=False, light=0.0, less=()):
    """A whale with its first column at x and its first row at y; light: steps lighter, or darker when it lies deeper; less: columns left out, which makes it smaller."""
    ink = {ch: ('mb_beluga_under', max(1.0, i + light)) for i, ch in enumerate('jklmnopqrs')}
    ink.update({ch: ('mb_whale', float(i)) for i, ch in enumerate('ABCDEFGHIJ')})
    ink.update({'-': ('mb_beluga_sea', 0.0), 'K': ('mb_beluga_under', 0.0)})
    rows = [''.join(ch for i, ch in enumerate(r) if i not in less) for r in WHALE[pose]]
    T.sprite(rows, x, y + len(rows) - 1, ink, flip=flip)


# the small soft breath, pose by pose: thickness 1 to 9, from the blowhole (the last row's marks) up, widening and leaning downwind
BREATH = [['.3..', '.45.', '..4.'],
          ['.3..4.', '4.45.3', '354665', '.35654', '..4564', '...54.', '....4.'],
          ['.3.4...', '4455.3.', '.565443', '4567654', '.45664.', '...565.', '....65.', '.....6.'],
          ['2.33...', '.343.3.', '3444432', '.354453', '2344543', '..3454.', '....44.', '.....4.'],
          ['.2..2..', '2.22..2', '.23.232', '2.232.2', '..2.22.', '....2..'],
          ['1...1..', '..1...1', '.1..1..', '...1..1']]


def breath(T, x, y, age):
    """A puff whose foot is at x, y, leaning left: pale mist where it is thick, the water lifted along its own ramp where it is thin."""
    for j, row in enumerate(BREATH[age][::-1]):
        for i, ch in enumerate(row):
            a, b = x + i - (len(row) - 2 if len(row) > 4 else 3), y - j - max(0, age - 3) - (age < 2)
            if ch == '.' or not (0 <= a < N and 0 <= b < N):
                continue
            k = int(ch)
            if k >= 5:
                T.dot(a, b, 'mb_mist', 0.4 + 0.9 * k)
            elif T.names[T.name[b, a]] == 'mb_beluga_sea':
                T.dot(a, b, 'mb_beluga_sea', T.step[b, a] + 0.9 * k)


def ring(T, x, y, half, lift):
    """A ring on the water: a near arc and a shorter far one, open at the sides."""
    for q in range(-int(half), int(half) + 1):
        u = q / half
        if abs(u) > 0.86:
            continue
        h = 0.36 * half * math.sqrt(1 - u * u)
        for side, part in ((1, 0.80), (-1, 0.55)):
            a, b = int(round(x + q)), int(round(y + side * h))
            if abs(u + 0.12 * side) < part and 0 <= a < N and 0 <= b < N and T.names[T.name[b, a]] == 'mb_beluga_sea':
                T.dot(a, b, 'mb_beluga_sea', T.step[b, a] + lift)


# ---- the boats. h H hair, s S skin, o orange, O its shade, t teal, T its shade; 2 to 8 the grey tube; f the floor; m the motor; - dark water
BOAT_INK = dict(h=('mb_bison', 1.0), H=('mb_bison', 4.0), s=('mb_skin', 8.0), S=('mb_skin', 5.0), o=('mb_warm', 5.4), O=('mb_warm', 3.6), t=('mb_river', 5.4), T=('mb_river', 3.4), n=('mb_cool', 2.4),
                a=('mb_concrete', 7.8), b=('mb_concrete', 6.4), c=('mb_concrete', 4.6), d=('mb_concrete', 2.8), f=('mb_concrete', 1.0), m=('mb_bison', 0.4), y=('mb_lemon', 4.6), Y=('mb_canola', 3.4), r=('mb_red', 5.6),
                R=('mb_red', 3.4), w=('mb_warm', 9.0), k=('mb_warm', 7.6), **{'-': ('mb_beluga_sea', 0.0)})
BOAT = ['.......hh...HH....',
        '.......sh...Hs....',
        '..hh..tttb.ooobb..',
        '..hS.atTtaaoOoaabb',
        '..ooobnnfffnnfffbb',
        'mmoOobffffffffffcb',
        'mmnnabbbbbbbbbbbbc',
        'mcccccccccccccccd.',
        '..ddddddddddddd...',
        '.--.-----.------..']
KAYAK = {'yellow': ['.....h.......',
                    '.....s....w..',
                    '....ttt..w...',
                    '....tTt.k....',
                    '..yyyffyyyy..',
                    'yYYYYYYYYYYYy',
                    '..---.-----..'],
         'red': ['.......H.....',
                 '..w....S.....',
                 '...w..yyy....',
                 '....k.YyY....',
                 '..rrrrffrrr..',
                 'rRRRRRRRRRRRr',
                 '..-----.---..']}


PLAN = {
    True: dict(sky=[(0, 3.5), (5, 6.0), (9, 8.5), (12, 9.5)], top=12, crest=[(0, 10), (14, 9), (30, 10), (48, 9), (63, 10)], fort=(33, 9, (6, 3, 8, 4)),
               sea=[(12, 9.5), (14, 8.5), (17, 7.0), (20, 5.5), (24, 4.0), (30, 3.0), (42, 2.25), (63, 1.25)],
               boat=(23, 24), yellow=(4, 17), red=(47, 22), gap=3, first=(3, 41), second=(40, 49), pair=(46, 28), less=((), ()),
               light=[(17, 22, 6, 6.5), (38, 21, 7, 6.5), (0, 27, 9, 5.5), (12, 30, 5, 4.5), (44, 37, 9, 4.0), (2, 36, 6, 4.0), (30, 38, 8, 3.5), (54, 45, 8, 3.0), (33, 45, 5, 3.0), (25, 59, 9, 2.5), (3, 60, 7, 2.5)]),
    False: dict(sky=[(0, 4.0), (12, 5.0), (22, 6.4), (27, 8.0), (31, 9.5)], top=31, crest=[(0, 29), (14, 28), (30, 29), (48, 28), (63, 29)], fort=(34, 28, (6, 3, 7, 4)),
                sea=[(31, 9.5), (33, 8.5), (35, 7.0), (38, 5.5), (41, 4.0), (45, 3.0), (52, 2.25), (63, 1.25)],
                boat=(23, 36), yellow=(3, 32), red=(48, 34), gap=2, first=(2, 50), second=(42, 51), pair=(46, 39), less=((9, 14), (10, 13)),
                light=[(18, 37, 5, 6.5), (40, 35, 6, 7.5), (0, 41, 8, 5.0), (12, 44, 6, 4.0), (46, 46, 9, 4.0), (27, 49, 8, 3.5), (30, 58, 7, 3.0)]),
}
# the first whale by pose: (drawing, columns moved forward, steps deeper)
FIRST = [('up', 0, 0)] * 5 + [('arch', 1, 0), ('arch', 2, 0), ('slide', 3, 0), ('slide', 3, 0), ('level', 4, 0.5), ('level', 4, 1.0), ('level', 4, 1.5), ('level', 4, 1.5)] + [('level', 4, 2.0)] * 2 \
    + [('level', 3, 2.0)] * 3 + [('level', 2, 2.0)] * 3 + [('level', 1, 2.0)] * 2 + [('level', 0, 1.5)] * 2 + [('level', 0, 1.0), ('level', 0, 0.5), ('rise', 0, 0), ('rise', 0, 0)] + [('up', 0, 0)] * 3
SECOND = ['swim'] * 13 + ['turn'] * 2 + ['side'] * 9 + ['turn'] * 2 + ['swim'] * 6
LAP, STEP = 96, 3


def scene(art, p=0):
    P = PLAN[art]
    T = Tones()
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    T.put(YY < N, 'mb_pink', whole(s, 4))
    sea(T, P['sea'])
    dashes(T, P['light'], p)
    shore(T, P['crest'], P['top'], P['fort'])
    x, y = P['pair']
    for i, (dx, dy, deep) in enumerate(((0, 0, 1.0), (10, P['gap'], 1.5))):
        at = (x + dx + 15 - STEP * p) % LAP - 15
        whale(T, 'far' if (p // 2 + i) % 2 else 'far2', at, y + dy, light=-deep)
    x, y = P['second']
    whale(T, SECOND[p], x, y, light=-0.5, less=P['less'][1])
    x, y = P['first']
    kind, on, deep = FIRST[p]
    if 7 <= p < 17:
        ring(T, x + 13, y + 6, 6 + 1.1 * (p - 7), 1.6 - 0.15 * (p - 7))
    whale(T, kind, x + on, y, flip=True, light=-deep, less=P['less'][0])
    if 1 <= p <= 6:
        breath(T, x + 20 - len(P['less'][0]), y + 6, p - 1)
    for k in ('yellow', 'red'):
        x, y = P[k]
        T.sprite(KAYAK[k], x, y + 6, BOAT_INK)
    x, y = P['boat']
    T.sprite(BOAT, x, y + 9, BOAT_INK)
    uncross(T)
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
    skies = {'pink': [(y, pk.shade('mb_pink', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
