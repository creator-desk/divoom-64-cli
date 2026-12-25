"""kerkini-buffalo: one of the Greece series, held for 5 June 2029. On Lake Kerkini, before sunrise, a flat boat stops for a line of water buffalo swimming across, and a white egret rides on the last one. For a 64x64 LED panel.

The picture. A wide, still, pink lake under a mauve sky, two pale ridges with mist at their foot, and a bank of mist at the left edge. A line of dark heads swims out of it and across to the right: held level, chins on the water, two pale horns in a crescent, an ear, a wide grey muzzle, a low back behind, and a small open V of ripples. They are five, and not copies: the one in front carries its nose a row higher, a calf with a large ear and a bud for a horn keeps close behind its mother, one blows a puff of water, and the last has a longer back on which the egret stands. In front lies a boat of planks with two people whole in it: the boatman, grey hair, tan, in a brown jacket with a dark collar, sitting on the stern board with both fists on his pole; and a teenager, black hair, dark brown skin, in an orange life jacket with a dark strap over a teal shirt, a hand on the knee. Two pelicans float on the left, rose white, with yellow pouches.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The line goes by like a train at a level crossing, and the boat waits. The last one comes past, and the egret has seen the two in the boat: it looks at them, the boatman nods, and the egret dips its head. Behind it the lane is empty, and a pelican has paddled up to it. The first faint head in the mist is enough for the pelican, which turns round and paddles aside with dignity. The boatman sees it later: the visitor looks after the egret, which looks back, and he slants his pole to set out. When the head has passed his bow he stands the pole up again. The visitor waves as the line goes by.

How the loop closes. The line is a frieze 96 columns long that moves on by exactly 96 in a loop, three columns a pose, two poses and a rest. Whoever has left at the right comes in again at the left inside the mist. The gap behind the last one is 18 columns, not quite two seconds, and the mist hides the end of it: so the way looks clear and is not.

The face. The light text pair stands on the mauve blue of the upper sky, kept under step .6 to row 25. The horizon lies on row 35, and nothing moves above row 31. In the art version the horizon stands seven rows higher, the ridges are taller, and the sky runs through its whole gradient.

Facts, from pages that were read. An encyclopedia on the lake: up to 17 km long and 5 km wide, buffalo herds in the area, the mountains Belasica (Belles) and Krousia around it. A travel guide to Greece: the buffalo can be seen swimming there, and the pelicans look even pinker at dawn. A travel magazine: more than 4,000 buffalo, Dalmatian and great white pelicans, great egrets flying over the reeds, and the plava, the lake's wooden boat, about 6 m long and 1 m wide, with a straight plank bottom. A Greek society for local breeds: 124-145 cm at the withers for bulls, 120-140 for cows, a dark grey to black coat, black horns of medium length. An encyclopedia on the water buffalo: 240 to 300 cm long; on the Dalmatian pelican: 160 to 180 cm long, a bill of 37 to 45 cm; on the great white pelican: a pink tinge and a yellow pouch; on the great egret: up to 1 m tall, bill yellow and legs black outside the breeding season. A university's animal database: the cattle egret, 46 to 56 cm long, perches on the backs of large animals.

Not found in a source: an egret on a swimming buffalo at this lake, and buffalo swimming there in a line at sunrise. The one that is known to ride is the cattle egret; the one drawn has the long neck, the yellow bill and the dark legs of the great egret. How the boats are poled was not found either; the one here is broader than a plava and has square ends.

Sizes. 5 px to the metre for boat and people: the boat 28 columns, 5.6 m; the two in it 11 rows sitting, one and a half times life size, so that a face has room; a buffalo from muzzle to the end of its back 14 columns, 2.8 m, the last 20.

Where it departs from them. The buffalo's heads are about three times life size against their backs, or no horn would be seen, and the far horn stands in front of the crown so that the two make the crescent. The egret is 11 rows high, 2.2 m on that scale, twice a great egret. The pelicans are 14 columns long with the bill, 2.8 m, a little over one and a half times life size; they are also nearer.

Set here: `HERD`, `LINE`, `ROUND` and `PACE` (the frieze), `LOOKS` (the egret's head), `NEARER` and `OTHER` (the pelicans), `DOES`, `TURNS` and `WAVES` (the two in the boat), and `check_story`, which stops the build when an arm is not five pixels joined by their edges or when a pelican touches the line.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'kerkini-buffalo'
FRAMES, SPEED = 48, 200
META = {"title": "Right of Way", "category": "nature",
        "description": "Before sunrise on Lake Kerkini in northern Greece a flat plank boat has stopped. A line of water buffalo is swimming past its bow, noses, horns and backs above the pink water, a calf beside its mother. On the last back stands a white egret, like a passenger. The boatman nods, reaches for his pole, and sees the next head coming out of the mist. "
                       "#greece #kerkini #lake #waterbuffalo #egret #pelican #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'gr_mistlake': pk.make_ramp(['#34345C', '#6C6490', '#AE88AE', '#E8AABA', '#FAD2C8', '#FFF6E4']),
    'gr_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'gr_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'gr_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'gr_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'gr_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'gr_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'gr_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'gr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'gr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'gr_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'gr_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('gr_mistlake',)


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


# ---- lake, mountains and mist. In the art version the horizon stands higher and the sky is the whole gradient
LAKE = 'gr_mistlake'
HORIZON = {True: 28, False: 35}
SKY = {True: ((0, 0), (9, .6), (17, 2.0), (24, 4.2), (28, 5.6)), False: ((0, 0), (12, .2), (25, .6), (28, 1.4), (31, 3.0), (35, 5.4))}
WATER = {True: ((28, 5.3), (33, 5.0), (42, 4.9), (52, 4.3), (63, 3.0)), False: ((35, 6.0), (40, 5.4), (52, 4.6), (63, 3.4))}
#      crests, farther and nearer: (column, rows above the horizon)
FAR = ((0, 6), (6, 7.4), (12, 6.4), (20, 8), (27, 7), (34, 7.6), (41, 6.6), (47, 8.6), (52, 10.6), (56, 10.8), (63, 8.4))
NEAR = ((0, 4.4), (8, 3), (17, 4.2), (25, 2.6), (33, 3.4), (44, 2), (52, 4.4), (58, 5.6), (63, 6.4))
TALL = {True: 1.6, False: 1.0}


def lake(art):
    """Sky, two ridges in the haze, the mist at their foot, and flat water in few level strokes."""
    T = Tones()
    h = HORIZON[art]
    T.put(YY < h, LAKE, whole(np.interp(YY, *zip(*SKY[art])), 4))
    for crest, tone, seed in ((FAR, 3.4, 3), (NEAR, 2.2, 8)):
        top = h - TALL[art] * np.interp(XX, *zip(*crest)) + .5 * (vn(XX, YY * 0, 3.0, seed) - .5)
        T.put((YY >= top) & (YY < h), LAKE, whole(np.interp(h - YY, (0, 1.5, 5, 12), (5.6, 4.6, tone + .6, tone)), 4))
    T.put(YY >= h, LAKE, whole(np.interp(YY, *zip(*WATER[art])), 4))
    for x, y, w, by in STROKES[art]:
        T.lift((YY == y) & (XX >= x) & (XX < x + w), by)
    return T


STROKES = {True: ((4, 32, 14, .5), (30, 33, 20, .5), (8, 35, 9, -.4), (44, 37, 15, .5), (24, 53, 9, -.5), (2, 61, 12, -.5), (20, 62, 7, .6)),
           False: ((6, 38, 12, .5), (34, 40, 17, .5), (24, 53, 9, -.5), (2, 61, 12, -.5), (20, 62, 7, .6))}

HORN = 8.6
# ---- the buffalo, swimming to the right, one animal each: B hide, K where the sky lights its brow, C the browner calf, b back lit by the sky, h near horn, f far horn, E and e ear, o eye, g muzzle, n nostril; the last row is the waterline
HIDE = dict(B=('gr_hair', 1.4), K=('gr_hair', 2.8), C=('gr_hair', 2.2), b=('gr_greystone', 2), h=('gr_greystone', HORN), f=('gr_greystone', HORN - 1), E=('gr_hair', 4.4), e=('gr_hair', 3.6), o=('gr_hair', 4.4), g=('gr_greystone', 5.6), n=('gr_greystone', 1.4))
HEADS = ['.hh.....f.....', 'hh.......f....', 'hhh.....ff....', '.hhhhKKff.....', 'EE..BBBBB.....', '.EEeBoBBBK....', '...BBBBBBBKgg.', 'bbbBBBBBBBBggn', 'BBBBBBBBBBBggg']
HERD = {
    'lead': HEADS[:5] + ['.EEeBoBBBKKgg.', '...BBBBBBBBggn', 'bbbBBBBBBBBggg', 'BBBBBBBBBBB...'],
    'mother': HEADS,
    'calf': ['..h.......', '..hKKK....', '...CCCCK..', '.EEeCoCCg.', 'EE.CCCCCgn', 'CCCCCCCCgg'],
    'puffer': HEADS,
    'last': ['......' + row for row in HEADS[:7]] + ['bbbbbb' + HEADS[7], 'BBBBBB' + HEADS[8]],
}
#      where each one's left column is in the line, and its waterline
LINE = {'last': (0, 44), 'puffer': (22, 44), 'calf': (37, 46), 'mother': (48, 44), 'lead': (64, 44)}
ROUND = 96
PACE = ROUND // BEATS
FIRST = 12
PUFF = 2                                                                      # the pose in which one of them blows


def where(who, p):
    """The left column of a buffalo at pose p, from off the panel at the left to off it at the right."""
    return (FIRST + LINE[who][0] + PACE * p + 32) % ROUND - 32


def wake(T, x, y, w):
    """A small open V behind a head, a shade lighter than the water."""
    for dx, dy, n, by in ((w - 4, 1, 4, 1.0), (w - 9, 2, 5, .8), (-3, 1, 5, .6), (-6, -1, 5, .8)):
        T.lift((YY == y + dy) & (XX >= x + dx) & (XX < x + dx + n), by)


# ---- the egret on the last back, facing right; the last row is that of its feet
BIRD = dict(w=('gr_fencewhite', 9.4), s=('gr_fencewhite', 6.4), y=('gr_cloth_yellow', 5), e=('gr_hair', .6), l=('gr_hair', 1))
BODY = ['...ww...', '.wwww...', 'swwww...', '.sss....', '..l.l...', '..l.l...']
EGRET = {
    'ahead': ['...ww...', '...weyyy', '..ww....', '..w.....', '..ww....'],
    'look': ['...ww...', '...wey..', '..ww..yy', '..w.....', '..ww....'],
    'dip': ['........', '........', '....ww..', '...wwey.', '..ww..y.'],
    'back': ['..ww....', 'yyew....', '...ww...', '....w...', '...ww...'],
}
LOOKS = {0: 'ahead', 6: 'look', 11: 'dip', 13: 'look', 14: 'back', 22: 'ahead'}

# ---- pelicans, facing right: w back, s wing, d belly in shade, g bill, y pouch, k wing tip
ROSE = dict(w=(LAKE, 8.8), s=(LAKE, 7.6), d=(LAKE, 6.6), y=('gr_cloth_yellow', 5), g=('gr_greystone', 5), e=('gr_hair', .6), k=('gr_violetshade', 4))
PELICAN = ['.....www......', '.....wewg.....', '.....ww.ygg...', '......ww.yygg.', '.wwwwww...yyyg', 'swwsswwww.....', 'kssswwwww.....', '.ddddddd......']
#      pose: (left column, waterline, facing left)
NEARER = {0: (17, 57, 0), 4: (17, 56, 0), 5: (18, 55, 0), 6: (18, 53, 0), 7: (19, 52, 0), 8: (19, 51, 0), 9: (19, 51, 1), 10: (19, 53, 1), 11: (18, 55, 1), 13: (17, 57, 1), 19: (17, 57, 0)}
OTHER = {0: (1, 61, 0), 7: (2, 61, 0), 9: (3, 61, 0), 12: (2, 61, 0), 14: (1, 61, 0)}

# ---- the boat and the two in it, facing left
MAN = dict(g=('gr_hair', 8.6), s=('gr_skinwheat', 5.6), e=('gr_hair', .4), c=('gr_dog', 1.6), j=('gr_dog', 2.8), t=('gr_denim', 3), o=('gr_hair', .8))
TEEN = dict(h=('gr_hair', .6), s=('gr_skincoffee', 4.8), e=('gr_hair', 0), v=('gr_tangerine', 5), k=('gr_hair', 1.4), t=('gr_denim', 4.4), o=('gr_hair', .8))
#      heads: hair, forehead, eye, nose, chin and neck; then the bodies, sitting, thighs forward, shins down, shoes on the floor
HEAD = ['.ggg.', '.sssg', '.sesg', 'ssssg', '.sss.', '..cc.']
TRUNK = ['..jjjj', '..jjjj']
LEGS = ['.ttttt', '.tt...', 'oo....']
YOUNG = ['.hhhh', '.sshh', '.sesh', 'ssssh', '.sss.', '..ss.']
VEST = ['..vkvvv', '..vkvvv', '.tttttt', '.tt....', 'oo.....']
#      what the boatman does: (columns his trunk, head and fists go forward, rows his head goes down, columns the pole moves in three rows)
STANDS = {'rest': (0, 0, 0), 'nod': (0, 1, 0), 'reach': (-1, 0, 1)}
DOES = {0: 'rest', 9: 'nod', 11: 'rest', 12: 'reach', 16: 'rest'}
TURNS = {0: 0, 11: 1, 17: 0}                                                  # the visitor's head: 1 looks after the egret
WAVES = {0: 0, 26: 1, 27: 2, 28: 1, 29: 2, 30: 0}
DECK = 60                                                                     # the row of the boat's near edge
POLE = 15
START = 2


def fists(x, y, what):
    """The pole and both arms of the boatman: a column for each row of the pole, then each arm from its shoulder to its fist."""
    lean, _, slope = STANDS[what]
    x += lean
    pole = {y - 11 + k: x - 1 + slope * (k // 3 - 2) for k in range(POLE)}
    return pole, [(x + 2, y - 4), (x + 1, y - 4), (x, y - 4), (x, y - 5), (x - 1, y - 5)], [(x + i, y - 3) for i in (3, 2, 1, 0, -1)]


def boatman(T, x, y, what):
    """Sits on the stern board, front of the face at column x + 1, soles on row y, both fists on the pole."""
    lean, down, _ = STANDS[what]
    pole, far, near = fists(x, y, what)
    T.sprite(LEGS, x, y, MAN)
    T.sprite(TRUNK, x + lean, y - 3, MAN)
    T.sprite(HEAD, x + lean + 1, y - 5 + down, MAN)
    for row, col in pole.items():
        T.dot(col, row, 'gr_greystone', 1.6)
    for arm, step in ((far, 2.2), (near, 3.5)):
        for c, row in arm[:-1]:
            T.dot(c, row, 'gr_dog', step)
        T.dot(*arm[-1], 'gr_skinwheat', 5.6)


#      the visitor's near arm, from shoulder to hand: the hand on the knee, or up at the height of the eyes, waving
ARM = {0: ((4, -4), (4, -3), (3, -3), (2, -3), (1, -3)), 1: ((5, -5), (6, -5), (6, -6), (6, -7), (6, -8)), 2: ((6, -5), (7, -5), (7, -6), (7, -7), (7, -8))}


def visitor(T, x, y, turned, wave):
    """Sits on a plank, soles on row y; the head turns by itself."""
    T.sprite(VEST, x, y, TEEN)
    T.sprite(YOUNG, x + bool(turned), y - 5, TEEN, bool(turned))
    for dx, dy in ARM[wave][:-1]:
        T.dot(x + dx, y + dy, 'gr_cloth_teal', 4)
    T.dot(x + ARM[wave][-1][0], y + ARM[wave][-1][1], 'gr_skincoffee', 5.2)


def check_story():
    """Stops the build when an arm is not five pixels joined by their edges, or when the pelican and the line touch."""
    arms = {f'visitor {k}': a for k, a in ARM.items()}
    for what in STANDS:
        _, arms['far ' + what], arms['near ' + what] = fists(53, 59, what)
    for k, a in arms.items():
        if len(set(a)) != 5 or any(abs(x - u) + abs(y - v) != 1 for (x, y), (u, v) in zip(a, a[1:])):
            raise ValueError(f'the arm {k} is {a}')
    for p in range(BEATS):
        x, y, left = at_pose(NEARER, p)
        bird = {(x + i, y - 7 + j) for j, row in enumerate(PELICAN) for i, c in enumerate(row[::-1] if left else row) if c != '.'}
        for who, rows in HERD.items():
            u, v = where(who, p), LINE[who][1]
            if any((u + i + d, v - len(rows) + 1 + j + e) in bird for j, row in enumerate(rows) for i, c in enumerate(row) if c != '.' for d, e in ((0, 0), (1, 0), (-1, 0), (0, 1))):
                raise ValueError(f'{who} touches the pelican at pose {p}')


def boat(T, x, y, p):
    """Flat, of planks, square at both ends; row y is its near edge."""
    w = 28
    T.put((YY == y - 2) & (XX > x + 1) & (XX < x + w - 2), 'gr_dog', 5.2)
    T.put((YY == y - 1) & (XX > x) & (XX < x + w - 1), 'gr_dog', 3.4)
    T.put((YY == y - 1) & (abs(XX - x - 17) <= 1), 'gr_dog', 5.2)                # a cross plank, so that pole and floor make no cross
    for seat in (x + 8, x + 22):
        T.put((YY == y - 2) & (XX >= seat) & (XX < seat + 4), 'gr_dog', 6.4)
    visitor(T, x + 5, y - 1, at_pose(TURNS, p), at_pose(WAVES, p))
    T.put((YY == y) & (XX >= x) & (XX < x + w), 'gr_dog', 6.2)
    T.put((YY == y + 1) & (XX >= x) & (XX < x + w), 'gr_dog', 3.8)
    T.put((YY == y + 2) & (XX > x + 1) & (XX < x + w - 1), 'gr_dog', 1.8)
    T.put((YY == y - 1) & ((XX == x) | (XX == x + w - 1)), 'gr_dog', 6.2)
    boatman(T, x + 19, y - 1, at_pose(DOES, p))


def mist(im, art):
    """A bank at the left edge out of which the line comes, thinner to the right and toward the viewer."""
    end = 17 + 5 * (vn(YY, YY * 0, 3.0, 4) - .5) - 1.1 * np.maximum(0, YY - 47)
    a = np.clip((end - XX) / 11, 0, 1) * np.interp(YY, (27, 31, 49, 55), (0, .96, .96, 0))
    a = whole(a, 8)[..., None]
    return im * (1 - a) + np.array(rgb(pk.shade(LAKE, 6.6)), float) * a


def scene(p, art):
    p = (p + START) % BEATS
    T = lake(art)
    for who in HERD:
        wake(T, where(who, p), LINE[who][1], len(HERD[who][0]))
    im = np.zeros((N, N, 3))
    T.lay(im)
    G = Tones()
    for who in HERD:
        x, y = where(who, p), LINE[who][1]
        G.sprite(HERD[who], x, y, HIDE)
        if who == 'last':
            G.sprite(EGRET[at_pose(LOOKS, p)] + BODY, x - 2, y - 2, BIRD)
        if who == 'puffer' and 0 <= p - PUFF < 3:
            for dx, dy, step in (((13, -2, 9), (14, -3, 9)), ((13, -4, 9), (14, -5, 9.4), (15, -3, 9.4), (13, -3, 8.6)), ((14, -6, 8.4), (16, -4, 8.4), (16, -2, 8.4)))[p - PUFF]:
                G.dot(x + dx + 1, y + dy - 1, LAKE, step)
    G.lay(im)
    im = mist(im, art)
    G = Tones()
    for table in (NEARER, OTHER):
        x, y, left = at_pose(table, p)
        G.sprite(PELICAN, x, y, ROSE, bool(left))
    boat(G, 34, DECK, p)
    G.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'right of way')


if __name__ == '__main__':
    check_story()
    skies = {'the sky before sunrise': [(y, pk.shade(LAKE, s)) for y, s in ((0, 0), (25, .6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
