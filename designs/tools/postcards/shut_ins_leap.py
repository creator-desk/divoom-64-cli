"""shut-ins-leap: four friends hand in hand on a ledge at Johnson's Shut-Ins who count to three and do not jump, and a small frog that does; held for 20 April 2029, on a 64x64 LED panel.

The picture. A warm bright midday in the Missouri Ozarks. Long low smooth rocks, blue-grey and pink, lie one before the other; clear water slides down them at the right into a small basin and over its rim into a green pool. A dark dyke cuts across the pink shelf in front. On the blue-grey ledge four friends stand in a row, hand in hand: a tall dark-brown woman with her hair in a knot, in yellow; a red-haired man in teal; a tan woman with a black plait, in coral; a brown man with a short beard, in navy. All wear T-shirts, swim shorts and water shoes. A green frog sits beside them on the shelf.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The four look at the pool and swing their joined hands: once to the hip, twice to the chest, and, after a dip of the knees, a third time as high as their faces. Then the arms sink, nobody has jumped, and they look at one another. The man at the end holds out his free hand toward the water: after you. The frog takes it as meant for it. It hops along the shelf past all their feet and leaps in a long arc into the pool; four heads turn with it, and a ring opens on the water.

How the loop closes. While the four look at each other again and begin a new count, the frog swims along the foot of the shelf, climbs out at the left end and is back in its place when their arms go up for the third time. The first frame is that third swing.

The face. The light text pair stands on the wall of the gorge in deep shade, one calm blue-grey that darkens upward; the picture keeps its full size below row 28. The art version lifts rocks and people by seven rows and opens the top: benches of rock in the sun, young oaks on the rim, sky.

Facts, each from a page that was read. Missouri Department of Conservation: the rocks here are pink granites and blue-grey rhyolites from volcanoes more than a billion years ago, and the East Fork of the Black River, which runs through a broad valley in dolomite above, is shut in where it meets them. Missouri Geological Survey: rhyolite in Missouri goes from light grey through pink and red to a dark purplish red; the river has cut a series of rock chutes and channels into it. Wikipedia: dark diabase dykes run through the rhyolite, and water-borne sand and gravel wore potholes and chutes into it. Missouri State Parks and America's State Parks: the wet rock is slippery, water shoes are recommended, and diving is not allowed. So four people who stay on the ledge are right to. Missouri Department of Conservation: the green frog, 5 to 7.5 cm long, lives in creeks and streams, above all in the Ozarks, is active from the middle of March, and jumps into the water when startled.

Sizes, at about 9.5 px to the metre. The four are 17, 16, 15 and 16 px without the knot of hair, 1.79 to 1.58 m. The ledge stands about 1.2 m above the pool with the shelf half way. The frog is 9 px long, about 1 m at that scale and some thirteen times too large: at its true size it would be less than one pixel.

Where it departs from them. No page read gives the size of the chutes and basins, the colour of the water or the length of a green frog's leap; the basin is drawn less than 1 m wide, the pool green from the trees and deep, and the leap about one and a half of the frog's own lengths. The frog in the picture is a brighter green than most.

New here: the ramp `mo_rhyolite`, pink rock that goes to grey, so that fair and tan skin stand clear of it; `rock`, `pool` and `flow` for long low rocks and the water over them; `four`, people who hold hands with arms of one length.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'shut-ins-leap'
FRAMES, SPEED = 48, 200
META = {"title": "After You", "category": "nature",
        "description": "A warm day at Johnson's Shut-Ins in the Missouri Ozarks, where clear water slides over smooth blue-grey and pink rock from pool to pool. Four friends on a ledge join hands and swing their arms: once, twice, three times. Nobody jumps. One of them holds out a polite hand toward the pool, and a small green frog takes the offer. "
                       "#missouri #ozarks #river #frog #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mo_springriver': pk.make_ramp(['#04323E', '#0A5C62', '#148A7C', '#52B69A', '#A8E0C2', '#F0FCE4']),
    'mo_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'mo_fountainnoon': pk.make_ramp(['#0A3C94', '#1A5EC0', '#4488DC', '#88B8EE', '#CCE2F8', '#FAFEFF']),
    'mo_slickrock': pk.make_ramp(['#142C44', '#305878', '#5C86A4', '#92B2C4', '#CADCDC', '#FAFAEE']),
    'mo_chairred': pk.make_ramp(['#3C0E14', '#84200E', '#C23C1C', '#EA6A3C', '#FCA67C', '#FFEAD2']),
    'mo_rhyolite': pk.make_ramp(['#3A2A44', '#6C4E64', '#A27A86', '#CEA6A2', '#ECD2C0', '#FCF4E6']),
    # ---- carried over through Morocco's opener from earlier series, colours unchanged
    'mo_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'mo_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'mo_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'mo_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'mo_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'mo_cove': pk.make_ramp(['#0A3C62', '#0E6C8C', '#22A2AC', '#70CCBE', '#B8E4C8', '#F0F2D2']),
    'mo_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mo_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'mo_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'mo_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'mo_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'mo_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'mo_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'mo_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('mo_springriver', 'mo_fountainnoon', 'mo_cove',)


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

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


# ---- the plan, in the rows of the face version; the art version lifts rocks and people and shows the rim of the gorge, the trees and the sky
LIFT = {False: 0, True: 7}


def line(x, *pts):
    """The row at column x of a line through points (column, row)."""
    return np.interp(x, *zip(*pts))


# ---- the gorge: a wall of old volcanic rock in shade, one dark dyke through it; in the art version its rim in the sun, trees and sky
def wall(T, art):
    up = LIFT[art]
    y = YY + up
    grain = vn(XX / 7.0, YY / 1.6, 1.0, 3) - .5
    if art:
        T.put(YY >= 0, 'mo_fountainnoon', whole(np.interp(YY, (0, 14), (4.8, 7.4)), 4))
        crown = line(XX, (0, 2), (9, 4), (18, 8), (26, 9), (36, 7), (46, 9), (54, 5), (63, 1)) + 3.6 * (vn(XX / 3.2, 0 * XX, 1.0, 5) - .5)
        clump = vn(XX / 2.6, YY / 2.0, 1.0, 7) - .5
        T.put(YY >= crown, 'mo_youngleaf', whole(4.6 - .34 * (YY - crown) + 2.6 * clump, 2))
        rim = np.round(line(XX, (0, 11), (12, 13), (22, 16), (40, 16), (50, 13), (63, 10)) + 1.6 * (vn(XX / 5.0, 0 * XX, 1.0, 8) - .5))
        d = YY - rim
        T.put(d >= 0, 'mo_slickrock', whole(np.interp(y, (0, 25, 31, 37, 44), (2.6, 2.6, 3.0, 3.8, 4.2)) + .6 * (grain > .16) - .6 * (grain < -.2), 2))
        T.put((d >= 0) & (d < 2), 'mo_slickrock', whole(6.6 - 1.4 * d, 2))
    else:
        T.put(YY >= 0, 'mo_slickrock', whole(np.interp(YY, (0, 12, 25, 31, 37, 44), (.2, .5, 1.2, 2.8, 3.8, 4.2)), 4))
        T.put((YY > 27) & (grain > .18), 'mo_slickrock', whole(np.interp(YY, (27, 31, 37, 44), (1.6, 3.3, 4.3, 4.7)), 4))
        d = YY + 0
        T.put(XX + 1.5 * YY + 7 * (vn(XX / 1.8, YY / 1.5, 1.0, 9) - .5) < 9, 'mo_youngleaf', whole(2.6 + 3 * (vn(XX / 1.4, YY / 1.2, 1.0, 10) - .5), 2))
    # the dyke: a darker band that slants through the wall, outside the text
    a = 59 - .16 * (y - 6) + .8 * np.sin(y / 3.1)
    T.put((d >= (2 if art else 0)) & (XX >= a) & (XX < a + 3) & (y < 34), 'mo_slickrock', whole(np.interp(y, (0, 20, 34), (1.4, 1.4, 1.8)) if art else np.interp(YY, (0, 16, 34), (0, 0, 1.4)), 2))


# ---- long low rocks: a lit back, two broad planes, a dark wet foot, joints that slant across them
def rock(T, top, foot, ramp, s, seed, up, joints=()):
    """top, foot: points (column, row) of its upper and lower line, face rows; joints: columns at which a slanting joint starts."""
    a, b = np.round(line(XX, *top)), np.round(line(XX, *foot))
    y = YY + up
    on = (XX >= top[0][0]) & (XX <= top[-1][0]) & (y >= a) & (y <= b)
    d = y - a
    t = d / np.maximum(b - a, 1) + .5 * (vn(XX / 6.0, d / 3.0, 1.0, seed) - .5)
    T.put(on, ramp, np.where(t < .3, s + .5, np.where(t < .72, s - .5, s - 1.5)))
    T.put(on & (d == 0), ramp, s + 1.5)
    for x in joints:
        T.put(on & (d > 0) & (np.round(x + .6 * d) == XX), ramp, s - 2.5)
    T.put(on & (y == b) & (b > a), ramp, max(.6, s - 3))
    return on


# ---- the water: pools lie level, slides follow the slope of the rock
def pool(T, on, y, deep, p):
    k = deep + .4 * np.sin(y * 2.1 + .8 * np.sin(XX / 6.0 + y))
    T.put(on, 'mo_springriver', whole(k, 2))
    n = vn((XX + .5 * p) / 4.6, y * 1.7, 1.0, 21)
    T.put(on & (n > .74) & (YY % 2 == 0), 'mo_springriver', whole(k + 1.2, 2))


def flow(T, on, along, across, p, seed):
    """Clear water running down a rock: long threads that follow the slope, 32 steps to a round."""
    q = (along - p) % 32 / 4
    i = np.floor(q)
    t = q - i
    run = _hash(i % 8, across // 2, seed) * (1 - t) + _hash((i + 1) % 8, across // 2, seed) * t
    T.put(on, 'mo_cove', np.where(run > .66, 8.4, np.where(run > .42, 7.2, 5.8)))


PINK, GREY = 'mo_rhyolite', 'mo_slickrock'


#        the run of water, columns from and to on each row from 27 to 46: a slide, a basin, a slide over its rim
WATER = ((62, 63), (61, 63), (60, 63), (59, 62), (58, 61), (57, 60), (57, 60), (57, 61), (57, 62), (56, 62), (55, 61), (55, 59), (54, 57), (54, 56), (53, 56), (53, 56), (52, 55), (52, 55), (51, 55), (51, 54))


def rocks(T, art, p):
    up = LIFT[art]
    y = YY + up
    if art:                                                                  # benches of the wall in the sun
        rock(T, ((0, 21), (8, 20), (18, 21), (27, 24)), ((0, 26), (20, 26), (27, 25)), PINK, 5.0, 51, up, (9,))
        rock(T, ((30, 27), (40, 25), (52, 23), (63, 21)), ((30, 28), (63, 32)), GREY, 5.4, 52, up, (47,))
    # the hollow behind the pool, in shade; then the bank, and one run of water: a slide, a small basin behind a rim of stone, a steeper slide over the rim
    d = line(y, (27, 62), (36, 55), (47, 51)) - XX
    T.put((y >= 30) & (y < 48) & (d > -2) & (d <= 8), GREY, whole(np.where(d <= 6, 2.0, 3.0), 2))
    rock(T, ((51, 47), (52, 42), (54, 36), (57, 31), (62, 26), (63, 26)), ((51, 47), (63, 47)), GREY, 5.6, 31, up)
    rock(T, ((56, 43), (58, 40), (60, 39), (62, 38), (63, 33)), ((56, 47), (63, 47)), PINK, 6.0, 36, up, (59,))
    rock(T, ((61, 34), (63, 31)), ((61, 35), (63, 37)), PINK, 6.2, 33, up)
    for v, (a, b) in enumerate(WATER, 27):
        on = (y == v) & (XX >= a) & (XX <= b)
        if 34 < v < 39:
            T.put(on, 'mo_cove', whole(5.0 + 1.2 * (vn((XX + .5 * p) / 2.6, v, 1.0, 21) > .62), 2))
            T.put(on & (XX < 65 - 2 * (v - 32)) & (v < 37), 'mo_cove', 8.0)          # where the slide comes in
            T.put(on & (XX == b), 'mo_cove', 7.0)
        else:
            flow(T, on, 63 - XX if v < 35 else y, XX - a, p, 41 if v < 35 else 43)
        T.put(on & (XX == a) & (v != 36) & (v != 37), GREY, 9.0)
    for a, b, v in ((63, 63, 36), (62, 62, 37), (60, 61, 38), (58, 59, 39)):               # the rim, a curve of stone before the basin
        T.put((y == v) & (XX >= a) & (XX <= b), PINK, 8.0)
    on = y >= 47
    pool(T, on, y, 3.2, p)
    T.put(on & (y <= 48) & (XX > 56), 'mo_springriver', 1.8)
    T.put(on & (y <= 48) & (XX > 50) & (XX < 59 - 2 * (y - 47)), 'mo_springriver', 6.8 - (y - 47))
    # the ledge the four stand on, and the lower shelf of pink rock before it, cut by a dyke
    rock(T, ((0, 46), (20, 46), (34, 47), (46, 47), (51, 50)), ((0, 54), (45, 54), (51, 53)), GREY, 6.2, 37, up, (12, 33))
    on = rock(T, ((0, 53), (9, 52), (20, 53), (36, 52), (45, 53), (49, 54)), ((0, 59), (16, 58), (30, 59), (45, 58), (49, 58)), PINK, 6.0, 38, up, (9, 40))
    T.put(on & (abs(XX - 20.5 - .8 * (y - 52)) < 1.6), GREY, whole(2.6 - .2 * (y - 53), 2))
    T.put((y >= 59) & (y <= 60) & (XX < 48) & (T.name == T.index('mo_springriver')), 'mo_springriver', whole(5.0 - .8 * (y - 59) + 1.0 * (vn(XX / 3.0, y, 1.0, 39) - .5), 2))
    if art:
        rock(T, ((26, 71), (36, 68), (50, 67), (63, 66)), ((26, 71), (63, 71)), GREY, 5.4, 53, up, (44,))


# ---- the four, about 9.5 pixels to the metre, seen from the front: the middle of the body on column x, the shoes on row FOOT
FOOT = 48
R = {'tall': dict(x=5, t=('mo_coral', 5.6), h=('mo_hair', .8), H=('mo_hair', 2.2), s=('mo_skincoffee', 4.8), c=('mo_cloth_yellow', 5.8), C=('mo_cloth_yellow', 6.8), D=('mo_cloth_yellow', 4.6), j=('mo_cloth_plum', 3.0), k=('mo_cloth_plum', 2.0), b=('mo_cloth_white', 6.0), shirt=4, shorts=3, bone=2.35),
     'red': dict(x=18, h=('mo_cloth_rust', 4.4), H=('mo_cloth_rust', 5.8), s=('mo_skinlight', 5.6), c=('mo_cloth_teal', 4.6), C=('mo_cloth_teal', 5.8), D=('mo_cloth_teal', 3.4), j=('mo_denim', 1.8), k=('mo_denim', 1.0), b=('mo_chairred', 3.0), shirt=3, shorts=3, bone=2.35),
     'plait': dict(x=31, h=('mo_hair', .6), H=('mo_hair', 2.0), s=('mo_skinwheat', 5.6), c=('mo_coral', 5.4), C=('mo_coral', 6.6), D=('mo_coral', 4.4), j=('mo_cloth_teal', 2.2), k=('mo_cloth_teal', 1.2), b=('mo_cloth_yellow', 5.0), shirt=3, shorts=2, bone=2.35),
     'beard': dict(x=44, h=('mo_hair', .8), H=('mo_hair', 2.2), B=('mo_hair', 2.6), s=('mo_skinchestnut', 5.2), c=('mo_denim', 2.2), C=('mo_denim', 3.4), D=('mo_denim', 1.2), j=('mo_cloth_green', 6.4), k=('mo_cloth_green', 5.2), b=('mo_cloth_white', 7.0), shirt=3, shorts=3, bone=2.35)}
for C in R.values():
    n, v = C['s']
    C.update(m=(n, v - .6), n=(n, v - .4), e=('mo_hair', 0), d=(n, v - .6))
#        six rows from the hair to the chin, looking to the right, level or down; mirrored: to the left
HEAD = {'tall': {'side': ['hhhhh.', 'hhsss.', 'hhses.', 'hsssss', '.smms.', '.ssss.'], 'down': ['hhhhh.', 'hhhss.', 'hhsss.', 'hssess', '.smms.', '.ssss.']},
        'red': {'side': ['.hHhh.', 'hhhss.', 'hhses.', 'hsssss', '.smms.', '.ssss.'], 'down': ['.hHhh.', 'hhhhs.', 'hhsss.', 'hssess', '.smms.', '.ssss.']},
        'plait': {'side': ['.hhh..', 'hhhss.', 'hhses.', 'hhssss', 'hsmms.', 'h.ss..'], 'down': ['.hhh..', 'hhhhs.', 'hhsss.', 'hhsess', 'hsmms.', 'h.ss..']},
        'beard': {'side': ['.hhh..', 'hhsss.', 'hhses.', 'hBssss', '.BmmB.', '.BBBB.'], 'down': ['.hhh..', 'hhhss.', 'hhsss.', 'hBsess', '.BmmB.', '.BBBB.']}}


def joint(a, c, bone, side):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


ARMS = []


def bone(T, a, b, c):
    """One part of an arm, a pixel wide."""
    n = 24
    for i in range(n + 1):
        T.dot(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, *c)


def arm(T, who, right, wrist, out=False):
    """A short sleeve from the shoulder to the elbow and a bare forearm to the wrist; the elbow hangs below the line between them, or stands out from the body."""
    C = R[who]
    a = shoulder(who, right)
    e = joint(a, wrist, C['bone'], 1 if right != out else -1)
    ARMS.append((who, right, a, e, wrist))
    bone(T, e, wrist, C['s'])
    bone(T, a, e, C['C' if right else 'D'])
    if who == 'plait' and e[1] > a[1] + 1:                                   # her sleeve starts at the shoulder, not at the hem
        T.dot(a[0] + (1 if right else -1), a[1], *C['C' if right else 'D'])


BEND, UP, SHRUG = {}, [0], [0]


def shoulder(who, right):
    C = R[who]
    return C['x'] + (2 if right else -2), FOOT - UP[0] - (8 if who == 'plait' else 9) + BEND.get(who, 0) - SHRUG[0] * (who == 'plait')


def body(T, who, look, flip):
    C = R[who]
    x, foot, low = C['x'], FOOT - UP[0], BEND.get(who, 0)
    rows = ['bb.bb'] + ['ss.ss'] * (3 - low) + ['jj.jj'] * (C['shorts'] - 1) + ['jjkjj']
    T.sprite(rows[::-1], x - 2, foot, C)
    hem = foot - len(rows)
    T.sprite(['ccccc' if who == 'plait' else 'ccscc'] + ['cccCc'] * (C['shirt'] - 1), x - 2, hem, C)
    top = hem - C['shirt']
    rows = HEAD[who][look]
    if who == 'tall':                                                        # her bun
        T.sprite(['hH.', 'hhh', '.t.'], x - 2 + 2 * flip, top - 6, C)
    T.sprite([r[::-1] for r in rows] if flip else rows, x - 2 - (flip and len(rows[0]) == 6), top, C)


ORDER = ('tall', 'red', 'plait', 'beard')
#        the upper row of the clasped hands, two by two pixels
CLASP = {'low': 42, 'one': 40, 'two': 38, 'three': 35}
ENTER = {'low': .45, 'one': .5, 'two': 0, 'three': 1}                       # the row of it at which the forearms come in


def four(T, art, hands, looks, free, bend=0):
    """The four in their row. looks: 'side' or 'down' for each, with '<' before it when turned to the left; free: wrists of the two free hands from their shoulders."""
    UP[0], SHRUG[0] = LIFT[art], int(hands == 'three')                       # the shortest lifts her shoulders for the third swing
    BEND.update({w: bend for w in ORDER})
    for who, look in zip(ORDER, looks):
        body(T, who, look.lstrip('<'), look[0] == '<')
    for a, b in zip(ORDER, ORDER[1:]):
        u, v = R[a]['x'] + 6, CLASP[hands] - UP[0] + bend
        c = .25 * (hands == 'three')                                         # clear of the faces
        arm(T, a, True, (u - 1 + c, v + ENTER[hands] + .8 * c * (a == 'plait')), a == 'plait' and hands == 'low')
        arm(T, b, False, (u + 2 - c, v + ENTER[hands]), b == 'plait' and hands == 'low')
        for i in (0, 1):                                                     # one clasp, half of each skin
            T.dot(u, v + i, *R[a]['s'])
            T.dot(u + 1, v + i, *R[b]['s'])
    C = R['plait']                                                           # the plait lies over the shoulder
    T.sprite(['h', 'H', 'h', 'b'], C['x'] + (2 if looks[2][0] == '<' else -2), FOOT - UP[0] - 6 + bend, C)
    for who, right, (dx, dy), kind in (('tall', False, *free[0]), ('beard', True, *free[1])):
        a = shoulder(who, right)
        c = a[0] + dx, a[1] + dy
        arm(T, who, right, c, kind != 'offer')
        s = 1 if right else -1
        for i, j in {'hip': ((0, 0), (-s, 0)), 'hang': ((0, 0),), 'offer': ((0, 0), (s, 0), (2 * s, 0), (2 * s, -1))}[kind]:
            T.dot(c[0] + i, c[1] + j, *R[who]['s'])


# ---- the frog
G = {'g': ('mo_youngleaf', 4.0), 'G': ('mo_youngleaf', 2.4), 'l': ('mo_youngleaf', 5.8), 'L': ('mo_youngleaf', 6.6), 'k': ('mo_youngleaf', .4), 'w': ('mo_youngleaf', 8.8), 'e': ('mo_hair', 0), 'y': ('mo_cloth_yellow', 7.0), 'c': ('mo_springriver', 7.0)}
FROG = {'sit': ['.....yy.', '...ggyeg', '.gggggggg', 'glllkgww.', 'llllkwwg.', 'kll..gg.g'],
        'crouch': ['.....yy..', '..gggyeg.', 'gllkgggggg', 'lllkkgwww.', '.lll..g.gg'],
        'hop': ['.......yy.', '....gggyeg', '..gggggggg', 'llllkgwww.', 'l....g..g.'],
        'leap': ['.........yy.', '......gggyeg', '....gggggggg', '.ggggggwwwg.', 'gg..kk...gg.', 'g...........'],
        'dive': ['gg..........', '.ggg........', '...ggggg....', '...kgggggyy.', '.....wwggyeg', '......g.wggg', '......g..ww.'],
        'swim': ['.yy...', '.eygg.', 'ggggggc', '.ccc.cc'],
        'climb': ['.....yy.', '..gggyeg', 'cgggggg.', '.ccccccg']}


def scene(p, art):
    p %= BEATS
    up = LIFT[art]
    T = Tones()
    wall(T, art)
    rocks(T, art, p)
    S = STORY[p]
    four(T, art, *S['four'])
    if S.get('ring') is not None:
        ring(T, S['ring'], up)
    if S.get('frog'):
        pose, x, foot = S['frog']
        T.sprite(FROG[pose], x, foot - up, G)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


#        rings on the pool, one opening round the other
RING = {0: ['...W.....', '.....W..w', 'w..W.....', '.W.WW.W..', '..WWWWWw.', 'wWWddddWw'], 1: ['.wwwwwww.', 'wdddddddw', '.ccccccc.'], 2: ['...wwwwwwwww...', '.ww.........ww.', 'w....ccccc....w', '.cc.........cc.', '...ccccccccc...'], 3: ['....ccccccccc....', '.cc...........cc.', 'c...............c', '.cc...........cc.', '....ccccccccc....']}
SPOT = 55, 55


def ring(T, n, up):
    rows = RING[n]
    S = Tones()
    S.sprite(rows, SPOT[0] - len(rows[0]) // 2, SPOT[1] - up + (len(rows) // 2 if n else 0), {'W': ('mo_springriver', 9.6), 'w': ('mo_springriver', 8.0), 'c': ('mo_springriver', 6.0), 'd': ('mo_springriver', 1.6)})
    for v, u in zip(*np.nonzero((S.step >= 0) & (T.name == T.index('mo_springriver')))):   # only on water
        T.dot(u, v, S.names[S.name[v, u]], S.step[v, u])


# ---- what happens, pose by pose; in the story's order, and FIRST is the pose the loop begins with
HIP, HANG, OFFER = ((-1.0, 2.9), 'hip'), ((1.1, 3.9), 'hang'), ((3.0, .6), 'offer')
AHEAD = ('side',) * 4
PAIRS = ('side', '<side', 'side', '<side')
ACROSS = ('side', 'side', '<side', '<side')
TOLD = {}


def tell(*ps, **k):
    for q in ps:
        TOLD.setdefault(q, {}).update(k)


def count(q, hands, looks, b=HANG, bend=0):
    tell(q, four=(hands, looks, (HIP, b), bend))


for q, h, d in ((0, 'low', 0), (1, 'one', 0), (2, 'low', 0), (3, 'low', 1), (4, 'one', 0), (5, 'two', 0), (6, 'one', 0), (7, 'low', 1), (8, 'two', 0), (9, 'three', 0), (10, 'three', 0), (11, 'three', 0), (12, 'two', 0)):
    count(q, h, AHEAD, bend=d)
for q in (13, 14):
    count(q, 'low', PAIRS)
count(15, 'low', ACROSS)
count(16, 'low', ('side', 'side', 'side', '<side'))
count(17, 'low', ('side', 'side', 'side', '<side'), b=OFFER)
for q in range(18, 29):
    count(q, 'low', ('down',) * 4 if q > 20 else ('<down', '<down', '<down', '<down') if q < 19 else ('down', '<down', '<down', '<down') if q < 20 else ('down', 'down', '<down', '<down'), b=OFFER)
for q in (29, 30):
    count(q, 'low', PAIRS)
count(31, 'low', AHEAD)
for q, f in {18: ('hop', 7, 54), 19: ('sit', 12, 56), 20: ('hop', 19, 54), 21: ('sit', 25, 56), 22: ('hop', 31, 54), 23: ('crouch', 38, 56), 24: ('leap', 45, 51), 25: ('leap', 51, 46), 26: ('dive', 50, 55)}.items():
    tell(q, frog=f)
for q in range(8, 18):
    tell(q, frog=('sit', 1, 56))
for i, q in enumerate(range(29, 38)):
    tell(q % 32, frog=('swim', 53 - 6 * i, 62))
tell(6, frog=('climb', 0, 59))
tell(7, frog=('crouch', 0, 56))
for q, n in ((27, 0), (28, 1), (29, 2), (30, 3)):
    tell(q, ring=n)
FIRST = 10
STORY = [TOLD[(q + FIRST) % 32] for q in range(32)]


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'after you')


if __name__ == '__main__':
    skies = {'the wall in shade': [(y, pk.shade('mo_slickrock', s)) for y, s in ((0, .2), (12, .5), (25, 1.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
