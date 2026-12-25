"""woodland-ferry: a brown dog rides a tiny cable ferry to and fro, at the front each time, while the cars come and go; one of the Delaware series, held for the week of 28 May 2029, on a 64x64 LED panel.

The picture. Soft noon on the Nanticoke at Woodland: a wall of green trees stands on the far bank and upside down in the water below it, and nearer to us the river has the light of the sky. In the middle lies a very small ferry, a flat teal box with an open deck, a flap at each end and a rail on the far side. It hangs on one cable that comes up out of the water before it and goes down again behind it. On deck stand a small round light blue car and, at the very edge in front, a sitting brown dog with long ears, a pale muzzle and a collar in the ferry's own colour. The ferry hand stands on a raised step at the rail: a woman of thirty-five, brown hair tied back, an orange life vest with one light stripe over a blue shirt, one hand on the rail and one in her pocket. At both sides a piece of bank shows with a bush and a landing.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Frame 0 is the crossing to the right: the car waits, the dog sits at the front with its ears in the wind. Frames 6 to 15: the ferry touches the right bank and the car rolls off behind the dog's back; the dog looks after it and then round at the empty deck. Frames 16 to 26: only now it gets up, turns, and walks the whole deck past the ferry hand to the other end while the ferry goes back, and sits down: at the front again. Frames 27 to 36: the ferry touches the left bank, where the next car waits. The dog gets up at once, walks back over the empty deck and sits down at the right end; it knows how this works. Frames 37 to 46: only then the next car rolls on behind it, and the ferry hand's shoulders drop and she shakes her head. Nobody ever calls it.

How the loop closes. In frame 46 the ferry is already on its way to the right bank with a car on deck and the dog in front, which is frame 0. The next car is of the same kind and colour as the last.

The face. The light text pair stands on the shaded wood, which is even and quite still; everything that moves begins at row 30. The art version stands five rows higher and shows the tree tops and a strip of sky.

How two crossings and two walks fit into ten seconds. The ferry and the view share the way: at each crossing the ferry moves six columns and the banks eight the other way, never more than one column a pose while the ferry moves. The far wood keeps still. A car has 31 columns to roll before the deck is empty and 20 before it is full, so it rolls four or five columns a pose.

Facts, each from a page that was read. Delaware Department of Transportation, the ferry's page: a ferry for six cars, a crossing of 480 feet (146 m), no fee, about 87 vehicles a day, service on weekdays with an hour's break at noon. The encyclopedia's article on the ferry: 65 feet long (19.8 m), in service since 2007, the one before it carried three cars. Delaware Public Archives, the marker's page: a ferry at this place by the 1740s, run by the state since 1935. A site of waymarks: cable and engine came in 1930. The encyclopedia's article on cable ferries: the cable lies slack on the river bed, is lifted where the ferry is, and sinks behind it so that boats can pass. A kennel club's standard for the harrier, a hound of middle size: 19 to 21 inches (48 to 53 cm) at the withers, slightly longer than tall. The ferry's width and the minutes of a crossing were not found.

Sizes. The ferry hand is the measure: 13 rows tall, 1.7 m, so 7.6 px to the metre. The car's roof stands 10 rows over the ground, 1.3 m, at her chin, and the car is 18 px long; a real one of 3.6 m would be 27. At that scale the deck would be 151 px long and is 36, the river 1100 px wide and is 52: car, ferry and river are drawn in, the river most of all. The dog is drawn up: 6 rows at the withers and 10 rows sitting, about one and a half times as large as life, because the joke hangs on it.

Where it departs from them. The ferry is our own: no name, no number, no copy of the real one's paint; it has room for one car and no wheelhouse. No page was found that tells of a dog that rides this ferry, and none is claimed.

Set here for the series: nothing new, all ramps are carried. The story stands in tables of poses: `WAY` and `HOME` for ferry and banks, `ROLL` for the car, `PAW` for the dog, `SHE` for the ferry hand's head and shoulders.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'woodland-ferry'
FRAMES, SPEED = 48, 200
META = {"title": "Just for the Ride", "category": "creative",
        "description": "Soft noon on the still green Nanticoke at Woodland, Delaware. A tiny ferry on a cable carries one small car and one brown dog, who sits right at the front with its ears in the wind. At the far bank the car drives off. The dog looks after it, walks to the other end of the deck and sits down at the front again, and when the next car comes it has moved over already. "
                       "#delaware #ferry #dog #river #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'dl_bridgeboards': pk.make_ramp(['#221E20', '#484040', '#746A60', '#A0968A', '#CCC4B4', '#F4F0E2']),
    'dl_farmearly': pk.make_ramp(['#28508E', '#4C7CB4', '#8CB2CC', '#D4DCC0', '#FCECB0', '#FFFCEA']),
    'dl_rosehedge': pk.make_ramp(['#0C222E', '#18403C', '#306449', '#67925C', '#ACC484', '#EAF0C8']),
    'dl_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'dl_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'dl_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'dl_canalgreen': pk.make_ramp(['#0C2028', '#1A4038', '#386A4C', '#72986A', '#B8CA92', '#F6F4CE']),
    'dl_seedling': pk.make_ramp(['#12302E', '#24563E', '#488246', '#84AE58', '#C4D484', '#F2F6C8']),
    'dl_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'dl_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'dl_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'dl_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'dl_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'dl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'dl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'dl_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'dl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('dl_farmearly',)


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def at_pose(table, p):
    """What a table of {first pose: state} says at pose p."""
    return table[max(q for q in table if q <= p)]


def ramped(stops, y):
    ys, ss = zip(*stops)
    return np.interp(y, ys, ss)


# ---- the plan. One drawing for both versions; the art version stands UP rows higher and shows the tree tops and the sky
UP = {True: 5, False: 0}
FEET = 49                                                                     # the row of the dog's paws; the car's tyres stand one row farther off
SHORE = 10                                                                    # rows from the dog's paws up to the far bank's waterline
LONG = 36                                                                     # columns of deck
START = 3                                                                     # the story's pose that frame 0 shows: under way, everybody in place
OUT, BACK = 1, 14                                                             # the poses in which the ferry leaves the left and the right bank
#        the way over, pose by pose: columns the ferry has gone and columns the banks have come toward it. They share it, so that neither goes more than one
#        column a pose while the ferry moves
WAY = ((0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (6, 8))
HOME = ((6, 8), (5, 7), (4, 6), (4, 5), (3, 4), (2, 3), (1, 2), (1, 1), (0, 0))


def places(s):
    """The deck's first column, the last column of the left bank and the first of the right."""
    gone, come = WAY[min(s - OUT + 1, 7)] if s < BACK else HOME[min(s - BACK + 1, 8)]
    return 11 + gone, 8 - come, 63 - come


# ---- woods, sky and water
WOOD = ((0, .8), (12, 1.6), (25, 2.7), (31, 2.6), (39, 2.2))
#        crowns of the far wood: middle, top row over the far bank's waterline, half width, height; the ones behind first
CROWNS = ((4, 29, 9, 14), (22, 31, 11, 15), (39, 33, 10, 16), (57, 30, 10, 14), (13, 24, 9, 13), (31, 23, 10, 12), (48, 25, 9, 13), (63, 22, 8, 12),
          (0, 17, 8, 12), (22, 16, 9, 11), (41, 17, 8, 12), (56, 15, 9, 10))
SHRUBS = ((3, 9, 6, 9), (14, 7, 6, 7), (25, 8, 7, 8), (37, 6, 6, 6), (47, 8, 6, 8), (59, 9, 7, 9))


def crown(T, cx, top, rx, h, base, lit):
    """A tree top, round above and lost in the shade below, its light lying in short level pieces on the side of the sun."""
    rough = 1.6 * vn(XX / 2.0, YY / 1.6, 1.0, cx) - .8
    r = np.hypot((XX - cx + rough) / rx, (YY - top - h * .55 + rough * .5) / (h * .55))
    on = (r <= 1) | ((np.abs(XX - cx + rough) <= rx) & (YY > top + h * .55) & (YY < top + h))
    T.put(on, 'dl_rosehedge', base)
    leaf = vn(XX / 2.8, YY / 1.3, 1.0, cx + 60)
    d = (YY - top) / h
    T.lift(on & (d < .5) & (leaf > .35 + d), lit)
    T.lift(on & (d > .55) & (leaf < .5), -.6)


def woods(T, art, g):
    shore = g - SHORE
    T.put(YY >= 0, 'dl_rosehedge', whole(ramped(WOOD, YY), 4))
    if art:
        T.put(YY < shore - 20, 'dl_farmearly', whole(ramped(((0, 3.4), (12, 5.2)), YY), 4))
        for cx, up, rx, h in CROWNS:
            crown(T, cx, shore - up, rx, h, 3.6 - (31 - up) * .05, 1.4)
    for cx, up, rx, h in SHRUBS:
        crown(T, cx, shore - up, rx, h, 2.6, .9)
    T.put((YY >= shore - 1 - (vn(XX / 3, 0 * XX, 1.0, 21) > .5)) & (YY < shore), 'dl_canalgreen', 5.2)
    T.put(YY == shore, 'dl_rosehedge', .8)


def river(T, p, g):
    """The wood upside down near the far bank, broken by level lines, then the sky's light over the whole width; it runs out toward us into green again."""
    d = YY - (g - SHORE)
    T.put(d >= 1, 'dl_canalgreen', whole(ramped(((1, 2.4), (8, 2.9), (11, 3.4)), d), 2))
    dash = vn(XX / 7 + YY * 3.1, YY, 1.0, 31)
    sky = (d >= 13) | ((d >= 9) & (dash > .92 - .11 * (d - 8)))
    T.put(sky, 'dl_seaglaze', whole(ramped(((9, 4.8), (13, 7.0), (18, 7.4), (24, 6.8)), d), 2))
    T.put((d >= 19) & (dash > .97 - .035 * (d - 18)), 'dl_canalgreen', 5)
    for i, (x, y, n) in enumerate(((6, 5, 5), (50, 4, 6), (22, 18, 6), (57, 17, 5), (3, 21, 7), (41, 22, 6))):
        T.lift((YY == g - SHORE + y) & (np.abs(XX - x - (1 if (p // 4 + i) % 4 < 2 else 0)) <= n / 2), .9)


#        the two landings, drawn for the right bank from its water's edge inward and turned round for the left one
def landing(T, edge, side, g):
    u = (XX - edge) * side                                                      # columns inland from the water's edge
    on = u >= 0
    for cx, up, rx, h in ((5, 10, 3.4, 9), (10, 13, 4.4, 12)):
        rough = 1.6 * vn(u / 1.9, 0 * u, 1.0, 41 + side) - .8
        r = np.hypot((u - cx + rough) / rx, (YY - g + up - h / 2 + rough) / (h / 2))
        T.put(on & (r <= 1), 'dl_seedling', 3.4)
        T.put(on & (r <= 1) & (np.hypot((u - cx + 1), (YY - g + up - h / 2 + 2.4)) < h * .34 + rough), 'dl_seedling', 5)
    T.put(on & (YY >= g - 4 + (u < 2)) & (YY < g - 1), 'dl_seedling', 4.6)
    T.put(on & (YY == g - 4 + (u < 2)), 'dl_seedling', 6.2)
    T.put(on & (YY >= g - 1) & (YY <= g), 'dl_bridgeboards', 6.4)
    T.put(on & (YY == g + 1), 'dl_bridgeboards', 3.6)
    T.put((u >= 1) & (YY >= g + 2) & (YY <= g + 3), 'dl_seedling', 4.4)
    T.put((u >= 1) & (YY == g + 2), 'dl_seedling', 5.8)
    T.put((u >= 1) & (YY == g + 4), 'dl_rosehedge', .8)
    for y, inland in ((5, 0), (6, 2), (7, 1), (8, 4), (9, 3), (10, 7)):
        T.put((u >= inland) & (YY == g + y), 'dl_canalgreen', 2.6 + .25 * (y - 5))


# ---- the ferry
HULL, PLATE = 'dl_cloth_teal', 'dl_greystone'
FLAP = {'up': ((0, 0), (1, 0), (1, -1), (2, -1), (2, -2)), 'half': ((0, 0), (1, 0), (2, 0), (2, -1)), 'down': ((0, 0), (1, 0), (2, 0), (3, 0))}
STEP = 7                                                                      # rows from the dog's paws up to the ferry hand's soles
POST = 18                                                                     # her place on the deck, the column of her ponytail


def ferry(T, x, g, left, right):
    """A flat box with an open deck, a flap at each end and a rail on the far side."""
    end = x + LONG - 1
    for i, j, up in ((1, 9, 6), (9, 28, 11), (28, 34, 6)):
        T.put(box(x + i, g - up, x + j, g - up), HULL, 3.8)
    for i, up in ((1, 6), (9, 11), (18, 11), (28, 11), (34, 6)):
        T.put(box(x + i, g - up, x + i, g - 3), HULL, 3.2)
    T.put(box(x, g - 2, end, g), PLATE, 5)
    T.put(box(x, g + 1, end, g + 1), PLATE, 8)
    T.put(box(x, g + 2, end, g + 4), HULL, 3.4)
    T.put(box(x, g + 4, end, g + 4), HULL, 1.6)
    for i in (7, 14, 21, 28):
        T.put(box(x + i, g + 2, x + i, g + 3), HULL, 2)
    for how, at, d in ((left, x - 1, -1), (right, end + 1, 1)):
        for i, j in FLAP[how]:
            T.dot(at + i * d, g + j, PLATE, 6.4)
            if how == 'down':
                T.dot(at + i * d, g + 1, PLATE, 3.6)


def gangway(T, x, g):
    """The raised step along the far rail on which the ferry hand stands, clear of the cars, and the winch's low housing beside it."""
    T.put(box(x + 10, g - 6, x + 27, g - 3), HULL, 3.4)
    T.put(box(x + 10, g - 6, x + 27, g - 6), HULL, 5.6)
    T.put(box(x + 12, g - 8, x + 16, g - 7), HULL, 3.4)


def cable(T, x, left, right, g, p):
    """One cable: out of the water, along the ferry and down into the water again; close to a bank it ends there."""
    for at, d, room in ((x - 1, -1, x - 1 - left), (x + LONG, 1, right - x - LONG)):
        for i in range(min(7, room)):
            T.dot(at + i * d, g + 2 + i // 3, 'dl_steel', 1.6)
        if room >= 9:
            T.put(box(min(at + 5 * d, at + 8 * d), g + 5, max(at + 5 * d, at + 8 * d), g + 5), 'dl_seaglaze', 9)
            if p % 4 < 2:
                T.dot(at + 3 * d, g + 4 + p % 2, 'dl_seaglaze', 9)


def mirror(T, x, g, dog, car):
    """The ferry upside down in short level pieces, in the water's own green."""
    for y, a, b, s in ((5, 0, 36, 2.4), (6, 0, 13, 3), (6, 16, 36, 3), (7, 2, 22, 3.4), (7, 25, 36, 3.4), (8, 0, 7, 3.8), (8, 11, 30, 3.8), (10, 4, 17, 4.4), (10, 21, 32, 4.4), (12, 13, 24, 4.8)):
        T.put(box(x + a, g + y, x + b - 1, g + y), 'dl_canalgreen', s)
    for at, n, name, s in ((car, 18, 'dl_shirtblue', 6), (dog, 10, 'dl_dog', 7.2)):
        for y, a, b in ((9, 1, n - 1), (11, 3, n - 3)):
            on = box(at + a, g + y, at + b, g + y) & (XX >= x) & (XX < x + LONG)
            T.put(on, name, s)


# ---- the car, looking right: small, round and nobody's model
CAR = ['....bbbbbbbb......',
       '...bwwwbhhhwb.....',
       '..bwwwwbhsyswb....',
       '.bwwwwwbhsssswb...',
       '.PPPPPPPPPPPPPPP..',
       'PPPPPPPPPPPPPPPPPl',
       'bbbkkbbbbbbbbkkbbb',
       'bbkggkbbbbbbkggkbb',
       '.dkggkddddddkggkd.',
       '...kk........kk...']
CARINK = {'b': ('dl_shirtblue', 4.4), 'P': ('dl_shirtblue', 6), 'w': ('dl_denim', 1.6), 'h': ('dl_hair', 3), 's': ('dl_skinchestnut', 5.4), 'y': ('dl_hair', 0), 'l': ('dl_cloth_yellow', 8), 'k': ('dl_hair', .8), 'g': ('dl_greystone', 5.6), 'd': ('dl_shirtblue', 2)}
#        its first column: against the picture while it is on land, and against the deck (+100) while it stands there
ROLL = {0: 11, 1: 103, 2: 104, 3: 105, 7: 26, 8: 31, 9: 35, 10: 40, 11: 44, 12: 49, 13: 53, 14: 58, 15: 62, 16: -14, 17: -13, 18: -12, 19: -11, 20: -10, 21: -9, 28: -5, 29: -1, 30: 3, 31: 7}


# ---- the dog, looking right
SITS = ['.....ohh...', '....ohhhh..', '....rrhyhm.', '...rrrhhmmn', '...rrr.mm..', '...rkvv....', '...ohhmm...', '..ohhhhm...', '.ohhkhoh...', 'khhhhkkoo..']
DOG = {'sit': SITS,
       'wind': SITS[:2] + ['...rrhhyhm.', '..rrrrhhmmn', '..r..hhmm..', '....kvv....'] + SITS[6:],
       'wag': SITS[:8] + ['hohhkhoh...', 'khhhhkkoo..'],
       'look': ['....ohh....', '...hhhoh...', '.mhyhrr....', 'nmmhhrrr...', '..mm.rrr...', '...hvvrk...'] + SITS[6:],
       'up': ['.......ohh..', '......ohhhh.', '......rrhyhm', '.....rrrhhmn', '...ohrrrvm..', '..ohhhhhmm..', '.ohhhhhhm...', 'khhhhkhoh...', '.hkk..koh...', '.oo...kkoo..'],
       'walk0': ['h.......ohh..', 'h......ohhhh.', '.h.....rrhyhm', '.h....rrrhhmn', '..ooohrrrvm..', '..hhhhhhhmm..', '..hhhhhhhm...', '..hhk..khh...', '.hh.k..k.hh..', '.oo.kk.kk.oo.'],
       'walk1': ['........ohh..', 'hh.....ohhhh.', '.h.....rrhyhm', '.h....rrrhhmn', '..ooohrrrvm..', '..hhhhhhhmm..', '..hhhhhhhm...', '..hhk...hk...', '...hh...hh...', '...oo...oo...'],
       'walk2': ['........ohh..', '.......ohhhh.', 'h......rrhyhm', '.h....rrrhhmn', '..ooohrrrvm..', '..hhhhhhhmm..', '..hhhhhhhm...', '..khh..hhk...', '.kk.h..h.kk..', '.kk.oo.oo.kk.'],
       'turn': ['..ohhho..', '.rhhhhhr.', 'rrhyhyhrr', 'rrhmmmhrr', 'rr.mnm.rr', '..hvvvh..', '..hmmmhh.', '.hhmmmhh.', '.hkh.hhk.', '.oo..oo..']}
DOGINK = {'h': ('dl_dog', 5.2), 'o': ('dl_dog', 6.4), 'k': ('dl_dog', 3.6), 'r': ('dl_dog', 2), 'm': ('dl_dog', 8.4), 'n': ('dl_hair', 0), 'y': ('dl_hair', 0), 'v': ('dl_cloth_teal', 6)}
DOG |= {how + 'low': ['..' + r[2:] for r in DOG[how][:4]] + ['.h' + DOG[how][4][2:], 'h.' + DOG[how][5][2:]] + DOG[how][6:] for how in ('walk0', 'walk1', 'walk2')}
#        drawing, first column on the deck, whether it looks left. It gets up when the deck is empty, both times
PAW = {0: ('sit', 25, False), 1: ('wind', 25, False), 3: ('sit', 25, False), 4: ('wind', 25, False), 6: ('sit', 25, False), 9: ('wag', 25, False), 10: ('sit', 25, False), 13: ('look', 25, False), 14: ('up', 24, False), 15: ('turn', 22, False),
       20: ('sit', 0, True), 22: ('up', 0, True), 23: ('turn', 4, False), 28: ('sit', 25, False), 30: ('wag', 25, False), 31: ('sit', 25, False)}
for i in range(4):
    PAW[16 + i] = (('walk0', 'walk1', 'walk2', 'walk1')[i], (17, 12, 7, 2)[i], True)
    PAW[24 + i] = (('walk0', 'walk1', 'walk2', 'walk1')[i], (8, 13, 17, 21)[i], False)


def carried(how, at, turned):
    """The drawing for the dog on deck column `at`: when its tail would cross the ferry hand it carries it low."""
    tail = at + (11 if turned else 0)
    return how + 'low' if how.startswith('walk') and POST - 2 <= tail <= POST + 10 else how


# ---- the ferry hand, looking right
HEAD = ['..hhhh....', '.hhhhhh...', 'phhhsys...', 'phsssssn..', 'p..ssss...']
BODY = ['..vvvcv...', '..vvvvv...', '..wwwww...', '..vvvvv...', '..ttttt...', '..ttttt...', '..tt.tt...', '..kk.kk...']
HAND = {'h': ('dl_hair', 3), 'p': ('dl_hair', 3.8), 's': ('dl_skinwheat', 5.6), 'n': ('dl_skinwheat', 6), 'y': ('dl_hair', 0), 'v': ('dl_tangerine', 6), 'w': ('dl_tangerine', 8), 'c': ('dl_shirtblue', 4.2), 't': ('dl_denim', 3), 'k': ('dl_hair', 1)}
BONE = 2.2
#        shoulder and hand in the sprite: the near hand in the pocket, the other on the rail; looking left all is turned round
ARMS = (((2, 5), (2, 9), 1), ((6, 6), (9, 7), 1))
#        whether she looks left, the head's column against the body, and the rows her shoulders drop: she shakes it at the dog and sighs
SHE = {0: (False, 1, 1), 1: (False, -1, 1), 2: (False, 0, 0), 16: (True, 0, 0), 25: (False, 0, 0), 29: (False, 0, 1), 30: (False, 1, 1), 31: (False, -1, 1)}


def elbow(a, c, side):
    """The elbow between shoulder a and hand c for two bones of BONE pixels; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * BONE:
        raise ValueError(f'the hand at {c} is out of reach from {a}: {d:.1f} px for two bones of {BONE}')
    h = float(np.sqrt(BONE ** 2 - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def ferryhand(T, x, foot, s):
    left, dx, drop = at_pose(SHE, s)
    T.sprite(BODY[:1] + BODY[1 + drop:], x, foot, HAND, flip=left)
    T.sprite(HEAD, x + dx, foot - 8 + drop, HAND, flip=left)
    m, near = (-1, x + 9) if left else (1, x)
    for a, c, side in ARMS:
        a, c = (near + a[0] * m, foot - 12 + max(a[1], 5 + drop)), (near + c[0] * m, foot - 12 + c[1])
        b = elbow(a, c, side * m)
        for u, v in ((a, b), (b, c)):
            for t in (0, .5, 1):
                T.dot(u[0] + (v[0] - u[0]) * t, u[1] + (v[1] - u[1]) * t, 'dl_shirtblue', 4.2)
        T.dot(c[0], c[1], 'dl_skinwheat', 5.8)


def scene(p, art):
    s = (p + START) % BEATS
    g = FEET - UP[art]
    x, left, right = places(s)
    T = Tones()
    woods(T, art, g)
    river(T, p, g)
    landing(T, left, -1, g)
    landing(T, right, 1, g)
    rolled, (how, trot, turned) = at_pose(ROLL, s), at_pose(PAW, s)
    rolled = rolled - 100 + x if rolled > 99 else rolled
    mirror(T, x, g, x + trot, rolled)
    cable(T, x, left, right, g, p)
    ferry(T, x, g, {20: 'half', 1: 'half'}.get(s, 'down' if s >= 21 or s == 0 else 'up'), {6: 'half', 14: 'half'}.get(s, 'down' if 7 <= s <= 13 else 'up'))
    gangway(T, x, g)
    ferryhand(T, x + POST, g - STEP, s)
    T.sprite(CAR, rolled, g - 1, CARINK)
    T.sprite(DOG[carried(how, trot, turned)], x + trot, g, DOGINK, flip=turned)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'just for the ride')


if __name__ == '__main__':
    skies = {'the wood': [(y, pk.shade('dl_rosehedge', s)) for y, s in ((0, .8), (12, 1.6), (25, 2.7))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
