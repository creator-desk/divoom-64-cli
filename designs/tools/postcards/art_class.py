"""art-class: one of the Back to School series, for 1 September 2027. Three pupils at easels paint a bowl of fruit that their teacher absent-mindedly eats; every sheet is painted over to match, until all three show an empty bowl. For a 64x64 LED panel.

The picture. A bright art room of our own day, a tall window with treetops above a slate-blue wall and a grey floor, a trolley with pots. In the middle a low table under an orange cloth with a pale hem, and on it a blue bowl with a red apple, purple grapes and a green pear. Round it in a half circle three easels with large sheets turned to us, and on each the same bowl with the same three fruits in the same places. The pupils are about 13: a girl with dark brown skin and a black puff of hair, yellow shirt and jeans; a girl with light brown skin and long black hair, coral shirt; a boy with fair skin and red hair, teal shirt, in a wheelchair, whose easel is set lower. The teacher is about forty-five: dark brown hair in a loose bun with a brush stuck through it, light brown skin, a striped shirt under a green apron, and stands beside the left end of the table in every pose, feet on the same spot, leaning over from the hips.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses), told from the full bowl. The teacher looks at the sheets, and the hand goes to the bowl by itself. It is the apple; the teacher nods at the painters while chewing, and the core goes on a white saucer. One pupil after another looks at the bowl, looks at the sheet, sighs with both shoulders up and lays a stroke of the paper's colour over the apple. Then the grapes, two or three at a time, held between the fingers before the apron while the teacher chews with a full cheek, until the bunch is gone; then the pear. At last there are three sheets with an empty bowl. The teacher sees them, one side and the other, and looks down at the bowl; the pupils turn round with their eyebrows up; the brushes lie on the ledges, and everybody laughs, the teacher with a hand at the cheek. The film opens in the middle of the first round: the teacher bites into the apple, two sheets have lost theirs or are losing it, and the third still shows it.

How the loop closes. The paper bag with its white folded edge has stood on the trolley from the start. The teacher sets it on the table beside the bowl, reaches in and brings out a pear, grapes and an apple, the far side of the bowl first; all three pupils paint each one back together, one pose after it lies in the bowl; the remains go into the empty bag and the bag back to its place. Nobody has learned anything, and the hand goes to the bowl.

The face. The clock and date stand on the sky in the window, dark on pale; nothing changes above row 28 between columns 10 and 54. In the art version the room stands seven rows higher and the trees run right across.

Facts, from pages and documents that were read, except where it says otherwise. Department for Education and Employment, Building Bulletin 89, Art Accommodation in Secondary Schools (for pupils of 11 to 16): work surfaces 700 mm high for sitting and 850 mm for standing; A1 folders, plan chests and drying racks as the usual large size; still lifes set up on tables and cupboards; easels, resource trolleys and drawing boards among the equipment. Pennsylvania State University, student project on an adjustable easel for an art room: the front bars were taken off the base so that a wheelchair's footplate and casters have room, and the height is set by the user or the instructor. A studio guide to still-life stands: a top of about 61 by 61 cm at mid-chest height, 132 cm in its author's case. From a school supplier's listing, seen in search results only: a wooden A-frame easel 174 cm high and 68 cm wide.

Sizes. About 10 px to the metre: the teacher is 20 px, the pupils 16 px or about 1.55 m at the back, and the easels 20 px. The table is 6 px, 0.6 m, a little lower than one for sitting, so that no fruit stands before a face. A sheet is 13 by 11 px where A1 on its side would be 8 by 6, the bowl is 11 px where a real one would be 3 to 4, and a fruit 4 px where it would be 1: the bowl and its pictures are what the joke is about, and they are drawn about three times life size.

Where it departs from life. Easels in a real room are turned to the painter and their backs to the bowl; here they are turned to us, as on a stage. Paint does not dry in half a second. Nobody here is a real person, the school is none in particular, and there is no lettering, no known painting and no crest.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'art-class'
FRAMES, SPEED = 48, 200
META = {"title": "Art Class", "category": "everyday",
        "description": "A light art room, three easels and one bowl of fruit. An apple goes missing, so everybody paints over the apple. Then the grapes. The teacher nods at all that careful work, reaches out and takes the pear. In the end there are three fine pictures of an empty bowl. "
                       "#school #art #painting #fruit #pixelart"}
# the clock and the date, dark on the pale north window
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    'bs_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'bs_slate': pk.make_ramp(['#161C30', '#28344E', '#42526E', '#68788E', '#98A6B2', '#D4DCDC']),
    'bs_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'bs_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'bs_shoveice': pk.make_ramp(['#123A66', '#2A6EA4', '#5CA6CC', '#9ED2E2', '#DAF0EE', '#FFFEF2']),
    'bs_vatred': pk.make_ramp(['#3C0C1C', '#7A1A22', '#B83428', '#E2624A', '#F8A48A', '#FFE4D6']),
    'bs_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'bs_awninglime': pk.make_ramp(['#184430', '#347434', '#74AC34', '#B6D84E', '#E6F294', '#FCFFDC']),
    'bs_bowlblue': pk.make_ramp(['#0A1240', '#162E84', '#2C5CC4', '#629CE8', '#AED6F6', '#F2FCFF']),
    'bs_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'bs_leafmorning': pk.make_ramp(['#1C4234', '#42703C', '#82A048', '#C2CA6E', '#F2E8A4', '#FFFBDE']),
    'bs_pearl': pk.make_ramp(['#56647E', '#7E8A9E', '#A4ACB8', '#C6C8CA', '#E2DED6', '#F8F0DE']),
    'bs_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'bs_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'bs_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'bs_awningsky': pk.make_ramp(['#143A68', '#1E6C9C', '#3AA4CC', '#84D0DE', '#C6ECE6', '#F4FEF6']),
    'bs_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'bs_boatplank': pk.make_ramp(['#4E2A24', '#8E5632', '#C88C4E', '#E8BC7C', '#F8E0B0', '#FFF8E2']),
    'bs_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'bs_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'bs_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'bs_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'bs_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'bs_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'bs_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'bs_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'bs_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'bs_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
    'bs_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'bs_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
})
# drawn in quarter steps
FINE = ('bs_slate', 'bs_leafmorning', 'bs_pearl',)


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

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


OPEN = 5
HANDLE = ('bs_cloth_teal', 6.4)          # of every brush
FL, WL = (2.9, 3.1), (3.7, 3.3)
WALL, FLOOR, WOOD, SKY = 'bs_slate', 'bs_greystone', 'bs_honeywood', 'bs_shoveice'
RED, PURPLE, GREEN, BLUE, PAPER = 'bs_vatred', 'bs_cloth_plum', 'bs_awninglime', 'bs_bowlblue', 'bs_paint_cream'
FRUIT = {'r': (RED, 4.4), 'R': (RED, 6), 'd': (RED, 3), 'p': (PURPLE, 3.4), 'P': (PURPLE, 6), 'q': (PURPLE, 2.2), 'g': (GREEN, 5.2), 'G': (GREEN, 7), 'h': (GREEN, 3.8),
         'k': (WOOD, 1.2), 'w': (PAPER, 9)}

#      the story, pose by pose. The teacher: what the arm does and with which fruit (0 apple, 1 grapes, 2 pear)
HERS = {0: ('rest', None), 1: ('take', 0), 2: ('hold', 0), 3: ('bite', 0), 6: ('drop', 0), 7: ('take', 1), 8: ('chew', 1), 9: ('take', 1), 10: ('chew', 1), 11: ('drop', 1),
        12: ('take', 2), 13: ('hold', 2), 14: ('bite', 2), 17: ('drop', 2), 18: ('rest', None), 21: ('cheek', None), 24: ('fetch', None), 25: ('dip', None), 26: ('give', 2), 27: ('dip', None), 28: ('give', 1), 29: ('give', 0), 30: ('dip', None), 31: ('fetch', None)}
HERLOOK = {0: 'c', 4: 'nod', 5: 'c', 6: 'nod', 7: 'c', 8: 'chew', 9: 'c', 10: 'chew', 11: 'c', 15: 'nod', 16: 'c', 18: 'brow', 19: 'left', 20: 'nod', 21: 'laugh', 24: 'c'}
#      when a fruit leaves the bowl and when it is back; of the grapes only a few are left from pose 8 on
GONE, BACK = (2, 10, 13), (30, 29, 27)
#      each pupil: when a fruit is painted over, when it is painted again, and what head and hand do in between
#      c: eyes on the canvas, b: on the bowl, sigh, brow: on the teacher with the eyebrows up, laugh; a number: the brush at that fruit
PUPILS = (
    {'over': (4, 11, 16), 'back': (31, 30, 28), 'do': {0: ('c', None), 2: ('b', None), 3: ('sigh', None), 4: ('c', 0), 6: ('c', None), 9: ('b', None), 10: ('sigh', None), 11: ('c', 1), 13: ('b', None), 15: ('sigh', None), 16: ('c', 2), 18: ('c', None), 19: ('brow', None),
                                                       21: ('laugh', None), 24: ('b', None), 28: ('c', 2), 29: ('c', None), 30: ('c', 1), 31: ('c', 0)}},
    {'over': (5, 12, 17), 'back': (31, 30, 28), 'do': {0: ('c', None), 3: ('b', None), 4: ('sigh', None), 5: ('c', 0), 7: ('c', None), 10: ('b', None), 11: ('sigh', None), 12: ('c', 1), 14: ('b', None), 16: ('sigh', None), 17: ('c', 2), 19: ('brow', None),
                                                       21: ('laugh', None), 24: ('b', None), 28: ('c', 2), 29: ('c', None), 30: ('c', 1), 31: ('c', 0)}},
    {'over': (8, 13, 15), 'back': (31, 30, 28), 'do': {0: ('c', None), 6: ('b', None), 7: ('sigh', None), 8: ('c', 0), 10: ('c', None), 12: ('sigh', None), 13: ('c', 1), 15: ('c', 2), 17: ('c', None), 19: ('brow', None),
                                                       21: ('laugh', None), 24: ('c', None), 28: ('c', 2), 29: ('c', None), 30: ('c', 1), 31: ('c', 0)}},
)


def room(T, art, up):
    """A tall north window with treetops at its sides, the slate-blue wall below its sill, a grey floor, jars on a shelf and a trolley."""
    sill, floor = 26 - up, 42 - up
    T.put(YY < sill, SKY, whole(np.interp(YY, (0, 27), (4.8, 5.4)), 4))
    for cx, cy, rx, ry in ((0, 18, 11, 18), (8, 26, 7, 8), (63, 16, 10, 19), (55, 26, 7, 7)) + (((20, 28, 12, 9), (40, 30, 14, 10)) if art else ()):
        r = np.hypot((XX - cx) / rx, (YY + up - cy) / ry) + .7 * (vn(XX, YY, 2.0, cx) - .5)
        T.put((r < 1) & (YY < sill), 'bs_leafmorning', whole(3.6 - 1.6 * (YY + up - cy) / ry + 2 * (vn(XX, YY, 1.6, cy) - .5), 1))
    leaf = T.isa('bs_leafmorning')
    alone = leaf & (sum(np.roll(leaf, d, a).astype(int) for d in (1, -1) for a in (0, 1)) < 2)
    T.put(alone & (YY < sill), SKY, whole(np.interp(YY, (0, 27), (4.8, 5.4)), 4))
    T.put((YY >= sill) & (YY < floor), WALL, whole(np.interp(YY, (sill, floor), WL), 4))
    T.put((YY >= sill - 1) & (YY < sill + 1), 'bs_pearl', np.where(YY < sill, 7.4, 5))
    T.put(np.isin(XX, (5, 58)) & (YY < sill - 1), 'bs_pearl', 7.4)
    T.put(YY < 3, WALL, 3.2)
    T.put(YY == 3, 'bs_pearl', 5)
    T.put(YY >= floor, FLOOR, whole(np.interp(YY, (floor, 63), FL), 4))
    T.put(YY == floor, WALL, 2.0)
    # jars of brushes and paint on a shelf between two pupils
    y = 37 - up
    T.sprite(['.o..w..y..', '.o.lw.ay..', 'jjj.aa.bbb', 'jjj.aa.bbb', 'fffffffffff'], 21, y, {'o': (WOOD, 6), 'w': (PAPER, 8), 'y': ('bs_cloth_yellow', 6), 'l': (WOOD, 5), 'j': ('bs_cloth_white', 6), 'a': ('bs_tangerine', 5.4), 'b': ('bs_cloth_teal', 6), 'f': (WOOD, 5)})


def trolley(T, foot):
    """A low trolley with pots of paint; the paper bag stands on its right end."""
    T.sprite(['...o..........', '.y.ob.........', 'yyybbb........', 'yyybbb........', 'tttttttttttttt', 'F............F', 'F.PPPPPPPP...F', 'F.PPPPPPPP...F', 'tttttttttttttF', 'k............k'], 0, foot, {
        'o': (WOOD, 7), 'y': ('bs_cloth_yellow', 6.4), 'b': ('bs_awningsky', 4.6), 't': (WOOD, 6), 'F': (WOOD, 4), 'P': (PAPER, 7.4), 'k': ('bs_hair', 2)})


BAG = ['.ddd.', 'wwwww', 'KkKkd', 'kkkkd', 'Kkkkd', 'kkkkd', 'kkkkd']      # a white folded edge at the top
OPENBAG = ['..gG', 'wwww', 'kkkd', 'Kkkd', 'kkkd']      # as it stands on the table, and a leaf looks out
KRAFT = {'k': ('bs_boatplank', 6.6), 'K': ('bs_boatplank', 7.6), 'd': ('bs_boatplank', 5.2), 'w': ('bs_pearl', 9), 'g': (GREEN, 4), 'G': (GREEN, 5.4)}


def easel(T, x, y, foot):
    """A sheet of 13 by 11 on a board: two legs in front, the third behind, a ledge."""
    c = x + 6
    for r in range(y + 11, foot + 1):
        T.dot(c, r, WOOD, 3) if r < foot - 1 else None
        d = round((r - y - 11) * .34)
        T.dot(x + 2 - d, r, WOOD, 6)
        T.dot(x + 10 + d, r, WOOD, 5)
    for r in (y - 2, y - 1):
        T.dot(c, r, WOOD, 5)
    T.put((XX >= x) & (XX < x + 13) & (YY >= y) & (YY < y + 11), PAPER, np.where(YY > y + 6, 6.2, 8.0))
    T.put((XX >= x) & (XX < x + 13) & (YY == y + 11), WOOD, 6.4)


SMALL = (['.k.', 'rRr', 'rrd'], ['.h..', 'PpPp', '.PpP', '..P.'], ['.h.', 'gGg', 'ggh'])


def picture(T, x, y, there, right):
    """The bowl as painted. there: how much of each fruit is on the sheet, 1 all, .5 half under a stroke, 0 gone but still wet, -1 gone.
    right: the painter stands at the right, and the stroke begins there."""
    T.sprite(['bBbbbbbbb', '.bbbbbbb.', '..bbbbb..'], x + 2, y + 8, {'b': (BLUE, 4), 'B': (BLUE, 6)})
    T.put((XX > x + 2) & (XX < x + 10) & (YY == y + 5), BLUE, 1.6)
    for i in (0, 2, 1):                          # the grapes last: they lie over the rim, before the others
        a, fx = there[i], x + 2 + 3 * i
        if a > 0:
            rows = SMALL[i]
            if i == 1 and a == .5:
                rows = [q[:2] + '..' if right else '..' + q[2:] for q in rows]
            T.sprite(rows, fx - (i == 1), y + 5 + 2 * (i == 1), FRUIT)
        if a in (.5, 0):
            for j in range(2):
                for k in range(3 if a == 0 else 2):
                    T.dot(fx + (2 - k if right else k), y + 3 + j, PAPER, 9.6)


def path(a, c, n, elbow=0):
    """The n pixels of an arm from shoulder a to hand c, each sharing an edge with the next; what is too long hangs at the elbow.
    elbow: the upper arm hangs so many pixels down along the body, and the forearm rises from there to the hand in steps of one."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    spare = n - 1 - abs(dx) - abs(dy)
    if spare < 0 or spare % 2 or elbow and (elbow < dy or elbow + abs(dx) + elbow - dy != n - 1):
        raise ValueError(f'an arm of {n} pixels does not end at {c} from {a}')
    s = 1 if dx > 0 else -1
    low, high = spare // 2 + max(dy, 0), spare // 2 + max(-dy, 0)
    out = [a]
    way = [(0, 1)] * low
    if elbow:
        for k in range(1, abs(dx) + 1):         # the hand itself lies level
            way += [(0, -1)] * (abs(dx) - high <= k < abs(dx)) + [(s, 0)]
    else:
        way += [(s, 0)] * (abs(dx) - (high > 0)) + [(0, -1)] * high + [(s, 0)] * (high > 0 and dx != 0)
    for i, j in way:
        out.append((out[-1][0] + i, out[-1][1] + j))
    return out


def arm(T, a, w, bare, thumb):
    for i, (x, y) in enumerate(a):
        T.dot(x, y, *w['u' if i < len(a) - bare else 's'])
    T.dot(a[-1][0] + thumb[0], a[-1][1] + thumb[1], *w['s'])


# ---- pupils: heads in profile facing left, six rows
HEADS = (
    ['..hhhh.', '.hhhhhh', '.sshhhh', '.seshhh', 'nsssh..', '.smss..', '..ss...'],
    ['..hhhh.', '.hhhhhh', '.sshhhh', '.seshhh', 'nssshhh', '.smss.h', '..ss..h'],
    ['..hhhh.', '.hhhhh.', '.sshhh.', '.sessh.', 'nsssh..', '.smss..', '..ss...'],
)
INK = (
    {'h': ('bs_hair', .8), 's': ('bs_skincoffee', 5.4), 'b': ('bs_skincoffee', 3.4), 'L': ('bs_coral', 6.4), 'n': ('bs_skincoffee', 5.2), 'm': ('bs_skincoffee', 3.6), 'e': ('bs_hair', 0), 'c': ('bs_cloth_yellow', 6.4), 'C': ('bs_cloth_yellow', 5), 'u': ('bs_cloth_yellow', 4.6), 't': ('bs_denim', 4), 'T': ('bs_denim', 3), 'k': ('bs_hair', 9)},
    {'h': ('bs_hair', 2), 's': ('bs_skinwheat', 6.4), 'b': ('bs_skinwheat', 4), 'L': ('bs_coral', 5.4), 'n': ('bs_skinwheat', 6.2), 'm': ('bs_skinwheat', 4.4), 'e': ('bs_hair', 0), 'c': ('bs_coral', 6), 'C': ('bs_coral', 5), 'u': ('bs_coral', 4.4), 't': ('bs_cloth_white', 6), 'T': ('bs_cloth_white', 5), 'k': ('bs_hair', 2)},
    {'h': ('bs_ginger', 4), 's': ('bs_skinlight', 6.8), 'b': ('bs_skinlight', 3.8), 'L': ('bs_coral', 5), 'n': ('bs_skinlight', 6.6), 'm': ('bs_skinlight', 4.8), 'e': ('bs_hair', 0), 'c': ('bs_cloth_teal', 5.4), 'C': ('bs_cloth_teal', 4.4), 'u': ('bs_cloth_teal', 3.6), 't': ('bs_slate', 3), 'T': ('bs_slate', 2), 'k': ('bs_hair', 9)},
)
BODY = ['.ccC.', 'cccCC', 'cccCC', 'cccCC', 'cccCC', 'ttTT.', 'ttTT.', 'tt.TT', 'tt.TT', 'kk.kk']


def pupil(T, i, s, sheet, foot):
    me = PUPILS[i]
    look, at = at_pose(me['do'], s)
    w = INK[i]
    f = 1 if i == 0 else -1                                          # the first faces left, the others right
    x = {0: sheet[0] + 13, 1: sheet[0] - 6, 2: sheet[0] - 7}[i]      # the column of the body's left side
    hop = int(look == 'laugh' and s % 2)
    if i == 2:
        chair(T, x - 2, foot)
        T.sprite(['.ccC.', 'cccCC', 'cccCC', 'cccCC', 'cccCC'], x, foot - 5, w, flip=True)
        T.sprite(['tttttt', 'TTTTTt', '....Tt', '....Tt', '....kkk'], x + 1, foot - 1, w)
        top = foot - 10
    else:
        T.sprite(BODY, x, foot, w, flip=f < 0)
        top = foot - 10
    away = look in ('b', 'brow', 'laugh')
    rows = HEADS[i]
    if look == 'laugh':
        rows = [q.replace('.sms', '.sLL') for q in rows]
    if look == 'brow':
        rows = [q.replace('.ssh', '.bbh') for q in rows]
    T.sprite(rows + rows[-1:] * hop, x - 1, top + (look == 'sigh'), w, flip=(f < 0) != away)
    if look in ('sigh', 'laugh'):
        for c in (0, 4):
            T.dot(x + c, top + 1, *w['c'])
    sh = (x + 2, top + 2)
    if at is None:
        hand = (sh[0] - 4 * f, sh[1] + 2) if look == 'laugh' and i < 2 else (sh[0] + 5, sh[1] + 1) if look == 'laugh' else (sh[0] - 5, sh[1] + 1) if i == 0 else (sh[0] + 4, sh[1])      # in the laugh it holds on to the ledge
    else:
        tx, ty = sheet[0] + 2 + 3 * at + 2 * (f > 0), sheet[1] + 4      # the side of the fruit that is nearer to the painter
        reach = min(6, max(4, (sh[0] - tx) * f - 6))
        hand = (sh[0] - reach * f, sh[1] - reach % 2)
    a = path(sh, hand, 7)
    # the brush is seven pixels long, and what does not reach out of the hand shows behind it
    if at is None:
        stick = [(hand[0] - max(0, k // 2) * f, hand[1] - k) for k in range(5, -2, -1)]
    else:
        dx, dy = tx - hand[0], ty - hand[1]
        n = max(abs(dx), abs(dy))
        if n > 7:
            raise ValueError(f'a brush of 7 pixels does not reach {tx, ty} from {hand}')
        stick = [(round(hand[0] + dx * k / n), round(hand[1] + dy * k / n)) for k in range(n, n - 7, -1)]
    left = i == 0 and at is None and look != 'laugh'
    if left:                      # it slants across the bowl, clear of the fruit
        stick = [(hand[0] - k, hand[1] - k) for k in range(5, -2, -1)]
    down = look in ('brow', 'laugh')
    if down:                      # nobody paints now: the brush lies on the ledge and the hand is empty
        stick = [(sheet[0] + 6 - (k - 2) * f, sheet[1] + 10) for k in range(6, -1, -1)]
    for q in stick:
        T.dot(*q, *HANDLE)
    T.dot(*stick[0], *((PAPER, 9.6) if down else (BLUE, 7) if at is None else (PAPER, 9.6) if s < 20 else FRUIT['rPG'[at]]))
    if left:                      # two by two pixels of hand
        arm(T, a, w, 2, (0, -1))
        T.dot(hand[0] + 1, hand[1] - 1, *w['s'])
    else:
        arm(T, a, w, 3, (0, 1))


def chair(T, x, foot):
    r = np.hypot(XX - (x + 3.5), YY - (foot - 3.5))
    T.put((r < 4.2) & (r > 2.9), 'bs_steel', 5.4)
    T.put(r < .8, 'bs_steel', 8)
    for k in range(4):
        T.dot(x, foot - 8 - k, 'bs_steel', 2)


# ---- the teacher and the bowl
WHOLE = (['.kh.', 'rRrr', 'rrrd', '.dd.'], ['..g..', 'PpPp.', '.PpPp', '..Pp.'], ['..k.', '.gG.', '.gg.', 'gGgh', 'gghh'])
HALF = ['.g..', 'PpP.', '.Pp.']                         # the bunch when most of it is eaten
#      in the hand: the pear lies on its thick end, the thin one toward the mouth
HELD = (['.kh.', 'rRrr', 'rrrd', '.dd.'], None, ['gG..', 'gggg', '.gGh', '..gh'])
BIT = (['.kh.', 'wwRr', '.wwr', '.rrd'], None, ['.w..', 'wwgg', '.gGh', '..gh'])
CORE = {'w': (PAPER, 7.6), 'k': (WOOD, 1.6)}


def stand(T, x, foot, there, few, cores):
    """A low table under a cloth, and the bowl on it. x: the bowl's left side. few: most of the grapes are gone."""
    y = foot - 6
    on = (XX >= x - 3) & (XX <= x + 11) & (YY >= y) & (YY <= foot)
    fold = np.isin(XX - x, (-3, 1, 6, 9)) & (YY > y + 1)
    T.put(on, 'bs_cloth_rust', whole(6.2 - 1.0 * fold + .6 * (np.isin(XX - x, (-1, 3, 7, 11)) & (YY > y + 1)), 2))
    T.put(on & (YY == y), 'bs_cloth_rust', 7.8)
    T.put(on & (YY == foot - 1), 'bs_paint_cream', np.where(fold, 5, 6.6))
    for i, a in enumerate(there):
        if a and i != 1:
            T.sprite(WHOLE[i], x + (0, 4, 7)[i], y - 4, FRUIT)
    T.put((XX > x) & (XX < x + 10) & (YY == y - 4) & ~(T.isa(RED, GREEN) & (T.step > 2)), BLUE, 1.6)
    T.sprite(['bBbbbbbbbbb', '.bbbbbbbbc.', '..bbbbbcc..'], x, y - 1, {'b': (BLUE, 4), 'B': (BLUE, 6), 'c': (BLUE, 3)})
    if there[1]:
        T.sprite(HALF if few else WHOLE[1], x + 3, y - 2 - few, FRUIT)       # wider than high, over the rim and down outside it
    # a white saucer at the front corner, and on it the core of the apple, the stalk of the grapes and the core of the pear
    T.sprite(['www'], x - 1, y - 1, {'w': ('bs_pearl', 6.8)})
    for a, c, k in zip(cores, (0, 1, 2), 'wkw'):
        if a:
            T.dot(x - 1 + c, y - 2, *CORE[k])


HERHEAD = {'c': ['.b..hhh..', '..bhhhhh.', '.hhbhsss.', '.hhhhses.', '..hhssssn', '...hssms.', '....sss..']}
HERHEAD['brow'] = HERHEAD['c'][:2] + ['.hhbhsBB.'] + HERHEAD['c'][3:]
HERHEAD['chew'] = ['...hhh...', '.bhhhhh..', 'hhbhsss..'] + HERHEAD['c'][3:5] + ['...hsSms.', '....ssss.']      # tilted back, the cheek full
HERHEAD['laugh'] = HERHEAD['c'][:5] + ['...hssLL.'] + HERHEAD['c'][6:]
HERINK = {'S': ('bs_skintan', 6.6), 'h': ('bs_hair', 3.6), 'b': ('bs_straw', 7), 's': ('bs_skintan', 5.8), 'n': ('bs_skintan', 5.4), 'm': ('bs_skintan', 3.6), 'B': ('bs_skintan', 3.4), 'L': ('bs_coral', 5.6), 'e': ('bs_hair', 0),
          'w': ('bs_cloth_white', 7.4), 'v': ('bs_shirtblue', 5), 'u': ('bs_shirtblue', 7), 'a': ('bs_cloth_green', 4.6), 'A': ('bs_cloth_green', 3.4), 't': ('bs_slate', 2.4), 'T': ('bs_slate', 1.4), 'k': ('bs_hair', 2)}
SHIRT = ['.wwww.', '.vvaa.', '.wwaaa', '.vvaaa', '.AAAAA', '.aaaaa', '.aaaaa']      # a striped shirt, and an apron over it
HERLEGS = (['.TT.tt'] * 5 + ['.kk.kk'], ['.TT.tt', '.TT.tt', '.TT.tt', 'TT..tt', 'TT..tt', 'kk..kk'])


def teacher(T, s, foot, x, bowl, front=False):
    """x: the column of the body's left side. The feet never leave their place beside the table; the body leans from the hips."""
    do, i = at_pose(HERS, s)
    look = at_pose(HERLOOK, s)
    w = HERINK
    back = do == 'fetch'          # turned to the trolley
    lean = -2 if back else (0, 2, 3)[i] if do == 'take' else 0
    up = int(look == 'laugh' and s % 2 == 1)
    top = foot - 13
    if not front:
        T.sprite(HERLEGS[back], x, foot, w, flip=back)
        for k, row in enumerate(SHIRT):
            T.sprite([row], x + round(lean * (6 - k) / 6), foot - 12 + k, w, flip=back)
        rows = HERHEAD.get(look, HERHEAD['c'])
        T.sprite(rows + rows[-1:] * up, x - 2 + lean + 2 * back + (look == 'left'), top + (look == 'nod'), w, flip=back or look == 'left')
    sh = (x + 3 + lean - back, top + 2)
    if do == 'rest':
        hand = (sh[0] + 3, sh[1] + 3)
    elif do == 'cheek':
        hand = (sh[0] + 2 + up, sh[1] - 2 - up)          # under the laughing mouth, never over it
    elif do == 'drop':
        hand = (sh[0] + 5, sh[1] + 1)
    elif do == 'take':
        hand = ((bowl - 1, sh[1] + 1), (bowl + 3, sh[1] + 1), (bowl + 5, sh[1]))[i]
    elif do == 'chew':
        hand = (sh[0] + 3, sh[1] + 3)          # low before the apron, far from the face
    elif do == 'fetch':
        hand = (sh[0] - 6, sh[1])
    elif do in ('dip', 'give'):
        hand = (sh[0] + 4, sh[1])
    else:
        hand = (sh[0] + 4, sh[1])
    a = path(sh, hand, 9, {'dip': 2, 'give': 2, 'fetch': 1}.get(do, 0))
    if not front:
        return
    if do in ('hold', 'bite'):
        T.sprite((BIT if do == 'bite' else HELD)[i], hand[0], hand[1] - 1, FRUIT)
    if do == 'give':
        T.sprite(WHOLE[i], hand[0] + 2, hand[1], FRUIT)            # above the bag's edge
    arm(T, a, w, 2, (-1, 0) if back else (1, 0) if do in ('take', 'give', 'hold', 'bite') and i != 1 else (0, 0) if do == 'chew' else (0, 1))
    if do == 'chew':              # three single grapes between the fingers, and then two
        T.sprite(['psp', 'sPs'] if s < 10 else ['psp', 'ss.'], hand[0] - 1, hand[1], {**FRUIT, 's': w['s']})
    if i == 2 and do in ('hold', 'bite'):
        T.dot(hand[0] + 1, hand[1] - 2, *w['s'])          # the thumb, over the thick end
    if do == 'drop':
        T.dot(hand[0] + i, hand[1] + 2, *CORE['wkw'[i]])


def scene(p, art):
    s = (p + OPEN) % BEATS
    T = Tones()
    up = 7 if art else 0
    room(T, art, up)
    foot = 62 - up // 2
    trolley(T, foot)
    sheets = ((1, 29 - up, 46 - up), (38, 29 - up, 46 - up), (51, 44 - up // 2, 62 - up // 2))
    for i, (x, y, foot) in enumerate(sheets):
        me = PUPILS[i]
        easel(T, x, y, foot)
        there = [(1 if s < a else .5 if s == a else 0 if s < a + 3 else -1) if s < b else 1 for a, b in zip(me['over'], me['back'])]
        picture(T, x, y, there, i == 0)
        pupil(T, i, s, (x, y), foot)
    foot = 62 - up // 2
    there = [s < a or s >= b for a, b in zip(GONE, BACK)]
    on = 24 < s < 31             # the bag: on the trolley, or on the table beside the bowl while the bowl is filled again
    if not on:
        T.sprite(BAG, 9, foot - 6, KRAFT)
    for x, y, half in ((7, sheets[0][2], 6), (16, sheets[0][2], 3), (34, sheets[0][2], 3), (44, sheets[0][2], 6), (24, foot, 5), (34, foot, 8), (45, foot, 6), (57, foot, 7), (7, foot, 8)):
        T.lift(T.isa(FLOOR) & (np.hypot((XX - x) / half, YY - y - .3) < 1), -.8)
    teacher(T, s, foot, 21, 30)
    stand(T, 30, foot, there, 7 < s < 29, [6 < s < 25, 11 < s < 25, 17 < s < 25])
    hidden = at_pose(HERS, s)[0] == 'dip'          # the hand is in the bag, so the bag stands before it
    if on and not hidden:
        T.sprite(OPENBAG, 28, foot - 7, KRAFT)
    teacher(T, s, foot, 21, 30, True)
    if on and hidden:
        T.sprite(OPENBAG, 28, foot - 7, KRAFT)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the fruit goes')


if __name__ == '__main__':
    skies = {'the north window': [(y, pk.shade(SKY, s)) for y, s in ((0, 4.8), (26, 5.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
