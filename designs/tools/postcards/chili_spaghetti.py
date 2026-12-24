"""chili-spaghetti: a Cincinnati counter cook ladles chili over spaghetti and drops a heap of cheese on it as high as the customer's nose; Chili on Spaghetti, for the Ohio series, 7 March 2029, on a 64x64 LED panel.

The picture. Late evening at a counter with a steel top. Behind it stands the cook, seen from the side, in a light blue shirt and a dark blue apron, one arm stretched out straight with two oval plates of spaghetti on it, one on the forearm and one on the palm. Below the arm stand a pan of dark bean chili with a ladle and a pan of shredded cheese. At the end of the counter sits an older customer in a violet sweater, a plain white cloth with a thin teal border tucked in at the collar. On the counter stands a bowl of little round crackers.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; it opens on the third handful). The customer tucks the bib in. The cook takes the ladle out of the pan, pours chili over the last plate and puts the ladle back; then comes the cheese: a handful, another, and one more, until the heap is as high as the customer's nose. The customer's eyes grow, the back goes straight; then a grin. The customer takes the plate off the cook's palm, holds it a moment, eyes just over the cheese, and passes it on to the next seat, out of the picture.

How the loop closes. The cook pushes the plate from the forearm out to the palm, brings a new one up from under the counter and sets it on the forearm. The reach has pulled one corner of the bib out of the collar, and it hangs folded over; the customer tucks it in again. Both plates, the ladle, the bib and all four hands are then where they were. Nothing moves without a hand on it.

The face. Clock and date stand on the plain dark green wall in the light text pair, between two lamps that hang outside columns 10-54; nothing changes at columns 10-54 above row 28. The art version moves everything up by nine rows and shows a shelf of plates, a window on the dark street and three empty stools.

Facts, each from a page that was read. What's Cooking America: the chili is ladled over the spaghetti; small oval plates are traditional; beans or onions go between chili and cheese. The Splendid Table: 2 cups of spaghetti under 1 cup of chili, then beans, onion and last the cheese, grated on the smallest side of a box grater into long threads like cotton. Roads and Kingdoms: cheese piled three inches high, and a plastic bib tied round the neck. Wikipedia: spaghetti, chili and cheese make a three-way, usually with oyster crackers beside it. Climb the Ladder on serving: the second plate lies along the forearm against the wrist, the forearm stable and level. WebstaurantStore: an oval platter of 9 1/2 by 7 1/4 inches; bar tops are 40 to 42 inches high, their stools 28 to 30.

Sizes. From the counter's edge to the cook's crown are 26 px, about 0.63 m for somebody of 1.7 m behind a top of 42 inches: 41 px to the metre. A plate of 0.24 m would be 10 px and is 12, so that a rim shows beside the spaghetti. Three inches of cheese would be 3 px; the heap is 9, 2.9 times that, which is the joke. A stool 30 inches high stands 12 px under the top and is drawn 11. An arm to the wrist, 0.55 m, would be 23 px; the cook's are 25, the customer's 22. A strand of spaghetti and a thread of cheese are far thinner than a pixel and are drawn as one.

Where it departs from them. The beans are in the chili and not a layer of their own. The bib is a plain cloth and not plastic, and tucked, not tied, as the plan asks. A server's elbow would be bent; here the arm is straight, so that both plates show. The room, the people and the counter are made up and belong to no real parlour.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chili-spaghetti'
FRAMES, SPEED = 48, 200
META = {"title": "Chili on Spaghetti", "category": "creative",
        "description": "Late evening at a Cincinnati counter. The cook has two plates of spaghetti lined up along one arm, ladles chili over the last one and drops bright cheese on it, a handful, another, and one more, until the heap is as high as the customer's nose. The customer, bib just tucked in, leans back, then grins, takes the plate and passes it on to the next seat. There is another one coming. "
                       "#cincinnatichili #ohio #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'oh_coasterwood': pk.make_ramp(['#343C54', '#646C80', '#949A9E', '#C2C2B8', '#E6E2D2', '#FEFCF0']),
    'oh_counterlamp': pk.make_ramp(['#3A1E28', '#7C4632', '#BE8248', '#ECC27C', '#FEECBC', '#FFFEF0']),
    'oh_chili': pk.make_ramp(['#260E16', '#561E18', '#8E3E20', '#C06C34', '#E8AC6C', '#FFE8C0']),
    'oh_cheddar': pk.make_ramp(['#7A3410', '#C46A12', '#F2A01E', '#FFCA42', '#FFE68C', '#FFFADA']),
    'oh_peanut': pk.make_ramp(['#4C2A20', '#8A5630', '#C08A48', '#E4B872', '#F8DEA8', '#FFF8E2']),
    # ---- carried over through the Netherlands's opener from earlier series, colours unchanged
    'oh_nightblue': pk.make_ramp(['#0A1028', '#162650', '#28467E', '#4C76AE', '#96B4D2', '#E6EEF0']),
    'oh_hullwhite': pk.make_ramp(['#3E4468', '#707898', '#A6ACB8', '#D8D6CC', '#F6F0DE', '#FFFDF2']),
    'oh_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'oh_gatesteel': pk.make_ramp(['#1C2638', '#3C4C62', '#66788A', '#98A6AE', '#CCD2CE', '#F6F4E8']),
    'oh_blackiron': pk.make_ramp(['#0C0A14', '#221C24', '#40363A', '#6E5E58', '#AE9884', '#F0DEC2']),
    'oh_batter': pk.make_ramp(['#4A2414', '#90541E', '#CC8C32', '#F0BE64', '#FCE2A4', '#FFF8E0']),
    'oh_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'oh_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'oh_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'oh_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'oh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'oh_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'oh_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ()


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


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

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version: everything is drawn in the rows of the face; the art version moves it up by RISE
RISE = {False: 0, True: 9}
E = 54                                                                        # the counter's far edge
WALL = 'oh_shutter_green'
ROOM = {False: ((0, 1.6), (12, 2.0), (28, 2.6), (54, 3.4)), True: ((0, 1.8), (20, 2.8), (45, 3.2))}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(k for k in table if k <= p)]


def limb(T, a, b, w, name, step, w2=None):
    """A limb from a to b, w wide at a and w2 at b, with round ends."""
    (ax, ay), (bx, by) = a, b
    dx, dy = bx - ax, by - ay
    u = np.clip(((XX - ax) * dx + (YY - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    on = np.hypot(XX - ax - u * dx, YY - ay - u * dy) <= (w + ((w2 or w) - w) * u) / 2
    T.put(on, name, step)
    return on


# ---- the two people. Letters: h hair, H its light, s skin, k ear, n nose, m mouth, e eye
COOK = ['...hhhhh...',
        '.hhHHhhhh..',
        'hhHhhhhhhh.',
        'hhhhhhssss.',
        'hhhhhsssss.',
        'hhhksssess.',
        'hhhkssssssn',
        '.h.ssssmms.',
        '...sssssss.',
        '....sssss..']
GUEST = ['..hhhhh...',
         '.hHHhhhh..',
         'hHhhhhhhh.',
         'hhhhsssss.',
         'hhhssssss.',
         'hhksssess.',
         '.hkssssssn',
         '..ssssmms.',
         '..sssssss.',
         '...sssss..']
SKIN = {'cook': ('oh_skindeep', 5.0), 'guest': ('oh_skin', 6.6)}
HAIR = {'cook': ('oh_hair', .6), 'guest': ('oh_hair', 7.6)}
SHIRT = {'cook': ('oh_paint_blue', 6.4), 'guest': ('oh_cloth_plum', 4.4)}
APRON = ('oh_paint_blue', 1.6)
BONE = {'cook': 12.5, 'guest': 11.0}
ARMS = {}


def head(T, who, x, foot, look='ahead', smile=False):
    """A profile; the cook looks to the right, the guest to the left. x: the first column."""
    n, v = SKIN[who]
    h, k = HAIR[who]
    R = [list(q) for q in (COOK if who == 'cook' else GUEST)]
    if smile:
        i = [''.join(q).find('mm') for q in R]
        r = max(j for j, c in enumerate(i) if c > 0)
        R[r][i[r] - 1] = 'm'
        R[r - 1][i[r] - 2] = 'm'
    if look == 'wide':
        r = [j for j, q in enumerate(R) if 'e' in q][0]
        R[r - 1][R[r].index('e')] = 'e'
    T.sprite([''.join(q) for q in R], x, foot, dict(h=(h, k), H=(h, k + 1.4), s=(n, v), k=(n, v - .8), n=(n, v + .4), m=(n, v - 1.1), e=('oh_hair', 0)), who == 'guest')


def elbow(who, part, a, c, side):
    """The elbow between shoulder a and wrist c, both bones of one length; the build stops when a hand is out of reach."""
    b = BONE[who]
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * b + 1e-6:
        raise ValueError(f'{who} {part} out of reach: {a} {c} {d:.1f}')
    k = np.sqrt(max(0, b * b - d * d / 4)) / max(d, .1) * side
    e = ((a[0] + c[0]) / 2 - dy * k, (a[1] + c[1]) / 2 + dx * k)
    ARMS.setdefault((who, part), []).append((a, e, c))
    return e


def arm(T, who, part, a, c, side, dim=0.0):
    """A short sleeve (the cook) or a long one (the guest) over two equal bones, with a dark edge below."""
    e = elbow(who, part, a, c, side)
    n, v = SKIN[who]
    m, w = SHIRT[who]
    S = Tones()
    f = lambda p, q, t: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    if who == 'cook':
        limb(S, e, c, 3.4, n, v - dim, 2.9)
        limb(S, a, e, 4.0, n, v - dim, 3.4)
        limb(S, a, f(a, e, .52), 5.0, m, w + .8 - dim, 4.8)
    else:
        limb(S, a, e, 4.0, m, w + 1.0 - dim, 3.6)
        limb(S, e, f(e, c, .9), 3.6, m, w + 1.6 - dim, 3.0)
    on = S.step >= 0
    under = np.roll(on, 1, 0) & ~on & (np.hypot(XX - a[0], YY - a[1]) > 4)
    T.lift(under, -1.2)
    for i, name in enumerate(S.names):
        T.put(S.name == i, name, S.step)
    return e


HANDS = {'grip': ['.ss.', 'ssst', 'ssst', '.ff.'],                           # a fist seen from the side
         'pinch': ['sss..', 'ssss.', 'fssst', '..f.f'],                      # fingers down
         'under': ['t....', 'sssst', 'fssss'],                               # a palm that carries
         'flat': ['.sss.', 'sssss', 'tff..'],
         'rim': ['.ss.', 'sstt', 'sss.', '.ff.'],                             # thumb over the edge of a plate
         'tuck': ['..ss.', '.ssst', '.sss.', '.ff..']}


def hand(T, who, how, x, y, flip=False):
    """x, y: the first column and the first row."""
    n, v = SKIN[who]
    rows = HANDS[how]
    T.sprite(rows, x, y + len(rows) - 1, dict(s=(n, v + .3), t=(n, v + 1.1), f=(n, v - .8)), flip)


# ---- food. A plate is 12 wide; x: its first column, y: the row of its front rim. S, s strands, d the gaps between them, w the plate, m its foot
PASTA = ['...SSSS.....',                                              # long strands in loops across each other; loose ends hang over the rim
         '.SSsddsSSS..',
         'S..SSSddssS.',
         'S.SsddSSddsS',
         '.SdSSdSsSdsS',
         'wdSddSsddSdS',
         'wwSmwwwwwswS',
         '.mSmmmmmmm.S',
         '...........S',
         '..........S.']
CHILI = {1: ['', '......cc....', '.....cbcc...', '......cccc..', '........c...'],
         2: ['.....cc.....', '....cbccGc..', '....cccccbc.', '.....ccGccc.', '.......ccb..', '........c...'],
         3: ['....cccc....', '...cbccGcc..', '...ccccbccb.', '..cGccccccc.', '....cccbccG.', '......cc.cb.', '.........c..']}
# the cheese: for each handful the top and the foot of the heap in each column, in rows of PASTA
HEAP = {1: ((9, 9, 9, 1, 0, -1, -1, 0, 0, 1, 9, 9), (0, 0, 0, 2, 3, 1, 1, 2, 1, 2, 0, 0), ((2, 2), (3, 0), (6, 2), (6, 4), (9, 0), (10, 2), (10, 4))),
        2: ((9, 1, 0, -1, -2, -2, -2, -2, -1, -1, 1, 9), (0, 3, 2, 3, 4, 3, 2, 2, 3, 2, 2, 0), ((0, 3), (1, -1), (6, 4), (8, 5), (10, 0), (11, 2))),
        3: ((1, -1, -2, -3, -4, -4, -4, -4, -4, -3, -1, 0), (4, 5, 4, 3, 4, 3, 3, 2, 3, 1, 1, 1), ((-1, 2), (0, -1), (2, -3), (3, 5), (8, 6), (9, 3), (10, -2)))}
SEED = 36
CHEESE_TONES = (9.0, 7.2, 5.8)
LIE = ((1, -1), (1, 1), (1, -1), (1, 0))                      # how a shred lies


def shreds(T, x, y, heap):
    """A loose heap of cheese: short strands lying slantwise over each other, single ones sticking out or slid down."""
    top, foot, single = HEAP[heap]
    within = lambda i, j: 0 <= i < 12 and top[i] <= j <= foot[i]
    for i in range(12):
        for j in range(top[i], foot[i] + 1):
            T.dot(x + i, y - 6 + j, 'oh_cheddar', CHEESE_TONES[1])
    for k in range(60):
        i, j = int(_hash(k, 1, SEED) * 13) - 1, int(_hash(k, 2, SEED) * 12) - 6
        dx, dy = LIE[k % len(LIE)]
        P = [(i + dx * n, j + dy * n) for n in range(2 + (k % 3 > 0))]
        if all(within(*p) for p in P):
            for p in P:
                T.dot(x + p[0], y - 6 + p[1], 'oh_cheddar', CHEESE_TONES[k % 5 % 2 * 2])
    for i, j in single:
        T.dot(x + i, y - 6 + j, 'oh_cheddar', CHEESE_TONES[(i + j) % 2])


def plate(T, x, y, food=0, heap=0):
    """An oval plate from a little above; food 0: spaghetti, 1-3: more and more chili over it; heap 0-3: handfuls of cheese."""
    T.sprite(PASTA, x, y + 3, dict(s=('oh_peanut', 6.2), S=('oh_peanut', 8.6), d=('oh_peanut', 4.0), w=('oh_hullwhite', 7.0), m=('oh_hullwhite', 3.0)))
    if food:
        T.sprite(CHILI[food], x, y - 7 + len(CHILI[food]), dict(c=('oh_chili', 2.0), b=('oh_chili', 4.6), G=('oh_chili', 7.0)))
    if heap:
        shreds(T, x, y, heap)


FALL = (((35, 0, 1), (38, 2, -1)), ((36, 1, -1), (34, 3, 1), (38, 4, 1)), ((36, 0, 1), (35, 3, -1), (38, 5, 1)))


def strands(T, top, foot, n):
    """Cheese on its way from the fingers down to the heap, a few slanting shreds."""
    for k, (x, y, d) in enumerate(FALL[n]):
        for i in range(2):
            if top + y + d * i < foot:
                T.dot(x + i, top + y + d * i, 'oh_cheddar', CHEESE_TONES[k % 2 * 2 - k % 2])


def ladle(T, y, u, v, full):
    """A ladle: its handle in column u from the fist at row y down to its bowl, whose rim is row v. The bowl hangs level."""
    T.put(box(u, y, u, v), 'oh_gatesteel', 7.4)
    T.sprite(['LccccL', 'mmmmmd', '.mmmd.'], u, v + 2, dict(L=('oh_gatesteel', 8.6), m=('oh_gatesteel', 6.0), d=('oh_gatesteel', 4.0), c=('oh_chili', 2.4) if full else ('oh_gatesteel', 3.0)))


# ---- the timetable. t is the pose in the story; the loop opens on START of it
START = 18
SHOULDER = {'work': (9.5, 42.0), 'carry': (12.0, 45.0), 'left': (49.0, 46.5), 'right': (60.0, 46.5)}
IN, OUT, RIM = 19, 32, 42                                                     # the plates' first columns on forearm and palm, and the row of their rims
# the working hand: (what it does, wrist)
WORK = {0: ('dip', (23, 46)), 1: ('lift', (23, 37)), 2: ('carry', (29, 31)), 3: ('pour', (30, 30)), 6: ('empty', (26, 33)), 7: ('dip', (23, 46)),
        8: ('grab', (30.5, 48)), 9: ('bring', (31, 38)), 10: ('drop', (31, 32)), 12: ('grab', (30.5, 48)), 13: ('bring', (31, 36)), 14: ('drop', (31, 31)),
        16: ('grab', (30.5, 48)), 17: ('bring', (30, 32)), 18: ('drop', (30.5, 29.5)), 20: ('done', (28, 32)), 21: ('done', (22, 36)), 22: ('push', (16.5, 41)), 26: ('push', (23.5, 41)),
        27: ('push', (29.5, 41)), 28: ('under', (17, 57)), 29: ('fetch', (17, 52)), 30: ('fetch', (16, 43)), 31: ('fetch', (16.5, 41))}
FRESH = {29: (20, 54), 30: (19, 45), 31: (19, 42)}                                # the plate that comes up from under the counter
SLIDE = {26: 26, 27: 32}
FOOD = {0: 0, 3: 1, 4: 2, 5: 3}                                               # chili on the outer plate
CHEESE = {0: 0, 11: 1, 15: 2, 19: 3}
# the guest: the plate's way in the hands (first column, rim), the wrists of both arms, how far they lean back, their look
TAKEN = {22: (32, 42), 23: (35, 44), 24: (37, 47), 25: (43, 49), 28: (49, 49), 29: (60, 49), 30: (65, 49)}
RIGHT = {21: (47, 45), 22: (47, 43), 23: (50, 45), 24: (46, 49), 25: (49, 51)}
LEFT = {0: (53.5, 46), 5: (56, 57), 25: (53, 51), 28: (55, 51), 29: (62, 51), 30: (64, 51), 31: (56, 50)}
LEAN = {0: 0, 18: 1, 21: 0}
MOOD = {0: 'ahead', 11: 'wide', 21: 'smile'}


def lamp(T, x, y):
    """A copper shade on a cord, the bright bulb below it and its light on the wall."""
    glow = np.clip(1 - np.hypot(XX - x, (YY - y - 2) * .8) / 14, 0, .87) * (YY > y - 1)
    T.lift(T.isa(WALL), np.round(glow * 4) / 2)
    T.put(box(x, 0, x, y - 4), 'oh_blackiron', 1.0)
    T.sprite(['...c...', '.cCccd.', 'cCccccd', 'wwwwwww', '..www..'], x - 3, y + 1, dict(c=('oh_varnish', 5.4), C=('oh_varnish', 7.6), d=('oh_varnish', 3.8), w=('oh_counterlamp', 9.4)))


STACKS = ((21, 4, 7), (30, 6, 7), (39, 3, 5))                                 # plates on the shelf: first column, how many, how wide


def room(T, art):
    T.put(YY >= 0, WALL, sky_steps(ROOM[art], YY))
    if not art:
        for x in (4, 59):
            lamp(T, x, 6)
        return
    T.put(box(51, 0, 63, 17), 'oh_varnish', 4.4)                          # a window on the dark street
    T.put(box(52, 0, 63, 16), 'oh_nightblue', np.interp(YY, (0, 16), (1.0, 2.6)))
    T.put(box(52, 9, 57, 16), 'oh_nightblue', 1.0)
    T.put(box(58, 5, 63, 16), 'oh_nightblue', .5)
    for x, y in ((54, 11), (60, 7), (60, 12)):
        T.put(box(x, y, x + 1, y + 1), 'oh_counterlamp', 6.4)
    for x in (12, 42):
        lamp(T, x, 6)
    T.put(box(19, 17, 45, 17), 'oh_varnish', 5.4)
    T.put(box(19, 18, 45, 18), WALL, 1.4)
    for x, n, w in STACKS:
        for i in range(n):
            T.put(box(x + 1 - i % 2, 16 - i, x + w - 2 + i % 2, 16 - i), 'oh_hullwhite', 7.4 if i % 2 else 3.6)


def stools(T):
    """Empty stools on this side of the counter, only in the art version."""
    T.put((YY > 51) & (XX % 9 == 4) & T.isa('oh_varnish'), 'oh_varnish', 1.6)
    for x in (12, 33, 54):
        T.put(box(x - 1, 60, x + 1, 63), 'oh_gatesteel', 5.0)
        T.put(box(x + 1, 60, x + 1, 63), 'oh_gatesteel', 3.0)
        T.put(box(x - 5, 57, x + 5, 59), 'oh_cloth_teal', 3.2)
        T.put(box(x - 4, 56, x + 4, 56) | box(x - 5, 57, x + 5, 57), 'oh_cloth_teal', 5.0)
        T.put(box(x - 4, 60, x + 4, 60), 'oh_gatesteel', 6.6)


def steam(im, wall, t, up):
    """Thin pale threads over the pot and over the hot chili, only on the bare wall: they pass behind plates, arms and faces."""
    a = np.zeros((N, N))
    for x0, y0, s, top, k in ((21, 47, 0, 18, 1), (29, 47, 13, 18, 1), (36, 37, 5, 9, float(np.interp(t, (3, 6, 10, 13), (0, 1, 1, 0))))):
        h = y0 - up - YY                                                  # how far above its source
        x = x0 + (.4 + h * .07) * np.sin(h * .55 - (t * 2 + s) * np.pi / 16 * 2)
        thick = np.clip(1.5 - np.abs(XX - x) / (.8 + h * .03), 0, 1)
        a = np.maximum(a, k * .46 * thick * np.interp(h, (0, 2, top / 2, top), (0, 1, .8, 0)) * (.75 + .25 * np.sin(h * .8 - (t * 2 + s) * np.pi / 16 * 2)))
    a = np.round(a * 10)[..., None] / 10 * wall[..., None]
    im[:] = im * (1 - a) + np.array(rgb('#F2EEE0'), float) * a


def cook(T, proud):
    n, v = SHIRT['cook']
    T.put(box(4, 39, 16, E), n, v - .8)
    T.put(box(2, 40, 17, E), n, v - .8)
    T.put(box(7, 38, 12, 38), SKIN['cook'][0], 4.0)
    T.put(box(9, 43, 17, E), *APRON)
    T.put(box(12, 39, 13, 43), *APRON)
    head(T, 'cook', 5, 37, smile=proud)


def guest(T, t):
    n, v = SHIRT['guest']
    dx, mood = at_pose(LEAN, t), at_pose(MOOD, t)
    T.put(box(48 + dx, 43, 61 + dx, E), n, v)
    T.put(box(47 + dx, 44, 62 + dx, E), n, v)
    T.put(box(53 + dx, 42, 57 + dx, 42), SKIN['guest'][0], 5.4)
    loose = t > 21
    # the cloth: a tuck at the collar, folds (g), a stripe (t) near the hem, two free corners, one lower than the other
    rows = ['..ww...', '..wgw..', '.wwgww.', 'wtwwgww', 'wtwwgww', 'wtwwgww', 'wtttwgw', 'wwwwttt', '..wwwww', '.....ww']
    if loose:                                                             # one corner has slipped out of the collar and hangs down, its underside in shade
        rows = ['....ww.', '....www', '...wwww', '..gwwww', '.ggwwww', 'gggwwww', 'dggwwww', 'wdgtttt', 'wwdwwww', '....www']
    on = T.sprite(rows, 52 + dx, 52, dict(w=('oh_hullwhite', 8.4), g=('oh_hullwhite', 6.2), d=('oh_hullwhite', 3.6), t=('oh_cloth_teal', 6.4)))
    T.lift(np.roll(on, 1, 0) & ~on, -1.4)
    head(T, 'guest', 49 + dx, 41, mood, mood == 'smile')


def pots(T, back):
    if back:
        T.put(box(19, 48, 30, E), 'oh_gatesteel', 3.0)
        T.put(box(20, 49, 29, E), 'oh_chili', 2.4)
        T.put(box(32, 49, 43, E), 'oh_gatesteel', 3.0)
        T.sprite(['...yYyy.y..', '.yYyyyYyyY.', 'yyyYyooyyyy'], 32, 51, dict(y=('oh_cheddar', 6.4), Y=('oh_cheddar', 8.4), o=('oh_cheddar', 4.4)))
        return
    T.put(box(19, 50, 30, E), 'oh_gatesteel', 4.8)
    T.put(box(19, 50, 30, 50), 'oh_gatesteel', 7.8)
    T.put(box(20, 51, 20, E), 'oh_gatesteel', 6.4)
    T.put(box(32, 51, 43, E), 'oh_gatesteel', 4.8)
    T.put(box(32, 51, 43, 51), 'oh_gatesteel', 7.8)


def counter(T):
    T.put(YY >= E, 'oh_coasterwood', 3.4)
    T.put(YY == E, 'oh_coasterwood', 6.0)
    T.put(YY == E + 6, 'oh_gatesteel', 7.0)
    T.put(box(3, E + 2, 11, E + 2) | box(35, E + 1, 43, E + 1), 'oh_coasterwood', 4.4)        # the lamps on the polished top
    T.put(YY >= E + 7, 'oh_varnish', 2.4)
    T.sprite(['...Ccc...', '.CccCCcc.', 'wwwwwwwww', '.wwwwwwd.', '..dddd...'], 20, E + 4, dict(c=('oh_batter', 6.4), C=('oh_batter', 8.4), w=('oh_cloth_teal', 6.0), d=('oh_cloth_teal', 4.2)))      # little round crackers


def raised(T, by):
    if by:
        T.step, T.name = np.roll(T.step, -by, 0), np.roll(T.name, -by, 0)
        T.step[-by:], T.name[-by:] = T.step[-by - 1], T.name[-by - 1]


def tool(F, does, c, t):
    """What the working hand holds, and the hand itself."""
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    if does in ('dip', 'lift', 'carry', 'pour', 'empty'):
        if does != 'dip':
            ladle(F, y + 1, x + 3, y + (5 if does == 'pour' else 7), does != 'empty')
        hand(F, 'cook', 'grip', x + 1, y - 1)
    elif does in ('grab', 'drop', 'bring', 'done', 'under'):
        if does == 'bring' or (does == 'drop' and WORK.get(t, ('',))[0] == 'drop'):
            F.sprite(['.yY.y', 'Yoyy.', '.Y.oY'], x + 1, y + 4, dict(y=('oh_cheddar', 6.4), Y=('oh_cheddar', 8.6), o=('oh_cheddar', 4.6)))
        hand(F, 'cook', 'pinch', x, y - 1)
    else:
        hand(F, 'cook', 'rim', x, y - 1)


def scene(p, art):
    t = (p + START) % BEATS
    F = Tones()
    guest(F, t)
    if not 20 < t < 28:                                                  # that hand lies in the lap, behind the counter
        arm(F, 'guest', 'right', SHOULDER['right'], (57, 64), -1)
    cook(F, 19 <= t < 28)
    pots(F, True)
    does, c = at_pose(WORK, t)
    if does == 'under':
        arm(F, 'cook', 'work', SHOULDER['work'], c, 1)
        tool(F, does, c, t)
    pots(F, False)
    if t == 0 or t > 6:                                                   # the ladle stands in the pot, its end against the rim
        limb(F, (27, 50), (29, 47), 1.2, 'oh_gatesteel', 7.4)
    arm(F, 'cook', 'carry', SHOULDER['carry'], (37, 45), 1, .5)
    if t in SLIDE:
        plate(F, SLIDE[t], RIM)
    elif t < 28:
        plate(F, IN, RIM)
    if t < 22:
        plate(F, OUT, RIM, at_pose(FOOD, t), at_pose(CHEESE, t))
    elif t >= 28:
        plate(F, OUT, RIM)
    hand(F, 'cook', 'under', 36, 44)
    if t in FRESH:
        plate(F, *FRESH[t])
    if does == 'pour':
        F.put(box(38, 36, 39, 38), 'oh_chili', 2.6)
    if does == 'drop':
        n = t - max(k for k in WORK if k <= t)
        strands(F, int(c[1]) + 4, RIM - 6 + min((0,) + HEAP.get(at_pose(CHEESE, t), ((),))[0]), n)
    if does != 'under':
        arm(F, 'cook', 'work', SHOULDER['work'], c, 1)
        tool(F, does, c, t)
    counter(F)
    r, l = at_pose(RIGHT, t) if 20 < t < 28 else None, at_pose(LEFT, t)
    if 21 < t < 24:
        plate(F, *TAKEN[t], 3, 3)
    arm(F, 'guest', 'left', SHOULDER['left'], l, 1, .6 * (r is not None and t < 25))
    if r:                                                                 # across the chest, in front of the arm that rests
        arm(F, 'guest', 'right', SHOULDER['right'], r, -1)
    if 23 < t < 31:                                                       # held before the chest, in front of both sleeves
        plate(F, *at_pose(TAKEN, t), 3, 3)
    if r:
        hand(F, 'guest', 'rim' if t < 24 else 'under', r[0] - 4, r[1] - 1, True)
    x, y = int(np.floor(l[0])), int(np.floor(l[1]))
    if y > 55:
        hand(F, 'guest', 'flat', x, y - 1)
    elif 25 <= t < 31:
        hand(F, 'guest', 'under', x, y - 1)
    else:
        hand(F, 'guest', 'tuck', x - 1, y - 3)
    raised(F, RISE[art])
    T = Tones()
    room(T, art)
    for i, name in enumerate(F.names):
        T.put(F.name == i, name, F.step)
    if art:
        stools(T)
    im = np.zeros((N, N, 3))
    T.lay(im)
    steam(im, T.isa(WALL), t, RISE[art])
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'chili on spaghetti')


if __name__ == '__main__':
    walls = {'wall': [(y, pk.shade(WALL, s)) for y, s in ROOM[False] if y < 29]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
