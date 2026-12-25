"""everyones-bread: a neighbourhood oven in an old Moroccan town, where children bring round dough on boards on their heads and get their own loaves back; a held design of the Morocco series, for 7 May 2029, on a 64x64 LED panel.

The picture. A dark warm wall with a low arch on the left, black with soot at the rim and with the fire far back in it, a level sill in front, and on the right a doorway to a narrow alley: close by, the plastered wall of the house opposite, its upper edge in the sun, with one shuttered window under a wooden lintel, a darker band at the foot, three rows of sky above it and the paving below. A stout baker with short black hair and a short beard, white shirt, white apron one step darker, stands between them with the long paddle; when he turns to a child he lays it down on the sill first. Three children come in from the alley with boards on their heads: the tallest dark-skinned, with short black hair and a green shirt, the second light olive with brown hair and an orange-red one, the smallest brown, with black hair to the nape and a violet one. Each board lies on a ring of cloth on the hair and has a cloth in its child's own colour, which hangs down one row at both ends, so it can be seen whose bread is whose.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The baker takes two pale loaves off the green board, pushes them in on the paddle, draws them out golden and puts them back on the green board; the child leaves into the light. The same again for orange. The third time the smallest one's board carries two loaves and a tiny one on top. In they go, and only two come out. The child, who cannot see the top of its own board, holds out a hand. The baker looks, says nothing, and the whole long paddle goes in once more and comes back with one loaf of two pixels. He puts it in the open hand, it goes to the mouth, one bite, gone.

How the loop closes. Every loaf that leaves is one that came in as dough, and every child who leaves comes in again from the same alley with new dough: the next one waits in the doorway while the first is served, and the smallest one is gone before green and orange come back. A child who leaves walks three rows further back than one who comes in, so its board passes above the other's bread, and no two figures share a pixel in any pose. Baking is shortened to one push of the paddle. Frame 0 is the first bread going in.

The face. The light text pair stands on the oven wall, a plain gradient of ma_ovenglow from .6 to 2.3 in the rows of the text. The doorway starts at row 29 and column 44, below and beside the date. The people are the same on the art version, seven rows higher, with more floor in front and a shelf with other families' boards and cloths above.

The arms. Two bones of one length per figure: 4.5 px for the baker, 3.7, 3.6 and 3.4 for the children. For the push the baker leans in by two columns and shifts by one; the paddle travels six. While he waits, the near arm is folded: elbow behind him, forearm level above the belt, the hand on his shirt. `Side.arm` raises ValueError when a wrist is out of reach.

Facts, each from a page that was read. Fez Guide: customers bring wooden trays covered with a cloth against sun and dust, the board is called wasla, and the staff know each customer's bread. Taste of Maroc: the public oven is called ferran; loaves are round and flat, from small ones up to 30 cm and more, 20 cm in its own recipe, and not more than about 3 cm high. EXARC Journal: in the Rif loaves are about 20 cm across, the oven has a base of 135 cm and a mouth 40 cm wide and 35 cm high, and holds about 13 loaves. Global Voices: a small child carries the family's bread home from the oven on a tray. Wikipedia on peels: the handle suits the depth of the oven, up to 1.5 m or more. That bakers tell loaves by cloth alone is our simplification; pressed marks are used as well.

Sizes, at 12.5 px to the metre. The baker is 22 px, 1.75 m. The children are 16, 14 and 13 px, 1.3 to 1.05 m, with large heads. The paddle is 22 px, 1.75 m. A loaf is 4 px across and 2 high: 20 cm would be 2.5 px, so it is 1.6 times too wide and four times too high, or it would be a line. The tiny one is 2 px. A board is 9 px, 0.7 m, a little too long for the same reason. The mouth of the oven is 17 px by 10, wider and higher than in the source, so that the bread can be seen in it; its floor is 9 px above the ground, 0.7 m, where the paddle is level with the baker's hands.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'everyones-bread'
FRAMES, SPEED = 48, 200
META = {"title": "Everyone's Bread", "category": "creative",
        "description": "A neighbourhood oven in an old Moroccan town. Children bring round dough on boards on their heads, the baker slides it in on the long paddle, and every child gets its own loaves back without a word. The smallest one is still waiting, though. There was a third loaf, a very small one, and the very long paddle goes in once more for it. "
                       "#morocco #bread #bakery #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ma_jutesack': pk.make_ramp(['#3E2C3A', '#745648', '#B08E68', '#DABE90', '#F4E2BC', '#FFF8E2']),
    'ma_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'ma_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'ma_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ma_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ma_seawall': pk.make_ramp(['#54443E', '#8E7050', '#C4A070', '#E4C898', '#F8E8C6', '#FFFCEE']),
    'ma_limewhite': pk.make_ramp(['#5A6E90', '#90A2B8', '#C4CED4', '#E6E8E0', '#F8F6EA', '#FFFFFA']),
    'ma_wetclod': pk.make_ramp(['#26161E', '#50302A', '#865440', '#BA805A', '#E4B68A', '#FBE8C8']),
    'ma_ovenglow': pk.make_ramp(['#1E121C', '#4A2428', '#8A4028', '#D07430', '#FCB454', '#FFF0B4']),
    'ma_loafcrust': pk.make_ramp(['#562E1A', '#965A2A', '#CC9048', '#EABE7C', '#FAE2B8', '#FFFCF0']),
    'ma_tannerystone': pk.make_ramp(['#443C4A', '#746664', '#A8947E', '#D4C0A0', '#F2E4C8', '#FFFBF0']),
    'ma_tileemerald': pk.make_ramp(['#062A2A', '#0C5444', '#1A8660', '#5AB688', '#AAE0BC', '#F2FEF2']),
    'ma_clayback': pk.make_ramp(['#4C2A2A', '#85504A', '#BC8068', '#DEAE90', '#F4D8BE', '#FFF6EA']),
    # ---- carried over through North Carolina's opener from earlier series, colours unchanged
    'ma_vermilion': pk.make_ramp(['#460C2C', '#9A2432', '#E64A30', '#FF7A58', '#FFB69C', '#FFE8DC']),
    'ma_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'ma_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'ma_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ma_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ma_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ma_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ma_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ma_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ma_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('ma_ovenglow', 'ma_tannerystone',)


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


    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out




def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


# ---- the plan, in the rows of the face version; the art version stands LIFT rows higher, with more wall above and more floor in front
LIFT = {False: 0, True: 7}
SILL, FOOT, BACK = 53, 62, 59                                                 # the row of the oven's floor in front, the row the shoes stand on, and that of those who leave behind the others
MOUTH = (2, 18)                                                               # first and last column of the oven's mouth
DOOR = 46                                                                     # first column of the doorway


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


# ---- the room
GLOW, WALL = 'ma_ovenglow', 'ma_tannerystone'


def arch(grow=0.0):
    """The low arch of the mouth, in the rows of the face version: upright sides of six rows and a flat curve above."""
    c, a = (MOUTH[0] + MOUTH[1]) / 2, (MOUTH[1] - MOUTH[0]) / 2 + .4 + grow
    x = np.clip(np.abs(XX - c) / a, 0, 1)
    top = SILL - 6.7 - grow - 3.4 * np.sqrt(1 - x ** 2)
    return (np.abs(XX - c) <= a), top


def room(T, art, u):
    y = YY + u
    grain = vn(XX / 5.0, y / 3.0, 1.0, 11) - .5
    rows = ((-7, 6, 18, 28, 40), (.4, .9, 1.7, 2.5, 2.6)) if art else ((0, 12, 25, 31, 40), (.6, 1.3, 2.3, 2.6, 2.7))
    T.put(YY >= 0, GLOW, whole(np.interp(y, *rows) + (.5 * grain if art else .5 * grain * (y > 29)), 4))
    # the ring of bricks round the mouth, dull, so that the mouth itself stays the brightest
    on, top = arch(2.0)
    ring = on & (y >= top) & (y <= SILL)
    inside, lid = arch()
    hole = inside & (y >= lid) & (y < SILL)
    stone = (np.floor((np.arctan2(y - SILL + 1, XX - 10)) * 5.2)).astype(int) % 2
    T.put(ring, 'ma_clayback', whole(1.6 + .8 * stone, 2))
    # the fire is far back on the left: the light is strongest low down there and dies away toward the vault and the sides
    T.put(hole, GLOW, whole(8.2 - .86 * np.hypot((XX - 8.5) * .62, (y - 49) * .95), 4))
    T.put(hole & ((y < lid + 1.2) | (XX <= MOUTH[0]) | (XX >= MOUTH[1])), GLOW, 1.4)      # the thickness of the wall, black with soot
    T.put(hole & (y >= SILL - 3), GLOW, whole(3.6 - .1 * np.abs(XX - 9), 2))      # the oven's floor in front, darker than the glow, so that the bread on the paddle is seen
    for x, up, v in ((6, 7, 7.6), (9, 7, 8.4), (10, 6, 8.6), (12, 7, 7.2)):  # a few soft embers along the back
        T.dot(x, SILL - up - u, GLOW, v)
    T.put(hole & (y == SILL - 3), GLOW, whole(5.4 - .2 * np.abs(XX - 9), 2))
    for x, y0, w, v in ((6, 5, 3, 2.2), (12, 5, 3, 2.0), (4, 4, 4, 2.6), (9, 4, 3, 2.6), (13, 4, 4, 2.4)):   # other families' loaves at the back, two staggered rows
        dome(T, x, SILL - y0 - u, w, ('ma_loafcrust', v))
    # the sill, a slab that stands out from the wall, and the brick below it
    T.put(box(0, SILL - u, 21, SILL - u), 'ma_tannerystone', 3.6)
    T.put(box(0, SILL + 1 - u, 21, SILL + 1 - u), 'ma_tannerystone', 1.6)
    T.put(box(0, SILL + 2 - u, 19, 60 - u), 'ma_clayback', whole(1.5 + .7 * (vn(XX / 3.0, y / 2.0, 1.0, 17) - .5) - .05 * (y - SILL), 2))
    # the floor
    T.put(y >= 61, 'ma_wetclod', whole(3.0 + .7 * (vn(XX / 7.0, y / 1.3, 1.0, 23) - .5) + .1 * (y - 61), 2))
    T.put((y >= 59) & (y < 61) & (XX > 19), 'ma_wetclod', whole(2.4 + .3 * grain, 2))
    door(T, art, u, y)


def door(T, art, u, y):
    """The doorway on the right and the alley behind it: close by, the wall of the house opposite, with a window under a wooden lintel and a darker band at the foot, sky only above its edge, and the paving."""
    top = 24 if art else 31
    T.put((XX >= DOOR - 2) & (y >= top - 2) & (y < 60), 'ma_darkwood', whole(2.4 + .8 * (XX == DOOR - 2), 2))
    on = (XX >= DOOR) & (y >= top) & (y < 60)
    plaster = .5 * (vn(XX / 4.0, y / 2.0, 1.0, 31) - .5)
    T.put(on, WALL, whole(4.4 + plaster, 4))                                  # the wall, in shade
    T.put(on & (y < top + 9 - .3 * (XX - DOOR)), WALL, whole(6.0 + plaster, 4))      # and where the sun reaches it, two steps lighter at most
    T.put(on & (y < top + 3), 'ma_limewhite', 4.5)
    T.put(on & (y >= 52), WALL, 3.6)                                          # the band at the foot
    a, b = (55, 59), (top + 5, top + (12 if art else 9))
    T.put(box(a[0] - 1, b[0] - 1 - u, a[1] + 1, b[0] - 1 - u), 'ma_darkwood', 4.0)
    T.put(box(a[0], b[0] - u, a[1], b[1] - u), 'ma_darkwood', 1.8)
    T.put(box(a[0] + 2, b[0] - u, a[0] + 2, b[1] - u), 'ma_darkwood', 3.6)
    T.put(on & (y >= 57), 'ma_seawall', 3.6)
    spill = (y >= 60) & (XX >= DOOR - 3 - 1.6 * (y - 60))                     # daylight on the floor inside
    T.put(spill, 'ma_seawall', 3.0)
    if art:
        shelf(T, u)


def shelf(T, u):
    """High on the wall: a plank with spare boards and folded cloths of other families."""
    y = 24 - u
    T.put(box(5, y, 33, y), 'ma_honeywood', 3.4)
    T.put(box(5, y + 1, 33, y + 1), 'ma_darkwood', 1.4)
    for x in (9, 29):
        T.put(box(x, y + 2, x, y + 3), 'ma_darkwood', 2.6)
    for j, (a, b, s) in enumerate(((7, 16, 3.8), (8, 17, 4.8), (7, 15, 4.2))):
        T.put(box(a, y - 1 - j, b, y - 1 - j), 'ma_honeywood', s)
    for a, b, rows in ((21, 26, (('ma_cloth_teal', 4.4), ('ma_cloth_yellow', 4.2), ('ma_cloth_teal', 3.4))), (28, 32, (('ma_cloth_red', 4.0), ('ma_cloth_white', 5.6)))):
        for j, c in enumerate(rows):
            T.put(box(a + (j == 1), y - 1 - j, b, y - 1 - j), *c)


# ---- bread. A loaf is a low dome of two rows, pale as dough and golden when baked
RAW, DONE = ('ma_loafcrust', 8.4), ('ma_loafcrust', 5.2)


def dome(T, x, foot, w, tone):
    n, s = tone
    for i in range(w):
        T.dot(x + i, foot, n, s - 1.4 + .5 * (0 < i < w - 1))
    for i in range(1, w - 1):
        T.dot(x + i, foot - 1, n, s + .6 - .4 * (i > 1))


def tiny(T, x, foot, tone, wide=2):
    """The smallest loaf: two by two, or one column once it is bitten."""
    n, s = tone
    for i in range(wide):
        T.dot(x + i, foot, n, s - .4 - .6 * i)
        T.dot(x + i, foot - 1, n, s + 1.6 - .8 * i)


def bread(T, x, foot, what, tone):
    """What lies side by side from column x on: 2 two loaves, 3 two loaves and the tiny one on top between them, 1 the tiny one alone."""
    if what > 1:
        dome(T, x, foot, 4, tone)
        dome(T, x + 5, foot, 4, tone)
    if what == 3:
        tiny(T, x + 4, foot - 1, tone)
    if what == 1:
        tiny(T, x + 3, foot, tone)


LONG, BLADE = 22, 10                                                          # the paddle and its flat end


def paddle(T, tip, u, what, tone):
    """The paddle lying level on the oven's floor, its tip at column tip; whatever is left of the mouth's side is inside the oven and hidden."""
    y = SILL - 1 - u
    for x in range(tip, tip + LONG):
        if x >= MOUTH[0]:
            flat = x < tip + BLADE
            T.dot(x, y, 'ma_honeywood', 6.6 if flat else 4.6)
    if what:
        S = Tones()
        bread(S, tip + 1, y - 1, what, tone)
        T.put((S.step >= 0) & (XX >= MOUTH[0]), RAW[0], S.step)


# ---- the people. s skin, n nose, m mouth, e eye, r hair, b beard, c cloth, d its shade, t trousers, v the far leg, k shoe, K far shoe, a apron, A its edge
def ink(ramp, skin, hair, h, cloth, legs, shoe):
    return dict(s=(ramp, skin), n=(ramp, skin + .5), m=(ramp, skin - .8), e=('ma_hair', 0), r=(hair, h), R=(hair, h + 1.2), c=cloth, d=(cloth[0], cloth[1] - 1.5),
                t=legs, v=(legs[0], legs[1] - 1.0), k=shoe, K=(shoe[0], shoe[1] - 1.0))


WHO = {'baker': dict(ink('ma_skinwheat', 5.6, 'ma_hair', 1.4, ('ma_cloth_white', 8.2), ('ma_denim', 2.4), ('ma_hair', 2.6)), a=('ma_cloth_white', 6.6), A=('ma_cloth_white', 3.6), b=('ma_hair', 3.4)),
       'green': ink('ma_skincoffee', 4.8, 'ma_hair', .8, ('ma_tileemerald', 4.8), ('ma_denim', 3.4), ('ma_cloth_white', 7.0)),
       'orange': ink('ma_skinolive', 5.4, 'ma_hair', 4.0, ('ma_vermilion', 4.4), ('ma_denim', 5.0), ('ma_hair', 2.4)),
       'violet': ink('ma_skinchestnut', 5.2, 'ma_hair', 1.6, ('ma_jacaranda', 4.4), ('ma_jacaranda', 1.4), ('ma_cloth_teal', 4.0))}
CLOTH = {'green': ('ma_tileemerald', 5.4), 'orange': ('ma_vermilion', 5.0), 'violet': ('ma_jacaranda', 5.0)}
BONE = {'baker': 4.5, 'green': 3.7, 'orange': 3.6, 'violet': 3.4}             # both bones of both arms
ARMS = []


class Side:
    """One figure's own columns: f counts forward from its middle column cx, d is 1 for facing right and -1 for facing left."""

    def __init__(self, T, who, cx, d, u):
        self.T, self.who, self.cx, self.d, self.u, self.C = T, who, cx, d, u, WHO[who]

    def rows(self, rows, f0, top, legend=None):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                c = (legend or self.C).get(ch)
                if c:
                    self.T.dot(self.cx + self.d * (f0 + i), top + j - self.u, *c)

    def arm(self, a, c, side, dim=0.0, r=1.05, name='', edge=((0, 1),)):
        """A sleeve from shoulder a over the elbow to the wrist c, in (forward, row): two bones of one length. side: 1 has the elbow below or behind the line, -1 above or before it."""
        dx, dy = c[0] - a[0], c[1] - a[1]
        dist, bone = float(np.hypot(dx, dy)), BONE[self.who]
        if dist > 2 * bone:
            raise ValueError(f'{self.who}: the wrist at {c} is out of reach of {a}: {dist:.2f} px for two bones of {bone}')
        h = float(np.sqrt(bone ** 2 - dist * dist / 4)) * side
        b = (a[0] + c[0]) / 2 - dy / (dist or 1) * h, (a[1] + c[1]) / 2 + dx / (dist or 1) * h
        ARMS.append((self.who + name, a, b, c))
        p = [(self.cx + self.d * f, y - self.u) for f, y in (a, b, c)]
        on = along(p[0], p[1], r) | along(p[1], p[2], r - .1)
        n, s = self.C['c']
        for x, y in edge:                                                     # a darker edge where the sleeve lies on the same cloth
            self.T.put(shifted(on, self.d * x, y) & (self.T.name == self.T.index(n)) & ((y > 0) | (YY > a[1] - 1 - self.u)), n, s - (2.8 if self.who == 'baker' else 1.6) - dim)
        self.T.put(on, n, s - dim)

    def hand(self, f, top, rows=('ss', 'ss')):
        """A hand of two by two, its first column forward of f."""
        self.rows(rows, f, top)


# ---- the baker, drawn facing right: 22 rows
FACE = ['..rrrrr..',
        '.rRrrrrr.',
        '.rrrssss.',
        '.rrssses.',
        '.rrsssssn',
        '.sbsssss.',
        '.sbbbmms.',
        '...bbbbb.']
TRUNK = ['..cccacc..',
         '.cccccac..',
         '.ccccaaaa.',
         '.ccccaaaa.',
         '.ccccaaaa.',
         '.AAAAAAAA.',
         '.dccaaaaa.',
         '..ttaaaa..']
SHANKS = ['..tttAaa..',
          '..tttvvv...',
          '..tttvvv...',
          '..tttvvv...',
          '..kkkkKKK..']
TOP = 40                                                                      # the row of his hair


def baker(T, u, how, tip):
    """how: 'work' at the paddle, 'deep' with it pushed in, 'give' with both hands at a child's board (its row as third value), 'look' at a child, 'hand' with the small loaf in his hand."""
    kind, y = how
    d = -1 if kind in ('work', 'deep', 'eye') else 1
    cx = 27 if kind == 'deep' else 28
    lean = 2 if kind == 'deep' else 0
    B = Side(T, 'baker', cx, d, u)
    sh = TOP + 10.2
    near, far = (-.6 + lean, sh), (2.2 + lean, sh)
    grip = None
    if d < 0:
        end = tip + LONG - 1                                                  # both fists close on the last columns of the handle
        grip = (cx - end + .2, cx - end + 4.2)
        B.arm(far, (grip[1] - 1.4, SILL - 1.2), 1, 1.2, name=' far')
    elif kind == 'give':
        B.arm(far, (8.0, y + .4), 1, 1.2, name=' far')
    else:                                                                     # the far arm hangs behind him
        B.arm(far, (1.4, sh + 4.6), 1, 1.2, name=' far')
    B.rows(SHANKS, -5, TOP + 16)
    for j, row in enumerate(TRUNK):
        B.rows([row], -5 + int(round(lean * (1 - j / 7))), TOP + 8 + j)
    B.rows(FACE, -4 + lean, TOP)
    if d < 0:
        paddle_front = SILL - 2
        B.hand(int(round(grip[1])) - 1, paddle_front)
        B.arm(near, (grip[0] - .6, SILL - 1.2), 1, name=' near')
        B.hand(int(round(grip[0])), paddle_front)
    elif kind == 'give':
        B.hand(9, int(round(y)) - 1)
        B.arm(near, (6.2, y + 1.6), 1, name=' near')
        B.hand(7, int(round(y)))
    elif kind == 'hand':
        B.arm(near, (5.6, y), 1, name=' near')
        B.hand(6, int(round(y)))
    else:                                                                     # the near arm folded: elbow behind him at the belt, the hand on his shirt above it
        B.arm(near, (-.35, sh + .9), 1, r=.9, name=' near')
        B.rows(['AAAAAAAA'], -4, TOP + 13)                                    # the belt runs on below the sleeve
        B.rows(['DDDDDDD'], -5, TOP + 12, dict(D=('ma_cloth_white', 5.2)))
        B.rows(['DDD'], -2, TOP + 10, dict(D=('ma_cloth_white', 6.0)))          # the crease over the forearm
        B.hand(1, int(sh), ('ss', 's.'))


# ---- the children, drawn facing right
TALL = {'green': 16, 'orange': 14, 'violet': 13}
HEADS = {'green': ['.rrrrr..',
                   'rrrrsss.',
                   'rrrsses.',
                   '.rsssssn',
                   '.ssssmm.',
                   '..sssss.'],
         'orange': ['.rRrrr..',
                    'rrRrsss.',
                    'rRrsses.',
                    'rrrssssn',
                    'rRssmms.',
                    '.rsssss.'],
         'violet': ['.rrrrrr.',
                    'rrrrrss.',
                    'rrrsses.',
                    'rrrssssn',
                    'rrssmms.',
                    '.rsssss.']}
STRIDE = {0: ['.ttvv.', '.ttvv.', '.ttvv.', '.kkkKK'],
          1: ['.ttvv.', '.tt.vv', 'tt..vv', 'kkk.KK'],
          2: ['.vvtt.', '.vvtt.', '.vvtt.', '.KKkkk']}


def board(S, top, load, tone):
    """The board on its rolled cloth on a head whose hair begins at row top."""
    n, s = CLOTH[S.who]
    S.rows(['ccccccccc', 'doooooood', '..wwwww..'], -4, top - 3, dict(c=(n, s), d=(n, s - 1.2), o=('ma_honeywood', 3.0), w=('ma_jutesack', 3.2)))
    x0 = S.cx - 4
    if load:
        bread(S.T, x0, top - 4 - S.u, load, tone)


def child(T, who, u, cx, d, foot, step, load, tone, palm=None):
    """One child; step: 0 standing, 1 and 2 walking; load: what is on the board; palm: None, or where the free hand is (forward, row from the shoulder)."""
    if not -8 < cx < 72:
        return
    S = Side(T, who, cx, d, u)
    top = foot - TALL[who] + 1
    sh = top + 6.6
    legs = STRIDE[step][:1] * (who == 'green') + STRIDE[step]
    trunk = TALL[who] - 6 - len(legs)
    if palm:
        S.arm((1.0, sh), palm_at(palm, sh), 1, 1.0, .9, ' free')
    else:
        low = 3.8 if who == 'green' else 1.8                                  # the tallest one's arm hangs, the others have a hand on the belly
        S.arm((1.0, sh), (2.2, sh + low), 1, 1.0, .8, ' free')
    S.rows(['.cccc.'] + ['dcccc.'] * (trunk - 1), -2, top + 6)
    S.rows(legs, -3, foot - len(legs) + 1)
    if not palm:
        S.rows(['ss', 'ss'], 2, int(sh + low + .4))
    S.rows(HEADS[who], -3, top)
    board(S, top, load, tone)
    S.arm((-1.0, sh), (-4.2, top + .8 + .4 * (who == 'violet')), 1, -.8, .8, ' at the board')
    S.rows(['ss', 'ss'], -5, top - 1)
    if palm:
        f, y = palm_at(palm, sh)
        S.rows(['s.', 'ss'], int(round(f)), int(round(y)) - 1)
    return S


def palm_at(palm, sh):
    return palm[0], sh + palm[1]


# ---- what happens. Column of each child's middle, where it looks, which row it walks on, by pose; the bread on its board: (what, baked)
A, NEXT = 40, 57                                                              # at the baker's side, and waiting in the doorway
GREEN = {0: (A, -1, 0), 5: (46, 1, 1), 6: (NEXT + 1, 1, 2), 7: (63, 1, 1), 8: (90, 1, 0), 29: (65, -1, 1), 30: (57, -1, 2), 31: (48, -1, 1)}
ORANGE = {0: (NEXT, -1, 0), 6: (46, -1, 2), 7: (46, -1, 0), 8: (A, -1, 0), 13: (46, 1, 1), 14: (NEXT + 1, 1, 2), 15: (63, 1, 1), 16: (90, 1, 0), 31: (65, -1, 2)}
VIOLET = {0: (90, 1, 0), 11: (64, -1, 1), 12: (NEXT, -1, 0), 14: (46, -1, 2), 15: (A, -1, 0), 20: (42, -1, 0), 26: (49, 1, 1), 27: (57, 1, 2), 28: (65, 1, 1), 29: (90, 1, 0)}
LOAD = {'green': {0: (2, 0), 1: (0, 0), 4: (2, 1), 20: (2, 0)}, 'orange': {0: (2, 0), 9: (0, 0), 12: (2, 1), 20: (2, 0)}, 'violet': {0: (3, 0), 16: (0, 0), 19: (2, 1)}}
WALK = {'green': GREEN, 'orange': ORANGE, 'violet': VIOLET}
IN, OUT_, LAID = -4, 2, -2                                                    # the paddle's tip: pushed in, drawn back to the mouth, and laid down on the sill when he turns away
#       what the baker does, where the paddle's tip is, what lies on it (what, baked)
DOES = {0: ('give', LAID, 0, 0), 1: ('work', OUT_, 2, 0), 2: ('deep', IN, 0, 0), 3: ('work', OUT_, 2, 1), 4: ('give', LAID, 0, 0), 5: ('look', LAID, 0, 0),
        7: ('give', LAID, 0, 0), 9: ('work', OUT_, 2, 0), 10: ('deep', IN, 0, 0), 11: ('work', OUT_, 2, 1), 12: ('give', LAID, 0, 0), 13: ('look', LAID, 0, 0),
        14: ('give', LAID, 0, 0), 16: ('work', OUT_, 3, 0), 17: ('deep', IN, 0, 0), 18: ('work', OUT_, 2, 1), 19: ('give', LAID, 0, 0), 20: ('look', LAID, 0, 0),
        21: ('deep', IN, 0, 0), 22: ('work', OUT_, 1, 1), 23: ('hand', LAID, 0, 0), 24: ('look', LAID, 0, 0), 27: ('work', OUT_, 0, 0), 30: ('look', LAID, 0, 0), 31: ('give', LAID, 0, 0)}
PALM = {0: None, 20: (7.3, .4), 25: (4.4, -.8), 27: None}                    # the smallest one's free hand: held out, then at the mouth
LAG = 1                                                                       # frame 0: the first bread goes in, and the next child waits in the doorway


def scene(p, art):
    q = (p + LAG) % BEATS
    u = LIFT[art]
    if art not in _STILL:
        _STILL[art] = Tones()
        room(_STILL[art], art, u)
    T = _STILL[art].copy()
    kind, tip, what, baked = at_pose(DOES, q)
    paddle(T, tip, u, what, DONE if baked else RAW)
    y = 0
    first = 'green' if q < 5 or q > 28 else 'orange' if q < 13 else 'violet'
    if kind == 'give':
        y = FOOT - TALL[first] + 1 - 4
    elif kind == 'hand':
        y = PALM_ROW
    order = sorted(WALK, key=lambda w: (at_pose(WALK[w], q)[1] < 0, w))       # those who leave walk behind the others
    for who in order:
        cx, d, step = at_pose(WALK[who], q)
        load, done = at_pose(LOAD[who], q)
        palm = at_pose(PALM, q) if who == 'violet' else None
        S = child(T, who, u, cx, d, BACK if d > 0 else FOOT, step, load, DONE if done else RAW, palm)
        if who == 'violet' and palm and 23 <= q <= 26:
            f, r = palm_at(palm, (BACK if d > 0 else FOOT) - TALL[who] + 1 + 6.6)
            tiny(T, S.cx + d * int(round(f)) - (d < 0), int(round(r)) - 1 - u, DONE, 1 if q == 26 else 2)
    baker(T, u, (kind, y), tip)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


PALM_ROW = 53.4
_STILL = {}
_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], "everyone's bread")


if __name__ == '__main__':
    skies = {'the oven wall': [(y, pk.shade('ma_ovenglow', s)) for y, s in ((0, .6), (12, 1.3), (25, 2.3))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
