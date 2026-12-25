"""toasted-ravioli: a cook's elbow tips a tray of ravioli into hot oil, they bob up golden, and soon the plate is empty and the next tray stands in the same place; Dropped in the Fryer, for the Missouri series, 22 April 2028, on a 64x64 LED panel.

The picture. A small kitchen on The Hill in St. Louis under one warm lamp. In front a stove with a wide dark pan of hot oil, the brightest thing in the room; at its left a baking tray with six pale squares of pasta, half on a thick board and half over the edge of it, its far end outside the picture; at its right a plate with a few crumbs. Behind it, chest up, stand an older woman with white hair in a knot and a violet jumper, a stout cook of about fifty in a blue shirt and a white apron, and a young woman with short dark curls and a green shirt, who holds the long skimmer that leans in the pan. Behind her stands a rounded old refrigerator, because dark brown skin would sink into the brown wall.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The young woman says something about the empty plate, and the cook turns to her and talks with his hand at his chest. Then his elbow swings out and comes down on the back rim of the tray, at the end that has nothing under it. One piece jumps. The tray tips about the edge of the board, its end comes to lie on the rim of the pan, and the squares slide in, two by two. Bubbles rise. All three have their brows up and a small round mouth. The older woman takes the empty tray away, and one after another the pieces turn over golden. The young woman lifts them out with the skimmer, three at a time, tries one, and her brows go up. She hands one to the cook, he hands one on to the older woman, everybody has a hand at the mouth, and the plate is empty. Three people chew and look somewhere else.

How the loop closes. The older woman reaches under the counter, comes up with the next tray of pale squares, sets it on the board and then, looking at the ceiling, pushes it out with one hand until half of it stands over the edge, exactly where the first one stood, and glances at his elbow. The young woman speaks to the cook again, and he turns to her. So the first time may have been an accident; this one is not. The crumbs on the plate in the first pose are those of the round before, and the skimmer is back in the pan.

The face. Clock and date stand in the light text pair on the dim wall, which is plain at columns 10-54 above row 28. Three people with whole arms fit side by side because the older woman stands behind her tray, the cook behind his pan and the young woman behind her plate, each on some 20 columns, and because no arm reaches past the neighbour: what is passed on is passed from hand to hand. The art version stands five rows higher and shows the lamp with its light on the wall, a shelf, and the front of the stove. The tray, the pan and the people are the same.

Facts, each from a page that was read. St. Louis Magazine: the tale is told of The Hill in the 1940s, and there is more than one version of it; in one a cook drops the ravioli into the fryer by accident, in another somebody misunderstands an order; a third kitchen believes its menus had the dish before that. Wikipedia: most accounts place it on The Hill in the early 1940s, but the origin is disputed; the ravioli are square, breaded and deep-fried until browned, and are generally served with marinara sauce. Food Network: oil at 350 degrees F, 177 C; egg, flour, egg and breadcrumbs; about two minutes, until golden brown, without crowding the pan. WebstaurantStore: a stamp for square ravioli measures 1 15/16 inches, 4.9 cm. Lodge Cast Iron: the largest round skillet of its classic line is 15 inches, 38 cm across.

Sizes. The people give one scale, 43 px to the metre: a head is 10 px high, 0.23 m, and the cook shows 21 rows from his hair to the counter. The pan is 31 px across its rim; for 0.38 m that is 1.9 times as large as beside him in life. A piece is 6 px, for 0.049 m 2.8 times life: at true scale it would be two pixels and no ravioli. The tray is 23 px, 0.53 m by the people's scale, a full oven tray. The plate is 15 px, 0.35 m, a serving plate.

Where it departs from them. Which version is true nobody knows, and this is none of them: the elbow, the kitchen and the three people are made up, and no real kitchen is meant. Two minutes of frying pass in two seconds. In the tale the pieces were not breaded; today's are, and these take on a crust in the oil. The sauce is left out, for one more bowl would crowd the counter.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'toasted-ravioli'
FRAMES, SPEED = 48, 200
META = {"title": "Dropped in the Fryer", "category": "creative",
        "description": "A small kitchen on The Hill in St. Louis. The cook turns round, his elbow meets a tray, and the ravioli slide into the hot oil. Everybody stares. They bob up golden, somebody tries one, and then the plate is empty and nobody knows a thing about it. The next tray already stands exactly where the first one did. "
                       "#ravioli #stlouis #missouri #kitchen #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mo_fryerlamp': pk.make_ramp(['#34181C', '#74341C', '#B86C20', '#E8A83C', '#FCDC8C', '#FFFAE0']),
    'mo_hotoil': pk.make_ramp(['#5A2008', '#A04A04', '#DC860A', '#FABE2C', '#FFEA7C', '#FFFDDA']),
    'mo_chertbar': pk.make_ramp(['#44485A', '#7A7878', '#AEA494', '#D4C6AC', '#EFE4CA', '#FFFAEC']),
    # ---- carried over through Morocco's opener from earlier series, colours unchanged
    'mo_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'mo_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'mo_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'mo_potatodough': pk.make_ramp(['#8A6448', '#BC9262', '#E4C28C', '#F6DEB2', '#FEF2D8', '#FFFEF8']),
    'mo_castiron': pk.make_ramp(['#0E1016', '#22262C', '#42464A', '#72746E', '#ACA898', '#ECE6D2']),
    'mo_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'mo_brass': pk.make_ramp(['#32201C', '#745018', '#B88A20', '#E8C244', '#FFEA96', '#FFFCE4']),
    'mo_wadsilver': pk.make_ramp(['#44546C', '#728498', '#A0B0BA', '#CCD4D2', '#ECECE0', '#FFFEF4']),
    'mo_friedgold': pk.make_ramp(['#44200E', '#8A4A16', '#C88028', '#ECB050', '#FCDC96', '#FFF6D6']),
    'mo_wallgreen': pk.make_ramp(['#123A44', '#22665C', '#4A9A74', '#8AC48C', '#C6E0AE', '#F6F6D8']),
    'mo_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'mo_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'mo_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'mo_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mo_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'mo_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'mo_copper': pk.make_ramp(['#2A1420', '#64281E', '#A44C28', '#D67C40', '#F4B478', '#FFECCC']),
    'mo_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('mo_fryerlamp',)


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


# ---- the plan, in the rows of the face version; the art version stands UP rows higher and shows the lamp and the shelf above, and more of the stove below
UP = {False: 0, True: 5}
BACK, EDGE = 49, 60                                                           # the first row of the counter's top, and its front edge
WALL = 'mo_fryerlamp'


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


def oval(x, y, rx, ry):
    return ((XX - x) / rx) ** 2 + ((YY - y) / ry) ** 2 <= 1


# ---- the kitchen
def lamp(T, x, y):
    """An enamel lamp on its cord: a wide shade, lit from inside along its lower edge."""
    T.put(box(x, 0, x, y - 1), 'mo_castiron', 1.6)
    for j, row in enumerate(['....gg....', '...gGgg...', '..gGgggd..', '.gGgggggd.', 'gGggggggdd', '.LLWWWWLL.', '...LWWL...']):
        T.sprite([row], x - 5, y + j, {'g': ('mo_wallgreen', 2.4), 'G': ('mo_wallgreen', 4.4), 'd': ('mo_wallgreen', 1.2), 'L': ('mo_hotoil', 8.0), 'W': ('mo_hotoil', 9.6)})


def room(T, art):
    u = UP[art]
    y = YY + u
    T.put(YY >= 0, WALL, whole(np.interp(y, (0, 12, 25, 31, 48), (.2, .8, 1.8, 2.0, 2.0)), 4))
    if art:
        T.step[:] += whole(2.2 * np.clip(1 - np.hypot(XX - 27, (YY - 11) * 1.25) / 26, 0, 1), 4)
        T.put(box(2, 14, 14, 14), 'mo_honeywood', 4.4)                          # a shelf: two pots, a jar, a string of garlic
        T.put(box(2, 15, 14, 15), 'mo_honeywood', 1.6)
        T.sprite(['..kk..', '.BBBBb', 'BLBBBb', 'BLBBBb', '.BBBb.'], 3, 13, {'B': ('mo_copper', 5.0), 'b': ('mo_copper', 3.0), 'L': ('mo_copper', 7.6), 'k': ('mo_copper', 3.0)})
        T.sprite(['kkk', 'jJj', 'jJj', 'jjj'], 11, 13, {'k': ('mo_honeywood', 5.4), 'j': ('mo_wadsilver', 4.0), 'J': ('mo_wadsilver', 6.0)})
        lamp(T, 27, 4)
    # the refrigerator: rounded, pale, in lamp shade
    f, t = 46, 23 - u
    on = box(f, t + 3, 63, BACK - u) | box(f + 1, t + 1, 63, t + 3) | box(f + 3, t, 63, t)
    T.put(on, 'mo_chertbar', 4.2)
    T.put(on & (XX == f) | on & (YY == t) | on & (YY == t + 1) & (XX < f + 3), 'mo_chertbar', 5.4)
    T.put(box(f + 2, t + 4, 63, t + 4), 'mo_chertbar', 2.8)
    T.put(box(f + 1, t + 7, f + 1, t + 13), 'mo_steel', 7.6)
    T.put(box(f + 2, t + 7, f + 2, t + 13), 'mo_steel', 2.4)
    if not art:                                                              # on the face: an iron pan on its hook at the left edge
        T.sprite(['...kk...', '...kk...', '...kk...', '...kk...', '...kk...', '...kk...', '.LLLLLk.', 'LLiiiiKk', 'LiiiiiKk', 'LiiiiiKk', 'KKiiiKKk', '.kKKKKk.'], 0, 20, {'k': ('mo_castiron', 2.0), 'K': ('mo_castiron', 3.6), 'L': ('mo_castiron', 5.6), 'i': ('mo_castiron', 2.8)})


def counter(T, art):
    u = UP[art]
    top = box(0, BACK - u, 63, EDGE - 1 - u)
    T.put(top, 'mo_honeywood', whole(4.0 + .5 * (vn(XX / 9.0, YY * 1.3, 1.0, 5) - .5) * 2, 2))
    T.put(box(0, BACK - u, 63, BACK - u), 'mo_honeywood', 3.0)
    T.put(box(0, EDGE - u, 63, EDGE - u), 'mo_honeywood', 5.6)
    T.put(box(0, EDGE + 1 - u, 63, 63), 'mo_honeywood', 2.0)
    # the stove, let into the counter: dark enamel top, front with knobs
    T.put(box(17, BACK - u, 53, EDGE - 1 - u), 'mo_steel', 2.6)
    T.put(box(17, EDGE - u, 53, EDGE - u), 'mo_steel', 6.0)
    T.put(box(17, EDGE + 1 - u, 53, 63), 'mo_steel', 4.0)
    T.put(box(17, EDGE - u, 17, 63) | box(53, EDGE - u, 53, 63), 'mo_steel', 3.0)
    for x in (21, 26, 31, 46):
        T.put(box(x, EDGE + 2 - u, x + 1, EDGE + 3 - u), 'mo_castiron', 1.6)
        T.put(box(x, EDGE + 2 - u, x, EDGE + 2 - u), 'mo_steel', 7.0)
    if art:
        T.put(box(20, EDGE + 6 - u, 50, EDGE + 6 - u), 'mo_steel', 7.0)
        T.put(box(20, EDGE + 7 - u, 50, EDGE + 7 - u), 'mo_steel', 2.4)


# ---- the pan: dark iron, a lit rim, hot oil in it
PAN = (35, 53.4)


def pan(T, u, p):
    x, y = PAN[0], PAN[1] - u
    T.put(along((48, 57 - u), (56, 61.4 - u), 1.2), 'mo_castiron', 2.6)
    T.put(along((49, 56.4 - u), (56, 60.4 - u), .5), 'mo_castiron', 5.0)
    T.put(oval(x, y + 1.6, 15.4, 5.6), 'mo_castiron', .8)
    T.put(oval(x, y, 15.4, 5.6), 'mo_castiron', 4.6)
    T.put(oval(x, y + .3, 14.4, 5.0), 'mo_castiron', 1.4)
    oil = oval(x, y + .6, 13.4, 4.3)
    T.put(oil, 'mo_hotoil', whole(4.6 + .8 * np.sin(YY * 1.7 + XX / 5.0) * .5 + .5 * (YY > y + 1), 2))
    return oil


# ---- the ravioli: flat squares with a low hump, lit from the upper left; the edge is one tone darker than the middle, every second pixel of it pressed in
PIECE = ['rqrqrq', 'qhhmmr', 'rhmmmq', 'qmmmsr', 'rqrqrq']
RAW = {'h': ('mo_potatodough', 9.4), 'm': ('mo_potatodough', 8.2), 's': ('mo_potatodough', 7.4), 'r': ('mo_potatodough', 6.0), 'q': ('mo_potatodough', 5.3)}
SUNK = {'h': ('mo_potatodough', 8.0), 'm': ('mo_potatodough', 7.0), 's': ('mo_potatodough', 6.4), 'r': ('mo_potatodough', 5.4), 'q': ('mo_potatodough', 4.9)}
GOLD = {'h': ('mo_friedgold', 7.2), 'm': ('mo_friedgold', 5.8), 's': ('mo_friedgold', 5.0), 'r': ('mo_friedgold', 4.4), 'q': ('mo_friedgold', 3.8)}
LINE = ('mo_friedgold', 1.6)                                                 # the shadow under a piece that lies on another
#        where each lies on the tray: column and row from its left upper corner; the two at the right go first
ON_TRAY = ((15, 5), (13, 11), (8, 4), (6, 11), (1, 5), (-1, 11))
#        and where each floats
SLOT = ((41, 53), (38, 57), (34, 52), (31, 57), (27, 53), (24, 57))
#        and where each passes the lip of the tray, turn about
LIP = ((21, 53), (20, 58))


def piece(T, x, foot, tint, drop=None, rows=5, on_top=False, before=False):
    """One piece with its lower edge in row foot; rows=4: its lower edge is in the oil; on_top: it lies on others, so its edge is plain and a thin shadow runs below it; before: it leans on others, so the shadow is at its sides."""
    for j, row in enumerate(PIECE[:rows]):
        for i, c in enumerate(row):
            T.dot(x + i, foot - rows + 1 + j + (drop(x + i) if drop else 0), *tint['r' if (on_top or before) and c == 'q' else c])
    if before:
        T.put(box(x - 1, foot - 3, x - 1, foot - 1) | box(x + 6, foot - 3, x + 6, foot - 1), LINE[0], 2.8)
    if on_top:
        T.put(box(x, foot + 1, x + 5, foot + 1), *LINE)


# ---- the tray: it stands half over the edge of a thick board, and turns about that edge
PIVOT = 10


TOP = 45                                                                     # the row of its back rim


def fall(tilt):
    return lambda x: int(np.floor(tilt * (x - PIVOT) + .5))


def tray(T, u, x0, tilt, held, hop=None):
    """The tray with its left upper corner in column x0; held: {piece: columns it has slid}; hop: one piece that jumps."""
    d, y = fall(tilt), TOP - u
    for i in range(23):
        x = x0 + i
        for j in range(14):
            edge = i in (0, 22) or j == 0
            T.dot(x, y + j + d(x), 'mo_steel', 7.4 if edge and j < 13 else 6.4 if j == 12 else 2.0 if j == 13 else 3.6)
    for k in sorted(held, key=lambda k: ON_TRAY[k][1]):
        a, b = ON_TRAY[k]
        x, foot = x0 + 1 + a + held[k], y + b - 2 * (k == hop)
        piece(T, x, foot, RAW, d)
        if k == hop:                                                         # air under it
            for i in range(6):
                T.dot(x + i, foot + 2 + d(x + i), 'mo_steel', 2.0)


def carried(T, u, y, full):
    """The tray seen from its edge, held before her chest."""
    if full:
        for x in (3, 9):
            T.sprite(['.hhmm.', 'rmmmmr'], x, y - 1 - u, RAW)
    T.put(box(0, y - u, 16, y - u), 'mo_steel', 7.4)
    T.put(box(0, y + 1 - u, 16, y + 1 - u), 'mo_steel', 3.0)


def board(T, u):
    T.put(box(0, 50 - u, PIVOT, 55 - u), 'mo_darkwood', 5.0)
    T.put(box(0, 56 - u, PIVOT, 58 - u), 'mo_darkwood', 3.4)
    T.put(box(PIVOT, 50 - u, PIVOT, 58 - u), 'mo_darkwood', 2.4)
    T.put(box(0, 59 - u, PIVOT + 1, 59 - u), 'mo_honeywood', 2.2)


# ---- the people
WHO = {'cook': dict(s=('mo_skinolive', 5.0), m=('mo_skinolive', 4.0), n=('mo_skinolive', 5.8), k=('mo_skinolive', 4.0), h=('mo_hair', .6), H=('mo_hair', 2.4), g=('mo_steel', 5.6), G=('mo_steel', 3.4), e=('mo_hair', 0), o=('mo_skinolive', 2.6), b=('mo_hair', 3.4),
                    q=('mo_shirtblue', 3.0), d=('mo_shirtblue', 1.8), a=('mo_shirtblue', 4.2), w=('mo_paint_cream', 7.6), W=('mo_paint_cream', 8.4), v=('mo_paint_cream', 5.6)),
       'old': dict(s=('mo_skinlight', 6.0), m=('mo_skinlight', 4.8), n=('mo_skinlight', 6.8), k=('mo_skinlight', 5.0), h=('mo_hair', 9.2), H=('mo_hair', 10), g=('mo_hair', 8.0), e=('mo_hair', 0), o=('mo_skinlight', 3.2), b=('mo_hair', 7.2),
                   q=('mo_cloth_plum', 4.0), d=('mo_cloth_plum', 2.6), a=('mo_cloth_plum', 5.2)),
       'young': dict(s=('mo_skincoffee', 5.0), m=('mo_skincoffee', 4.3), n=('mo_skincoffee', 5.8), k=('mo_skincoffee', 4.2), h=('mo_hair', 1.0), H=('mo_hair', 3.4), g=('mo_hair', 1.0), e=('mo_hair', 0), o=('mo_skincoffee', 2.6), b=('mo_hair', 2.6), j=('mo_brass', 6.4),
                     q=('mo_cloth_green', 4.0), d=('mo_cloth_green', 2.6), a=('mo_cloth_green', 5.2))}
FRONT = {'cook': ['..hhhhhh..', '.hhGhhhhh.', '.gghhhhgg.', '.gssssssg.', '.gssssssg.', 'kssssssssk', '.ssssssss.', '.ssssssss.', '.ssssssss.', '.ssssssss.', '..kkkkkk..'],
         'old': ['...hHh....', '...ghg....', '..hhhhhh..', '.hHHhghhh.', '.hHhgshhh.', '.hhsssshh.', '.hssssssh.', '.hssssssh.', '.gssssssg.', '.ssssssss.', '..ssssss..'],
         'young': ['..hhhhhh..', '.hhhHhhhh.', 'hhHhhhhHhh', 'hhhsssshhh', 'hhsssssshh', 'hHsssssshh', '.hssssssh.', '.jssssssj.', '..ssssss..', '...ssss...']}
SIDE = {'cook': ['..hhhhhh..', '.hhhGhhhh.', 'hhGhhhhhs.', 'hhhhhssss.', 'hggssssss.', 'hggkssess.', '.gsssssssn', '.sssssmms.', '.ssssssss.', '.ssssssss.', '..kkkkkk..'],
        'old': ['.hHh.........', 'hHhhghhhhh...', 'hhhghhHHhhh..', '.gghhhhhhhhh.', '...hhhhhhhhh.', '...hhhhhhsss.', '...ghhhsssss.', '...gghkssess.', '....gsssssssn', '.....ssssmms.', '.....sssssss.', '.....ssssss..'],
        'young': ['..hhhhhh..', '.hhhHhhhh.', 'hhHhhhhHh.', 'hhhhhssss.', 'hhHhsssss.', 'hhhkssess.', '.hhssssssn', '..jsssmms.', '..sssssss.', '...sssss..']}
AT = {'cook': (26, 37), 'old': (3, 39), 'young': (49, 38)}                     # each head's first column and the row of its chin; the cook has a soft second one below it


def head(T, who, u, look='down', dx=0, dy=0, eyes='open', cheek=0):
    """look: right, left: from the side; down, front, up, and with l or r after it turned a little that way. eyes: open, shut, wide (one row higher, brows up, mouth a dot), low. cheek: 1 or -1, a full cheek on that side."""
    C = WHO[who]
    x, foot = AT[who][0] + dx, AT[who][1] + dy - u
    low = foot + (who == 'cook')
    if look in ('right', 'left'):
        rows = SIDE[who]
        if eyes == 'shut':
            rows = [r.replace('e', 'm') for r in rows]
        T.sprite(rows, x + 10 - len(rows[0]), low, C, flip=look == 'left')
        if eyes in ('low', 'wide'):                                          # only the older woman does this from the side
            T.dot(x + 6, foot - 4, *C['s'])
            T.dot(*((x + 7, foot - 3) if eyes == 'low' else (x + 6, foot - 5)), *C['e'])
        if eyes == 'wide':
            T.put(box(x + 7, foot - 6, x + 8, foot - 6), *C['b'])
            T.dot(x + 6, foot - 2, *C['s'])
            T.dot(x + 7, foot - 2, *C['o'])
        return
    t = {'l': -1, 'r': 1}.get(look[-1], 0) if '-' in look else 0
    if eyes == 'wide':                                                       # who is startled looks straight ahead
        t = 0
    rows = FRONT[who]
    if t and who == 'young':                                                 # her curls close round the face: they turn with it
        rows = [(r[1:] + 'h' if t < 0 else 'h' + r[:-1]) if r[:2] == r[-2:] == 'hh' and 's' in r else r for r in rows]
    T.sprite(rows, x, low, C)
    v = foot - (4 if eyes == 'wide' else {'down': 3, 'fron': 4, 'up': 5}[look.split('-')[0][:4]])
    for k, i in enumerate({-1: (4, 6), 0: (3, 6), 1: (3, 5)}[t]):
        T.dot(x + i + t, v, *C['m' if eyes == 'shut' else 'e'])
        if eyes == 'wide':
            T.put(box(x + i + t - (k == 0), v - 2, x + i + t + k, v - 2), *C['b'])
    T.dot(x + 4 + (t > 0) + t * (t > 0), min(v + 1, foot - 2), *C['n'])
    if eyes == 'wide':
        T.dot(x + 4 + t, foot - 1, *C['o'])
        return
    for i in (4, 5):
        T.dot(x + i + t + cheek, foot - 1, *C['m'])


BODY = {'cook': ['....qqwqqssqwqqq....', '..qqqqwqqqqqqwqqqq..', '.dqqqqwqqqqqqwqqqqd.', 'ddqqqwwwwwwwwwwqqqdd', 'ddqqqwWWWWWWWvwqqqdd', 'ddqqqwWWWWWWWvqqqddd', 'ddqqqwWWWWWWWvqqqddd', 'ddqqvwWWWWWWWvvqqddd', 'ddqqwwWWWWWWWwvqqddd', 'ddqqwWWWWWWWWwvqqddd', 'ddqqwWWWWWWWWwvqqddd', 'ddqqwWWWWWWWWwvqqddd', 'ddqqwWWWWWWWWwvqqddd'],
        'old': ['....qqqssqq....', '..qqqqqqqqqqq..', '.dqqqqqqqqqqqd.', 'ddqqqqqqqqqqqdd', 'ddqqqqqqqqqqqdd', 'ddqqqqqqqqqqqdd', 'ddqqqqqqqqqqqdd', 'ddqqqqqqqqqqqdd', 'ddqqqqqqqqqqqdd', 'ddqqqqqqqqqqqdd', 'ddqqqqqqqqqqqdd'],
        'young': ['....qqqssqq....', '..qqqqqqqqqqq..', '.dqqqqqqqqqqqd.', 'ddqqqqqqqqqqqdd', 'ddqqqqqqqqqqqdd', 'ddqqqqqqqqqqqdd', 'ddqqqqqqqqqqqdd', 'ddqqqqqqqqqqqdd', 'ddqqqqqqqqqqqdd', 'ddqqqqqqqqqqqdd', 'ddqqqqqqqqqqqdd']}
TORSO = {'cook': (21, 38), 'old': (1, 40), 'young': (46, 39)}                  # first column and row of the shoulders


def body(T, who, u, dx=0, turned=False):
    """turned: seen half from the side, so narrower at the left."""
    x, y = TORSO[who]
    for j, row in enumerate(BODY[who]):
        T.sprite(['..d' + row[3:] if turned and j > 1 else row], x + (dx if j < 6 or turned else dx // 2), y + j - u, WHO[who])


BONE = {'cook': 6.2, 'old': 5.3, 'young': 5.6}
SHOULDER = {('cook', 'l'): (24.0, 40.5), ('cook', 'r'): (38.0, 40.5), ('old', 'l'): (3.5, 41.6), ('old', 'r'): (12.5, 41.6), ('young', 'l'): (49.0, 41.0), ('young', 'r'): (58.0, 41.0)}
ARMS = []


def joint(a, c, side, bone):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


HAND = {'down': ['sss', 'sss', 's.s'], 'grip': ['ss.', 'sss', 'sss'], 'gripl': ['.ss', 'sss', 'sss'], 'flat': ['sss', 'ssss'], 'flatl': ['.sss', 'ssss'], 'up': ['ss.', 'sss', 'sss'], 'open': ['s...', 'ssss', '.ss.'], 'openl': ['...s', 'ssss', '.ss.'], 'give': ['..ss', 'ssss', 'ss..'], 'givel': ['ss..', 'ssss', '..ss']}


def arm(T, who, w, wrist, u, hand='flat', dx=0):
    """One arm: w is l or r as we see it; wrist in the rows of the face; the elbow turns outward, and below the arm when the hand is held out to somebody."""
    C, bone = WHO[who], BONE[who]
    a = SHOULDER[who, w]
    a = a[0] + dx, a[1]
    side = (1 if w == 'l' else -1) * (-1 if hand in ('give', 'givel') else 1)
    e = joint(a, wrist, side, bone)
    ARMS.append((who, w, a, e, wrist))
    up = lambda q: (q[0], q[1] - u)
    r = 1.45 if who == 'cook' else 1.2
    upper, fore = along(up(a), up(e), r), along(up(e), up(wrist), r - .2)
    rim = np.zeros_like(upper)
    on = upper | fore
    rim[1:] |= on[:-1]
    rim[:, 1:] |= on[:, :-1]
    rim[:, :-1] |= on[:, 1:]
    rim[49 - u:] = False                                                     # no shadow of a sleeve on the counter
    rim &= ~along(up(wrist), up(wrist), 2.4)
    T.put(rim & ~on, C['d'][0], C['d'][1] - .8)
    if who == 'old':
        T.put(fore, *C['a'])
    else:
        T.put(fore, *C['s'])
        T.put(along(up(e), up((e[0] + .3 * (wrist[0] - e[0]), e[1] + .3 * (wrist[1] - e[1]))), r - .1), *C['a'])
    T.put(upper, *C['a'])
    rows = HAND[hand]
    T.sprite(rows, int(np.floor(wrist[0] + .5)) - 1, int(np.floor(wrist[1] + .5)) + 1 - u, C)


# ---- the skimmer: one straight steep line from the wire bowl through the fist: metal below the hand, wood above it; it leans on the pan's rim while nobody needs it
def skimmer(T, u, hand, basket):
    x, y = basket
    dx, dy = hand[0] - x, hand[1] - y
    far = 1 + 4.6 / float(np.hypot(dx, dy))
    a, b, c = (x, y - u), (hand[0], hand[1] - u), (x + far * dx, y + far * dy - u)
    T.put(along(a, b, .55), 'mo_steel', 8.6)
    T.sprite(['.wwWw.', 'wWwwww', '.wwWw.'], x - 3, y + 1 - u, {'w': ('mo_steel', 6.4), 'W': ('mo_steel', 4.4)})
    T.put(along(b, c, .55), 'mo_honeywood', 5.4)


# ---- the plate
def plate(T, u):
    x, y = 56, 54 - u
    T.sprite(['.qqqqqqqqqqqqq.', '..qqqqqqqqqqq..'], x - 7, y + 4, {'q': ('mo_honeywood', 1.8)})
    T.sprite(['...LLLLLLLLL...', '.LLlllllllllLL.', 'LLlllllllllllLL', 'LLlllllllllllLL', '.LLLlllllllLLL.', '...LLLLLLLLL...'], x - 7, y + 3, {'L': ('mo_wadsilver', 7.6), 'l': ('mo_wadsilver', 6.0)})
    for i, j in ((-4, 0), (-3, 1), (1, 1), (4, 0), (-1, -1)):
        T.dot(x + i, y + j, 'mo_friedgold', 3.0)


def heap(T, u, n):
    """What lies on the plate."""
    x, y = 56, 54 - u
    for i, (a, b) in enumerate(((-7, 1), (2, 1), (-3, 2), (-5, -4), (2, -4))[:n]):   # two at the back, one before them, two on top
        piece(T, x + a, y + b, GOLD, on_top=i > 2, before=i == 2)


# ---- bubbles: only while something fries, in uneven groups that wander slowly
def bubbles(T, u, oil, p, strong):
    n = vn(XX / 1.5, (YY + u) / 1.0, 1.0, 40 + p // 2)
    T.put(oil & (n > (.78, .84)[strong < 2]), 'mo_hotoil', 7.6)


# ---- what happens, pose by pose
TILT = {0: 0, 2: .12, 3: .28, 10: .16, 11: 0}
#        each piece: first pose on the lip, in the oil, golden, off with the skimmer; and how far those that wait have slid by then
GOES = ((3, 4, 10, 15), (3, 4, 11, 15), (5, 6, 12, 15), (5, 6, 12, 18), (7, 8, 13, 18), (7, 8, 13, 18))
SLIDE = {0: 0, 2: 0, 3: 0, 4: 4, 5: 8, 6: 14}
PLATE = {0: 0, 17: 3, 20: 5, 23: 4, 24: 2, 25: 0}
#        the tray after the fall: its left column, or the row at which she holds it before her
STEEL = {0: -2, 11: ('up', 47, 0), 12: ('up', 51, 0), 13: None, 28: ('up', 47, 1), 29: -8, 30: -5, 31: -2}
#        heads: look, columns, rows, eyes, cheek
COOK = {0: ('right', 1), 2: ('right',), 3: ('down-l', 0, 0, 'wide'), 7: ('down', 0, 0, 'wide'), 9: ('down',), 15: ('down-r',), 21: ('right',), 25: ('right', 0, 0, 'shut'), 26: ('up-r', 0, 0, 'open', 1), 27: ('up-r', 0, 0, 'open', -1), 28: ('up-r', 0, 0, 'open', 1), 29: ('up-r',), 31: ('right',)}
OLD = {0: ('right', 0, 0, 'low'), 2: ('right',), 4: ('right', 0, 0, 'wide'), 9: ('right',), 10: ('down-r',), 14: ('right',), 26: ('front', 0, 0, 'shut'), 27: ('up-l', 0, 0, 'open', 1), 28: ('up-l', 0, 0, 'open', -1), 29: ('down',), 30: ('up-l',), 31: ('right', 0, 0, 'low')}
YOUNG = {0: ('left',), 4: ('down-l', 0, 0, 'wide'), 9: ('down-l',), 16: ('down',), 21: ('front', 0, 0, 'shut'), 22: ('front', 0, 0, 'wide', 1), 23: ('left',), 25: ('front', 0, 0, 'shut'), 26: ('up-r', 0, 0, 'open', -1), 28: ('up-r', 0, 0, 'open', 1), 29: ('up-r',), 30: ('left',)}
#        arms: wrist, hand; the left one as we see it, then the right one
REST = ((28.5, 47), 'flat'), ((33, 46.5), 'flatl')
COOK_ARMS = {0: (((30, 41.5), 'up'), REST[1]), 2: (((25.2, 43.2), 'flat'), REST[1]), 8: REST, 23: (REST[0], ((44, 44), 'give')), 24: (((18.5, 43), 'givel'), ((35.5, 39), 'up')), 25: (REST[0], ((35.5, 39), 'up')), 26: REST}
OLD_ARMS = {0: (((6.5, 42.5), 'flat'), ((9.5, 42.5), 'flatl')), 9: (((3, 45), 'grip'), ((13, 45), 'gripl')), 11: (((3, 48), 'grip'), ((13, 48), 'gripl')), 12: (((3, 51), 'grip'), ((13, 51), 'gripl')), 13: (((6, 45), 'flat'), ((10, 45), 'flatl')), 24: (((6, 45), 'flat'), ((16, 45), 'give')),
            26: (((6, 45), 'flat'), ((10, 40.5), 'up')), 27: (((3, 51), 'grip'), ((13, 51), 'gripl')), 28: (((2, 48), 'grip'), ((14, 48), 'gripl')), 29: (((3, 45), 'grip'), ((13, 45), 'gripl')), 30: (((6.5, 42.5), 'flat'), ((14, 45), 'gripl'))}
AT_SIDE = ((54.5, 47), 'flatl')
YOUNG_ARMS = {0: ('grip', AT_SIDE), 20: ('grip', ((55, 45), 'up')), 21: ('grip', ((56, 40), 'up')), 22: ('grip', ((55, 45), 'up')), 23: ('givel', AT_SIDE), 24: ('grip', AT_SIDE), 25: ('grip', ((56, 40), 'up')), 26: ('grip', AT_SIDE)}
#        the skimmer: hand, bowl
SKIM = {0: ((50, 46), (45, 54)), 14: ((49, 45), (42, 55)), 15: ((51, 44), (46, 53)), 16: ((58, 42), (54, 50)), 17: ((50, 46), (45, 54)), 18: ((51, 44), (46, 53)), 19: ((58, 42), (54, 49)), 20: ((50, 46), (45, 54))}
#        a piece in somebody's fingers, seen from the side: first column, last row, how wide (a bite makes it narrower), whose fingers lie over which end
MORSELS = {20: ((54, 44, 3, 'r', 'young'),), 21: ((54, 38, 3, 'r', 'young'),), 22: ((54, 44, 2, 'r', 'young'),), 23: ((45, 44, 3, 'l', 'cook'), (45, 44, 3, 'r', 'young')),
           24: ((34, 37, 3, 'r', 'cook'), (15, 44, 3, 'r', 'cook')), 25: ((54, 38, 3, 'r', 'young'), (34, 37, 2, 'r', 'cook'), (15, 44, 3, 'l', 'old')), 26: ((8, 39, 3, 'r', 'old'),)}
#        and what lies on the skimmer
LOAD = {15: ((38, 53), (45, 53), (42, 48)), 16: ((49, 50), (56, 50), (50, 45)), 18: ((38, 53), (45, 53), (42, 48)), 19: ((49, 49), (56, 49), (50, 44))}


def morsel(T, x, foot, wide, end, who):
    for j, row in enumerate(('qhm', 'hmm', 'qmq')):
        T.sprite([row[3 - wide:]], x, foot - 2 + j, {**GOLD, 'q': ('mo_friedgold', 3.0)})
    s = WHO[who]['s']
    at = x + wide - 1 if end == 'r' else x
    T.put(box(at, foot - 1, at, foot), *s)
    T.dot(at + (-1 if end == 'r' else 1), foot, *s)


def scene(p, art):
    p %= BEATS
    u = UP[art]
    T = Tones()
    room(T, art)
    steel = at_pose(STEEL, p)
    for who, table in (('old', OLD), ('cook', COOK), ('young', YOUNG)):
        look = at_pose(table, p)
        body(T, who, u, look[1] if len(look) > 1 else 0, who == 'cook' and p < 2)
        head(T, who, u, *look)
    counter(T, art)
    oil = pan(T, u, p)
    board(T, u)
    plate(T, u)
    held, falling = {}, []
    if 4 <= p < 15:
        bubbles(T, u, oil, p, 2 if p < 12 else 1)
    order = sorted(range(6), key=lambda k: SLOT[k][1])
    for k in order:
        lip, inside, gold, off = GOES[k]
        if p >= 29 or p < lip:
            held[k] = min(at_pose(SLIDE, p), 15 - ON_TRAY[k][0]) if 2 < p < 29 and k > 1 else 0
        elif p < inside:
            falling.append(k)
        elif p < off:
            piece(T, SLOT[k][0], SLOT[k][1] - u + (inside < p < gold and k % 2 == 0), SUNK if p < gold else GOLD, rows=4)
    if isinstance(steel, int):
        tray(T, u, steel, at_pose(TILT, p), held, 3 if p == 2 else None)
        for k in falling:
            piece(T, LIP[k % 2][0], LIP[k % 2][1] - u, RAW)
    elif steel:
        carried(T, u, *steel[1:])
        board(T, u)
    cook, old, young = (at_pose(t, p) for t in (COOK_ARMS, OLD_ARMS, YOUNG_ARMS))
    skim = at_pose(SKIM, p)
    lean = at_pose(COOK, p)
    lean = lean[1] if len(lean) > 1 else 0
    arm(T, 'old', 'l', old[0][0], u, old[0][1])
    arm(T, 'old', 'r', old[1][0], u, old[1][1])
    if p in (12, 27):                                                        # her hands are behind the board
        T.put(box(0, BACK - u, 16, EDGE - 1 - u), 'mo_honeywood', 4.0)
        board(T, u)
    arm(T, 'cook', 'r', cook[1][0], u, cook[1][1], lean)
    arm(T, 'cook', 'l', cook[0][0], u, cook[0][1], lean)
    skimmer(T, u, *skim)
    arm(T, 'young', 'r', young[1][0], u, young[1][1])
    arm(T, 'young', 'l', (47.5, 44.5) if p == 23 else skim[0], u, young[0])
    heap(T, u, at_pose(PLATE, p))
    for x, foot, wide, end, who in MORSELS.get(p, ()):
        morsel(T, x, foot - u, wide, end, who)
    for k, (x, foot) in enumerate(LOAD.get(p, ())):
        piece(T, x, foot - u, GOLD, on_top=k == 2)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dropped in the fryer')


if __name__ == '__main__':
    skies = {'the kitchen wall': [(y, pk.shade(WALL, s)) for y, s in ((0, .2), (12, .8), (25, 1.8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
