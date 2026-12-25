"""glen-echo-carousel: the first ride of the year in the old round carousel house at Glen Echo, Maryland: a boy cannot choose between the ostrich, the rabbit and the horse, and his grandmother has chosen long ago; for the week of 30 April 2029, on a 64x64 LED panel.

The picture. We stand beside the platform and look in under the rim. Rows of small warm lamps run along the rim over our heads and along the platform's far side. Three carved wooden animals on brass poles: an ostrich with cream plumes, a cream rabbit with long ears, a grey horse with a pale mane. Behind them the dark wine-red wall of the house goes by, with a tall window and one doorway, both its wooden leaves folded back against the wall, sun on the step and green May light outside. The grandmother, silver bob and plum cardigan, rides the rabbit; the boy, brown curls and a light blue jumper, comes up to her shoulder where she sits.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; the numbers are story poses, and the loop is shown from pose 11 on, when both are riding). 1-5: the carousel stands half lit. The boy, a finger at his chin, looks at the rabbit and the horse, then at the ostrich. His grandmother has not waited for him: she sits on the rabbit and holds the pole. 5-8: the lamps come on row by row, each in three slow steps, and he climbs onto the ostrich: a foot on the rest and both hands on the pole, then a leg over its back. 9-21: the house begins to go round behind them, rabbit and ostrich rise and fall against each other, she waves when she is up, he waves when he is up. 22-24: the turn has run out and he gets down the same way. 25-0: he holds out a hand to help her off; she closes both hands round the pole and shakes her head, twice to each side, while the lamps go down. She stays for another.

How the loop closes. Because she stayed, she is already sitting there when he starts to choose again: the end is the reason for the beginning. The house has gone round exactly once (52 columns), so the open door stands where it stood, the animals have come down as many rows as they went up, and the rows of lamps have gone down one after another to the one that stays lit.

The face. The light text pair stands on the dark house above the rim, which is a flat quiet wall with no lamp; the rim with its lamps starts under the date, and the two riders keep the size they have on the art version. The art version lifts the platform by six rows and shows the painted board over the rim, two more rows of lamps and the lamps on the far side.

Facts, each from a page that was read. National Park Service, Glen Echo Park, pages on the Dentzel carousel: installed in 1921 in a twelve-sided canopy building (another page of the same service calls it octagonal); 40 horses, 4 rabbits, 4 ostriches, a giraffe, a deer, a lion and a tiger in three rings; more than 1,000 lights; a platform 48 feet across that makes about 5 turns a minute; a Wurlitzer band organ from 1926. Glen Echo Park Partnership for Arts and Culture, carousel page and fact sheet: 52 animals and two chariots; the season of 2026 began on 2 May and that of 2027 is to begin on 1 May. Pennsylvania Academy of the Fine Arts, catalogue of its museum: an outside-row carousel horse of about 1912 from a Philadelphia workshop is 57 inches high and 59 long. National Park Service: on 30 June 1960 Black and white protesters sat down together on this carousel against the park's segregation, five of them were arrested, and in 1961 the park opened to everyone.

Sizes, at 11.5 px to the metre. Horse 18 rows and 17 columns, life 16.7 and 17.2; rabbit 18 rows with its ears, 13 to the crown; ostrich 19 rows. The grandmother would stand 20 rows (1.7 m), the boy stands 15 (1.3 m). Five and a half metres of the platform are in the picture out of 14.6, so its curve is one row deep.

Where it departs from them. A lamp every second column is a lamp every 17 cm. The outer ring here has a rabbit and an ostrich among its horses and nobody else is on board. One turn takes 3.6 seconds where the real one takes 12, or a short loop could not hold a ride. The animals are our own carving and copy no figure of the carousel; the painted board carries plain ovals, no mirror and no picture. The band organ is only in the tune.

Set here: `rim` and `platform` with a shallow bow, `UP` as a table of rows on the pole, `LIT` as a table per row of lamps.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'glen-echo-carousel'
FRAMES, SPEED = 48, 200
META = {"title": "First Ride of the Year", "category": "creative",
        "description": "May, and the doors of the old round carousel house at Glen Echo in Maryland are open again. A small boy cannot decide between the rabbit, the ostrich and the horse. His grandmother decided long ago: she is up on the rabbit. The little lamps come on row by row, he scrambles onto the ostrich beside her, and up and down they go, waving in turn. When it stops he holds out a hand to help her down. She shakes her head. One more. "
                       "#maryland #glenecho #carousel #grandmother #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'md_marshgreen': pk.make_ramp(['#1E2E2C', '#3E5A40', '#6C8C4C', '#9CB45E', '#CCD48C', '#F2F0C8']),
    'md_carousel': pk.make_ramp(['#24101C', '#54202A', '#9A4A30', '#DE8E40', '#FFD074', '#FFFAE2']),
    'md_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'md_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'md_cheekorange': pk.make_ramp(['#6A2A14', '#B4500E', '#EE8414', '#FFB040', '#FFD890', '#FFF4D8']),
    'md_brass': pk.make_ramp(['#32201C', '#745018', '#B88A20', '#E8C244', '#FFEA96', '#FFFCE4']),
    'md_driftsand': pk.make_ramp(['#443E68', '#7A6A86', '#B49A94', '#DEC2A0', '#F8E2B8', '#FFF8E2']),
    'md_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'md_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'md_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'md_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'md_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'md_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'md_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'md_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'md_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'md_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('md_carousel',)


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

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < N:
                        on[y, x] = True
        return on

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the plan, in the rows of the face version; the art version lifts the animals and has the rim much higher
FLOOR = 58                                                                   # the row the lowest feet reach when an animal is down; the platform begins two rows below
LIFT = {False: 0, True: 6}
RIM = {False: 27, True: 12}
OSTRICH, RABBIT, HORSE = 1, 26, 46                                           # the left end of each animal
START = 11                                                                   # the loop is shown from here on: both are riding


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- what happens, pose by pose. 25-0 she shakes her head at his hand while the lamps go down; 1-5 he cannot decide; 5-8 the lamps come on, row by row, and he climbs up; 9-21 the ride; 22-24 he gets down
#       how far each animal is up its pole, in rows
UP = {'rabbit': {0: 0, 10: 1, 12: 2, 14: 1, 16: 0, 18: 1, 20: 0},
      'ostrich': {0: 0, 13: 1, 15: 2, 17: 1, 19: 0},
      'horse': {0: 1, 11: 2, 13: 1, 15: 0, 17: 1, 19: 2, 21: 1}}
#       how far the house has gone round behind them, in columns; one whole turn is TURN
TURN = 52
ROUND = {0: 0, 10: 3, 11: 8, 12: 13, 13: 16, 14: 20, 15: 24, 16: 29, 17: 34, 18: 40, 19: 46, 20: 50, 21: 52}
#       the rows of lamps: 0 out, 1 full
LIT = ({0: 1}, {0: 0, 5: .5, 6: 1, 29: .5, 30: 0}, {0: 0, 6: .5, 7: 1, 28: .5, 29: 0}, {0: 0, 7: .5, 8: 1, 27: .5, 28: 0})
GLOW = {0: 0, 5: .25, 6: .5, 7: .75, 8: 1, 27: .75, 28: .5, 29: .25, 30: 0}
#       two poses are one beat of three frames, and a beat begins on an odd pose: each turn of her head holds for one
HER = {0: 'no right', 1: 'glad', 10: 'wave', 14: 'glad', 18: 'wave', 20: 'glad', 24: 'look', 25: 'no left', 27: 'no right', 29: 'no left', 31: 'no right'}
HIM = {0: 'hand', 1: 'stand', 2: 'right', 4: 'left', 6: 'go', 7: 'step', 8: 'over', 9: 'ride', 14: 'wave', 18: 'ride', 22: 'over', 23: 'step', 24: 'come', 25: 'hand'}


# ---- the house: a dark round wall with tall windows and one open door, green May light outside
BOW = np.round(2.4 * ((XX - 31.5) / 32) ** 2)                                # the rim is over our eyes and near us in the middle: it sinks toward both sides
SAG = np.round(1.2 * ((XX - 31.5) / 32) ** 2)                                # the platform lies under our eyes: it rises toward both sides


def house(T, p, art):
    rim, up = RIM[art], LIFT[art]
    y = YY + up
    glow = at_pose(GLOW, p)
    T.put(YY < 64, 'md_carousel', whole(np.interp(YY, (0, 12, 25), (.4, 1.0, 2.0)), 4))
    low = YY > rim + 4
    T.put(low, 'md_carousel', whole(np.interp(y, (22, 31, 36, 44, 52, 60), (2.6, 3.4, 3.7, 3.2, 2.8, 2.5)) + .5 * glow, 4))
    s = (XX + at_pose(ROUND, p)) % TURN
    for x0, w, door in ((17, 8, True), (44, 7, False)):
        top, foot = (36 - up, 60) if door else (39 - up, 53)
        u = (s - x0 + 8) % TURN - 8
        side = 3 if door else 1
        T.put(low & (u >= -side) & (u < w + side) & (y >= top - 1) & (y <= foot), 'md_carousel', 2.4)
        on = low & (u >= 0) & (u < w) & (y >= top) & (y < foot)
        tree = y < top + np.interp(u, (0, 1, 2, 3, 4, 5, 6, 7, 8), (9, 8, 8, 6, 5, 6, 6, 8, 7))
        T.put(on, 'md_marshgreen', np.where(tree, np.where(vn(u / 1.7, y / 1.5, 1.0, 5) > .5, 2.4, 3.0), np.where(y < foot - 9 + (u > 2) - (u > 5), 3.6, 4.4) if door else np.where(y < top + 12 + (u > 3) - (u > 6), 4.4, 3.6)))
        if not door:
            T.put(on & (u == 3), 'md_carousel', 2.4)
            continue
        T.put(on & (y >= foot - 3 + (np.abs(u - 3.5) > 3)), 'md_honeywood', 7.6)                  # the sunlit step and the path
        leaf = low & (((u >= -2) & (u < 0)) | ((u >= w) & (u < w + 2))) & (y >= top) & (y < foot)      # both leaves stand open, folded back against the wall
        T.put(leaf & ((y > top) | (np.abs(u - 3.5) < 5)), 'md_honeywood', np.where(y < top + 11, 3.5, 3.0))
        T.put(leaf & ((u == -2) | (u == w + 1)) & (y >= top + 13) & (y < top + 21), 'md_honeywood', 2.0)


def lamps(T, row, at, v, bow=1):
    T.put((YY == row + BOW * bow) & (XX % 2 == at), 'md_carousel', 5.2 + 4.4 * v)


def rim(T, p, art):
    r = RIM[art]
    y = YY - BOW
    T.put((y >= r) & (y <= r + 4), 'md_carousel', 3.0)
    T.put(y == r, 'md_brass', 4.4)
    T.put(y == r + 4, 'md_brass', 3.0)
    lamps(T, r + 3, 0, at_pose(LIT[0], p))
    lamps(T, r + 1, 1, at_pose(LIT[1], p))
    for x in POLE.values():                                                  # no lamp right above a pole or beside it: lamp, rim and pole would make a cross
        T.dot(x, r + 4 + BOW[0, x], 'md_carousel', 2.4)
    if art:                                                                  # above it a painted board between two more rows
        T.put((y >= r - 9) & (y < r), 'md_paint_red', 2.6)
        T.put(y == r - 9, 'md_brass', 4.4)
        T.put((y >= r - 6) & (y <= r - 3) & (np.abs((XX - 31.5) % 13 - 6) < 4.6 - 1.0 * ((y == r - 6) | (y == r - 3))), 'md_cloth_teal', np.where(y < r - 4, 3.0, 2.4))
        lamps(T, r - 1, 0, at_pose(LIT[2], p))
        lamps(T, r - 8, 1, at_pose(LIT[3], p))
        T.put((YY >= r + 8 - SAG) & (YY <= r + 10 - SAG), 'md_carousel', 2.4)         # the ring of lamps on the far side, seen under the roof: it bends the other way
        T.put((YY == r + 9 - SAG) & (XX % 2 == 1) & np.all([np.abs(XX - x) > 1 for x in POLE.values()], axis=0), 'md_carousel', 4.6 + 3.4 * at_pose(LIT[1], p))


def platform(T, p, art):
    y = YY + LIFT[art] + SAG
    T.put(y >= 60, 'md_honeywood', 4.4)
    T.put(y == 61, 'md_brass', 3.0)
    T.put(y >= 62, 'md_paint_red', 2.6)
    if art:
        T.put(y == 65, 'md_brass', 3.0)
        T.put(y >= 66, 'md_carousel', 2.2)


# ---- the animals: our own carving, plain, a saddle each
PAINT = {'w': ('md_paint_cream', 8.0), 'W': ('md_paint_cream', 6.0), 'p': ('md_coral', 7.0), 'k': ('md_hair', .6), 't': ('md_cloth_teal', 4.0), 'T': ('md_cloth_teal', 2.6),
         'd': ('md_hair', 1.8), 'D': ('md_hair', 1.0), 'c': ('md_paint_cream', 8.6), 'C': ('md_paint_cream', 6.6), 'n': ('md_driftsand', 6.0), 'N': ('md_driftsand', 4.6), 'b': ('md_cheekorange', 6.0), 'r': ('md_paint_red', 4.6), 'h': ('md_steel', 5.4), 'H': ('md_steel', 4.0), 'm': ('md_paint_cream', 8.4), 'M': ('md_paint_cream', 6.4), 'g': ('md_cloth_green', 5.0), 'G': ('md_cloth_green', 3.4), 'o': ('md_hair', 1.4)}
ANIMAL = {
    'rabbit': ['............ww....', '............wpw...', '............Wpw...', '............Wwpw..', '.............Wwww.', '............wwwwww', '............wwwkww', '...........wwwwwwp', '..........wwwwwww.',
               '...wwwttttwwwwWW..', '..wwwwttttwwwwww..', '.WwwwwTttTwwwwwW..', 'cc.wwwwTTwwwwwWw..', 'cc.wwwwwwwwwwWWww.', '..wwwwW..WW..WWwww', '..wwwW.........WWw', '.wwwW.............', 'wwW...............'],
    'ostrich': ['.............nnn.', '.............nknbb', '.............nnn..', '.............nN...', '.............nN...', '............nN....', '............nN....', '............nN....', '.cc.........nN....',
                'cccc.ddrrrddnN....', '.CcccddrrrdddN....', 'ccccddddrdddd.....', '.CC.dccdddddD.....', '....ccccdddD......', '......nN.DnN......', '......nN..nN......', '.....nN....nN.....', '.....nN.....N.....', '....nnn.....nnn...'],
    'horse': ['.............h...', '...........mmhh..', '..........mmhhkh.', '..........mmhhhhh', '.........mmhhhhhH', '.........mmhhh.HH', '........mmhhhH...', 'mm.hh.gghhhhhh...',
              'm.hhhggggghhhhh..', 'm.hhhggggGhhhhh..', 'mMhhhhGGGhhhhhH..', '.MhhhhhhhhhhHH...', '.MhhhH...hhhhh...', '..hhH....hh..hh..', '.hhH.....hh...h..', '.hH.......hh..H..', '.h.........h.....', '.oo........oo....']}
POLE = {'ostrich': OSTRICH + 10, 'rabbit': RABBIT + 10, 'horse': HORSE + 7}
AT = {'ostrich': OSTRICH, 'rabbit': RABBIT, 'horse': HORSE}


def pole(T, a, art):
    x = POLE[a]
    T.put((XX == x) & (YY > RIM[art] + 4 + BOW) & (YY + LIFT[art] < 60), 'md_brass', 6.4)
    T.put((XX == x) & (YY + LIFT[art] >= FLOOR - 6) & (YY + LIFT[art] < 60), 'md_brass', 3.6)


def animal(T, a, p, art):
    T.sprite(ANIMAL[a], AT[a], FLOOR - LIFT[art] - at_pose(UP[a], p), PAINT)


# ---- the two
SKIN, SMILE = ('md_skinwheat', 5.6), ('md_skinwheat', 4.0)
WEAR = {'s': SKIN, 'q': SMILE, 'm': ('md_skinwheat', 5.0), 'L': ('md_hair', 10.0), 'e': ('md_hair', .8), 'a': ('md_hair', 9.0), 'A': ('md_hair', 8.2), 'z': ('md_cloth_plum', 5.4), 'u': ('md_cloth_plum', 4.4), 'U': ('md_cloth_plum', 3.2), 'l': ('md_paint_cream', 8.0),
        'j': ('md_shirtblue', 6.0), 'J': ('md_shirtblue', 4.6), 'c': ('md_hair', 3.0), 'C': ('md_hair', 1.8), 'i': ('md_denim', 5.0), 'I': ('md_denim', 3.6), 'f': ('md_steel', 5.0), 'x': ('md_cloth_teal', 5.0), 'y': ('md_cloth_teal', 3.4), 'X': ('md_paint_red', 4.4)}


def joint(a, c, bone, side):
    """The elbow between shoulder a and hand c, both bones `bone` long, on the given side of the line. Out of reach is an error, never a longer arm."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + .01:
        raise ValueError(f'arm out of reach: {d:.1f} for {2 * bone:.1f}')
    h = np.sqrt(max(0.0, bone * bone - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def strip(T, a, b, w, name, step):
    """A limb from a to b, w pixels wide."""
    t = np.clip(((XX - a[0]) * (b[0] - a[0]) + (YY - a[1]) * (b[1] - a[1])) / ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2), 0, 1)
    T.put(np.hypot(XX - a[0] - t * (b[0] - a[0]), YY - a[1] - t * (b[1] - a[1])) < w / 2.0, name, step)


ARMS = {}                                                                    # (who, which, pose) -> shoulder, elbow, hand: read by the check sheets


def arm(T, key, sh, hand, bone, side, w, col, edge=None):
    el = joint(sh, hand, bone, side)
    ARMS[key] = (sh, el, hand, bone)
    if edge:
        strip(T, (el[0], el[1] + 1.0), (hand[0], hand[1] + 1.0), w, *edge)
    strip(T, sh, el, w, *col)
    strip(T, el, hand, w, *col)
    x, y = int(np.floor(hand[0])), int(np.floor(hand[1]))
    T.put((XX >= x) & (XX <= x + 1) & (YY >= y) & (YY <= y + 1), *SKIN)


FACE = {'mid': ['..aaaa..', '.aaLLaa.', 'aaassLaa', 'asessesa', 'assssssa', 'asqssqsa', 'aasqqsaa', '.AssssA.'],
        'left': ['..aaaa..', '.aaLLaa.', 'aaassLaa', 'aessesaa', 'asssssaa', 'aqssqsaa', 'aaqqssaA', '.AsssAA.']}
FACE['right'] = [r[::-1] for r in FACE['left']]
FACE['right'][2] = FACE['left'][2]                                           # the light strand stays on its side of the parting


BOY = ['..ccc.', 'ccccc.', 'cCses.', 'Ccssss', '.csms.', '..sss.', '..ss..']


def grandmother(T, p, art):
    st = at_pose(HER, p)
    x, y = RABBIT + 1, FLOOR - LIFT[art] - at_pose(UP['rabbit'], p)
    # legs astride, one seen: the foot on the rest
    strip(T, (x + 4.0, y - 8.0), (x + 7.4, y - 6.4), 2.8, *WEAR['f'])
    strip(T, (x + 7.2, y - 6.0), (x + 6.4, y - 3.0), 2.2, *WEAR['f'])
    T.sprite(['XXX'], x + 6, y - 1, WEAR)
    T.sprite(['..uulu..', '.uuuluu.', '.uuuluu.', '.uuuluu.', '.uuuuuu.', '.UuuuuU.'], x, y - 9, WEAR)
    T.sprite(['ss'], x + 3, y - 15, WEAR)
    turn = {'glad': 'mid', 'no right': 'right'}.get(st, 'left')
    T.sprite(FACE[turn], x + {'no left': -1, 'no right': 1}.get(st, 0), y - 16, WEAR)
    if st[:2] == 'no':                                                       # both hands round the pole: she stays
        arm(T, ('she', 'far', p), (x + 4.5, y - 13.0), (x + 9.0, y - 15.0), 3.6, 1, 2.0, WEAR['u'])
    arm(T, ('she', 'near', p), (x + 5.5, y - 13.0), (x + 9.0, y - 12.0), 3.6, 1, 2.0, WEAR['z'], WEAR['U'])
    if st == 'wave':
        arm(T, ('she', 'far', p), (x + 1.5, y - 13.0), (x - 2.6, y - 17.4 - p % 2), 3.6, -1, 2.0, WEAR['u'])


def boy(T, p, art):
    st = at_pose(HIM, p)
    x, y = OSTRICH + 3, FLOOR - LIFT[art] - at_pose(UP['ostrich'], p)
    if st in ('ride', 'wave'):
        strip(T, (x + 2.0, y - 9.0), (x + 5.2, y - 7.4), 2.4, *WEAR['i'])
        strip(T, (x + 5.0, y - 7.0), (x + 4.6, y - 4.0), 2.0, *WEAR['i'])
        T.sprite(['xxx'], x + 4, y - 3, WEAR)
        T.sprite(['..jjj.', '.jjjj.', '.jjjj.', '.jjjj.', '.JJJJ.'], x, y - 9, WEAR)
        T.sprite(BOY, x, y - 13, WEAR)
        arm(T, ('he', 'near', p), (x + 3.5, y - 12.0), (x + 6.0, y - 11.0), 2.8, 1, 1.8, WEAR['j'], WEAR['J'])
        if st == 'wave':                                                     # the forearm goes up beside his hair, one clear column between
            arm(T, ('he', 'far', p), (x + .2, y - 12.5), (x - 2.4, y - 16.0 - .6 * (p % 2)), 2.8, -1, 1.8, WEAR['j'])
        return
    if st == 'over':                                                         # the near foot on the rest, the other leg over its back, chest forward
        strip(T, (x + 3.0, y - 9.0), (x - .6, y - 10.4), 2.0, *WEAR['I'])
        T.sprite(['y', 'y'], x - 2, y - 10, WEAR)
        strip(T, (x + 3.6, y - 8.6), (x + 4.8, y - 4.0), 2.2, *WEAR['i'])
        T.sprite(['xxx'], x + 4, y - 3, WEAR)
        T.sprite(['...jjj.', '..jjjj.', '.jjjj..', '.jjjj..', '.JJJJ..'], x, y - 9, WEAR)
        T.sprite(BOY, x + 1, y - 13, WEAR)
        arm(T, ('he', 'near', p), (x + 4.0, y - 12.0), (x + 6.0, y - 10.0), 2.8, 1, 1.8, WEAR['j'])
        return
    if st == 'step':                                                         # beside the bird: one foot on the rest, the other just off the platform, both hands on the pole
        y = 55 - LIFT[art]
        strip(T, (x + 1.6, y - 3.6), (x + .2, y + 1.0), 1.9, *WEAR['I'])
        T.sprite(['yy'], x - 1, y + 2, WEAR)
        strip(T, (x + 3.0, y - 3.4), (x + 5.0, y - 1.0), 2.0, *WEAR['i'])
        T.sprite(['xxx'], x + 4, y, WEAR)
        T.sprite(['.jjj.', 'jjjjj', 'jjjjj', '.JJJ.'], x, y - 4, WEAR)
        T.sprite(BOY, x, y - 8, WEAR)
        arm(T, ('he', 'far', p), (x + 3.4, y - 6.0), (x + 6.0, y - 8.0), 2.8, 1, 1.8, WEAR['j'])
        arm(T, ('he', 'near', p), (x + 2.5, y - 6.0), (x + 6.0, y - 5.0), 2.8, 1, 1.8, WEAR['j'], WEAR['J'])
        return
    x, y = {'go': 16, 'come': 16}.get(st, 18), 59 - LIFT[art]
    left = st in ('left', 'go')
    f = (lambda rows: [r[::-1] for r in rows]) if left else (lambda rows: rows)
    d = -1 if left else 1
    T.sprite(f(['.jjj..', 'jjjjj.', 'jjjjj.', '.JJJ..', '.iIi..', '.iIi..', '.iIi..', '.yyxx.']), x, y, WEAR)
    T.sprite(f(BOY), x, y - 8, WEAR)
    c = x + 2.5
    reach = {'right': (3.4, -7.4), 'left': (3.4, -7.4), 'go': (4.0, -8.0), 'come': (3.9, -6.8), 'stand': (3.9, -6.8), 'hand': (5.0, -8.4)}[st]
    arm(T, ('he', 'near', p), (c, y - 6.0), (c + d * reach[0], y + reach[1]), 2.8, d, 1.8, WEAR['j'], WEAR['J'] if st in ('go', 'hand') else None)
    if st in ('right', 'left'):                                              # one finger at the chin
        T.dot(np.floor(c + d * 3.4) + (d < 0), y - 9, *SKIN)


def scene(p, art):
    p = (p + START) % BEATS
    T = Tones()
    house(T, p, art)
    platform(T, p, art)
    rim(T, p, art)
    for a in ANIMAL:
        pole(T, a, art)
    for a in ANIMAL:
        animal(T, a, p, art)
    grandmother(T, p, art)
    boy(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the first ride of the year')


if __name__ == '__main__':
    skies = {'under the carousel roof': [(y, pk.shade('md_carousel', s)) for y, s in ((0, .4), (12, 1.0), (24, 1.9))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
