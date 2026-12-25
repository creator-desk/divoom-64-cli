"""runaway-umbrella: a red and white beach umbrella cartwheels along the sand with four people after it, plants itself, and shades somebody who is asleep; one of the Delaware series, for 1 June 2028, on a 64x64 LED panel.

The picture. A windy noon at Bethany Beach. The sky is a hard deep blue, the sea darker with short whitecaps, one strip of white surf runs from edge to edge, and in front lies bright sand. A big umbrella in eight red and white sectors bowls along at the right, with its wooden pole and its yellow knob. Behind it four people run, one behind another: a boy with fair hair in a violet T-shirt, a tall woman with black curls in an orange beach dress down to her knees, a stout bald man in a white T-shirt and green shorts, and a grandmother with a white bun, a teal cardigan and plum shorts. In front of them a young man lies on his back on a yellow towel, in a navy T-shirt and coral shorts, one knee up, his arms behind his head, asleep.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The umbrella turns over and over: the dome from behind, a wheel of sectors, on its head with the pole in the air, the inside with the pole toward us, and upright again. The picture travels along with it, and the sleeper comes into view in the full sun. The wind drops; the umbrella hangs upright, comes down slowly on its point, stands, and its shade slides over his face and chest. He notices nothing, but the raised knee sinks slowly until both legs lie flat. The man and the woman stand bent with their hands on their knees. The grandmother, who came last, stands straight with a hand on her hip and is not even out of breath. The boy steps nearer and puts out a hand. Then sand begins to blow over the beach, the umbrella leans, jumps out of its hole and is away before he has it. All four run again, past the sleeper, who lies in the sun again and sleeps on, his legs flat.

How the loop closes. The gust that takes the umbrella is the beginning of the chase that brings it there. One round of the beach is one loop, 102 columns long, so the next sleeper is the same one; between his leaving at the left and his coming at the right lie some empty sand and somebody's pail. Frame 0 is the middle of the chase, just before the umbrella slows down.

The umbrella. Eight drawings by hand after a turned model, so that every sector keeps its neighbours from one still to the next, and four more for coming down, standing and leaning. The pole's point is never level with anybody and never aimed at them: it turns by the ground, away from us, up, ahead and toward us; it goes into the sand slowly, from above, six columns from the sleeper's elbow. White on the shaded side of the dome is lavender, which gives it its round shape and keeps the turning calm.

The face. The light text pair stands on the deep sky; the horizon is at row 34, everything that happens lies below row 34, and nothing at columns 10 to 54 above row 28 ever changes. The art version lies five to eight rows higher and shows torn cloud, which goes with the wind.

Facts, each from a page that was read. City of Rehoboth Beach, the next town but one to the north: a beach umbrella may be 8 feet across, 2.4 m, on a pole of 7 feet 6 inches, 2.3 m, and must be anchored against uncontrolled movement. Town of Bethany Beach: ordinary upright umbrellas are allowed, tents and canopies are not; no dogs on the beach from the middle of May, no ball games in the lifeguards' hours, and so there are none here. United States Consumer Product Safety Commission: umbrellas carried off by the wind have hurt and even killed people; a set of umbrella and anchor that meets the standard withstands 30 miles an hour or a pull of 75 pounds, and most umbrellas alone do not. National Weather Service, Beaufort scale: at force 5, 19 to 24 miles an hour, there are many white horses, at force 6 umbrellas are used with difficulty; the picture shows something between the two. National Centers for Environmental Information: the sea at Lewes and at Ocean City Inlet, north and south of the place, has about 60 degrees Fahrenheit, 16 Celsius, on average in May, which is why nobody is in the water.

Sizes. About 7.5 px to the metre for everything that stands or lies: the umbrella is 17 columns across for 2.4 m, its pole with the dome 16 rows for 2.3 m, the point in the sand; the woman and the man 14 rows, the grandmother 14 with her bun, the boy 11; the sleeper 20 columns from toe to hair and 23 with his elbow, about half as long again as life, or his face would have no eye. The heads are larger than life.

Where it departs from them. A real umbrella in such a wind is no joke: here it has no anchor, and it ought to have one. A loose umbrella rolls and hops on rim and point much less evenly and does not plant itself. The beach is wider than this and has a dune behind it, which lies at our backs. Cardigan and hair fly backward from the running, though the wind comes from behind.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'runaway-umbrella'
FRAMES, SPEED = 48, 200
META = {"title": "The Umbrella Leaves", "category": "creative",
        "description": "The first windy weekend at Bethany Beach, Delaware. A red and white umbrella has pulled itself out of the sand and cartwheels along the water's edge, over its rim, over its knob, over its pole. After it run a boy, a tall woman, a stout man and a grandmother, one behind another. It slows down, tips up, plants itself neatly and shades a young man who has been asleep in the sun all along. Everybody gets their breath back, but for the grandmother, who never lost hers. The boy puts out a hand. The next gust is quicker. "
                       "#delaware #beach #umbrella #wind #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'dl_windynoon': pk.make_ramp(['#0E3E7A', '#1E6CB4', '#56A4DC', '#A2D2EC', '#DCF0F0', '#FFFFF4']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'dl_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'dl_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'dl_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'dl_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'dl_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'dl_kitepaper': pk.make_ramp(['#6A5048', '#A48264', '#D6B888', '#F2DEB2', '#FDF2D8', '#FFFEF6']),
    'dl_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'dl_driftsand': pk.make_ramp(['#443E68', '#7A6A86', '#B49A94', '#DEC2A0', '#F8E2B8', '#FFF8E2']),
    'dl_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'dl_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'dl_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'dl_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'dl_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'dl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'dl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'dl_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'dl_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'dl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'dl_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'dl_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'dl_rinkblue': pk.make_ramp(['#10265C', '#1C4890', '#2E70C0', '#649EDA', '#A8CCEC', '#E8F4FA']),
    'dl_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('dl_windynoon',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan. Rows of the horizon and of the runners' feet; the art version lies higher and has more sand in front
HORIZON = {False: 34, True: 26}
GROUND = {False: 54, True: 49}

# ---- the way. The picture travels with the umbrella: columns the beach moves to the left from each pose to the next. From pose 10 to 21 it stands
STEPS = (6, 6, 6, 6, 6, 6, 5, 4, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 3, 4, 4, 4, 5, 6, 6, 6, 6, 6)
ROUND = sum(STEPS)                                                       # one round of the beach is one loop


def way(p):
    """How far the beach has moved at pose p, 0 while the umbrella stands."""
    return (sum(STEPS[:p]) - sum(STEPS[:10])) % ROUND


SKY = {False: ((0, 0), (12, .2), (25, .2), (30, 1.6), (33, 3.6)), True: ((0, .3), (10, 1.2), (19, 2.8), (25, 4.8))}


def sky(T, p, art):
    h = HORIZON[art]
    T.put(YY < h, 'dl_windynoon', whole(np.interp(YY, *zip(*SKY[art])), 4))
    if art:
        # torn cloud, drawn out by the wind and faster than the umbrella: once round in a loop
        for x0, y, n in CLOUD:
            on = (YY == y) & ((XX - x0 - 2 * p) % N < n)
            T.lift(on, 1.75)
            T.lift((YY == y + 1) & ((XX - x0 - 3 - 2 * p) % N < n * .6), .75)


CLOUD = ((4, 5, 15), (9, 4, 7), (1, 6, 7), (37, 11, 12), (41, 10, 5), (18, 16, 10), (52, 18, 11))


def sea(T, p, art):
    h, g = HORIZON[art], GROUND[art]
    w = way(p)
    d = (YY - h) / (g - 5 - h)
    T.put((YY >= h) & (YY < g - 3), 'dl_windynoon', whole(np.interp(d, (0, .15, .6, 1), (1.5, 1.9, 2.4, 3.0)), 4))
    # whitecaps far out, slower than the sand: they come round once while the sand does
    for i in range(8):
        y, x, n = h + 2 + (i * 5) % 9, int(_hash(i, 1, 3) * 64 + i * 7), 2 + i % 4
        T.put((YY == y) & ((XX + w * 64 // ROUND - x) % N < n), 'dl_windynoon', 3.75)
    # the surf: a torn soft edge, one long white roll, and the thin sheet that runs up the sand
    a = (XX + w) % ROUND
    T.put((YY == g - 4) & (_wave(a, 6, 1) > .4), 'dl_windynoon', 4.5)
    T.put((YY == g - 3) | (YY == g - 2), 'dl_windynoon', 8.0)
    T.put((YY == g - 3) & (_wave(a, 7, 2) > .6), 'dl_windynoon', 6.75)


def _wave(a, scale, seed):
    """Smooth noise along the beach that closes after one round."""
    n = max(1, round(ROUND / scale))
    t = np.asarray(a, float) * n / ROUND
    i = np.floor(t)
    f = t - i
    f = f * f * (3 - 2 * f)
    return _hash(i % n, 0, seed) * (1 - f) + _hash((i + 1) % n, 0, seed) * f


def sand(T, p, art):
    g = GROUND[art]
    a = (XX + way(p)) % ROUND
    T.put(YY >= g - 1, 'dl_kitepaper', 5.0)
    T.put((YY == g - 1) & (_wave(a, 13, 4) > .45), 'dl_windynoon', 6.75)
    T.put((YY == g) & (_wave(a, 13, 4) > .45), 'dl_kitepaper', 4.0)
    T.put((YY == g - 1) & (_wave(a, 13, 4) <= .45), 'dl_kitepaper', 4.0)
    # ripples the wind has made, half a step darker, and a paler back beside each
    for i in range(17):
        y, x, n = g + 3 + (i * 7) % (N - g - 3), _hash(i, 2, 9) * ROUND, 3 + int(_hash(i, 3, 9) * 5)
        T.put((YY == y) & ((a - x) % ROUND < n), 'dl_kitepaper', 4.5)
        T.put((YY == y - 1) & ((a - x - 1) % ROUND < n - 1), 'dl_kitepaper', 5.5)


# ---- the umbrella: 2.4 m across, 18 px. R red, W white, r w the same in shade seen from inside, P wood, T the point, O the knob, i the hub inside
UMB = {'R': ('dl_paint_red', 5.4), 'W': ('dl_cloth_white', 7.6), 'V': ('dl_cloth_white', 3.8), 'Q': ('dl_paint_red', 4.4), 'r': ('dl_paint_red', 4.2), 'w': ('dl_cloth_white', 2.8), 'P': ('dl_dog', 5.0), 'T': ('dl_dog', 7.4),
       'O': ('dl_cloth_yellow', 6.0), 'i': ('dl_paint_red', 3.0), 'k': ('dl_dog', 3.4)}
TURN = [
    ['.........O......', '.........O......', '...WWWRRRWW.....', '.VVWWRRRRWWRR...', 'VVVVRRRRRWWWRR..', 'VVVRRRRRRWWWWRR.', '...RRRRRVVWWWRR.', '.....RRRVVVVWWRR', '.......P..VVVVRR', '.......P........',
     '.......P........', '......P.........', '......P.........', '......P.........', '......P.........', '.....P..........', '.....P..........', '.....T..........'],
    ['....RRRWWW......', '..RRRRRRWWWR....', '.RVWWWRRROORR...', 'VVVVWWWWWOORRR..', 'VVVVVWWRRWRWWWW.', 'VVVVRRRRRWRRWWW.', 'VVVRRRRRWWWRRWWW', 'VRRRRRRRWWWRRRWW', '.RRRRRRVVWWRRRRW', '.RRRRRRVVVWRRRRW',
     '..RRRRVVVVVRRRRR', '...RRVVVVVVRRRR.', '.....PVVVVVRRR..', '....P..VVVV.....', '....T...........'],
    ['....RRRRWWWW....', '..RRRRRRWWWWW...', '..VRRRRRWWWWWR..', '.VVWRRRRWWWWRRR.', 'VVVVWRRRRWWRRRRR', 'VVVVVWWRRWRRRRRR', 'VVVVVVWWOORRRRRR', 'VVVVVRRROOWWWRRR', 'RRRRRRRRWRWWWWWW', 'RRRRRRRVVRRWWWWW',
     'RRRRRRVVVRRRWWWW', 'RRRRRVVVVRRRWWWW', '.RRRVVVVVRRRRWW.', '..RVVVVVRRRRRR..', '...VVVVVRRRRRR..', '....VVVVRRRR....'],
    ['............T...', '...........P....', '.....RRRRRR.....', '..WWWRRRRRR.....', '.VVWWRRRRRWWWW..', 'VVVVWRRRRRWWWWW.', 'RVVVVRRRRRWWWWW.', 'RVVVVRRRRWWWWWW.', 'RRVVVRRRRWWWWWRR', 'RRRVVVRRWWWWWRRR',
     'RRRRVVRRVWWWRRRR', '.RRRRVVVVRRRRRRR', '..VVRVOORRRRRRR.', '...VVVOORVVVWW..', '....VVRRRVVVV...', '......RRRR......'],
    ['...........T....', '...........P....', '...........P....', '..........P.....', '..........P.....', '..........P.....', '.........P......', '.........P......', 'R........P......', 'RRWWWW..P.......',
     'RRWWWWWWRR......', '.RRVWWWRRRRRR...', '..RVVVWRRRRRRWW.', '..RRVVVRRRRRWWWW', '....VVVRRRRWWWW.', '.....VRRRVVWW...', '.....O..........', '.....O..........'],
    ['............T...', '...rr.ww...P....', '..rrrwwwww.P....', '.rrrrwwwwwP.....', 'wrrrwwwwwwPrr...', 'wwrrrwwwwPrrrr..', 'wwrrrwwwwPrrrrr.', 'wwwrrwwwPrrrrrr.', '.wwrrwwwPrrrrrw.', '.RwwrrwPrrrrwwww',
     '..RwriiPrrwwwwww', '...riiPiwwwwwwww', '....Rwiiwwwwwww.', '.....WWrrrrrrr..', '.......WWrrrr...'],
    ['....wwwwrrrr....', '...wwwwwrrrrr...', '..wwwwwwrrrrrr..', '.rrwwwwwrrrrwww.', 'rrrrwwwwrrrwwwww', 'rrrrrwwwrrwwwwww', 'rrrrrrwwrwwTTwww', 'rrrrrrriPPPPTwww', 'wwwwwiiPPPwwwwww', 'wwwwwwiirrrrrrrr',
     'wwwwwrrwwrrrrrrr', 'wwwwrrrwwwrrrrrr', '.wwrrrrwwwwrrrr.', '..rrrrrwwwwwrr..', '...rrrrwwwwww...', '....rrrwwwww....'],
    ['.....wwwrrrww.....', '...wwwwrrrwwwww...', '..rrrrwwPPwwrrrr..', '.rrrrwwwPPwwwrrrr.', '.rrrwwwwPPwwwwrrr.', 'rrwwwwwrPPrwwwwwrr', 'rrwwwwwrPPrwwwwwrr', '.wwwwwrrPPrrwwwww.', '.wwwwwrrPPrrwwwww.',
     '..wwwwrrPPrrwwww..', '...wwwrrPPrrwww...', '......rrPPrr......', '........PP........', '........TT........']]
#       standing in the sand, seen from the side: five broad sectors, a small knob, the scalloped edge
STAND = ['........O........', '......WWRRR......', '...VVWWWRRRWWR...', '..QVVWWWRRRWWWRR.', '.QQVVWWWRRRWWWRR.', 'QQQVVWWRRRRRWWWRR', 'QQ.VVV.RRRR.WWW.R', '........P........', '........P........', '........P........', '........P........', '........P........', '........P........', '........P........',
         '........P........', '........k........']
LEAN = ['..........O......', '.......WRRRW.....', '....VWWWRRRWWR...', '..QVVWWWRRRWWWRR.', '.QQVVWWRRRRWWWRR.', 'QQQVVWWRRRRRWWWRR', 'QQ.VVV.RRRR.WWWRR', '........P.....WRR', '........P........', '........P........', '.......P.........', '.......P.........', '.......P.........', '......P..........',
        '......P..........', '......k..........']
DOWN = ['.......O.........', '......WRRRW......', '..QVVWWWRRRWWR...', '.QQVVWWWRRRWWWR..', '.QVVVWWWRRRWWWRR.', 'QQVVVWWRRRRRWWWR.', 'QQ.VV..RRRR.WWWRR', 'Q.......P...WW.RR', '........P........', '........P........', '........P........', '.........P.......', '.........P.......', '.........P.......',
        '.........P.......', '..........P......', '..........P......', '..........T......']
#       pose: (drawing, columns from its place, rows above the sand). It comes down on its point slowly: poses 8 to 11
ROLL = {0: 7, 1: 6, 2: 5, 3: 4, 4: 3, 5: 2, 6: 1, 7: 0, 22: 0, 23: 0, 24: 7, 25: 6, 26: 5, 27: 4, 28: 3, 29: 2, 30: 1, 31: 0}
HOP = {22: 5, 23: 6, 24: 4, 25: 1, 26: 0, 27: 0, 28: 0, 29: 0, 30: 1, 31: 2, 0: 3, 1: 1, 2: 0, 3: 0, 4: 0, 5: 0, 6: 1, 7: 3}
PLACE = 54
# the pose of the table that frame 0 shows: wheel, runners and sleeper all in the picture
START = 6


def umbrella(T, p, art):
    g = GROUND[art] + 1
    if p in ROLL:
        rows, up, dx = TURN[ROLL[p]], HOP[p], int(p in (22, 23))
    elif p == 8:
        rows, up, dx = DOWN, 3, 0
    elif p == 9:
        rows, up, dx = DOWN, 1, 0
    elif p in (10,):
        rows, up, dx = STAND, 1, 0
    elif p in (19, 20):
        rows, up, dx = LEAN, 0, p - 19
    elif p == 21:
        rows, up, dx = LEAN, 2, 1
    else:
        rows, up, dx = STAND, 0, 0
    w = max(map(len, rows))
    T.sprite(rows, PLACE - w // 2 + dx, g - up, UMB)


# ---- the people. Heads first, all looking right: h hair, s skin, m mouth, e eye, f the man's fringe
def skin(ramp, a):
    return {'s': (ramp, a), 'l': (ramp, a), 'm': (ramp, a - 1.0), 'e': ('dl_hair', .6), 'L': (ramp, a - 1.0), 'E': (ramp, a - 1.6)}


WHO = {'gran': {**skin('dl_skinwheat', 5.6), 'h': ('dl_hair', 9.6), 'H': ('dl_hair', 8.6), 'c': ('dl_cloth_teal', 4.4), 'C': ('dl_cloth_teal', 3.2), 'b': ('dl_cloth_white', 7.4), 'q': ('dl_cloth_plum', 3.6), 'Q': ('dl_cloth_plum', 2.6), 'A': ('dl_cloth_teal', 5.8)},
       'man': {**skin('dl_skinlight', 5.4), 'f': ('dl_greystone', 5.4), 'w': ('dl_fencewhite', 6.6), 'W': ('dl_fencewhite', 5.2), 'g': ('dl_cloth_green', 4.0), 'G': ('dl_cloth_green', 2.8), 'A': ('dl_fencewhite', 7.6)},
       'tall': {**skin('dl_skinchestnut', 5.0), 'h': ('dl_hair', .8), 'H': ('dl_hair', 2.0), 'o': ('dl_tangerine', 5.0), 'O': ('dl_tangerine', 4.0), 'A': ('dl_tangerine', 6.0)},
       'boy': {**skin('dl_skinlight', 5.4), 'h': ('dl_straw', 6.6), 'H': ('dl_straw', 5.4), 'v': ('dl_violetshade', 5.0), 'V': ('dl_violetshade', 3.8), 'u': ('dl_denim', 3.0), 'U': ('dl_denim', 2.0), 'A': ('dl_violetshade', 6.0)}}
HEAD = {'gran': ['hh.....', 'hhhhh..', '.hhhss.', '.hhses.', '.hssss.', '..sms..'],
        'man': ['..sss..', '.sssss.', '.fsses.', '.fsssss', '.fssms.', '..sss..'],
        'tall': ['.hhhhh.', 'hhhhss.', 'hhhses.', 'hhssss.', '.hsms..'],
        'boy': ['.hhhhh.', '.hhhhs.', '.hhses.', '.hssss.', '..sms..']}
#       bodies: the trunk's rows (run, up, bend) and the legs with skirt or shorts (fly, down, cross, stand, bend)
BODY = {
    'gran': {'run': ['.....ccb....', '....cccbb...', '.ccccccbb...', '.cc.cccc....'], 'run2': ['.....ccb....', '....cccbb...', '...ccccbb...', '.cccccc.....'], 'up': ['....ccb.....', '....cccb....', '....cccb....', '...ccccc....'],
             'fly': ['...qqqqq....', '..QQ..qll...', '.LLL...lll..', '............'], 'down': ['...qqqq.....', '..QQ.qq.....', '.LLL.ll.....', '.....lll....'], 'cross': ['....qqqq....', '....qqQQ....', '....ll.LL...', '....lll.....'], 'stand': ['....qqqq....', '....qq.QQ...', '....l..L....', '....ll.LL...']},
    'man': {'run': ['....wwwww...', '...wwwwwww..', '..wwwwwwww..', '..wwwwwwwww.', '..wwwwwwwww.'], 'up': ['...wwwww....', '..wwwwwww...', '..wwwwwwww..', '..wwwwwwwww.', '..wwwwwwwww.'], 'bend': ['....wwwww...', '..wwwwwww...', '.wwwwwwww...', '.wwwwwwwww..', '..wwwwwww...'],
            'fly': ['..ggggggg...', '.GGg..ggl...', '.LL....lll..', '............'], 'down': ['...gggggg...', '..GGg.gg....', '.LL...ll....', '.L....lll...'], 'cross': ['...gggggg...', '....ggGG....', '....ll.LL...', '....lll.....'], 'stand': ['...gggggg...', '...ggg.GG...', '...ll..LL...', '...lll.LLL..'],
            'sag': ['..gggggg....', '..ggg.GG....', '..ll...LL...', '..lll..LLL..']},
    'tall': {'run': ['.....ooo....', '....oooo....', '....oooo....', '...ooooo....', '..oooooo....'], 'up': ['....ooo.....', '....oooo....', '....oooo....', '....oooo....', '...ooooo....'], 'bend': ['.....ooo....', '....oooo....', '...oooo.....', '..ooooo.....', '..oooooo....'],
             'fly': ['.oooooooo...', '.ooooo.ll...', '.LL.....lll.', '............'], 'down': ['..oooooo....', '.ooooooo....', '.LL...l.....', '.L....ll....'], 'cross': ['..oooooo....', '.ooo.lLL....', '....l.LL....', '....ll......'], 'stand': ['...oooooo...', '....l..L....', '....l..L....', '....ll.LL...'],
             'sag': ['..ooooooo...', '..ooooooo...', '...l..LL....', '...l..L.....', '...ll.LL....']},
    'boy': {'run': ['.....vvv....', '....vvvv....', '....vvv.....'], 'up': ['....vvv.....', '....vvvv....', '....vvvv....'],
            'fly': ['...uuuuu....', '.LU...ulll..', '............'], 'down': ['...uuuu.....', '.LL..ul.....', '.L...ll.....'], 'cross': ['....uuuu....', '....ll.LL...', '....ll......'], 'stand': ['....uuuu....', '....l..L....', '....ll.LL...']}}
#       head: columns and rows from the canvas's corner of the trunk; near and far shoulder; each bone of the arm
FIT = {'gran': (2.5, {'run': (4, 0), 'run2': (4, 0), 'up': (2, 0)}, {'run': (6, 1), 'run2': (6, 1), 'up': (4.6, 1)}),
       'man': (2.5, {'run': (4, 1), 'up': (3, 1), 'bend': (5, 3)}, {'run': (6, 2), 'up': (5, 2), 'bend': (6, 2)}),
       'tall': (2.7, {'run': (4, 0), 'up': (3, 0), 'bend': (5, 2)}, {'run': (6, 1), 'up': (5, 1), 'bend': (6, 1)}),
       'boy': (2.3, {'run': (4, 0), 'up': (3, 0)}, {'run': (6, 1), 'up': (5, 1)})}


def joint(a, c, bone, side):
    """The elbow between shoulder a and hand c with two bones of one length; side +1: below or behind the line."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + .01:
        raise ValueError(f'a hand out of reach: {d:.2f} of {2 * bone:.2f}')
    h = np.sqrt(max(0, bone * bone - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / max(d, .01) * h, (a[1] + c[1]) / 2 + dx / max(d, .01) * h


def arm(T, a, c, bone, legend, sleeve, far=False, side=1):
    """Two bones and a hand: `sleeve` is the share of the arm in cloth."""
    e = joint(a, c, bone, side)
    n = 16
    pts = [(a[0] + (e[0] - a[0]) * i / n, a[1] + (e[1] - a[1]) * i / n) for i in range(n)] + [(e[0] + (c[0] - e[0]) * i / n, e[1] + (c[1] - e[1]) * i / n) for i in range(n + 1)]
    for i, (x, y) in enumerate(pts):
        name, step = legend['A'] if i < 2 * n * sleeve else legend['s']
        T.dot(x, y, name, step - (1.4 if far else 0))
    if c[0] > a[0] + 2 and bone > 2.4:                                   # a grown-up's hand held out is two rows high, the thumb on top
        T.dot(c[0], c[1] - 1, legend['s'][0], legend['s'][1] - (1.4 if far else 0))


SLEEVE = {'gran': .86, 'man': .42, 'tall': .2, 'boy': .45}


def person(T, who, x, foot, trunk, legs, near=None, far=None, head=0, sides=(1, 1)):
    """One person: x the canvas's first column; near and far: the hands from their shoulder."""
    B, C = BODY[who], WHO[who]
    bone, heads, shoulders = FIT[who]
    low = B[legs.rstrip('*')]
    C2 = {**C, **({'l': C['L'], 'L': C['l']} if legs.endswith('*') else {})}
    y = foot - len(low)                                                  # the trunk's last row
    top = y - len(B[trunk]) + 1
    sx, sy = shoulders[trunk]
    if far is not None:
        arm(T, (x + sx + .6, top + sy), (x + sx + .6 + far[0], top + sy + far[1]), bone, C, SLEEVE[who], True, sides[1])
    T.sprite(low, x, foot, C2)
    T.sprite(B[trunk], x, y, C)
    hx, hy = heads[trunk]
    T.sprite(HEAD[who], x + hx, top - 1 + hy + head, C)
    if near is not None:
        arm(T, (x + sx, top + sy), (x + sx + near[0], top + sy + near[1]), bone, C, SLEEVE[who], False, sides[0])


# ---- the run: each of the four has a step of their own. (legs, near hand, far hand), counted from the pose in which they set off
GAIT = {'boy': [('fly', (3.4, 0), (3, 1)), ('down', (3.4, 0), (3, 1)), ('cross', (3.4, .4), (3.4, .4)), ('fly*', (3, 1), (3.4, 0)), ('down*', (3, 1), (3.4, 0)), ('cross*', (3.4, .4), (3.4, .4))],
        'tall': [('fly', (-3, 2.2), (4.6, .6)), ('fly', (-3, 2.2), (4.6, .6)), ('down', (-2.6, 2.6), (4.2, 1.2)), ('cross', (2.8, 2.2), (3.6, 1.6)), ('fly*', (4.6, .6), (-3, 2.2)), ('fly*', (4.6, .6), (-3, 2.2)), ('down*', (4.2, 1.2), (-2.6, 2.6)), ('cross*', (3.6, 1.6), (2.8, 2.2))],
        'man': [('fly', (-3.8, 1.6), (4.2, -.4)), ('cross', (3, 1.4), (3.8, 1)), ('down', (3, 1.4), (3.8, 1)), ('fly*', (4.2, -.4), (-3.8, 1.6)), ('cross*', (3.8, 1), (3, 1.4)), ('down*', (3.8, 1), (3, 1.4))],
        'gran': [('fly', (-3, 1.8), (3.8, .8)), ('down', (2.8, 1.4), (3.6, 1.4)), ('fly*', (3.8, .8), (-3, 1.8)), ('down*', (3.6, 1.4), (2.8, 1.4))]}
SLOT = {'gran': -1, 'man': 10, 'tall': 22, 'boy': 34}


#       from which pose to which each of them stands still, and what they do then
#       a step held for one pose, so that not everything moves at once
HOLD = {'boy': (7, 22, 25, 29), 'man': (7, 22, 26, 29), 'tall': (7, 25, 28), 'gran': (6, 26, 29)}
REST = {'boy': (10, 20), 'man': (10, 20), 'tall': (9, 21), 'gran': (9, 21)}


def people(T, p, art):
    g = GROUND[art]
    for who in ('gran', 'man', 'tall', 'boy'):
        x, (a, b) = SLOT[who], REST[who]
        if not a <= p <= b:
            n = (p - (p in HOLD[who]) - 21) % BEATS
            legs, near, far = GAIT[who][n % len(GAIT[who])]
            person(T, who, x, g, 'run2' if who == 'gran' and n % 2 else 'run', legs, near, far)
        elif who == 'gran':
            person(T, who, x + 1, g, 'up', 'stand', (-.5, 1.9), None)
        elif who == 'boy':
            near, dx = at_pose({10: ((3.2, .6), 0), 14: ((3.2, .6), 1), 16: ((3.8, .2), 2), 17: ((4.4, -.5), 2)}, p)
            person(T, who, x + dx, g, 'up', 'stand', near, None)
        elif p == a or p == b:
            person(T, who, x, g, 'up', 'stand', (3, 1.8), None)
        else:
            person(T, who, x, g, 'bend', 'sag', (1.2, 4.4) if who == 'man' else (1.6, 5.1), None, head=(p // 2 + (who == 'man')) % 2)


# ---- the sleeper: on his back on a towel, head to the right
NAP = {'k': ('dl_skincoffee', 5.4), 'e': ('dl_skincoffee', 3.9), 'h': ('dl_hair', .6), 'T': ('dl_rinkblue', 1.4), 't': ('dl_rinkblue', 3.0), 'c': ('dl_coral', 6.0), 'y': ('dl_cloth_yellow', 6.6), 'Y': ('dl_cloth_yellow', 5.4)}
#       the raised knee, sinking, flat
LIE = [['....kk..................', '...kkcc.......k.........', '...k.ccc.tttttkeekhh....', '..kk..cccTTTTTkkkkhhkk..', '.kkkkkkccTTTTTTkkkhhhkkk'],
       ['..............k.........', '...kkkcc.tttttkeekhh....', '..kk.ccccTTTTTkkkkhhkk..', '.kkkkkkccTTTTTTkkkhhhkkk'],
       ['..............k.........', '.........tttttkeekhh....', '.k.kkkcccTTTTTkkkkhhkk..', '.kkkkkkccTTTTTTkkkhhhkkk']]


def sleeper(T, p, art):
    g = GROUND[art] + 7
    x = 24 - way(p)
    for s in (x, x + ROUND):
        if -26 < s < N:
            for y, a, b, k in ((g, 0, 22, 'Y'), (g + 1, -1, 22, 'y'), (g + 2, -2, 21, 'y')):
                T.put((YY == y) & (XX >= s + a) & (XX <= s + b), *NAP[k])
            T.sprite(LIE[(p > 11) + (p > 13)], s, g, NAP)
            if p % 6 < 3:                                                # a breath
                T.put((YY == g - 3) & (XX >= s + 10) & (XX <= s + 12), *NAP['t'])


#       the umbrella's shade on the sand: columns before its place, rows under the runners' ground, half its length and half its width
SHADE = {0: (4, 2.0, 7.5, 1.3), 7: (5, 2.4, 8, 1.6), 8: (7, 3.4, 8.5, 2.4), 9: (10, 4.6, 9.5, 3.2), 10: (12, 5.6, 10.5, 3.9), 21: (13, 5.8, 9.5, 3.4), 22: (6, 3.4, 8, 2.0), 23: (4, 2.0, 7.5, 1.3)}


def shaded(p, art):
    dx, dy, a, b = at_pose(SHADE, p)
    y = YY - GROUND[art] - dy
    return ((XX - PLACE + dx + y * .8) / a) ** 2 + (y / b) ** 2 <= 1


def shadows(T, p, art):
    g = GROUND[art]
    on = shaded(p, art) & (YY >= g)
    T.put(on, 'dl_driftsand', 4.2)
    for who in SLOT:
        T.put((YY == g + 1) & (XX >= SLOT[who] + 1) & (XX <= SLOT[who] + 6), 'dl_driftsand', 4.4)


PAIL = {'n': ('dl_cloth_teal', 5.6), 'N': ('dl_cloth_teal', 4.4), 'o': ('dl_dog', 4.6), 'k': ('dl_kitepaper', 5.8), 'j': ('dl_kitepaper', 4.0)}


def left_lying(T, p, art):
    """What the beach carries past: the hole the pole has left, and farther on somebody's pail beside a heap of sand."""
    g, w = GROUND[art], way(p)
    if 21 <= p <= 31:
        T.put((YY == g + 1) & (np.abs(XX - PLACE + w) <= 1), 'dl_kitepaper', 3.6)
        T.dot(PLACE - w, g + 1, 'dl_kitepaper', 2.2)
    T.sprite(['...o........', '..kko.nnnn..', '.kkkj.nnnN..', 'kkkkjj.nN...'], (84 - w) % ROUND - 14, g + 8, PAIL)


#       the gust: from which pose to which, and the streaks of blown sand (first column, row under the runners' ground, length)
GUST = (18, 25)
STREAKS = ((0, 2, 9), (19, 3, 7), (40, 1, 8), (9, 11, 8), (33, 10, 10), (55, 12, 7))


def blown(T, p, art):
    if GUST[0] <= p <= GUST[1]:
        for x, y, n in STREAKS:
            a = XX - x - 9 * (p - GUST[0])
            T.put((YY == GROUND[art] + y) & (a % N < n), 'dl_kitepaper', 6.4)


def scene(p, art):
    p = (p + START) % BEATS
    T = Tones()
    sky(T, p, art)
    sea(T, p, art)
    sand(T, p, art)
    shadows(T, p, art)
    blown(T, p, art)
    left_lying(T, p, art)
    umbrella(T, p, art)
    people(T, p, art)
    N0 = Tones()
    sleeper(N0, p, art)
    sleeper(T, p, art)
    T.lift((N0.step >= 0) & shaded(p, art), -1.0)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the umbrella leaves')


if __name__ == '__main__':
    skies = {'the deep windy sky': [(y, pk.shade('dl_windynoon', s)) for y, s in ((0, 0), (25, .2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
