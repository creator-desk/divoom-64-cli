"""fountains-on: a big old stone fountain in a Kansas City park coughs, spits and stands up in tall white jets, and the pigeons that lived in its top bowl leave at once; for 19 April 2028, on a 64x64 LED panel.

The picture. Noon in April, a deep blue sky, young park trees and a lawn. In the middle stands a round fountain of warm limestone, lit from the upper left: two wide shallow bowls on a short strong stem in a low basin. Seven people stand round the near side of the rim: an old woman with white hair in a plum coat, a father with a child in a rust-red sun hat on his shoulders, a girl with red hair, a woman with long dark hair in green, a woman in a wheelchair in a mustard coat, and a tall man in cream. Four pigeons, one grey, one rust, one dark and one pale, live in the top bowl; a few straws of their nest hang over its rim.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses), told from the dry fountain on. The basin is dry, with the darker stain of last year's water on its floor. The fountain coughs: one spurt right between the pigeons, which falls back; the two in the middle hop aside and sit down again. Then nothing. The woman in green shrugs. Then the middle jet stands up, and the pigeons are off in four directions; the jets of the middle bowl and of the basin rise after it, water falls from rim to rim, the basin turns blue, and everybody cheers. One pigeon comes round again, looks for its place and takes the driest seat left: the hat of the child on the shoulders.

How the loop closes. There is air in the old pipes. The jets sink one after another, the outer ones first and the middle one last, the basin drains toward the middle, and the arms come down. The pigeons return to their bowl as if nothing had been, the one on the hat last of all, and everybody waits for the next cough. The first frame shows the moment of the title: the jets up and the pigeons leaving.

The face. The light text pair stands on bare noon sky, as deep as this ramp goes down to row 25 and then rising fast to a pale blue. The whole fountain stands below row 28, so its jets are short: ten rows at most in the middle. One pigeon flies its round in the nine columns to the left of the clock. In the art version the bowls stand higher and the jets rise to row 5.

Facts, each from a page that was read. Visit KC: Fountain Day is kept every year in April, and 48 of the city's fountains are public. KCTV5: in 2026 it fell on 15 April, when all 48 were switched on, held by Kansas City Parks and Recreation and the City of Fountains Foundation, and the season runs to the middle of October. Kansas City Parks and Recreation: one of its large round pools is 80 feet across (24 m); the three tiers of another fountain send water up 5, 20 and 28 feet (1.5, 6 and 8.5 m). Missouri Department of Conservation: a rock pigeon is 12.5 inches long (32 cm), the coats run from white to black and rust, and it builds a flimsy platform of twigs and straw on ledges and ledgelike structures. Illinois Department of Natural Resources: it nests nearly the year round, almost anywhere there is a ledge.

Sizes, at 7 px to the metre for people and stone. Adults 11 to 13 px, 1.6 to 1.85 m; the girl 11 px as well, and she stands nearest. The basin is 59 px across, 8.4 m, a small one beside the large pools of the city; the bowls 39 and 23 px, 5.6 and 3.3 m. The middle jet of the art version reaches 48 rows above the water of the basin, about 7 m; that of the face about 3.5 m. The pigeons are 5 px long sitting and 7 px in flight, about twice life, or their heads and wings could not be told.

Where it departs from them. No fountain of the city is meant: this one has no figures and no name. A real one is cleaned and tested before the day, so that no nest would be left in it; this nest is a few loose straws, with no eggs and no young.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fountains-on'
FRAMES, SPEED = 48, 200
META = {"title": "Fountain Day", "category": "creative",
        "description": "Kansas City turns its fountains on for the year in the middle of April. In a park at noon a big old stone fountain that has been dry since autumn coughs, spits and stands up in tall white jets. People of all ages cheer round the rim, and the pigeons that had moved into the top bowl leave at once. One of them soon finds the driest seat left: the hat of a child up on somebody's shoulders. "
                       "#missouri #kansascity #fountain #spring #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mo_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'mo_fountainnoon': pk.make_ramp(['#0A3C94', '#1A5EC0', '#4488DC', '#88B8EE', '#CCE2F8', '#FAFEFF']),
    'mo_stormslate': pk.make_ramp(['#141E34', '#2A3A54', '#465E70', '#748A84', '#BCBE9C', '#F8EEC8']),
    'mo_chairred': pk.make_ramp(['#3C0E14', '#84200E', '#C23C1C', '#EA6A3C', '#FCA67C', '#FFEAD2']),
    'mo_chertbar': pk.make_ramp(['#44485A', '#7A7878', '#AEA494', '#D4C6AC', '#EFE4CA', '#FFFAEC']),
    # ---- carried over through Morocco's opener from earlier series, colours unchanged
    'mo_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'mo_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'mo_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'mo_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'mo_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'mo_skinumber': pk.make_ramp(['#120C16', '#281A1E', '#483028', '#74523A', '#AC825E', '#E6C8A2']),
    'mo_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'mo_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'mo_limestone': pk.make_ramp(['#34526A', '#6A8A90', '#B0B8A8', '#D8CEB2', '#F0E4C6', '#FFFAEA']),
    'mo_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'mo_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'mo_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mo_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'mo_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'mo_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'mo_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'mo_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'mo_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'mo_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'mo_sparrow': pk.make_ramp(['#1A121E', '#4A2822', '#8A4E2C', '#BA8658', '#DCC4A0', '#FBF0DC']),
})
# drawn in quarter steps
FINE = ('mo_fountainnoon', 'mo_stormslate',)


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


# ---- the plan of each version. The face keeps the fountain low and its jets short, so that the clock stands on bare sky; the art lets them rise
#        rows of the rims of the top and the middle bowl, half their widths, and the rows the water reaches at full height: middle, the pair from the middle bowl, the pair in the basin
MID = 31.5                                                                    # the fountain's axis, between two columns
PLAN = {False: dict(top=37, mid=43, high=(29, 32, 34), wood=0), True: dict(top=31, mid=40, high=(5, 14, 26), wood=-4)}
TOP, WIDE = 11.5, 19.5
POOL, KERB = (47, 53), 57                                                     # rows of the water's far and near edge, and the foot of the basin's wall
RIM = 28.0


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def park(T, art):
    """A noon sky, a row of young park trees, the lawn and the paving round the basin."""
    stops = ((0, 1.0), (12, 1.8), (24, 3.0), (34, 4.6), (44, 6.2)) if art else ((0, 0), (12, 0), (25, .2), (29, 2.6), (34, 4.6), (44, 6.2))
    T.put(YY >= 0, 'mo_fountainnoon', whole(np.interp(YY, *zip(*stops)), 4))
    up = PLAN[art]['wood']
    for x, r, top, s, name in ((2, 8, 35, 2.6, 'mo_youngleaf'), (14, 7, 39, 3.4, 'mo_youngleaf'), (25, 6, 42, 2.4, 'mo_youngleaf'), (37, 7, 41, 3.0, 'mo_youngleaf'), (49, 6, 40, 2.4, 'mo_youngleaf'), (61, 8, 34, 3.2, 'mo_youngleaf')):
        e = np.hypot((XX - x) / r, (YY - top - up - 6) / 6.4) + .34 * (vn(XX / 2.2, YY / 1.8, 1.0, x) - .5)
        T.put((e <= 1) | ((abs(XX - x) < r - 1) & (YY > top + up + 6) & (YY < 50)), name, whole(s + 1.6 - .28 * (YY - top - up) - .08 * (XX - x) + 1.5 * (vn(XX / 2.0, YY / 1.5, 1.0, x + 3) - .5), 2))
    T.put((YY >= 44 + up) & (YY < 50), 'mo_youngleaf', whole(1.6 + 1.2 * (vn(XX / 2.4, YY / 1.6, 1.0, 8) - .5), 2))
    T.put(YY >= 48, 'mo_youngleaf', whole(4.4 + .5 * (vn(XX / 3.0, YY, 1.0, 3) - .5), 2))
    T.put(YY >= 55, 'mo_chertbar', whole(3.6 - .06 * (YY - 55) + .5 * (vn(XX / 5.0, YY * 1.4, 1.0, 5) - .5), 2))
    T.put((YY == 55), 'mo_youngleaf', 2.4)


def bowl(T, rim, half, deep, foot):
    """A wide shallow stone bowl from its rim down to a stem `foot` columns to either side."""
    u = (XX - MID) / half
    for j in range(deep + 2):
        w = half if j < 2 else foot + (half - 1.5 - foot) * np.sqrt(max(0, 1 - ((j - 1) / deep) ** 2))
        on = (abs(XX - MID) <= w) & (YY == rim + j)
        T.put(on, 'mo_limestone', whole((8.0 if j == 0 else 6.4 if j == 1 else 4.8 - .55 * j) - 1.3 * u, 2))
    T.put((abs(XX - MID) <= half) & (YY == rim + 1) & (XX > MID + half * .55), 'mo_limestone', 4.6)


def stem(T, y0, y1, w0, w1):
    for y in range(int(y0), int(y1) + 1):
        w = w0 + (w1 - w0) * ((y - y0) / max(1, y1 - y0)) ** 2
        T.put((abs(XX - MID) <= w) & (YY == y), 'mo_limestone', whole(5.6 - 1.7 * (XX - MID) / w - 1.8 * (y - y0 < 2), 2))


def pool(T, fill):
    """The basin: its far rim, the floor with the stain of last year's water, and the water spreading over it from the middle."""
    y0, y1 = POOL
    mid = (y0 + y1) / 2
    e = np.hypot((XX - MID) / RIM, (YY - mid) / ((y1 - y0) / 2 + .6))
    T.put(np.hypot((XX - MID) / (RIM + 1.5), (YY - mid) / ((y1 - y0) / 2 + 1.7)) <= 1, 'mo_limestone', whole(7.0 - .035 * (XX - MID), 2))
    under = (abs(XX - MID) <= (RIM + 1.5) * np.sqrt(np.clip(1 - np.maximum(0, (YY - mid - 1) / 11.0) ** 2, 0, 1))) & (YY > mid) & (YY <= KERB)
    T.put(under & (e > 1), 'mo_limestone', whole(5.4 - .05 * (XX - MID) - .25 * (YY - y1), 2))
    T.put((YY == y1 + 1) & under, 'mo_limestone', whole(7.6 - .04 * (XX - MID), 2))
    T.put((YY == KERB) & under, 'mo_limestone', 2.6)
    for x in (6, 17, 27, 38, 47, 57):
        T.put((XX == x) & (YY > y1 + 1) & under & (YY < KERB), 'mo_limestone', 3.6)
    T.put(e <= 1, 'mo_limestone', whole(3.6 + .5 * (vn(XX / 4.0, YY, 1.0, 11) - .5) - .7 * (YY < y0 + 1), 2))
    T.put((e <= .72 + .2 * (vn(XX / 3.0, YY, 1.0, 12) - .5)), 'mo_limestone', 2.6)
    T.put((e <= min(1, fill)), 'mo_fountainnoon', whole(4.0 + .5 * np.sin(XX * .5 + YY * 2.1) + 1.0 * (vn(XX / 3.4, YY * 1.3, 1.0, 13) - .5), 2))


# ---- the water: how high each jet stands from 0 to 1, pose by pose; the middle one comes first and goes last. SPURT is the cough: its height in pixels
MIDDLE = {0: 1.0, 12: .8, 13: .6, 14: .4, 15: .2, 16: 0, 26: .12, 27: .34, 28: .56, 29: .78, 30: 1.0}
#        the left and the right one rise and sink in turn, never both in one pose
INNER = ({0: .8, 2: 1.0, 9: .8, 11: .5, 13: .2, 14: 0, 27: .15, 29: .45}, {0: .6, 1: 1.0, 10: .75, 12: .4, 14: .14, 15: 0, 28: .25, 31: .6})
OUTER = ({0: .3, 2: .7, 4: 1.0, 7: .75, 9: .4, 11: .15, 12: 0, 31: .15}, {0: .15, 1: .4, 3: .75, 5: 1.0, 8: .65, 10: .3, 12: 0, 31: .2})
SPURT = {0: 0, 21: 5, 22: 2, 23: 0}
FILL = {0: 1.2, 15: .92, 16: .76, 17: .6, 18: .45, 19: 0, 28: .45, 29: .65, 30: .85, 31: 1.2}
#        the poses in which the falling drops move on: left and right jet in the basin, the two in the middle bowl, the two curtains, the middle jet
FRESH = ((6,), (7,), (5,), (6,), (3, 8), (4, 10), (8,))
THREADS = {WIDE: (-19, -17, -13.5, -10, -8.5, 8, 10.5, 12, 16, 18.5), TOP: (-10.5, -8.5, -5, 5.5, 8, 10.5)}


SPLUTTER = ['W..w.', '..W.w', 'w.Ww.']


def plume(T, x, base, top, lean, broad, k, seed, full, torn=False):
    """An upright jet: a white stem with a pale blue side, leaning a little and thinning, its top broken, and round it the water that falls back in bows, thick near the top and in single drops below. torn: the ragged top of a jet that is losing its push."""
    n = int(round(base - top))
    if n <= 0:
        return
    if n <= 6:                                                                # a spurt: two columns, its lopsided top torn off to one side, so that it is never a cross
        T.sprite((SPLUTTER + ['..Ww.'] * 5)[:n + 1], int(round(x)) - 2, base, {'W': ('mo_fountainnoon', 9.6), 'w': ('mo_fountainnoon', 7.4)}, lean < 0)
        return
    few = n * full < 14
    for s in (-1, 1):                                                         # the falling water: every thread follows the bow of a throw
        for j in range(max(1, int((2 + n // 5) * full ** 1.5))):
            v, late = .55 + 1.1 * _hash(j, seed, s + 2), (.5 * j + k * .34) % 1.0
            for t in np.arange(late * 1.1 + .52 * (few and s > 0), 2.6, .52):
                y = top - .6 + 1.7 * t * t + .9 * j
                if y < base and _hash(j * 7 + round(t * 9), seed, s + 3) > .22 * t:
                    u = x + lean + s * (broad * .4 + v * t * (1.2 + .04 * n))
                    T.dot(u, y, 'mo_fountainnoon', 9.2 if t < 1.2 else 8.0)
                    if t > .6 and j % 2 == 0:
                        T.dot(u, y + 1, 'mo_fountainnoon', 7.4)
    for i in range(n + 1):
        y, t = base - i, i / max(1, n)
        c, w = x + lean * t * t, broad * (1.15 - .6 * t)
        if not torn and t > .8 and _hash(i, seed + k, 5) > .6:
            continue
        a, b = int(round(c - w / 2)), int(round(c + w / 2))
        for u in range(a, b + 1):
            if torn and n - i < {-1: 2, 0: 0, 1: 2}.get(u - int(x + lean), 3):
                continue
            T.dot(u, y, 'mo_fountainnoon', 9.6 if u < b or b == a else 7.2)
    if torn:
        T.dot(x + lean + 2, top - 1, 'mo_fountainnoon', 9.2)
        T.dot(x + lean + 3, top + 1, 'mo_fountainnoon', 8.0)


def fall(T, half, y0, y1, k, wet, seed):
    """The curtain from a rim: threads at uneven distances, broken toward the foot."""
    edge = (T.step >= 6) & (T.name == T.index('mo_limestone'))                # they stop a row short of a rim: a light line across a light rim is a cross
    edge |= np.roll(edge, 1, 0) | np.roll(edge, -1, 0)
    for i, x in enumerate(THREADS[half]):
        q = _hash(i, seed, 4)
        for y in range(int(y0), int(y1) + 1):
            t = (y - y0) / max(1, y1 - y0)
            if t < wet * 1.5 - .5 * q and (y == y0 or not edge[y, int(round(MID + x))]) and (t < .3 or _hash(i, y - k, seed) > .3 * t):
                T.dot(MID + x, y, 'mo_fountainnoon', 9.0 if q > .5 else 7.6)


def fountain(T, art, p):
    P = PLAN[art]
    a, spurt = at_pose(MIDDLE, p), at_pose(SPURT, p)
    k = [sum(q <= p < 26 for q in moves) for moves in FRESH]
    top, mid, low = P['top'], P['mid'], POOL[0] + 3
    pool(T, at_pose(FILL, p))
    stem(T, mid + 4, POOL[0] + 4, 4.5, 7.5)
    bowl(T, mid, WIDE, 4, 4.5)
    stem(T, top + 3, mid, 2.5, 4.5)
    bowl(T, top, TOP, 3, 2.5)
    for i, s in enumerate((-1, 1)):
        b, c = at_pose(INNER[i], p), at_pose(OUTER[i], p)
        plume(T, MID + s * 23.5, low, low - c * (low - P['high'][2] - i), s * 1.5, 2, k[i], 40 + s, c)
        plume(T, MID + s * 15.5, mid - 1, mid - 1 - b * (mid - 1 - P['high'][1] - i), s * 1.6, 2, k[2 + i], 30 + s, b)
    b = min(at_pose(t, p) for t in INNER)
    if b:
        fall(T, WIDE, mid + 2, low, k[4], b, 71)
    if a > .5:
        fall(T, TOP, top + 2, mid - 1, k[5], a, 72)
    plume(T, MID, top - 1, top - 1 - a * (top - 1 - P['high'][0]) - spurt, 1.0 if a > .5 else 0, 3 if a > .3 else 1.4, k[6], 20, a, (12 if art else 8) <= p < 15)


# ---- the people, about 7 pixels to the metre: each is drawn facing right on a sheet of its own, the middle of the body on column 32, the shoes on row 60
BONE = {'gran': 1.75, 'dad': 1.8, 'kid': 1.5, 'girl': 1.5, 'mum': 1.9, 'wheel': 1.9, 'tall': 1.8}
WHO = {'gran': dict(h=('mo_hair', 8.9), H=('mo_hair', 7.9), s=('mo_skinlight', 5.4), c=('mo_cloth_plum', 3.6), C=('mo_cloth_plum', 4.6), D=('mo_cloth_plum', 2.4), j=('mo_stormslate', 2.0), b=('mo_hair', 1.0)),
       'dad': dict(h=('mo_hair', .8), H=('mo_hair', 1.8), s=('mo_skinumber', 5.0), e=('mo_hair', 0), c=('mo_cloth_teal', 3.4), C=('mo_cloth_teal', 4.6), D=('mo_cloth_teal', 2.4), j=('mo_bark', 2.0), b=('mo_hair', 1.0)),
       'kid': dict(h=('mo_hair', .8), W=('mo_cloth_rust', 5.6), w=('mo_cloth_rust', 4.2), s=('mo_skincoffee', 5.4), e=('mo_hair', 0), m=('mo_skincoffee', 4.4), c=('mo_cloth_yellow', 5.4), C=('mo_cloth_yellow', 6.6), D=('mo_cloth_yellow', 4.0),
                   j=('mo_denim', 3.6), k=('mo_denim', 2.6), b=('mo_chairred', 4.4), B=('mo_chairred', 3.0)),
       'girl': dict(h=('mo_cloth_rust', 4.0), H=('mo_cloth_rust', 5.2), g=('mo_cloth_rust', 2.8), r=('mo_cloth_yellow', 6.4), s=('mo_skinlight', 5.4), c=('mo_shirtblue', 2.6), C=('mo_shirtblue', 4.0), D=('mo_shirtblue', 1.6), j=('mo_denim', 3.0), b=('mo_hair', 1.0)),
       'mum': dict(h=('mo_hair', 2.0), H=('mo_hair', 3.4), s=('mo_skinolive', 5.0), c=('mo_cloth_green', 3.2), C=('mo_cloth_green', 4.6), D=('mo_cloth_green', 2.2), j=('mo_bark', 1.6), b=('mo_hair', .8)),
       'wheel': dict(h=('mo_hair', .8), H=('mo_hair', 2.0), s=('mo_skinchestnut', 5.0), e=('mo_hair', 0), c=('mo_mustard', 4.8), C=('mo_mustard', 6.0), D=('mo_mustard', 3.4), j=('mo_denim', 2.6), b=('mo_hair', .8), t=('mo_steel', 1.4), f=('mo_steel', 3.4)),
       'tall': dict(h=('mo_hair', 1.0), H=('mo_hair', 2.4), s=('mo_skinwheat', 5.4), e=('mo_hair', 0), c=('mo_cloth_white', 6.4), C=('mo_cloth_white', 8.0), D=('mo_cloth_white', 4.4), j=('mo_bark', 2.6), b=('mo_hair', 1.0))}
#       the body without arms, from the hair to the shoes; the shoulders' row counted from the shoes; columns of the two shoulders
BODY = {'gran': (['..HH..', '.hhhh.', '.hhhH.', '..ss..', '.cccC.', 'ccccC.', 'ccccD.', '.cccD.', '.j..j.', '.j..j.', '.bb.bb'], 29, 6, (29.8, 33.2)),
        'dad': (['...hhh.', '..hhsss', '..hsses', '..hsssss', '...ssss', '.cccC.', '.cccC.', '.cccC.', '.cccC.', '.jjjj.', '.jj.jj', '.jj.jj', '.bb.bbb'], 29, 7, (31.2, 33.0)),
        'girl': (['.hhH.', 'hhhhH', 'hhhhH', '.ggg.', 'CCHHC', 'ccrcC', 'ccccD', '.j.j.', '.j.j.', '.j.j.', '.b.bb'], 30, 6, (29.8, 34.2)),
        'mum': (['.hhH.', 'hhhhH', 'hhhhH', 'hhhhH', 'hhhhH', 'hchhH', 'ccccD', 'ccccD', '.jjj.', '.j.j.', '.j.j.', '.j.j.', 'bb.bb'], 30, 7, (29.8, 34.2)),
        'wheel': (['.hhhh.', 'hhhsss', 'hhsses', 'hhsssss', '..ssss', '.ccC..', '.ccC..', '.ccC..', '.cjjjj', '....jj', '....jj', '....bbb'], 29, 6, (31.2, 32.6)),
        'tall': (['.hhhh.', '.hhsss', '.hsses', '.hsssss', '..ssss', '.cccC.', '.cccC.', '.cccC.', '.cccD.', '.jjjj.', '.jj.jj', '.jj.jj', '.bb.bbb'], 29, 7, (31.2, 33.0))}
CHILD = ['..WWWW..', '.wwwwwww', '..hsess', '..hsss.', '...cs..', '..cccC.', '..ccc..', '..cc...', '..jj...']


def joint(a, c, side, bone):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


ARMS = []


def arm(S, who, a, off, side, far=False, pocket=False):
    """A sleeve from shoulder a over the elbow to the hand at a + off; pocket: the hand is in the coat's pocket and only the cuff shows."""
    C, bone = WHO[who], BONE[who]
    c = a[0] + off[0] * bone, a[1] + off[1] * bone
    e = joint(a, c, side, bone)
    ARMS.append((who, 'far' if far else 'near', a, e, c))
    for q in (0, .25, .5, .75, 1):
        S.dot(a[0] + (e[0] - a[0]) * q, a[1] + (e[1] - a[1]) * q, *C['D' if far else 'C'])
    for q in (0, .3, .6, .8):
        S.dot(e[0] + (c[0] - e[0]) * q, e[1] + (c[1] - e[1]) * q, *C['D' if far else 'C'])
    if pocket:
        S.dot(c[0], c[1], *C['D'])
    else:
        S.dot(c[0], c[1], C['s'][0], C['s'][1] - .5 * far)


#        arms by pose: the wrist from the shoulder, in lengths of one bone, and the side of the elbow; from behind: the left arm, mirrored for the right one
BACK = {'rest': ((-.2, 1.98), 1), 'hang': ((-.2, 1.68), 1), 'down': ((-.22, 1.66), 1), 'cheer': ((-1.0, -1.15), -1), 'high': ((-1.05, -1.4), -1), 'shrug': ((-1.25, .15), -1), 'half': ((-1.05, .2), -1)}
#        from the side: the near arm and the far one
SIDE = {'rest': ((.3, 1.6), None), 'open': ((1.4, .45), (1.6, -.05)), 'clap': ((1.65, .5), (1.45, .3)), 'knee': ((1.6, 1.05), None), 'shin': ((1.0, 1.0), None)}


def person(T, who, x, foot, arms, turn=False, up=0, child=None):
    """One of them, feet on row `foot`; up: rows off the ground in a hop; child: the arms of the one on the shoulders."""
    S, C = Tones(), WHO[who]
    rows, u, sh, (l, r) = BODY[who]
    y = 60 - sh
    if who in ('gran', 'girl', 'mum'):
        S.sprite(rows, u, 60, C)
        (dx, dy), side = BACK[arms]
        arm(S, who, (l, y), (dx, dy), side)
        arm(S, who, (r, y), (-dx, dy), -side)
    else:
        near, far = SIDE[arms]
        if far:
            arm(S, who, (r, y), far, 1, True)
        if who == 'wheel':
            chair(S)
        if child:
            rider(S, child, False)
        S.sprite(rows, u, 60, C)
        if child:
            rider(S, child, True)
        arm(S, who, (l, y), near, 1, pocket=arms == 'rest')
        if who == 'wheel':
            wheels(S)
    ys, xs = np.nonzero(S.step >= 0)
    for v, w in zip(ys, xs):
        T.dot(x + (32 - w if turn else w - 32), foot - up + v - 60, S.names[S.name[v, w]], S.step[v, w])


def chair(S):
    """The seat back and its grip, behind the one who sits in it."""
    C = WHO['wheel']
    for y in range(52, 57):
        S.dot(29, y, *C['f'])
    S.dot(28, 53, *C['t'])
    S.dot(27, 53, *C['t'])


def wheels(S):
    C = WHO['wheel']
    S.sprite(['.ttt.', 't...t', 't...t', 't...t', '.ttt.'], 27, 60, C)
    S.sprite(['tt', 'tt'], 34, 60, C)


def rider(S, arms, front):
    """The child on the shoulders: head, coat and far leg behind the adult's head, then the near leg over the shoulder and down the chest."""
    C = WHO['kid']
    if not front:
        S.sprite(CHILD, 27, 50, C)
        for y, c in ((53, 'k'), (54, 'k'), (55, 'k'), (56, 'B')):
            S.dot(34, y, *C[c])
    else:
        for x, y, c in ((29, 51, 'j'), (30, 51, 'j'), (30, 52, 'j'), (31, 52, 'j'), (31, 53, 'j'), (32, 53, 'j'), (33, 54, 'j'), (33, 55, 'j'), (33, 56, 'b'), (34, 56, 'b')):
            S.dot(x, y, *C[c])
        arm(S, 'kid', (31.0, 47), (1.35, .6), -1, True)                       # one hand always in the grown-up's hair
        arm(S, 'kid', (29.6, 47), {'rest': (.35, 1.9), 'open': (-1.05, -1.2), 'clap': (-1.05, -.6)}[arms], -1)


# ---- the pigeons: sitting, and three views of a flight, facing right
BIRD = {'grey': dict(k=('mo_steel', 1.6), n=('mo_cloth_plum', 3.2), m=('mo_steel', 5.6), g=('mo_steel', 6.2), W=('mo_steel', 7.6), w=('mo_steel', 4.6), t=('mo_steel', 3.0), b=('mo_steel', .6)),
        'dark': dict(k=('mo_steel', .6), n=('mo_cloth_plum', 3.4), g=('mo_steel', 2.6), W=('mo_steel', 4.0), w=('mo_steel', 1.8), t=('mo_steel', 1.0), b=('mo_steel', 3.4)),
        'rust': dict(k=('mo_sparrow', 2.6), n=('mo_sparrow', 3.4), g=('mo_sparrow', 5.0), W=('mo_sparrow', 6.6), w=('mo_sparrow', 4.0), t=('mo_sparrow', 7.6), b=('mo_hair', 1.0)),
        'pale': dict(k=('mo_steel', 3.4), n=('mo_cloth_plum', 5.0), g=('mo_steel', 8.4), W=('mo_steel', 9.6), w=('mo_steel', 7.0), t=('mo_steel', 4.0), b=('mo_steel', 3.4))}
WING = {'sit': ['...kk.', '...nkb', '.gWWn.', 'twwgg.'], 'round': ['..kk..', '..nkb.', '.gWWmg', 'twwgg.'],
        'up': ['.w.....', '.wW....', '..WWkk.', '.wWgnkb', 'ttgg...'], 'down': ['.....kk', '.gggnkb', 'ttgWW..', '..wW...', '.ww....'], 'mid': ['.....kk.', 'wwWWgnkb', '..wWgg..', 'ttg.....'], 'land': ['w......', 'wW..kk.', '.wWgnkb', '..ggg..', '.tt....']}


def pigeon(T, coat, view, x, y, left=False):
    """A pigeon; x, y: the middle of its body."""
    rows = WING['round' if coat == 'grey' and view == 'sit' else view]        # the grey one sits with its breast puffed out
    n = len(rows[0])
    T.sprite(rows, int(x) - n // 2, y + 1 + (view in ('up', 'mid')) + (view in ('down', 'land')) * 2, BIRD[coat], left)


#        where the four sit in the top bowl (from its middle, coat, looks left); how they leave and come back: pose -> column, row, view, looks left
SEAT = ((21, 'grey', True), (27, 'rust', False), (36, 'dark', True), (42, 'pale', True))
AWAY = {True: ({27: (19, 27, 'up', 1), 28: (16, 24, 'down', 1), 29: (13, 20, 'mid', 1), 30: (10, 16, 'up', 1), 31: (7, 12, 'down', 1), 0: (6, 8, 'mid', 1), 1: (10, 4, 'up', 0), 2: (16, 4, 'mid', 0), 3: (19, 8, 'down', 0), 4: (12, 9, 'mid', 1), 5: (5, 15, 'up', 1), 6: (4, 24, 'mid', 0), 7: (11, 36, 'land', 0)},
               {27: (26, 25, 'up', 1), 28: (25, 20, 'down', 1), 29: (23, 15, 'up', 1), 30: (21, 10, 'down', 1), 31: (19, 5, 'mid', 1), 0: (15, 1, 'up', 1), 16: (4, 14, 'mid', 0), 17: (14, 21, 'down', 0), 18: (23, 25, 'land', 0)},
               {27: (38, 25, 'up', 0), 28: (40, 20, 'mid', 0), 29: (44, 15, 'down', 0), 30: (48, 11, 'up', 0), 31: (52, 7, 'mid', 0), 0: (57, 4, 'up', 0), 1: (62, 0, 'down', 0), 17: (58, 11, 'up', 1), 18: (49, 18, 'mid', 1), 19: (36, 25, 'land', 1)},
               {27: (45, 27, 'mid', 0), 28: (49, 25, 'up', 0), 29: (53, 22, 'down', 0), 30: (56, 19, 'mid', 0), 31: (59, 17, 'up', 0), 0: (62, 14, 'mid', 0), 15: (61, 20, 'down', 1), 16: (53, 25, 'mid', 1), 17: (46, 27, 'land', 1)}),
        False: ({27: (16, 36, 'up', 1), 28: (12, 34, 'down', 1), 29: (7, 31, 'mid', 1), 30: (5, 26, 'up', 1), 31: (4, 21, 'down', 1), 0: (4, 15, 'up', 1), 1: (4, 9, 'mid', 0), 2: (5, 7, 'down', 0), 3: (5, 12, 'mid', 0), 4: (4, 17, 'mid', 1), 5: (4, 23, 'up', 0), 6: (4, 28, 'mid', 0), 7: (11, 37, 'land', 0)},
                {27: (26, 32, 'mid', 1), 28: (22, 30, 'mid', 1), 29: (18, 30, 'down', 1), 30: (12, 33, 'mid', 1), 31: (6, 32, 'up', 1), 0: (1, 31, 'mid', 1), 15: (1, 32, 'mid', 0), 16: (10, 32, 'down', 0), 17: (18, 33, 'mid', 0), 18: (25, 34, 'land', 0)},
                {27: (37, 31, 'mid', 0), 28: (42, 30, 'mid', 0), 29: (48, 31, 'down', 0), 30: (54, 31, 'mid', 0), 31: (59, 28, 'up', 0), 0: (60, 22, 'down', 0), 1: (61, 16, 'up', 0), 2: (63, 10, 'mid', 0), 17: (60, 27, 'up', 1), 18: (50, 31, 'mid', 1), 19: (36, 32, 'land', 1)},
                {27: (47, 35, 'up', 0), 28: (51, 34, 'down', 0), 29: (56, 35, 'mid', 0), 30: (61, 34, 'up', 0), 15: (61, 34, 'down', 1), 16: (53, 33, 'mid', 1), 17: (46, 34, 'land', 1)})}
HOME = (20, 19, 20, 18)                                                       # the pose in which each sits in the bowl again


def flock(T, art, p):
    top = PLAN[art]['top']
    if 16 <= p < 27:                                                          # the straws of a nest: three stick up from the bowl, one hangs past the end of its rim
        for x, y, s in ((25, -1, 5), (24, -2, 6), (23, -3, 6), (30, -1, 5), (30, -2, 6), (39, -1, 5), (38, -2, 6), (19, 0, 6), (18, 1, 5), (18, 2, 5)):
            T.dot(x, top + y, 'mo_mustard', s)
    for i, (x, coat, left) in enumerate(SEAT):
        if p in AWAY[art][i]:
            x, y, view, left = AWAY[art][i][p]
            pigeon(T, coat, view, x, y, bool(left))
        elif HOME[i] <= p < 27:
            hop = p == 21 and i in (1, 2)
            pigeon(T, coat, 'up' if hop else 'sit', x + (hop and (i * 2 - 3)), top - 2 - 3 * hop, left)
        elif i == 0 and 8 <= p < 19:
            pigeon(T, coat, 'sit', 13, 42, 11 <= p < 14)
        elif i == 0 and p == 19:
            pigeon(T, coat, 'up', 17, top + 2, False)


# ---- who does what, pose by pose
GRAN = {0: 'cheer', 2: 'half', 4: 'cheer', 6: 'half', 8: 'rest', 28: 'half', 30: 'cheer'}
GIRL = {0: 'high', 1: 'cheer', 3: 'high', 5: 'cheer', 7: 'high', 9: 'half', 12: 'down', 21: 'half', 22: 'down', 27: 'half', 29: 'cheer'}
MUM = {0: 'cheer', 2: 'high', 4: 'cheer', 6: 'high', 8: 'cheer', 11: 'hang', 23: 'shrug', 25: 'hang', 28: 'half', 31: 'cheer'}
CLAP = {0: 'open', 1: 'clap', 3: 'open', 5: 'clap', 7: 'open', 9: 'clap', 11: 'rest', 29: 'clap', 31: 'open'}
TALL = {0: 'clap', 2: 'open', 4: 'clap', 6: 'open', 8: 'clap', 10: 'rest', 28: 'open', 30: 'clap'}
KID = {0: 'open', 2: 'clap', 4: 'open', 6: 'clap', 8: 'rest', 27: 'open', 29: 'clap', 31: 'open'}


def people(T, p):
    person(T, 'gran', 5, 60, at_pose(GRAN, p))
    person(T, 'tall', 60, 60, at_pose(TALL, p), turn=True)
    person(T, 'dad', 15, 62, 'shin', child=at_pose(KID, p))
    person(T, 'girl', 26, 63, at_pose(GIRL, p), up=p in (1, 5))
    person(T, 'mum', 37, 63, at_pose(MUM, p))
    c = at_pose(CLAP, p)
    person(T, 'wheel', 48, 62, 'knee' if c == 'rest' else c, turn=True)

def scene(p, art):
    p %= BEATS
    T = Tones()
    park(T, art)
    fountain(T, art, p)
    flock(T, art, p)
    people(T, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'fountain day')


if __name__ == '__main__':
    skies = {'the noon sky': [(y, pk.shade('mo_fountainnoon', s)) for y, s in ((0, 0), (24, .2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
