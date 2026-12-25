"""ha-ha-tonka-walls: the empty stone walls of an old mansion on their bluff at Ha Ha Tonka, redbud and dogwood among them, a blue-green spring far below and two vultures turning; for 22 April 2029, on a 64x64 LED panel.

The picture. A clear forenoon in April, seen from across the gorge. On the right, at the very edge of a high grey bluff, stands the long pale front of a roofless mansion, with a shaded side wall: about two thirds of it is still wall. It has a tall chimney at the right, a shorter one at the left, a broken top edge, window holes of unlike size in two uneven rows, one wide window with its sill, and one gap where the front has fallen. Sky is seen through every hole. A redbud leans in the gap and a dogwood stands before the end window. Cedars stand on the ledges of the bluff, small treetops at its foot, and under them lies the pool of the spring, deep blue-green in the middle and paler at its rim, its water running off to the left. Behind, hazed hills and a grey-blue strip of the lake. The left third is open air.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Two vultures treat the ruin as theirs. The first goes round behind the walls and glides out through the gap with its wings drawn up. The air of its wings shakes a few petals out of the redbud; they fall the whole height of the bluff, and the first one down makes one ring on the pool. The second comes to the wide window, which is much narrower than its wings. It brakes, lands on the sill, looks left and right, folds its wings and walks in on foot. A moment later it rises from behind the top of the wall and follows the first.

How the loop closes. The first bird turns over the gorge while the second is indoors, and at the end each is where it began. The petals drift out of the pool with its water, to the left, and the redbud has plenty more.

The face. The light text pair stands on the deepest blue of the sky. The walls keep their size and stand below row 28; what gets shorter is the bluff. The birds stay below row 28 as well.

Facts, each from a page that was read. Missouri State Parks: the mansion was begun in 1905 and finished in 1922, with an atrium of three storeys and a half; in 1942 sparks from a chimney set the roof on fire; the gorge has bluffs 250 feet (76 m) high, and the spring gives more than 48 million gallons a day. Missouri Department of Conservation: cliffs of nearly 250 feet and the same flow; a turkey vulture is 27 inches (0.69 m) long with a span of 70 inches (1.78 m), soars with its wings in a V, is black below with the hind half of the wing grey or silvery, and nests on cliffs and sometimes in abandoned buildings; redbud flowers from late March to early May, dogwood from the middle of April to the middle of May, and both grow along bluffs. Missouri Life: the building measured 85 by 115 feet (26 by 35 m), and the walls have been stabilised. Clio: the thick masonry walls were all that the fire left, and they were stabilised in the 1980s.

Sizes. The walls are 32 px long and mostly 11 to 14 px high, the chimneys 16 and 17, a little over 1 px to the metre for 26 to 35 m of wall and three storeys and a half. The bluff is 26 px high in the art version and 12 px on the face, where life would ask for about 80: it is shortened. The vultures span 9 px at the far side of their round and 11 px at the near side, against 2 px in life at that scale: they are about five times too large, or nobody could tell them.

Where it departs from life. That redbud and dogwood stand in the ruin is the picture's own; sources tell of trees that have grown up inside the walls. The front is not copied from the building, which has many more windows. The water tower is left out. The building is long quiet: no fire and no soot.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ha-ha-tonka-walls'
FRAMES, SPEED = 48, 200
META = {"title": "The Castle on the Bluff", "category": "nature",
        "description": "At Ha Ha Tonka in the Missouri Ozarks the empty stone walls of an old mansion stand right at the edge of a high grey bluff. Redbud and dogwood flower among them, and a deep blue-green spring lies far below. Two vultures turn in the rising air: one glides through the gap in the front, the other lands on a window sill, looks both ways, folds its wings and walks in. "
                       "#missouri #ozarks #ruins #vulture #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mo_springriver': pk.make_ramp(['#04323E', '#0A5C62', '#148A7C', '#52B69A', '#A8E0C2', '#F0FCE4']),
    'mo_dogwood': pk.make_ramp(['#1E4A58', '#4C8486', '#86B4A6', '#C0DCC2', '#F4F8E2', '#FFFFFA']),
    'mo_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'mo_hollowshade': pk.make_ramp(['#08242C', '#123C40', '#2A5C50', '#5A8A60', '#A6BE78', '#F0F2B8']),
    'mo_fountainnoon': pk.make_ramp(['#0A3C94', '#1A5EC0', '#4488DC', '#88B8EE', '#CCE2F8', '#FAFEFF']),
    'mo_slickrock': pk.make_ramp(['#142C44', '#305878', '#5C86A4', '#92B2C4', '#CADCDC', '#FAFAEE']),
    'mo_farmearly': pk.make_ramp(['#28508E', '#4C7CB4', '#8CB2CC', '#D4DCC0', '#FCECB0', '#FFFCEA']),
    'mo_chairred': pk.make_ramp(['#3C0E14', '#84200E', '#C23C1C', '#EA6A3C', '#FCA67C', '#FFEAD2']),
    # ---- carried over through Morocco's opener from earlier series, colours unchanged
    'mo_damask': pk.make_ramp(['#5A1644', '#9E2E68', '#DE5E92', '#F896B6', '#FFCAD4', '#FFF2EE']),
    'mo_straitblue': pk.make_ramp(['#0C2E5E', '#185488', '#3482B2', '#74B2CC', '#BCDEE0', '#F4FCF4']),
    'mo_limestone': pk.make_ramp(['#34526A', '#6A8A90', '#B0B8A8', '#D8CEB2', '#F0E4C6', '#FFFAEA']),
    'mo_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'mo_palestone': pk.make_ramp(['#3E3450', '#6E5A6C', '#A48A84', '#CEB294', '#EAD4AC', '#FCF0D2']),
    'mo_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'mo_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
})
# drawn in quarter steps
FINE = ('mo_springriver', 'mo_hollowshade', 'mo_fountainnoon', 'mo_farmearly',)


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


# ---- the plan of each version: the row of the walls' foot, of the cliff's foot, and the rows of the pool. The walls have one size in both; the art version stands them higher and gives the cliff its height
PLAN = {False: dict(base=45, foot=57, pool=(58, 65)), True: dict(base=25, foot=50, pool=(52, 62))}
WX = 31                                                                       # the front wall's first column; the shaded side wall stands left of it


def sky(T, art):
    base = PLAN[art]['base']
    y = base + 5 * art                                                        # the row where the blue has gone over into the hazed, greener foot of the sky
    stops = ((0, .4), (12, 1.6), (22, 4.4), (y - 4, 6.2)) if art else ((0, 0), (12, 0), (25, .2), (30, 2.4), (35, 4.6), (y - 4, 6.2))
    T.put(YY >= 0, 'mo_fountainnoon', whole(np.interp(YY, *zip(*stops)), 4))
    T.put(YY >= y - 3, 'mo_straitblue', whole(np.interp(YY, (y - 3, y + 1), (6.6, 7.8)), 4))
    T.put(YY >= y, 'mo_farmearly', whole(np.interp(YY, (y, y + 3), (5.0, 5.8)), 4))
    h = y + 2 + np.round(2.6 * vn(XX / 3.0, 0 * XX, 1.0, 3) + .06 * XX - .6)                    # far hills, the lake as a strip before them, the wooded side of the gorge
    T.put(YY >= np.minimum(h, y + 4), 'mo_hollowshade', whole(6.8 - .25 * (YY - h), 2))
    T.put((YY >= y + 5) & (XX < 30), 'mo_slickrock', whole(6.4 - .3 * (YY - y - 5), 2))
    h = y + 7 + np.round(2.6 * vn(XX / 5.0, 0 * XX, 1.0, 9) - .05 * XX)
    T.put(YY >= h, 'mo_hollowshade', whole(5.2 - .14 * (YY - h) + 1.4 * (vn(XX / 2.4, YY / 1.6, 1.0, 12) - .5), 2))


# ---- the cliff: planes of unlike width, from the left: first column at the top, how far each leans out at its foot, tone
ROCK = ((22, 4, 1.9), (26, 3, 3.4), (33, 2, 4.4), (41, 1, 3.5), (45, 0, 4.7), (55, 0, 3.6), (59, 0, 4.5))
#       its ledges: first column, share of the height, length
LEDGE = ((28, .36, 5), (33, .6, 9), (46, .38, 10), (27, .84, 5), (45, .8, 6), (55, .16, 4), (60, .62, 4))
CEDAR = ((29, .36, 1), (37, .62, 0), (51, .42, 0), (47, .38, 1), (61, .62, 0), (47, .8, 0))


def cliff(T, art):
    y0, y1 = PLAN[art]['base'] + 1, PLAN[art]['foot'] + 2
    t = np.clip((YY - y0) / (y1 - y0), 0, 1)
    for i, (x, lean, tone) in enumerate(ROCK):
        left = x - np.round(lean * t ** 1.5 + 1.5 * (vn(YY / 6.0, 0 * YY, 1.0, 20 + i) - .5))
        on = (XX >= left) & (YY >= y0) & (YY <= y1)
        T.put(on, 'mo_limestone', whole(tone - .3 + 2.0 * (vn(XX / 1.2, YY / 5.0, 1.0, 30 + i) - .5) + .8 * (vn(XX / 5.0, YY / 1.3, 1.0, 40 + i) - .5) - .7 * t, 2))
        T.put(on & (XX == left) & (vn(YY / 3.0, 0 * YY, 1.0, 50 + i) > .22), 'mo_limestone', 1.0)
        T.put(on & (XX == left + 1) & (tone > 3), 'mo_limestone', whole(tone - 1.4, 2))
    for x, q, w in LEDGE if art else LEDGE[::2]:
        r = y0 + round(q * (y1 - y0))
        for k in range(w):
            y = r + (k > w * .6)
            T.dot(x + k, y, 'mo_limestone', 5.2 if k < w - 1 else 4.4)
            T.dot(x + k, y + 1, 'mo_limestone', 1.8)
    for x, q, big in CEDAR if art else CEDAR[1:3]:
        T.sprite((['..d.', '.dd.', '.dgd', 'ddg.'], ['..d.', '.gd.', '.dgd', 'dgdd', '.dd.'])[big if art else 0], x, y0 + round(q * (y1 - y0)) - 1, {'d': ('mo_hollowshade', 1.6), 'g': ('mo_hollowshade', 3.4)})


# ---- the walls, 32 columns of the front: how many rows each stands above the foot; then the window holes: first column, width, lowest row, height. The gap where the front has fallen lies between the two blocks
TOPS = (11, 12, 12, 16, 16, 16, 13, 13, 12, 13, 13, 11, 8, 2, 1, 2, 2, 3, 12, 12, 12, 13, 14, 14, 13, 17, 17, 17, 13, 12, 12, 10)
HOLES = {'tall': (1, 2, 6, 4), 'square': (8, 2, 8, 3), 'low': (9, 2, 3, 3), 'wide': (19, 6, 4, 7), 'end': (28, 2, 5, 4)}


def walls(art):
    """The masks of the front wall without its holes, of the side wall, and of each hole."""
    up = PLAN[art]['base'] - YY
    top = np.zeros((N, N))
    top[:, WX:WX + 32] = TOPS
    holes = {n: (XX >= WX + x) & (XX < WX + x + w) & (up >= y) & (up < y + h) for n, (x, w, y, h) in HOLES.items()}
    front = (up >= 0) & (up < top)
    for h in holes.values():
        front &= ~h
    side = (XX >= 25) & (XX < WX) & (up >= 0) & (up < 9 + np.round((XX - 25) * .7) - (XX == 27))
    return front, side, holes


def ruin(T, art):
    base = PLAN[art]['base']
    front, side, holes = walls(art)
    up = base - YY
    course = (up % 3 == 1) & (vn(XX / 1.9, up / 3 * 7.0, 1.0, 41) > .62)        # stone courses: a few half steps only
    T.put(front, 'mo_palestone', whole(6.5 - .5 * course - .5 * (up < 3), 2))
    T.put(side, 'mo_palestone', whole(3.0 - .5 * course, 2))
    T.put(front & ~np.roll(front, 1, 0) & (up > 6), 'mo_palestone', 8.0)       # the broken edge in the sun
    T.put(side & ~np.roll(side, 1, 0) & (up > 6), 'mo_palestone', 4.4)
    for n, h in holes.items():                                                # the thickness of the wall: a shaded jamb on the right, a lit sill below
        T.put(h & ~np.roll(h, -1, 1), 'mo_palestone', 3.2)
        T.put(front & np.roll(h, 1, 0), 'mo_palestone', 8.4 if n == 'wide' else 7.6)
    T.put(front & (XX == WX), 'mo_palestone', 7.4)
    T.put(front & (XX == WX + 27), 'mo_palestone', 5.4)                         # the chimney's far edge


# ---- what grows there: a redbud in the fallen gap, a dogwood before the end window
RED = {'l': ('mo_damask', 7.4), 'P': ('mo_damask', 5.8), 'p': ('mo_damask', 4.4), 'd': ('mo_damask', 2.8), 't': ('mo_bark', 1.8)}
REDBUD = ['.....lP..', '....PPpd.', '.....dt..', 'lP....t..', 'PPpt.t...', '.d..tt.lP', '....t.tPd', '....tt...', '...tt....', '...t.....']
WHITE = {'W': ('mo_dogwood', 9.2), 'w': ('mo_dogwood', 7.2), 'd': ('mo_dogwood', 4.0), 't': ('mo_bark', 1.8), 'g': ('mo_youngleaf', 5.0)}
DOGWOOD = ['...WWW.', '..WwwwW', '....td.', '.WW.t..', 'WwwWt..', '.dtt...', '...t...', '...t...']


def growth(T, art):
    base = PLAN[art]['base']
    T.sprite(REDBUD, WX + 10, base - 1, RED)
    T.sprite(DOGWOOD, WX + 25, base - 1, WHITE)
    e = 5.0 * vn(XX / 2.6, 0 * XX, 1.0, 52) ** 1.6 - 3.0 * (abs(XX - WX - 22) < 4)   # bushes along the foot of the walls, which part pale stone from grey rock
    on = (XX >= 23) & (YY > base + .6 - e) & (YY <= base + 1 + (vn(XX / 1.7, 0 * XX, 1.0, 53) > .55))
    T.put(on, 'mo_hollowshade', whole(2.8 + 2.4 * (vn(XX / 1.7, YY / 1.2, 1.0, 54) - .5) + 2.0 * (YY < base + 1.8 - e), 2))


#       treetops at the cliff's foot and round the pool: column, row from the pool's far edge, half width, tone; a redbud and a dogwood among them
CROWN = ((24, -1, 2.2, 3.4), (28, -2, 2.0, 4.6), (32, -1, 2.4, 3.0), (36, -2, 2.0, 4.0), (40, -1, 2.2, 5.0), (44, -2, 2.0, 3.2), (48, -1, 2.6, 4.4), (53, 0, 2.4, 3.4), (57, 1, 3.0, 4.8), (62, 2, 3.0, 3.4), (55, 5, 3.0, 3.0), (62, 7, 4.0, 3.8),
         (19, -1, 2.0, 4.2), (15, -1, 2.2, 3.0), (11, 0, 2.0, 4.0), (6, 0, 2.4, 3.2), (1, 1, 3.0, 4.4), (2, 9, 4.0, 3.4), (11, 11, 3.6, 4.4), (49, 11, 4.0, 3.6))


def spring(T, art):
    y0, y1 = PLAN[art]['pool']
    mid, half = (y0 + y1) / 2, (y1 - y0) / 2
    e = np.hypot((XX - 29) / 24.0, (YY - mid) / (half + .6)) + .3 * (vn(XX / 5.0, YY / 2.0, 1.0, 61) - .5)
    out = (abs(YY - mid - 1.0 + .06 * (XX - 10)) < 1.6) & (XX < 12)              # its water runs off to the left, toward the lake
    T.put(YY >= y0 - 2, 'mo_hollowshade', whole(3.0 + 2.6 * (vn(XX / 2.2, YY / 1.5, 1.0, 62) - .5), 2))
    T.put(out, 'mo_springriver', 4.6)
    T.put(e <= 1, 'mo_springriver', whole(np.interp(e, (0, .4, .75, 1), (.8, 1.6, 3.6, 5.8)), 4))
    T.put((e < .85) & (vn(XX / 4.0, YY * 1.7, 1.0, 63) > .76) & (abs(XX - 33) > 9), 'mo_springriver', 4.2)
    for i, (x, y, r, tone) in enumerate(CROWN):
        q = np.hypot((XX - x) / r, (YY - y0 - y) / (r * .9)) + .3 * (vn(XX, YY, 1.0, i) - .5)
        T.put(q <= 1, 'mo_youngleaf' if tone > 4.1 else 'mo_hollowshade', whole(tone - 1.2 * (tone > 4.1) - .7 * (YY - y0 - y) + 1.2 * (vn(XX, YY, 1.0, i + 40) - .5), 2))


# ---- the vultures: side views fly left as they are written
BIRD = {'k': ('mo_hair', 1.0), 'b': ('mo_hair', 2.4), 'g': ('mo_hair', 3.4), 'f': ('mo_steel', 5.4), 't': ('mo_hair', 1.8), 'r': ('mo_chairred', 3.8), 'c': ('mo_palestone', 9.2), 'y': ('mo_hair', 4.4)}
VIEW = {
    'glide': ['f.........f', 'fbb.....bbf', '.bkk..kkbf.', '.rkkkkkkk..', '......ktt..'],
    'tilt': ['..........f', 'f.......bbf', 'fbbk..kkbf.', '.rkkkkkkk..', '......ktt..'],
    'far': ['f.......f', 'fb.....bf', '.bkk.kkb.', '.rkkkkk..', '....ktt..'],
    'lean': ['........f', 'f.....bbf', 'fbk.kkkb.', '.rkkkkk..', '....ktt..'],
    'bank': ['.....bf..', '....bbff.', '....kkf..', '..kkkk...', '.rkkkk...', '..kkkktt.', '.bkk..t..', 'bbf......', 'ff.......'],
    'away': ['f.........f', 'ffb.....bff', '.fbkk.kkbf.', '...kkkkk...', '....ttt....'],
    'toward': ['f.........f', 'fbb.....bbf', '.fbkk.kkbf.', '...kkkkk...', '....krk....'],
    'through': ['f.......f', 'fb.....bf', '.bk...kb.', '..kkkkk..', '...krk...'],
    'brake': ['f.........f', 'fb.......bf', 'fbb.....bbf', '.bbk.r.kbb.', '..bbkrkbb..', '...kkkkk...', '....kkk....', '....ttt....', '....y.y....'],
    'rise': ['f.........f', 'fb.......bf', 'fbb.....bbf', '.bbk.r.kbb.', '..bbkrkbb..', '...kkkkk...'],
    'open': ['.......bff.', '......bbf..', '......bbf..', '...rr.bbf..', '..crrbbf...', '....kkbb...', '...kkkkb...', '...kkgk....', '....kkt....', '....y.t....'],
    'glance': ['.......bff.', '......bbf..', '......bbf..', '...rr.bbf..', '...rrcbf...', '....kkbb...', '...kkkkb...', '...kkgk....', '....kkt....', '....y.t....'],
    'half': ['...rr......', '..crr...bf.', '....kkbbbff', '...kkkkbbf.', '...kkgkb...', '....kkt....', '....y.t....'],
    'folded': ['...rr......', '..crr......', '....kk.....', '...kkkk....', '...kkgk....', '....kkt....', '....y.t....'],
    'step': ['...rr......', '..crr......', '....kk.....', '...kkkk....', '...kkgk....', '....kkt....', '...y..yt...'],
}
#   where each bird is, pose by pose: column, row above the walls' foot, view, flies left, behind the walls. The near half of each round is lower, the far half higher; the second one lands on the sill of the wide window (poses 13 to 18), walks in (19, 20) and rises behind the walls (22)
FIRST = {0: (16, 13, 'far', 0, 0), 1: (21, 13, 'lean', 0, 1), 2: (26, 13, 'far', 0, 1), 3: (31, 13, 'lean', 0, 1), 4: (36, 14, 'far', 0, 1), 5: (41, 14, 'far', 0, 1), 6: (46, 14, 'through', 0, 1), 7: (46, 11, 'through', 0, 0),
         8: (42, 10, 'lean', 1, 0), 9: (37, 8, 'glide', 1, 0), 10: (32, 7, 'tilt', 1, 0), 11: (27, 6, 'glide', 1, 0), 12: (22, 4, 'tilt', 1, 0), 13: (17, 3, 'glide', 1, 0), 14: (12, 3, 'tilt', 1, 0), 15: (8, 5, 'bank', 1, 0),
         16: (6, 9, 'away', 0, 0), 17: (9, 12, 'lean', 0, 0), 18: (14, 13, 'far', 0, 0), 19: (18, 11, 'toward', 0, 0), 20: (17, 7, 'tilt', 1, 0), 21: (12, 4, 'glide', 1, 0), 22: (7, 5, 'bank', 1, 0), 23: (5, 9, 'away', 0, 0),
         24: (8, 12, 'lean', 0, 0), 25: (13, 13, 'far', 0, 0), 26: (17, 11, 'toward', 0, 0), 27: (16, 7, 'tilt', 1, 0), 28: (11, 4, 'glide', 1, 0), 29: (7, 5, 'bank', 1, 0), 30: (6, 9, 'away', 0, 0), 31: (11, 12, 'lean', 0, 0)}
SECOND = {0: (11, 4, 'glide', 1, 0), 1: (7, 6, 'bank', 1, 0), 2: (6, 10, 'away', 0, 0), 3: (10, 13, 'lean', 0, 0), 4: (15, 14, 'far', 0, 0), 5: (20, 14, 'lean', 0, 0), 6: (25, 14, 'far', 0, 0), 7: (30, 14, 'glide', 0, 0),
          8: (35, 15, 'tilt', 0, 0), 9: (40, 15, 'glide', 0, 0), 10: (45, 14, 'tilt', 0, 0), 11: (50, 13, 'glide', 0, 0), 12: (52, 11, 'brake', 1, 0), 13: (52, 8, 'brake', 1, 0), 14: (54, 9, 'open', 1, 0), 15: (54, 9, 'glance', 1, 0),
          16: (54, 7, 'half', 1, 0), 17: (54, 7, 'folded', 1, 0), 18: (54, 7, 'folded', 1, 0), 19: (52, 7, 'step', 0, 1), 20: (54, 7, 'folded', 0, 1), 21: (57, 0, 'folded', 0, 1), 22: (50, 15, 'rise', 1, 1), 23: (48, 15, 'toward', 0, 0),
          24: (43, 15, 'tilt', 1, 0), 25: (39, 14, 'glide', 1, 0), 26: (35, 13, 'tilt', 1, 0), 27: (31, 11, 'glide', 1, 0), 28: (27, 9, 'tilt', 1, 0), 29: (23, 8, 'glide', 1, 0), 30: (20, 6, 'tilt', 1, 0), 31: (16, 5, 'glide', 1, 0)}


def place(art, x, up):
    """The row of a bird: over the gorge the art version lets them climb higher."""
    return PLAN[art]['base'] - up - art * int(round(max(0, 24 - x) * .4))


def shape(view, x, y, left):
    """The sheet of one vulture, the middle of its body at x, y."""
    rows = VIEW[view]
    S = Tones()
    S.sprite(rows, x - len(rows[0]) // 2, y + len(rows) // 2, BIRD, not left)
    return S


def over(T, S):
    """Lay the sheet S over T."""
    m = S.step >= 0
    for i, name in enumerate(S.names):
        T.put(m & (S.name == i), name, S.step)


def vultures(T, art, p, back):
    for table in (FIRST, SECOND):
        x, up, view, left, behind = table[p]
        if behind == back:
            over(T, shape(view, x, place(art, x, up), left))


def shadows(T, art, p):
    """The sun stands on the right, behind us: a bird close to the wall throws its shadow on the stone, to the left, never more than four columns off."""
    front, side, _ = walls(art)
    for table, near in ((FIRST, {7: 2, 8: 3, 9: 4}), (SECOND, {8: 4, 9: 4, 10: 4, 11: 3, 12: 3, 13: 2, 14: 1, 15: 1, 16: 1, 17: 1, 18: 1, 24: 4, 25: 4, 26: 4, 27: 3, 28: 3})):
        if p in near:
            x, up, view, left, _ = table[p]
            T.step[(shape(view, x - near[p], place(art, x, up), left).step >= 0) & (front | side)] -= 1.0


#   the petals: first pose, column and row above the foot where each lets go, drift to the left in columns over the fall, how many poses it falls
PETAL = ((6, 46, 9, 9, 13), (7, 42, 6, 5, 14), (7, 48, 4, 9, 12), (8, 45, 8, 8, 14), (8, 43, 7, 6, 15))


def petals(T, art, p):
    base, (y0, y1) = PLAN[art]['base'], PLAN[art]['pool']
    mid = (y0 + y1) / 2 - (0 if art else 1)
    for i, (start, x, up, drift, fall) in enumerate(PETAL):
        fall = fall if art else fall - 4
        t = (p - start) % BEATS
        land = mid + (i % 3 - 1)
        if t <= fall:
            q = t / fall
            T.dot(x - drift * q + np.sin(t * 1.1 + i), base - up + (land - base + up) * q ** 1.2, 'mo_damask', 6.8 if (t + i) % 4 < 2 else 5.6)
            if (t + i) % 4 < 2:
                T.dot(x - drift * q + np.sin(t * 1.1 + i) + 1, base - up + (land - base + up) * q ** 1.2, 'mo_damask', 5.2)
        elif t < 28:
            T.dot(x - drift - 1.7 * (t - fall), land, 'mo_damask', 6.6)
    t = (p - 6 - (13 if art else 9)) % BEATS                                   # the first one to land makes one ring
    if t < len(RING):
        T.sprite(RING[t], 33 - len(RING[t][0]) // 2, int(mid) - 1 + len(RING[t]) // 2, {'o': ('mo_springriver', 7.0 - .5 * t), 'c': ('mo_springriver', 5.4 - .5 * t)})


RING = (['oo'], ['.ooo.', 'o...o', '.ccc.'], ['..ooooo..', 'oo.....oo', '..ccccc..'], ['..ooooooo..', 'oo.......oo', 'o.........o', 'cc.......cc', '..ccccccc..'], ['...oo.oooo....', '.o..........o.', 'o............o', '.c..........c.', '...cccc.cc....'])


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art)
    vultures(T, art, p, 1)
    cliff(T, art)
    spring(T, art)
    ruin(T, art)
    shadows(T, art, p)
    growth(T, art)
    vultures(T, art, p, 0)
    petals(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'castle on the bluff')


if __name__ == '__main__':
    skies = {'the forenoon sky': [(y, pk.shade('mo_fountainnoon', s)) for y, s in ((0, 0), (24, .2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
