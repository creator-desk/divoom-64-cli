"""martin-house: an old farmer cranks a white bird house of many rooms up its pole on a farm near Jefferson City, and purple martins argue over the balconies before it is up; for 20 April 2029, on a 64x64 LED panel.

The picture. Early on an April morning. A thin steel pole stands in the grass, and a white house with two floors, two doors in front on each and one more at the side, a porch below each row of doors and a low green roof slides up and down along it on a rope. The rope runs over a pulley at the top of the pole to a small winch, whose crank the woman turns with one hand while the other holds the pole. She has a white plait down her back with a red tie, a straw hat, a denim shirt and brown trousers. Behind her lie a wide green field with a strip of turned earth, a line of trees, a red barn far off on the left and the first light low in the sky.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Each quarter turn of the crank moves the rope and the house by one step. A pale-breasted female stands on the lower porch before the left door while the house is still climbing. A male comes in from the right, looks at the other door and walks in. The house is up, the woman shades her eyes to look, and his head comes out of the left door. The female scolds, hops over to the right door, and his head comes out of that one as well. She gives up, flies down to the fence post and tells the landlady. Each of the three moments holds for at least six frames, and nobody else moves at the house during the first two; between the two one more male comes to rest on the upper porch.

How the loop closes. The woman turns the crank the other way and the house comes down. A house that moves is no place to sit, so the two males take a turn in the air, and the one who waited on the post is the first back at the empty porch, before the left door again. Then the crank goes round the other way, the house climbs, and the others come home.

The face. The light text pair stands on the deep blue of the early sky. The house keeps its size and stays below row 28; what gets shorter is the pole, and the house travels three rows there instead of eight. The woman stands one row nearer there, so that her hat stays clear of the house.

Facts, each from a page or booklet that was read. Missouri Department of Conservation: the purple martin is 7.5 inches (19 cm) long and the largest swallow of North America; the male is glossy purple-blue with blackish wings and tail; older males reach southern Missouri in early March, most two-year-olds are there by early April and the young ones come from late April; martins in the east nest, with a few rare exceptions, in housing made by people; one male may take over a whole floor where the porch runs through. University of Missouri Extension: the female is grey above and white below, the house stands 12 to 20 feet (3.7 to 6.1 m) up and can be lowered, and martins spend the winter in Brazil and other parts of South America. Purple Martin Conservation Association: a span of 15 to 16 inches (38 to 41 cm), a way of about 5,000 miles to Sao Paulo, a house that is white outside and goes up and down upright on a pole with a winch and pulley, and round doors about 2 inches (5 cm) wide. NestWatch: 10 to 15 feet (3 to 4.6 m) up.

Sizes. The woman is 19 px high with her hat, about 10 px to the metre. The pole is 55 px in the art version, 5.4 m, and 35 px on the face, where it is shortened. A martin on the wing is 7 px long and a perched one 4 px wide and 5 high with its tail, against 2 px of length and 4 px of span in life: about twice too large, or nobody could tell what they do. The house is made for them, 31 px wide and 13 high, three times a real one.

Where it departs from life. A martin that lost its room would hardly complain to a person, and a landlady would lower the house around midday to look into the nests, not at dawn to settle a quarrel. Two rooms with a way through between them do exist: many houses have been rebuilt that way.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'martin-house'
FRAMES, SPEED = 48, 200
META = {"title": "The Martins Are Back", "category": "nature",
        "description": "On a farm near Jefferson City, Missouri, an old farmer cranks a white bird house of many rooms up its pole in the first light. Glossy purple martins, just back from Brazil, are arguing over the balconies before it reaches the top. One finds a neighbour looking out of every door, flies down to a post to complain, and the house comes down again for it. "
                       "#missouri #purplemartin #birds #farm #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mo_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'mo_hollowshade': pk.make_ramp(['#08242C', '#123C40', '#2A5C50', '#5A8A60', '#A6BE78', '#F0F2B8']),
    'mo_farmearly': pk.make_ramp(['#28508E', '#4C7CB4', '#8CB2CC', '#D4DCC0', '#FCECB0', '#FFFCEA']),
    'mo_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'mo_martinblue': pk.make_ramp(['#0A0A20', '#16183E', '#26357E', '#4068BE', '#8EB0E0', '#E0ECF8']),
    # ---- carried over through Morocco's opener from earlier series, colours unchanged
    'mo_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'mo_straitblue': pk.make_ramp(['#0C2E5E', '#185488', '#3482B2', '#74B2CC', '#BCDEE0', '#F4FCF4']),
    'mo_barnboard': pk.make_ramp(['#1E1A24', '#42363C', '#6E5A56', '#A08876', '#D2BC9C', '#F6EAD0']),
    'mo_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'mo_limestone': pk.make_ramp(['#34526A', '#6A8A90', '#B0B8A8', '#D8CEB2', '#F0E4C6', '#FFFAEA']),
    'mo_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'mo_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'mo_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'mo_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mo_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'mo_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('mo_hollowshade', 'mo_farmearly',)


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the plan of each version: the row under the woman's shoes' soles, the row of the roof's top when the house is all the way up, and how far down the house stands for each of the eight steps of the winch
PLAN = {False: dict(foot=62, top=28, down=(0, 1, 1, 1, 2, 2, 2, 3, 3)), True: dict(foot=60, top=6, down=(0, 1, 2, 3, 4, 5, 6, 7, 8))}
POLE = 46                                                                     # its two columns: 46 lit, 47 shaded


def sky(T, art):
    f = PLAN[art]['foot']
    stops = ((0, .8), (10, 2.4), (22, 4.6), (34, 6.4), (46, 7.8)) if art else ((0, 0), (12, .1), (24, .4), (28, 1.6), (33, 4.4), (40, 6.4), (48, 7.8))
    T.put(YY >= 0, 'mo_straitblue', whole(np.interp(YY, *zip(*stops)), 4))
    glow = np.clip(1 - np.hypot((XX - 4) / 46.0, (YY - f + 14) / 9.0), 0, 1)     # the first light stands low on the left
    T.put(glow > .06, 'mo_farmearly', whole(5.6 + 3.6 * glow, 4))
    if art:                                                                   # two long soft bands of thin cloud
        band = np.maximum(1 - np.hypot((XX - 20) / 22.0, (YY - 29.5 + .05 * XX) / 1.6), 1 - np.hypot((XX - 58) / 15.0, (YY - 35 - .05 * (XX - 58)) / 1.5))
        T.put(band > .1, 'mo_farmearly', whole(4.6 + 1.6 * band, 4))


#       the line of trees: first column, how high each stands above the field, width
WOOD = ((13, 4, 4), (17, 6, 5), (21, 5, 4), (25, 8, 6), (29, 7, 8), (36, 10, 8), (42, 8, 6), (46, 4, 6))
BARN = ['....gg.....', '..gGGGGg...', '.gRRRRRRg..', 'gRRRRRRRRg.', '.RRRddRRRss', '.RRRddRRRss', '.RRRddRRRss']


def farm(T, art):
    f = PLAN[art]['foot']
    y = f - 9                                                                  # the far edge of the field
    for i, (x, h, w) in enumerate(WOOD):
        q = np.hypot((XX - x - w / 2 + .5) / (w / 2 + 1.0), (YY - y - 1) / (h + .5)) + .22 * (vn(XX, YY, 1.4, i) - .5)
        T.put((q <= 1) & (YY <= y), 'mo_hollowshade', whole(4.2 + .8 * (i % 3 == 1) - .16 * (YY - y + h) + 1.3 * (vn(XX / 1.5, YY / 1.2, 1.0, i + 30) - .5) + .8 * (q > .8) * (XX < x + w / 2), 2))
    T.put(YY >= y, 'mo_youngleaf', whole(5.0 + .9 * (vn(XX / 7.0, YY / .9, 1.0, 5) - .5), 2))            # young wheat, far off
    T.put(YY >= y + 2, 'mo_bark', whole(4.6 + .8 * (vn(XX / 6.0, YY, 1.0, 6) - .5), 2))                 # a strip of turned earth
    T.put(YY >= y + 4, 'mo_youngleaf', whole(3.4 + 1.6 * (vn(XX / 3.0, YY / 1.1, 1.0, 7) - .5) - .12 * (YY - y - 4), 2))
    T.sprite(BARN, 2, y, {'g': ('mo_steel', 5.4), 'G': ('mo_steel', 6.6), 'R': ('mo_barnred', 4.0), 's': ('mo_barnred', 2.4), 'd': ('mo_barnred', 1.4)})
    for i, (x, y1) in enumerate(((4, 0), (12, 1), (19, -1), (27, 1), (50, 0), (61, 1))):          # tufts in the near grass
        T.sprite((['..g', 'gg.'], ['g..', '.gg'], ['.g', 'gg'])[i % 3], x, min(63, f + y1), {'g': ('mo_youngleaf', 4.5)})


# ---- the house: a front of two rooms on each of two floors with white wall to stand on beside each door, a shaded side with one more on each, porches all round, a low green roof
HX = POLE - 15                                                                # the first column of the porches
FLOOR = ['.' + 'w' * 24 + 'sssss.'] + ['.WWWWWWWWooWWWWWWWWWooWWWssqqs.'] + ['.WWWWWWWWddWWWWWWWWWddWWWssqqs.'] * 2 + ['P' * 25 + 'pppppp']
HOUSE = ['......' + 'G' * 16 + 'ggg......', '..' + 'G' * 22 + 'gggg...', 'l' * 25 + 'mmmmm.'] + FLOOR + FLOOR
PAINT = {'G': ('mo_mosswool', 5.0), 'g': ('mo_mosswool', 3.4), 'l': ('mo_fencewhite', 8.4), 'm': ('mo_fencewhite', 3.8), 'w': ('mo_fencewhite', 6.0), 'W': ('mo_fencewhite', 7.0), 's': ('mo_fencewhite', 2.8),
         'o': ('mo_bark', 6.0), 'd': ('mo_bark', 5.0), 'q': ('mo_bark', 3.6), 'P': ('mo_fencewhite', 8.6), 'p': ('mo_fencewhite', 3.8)}


def roof(art, p):
    """The row of the roof's top in pose p."""
    a = PLAN[art]
    return a['top'] + a['down'][DOWN[p]]


def house(T, art, p):
    f, r = PLAN[art]['foot'], roof(art, p)
    y0 = PLAN[art]['top'] + 1
    T.put((XX == POLE) & (YY >= y0) & (YY <= f), 'mo_steel', 7.4)
    T.put((XX == POLE + 1) & (YY >= y0) & (YY <= f), 'mo_steel', 3.6)
    rope = (XX == POLE - 2) & (YY >= y0) & (YY <= f - 8)
    T.put(rope, 'mo_limestone', np.where((YY + DOWN[p]) % 6 < 1, 5.0, 6.0))          # one darker mark every sixth pixel, which runs down to the drum while the house climbs
    T.sprite(['KKkk', 'KKkk'], POLE - 2, y0, {'k': ('mo_steel', 3.0), 'K': ('mo_steel', 5.4)})
    T.sprite(HOUSE, HX, r + len(HOUSE) - 1, PAINT)


def winch(T, art, p):
    """The round drum on its bracket at the pole and the crank from its middle."""
    f = PLAN[art]['foot']
    x, y = POLE - 3, f - 7
    T.sprite(['KKm.', 'Kmmb', 'mmk.'], x - 1, y + 1, {'k': ('mo_steel', 1.8), 'm': ('mo_steel', 2.8), 'K': ('mo_steel', 3.8), 'b': ('mo_steel', 2.0)})
    u, v = TURN[DOWN[p] % 4]
    T.put(along((x, y), (x + 2 * u, y + 2 * v), .3), 'mo_steel', 9.0)


# ---- the birds, written flying or looking to the right. k ink, b blue, s sheen, p bill, t tail, g grey breast of a female
MARTIN = {'k': ('mo_martinblue', .8), 'b': ('mo_martinblue', 4.4), 's': ('mo_martinblue', 6.4), 'p': ('mo_martinblue', .2), 't': ('mo_martinblue', 1.4), 'g': ('mo_martinblue', 3.4), 'f': ('mo_barnboard', 6.0)}
HEN = {**MARTIN, 'g': ('mo_limestone', 3.6), 'b': ('mo_martinblue', 3.6), 's': ('mo_martinblue', 5.6)}
VIEW = {'up': ['.bb....', '..bbs..', 't..bsk.', '.tkkkkp', 't..gg..'],
        'glide': ['t...skp', '.tkkkk.', 't.bbg..', '.bb....', 'bb.....'],
        'bank': ['bb.....', '.bbb...', 't.sskk.', '.tkkkkp', 't..bbk.', '..bb...'],
        'away': ['b.....b', 'bb...bb', '.bskkb.', '..kgk..', '...t...'],
        'land': ['bb.....', '.bb.kk.', '.bbskkp', '..skgg.', '..tkg..', '.t.t...'],
        'sit': ['.kk.', '.kkp', 'sbb.', 'bbg.', 't...'],
        'scold': ['.kkp', '.kk.', 'sbbp', 'bbg.', 't...'],
        'head': ['kk.', 'kkp']}


def bird(T, view, x, y, left=False, hen=False):
    """One martin: x, y the middle of its breast on the edge it sits on, its tail one row lower over that edge; the middle of its body when it flies."""
    rows = VIEW[view]
    w, h = len(rows[0]), len(rows)
    foot = y + (view != 'head') if view in ('sit', 'scold', 'head') else y + h // 2
    T.sprite(rows, x - w // 2, foot, HEN if hen else MARTIN, left)


# ---- the woman at the winch
STRAW = {'t': ('mo_straw', 7.0), 'T': ('mo_straw', 5.6), 'n': ('mo_bark', 4.0), 'b': ('mo_straw', 7.8), 'B': ('mo_straw', 4.4), 'w': ('mo_hair', 9.6), 'W': ('mo_hair', 8.4), 's': ('mo_skinlight', 5.6), 'S': ('mo_skinlight', 4.8), 'm': ('mo_skinlight', 4.4), 'e': ('mo_hair', 1.4),
         'c': ('mo_denim', 4.4), 'C': ('mo_denim', 3.4), 'D': ('mo_denim', 2.6), 'l': ('mo_barnboard', 3.2), 'L': ('mo_barnboard', 2.2), 'k': ('mo_bark', 1.2), 'r': ('mo_barnred', 5.0)}
HEAD = {'level': ['...ttt....', '..nnnnn...', 'BbbbbbbbB.', '..wwSSSS..', '..wsssess.', '..wsssss..', '..wssmms..', '..wsssss..', '..w.ss....'],
        'up': ['..ttt.....', '.tnnnn....', '.bbbbbbb..', 'BwwSSS....', '.wssess...', '.wssss....', '.wsmms....', '.wssss....', '..wss.....']}
TORSO = ['..wcccc', '..wcccc', '..rcccc', '..wcccc', '..CCCCC']
LEGS = ['..ll.LL'] * 4 + ['..kk.kkk']
BONE = 2.72


def joint(a, c, side, bone):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


def along(a, b, w):
    """The pixels within w of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= w


ARMS = []
WX = 34                                                                       # the woman's first column
TURN = ((-1, 0), (0, 1), (1, 0), (0, -1))                                   # where the handle stands, a quarter turn each


def arm(T, name, a, c, side, tone):
    e = joint(a, c, side, BONE)
    ARMS.append((name, a, e, c))
    T.put(along(a, e, .7), 'mo_denim', tone)
    T.put(along(e, c, .65), 'mo_denim', tone)


def woman(T, art, p):
    f = PLAN[art]['foot']
    look = LOOK[p]
    g = f + (not art)                                                         # her soles: on the face one row nearer, which keeps her hat clear of the house
    T.put((YY == g + 1) & (XX >= WX + 3) & (XX <= WX + 11), 'mo_youngleaf', 1.6)
    x = WX - (look == 'up')                                                   # she leans back to look up
    b = (x + 6.0, g - 9.4)
    if look != 'up':                                                         # the far hand holds the pole
        arm(T, 'far', b, (POLE - 1.0, f - 10.0), 1, 2.8)
        T.sprite(['ss'], POLE, f - 10, {'s': ('mo_skinlight', 5.0)})
    T.sprite(LEGS, WX, g, STRAW)
    T.sprite(TORSO, x, g - 5, STRAW)
    T.sprite(HEAD[look], x, g - 10, STRAW)
    if look == 'up':                                                         # or shades her eyes at the brim of her hat
        arm(T, 'far', b, (x + 8.6, g - 14.0), 1, 2.4)
        T.sprite(['ss', 'ss'], x + 8, g - 15, {'s': ('mo_skinlight', 5.0)})
    winch(T, art, p)
    u, v = TURN[DOWN[p] % 4]
    hx, hy = POLE - 3 + (2 if u > 0 else -3 if u < 0 else -1), f - 7 + (2 if v > 0 else -3 if v < 0 else -1)   # the first column and row of the hand on the crank's end
    arm(T, 'near', (x + 5.2, g - 8.6), (hx - .5, hy + .5), 1, 6.4)
    T.sprite(['ss', 'ss'], hx, hy + 1, {'s': ('mo_skinlight', 5.8)})


# ---- what happens, pose by pose: how many steps the house is down, and where she looks
DOWN = (5, 4, 3, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 7, 6)
LOOK = ('level',) * 7 + ('up',) * 10 + ('level',) * 15


#       the birds of the house. Column from HX, floor (0 up, 1 down), view, looks left; a head stands in a door
ONE, TWO, BY1, BY2 = 9, 20, 3, 14                                             # the two doors, and the piece of white wall before each
LODGER = {0: (BY1, 1, 'sit', 0), 8: (BY1, 1, 'scold', 0), 11: (BY2, 1, 'land', 0), 12: (BY2, 1, 'sit', 0), 14: (BY2, 1, 'scold', 0), 17: 'fly', 28: (BY2, 1, 'land', 1), 29: (BY1, 1, 'sit', 1), 30: (BY1, 1, 'sit', 0)}
RIVAL = {0: 'fly', 3: (BY2, 1, 'sit', 1), 4: (BY2, 1, 'sit', 0), 6: None, 7: (ONE, 1, 'head', 1), 11: None, 13: (TWO, 1, 'head', 1), 22: (BY2, 1, 'land', 1), 23: 'fly'}
THIRD = {0: 'fly', 13: (BY1 + 1, 0, 'sit', 1), 22: 'fly'}
#       and on the wing: column, height (0 high to 1 low), view, flies left
LODGER_AIR = {17: (57, .8, 'up', 0), 18: (61, .74, 'bank', 0), 19: (59, .86, 'land', 1), 26: (58, .94, 'up', 1), 27: (53, 1, 'glide', 1)}
RIVAL_AIR = {23: (27, .8, 'glide', 1), 24: (21, .86, 'glide', 1), 25: (15, .9, 'up', 1), 26: (9, .88, 'bank', 1), 27: (3, .8, 'glide', 1), 28: (-3, .5, 'glide', 1), 31: (65, .9, 'glide', 1), 0: (60, .96, 'up', 1), 1: (56, 1, 'glide', 1), 2: (52, 1, 'up', 1)}
THIRD_AIR = {22: (28, .1, 'up', 1), 23: (24, .14, 'glide', 1), 24: (19, .1, 'glide', 1), 25: (14, .06, 'up', 1), 26: (9, .1, 'glide', 1), 27: (4, .2, 'glide', 1), 28: (6, .4, 'away', 0), 29: (8, .5, 'up', 0), 30: (11, .54, 'glide', 0), 31: (14, .6, 'glide', 0), 0: (17, .66, 'up', 0), 1: (20, .7, 'glide', 0), 2: (22, .6, 'up', 0), 3: (19, .5, 'bank', 1), 4: (13, .4, 'glide', 1), 5: (7, .34, 'up', 1), 6: (1, .3, 'glide', 1), 10: (4, .5, 'glide', 0), 11: (16, .3, 'up', 0), 12: (27, .12, 'glide', 0)}
PERCH = 56                                                                    # the fence post


def fence(T, art):
    f = PLAN[art]['foot']
    wood = {'h': ('mo_barnboard', 6.4), 'w': ('mo_barnboard', 4.8), 'k': ('mo_barnboard', 2.8)}
    T.sprite(['hhhhhhhh', 'kkkkkkkk', '........', '........', 'hhhhhhhh', 'kkkkkkkk'], PERCH, f - 1, wood)
    T.sprite(['hh.'] + ['hwk'] * 10, PERCH - 1, f + 1, wood)


def birds(T, art, p):
    r, f = roof(art, p), PLAN[art]['foot']
    lo, hi = (31, 44) if not art else (12, 38)

    def now(table):
        return table[max(k for k in table if k <= p)]
    for table, air, hen in ((THIRD, THIRD_AIR, False), (RIVAL, RIVAL_AIR, False), (LODGER, LODGER_AIR, True)):
        a = now(table)
        if a == 'fly':
            if p in air:
                x, q, view, left = air[p]
                bird(T, view, x, int(round(lo + q * (hi - lo))), left, hen)
            elif table is LODGER:                                            # on the post, telling the landlady
                bird(T, 'scold' if p in (20, 21, 24, 25) else 'sit', PERCH + 1, f - 10, True, hen)
        elif a:
            x, floor, view, left = a
            bird(T, view, HX + x, r + 6 + 5 * floor - {'land': 1, 'head': 1}.get(view, 0), left, hen)


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art)
    farm(T, art)
    house(T, art, p)
    fence(T, art)
    woman(T, art, p)
    birds(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'martin house')


if __name__ == '__main__':
    skies = {'the early sky': [(y, pk.shade('mo_straitblue', s)) for y, s in ((0, 0), (12, .1), (24, .4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
