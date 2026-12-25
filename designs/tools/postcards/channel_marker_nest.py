"""channel-marker-nest: on a channel marker in the Chesapeake Bay an osprey brings home a stick, a rope end and a child's rubber boot, and its mate looks at the boot for a long time and moves over; for 2 May 2028, on a 64x64 LED panel.

The picture. A silver blue forenoon over wide water near Tilghman Island. One tarred pile stands in it with a plain green square board, and on top lies a great untidy heap of sticks, wider than its platform, ends standing out on both sides. Far away a low shore, a white workboat at anchor and, in the art version, a sail. Two ospreys: brown above, white below, a dark line from the eye down the side of the neck. The one that stays is a row taller and has a speckled breast.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The male flies in with a stick, bends down and pushes it into the left rim, where a yellow rubber boot stands among the sticks. The boot goes over the edge: a splash, a ring, and it floats away upright. The mate moves back to the middle. He brings a rope end and hangs it over the rim; no comment. Then he drops to the water, takes what he has just found there in both feet and sets it down before her: a yellow rubber boot. Everything stops for six beats. She looks at the boot, at him, at the boot; he looks at it too, to see what she means; she looks away over the bay, and at the boot again. Then she moves over, one step and another. He steps into the room she has made, presses the boot down into the rim, on top of the stick's end and the rope, and flies off for something more.

How the loop closes. It is one boot all the time. What falls out while the stick goes in is what he finds in the water, so nothing appears or vanishes. The stick's end and the rope are trodden in under the boot at the end, and the heap looks as it did before he came. The mate stands at the right because she has made room, and that is where the next stick finds her.

The face. The light text pair stands on the deep upper sky, which pales only below the date. Every flight stays at row 28 or lower; the marker stands to the right, and the open water at the left belongs to the flights and the boot. The art version lifts the horizon ten rows, moves the marker toward the middle and shows six more rows of the pile.

Facts, each from a page that was read. Maryland Department of Natural Resources: ospreys are about 24 inches tall with a wingspan of up to six feet, their stick nests lie on channel markers and other structures, and among the things found in them are rubber boots, bicycle tires, hula hoops and television antennae. North Carolina Wildlife Resources Commission: 21 to 24 inches, 59 to 72 inches across the wings; dark brown above, white below, a dark brown line through the eye; wings held crooked like an M; fish carried with the head forward. University of Florida, Institute of Food and Agricultural Sciences: the male generally brings most of the material, human-made debris is part of it, and a nest can weigh more than 200 pounds. National Audubon Society: females are heavier and may show more streaks on the chest. BirdNote: rope woven into nests. Virginia Department of Wildlife Resources: eggs are typically laid in April and brooded for 35 to 37 days; ospreys often nest on channel markers; a replacement platform should stand at least 15 feet above the water. United States Coast Guard, Light List, volume II: the daybeacons of Tilghman Island Harbor are green squares and red triangles on single piles, some with a light and some without.

Sizes, at about 20 px to the metre for birds and nest. The perched birds are 11 and 12 rows from crown to foot, the last row in the sticks, and 10 when they look down, for 0.53 to 0.61 m. In flight the body is 14 px, a sixth longer than life, and the near wing 12 to 13 px, seen at a slant, for a half span of 0.75 to 0.9 m. The heap is 27 px and 37 with the longest ends, about 1.4 and 1.9 m; the pile 5 px, 0.25 m. The boot is 5 by 7 px, 0.25 by 0.35 m: about one and a half times a small child's, or nobody would know it for a boot.

Where it departs from them. The rim stands 21 rows above the water, 27 in the art, a third of the true height at that scale or less, or there would be no birds to see. Real boards carry a number and a bright border: left out. No page that was read gave the width of a nest or of a board; both follow from the birds. In early May there are eggs or first young down in the nest: the mate would sit on them more than she does here, and the picture does not show them. Shore and boats are far away and have a scale of their own.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'channel-marker-nest'
FRAMES, SPEED = 48, 200
META = {"title": "Home Improvements", "category": "nature",
        "description": "A silver forenoon in May on the Chesapeake Bay, and an osprey is improving the nest on a channel marker near Tilghman Island. A stick, very good. A bit of rope, why not. Then a yellow rubber boot, and everything stops: the bird on the nest looks at the boot, at its mate, and at the boot again. At last it moves over to make room. It is not the first time this boot has moved in. "
                       "#maryland #chesapeake #osprey #birds #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')


pk.register_ramps({
    # ---- new in this series
    'md_silverforenoon': pk.make_ramp(['#1C4468', '#3A6C94', '#7299B8', '#A9C3D2', '#D6E2E4', '#FAFCF6']),
    # ---- carried over through Missouri's opener from earlier series, colours unchanged
    'md_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'md_raftwood': pk.make_ramp(['#201A26', '#46363A', '#755C50', '#A88C70', '#D8C29A', '#F8ECCC']),
    'md_hidewood': pk.make_ramp(['#140E1C', '#30202A', '#523632', '#84583E', '#C08E62', '#F4D4A4']),
    'md_farwood': pk.make_ramp(['#2C3E48', '#4A6066', '#6E8584', '#96A8A2', '#BECAC0', '#E6EAE0']),
    'md_wadsilver': pk.make_ramp(['#44546C', '#728498', '#A0B0BA', '#CCD4D2', '#ECECE0', '#FFFEF4']),
    'md_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'md_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'md_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'md_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'md_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'md_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'md_oakbark': pk.make_ramp(['#1C1826', '#38303A', '#5C4E50', '#867668', '#B6A488', '#E8D8B4']),
})
# drawn in quarter steps
FINE = ('md_silverforenoon',)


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


# ---- the plan, in the rows of the face version; the art version lifts all of it and moves the marker toward the middle
HORIZON, RIM = 46, 40                                              # far water line, the top of the heap
LIFT = {False: 0, True: 10}
MARK = {False: 44, True: 38}
FOOT = {False: 61, True: 67}                                                 # where the pile stands in the water; the art version shows more of the pile


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


SKY = {False: ((0, 0), (12, 0), (25, .2), (31, 1.2), (38, 2.8), (43, 4.8), (46, 5.8)), True: ((0, 1.0), (10, 1.7), (22, 3.0), (30, 4.8), (36, 6.0))}


def sky(T, art):
    h = HORIZON - LIFT[art]
    T.put(YY < h, 'md_silverforenoon', whole(np.interp(YY, *zip(*SKY[art])), 4))
    # long thin veils of cloud low over the bay
    for up, x0, x1, by in ((7, -4, 21, .7), (6, 3, 30, .9), (5, 14, 40, .6), (9, 47, 70, .6), (8, 52, 74, .8)) + (((27, 8, 34, .7), (26, 2, 25, .6), (22, 40, 62, .6)) if art else ()):
        T.lift((YY == h - up) & (XX >= x0) & (XX <= x1) & (YY > 28 * (not art)), by)


SHORE = '--=====#####======------=====-----..................-----====---'       # rows of low land and trees, column by column


def far(T, art):
    """The low far shore with its trees, a workboat at anchor and a sail."""
    h = HORIZON - LIFT[art]
    top = np.array(['.-=#'.index(ch) for ch in SHORE])[XX.astype(int)]
    on = (YY < h) & (YY >= h - top)
    T.put(on, 'md_farwood', np.where(YY == h - 1, 3.2, 2.7))


def water(T, p, art):
    h = HORIZON - LIFT[art]
    d = YY - h
    wet = d >= 0
    T.put(wet, 'md_silverforenoon', whole(np.interp(d, (0, 2, 6, 12, 20, 28), (7.4, 7.0, 6.2, 5.2, 4.3, 3.6)), 2))
    # low swell: level strokes, longer and further apart toward us; each breathes once a loop
    for r in range(1, 28):
        if r > 3 and r % 2:
            continue
        w = 3 + r * .45
        for k in range(12):
            a, b, c = (float(_hash(k, r, s)) for s in (3, 5, 8))
            if a > .62:
                continue
            x0 = k * (w + 5) - 6 + 6 * b + np.round(1.4 * np.sin(2 * np.pi * (p / 32 + c)))
            T.lift(wet & (d == r) & (XX >= np.round(x0)) & (XX < np.round(x0 + w * (.6 + .7 * c))), .8 if c > .42 else -.8)


# ---- far boats, whole and small
BOAT = ['..rrr....', '..rkr....', 'rrrrrrrrr', '.ggggggg.']
SAIL = ['...s..', '..ss..', '..ss..', '.sss..', '.sss..', 'ssss..', '.ggggg']
FARS = {'r': ('md_wadsilver', 9.0), 'g': ('md_steel', 3.4), 'k': ('md_steel', 2.0), 's': ('md_wadsilver', 9.4)}


def boats(T, art):
    h = HORIZON - LIFT[art]
    T.sprite(BOAT, 4 if art else 1, h + 1, FARS)
    if art:
        T.sprite(SAIL, 57, h + 1, FARS)


# ---- the marker: one tarred pile, a small platform, a plain green square board
def marker(T, p, art):
    c, up, foot = MARK[art], LIFT[art], FOOT[art]
    u, y = XX - c, YY + up
    T.put((np.abs(u) <= 2) & (y >= RIM + 8) & (y <= foot), 'md_oakbark', np.where(u < -1, 5.4, np.where(u < 1, 4.0, 2.4)))
    T.put((np.abs(u) <= 2) & (y >= foot - 1) & (y <= foot), 'md_mosswool', np.where(u < 0, 2.4, 1.2))
    T.put((np.abs(u) <= 8) & (y == RIM + 9), 'md_oakbark', 2.0)
    T.put((np.abs(u) <= 4) & (y >= RIM + 11) & (y <= RIM + 17), 'md_paint_green', np.where(y == RIM + 11, 5.4, np.where(u > 3, 3.4, 4.2)))
    # its image in the water, broken by the swell
    e = y - foot
    T.put((e > 0) & (e < 12) & (np.abs(u - np.round(1.2 * np.sin(e * 1.4 + 2 * np.pi * p / 32))) <= 2 - (e > 7)) & (e % 5 != 4), 'md_silverforenoon', whole(2.2 + .16 * e, 2))


# ---- the nest: a heap of sticks laid one by one, wider than its platform, ends standing out on both sides
def heap(T, art):
    c, up = MARK[art], LIFT[art]
    u, y = XX - c, YY + up
    j = y - RIM
    half = np.interp(j, (0, 1, 3, 6, 8), (11, 12.6, 13.4, 11.4, 7)) + 2.4 * vn(j * 3.1 + 40 * (u > 0), 0 * u, 1.0, 6) - 1.2
    mass = (j >= 0) & (j <= 8) & (np.abs(u) <= half)
    T.put(mass, 'md_raftwood', whole(4.0 - .3 * j + 1.0 * (vn(u / 5.0 + j * .8, j * 1.0, 1.0, 5) - .5), 2))
    for u0, u1, r in GAPS:
        T.put(mass & (u >= u0) & (u <= u1) & (j == r), 'md_oakbark', 1.6)
    for stick in STICKS:
        lay_stick(T, c, up, *stick)


def lay_stick(T, c, up, x0, r0, x1, r1, s, wood='md_raftwood'):
    """One stick, from column and row to column and row (rows from the rim)."""
    n = max(abs(x1 - x0), abs(r1 - r0))
    for i in range(n + 1):
        T.dot(c + np.floor(x0 + (x1 - x0) * i / n + .5), RIM + np.floor(r0 + (r1 - r0) * i / n + .5) - up, wood, s)


GAPS = ((-9, -4, 3), (0, 5, 4), (7, 10, 3), (-11, -8, 6), (-3, 1, 7), (5, 9, 7), (-5, -2, 1), (3, 6, 1))
STICKS = ((-12, 9, -6, 5, 4.4), (3, 9, 8, 5, 4.6), (-17, 5, -3, 6, 5.8), (-6, 6, 13, 5, 5.2), (15, 8, 10, 4, 5.6), (-10, 5, -5, 2, 6.0), (-14, 7, -11, 5, 5.0), (1, 6, 4, 3, 5.8),
          (-3, 3, 17, 3, 6.4), (-15, 1, 2, 2, 6.8), (18, -2, 11, 2, 7.0), (-18, -1, -10, 1, 7.2), (-7, 0, 14, 0, 6.6), (7, -1, 12, -1, 6.2))
BIRDS = {'B': ('md_hidewood', 3.8), 'D': ('md_hidewood', 1.8), 'b': ('md_hidewood', 5.6), 'k': ('md_hidewood', 1.2), 'K': ('md_hidewood', .2), 'e': ('md_cloth_yellow', 6.6),
         'w': ('md_wadsilver', 10), 'W': ('md_wadsilver', 6.6), 's': ('md_hidewood', 5.4), 'l': ('md_steel', 6.4), 'u': ('md_greystone', 6.4), 'U': ('md_greystone', 4.0)}
# ---- a perched bird, facing right: heads and bodies apart, the feet on the last row
HEAD = ['.www..', 'wwwww.', 'wkkewK', 'kkwwwK']
BODY = {'he': ['..BBwww.', '.BBBwww.', 'BBBBwwww', 'DBBBwwww', 'DBBBwww.', 'DDBBwww.', '...ll.l.'],
        'she': ['..BBwsw..', '.BBBswsw.', 'BBBBBwsww', 'DBBBBwwww', 'DBBBBwwww', 'DDBBBwww.', 'DDDBBwww.', 'DD..ll.l.']}
# looking down: the neck forward, the back the highest point, the bill out of the head's outline
BENT = {'he': ['..BB.....', '.BBBB....', 'BBBBBww..', 'BBBBkwww.', 'DBBwkkww.', 'DBBwwkew.', 'DBwww..KK', 'DBwww...K', '..www....', '..l.l....'],
        'she': ['..BBB.....', '.BBBBB....', 'BBBBBBww..', 'BBBBBkwww.', 'DBBBwkkww.', 'DBBBwwkew.', 'DBBwww..KK', 'DBwwww...K', 'D.wwww....', '...l.l....']}


def perched(T, who, head, x, foot, right):
    """One bird standing with its middle on column x and its feet on row `foot`."""
    b = BODY[who]
    w = len(b[0])
    x0 = x - w // 2
    if head == 'down':                                                       # the bill comes no further forward than the upright breast
        b = BENT[who]
        T.sprite(b, x0 + w - len(b[0]) if right else x0, foot, BIRDS, flip=not right)
        return
    T.sprite(b, x0, foot, BIRDS, flip=not right)
    T.sprite(HEAD, x0 + 1 if right else x0 + w - 1 - len(HEAD[0]), foot - len(b), BIRDS, flip=not right)


# ---- the bird in the air, facing right; the feet hang under column GRIP, and what they carry hangs in them
FLY = {'high': ['DD...............', '.DDD......DD.....', '..DDBB...DUu.....', '....BBBB.DUu.....', '.....BBBBbuu.....', '......BBBBb......', '.......BBBB.www..', '...D..BBBBBwwwww.', '...DDBBBBBkkkkewK', '....DWWwwwwwwwww.', '......WWwwww.....', '.........l.l.....'],
       'wide': ['DDDD.............', '..DDDBBBbb.......', '....DBBBBBBb.....', '.......BBBBBb....', '...D...BBBB.www..', '...DDBBBBBBwwwww.', '....DBBBBBkkkkewK', '.....WWwwwwwwwww.', '......WWwwww.....', '.........l.l.....'],
       'low': ['............www..', '......BBBBBwwwww.', '.DDBBBBBBBkkkkewK', '..DWWBBBBBBwwwww.', '.....BBBBBBBww...', '.....bBBBBBB.....', '....bBBBBB.......', '...DBBBBB........', '...DDBBB.........', '..DDDD...........', '..DD.............']}
GRIP = 10


def flying(T, view, x, y, right):
    """The flying bird with its grip at column x, its feet on row y."""
    rows = FLY[view]
    T.sprite(rows, x - GRIP if right else x - (len(rows[0]) - 1 - GRIP), y, BIRDS, flip=not right)


# ---- what is brought
GOODS = {'y': ('md_cloth_yellow', 6.0), 'Y': ('md_cloth_yellow', 7.6), 'o': ('md_cloth_yellow', 4.4), 'd': ('md_cloth_yellow', 2.0), 't': ('md_cloth_teal', 4.4), 'T': ('md_cloth_teal', 3.0),
         'r': ('md_darkwood', 2.6), 'R': ('md_darkwood', 1.4)}
BOOT = ['..YYY', '..yyo', '..yyo', '..yyo', 'yyyyo', 'yyyyo', 'ddddd']              # standing, its toe to the left
LAID = ['Yyyyyyd', 'Yyyyyyd', 'Yooyyyd', '....yyd', '....yyd']              # lengthwise, as a fish is carried
STICK = ['..........rr', 'rr.rrrrrrrr.', '..rrR...r...']
ROPE = ['tttTtttT..', 'TtttTtttTt', '........tT', '.........t']
CARRIED = {'stick': (STICK, 6, 2), 'rope': (ROPE, 5, 3), 'boot': (LAID, 2, 4)}


def carry(T, what, x, y, right):
    rows, g, below = CARRIED[what]
    T.sprite(rows, x - g if right else x - (len(rows[0]) - 1 - g), y + 1 + below - (what == 'stick'), GOODS, flip=not right)


# ---- the story. HIS: first pose: ('fly', view, column, row, facing right, load) with columns from the middle of the marker; ('sit', head, column, facing right, load); None: away
HIS = {0: ('fly', 'high', -27, 39, True, 'stick'), 1: ('fly', 'wide', -19, 37, True, 'stick'), 2: ('sit', 'level', 1, True, 'stick'), 3: ('sit', 'down', -1, False, None), 4: ('fly', 'high', -18, 39, False, None),
       5: ('fly', 'low', -31, 39, False, None), 6: None, 7: ('fly', 'wide', -28, 39, True, 'rope'), 8: ('fly', 'high', -23, 39, True, 'rope'), 9: ('sit', 'level', -8, True, None), 10: ('sit', 'down', -8, True, None),
       11: ('fly', 'low', -20, 41, False, None), 12: ('fly', 'wide', -28, 51, False, None), 13: ('fly', 'high', -30, 51, False, 'boot'), 14: ('fly', 'wide', -31, 37, False, 'boot'), 15: ('fly', 'high', -26, 39, True, 'boot'),
       16: ('sit', 'level', -12, True, None), 20: ('sit', 'down', -12, True, None), 22: ('sit', 'level', -12, True, None), 27: ('sit', 'level', 1, True, None), 28: ('sit', 'down', -1, False, None), 29: ('fly', 'high', -20, 39, False, None), 30: ('fly', 'low', -31, 39, False, None), 31: None}
DIVE = (12, 13)                                                              # low over the water
#        hers: head, column, facing left
HERS = {0: ('level', 10), 6: ('level', 7), 7: ('level', 5), 17: ('down', 5), 20: ('level', 5), 22: ('down', 5), 24: ('away', 5), 25: ('down', 5), 26: ('level', 8), 27: ('level', 10)}
#        the boot when nobody carries it: first pose: (state, column, row)
LOOSE = {0: ('stand', -10, 41), 3: ('stand', -12, 41), 4: ('fall', -17, 49), 5: ('dip', -19, 60), 6: ('float', -20, 58), 8: ('float', -23, 58), 10: ('float', -26, 58), 12: ('float', -29, 58), 13: None, 16: ('stand', -6, 39), 27: ('stand', -10, 39), 28: ('stand', -10, 41)}


#        what stays of the stick and the rope until the boot is trodden in on top of them
DRAPED = ['.ttTtt', 'tT....', 'tt....', 'Tt....', '.t....', 'tT....']


def finds(T, p, art):
    c, up = MARK[art], LIFT[art]
    if 3 <= p <= 27:
        lay_stick(T, c, up, -20, 2, -8, 4, 2.4, 'md_darkwood')
    if 9 <= p <= 28:
        rows = DRAPED if p < 28 else DRAPED[:3]
        T.sprite(rows, c - 13, RIM + len(rows) - 1 - up, GOODS)


def boot(T, p, art):
    c, up = MARK[art], LIFT[art]
    b = at_pose(LOOSE, p)
    if not b:
        return
    state, x, y = b
    x, y = c + x, y - up + (FOOT[art] - 61 if state in ('dip', 'float') else 0)
    if state == 'float':
        bob = p % 4 // 2
        T.put((YY == y + 1) & (XX >= x - 2) & (XX <= x + 5), 'md_silverforenoon', 2.6)
        T.sprite(BOOT[:5 + bob], x, y, GOODS)
    elif state == 'dip':
        T.sprite(BOOT[:3], x, y - 1, GOODS)
    elif state == 'fall':
        T.sprite(LAID, x, y, GOODS)
    else:
        T.sprite(BOOT, x, y, GOODS)


def rings(T, p, art):
    c, up = MARK[art], LIFT[art]
    x, y = c - 17, FOOT[art] - 2 - up
    if p == 5:
        for i, j in ((-4, 1), (-3, 2), (4, 1), (5, 3), (3, 3), (-5, 4)):
            T.dot(x + i, y - j, 'md_silverforenoon', 10)
    if 5 <= p <= 8:
        r = 3.5 + 2.6 * (p - 5)
        e = np.hypot(XX - x, (YY - y) * 3.0)
        T.lift(np.abs(e - r) < .9 + .1 * (p - 5), 2.0 - .25 * (p - 5))


def scene(p, art):
    T = Tones()
    c, up = MARK[art], LIFT[art]
    sky(T, art)
    far(T, art)
    water(T, p, art)
    boats(T, art)
    rings(T, p, art)
    marker(T, p, art)
    head, x = at_pose(HERS, p)
    perched(T, 'she', 'level' if head == 'away' else head, c + x, RIM + 1 - up, head == 'away')
    his = at_pose(HIS, p)
    if his and his[0] == 'sit':
        perched(T, 'he', his[1], c + his[2], RIM + 1 - up, his[3])
    heap(T, art)
    finds(T, p, art)
    boot(T, p, art)
    if his and his[0] == 'sit' and his[4]:
        carry(T, his[4], c + his[2], RIM - 1 - up, his[3])
    if his and his[0] == 'fly':
        his = his[:3] + (his[3] + (FOOT[art] - 61 if p in DIVE else 0),) + his[4:]
        if his[5]:
            carry(T, his[5], c + his[2], his[3] - up, his[4])
        flying(T, his[1], c + his[2], his[3] - up, his[4])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the nest on the marker')


if __name__ == '__main__':
    skies = {'the silver sky': [(y, pk.shade('md_silverforenoon', s)) for y, s in ((0, 0), (24, .2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
