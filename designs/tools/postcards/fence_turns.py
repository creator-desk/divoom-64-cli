"""fence-turns: Everybody Wants a Turn. A long board fence on a hill in Hannibal, Missouri, a queue of children of today who all want to paint it, and the one whose fence it was, in the shade with an apple; held for 22 April 2029, on a 64x64 LED panel.

The picture. A sunny afternoon in April. A fence of upright boards goes down the hill to the right, each board a little lower than the one before: white at the left, raw wood at the right. A tall boy in teal with a yellow bag paints the upper part of the boards, a fair girl in plum the lower part. Behind them the smallest boy, in green, cannot stand still, and a girl in pink reaches out for a turn. At the left, under a tree, a dark-brown girl with short plaits, an orange shirt and jeans sits in the shade and eats an apple. Beyond the fence stand brick houses with slate roofs, then a strip of the wide river and the wooded slope on its far side.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She eats her apple bite by bite while the others paint. When it is gone she gets up, and the boy lets her have the brush: she does one strip of a board with so much joy that she jumps for the top of it. At once he wants it back. He takes an apple out of his bag, it goes from his hand to hers, she has put the brush in the pail and he takes it from there. She sits down in the shade again. Every apple buys the next turn.

How the loop closes. In one loop the paint moves on by one board, four pixels, and in the same time the view moves four pixels along the fence, one at a time. Each time the four at the fence take a small step along it, feet apart and then together, so the line moves on and the view goes with them; it happens while the apple is eaten, given and looked at. All boards are alike, so the last frame leads into the first; the apple is whole again because it is a new one. The tree, the pail and the houses keep their places in the view.

The face. The light text pair stands on the wooded slope in shade; the picture keeps its full size below row 28. The art version stands eight rows higher and opens the top: the crown of the tree, the sunlit top of the slope, sky, and in front the kerb and the street.

Facts, each from a page that was read. National Register of Historic Places, the nomination of the Hannibal business district: the town is set in a bowl of hills, the river is its eastern edge, and the streets that run west from it climb. National Park Service, on limewash: it was used on wooden buildings and fences too, it is brushed on in thin layers with a brush larger than a common paint brush, and the edge is kept wet. Purdue Extension: bare wood out of doors weathers to light grey, and a brush works finish into rough wood best. Missouri Department of Conservation: the last two weeks of April are the best of the spring for its trees in bloom.

Sizes, at about 12.5 px to the metre. The fence is 15 px, 1.2 m. The children are 17, 16, 15, 15 and 16 px, 1.36 to 1.2 m. The brush is 2 px wide, 16 cm, a wide one for walls.

Where it departs from them. A board is 4 px, 32 cm, about twice a common one, so that a gap can be seen. The apple is 3 px, about three times too large, and the pail 5 px, 40 cm. Limewash looks thin while it is wet and turns white as it dries; here the boards are white at once. No page read says how far the leaves are out by then; the trees are drawn in young leaf, without blossom. The hill street is not one street of the town but the way such a street lies.

New here: `fence` with `white`, a fence painted strip by strip up to where the brush has been; `Child`, a small figure on its own sheet with two bones of one length in each arm.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fence-turns'
FRAMES, SPEED = 48, 200
META = {"title": "Everybody Wants a Turn", "category": "creative",
        "description": "A sunny April afternoon on a hill street in Hannibal, Missouri. A long board fence is turning white, and painting it looks like such fun that a line has formed. One friend pays for each go with an apple. The girl who started it all sits in the shade of a tree and eats them, and when an apple is gone she gets up and shows once more how much fun it is. "
                       "#missouri #hannibal #fence #apple #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mo_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'mo_hollowshade': pk.make_ramp(['#08242C', '#123C40', '#2A5C50', '#5A8A60', '#A6BE78', '#F0F2B8']),
    'mo_fountainnoon': pk.make_ramp(['#0A3C94', '#1A5EC0', '#4488DC', '#88B8EE', '#CCE2F8', '#FAFEFF']),
    'mo_slickrock': pk.make_ramp(['#142C44', '#305878', '#5C86A4', '#92B2C4', '#CADCDC', '#FAFAEE']),
    'mo_chairred': pk.make_ramp(['#3C0E14', '#84200E', '#C23C1C', '#EA6A3C', '#FCA67C', '#FFEAD2']),
    'mo_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    # ---- carried over through Morocco's opener from earlier series, colours unchanged
    'mo_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'mo_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'mo_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'mo_skinumber': pk.make_ramp(['#120C16', '#281A1E', '#483028', '#74523A', '#AC825E', '#E6C8A2']),
    'mo_oilskin': pk.make_ramp(['#5A1C14', '#A63C10', '#E86818', '#FC9A44', '#FFCE92', '#FFF4E2']),
    'mo_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'mo_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'mo_bank': pk.make_ramp(['#241A2C', '#4C3838', '#7E6248', '#B49266', '#E0C48E', '#FCEEC4']),
    'mo_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'mo_limestone': pk.make_ramp(['#34526A', '#6A8A90', '#B0B8A8', '#D8CEB2', '#F0E4C6', '#FFFAEA']),
    'mo_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'mo_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'mo_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'mo_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mo_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'mo_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'mo_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'mo_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'mo_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'mo_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'mo_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('mo_hollowshade', 'mo_fountainnoon',)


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


# ---- the plan, in the rows of the face version; the art version stands UP rows higher
UP = {False: 0, True: 8}
HIGH, LOW = 15, 5                                                            # rows of the fence, and those at its foot that the second painter does


def foot(x):
    """The row of the fence's foot at column x: the street falls to the right, toward the river."""
    return int(np.floor(54.5 + (x - 20) / 8.0))


# ---- what happens, by the pose of the story: 0 is her first look at a new apple; FIRST is the pose the loop begins with
FIRST = 1
SLID = {0: 0, 5: 1, 9: 2, 22: 3, 28: 4}                                      # how far the view has moved along the fence
STEP = (5, 9, 22, 28)                                                        # and why: all four at the fence take a step along it, feet apart, then together
#        the brush of each painter: (strip of two columns, counted from the first at the loop's start; rows from the bristles' top to the foot of his part)
TALL = {0: (0, 5), 1: (0, 4), 2: (0, 7), 3: (0, 5), 4: (0, 8), 5: (0, 7), 6: (0, 10), 7: (0, 10), 8: (0, 7), 9: (1, 4), 10: (1, 5), 11: (1, 5), 28: (2, 4), 29: (2, 5), 30: (2, 4), 31: (2, 6)}
HERS = {15: 5, 16: 6, 17: 7, 18: 10, 19: 7}
FAIR = {0: (0, 4), 1: (0, 3), 2: (0, 5), 3: (0, 5), 4: (0, 3), 5: (1, 2), 6: (1, 2), 7: (1, 3), 8: (1, 2), 9: (1, 3), 10: (1, 2), 11: (1, 4), 12: (1, 3), 13: (1, 5), 14: (1, 5), 15: (1, 4), 16: (1, 4), 22: (2, 2), 23: (2, 2), 24: (2, 2), 25: (2, 3), 26: (2, 2), 27: (2, 3), 28: (2, 2), 29: (2, 4), 30: (2, 3), 31: (2, 3)}
EDGE = {'tall': 18, 'fair': 33}                                              # the first strip of each at the loop's start


def white(q):
    """How high each strip of the upper and of the lower part is painted at pose q of the story: {(who, strip): rows}."""
    out = {}
    for who, table, n in (('tall', TALL, HIGH - LOW), ('fair', FAIR, LOW)):
        done = {}
        for t in range(-32, q + 1):
            v = table.get(t % 32)
            if who == 'tall' and t % 32 in HERS:
                v = (1, HERS[t % 32])
            if v:
                k = v[0] + 2 * (t // 32)
                done[k] = max(done.get(k, 0), v[1])
        for k, h in done.items():
            out[who, k] = min(n, h)
    return out


# ---- far down the hill: the wooded slope in shade, the wide river at its foot, roofs that step down toward it
def house(T, x0, x1, top, wall, ramp, s, u):
    """A house with its long side to us: a slate roof with slanting ends, a wall in the sun below it."""
    for j in range(wall):
        T.put(box(x0 + (wall - j) // 2 - 1, top + j - u, x1 - (wall - j) // 2 + 1, top + j - u), 'mo_slateroof', 5.6 if j == 0 else 4.0)
    T.put(box(x0 + 1, top + wall - u, x1 - 1, 50 - u), ramp, s)
    T.put(box(x0 + 1, top + wall - u, x1 - 1, top + wall - u), ramp, s - 1.4)


def crown(T, x, y, a, b, s, seed):
    e = ((XX - x) / a) ** 2 + ((YY - y) / b) ** 2
    T.put(e <= 1 + .5 * (vn(XX / 1.7, YY / 1.5, 1.0, seed) - .5), 'mo_youngleaf', whole(s - .3 * (YY - y + b) + 1.2 * (vn(XX / 1.8, YY / 1.4, 1.0, seed + 1) - .5), 2))


def behind(T, art, u):
    clump = vn(XX / 4.6, YY / 3.4, 1.0, 9) - .5
    y = YY + u
    T.put(YY >= 0, 'mo_hollowshade', whole(2.6 + .5 * (clump > .14) - .5 * (clump < -.2), 2))
    if art:                                                                  # the top of the wood in the sun, and the sky over the river
        ridge = np.round(np.interp(XX, (0, 26, 40, 52, 63), (4, 5, 9, 14, 17)) + 2.4 * (vn(XX / 3.0, 0 * XX, 1.0, 5) - .5))
        d = YY - ridge
        T.put(d < 0, 'mo_fountainnoon', whole(np.interp(YY, (0, 8, 17), (4.4, 5.6, 7.0)), 4))
        T.put((d >= 0) & (d < 7 + 4 * clump), 'mo_youngleaf', whole(4.4 - .36 * d + 2.0 * clump + .8 * (d == 0), 2))
    T.put(y >= 28, 'mo_hollowshade', whole(3.4 + 1.0 * clump, 2))
    T.put(y >= 31, 'mo_hollowshade', 1.6)
    T.put(y >= 32, 'mo_slickrock', whole(np.interp(y, (32, 34, 37), (6.4, 5.8, 5.0)), 2))
    T.put((y >= 33) & (vn(XX / 7.0, y * 1.7, 1.0, 12) > .6), 'mo_slickrock', 4.6)
    crown(T, 51, 42 - u, 6, 4.6, 5.6, 21)
    crown(T, 61, 42 - u, 7, 5.0, 5.0, 23)
    house(T, 34, 47, 35, 4, 'mo_brick', 5.0, u)
    crown(T, 33, 38 - u, 4.6, 4.6, 5.8, 25)
    house(T, 14, 30, 31, 5, 'mo_brick', 5.6, u)
    crown(T, 10, 34 - u, 7, 6.0, 4.6, 27)
    for x, v in ((19, 37), (24, 37), (39, 40), (43, 40)):
        T.put(box(x, v - u, x + 1, v + 1 - u), 'mo_slickrock', 2.0)


# ---- the fence: upright boards, each a little lower than the one before it
WOOD = 'mo_bank'


def fence(T, q, u):
    s = at_pose(SLID, q)
    paint = white(q)
    for i in range(-2, 19):
        x = 4 * i + 2 - s
        f = foot(x + 1.5)
        for c in range(4):
            col = x + c
            strip = (4 * i + 2 + c)
            for r in range(HIGH):
                h = HIGH - 1 - r                                             # rows above the foot
                who, base, n, at = ('fair', EDGE['fair'], LOW, h + 1) if h < LOW else ('tall', EDGE['tall'], HIGH - LOW, h - LOW + 1)
                k = (strip - base) // 2
                on = k < 0 or paint.get((who, k), 0) >= at
                gap, top = c == 3, r == 0
                if on:
                    st = 6.6 - .9 * gap + .7 * top - .5 * (h == 0)
                    T.dot(col, f - HIGH + 1 + r - u, 'mo_fencewhite', st)
                else:
                    st = 5.0 - .9 * gap + .8 * top - .6 * (h == 0) + .3 * (((i * 7) % 5) - 2) / 2
                    T.dot(col, f - HIGH + 1 + r - u, WOOD, st)


def ground(T, art, u):
    for x in range(N):
        f = foot(x) - u
        on = (XX == x) & (YY >= f)
        T.put(on, 'mo_youngleaf', 4.6)
        T.put(on & (YY <= f + 1), 'mo_youngleaf', 3.2)
        if art:                                                              # the kerb and the street
            for k, name, v in ((11, 'mo_limestone', 6.4), (12, 'mo_limestone', 4.4), (13, 'mo_slateroof', whole(4.4 + .8 * (vn(XX / 3.0, YY / 1.2, 1.0, 61) - .5), 2))):
                T.put(on & (YY >= f + k), name, v)


def shaded(u):
    return XX + .28 * (YY + u - 50) < 16.5 + .8 * np.sin((YY + u) / 3.4)


def tree(T, art, u):
    """The tree she sits under: a trunk at the left edge and, above, the low end of its crown."""
    y = YY + u
    a = 3.4 + .8 * np.clip((y - 54) / 4, 0, 2) + .3 * np.sin(y / 3.0)
    T.put((XX <= a) & (y <= 61), 'mo_elmbark', whole(3.4 + 1.6 * (vn(XX / 1.0, YY / 2.4, 1.0, 51) - .5) + 1.0 * (XX > a - 1), 2))
    if art:
        T.put(along((2, 20), (15, 10), .8), 'mo_elmbark', 3.0)
        for x, v, p, h, k in ((4, 2, 12, 7, 41), (16, 3, 11, 6, 43), (27, 1, 9, 4.6, 45), (7, 10, 9, 4.6, 47), (20, 9, 7, 3.6, 49)):
            crown(T, x, v, p, h, 4.6, k)
    else:
        T.put(XX + 1.1 * YY + 6 * (vn(XX / 1.8, YY / 1.5, 1.0, 9) - .5) < 11, 'mo_youngleaf', whole(2.8 + 3 * (vn(XX / 1.4, YY / 1.2, 1.0, 10) - .5), 2))


# ---- the children, 12.5 pixels to the metre. All are drawn looking to the left; she is turned round
def child(**k):
    s, v = k['s']
    k.update(m=(s, v - .6), n=(s, v + .3), e=('mo_hair', 0), S=(s, v - 1.2), F=(k['f'][0], k['f'][1] - 1.4))
    return k


WHO = {'girl': child(s=('mo_skincoffee', 4.8), h=('mo_hair', .6), H=('mo_hair', 2.0), b=('mo_cloth_teal', 6.0), c=('mo_oilskin', 5.0), C=('mo_oilskin', 4.2), a=('mo_oilskin', 5.8), j=('mo_denim', 4.2), J=('mo_denim', 3.2), f=('mo_cloth_white', 7.6)),
       'tall': child(s=('mo_skinwheat', 5.8), h=('mo_hair', .8), H=('mo_hair', 2.2), c=('mo_cloth_teal', 4.4), C=('mo_cloth_teal', 3.4), a=('mo_cloth_teal', 5.4), j=('mo_denim', 2.2), J=('mo_denim', 1.4), f=('mo_chairred', 4.6), g=('mo_cloth_yellow', 4.4), G=('mo_cloth_yellow', 3.2)),
       'fair': child(s=('mo_skinlight', 6.0), h=('mo_straw', 6.4), H=('mo_straw', 7.4), b=('mo_cloth_teal', 4.0), c=('mo_cloth_plum', 5.2), C=('mo_cloth_plum', 4.2), a=('mo_cloth_plum', 6.2), j=('mo_denim', 5.0), J=('mo_denim', 4.0), f=('mo_cloth_white', 8.0)),
       'small': child(s=('mo_skinumber', 5.0), h=('mo_hair', .4), H=('mo_hair', 1.6), c=('mo_cloth_green', 6.4), C=('mo_cloth_green', 5.2), a=('mo_cloth_green', 7.2), j=('mo_cloth_plum', 2.4), J=('mo_cloth_plum', 1.6), f=('mo_cloth_yellow', 6.0)),
       'last': child(s=('mo_skinolive', 5.4), h=('mo_hair', 2.6), H=('mo_hair', 4.0), c=('mo_wallpink', 5.0), C=('mo_wallpink', 4.0), a=('mo_wallpink', 6.0), j=('mo_cloth_teal', 2.4), J=('mo_cloth_teal', 1.6), f=('mo_cloth_white', 7.6))}
HEAD = {'girl': ['..hhhh...', '.hhhhhh..', '.ssshhh..', '.sesshhb.', 'nssssh.hh', '.smmsh..h', '.ssssb...'],
        'tall': ['..hhhh.', '.hhHhhh', '.sshhhh', '.sesshh', 'nssssh.', '.smmss.', '.ssss..'],
        'fair': ['..hhhh..', '.hhHhhb.', '.sshhhhh', '.sesshhh', 'nsssss.h', '.smmss..', '.ssss...'],
        'small': ['..hhHh.', '.hHhhhh', '.sssshh', '.sessh.', 'nsssss.', '.smmss.', '.ssss..'],
        'last': ['..hhhh.', '.hhHhhh', '.sshhHh', '.sesshh', 'nssshhH', '.smmshh', '.ssss..']}
TRUNK = {'girl': 4, 'tall': 5, 'fair': 5, 'small': 4, 'last': 5}
LEGS = {'girl': ['.jjjj.', '.jj.jj', '.jj.jj', '.ff.ff'], 'tall': ['.jjjj.', '.jj.jj', '.ss.ss', '.ss.ss', '.ff.ff'], 'fair': ['.jjjj.', '.jj.jj', '.ss.ss', '.ff.ff'],
        'small': ['.jjjj.', '.ss.ss', '.ss.ss', '.ff.ff'], 'last': ['.jjjj.', '.jj.jj', '.ss.ss', '.ff.ff']}
BONE = {'girl': 2.6, 'tall': 2.9, 'fair': 2.85, 'small': 2.2, 'last': 2.7}


def joint(a, c, side, bone):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


ARMS = []
TOOL = {'r': ('mo_chairred', 4.6), 'k': ('mo_steel', 2.6), 'W': ('mo_fencewhite', 9.0), 'w': ('mo_fencewhite', 7.6)}
#        from the hand: a red handle, a dark band, a block of white bristles
BRUSH = {'up': ((-1, -1, 'r'), (-1, -2, 'r'), (-1, -3, 'k'), (-2, -3, 'k'), (-1, -4, 'w'), (-2, -4, 'W'), (-1, -5, 'w'), (-2, -5, 'W')),
         'down': ((0, 1, 'r'), (0, 2, 'k'), (-1, 2, 'k'), (0, 3, 'w'), (-1, 3, 'W'), (0, 4, 'w'), (-1, 4, 'W')),
         'given': ((-1, 1, 'r'), (-1, 0, 'r'), (-1, -1, 'r'), (-1, -2, 'k'), (0, -2, 'k'), (-1, -3, 'w'), (0, -3, 'W'), (-1, -4, 'w'), (0, -4, 'W'))}
APPLE = {4: ['.l.', 'rRr', 'rrr'], 3: ['.l.', 'rRw', 'rrr'], 2: ['.l.', 'rww', 'rrw'], 1: ['l', 'w', 'r']}
FRUIT = {'l': ('mo_youngleaf', 4.0), 'r': ('mo_chairred', 4.4), 'R': ('mo_chairred', 6.4), 'w': ('mo_cloth_white', 8.4)}


SIT = ['..jj........', '.jjjj.......', '.jj.jjj.....', '.jj...jjjjjj', 'fff....jjjjj']
KNEES = {'girl': ['.jjjjj', 'jjj.jj', '.ff.ff'], 'small': ['.jjjj.', 'ss.ss.', '.ff.ff'], 'tall': ['.jjjjj', 'jjj.jj', 'ss.ss.', '.ff.ff']}


APART = {'tall': ['.jjjj.', '.jj.jj', 'ss..ss', 'ff..ff'], 'fair': ['.jjjj.', 'ss..ss', 'ff..ff'], 'small': ['.jjjj.', 'ss..ss', 'ff..ff'], 'last': ['.jjjj.', 'ss..ss', 'ff..ff']}

#        feet together: the far leg and its shoe in shade, so that a line stays between the two
SHUT = {'tall': ['.jjjj.', '.jjJJ.', '.ssSS.', '.ssSS.', '.ffFF.'], 'fair': ['.jjjj.', '.jjJJ.', '.ssSS.', '.ffFF.'], 'small': ['.jjjj.', '.ssSS.', '.ssSS.', '.ffFF.'], 'last': ['.jjjj.', '.jjJJ.', '.ssSS.', '.ffFF.']}


def stride(who, q):
    """The legs in a step along the fence: 'apart', then 'shut', else None. The tall one steps after he has given the apple."""
    t = q - (who == 'tall' and q in (23, 24))
    return 'apart' if t in STEP else 'shut' if t - 1 in STEP else None


class Child:
    """One child on a sheet of its own, looking left with the nose on column 20 and the shoes on row 40; then set down, turned round if need be."""

    def __init__(self, who, pose='stand', lean=0, shut=False):
        self.who, self.C, self.S = who, dict(WHO[who]), Tones()
        self.pose, self.lean = pose, lean
        rows = SIT if pose == 'sit' else KNEES[who] if pose == 'bent' else APART[who] if pose == 'apart' else SHUT[who] if pose == 'shut' else LEGS[who]
        self.S.sprite(rows, 15 if pose == 'sit' else 21, 40, self.C)
        self.hem = 39 if pose == 'sit' else 40 - len(rows)
        self.top = self.hem - TRUNK[who] + 1
        self.a = (22.8 + lean, self.top + 1.0)
        if shut:
            self.C['e'] = self.C['s'][0], self.C['s'][1] - 2.4

    def body(self):
        n = TRUNK[self.who]
        for j in range(n):
            self.S.sprite(['.cccC' if j == 0 else 'ccccC'], 21 + int(round(self.lean * (1 - j / n))), self.top + j, self.C)
        if self.who == 'tall':                                                 # the bag on his back, where the apples come from
            self.S.sprite(['.gg', 'ggG', 'ggG', 'GGG'], 25, self.hem, self.C)
            for j in range(3):
                self.S.dot(23 + j - (j == 0), self.top + j, *self.C['G'])
        self.S.sprite(HEAD[self.who], 20 + self.lean, self.top - 1, self.C)

    def arm(self, dx, dy, side, far=False, hand=((0, 0), (-1, 0)), hold=None, at=None):
        """A short sleeve from the shoulder to the elbow, a bare forearm to the wrist at (dx, dy) from the shoulder, a hand; hold: a brush, or an apple with so many bites left, its lower left corner `at` from the hand."""
        C, S = self.C, self.S
        a = self.a
        wrist = a[0] + dx, a[1] + dy
        e = joint(a, wrist, side, BONE[self.who])
        ARMS.append((self.who, 'far' if far else 'near', a, e, wrist))
        s = C['s'][0], C['s'][1] - .5 * far
        x, y = int(np.floor(wrist[0] + .5)), int(np.floor(wrist[1] + .5))
        if type(hold) is int:
            S.sprite(APPLE[hold], x + at[0], y + at[1], FRUIT)
        S.put(along(e, wrist, .55), *(C['C' if far else 'a'] if self.who == 'small' else s))   # his sleeves are long
        S.put(along(a, e, .62), *C['C' if far else 'a'])
        for i, j, c in BRUSH.get(hold, ()):
            S.dot(x + i, y + j, *TOOL[c])
        for i, j in hand:
            S.dot(x + i, y + j, *s)

    def set(self, T, x, y, turn=False, dim=0.0):
        """Down on the picture with the nose on column x and the shoes on row y."""
        S = self.S
        for v, h in zip(*np.nonzero(S.step >= 0)):
            T.dot(x + (20 - h if turn else h - 20), y + v - 40, S.names[S.name[v, h]], S.step[v, h] - dim)


def painter(T, who, q, s, u):
    """One of the two who paint: his place follows the strip under his brush."""
    table = {'tall': TALL, 'fair': FAIR}[who]
    t = max([v for v in table if v <= q] or [v - 32 for v in table])         # his last stroke, perhaps one of the round before
    k, h = table[t % 32]
    near = 2 if who == 'fair' else 4                                         # she stands nearer to her brush
    x = EDGE[who] + 2 * (k - 2 * (t < 0)) + near - s
    y = foot(x + 3) + 2
    k = HIS.get(q, (0,))[0] if who == 'tall' else 0
    c = Child(who, 'bent' if who == 'tall' and q == 24 else (who, q) != ('tall', 22) and stride(who, q) or 'stand', k)
    c.body()
    if who == 'fair' or q in TALL:                                           # the hand's row: the bristles stand above it, or hang below it
        dy = foot(x - near) - h + 1 - (3 if who == 'fair' else LOW - 5) - (y - 40 + c.a[1])
        y -= dy < -2.9                                                       # on tiptoe for the top of the stroke
        c.arm(-3.8 if who == 'fair' else -4.8, max(dy, -2.9), -1, hold='down' if who == 'fair' else 'up')
    else:
        his(c, q)
    c.set(T, x, y - u)


def bucket(T, x, y, u, brush):
    """A small pail that stands in the grass: white paint inside its rim, its handle standing up; between turns the brush stands in it."""
    T.sprite(['.hhh.', 'h...h', 'LWWWk', 'bLbbk', 'bLbbk', '.bbk.'], x, y - u, {'b': ('mo_steel', 5.6), 'k': ('mo_steel', 4.0), 'L': ('mo_steel', 7.6), 'h': ('mo_steel', 2.0), 'W': ('mo_fencewhite', 9.0)})
    if brush:
        for j, c in enumerate('krrr'):
            T.dot(x + 3, y - 4 - j - u, *TOOL[c])


# ---- her afternoon: the pose, the column of the nose, then what the hands do (near: the brush, else on the grass behind her, or swinging as she walks; far: the apple)
SMALL = ((0, 0), (0, 1))
GRASS, STRAP, SWING = (3.8, 2.4, -1, ((0, 0), (1, 0))), (-1.0, -.4, -1, SMALL), (3.8, 2.2, -1, ((0, 0),))


def girl(T, q, u):
    x, pose, lean, up, y = 15, 'stand', 0, 0, None
    near, far = SWING, None                                                    # each: the wrist from the shoulder, the side of the elbow, the hand, what it holds and where
    bites = 4 if q < 2 or q > 21 else 3 if q < 5 else 2 if q < 8 else 1
    up_to = (-4.6, -1.6, -1, ((0, 0), (-1, 0)), bites, (-2, -1))
    if q < 11 or q > 25:
        x, pose, y, near = 10, 'sit', 60, GRASS
        far = (-2.6, -1.0, -1, ((0, 0), (-1, 0)), bites, (-2, -1)) if q in (1, 4, 7, 9) else (-4.2, .2, -1) if q == 10 else up_to
    elif q == 11:
        x, pose, lean = 12, 'bent', -1
    elif q == 12:
        x = 14
    elif q == 13:
        near = (-4.6, .4, -1)
    elif q == 14:
        near = (-4.4, 1.0, -1, ((0, 0), (-1, 0)), 'up')
    elif q in HERS:
        up = {17: 1, 18: 3}.get(q, 0)
        near = (-4.8, foot(x + 3) - LOW - HERS[q] + 6 - (foot(x - 3) + 2 - up - 40 + 33), -1, ((0, 0), (-1, 0)), 'up')
    elif q == 20:                                                            # the brush goes into the pail
        pose, lean, near = 'bent', -1, (-3.2, 4.0, -1)
    elif q == 22:
        far = (-3.8, -.2, -1, SMALL)
    elif q == 23:
        far = up_to
    elif q == 24:
        x, far = 12, up_to
    elif q == 25:
        x, pose, far = 11, 'bent', up_to
    y = y or foot(x - 3) + 2
    c = Child('girl', pose, lean, q in (2, 4, 5, 7, 9))
    if far:
        c.arm(*far[:3], far=True, **dict(zip(('hand', 'hold', 'at'), far[3:])))
    c.body()
    c.arm(*near[:3], **dict(zip(('hand', 'hold'), near[3:])))
    c.set(T, x, y - up - u, True, .7)


# ---- what he does between his turns: the lean, then the arm
HIS = {12: (0, -4.6, .6, -1, ((0, 0), (-1, 0)), 'up'), 13: (-1, -4.6, .4, -1, ((0, 0), (-1, 0)), 'given'), 20: (0, 4.4, 1.6, 1, ((0, 0),)), 21: (0, 4.6, -.4, 1, ((0, 0), (-1, 0)), 4, (-1, -1)),
       22: (-1, -4.6, -.2, -1, SMALL, 4, (-3, 1)), 24: (-1, -3.2, 4.6, -1), 25: (0, -4.0, 1.6, -1, ((0, 0), (-1, 0)), 'up')}


def his(c, q):
    k = HIS.get(q, HIS[25] if q > 25 else (0, *STRAP))
    c.arm(*k[1:4], **dict(zip(('hand', 'hold', 'at'), k[4:])))


def draw(T, q, s, u):
    painter(T, 'fair', q, s, u)
    painter(T, 'tall', q, s, u)
    # the line: the smallest hops, both fists before his chest; the last one reaches out for a turn and folds the arm again
    j = (0, 0, 2, 1)[q % 4]
    c = Child('small', stride('small', q) or ('bent' if q % 4 == 1 else 'stand'))
    c.arm(-2.8, 1.0, -1, far=True, hand=((0, 0),))
    c.body()
    c.arm(-1.4, 1.0, -1, hand=((0, 0),))
    c.set(T, 46, foot(49) + 2 - j - u)
    c = Child('last', stride('last', q) or 'stand')
    c.body()
    c.arm(*(-4.0, -.4, -1, False, ((0, 0),)) if q % 4 < 2 or q in STEP else (-1.8, .6, -1, False, ((0, 0),)))
    c.set(T, 56, foot(59) + 2 - (q in (17, 18, 19)) - u)
    girl(T, q, u)
    bucket(T, 17, 60, u, 19 < q < 25)


def scene(p, art):
    q = (p + FIRST) % BEATS
    s, u = at_pose(SLID, q), UP[art]
    T = Tones()
    behind(T, art, u)
    ground(T, art, u)
    fence(T, q, u)
    T.lift(shaded(u) & (YY + u > 39), -1.6)
    tree(T, art, u)
    draw(T, q, s, u)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'fence turns')


if __name__ == '__main__':
    skies = {'the slope in shade': [(y, pk.shade('mo_hollowshade', 2.6)) for y in (0, 12, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
