"""ksar-dusk: people cross the shallow river below Aït Benhaddou on a row of sacks and stones, and a dog has taken the middle one; for the Morocco series, 13 May 2028, on a 64x64 LED panel.

The picture. The last red light is on a hill of earth houses: flat roofs, straight walls and corner towers that taper, each with worn battlements, a darker frieze and one deep slit under them. Behind them the sky goes from ink blue through violet to rose. Some windows are lit, one pixel each. Two date palms and low green gardens stand along the far bank, almond trees at the right hide the way up to the gate. In front lies the pale shallow river, and across it, in a slight bend, a row of five sacks and four stones of unlike size. Five people come over it one behind the other: a tall man in a rust shirt, a woman in a teal dress, an old man with white hair in cream, a child in violet, and somebody in yellow who wades beside the row, barefoot, with a pair of red shoes held out in one hand.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A dog sits on the middle stone and moves for nobody. Everybody who comes hops over it in one long step, and each time it only ducks. The one with the shoes does not want its stone. The dog gets up, puts its nose to the shoes, and walks along beside the one person who left it in peace. After each one who has gone in behind the trees, one more window lights up in the village.

How the loop closes. The dog looks back: the next people are on the row already. It runs back and is on its stone just before the first of them gets there. The picture never empties; walkers go in behind the trees on the right as others come in on the left. The five lamps go on one by one, stay on for a while and are turned down to a dull amber one after another, the first one first, while the next walkers cross: in that house they have gone to the back room or to bed.

The face. The light text pair stands on the ink-blue part of the sky. No tower between the columns of the text reaches above row 28; the two tall ones stand beside it, and every window that changes is on row 32 or below. The river, the row and everybody on it are the same as on the art version, four rows lower. On the art version the town rises by twelve rows and has one more tier of houses.

Facts. UNESCO's description (its own page refused the reader, so this is from search results): earthen buildings inside defensive walls that are strengthened by angle towers; some houses are like small castles with high angle towers and upper parts decorated in clay; rammed earth, adobe, clay brick and wood. ArchEyes: the village climbs a hill above the Ounila, and people later moved to homes across the river. ISPRS Archives XLIV-M-1 (2020), on the earthen houses of the High Atlas valleys: blind arches as friezes at the top of walls and towers, slits, merlons on the terrace. FORTMED (2024): walls of rammed earth 0.6 to 1 m thick. Qantara: only a few families still live inside the old walls. A travel blog of 2025: one crosses by the footbridge or on piles of sandbags. Travel guides, from search results: stepping stones, and a dry bed in the dry season. OpenStreetMap: the footbridge over the bed is 107 m long. Sunrisesunsettime.org: sunset at Ouarzazate on 11 May (of 2026) at 20:13, dusk at 20:40.

Sizes. The walkers are 10 px high, the child 8, 5.7 px to the metre. A stone's distance is 4 to 8 px, about a metre. The water comes up to the shin of the one who wades. The dog is 6 px high, nearly twice as large as in life, and the shoes are twice as large, or nobody could tell what they are. The town stands farther off: its towers of 14 to 17 px are drawn at 1.5 px to the metre.

Where it departs from them. No source found gives the height of a tower of this village or the depth of the water in May; both are guesses from the look of the place. The bed is far wider than the river here: the row is drawn as if seen along it. The footbridge, the granary on the top and the modern village are left out. Nobody was found who wrote of carrying shoes across; the plan asks for it and the shallow water makes it likely."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ksar-dusk'
FRAMES, SPEED = 48, 200
META = {"title": "Aït Benhaddou", "category": "creative",
        "description": "The last red light is on the earthen towers of Aït Benhaddou in Morocco, and people are coming home across the shallow river, stone by stone. A dog sits on the middle stone and moves for nobody, so everyone hops over it. Only the last one, shoes in hand, wades and does not want its stone. That is the one it walks along with. "
                       "#morocco #village #dog #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ma_valleyearth': pk.make_ramp(['#282440', '#4A3E5A', '#786072', '#AA8A84', '#D8BC9E', '#F8E8CC']),
    'ma_donkeygrey': pk.make_ramp(['#181A28', '#3A3C4E', '#6A6A78', '#9C9A9E', '#D0CAC2', '#F8F2E6']),
    'ma_jutesack': pk.make_ramp(['#3E2C3A', '#745648', '#B08E68', '#DABE90', '#F4E2BC', '#FFF8E2']),
    'ma_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'ma_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'ma_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ma_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ma_ksardusk': pk.make_ramp(['#101A44', '#30306A', '#6A4684', '#B65E78', '#F0946A', '#FFDCA0']),
    'ma_ksarwall': pk.make_ramp(['#20162E', '#4C2A3A', '#84463E', '#C0704C', '#EEA670', '#FFE2B4']),
    'ma_rivershine': pk.make_ramp(['#1A2448', '#38467A', '#6C6EA2', '#B094AE', '#ECC0AA', '#FFEED0']),
    'ma_palmshade': pk.make_ramp(['#0C2024', '#1A3E34', '#345E40', '#6A8648', '#BCBE6C', '#F6F0B8']),
    'ma_brassnight': pk.make_ramp(['#0E1022', '#221E32', '#48343A', '#8A5E3A', '#D8A048', '#FFE8A4']),
    'ma_vatred': pk.make_ramp(['#3C0C1C', '#7A1A22', '#B83428', '#E2624A', '#F8A48A', '#FFE4D6']),
    'ma_vatsaffron': pk.make_ramp(['#5C3408', '#A06808', '#DCA010', '#F8CC3C', '#FFE88C', '#FFFCE0']),
    'ma_vatbark': pk.make_ramp(['#241410', '#4C2C1C', '#7E4E2E', '#B07C50', '#DCB088', '#F8E4CA']),
    # ---- carried over through North Carolina's opener from earlier series, colours unchanged
    'ma_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ma_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ma_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ma_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ma_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'ma_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('ma_valleyearth', 'ma_ksardusk', 'ma_palmshade', 'ma_brassnight',)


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


# ---- the plan, in the rows of the face version; the art version lifts the river and everybody in it by 4 rows and the upper town by 12, and shows one more row of houses
LIFT = {False: 0, True: 4}
UP = {False: 0, True: 12}
SKY = {False: ((0, 12, 25, 31, 37), (.2, 1.0, 2.6, 4.8, 6.6)), True: ((0, 8, 16, 24, 32), (.8, 2.2, 4.4, 6.4, 7.2))}
SLOPE = ((-1, 6, 14, 20, 27, 33, 38, 43, 48, 55, 64), (38, 37, 36, 35, 33, 30.6, 29.4, 30, 33, 36, 38))       # the bare hill behind the houses


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def grain(seed):
    return vn(XX / 3.0, YY / 1.6, 1.0, seed) - .5


def house(T, x, w, top, foot, tone):
    """A flat-roofed earth house with straight walls: a light roof edge, its right side in shade, darker toward the foot."""
    on = (XX >= x) & (XX < x + w) & (YY >= top) & (YY <= foot)
    T.put(on, 'ma_ksarwall', whole(tone - .10 * (YY - top) + .6 * grain(x + 3 * w), 2))
    T.put(on & (XX >= x + w - max(1, w // 4)), 'ma_ksarwall', whole(tone - 1.4 - .08 * (YY - top), 2))
    T.put(on & (YY == top), 'ma_ksarwall', tone + .8)


def tower(T, x, w, top, foot, tone):
    """A corner tower that tapers: narrower by a pixel on each side toward the top, one battlement on each corner and a short one between them, a row of blind arches under them."""
    h = foot - top
    left, right = x + (YY - top < h * .62), x + w - 1 - (YY - top < h * .40)
    on = (XX >= left) & (XX <= right) & (YY >= top) & (YY <= foot)
    T.put(on, 'ma_ksarwall', whole(tone - .09 * (YY - top) + .4 * grain(x + 5 * w), 2))
    T.put(on & (XX >= right - w // 3 + 1), 'ma_ksarwall', whole(tone - 1.6 - .06 * (YY - top), 2))
    T.put(on & (XX == left), 'ma_ksarwall', whole(tone + 1.2 - .10 * (YY - top), 2))
    a, b = x + 1, x + w - 2
    for q, up, t in ((a, 1, 1.4), (a + 1, 1, .6), (a, 2, 1.4), (b, 1, -1.0)) if w > 7 else ((a, 1, 1.4), (a + 2, 1, .3), (b, 1, -1.0)):
        T.dot(q, top - up, 'ma_ksarwall', tone + t)
    T.put((YY == top + 1) & (XX > a) & (XX < b), 'ma_ksarwall', tone - 1.0)   # the frieze of blind arches: a darker row, one deep slit under it
    T.dot(a + 1 + x % 2, top + 2, 'ma_ksarwall', tone - 2.0)
    T.dot(a + 1 + x % 2, top + 3, 'ma_ksarwall', tone - 2.4)


#         kind, first column, width, row of the roof, row of the foot, tone: from the back to the front
TOWN = (('h', 32, 9, 30, 36, 3.4), ('h', 37, 5, 29, 36, 3.2), ('h', 19, 8, 33, 40, 3.8), ('t', 26, 7, 30, 40, 4.6), ('t', 45, 7, 29, 40, 4.8), ('h', 50, 7, 34, 42, 3.8),
        ('t', 1, 8, 27, 42, 5.0), ('h', 9, 6, 35, 42, 4.0), ('t', 56, 7, 26, 42, 4.8), ('t', 14, 7, 32, 43, 5.0), ('h', 33, 11, 34, 42, 4.4), ('h', 21, 10, 37, 44, 4.6),
        ('h', 5, 9, 39, 45, 4.6), ('t', 38, 7, 35, 45, 5.2), ('h', 47, 10, 38, 45, 4.6), ('h', 28, 9, 40, 45, 4.2), ('h', 16, 8, 41, 45, 4.0), ('h', 56, 8, 40, 46, 4.0))
LOWER = (('h', 0, 6, 46, 57, 4.0), ('t', 8, 8, 43, 57, 5.0), ('h', 23, 10, 46, 57, 4.4), ('h', 15, 9, 50, 57, 4.4), ('t', 48, 8, 44, 57, 5.0), ('h', 38, 10, 47, 57, 4.2), ('t', 30, 7, 48, 57, 4.8), ('h', 56, 8, 48, 57, 4.2), ('h', 40, 9, 52, 57, 4.4), ('h', 0, 9, 52, 57, 4.4))
#         small dark windows (column, row), in the rows of the face
DARK = ((22, 36), (36, 37), (28, 39), (61, 41), (19, 43))
LIT_LOWER = ((26, 50), (13, 49), (44, 50))
DARK_LOWER = ((3, 49), (31, 52), (18, 53), (59, 51), (45, 55), (5, 55), (52, 50))


def town(T, art):
    T.put(YY >= 0, 'ma_ksardusk', whole(np.interp(YY, *SKY[art]), 4))
    u = UP[art]
    T.put(YY + u >= np.round(np.interp(XX, *SLOPE)), 'ma_ksarwall', whole(2.6 + .9 * (vn(XX / 4.0, YY / 1.5, 1.0, 5) - .5), 2))
    for kind, x, w, top, foot, tone in TOWN + (LOWER if art else ()):
        (tower if kind == 't' else house)(T, x, w, top - u, foot - u, tone)
    for x, y in DARK + (DARK_LOWER if art else ()):
        T.dot(x, y - u, 'ma_ksarwall', .8)


# ---- the river, the banks and the row of sacks and stones
SHORE = 46
#         column, row on which one stands, width, sack or stone
STONES = ((-5, 61, 0, ''), (0, 61, 0, ''), (5, 61, 0, ''), (10, 60, 4, 's'), (14, 59, 2, 'k'), (19, 59, 4, 's'), (23, 58, 3, 'k'), (31, 57, 7, 's'), (38, 57, 3, 'k'), (42, 56, 4, 's'), (46, 56, 2, 'k'), (50, 55, 4, 's'),
          (54, 54, 0, ''), (58, 53, 0, ''), (62, 53, 0, ''), (66, 53, 0, ''))
MID = 7


def river(T, art):
    y = YY + LIFT[art]
    T.put(y >= SHORE, 'ma_rivershine', whole(np.interp(y, (46, 50, 58, 68), (6.6, 6.0, 5.2, 4.4)) + .9 * (vn(XX / 6.0, YY / 1.05, 1.0, 31) - .5), 2))
    for v, much in ((47, .36), (48, .52), (49, .66)):                         # the town in the water, broken
        T.put((y == v) & (vn(XX / 2.6, YY, 1.0, 33) > much), 'ma_ksarwall', 3.2 + .8 * (v - 47))
    bank = SHORE - 1 - np.round(.8 * vn(XX / 7.0, 0 * XX, 1.0, 34))
    T.put((y >= bank) & (y <= SHORE), 'ma_valleyearth', whole(4.4 + .8 * (vn(XX / 2.0, YY / 1.0, 1.0, 39) - .5), 2))
    green = SHORE - np.round(np.interp(XX, (0, 5, 8, 12, 17, 20, 24, 28, 31, 36, 40, 44, 47, 52, 64), (3, 4, 1, 0, 2, 3, 1, 0, 0, 3, 2, 0, 1, 3, 3)) + .9 * (vn(XX / 1.4, 0 * XX, 1.0, 35) - .5))
    T.put((y >= green) & (y < SHORE), 'ma_palmshade', whole(2.8 + 2.4 * (vn(XX / 1.7, YY / 1.2, 1.0, 36) - .5), 2))
    palm(T, 23, 45 - LIFT[art], 1)
    palm(T, 5, 46 - LIFT[art])
    far = np.round(np.interp(XX, (46, 50, 55, 64), (57, 56, 55.6, 55.4)))
    T.put((XX >= 48) & (y >= np.interp(XX, (48, 54, 64), (54, 49, 46))) & (y <= far), 'ma_valleyearth', whole(5.2 + .8 * (vn(XX / 3.0, YY / 1.0, 1.0, 37) - .5), 2))
    near = np.round(np.interp(XX, (0, 6, 11, 16), (60, 60.6, 62, 64)))
    T.put((XX <= 16) & (y >= near), 'ma_valleyearth', whole(4.2 + .9 * (vn(XX / 3.0, YY / 1.0, 1.0, 38) - .5), 2))
    for i, (x, r, w, kind) in enumerate(STONES):
        if w:
            a, v = x - (w - 1) // 2, r - LIFT[art]
            n, t = ('ma_jutesack', 5.0) if kind == 's' else ('ma_donkeygrey', 4.4)
            for k in range(w):
                T.dot(a + k, v, n, t + (.8 if k < w // 2 else 0))
            for k in range(-(kind == 's' and w < 7), w + (kind == 's' and w < 7)):       # a sack bulges under its top
                T.dot(a + k, v + 1, n, t - 1.6 - .6 * (k >= w - 1))
            T.put((YY == v + 2) & (XX >= a) & (XX < a + w), 'ma_rivershine', 2.6)


PALMS = (['..gg.gg..', '.g..g..g.', 'g.ggfgg.g', '.g.ftf.g.', 'g..ftf..g', '..f.t.f..', '....t....', '....t....', '....t....', '....t....', '...t.....', '...t.....'],
         ['.gg.gg.', 'ggggfgg', '.gffgg.', 'g.ftf.g', '..ftf..', '.f.t.f.', '...t...', '...t...', '..t....', '..t....'])


def palm(T, x, foot, which=0):
    T.sprite(PALMS[which], x - 4 + which, foot, {'f': ('ma_palmshade', 2.0), 'g': ('ma_palmshade', 4.2), 't': ('ma_vatbark', 1.4)})


def trees(T, art):
    """The almond trees at the far bank, behind which people go up to the gate."""
    up = LIFT[art]
    for u, v, a, b in ((60.8, 50, 3.4, 4.8), (63, 45, 4.4, 6.4)):
        on = ((XX + .5 - u) / a) ** 2 + ((YY + up + .5 - v) / b) ** 2 < 1 + .9 * (vn(XX / 1.5, YY / 1.5, 1.0, 41) - .5)
        T.put((XX == round(u)) & (YY + up > v) & (YY + up < 57), 'ma_vatbark', 1.4)
        T.put(on, 'ma_palmshade', whole(3.2 + 2.6 * (vn(XX / 1.6, YY / 1.3, 1.0, 42) - .5) - .28 * (YY + up - v) - .3 * (XX - u), 2))


# ---- the people, 5.6 pixels to the metre, all walking to the right
#        height of legs, of the trunk; h hair, s skin, c cloth, d its shade, l near leg, k far leg, b shoe
WHO = {'tall': dict(legs=4, trunk=3, h=('ma_hair', .6), s=('ma_skincoffee', 5.0), c=('ma_cloth_rust', 5.0), d=('ma_cloth_rust', 3.4), l=('ma_denim', 2.0), k=('ma_denim', 1.0), b=('ma_hair', .4)),
       'dress': dict(legs=3, trunk=4, h=('ma_hair', 1.4), s=('ma_skinwheat', 5.8), c=('ma_cloth_teal', 4.4), d=('ma_cloth_teal', 3.0), l=('ma_skinwheat', 4.6), k=('ma_skinwheat', 3.4), b=('ma_hair', 1.0)),
       'old': dict(legs=4, trunk=3, h=('ma_donkeygrey', 8.0), s=('ma_skinchestnut', 4.8), c=('ma_cloth_white', 8.0), d=('ma_cloth_white', 5.6), l=('ma_vatbark', 2.4), k=('ma_vatbark', 1.4), b=('ma_hair', .4)),
       'child': dict(legs=3, trunk=2, h=('ma_hair', 1.0), s=('ma_skinolive', 5.4), c=('ma_cloth_plum', 4.4), d=('ma_cloth_plum', 3.0), l=('ma_denim', 3.0), k=('ma_denim', 2.0), b=('ma_hair', .4)),
       'wader': dict(legs=4, trunk=4, h=('ma_hair', .4), s=('ma_skinchestnut', 5.4), c=('ma_vatsaffron', 5.4), d=('ma_vatsaffron', 3.6), l=('ma_skinchestnut', 5.0), k=('ma_skinchestnut', 3.8), b=('ma_skinchestnut', 4.4))}
#        an arm from the shoulder, pixel by pixel: shoulder, elbow, wrist, hand. Three parts of 1.41, 1 and 1 px in every pose; the child's has the first two
ARM = {'fore': ((1, 0), (2, 1), (2, 2), (3, 2)), 'aft': ((-1, 0), (-2, 1), (-2, 2), (-2, 3)), 'carry': ((1, 0), (2, 1), (3, 1), (3, 0)), 'small fore': ((1, 0), (2, 1), (3, 1)), 'small aft': ((-1, 0), (-2, 1), (-2, 2))}


def leg(T, x, y, u, v, C, shoe):
    """One leg from the hip (x, y) to the foot (u, v), one pixel in each row."""
    u = int(np.floor(u + .5))
    n = int(max(abs(v - y), abs(u - x)))
    for j in range(n + 1):
        T.dot(x + (u - x) * j / max(1, n), y + (v - y) * j / max(1, n), *(shoe if j == n else C))


SHOE = ['r.q.', 'rrqq']
SHOES = {'r': ('ma_vatred', 3.8), 'q': ('ma_vatred', 2.0)}


def person(T, who, x, foot, back, front, near):
    """back, front: the two feet (column, row); near: which of them is the near leg, 0 or 1. The hip stands over column x, `legs` rows above row foot."""
    C = WHO[who]
    hip = foot - C['legs'] + 1
    top = hip - C['trunk']
    x = int(np.floor(x + .5))
    feet = (back, front)
    if who == 'wader':
        near = 0                                                              # the near arm is always the one in front, with the shoes
    leg(T, x, hip, *feet[1 - near], C['k'], C['b'])
    small = 'small ' * (who == 'child')
    arms = [(small + 'aft', near), (small + 'fore', 1 - near)]                # an arm goes with the other leg; the one marked 1 is the near one
    if who == 'wader':
        arms = [('aft', 0), ('carry', 1)]
    elif abs(front[0] - back[0]) < 2:                                         # standing: the near arm hangs, the body hides the far one
        arms = [(small + 'aft', 1)]
    leg(T, x, hip, *feet[near], C['l'], C['b'])
    for j in range(C['trunk']):
        for i in (-1, 0, 1):
            T.dot(x + i, top + j, *(C['c'] if i > -1 else C['d']))
    if who == 'dress':
        T.dot(x - 2, hip - 1, *C['d'])
        T.dot(x + 2, hip - 1, *C['c'])
    for which, close in arms:
        *sleeve, hand = ARM[which]
        dark = 1 - close
        for i, j in sleeve:
            T.dot(x + i, top + j, C['d'][0], C['d'][1] - .6 * dark)
        T.dot(x + hand[0], top + hand[1], C['s'][0], C['s'][1] - dark)
    T.sprite(['hhh', 'hss', 'hss' if who in ('dress', 'wader') else 'sss'], x - 1, top - 1, C)
    if who == 'wader':
        T.sprite(SHOE, x + 3, top + 2, SHOES)


for _n, _a in ARM.items():                                                 # every arm of one kind has one length
    if abs(sum(float(np.hypot(c - a, d - b)) for (a, b), (c, d) in zip(_a, _a[1:])) - (2.41 if 'small' in _n else 3.41)) > .01:
        raise ValueError(f'the arm {_n} has another length')


DOG = {'sit': ['..ddd..', 'wddee..', 'wwdee..', '..wddd.', '..wdddd', '..w.dddt'],
       'duck': ['..ddd....', 'wddeedddt', 'wwdeddddd'],
       'up0': ['..ddd....t', 'wddee...t.', 'wwdeedddd.', '..wddddddd', '..wd...d.d', '..w.d..d.d'],
       'up1': ['..ddd.....', 'wddee...tt', 'wwdeedddd.', '..wddddddd', '..wd...d.d', '..w.d..d.d'],
       'go0': ['..ddd....t', 'wddee...t.', 'wwdeedddd.', '..wddddddd', '.w.d..d..d', 'w...d.d...'],
       'go1': ['..ddd.....', 'wddee...tt', 'wwdeedddd.', '..wddddddd', '...wd..dd.', '..w.d..d.d']}
FUR = {'d': ('ma_vatbark', 4.2), 'e': ('ma_vatbark', 1.6), 'w': ('ma_vatbark', 9.0), 't': ('ma_vatbark', 5.4)}
#      first pose of the story: what the dog does, at which stone, does it look to the right
DOG_AT = {30: ('up0', 7, 0), 31: ('up1', 7, 0), 0: ('up0', 7, 0), 1: ('up1', 7, 0), 2: ('up0', 7, 1), 3: ('up1', 7, 1), 4: ('go0', 7.5, 1), 5: ('go1', 8, 1), 6: ('go0', 8.5, 1), 7: ('up1', 9, 1), 8: ('up0', 9, 1), 9: ('up1', 9, 0),
          10: ('go0', 8, 0), 11: ('go1', 7.4, 0), 12: ('sit', 7, 0)}


# ---- what happens, pose by pose
START = 24                                                                    # the pose of the story at which the film begins
STEP = {'tall': 0, 'dress': 4, 'old': 9, 'child': 13, 'wader': 18}            # each one's first pose on the left


def place(i):
    """Where one stands at stone i."""
    x, y = STONES[i][:2]
    return x, y - 1


def walk(T, who, p, up):
    q = (p - STEP[who]) % BEATS
    i, odd = q // 2, q % 2
    if q > 27:
        return
    S = Tones()
    (x0, y0), (x1, y1) = place(i), place(i + 1)
    if who == 'wader':
        y0, y1 = y0 + 3, y1 + 3
    elif abs(q - 2 * MID) <= 1:                                               # over the dog in one long step
        (x0, y0), (x1, y1) = place(MID - 1), place(MID + 1)
        k = (q - 2 * MID + 2) / 4
        x, y = x0 + (x1 - x0) * k, round(y0 + (y1 - y0) * k) - (2, 3, 2)[q - 2 * MID + 1] - up
        n = 3 if who in ('child', 'dress') else 4
        over, j = place(MID)[1] - up - 3, q - 2 * MID + 1                     # a foot above the dog is clear of its back
        person(S, who, x, min(y, over + 1), (x - n, min(y, over) if j else y), (x + n, min(y - 1, over) if j < 2 else y), 0)
        lay_over(T, S)
        return
    y = max(y0, y1) - up if odd else y0 - up
    x = (x0 + x1) / 2 if odd else x0
    person(S, who, x, y, (x0, y0 - up), (x1, y1 - up) if odd else (x + 1, y), i % 2)
    x, deep = int(np.floor(x + .5)), 1
    wet = who == 'wader' and 7 <= q <= 23                                     # the legs stand in the water, with a ring round them
    if wet:
        S.step[(YY > y - deep) & (YY <= y)] = -1
    if q < 23:
        mirror(T, S, y - deep * wet, y - deep + 1 if wet else y + 2)
    lay_over(T, S)
    if wet:
        T.put((YY == y - deep + 1) & (abs(XX - x - .5) < 2 + odd) & (T.name == T.index('ma_rivershine')), 'ma_rivershine', 3.0)
        T.put((YY == y - deep + 1) & (abs(XX - x - .5) < 4 + odd) & (abs(XX - x - .5) > 1.6 + odd) & (T.name == T.index('ma_rivershine')), 'ma_rivershine', 7.4)


def lay_over(T, S):
    """Put a sheet over the picture."""
    for i, name in enumerate(S.names):
        on = (S.name == i) & (S.step >= 0)
        T.put(on, name, S.step)


def mirror(T, S, foot, base):
    """What stands on the row, upside down in the water below it: every other row, in the river's own colour one or two steps darker; its lowest row stands on row `foot`, the mirror begins under row `base`."""
    for j in range(1, 7):
        y = base + j
        if j % 2 and 0 <= y < N and foot - 2 * j + 1 >= 0:
            on = (S.step >= 0)[foot - 2 * j + 1]
            m = on & (T.name[y] == T.index('ma_rivershine')) & (T.step[y] < 7)
            T.step[y, m] -= 1.6 - .16 * j


def dog(T, p, up):
    if any(MID * 2 - 1 <= (p - STEP[w]) % BEATS <= MID * 2 + 1 for w in STEP if w != 'wader'):
        how, i, right = 'duck', MID, 0
    else:
        how, i, right = at_pose(DOG_AT, p)
    (x0, y0), (x1, y1) = place(int(i)), place(int(i) + 1)
    x, y = round(x0 + (x1 - x0) * (i % 1)), round(y0 + (y1 - y0) * (i % 1))
    rows = [r.ljust(max(map(len, DOG[how])), '.') for r in DOG[how]]
    n = len(rows[0])
    T.sprite([r[::-1] for r in rows] if right else rows, x - n // 2 + (how != 'sit') * (0 if right else 1), y - up, FUR)


#         column and row of the windows that are lit all evening; and, in the order in which people come home, those that light up a moment after
STEADY = ((47, 34), (18, 38), (42, 41), (60, 34), (8, 42), (54, 37))
HOME = {'tall': (52, 41), 'dress': (35, 32), 'old': (31, 42), 'child': (12, 37), 'wader': (4, 33)}
OUT = {'tall': 13, 'dress': 15, 'old': 18, 'child': 20, 'wader': 22}          # the pose of the story from which that lamp is turned down again
LOW, FULL = 3.4, 9.0


def lamp(who, p):
    """The step of the window: up in five poses once its person has gone in behind the trees, down again in six."""
    on, off = STEP[who] + 27, OUT[who]
    a, b = (p - on) % BEATS, (off - on) % BEATS
    return LOW + (FULL - LOW) * (min(1, (a + 1) / 5) if a < b else max(0, 1 - (a - b + 1) / 6))


def windows(T, p, art):
    for x, y in STEADY + (LIT_LOWER if art else ()):
        T.dot(x, y - UP[art], 'ma_brassnight', FULL)
    for who, (x, y) in HOME.items():
        T.dot(x, y - UP[art], 'ma_brassnight', lamp(who, p))


GLINTS = ((4, 50, 3), (17, 48, 4), (26, 52, 3), (40, 50, 4), (22, 62, 4), (37, 61, 3), (52, 60, 4), (45, 63, 3), (9, 54, 3), (58, 62, 3), (33, 65, 4), (14, 66, 3), (49, 66, 4), (27, 64, 3))


def sheen(T, p, art):
    """Short level glints on the river that brighten and fade, each once in the loop."""
    for i, (x, y, w) in enumerate(GLINTS):
        a = min((p - 11 * i) % BEATS, (11 * i - p) % BEATS)
        on = (YY == y - LIFT[art]) & (XX >= x) & (XX < x + w) & (T.name == T.index('ma_rivershine')) & (T.step < 7)
        if a < 6:
            T.step[on] += .45 * (6 - a) // .5 * .5
    return T


_STILL = {}


def scene(p, art):
    p = (p + START) % BEATS
    up = LIFT[art]
    if art not in _STILL:
        _STILL[art] = Tones()
        town(_STILL[art], art)
        river(_STILL[art], art)
    T = _STILL[art].copy()
    windows(T, p, art)
    dog(T, p, up)
    for who in STEP:
        walk(T, who, p, up)
    T = sheen(T, p, art)
    trees(T, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ksar dusk')


if __name__ == '__main__':
    skies = {'the sky after the last light': [(y, pk.shade('ma_ksardusk', s)) for y, s in ((0, .2), (12, 1.0), (25, 2.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
