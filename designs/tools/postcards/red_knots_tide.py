"""red-knots-tide: a crowded row of red knots at the water's edge flies up over a small wave and comes down again in the same order but for one; one of the Delaware series, for 31 May 2028, on a 64x64 LED panel.

The picture. Sunrise on a bay beach near Slaughter Beach. The sun has just come up out of the bay at the right, a narrow band of peach under a sky that is still deep blue. Silver water, biscuit sand with the tiny green eggs of horseshoe crabs, singly and in pairs along the line where the bills go. Across the whole width stands one row of birds, shoulder to shoulder as at a long table: seven red knots, russet with grey scaly backs and straight black bills, and one ruddy turnstone, with a white face, a black breast, a chestnut back and orange legs. Behind them more birds on sandbars, smaller and simpler with every bar, until they are only dots; about a hundred are drawn in the art version and eighty on the face, for the many hundreds there would be. There are no people in the picture.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The row picks up eggs, each in its turn, and the turnstone picks with them between two knots. A low swell comes in; the birds on the far bars hop over it first. Then it runs up the sand from the left as one line of foam, and the row goes up from the left, a pair at a time, hangs above the water and comes down behind the foam. The turnstone goes up higher than all others and flies too far. The knot over whose place it comes down hops aside while it is still in the air, and it lands one place further on, with a little room on both sides. Now the three of them stand still: the knot at its right has turned round and looks at it, the one at its left looks at it too, and the turnstone looks at the right one and then at the left one. The left one gives another half step, and all three go on picking. In the old place there is a gap. The second wave lifts the row again, the turnstone flies back over its new neighbour and comes down in the gap.

How the loop closes. The first wave causes the mistake and the second one the way home. While they are in the air the knots that had moved up come back to their own places as well, so the row of the last frame is the row of the first, and the next wave is already on its way past the bars.

The face. The light text pair stands on the deep sky, which turns to peach only below the date. The horizon lies eight rows lower than in the art version and the middle sandbar is left out; the sun stands further to the right. The row, the wave and the flights are the same in both versions, and nothing at columns 10 to 54 above row 28 ever changes.

Facts, each from a page that was read. Delaware Department of Natural Resources and Environmental Control: in May more than half of the red knots of the hemisphere are on the bay, their food there is for more than nine parts in ten the eggs of horseshoe crabs, ruddy turnstones are among the commonest birds beside them, the little green eggs lie on top of the sand, and the birds have usually left by the first week of June. United States Geological Survey: burrowing crabs and waves bring the buried eggs up to the surface; the beaches of the bay are narrow. United States Fish and Wildlife Service: the red knot is 23 to 28 cm long, stocky, with rather short dark legs, a black bill, and rufous in breeding plumage. Smithsonian's National Zoo and Audubon: the ruddy turnstone is 16 to 25 cm long between the two, with orange legs, a chestnut back, black patches on the breast and a black and white face. Town of Slaughter Beach: the beach is on the west side of the bay. The sun's place was computed: it rises there on that day at about 5:39, in the north-east, over the water.

Sizes. In front 48 px to the metre: the knot is 12 columns long with its bill, 25 cm; the turnstone 10 or 11, 22 cm. An egg is one pixel, which would be 2 cm, where life has three or four millimetres: many times too large, or nobody would see one. The birds behind are 4, 2 and 1 columns long.

Where it departs from them. The sandbars are there to carry the crowd and stand for a flat shore at low water. Birds that hang above a wave for a second would in truth fly a small round. Most of them would face the wind or each other and not all to the right. The town's houses are behind us. The horseshoe crabs that laid the eggs are not in the picture: at this size one from above reads as a tool with a handle.

Set here for the series: the ramps `dl_*` listed below as new and the light text pair on the sky before sunrise; the water's edge as one table (`RUN`, `WAVES`) from which everything that answers a wave takes its time.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'red-knots-tide'
FRAMES, SPEED = 48, 200
META = {"title": "Room at the Table", "category": "nature",
        "description": "Sunrise on a bay beach near Slaughter Beach, Delaware, at the end of May. Red knots and a turnstone stand shoulder to shoulder at the water's edge and pick up tiny green horseshoe crab eggs. A low wave comes, the whole row lifts, and everybody settles again exactly where they were, but for one: the turnstone has come down one place too far. They look at it. It looks at them. Then the row shuffles up half a step. "
                       "#delaware #redknot #shorebirds #sunrise #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'dl_silverdawn': pk.make_ramp(['#26304E', '#5A6A8E', '#9AA9BC', '#DCCFC4', '#FBCFA6', '#FFF0D4']),
    'dl_baysilver': pk.make_ramp(['#2C3C54', '#5E7690', '#94AAB6', '#C6D0CE', '#EEE4D0', '#FFF8E6']),
    'dl_biscuit': pk.make_ramp(['#3C3440', '#6E5C5C', '#A08874', '#CEB08C', '#EED6AC', '#FFF6DE']),
    'dl_knotrusset': pk.make_ramp(['#34161C', '#74301F', '#B4512C', '#DE8450', '#F6BE90', '#FFECD6']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'dl_bridgeboards': pk.make_ramp(['#221E20', '#484040', '#746A60', '#A0968A', '#CCC4B4', '#F4F0E2']),
    'dl_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'dl_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
})
# drawn in quarter steps
FINE = ('dl_silverdawn', 'dl_baysilver',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan: the row of the horizon and the row the front birds stand on
HORIZON = {False: 30, True: 22}
FEET = 55

SKY = {False: ((0, 0), (12, .2), (22, .5), (25, .75), (27, 3.0), (28, 5.0), (30, 7.4)), True: ((0, .1), (7, .6), (13, 1.2), (17, 2.4), (20, 5.0), (22, 7.6))}
SUN = {False: 57, True: 44}


def sky(T, p, art):
    h = HORIZON[art]
    T.put(YY < h, 'dl_silverdawn', whole(np.interp(YY, *zip(*SKY[art])), 4))
    if art:
        for y, x0, x1 in ((9, 4, 26), (10, 9, 33), (13, 36, 60), (16, 0, 17), (17, 20, 39)):     # thin level cloud, lit from below
            T.lift((YY == y) & (XX >= x0) & (XX <= x1), 1.0)
    # the sun, two thirds of it still under the edge of the bay
    r = np.hypot((XX - SUN[art]) / 1.15, YY - h - .6)
    T.lift((r < 7) & (YY < h), .75)
    T.put((r < 4.2) & (YY < h), 'dl_silverdawn', 9.6)


# ---- the wave. Its edge runs along the beach from left to right, so every column has its own time; RUN: rows the water has come up at that time
RUN = ((0, 0), (1, 1), (2, 2.4), (3, 4.4), (4, 5.6), (5, 5.8), (6, 5), (7, 3.4), (8, 1.6), (9, .6), (10, 0))
WAVES = (1, 18)
REST = 51.0


def edge(p):
    """The row of the water's edge in every column at pose p."""
    x = np.arange(N)
    y = REST + 1.2 * vn(x / 11.0, 0 * x, 1.0, 4)
    for w in WAVES:
        y = y + np.interp(p - w - x / 15.0, *zip(*RUN), left=0, right=0)
    return np.round(y)


def bay(T, p, art):
    h = HORIZON[art]
    d = (YY - h) / (REST - h)
    T.put(YY >= h, 'dl_baysilver', whole(np.interp(d, (0, .12, .35, .7, 1), (5.4, 4.2, 3.4, 3.1, 3.1)), 4))
    # long level strokes of swell, longer and wider apart toward us
    for i in range(16):
        y = h + 1 + round((REST - h - 2) * (i / 16) ** 1.3)
        a = int(_hash(i, 1, 3) * 60)
        n = 5 + int(_hash(i, 2, 3) * 12)
        T.lift((YY == y) & ((XX - a) % 40 < n), .75 if i % 3 else -.75)
    # the sun's path, broken by the same strokes
    for i in range(7):
        y, half = h + 2 * i, (4, 3, 4, 2, 3, 1, 2)[i]
        if any(b - 5 <= y <= b for b, _, tall in BARS[art] if tall == 4):
            continue
        T.put((YY == y) & (np.abs(XX - SUN[art] - (i % 3 - 1)) <= half), 'dl_baysilver', 9.4 - .3 * i)


# ---- the bars of wet sand that the ebb leaves in the shallow bay: row, first and last columns, and how tall the birds on it are
BARS = {False: ((31, ((0, 19), (21, 40), (42, 63)), 1), (35, ((0, 18), (22, 63)), 4)), True: ((25, ((0, 19), (21, 40), (42, 63)), 1), (29, ((0, 14), (18, 63)), 2), (35, ((0, 18), (22, 50), (54, 63)), 4))}
#       groups of birds on a bar (first column, how many, columns from one to the next), with sand and water between them
GROUPS = {1: ((1, 9, 2), (22, 9, 2), (43, 10, 2)), 2: ((0, 5, 3), (18, 9, 3), (48, 6, 3)), 4: ((-1, 5, 4), (22, 7, 4), (54, 3, 4))}
SMALL = {'g': ('dl_bridgeboards', 4.4), 'R': ('dl_knotrusset', 5.6), 'r': ('dl_knotrusset', 4.8), 'k': ('dl_bridgeboards', 3.4), 'l': ('dl_bridgeboards', 3.8)}
LITTLE = {'stand': ['..g.', 'gRRk', '.Rr.'], 'pick': ['g...', 'gRR.', '.rRk'], 'up': ['g.g.', '.RRk', '....']}


def crowd(T, p, art):
    """The rows behind: smaller, paler and simpler with every bar. The swell passes under them before it reaches the beach, and they hop over it."""
    for y, spans, tall in BARS[art]:
        for x0, x1 in spans:
            T.put((YY == y) & (XX >= x0) & (XX <= x1), 'dl_biscuit', 5.2)
            if tall > 1:
                T.put((YY == y + 1) & (XX >= x0 + 2 * (x0 > 0)) & (XX <= x1 - 3 * (x1 < 63)), 'dl_biscuit', 4.4)
        for a, n, by in GROUPS[tall]:
            for i in range(n):
                x = a + by * i + int(_hash(i, a, 7) * 1.6) * (tall > 1)
                hop = any(0 <= p - w + 1 - x // 14 <= 2 for w in WAVES)
                if tall == 1:
                    if _hash(i, a, 5) > .25:
                        T.dot(x, y - 1, 'dl_knotrusset', 6.6)
                    if _hash(i, a, 6) > .3:
                        T.dot(x + 1, y - 1, 'dl_knotrusset', 7.2)
                    if _hash(i, a, 9) > .35:
                        T.dot(x + i % 2, y - 2, 'dl_knotrusset', 7.8)
                elif tall == 2:
                    up = int(hop)
                    T.sprite(['.g', 'RR'] if (i + a) % 3 else ['g.', 'RR'], x, y - 1 - up, {'g': ('dl_bridgeboards', 5.0), 'R': ('dl_knotrusset', 5.8 + .8 * (i % 2))})
                else:
                    pose = 'up' if hop else 'pick' if (p + 3 * i + a) % 8 < 3 else 'stand'
                    T.sprite(LITTLE[pose], x, y - 1 + (i * 5 + a) % 3 % 2 - 2 * hop, SMALL, flip=i % 4 == 2)


def beach(T, p, art):
    e = edge(p)[XX.astype(int)]
    wettest = np.max([edge(q)[XX.astype(int)] for q in range(p - 9, p + 1)], axis=0)
    dry = 60.4 - 2.2 * vn(XX / 14.0, 0 * XX, 1.0, 8)
    T.put(YY >= e, 'dl_biscuit', whole(4.0 + .5 * (vn(XX / 5.0, YY / 1.3, 1.0, 6) > .6), 4))
    T.put(YY > dry, 'dl_biscuit', whole(4.6 + .5 * (vn(XX / 3.0, YY, 1.0, 9) > .55), 4))
    T.put((YY >= e) & (YY < wettest) & (YY <= dry + 2), 'dl_baysilver', whole(4.0 + .5 * (vn(XX / 6.0, YY / 1.2, 1.0, 12) > .55), 4))
    T.put((YY == e - 1), 'dl_baysilver', 5.8)
    T.put((YY == e - 2) & (vn(XX / 3.0, YY, 1.0, 21) > .5), 'dl_baysilver', 5.0)
    for x, y, row in EGGS:
        for k, ch in enumerate(row):
            if ch != '.' and y >= e[0, x + k]:
                T.dot(x + k, y, 'dl_livewoods', 6.4 if ch == 'a' else 7.4)


# single eggs and pairs in a loose line, a few millimetres each in life: (first column, row, and which of two greens)
EGGS = ((2, 58, 'a'), (6, 57, 'ab'), (11, 59, 'b'), (14, 57, 'a'), (17, 58, 'ba'), (23, 57, 'b'), (26, 59, 'a'), (30, 58, 'ab'), (35, 57, 'b'), (39, 57, 'a'), (42, 59, 'ba'), (47, 57, 'b'), (50, 58, 'a'), (54, 57, 'ab'), (59, 59, 'b'), (62, 58, 'a'))

# ---- the birds, drawn by hand, all looking right
KNOT = {'R': ('dl_knotrusset', 5.2), 'r': ('dl_knotrusset', 4.4), 'f': ('dl_knotrusset', 6.4), 'g': ('dl_bridgeboards', 4.2), 'd': ('dl_bridgeboards', 3.6), 'p': ('dl_bridgeboards', 6.0),
        'w': ('dl_bridgeboards', 7.6), 'k': ('dl_bridgeboards', .4), 'e': ('dl_bridgeboards', 0), 'l': ('dl_bridgeboards', 1.4)}
TURN = {'c': ('dl_knotrusset', 4.6), 'C': ('dl_knotrusset', 5.8), 'K': ('dl_bridgeboards', .6), 'w': ('dl_bridgeboards', 7.8), 'v': ('dl_bridgeboards', 7.0), 'e': ('dl_bridgeboards', 0), 'k': ('dl_bridgeboards', .6),
        'o': ('dl_tangerine', 5.0)}
K = {'stand': ['......ggg...', '.....ggeRkkk', '...pggRfR...', '.pgpgRRRR...', 'dgpgrRRRR...', '.dwrrRRR....', '...wwr......', '....l.l.....', '....l.l.....'],
     'pick': ['............', '.dg.........', '.dgpg.......', '.wgpgpg.....', '..rgpggg....', '..rRRRRgg...', '...rRRRReR..', '....l.lRfk..', '....l.l...k.'],
     'back': ['.....ggg....', '..kkkRegg...', '....RfRgg...', '.pgpgRRRR...', 'dgpgrRRRR...', '.dwrrRRR....', '...wwr......', '....l.l.....', '....l.l.....'],
     'up': ['.dd.........', '.dgg........', '..dgwg.ggg..', '...dgwggeRkkk', '..pggwgRRf..', 'dgwrRRRRRR...', '...rrRRR....', '.ll.........'],
     'level': ['.......ggg..', '..pggggeRkkk', 'dggwgggRRf..', '..dgwgRRRR..', '.dggwrRR....', '.dgg........', '.dd.........'],
     'land': ['.dg.........', '.dgpg...ggg.', '..gwpg.ggeRkkk', '...gwggRRfR.', '..pgpgRRRR..', '.dwrRRRRR...', '...wrRR.....', '....l.l.....', '....l.l.....']}
S = {'stand': ['.....www..', '....wwewkk', '..cwwKww..', '..CcKKKKw.', 'KcKCcKKKw.', '.Kwwwwww..', '...vvww...', '....o.o...', '....o.o...'],
     'pick': ['..........', '.Kc.......', '.KcCc.....', '.wcKCcc...', '..wccKKK..', '..vwwwKww.', '...vvwwwew', '....o.owwk', '....o.o..k'],
     'back': ['....www...', '..kkweww..', '....wwKw..', '..CcKKKKw.', 'KcKCcKKKw.', '.Kwwwwww..', '...vvww...', '....o.o...', '....o.o...'],
     'up': ['.KK.........', '.KcC........', '..KcwC.www..', '...Kcwwwewkk', '..cwcwwKww..', 'KwwcKKKKww..', '...vwwwww...', '.oo.........'],
     'level': ['......www..', '..cKcwwewkk', 'KwcwCwKww..', '..KcwKKKK..', '.Kccwwww...', '.Kcc.......', '.KK........'],
     'land': ['.Kc.........', '.KcwK..www..', '..Kwc.wwewkk', '...wccwKww..', '..cKcKKKw...', '.KwcKKKw....', '...vwww.....', '....o.o.....', '....o.o.....']}
PITCH, FIRST = 8, -2
ODD = 3                                                                  # the turnstone's place
#        each place of the row: rows nearer to us
PLACE = (0, 1, 0, 1, 0, 1, 0, 1)


def bird(T, who, pose, x, foot):
    rows = (S if who == 't' else K)[pose]
    n = max(map(len, rows))
    T.sprite([r.ljust(n, '.') for r in rows], x, foot, TURN if who == 't' else KNOT)


# ---- the story in four tables, pose by pose. HOP: rows above the sand and pose while a wave runs under a bird, from the pose in which it takes off
HOP = ((2, 'up'), (4, 'level'), (4, 'level'), (2, 'land'))
#        the odd one's own flights: pose: (column, rows above the sand, pose). The first one is too long by a place, the second ends in the old gap
FLIGHT = {4: (22, 3, 'up'), 5: (24, 9, 'up'), 6: (27, 12, 'up'), 7: (31, 12, 'level'), 8: (36, 12, 'up'), 9: (40, 7, 'up'), 10: (39, 2, 'land'), 11: (39, 0, 'stand'),
          21: (38, 4, 'up'), 22: (35, 10, 'up'), 23: (32, 13, 'up'), 24: (27, 13, 'level'), 25: (23, 7, 'up'), 26: (22, 2, 'land'), 27: (22, 0, 'stand')}
#        what the odd one does on the ground, and what its two new neighbours do
ODDLY = {0: None, 11: 'stand', 14: 'back', 16: 'stand', 17: None}
LEFT, RIGHT = {0: None, 9: 'stand', 17: None}, {0: None, 9: 'back', 17: None}
#        making room: the columns by which every other place has moved, from the first wave until the second one has set them down
ASIDE = {0: {0: 0, 7: -1, 8: -2, 24: -1, 25: 0}, 1: {0: 0, 7: -1, 8: -2, 24: -1, 25: 0}, 2: {0: 0, 8: -1, 9: -2, 25: -1, 26: 0}, 4: {0: 0, 8: -3, 16: -4, 25: 0},
         5: {0: 0, 7: 3, 8: 7, 9: 12, 17: 11, 24: 5, 25: 0}, 6: {0: 0, 8: 6, 9: 9, 10: 10, 25: 5, 26: 0}, 7: {0: 0, 8: 6, 9: 9, 10: 10, 25: 5, 26: 0}}


def row_of(p):
    """Everybody in front at pose p, far ones first: who, x, foot, pose."""
    out = []
    for i, near in enumerate(PLACE):
        x, up = FIRST + PITCH * i, 0
        pose = 'pick' if (p - i) % 5 in (0, 1) else 'stand'
        if i == ODD:
            q = max((q for q in FLIGHT if q <= p), default=None)
            if q is not None:
                x, up, fly = FLIGHT[q]
                pose = pose if fly == 'stand' else fly
            pose = at_pose(ODDLY, p) or pose
            out.append((near + (p in range(10, 21)), 't', x, FEET + near - up, pose))
            continue
        late = [p - w - 2 - i // 2 for w in WAVES]
        for t in late:
            if 0 <= t < len(HOP):
                up, pose = HOP[t]
        x += at_pose(ASIDE[i], p)
        if not up:
            pose = at_pose({4: LEFT, 5: RIGHT}.get(i, {0: None}), p) or pose
        out.append((near, 'k', x, FEET + near - up, pose))
    return [b[1:] for b in sorted(out, key=lambda b: (b[0], -b[2]))]


def front(T, p, art):
    for who, x, foot, pose in row_of(p):
        bird(T, who, pose, x, foot)


def scene(p, art):
    p = p % BEATS
    T = Tones()
    sky(T, p, art)
    bay(T, p, art)
    crowd(T, p, art)
    beach(T, p, art)
    front(T, p, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'room at the table')


if __name__ == '__main__':
    skies = {'the bay before sunrise': [(y, pk.shade('dl_silverdawn', s)) for y, s in ((0, 0), (22, 1.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
