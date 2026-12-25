"""owl-in-stone: in an open yard near Bedford a carver works at a pale block of limestone out of which an owl's round face looks, and a sparrow bends down to look it in the eye; for the Indiana series, 17 May 2028, on a 64x64 LED panel.

The picture. Noon under a heavy bank of grey cloud with a bright edge low down, a wood in new leaf, and before it a pale stony yard with a pile of raw sawn blocks. At the right, on a low stand of timbers, a big block: its top right corner still square, half holes of the wedges down that side, the left side being cut away, and in the middle a great horned owl in relief, short tufts, two round eyes, brows that meet in a V over a small hooked bill, barred feathers under it. Everything on it is one stone in several tones. At the left of it, whole and clear of the owl, stands the carver, a woman of fifty with a grey plait, tinted goggles pushed up, a brick-red shirt, a dust-grey apron and leather gloves.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). It opens on its middle: the sparrow hangs over the owl's brow, head down, tail up, eye to eye with the stone, and the carver holds her mallet still. For two beats nothing moves but the bird's head, by a hair. Then it is gone. One feather sways down onto the owl's crown. She looks after the bird, looks at the owl, steps back, lets the mallet hang and smiles. Then she goes on: four blows at the raw side of the block, chips in small arcs, and with each blow the dust lies thicker on the face, until the eyes are dim. She steps back, does not like it, leans in and blows. The dust goes over the owl's head in one cloud and takes the feather with it, the eyes are deep again, and the next sparrow is on its way.

How the loop closes. The face is there from the first frame to the last and no blow touches it. She works only at the waste stone at the side, whose outline stays as it is: the chips are a few grains. What comes and goes is dust, laid by her own blows and taken by her breath, and the feather goes with it.

The face. The light text pair stands on the cloud, one calm tone down to the date; the pale stops of the sky start under it. The sparrow comes from the right edge and keeps below row 28 between columns 10 and 54. The art version moves the yard with everything in it up by six rows and shows the folds of the cloud and more of the ground.

Facts and sources. The Limestone Corridor booklet of Visit Bloomington with the Indiana Geological Survey and the Indiana Limestone Institute, its lines on the stone and the quarries: the stone is the Salem Limestone, also called Bedford stone; buff is grey stone whose traces of impurities have oxidized; piles of cut rectangular blocks, called grout piles, stand beside quarries all over the region. The Survey's own pages on quarrying were seen only as extracts in a search: blocks of about 10 tons are carried by front-end loaders, and are split off with steel wedges in rows of drilled holes. The Art of Making in Antiquity, King's College London, also as extracts: chisels are struck with a hammer or mallet. Missouri Department of Conservation field guide: a house sparrow is about 16 cm long, the cock with a grey crown, chestnut brown back, pale cheek and black throat, and lives where people live; a great horned owl is 51 to 61 cm long with wide-set tufts and barred underparts. Purdue Extension, as an extract: the great horned owl is a common resident all year in Indiana.

Sizes. The carver is 25 rows for about 1.7 m, 14.5 px to the metre. At that scale the block is about 1.8 m wide and 1.6 m high; if it were a metre deep it would weigh some 6 or 7 tonnes, less than a quarry block. The carved owl is about 1.4 m across, two to three times life, because a statue may be and because its face is the picture. The sparrow is 9 to 11 px from bill to tail where life would give 2.3, so it is about four times too large: smaller it was a brown speck. Chisel and mallet are about twice their size, the mallet's head 5 by 3 px, so that she holds a tool and not a cup.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'owl-in-stone'
FRAMES, SPEED = 48, 200
META = {"title": "The Owl in the Stone", "category": "nature",
        "description": "An open yard near Bedford, Indiana, under a heavy grey noon sky with a bright edge. With mallet and chisel a carver works at the side of a big pale block of limestone, and a round owl's face looks out of it, dim with dust until she leans in and blows it clean. A sparrow lands on its head, hops to the edge and hangs over to look into the big stone eye. A long moment. Then it is gone, and one small feather floats down. That will do, thinks the carver: it is good enough to frighten a sparrow. "
                       "#indiana #limestone #owl #sparrow #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'in_wetlimestone': pk.make_ramp(['#323E4E', '#64707A', '#9EA298', '#D2CAB0', '#F2E8CC', '#FFFAEA']),
    'in_bridgeboards': pk.make_ramp(['#221E20', '#484040', '#746A60', '#A0968A', '#CCC4B4', '#F4F0E2']),
    # ---- carried over through Maryland's opener from earlier series, colours unchanged
    'in_rowbrick': pk.make_ramp(['#44201E', '#7C3A2C', '#B05C40', '#D4865E', '#EEB690', '#FFE8D0']),
    'in_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'in_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'in_newleaf': pk.make_ramp(['#2C4A2E', '#558038', '#8CB446', '#BED668', '#E6F0A6', '#FDFEE4']),
    'in_shavings': pk.make_ramp(['#8A5E3E', '#C09058', '#E6BE84', '#F8DEB0', '#FFF2D6', '#FFFEF6']),
    'in_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'in_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'in_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'in_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'in_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'in_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'in_sparrow': pk.make_ramp(['#1A121E', '#4A2822', '#8A4E2C', '#BA8658', '#DCC4A0', '#FBF0DC']),
    'in_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ()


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan. UP: how many rows the yard with everything in it stands higher in the art version, which has no clock
UP = {False: 0, True: 6}
OWL = (40, 33)                    # column and row of the first pixel of the owl's grid, on the face
HER_X, FOOT = 18, 61              # first column of her grid, row of her soles
SKY = {False: ((0, 0), (12, 0), (25, .2), (27, 1.6), (29, 4.2), (31, 5.8), (35, 6.4)), True: ((0, .9), (9, 1.5), (17, 2.6), (23, 4.6), (26, 6.0), (30, 6.4))}

# ---- what happens, pose by pose (32 poses, two to a beat of three frames)
BIRD = {0: 'look', 2: 'look2', 4: 'up', 5: 'off', 6: None, 27: 'in', 28: 'near', 29: 'stand', 30: 'edge', 31: 'dip'}
FEATHER = {4: (51, 29, 0), 5: (53, 30, 1), 6: (54, 31, 1), 7: (53, 32, 0), 8: (50, 32, 0), 9: (48, 33, 1), 10: (49, 34, 2), 24: (52, 32, 1), 25: (57, 30, 0), 26: (62, 28, 1), 27: None}
HERS = {0: 'raised', 4: 'watch', 8: 'owl', 10: 'pleased', 14: 'raised', 15: 'hit', 16: 'raised', 17: 'hit', 18: 'raised', 19: 'hit', 20: 'raised', 21: 'hit', 22: 'judge', 24: 'blow', 26: 'owl', 27: 'raised'}
HITS = (15, 17, 19, 21)
BLOWN = 24


def dust(p):
    """How thick the pale dust lies on the owl's face: each blow adds a little, one breath takes it all."""
    if p < HITS[0] or p > BLOWN + 1:
        return 0.0
    if p >= BLOWN:
        return (.55, .2)[p - BLOWN]
    return .25 * sum(p > h for h in HITS)


# ---- sky, wood, yard
def yard(T, p, art):
    up = UP[art]
    cloud = 1.0 * (vn(XX / 15.0, YY / 3.4, 1.0, 31) - .5) if art else 0      # the cloud's folds; behind the clock it is one calm grey
    T.put(YY < 60, 'in_wetlimestone', whole(np.interp(YY, *zip(*SKY[art])) + cloud, 2))
    top = 34.5 - up - 2.6 * np.sin(XX / 9.0 + .6) - 3.0 * vn(XX / 5.0, 0 * XX, 1.0, 4) + np.interp(XX, (34, 41, 59, 64), (0, 5, 5, 2))
    wood = (YY >= top) & (YY < 54 - up)
    n = vn(XX / 3.4, YY / 2.6, 1.0, 11)
    T.put(wood, 'in_livewoods', whole(2.6 + 2.0 * n - .05 * (YY - 34 + up), 2))
    T.put(wood & (n > .66) & (YY < top + 8) & ((XX < 26) | (YY < top + 3)), 'in_newleaf', whole(1.4 + 1.6 * n, 2))
    T.put(YY >= 52 - up, 'in_wetlimestone', whole(3.5 + .7 * vn(XX / 7.0, YY / 1.6, 1.0, 21) - .02 * (YY - 52 + up), 2))
    T.put((YY >= 51 - up) & (YY <= 52 - up), 'in_livewoods', whole(3.4 + 1.2 * vn(XX / 2.0, YY, 1.0, 3), 2))


def litter(T, art):
    """What a morning's work leaves: a low heap of chips under the place she cuts, single ones about, grass where nobody walks."""
    up = UP[art]
    for x, y, s in ((27, 62, 7.0), (31, 63, 7.6), (36, 62, 6.4), (9, 60, 6.4), (13, 63, 7.0), (52, 63, 6.6), (23, 66, 7.0), (41, 66, 6.6), (45, 64, 7.4), (57, 67, 6.6), (18, 68, 6.4)):
        T.dot(x, y - up, 'in_wetlimestone', s)
    for x, y in ((2, 58), (15, 57), (5, 67), (34, 69), (53, 68)):
        T.sprite((['..g..', 'g.gG.', 'GgGGg'], ['.g.g', 'GGgG'])[x % 2], x - 2, y - up, {'g': ('in_newleaf', 3.4), 'G': ('in_livewoods', 3.4)})


def blocks(T, art):
    """A pile of raw blocks from the saw behind the yard, each with its own place, the half holes of the wedges along one edge."""
    up = UP[art]
    for x, y, w, h, s in ((-3, 50, 9, 6, 4.4), (7, 51, 8, 5, 4.0), (-1, 45, 11, 5, 5.0), (2, 41, 6, 4, 4.4)):
        y -= up
        T.put(box(x, y, x + w - 1, y + h - 1), 'in_wetlimestone', s)
        T.put(box(x, y, x + w - 1, y), 'in_wetlimestone', s + 2.0)
        T.put(box(x + w - 2, y + 1, x + w - 1, y + h - 1), 'in_wetlimestone', s - 1.4)
        T.put(box(x, y + h - 1, x + w - 1, y + h - 1), 'in_wetlimestone', s - 2.0)
        for k in range(x + 2, x + w - 3, 3):
            T.dot(k, y + 1, 'in_wetlimestone', s - 1.4)


# ---- the owl: the left half of its face, mirrored, the right half a little darker. Every letter is a tone of the one stone
TONE = {'W': 9.6, 'h': 8.4, 'l': 7.4, 'm': 6.4, 'n': 5.2, 's': 4.0, 't': 3.0, 'q': 3.6, 'p': 2.0, 'k': 1.2}
HALF = ['..h.......', '.hWh....hh', '.hhWhhhhhh', '.hlhWWhhhh', 'hlmsnhWWhh', 'hlnmtsnhWh', 'lnmhhntsnh', 'lnhqkkqnsW', 'lnhkkkkhnW', 'lnhkkkkhnh', 'lnhqkkqhnl',
        'lmnhhhhnsm', 'hlmnnnnmst', 'nhlmmmmlmp', '.nhhllllhm', '..nnhhhhhh', '..hhhhhhhh', '..nnhhhnnh', '..hhhhhhhh', '..hhnnhhhn', '..hhhhhhhh', '..nnhhhnnh', '...hhhhhhh']


def block(T, p, art):
    ox, oy = OWL[0], OWL[1] - UP[art]
    u, v = XX - ox, YY - oy
    # the raw block it comes out of: sawn square at the top right, a corner broken away at the top left, its left side being cut, the foot untouched
    left = np.interp(v, (3, 4, 6, 7, 12, 13, 17, 18, 23), (0, -1, -2, -3, -3, -3, -3, -4, -4)) - (vn(0 * XX, YY / 1.3, 1.0, 7) > .55)
    right = 22 - (vn(0 * XX, YY / 1.9, 1.0, 9) > .66)
    raw = (v >= np.where(u > 17, 1, 3)) & (v <= 23) & (u >= np.round(left)) & (u <= right)
    T.put(raw, 'in_wetlimestone', whole(5.6 + .6 * (vn(XX / 2.2, YY / 1.4, 1.0, 13) - .5) - .9 * (u > 20) - .5 * (v > 21), 2))
    T.put(raw & (np.mod(u + v, 4) == 0) & (np.mod(v, 4) != 3) & (v > 6), 'in_wetlimestone', 4.6)
    T.put(raw & (v == np.where(u > 17, 1, 3)), 'in_wetlimestone', 7.4)
    T.put(raw & (u == np.round(left)), 'in_wetlimestone', 6.6)
    T.put(raw & (v >= 3) & (u == 21) & (np.mod(v, 5) < 3), 'in_wetlimestone', 3.4)
    d = dust(p)
    for j, half in enumerate(HALF):
        for i, ch in enumerate(half + half[::-1]):
            if ch != '.':
                s = TONE[ch] - (.6 if i > 9 and ch not in 'kpq' else 0)
                T.dot(ox + i, oy + j, 'in_wetlimestone', s + (7.2 - s) * d * .74 if s < 7.2 else s)
    # the timbers it stands on
    T.put(box(ox - 7, oy + 24, ox + 22, oy + 25), 'in_bridgeboards', np.where(v == 24, 6.6, 4.4))
    for x in (-5, 6, 17):
        T.put(box(ox + x, oy + 26, ox + x + 3, oy + 28), 'in_bridgeboards', np.where(u - x < 2, 4.6, 3.0))
    T.put((YY == oy + 29) & (u >= -6) & (u <= 22), 'in_wetlimestone', 3.0)


# ---- the sparrow, a cock house sparrow, facing left: grey cap, chestnut neck, pale cheek and belly, dark bib
WING = {'g': ('in_steel', 5.0), 'r': ('in_sparrow', 3.4), 'w': ('in_steel', 7.6), 'b': ('in_sparrow', 4.8), 'd': ('in_sparrow', 2.0), 'p': ('in_sparrow', 7.0), 'k': ('in_hair', .6), 'y': ('in_sparrow', 3.4)}
HANG = ['........dd', '.......dd.', '....bbbd..', '...bbdbbp.', '..bbdbbpp.', '..rbbbppp.', '.grrbbppy.', 'gggwkpy...', 'gkgwk.y...', '.gwwk.....', '..kk......']
TILT = ['.........d', '.......ddd', '....bbbd..', '...bbdbbp.', '..bbdbbpp.', '..rbbbppp.', '.grrbbppy.', '.gggwkpy..', '.gkgwk.y..', '..gwwk....', '...kk.....']
STAND = ['..ggg.....', '.gkgrbb...', 'kkwwrbbb..', '..kkbdbbb.', '..kpppbbdd', '....y.y..d']
BIRDS = {'stand': (STAND, 48, 33), 'edge': (STAND, 45, 33),
         'dip': (['........dd', '.....bbdd.', '.ggrbdbbb.', 'gkgwbbbbp.', 'kkwkkpppp.', '..kk..y.y.'], 44, 34),
         'look': (HANG, 43, 38), 'look2': (TILT, 43, 38),
         'up': (['bb....bb..', '.bbb.bbb..', '..gggbbb..', '.gkgrbbbdd', 'kkwwkppp.d', '..kk.y.y..'], 47, 33), 'off': (['....bb....', '...bbb....', 'dd.bbbggg.', '.dbbbrgkg.', '...ppkwwkk', '....pp....'], 54, 32),
         'in': (['....bb....', '....bbb...', '.ggg.bbb.d', '.gkgrbbbdd', 'kkwwkbbb..', '..kppp....'], 56, 32), 'near': (['.....bb.bb', '..ggg.bbb.', '.gkgrbbbdd', 'kkwwkppb.d', '..kkppp...', '....y.y...'], 49, 33)}


def bird(T, p, art):
    at = at_pose(BIRD, p)
    if at:
        rows, x, foot = BIRDS[at]
        T.sprite(rows, x, foot - UP[art], WING)


def feather(T, p, art):
    """The one it leaves behind: it sways down, comes to rest on the owl's bill, and goes with the dust."""
    at = at_pose(FEATHER, p) if p >= 4 else None
    if at:
        x, y, turn = at
        for i, (dx, dy) in enumerate((((0, 0), (1, 0), (2, -1)), ((0, -1), (1, 0), (2, 0)), ((-1, 0), (0, 0), (1, -1)))[turn]):
            T.dot(x + dx, y + dy - UP[art], 'in_sparrow', (3.4, 4.8, 6.6)[i])


# ---- the carver, in profile to the right, 25 rows. Each arm: shoulder, elbow and hand; both bones BONE long
SKIN, HAIR, SHIRT, APRON, GLOVE = 'in_skinchestnut', 'in_steel', 'in_rowbrick', 'in_greystone', 'in_straw'
HER = {'G': (HAIR, 7.6), 'g': (HAIR, 6.4), 'z': (HAIR, 5.0), 's': (SKIN, 5.4), 'S': (SKIN, 4.4), 'e': ('in_hair', .4), 'm': (SKIN, 4.0), 'w': ('in_cloth_teal', 8.0), 'o': ('in_hair', 1.6), 'L': ('in_cloth_teal', 4.4),
       'r': (SHIRT, 3.4), 'R': (SHIRT, 2.4), 'a': (APRON, 3.4), 'A': (APRON, 2.6), 'u': (APRON, 2.4), 'j': ('in_denim', 5.0), 'J': ('in_denim', 3.6), 'x': ('in_hair', 2.6), 't': (SHIRT, 4.6)}
BONE = 4.3


def head_rows(look):
    rows = ['..gGGGg...', '.gGGGoLLo.', '.gooooLwo.', '.zggsssss.', '.zgsssses.', '.zgSssssss', '..zssssss.', '.zgsssmms.', '.gzSssss..', '.gzSSS....']
    if look == 'down':
        rows[4], rows[5] = '.zgssssss.', '.zgSsssess'
    if look == 'up':
        rows[4], rows[5] = '.zgsssesss', '.zgSsssss.'
        rows = [r[1:] + '.' for r in rows[:8]] + rows[8:]
    if look == 'smile':
        rows[6], rows[7] = '..zsssmss.', '.zgssssmm.'
    if look == 'puff':
        rows[7] = '.zgssssssm'
    return rows


BODY = ['..rrtt..', '.rrrraa.', '.rrrraaa', '.rrraaaa', '.rrraaaa', '..uuaaaa', '..Aaaaaa', '..Aaaaaa', '..Aaaaaa', '..Aaaaaa', '..Aaaaa.', '..jjjj..', '..jj.JJ.', '..jj.JJ.', '..xxxxxx']
#       a step back: the near foot is set down four columns behind its place; the far foot stays where it stood, while she is three columns farther back
STEPPED = BODY[:-4] + ['..jjjjJJ', '.jj....JJ', '.jj.....JJ', '.xxx....xxx']
# the mallet from the middle of the fist, one size in three turns: its handle's pixels, then first column, first row and rows of its head
MALLET = {'up': (((1, -1), (1, -2), (1, -3)), -1, -6, ('MMMMM', 'MMMMn', 'MMMnn')),
          'level': (((2, 0), (3, 0), (4, 0)), 5, -2, ('MMM', 'MMM', 'MMM', 'MMn', 'nnn')),
          'down': (((0, 2), (0, 3), (0, 4)), -2, 5, ('MMMMM', 'MMMMn', 'MMMnn'))}
WOOD = {'M': ('in_sparrow', 2.5), 'n': ('in_sparrow', 1.5)}
#        look, step to the left, lean, near hand, far hand (both from the first column and row of her grid), turn of the mallet, chisel
WORK = dict(far=(14, 13.6), chisel=((14, 12), (17, 16)))
REST = dict(back=3, near=(10.6, 14.8), mallet='down', far=(13.2, 12.4), chisel=((13, 10), (16, 15)))
DOES = {'raised': dict(look='level', near=(11.5, 8), mallet='up', **WORK), 'hit': dict(look='down', near=(9, 9), mallet='level', **WORK),
        'watch': dict(look='up', near=(11.5, 8), mallet='up', **WORK), 'owl': dict(look='down', near=(11.5, 9), mallet='up', **WORK),
        'pleased': dict(look='smile', **REST), 'judge': dict(look='level', **REST),
        'blow': dict(look='puff', lean=4, near=(8, 14.8), mallet='down', far=(12.2, 13.4), chisel=((12, 11), (14, 16)))}


def joint(a, c):
    """The elbow of an arm from shoulder a to hand c, both bones BONE long, hanging below the line between them."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    r = np.hypot(dx, dy)
    if r > 2 * BONE:
        raise ValueError(f'hand {c} out of reach of {a}: {r:.2f}')
    h = np.sqrt(BONE ** 2 - r * r / 4)
    return (a[0] + c[0]) / 2 - h * dy / r, (a[1] + c[1]) / 2 + h * dx / r


def line(T, a, b, name, step, wide=1):
    for t in np.linspace(0, 1, 14):
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        for k in range(wide):
            T.dot(np.floor(x + .5), np.floor(y + .5) + k, name, step)


def arm(T, a, c, tones):
    e = joint(a, c)
    line(T, a, e, *tones[0], 2)
    line(T, e, c, *tones[1], 2)


def glove(T, c, step):
    x, y = np.floor(c[0] + .5), np.floor(c[1] + .5)
    for i in range(3):
        for j in range(2):
            T.dot(x - 1 + i, y + j, GLOVE, step - (j == 1) * .8)


def carver(T, p, art):
    D = DOES[at_pose(HERS, p)]
    x, y, lean = HER_X - D.get('back', 0), FOOT - 23 - UP[art], D.get('lean', 0)
    T.put((YY == y + 24) & (XX >= x + 1) & (XX <= x + 10), 'in_wetlimestone', 3.0)
    sh = lambda row: int(round(lean * np.clip((18 - row) / 9, 0, 1)))
    near, far = (x + 4 + sh(11), y + 11), (x + 6 + sh(11), y + 11)
    hand = lambda q: (x + q[0] + sh(11), y + q[1])
    N1, F1 = hand(D['near']), hand(D['far'])
    c0, c1 = D['chisel']
    line(T, hand(c0), hand(c1), 'in_steel', 7.6)
    T.dot(*hand(c1), 'in_steel', 2.4)
    arm(T, far, F1, ((SHIRT, 2.0), (SHIRT, 2.0)))
    glove(T, F1, 5.0)
    for j, row in enumerate(STEPPED if 'back' in D else BODY):
        T.sprite([row], x + sh(9 + j), y + 9 + j, HER)
    # the plait on her back
    for j, row in enumerate(('.gz', 'gG.', 'zg.', 'LL.', 'gG.', 'g..')):
        T.sprite([row], x + sh(9 + j), y + 9 + j, HER)
    for j, row in enumerate(head_rows(D['look'])):
        T.sprite([row], x + sh(0), y - 1 + j, HER)
    hx, hy = np.floor(N1[0] + .5), np.floor(N1[1] + .5)
    handle, left, top, rows = MALLET[D['mallet']]
    for i, j in handle:
        T.dot(hx + i, hy + j, 'in_shavings', 4.0)
    T.sprite(rows, hx + left, hy + top + len(rows) - 1, WOOD)
    arm(T, near, N1, ((SHIRT, 4.0), (SHIRT, 4.4)))
    glove(T, N1, 6.4)


# ---- chips and dust
def chips(T, p, art):
    up = UP[art]
    for h in HITS:
        for i, (vx, vy) in enumerate(((-1.7, -2.4), (-.8, -3.0), (1.0, -2.2))):
            t = p - h
            if 0 <= t <= 3:
                x, y = 34 + vx * (t + 1), 52 + vy * (t + 1) + 1.2 * (t + 1) ** 2
                if y < 61:
                    T.dot(x, y - up, 'in_wetlimestone', 9.0)


PUFF = {BLOWN: (41, 41, 4.4), BLOWN + 1: (49, 38, 6.4), BLOWN + 2: (58, 34, 4.8)}


def puff(T, p, art):
    """Her breath as a few short dashes, and the dust it lifts: one ragged cloud, white above and grey below, over the face and away behind the head."""
    up = UP[art]
    if p == BLOWN:
        for x, y in ((33, 44), (35, 43), (35, 45), (36, 42)):
            T.dot(x, y - up, 'in_wetlimestone', 8.6)
    if p in PUFF:
        x, y, r = PUFF[p]
        d = np.hypot(XX - x, 1.25 * (YY - y + up)) / r + .9 * (vn(XX / 1.8, YY / 1.5, 1.0, 40 + p) - .5)
        T.put(d < .9, 'in_wetlimestone', np.where(YY > y - up + .4 * r, 6.4, np.where(d > .7, 7.0, 9.0)))


def scene(p, art):
    p = p % BEATS
    T = Tones()
    yard(T, p, art)
    blocks(T, art)
    litter(T, art)
    block(T, p, art)
    puff(T, p, art)
    for part in (carver, chips) if p <= HITS[-1] else (chips, carver):      # the last chips fall behind the mallet she lets hang
        part(T, p, art)
    feather(T, p, art)
    bird(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the owl in the stone')


if __name__ == '__main__':
    skies = {'the grey sky': [(y, pk.shade('in_wetlimestone', s)) for y, s in ((0, 0), (24, .3))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
