"""sea-melon: one of the Greece series, for 7 June 2028. A family on a pebble beach in Crete has put a watermelon in the shallows to keep it cool and has lain down; small waves take it along the shore, and the sleeping neighbours send it back, each with one foot. For a 64x64 LED panel.

The picture. A little after noon, seen from above. Deep blue sea, then a band of clear green shallows with the pebbles showing through, then a beach of pale grey stones, wet and darker at the edge. Six people lie asleep in a row on plain towels, heads toward us, feet to the water: a boy of five in a green T-shirt and shorts, the mother with black curls in a turquoise swimsuit, a girl of nine with two plaits in a yellow T-shirt and yellow-orange shorts, the father, bald, in orange swimming shorts and an open white shirt; then a wider strip of pebbles and the neighbours, a grandmother in a plum dress with a straw hat over her face, and a young man with an open book on his. The boy, the girl and the father have turned their heads to the side; every shut eye is a line two pixels wide. A fat striped watermelon floats before their feet.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The melon rests against the boy's foot. A small wave comes in, lifts it off and carries it one place along; a second and a third take it past the mother, the girl and the father to the grandmother. Nothing of her moves but one leg: the foot comes up, finds the melon and gives it a gentle push back. The next wave is stronger and carries it past her to the young man. His foot does the same, and now it goes home from foot to foot: his, hers, the father's, the girl's, until it bumps against the foot of the smallest, who has put it out in his sleep. The eyes stay shut, the hat and the book stay where they are, and the chests rise and sink.

How the loop closes. The last pose is the first: the boy's foot against the melon at the place where the family put it, and the next small wave on its way in. Every move of the melon has a wave or a foot beside it: `WAVE`, `PUSH` and `MELON` are the three tables.

The face. The light text pair stands on the deep sea, which lies still; the shallows begin at rows 25 to 27, below the date, and everything that moves is at row 28 or below. The art version is the same painting ten rows further down: less deep water, two rocks in it, and behind the heads a straw bag and two pairs of sandals.

Facts from pages that were read. Watermelons of 5, 8 and 11 kg measured at a faculty of agriculture (Misr Journal of Agricultural Engineering): 22 to 29 cm long, 0.93 to 0.97 of the density of water. A guide to west Crete: the sea has 22 degrees on average in June. A guide to the island's beaches, on Agia Roumeli on the south coast: dark pebbles, fine pebbles, clear water. A trade paper: watermelons from open fields in the west of the Peloponnese from about 5 to 10 June. Known only from extracts in a search, not from the pages themselves: stripes light, medium or dark green on round, oval or oblong fruit (Oklahoma State University Extension), and a Greek season that began in the middle of May in one year, with most of the crop from Crete and the Peloponnese. No page was found that gives a date for open fields in Crete.

Sizes. About 13 px to the metre along the bodies: the father covers 22 rows with his knees up, the mother and the neighbours 22 to 23 with hat, hair or book, the girl and the boy 20 to 21. The heads are about twice life size so that shut eyes are seen, and the melon goes with the heads, 11 by 7 px: beside a head of 6 px it is what a real one is beside a real head, but by the scale of the bodies it is about three times too large.

Where it departs from them. By its density a melon in sea water shows only 5 to 10 parts in a hundred of its volume, a cap about a sixth of its height. Here six of its seven rows are dry, so that it reads; the lowest is seen through the water. The pebbles are paler than at Agia Roumeli, and it is no particular beach. Waves that carry a floating thing along a shore come in aslant; these do so only a little. Whether anybody kicks a melon home asleep was not looked up.

Set here for the series: `leg`, a leg seen from above whose two bones keep one length, so that the knee stands up toward us when the foot is near; `arm` with its elbow, which stops the build when a hand is out of reach; `melon`, two drawings whose stripes lie one row apart, so that it rolls as it goes.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sea-melon'
FRAMES, SPEED = 48, 200
META = {"title": "Cooling", "category": "creative",
        "description": "A pebble beach on the south coast of Crete, a little after noon. The family has put the watermelon in the shallows to keep it cool, and everybody has lain down for a minute. One small wave after another takes it along the shore, past the neighbours: a grandmother under her straw hat, a young man under his book. Each gives it a push back with one foot, and so it goes home from foot to foot, and not one of them wakes up. "
                       "#greece #crete #beach #watermelon #summer #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'gr_limewall': pk.make_ramp(['#1E3670', '#44649E', '#8CA6CE', '#C4D0E0', '#ECECE4', '#FFFDF2']),
    'gr_noonsea': pk.make_ramp(['#081C4C', '#0C3E84', '#1468B4', '#3C9CD0', '#90D0E4', '#F0FCF6']),
    'gr_shallows': pk.make_ramp(['#0C3C44', '#14706A', '#34A488', '#80CEA4', '#CCEAC8', '#FAFEEC']),
    'gr_dryearth': pk.make_ramp(['#4A3830', '#846C50', '#B69C72', '#DAC698', '#F0E4C0', '#FFFBE8']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'gr_peony': pk.make_ramp(['#5A1E48', '#A43C70', '#E0709C', '#F6A8C0', '#FCD8DE', '#FFFAF6']),
    'gr_rowbrick': pk.make_ramp(['#44201E', '#7C3A2C', '#B05C40', '#D4865E', '#EEB690', '#FFE8D0']),
    'gr_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'gr_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'gr_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'gr_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'gr_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'gr_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'gr_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'gr_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'gr_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'gr_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'gr_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'gr_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'gr_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'gr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'gr_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'gr_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'gr_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'gr_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'gr_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'gr_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'gr_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('gr_limewall',)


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


TALL = N + 10          # the rows of the whole painting: the face shows the first 64 of them, the art version the last
YY, XX = np.mgrid[0:TALL, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((TALL, N), -1.0)
        self.name = np.full((TALL, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (TALL, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < TALL:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((TALL, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < TALL:
                        on[y, x] = True
        return on

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (TALL, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((TALL, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def seg(a, b, r):
    """The pixels within r of the line from a to b (points in columns and rows, a pixel's middle at .5)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX + .5 - a[0]) * dx + (YY + .5 - a[1]) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - a[0] - t * dx, YY + .5 - a[1] - t * dy) <= r


# ---- the story, pose by pose (32 poses)
#      the middle of the melon, one entry a pose: carried out along the shore by waves on row 36 to 37, sent back by feet on row 38
MELON = [(14, 38), (15, 37), (17, 36), (19, 36), (20, 37), (20, 37), (24, 36), (28, 36), (30, 37), (30, 37), (35, 36), (40, 36), (45, 38),
         (42, 38), (39, 38), (39, 37), (43, 36), (47, 36), (51, 37), (54, 38), (51, 38), (47, 38), (45, 38), (41, 38), (36, 38), (32, 38), (28, 38), (23, 38), (19, 38), (17, 38), (15, 38), (14, 38)]
#      how far each wave has come in: pose: (crest row, strength); four waves, each one the cause of the hop beside it
WAVE = {0: (32, .5), 1: (35, 1), 2: (38, 1), 3: (41, .8), 4: (0, 0), 5: (34, .8), 6: (37, 1), 7: (40, .9), 8: (0, 0), 9: (34, .8), 10: (37, 1), 11: (40, .8), 12: (0, 0),
        14: (32, .6), 15: (35, 1), 16: (37, 1), 17: (39, .9), 18: (41, .8), 19: (0, 0)}
#      whose foot is out, and where the ankle is: pose: (column from the middle, row). Up, against the melon, a push, down
PUSH = {'gran': {11: (3.6, 43.2), 12: (2.4, 42.9), 13: (1.7, 42.9), 14: (1.7, 43.4), 21: (3.0, 43.2), 22: (2.4, 42.9), 23: (1.7, 42.9), 24: (1.7, 43.4)},
        'man': {18: (3.6, 43.2), 19: (1.4, 42.9), 20: (1.0, 42.9), 21: (1.0, 43.4)},
        'dad': {24: (4.0, 43.2), 25: (2.2, 42.9), 26: (.9, 42.9), 27: (.9, 43.4)},
        'girl': {26: (3.6, 43.2), 27: (2.6, 42.9), 28: (.9, 42.9), 29: (.9, 43.4)},
        'boy': {29: (2.0, 43.2), 30: (2.8, 42.9), 31: (2.8, 42.8), 0: (2.8, 42.8), 1: (2.8, 42.9), 2: (2.0, 43.2)}}
SHORE = 42


def shoreline(p):
    """The row where the water ends, column by column; a wave that has come in reaches a row farther up."""
    base = SHORE + .8 * np.sin(XX / 9.0 + 1.0) + .5 * np.sin(XX / 3.7)
    return base + (at_pose(WAVE, p)[0] >= 38)


def sea(T, p, art):
    T.put(YY >= 0, 'gr_noonsea', whole(np.interp(YY, (0, 12, 25, 27), (.4, .8, 1.4, 1.8)), 4))
    # long level strokes that lie still on the deep water, a few lighter ones in the art version
    T.lift((_hash(XX // 9 + YY * 3, YY, 12) > .82) & (YY % 3 == 1) & (YY < 25), .5)
    if art:
        T.lift((_hash(XX // 5 + YY * 7, YY, 21) > .93) & (YY % 2 == 0) & (YY < 26), 1.0)
    # the green shallows: an uneven edge, paler toward the shore, pebbles seen through them
    edge = 26.2 + 1.0 * np.sin(XX / 7.0) + .8 * np.sin(XX / 3.1 + 2)
    d = YY - edge
    T.put(d >= 0, 'gr_shallows', whole(np.interp(d, (0, 2, 5, 9, 14), (2.0, 3.0, 4.0, 4.8, 5.8)), 2))
    lab = STONES[0]
    T.lift((d >= 3) & (_hash(lab, 3, 8) > .72) & (vn(XX, YY, 7, 5) > .42), whole(np.interp(YY, (29, 38), (.5, 1.2)), 2))
    T.lift((d >= 4) & (_hash(lab, 4, 9) > .84), -.5)
    # one low wave: a broken pale line with a step of lighter green behind it
    row, much = at_pose(WAVE, p)
    if much:
        line = row + .9 * np.sin(XX / 8.0 + p * .5) - (XX - 32) * .03
        on = (np.floor(line) == YY) & (d > 1)
        near = np.exp(-((XX - MELON[p][0]) / 15) ** 2)                                   # strongest where it lifts the melon
        T.lift(on, much * (.7 + 1.8 * near + .5 * (_hash(XX // 5, p, 3) > .4)))
        T.lift((np.floor(line) + 1 == YY) & (d > 1), -.8 * much * near)


def stones(w, h, seed):
    """Pebbles: the label of the stone at every pixel."""
    best, lab, n = np.full(YY.shape, 9e9), np.zeros(YY.shape), 0
    for j in range(-1, int(TALL / h) + 2):
        for i in range(-1, int(N / w) + 2):
            a, b = float(_hash(i, j, seed)), float(_hash(i, j, seed + 1))
            q = np.hypot((XX - (i + .5 * (j % 2) + a * .6) * w) / w, (YY - (j + b * .6) * h) / h)
            n += 1
            m = q < best
            best[m], lab[m] = q[m], n
    return lab, n


STONES = stones(3.6, 2.4, 3)


def beach(T, p):
    s = shoreline(p)
    lab = STONES[0]
    tone = 6.0 + np.where(vn(XX, YY, 9, 2) > .55, np.where(_hash(lab, 1, 1) > .55, .6, 0), 0) - np.where(vn(XX, YY, 8, 7) > .6, np.where(_hash(lab, 2, 4) > .5, .9, 0), 0)
    T.put(YY >= s, 'gr_greystone', whole(tone, 2))
    T.lift((YY >= s) & (YY < SHORE + 2.4 + .6 * np.sin(XX / 5.0)), -1.5)                # wet stones


ROCK = [((47, 23), (49, 18), (52, 17), (54, 13), (58, 11.4), (61, 12.6), (64, 12), (64, 23)), ((40, 24), (41, 21.4), (44, 20.4), (46, 22), (46.6, 24))]


def rocks(T):
    """Two rocks out in the deep water, lit from the left, with a broken pale line where the sea meets them."""
    for pts in ROCK:
        on = poly(pts)
        foot = pts[0][1]
        T.put(on, 'gr_dryearth', 2.6)
        T.put(on & (np.roll(on, 1, 0) == 0), 'gr_dryearth', 4.4)
        T.put(on & (vn(XX * 1.4 + YY, YY, 4, 11) > .56), 'gr_dryearth', 1.4)
        T.put(on & (YY >= foot - 2), 'gr_dryearth', .4)
        T.put((YY == foot) & (XX >= pts[0][0] - 2) & (XX <= pts[-1][0] + 1) & (vn(XX, YY, 3.4, 5) > .42), 'gr_shallows', 6.6)


BAG = {'o': ('gr_straw', 4.4), 'O': ('gr_straw', 6.4), 'd': ('gr_straw', 2.4), 'r': ('gr_coral', 4.6), 'w': ('gr_cloth_white', 8.6), 'b': ('gr_boatblue', 4.0), 'k': ('gr_boatblue', 1.6), 'g': ('gr_paint_green', 5.0), 'G': ('gr_paint_green', 3.0)}


def things(T):
    """What lies behind the heads in the art version: a straw bag with a towel in it, two pairs of sandals."""
    T.sprite(['...ddd...', '..d...d..', '.d.....d.', 'wwrrrrrw.', 'OOOOOOOOo', 'ooooooood', 'OOoOOOoOd', '.oooooodd'], 23, 72, BAG)
    T.sprite(['bb.bb', 'kb.bk', 'bb.bb', 'bb.bb'], 42, 70, BAG)
    T.sprite(['gg.gg', 'Gg.gG', 'gg.gg'], 8, 68, BAG)


# ---- the melon
FRUIT = (['...ddddd...', '.dHHLLLLLd.', 'dmdddddddmd', 'dlllllllllD', 'dmdddddddmD', '.lllllllll.'],
         ['...lllll...', '.mdddddddm.', 'dLHLLLLLLLd', 'dmdddddddmD', 'ddlllllllDD', '.dddddddDD.'])
RIND = {'d': 1.6, 'D': 1.0, 'm': 3.4, 'l': 5.2, 'L': 6.0, 'H': 7.6}


def melon(T, x, y, turn):
    """A long round fruit, 11 by 7, dark green with pale stripes from the stem to the other end; it rolls by one row at a time (two drawings). Its lowest row is seen through the water."""
    # its shadow on the pebbles under it
    m = (((XX - x - 1.6) / 5.2) ** 2 + ((YY - y - 1.2) / 3.0) ** 2 <= 1) & (T.name == T.index('gr_shallows'))
    T.lift(m, -1.5)
    for j, row in enumerate(FRUIT[turn % 2]):
        for i, c in enumerate(row):
            if c in RIND:
                T.dot(x - 5 + i, y - 4 + j, 'gr_youngleaf', RIND[c] - .8 * (j == 5 and c == 'l'))
    for i in range(-3, 4):
        T.dot(x + i, y + 2, 'gr_shallows', 1.4)
    for i in (-5, -4, 5):
        T.dot(x + i, y + 1 + (abs(i) == 4), 'gr_shallows', 5.6 + .8 * (i < 0))
    T.dot(x + 6, y - 2, 'gr_mustard', 2.0)


# ---- the people. They lie on their backs, feet to the water, heads to us: chin above, hair below
BONE = 2.9


def joint(a, c, side, bone):
    """The elbow between a and c, both bones of one length, on the given side; stops the build when the hand is out of reach."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = np.hypot(dx, dy)
    if d > 2 * bone + .01:
        raise ValueError(f'{c} is {d:.1f} from {a}, the limb is {2 * bone}')
    h = np.sqrt(max(0, bone * bone - d * d / 4))
    return (a[0] + dx / 2 - side * dy / d * h, a[1] + dy / 2 + side * dx / d * h)


def arm(T, a, c, side, sleeve, skin, bone=BONE, hand=True):
    e = joint(a, c, side, bone)
    T.put(seg(e, c, .8), *skin)
    T.put(seg(a, e, .95), *skin)
    if sleeve:
        T.put(seg(a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2), .95), *sleeve)
    if hand:
        hx, hy = np.floor(c[0] - .5), np.floor(c[1] - .5)
        T.put((XX >= hx) & (XX <= hx + 1) & (YY >= hy) & (YY <= hy + 1), *skin)


def leg(T, hip, foot, out, bone, tone, big, short=None):
    """Thigh and shin of one length, seen from above: what the foot is nearer than the leg is long, the knee stands up, toward us. Then a foot: heel, sole, toes turned outward (out: -1 left, 1 right)."""
    d = np.hypot(foot[0] - hip[0], foot[1] - hip[1])
    if d > 2 * bone + .01:
        raise ValueError(f'{foot} is {d:.1f} from {hip}, the leg is {2 * bone}')
    up = np.sqrt(max(0, bone * bone - d * d / 4))
    k = ((hip[0] + foot[0]) / 2, (hip[1] + foot[1]) / 2)
    thick = 1.0 if big else .9
    T.put(seg(k, foot, thick), tone[0], tone[1] - .5 * (up > 2.5))
    T.put(seg(hip, k, thick), *tone)
    if up > 2.5:
        kx, ky = np.floor(k[0] - .5), np.floor(k[1])
        T.put((XX >= kx) & (XX <= kx + 1) & (YY == ky), tone[0], tone[1] + .9)
    if short:
        T.put(seg(hip, (hip[0] + (k[0] - hip[0]) * .4, hip[1] + (k[1] - hip[1]) * .4), thick + .25), *short)
    x, y = int(np.floor(foot[0] - .5)), int(np.floor(foot[1]))
    o = x + (1 if out > 0 else 0)
    for i, j, up in ((x, -1, 0), (x + 1, -1, 0), (x, -2, 0), (x + 1, -2, 0), (o + out, -2, -.4), (o + out, -3, -.8), (o, -3, -.4 if big else None)):
        if up is not None:
            T.dot(i, y + j, tone[0], tone[1] + up)


#       who: middle column, row of the hips, bone of the leg, skin, towel. Four of the family, then a wider strip of pebbles, then two neighbours
WHO = {'boy': dict(x=5, hip=48.5, bone=4.3, skin=('gr_skinchestnut', 5.0), towel=('gr_tangerine', 7.6)),
       'mum': dict(x=15, hip=49.5, bone=5.2, skin=('gr_skinchestnut', 5.0), towel=('gr_peony', 6.0)),
       'girl': dict(x=25, hip=48.5, bone=4.7, skin=('gr_skinchestnut', 5.0), towel=('gr_cloth_teal', 3.0)),
       'dad': dict(x=35, hip=49.5, bone=5.2, skin=('gr_skinolive', 5.0), towel=('gr_violetshade', 4.0)),
       'gran': dict(x=48, hip=49.5, bone=5.2, skin=('gr_skinolive', 4.8), towel=('gr_boatblue', 5.6)),
       'man': dict(x=58, hip=49.5, bone=5.2, skin=('gr_skincoffee', 4.7), towel=('gr_mustard', 6.0))}


HAIR = ('gr_hair', .8)
#       trunk and head from the hips (top row) down to the hair (bottom row), ten columns, the body's middle between the fifth and the sixth
BODY = {
    'mum': ['..tttttT..', '..tttttT..', '...tttT...', '..ttttTT..', '..tsttsT..', '..sssssS..', '....sS....', '.hhsssshh.', '.hssmmssh.', '.hssnsssh.', 'hheesseeh.', '.hhssssHh.', 'hhhhhHhHh.', '.hhHhhhhh.', '..hhhhhh..'],
    'dad': ['..oooooq..', '..oooooq..', '.wwsssSWW.', '.wwsssSWW.', '.wwsssSWW.', '.wwwssWWW.', '....sS....', '..sssss...', '..mssnsS..', '.ssssnsS..', '..seessS..', '..ssssss..', '..lsssss..', '...lsss...'],
    'girl': ['..zzzzZ...', '..yyyyY...', '..yyyyY...', '..yyyyY...', '..yyyyY...', '....sS....', '..hsssss..', '..hsnssm..', '..hsnssss.', '..hssees..', '..hhssss..', '..hhhhhh..', '..hhhhhh..'],
    'boy': ['..ggggG...', '..cccccC..', '..cccccC..', '..cccccC..', '..cccccC..', '....sS....', '...sssss..', '..hsnssm..', '..hsnssss.', '..hssees..', '..hhssss..', '..hhhhhh..', '...hhhh...'],
    'gran': ['..pppppP..', '..pppppP..', '..pppppP..', '..ppppPP..', '..ppppPP..', '..ppppPP..', '..psppsP..', '...ssss...', '....sS....', '.rrrrrrru.', 'rrrrRRrruu', 'rrrRRRRxuu', 'rrrRRRRxuu', 'rrrrxxxruu', '.rrrrrruu.', '..rrruuu..'],
    'man': ['..bbbbbB..', '..bbbbbB..', '..vvvvvV..', '..vvvvvV..', '..vvvvvV..', '..vvvvvV..', '....sS....', '...ssss...', '.kkkKjjjj.', '.kkkKjjjj.', '.kkkKjjjj.', '.kkkKjjjj.', '..fffFFF..', '..hhhhhh..', '...hhhh...']}
CLOTH = {'t': ('gr_cloth_teal', 5.6), 'T': ('gr_cloth_teal', 4.6), 'o': ('gr_tangerine', 5.0), 'q': ('gr_tangerine', 4.2), 'w': ('gr_limewall', 8.8), 'W': ('gr_limewall', 6.0),
         'y': ('gr_cloth_yellow', 6.4), 'Y': ('gr_cloth_yellow', 5.2), 'z': ('gr_tangerine', 6.6), 'Z': ('gr_tangerine', 5.8), 'g': ('gr_cloth_green', 3.0), 'G': ('gr_cloth_green', 2.4), 'c': ('gr_cloth_green', 5.4), 'C': ('gr_cloth_green', 4.4),
         'p': ('gr_cloth_plum', 4.4), 'P': ('gr_cloth_plum', 3.4), 'b': ('gr_shirtblue', 3.0), 'B': ('gr_shirtblue', 2.4), 'v': ('gr_steel', 8.0), 'V': ('gr_steel', 6.8),
         'r': ('gr_straw', 6.4), 'u': ('gr_straw', 5.4), 'R': ('gr_straw', 7.8), 'x': ('gr_straw', 3.6), 'k': ('gr_rowbrick', 4.0), 'j': ('gr_rowbrick', 3.0), 'K': ('gr_rowbrick', 6.0), 'f': ('gr_limewall', 8.0), 'F': ('gr_limewall', 6.4), 'h': HAIR, 'H': ('gr_hair', 2.0)}


def towel(T, w, foot):
    x, name = w['x'], w['towel']
    lo, hi = x - 4, x + 3
    top = 42
    on = (XX >= lo) & (XX <= hi) & (YY >= top) & (YY <= foot + 1)
    T.lift((XX == hi + 1) & (YY > top) & (YY <= foot + 1), -1.8)
    T.put(on, *name)
    T.put(on & (XX == hi), name[0], name[1] - .7)
    T.put(on & (YY == top), name[0], name[1] + 1.0)
    T.put(on & (YY >= foot - 1), name[0], name[1] + .7)                                # the rolled end under the head


#       arms at rest: shoulder, hand, side of the elbow, over the body or under the head; from the body's middle and the shoulder's row
ARMS = {'mum': [((-2.2, .4), (-1.6, 5.6), 1, 'under'), ((2.4, .6), (1.0, -2.6), 1, 'over')],
        'dad': [((-2.6, .4), (.2, -1.8), -1, 'over'), ((2.4, .4), (2.0, 5.4), -1, 'under')],
        'girl': [((-1.8, .4), (-3.0, 4.2), 1, 'under'), ((2.0, .4), (3.9, -4.2), 1, 'under')],
        'boy': [((-2, .4), (-3.6, 3.4), 1, 'under'), ((1.8, .4), (.2, -2.4), 1, 'over')],
        'gran': [((-2.2, .6), (-3.0, 4.6), 1, 'over'), ((2.2, .6), (.8, -2.4), 1, 'over')],
        'man': [((-2.2, .4), (-.6, -1.8), -1, 'over'), ((2.4, .4), (3.4, 4.6), -1, 'over')]}
ARMBONE = {'boy': 2.2, 'girl': 2.5, 'gran': 2.7}
SLEEVES = {'dad': CLOTH['W'], 'girl': CLOTH['Y'], 'boy': CLOTH['C'], 'man': CLOTH['V']}
SHORTS = {'dad': CLOTH['o'], 'girl': CLOTH['z'], 'boy': CLOTH['g'], 'man': CLOTH['b'], 'gran': CLOTH['p']}
#       feet at rest: left and right ankle (column from the middle, row) and the side the knee falls to
FEET = {'mum': ((-1.7, 43.0), (1.2, 44.0)), 'dad': ((-1.7, 44.0), (1.7, 43.0)), 'girl': ((-2.2, 43.2), (.9, 44.0)),
        'boy': ((-2.2, 44.0), (1.0, 43.2)), 'gran': ((-1.3, 43.2), (1.7, 44.0)), 'man': ((-1.7, 43.0), (1.4, 44.0))}


PLAITS = ((-3, 0, 'h'), (-3, 1, 'h'), (-4, 2, 'y'), (-4, 3, 'h'), (2, 0, 'h'), (3, 1, 'h'), (3, 2, 'y'), (3, 3, 'h'))
#       how each breathes: pose at which the first breath begins; two breaths a loop, the chest a step lighter while it is up
BREATH = {'boy': 3, 'mum': 6, 'girl': 1, 'dad': 9, 'gran': 4, 'man': 12}


def person(T, who, p):
    w = WHO[who]
    x, skin, rows = w['x'], w['skin'], BODY[who]
    top = int(w['hip'] - .5) - 2 * (who == 'gran')
    foot = top + len(rows) - 1
    towel(T, w, foot + 2 * (who == 'girl'))
    shade = (skin[0], skin[1] - .7)
    b = w['bone']
    out = PUSH.get(who, {}).get(p)
    for i, at in enumerate(FEET[who]):
        hip = (x + (-1.7 if i == 0 else 1.7) - .5 * (who in ('boy', 'girl')), w['hip'] + .6)
        to = (x + at[0], at[1])
        if i == 1 and out:
            to = (x + out[0], out[1])
        leg(T, hip, to, -1 if i == 0 else 1, b, skin, who != 'boy', SHORTS.get(who))
    if who in SHORTS and who != 'gran':
        T.put((XX >= x - 2) & (XX <= x) & (YY == top - 1), *SHORTS[who])
    sh = top + {'girl': 4, 'boy': 4, 'gran': 6}.get(who, 5)
    ab = ARMBONE.get(who, BONE)
    legend = {**CLOTH, 's': skin, 'S': shade, 'm': (skin[0], skin[1] - 1.0), 'n': (skin[0], skin[1] - .5), 'e': (skin[0], max(.8, skin[1] - 1.5)), 'l': (skin[0], skin[1] + 1.4)}
    for (a, c, side, how) in ARMS[who]:
        if how == 'under':
            arm(T, (x + a[0], sh + a[1]), (x + c[0], sh + c[1]), side, SLEEVES.get(who), shade, ab)
    T.sprite(rows, x - 5, foot, legend)
    if who == 'girl':
        for i, j, c in PLAITS:
            T.dot(x + i, foot + j, *(CLOTH[c] if c != 'h' else HAIR))
    if (p - BREATH[who]) % 16 < 7:
        T.lift((np.abs(XX - x + .5) < 2) & (YY >= sh - 3) & (YY <= sh - 1), .8)
    for (a, c, side, how) in ARMS[who]:
        if how == 'over':
            arm(T, (x + a[0], sh + a[1]), (x + c[0], sh + c[1]), side, SLEEVES.get(who), shade, ab)


def scene(p, art):
    p = p % BEATS
    T = Tones()
    sea(T, p, art)
    beach(T, p)
    if art:
        rocks(T)
        things(T)
    melon(T, *MELON[p], MELON[p][0] // 4)
    for who in WHO:
        person(T, who, p)
    im = np.zeros((TALL, N, 3))
    T.lay(im)
    return im[TALL - N:] if art else im[:N]


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cooling')


if __name__ == '__main__':
    skies = {'the noon sea': [(y, pk.shade('gr_noonsea', s)) for y, s in ((0, .4), (12, .8), (25, 1.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
