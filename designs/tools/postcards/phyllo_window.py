"""phyllo-window: one of the Greece series, for 8 June 2028. Two bakers in an old workshop in Rethymno pull a sheet of dough thinner and thinner and lift it to the light of the door, and a boy's face shows through it, tongue out. For a 64x64 LED panel.

The picture. A dim vaulted room, one door full of daylight with its two wooden leaves folded back and a pale lane in the sun outside: warm ground, two whitewashed houses, a blue shutter, a clay pot with a green plant and, in the art version, the sky over the roofs; and before it a broad plain table. An old man, bald with white sides, in a white apron over a pale blue shirt stands on the left; a woman of thirty with a black bun, in a white apron over a brick-red shirt, on the right. Between them the dough: a thick matt round at first, then a flat cream sheet with four square corners through which the joints of the table's boards show as straight lines, then a glowing screen before the door, of which only the lower edge still lies on the table. In the art version there are a shelf, a long thin rolling pin on two pegs, a lamp that is off and a sack of flour.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses; `START` turns the loop so that frame 0 shows the sheet held up before the door and nobody behind it yet). They look at the light through it. A boy comes in from the right behind it, head and hands as a warm shade in the dough and his shirt as a grey-green one, turns to them, grins, puts out his tongue and waves. The old man puts out his own, one pixel of it, for a moment. They lower the sheet, and over its edge comes the same boy in full colour, tongue still out. When it lies on the table he is as good as gold, both arms at his sides; then he turns round and walks away along the lane, seen from behind, smaller at every step, soon small enough to be seen down to his shoes, and is gone when the dough is round again. Later, with the small thick round between them, they pull and step away from each other behind the table, he first and she one step later, to its two ends. The table hides their legs until the one step from behind it: one leg straight on the floor, the other foot a column ahead and a row up. They take the far corners and lift, and what goes up leaves the table: its near edge draws back over the boards until a thin strip is left along the far side.

How the loop closes. He lifts his half of the sheet upright and lays it over to the middle, stepping in behind the table; she lays hers over it, and a small square parcel lies there. They press it round until the small thick round lies between them again: the same dough, and the next pull. The boy has walked off down the lane; the next time he comes in from the right, when the sheet hangs before the door.

The face. The light text pair stands on the dark plaster over the door. Everything that moves keeps to row 28 and below. In the art version the scene stands five rows higher and the vault opens above it.

Facts, from pages that were read. The specification of Antep baklava, a protected name in the European Union: the sheets are rolled with wheat starch between them to 1 to 1.5 m by 2 m, and 35 to 40 of them together are 2.5 to 3 cm thick, so one is well under a millimetre. An encyclopedia on filo: a very big table, a long thin rolling pin, stretching to one very large sheet. The same encyclopedia and a cookery page on pulled strudel dough, which is stretched in the same way: a floured cloth on the table, the backs of the hands under the dough, two people on opposite sides who help each other, and it is thin enough when one can read through it. A travel guide to Rethymno: the old town keeps many houses of the Venetian time, with arches.

Not found in a source: that two bakers hold the finished sheet up against the light of a door (here it is how they look whether it is thin enough), and that such a workshop in Rethymno has a vault. The bakers are invented, and so are the room and the lane before its door.

Sizes. 12.9 px to the metre for the grown-ups, 22 rows for 1.70 m. The table is 46 px or 3.6 m long and nine rows or 0.7 m high, the sheet on it at most 32 px or 2.5 m wide, the lifted sheet 37 px or 2.9 m wide. The boy stands on the threshold, 16 rows or 1.24 m from his curls to his soles; above the table one sees his head (seven rows, a grown-up's has eight), his neck and five rows of his shirt, twelve columns wide at the arms. His arms are 3.4 and 3.4 px, those of the bakers 4.6 and 4.6, their legs six rows from the hip to the sole. The wall ends two or three rows above their soles; from there the floor runs to the front and gets lighter.

Where it departs from them. The dough lies on bare floured wood and not on a cloth, so that the boards can be seen through it. Real pulling takes many minutes and is four seconds here. The boy's head is large for his height, so that a face fits on the dough. The bakers stay behind the table and at its ends; they do not come round to the front.

Set here: `dough` (one sheet from the lump to the screen; `lying` gives its outline on the table, which is never a long oval: `EDGE` has its sides, `SHEET` its rows, its corners and how much shows through, `FOLDS` the halves that are folded over, `RISE` its upper edge while it is lifted), `boy` (one drawing of him, used for his shade in the dough and for himself; `BOY` says when he looks where and where his hands are, `AWAY` has him from behind as he leaves, at least six columns from the bakers' faces), `HIM` and `HER` (where both stand, where their hands are and which foot is in the air), `elbow` and `leg`, which stop the build when a hand or a foot is out of reach (from column `BEHIND` on the table hides a leg), and `START`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'phyllo-window'
FRAMES, SPEED = 48, 200
META = {"title": "As Thin as Paper", "category": "creative",
        "description": "An old workshop in Rethymno, one door full of daylight. Two bakers walk round the table and pull one lump of dough wider and thinner, until the wood shows through. Then they lift it to the light to see if it is thin enough. It is: somebody with curly hair is looking back at them, tongue out. The old baker gives the only sensible answer. "
                       "#greece #crete #rethymno #phyllo #baking #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'gr_doorlight': pk.make_ramp(['#1A1820', '#38302E', '#6C5C4C', '#AE9A7C', '#ECDCB4', '#FFFCEA']),
    'gr_doughlight': pk.make_ramp(['#6A4022', '#B07838', '#E4AE5E', '#F8D690', '#FEEEC6', '#FFFDF0']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'gr_peony': pk.make_ramp(['#5A1E48', '#A43C70', '#E0709C', '#F6A8C0', '#FCD8DE', '#FFFAF6']),
    'gr_rowbrick': pk.make_ramp(['#44201E', '#7C3A2C', '#B05C40', '#D4865E', '#EEB690', '#FFE8D0']),
    'gr_jutesack': pk.make_ramp(['#3E2C3A', '#745648', '#B08E68', '#DABE90', '#F4E2BC', '#FFF8E2']),
    'gr_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'gr_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'gr_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'gr_potatodough': pk.make_ramp(['#8A6448', '#BC9262', '#E4C28C', '#F6DEB2', '#FEF2D8', '#FFFEF8']),
    'gr_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'gr_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'gr_clay': pk.make_ramp(['#34182A', '#6E3630', '#A86040', '#CE9062', '#ECC496', '#FFF0D2']),
    'gr_leaf': pk.make_ramp(['#1E3A2C', '#3A6A40', '#6A9A54', '#9CC07C', '#CCE0AC', '#F2F8DC']),
    'gr_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'gr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'gr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'gr_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'gr_plank': pk.make_ramp(['#24182A', '#4C3030', '#7E5238', '#B07E4E', '#DCB07C', '#F8E2B8']),
    'gr_flour': pk.make_ramp(['#6A6284', '#A296A8', '#D2C4BE', '#ECE2D0', '#FAF4E4', '#FFFEF8']),
})
# drawn in quarter steps
FINE = ('gr_doorlight',)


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


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def seg(a, b, r):
    """The pixels within r of the line from a to b (points in columns and rows, a pixel's middle at .5)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX + .5 - a[0]) * dx + (YY + .5 - a[1]) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - a[0] - t * dx, YY + .5 - a[1] - t * dy) <= r


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan, in the rows of the face; the art version stands UP rows higher and shows more wall above and more floor below
UP = {True: 5, False: 0}
FAR, NEAR = 44, 53                                                            # first and last row of the table's top
DOOR = (23, 40)


# ---- the story: pose: (middle column of his body, row of his soles, lean of the trunk, his far hand, his near hand, head, his rear foot, his front foot)
#      a foot is (its first column, rows it is off the ground); the shoulders stay at one height, so he stoops a little where he stands a row further back
SHOULDER = 39


def along(e, row):
    """The column at `row` of a line on the table that runs from back to front and crosses its middle row at column e; all of them meet far behind the door."""
    return 32 + (e - 32) * (1 + .019 * (row - 49))


#      the left edge of the dough at each pose while it lies on the table; the right edge follows as in a mirror, one pose later
EDGE = {0: 26, 1: 25.4, 2: 24, 3: 22.4, 4: 20.6, 5: 18.8, 6: 18, 7: 17.6, 8: 17.35, 9: 17.35}


def pull(x, foot, e, lean=.5, rear=(12, 0), front=(12, 0)):
    """Both hands beside the edge e of the dough, at its back corner; they leave the corner itself in sight."""
    return (x, foot, lean, (along(e, 45.5) - 1.3, SHOULDER + 6.8), (along(e, 46.5) - 2.9, SHOULDER + 7.4), 'low', rear, front)


def hold(y, head, x=14.0, body=6, lean=0):
    """A corner of the sheet in both hands, y the row of the upper one; he stands still at the end of the table."""
    return (body, 50, lean, (x, y), (x - 1, y + 2.2), head, (4, 0), (8, 0))


#      behind the table one sees no legs; then one step, one leg on the ground and the other foot a column ahead and a row up; then he stands on both at the end of the table
STEP = dict(foot=49, lean=1.3, rear=(8, 0), front=(9, 1))
OUT = {0: pull(16.4, 49, 26, .6), 1: pull(16.2, 49, EDGE[1], .4), 2: pull(16, 49, EDGE[2], .2), 3: pull(16, 49, EDGE[3], -.2), 4: pull(15, 49, EDGE[4], .5), 5: pull(10.3, e=EDGE[5], **STEP),
       6: pull(8.1, 50, EDGE[6], 1.9, (4, 0), (8, 0)), 7: pull(7.5, 50, EDGE[7], 1.5, (4, 0), (8, 0)), 8: pull(7.1, 50, EDGE[8], 1.6, (4, 0), (8, 0))}
#      folding: he lifts his half in one step and lays it down from behind the table, two poses later she does the same
LIFT = (10.6, 49, 1.9, (19.2, 43.2), (17.8, 44.5), 'low', (8, 0), (9, 1))
IN = {25: (7.1, 50, 1.6) + OUT[8][3:5] + ('level', (4, 0), (8, 0)), 26: LIFT, 27: pull(15.8, 49, 24, 0), 28: pull(15.8, 49, 24, 0)}
UPWARD = {10: hold(43, 'low', 15.6, 6.8, 1.1), 11: hold(41.4, 'level', 14.8, 6.4, .5), 12: hold(38, 'level'), 13: hold(34.6, 'level'),
          14: hold(31.4, 'up', 13.4), 20: hold(31.4, 'tongue', 13.4), 22: hold(34, 'up'), 23: hold(38.4, 'level'), 24: hold(40.6, 'level', 17, 6.4, .8)}
HIM = {**OUT, 9: OUT[8], **UPWARD, **IN, 29: IN[28], 30: pull(16.2, 49, 25, .2), 31: OUT[0]}
#      she does what he does, as in a mirror, one pose later while they walk outwards
HER = {0: OUT[0], **{q + 1: v for q, v in OUT.items()}, **{q: v for q, v in UPWARD.items() if q != 20}, 25: IN[25], 28: LIFT, 29: IN[27], 30: pull(16.2, 49, 25, .2), 31: OUT[0]}
START = 14                                                                    # the pose of the story that frame 0 shows: the sheet is up, and nobody is behind it yet


def scene(p, art):
    p = (p + START) % BEATS
    u = UP[art]
    R = Tones()
    room(R, art, u)
    him, her = at_pose(HIM, p), at_pose(HER, p)
    for who, s in ((HE, him), (SHE, her)):
        feet = [c for c, _ in s[6:] if c < BEHIND]
        if feet:                                                              # the shadow both feet stand on
            put(R, who, box(min(feet) - 1, s[1] + 1 - u, max(feet) + 3, s[1] + 1 - u), (WALL, 2.0))
    im = np.zeros((N, N, 3))
    R.lay(im)
    B = Tones()
    if p >= 22:
        for c, on in boy(p):
            B.put(on, KID[c][0], KID[c][1] + (AWAY[p][1] if p in AWAY else 0))
    drop(im, B, u)
    B = Tones()
    for who, s in ((HE, him), (SHE, her)):
        body(B, who, s)
    drop(im, B, u)
    A = Tones()
    table(A)
    drop(im, A, u)
    dough(im, p, u, him, her)
    A = Tones()
    for who, s in ((HE, him), (SHE, her)):
        arms(A, who, s)
    drop(im, A, u)
    return im


def drop(im, T, u):
    """Lay a sheet painted in the rows of the face over the picture, u rows higher."""
    if u:
        T.step, T.name = np.vstack([T.step[u:], np.full((u, N), -1.0)]), np.vstack([T.name[u:], np.full((u, N), -1)])
    T.lay(im)


WALL = 'gr_doorlight'


def room(T, art, u):
    foot = 47 - u
    a, b = DOOR
    top = 12 if art else 28
    T.put(YY >= 0, WALL, whole(np.interp(YY + u, (0, 12, 25, 28, 44), (1.2, 1.6, 2.2, 2.5, 2.7)), 4))
    T.put(YY == foot, WALL, 1.4)                                              # where the wall ends and the floor begins
    T.put(YY > foot, WALL, whole(np.interp(YY - foot, (0, 16), (3.4, 4.2)), 4))
    if art:                                                                   # the round vault of the old room
        r = np.hypot((XX - 31.5) / 34, (YY - 18) / 19)
        T.lift((r > 1) & (YY < 18), -.9)
        T.lift((r > .955) & (r <= 1) & (YY < 18), .9)
        T.sprite(['..www...', '.wwwwww.', 'rrrrrrrr', 'dJjjjjjd', 'jJjjjdjd', 'jjjjjjjd', 'JjjdjjjD', 'jjjjjjdD'], 55, 62, dict(w=('gr_flour', 7.0), r=('gr_jutesack', 5.4), j=('gr_jutesack', 3.6), J=('gr_jutesack', 4.2), d=('gr_jutesack', 3.0), D=('gr_jutesack', 2.0)))
        T.put(box(31, 0, 31, 2), WALL, .6)                                    # a lamp that is off
        T.sprite(['..tt..', '.tttt.', 'tttttt', '..vv..'], 29, 6, dict(t=('gr_steel', 3.4), v=('gr_steel', 6.0)))
        T.put(box(1, 20, 10, 20), 'gr_plank', 4.4)                            # a shelf with a bowl and a jar
        T.put(box(1, 21, 10, 21), WALL, 1.0)
        T.sprite(['......jj.', 'ccccc.jjj', 'cdddd.jjj', '.ddd..jjj'], 1, 19, dict(c=('gr_clay', 6.0), d=('gr_clay', 4.4), j=('gr_steel', 4.6)))
        T.put(box(54, 19, 62, 19), 'gr_plank', 6.4)                           # the long thin rolling pin on two pegs
        T.put(box(56, 20, 56, 20) | box(60, 20, 60, 20), 'gr_plank', 2.0)
    # the wooden frame, and the lane outside in the sun, all of it pale: nothing in the room is as bright
    T.put(box(a - 2, top - 1, b + 2, foot), 'gr_plank', 3.4)
    row, opening = YY + u, box(a, top, b, foot)
    near = XX > b - 6                                                         # the house on the right stands a little nearer and in thin shade
    T.put(opening, WALL, np.where(near, 8.5, 9.0))                            # two whitewashed houses
    T.put(opening & (row < np.where(near, 20, 22)), 'gr_shirtblue', 7.8)      # the sky over their roofs, seen in the art version only
    T.put(opening & (row >= 40), WALL, 8.0)                                   # the ground, warm pale stone
    T.put(opening & (row == 40), WALL, 7.7)
    T.put(opening & box(37, 24 - u, 39, 31 - u), 'gr_shirtblue', 6.4)         # one shutter
    T.put(box(24, 40 - u, 25, 41 - u), 'gr_clay', 6.2)                        # a clay pot, and the green plant in it
    T.put(box(24, 37 - u, 25, 39 - u) & ~box(24, 37 - u, 24, 37 - u), 'gr_leaf', 5.6)
    T.put(box(a, top, b, top), WALL, 7.2)
    # the two leaves folded back against the wall, upright boards
    for x0, x1, d in ((a - 9, a - 3, 1), (b + 3, b + 9, -1)):
        out = (a - 3 - XX) if d > 0 else (XX - b - 3)
        leaf = (XX >= x0) & (XX <= x1) & (YY >= top - 1 + out * .34) & (YY <= foot)
        T.put(leaf, 'gr_plank', np.where(out == 4, 2.0, 2.8))
        T.put(leaf & ((out == 6) | (YY < top + out * .34)), 'gr_plank', 3.6)
        T.put(leaf & (out == 0), 'gr_plank', 1.6)
    # day on the floor and on the wall near the opening
    T.lift((YY > foot) & (abs(XX - 31.5) < 9 + (YY - foot) * .7), .6)


def table(T):
    T.put(box(12, NEAR + 3, 51, NEAR + 6), WALL, 1.4)
    top = poly([(13, FAR), (51, FAR), (55, NEAR + 1), (9, NEAR + 1)])
    T.put(top, 'gr_plank', 4.4)
    for r, x0, x1 in ((46, 12, 40), (49, 24, 53), (51, 10, 34)):
        T.put(top & box(x0, r, x1, r), 'gr_plank', 3.4)
    T.lift(top & (abs(XX - 31.5) < 8 + (YY - FAR) * .5), .6)
    T.put(box(9, NEAR + 1, 54, NEAR + 1), 'gr_plank', 6.0)
    T.put(box(9, NEAR + 2, 54, NEAR + 2), 'gr_plank', 2.8)
    for x0, r, x1 in ((24, 47, 28), (36, 48, 41), (29, 50, 31), (43, 46, 45), (18, 50, 21), (39, 52, 41)):       # a little flour in the grain
        T.lift(top & box(x0, r, x1, r), .8)
    for x in (13, 48):
        T.put(box(x, NEAR + 3, x + 2, 63), 'gr_plank', 3.0)
        T.put(box(x, NEAR + 3, x, 63), 'gr_plank', 3.8)


# ---- the dough, one piece. pose: (first and last row it covers on the table, how round its corners are in rows, how much of it is dough and how much the boards under it)
SHEET = {0: (45, 52, 3.4, 1.0), 1: (45, 52, 2.6, 1.0), 2: (45, 52, 1.7, .97), 3: (45, 53, 0, .93), 4: (45, 53, 0, .88), 5: (45, 53, 0, .84), 6: (45, 53, 0, .8), 7: (45, 53, 0, .76), 8: (45, 53, 0, .72),
         10: (44, 52, 0, .72), 11: (44, 50, 0, .72), 12: (44, 48, 0, .72), 13: (44, 45, 0, .72), 14: (44, 45, 0, .72), 22: (44, 47, 0, .72), 23: (44, 48, 0, .72), 24: (44, 53, 0, .72),
         25: (45, 53, 0, .72), 29: (45, 53, 0, .76), 30: (45, 53, 1.7, 1.0), 31: (45, 52, 2.6, 1.0)}
#      folding: (left edge, right edge, first and last column of the layer that lies on top, 1 where his half stands up, 1 where hers does)
FOLDS = {26: (24, 47, None, 1, 0), 27: (24, 47, (24, 36), 0, 0), 28: (24, 40, (24, 36), 0, 1), 29: (24, 40, (24, 40), 0, 0), 30: (25, 39, None, 0, 0), 31: (26, 38, None, 0, 0)}
#      the row of its upper edge at the corners while it is held up; what goes up is no longer on the table
RISE = {0: None, 10: 43, 11: 40, 12: 36.5, 13: 33, 14: 29, 22: 32.5, 23: 36.5, 24: 39.2, 25: None}


def field(e0, e1, r0, r1, corner=0):
    """A square-cornered piece on the table from edge e0 to edge e1 and from row r0 to r1; corner: how many rows of its corners are rounded off."""
    x, y = XX + .5, YY + .5
    a, b = along(e0, YY), along(e1, YY)
    on = (x > a) & (x < b) & (YY >= r0) & (YY <= r1)
    if corner:
        dx, dy = np.maximum(0, corner * 1.3 - np.minimum(x - a, b - x)) / 1.3, np.maximum(0, corner - np.minimum(y - r0, r1 + 1 - y))
        on &= np.hypot(dx, dy) < corner
    return on


def lying(p):
    """The dough on the table at pose p: (all of it, the layer folded over on top, the halves that stand up)."""
    r0, r1, corner, _ = at_pose(SHEET, p)
    none = np.zeros((N, N), bool)
    if p in FOLDS:
        e0, e1, layer, his, hers = FOLDS[p]
        up = (XX > 18) & (XX < 25) & (np.abs(YY - 47 - (XX - 19) // 2) < 5) if his or hers else none
        up = up[:, ::-1] if hers else up
        return field(e0, e1, r0, r1, corner), field(*layer, r0, r1) if layer else none, up
    if at_pose(RISE, p) is not None:
        e = at_pose(HIM, p)[4][0] + .3
        on = field(e + 1.2, 62.8 - e, r0, r1)
        if r1 == 45:                                                          # only its lower edge: a thin uneven strip
            t = np.abs(XX - 31.5) / (31.7 - e)
            on = (YY == 44) & (t < 1) | (YY == 45) & (vn(XX, 0, 3.0, 5) > .42) & (t < .9)
        return on, none, none
    return field(at_pose(EDGE, p), 64 - at_pose(EDGE, max(p - 1, 0)), r0, r1, corner), none, none


def dough(im, p, u, him, her):
    on, layer, stands = lying(p)
    r0, r1, corner, a = at_pose(SHEET, p)
    x = XX + .5
    s = np.where(layer, 8.0, 7.5)
    ridge = on & ~layer & (np.roll(layer, 1, 1) | np.roll(layer, -1, 1))      # the straight edge of the upper layer
    s = np.where(ridge, 5.0, s)
    if corner:                                                                # the thick round and the rounded square it grows from: a lit top and a soft side
        under = on & ~np.vstack([on[1:], np.zeros((1, N), bool)])
        s = np.where(under, 6.0, np.where(YY > r1 - 2, 6.8, np.where(np.abs(x - 31) < 4, 8.5, 7.8)))
    joint = np.isin(YY, (46, 49, 51))                                         # under it the boards, their joints seen as straight brown lines
    board = np.where(joint[..., None], colours('gr_doughlight', YY * 0 + 1.0), colours('gr_plank', YY * 0 + 4.6))
    thin = (at_pose(RISE, p) is not None) & (YY > r1 - (5 if p == 24 else 2)) & (YY > FAR + 1)
    a = np.where(layer, 1, np.where(thin, a * np.where((p == 24) & ~joint, .56, .62), a))  # going up or coming down, it is thinnest at its near edge
    a = np.where(joint, 1 - (1 - a) * 1.35, a)[..., None]
    blend(im, on, u, colours('gr_doughlight', s) * a + board * (1 - a), 1)
    if stands.any():
        rim = stands & ~np.roll(stands, 1, 0)
        blend(im, stands, u, colours('gr_doughlight', np.where(rim, 8.5, 7.0)), .92)
    top = at_pose(RISE, p)
    if top is None:
        return
    xl, xr = him[3][0] + .4, 63.6 - her[3][0]
    t = (x - (xl + xr) / 2) / ((xr - xl) / 2)
    sag = 2.6 if p < BOY_IN else np.interp(top, (29, 40), (1, 2.2))         # it hangs through at first and is pulled tight after a moment
    edge = np.round(top + sag * np.sqrt(np.clip(1 - t ** 2, 0, 1)))
    up = (np.abs(t) < 1 - .015 * np.sin(YY * .5)) & (YY >= edge) & (YY < FAR)
    lum = im @ [.299, .587, .114]
    back = np.vstack([np.zeros((u, N)), lum[:N - u]]) if u else lum
    lit = back > 170
    s = np.where(lit, 7.6, np.interp(back, (60, 130), (4.0, 4.8)))
    fold = np.sin(np.arctan2(YY - top, np.minimum(x - xl, xr - x) + 2) * 9) > .75
    s = s - np.where(fold & ~lit, .5, 0)
    s = np.where(YY == edge, s + .8, s)
    col = np.where(lit[..., None], colours('gr_doughlight', whole(s, 2)), colours('gr_potatodough', whole(s, 2)))
    if BOY_IN <= p < 25:
        for c, on in boy(p):
            s[on] = {'t': 40, 's': 60, 'S': 60}.get(c, 20) + SHADE[c]
    for base, ramp in ((20, 'gr_doughlight'), (40, 'gr_coral'), (60, 'gr_cloth_teal')):
        m = (s >= base) & (s < base + 11)
        col[m] = colours(ramp, whole(s - base, 2))[m]
        if base == 60:
            col[m] = .5 * col[m] + .5 * colours('gr_doughlight', s * 0 + 7.0)[m]       # his shirt keeps half of its own colour
        if base == 40:
            col[m] = .55 * col[m] + .45 * colours('gr_skinlight', s * 0 + 4.0)[m]      # his tongue has lost most of its colour
    blend(im, up, u, col, .92)


def blend(im, on, u, col, a):
    """Dough over what is there: a is how much of it is dough and how much what lies behind."""
    if u:
        on, col = np.vstack([on[u:], np.zeros((u, N), bool)]), np.concatenate([col[u:], np.zeros((u, N, 3))])
    a = np.broadcast_to(a, (N, N))
    if u:
        a = np.vstack([a[u:], np.zeros((u, N))])
    im[on] = (col * a[..., None] + im * (1 - a[..., None]))[on]


# ---- the boy, who stands on the doorstep behind the table: h hair, H lit curl, f face, e eye, m mouth, t tongue, k hand and neck, s shirt, S shirt in shade, p P trousers, o shoes
HEADTOP, MIDDLE = 31, 31                                                      # the row of his topmost curl, the column just right of his middle
GRIN = ['..hhh.hh..', '.hhHhhhhh.', 'hhffhhffhh', 'hffeffeffh', '.fmffffmf.', '.ffmttmff.', '..ffttff..', '...ffff...']
GOOD = ['..hhh.hh..', '.hhHhhhhh.', 'hhffhhffhh', 'hffeffeffh', '.ffffffff.', '.fffmmfff.', '..ffffff..', '...ffff...']
SIDE = ['..hhh.hh..', '.hhHhhhhh.', 'hhhhhhfff.', 'hhhhfffef.', '.hhkffffff', '..hffffmf.', '...fffff..', '...ffff...']
SMALL = 3.4                                                                   # the length of his upper arm and of his forearm
#      pose: (head, columns to the right, his left hand and his right hand from his middle and his shoulders' row, 1 when he looks to the left)
DOWN = (6.8, 6.8)
BOY_IN = 16
BOY = {0: None, 16: (SIDE, 8, None, None, 1), 17: (SIDE, 3, None, None, 1), 18: (GOOD, 0, DOWN, DOWN, 0), 19: (GRIN, 0, DOWN, (8.0, -3.0), 0), 21: (GRIN, 0, DOWN, (7.0, -3.0), 0), 22: (GRIN, 0, DOWN, (8.0, -3.0), 0),
       25: (GRIN, 0, DOWN, (7.0, -3.0), 0), 26: (GOOD, 0, DOWN, DOWN, 0), 27: (GOOD, 2, DOWN, DOWN, 0)}
#      walking away along the lane, seen from behind, at first with the table before his legs. pose: (his first column, how many tones paler, his rows down to the table)
AWAY = {28: (27, 0, ['...hhh.hh...', '..hhHhhhhh..', '.hhhhhhhHhh.', '.hhhhhhhhhh.', '..hhhHhhhh..', '..hhhhhhhh..', '...hhhhhh...', '....kkkk....', '..ssssssss..', 'ssssssssssss', 'ssSssssssSss', 'ssSssssssSss', 'ssSssssssSss']),
        29: (27, .5, ['...hhhhh..', '.hhHhhhhh.', '.hhhhhhHh.', '.hhhhhhhh.', '..hHhhhh..', '..hhhhhh..', '...kkkk...', '..ssssss..', 'ssssssssss', 'sSssssssSs', 'sSssssssSs', 'sSssssssSs']),
        30: (29, 1.1, ['.hhhh.', 'hhHhhh', 'hhhhhh', '.hhhh.', '..kk..', 'ssssss', 'sSssSs', '.pppp.', '.ppPP.', '.ppoo.', '.oo...', '......']),
        31: (30, 1.9, ['.hh.', 'hhHh', 'hhhh', '.kk.', 'ssss', 'ssss', 'ppPP', 'ooPP', '..oo', '....', '....'])}
SHADE = dict(h=4.0, H=4.6, f=5.6, e=2.6, m=2.8, t=6.7, k=5.2, s=4.6, S=3.6)
KID = dict(h=('gr_hair', 3.4), H=('gr_hair', 4.6), f=('gr_skinlight', 5.4), e=('gr_hair', .4), m=('gr_skinlight', 3.8), t=('gr_peony', 4.4), k=('gr_skinlight', 4.8), s=('gr_cloth_teal', 4.6), S=('gr_cloth_teal', 3.4), p=('gr_denim', 2.4), P=('gr_denim', 1.6), o=('gr_hair', 1.4))


def boy(p):
    """The boy at pose p, as far as the door shows him, from the back to the front: (letter, pixels)."""
    if p in AWAY:
        x, _, rows = AWAY[p]
        return [(c, box(x + i, FAR - len(rows) + j, x + i, FAR - len(rows) + j)) for j, row in enumerate(rows) for i, c in enumerate(row) if c != '.']
    at = at_pose(BOY, p)
    if not at:
        return []
    head, dx, right, left, turned = at
    m, y = MIDDLE, HEADTOP + 8                                                # his middle and the row of his shoulders
    parts = []

    def arm(hand, side):
        a, c = (m + side * 5.4, y + 1.9), (m + side * hand[0], y + 1 + hand[1])
        e = elbow(a, c, side, SMALL)
        hx, hy = np.floor(c[0]), np.floor(c[1])
        if hand[1] < 0:                                                       # an open palm beside his ear: four fingers in one block, the thumb towards his head
            parts.append(('k', box(hx - 1, hy - 2, hx + 1, hy - 1) | box(hx - 2, hy - 1, hx - 2, hy - 1) | box(hx - 1, hy, hx, hy)))
            parts.append(('s', seg(e, (hx, hy + 1.6), .8)))
        else:
            parts.append(('k', box(hx - 1, hy - 1, hx, hy)))
            parts.append(('s', seg(e, c, .9)))
        parts.append(('s', seg(a, e, 1.15)))
    if left:                                                                  # from the front
        parts.append(('s', box(m - 4, y, m + 3, y) | box(m - 6, y + 1, m + 5, y + 1) | box(m - 4, y + 2, m + 3, y + 5)))
        arm(right, -1)
        arm(left, 1)
        parts += [('S', box(x, y + 2, x, y + 5)) for x in (m - 4, m + 3)]         # the sides of his shirt, inside his arms
    else:                                                                     # from the side: a straight body, the arm straight down over it
        parts.append(('s', box(m - 2, y, m + 1, y) | box(m - 3, y + 1, m + 2, y + 5)))
        parts.append(('S', box(m - 1, y + 1, m, y + 5)))
    for j, row in enumerate(head):
        for i, c in enumerate(row):
            if c != '.':
                parts.append((c, box(m - 5 + i, HEADTOP + j, m - 5 + i, HEADTOP + j)))
    out = []
    for c, on in parts:
        if turned:
            on = np.roll(on[:, ::-1], 2 * m - N, 1)
        on = np.roll(on, dx, 1)
        out.append((c, on & box(DOOR[0], 0, DOOR[1], FAR - 1)))
    return out


# ---- the bakers: s skin, S shaded skin, w hair, W hair in shade, b brow, e eye, m mouth
HE = dict(flip=0, n=('gr_skinolive', 5.0), s=('gr_skinolive', 5.0), S=('gr_skinolive', 4.0), w=('gr_hair', 9.0), W=('gr_hair', 8.0), b=('gr_hair', 9.6), e=('gr_hair', .4), m=('gr_skinolive', 3.9), c=('gr_shirtblue', 5.4), C=('gr_shirtblue', 4.0), a=('gr_shirtblue', 6.4),
          head=['..ssss..', '.ssssss.', '.ssssbbs', 'wwssSses', 'wwsSSsssn', '.wwsssss', '..sssmms', '..sssss.'])
SHE = dict(flip=1, n=('gr_skinwheat', 5.6), s=('gr_skinwheat', 5.6), S=('gr_skinwheat', 4.4), w=('gr_hair', .8), W=('gr_hair', 1.8), b=('gr_hair', 1.8), e=('gr_hair', .2), m=('gr_skinwheat', 4.4), c=('gr_rowbrick', 3.4), C=('gr_rowbrick', 2.2), a=('gr_rowbrick', 4.4),
           head=['..wwww..', '.wwwwww.', '.wwwwsss', '.wwwSses', '.wwsSsssn', '..wsssss', '..sssmms', '..sssss.'], r=('gr_rowbrick', 3.0), bun=['.ww.', 'wwwr', 'wWwr', '.ww.'])
APRON, FOLD = ('gr_flour', 6.0), ('gr_flour', 4.6)
BONE = 4.6                                                                    # upper arm, forearm
LEG = 6
BEHIND = 10                                                                   # a leg from this column on stands behind the table


def put(T, who, on, tone):
    T.put(on[:, ::-1] if who['flip'] else on, *tone)


def leg(T, who, hip, sole, tone):
    """One straight leg, three columns wide, down from the row of the hip; sole: (first column, its row on the ground, rows it is off the ground)."""
    x, row, up = sole
    if row - hip != LEG or up > 1:
        raise ValueError(f'foot {sole} does not fit a leg of {LEG} from row {hip}')
    if x < BEHIND:                                                            # the apron hangs over its first two rows
        put(T, who, box(x, hip + 2, x + 2, row - up), tone)
        put(T, who, box(x, row - up, x + 2 + (tone[1] > 2), row - up), ('gr_hair', 1.0))


def body(T, who, s):
    x, foot, lean, _, _, head, rear, front = s
    t, h = SHOULDER - 10, foot - 21                                           # the row of his crown, and that row for his hips and apron
    leg(T, who, h + 15, (rear[0], foot, rear[1]), ('gr_denim', 1.6))
    leg(T, who, h + 15, (front[0], foot, front[1]), ('gr_denim', 2.4))
    trunk = poly([(x - 3 + lean, t + 9), (x - 2 + lean, t + 8), (x + 2.5 + lean, t + 8), (x + 3.6 + lean, t + 9.5), (x + 3.4, h + 15), (x - 3.4, h + 15)])
    put(T, who, trunk, who['c'])
    apron(T, who, x, t, h, lean)
    put(T, who, poly([(x - 3.4, h + 14), (x - 1.4, h + 14), (x - 1.6, h + 17), (x - 3.4, h + 17)]), FOLD)
    if rear[0] >= BEHIND:                                                     # behind the table he ends along its far side
        side = slice(32, N) if who['flip'] else slice(0, 32)
        T.step[FAR:, side], T.name[FAR:, side] = -1, -1
        corner = slice(51, N) if who['flip'] else slice(0, 13)                # nothing of him stands out beside its far corner
        T.step[SHOULDER - 2:, corner], T.name[SHOULDER - 2:, corner] = -1, -1
    hx = np.floor(x - 4 + lean + {'low': 1, 'up': -1, 'tongue': -1}.get(head, 0) + 1e-6)
    hy = t + (1 if head == 'low' else 0)
    for j, row in enumerate(who['head']):
        for i, c in enumerate(row):
            if c != '.':
                X = int(hx + i)
                T.dot(63 - X if who['flip'] else X, hy + j, *who[c])
    if head == 'tongue':
        T.dot(int(hx + 8), hy + 6, 'gr_peony', 5.4)
    for i in range(0, 4):
        X = int(hx + 2 + i)
        T.dot(63 - X if who['flip'] else X, hy + 8, *who['S'])
    for j, row in enumerate(who.get('bun', ())):
        for i, c in enumerate(row):
            if c != '.':
                X = max(0, int(hx)) - (hx > 1) + i                                # one column of wall stays free beside it
                T.dot(63 - X, hy + 1 + j, *who[c])


def apron(T, who, x, t, h, lean):
    """The apron's front from the strap at the neck to the knees; it lies over the root of the far arm."""
    put(T, who, poly([(x + .4 + lean, t + 8), (x + 1.8 + lean, t + 8), (x + 2.2 + lean, t + 9.6), (x + 3.8 + lean, t + 9.6), (x + 4.2, h + 14), (x + 4.2, h + 17), (x - 3.4, h + 17), (x - 3.4, h + 14), (x + .4, h + 14)]), APRON)


def elbow(a, c, below=1, bone=BONE):
    """The elbow between shoulder a and hand c, two bones of one length; stops the build when the hand is out of reach."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = np.hypot(dx, dy)
    if d > 2 * bone + .01:
        raise ValueError(f'hand {c} is {d:.1f} from shoulder {a}, the arm is {2 * bone}')
    h = np.sqrt(max(0, bone * bone - d * d / 4))
    return (a[0] + dx / 2 - below * dy / d * h, a[1] + dy / 2 + below * dx / d * h)


def arms(T, who, s):
    x, foot, lean, far, near = s[:5]
    t = SHOULDER - 10
    for a, c, up, skin in (((x + 2.6 + lean, t + 10.0), far, who['C'], who['S']), ((x + .6 + lean, t + 10.4), near, who['a'], who['s'])):
        e = elbow(a, c)
        put(T, who, seg(e, c, .95), skin)
        if skin is who['S']:                                                  # the far sleeve is rolled above the elbow
            put(T, who, seg(a, e, .95), skin)
            put(T, who, seg(a, (e[0] * .55 + a[0] * .45, e[1] * .55 + a[1] * .45), 1.05), up)
        else:
            put(T, who, seg(a, e, 1.25), up)
            put(T, who, seg((e[0] * .8 + a[0] * .2, e[1] * .8 + a[1] * .2), e, .8), (up[0], up[1] + .8))
        hx, hy = np.floor(c[0] - .5), np.floor(c[1] - .5)
        put(T, who, box(hx, hy, hx + 1, hy + 1) | box(hx + 2, hy, hx + 2, hy), skin)         # the thumb lies on the dough
        if skin is who['S']:
            apron(T, who, x, t, foot - 21, lean)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'as thin as paper')


if __name__ == '__main__':
    skies = {'the wall': [(y, pk.shade('gr_doorlight', s)) for y, s in ((0, 1.2), (25, 2.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
