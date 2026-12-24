"""veluwe-piglets: a wild boar leads five striped piglets over the drifting sand of the Veluwe at sunrise, and the last one, held up by a pine cone, gallops to catch up; the Netherlands, held for 28 April 2029, on a 64x64 LED panel.

The picture. Three low, long ridges of pale sand, each with a sunlit crest. The far one covers the foot of a dark edge of Scots pines in two places, with brown heather between; the animals walk over the middle one; the near one turns its soft blue lee side to us. Wind ripples and tufts of grey hair-grass lie between them. The sun is just out of the picture at the right, behind the wood: the sky there is yellow and apricot, above it mauve and blue violet. Every shadow starts at the feet and runs to the left and towards us, and the sow's back and the piglets' foreheads have a warm edge on the sun's side. A dark sow walks to the right and her piglets follow nose to tail; the string bends over the ridge as it passes.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The last of the string leaves it for a pine cone, noses at it and rolls it on. The sow notices: she stops and looks back over her shoulder, and the others close up beside her. The last one looks up, sees where they are, gallops, trips over its own pine cone, goes down nose first in the soft sand and stands up with sand on its snout. Now that it is up the sow walks on; it shakes the sand off, gallops after the string and runs its nose into the one in front. Frame 0 shows that gallop.

How the loop closes. The view travels with the sow, 57 columns in a loop, and the sand with its tufts, ripples and the middle and near ridges repeats after 57 columns. The next pine cone is already lying there, and the last one goes for it again. Prints stay in the sand and leave the picture at the left with it. The wood and the far ridge do not move: at the scale it is drawn in the wood stands more than twenty times as far away as the animals, and would shift by about two columns in a loop.

The face. The same animals at the same size, five rows lower. The clock and the date stand on the plain dawn sky, and nothing changes above row 28.

Facts, each from a page that was read. Wildlife Online on the wild boar: sows 140 cm long on average, a straight tail with a tassel of 16 to 30 cm, 4 to 6 piglets, most litters in March and April, light brown piglets with yellowish stripes along the body until 12 to 16 weeks, with the sow out of the nest after one or two weeks; foraging at about 1 km an hour and a trot of 6 to 10. An article in a Dutch natural history journal at natuurtijdschriften.nl: a full-grown boar in the Netherlands is 150 cm long and 75 cm high on average, with 1 to 12 piglets. RVO, the Dutch enterprise agency: 5 to 9 piglets, shoulder 55 to 110 cm. Buienradar: born in March and April. Animal Diversity Web: 5 to 6 piglets, active by night, at twilight or by day, in open places in the evening and at night. The Dutch habitat profile for inland drift sand, type 2330: bare sand in a mosaic with grey hair-grass and lichens, at the edge of woods and heaths. BNNVARA's Vroege Vogels on the Kootwijkerzand: prints of wild boar in the sand, wind-shaped pines in it. Ebben nurseries on the Scots pine: 10 to 30 m high, low and broad in the open. The sun, computed for 52.2 degrees north on 28 April: it rises at 65 degrees, east-north-east, and stands 6 to 8 degrees high 45 to 60 minutes later, when a shadow is 7 to 10 times as long as the thing is high.

Sizes, at 14.3 px to the metre by the sow: she is 20 px, 1.4 m, and 11 px at the shoulder (0.77 m) with 2 rows of bristles above. She walks 0.7 m a second.

Where it departs from them. The piglets are 7 px long, 0.49 m, about half as long again as piglets of a few weeks (no page gave their length; 0.3 m is an estimate), or they would have no faces. The pine cone is 4 px, about four times its size. Five piglets, by the lower counts, are all the panel holds in single file. The shadows are shortened to about one and a half times the height, because a true one would leave the picture. The far ridge is drawn still with the wood, though it lies nearer and would shift a little more. The boar's eyes and the sand on the snout are one pixel or two.

Set here for the series: the ramp `nl_sandshade`, sand in the shade of a low sun; the light text pair on nl_dunedawn 0-1.1; `footfall`, `gone`, `cam`, `tracks`, `shadow`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'veluwe-piglets'
FRAMES, SPEED = 48, 200
META = {"title": "Piglets on the Sand", "category": "nature",
        "description": "Sunrise on a drifting sand of the Veluwe: a wild boar leads five striped piglets in single file, long blue shadows beside them. The last one stops for a pine cone. The others are gone. It gallops, trips, stands up with sand on its snout, and somebody has waited. "
                       "#wildboar #veluwe #pixelart"}
# the series' text pair for dark skies, walls and evenings
TEXT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nl_thatch': pk.make_ramp(['#262030', '#4E4244', '#7E6C5A', '#B09C7A', '#DCCCA2', '#FAF2D2']),
    'nl_dunedawn': pk.make_ramp(['#3C4684', '#7270A6', '#B094B0', '#ECB49E', '#FFDCA0', '#FFF6D6']),
    'nl_driftsand': pk.make_ramp(['#443E68', '#7A6A86', '#B49A94', '#DEC2A0', '#F8E2B8', '#FFF8E2']),
    'nl_sandshade': pk.make_ramp(['#484A82', '#7C79A4', '#ADA2B2', '#CDB8A8', '#F0DCB8', '#FFF8E2']),
    'nl_boarbristle': pk.make_ramp(['#140E18', '#32262A', '#5A463E', '#8C7258', '#C4A880', '#F2E2BE']),
    # ---- carried over through Mississippi's opener from earlier series, colours unchanged
    'nl_darkpine': pk.make_ramp(['#0A1A26', '#14323A', '#28504A', '#4E7658', '#92A270', '#E2DCA6']),
    'nl_pine': pk.make_ramp(['#34181C', '#703C24', '#AC6C34', '#D49A54', '#EEC68A', '#FCE8C2']),
    'nl_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'nl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
})
# drawn in quarter steps
FINE = ('nl_dunedawn',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps (per: 2 for half steps, 4 for quarters), so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version, in rows: PATH the row the string walks on, WOOD the foot of the pines, the sky's stops
PATH = {True: 45, False: 50}
WOOD = {True: 30, False: 36}
SKY = {True: [(0, 0.2), (7, 1.4), (13, 3.4), (18, 5.4), (23, 6.8), (30, 8.0)], False: [(0, 0.2), (12, 0.6), (25, 1.0), (27, 3.4), (29, 5.4), (32, 7.0), (36, 8.0)]}
FRONT = {True: 14.5, False: 11.8}                                             # rows from the path to the crest of the ridge in front
LOOP = 57                                                                     # columns the view travels in one loop: the ground's pattern
FOOT = 1.35, .62                                                              # a shadow runs this far left and down for each pixel of height


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- the tale, by pose t. The view moves 3 columns a pose while the sow walks and stands still while she waits
START = 28                                                                    # frame 0: the last one in full gallop behind the string
LOOKS = 15, 25                                                               # she looks back between these poses
HALT, OFF = 13, 26                                                            # she stands from pose 13 and sets off again into pose 26


def cam(t):
    """The view's place in the world, in columns; it runs on from loop to loop."""
    n, t = divmod(t, BEATS)
    return n * LOOP + 3 * min(t, HALT - 1) + 3 * max(0, t - OFF + 1)


SOW_X = 43
SLOT = [35, 27, 19, 11]                                                       # the string behind her, nose to tail
CROWD = [(47, 2), (39, 1), (31, 0), (23, 1)]                                  # where they stand while she waits: column, rows nearer than the path
RIDGE = 40                                                                    # where the ridge is highest
ROLL = {0: 0, 14: 1, 16: 2, 21: -1, 22: -3}
CONE = 44, 9                                                                  # its column in the world and its depth


def place(k, t):
    """Left column and depth of piglet k of the string at pose t."""
    t %= BEATS
    (cx, cd), s = CROWD[k], SLOT[k]
    if t < HALT:
        return s, 0
    if t < OFF:
        n = min(t - HALT + 1, 4)
        x = min(cx, s + 3 * n)
        return x, int(round(cd * (x - s) / (cx - s)))
    x = max(s, cx - 2 * (t - OFF + 1))
    return x, int(round(cd * (x - s) / (cx - s)))


# the last one: left column, depth, what it does
LAST = {0: (3, 0, 'trot'), 9: (3, 2, 'trot'), 10: (3, 5, 'trot'), 11: (4, 8, 'trot'), 12: (1, 8, 'nose'), 13: (1, 8, 'nose'), 14: (1, 8, 'push'), 15: (1, 8, 'nose'), 16: (1, 8, 'push'), 17: (1, 8, 'look'), 18: (1, 8, 'look'),
        19: (3, 8, 'fly'), 20: (4, 8, 'land'), 21: (8, 7, 'trip'), 22: (9, 6, 'down'), 23: (9, 6, 'down'), 24: (9, 6, 'sandy'), 25: (9, 6, 'sandy'), 26: (6, 6, 'shake'), 27: (4, 5, 'gather'), 28: (4, 3, 'fly'), 29: (5, 1, 'land'), 30: (4, 1, 'trot'), 31: (3, 0, 'trot')}


# ---- sky, wood and sand
def rise(w):
    """How many rows the sand stands higher at a column of the world: one low ridge in every pattern."""
    return 1.1 + 1.1 * np.cos(2 * np.pi * (np.asarray(w, float) - RIDGE) / LOOP)


# the pines: column, height, half width of the crown; flat broken crowns on bare trunks
PINES = [(1.5, 8, 3.2), (7.5, 6.8, 3.0), (12, 8.6, 3.6), (17.5, 6.2, 2.4), (21.5, 7.4, 2.6), (28.5, 6, 2.6), (33, 8, 3.2), (38.5, 5.8, 2.4), (43, 7, 2.6), (48.5, 5, 2.2), (56.5, 5.6, 2.4), (62, 7.6, 3)]


def backdrop(T, art):
    foot = WOOD[art]
    T.put(YY >= 0, 'nl_dunedawn', whole(sky_steps(SKY[art], YY), 4))
    tall = 1.45 if art else 1.0
    # the sun is just out of the picture on the right: a soft glow over the wood's edge
    d = np.hypot((XX + .5 - 66) / 2.6, YY + .5 - foot)
    T.lift((d < 16) & (YY > (0 if art else 24)), whole(np.clip((16 - d) / 16, 0, 1) * 2.6, 4))
    wood = (3.0 + 2.0 * vn(XX, 0 * XX, 3.0, 3)) * tall
    T.put((YY >= foot - wood) & (YY < foot + 1), 'nl_darkpine', 1.6)
    for i, (x, h, w) in enumerate(PINES):
        h *= tall
        T.put(box(int(x), foot - h * .7, int(x), foot), 'nl_pine', 1.0)
        for off, high, wide, deep in ((.0, .9, .45, .16), (.35, .72, .75, .17), (-.4, .55, .8, .16)):
            side = 1 if i % 2 else -1
            on = ((XX + .5 - x - side * off * w * .7) / (w * wide)) ** 2 + ((YY + .5 - foot + h * high) / (h * deep)) ** 2 <= 1
            T.put(on, 'nl_darkpine', 2.0 + .5 * (high > .8))
    # heather at the foot of the pines, brown in April, in a broken band
    tuft = vn(XX, 0 * XX, 2.6, 11)
    T.put((YY >= foot - .2 - 2.2 * tuft) & (YY <= foot + 1), 'nl_boarbristle', whole(2.4 + 2.0 * vn(XX, YY * 2, 2.0, 12), 2))
    # the far ridge, too far off to move: it covers the foot of the wood in two places; light on its crest, its lee side blue
    x = XX + .5
    crest = foot + 1.6 - 4.4 * np.exp(-((x - 15) / 8.5) ** 2) - 3.6 * np.exp(-((x - 54) / 9.5) ** 4)
    v = YY + .5 - crest
    T.put(v >= 0, 'nl_driftsand', whole(np.clip(4.3 + .22 * v + .7 * (vn(XX / 8, YY * .8, 1.0, 4) - .5), 3.8, 5.6), 2))
    T.put((v >= 0) & (v < 1), 'nl_driftsand', 7.2)
    for a, b in HEATHER:
        on = (x > a) & (x < b) & (v >= 0) & (v < .3 + 1.3 * tuft)
        T.put(on, 'nl_boarbristle', whole(3.4 + 1.6 * vn(XX, YY * 2, 2.0, 12), 2))
    T.put(T.isa('nl_boarbristle') & (_hash(XX, YY, 5) > .86), 'nl_dog', 4.0)


HEATHER = (2, 7), (25, 41)                                                    # patches of it on the far ridge, from column to column


def sand(T, art, t):
    """The near sand: one low ridge, wind ripples, tufts and heather, all moving as one."""
    c = cam(t) % LOOP
    w = XX + c
    up = rise(w)
    v = YY - PATH[art] + up                                                   # rows below the path
    u = (w % LOOP) / LOOP * 2 * np.pi                                         # noise on a ring, so that the pattern closes
    n = lambda f, s: vn(f * np.cos(u) + 20, f * np.sin(u) + 20 + v * .55, 1.0, s)          # noqa: E731
    crest = -7.4 - 1.1 * np.cos(u - RIDGE * .11 - .6)
    on = v >= crest
    slope = np.cos(2 * np.pi * (w - RIDGE) / LOOP + np.pi / 2)                    # the side that faces the sun
    s = 5.3 + .6 * slope - .02 * v
    s = s + np.where(np.sin(v * 2.2 + 2.6 * np.sin(u * 2 + v * .25) + 3 * n(4, 8)) > .45, -.5, 0) * (v > -4) + .6 * (n(3, 9) - .5)
    T.put(on, 'nl_driftsand', whole(np.clip(s, 4.6, 7.0), 2))
    T.put(on & (v < crest + 1) & (slope > -.35), 'nl_driftsand', 7.4)
    # the ridge in front: a lit crest, and the lee side towards us in soft blue
    v = YY + .5 - PATH[art] - FRONT[art] - 1.7 * np.cos(u - 1.2) - .5 * np.cos(2 * u)
    T.put(v >= 0, 'nl_driftsand', whole(np.clip(3.5 + .3 * v + .5 * (n(3, 9) - .5), 3.4, 5.4), 2))
    T.put((v >= 0) & (v < 1), 'nl_driftsand', 6.5)
    T.put((v >= 1) & (T.step < 4.1), 'nl_sandshade', T.step)


TUFTS = [(30, 15), (17, 13), (2, 17)]                                         # grey hair-grass: column, rows below the path


def growth(T, art, t):
    c = cam(t) % LOOP
    for x, d in TUFTS:
        for shift in (0, LOOP):
            X = x - c + shift if x - c + shift < 70 else -99
            y = PATH[art] + d - int(round(float(rise(x))))
            if y <= 65:                                                        # below that only its tips would show
                T.sprite(['g..G..', '.g.G.g', '.gGgG.', '.dggd.'], X, y, dict(g=('nl_thatch', 5.6), G=('nl_thatch', 7.4), d=('nl_thatch', 5.2)))


# ---- the animals. Every one is drawn on its own and casts its own shadow
SOW = ['..........m..E......',
       '........mMmmmEE.....',
       '......mMrmrmrEE.....',
       '...mMMuuurrrrrrh....',
       '.mMuuuuurrrrrrrhh...',
       '.Muuurrrrrrrrrkrhh..',
       'turrrrrrrrrrrrrrrhhN',
       'trrrrrrrrrrrrrggggNN',
       't.rrrrrrrrrrrvvgggg.',
       't..vrrrvvvvvvv......']
BACK = ['..........m.........',
        '........mMmEEm......',
        '......mMrrmEEhm.....',
        '...mMMuuuvhhEhrr....',
        '.mMuuuuuvhkhhrrrh...',
        '.Muuurrvhhhhhrrrr...',
        'turrrvNhhhggrrrrr...',
        'trrrrvNNgggvrrrr....',
        't.rrrrvvvvvrrrr.....',
        't..vrrrvvvvvvvv.....']                                                # she looks round for the last one
BRISTLE = dict(m=('nl_boarbristle', 7.4), M=('nl_boarbristle', 6.0), u=('nl_boarbristle', 3.6), r=('nl_boarbristle', 3.0), v=('nl_boarbristle', 1.8), h=('nl_boarbristle', 5.0), g=('nl_boarbristle', 4.2), E=('nl_boarbristle', 2.0), k=('nl_boarbristle', 0.0),
               N=('nl_boarbristle', 6.4), t=('nl_boarbristle', 2.0))
PIG = ['....E..',
       '.bbwW..',
       'bccchh.',
       'bbbbkhn',
       'bdddh..']                                                              # a long light line, a softer one under it, the ear on the head
# the last one's own poses, feet included: l a near leg, L a far one, s sand on the snout
ACT = {'nose': ['.bbb....',
                'bcccbE..',
                'bbbbbhh.',
                'bdddbhkh',
                'L.lL..hn',
                'l..l....'],
       'push': ['.bbbb...',
                'bccccbE.',
                'bbbbbbhh',
                'bddddhkh',
                'L.lL..hn',
                'l..l....'],
       'look': ['.....E..',
                '....hhh.',
                '.bbbhkhn',
                'bccchhh.',
                'bbbbbh..',
                'bdddb...',
                'lL.lL...',
                'l..l....'],
       'fly': ['.....E...',
               '..bbwW...',
               '.bccchh..',
               '.bbbbbkhn',
               '..dddhh..',
               '.ll...lL.',
               'L.......l',
               '.........'],
       'land': ['.bbb.....',
                'bcccbE...',
                'bbbbbhh..',
                'lbdddbkhn',
                'L...lL...',
                '....l....'],
       'gather': ['.....E..',
                  '.bbbwW..',
                  'bcccchh.',
                  'bbbbbkhn',
                  'bddddhh.',
                  '.lL.lL..',
                  '........'],
       'trip': ['.bb.....',
                'bcbb....',
                'lbccbE..',
                'lLbbbhh.',
                '..ddbhkh',
                '......hn'],
       'down': ['.bbb....',
                'bcccbE..',
                'lbbbbhh.',
                'lLddbhkh',
                'l.L.l.hs'],
       'sandy': ['....E..',
                 '.bbwW..',
                 'bccchh.',
                 'bbbbkhs',
                 'bdddhs.',
                 'lL.lL..',
                 'l..l...'],
       'shake': ['.......s',
                 '.bbbEh..',
                 'bccchhs.',
                 'bbbbhkh.',
                 'bdddhh.s',
                 'lL.lL...',
                 'l..l....']}
COAT = dict(b=('nl_dog', 3.8), w=('nl_dog', 4.8), W=('nl_dog', 6.4), h=('nl_dog', 5.2), c=('nl_dog', 7.6), d=('nl_dog', 6.2), E=('nl_dog', 2.0), k=('nl_hair', 0.0), n=('nl_hair', 4.4), s=('nl_driftsand', 8.4), l=('nl_dog', 2.6), L=('nl_dog', 1.6))


def gone(who, t):
    """How far an animal has walked since it last stood, by pose t; None while it stands."""
    far = 0.0
    q = t
    step = lambda q: np.hypot(who(q)[0] + cam(q) - who(q - 1)[0] - cam(q - 1), .7 * (who(q)[1] - who(q - 1)[1]))      # noqa: E731
    if step(t) == 0 and step(t - 1) == 0:
        return None
    while step(q) > 0 or q == t:
        far += step(q)
        q -= 1
    return far


def footfall(phase, stride, duty):
    """Where a foot is before (+) or behind (-) its hip and whether it is lifted, for a phase in cycles."""
    f = phase % 1.0
    reach = stride * duty
    if f < duty:
        return reach * (.5 - f / duty), 0
    return reach * ((f - duty) / (1 - duty) - .5), 1


def sow(art, t):
    T = Tones()
    c = cam(t)
    far = gone(lambda q: (SOW_X, 0), t)
    y0 = PATH[art] - int(round(float(rise(SOW_X + 10 + c))))
    feet = []
    legs = [(4.5, .5, 1.0), (12.5, .75, 1.0), (3.5, 0, 2.2), (11.5, .25, 2.2)]   # hip column, phase, tone; the far pair first
    for hip, ph, tone in legs:
        dx, lift = (0, 0) if far is None else footfall(far / 15.0 + ph, 15.0, .6)
        if far is None:
            dx = {.5: 1, .75: 1, 0: -1, .25: 0}[ph]
        x = SOW_X + hip
        fx = SOW_X + np.floor(hip + dx) + .5
        y = PATH[art] - int(round(float(rise(fx + c)))) - lift
        knee = ((x + fx) / 2 + (.6 if lift else 0), y - 3.0)
        T.put(along((x, y0 - 4.5), knee, 1.0) | along(knee, (fx, y + .5), .62), 'nl_boarbristle', tone)
        T.dot(fx, y, 'nl_boarbristle', .4)
        if not lift:
            feet.append((int(fx), y))
    T.sprite(BACK if LOOKS[0] <= t % BEATS < LOOKS[1] else SOW, SOW_X, y0 - 3, BRISTLE)
    return T, y0, feet


def piglet(art, t, who, k, how='trot'):
    T = Tones()
    c = cam(t)
    x, d = who(t)
    far = gone(who, t)
    y0 = PATH[art] + d - int(round(float(rise(x + 3 + c))))
    if how in ACT:
        T.sprite(ACT[how], x - (how == 'fly'), y0, COAT)
        return T, y0, [(i, y0) for i in range(N) if T.step[y0, i] >= 0]
    feet = []
    for hip, ph, tone in ((1.5, .5, 1.8), (4.5, 0, 1.8), (1.5, 0, 3.0), (4.5, .5, 3.0)):
        dx, lift = (0, 0) if far is None else footfall(far / 10.5 + ph + .29 * k, 10.5, .5)
        col = int(np.floor(x + hip + np.clip(dx, -1.4, 1.4)))
        T.dot(int(x + hip), y0 - 1, 'nl_dog', tone)
        if not lift:
            T.dot(col, y0, 'nl_dog', tone - 1)
            feet.append((col, y0))
    T.sprite(PIG, x, y0 - 2, COAT)
    return T, y0, feet


def tracks(T, art, t):
    """Prints of every animal, laid where its feet have stood; they stay in the sand and leave the picture with it."""
    if not PRINTS:
        for i in range(-1, 5):
            for q in range(-BEATS, BEATS):
                x, d = (SOW_X, 0) if i < 0 else place(i, q) if i < 4 else at_pose(LAST, q % BEATS)[:2]
                far = cam(q) + x
                step = 7 if i < 0 else 5
                for foot in (0, 1):
                    PRINTS.append((int((far + 2) // step * step + 3 * foot + (i * 2) % 5), d - foot, q, i))
    seen = np.zeros((N, N), bool)
    for w, d, q, i in PRINTS:
        X = w - cam(t)
        if q < t - 1 and 0 <= X < N:
            y = PATH[art] + d - int(round(float(rise(w))))
            seen[y, X:X + (2 if i < 0 else 1)] = True
    T.lift(seen & T.isa('nl_driftsand'), -1.0)


PRINTS = []


def shadow(B, foot, feet):
    """The mask of the long shadow of what is painted in B, on the ground: sheared to the left and laid down from the row below its feet; it touches every foot that stands."""
    on = B.step >= 0
    cast = np.zeros((N, N), bool)
    for part in (0, .5, 1):                                                   # each row of it takes in all the rows of the animal that fall there
        h = (YY - foot - 1 + part) / FOOT[1]
        sx, sy = np.round(XX + FOOT[0] * h).astype(int), np.round(foot - h).astype(int)
        ok = (YY > foot) & (h >= 0) & (sx >= 0) & (sx < N) & (sy >= 0)
        cast[ok] |= on[sy[ok], sx[ok]]
    for x, y in feet:
        cast |= box(x - 1, y + 1, x, y + 1)
    return cast


def cone(T, art, t):
    """A pine cone; the last one's nose rolls it on by a column, twice, and when it trips over it the cone rolls back."""
    for shift, moved in ((0, at_pose(ROLL, t)), (LOOP, 0)):
        X = CONE[0] + moved - cam(t) % LOOP + shift
        T.sprite(['.aa.', 'abab', '.bb.'], X, PATH[art] + CONE[1] - int(round(float(rise(CONE[0])))), dict(a=('nl_dog', 5.0), b=('nl_dog', 2.2)))


def scene(p, art):
    t = (p + START) % BEATS
    G = Tones()
    backdrop(G, art)
    sand(G, art, t)
    last = lambda q: at_pose(LAST, q % BEATS)[:2]    # noqa: E731
    herd = [(0, *sow(art, t))]
    for k in range(4):
        who = lambda q, k=k: place(k, q)                                      # noqa: E731
        herd.append((who(t)[1], *piglet(art, t, who, k)))
    herd.append((last(t)[1], *piglet(art, t, last, 4, at_pose(LAST, t)[2])))
    tracks(G, art, t)
    dark = np.zeros((N, N), bool)
    for _, B, foot, feet in herd:
        dark |= shadow(B, foot, feet)
    dark &= G.isa('nl_driftsand')
    G.lift(dark, -2.2)
    G.put(dark, 'nl_sandshade', G.step)                                       # the sky's own blue in the shade; both ramps are equally light there
    growth(G, art, t)
    cone(G, art, t)
    im = np.zeros((N, N, 3))
    G.lay(im)
    for _, B, _, _ in sorted(herd, key=lambda a: a[0]):
        B.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'piglets')


if __name__ == '__main__':
    skies = {'sunrise': [(y, pk.shade('nl_dunedawn', s)) for y, s in SKY[False]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
