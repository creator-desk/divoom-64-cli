"""rose-harvest-dawn: a donkey that eats the rose harvest out of the sack of the donkey in front, in the Dadès valley at sunrise; the opener of the Morocco series, for 8 May 2028, on a 64x64 LED panel.

The picture. The first sun is on the tops of bare red cliffs; everything below them still lies in blue shade. At their foot stand three low flat-roofed earth houses, then come a far rose hedge, a strip of green barley, a second long hedge full of small loose pink roses, and a plot of barley. Two donkeys stand one behind the other on the path, a cool grey one and a grey-brown one, each with sacks on its flanks and roses heaped out of the top. Three people pick at the hedge behind them: an older woman with a straw hat, white hair and a moss-green cardigan, a woman with a plain turquoise headscarf and a long mustard dress, who gathers the roses in her held-up pale apron, and a young man with short black hair and a light-blue shirt with a basket.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The donkey behind has two full sacks of its own. It stretches its neck and eats the roses out of the sack in front, bite by bite, and lifts its head to chew, ears up. The heap sinks from four rows of roses to none, the sack stands hollow and then goes slack, while the picker beside it, her back turned, fills her apron. The apron is full; she turns round. The thief's head comes up. In the next pose it hangs low, its eye is shut, its ears have flopped, and it is as fast asleep as the one in front, which has slept all along. She looks at the slack sack, and at the sleeper.

How the loop closes. There is nothing to be proved. She tips the new roses into the sack, which fills to the brim, and turns back to the hedge with the empty apron. One ear rises and one eye opens; the head comes over the full heap, and at the last pose the muzzle is in it, as in the first.

The face. The light text pair stands on the deep sky before the sun, which is plain and dark down to row 24 and gets paler only just over the cliffs. For it the skyline is a wide low saddle that rises only at the right, past the text. The donkeys, sacks and people are the same as on the art version, seven rows lower. The art version has more light in the sky, higher cliffs and one more rose hedge in front.

Facts, each from a page that was read. Journal of Genetic Engineering and Biotechnology (2024): damask roses in the Dadès and the Rose valley grow as hedges round the cultivated land, some 3250 km of them; the flowers are 4.8 to 8.2 cm wide with 25 to 50 petals. The Society of Cosmetic Chemists' library: the hedges protect small fields of grain. Kuwait Times: picking starts at dawn, before the sun harms the petals, in April and May; a picker brings in about 20 kg a day. Scientia Horticulturae (2013): flowers picked at four in the morning hold the most oil, those of two in the afternoon the least. The National: workers carry the roses from the field in sacks. Take Your Backpack: barley is green along the river in April and May. Hayvansal Üretim (2012), a review of donkey sizes: working donkeys in Morocco stand 82 to 129 cm at the withers, and mouse grey is the commonest coat. Animal Diversity Web: white muzzle, white round the eyes, white belly. Frontiers in Veterinary Science (2022): donkeys carry up to half of their own weight, and a British guideline says 50 kg.

Sizes, at 11 px to the metre. The people are 17 to 20 px high, the woman with the scarf the tallest because of the cloth and a large head. The donkeys are 14 px at the withers, 1.25 m, near the upper end of the Moroccan ones. Their heads and ears are about one and a half times and twice as large as in life, or nobody could tell that one is chewing. A rose of 6.5 cm would be under one pixel; here they are one to three, two to three times too large. The sacks are 9 px wide, 80 cm; no page gave the weight of a full one, but petals are light and two sacks are far less than a few pickers' day.

Where it departs from them. No page read shows donkeys at this harvest, and none gave the height of the hedges in the Dadès; they are drawn a little over the hip. The scarf is turquoise because mustard was fair hair at this size and plum was dyed hair.

Set here for the series: the ramps `ma_*` listed below as new, both text pairs, the light pair on a deep dawn sky; `cliffs` with a sun line, `hedge`, `donkey` with heads drawn by hand, `load`, and `picker` with `joint` and `arm` for people of 18 px."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rose-harvest-dawn'
FRAMES, SPEED = 48, 200
META = {"title": "Rose Harvest", "category": "nature",
        "description": "Sunrise in the Dadès valley in Morocco. The first sun is on the red cliffs, the fields still lie in blue shade, and the pink roses have to be in before it gets warm. One donkey has two full sacks of its own on its back. The roses in front taste better. It eats the heap down bite by bite, and when the picker turns round, it is fast asleep. "
                       "#morocco #roses #donkey #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ma_dadesdawn': pk.make_ramp(['#142654', '#264884', '#5672AC', '#A698BC', '#ECBEB2', '#FFECD2']),
    'ma_cliffdawn': pk.make_ramp(['#4A2238', '#8A3C3A', '#C66648', '#EC9868', '#FCC898', '#FFEED2']),
    'ma_cliffblue': pk.make_ramp(['#1C1E42', '#363660', '#5C5080', '#8A7092', '#BE9EA6', '#ECD6C8']),
    'ma_rosehedge': pk.make_ramp(['#0C222E', '#18403C', '#306449', '#67925C', '#ACC484', '#EAF0C8']),
    'ma_damask': pk.make_ramp(['#5A1644', '#9E2E68', '#DE5E92', '#F896B6', '#FFCAD4', '#FFF2EE']),
    'ma_barleygreen': pk.make_ramp(['#12343A', '#265C46', '#528C50', '#94BC60', '#D2DE92', '#F8F8D4']),
    'ma_valleyearth': pk.make_ramp(['#282440', '#4A3E5A', '#786072', '#AA8A84', '#D8BC9E', '#F8E8CC']),
    'ma_donkeygrey': pk.make_ramp(['#181A28', '#3A3C4E', '#6A6A78', '#9C9A9E', '#D0CAC2', '#F8F2E6']),
    'ma_donkeyumber': pk.make_ramp(['#1C141C', '#3E3034', '#685450', '#967E74', '#C8B4A2', '#F4E8D4']),
    'ma_jutesack': pk.make_ramp(['#3E2C3A', '#745648', '#B08E68', '#DABE90', '#F4E2BC', '#FFF8E2']),
    'ma_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'ma_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'ma_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'ma_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ma_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ma_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    # ---- carried over through North Carolina's opener from earlier series, colours unchanged
    'ma_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ma_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ma_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ma_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('ma_dadesdawn', 'ma_cliffdawn', 'ma_cliffblue', 'ma_valleyearth')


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

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


# ---- the plan, in the rows of the face version; the art version lifts the fields and everybody in them, and opens a rose hedge in front
LIFT = {False: 0, True: 7}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the red cliffs: a skyline, gullies that run down it, and the line down to which the sun has come
SKYLINE = {False: ((0, 3, 7, 10, 13, 17, 22, 27, 31, 35, 40, 45, 48, 50, 53, 54, 57, 58, 64), (21, 20.4, 21.6, 24, 26.4, 27.4, 27, 28.6, 27.6, 27, 28, 27, 24.6, 21.4, 20.6, 16.6, 15.4, 12, 11.4)),
           True: ((0, 4, 8, 12, 16, 21, 26, 30, 34, 39, 44, 47, 51, 52, 56, 57, 64), (12.6, 11.4, 12.6, 16, 18, 17, 19.6, 18, 17.4, 19, 16.6, 13.4, 12.4, 8.6, 7.6, 4.4, 4.2))}
SUNLINE = {False: ((0, 10, 18, 30, 40, 50, 56, 64), (27, 29, 31, 32, 31.4, 29, 26, 24)), True: ((0, 10, 20, 32, 42, 52, 64), (19, 21, 23.4, 24, 23, 18.6, 15.6))}
SKY = {False: ((0, 10, 17, 24, 27, 30), (.3, .7, 1.1, 1.6, 3.2, 5.4)), True: ((0, 5, 10, 15, 20), (1.4, 2.6, 4.2, 6.0, 7.4))}


def cliffs(T, art):
    T.put(YY >= 0, 'ma_dadesdawn', whole(np.interp(YY, *SKY[art]), 4))
    jag = 1.2 * (vn(XX / 2.9, 0 * XX, 1.0, 3) - .5) + 1.2 * (vn(XX / 5.1, 0 * XX, 1.0, 5) - .5)
    top = np.round(np.interp(XX, *SKYLINE[art]) + jag)
    top = np.maximum(top, np.minimum(shifted(top, 1, 0) + 99 * (XX == 0), shifted(top, -1, 0) + 99 * (XX == N - 1)))        # no lone pinnacles
    d = YY - top
    rock = d >= 0
    # gullies: ribs that wander as they go down, wider toward the foot
    u = XX + 1.6 * np.sin(YY / 5.3 + XX / 17.0) + .10 * d * np.sin(XX / 6.0)
    rib = np.sin(u * 1.02 + 2.2 * vn(XX / 7.0, YY / 16.0, 1.0, 8)) + .7 * np.sin(u * .43 + 1.0)
    ledge = vn(XX / 9.0, YY / 1.7, 1.0, 12) > .74
    sun = np.round(np.interp(XX, *SUNLINE[art]) + 1.6 * np.sin(XX / 3.1) * .8 + .8 * rib)
    lit = rock & (YY < sun)
    lit &= shifted(lit, 1, 0) | shifted(lit, -1, 0)                           # no light one column wide
    T.put(rock, 'ma_cliffblue', whole(3.2 + .55 * np.clip(rib, -1, 1) + .4 * ledge + .03 * d, 2))
    T.put(lit, 'ma_cliffdawn', whole(5.3 + 1.0 * np.clip(rib, -1.3, 1) + .5 * ledge - .05 * d, 2))
    T.put(lit & (rib < -.75), 'ma_cliffdawn', 3.0)
    T.put(lit & (d == 0) & (rib > -.4), 'ma_cliffdawn', 7.4)


# ---- the fields, all in blue shade
def houses(T, up):
    """A few low earth houses at the foot of the cliffs, flat-roofed, none of them tall."""
    for x, w, h, t in ((25, 3, 2, 4.4), (28, 5, 4, 5.4), (33, 4, 3, 4.8)):
        y = 34 - up
        T.put((XX >= x) & (XX < x + w) & (YY > y - h) & (YY <= y), 'ma_valleyearth', t)
        T.put((XX >= x) & (XX < x + w) & (YY == y - h + 1), 'ma_valleyearth', t + 1.4)
    for x, y in ((29, 33), (35, 34)):
        T.dot(x, y - up, 'ma_valleyearth', 2.0)


BLOOM = {'a': ['Pp', 'pd'], 'b': ['pP.', 'ppd'], 'g': ['.p', 'pP', 'dp'], 'h': ['ppP', '.dp'], 'k': ['Pp', 'pp', '.d'], 'c': ['P'], 'd': ['pP', '.d'], 'e': ['Pp'], 'f': ['.Pp', 'ppd']}
ROSE = {'P': ('ma_damask', 6.6), 'p': ('ma_damask', 5.0), 'd': ('ma_damask', 3.4)}
DEEP = {'P': ('ma_damask', 4.6), 'p': ('ma_damask', 3.6), 'd': ('ma_damask', 2.4)}


def hedge(T, top, foot, seed, tone, flowers, up):
    """A long rambling hedge: an uneven top, leaves in clumps, long loose shoots, and roses in clusters of unlike size, some of them deep in the shade."""
    x = XX
    crown = np.round(top(x) + 2.4 * (vn(x / 3.7, 0 * x, 1.0, seed) - .5) + 1.2 * (vn(x / 1.6, 0 * x, 1.0, seed + 1) - .5)) - up
    base = np.round(foot(x)) - up
    on = (YY >= crown) & (YY <= base)
    f = (YY - crown) / np.maximum(1, base - crown)
    clump = vn(XX / 2.6, YY / 1.9, 1.0, seed + 2) - .5
    T.put(on, 'ma_rosehedge', whole(tone + 2.6 * clump - 1.5 * f + .5 * (YY == crown), 2))
    for kind, u, v, deep in flowers:
        T.sprite(BLOOM[kind], u, v - up, DEEP if deep else ROSE)


#        cluster, column, row of its last row, in shade
FAR_ROSES = (('e', 1, 36, 1), ('c', 5, 35, 1), ('e', 12, 36, 1), ('c', 17, 35, 1), ('e', 21, 36, 1), ('e', 29, 36, 1), ('c', 34, 36, 1), ('e', 37, 35, 1), ('c', 50, 36, 1), ('e', 53, 35, 1), ('c', 61, 36, 1), ('e', 62, 35, 1))
ROSES = (('b', 0, 42, 0), ('a', 2, 46, 1), ('d', 12, 41, 0), ('c', 14, 43, 0), ('f', 13, 46, 1), ('e', 18, 40, 0), ('b', 20, 44, 0), ('c', 24, 42, 1), ('a', 27, 41, 0), ('d', 29, 45, 1), ('c', 32, 41, 0), ('e', 35, 43, 1),
         ('f', 50, 42, 0), ('c', 49, 44, 1), ('b', 52, 46, 1), ('c', 53, 40, 0), ('a', 61, 42, 0), ('e', 52, 44, 0), ('d', 62, 46, 0),
         ('c', 10, 44, 1), ('c', 16, 40, 0), ('c', 23, 40, 0), ('e', 25, 45, 0), ('c', 31, 43, 1), ('c', 36, 41, 0), ('c', 38, 45, 1), ('c', 48, 41, 0), ('d', 27, 46, 1), ('c', 63, 40, 0), ('c', 22, 46, 1))


def fields(T, art):
    up = LIFT[art]
    y = YY + up
    T.put(y >= 34.5 + .5 * np.sin(XX / 9.0), 'ma_barleygreen', whole(2.8 + .5 * (vn(XX / 5.0, YY * 1.4, 1.0, 21) - .5), 2))
    houses(T, up)
    hedge(T, lambda x: 34.6 + .3 * np.sin(x / 6.0), lambda x: 36.4 + 0 * x, 31, 2.4, FAR_ROSES, up)
    T.put((y >= 37) & (y < 41), 'ma_barleygreen', whole(3.6 + .9 * (vn(XX / 1.2, YY / 2.0, 1.0, 22) - .5), 2))
    hedge(T, lambda x: 38.4 + .5 * np.sin(x / 7.0 + 1), lambda x: 47 + 0 * x, 41, 3.4, ROSES, up)
    T.put((y >= 48) & (y < 51), 'ma_valleyearth', whole(3.6 + .6 * (vn(XX / 4.0, YY / 1.1, 1.0, 27) - .5), 2))     # the trodden bank between hedge and barley
    # the plot behind the donkeys: green barley, knee-high, its ears a little lighter
    tall = np.round(51.2 + 1.2 * (vn(XX / 3.1, 0 * XX, 1.0, 23) - .5))
    T.put((y >= tall) & (y < 60), 'ma_barleygreen', whole(2.8 + 1.3 * (vn(XX / 1.05, YY / 3.2, 1.0, 24) - .5) - .16 * (y - 52), 2))
    T.put(y == tall, 'ma_barleygreen', whole(4.6 + 1.6 * (vn(XX / 1.9, 0 * XX, 1.0, 25) - .5), 2))
    path = np.round(58.4 + .5 * np.sin(XX / 8.0))
    T.put(y >= path, 'ma_valleyearth', whole(4.8 + .7 * (vn(XX / 5.0, YY / 1.1, 1.0, 26) - .5) - 1.0 * (y == path), 2))


def front(T, art):
    """What stands nearest: on the art version the next hedge with its roses, on the face a few tips of barley."""
    if art:
        hedge(T, lambda x: 59.2 - 2.2 * np.exp(-((x - 60) / 8.0) ** 2) - 1.6 * np.exp(-(x / 7.0) ** 2), lambda x: 64 + 0 * x, 51, 4.0,
              (('k', 1, 62, 0), ('b', 6, 63, 0), ('c', 11, 61, 0), ('a', 14, 63, 1), ('h', 20, 62, 0), ('e', 26, 61, 0), ('g', 31, 63, 0), ('c', 35, 62, 1), ('b', 39, 63, 0), ('d', 45, 62, 0), ('k', 50, 63, 1), ('g', 55, 61, 0), ('h', 59, 62, 0)), 0)
        for x, y in ((7, 63), (21, 62), (31, 62), (40, 63), (59, 61)):          # leaves in front of some of them
            T.sprite(['.l', 'lk'], x, y, {'l': ('ma_rosehedge', 5.4), 'k': ('ma_rosehedge', 3.6)})


# ---- the donkeys, their noses to the right: one body, and heads drawn by hand
BODY = ['...lllllllllll..',
        '..mmmmmmmmmmmmm.',
        '.Tmmmmmmmmmmmmmm',
        '.Tmmmmmmmmmmmmmm',
        '.Tmmmmmmmmmmmmmm',
        '.T.mmmmmmmmmmmm.',
        '.T.mmbbbbbbbmmm.',
        '.T.mmsbbbb.smm..',
        'tT.mm.s...s.mm..',
        'tt.mm.s...s.mm..',
        '...mm.s...s.mm..',
        '...mm.s...s.mm..',
        '...mm.s...s.mm..',
        '...KK.k...k.KK..']
#      name: rows, column of the first letter from the body's, how many rows its last row lies under the back's first
HEADS = {
    'rest': (['.....e..e.....',
              '.....ei.ei....',
              '.....ei.ei....',
              '......ei.ei...',
              '......eieei...',
              '.....hmmmmm...',
              '....hmmmmpp...',
              '...hmmmmmopm..',
              '..hmmmmmmmmmm.',
              '..hmmmmmmmmwww',
              '.hmmmmmlmmwwNw',
              '.hmmmmmm.wwwww',
              'hmmmmmmm..uuu.',
              'mmmmmmmm......',
              'mmmmmmm.......'], 9, 2),
    'over': (['.....ee...ee.........',
              '.....eie..eie........',
              '......eie..ei........',
              '.......eie.eie.......',
              '........eimmeim......',
              '......hhhmmmmmmpp....',
              '....hhmmmmmmmmmopmm..',
              '..hhmmmmmmmmmmmmmwww.',
              '.hmmmmmmmmmmmmmmwwwNw',
              '.hmmmmmmmm...mmmwwwww',
              'hmmmmmmmm.......uuuu.',
              'mmmmmmmm.............',
              'mmmmmmm..............',
              'mmmmmmm..............',
              'mmmmmmm..............',
              'mmmmmmm..............'], 8, 4),
    'chew': (['.......ee..ee........',
              '.......eie.eie.......',
              '.......eie..eie......',
              '........eie.eie......',
              '........eimmeim......',
              '......hhhmmmmmmpp....',
              '....hhmmmmmmmmmopmm..',
              '..hhmmmmmmmmmmmmmwww.',
              '.hmmmmmmmmmmlmmmwwwNw',
              '.hmmmmmmmm..mmmmwwwww',
              'hmmmmmmmm......uu....',
              'mmmmmmmm........uuuu.',
              'mmmmmmm..............',
              'mmmmmmm..............',
              'mmmmmmm..............',
              'mmmmmmm..............'], 8, 4),
    'high': (['...eee....ee.........',
              '....eiiee.eie........',
              '......eiieeiem.......',
              '.......hhmmmmmpp.....',
              '.....hhmmmmmmmopmm...',
              '...hhmmmmmmmmmmmmwww.',
              '..hmmmmmmmmm.mmmmwwNw',
              '.hmmmmmmmm.....mwwwww',
              'hmmmmmmmm.......uuuu.',
              'mmmmmmmm.............',
              'mmmmmmm..............'], 9, 1),
    'low': (['..eee...ee...........',
              '...eiiee.eie.........',
              '.....eiieeiie........',
              '....hhhhmmmmm........',
              '..hhmmmmmmmmppm......',
              '.hmmmmmmmmmmopmmm....',
              'hmmmmmmmmmmmmmmmmw...',
              'mmmmmmmmm..mmmmwwww..',
              'mmmmmmmm.....mwwwNw..',
              'mmmmmmm.......uwwww..',
              '...............uuu...'], 9, 2),
    'sham': (['.....ee.....ee.',
              '....eiiee.eiie.',
              '..hhheeimmei...',
              '.hmmmmmmmmmm...',
              'hmmmmmmmmmpp...',
              'mmmmmmmmmmccm..',
              'mmmmmmmmmmmmm..',
              'mmmmmmmm.mlmm..',
              'mmmmmmm..mmmmw.',
              'mmmmmm....wwww.',
              '..........wwNww',
              '...........uuu.'], 9, 8),
    'peek': (['......e........',
              '......ei....ee.',
              '......eie.eiie.',
              '..hhhheimmem...',
              '.hmmmmmmmmmpp..',
              'hmmmmmmmmmmop..',
              'mmmmmmmmmmmmm..',
              'mmmmmmmmmmmmm..',
              'mmmmmmmm.mlmm..',
              'mmmmmmm..mmmmw.',
              'mmmmmm....wwww.',
              '..........wwNww',
              '...........uuu.'], 9, 8),
    'doze': (['hhhhhhhh.ee..ee.....',
            'mmmmmmm..eme.eme....',
            'mmmmmmmm.eim.eim....',
            'mmmmmmmmm.eim.eim...',
            'mmmmmmmmmmeimmeim...',
            'mmmmmmmmmmmmmmmmm...',
            'mmmmmmmmm.mmmmppmm..',
            'mmmmmmm....mmmccmmm.',
            'mmmmmm......mmmmmww.',
            '.............mmwwwww',
            '..............wwwNww',
            '...............uuuu.'], 11, 11),
    'flick': (['hhhhhhhh.....ee.....',
             'mmmmmmm..ee..eme....',
             'mmmmmmmm.eme.eim....',
             'mmmmmmmmm.eim.eim...',
             'mmmmmmmmmmeimmeim...',
             'mmmmmmmmmmmmmmmmm...',
             'mmmmmmmmm.mmmmppmm..',
             'mmmmmmm....mmmccmmm.',
             'mmmmmm......mmmmmww.',
             '.............mmwwwww',
             '..............wwwNww',
             '...............uuuu.'], 11, 11)}
COATS = {'thief': dict(l=('ma_donkeygrey', 6.6), m=('ma_donkeygrey', 5.6), s=('ma_donkeygrey', 3.0), b=('ma_donkeygrey', 7.4), T=('ma_donkeygrey', 3.4), t=('ma_donkeygrey', 1.0), K=('ma_donkeygrey', .6), k=('ma_donkeygrey', .6),
                       h=('ma_donkeygrey', 2.0), e=('ma_donkeygrey', 3.0), i=('ma_donkeygrey', 7.4), p=('ma_donkeygrey', 8.2), o=('ma_donkeygrey', 0), w=('ma_donkeygrey', 9.0), N=('ma_donkeygrey', 3.0), u=('ma_donkeygrey', 7.0), c=('ma_donkeygrey', 1.0)),
         'front': dict(l=('ma_donkeyumber', 5.0), m=('ma_donkeyumber', 4.2), s=('ma_donkeyumber', 2.0), b=('ma_donkeyumber', 6.4), T=('ma_donkeyumber', 2.4), t=('ma_donkeyumber', .6), K=('ma_donkeyumber', .4), k=('ma_donkeyumber', .4),
                       h=('ma_donkeyumber', 1.2), e=('ma_donkeyumber', 2.4), i=('ma_donkeyumber', 6.0), p=('ma_donkeyumber', 7.4), o=('ma_donkeyumber', 0), w=('ma_donkeyumber', 8.4), N=('ma_donkeyumber', 2.4), u=('ma_donkeyumber', 6.4), c=('ma_donkeyumber', .8))}
THIEF, FRONT, BACK = 5, 28, 48                                               # first columns of the two bodies, and the row of their backs


def donkey(T, who, x, look, up, dx=0, dy=0):
    C = COATS[who]
    T.sprite(BODY, x, BACK + len(BODY) - 1 - up, C)
    rows, u, v = HEADS[look]
    T.sprite(rows, x + u + dx, BACK + v + dy - up, C)


# ---- the sacks: one on each flank, open at the top, with roses heaped in them
SACK = ['.rrrrrrrr.',
        '.jjjjjjjv.',
        'jJjjjjjjjv',
        'jJjjjjjjvv',
        'jjjjjjjjvv',
        '.jjjjjjvv.',
        '..vvvvvv..']
#       the heap, level by level, from the hollow sack to the full one: its rows stand on the rim
HEAP = {1: ['.pdpPppd..'],
        2: ['..pPp.p...', '.PppdpPpd.'],
        3: ['...Pp.....', '.pPppdPp..', 'PppdpPppdp'],
        4: ['..Pp..p...', '.PppdPpp..', 'pppPppdpPp', 'pdPppdpppd'],
        5: ['...pPp....', '..PppdpPp.', '.pppPppdpp', 'pPpdpppPpd', 'ppdpPpdppd']}
SLACK = ['..rrrrrr..',
         '..ooooooo.',
         '..rjjjjv..',
         '..jjjjjv..',
         '..jJjjvv..',
         '...jjjv...',
         '...vvvv...']
HALF = ['..rrrrrrr.',
        '..jjjjjjv.',
        '.jJjjjjjv.',
        '.jJjjjjvv.',
        '..jjjjjvv.',
        '..jjjjvv..',
        '...vvvv...']
HOLLOW = ['..rrrrrrr.',
          '..ooooooo.',
          '..jjjjjjv.',
          '.jJjjjjvv.',
          '..jjjjjvv.',
          '..jjjjvv..',
          '...vvvv...']
JUTE = {'r': ('ma_jutesack', 7.2), 'j': ('ma_jutesack', 5.4), 'J': ('ma_jutesack', 6.4), 'v': ('ma_jutesack', 3.6)}


def load(T, x, level, up, both=True):
    """The sack on the near flank with its heap of roses, half empty, eaten out but still half round (.5), or slack (0); with both, the rim and the roses of the far one show beyond it."""
    if both:
        T.sprite(['.pPdp.', 'pPpdPd', 'rrrrrr'], x + 9, BACK - up, {**ROSE, 'r': ('ma_jutesack', 5.0)})
    T.sprite(SACK if level > 1 else HALF if level == 1 else HOLLOW if level else SLACK, x + 3, BACK + 6 - up, {**JUTE, 'o': ('ma_jutesack', .8)})
    if level >= 1:
        T.sprite(HEAP[level], x + 3, BACK - 1 - up, ROSE)


# ---- the pickers, 11 pixels to the metre: each is drawn facing right on a sheet of its own, the middle of the body on column 32, the shoes on row 60
BONE = 2.8                                                                    # both bones of all six arms
WHO = {'her': dict(y=('ma_cloth_teal', 5.0), v=('ma_cloth_teal', 4.0), E=('ma_cloth_teal', 7.0), s=('ma_skinwheat', 5.6), m=('ma_skinwheat', 4.8), e=('ma_hair', 0), d=('ma_skinwheat', 3.0),
                   c=('ma_mustard', 4.6), C=('ma_mustard', 5.6), D=('ma_mustard', 3.2), a=('ma_cloth_white', 8.0), A=('ma_cloth_white', 6.0), b=('ma_hair', 2.0)),
       'him': dict(y=('ma_hair', .8), Y=('ma_hair', 1.8), v=('ma_hair', .4), s=('ma_skincoffee', 4.8), m=('ma_skincoffee', 4.0), e=('ma_hair', 0), d=('ma_skincoffee', 2.4),
                   c=('ma_shirtblue', 6.4), C=('ma_shirtblue', 7.4), D=('ma_shirtblue', 4.8), b=('ma_hair', 2.0), j=('ma_denim', 3.0)),
       'old': dict(y=('ma_jutesack', 7.8), Y=('ma_jutesack', 9.0), v=('ma_jutesack', 5.4), s=('ma_skinchestnut', 5.0), m=('ma_skinchestnut', 4.2), e=('ma_hair', 0), d=('ma_skinchestnut', 2.6), h=('ma_donkeygrey', 7.4),
                   c=('ma_mosswool', 4.4), C=('ma_mosswool', 5.6), D=('ma_mosswool', 3.0), b=('ma_hair', 2.0), j=('ma_denim', 2.4))}
HEAD = {'her': ['..yyyy..', '.yyyyyy.', '.yyyEEE.', 'yyyEsss.', 'yyyEses.', 'yyyEssss', '.yyEmms.', '.yyyEss.', '..yyyEv.', '.yyyvvy.', '.yvvyyy.'],
        'him': ['..YYYy..', '.yyyyyy.', '.yyysss.', '.yysses.', '..ssssss', '..ssmms.', '..sssss.'],
        'old': ['..yYYY..', '..vvvv..', 'yYYYYYYY', '.hhsses.', '.hhsssss', '.hhsmms.', '.h.ssss.']}


def joint(a, c, side):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * BONE + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {BONE}')
    h = float(np.sqrt(max(0, BONE ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


ARMS = []


def arm(S, who, a, c, far, side=1):
    """A long sleeve from shoulder a to wrist c and a hand of two pixels beyond it."""
    C, b = WHO[who], joint(a, c, side)
    ARMS.append((who, 'far' if far else 'near', a, b, c))
    n, s = C['D' if far else 'C']
    S.put(along(a, b, .75) | along(b, c, .7), n, s)
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    for i, j in ((0, 0), (1, 0), (1, -1)):
        S.dot(x + i, y + j, C['s'][0], C['s'][1] - .6 * far)


def picker(T, who, x, foot, near, far, lean=0, look=0, turn=False, apron=None, basket=0):
    """One picker. near, far: the wrists from the shoulder; lean: how far the shoulders are ahead of the hips, in columns; look: the head bent by so many rows; apron: what it does and how many roses lie in it."""
    S, C = Tones(), WHO[who]
    top = 49 + (abs(lean) + 1) // 2                                          # the row of the shoulders
    a, b = (32.0 + lean, top + 1.0), (33.0 + lean, top + .6)
    arm(S, who, b, (b[0] + far[0], b[1] + far[1]), True)
    if who == 'her':
        for j in range(7):
            S.put((YY == 54 + j) & (XX >= 30 - (j > 2)) & (XX <= 34 + (j > 3)), C['c'][0], C['c'][1] - .8 * (XX < 31))
        S.put((YY == 60) & (XX >= 31) & (XX <= 34), *C['b'])
    else:
        S.put((YY >= 54) & (YY < 60) & (XX >= 30) & (XX <= 33), *C['j'])
        S.put((YY == 60) & (XX >= 30) & (XX <= 34), *C['b'])
    for j in range(6):
        q = int(round(lean * (1 - j / 5)))
        S.sprite(['DcccC' if j > 2 * (who == 'her') else '.cccC'], 30 + q, top + j, C)
    if basket:
        S.sprite(BASKET[basket], 34 + lean, 57 + top - 49, {**ROSE, 'r': ('ma_jutesack', 6.0), 'j': ('ma_jutesack', 4.4), 'J': ('ma_jutesack', 3.2)})
    if apron:
        sling(S, C, apron)
    arm(S, who, a, (a[0] + near[0], a[1] + near[1]), False)
    S.sprite(HEAD[who], 28 + lean + (look > 0), top - 1 + look + 3 * (who == 'her'), C)
    lay_over(T, S, x, foot, turn)


def lay_over(T, S, x, foot, turn):
    """Put a sheet over the picture: its column 32 on column x, its row 60 on row `foot`."""
    ys, xs = np.nonzero(S.step >= 0)
    for y, u in zip(ys, xs):
        T.dot(x + (32 - u if turn else u - 32), foot + y - 60, S.names[S.name[y, u]], S.step[y, u])


BASKET = {1: ['.pPd..', 'rrrrrr', 'jJjJjJ', '.JjJj.', '.jJjJ.'], 2: ['..Pp..', '.PpdpP', 'rrrrrr', 'jJjJjJ', '.JjJj.', '.jJjJ.']}
#       the apron, from the waist (column 32) to the two hands: gathered up as a sling with roses in it, or tipped like a chute
SLING = {'hold0': ['a......', 'aA....a', 'aAaaaAa', '.aaaA..'],
         'hold1': ['a......', 'aPp.p.a', 'aAaaaAa', '.aaaA..'],
         'hold2': ['a......', 'aPpPd.a', 'aAaaaAa', '.aaaaA.', '..aA...'],
         'hold3': ['..PpP..', 'apPpdPa', 'aAaaaAa', '.aaaaA.', '..aAA..'],
         'hold4': ['...Pp..', '.PpdpP.', 'aPpPpda', 'aAaaaAa', '.aaaaA.', '..aAA..'],
         'tip3': ['aPp......', 'AapPpPp..', 'AAaadpPpa', '.AAAaaaPp', '...AAAAaa'],
         'tip1': ['aa.......', 'Aaaa.p...', 'AAaaaPpa.', '.AAAaaaPp', '...AAAAaa'],
         'tip0': ['aa.......', 'Aaaa.....', 'AAaaaaaa.', '.AAAaaaaa', '...AAAAaa']}


def sling(S, C, how):
    """An apron held by its two lower corners; its rows end on row 56, and the near hand lies on the rim at its outer end."""
    rows = SLING[how]
    foot = 57 if how[0] == 't' else 56
    S.sprite(rows, 32 + 2 * (how[0] == 't'), foot, {**ROSE, 'a': C['a'], 'A': C['A']})


# ---- what happens, pose by pose
#           first pose: the thief's head, columns and rows it is moved by, is there a rose at its lips
THIEF_AT = {0: ('high', 2, -1, 0), 2: ('over', 0, -3, 1), 3: ('chew', 0, -3, 0), 4: ('over', 0, -3, 0), 5: ('chew', 0, -3, 0), 6: ('high', 2, 0, 0), 8: ('over', 0, -2, 1), 9: ('chew', 0, -2, 0), 10: ('over', 0, -2, 0),
            11: ('low', 1, 0, 0), 13: ('over', 0, -2, 1), 14: ('chew', 0, -2, 0), 15: ('low', 2, 1, 0), 17: ('rest', 0, 0, 0), 18: ('sham', -1, 0, 0), 28: ('peek', -1, 0, 0), 30: ('over', 0, -3, 0), 31: ('high', 2, -1, 0)}
LEVEL = {0: 4, 2: 3, 7: 2, 12: 1, 16: .5, 17: 0, 24: 2, 25: 4, 26: 5}                 # how high the roses lie in the sack in front
#           first pose: near wrist, far wrist, the rest of her pose
PICK, DROP = (5.0, -.6), (5.0, 2.2)
HER_AT = {0: ((4.7, 2.9), PICK, dict(apron='hold1')), 2: ((4.7, 2.9), DROP, dict(apron='hold1')), 4: ((4.7, 2.9), (5.0, .8), dict(apron='hold2')), 6: ((4.7, 2.9), DROP, dict(apron='hold2')), 8: ((4.7, 2.9), PICK, dict(apron='hold3')),
          10: ((4.7, 2.9), DROP, dict(apron='hold3')), 12: ((4.7, 2.9), (5.0, .8), dict(apron='hold3')), 14: ((4.7, 2.9), DROP, dict(apron='hold4')), 17: ((4.7, 2.9), DROP, dict(apron='hold4', turn=True)),
          19: ((4.7, 2.9), DROP, dict(apron='hold4', turn=True, look=1)), 22: ((4.7, 2.9), DROP, dict(apron='hold4', turn=True)), 24: ((4.4, 3.4), (4.4, 3.3), dict(apron='tip3', turn=True, lean=2)),
          25: ((4.4, 3.4), (4.4, 3.3), dict(apron='tip1', turn=True, lean=2)), 26: ((4.4, 3.4), (4.4, 3.3), dict(apron='tip0', turn=True, lean=2)), 27: ((4.7, 2.9), DROP, dict(apron='hold0', turn=True)), 28: ((4.7, 2.9), (5.0, .8), dict(apron='hold0')), 30: ((4.7, 2.9), PICK, dict(apron='hold0'))}
HIM_AT = {0: (4.8, -.4), 3: (4.0, 1.8), 9: (4.9, .6), 13: (4.0, 1.8), 20: (4.8, -.4), 23: (4.0, 1.8)}
OLD_AT = {0: (3.8, 3.0), 5: (4.8, 1.6), 9: (3.8, 3.0), 15: (5.0, .9), 19: (3.8, 3.0), 26: (4.8, 1.6), 29: (3.8, 3.0)}
FLICK = (3, 12, 20, 21, 29)                                                   # the poses in which the one in front turns an ear


_STILL = {}


def scene(p, art):
    p %= BEATS
    up = LIFT[art]
    if art not in _STILL:
        _STILL[art] = Tones()
        cliffs(_STILL[art], art)
        fields(_STILL[art], art)
    T = _STILL[art].copy()
    picker(T, 'old', 5, 47 - up, (4.2, 3.0), at_pose(OLD_AT, p), lean=2, look=1, basket=1)
    picker(T, 'him', 56, 47 - up, (4.4, 3.2), at_pose(HIM_AT, p), basket=2)
    near, far, how = at_pose(HER_AT, p)
    picker(T, 'her', 43, 48 - up, near, far, **how)
    donkey(T, 'front', FRONT, 'flick' if p in FLICK else 'doze', up)
    load(T, FRONT, at_pose(LEVEL, p), up, False)
    look, dx, dy, rose = at_pose(THIEF_AT, p)
    donkey(T, 'thief', THIEF, look, up, dx, dy)
    load(T, THIEF, 5, up)
    if rose:
        T.sprite(['Pp', '.p'], THIEF + 28, 47 + dy - up, ROSE)
    front(T, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'rose harvest')


if __name__ == '__main__':
    skies = {'the dawn sky': [(y, pk.shade('ma_dadesdawn', s)) for y, s in ((0, .3), (17, 1.1), (24, 1.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
