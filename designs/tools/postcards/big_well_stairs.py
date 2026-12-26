"""big-well-stairs: one of the Kansas series, held for 15 June 2029. We lean over the rim of the great hand-dug well at Greensburg and look down: people in bright shirts go down a stair along the wall, and the one at the bottom waves at a reflection that waves back. For a 64x64 LED panel.

The picture. A wide round shaft of stone, seen at a slant from above its near edge. Courses of uneven blocks run round the wall, pale where the day falls in on the right, dark green elsewhere. One bright stair winds along the wall: level treads, the edge where one steps down to the next, a dark stringer and a thin copper-coloured rail on the open side. It comes in at the right, crosses the far wall, falls more steeply on the left, is gone behind the near rim and comes out again at the right as a few last steps and a landing over the water. The water is one flat green, well off the middle, with a soft streak of light. Seven people go down: a man with dark red hair and a teal shirt, a woman with brown hair, a white shirt and a pale blue skirt, somebody with auburn hair in coral, a fair child in orange, an old one with white hair and a blue shirt, one with red hair in green, and one in violet with a straw hat. The one in yellow stands on the landing. On the face only the lower turn is there, with five of them and yellow.

The story (48 frames at 200 ms). Yellow waves slowly at the water, and three frames later the yellow one in the water waves too. Yellow waves faster; the other hurries after. Yellow stops dead, to catch it out: the one in the water gives one wave too many and then holds very still as well. Now those on the stair stop, one after another, and look down, all but the old one, who goes on and is gone behind the near rim, and a greeting runs up the line: the one in green waves with the arm on the wall side, the one in the straw hat takes over, then the child in orange, and in the art version the man in teal on the upper turn. Never more than two have an arm up, and those in coral and white only stop and look. Yellow looks up and waves back once, slowly, and the one in the water does the same, late. Then everybody walks on, and yellow and the water are still. A wave is a forearm that points up and swings by one column.

How the loop closes. Every walker goes twenty treads in a loop and stands still for eight frames, the old one out of sight on the last tread. Twenty treads are one whole turn as we see it, so whoever has gone behind the near rim is out of sight when the same shirt comes in again at the top of the turn. That it is the same seven people who go round and round is the licence of the loop. Yellow and the water stand still in the last frames and in the first one the arm goes up again.

The face. The far wall in shade carries the light text pair; its joints differ from the stones by a quarter of a step there. One turn of the stair runs below row 28, and only the first ones to come in, to the right of column 54, stand higher. The art version steps back: the far rim, the grass round it and a second turn above the first are in the picture.

Facts, each from a page or form that was read. National Register of Historic Places, nomination form for the Greensburg Well (1972): 109 feet deep, 32 feet in diameter, lined with a casing of native stone, usually about 25 feet of water in it; the first stair was a circular one of wood built against the wall and carried by railroad irons cemented into it; a later steel one went back and forth down the middle to a platform just above the water; one of the largest in the world. Kansas Geological Survey, page on the geology of Kiowa County: dug entirely by hand, begun in 1887 and finished in 1888; the stone came from quarries about 12 miles south, along the Medicine Lodge River, and was put together a little at a time on a round wooden platform that was lowered as the digging went on; the town drank from it until 1932. Public radio station KMUW: today a new spiral stair of 84 steps goes down, with platforms to look and to rest on. Architect magazine: that stair is of steel and stands beside the old stone wall.

Sizes. 32 feet are 9.8 m and 109 feet 33 m; with 25 feet of water about 25.6 m of wall stay dry. The rim is 82 px wide in the art version, or 8.4 px to the metre there, and the water 38 px, or 3.9 px to the metre: from 10 m above the rim it would look 23 px wide, so it is drawn nearer than it lies. The people are 8 rows high, yellow too, and the child 7: from this steep a view a grown-up would be 6 to 7 rows at the top and 3 at the bottom, so those farther down are larger than life by about two. A tread is 2 to 4 px long, up to half a metre, and a turn has twenty of them, 15 to 17 in view.

Where it departs from life. The well lies open to the sky with grass round it; today it is under a roof. The water is near its usual height but far nearer to the eye. A mirror does not come late and does not make a wave of its own, and the one in the water is a row shorter than yellow, with hands as yellow as the sleeves, so that the late wave can be seen. From here others on the stair would not be seen in the water, and they are not. Nobody is a real person, and there is no lettering.

Set here for the series: `Shaft`, a view into a round shaft from rim, near rim and water, with angle and depth for every pixel; `turn`, a stair of level treads as a list of lengths and drops; `stance`, a walker who puts one foot on the next tread and brings the other after it, with legs of one length; `mirror`, a late reflection, with 40 to 50 % of the water mixed into every tone.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'big-well-stairs'
FRAMES, SPEED = 48, 200
META = {"title": "Down and Round", "category": "creative",
        "description": "Lean over the rim and look down. The great hand-dug well at Greensburg, Kansas, is a wide round shaft of stone, and a bright stair winds along its wall to green water. People in bright shirts go down one behind another. One in yellow has reached the bottom and waves, and a yellow somebody in the water waves back, a moment late. Then yellow stops all at once, and the somebody in the water waves once too often. "
                       "#kansas #greensburg #well #stairs #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ks_shortgrass': pk.make_ramp(['#1E4A38', '#3C7242', '#6A9C48', '#9CC25C', '#CCDE8C', '#F6F8D0']),
    'ks_wellshaft': pk.make_ramp(['#0A2A2C', '#1C5448', '#4C7C60', '#94A080', '#D0C8A4', '#FCF6DE']),
    # ---- carried over through Greece's opener from earlier series, colours unchanged
    'ks_shallows': pk.make_ramp(['#0C3C44', '#14706A', '#34A488', '#80CEA4', '#CCEAC8', '#FAFEEC']),
    'ks_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'ks_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'ks_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ks_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ks_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'ks_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'ks_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'ks_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'ks_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ks_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'ks_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'ks_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ks_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ks_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ks_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ks_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ks_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'ks_copper': pk.make_ramp(['#2A1420', '#64281E', '#A44C28', '#D67C40', '#F4B478', '#FFECCC']),
    'ks_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'ks_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('ks_wellshaft',)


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

    def lift(self, on, by):
        """Raise what is painted under the mask `on` by `by` steps of its own ramp (a light falling on it, or a shadow when negative)."""
        m = on & (self.step >= 0)
        self.step[m] = np.clip(self.step + np.broadcast_to(by, (N, N)), 0, 10)[m]

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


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


def at_pose(table, p):
    """The state in force at pose p: the last entry of the table at or before it."""
    return [v for k, v in table if k <= p][-1]


# ---- the shaft: level rings that shrink from the rim (u = 1) to the water (u = 0) and slide away from under us, because we look in at a slant
STONE, WATER, RAIL = 'ks_wellshaft', 'ks_shallows', 'ks_copper'
NEARNESS = .42


class Shaft:
    """One view into the well: rim, near rim (where it is cut off below us) and water as (centre x, centre y, half width, half height); u is where a ring stands between them, d its depth, 0 at the rim and 1 at the water."""

    def __init__(self, rim, near, water, turns, landing):
        self.rim, self.water = np.array(rim, float), np.array(water, float)
        self.turns, self.landing = turns, landing
        cx, cy, rx, ry = self.rim
        seen = ((XX + .5 - cx) / rx) ** 2 + ((YY + .5 - cy) / ry) ** 2 <= 1
        self.out = np.where(YY > 36, ((XX + .5 - near[0]) / near[2]) ** 2 + ((YY + .5 - near[1]) / near[3]) ** 2 > 1, ~seen)
        self.u = np.full((N, N), 1.0)
        for u in np.linspace(1, 0, 600):                                        # the eye goes down through ring after ring until it meets the wall
            cx, cy, rx, ry = self.water + (self.rim - self.water) * u
            seen &= ((XX + .5 - cx) / rx) ** 2 + ((YY + .5 - cy) / ry) ** 2 <= 1
            self.u[seen] = u
        cx, cy, rx, ry = [w + (r - w) * self.u for w, r in zip(self.water, self.rim)]
        self.th = np.degrees(np.arctan2(-(YY + .5 - cy) / ry, (XX + .5 - cx) / rx)) % 360
        a = NEARNESS
        self.d = 1 / (self.u * (1 / a - 1 / (a + 1)) + 1 / (a + 1)) - a
        self.wet = self.u <= .001


def turn(x, y, deep, steps):
    """The treads of one turn from the top down, each (left column, row, length, depth in rows): steps is a list of (length, drop to the next one)."""
    out = []
    for w, drop in steps:
        out.append((x, y, w, deep))
        x, y = x - w, y + drop
    # x above is the right hand end: shift every tread to its left column
    return [(a - w + 1, b, w, h) for a, b, w, h in out]


LOWER = [(4, 0), (4, 0), (4, 1), (4, 0), (4, 1), (4, 1), (4, 1), (4, 1), (3, 1), (3, 2), (3, 2), (3, 2), (3, 2), (3, 2), (3, 2), (3, 2), (3, 2), (2, 2), (2, 2), (2, 2)]
UPPER = [(4, 0), (4, 0), (4, 0), (4, 0), (4, 1), (4, 0), (4, 1), (4, 1), (4, 1), (4, 1), (4, 1), (4, 1), (4, 2), (3, 2), (3, 2), (3, 2), (3, 2), (3, 2), (3, 2), (3, 2)]
FACE = Shaft((33, 20, 41, 43), (33, 20, 41, 43), (39, 58, 19, 9), (turn(68, 34, 3, LOWER),), (41, 51, 10))
ART = Shaft((32, 34, 41, 33), (33, 21, 41, 43), (40, 58, 19, 9), (turn(68, 11, 4, UPPER), turn(68, 34, 3, LOWER)), (42, 51, 10))
TREADS = 20                                                                     # as many treads on every turn as a walker goes in one loop


def wall(T, S, art):
    d, th = S.d, S.th
    wave = .012 * np.sin(np.radians(th * 3 + 40)) + .02 * (vn(th / 14, d * 30, 1.0, 5) - .5)
    k = (d + wave) * 12
    course, frac = np.floor(k), k - np.floor(k)
    off = th + 40 * _hash(course, 0, 2)
    size = 15 + 9 * _hash(course, 1, 3)
    block, along = np.floor(off / size), off % size
    tone = _hash(course, block, 9) - .5
    # daylight falls in from the upper left and lies on the right hand wall
    edge = 60 - 62 * d + 7 * np.sin(d * 9)
    dth = (th + 90) % 360 - 90
    lit = np.clip((edge - dth) / 9, 0, 1) * np.clip((dth + 80) / 20, 0, 1) * np.clip((.8 - d) / .25, 0, 1)
    dark = np.interp(d, (0, .35, .7, 1), (3.6, 3.0, 2.2, 1.7)) if art else np.interp(YY, (0, 25, 31, 40, 64), (1.4, 1.1, 1.9, 2.5, 1.9))
    if art:
        lit = lit * np.interp(YY, (12, 16, 20, 27, 35, 40), (.5, 1, 1, .7, .7, 1))   # shade right under the rim, and of the upper turn on the wall below it
    s = dark + 3.6 * lit
    calm = (not art) * (YY < 28) * (XX > 9) * (XX < 55)
    s = s + tone * np.where(calm, .5, 1.5 - .9 * d)
    joint = (frac < .2) & (_hash(course, np.floor(th / 13), 4) > .25) | (along < 1.6) & (_hash(course, block, 6) > .5) & (d < .7)
    joint &= ~box(40, 42, 47, 47)                                               # no dark joint for a hat over the head of the one in yellow
    lip = (frac > .2) & (frac < .42) & (_hash(course, block, 7) > .55)
    s = s - joint * np.where(calm, .25, 1.2 - .7 * d) + lip * np.where(calm, .2, .8 - .6 * d)
    T.put(~S.out, STONE, np.clip(s, .3, 8.4))


def water(T, S, art):
    cx, cy, rx, ry = S.water
    v = (YY + .5 - cy) / ry
    s = 3.0 + .5 * (v < -.6) + .5 * (v > .15)
    s = np.where((YY == 54) & (XX >= 26) & (XX < 32) | (YY == 55) & (XX >= 29) & (XX < 38), 4.2, s)
    T.put(S.wet, WATER, s)


def steep(treads, y0):
    """Whether the tread on row y0 lies two rows above the next one."""
    return any(b[1] - a[1] == 2 for a, b in zip(treads, treads[1:]) if a[1] == y0)


def stair(T, S, art):
    """Every turn from the lowest tread up: level light bars, the edge where one steps down to the next, a dark stringer and one thin rail on the open side."""
    x, y, w = S.landing
    low = [(x + w + 3 * i, y, 3, 2) for i in range(3, -1, -1)]
    for treads, first in ((low, None), *((t, 0) for t in S.turns[::-1])):
        for x0, y0, n, h in treads[::-1]:
            for dy, name, v in ((h, STONE, .6), (h + 1, STONE, 1.2), (h + 2, RAIL, 4.4), (h + 3, RAIL, 4.4)):
                if first is not None and dy < h + 3 or dy == h:
                    T.put(box(x0, y0 + dy, x0 + n - 1, y0 + dy), name, v)
                elif first is not None and steep(treads, y0):                   # where the stair falls by two rows a tread the rail is joined up
                    T.dot(x0, y0 + dy, name, v)
        for x0, y0, n, h in treads[::-1]:
            lit = np.interp(y0, (11, 52), (8.6, 7.0)) + .5 * (x0 > 50) * (y0 < 40)
            T.put(box(x0, y0, x0 + n - 1, y0 + h - 1), STONE, lit)
            T.put(box(x0, y0, x0, y0 + h - 1), STONE, lit - 2.6)
    T.put(box(x, y + 2, x + w - 1, y + 2), STONE, .6)
    T.put(box(x, y, x + w - 1, y + 1), STONE, 7.6)


def rims(T, S, near):
    """The coping and the grass round it; the near part is painted last, over whoever goes behind it."""
    side = S.out & ((YY > 36) == near)
    T.put(side, 'ks_shortgrass', 3 + (vn(XX, YY, 2, 3) > .5) - 1.6 * ((XX > 60) & (YY == 8)))      # one darker tuft where people come in, so that no head blinks against it
    ring = np.zeros((N, N), bool)
    for d, ax in ((2, 0), (-2, 0), (2, 1), (-2, 1)):
        ring |= shifted(~S.out, d * ax, d * (1 - ax))
    T.put(side & ring, STONE, np.where((XX > 54) & (YY < 12), 7.3, 7.6))


# ---- the people. Every one is drawn on the tread they stand on: both legs are LEG pixels from hip to sole and every arm ARM pixels from the shoulder in every pose
LEG, ARM = 4, 4


def who(skin, tone, hair, shirt, legs, small=False, hat=None):
    return {'s': ('ks_skin' + skin, tone), 'h': hair, 't': shirt, 'b': legs, 'small': small, 'hat': hat}


CORAL = who('chestnut', 6, ('ks_ginger', 3.4), ('ks_coral', 5.3), ('ks_denim', 5.1))
WHITE = who('coffee', 5.8, ('ks_hair', 9.2), ('ks_shirtblue', 2.5), ('ks_denim', 2.4))
CHILD = who('light', 4.6, ('ks_straw', 6.6), ('ks_tangerine', 5.8), ('ks_shirtblue', 4.7), small=True)
GREEN = who('olive', 4.9, ('ks_ginger', 5.4), ('ks_paint_green', 8), ('ks_denim', 7.4))
HATTED = who('chestnut', 4.6, ('ks_hair', 1.2), ('ks_cloth_plum', 4.7), ('ks_dog', 2), hat=('ks_straw', 7))
CREAM = who('wheat', 6.2, ('ks_hair', 5.5), ('ks_cloth_white', 6.7), ('ks_shirtblue', 5.8))
TEAL = who('light', 5.5, ('ks_ginger', 2.5), ('ks_cloth_teal', 4.1), ('ks_dog', 1.6))
#         who, on which turn, the tread at frame 0, the frame at which they stop: odd and even, so that not all step at once. The old one in white hair
#         goes on down and waits on the last tread, out of sight behind the near rim
BELOW = ((CORAL, 13, 24), (CHILD, 9, 27), (WHITE, 5, 28), (GREEN, 1, 25), (HATTED, 17, 27))
LINE = {False: tuple((w, 0, i, f) for w, i, f in BELOW), True: ((TEAL, 0, 8, 30), (CREAM, 0, 0, 31), *((w, 1, i, f) for w, i, f in BELOW))}
STOP = FRAMES - 2 * TREADS                                                      # eight frames of standing still for everybody; the other forty are twenty treads


def where(k, first, stop):
    """The tread of somebody at frame k, whether they are on the way to the next one, and how long they have been standing (-1: walking)."""
    t = (k - stop) % FRAMES
    done = 0 if t < STOP else (t - STOP) // 2
    at0 = 0 if (-stop) % FRAMES < STOP else ((-stop) % FRAMES - STOP) // 2
    return (first + done - at0) % TREADS, t >= STOP and (t - STOP) % 2 == 1, t if t < STOP else -1


def path(a, c, n, across=False):
    """n pixels from a to c, each sharing an edge with the next: down first, or across first. The build stops when c is not n - 1 steps away."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    if abs(dx) + abs(dy) != n - 1:
        raise ValueError(f'{n} pixels do not go from {a} to {c}')
    sx, sy = np.sign(dx), np.sign(dy)
    side = [(sx, 0)] * abs(dx)
    down = [(0, sy)] * abs(dy)
    out = [a]
    for m in (side + down if across else down + side):
        out.append((out[-1][0] + m[0], out[-1][1] + m[1]))
    return out


def soles(tread):
    x, y, w, h = tread
    return x + (w > 2), y + h - 2


def stance(S, k, person):
    """Row of the hips, first column of the trunk, and the two feet (the one behind first) of a walker at frame k."""
    _, on, first, stop = person
    i, stride, still = where(k, first, stop)
    X, Y = soles(S.turns[on][i])
    if not stride:
        return Y - LEG + 1 + bool(person[0]['hat']), X - 1, (X + 1, Y), (X, Y), i, still       # the one in the hat goes with bent knees, so that the brim does not bob
    x, y = soles(S.turns[on][(i + 1) % TREADS])
    if i == TREADS - 1:                                                         # nobody sees this step: it is hidden by the rim or lies beside the panel
        return Y - LEG + 1, X - 1, (X + 1, Y), (X, Y), i, still
    a, b = (x + 1, y), (X, Y)
    best = None
    for h in range(Y - LEG + 1, y):
        for t in range(x - 1, X + 1):
            for p in range(t, t + 3):
                for q in range(t, t + 3):
                    if abs(a[0] - p) + a[1] - h == LEG - 1 and abs(b[0] - q) + b[1] - h == LEG - 1 and b[1] > h:
                        c = abs(t + 1 - (a[0] + b[0]) / 2) + .3 * (p == q)
                        if best is None or c < best[0]:
                            best = (c, h, t)
    if best is None:
        raise ValueError(f'no step from tread {i} with legs of {LEG} pixels')
    return best[1], best[2], a, b, i, still


def leg(T, k, h, t, foot, far):
    p = [q for q in range(t, t + 3) if abs(foot[0] - q) + foot[1] - h == LEG - 1]
    q = min(p, key=lambda q: abs(q - foot[0]))
    way = path((q, h), foot, LEG, across=True)
    name, v = k['b']
    for x, y in way[1:-1]:
        T.dot(x, y, name, v - .5 * far)
    T.dot(*foot, 'ks_dog', 1.2 + .8 * far)


# from the shoulder to the hand. A lifted forearm always points up and a hanging one down, a hand never lies level with its elbow
HANG, SWING = ((0, 0), (0, 1), (0, 2), (0, 3)), ((0, 0), (0, 1), (1, 2), (1, 3))
UP, LEAN = ((0, 0), (1, -1), (1, -2), (1, -3)), ((0, 0), (1, -1), (2, -2), (2, -3))


def arm(T, k, x, y, to, way=1):
    """An arm of ARM pixels from the shoulder: sleeve first, then skin, the hand last; way -1 is the arm on the other side."""
    sleeve = 1 if k is TEAL and to in (UP, LEAN) else 2                         # rolled up: a dark one would blink against the coping
    for j, (a, b) in enumerate(to):
        T.dot(x + way * a, y + b, *((k['t'][0], k['t'][1] - (.2 if k in (CHILD, GREEN) else .8)) if j < sleeve else k['s']))


def bust(T, look, t, y0, to, wall=None):
    """Head, shirt and near arm of a walker, and the arm on the wall side when it is up; trunk from column t, shoulders on row y0: hair from above, the edge of the face toward the way they go."""
    T.put(box(t, y0, t + 2, y0 + 1), *look['t'])
    T.put(box(t, y0 - 2, t + 2, y0 - 1), *look['h'])
    T.put(box(t, y0 - 1, t + 1, y0 - 1), *look['s'])
    if look['hat']:
        T.put(box(t - 1, y0 - 2, t + 3, y0 - 2), *look['hat'])
        T.put(box(t, y0 - 3, t + 2, y0 - 3), look['hat'][0], look['hat'][1] + 1)
        T.dot(t + 2, y0 - 1, look['s'][0], look['s'][1] - .8)                   # the ear and the neck under the brim: the hat hides the hair
    arm(T, look, t + 3, y0, to)
    if wall:
        arm(T, look, t - 1, y0, wall, -1)


def walker(T, S, k, person):
    look, on, first, stop = person
    h, t, a, b, i, still = stance(S, k, person)
    y0 = h - 2 + look['small']                                                  # the shoulders; a child's shirt is a row shorter
    X, Y = max(a[0], b[0]), max(a[1], b[1])
    T.lift(box(X + 1, Y - 1, X + 2, Y) & T.isa(STONE) & (T.step > 5), -1.6)     # the shadow on the tread
    leg(T, look, h, t, a, True)
    leg(T, look, h, t, b, False)
    if not look['small']:
        T.put(box(t, h, t + 2, h), *look['b'])
    up, side = greeting(look, k)
    rest = HANG if a[1] == b[1] else SWING
    bust(T, look, t, y0, up if side == 'open' else rest, up if side == 'wall' else None)


# who on the stair waves, from which frame, with which arm: from the bottom up, one takes over from the other, never more than two at once
GREET = ((GREEN, 26, 'wall'), (HATTED, 29, 'open'), (CHILD, 31, 'open'), (TEAL, 34, 'open'))


def greeting(look, k):
    """The lifted arm of a walker at frame k and its side: two frames upright, two leaning out."""
    for one, first, side in GREET:
        if one is look and first <= k < first + 4:
            return UP if k < first + 2 else LEAN, side
    return None, None


# the one in yellow, and what the water shows of it LATE frames later; at the second round of waving the water does not notice in time that yellow has stopped
YELLOW = who('olive', 5, ('ks_hair', 2), ('ks_cloth_yellow', 6.4), ('ks_boatblue', 3.4))
LATE = 3
HANDS = {'up': ((0, 0), (0, -1), (0, -2), (0, -3)), 'lean': UP, 'down': HANG}
WAVES = [(0, 'up'), (3, 'lean'), (6, 'up'), (9, 'down'), (12, 'up'), (14, 'lean'), (16, 'up'), (18, 'lean'), (20, 'down')]
BACK = [(33, 'up'), (36, 'lean'), (39, 'down')]                                 # one slow wave up to those on the stair
LOOKS_UP = 30, 41
ANSWER = [(0, 'down')] + [(k + LATE, s) for k, s in WAVES[:-1]] + [(23, 'up'), (25, 'lean'), (27, 'down')] + [(k + LATE, s) for k, s in BACK]


def yellow(S, state, p, short=0):
    """The one at the bottom, painted alone, on two legs with a gap between them; short takes a row from the shirt."""
    x, y = S.landing[0] + 2, S.landing[1] + 1
    k, T = YELLOW, Tones()
    for i in (0, 2):
        T.put(box(x + i, y - 2, x + i, y - 1), *k['b'])
        T.dot(x + i, y, 'ks_dog', 1.2)
    h = y - 5 + short                                                           # the shoulders
    T.put(box(x, h, x + 2, y - 3), *k['t'])
    c = x - (state != 'down')                                                   # the head leans away from the lifted arm
    T.put(box(c, h - 2, c + 2, h - 1), *k['h'])
    T.put(box(c, h - 1, c + 1, h - 1), *k['s'])
    if LOOKS_UP[0] <= p < LOOKS_UP[1]:
        T.dot(c, h - 2, *k['s'])                                                # the face turned up toward the stair
    if short:                                                                   # in the water the hands are as yellow as the sleeves, or nobody would see them
        k = {**k, 't': (k['t'][0], k['t'][1] + .2), 's': (k['t'][0], k['t'][1] + .2)}
    arm(T, k, x - 1, h, HANDS['down'])
    arm(T, k, x + 3, h + short * (state != 'down'), HANDS[state])
    return T


# sRGB to OKLab and back
TO_LMS = np.array([[.41222147, .53633254, .05144599], [.2119035, .6806995, .10739696], [.08830246, .28171884, .6299787]])
TO_LAB = np.array([[.21045426, .7936178, -.00407205], [1.9779985, -2.4285922, .4505937], [.02590404, .7827718, -.8086758]])


def blend(a, b, t):
    """The colour a, t of the way to b in OKLab."""
    lin = [np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4) for c in (np.asarray(a) / 255, np.asarray(b) / 255)]
    p, q = (TO_LAB @ np.cbrt(TO_LMS @ c) for c in lin)
    c = np.clip(np.linalg.inv(TO_LMS) @ (np.linalg.inv(TO_LAB) @ (p + (q - p) * t)) ** 3, 0, 1)
    return 255 * np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)


# how much of the water shows through what: least through the shirt and the arms, most through face, hair and shoes
THROUGH = {'ks_cloth_yellow': .4, 'ks_boatblue': .45}


def mirror(im, S, p, wet):
    """Yellow upside down under the landing, late, and thin: nearly half of every tone is the water behind it."""
    M = yellow(S, at_pose(ANSWER, p), p - LATE, short=1)                        # a row shorter, so that the near rim does not cut off head and hand
    base = S.landing[1] + 2
    for j, i in np.argwhere(M.step >= 0):
        y = 2 * base - j
        if y < N and wet[y, i]:
            name = M.names[M.name[j, i]]
            tone = .8 * colours(name, np.array(max(M.step[j, i] - .5, 0))) + .2 * im[y, i]
            im[y, i] = blend(tone, im[y, i], THROUGH.get(name, .5))


PAUSE = range(24, 39)                                                           # while the others stand, nobody is left as a scrap at the near rim


def scene(p, art):
    S = ART if art else FACE
    T = Tones()
    wall(T, S, art)
    water(T, S, art)
    rims(T, S, False)
    stair(T, S, art)
    wet = T.isa(WATER)
    rim = Tones()
    rims(rim, S, True)
    near = rim.step >= 0
    for person in LINE[bool(art)]:
        name, step = T.name.copy(), T.step.copy()
        walker(T, S, p, person)
        if p in PAUSE and (((T.name != name) | (T.step != step)) & ~near).sum() < 4:
            T.name, T.step = name, step
    rims(T, S, True)
    wet &= T.isa(WATER)
    im = np.zeros((N, N, 3))
    T.lay(im)
    mirror(im, S, p, wet)
    yellow(S, at_pose(WAVES + BACK, p), p).lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(scene(p, art), 0, 255).round() for p in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'down and round')


if __name__ == '__main__':
    skies = {'the wall in shade': [(y, pk.shade(STONE, s)) for y, s in ((0, 1.4), (24, 1.1))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
