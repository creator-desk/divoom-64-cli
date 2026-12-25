"""mulberry-sheet: one of the Kansas series, for 12 June 2028. Four people hold a white bedsheet by its corners under a mulberry tree, a fifth shakes the branch, and a small child walks across between the berries without squashing one; its feet were purple all along. For a 64x64 LED panel.

The picture. A bright forenoon in the middle of June. One spreading mulberry tree with a brown-grey trunk and a fresh green crown, a wide sky under it, a strip of ripe wheat at the horizon between two hedges, short grass dappled with leaf shade. The sheet hangs from four corners in a shallow hollow whose middle lies on the grass, which is why a child can walk on it. Behind it hold a man with black hair and a light green T-shirt and a grandmother with a white bun and a yellow blouse; in front, seen from the side, a girl with a red plait in a blue dress and a boy with black curls in an orange shirt and grey-blue shorts. A tall woman with a brown ponytail, in a teal shirt, has both hands on the low branch. A basket of berries stands by the trunk. The child has fair hair, coral dungarees and bare feet.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses), told from the first shake. The branch goes down and springs up three times and each time three berries come off it; the four look up, then down at the catch. The child has been standing by the tree. It walks in at the left edge and goes over the white on careful feet, arms out, its eyes on the berries, and goes round every one. At the right edge it turns, arms held out, very proud. The others look along the sheet, and there is a neat line of purple footprints, left, right, left, right. The grandmother laughs so much that her shoulders shake and her corner sinks, then the others do, and the child flicks up one foot behind it and there is the reason: the berries it trod on in the grass before. The film opens on the finished line.

How the loop closes. The two in front lift their edge and step in, and the berries roll over the far edge into the basket, which is always about as full. The edge that comes up covers the prints and shows the plain underside. With the sheet folded up between them the two on each side change corners, the front edge goes down again, and the clean side is on top. The child has meanwhile run round behind the sheet to the tree. That a sheet has only two sides, and that the second is still clean every time, is the licence of the loop.

The face. The light text pair stands in the deep shade of the crown, one even tone; leaves catch light only at the rim and nothing moves above row 28 between columns 10 and 54. In the art version the whole crown is lit and the sky stands round it.

Facts, each from a page or leaflet that was read. Kansas Wildflowers and Grasses: white mulberry grows throughout the state, up to 55 feet, is sometimes planted for shade and bears white, red or dark purple fruit in May and June; red mulberry grows in the eastern four fifths, its fruit is dark purple, in June and July, its bark greyish brown to reddish brown. Health and Wellness Coalition of Wichita, leaflet on mulberries: common in the city, season from late May through June, ripe fruit black or purple and falling at a light touch, hands get stained, dark purple stains on summer sidewalks, and picking is a good thing for families to do. California Rare Fruit Growers: the fruit is gathered by spreading a sheet on the ground and shaking the limbs, and fallen fruit is tracked indoors. Stark Bro's growing guide: a sheet or tarp under the tree, a gentle shake.

Not found in a source of that kind: that people in Kansas hold the sheet up by its corners. The pages lay it on the ground. Here it is this family's way.

Sizes. About 10 px to the metre for the people: 16 to 17 px for the grown-ups, 14 for the boy, 10 for the child. A step of the child is 3 px or 0.3 m; a study of walking in small children gives 0.34 m at two years and 0.38 m at three. The largest household sheets are about 2.7 by 2.6 m; this one is 38 px or 3.8 m along its near edge, 1.4 times life, so that a line of ten prints has room. A berry is one pixel, some four times life, a print two. The crown is about 6 m across and the tree is cut down to a low one: 9 to 12 m would be twice the panel.

Where it departs from life. All prints have the same strength, though a foot would run dry. Nobody is a real person, the place is none in particular, and there is no lettering.

Set here for the series: the new `ks_*` ramps and the light text pair in the crown; `sheet`, a cloth held at four corners given as u and v for each pixel, so that berries, prints and folds stay on it when it is lifted; `path`, an arm of a fixed number of pixels that share edges, which goes down the front edge of the body in its sleeve and is bare only from the elbow on, and which stops the build when a hand is out of reach.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mulberry-sheet'
FRAMES, SPEED = 48, 200
META = {"title": "Purple Feet", "category": "everyday",
        "description": "Middle of June in Kansas, and the mulberries are ripe. Four people hold a white bedsheet by its corners, a fifth shakes the branch, and dark berries patter down. A small child tiptoes across between them, arms out, and does not squash a single one. Everybody looks along the sheet, and there it is: a neat line of purple footprints. "
                       "#kansas #mulberry #june #summer #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ks_ripewheat': pk.make_ramp(['#5A3420', '#9A6426', '#D09430', '#E8BC54', '#F6DC92', '#FFF8DC']),
    'ks_junecrown': pk.make_ramp(['#08302C', '#155036', '#2F7E34', '#6CB038', '#B4DA5C', '#F2FAB8']),
    'ks_shortgrass': pk.make_ramp(['#1E4A38', '#3C7242', '#6A9C48', '#9CC25C', '#CCDE8C', '#F6F8D0']),
    'ks_mulberry': pk.make_ramp(['#180A28', '#3A1450', '#6A2A88', '#9A5CB8', '#CCA4DC', '#F6ECFA']),
    # ---- carried over through Greece's opener from earlier series, colours unchanged
    'ks_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'ks_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'ks_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ks_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ks_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'ks_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'ks_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'ks_maplebark': pk.make_ramp(['#1E1A2A', '#443C44', '#70665F', '#A0948A', '#CEC2AC', '#F4ECD6']),
    'ks_lastsnow': pk.make_ramp(['#44507C', '#7884A8', '#AAB2C6', '#D4D4D4', '#F4EEDE', '#FFFDF4']),
    'ks_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'ks_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ks_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'ks_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'ks_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'ks_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ks_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ks_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ks_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ks_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'ks_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('ks_junecrown', 'ks_icemorning',)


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


# ---- the story, pose by pose (32 poses), counted from the first shake; the loop opens at pose OPEN, with the line of prints finished
OPEN = 18
#      the branch: rows its free end is pulled down or springs up; at her hands it goes down one row (1) and comes back (0)
SHAKE = {0: 0, 1: 1, 2: -1, 3: 0, 5: 1, 6: -1, 7: 0, 10: 1, 11: -1, 12: 0}
#      the near edge of the sheet: how many of its rows are lifted, and how far the two in front have come forward
LIFT = {0: 0, 25: 2, 26: 4, 27: 6, 28: 8, 29: 0}
COME = {0: 0, 25: 1, 28: 2, 30: 1, 31: 0}
#      the steps those two take after it; their hands stay out in front of them
STEPIN = {0: 0, 28: 1, 29: 2, 30: 1, 31: 0}
#      rows the near edge still lacks while the other side is spread out
SLACK = {0: 0, 29: 6, 30: 3, 31: 0}
#      rows a corner sinks because its holder laughs, shoulders and all: far left, far right, near left, near right
SINK = {0: (0, 0, 0, 0), 20: (0, 1, 0, 0), 21: (1, 0, 0, 0), 22: (0, 1, 0, 1), 23: (0, 0, 1, 0), 24: (0, 1, 0, 0), 25: (0, 0, 0, 0)}
#      where they look: 'up' into the tree, 'down' on the sheet, 'level' at the child or at each other
FARL = {0: 'up', 8: 'down', 21: 'level', 23: 'down', 25: 'level', 28: 'down', 30: 'up'}
FARR = {0: 'up', 9: 'down', 20: 'level', 28: 'down', 31: 'up'}
NEARL = {0: 'up', 7: 'down', 19: 'level', 27: 'down', 31: 'up'}
NEARR = {0: 'up', 10: 'down', 18: 'level', 29: 'down', 30: 'up'}


# ---- the sheet: u from its left to its right edge, v from its far to its near edge
FARX, NEARX = (20, 43), (13, 50)
FARROW, NEARROW = 45, 56
LINEN = 'ks_lastsnow'


def corners(q):
    """Where the four corners are held: far left, far right, near left, near right."""
    s, up, come, slack = at_pose(SINK, q), at_pose(LIFT, q), at_pose(COME, q), at_pose(SLACK, q)
    f = round(up * .1)
    n = NEARROW + (slack > 0) + (0 < slack < 5)
    return (FARX[0], FARROW + f + s[0]), (FARX[1], FARROW + f + s[1]), (NEARX[0] + come, n + s[2] - 2 * (up > 0)), (NEARX[1] - come, n + s[3] - (up > 0))


def sheet(q):
    """For every pixel the u and v of the cloth seen there, -1 where there is none, and whether its underside is seen."""
    c = corners(q)
    up, slack = at_pose(LIFT, q), at_pose(SLACK, q)
    u, v = np.meshgrid(np.linspace(0, 1, 260), np.linspace(0, 1, 200))
    x = (1 - v) * (c[0][0] + (c[1][0] - c[0][0]) * u) + v * (c[2][0] + (c[3][0] - c[2][0]) * u)
    low = 50.4 + 10.2 * v                                                      # the cloth on the grass
    ease = np.clip((v - .5) / .5, 0, 1)
    low = low - up * ease ** 1.4 - slack * .7 * v
    side = (1 - v) * ((1 - u) * c[0][1] + u * c[1][1]) + v * ((1 - u) * c[2][1] + u * c[3][1])
    w = np.abs(2 * u - 1) ** (1.9 + .7 * v)                                              # the pull of the hands, strongest at the corners
    sag = 1.8 * 4 * v * (1 - v)
    y = low * (1 - w) + (side + sag) * w
    U, V, under = np.full((N, N), -1.0), np.full((N, N), -1.0), np.zeros((N, N), bool)
    back = np.gradient(y, axis=0) < 0
    for j in range(200):
        a, b = np.round(x[j]).astype(int), np.round(y[j]).astype(int)
        U[b, a], V[b, a], under[b, a] = u[j], v[j], back[j]
    return U, V, under


#      long folds from the four corners into the hollow: from which corner, and how far
FOLDS = (0, 8, 7), (1, -8, 7), (2, 11, -1), (3, -11, -1)


def linen(T, q):
    """A hollow: the light comes from the upper left, so the slope under the far left rim lies in shade and the one toward the near right catches it."""
    U, V, under = sheet(q)
    on = U >= 0
    below = np.roll(on, 1, 0) & ~on & (YY > 50)
    T.lift(below, -1.6)
    r = np.hypot((U - .46) / .44, (V - .42) / .46)
    s = np.interp(r, (.45, 1), (6.4, 7.7)) + .5 * (U + V > 1.25)
    c = corners(q)
    for i, dx, dy in FOLDS:
        x, y = c[i][0] + .5 + np.sign(dx), c[i][1] + 1.5
        t = np.clip(((XX + .5 - x) * dx + (YY + .5 - y) * dy) / (dx * dx + dy * dy), 0, 1)
        s = np.where(np.hypot(XX + .5 - x - t * dx, YY + .5 - y - t * dy) < .62, s - 1.7 + .9 * t, s)
    s = np.where(under, 6.6 - .8 * (np.abs(U - .3) < .03) - .8 * (np.abs(U - .72) < .03), s)
    T.put(on, LINEN, whole(np.clip(s, 5, 8.4), 2))
    T.put(on & ~np.roll(on, -1, 0), LINEN, 8.6)                                  # the near edge, a light band over its own shadow
    T.put(on & ~np.roll(on, 1, 0) & (V < .1), LINEN, 8.8)
    return U, V, under


# ---- berries: the pose they leave the branch, the column they start in, the place where they strike the sheet (each flies its own slant), and where they roll to a rest in the sag
FALL = ((1, 30, 31, 58, 30, 58), (1, 43, 43, 58, 36, 59), (1, 21, 20, 58, 24, 58), (5, 21, 23, 58, 27, 59),
        (5, 43, 43, 58, 40, 58), (5, 30, 31, 52, 32, 52), (10, 43, 40, 50, 37, 52), (10, 30, 30, 50, 27, 52), (10, 21, 22, 52, 21, 52))
TOP, DROP, ROLL = 31, 3, 3
BASKET = 31
HEAP = ((33, 50), (26, 51), (31, 50), (27, 52), (36, 52), (29, 52), (36, 50), (25, 53), (32, 52), (34, 51), (30, 51), (35, 51), (28, 50), (37, 51), (28, 52), (33, 53))


def row_of(V, under, x, v):
    """The row in which the place v of the cloth is seen in column x, or None when it is folded away."""
    d = np.where((V[:, x] >= 0) & ~under[:, x], np.abs(V[:, x] - v), 9)
    return int(d.argmin()) if d.min() < .07 else None


def berries(T, q, V, under):
    for k, (first, x0, x, row, rx, rr) in enumerate(FALL):
        top = TOP + (4 if x0 > 40 else 0) - k % 3
        down = first + -(-(row - top) // DROP)
        if q < first or q > 28 or (q >= 27 and k % 2) or (q == 28 and k % 4):
            continue
        if q < down:
            y = top + DROP * (q - first)
            if y > (33 if x0 > 40 else 29):
                T.dot(round(x0 + (x - x0) * (y - top) / (row - top)), y, 'ks_mulberry', .8)
            continue
        f = min(1, (q - down) * ROLL / max(1, abs(rx - x)))
        x, row = round(x + (rx - x) * f), round(row + (rr - row) * f)
        if q >= 25:                                                             # the lifted edge rolls them to the far side, into the basket
            f = min(1, (q - 24) / 3)
            row = min(row, 54)
            x, row = round(x + (HEAP[k][0] - x) * f), round(row + (HEAP[k][1] - row) * f)
        if V[row, x] >= 0 and not under[row, x]:
            T.dot(x, row, 'ks_mulberry', .8 + .8 * (k % 2))
            if k % 5 == 0 and f == 1 and q < 25:
                T.dot(x + 1, row, 'ks_mulberry', 6.6)


# ---- the child. STEP is the way from print to print; the far foot treads row 54, the near foot row 56
FIRST, STEP, STEPS, GO = 17, 3, 10, 9
ROW = 54, 56


def tread(k):
    return FIRST + STEP * k, ROW[k % 2]


def prints(T, q, V, under):
    done = min(STEPS, max(0, q - GO)) if q < 28 else 0
    for k in range(done):
        x, r = tread(k)
        for i in (0, 1):
            y = row_of(V, under, x + i, FLAT[r, x + i])
            if y:
                T.dot(x + i, y, 'ks_mulberry', 4.4)


FLAT = sheet(0)[1]


TOT = {'h': ('ks_straw', 6.4), 'H': ('ks_straw', 5.0), 's': ('ks_skinlight', 5.8), 'S': ('ks_skinlight', 4.8), 'e': ('ks_hair', .6), 'n': ('ks_skinlight', 5.8), 'c': ('ks_coral', 5.2), 'C': ('ks_coral', 4.0), 't': ('ks_shirtblue', 5.4), 'p': ('ks_mulberry', 4.6), 'P': ('ks_mulberry', 3.4), 'q': ('ks_mulberry', 6)}
RUN = (0, -2, 's'), (-1, -1, 's'), (-1, 0, 'P'), (3, -2, 'S'), (4, -1, 'S'), (4, 0, 'p')
FACE = {'up': ['.hhs..', 'hhses.', 'hhsssn', 'Hssss.', '.sss..'], 'level': ['.hhh..', 'hhhss.', 'hhses.', 'Hssssn', '.sss..'], 'down': ['.hhhh.', 'hhhhh.', 'hhsss.', 'Hssesn', '.sss..']}
TRUNK = ['tcct', 'cccC']


def tot(T, x, foot, look, arms, legs, flip=False):
    """The child, ten rows: x is the left column of a body four wide, foot the row of its soles."""
    m = (lambda i: x + 3 - i) if flip else (lambda i: x + i)
    for i, j, k in legs:
        T.dot(m(i), foot + j, *TOT[k])
    T.sprite([r[::-1] if flip else r for r in TRUNK], x, foot - 3, TOT)
    T.sprite(FACE[look], x - (1 if not flip else 1), foot - 5, TOT, flip=flip)
    for i, j, k in arms:
        T.dot(m(i), foot + j, *TOT[k])


#      arms and legs as (column, row from the sole, tone), the child facing right
OUT = ((4, -4, 't'), (5, -4, 's'), (6, -4, 's'), (6, -5, 's')), ((-1, -4, 't'), (-2, -4, 'S'), (-3, -4, 'S'), (-3, -5, 'S'))
PROUD = ((4, -4, 't'), (5, -4, 's'), (5, -3, 's'), (6, -3, 's')), ((-1, -4, 't'), (-2, -4, 'S'), (-2, -3, 'S'), (-3, -3, 'S'))
#      on one leg, the other knee bent and the foot flicked up behind, its flat sole turned toward us; both arms out for balance
SOLE = ((2, -2, 's'), (2, -1, 's'), (2, 0, 'p'), (1, 0, 'p'), (0, -2, 'S'), (-1, -2, 'S'), (-2, -2, 'q'), (-3, -2, 'q')), OUT[0] + OUT[1]
DOWN = (4, -4, 't'), (4, -3, 's'), (4, -2, 's'), (4, -1, 's'), (-1, -4, 't'), (-1, -3, 'S'), (-1, -2, 'S'), (-1, -1, 'S')
STAND = (0, -2, 's'), (0, -1, 's'), (0, 0, 'p'), (3, -2, 'S'), (3, -1, 'S'), (3, 0, 'P')


def child(T, q, front):
    """Behind the sheet and the tree (front False) or on the sheet."""
    if GO <= q < 24:
        if not front:
            return
        k = min(q - GO, STEPS - 1)
        if q - GO < STEPS:
            (x, r), (a, b) = tread(k), (tread(k - 1) if k else (FIRST - 2, 55))
            left = a + 1
            foot, legs = 56, []
            for c, e, skin, sole in ((x, r, 's', 'p'), (a, b, 'S', 'P')):
                legs += [(c - left + i, e - foot, sole) for i in (0, 1)] + [(c - left + (c < left), j - foot, skin) for j in range(54, e)]
            tot(T, left, foot, 'down', OUT[0] + (OUT if k else PROUD)[1], legs)
            return
        x = tread(STEPS - 1)[0] - 2
        how = at_pose({19: 'proud', 22: 'sole'}, q)
        if how == 'sole':
            tot(T, x, 56, 'level', SOLE[1], SOLE[0], True)
        else:
            tot(T, x, 56, 'level', PROUD[0] + PROUD[1], STAND, True)
        return
    if front:
        return
    x, foot, look, flip = at_pose({0: (24, 49, 'up', False), 6: (24, 49, 'down', False), 7: (22, 50, 'down', True), 8: (19, 52, 'down', True), 24: (39, 50, 'level', True), 25: (35, 49, 'level', True), 26: (31, 49, 'level', True), 27: (27, 49, 'level', True), 28: (24, 49, 'down', False), 30: (24, 49, 'up', False)}, q)
    tot(T, x, foot, look, OUT[0] + OUT[1] if q in (24, 25, 26) else DOWN, STAND if q % 2 else RUN if q in (24, 26) else STAND, flip)


# ---- the five others. A head is seven columns with its nose, six rows and a neck
def who(skin, step, hair, tone, shirt, st, legs, lt, shoe=('ks_hair', 2.0), n=7):
    return dict(s=(skin, step), S=(skin, step - .8), n=(skin, step - .5), e=('ks_hair', .2), h=(hair, tone), H=(hair, tone - 1.0), o=(shirt, st), O=(shirt, st - 1.2), r=(hair, tone - .5), t=(legs, lt), T=(legs, lt - .8), k=shoe, K=(shoe[0], shoe[1] + 1.6), arm=n)


MAN = who('ks_skinwheat', 5.2, 'ks_hair', .8, 'ks_junecrown', 7.0, 'ks_denim', 3.4)
GRAN = who('ks_skinchestnut', 5.0, 'ks_hair', 9.4, 'ks_cloth_yellow', 6.4, 'ks_denim', 2.0)
GIRL = who('ks_skinlight', 5.6, 'ks_ginger', 3.6, 'ks_boatblue', 4.4, 'ks_skinlight', 5.2, n=8)
BOY = who('ks_skincoffee', 4.7, 'ks_hair', .5, 'ks_tangerine', 5.0, 'ks_denim', 6.6, n=8)
TALL = who('ks_skinolive', 5.0, 'ks_hair', 3.8, 'ks_cloth_teal', 4.6, 'ks_denim', 3.0, n=10)

HEADS = {
    'man': {'level': ['.hhhhh.', 'hhhhhhh', 'hhsssss', 'hsesses', '.ssssn.', '.sssss.', '..SS...'], 'up': ['.hhhhh.', 'hhhsss.', 'hsessen', 'hsssss.', '.sssss.', '.ssss..', '..ss...'],
            'down': ['.hhhhh.', 'hhhhhhh', 'hhhhsss', 'hssssss', '.sessen', '.sssss.', '..SS...']},
    'girl': {'level': ['.hhhh..', 'hhhhhh.', 'hhssss.', 'hhsses.', 'hhssssn', 'H.ssss.', 'H.SS...'], 'up': ['.hhhh..', 'hhhsss.', 'hhsses.', 'hhssssn', 'hhssss.', 'H.sss..', 'H.SS...'],
             'down': ['.hhhh..', 'hhhhhh.', 'hhhhss.', 'hhssss.', 'hhssesn', 'H.ssss.', 'H.SS...']},
    'boy': {'level': ['.hhhhh.', 'hhhhhh.', 'hhhsss.', 'hhsses.', '.hssssn', '.sssss.', '..SS...'], 'up': ['.hhhh..', 'hhhhss.', 'hhsses.', 'hhssssn', '.hssss.', '.sssss.', '..SS...'],
            'down': ['.hhhhh.', 'hhhhhh.', 'hhhhss.', 'hhssss.', '.hssesn', '.sssss.', '..SS...']},
}
#      the tall woman, one head for the whole loop: five columns of face, and her hair on one side only
HER = ['.hhhh.', 'hhhhhh', 'hsssss', 'hseses', 'hssnss']
#      the grandmother: the man's head with a white bun at the back
HEADS['gran'] = {k: [r.replace('hs', 'Hs', 1) if i == 1 else r for i, r in enumerate(v)] for k, v in HEADS['man'].items()}
BUN = ['rh', 'rh']


def path(a, c, n):
    """The n pixels of an arm from shoulder a to hand c, each sharing an edge with the next. The upper arm goes straight down the front edge of the body; what is too long for the way hangs at the elbow."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    spare = n - 1 - abs(dx) - abs(dy)
    if spare < 0 or spare % 2:
        raise ValueError(f'an arm of {n} pixels does not end at {c} from {a}')
    sx = 1 if dx > 0 else -1
    down, up = spare // 2 + max(dy, 0), spare // 2 + max(-dy, 0)
    first = down if up else min(down, 2)
    over = abs(dx) - 1
    steps = [(0, 1)] * first + [(sx, 0)] + [(0, 1)] * (down - first) + [(sx, 0)] * (over // 2 if up else over) + [(0, -1)] * up + [(sx, 0)] * (over - over // 2 if up else 0)
    out = [a]
    for i, j in steps:
        out.append((out[-1][0] + i, out[-1][1] + j))
    return out


def grip(a, c, n):
    """The hand's place at the corner c for an arm of n pixels from shoulder a: on it, or a column short of it, where the gathered cloth begins."""
    s = 1 if c[0] > a[0] else -1
    for x in (0, 1, 2, 3):
        d = n - 1 - abs(c[0] - s * x - a[0]) - abs(c[1] - a[1])
        if d >= 0 and d % 2 == 0:
            return path(a, (c[0] - s * x, c[1]), n)
    raise ValueError(f'an arm of {n} pixels does not reach {c} from {a}')


def arm(T, k, way, s):
    """The sleeve down the front edge of the body to the elbow, the bare forearm from there to the hand, and above that two darker pixels of the other hand."""
    for i in (0, s):
        T.dot(way[-1][0] + i, way[-1][1] - 1, *k['S'])
    for p in way:
        T.dot(*p, *k['O' if p[0] == way[0][0] else 's'])


def gather(T, way, c, s):
    """The cloth bunched at the fist."""
    for x in range(way[-1][0] + s, c[0] + s, s) if (c[0] - way[-1][0]) * s >= 0 else ():
        T.dot(x, c[1], LINEN, 8.6)
    T.dot(way[-1][0] + s, c[1] + 1, LINEN, 6.0)


def holder(T, name, k, x, foot, body, leg, look, c, s, skirt=0):
    """One of the four: x the left column of a body four wide, s the side the sheet is on; the hands go to the corner c."""
    m = (lambda i: x + i) if s > 0 else (lambda i: x + 3 - i)
    top = foot - leg - body
    for i in (0, 2) if name in ('girl', 'boy') else (0, 3):
        for j in range(leg):
            T.dot(m(i), foot - j, *k['Kk'[i > 0] if j == 0 else 't' if i else 'T'])
            if name in ('man', 'gran') and j:
                T.dot(m(i + (1 if i == 0 else -1)), foot - j, *k['T' if i == 0 else 't'])
        if name in ('girl', 'boy'):
            T.dot(m(i + 1), foot, *k['Kk'[i > 0]])
    for j in range(body):
        for i in range(4):
            T.dot(m(i), top + 1 + j, *k['O' if i == 0 else 'o'])
    for j in range(skirt):
        for i in range(-1 if j else 0, 5 if j else 4):
            T.dot(m(i), top + 1 + body - skirt + j, *k['O' if i < 1 else 'o'])
    if name == 'boy':                                                           # shorts of two rows, bare legs under them
        for i in range(4):
            T.dot(m(i), foot - leg, *k['t'])
        for i in (0, 2):
            T.dot(m(i), foot - 1, *k['s' if i else 'S'])
    rows = HEADS[name][look]
    T.sprite(rows, x - 1 if s > 0 else x - 2, top, k, flip=s < 0)
    if name == 'gran':                                                          # her bun sits at the back of the head, a column beyond it
        T.sprite(BUN, x + 4, top - 6, k)
    if name == 'girl':
        for j, t in enumerate('hHhH'):
            T.dot(x - 1, top + 1 + j, *k[t])
        T.dot(x - 1, top + 5, 'ks_cloth_yellow', 6)
    near = grip((m(3), top + 1), c, k['arm'])
    arm(T, k, near, s)
    gather(T, near, c, s)


def hold(T, name, q):
    """One of the four at pose q. Who laughs sinks a row with the corner: the knees of the grown-ups give, the children stoop."""
    i = ('man', 'gran', 'girl', 'boy').index(name)
    c, step, dip = corners(q)[i], at_pose(STEPIN, q), at_pose(SINK, q)[i]
    if name == 'man':
        holder(T, name, MAN, 14, 50, 5, 4 - dip, at_pose(FARL, q), c, 1)
    elif name == 'gran':
        holder(T, name, GRAN, 47, 50, 4, 4 - dip, at_pose(FARR, q), c, -1)
    elif name == 'girl':
        holder(T, name, GIRL, 6 + step, 62, 6 - dip, 3, at_pose(NEARL, q), c, 1, 2)
    else:
        holder(T, name, BOY, 54 - step, 62, 5 - dip, 3, at_pose(NEARR, q), c, -1)


def holders(T, q, front):
    for name in ('girl', 'boy') if front else ('man', 'gran'):
        hold(T, name, q)


# ---- the tree
BARK, LEAF = 'ks_maplebark', 'ks_junecrown'
ROUND = ((32, 9, 14, 8), (18, 11, 11, 7.5), (46, 11, 12, 7.5), (8, 18, 8, 6), (56, 18, 8, 6), (24, 20, 10, 6), (42, 20, 10, 6), (13, 24, 8, 4.4), (51, 24, 9, 5), (32, 22, 9, 5))
NEAR = ((8, 23, 11, 6), (56, 23, 11, 6), (20, 26, 9, 3.6), (45, 26, 9, 3.8), (32, 26, 9, 3.2), (3, 9, 9, 12), (61, 9, 9, 12))


LEAVES_AT = 60


def limb(a, b, r0, r1):
    """A limb from a to b that narrows from r0 to r1."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX + .5 - a[0]) * dx + (YY + .5 - a[1]) * dy) / (dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - a[0] - t * dx, YY + .5 - a[1] - t * dy) <= r0 + (r1 - r0) * t


def trunk(T, art):
    w = np.interp(YY, (24, 32, 42, 46, 48), (3.2, 2.8, 3.0, 3.8, 5.2))
    on = (np.abs(XX + .5 - 26.2 - .5 * np.sin(YY * .22)) <= w) & (YY >= 26) & (YY <= 48 - (np.abs(XX - 26) > 4))
    on |= limb((25, 33), (14, 24), 1.9, 1.2) | limb((27.5, 33), (36, 24), 1.9, 1.2)
    u = (XX + .5 - 26.2) / 3.4
    s = 3.9 - 1.5 * u + 1.0 * (vn(XX * 1.7, YY * .45, 1.6, 6) - .5) - .9 * (YY < 31)
    T.put(on, BARK, whole(np.clip(s, 1.4, 5.6), 2))


def crown(T, art):
    on, s = np.zeros((N, N), bool), np.full((N, N), 0.0)
    if not art:                                                                 # deep shade behind the clock, one calm tone
        on = YY < 26.4 + 1.8 * np.sin(XX * .3 + 1) + 2.2 * (vn(XX, 0 * XX, 2.4, 3) - .5)
        s = np.where(on, np.interp(YY, (0, 27), (.9, 1.5)), 0)
    for i, (cx, cy, rx, ry) in enumerate(ROUND if art else NEAR):
        r = np.hypot((XX + .5 - cx) / rx, (YY + .5 - cy) / ry) + .34 * (vn(XX, YY, 2.6, i) - .5)
        m = r < 1
        v = 3.1 - 2.4 * (YY - cy) / ry - .7 * (XX - cx) / rx - .8 * r ** 2 + 3.0 * (vn(XX, YY, 1.7, LEAVES_AT + i) - .5)
        s = np.where(m, np.maximum(v, 1.4), s)
        on |= m
    s = whole(np.clip(s, .5, 7.4), 1)
    if not art:                                                                 # the light comes in from the rim: the clock's ground stays one even shade
        d = np.clip((np.hypot((XX - 31.5) / 32, np.maximum(YY - 9, 0) / 21) - .76) / .3, 0, 1) + .45 * (vn(XX, YY, 2.4, 44) - .5) * ((XX < 9) | (XX > 55) | (YY > 26))
        s = np.where(d < .12, np.interp(YY, (0, 27), (.9, 1.5)), np.clip(s * np.clip(d, .3, 1), 1.2, 7))
        s = np.where(d < .12, whole(s, 4), whole(s, 1))
    for _ in range(4):                                                          # no five dots of a leaf mass stand as a cross: the middle one takes a corner's tone
        five = np.stack([np.roll(s, d, (0, 1)) for d in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))])
        four = np.stack([np.roll(s, d, (0, 1)) for d in ((1, 1), (1, -1), (-1, 1), (-1, -1))])
        s = np.where((five.min(0) > four.max(0)) | (five.max(0) < four.min(0)), four[0], s)
    T.put(on, LEAF, s)
    dots = on & (_hash(XX, YY, 71) > .975) & (np.roll(on, -2, 0)) & (bool(art) | (YY > 28) | (XX < 7) | (XX > 57)) & (s > 2)
    T.put(dots, 'ks_mulberry', 1.2)


def bough(T, q):
    """The low branch she shakes: from the trunk over her head to a tuft of leaves; its free end moves twice as far as the wood at her hands."""
    d = at_pose(SHAKE, q)
    for x in range(28, 57):
        y = 30 + (max(d, 0) if x > 30 else -1) + (min(d, 0) if x > 45 else 0)
        T.dot(x, y, BARK, 3.4 if x < 44 else 2.6)
        if x < 36:
            T.dot(x, y + 1, BARK, 2.2)
    T.sprite(TUFT[1:], 45, 31 + max(d, 0), LEAVES)                              # these stay a clear row above the grandmother's bun
    T.sprite(TUFT[1:], 54, 34 + d + max(d, 0), LEAVES)


TUFT = ['..gGg..', '.gGLGg.', 'gGbGLg.', '.dgGbG.', '..d.dg.']
LEAVES = {'g': (LEAF, 4), 'G': (LEAF, 5), 'L': (LEAF, 6.6), 'd': (LEAF, 2.4), 'b': ('ks_mulberry', 1.2)}


def grasp(T, k, way, far, s):
    """Five pixels of sleeve out to the elbow and up, the bare forearm a column nearer her head, and a hand two pixels wide on the wood."""
    for i, p in enumerate(way):
        T.dot(*p, *k[('O' if far else 'o') if i < 5 else ('S' if far else 's')])
    T.dot(way[-1][0] - s, way[-1][1], *k['S' if far else 's'])


def tall(T, q):
    """The tall woman under the branch: both hands on it over the edges of her head, elbows out; when she pulls, her knees give and she comes down a row with it."""
    k, d = TALL, max(at_pose(SHAKE, q), 0)
    foot, neck = 47, 36 + d
    for j in range(5 - d):
        for x, t in ((35, 'T'), (37, 't'), (38, 't')):
            T.dot(x, foot - j, *(k['k'] if j == 0 else k[t]))
    T.dot(34, foot, *k['k'])
    if d:                                                                       # the knees go apart
        T.dot(34, foot - 2, *k['T'])
        T.dot(39, foot - 2, *k['t'])
    for j in range(6):
        for x in range(35 - (j == 0), 39 + (j == 0)):
            T.dot(x, neck + 1 + j, *k['O' if x <= 35 else 'o'])
    for x in (36, 37):
        T.dot(x, neck, *k['S'])
    T.sprite(HER, 34, neck - 1, k)
    for s, x, far in ((-1, 34, True), (1, 39, False)):
        way = [(x + s * i, neck - j) for i, j in ((0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (1, 4), (1, 5), (1, 6))]
        grasp(T, k, way, far, s)
    T.sprite(['h.', 'hh', 'hh', 'h.'], 35, neck + 3, k)                         # a thick ponytail falls over one shoulder


WEAVE = {'o': ('ks_straw', 6.0), 'l': ('ks_straw', 5.0), 'd': ('ks_straw', 2.6), 'b': ('ks_mulberry', 1.0), 'B': ('ks_mulberry', 2.4)}


def ground(T, art):
    T.put(YY < 40, 'ks_icemorning', whole(np.interp(YY, (0, 16, 33), (2.3, 3.8, 6.2)), 4))
    T.put(YY >= 34, 'ks_ripewheat', whole(np.interp(YY, (34, 37), (7, 5.4)), 2))
    row = 35 - np.maximum(2.6 * (1 - ((XX - 3) / 8) ** 2), 2.2 * (1 - ((XX - 61) / 7) ** 2))
    T.put((YY >= row) & (YY <= 34), LEAF, 3)
    g = 3.7 + .6 * np.interp(YY, (37, 62), (1, 0)) + 1.0 * (vn(XX, YY * 1.8, 3.2, 12) - .5)
    g = g - 1.6 * (np.hypot((XX - 32) / 34, (YY - 50) / 13) < 1) * (vn(XX, YY * 1.4, 4.4, 17) < .62)
    T.put(YY >= 37, 'ks_shortgrass', whole(g, 1))
    T.put(YY == 37, 'ks_shortgrass', 3.6)


def scene(p, art):
    q = (p + OPEN) % BEATS
    T = Tones()
    ground(T, art)
    trunk(T, art)
    crown(T, art)
    bough(T, q)
    T.sprite(['obBbo', 'lolol', 'dldld', '.ddd.'], BASKET - 2, 48, WEAVE)
    tall(T, q)
    if not 7 <= q <= 8:
        child(T, q, False)
    U, V, under = linen(T, q)
    holders(T, q, False)
    prints(T, q, V, under)
    berries(T, q, V, under)
    child(T, q, not 7 <= q <= 8)
    holders(T, q, True)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'purple feet')


if __name__ == '__main__':
    skies = {'the deep crown': [(y, pk.shade(LEAF, s)) for y, s in ((0, .9), (24, 1.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
