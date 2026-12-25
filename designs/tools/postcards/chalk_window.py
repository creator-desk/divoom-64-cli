"""chalk-window: one of the Kansas series, for the week of 12 June 2028. Somebody with a camera has waited all afternoon for the low sun to shine through the gap in a wall of white chalk; it does, all gold, and a cow walks into the gap and stands there. For a 64x64 LED panel.

The picture. Evening on an empty plain, a deep blue sky, short grass in the long blue shade of the rock and a strip of it far off still in the sun. A ragged wall of white chalk in level beds with upright cracks, its tops of unequal height, one crooked opening low down that stands on the grass, steep on the left and leaning out on the right, and a taller tower apart from it at the right. The sun is behind the wall, so the fronts are pale blue and only the edges on that side are warm. In front at the left stands a woman of fifty with short grey hair, brown skin, a coral jacket and rolled trousers, beside a small plain camera on three legs whose lens points at the gap. The cow is black with a white face. Nobody is on the rocks.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Blue shade; she waits with folded arms and shifts her weight once. The gap begins to glow, first dull, then gold in five even steps, and she goes to the camera. The sun comes out from under the top of the opening and lays one golden patch across the grass toward her. All is ready. A white face with a black ear comes round the edge of the gap; a whole cow walks in and stands exactly in the middle, and its shadow lies in the patch. She lifts her head; the cow turns its own and looks at her. A pause. She shrugs, with both shoulders and an open hand, bends down again and presses: one pixel of light on the camera. The sun goes down behind the cow, the cow stands chewing in the blue.

How the loop closes. When the warm light has gone the cow goes too, on in the direction in which it came, and she folds her arms again: the blue after the sun is the blue before it, and the next evening is like this one. The cow came for the last sun, as she did.

The face. The light text pair stands on the deep evening sky, which never changes; the wall keeps below row 28 and the tall tower stands right of column 54. Light moves only in the gap, on its edges and on the grass. The art version has higher towers, a warm horizon and two thin clouds.

Facts, each from a page that was read. GeoKansas of the Kansas Geological Survey: Monument Rocks consist mainly of chalk, a mud from the floor of an inland sea, about 80 million years old; they stand on private property, and the landowners allow visitors. The same survey's photo library: the chalk is the Smoky Hill Chalk Member of the Niobrara Chalk, broken by upright fractures; the place has been a National Natural Landmark since 1968. Legends of America: arches and buttes up to 70 feet high on a flat prairie of cactus and buffalo grass, one arch called the Keyhole; visitors are asked not to climb. Journal of Animal Science, a comparison of crossbred cows: Hereford and Angus crosses stand 119 to 123 cm high. A sunset calculator: in June at 40 degrees north the sun sets about 32 degrees north of west.

Not found: a page that says cattle graze right beside the rocks, or on which evening the sun stands in that opening. Both are this picture's own.

Sizes. The cow in the gap is 9 px high to the back, about 7.4 px to the metre, and 14 px long with its tail. She stands nearer to us and is 17 px high, about 10 px to the metre. The opening is 15 px or 2 m high and as wide as one cow is long. The highest tower would be some 155 px on the cow's scale and is 45 px here: the rocks are drawn at less than a third of their height, so that cow, gap and tower fit on one panel. The cow's head is larger than life, 6 rows, one above the back, and wider again when it looks at us. The sun is 5 px across, many times too large.

The rocks are our own, not copied from a photograph; the woman is nobody in particular; there is no lettering, no ear tag, no maker's mark.

Set here: `through`, which looks back from each pixel of grass along the light to the place in the opening it came through, so that the patch has the opening's outline and the cow's shadow follows the cow; `shine`, a gap that goes from blue to gold in fifths; `arm`, which stops the build when an arm is torn or not eight pixels long.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'chalk-window'
FRAMES, SPEED = 48, 200
META = {"title": "The Keyhole", "category": "nature",
        "description": "White chalk towers stand alone on the short grass of western Kansas. A photographer has waited all afternoon for one thing: the low sun shining through the gap in the rock. Here it comes, all gold, a long patch of light across the grass. And then a cow walks into the gap, stops exactly in the middle and looks at the camera. The picture is taken, with the cow. "
                       "#kansas #monumentrocks #cow #sunset #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ks_ripewheat': pk.make_ramp(['#5A3420', '#9A6426', '#D09430', '#E8BC54', '#F6DC92', '#FFF8DC']),
    'ks_shortgrass': pk.make_ramp(['#1E4A38', '#3C7242', '#6A9C48', '#9CC25C', '#CCDE8C', '#F6F8D0']),
    'ks_chalkgold': pk.make_ramp(['#28386C', '#56689C', '#98A4C0', '#E0CCA8', '#FADC98', '#FFF8DE']),
    'ks_silverhair': pk.make_ramp(['#26222E', '#4C4856', '#7E7C88', '#B0B0B8', '#DCDCDE', '#FAF9F6']),
    'ks_chalkshade': pk.make_ramp(['#28386C', '#5E70A2', '#9AA4C2', '#CED0D6', '#EEE8DE', '#FFF8EA']),
    # ---- carried over through Greece's opener from earlier series, colours unchanged
    'ks_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ks_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'ks_lastsnow': pk.make_ramp(['#44507C', '#7884A8', '#AAB2C6', '#D4D4D4', '#F4EEDE', '#FFFDF4']),
    'ks_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ks_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ks_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ks_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
})
# drawn in quarter steps
FINE = ('ks_chalkgold',)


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


# ---- the story, pose by pose (32 poses): blue, gold, cow, picture, blue
#      how much of the sun comes through the gap, in fifths
SUN = {0: 0, 7: 1, 8: 2, 9: 3, 10: 4, 11: 5, 26: 4, 27: 3, 28: 2, 29: 1, 30: 0}
#      the row of the disc's middle: it comes out from under the rock, stands over the cow and goes down behind it
DISC = {0: 32, 9: 35, 10: 36, 11: 37, 13: 38, 26: 40, 27: 42, 28: 44, 29: 46, 30: 50}
#      the cow: columns still to go to the middle of the gap (minus: past it), and what its head does
COW = {0: None, 15: 9, 16: 6, 17: 3, 18: 0, 28: -3, 29: -6, 30: -9, 31: -12}
FACE = {0: 'side', 19: 'half', 20: 'front', 26: 'chew', 28: 'half', 29: 'side'}
#      the photographer
HER = {0: 'fold', 3: 'shift', 5: 'fold', 8: 'stoop', 9: 'look', 17: 'lift', 22: 'shrug', 24: 'look', 25: 'press', 26: 'look', 27: 'lift', 30: 'fold'}

CHALK, SHADED, GRASS, GOLD = 'ks_chalkgold', 'ks_chalkshade', 'ks_shortgrass', 'ks_ripewheat'
FOOT, FAR = 50, 43


# ---- the rock. The opening, row by row from its top down to the grass: first and last column
GAP = ((31, 34), (31, 36), (30, 37), (30, 37), (31, 37), (28, 40), (28, 41), (28, 43), (28, 43), (28, 43), (28, 43), (28, 42), (28, 42), (30, 43), (30, 43))
#      each tower: columns, and the top row of every column from its left edge on, for the face and for the art
TOWERS = (
    dict(x=21, face=(40, 34, 33, 29, 28, 28, 28, 29, 31, 31, 31, 30, 30, 30, 31, 33, 33, 33, 36, 38, 38, 37, 34, 34, 30, 30, 31, 32, 34, 35, 41),
         art=(27, 16, 14, 14, 11, 11, 10, 10, 11, 11, 15, 15, 19, 19, 20, 21, 24, 24, 25, 27, 27, 26, 26, 24, 23, 23, 24, 24, 25, 29, 36)),
    dict(x=55, face=(33, 29, 28, 16, 14, 14, 13, 13, 14), art=(25, 21, 20, 8, 6, 6, 5, 5, 6)),
)
#      the beds: the row each begins on, its tone, and by how many columns it stands back at the sides
BEDS = ((0, 5.0, 0), (9, 4.4, 0), (13, 5.2, 1), (17, 4.6, 0), (22, 5.2, 1), (26, 4.4, 0), (30, 5.2, 0), (34, 4.4, 1), (37, 5.2, 0), (41, 4.6, 0), (45, 5.0, 1), (48, 4.2, 0))
CRACKS = ((25, 34, 39), (27, 41, 46), (24, 44, 49), (46, 34, 39), (47, 41, 47), (59, 15, 24), (61, 28, 37), (58, 40, 46), (25, 14, 19), (26, 19, 25), (31, 22, 28), (46, 25, 31))


def opening():
    on = np.zeros((N, N), bool)
    for j, (a, b) in enumerate(GAP):
        on[FOOT - len(GAP) + 1 + j, a:b + 1] = True
    return on


HOLE = opening()


def rock(T, art, sun):
    """Towers of level beds, their fronts in blue shade; the low sun behind them on the right catches the edges on that side."""
    for t in TOWERS:
        top = t['art' if art else 'face']
        x0, x1 = t['x'], t['x'] + len(top) - 1
        on = np.zeros((N, N), bool)
        for i, y in enumerate(top):
            on[y:FOOT + 1, min(63, x0 + i)] = True
        s, back = np.zeros((N, N)), np.zeros(N, int)
        for y, tone, b in BEDS:
            s[y:], back[y:] = tone, b
            s[y] = tone + .5
        for y in range(N):
            on[y, x0:x0 + back[y]] = False
            if x1 < 63:
                on[y, x1 + 1 - back[y]:] = False
        on &= ~HOLE
        s = s - .8 * ((vn(XX, YY * 1.6, 3.0, 5) > .66) & ((XX < 55) | (YY < 36))) - .5 * (YY >= FOOT - 1)
        for x, a, b in CRACKS:
            s[a:b, x] -= 1.3
        right = on & ~np.roll(on, -1, 1) & ~np.roll(HOLE, -1, 1) & (XX < 63)
        s = np.where(right, 6.6, np.where(on & np.roll(right, -1, 1), 5.6, s))
        s = np.where(on & ~np.roll(on, 1, 0) & ~np.roll(HOLE, 1, 0), 6.4, s)
        rim = on & (np.roll(HOLE, 1, 1) | np.roll(HOLE, -1, 1) | np.roll(HOLE, -1, 0))
        s = np.where(rim, 3.2 + sun * .9, s)
        T.put(on, CHALK, whole(s, 2))
        T.put(on & (s < 6) & ~rim, SHADED, whole(s + .5, 2))


#      two long thin clouds of the art version, lit from below: row, first and last column, tone
CLOUDS = ((20, 0, 9, 2.6), (21, 5, 18, 3.4), (22, 13, 20, 2.8), (29, 0, 3, 3.6), (30, 0, 14, 4.8), (31, 9, 19, 4.4))


def land(T, art):
    """Evening sky, the sunlit plain far off, and the short grass in the long shade of the rock."""
    T.put(YY < FAR, CHALK, whole(np.interp(YY, *zip(*(((0, .2), (14, 1.0), (28, 2.4), (42, 5.6)) if art else ((0, 0), (12, .2), (25, .4), (29, 1.4), (42, 4.2))))), 4))
    if art:
        for y, x0, x1, tone in CLOUDS:
            T.put((YY == y) & (XX >= x0) & (XX <= x1), CHALK, tone)
    T.put(YY >= FAR, GRASS, whole(np.interp(YY, (FAR, FOOT - 1), (6.4, 5.2)), 1))
    g = 2.6 + .5 * np.interp(YY, (FOOT, 63), (0, 1)) + 1.2 * (vn(XX, YY * 1.8, 3.2, 12) - .5)
    T.put(YY >= FOOT - 1 + (vn(XX, 0 * XX, 5, 8) > .5), GRASS, whole(g, 1))


# ---- the light through the gap: sunlight falls toward us and to the left, so each pixel of grass looks back up along it to a place in the opening
LEAN, FALL = 1.0, .84


def through(mask):
    """Where light that passes `mask` (upright, in the wall) meets the grass in front of it."""
    y = YY - FOOT
    h, x = np.round(y / FALL).astype(int), np.round(XX + LEAN * y).astype(int)
    ok = (y > 0) & (h < 30) & (x < N)
    return ok & mask[np.clip(FOOT + 1 - h, 0, 63), np.clip(x, 0, 63)]


def solid(on):
    """A shape with the air between its legs closed: a shadow this small and slanted would fall apart into dots."""
    return (np.cumsum(on, 1) > 0) & (np.cumsum(on[:, ::-1], 1)[:, ::-1] > 0)


def shine(im, sun, disc, cow):
    """The gap from blue to gold, the disc in it, the patch on the grass with the cow's shadow in it."""
    a = sun / 5
    sky = colours(CHALK, whole(np.interp(YY, (36, FAR), (1.6, 2.4)), 2)) * (1 - a) + colours(CHALK, whole(np.interp(YY, (36, FAR), (7.0, 8.0)), 2)) * a
    plain = colours(GRASS, np.full((N, N), 2.2)) * (1 - a) + colours(GOLD, whole(np.interp(YY, (FAR, FOOT), (6.0, 5.0)), 2)) * a
    im[HOLE] = np.where((YY < FAR)[..., None], sky, plain)[HOLE]
    d = HOLE & (np.hypot(XX - 35, YY - disc) < 2.5) & (YY < FAR)
    im[d] = im[d] * (1 - a) + np.array(rgb('#FFF6D4')) * a
    g = colours(GOLD, whole(6.8 - .8 * (vn(XX, YY * 1.8, 3.2, 12) < .4), 2))
    for on, b in ((through(HOLE & ~cow), a), (through(HOLE & cow), a * .3)):
        im[on] = im[on] * (1 - b) + g[on] * b


# ---- the cow, walking to the left. Its foot is on the last row of the opening
HIDE = {'k': ('ks_hair', .7), 'K': ('ks_hair', 2.2), 'W': ('ks_cloth_white', 7.6), 'w': ('ks_cloth_white', 5.6), 'o': ('ks_hair', .2), 'p': ('ks_coral', 8), 'E': ('ks_hair', 3.4), 'f': ('ks_hair', 2.6)}
BODY = ['....rrrrrrrr..', '...kkkkkkkkkr.', '...kkKkkkkKkkt', '...kkKkkkkKk.t', '...kkkkkkkkk.t', '....kkkkkkkk..']
#      standing, then the two halves of a stride: near legs k, far legs f
LEGS = (['...k.f...f.k..', '...k.f...f.k..', '...k.f...f.k..'],
        ['...k.f...fkk..', '..k..f...f..k.', '..k...f.f...k.'],
        ['....kf...kf...', '....kf...kf...', '....k.f..k.f..'])
#      its head from the side, half round and to the front; the last with the jaw to one side
HEADS = {'side': ['..kk..', '.WWkk.', '.oWWkE', 'WWWWE.', 'pwWk..'],
         'half': ['..kkk..', 'kkWWWkk', '.WoWWoE', '.WWWWWE', '..WWWE.', '..ppw..'],
         'front': ['..kkkk..', 'kkWWWWkk', '.WoWWoWE', '.WWWWWWE', '..WWWWE.', '..pppp..'],
         'chew': ['..kkkk..', 'kkWWWWkk', '.WoWWoWE', '.WWWWWWE', '..WWWWE.', '.pppp...']}


def cow(T, p, sun):
    go = at_pose(COW, p)
    if go is None:
        return
    face, x = at_pose(FACE, p), 29 + go
    tone = dict(HIDE, r=(GOLD, 3.6) if sun > 2 else (CHALK, 3.8), t=('ks_hair', 1.8))
    T.sprite(LEGS[1 + (go // 3 + 1) % 2 if go else 0], x, FOOT, tone)
    T.sprite(BODY, x, FOOT - 3, tone)
    if face == 'chew' and p % 2:
        face = 'front'
    T.sprite(HEADS[face], x, FOOT - 10 + len(HEADS[face]), tone)
    T.step[~HOLE] = -1
    T.name[~HOLE] = -1


# ---- the camera on its three legs
CAMX, GROUND = 15, 62


def camera(T, press):
    """A small plain box with a short lens, on three thin legs that part right under it; the middle one stands farther back."""
    x, top = CAMX, GROUND - 13
    for j in range(3, 14):
        if j < 12:
            T.dot(x + 1, top + j, 'ks_silverhair', 2.0)
        for d in (-1, 1):
            T.dot(x + 1 + d * round((j - 3) * .32), top + j, 'ks_hair', 1.0)
    for i in range(4):
        for j in range(3):
            T.dot(x + i, top + j, 'ks_hair', 2.8 if j == 0 else 1.0)
    for j in (1, 2):
        T.dot(x + 4, top + j, 'ks_silverhair', 4.6)
    if press:
        T.dot(x, top, 'ks_lastsnow', 10)


# ---- the photographer
LOOK = {'h': ('ks_silverhair', 7), 'H': ('ks_silverhair', 5.2), 's': ('ks_skinchestnut', 4.6), 'S': ('ks_skinchestnut', 3.6), 'e': ('ks_hair', .3), 'm': ('ks_skinchestnut', 3.4),
        'j': ('ks_coral', 5.2), 'J': ('ks_coral', 3.6), 't': ('ks_denim', 3.4), 'T': ('ks_denim', 2.4), 'b': ('ks_hair', 1.6), 'B': ('ks_hair', 2.8)}
HAIR = ['.hhhh..', 'hhhhhh.', 'hhhsss.', 'HSsses.', 'hhssssn', '.sssss.', '..SS...']
#      each pose: the head's left column and lowest row, the trunk's rows (first column and row), the legs' first column, the near arm from shoulder to hand
BACK = ['.jjjj.', 'jjjjjj', 'jjjjj.', 'jjjjj.', 'jjjjj.']
LEAN_ON = ['.jj...', '.jjjj..', 'jjjjjj', 'jjjjj.', 'jjjjj.']
RAISED = ['jjjjjj', 'jjjjj.', 'jjjjj.', 'jjjjj.', 'jjjjj.', 'jjjjj.']
POSES = {
    'fold': ((3, 52), (3, 53, BACK), 3, ((5, 53), (5, 54), (5, 55), (6, 55), (7, 55), (8, 55), (9, 55), (9, 54))),
    'shift': ((2, 52), (2, 53, BACK), 3, ((4, 53), (4, 54), (4, 55), (5, 55), (6, 55), (7, 55), (8, 55), (8, 54))),
    'stoop': ((6, 53), (5, 53, BACK), 5, ((8, 54), (8, 55), (8, 56), (9, 56), (10, 56), (11, 56), (12, 56), (12, 55))),
    'look': ((6, 54), (5, 53, LEAN_ON), 5, ((10, 55), (11, 55), (12, 55), (13, 55), (14, 55), (14, 54), (14, 53), (14, 52))),
    'press': ((6, 54), (5, 53, LEAN_ON), 5, ((11, 55), (12, 55), (13, 55), (14, 55), (14, 54), (14, 53), (14, 52), (14, 51))),
    'lift': ((6, 52), (6, 53, BACK), 6, ((9, 53), (9, 54), (9, 55), (10, 55), (11, 55), (12, 55), (13, 55), (13, 54))),
    'shrug': ((6, 52), (6, 52, RAISED), 6, ((8, 53), (9, 53), (9, 54), (9, 55), (10, 55), (11, 55), (12, 55), (13, 55))),
}
ARM = 8


def arm(T, way, tone):
    """An arm of ARM pixels that share edges: the sleeve to the wrist, then the hand, two pixels."""
    if len(set(way)) != ARM or any(abs(a - c) + abs(b - d) != 1 for (a, b), (c, d) in zip(way, way[1:])):
        raise ValueError(f'an arm that is torn or not {ARM} pixels long: {way}')
    for x, y in way[:-2]:
        T.dot(x, y, *tone['l'])
        if way[0][1] < y and (x, y + 1) not in way:
            T.dot(x, y + 1, *tone['J'])
    for x, y in way[-2:]:
        T.dot(x, y, *tone['s'])


def her(T, p):
    how = at_pose(HER, p)
    (hx, hy), (bx, by, rows), lx, way = POSES[how]
    tone = dict(LOOK, n=LOOK['s'], l=('ks_coral', 6.2))
    T.sprite(['TTtt.', 'TT.tt', 'TT.tt', 'SS.ss', 'BB.bbb'], lx, GROUND, tone)
    T.sprite(rows, bx, by + len(rows) - 1, tone)
    T.sprite(HAIR[:6] if how == 'shrug' else HAIR, hx, hy - (how == 'shrug'), tone)
    arm(T, way, tone)


def scene(p, art):
    sun = at_pose(SUN, p)
    T = Tones()
    land(T, art)
    rock(T, art, sun)
    im = np.zeros((N, N, 3))
    T.lay(im)
    C = Tones()
    cow(C, p, sun)
    shine(im, sun, at_pose(DISC, p), solid(C.step >= 0))
    C.lay(im)
    P = Tones()
    camera(P, at_pose(HER, p) == 'press')
    her(P, p)
    P.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the keyhole')


if __name__ == '__main__':
    skies = {'the evening sky': [(y, pk.shade(CHALK, s)) for y, s in ((0, 0), (12, .2), (25, .4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
