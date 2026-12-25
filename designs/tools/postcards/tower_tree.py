"""tower-tree: a small green tree grows out of the roof of the courthouse clock tower in Greensburg, and a girl far below holds up a watering can; the opener of the Indiana series, for 15 May 2028, on a 64x64 LED panel.

The picture. A clear morning after a night of rain, the sun low at the left, the last of the rain as three thin bands low in the sky. A red brick clock tower with a crown and a hollow roof of pale stone; out of the roof, a little to the right of its tip, leans a small tree with three lobes and a trunk one can see. A lower tower and the long low courthouse at its foot, a lawn, wet paving. In front a girl of seven with two black puffs, a yellow dress and a sky-blue watering can, and between two stones a seedling with four leaves. Two people stand far behind on the lawn; one of them points up while it rains.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). High up on bare stone the tree hangs its leaves. The can is heavy: one hand holds its handle, the other bears it from below. The girl stands on her toes and lifts it toward the tree as high as the arms go, and hops. She looks into the can, she looks up again. A small cloud comes along from the right, stops over the tree as if it had been called and rains on it, and on nothing else; with every row it rains out it is smaller, and at the end nothing is left of it. The tree stands up and shines. She smiles, looks at her can, and then she waters the one she can reach: the seedling at her feet, which stands up in the same way.

How the loop closes. Stone holds no water: in the sun the tree goes dull and lets its lobes hang again, step by step, and the seedling does the same after it. That is why she lifts the can once more. The cloud does not come back, it was used up; the next one drifts in from the edge as the first one did, after a rainy night there are more of them.

The face. The light text pair stands on the deep top of the sky, which pales quickly under the date. The tower stands at the right with its roof below the date; tree, cloud and rain keep to columns 55 and up, so nothing moves beside the clock; the tree has a narrower crown of its own there, eight columns in place of eleven, and tree and raining cloud stay whole. The art version moves the tower six columns in and raises it by nine rows. The tower's own clock is a pale disc of five pixels with two short strokes and no digits.

Facts, each from a page or a form that was read. National Park Service, National Register nomination of the Decatur County Courthouse: built 1854 to 1860, a pink brick building with stone trim, two towers, the east one the taller, four clock faces, a clock tower of 115 feet on top of which a series of large-toothed aspens has thrived since about 1870; the stone-like stucco of 1903 was falling. Indiana Historical Bureau marker: 115 feet, a large-tooth aspen in 1870. Decatur County's own history page: a sprig in the early 1870s, later up to five, some taken off in 1888, 110 feet above the yard, a tree that reached about fifteen feet, two trees still spoken of; the Smithsonian called them large-tooth aspens, foresters of Purdue call the present one a mulberry. Indiana Public Media, 2019: one white mulberry, nine feet tall, about fifty years old, and brick and stone to be repaired. A photograph of 2023 on Wikimedia Commons, looked at for facts of shape only: red brick shaft, pale limestone crown with small arches, a hollow four-sided stone roof with a finial, one tree halfway up the roof. National Center for Health Statistics: a girl of seven is 124 cm tall on average.

Sizes. The tower in the art version is 38 rows from its tip to the lawn for about 32 m without the finial, 1.2 px to the metre; on the face 29 rows, a quarter shorter. The tree is 9 rows high where life would show 3 or 4, so it is about two and a half times too large, or nobody would see a tree. The girl stands near us, 13 rows and the puffs for 1.24 m, 10.5 px to the metre; the can, with its spout 9 px, is about twice life size.

Where it departs from them. The finial is left out, because at this size its knobs make a cross, and the roof is lower, so that the tower is no steeple; the lattice on the roof is left out too. The long building between the towers is simplified and has one row of windows.

Set here for the series: the ramps `in_*` listed below as new, both text pairs, the light pair on the washed sky; `limb`, which draws an arm from three points and stops the build when a bone changes its length; `rain`, whose drops end on the first thing under them.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'tower-tree'
FRAMES, SPEED = 48, 200
META = {"title": "The Tree on the Tower", "category": "nature",
        "description": "Greensburg, Indiana, on a clear morning after rain. High on the stone roof of the courthouse clock tower grows a small green tree, as if nothing could be more normal. Far below on the square a girl in a yellow dress holds up her blue watering can: it is thirty metres. She thinks. Then one small cloud comes along, stops over the tree and rains on it until nothing is left of the cloud, and she waters the seedling between the paving stones instead. "
                       "#indiana #courthouse #clocktower #rain #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'in_washedsky': pk.make_ramp(['#20385A', '#40628A', '#84A8BE', '#BCD6D4', '#E8ECD2', '#FFF8E0']),
    'in_wetlimestone': pk.make_ramp(['#323E4E', '#64707A', '#9EA298', '#D2CAB0', '#F2E8CC', '#FFFAEA']),
    'in_youngcorn': pk.make_ramp(['#38241E', '#6A4A2C', '#648A34', '#8CC044', '#C4E27C', '#F4F8D2']),
    # ---- carried over through Maryland's opener from earlier series, colours unchanged
    'in_rowbrick': pk.make_ramp(['#44201E', '#7C3A2C', '#B05C40', '#D4865E', '#EEB690', '#FFE8D0']),
    'in_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'in_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'in_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'in_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'in_newleaf': pk.make_ramp(['#2C4A2E', '#558038', '#8CB446', '#BED668', '#E6F0A6', '#FDFEE4']),
    'in_leafmorning': pk.make_ramp(['#1C4234', '#42703C', '#82A048', '#C2CA6E', '#F2E8A4', '#FFFBDE']),
    'in_wadsilver': pk.make_ramp(['#44546C', '#728498', '#A0B0BA', '#CCD4D2', '#ECECE0', '#FFFEF4']),
    'in_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'in_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'in_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'in_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'in_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'in_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('in_washedsky', 'in_leafmorning',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan. PLAN: middle column of the tower, row of the roof's foot, and the row of the ground at the courthouse; the girl stands on GIRL_AT
GROUND = 55
PLAN = {False: dict(x=53, top=32), True: dict(x=47, top=23)}
GIRL_AT = {False: (13, 62), True: (13, 62)}
SEEDLING = {False: 33, True: 33}


# ---- what happens, pose by pose (32 poses)
TREE = {0: 'thirsty', 14: 'half', 17: 'fresh', 25: 'half', 29: 'thirsty'}
SHOOT = {0: 'thirsty', 24: 'half', 26: 'fresh', 30: 'thirsty'}
#        the cloud: pose: (columns right of its place over the tree, size)
CLOUD = {0: None, 5: (9, 4), 6: (7, 4), 7: (5, 4), 8: (3, 4), 9: (1, 4), 10: (0, 4), 13: (0, 3), 15: (0, 2), 17: (0, 1), 19: (0, 0), 20: None}
RAIN = (10, 17)
HERS = {0: 'lift', 2: 'hop', 3: 'lift', 4: 'low', 7: 'watch', 20: 'glad', 22: 'pour', 27: 'glad', 28: 'proud', 30: 'half'}

SKY = {False: ((0, 0), (12, .2), (25, .7), (31, 2.2), (37, 3.9), (44, 5.6), (54, 7.4)), True: ((0, .8), (10, 1.4), (24, 2.8), (36, 4.6), (46, 6.2), (54, 7.4))}


def sky(T, p, art):
    T.put(YY < GROUND, 'in_washedsky', whole(np.interp(YY, *zip(*SKY[art])), 4))
    # what is left of the night's rain: three long soft bands low in the sky
    for y, x0, x1 in ((36, 3, 22), (37, 0, 27), (42, 10, 31)):
        T.lift((YY == y) & (XX >= x0) & (XX <= x1), .75)


def square(T, p, art):
    """The courthouse lawn with a far row of trees and low houses, and the wet paving in front."""
    far = 50 + np.round(1.6 * vn(XX / 4.0, 0 * XX, 1.0, 5) - .8)
    T.put((YY >= far) & (YY < GROUND), 'in_leafmorning', whole(3.6 + 1.6 * vn(XX / 2.0, YY / 1.5, 1.0, 11), 2))
    T.put((YY >= 54) & (YY <= 57), 'in_youngleaf', whole(4.6 + .8 * (vn(XX / 3.0, YY, 1.0, 9) > .5), 2))
    T.put(YY >= 57, 'in_wetlimestone', whole(4.0 - .1 * (YY - 57), 2))
    joint = (YY >= 57) & ((YY == 60) | ((YY < 60) & ((XX + 3) % 9 == 0)) | ((YY > 60) & ((XX + (YY - 60)) % 13 == 5)))
    T.put(joint, 'in_wetlimestone', 2.8)


def courthouse(T, p, art):
    P = PLAN[art]
    c, top = P['x'], P['top']
    u, y = XX - c, YY
    # the wide low building on both sides of the tower
    wall = (y >= 46) & (y < GROUND) & (c + u > 32)
    T.put(wall, 'in_rowbrick', whole(np.where(u < 0, 3.6, 2.6), 2))
    T.put((y == 45) & (XX > 35), 'in_wetlimestone', 7.0)
    T.put((y == 44) & (XX > 35), 'in_wetlimestone', 3.4)
    T.put(wall & (y == 54), 'in_wetlimestone', 5.0)
    for x in range(40 - c + 1, 40, 4):
        if abs(x + .5) < 7.5:
            continue
        T.put((y >= 48) & (y <= 51) & ((u == x) | (u == x + 1)), 'in_rowbrick', 1.0)
        T.put((y == 47) & ((u == x) | (u == x + 1)), 'in_wetlimestone', 6.4)
    west = XX - 35
    T.put((np.abs(west) <= 2) & (y >= 41) & (y < GROUND), 'in_rowbrick', np.where(west < 0, 4.6, 3.4))
    T.put((np.abs(west) <= 3) & (y >= 39) & (y <= 40), 'in_wetlimestone', np.where(west < 1, 7.4, 5.6))
    T.put((west == 0) & (y >= 43) & (y <= 45), 'in_rowbrick', 1.2)
    # the shaft: brick, its left side in the sun, stone belts
    shaft = (np.abs(u) <= 5) & (y > top + 3) & (y < GROUND)
    T.put(shaft, 'in_rowbrick', np.where(u <= -4, 5.0, np.where(u <= 2, 4.0, 3.0)))
    T.put(shaft & (y == top + 12), 'in_wetlimestone', np.where(u <= 2, 7.0, 5.0))
    for x in (-2, 1):
        T.put((y >= top + 15) & (y <= top + 18) & ((u == x) | (u == x + 1)) & (y < 53), 'in_rowbrick', 1.2)
    # the clock: small and pale, two short strokes
    d = np.hypot(u, y - top - 7.0)
    T.put(d < 3.3, 'in_wetlimestone', 4.6)
    T.put(d < 2.4, 'in_wetlimestone', 9.0)
    for a, b in ((0, 0), (0, -1), (1, 1)):
        T.dot(c + a, top + 7 + b, 'in_wetlimestone', 2.0)
    # the crown of stone, wider than the shaft, and the low hollow roof
    T.put((np.abs(u) <= 6) & (y >= top + 1) & (y <= top + 3), 'in_wetlimestone', np.where(u <= 2, 7.6, 5.4))
    T.put((np.abs(u) <= 6) & (y == top + 2) & (u % 2 == 0), 'in_wetlimestone', np.where(u <= 2, 5.0, 3.8))
    half = np.interp(y, (top - 6, top - 4, top - 2, top - 1, top), (.6, 1.6, 3.4, 5.2, 7))
    T.put((np.abs(u) <= half) & (y >= top - 6) & (y <= top), 'in_wetlimestone', np.where(u < 0, 8.4, np.where(u < 2, 7.0, 5.2)))
    T.sprite(['.hh..kk', '.ss..zz', 'ggg.vvv', 'ggg.vvv', 'j.j.j.j'], 0, 57, {'h': ('in_hair', 2.4), 'k': ('in_hair', .8), 's': ('in_skinchestnut', 6.4), 'z': ('in_skincoffee', 5.4),
                                                                              'g': ('in_cloth_white', 7.0), 'v': ('in_cloth_plum', 4.0), 'j': ('in_denim', 2.0)})
    if RAIN[0] <= p < 20:                                                    # one of the two points up at the rain
        T.dot(7, 54, 'in_cloth_plum', 5.0)
        T.dot(8, 53, 'in_skincoffee', 5.4)


# ---- the tree on the roof: three lobes on one leaning trunk. Thirsty its lobes hang and are dull; after the shower they stand, with light tips
LEAF = {'d': ('in_youngleaf', 1.6), 'm': ('in_youngleaf', 3.6), 'l': ('in_youngleaf', 5.4), 'w': ('in_youngleaf', 7.6), 'b': ('in_hair', 3.4),
        'D': ('in_newleaf', 1.0), 'M': ('in_newleaf', 2.6), 'L': ('in_newleaf', 4.0)}
CROWN = {'thirsty': ['...........', '...........', '....LLM....', '...LMMMD...', '.LMMMMMD.LM', 'LMMMDMMDLMM', 'MMMDDbMMMMD', '.MD..bDDMD.', '.M..bb...D.', '....b......'],
         'half': ['...........', '....lll....', '...lmmmd...', '.llmmmmd.lm', 'lmmmmmmmlmm', 'mmmmdbmmmmd', '.mdd.bddmd.', '.....b...d.', '....bb.....', '....b......'],
         'fresh': ['....www....', '...wllmm...', '.ww.lmmmd..', 'wllmmmmd.ww', 'lmmmmdmmwll', 'mmmddbmmlmm', '.dd..bdmmmd', '.....b..dd.', '....bb.....', '....b......']}

#            the same three lobes, narrower, for the face: whole between the clock and the edge of the panel
SLIM = {'thirsty': ['...LLM..', '..LMMD..', '.LMMMDLM', 'LMMDMDMM', 'MMDDbMMM', 'MD..bDMD', 'M..bb..D', '...b....'],
        'half': ['...lll..', '..lmmmd.', '.lmmmd.l', 'lmmmmdlm', 'mmmdbmmm', 'mdd.bdmd', '....b..d', '...bb...', '...b....'],
        'fresh': ['...www..', '..wlmmd.', 'ww.lmmd.', 'wllmmd.w', 'lmmmmdwl', 'mmddbmlm', '.dd.bmmd', '....b.d.', '...bb...', '...b....']}


def tree(T, p, art):
    P = PLAN[art]
    rows = (CROWN if art else SLIM)[at_pose(TREE, p)]
    return T.sprite(rows, P['x'] + (1 if art else 2), P['top'] - 2, LEAF)


# ---- the cloud, smaller with every row it rains out; its underside is flat and grey
PUFF = {'w': ('in_wadsilver', 9.0), 'l': ('in_wadsilver', 7.6), 'm': ('in_wadsilver', 6.0), 'u': ('in_wadsilver', 3.6)}
CLOUDS = {True: [['..lwl..', '.uuuuu.'], ['...wwl...', '.lwllllm.', '.uuuuuuu.'], ['...wwwl....', '..wllllmwl.', '.wllllmlllm', '.uuuuuuuuu.'],
                 ['....wwwl.....', '..wwllllmwl..', '.wllllllmlllm', '.lllmmmmmmmm.', '..uuuuuuuuu..'],
                 ['....wwwl.....', '..wwllllm.....', '.wwllllmmwwl..', 'wwlllllmwlllm.', 'lllllmmmllllmm', '.lmmmmmmmmmmm.', '..uuuuuuuuuu..']],
          False: [['..lwl....', '..uuuu...'], ['..wwl....', '.lllmwl..', '.uuuuuu..'], ['..wwl....', '.wlllmwl.', '.uuuuuuu.'],
                  ['...wwl...', '..wlllm..', '.wlllmwl.', '.lllmmlm.', '.uuuuuuu.'], ['...wwl...', '.wwlllm..', '.wllllmw.', 'wllllmllm', '.lmmmmmm.', '.uuuuuuu.']]}


def cloud(T, p, art):
    """Draws the cloud and gives the row of its underside, the first and the last column it rains from."""
    at = at_pose(CLOUD, p)
    if at is None:
        return None
    rows = CLOUDS[art][at[1]]
    x, y = PLAN[art]['x'] + (0 if art else 2) + 3 * at[0], PLAN[art]['top'] - 16
    T.sprite(rows, x, y, PUFF)
    wet = [i for i, ch in enumerate(rows[-1]) if ch == 'u']
    return y, x + wet[0], x + wet[-1]


def rain(T, p, art, under, roof):
    """Single short drops, two rows a pose, that end on the tree or on the roof."""
    y, x0, x1 = under
    for i, x in enumerate(range(x0, x1 + 1, 2)):
        if x >= N:
            continue
        hit = np.nonzero(roof[:, x])[0]
        if not len(hit):
            continue
        for n in range(RAIN[0], RAIN[1]):
            r = y + 1 + 2 * (p - n) + (i * 3 % 4) // 2
            if (n + (0, 2, 1, 1, 2, 0)[i % 6]) % 3 == 0 and r > y and p >= n:
                for k in (0, 1):
                    if y < r + k < hit[0]:
                        T.dot(x, r + k, 'in_washedsky', 7.0 + k)


# ---- the girl of seven, in profile, 12 rows and the puffs. Two bones to each arm, given as shoulder, elbow, hand in columns and rows of her own grid
HER = {'h': ('in_hair', .8), 'P': ('in_hair', 1.0), 'Q': ('in_hair', 1.8), 't': ('in_coral', 5.0), 's': ('in_skincoffee', 5.4), 'e': ('in_hair', 0.0), 'n': ('in_skincoffee', 5.0), 'm': ('in_skincoffee', 4.5), 'O': ('in_coral', 2.4),
       'y': ('in_cloth_yellow', 6.0), 'Y': ('in_cloth_yellow', 4.6), 'o': ('in_coral', 3.6), 'S': ('in_skincoffee', 4.0)}
PUFFS = ['..QQQ.....', '.QQQQ.....', '.QQQQ.....', '..QQt.....', '....hhhh..']
#       looking down the hair comes lower over the brow and the chin is on the chest; 'proud' and 'glad' are the same two with a smile
UPPER, LOWER = ['.PP.hhsss.', 'PPPthhsesn', 'PPP.hhsss.'], ['.PP.hhhss.', 'PPPthhsesn', 'PPP.hhsss.']
HEAD = {'up': PUFFS + UPPER + ['.PP.hssms.', '.....sss..'], 'proud': PUFFS + UPPER + ['.PP.hsmms.', '.....sss..'],
        'down': PUFFS + LOWER + ['.PP.hssms.', '.....sss..'], 'glad': PUFFS + LOWER + ['.PP.hsmms.', '.....sss..']}
BODY = ['...yyY..', '...yyY..', '..yyyyY.', '..yyyyY.', '...s.S..', '...s.S..', '...ooOO.']
TIPTOE = ['...yyY..', '...yyY..', '..yyyyY.', '..yyyyY.', '...s.S..', '...s.S..', '...s.S..', '....o.O.']
CAN = {'even': ['kkCCCC..w', 'k.cccd.ww', 'k.cccddd.', 'kkcccd...'], 'tip': ['.kkC.....', 'k.cCC....', 'kccccC...', '..cccdd..', '...cd.dww', '........w']}
TIN = {'k': ('in_shirtblue', 1.4), 'C': ('in_shirtblue', 6.6), 'c': ('in_shirtblue', 4.4), 'd': ('in_shirtblue', 2.8), 'w': ('in_shirtblue', 7.0)}
#        head, its shift, body, near arm to the handle, far arm to the bottom of the can (each shoulder, elbow, hand), can, where the can's grid starts from the near hand
UP = ((4.8, 6.0), (7.2, 5.4), (8.2, 2.9)), ((5.6, 6.2), (7.9, 5.1), (10.2, 3.6))
FRONT = ((4.6, 6.2), (5.8, 8.4), (7.6, 6.8)), ((5.4, 6.4), (6.9, 8.6), (9.2, 9.3))
MID = ((4.6, 6.2), (6.6, 7.4), (8.2, 5.4)), ((5.4, 6.4), (7.5, 7.9), (10.0, 7.4))
POUR = ((4.6, 6.2), (6.6, 7.6), (9.0, 6.9)), ((5.6, 6.4), (7.9, 7.6), (10.2, 8.6))
POSES = {'lift': ('up', (-3, -1), TIPTOE, *UP, 'even', (0, 0)), 'hop': ('up', (-3, -1), TIPTOE, *UP, 'even', (0, 0)), 'half': ('up', (-3, -1), BODY, *MID, 'even', (0, 1)),
         'low': ('down', (-2, 1), BODY, *FRONT, 'even', (0, 2)), 'watch': ('up', (-3, -1), BODY, *FRONT, 'even', (0, 2)), 'glad': ('glad', (-2, 1), BODY, *FRONT, 'even', (0, 2)),
         'proud': ('proud', (-3, -1), BODY, *FRONT, 'even', (0, 2)), 'pour': ('glad', (-2, 1), BODY, *POUR, 'tip', (0, 3))}


def limb(T, s, e, h, x, y, tones):
    """One arm: short sleeve, elbow, forearm, a hand two pixels wide. Both bones keep their length or the build stops."""
    for a, b in ((s, e), (e, h)):
        if not 2.2 <= np.hypot(a[0] - b[0], a[1] - b[1]) <= 2.8:
            raise ValueError(f'arm bone {a} {b} is {np.hypot(a[0] - b[0], a[1] - b[1]):.2f} long')
    for a, b, tone in ((s, e, tones[0]), (e, h, tones[1])):
        for t in np.linspace(0, 1, 8):
            T.dot(x + np.floor(a[0] + (b[0] - a[0]) * t), y + np.floor(a[1] + (b[1] - a[1]) * t), *tone)


def girl(T, p, art):
    head, (hx, hy), body, near, far, can, (cx, cy) = POSES[at_pose(HERS, p)]
    x, foot = GIRL_AT[art]
    T.put((YY == foot) & (XX >= x + 2) & (XX <= x + 8), 'in_wetlimestone', 2.6)
    foot -= 2 * (at_pose(HERS, p) == 'hop')
    y = foot - 12                                                            # row 0 of her grid
    T.sprite(body, x, foot, HER)
    if hy < 0 and body is BODY:                                                  # the chin up: a neck shows
        T.dot(x + 3, y + 5, *HER['n'])
        T.dot(x + 4, y + 5, *HER['n'])
    limb(T, *far, x, y, (HER['Y'], HER['S']))
    fx, fy = x + np.floor(near[2][0]), y + np.floor(near[2][1])
    T.sprite(CAN[can], fx + cx, fy + cy, TIN)
    for k in (0, 1):                                                         # the far hand bears the can from below
        T.dot(x + np.floor(far[2][0]) + k, y + np.floor(far[2][1]), *HER['S'])
    limb(T, *near, x, y, (HER['y'], HER['s']))
    T.sprite(HEAD[head], x + hx, y + 5 + hy, HER)
    T.dot(fx, fy, *HER['s'])
    T.dot(fx + 1, fy, *HER['s'])
    if at_pose(HERS, p) == 'pour':
        for k in range(3):
            T.dot(fx + 8 + (k + p) % 2, min(61, fy + 3 + (2 * k + p) % 6), 'in_washedsky', 7.0)


SPROUT = {'thirsty': ['.LdM.', 'L.d.M', '..d..'], 'half': ['l....', '.ldmm', '..d..', '..d..'], 'fresh': ['wl.lw', '.lmm.', '..d..', '..d..']}


def seedling(T, p, art):
    T.put((YY == 62) & (np.abs(XX - SEEDLING[art]) <= 1), 'in_youngcorn', 1.0)
    T.sprite(SPROUT[at_pose(SHOOT, p)], SEEDLING[art] - 2, 61, LEAF)


def scene(p, art):
    p = p % BEATS
    T = Tones()
    sky(T, p, art)
    square(T, p, art)
    courthouse(T, p, art)
    under = cloud(T, p, art)
    leaves = tree(T, p, art)
    if under and RAIN[0] <= p < RAIN[1] + 3:
        c, top = PLAN[art]['x'], PLAN[art]['top']
        rain(T, p, art, under, leaves | ((np.abs(XX - c) <= 6) & (YY >= top - 1)))
    seedling(T, p, art)
    girl(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the tree on the tower')


if __name__ == '__main__':
    skies = {'the washed sky': [(y, pk.shade('in_washedsky', s)) for y, s in ((0, 0), (24, .7))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
