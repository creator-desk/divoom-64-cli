"""hidden-sea-slab: a woman polishes a dusty slab with water, and a sea of fossil shells comes up out of the black stone; Morocco series, for 13 May 2028, on a 64x64 LED panel.

The picture. A dim workshop in Erfoud with one wide doorway in which the desert glares: pale sky, a long dune, bright sand. A big slab of black limestone, raw at the edge and with a corner chipped off, lies tilted toward us on two trestles. Behind it stands a woman of about 35 with her black hair in a knot, a long dusty blue shirt and a dark green rubber apron, bent over the stone with a yellow pad. A teal bucket stands on a block at her side, a pale curtain hangs at the post of the door.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The slab is dull grey with dust; whoever looks closely sees a trace of something in it. She dips the pad and lays it on the stone, and wherever the water goes the grey turns black and a shell stands in it: three short cones, then the big ribbed coil, a long cone in chambers that points up at the back edge, and at the far end a small coil and one more short cone. The water runs down the tilted face, uncovers what lies below her hand and drips from the edge. When the last shell is there she straightens up, rests both hands on the back edge and looks down at it, and the light of the doorway runs over the wet stone from one end to the other in broken glints, so that for a moment the shells seem to swim.

How the loop closes. The wind that lifts the curtain brings the desert in. She shuts her eyes; the wet stone dries from both ends, dust lies down on it, and the shells pale one after another, the big one last. No shell has moved. She turns to the bucket, dips the pad again and begins at the same end.

The face. The light text pair stands on the calm wall over the beam of the door, which is where a wall is darkest. Door, woman and slab are below it, the same size as on the art version, eight rows lower. The art version opens the doorway upward and shows the trestles and the lit floor.

Facts, each from a page that was read. Lizzadro Museum: the stone of the Erfoud area is black and brown, of the Devonian, 380 to 400 million years old, and holds orthoceras, ammonites and goniatites. Wikipedia on the Moroccan fossil trade: the straight shells lie in large numbers in black limestone and are polished together with the stone around them. Hidden Compass: big pieces of it are polished in Erfoud into table tops and sinks. UK Fossils: a straight shell of 6 to 9 cm and a polished coil of 13 cm from Erfoud. FossilEra: a coil and straight shells together on a stone of 18 cm from near Erfoud. Acta Palaeontologica Polonica (2022): coiled shells of the Tafilalt are mostly 1 to 2 cm across, the largest of its samples 5 cm. Bath Geological Society (1982): stone is rubbed by hand with plenty of water; wet, it gives some idea of the polish, dry again it looks dull. Hong Kong Observatory: wet sand looks darker because less of the light finds its way out again. OSHA and NIOSH, in a hazard alert: water on polishers and grinders keeps the stone dust down.

Sizes, at 16 px to the metre. The woman is 26 px, 1.63 m, seen from the hips up. The slab is 41 px long at the back and 49 in front, 2.6 to 3.1 m, a whole raw slab before it is cut: Flooring Clarity gives 2.7 to 3 m by 1.5 to 1.8 m for one. The big coil is 13 px across, the small one 7; the straight shells are 6 to 16 px long. In life they would be one to three pixels: they are enlarged six to ten times, because they are the picture.

Where it departs from them. Workshops use machines for most of this work; here the hand does it all. Wet stone dries in minutes, not in two seconds.

New here: `slab`, one face of stone whose wetness is a time for every pixel (`wet_time`, `dry_time`), so that shells never move; one big coil only, in the middle, with the pad resting on the back edge, because two round shells and a level cone made the slab a motorbike and her its rider; `FOSSILS` drawn by hand, each coil one tube with one open seam; `body`, `arm` with two bones of one length.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hidden-sea-slab'
FRAMES, SPEED = 48, 200
META = {"title": "The Sea in the Stone", "category": "creative",
        "description": "A stone workshop in Erfoud, Morocco, with the desert glaring in the doorway. The slab on the trestles is dull and grey with dust. She dips her pad, and wherever the water goes the stone turns black and a sea comes up out of it: a long shell in chambers, a small coil, a big ribbed one. For a moment the light runs over all of them. Then the wind brings the dust back in, and she dips her pad again. "
                       "#morocco #fossils #ammonite #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ma_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'ma_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ma_harboursky': pk.make_ramp(['#0C3A7E', '#1C62B0', '#4A98D6', '#92C8E8', '#D2EAF0', '#FCFEFA']),
    'ma_limewhite': pk.make_ramp(['#5A6E90', '#90A2B8', '#C4CED4', '#E6E8E0', '#F8F6EA', '#FFFFFA']),
    'ma_workshopdim': pk.make_ramp(['#14141E', '#2C2830', '#504644', '#84745E', '#C6B08A', '#F8ECD0']),
    'ma_doorglare': pk.make_ramp(['#A0643C', '#D09656', '#F0C47E', '#FCE2AC', '#FFF4D8', '#FFFFF8']),
    'ma_blackslab': pk.make_ramp(['#0A0C12', '#1C2028', '#363C46', '#626870', '#A2A6A6', '#EAEAE2']),
    'ma_fossilpale': pk.make_ramp(['#544840', '#8C7A66', '#C2AE8E', '#E4D6B6', '#F8F0DA', '#FFFEF6']),
    'ma_channelwater': pk.make_ramp(['#1C2830', '#365050', '#5C8080', '#96B8B8', '#D2E6DC', '#FCFFF6']),
    # ---- carried over through North Carolina's opener from earlier series, colours unchanged
    'ma_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'ma_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ma_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ma_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ma_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('ma_harboursky', 'ma_workshopdim',)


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

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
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


# ---- the plan, in the rows of the face version; the art version stands LIFT rows higher and shows the floor in front
LIFT = {False: 0, True: 8}
LINTEL = {False: 28, True: 8}                                                 # the first row of the opening
LEFT, RIGHT, HORIZON = 9, 48, 38                                              # the doorway's first and last column, and the row where the sand begins
BACK, FRONT = 43, 57                                                          # first and last row of the slab's face; its raw edge lies below


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r, r2=None):
    """The pixels within r of the line from a to b (r2: at its far end)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r + ((r if r2 is None else r2) - r) * t


# ---- the room and the doorway
WALL = {False: ((0, 12, 25, 31, 37, 48, 63), (1.6, 2.4, 3.4, 4.4, 4.8, 4.2, 3.6)), True: ((0, 10, 24, 34, 44, 63), (2.4, 3.4, 4.2, 4.2, 3.6, 3.2))}
WOOD = 'ma_darkwood'


def room(T, art, u):
    y = YY + u
    T.put(YY >= 0, 'ma_workshopdim', whole(np.interp(YY, *WALL[art]) + (.3 * (vn(XX / 9.0, YY / 1.3, 1.0, 3) - .5) if art else 0), 4))
    top, sill = LINTEL[art], BACK + 6 - u
    # daylight on the wall beside the opening
    for k, s in ((3, .3), (2, .6)):
        T.put(box(LEFT - k, max(top - 1, 28), RIGHT + k, sill), 'ma_workshopdim', whole(np.interp(YY, *WALL[art]) + s, 4))
    hole = box(LEFT, top, RIGHT, sill)
    T.put(hole, 'ma_harboursky', whole(np.interp(y, (HORIZON - 22, HORIZON - 10, HORIZON - 1), (6.0, 7.2, 8.6)), 4))
    # one long dune, its far side in shade, and the flat stony plain before it
    crest = HORIZON - np.interp(XX, (LEFT, 17, 25, 33, 40, RIGHT), (1.4, 3.2, 5.0, 3.2, 1.6, 1.0))
    dune = hole & (y >= np.round(crest))
    T.put(dune, 'ma_doorglare', 5.4)
    T.put(dune & (XX > 25 + .9 * (y - HORIZON + 5)), 'ma_doorglare', 3.6)
    T.put(hole & (y >= HORIZON), 'ma_doorglare', whole(6.4 + .8 * (vn(XX / 5.0, y / 1.1, 1.0, 9) - .5), 2))
    # the frame: a beam over it, a post on either side, the left one lit from outside
    T.put(box(LEFT - 3, top - 2, RIGHT + 3, top - 1), WOOD, 2.6)
    T.put(box(LEFT - 3, top - 1, RIGHT + 3, top - 1), WOOD, 1.6)
    T.put(box(LEFT - 2, top, LEFT - 1, sill), WOOD, 3.0)
    T.put(box(LEFT - 1, top, LEFT - 1, sill), WOOD, 5.6)
    T.put(box(RIGHT + 1, top, RIGHT + 2, sill), WOOD, 2.2)


# ---- the curtain at the right post: still, or blown into the room
HANG = {0: (0, 0, 0), 1: (2, 1, 0), 2: (5, 2, 1), 3: (8, 4, 1)}               # how far its front edge and its back edge are blown in at the hem, and by how many rows it lifts


def curtain(T, art, u, blow):
    top = LINTEL[art]
    n = BACK - u - top
    a, b, lift = HANG[blow]
    for j in range(n - lift):
        f = (j / (n - 1)) ** 1.5
        x0, x1 = int(round(RIGHT - 4 - a * f)), int(round(RIGHT - b * f))
        for x in range(x0, x1 + 1):
            k = (x - x0) / max(1, x1 - x0)
            T.dot(x, top + j, 'ma_limewhite', 4.0 if k < .2 else 2.0 if .35 < k < .55 or k > .95 else 3.0)


# ---- the slab. Its face is worked out as colours, because water and dust pass over stone and shells alike
def stone_mask():
    """The slab's face: wider in front, broken edges, the front right corner chipped off."""
    f = (YY - BACK) / (FRONT - BACK)
    a = 13 - 5 * f + .9 * (vn(YY / 2.2, 0 * YY, 1.0, 4) - .5) * 2
    b = 54 + 5 * f + .9 * (vn(YY / 1.9, 0 * YY, 1.0, 6) - .5) * 2
    on = (YY >= BACK) & (YY <= FRONT) & (XX >= np.round(a)) & (XX <= np.round(b))
    return on & ~((XX - 59) + (YY - FRONT) * .8 > -3.4)


MASK = stone_mask()
# The fossils: L shell, r a rib across the tube or a chamber wall across a cone; in a coil d is the one seam, which starts at the mouth
# and winds inward without closing, M the inner whorl, c its end. There is one big coil only, under her chest.
FOSSILS = ((('....LrLLr....',                                                   # the big coil in the middle of the slab, its mouth at the lower left
             '..LLLrLLrLL..',
             '.rLLLrLLrLLr.',
             '.LrLLdddLLrL.',
             'LLLrdMMMdrLLL',
             'LLLdMMMMMdLLL',
             'rrrdMMdcMdrrr',
             'LLLdMMdMMdLLL',
             'LLLdMMdddLLr.',
             'rrdLLLLLLLrL.',
             'LLdLLrLLrLL..',
             'LLdLLrLLr....',
             'rrr..........'), 27, 44),
           (('LL....',                                                          # the left end: three short cones, no two at one angle
             'LrL...',
             '.LLrL.',
             '..LrLL',
             '...LLL'), 15, 44),
           (('.......LL',
             '....LLLrL',
             '.LLLrrLL.',
             'LLLLLL...'), 11, 53),
           (('....L',
             '...LL',
             '...rL',
             '..LLL',
             '..rrL',
             '.LLLL',
             '.LrrL',
             '..LL.'), 20, 46),
           (('LL........',                                                      # the long cone, steep, its point up under the back edge
             '.LL.......',
             '.rrr......',
             '..LL......',
             '..rrr.....',
             '..LLLL....',
             '...LLL....',
             '...rrrr...',
             '....LLLL..',
             '....LLLLL.',
             '....rrrrr.',
             '.....LLLLL',
             '......LLLL'), 42, 45),
           (('..LrL..',                                                         # the small coil, high at the right
             '.LdddL.',
             'LdMMdLL',
             'rdMcdLr',
             'LLdMMML',
             '.rLdddd',
             '..LLrLL'), 48, 43),
           (('L.....',                                                          # and a cone that ends at the chipped corner
             '.LLr..',
             '.LLrLL',
             '..LrLL',
             '...LLL'), 51, 52))
SHELL = {'L': 6.6, 'M': 5.4, 'r': 3.8, 'c': 2.2, 'd': 1.6}


def shells():
    """The steps of all fossils on their ramp, -1 where there is stone."""
    s = np.full((N, N), -1.0)
    for rows, x0, y0 in FOSSILS:
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in SHELL and y0 + j < N and x0 + i < N:
                    s[y0 + j, x0 + i] = SHELL[ch]
    return s


SHELLS = shells()
#      the pad at work: pose, column, row
PADS = ((2, 15, 45), (3, 13, 47), (4, 16, 48), (5, 18, 45), (6, 21, 46), (8, 27, 45), (9, 30, 47), (10, 33, 45), (11, 36, 46), (12, 39, 48), (13, 41, 45), (14, 38, 46), (15, 42, 48), (16, 45, 46), (17, 48, 47), (18, 47, 45), (19, 49, 47))


def wet_time():
    """The pose at which each pixel is wet: under the pad at once, below it when the water has run down there."""
    t = np.full((N, N), 99.0)
    rag = 4.4 * (vn(XX / 3.1, YY / 2.2, 1.0, 15) - .5)
    for p, x, y in PADS:
        d = np.hypot((XX - x) / 1.25, YY - y)
        near = np.where(d <= 3.4, p, 99)
        run = np.where((YY > y) & (np.abs(XX - x) <= 3.2 + .32 * (YY - y) + rag), p + np.maximum(0, YY - y - 2) / 3.2 + .5 * np.abs(rag), 99)
        t = np.minimum(t, np.minimum(near, run))
    t = np.minimum(t, np.where(XX >= 48, 17.4 + (XX - 48) / 6.0 + .2 * np.abs(rag), 99))         # the last of it runs out to the right
    wander = 9 * (vn(YY / 1.6, XX / 30.0, 1.0, 17) - .5) * np.clip((YY - 47) / 4, 0, 1)               # running water has a ragged front
    return t[YY.astype(int), np.clip(np.round(XX + wander), 13 - 5 * (YY - BACK) / (FRONT - BACK), 54).astype(int)]


def dry_time():
    """The pose at which it begins to dry: from both ends inward, in patches, the big coil last."""
    far = np.clip(np.hypot((XX - 33) / 1.9, YY - 51) / 11, 0, 1)
    return 28.6 - 3.8 * far + 1.2 * (vn(XX / 4.0, YY / 2.6, 1.0, 19) - .5) * np.minimum(1, far * 2)


WET, DRY = wet_time(), dry_time()
DUSTY = 5.7


def slab(im, u, q, glint):
    on = shifted(MASK, 0, -u)
    w = np.clip((q + .99 - WET) / 2.0, 0, 1) * (1 - np.clip((q + .99 - DRY) / 3.0, 0, 1))
    w = np.round(w * 4) / 4
    grain = vn(XX / 3.4, YY / 1.5, 1.0, 11) - .5
    base = DUSTY + .8 * grain + .02 * (YY - BACK)
    wet = 2.4 + .5 * grain + .5 * (YY < BACK + 4)
    step = whole(base + (wet - base) * w, 4)
    col = colours('ma_blackslab', step)
    col = col + (np.array([196, 160, 112.0]) - col) * (.22 * (1 - w))[..., None]
    shell = SHELLS >= 0
    v = (.12 + .88 * w)[..., None]
    c = colours('ma_fossilpale', np.maximum(0, SHELLS))
    col = np.where(shell[..., None], col * (1 - v) + c * v, col)
    if glint is not None:                                                     # the light of the doorway runs over the wet stone
        d = XX + .5 * (YY - BACK) - glint
        dash = (np.floor(YY) % 2 == 0) & ((XX + 2 * YY) % 7 < 4)
        for lo, hi, k in ((-2, 0, .3), (0, 5, .85), (5, 7, .3)):
            band = (d >= lo) & (d < hi) & (w > .7) & (dash | shell)
            col = np.where(band[..., None], col + (np.array([206, 242, 246.0]) - col) * (k * (1 - .4 * shell))[..., None], col)
    out = np.zeros_like(im)
    out[:N - u or None] = np.round(col)[u:]
    im[on] = out[on]


def edge(T, u):
    """The slab's raw front edge, the trestles under it, the floor and the water that drips."""
    y = YY + u
    floor = y >= FRONT + 4
    T.put(floor, 'ma_workshopdim', whole(2.6 + .5 * (vn(XX / 5.0, y / 1.3, 1.0, 31) - .5) + .06 * (y - 61), 4))
    lit = floor & (XX > 15 - .7 * (y - FRONT)) & (XX < 47 + .7 * (y - FRONT)) & (y > FRONT + 4)
    T.put(lit, 'ma_workshopdim', whole(5.4 + .6 * (vn(XX / 5.0, y / 1.3, 1.0, 31) - .5) - .1 * (y - 61), 4))
    for x in (15, 49):
        T.put(box(x - 1, FRONT + 4 - u, x + 5, FRONT + 5 - u), WOOD, 4.6)
        for s in (-1, 1):
            T.put(along((x + 2 + 1.4 * s, FRONT + 6 - u), (x + 2 + 3.4 * s, FRONT + 13 - u), .8), WOOD, 3.4 - .4 * s)
    low = np.round(FRONT + 3 + .8 * (vn(XX / 3.0, 0 * XX, 1.0, 23) - .5) * 2)
    raw = (y > FRONT) & (y <= low) & (XX >= 8) & (XX <= 56)
    T.put(raw, 'ma_blackslab', whole(5.0 + 1.6 * (vn(XX / 1.8, y / 1.3, 1.0, 27) - .5) - .7 * (y - FRONT - 1), 2))


# ---- the bucket on a block at the left end
def bucket(T, u):
    T.put(box(0, 46 - u, 8, 60 - u), 'ma_workshopdim', whole(4.4 - .5 * (XX > 6) + .5 * (vn(XX / 3.0, YY / 2.0, 1.0, 41) - .5), 2))
    T.put(box(0, 46 - u, 8, 46 - u), 'ma_workshopdim', 5.8)
    T.sprite(['kkkkkkkk', 'cccccccd', '.ccccdd.', '.ccccdd.', '.cccddd.', '..cccd..'], 0, 45 - u, dict(k=('ma_cloth_teal', 5.6), c=('ma_cloth_teal', 3.6), d=('ma_cloth_teal', 2.4)))
    T.put(box(1, 40 - u, 6, 40 - u), 'ma_channelwater', 5.0)


# ---- the woman, drawn turned to the right; turned round, she is mirrored about her hips
SKIN = 'ma_skinchestnut'
C = dict(s=(SKIN, 5.0), t=(SKIN, 4.2), m=(SKIN, 4.3), e=('ma_hair', 0), h=('ma_hair', .7), H=('ma_hair', 2.2), c=('ma_denim', 4.4), l=('ma_denim', 6.2), d=('ma_denim', 2.8), f=('ma_denim', 5.2), a=('ma_mosswool', 2.0))
BONE = 5.4
HEAD = {'down': ['.kK..HHhh..',
                 'kkkHhhhhhh.',
                 'kkkhhhhhss.',
                 '.k.hhhssss.',
                 '...hhhsses.',
                 '....hssssss',
                 '....tssmms.',
                 '....tssss..'],
        'level': ['....HHhh..',
                  'kK.Hhhhhh.',
                  'kkkhhhhss.',
                  'kkkhhhsss.',
                  '.k.hhhses.',
                  '...hhsssss',
                  '....tsmms.',
                  '...ttsss..']}
ARMS = []


def arm(T, a, c, side, far):
    """A sleeve from shoulder a over the elbow to the wrist c: two bones of one length. side: 1 has the elbow to the right of the way from a to c."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * BONE:
        raise ValueError(f'the wrist at {c} is out of reach of {a}: {d:.2f} px for two bones of {BONE}')
    h = float(np.sqrt(max(0, BONE ** 2 - d * d / 4))) * side
    b = (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h
    ARMS.append(('far' if far else 'near', a, b, c))
    n, s = C['f' if far else 'l']
    on = along(a, b, 1.5, 1.3) | along(b, c, 1.3, 1.0)
    if not far:
        T.put(along(a, c, 1.2) | along(b, ((a[0] + c[0]) / 2, (a[1] + c[1]) / 2), 1.2), *C['d'])                                      # the crook of the arm
    T.put((shifted(on, 0, 1) | shifted(on, -1, 0)) & ~on & (T.name == T.index(n)), *C['d'])
    T.put(on, n, s)


def pose_of(hip, lean):
    """Where the two shoulders and the head are: lean in degrees from upright, before turning."""
    r = np.radians(lean)
    x, y = hip + 11.0 * np.sin(r), 47 - 11.0 * np.cos(r)
    return x, y


def turned(p, hip, way):
    return (p[0] if way > 0 else 2 * hip - p[0]), p[1]


def body(T, u, hip, lean, way):
    x, y = pose_of(hip, lean)
    S = Tones()
    S.put(along((hip, 49), (x - .8, y + 1.6), 4.3, 3.3), *C['c'])
    n = np.hypot(x - hip, y - 48)
    off = ((XX - hip) * (48 - y) + (YY - 48) * (x - hip)) / n                  # how far a pixel lies before the line of her back and hips
    S.put((S.step >= 0) & (off > 1.0) & (YY > y + 2.6), *C['a'])
    S.put((S.step >= 0) & (np.abs(off + (YY - y - 2.6) * .55 - .9) < .5) & (YY <= y + 2.6), *C['a'])     # its strap over the shoulder
    over(T, S, u, hip, way)


def head(T, u, hip, lean, way, look, shut):
    x, y = pose_of(hip, lean)
    S = Tones()
    rows = HEAD[look]
    k = dict(C, k=C['h'], K=C['H'], e=(SKIN, 2.6) if shut else C['e'])
    S.sprite(rows, int(round(x)) - 3 - (look == 'level'), int(round(y)) + (1 if look == 'down' else 0), k)
    over(T, S, u, hip, way)


def over(T, S, u, hip, way):
    """Lay a sheet over the picture, mirrored about the hips when she faces left."""
    ys, xs = np.nonzero(S.step >= 0)
    for y, x in zip(ys, xs):
        T.dot(x if way > 0 else 2 * hip - x, y - u, S.names[S.name[y, x]], S.step[y, x])


# ---- what happens, pose by pose
#      first pose: hips, lean, way, head
HER = {0: (22, 30, -1, 'down'), 1: (22, 18, -1, 'level'), 2: (24, 30, -1, 'down'), 7: (19, 22, 1, 'level'), 8: (20, 30, 1, 'down'), 10: (24, 32, 1, 'down'), 12: (28, 32, 1, 'down'), 15: (31, 34, 1, 'down'), 17: (34, 34, 1, 'down'),
       20: (33, 14, 1, 'down'), 21: (31, 4, 1, 'down'), 25: (31, 18, 1, 'level'), 27: (31, 16, -1, 'level'), 29: (27, 20, -1, 'level'), 30: (23, 18, -1, 'level'), 31: (21, 24, -1, 'level')}
#      where the pad is when it is not on the stone: column, row
PAD = {0: (7, 42), 1: (11, 42), 7: (24, 45), 20: (40, 42), 21: (37, 42), 25: (39, 44), 27: (20, 44), 29: (16, 43), 30: (10, 42), 31: (7, 42)}
GLINT = {20: 8, 21: 17, 22: 27, 23: 37, 24: 47, 25: 57}
BLOW = {25: 1, 26: 2, 27: 3, 29: 2, 30: 1, 31: 0}
#        column, first pose, poses: water that drips from the slab's front edge
DROPS = ((11, 5, 3), (23, 9, 3), (12, 12, 3), (30, 13, 3), (42, 16, 3), (26, 18, 3), (38, 21, 3), (45, 20, 3), (23, 23, 3))
LAG = 17


def arms_and_head(A, u, q):
    """What of her is in front of the stone at pose q: head, both arms, both hands and the pad."""
    hip, lean, way, look = at_pose(HER, q)
    x, y = pose_of(hip, lean)
    px, py = next(((a, b) for n, a, b in PADS if n == q), None) or at_pose(PAD, q)
    a = turned((x - .4, y + 1.8), hip, way)
    wrist = (px - 1.5 * way, py - 2.0)
    head(A, u, hip, lean, way, look, 26 <= q <= 28)
    arm(A, (a[0], a[1] - u), (wrist[0], wrist[1] - u), way, True)
    b = turned((x - 3.4, y + 1.4), hip, way)
    rest = turned((x - 4.2, BACK + 1.6), hip, way)
    arm(A, (b[0], b[1] - u), (rest[0], rest[1] - u), way, False)
    A.sprite(['ss.', 'sss'] if way > 0 else ['.ss', 'sss'], int(round(rest[0])) - 1, BACK + 3 - u, C)
    if q:
        A.sprite(['ss.', 'sss'] if way > 0 else ['.ss', 'sss'], px - 1, py - 1 - u, C)
        A.sprite(['wwww', 'dddd'], px - 1 - (way < 0), py + 1 - u, dict(w=('ma_cloth_yellow', 6.0), d=('ma_cloth_yellow', 4.0)))


def scene(p, art):
    q = (p + LAG) % BEATS
    u = LIFT[art]
    if art not in _STILL:
        _STILL[art] = Tones()
        room(_STILL[art], art, u)
    T = _STILL[art].copy()
    curtain(T, art, u, at_pose({0: 0, **BLOW}, q))
    bucket(T, u)
    body(T, u, *at_pose(HER, q)[:3])
    edge(T, u)
    im = np.zeros((N, N, 3))
    T.lay(im)
    slab(im, u, q, GLINT.get(q))
    A = Tones()
    for x, first, n in DROPS:
        if 0 <= q - first < n:
            A.put(box(x, FRONT + 3 + 2 * (q - first) - u, x, FRONT + 4 + 2 * (q - first) - u), 'ma_channelwater', 6.4)
    for x, y in ((33, 34), (21, 37), (41, 40), (12, 42), (28, 46), (56, 47), (18, 52), (35, 54), (54, 44), (26, 40), (59, 52), (8, 36)):
        if 25 <= q <= 28:                                                     # the dust the wind brings in, before it lies down
            k = q - 25
            on = box(x - 3 * k, y + k - u, x - 3 * k + 1 + x % 2, y + k - u)
            im[on] = np.round(im[on] * .6 + np.array([226, 190, 138.0]) * .4)
    arms_and_head(A, u, q)
    A.lay(im)
    return im


_STILL = {}
_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the sea in the stone')


if __name__ == '__main__':
    skies = {'the workshop wall': [(y, pk.shade('ma_workshopdim', s)) for y, s in ((0, 1.0), (12, 1.8), (25, 3.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
