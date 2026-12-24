"""piglets-straw: a dozen piglets, a sow asleep and something that burrows under the straw; Iowa, for 9 February 2028, on a 64x64 LED panel.

The picture. A big barn seen from low down in the straw. One tin lamp hangs high from the roof and lights a brown wall of upright boards and gold straw as deep as a piglet. A big pink sow lies in it asleep and breathes slowly. The upper half of the door stands open on blue dusk, a far windbreak and a few slow flakes; the lower half is shut and has snow along its top.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A bump runs under the straw like a wave, and a curly tail sticks out of its top. A spotted piglet gallops after it. The bump passes under a black piglet with a pale saddle, throws it in the air and rolls it over; it lands deep, and the spotted one gallops by over its head. Then it comes up right under the sow's chin: the smallest of them all, with straw on its head. The sow opens one eye, looks, shuts it again and sighs, and her breath blows straw over everyone in front of her. Four heaps, four crooked tails. Then one of the tails sets off.

The twelve: the burrower, the spotted one, the black one with the saddle, three asleep in front of the sow (one flat out, one with its chin on that one's back, one on its side), one that watches by the door, one that digs with only its rump in the air, one that looks over the sow's back, and three that come up at the front edge. Seven to ten are in sight at once, several of them only in part.

How the loop closes. The bump runs one ring through the straw, and the spotted one the same ring behind it. The last heap to be seen moving is the first bump of the next round, and all the others are back in their places by then, in view.

The face. The barn stands three rows lower and its door fifteen, the lamp hangs at the left edge, and clock and date stand on plain dark boards with the light text pair. Nothing changes at x 10-54 above row 28. The tale is the same in both versions.

Facts. The state university's extension service and its pork centre describe cornstalks and the straw of small grain as the usual bedding for pigs, deep-bedded rooms and hoop barns where sows and litters live in groups, and winter litters in such a barn at a demonstration farm near Newell, Iowa. Sows and litters are put together when the young are about ten days old. The same service warns of heat lamps over loose straw: the lamp here is an ordinary bulb, high up and well away from it. Journals on animals and on farm science give a new piglet as about 28 cm long; Ireland's farm advisory service gives the room a lying sow takes as 2.2 m by 0.9 m. Saddled black pigs and spotted ones are both old farm breeds of the Middle West; that is general knowledge.

Sizes. About 22 px to the metre at the sow, who is 38 px or 1.7 m from rump to snout with her hind end just at the edge. The piglets at the back are 11 px long and those in front 14 to 15, which nearness explains in part: they are about 1.3 to 1.6 times life size, or they would have no faces.

Where it departs from them. The colours of three breeds are mixed. A real piglet could not run a whole ring under straw, nor could a sigh bury four. Straw does not flow like water. The lower door is plain, with one slanted brace.

Made here: the ramps ia_oldboards and ia_sow; `barn`, `door`, `lamp`, `stalks`, `Stage` (hills that lift the straw, painted from the back row to the front), `sow`, `piglet` with the sheets BIG and SMALL, `asleep` with the sheet NAPS and the coats KINDS, `mound`, `buried`, `tail`, `straws`, `sigh`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'piglets-straw'
FRAMES, SPEED = 48, 200
META = {"title": "Piglets in the Straw", "category": "nature",
        "description": "A lamplit Iowa barn on a snowy evening: a big pink sow sleeps in deep gold straw while her piglets chase something that burrows underneath, only a curly tail showing. It comes up under her chin, she sighs, and the straw buries them all. "
                       "#piglets #iowa #pixelart"}
# the series' light text pair, here on dark barn boards
TEXT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- made for this design
    'ia_oldboards': pk.make_ramp(['#171430', '#35283F', '#5E4148', '#93684F', '#C6965F', '#F2D298']),
    'ia_sow': pk.make_ramp(['#4E2440', '#8E4C62', '#C87E82', '#EAAA9E', '#F8D2BE', '#FFF2E2']),
    # ---- from the opener of the series
    'ia_moonsnow': pk.make_ramp(['#0E1A44', '#20366E', '#3E5C98', '#7090BE', '#B0C0D4', '#F6EACE']),
    'ia_barncat': pk.make_ramp(['#0A0A16', '#1C1A2A', '#38324A', '#6A6072', '#AEA09A', '#F2E6D0']),
    'ia_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
    'ia_piglet': pk.make_ramp(['#5A2C40', '#96566A', '#CC8A8C', '#ECB6A8', '#FADACA', '#FFF4EA']),
    # ---- from Wisconsin (wi_*) and through it from earlier series, unchanged
    'ia_bluedusk': pk.make_ramp(['#0E1A42', '#1E3468', '#3C5A92', '#6E86B4', '#AFB8CC', '#F2DEC2']),
    'ia_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'ia_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'ia_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
})
# drawn in quarter steps
FINE = ('ia_oldboards', 'ia_moonsnow', 'ia_bluedusk',)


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


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version, in rows: the stage (sow, straw, piglets) is painted for the art and stands `down` rows lower on the face; door: first and last row of its open half
PLAN = {True: dict(down=0, back=38, door=(13, 24), lamp=(25, 8), eave=21),
        False: dict(down=3, back=41, door=(28, 35), lamp=(5, 13), eave=12)}
DOOR = (43, 57)                                                               # the door's columns inside its frame


def at_pose(table, p):
    """The last entry of a table at or before a pose."""
    return table[max(q for q in table if q <= p)]


# ---- the barn
def gable(art, k):
    """The outline of a barn cut across, seen from low down in its middle; k = 1 is the end wall, larger k lie nearer to us."""
    e = PLAN[art]['eave']
    h = 37 + PLAN[art]['down']
    pts = [(5, 70), (5, e), (15, e - 17), (32, e - 27), (49, e - 17), (59, e), (59, 70)] if art else [(1, 90), (1, e), (7, e - 14), (32, e - 40), (57, e - 14), (63, e), (63, 90)]
    return poly([(32 + (x - 32) * k, h + (y - h) * k) for x, y in pts])


BOARDS = [-3, 4, 9, 15, 20, 26, 31, 37, 42, 48, 53, 59, 66]


def barn(T, art):
    P = PLAN[art]
    lx, ly = P['lamp']
    lit = np.exp(-(np.hypot((XX - lx) * .8, YY - ly - 8) / 17.0) ** 2)
    if not art:                                                               # the wall behind clock and date stays even
        lit = .75 * np.exp(-(np.hypot((XX - 18) * .55, YY - 38) / 11.0) ** 2) * np.clip((YY - 24) / 6.0, 0, 1) + .3 * np.exp(-(np.hypot(XX - lx, YY - ly - 4) / 7.0) ** 2) * (XX < 10)
    T.put(YY >= 0, 'ia_oldboards', 1.0)
    for k in (2.05, 1.62, 1.28):                                              # rafters and posts, one frame behind the other
        inside = gable(art, k)
        T.put(inside, 'ia_oldboards', whole(1.1 + .9 * lit, 2))
        edge = inside & ~gable(art, k * .955)
        T.put(edge, 'ia_oldboards', whole(2.3 + 1.6 * lit, 2))
    wall = gable(art, 1.0)
    k = np.searchsorted(BOARDS, XX, 'right')
    grain = .5 * (_hash(k, 0 * k, 5) - .5) + .35 * (vn(XX + 9 * k, YY / 9.0, 1.6, 8) - .5)
    T.put(wall, 'ia_oldboards', whole(2.1 + 2.7 * lit + grain - .5 * np.isin(XX, BOARDS), 4))
    if art:
        T.lift(wall & ~shifted(wall, 1, 0) & ~gable(art, .97), .8)


def flakes(p):
    """Snow that blows past the door, slow and sparse: (column, row) in the door's own frame, a pixel a pose, wrapping where nobody sees it."""
    for x, y in ((2, 1), (9, 4), (14, 9), (6, 12), (11, 14), (3, 7)):
        yield (x - p) % 16, (y + p // 2) % 16


def door(T, art, p):
    P = PLAN[art]
    a, b = DOOR
    y0, y1 = P['door']
    foot = P['back'] + 3
    T.put(box(a - 2, y0 - 2, b + 2, foot), 'ia_oldboards', 4.6)
    T.put(box(a - 2, y0 - 2, a - 2, foot) | box(a - 2, y0 - 2, b + 2, y0 - 2), 'ia_oldboards', 5.6)
    air = box(a, y0, b, y1)
    n = y1 - y0
    T.put(air, 'ia_bluedusk', np.interp(YY, [y0, y0 + n * .5, y1 - 3], [2.6, 3.8, 5.6]))
    T.put(air & (YY >= y1 - 3 - np.round(1.2 * vn(XX, 0 * XX, 2.6, 5))), 'ia_moonsnow', 2.0)          # a far windbreak
    T.put(air & (YY >= y1 - 2 + np.round(.06 * (XX - a))), 'ia_moonsnow', whole(5.6 + .5 * (YY - y1), 2))
    for x, y in flakes(p):
        if y <= n and x <= b - a:
            T.dot(a + x, y0 + y, 'ia_moonsnow', 8.0)
    # the shut lower half: upright boards, one slanting brace, a little snow along its top
    T.put(box(a, y1 + 1, b, foot), 'ia_oldboards', whole(4.0 - .7 * (np.mod(XX - a, 4) == 3), 2))
    if art:                                                                    # on the face the straw hides it but for a stub
        T.put(box(a, y1 + 1, b, foot) & (np.abs((YY - y1 - 2) - (XX - a) * (foot - y1 - 5) / (b - a)) < .8), 'ia_oldboards', 5.4)
    T.put(box(a, y1 + 1, b, y1 + 1), 'ia_oldboards', 6.2)
    T.put(box(a, y1 + 1, b, y1 + 1) & (vn(XX, 0 * XX, 2.6, 3) > .42), 'ia_moonsnow', 8.0)


def lamp(T, art):
    """An electric bulb under a tin shade, high on its cord."""
    x, y = PLAN[art]['lamp']
    T.put(box(x, 0, x, y - 1), 'ia_oldboards', .6)
    T.put(box(x - 1, y, x + 1, y), 'ia_tin', 3.4)
    T.put(box(x - 2, y + 1, x + 2, y + 1), 'ia_tin', whole(5.4 - .8 * (XX - x + 2), 2))
    T.put(box(x - 4, y + 2, x + 4, y + 2), 'ia_tin', whole(6.0 - .5 * (XX - x + 4), 2))
    T.put(box(x - 1, y + 3, x + 1, y + 3), 'ia_lamp', 9.8)
    T.dot(x, y + 4, 'ia_lamp', 9.0)


# ---- the straw: one drawing of single stalks in clumps, lifted by whatever moves underneath
DEEP = 80                                                                     # the straw is worked out this many rows down, so that hills at the lower edge have something to stand on
GY, GX = np.mgrid[0:DEEP, 0:N].astype(float)


def bell(x, y, a, b):
    """A soft round hill in the straw, 1 in the middle, about a wide and b deep."""
    return np.exp(-((GX - x) / a) ** 2 - ((GY - y) / b) ** 2)


def stalks():
    """The straw as steps, drawn once: long stalks that lie every way but upright, finer far off, dark gaps between the clumps."""
    out = 3.7 + 1.5 * (vn(GX, GY, 6.0, 3) - .5) + .9 * (vn(GX / 2.4, GY, 1.4, 4) - .5)
    for n in range(470):
        v = _hash(n, 3, 9)
        y = 36 + 44 * (n / 470.0)
        x, size = _hash(n, 1, 9) * 68 - 2, (y - 30) / 30.0
        way = np.floor(_hash(np.floor(x / 9.0), np.floor(y / 5.0), 6) * 3) - 1                # a clump leans one way
        ang = way * .38 + .5 * (_hash(n, 4, 9) - .5)
        d = (1.6 + 2.2 * _hash(n, 5, 9)) * (.6 + .6 * size)
        dx, dy = d * np.cos(ang), d * np.sin(ang)
        t = np.clip(((GX - x) * dx + (GY - y) * dy) / (d * d), -1, 1)
        on = np.hypot(GX - x - t * dx, GY - y - t * dy) <= .52
        out[on] = 2.9 + 2.7 * v if v < .93 else 6.6
    return out


STALKS = stalks()


def drop(art, row):
    """How many rows lower a row of the stage lies on the face: less toward the front, so that nobody falls out of the picture."""
    return PLAN[art]['down'] * (1 - .67 * np.clip((row - 50) / 10.0, 0, 1))


class Stage:
    """The straw with everything that stands in it, painted from the back to the front row by row, so that whatever lies in front hides what is behind and feet sink in by themselves."""

    def __init__(self, art):
        self.down = PLAN[art]['down']
        self.back = PLAN[art]['back']
        self.up = np.zeros((DEEP, N))                                         # how far each point of the ground is lifted, in rows
        self.dim = np.zeros((DEEP, N))
        self.lit = np.zeros((DEEP, N))
        self.art = art
        self.things = []

    def hill(self, x, row, high, a=5.5, b=2.6):
        h = bell(x, row + drop(self.art, row), a, b)
        self.up = np.maximum(self.up, high * h)
        self.lit = np.maximum(self.lit, .32 * high * np.clip((bell(x - 1, row + drop(self.art, row) - .8, a, b * .7) - .55) / .3, 0, 1))

    def shade(self, x, row, by, a=4.0, b=1.2):
        self.dim += by * bell(x, row + drop(self.art, row), a, b)

    def add(self, row, draw):
        self.things.append((row + drop(self.art, row), len(self.things), draw))

    def paint(self, T, art):
        far = GY <= self.back + 1
        slope = (np.roll(self.up, -1, 1) - np.roll(self.up, 1, 1)) / 2
        fall = np.roll(self.up, 1, 0) - self.up                               # more than 0 where the ground falls away toward us
        up = self.up + 1.7 * vn(GX, 0 * GX + 3, 5.0, 13) * far + .9 * (vn(GX, GY, 5.0, 14) - .3) * ~far
        lx = PLAN[True]['lamp'][0] if art else 14
        glow = 1.5 * np.exp(-(((GX - lx - 6) / 24.0) ** 2 + ((GY - 50 - self.down) / 13.0) ** 2)) - .5
        st = np.roll(STALKS, self.down, 0) + glow + np.where(slope < 0, .8, 1.2) * np.clip(slope, -.8, .8) - .5 * np.clip(fall, -.6, 1.4) - self.dim + self.lit
        top = np.round(GY - up).astype(int)
        todo = sorted(self.things)
        for r in range(self.back, DEEP):
            while todo and todo[0][0] < r:
                todo.pop(0)[2](T)
            on = (YY >= top[r]) & (YY <= r)
            T.put(on, 'ia_straw', whole(np.broadcast_to(st[r], (N, N)), 2))


# ---- the sow, asleep on her belly with her chin in the straw
def sow(T, art, breath, eye, chin, full):
    """breath 0 or 1: her back a pixel higher; eye 'shut' or 'open'; chin: rows her head is lifted; full: a deep breath before the sigh."""
    d = PLAN[art]['down']
    b = breath + full
    body = poly([(1, 48 + d), (0, 41 + d), (2, 36.6 + d), (6, 33.8 + d - b), (10, 32 + d - b), (13, 31.2 + d - b), (17, 31.2 + d - b), (20, 32 + d - b), (23, 33 + d - b), (27, 34.2 + d - b * .6), (31, 38 + d), (32, 49 + d)])
    T.put(body, 'ia_sow', whole(6.8 - .20 * (YY - 32 - d) - .05 * np.abs(XX - 17), 2))
    T.lift(body & ~shifted(body, 0, 1), 1.0)
    ham = np.hypot((XX - 7) / 7.4, (YY - 43 - d) / 7.0)                          # the thigh
    T.lift(body & (np.abs(ham - 1) < .09) & (XX > 6) & (YY < 46 + d), -1.3)
    T.lift(body & (ham < .85) & (YY < 43 + d), .5)
    T.lift(body & (np.abs(XX - 21.5 - .12 * (YY - 40 - d) ** 2 * .3) < .6) & (YY > 37 + d), -1.0)            # behind the shoulder
    for x, y in ((-0, 38), (1, 37), (0, 36)):
        T.dot(x, y + d, 'ia_sow', 4.0)
    y = d - chin
    head = poly([(23, 35 + y), (27, 33.6 + y), (31, 35.6 + y), (33.5, 39.6 + y), (37.6, 41 + y), (37.8, 46.4 + y), (33, 48.4 + y), (26, 48.4 + y), (22, 44 + y)])
    T.put(head, 'ia_sow', whole(7.2 - .22 * (YY - 35 - y), 2))
    T.lift(head & ~shifted(head, 0, 1), .8)
    T.lift(head & (XX < 24.6) & (YY > 39 + y), -1.0)
    T.put(box(37, 41 + y, 38, 45 + y), 'ia_sow', 4.4)                            # the flat snout
    T.put(box(38, 41 + y, 38, 44 + y), 'ia_sow', 5.6)
    T.dot(38, 43 + y, 'ia_sow', 2.0)
    for x, q in ((36, 46), (35, 46), (34, 45)):                                # a contented mouth
        T.dot(x, q + y, 'ia_sow', 3.0)
    ear = poly([(24, 33 + y), (28, 32.6 + y), (31.6, 36 + y), (32, 41.6 + y), (28.4, 40 + y), (25, 37 + y)])
    T.put(ear, 'ia_sow', whole(5.0 - .16 * (YY - 34 - y), 2))
    T.lift(ear & ~shifted(ear, 0, 1), 1.6)
    T.lift(ear & ~shifted(ear, 0, -1), -1.0)
    if eye == 'open':
        T.put(box(33, 41 + y, 34, 42 + y), 'ia_hair', .2)
        T.dot(34, 41 + y, 'ia_sow', 9.6)
    else:
        T.dot(33, 42 + y, 'ia_sow', 1.0)
        T.dot(34, 42 + y, 'ia_sow', 1.0)


# ---- the piglets, drawn by hand looking right
# P lit back, p side, b belly, E ear, e eye, x shut eye, N snout disc, n its lit upper pixel, q legs, t tail, m mouth; a, c: coat marks
BIG = {'hop': ['.tt......EE....',
               't..t.PPP.EEEE..',
               '...PPPPPPpEEEp.',
               'q.PPPPPPPppEepn',
               'qqpppppppppppnN',
               '..bpppppppppppN',
               '..bbppppppppp..',
               '...bbbbbbb.qq..',
               '............qq.'],
       'run': ['.tt......EE....',
               't..t.PPP.EEEE..',
               '...PPPPPPpEEEp.',
               '..PPPPPPPppEepn',
               '..pppppppppppnN',
               '..bpppppppppppN',
               '..bbppppppppp..',
               '...bbbbbbbbb...',
               '...qq....qq....',
               '...q.....q.....'],
       'roll': ['...qq..qq......',
                '....q...q......',
                '...bbbbbbb.....',
                '..bpppppppppN..',
                '.bppppppppppnN.',
                't.PPPPPPPppexn.',
                '.tPPPPPPPEEp...',
                '...PPPPP.EEE...',
                '..........E....']}
SMALL = {'hop': ['.t.....EE..',
                 't.tPPP.EEE.',
                 '..PPPPPEEpn',
                 'q.ppppppeNN',
                 '.qbppppppN.',
                 '..bbpppp...',
                 '...bbb.qq..'],
         'run': ['.t.....EE..',
                 't.tPPP.EEE.',
                 '..PPPPPEEpn',
                 '..ppppppeNN',
                 '..bpppppp..',
                 '..bbbbbb...',
                 '..qq..qq...']}
# the three asleep, each its own drawing, looking right: f fold of the hind leg, k jaw, g dark belly line in the straw, s coat mark, y a stalk lying over them
NAPS = {'chin': ['...PPPPP.EE.....',          # its chin on the next one's back
                 '.tPPPPPPPEEEPPnN',
                 't.PPfppppEExppnN',
                 '.tppfpppp.......',
                 '..gqqgggg.......'],
        'flat': ['...PPPPPP.......',          # flat out, its snout on the straw
                 '.tPPPPPPPPEE....',
                 't.PPfppppPEEEPnN',
                 '.tppfpppppEExpnN',
                 '..ggqqgggggqqg..'],
        'side': ['...PPPPPP.......',          # on its side, four trotters out
                 '.tPPssPPPPEE....',
                 't.PssssPPPEEEP..',
                 '.tpsspppppEEppnN',
                 '..pppppppppxppnN',
                 '..bqqbqqbbqqbqq.',
                 '...qq.qq..qq.qq.']}
TAIL = ['...tt..', '..t..t.', '..t....', '.PPPPP.', 'PPPPPPP', 'pPPPPPp']
# a tail that sticks out of the straw: an open crook that leans over, its tip free, swung to and fro; never a ring and never turned round, or it is a digit
FIN = (['..tt.', '.t..t', '.t...', '..t..', '..t..'], ['.ttt.', '.t..t', '.t...', '..t..', '..t..'])
KINDS = {'pink': (5.8, None), 'pale': (7.0, None), 'rose': (4.8, None), 'spot': (6.4, 'spot'), 'belt': (2.0, 'belt')}


def ink(kind):
    v, mark = KINDS[kind]
    n = 'ia_piglet'
    out = dict(P=(n, v + 1.0), p=(n, v), b=(n, v - 2.0), E=(n, v - 2.4), e=('ia_hair', 0), x=(n, 1.0), N=(n, 2.6), n=(n, 4.0), q=(n, v - 2.6), t=(n, v + .4))
    if mark == 'belt':                                                        # black with a pale saddle
        k = 'ia_barncat'
        out.update(P=(k, 3.4), p=(k, 2.4), b=(k, 1.4), E=(k, 5.0), q=(k, 1.6), t=(k, 4.0), e=(n, 9.0), N=(n, 5.6), n=(n, 6.6), W=(n, 8.4), w=(n, 7.0))
    return out


def dress(rows, kind):
    """The marks of a coat laid over a drawing: black spots, or a pale saddle over the shoulders."""
    mark = KINDS[kind][1]
    out = []
    for j, r in enumerate(rows):
        q = list(r)
        w = len(r)
        for i, c in enumerate(q):
            if c in 'Ppb':
                f = i / (w - 1.0)
                if mark == 'belt' and .40 < f < .58:
                    q[i] = 'W' if c == 'P' else 'w'
                if mark == 'spot' and (i, j) in SPOTS[w > 11]:
                    q[i] = 's'
        out.append(''.join(q))
    return out


SPOTS = {True: {(4, 2), (5, 2), (6, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (3, 4), (4, 4), (5, 4), (8, 6), (9, 6), (10, 6), (9, 7)}, False: {(2, 2), (3, 2), (4, 2), (2, 3), (3, 3)}}


def piglet(T, art, rows, x, row, kind, left=False, deep=0):
    """A piglet with its middle on column x, standing on row `row` of the stage, sunk `deep` rows into the straw."""
    d = drop(art, row)
    legend = dict(ink(kind), s=('ia_barncat', 2.6))
    T.sprite(dress(rows, kind), int(round(x - len(rows[0]) / 2.0 + .5)), int(round(row + d + deep)), legend, left)


# ---- the race: a ring in the straw from under the sow's chin round the front and back to it
RING = [(45, 49), (38, 51.6), (31, 54.8), (25, 56.8), (23, 58), (27, 59), (34, 59.4), (41, 59.4), (48, 59), (54, 57.4), (58, 55), (58, 53), (55, 51), (51, 49.6), (45, 49)]


def _ring():
    P = np.array(RING, float)
    Q = [P[i] + (P[i + 1] - P[i]) * t for i in range(len(P) - 1) for t in np.arange(0, 1, .05)] + [P[-1]]
    Q = np.array(Q)
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(Q, axis=0).T))])
    return Q, s


_Q, _S = _ring()
LAP = _S[-1]


def on_ring(s):
    """Column, row and way (-1 left, 1 right) at a distance along the ring."""
    s = s % LAP
    x, y = np.interp(s, _S, _Q[:, 0]), np.interp(s, _S, _Q[:, 1])
    a, b = np.interp((s - .8) % LAP, _S, _Q[:, 0]), np.interp((s + .8) % LAP, _S, _Q[:, 0])
    return x, y, 1 if b >= a else -1


HALF = LAP * .52
# the tale by pose: under the chin, out, one eye open, a deep breath, the sigh, only tails, off again
ARRIVE, OUT, OPEN, BREATHE, SIGH, STILL, GO = 9, 10, 12, 14, 15, 18, 22
BURROW = {0: HALF, ARRIVE: LAP, GO: LAP, 32: LAP + HALF}                          # how far along the ring the burrower is
CHASER = {0: HALF - 15, 10: LAP - 12, 24: LAP - 12, 32: LAP + HALF - 15}
SADDLE = {0: (54, 61), 27: (54, 61)}          # the black one with the pale saddle: rides the wave, is thrown, follows


def along(table, p):
    ks = sorted(table)
    return float(np.interp(p, ks, [table[k] for k in ks]))


def place(table, p):
    ks = sorted(table)
    return tuple(float(np.interp(p, ks, [table[k][i] for k in ks])) for i in (0, 1))


def scene(p, art):
    p %= BEATS
    T = Tones()
    barn(T, art)
    door(T, art, p)
    lamp(T, art)
    G = Stage(art)
    # the straw heaped against the sow
    G.up = np.maximum(G.up, bell(16, 50.4 + G.down, 19, 1.5) * (.6 + 2.6 * vn(GX, 0 * GX, 3.0, 23)))
    G.shade(17, 48.5, 1.2, 17, 1.4)
    breath = 1 if p % 8 in (3, 4, 5, 6) else 0
    chin = 1 if ARRIVE <= p <= SIGH else 0
    G.add(48, lambda T: sow(T, art, breath, 'open' if OPEN <= p <= SIGH else 'shut', chin, 1 if p == BREATHE else 0))
    for x, row, how, kind, left in ASLEEP:
        G.shade(x + 7, row, 1.3, 7, 1.6)
        G.add(row + .5, lambda T, x=x, row=row, how=how, kind=kind, left=left: asleep(T, art, x, row, how, kind, left, (p + x) % 8 < 4))
    burrower(G, art, p)
    # the chaser
    x, y, way = on_ring(along(CHASER, p))
    if p > 24:                                                                # well in front of the sow's chin, never under it
        y = max(y, 52.5)
    form = BIG if y > 54.5 else SMALL
    if p >= SIGH + 2 and p < 24:
        buried(G, art, p, x, y, 'spot', True)
    elif p <= SIGH + 1 and p >= 10:
        up(G, art, form['run'], x, y, 'spot', True, 1)
    else:
        up(G, art, form['hop' if p % 2 else 'run'], x, y, 'spot', way < 0, -2 if p % 2 else int(form is BIG))
    saddle(G, art, p)
    others(G, art, p)
    if SIGH <= p < STILL:                                                      # the straw rolls away from her breath like a wave
        G.hill(42 + 9 * (p - SIGH), 54, 4.6, 5.5, 5.0)
    G.paint(T, art)
    im = np.zeros((N, N, 3))
    straws(T, art, p)
    T.lay(im)
    sigh(im, art, p)
    return im


ASLEEP = [(0, 54, 'flat', 'rose', True), (11, 54, 'chin', 'pale', True), (1, 62, 'side', 'pink', False)]          # first column, row, drawing, coat, whether it looks left


def asleep(T, art, x, row, how, kind, left, breath):
    """One of the three that sleep through it all; its back rises by a pixel's width as it breathes in."""
    v = KINDS[kind][0]
    n = 'ia_piglet'
    legend = dict(ink(kind), E=(n, v - 2.3), x=(n, .6), N=(n, 2.0), n=(n, 3.6), f=(n, v - 1.6), k=(n, v - 1.4), g=(n, 1.4), q=(n, v - 1.4), s=('ia_barncat', 3.8))
    rows = list(NAPS[how])
    if breath:
        rows[0] = rows[0].replace('P.', 'PP', 1)
    foot = row + int(round(drop(art, row)))
    T.sprite(rows, x, foot, legend, left)
    for i, j, u in STREWN[how]:
        for t in range(3):
            T.dot(x + i + t, foot - j - round(u * t), 'ia_straw', 7.0 - .6 * t)


STREWN = {'flat': ((8, 0, .5), (4, 1, 0)), 'chin': ((8, 0, .5),), 'side': ((6, 2, .5),)}          # stalks that lie over them


def up(G, art, rows, x, row, kind, left, deep):
    """A piglet to be seen, with its shade in the straw."""
    G.shade(x, row + .5, .9)
    G.add(row, lambda T: piglet(T, art, rows, x, row, kind, left, deep))


def mound(T, x, row, wide, high):
    """A heap of straw with somebody under it: a round top lit from the left, its own stalks travelling with it, a dark edge on the side away from the lamp."""
    x = int(round(x))
    u, v = (XX - x) / wide, (row - YY) / high
    on = (np.hypot(u, v) <= 1) & (YY <= row)
    own = STALKS[np.clip(YY - row + 60, 0, DEEP - 1).astype(int), np.clip(XX - x + 24, 0, N - 1).astype(int)]
    T.put(on, 'ia_straw', whole(4.9 + 1.5 * v - 1.7 * u + .7 * (own - 3.9), 2))
    rim = on & ~shifted(on, 0, 1)
    T.lift(rim, np.where(u < .35, 1.0, -.6))
    T.put(on & ~shifted(on, -1, 0) & (u > 0), 'ia_straw', 2.4)
    T.put(shifted(on, 1, 0) & ~on & (YY > row - high * .6) & T.isa('ia_straw'), 'ia_straw', 2.0)


def buried(G, art, p, x, row, kind, left):
    """All that is left of a piglet: a heap and a curly tail."""
    y = int(round(row + drop(art, row)))
    s = -1 if left else 1
    G.add(row + 1, lambda T: (mound(T, x, y + 1, 5.6, 5.4), tail(T, x - s, y - 3, kind, p % 4 in (1, 2))))


def tail(T, x, foot, kind, wag):
    legend = ink(kind)
    if kind == 'belt':
        legend['t'] = legend['E']                                             # as light as its ear, to stand out softly from the straw
    T.sprite(FIN[int(wag)], int(round(x)) - 2, foot, legend)


def burrower(G, art, p):
    x, y, way = on_ring(along(BURROW, p) - (.01 if ARRIVE <= p <= GO else 0))
    if p < OUT or p > GO:
        foot = int(round(y + drop(art, y))) + 1
        high = 7.4 if p != ARRIVE else 6.0
        G.add(y + 1, lambda T: (mound(T, x, foot, 7.4, high), tail(T, x - way, foot - int(high) + 1, 'pale', p % 2)))
    elif p <= SIGH:
        G.shade(x, y + .5, .9)
        G.add(y, lambda T: baby(T, art, x, y, 4 if p == OUT else 1))
    else:
        buried(G, art, p, x, y, 'pale', True)


def saddle(G, art, p):
    """The black piglet with the pale saddle."""
    x, y = place(SADDLE, p)
    if p in (3, 4):
        up(G, art, BIG['run'], x, y, 'belt', False, -6 if p == 4 else -2)
    elif p in (5, 6):
        up(G, art, BIG['roll'], x, y, 'belt', False, -4 if p == 5 else 0)
    elif STILL - 1 <= p < 25:
        buried(G, art, p, x, y, 'belt', True)
    elif p in (7, 25, 26):
        up(G, art, BIG['run' if p % 2 else 'hop'], x, y, 'belt', p > 24, 4 if p == 7 else 1 if p % 2 else -1)
    else:                                                                     # it lands deep in the straw, and the chaser goes by over its head
        up(G, art, BIG['run'], x, y, 'belt', True, 4 if p == 8 else (1 if art else 3) if 9 < p < STILL else 3 if p == 9 else 1)


def others(G, art, p):
    """Those who only show now and then, or only in part."""
    # by the door, spotted, up to the chest: looks on, is snowed under by straw too, comes out again
    if STILL - 1 <= p < 24:
        buried(G, art, p, 52, 43, 'pink', True)
    else:
        up(G, art, SMALL['run'], 52, 43, 'pink', True, 2 if p != 24 else 4)
    # behind the sow: an ear and an eye over her back, when there is something to see
    if 10 <= p <= 18:
        h = 35 if p in (10, 18) else 33
        G.add(44, lambda T: piglet(T, art, SMALL['run'], 13, h, 'rose', False))
    # one digs head down behind her nose
    if p < 9 or p > 23:
        y = 43 + PLAN[art]['down']
        G.add(43, lambda T: T.sprite(TAIL, 57 + (p % 4 > 1), y, ink('rose')))
    # three that come up at the front: one to see who comes out, two to see a tail go by, each down again before the wave is there
    for x, on, kind in ((37, {10: 9, 11: 6, 12: 5, 16: 7}, 'pink'), (22, {22: 9, 23: 6, 24: 5, 26: 8}, 'pale'), (41, {25: 9, 26: 6, 27: 5, 30: 8}, 'rose')):
        if min(on) <= p <= max(on):
            G.add(63, lambda T, x=x, on=on, kind=kind: piglet(T, art, BIG['run'], x, 63, kind, x > 40, at_pose(on, p)))


def baby(T, art, x, y, deep):
    """The smallest of them, with straw on its head."""
    piglet(T, art, SMALL['run'], x, y, 'pale', True, deep)
    yy = int(round(y + drop(art, y) + deep)) - 7
    for i, j, v in ((-7, 3, 7.4), (-6, 2, 8.4), (-5, 1, 7.6), (-4, 0, 8.4), (-3, 0, 6.6), (-2, 0, 8.4), (-1, 0, 6.6), (-3, -1, 8.4), (-2, -1, 7.4), (0, 1, 7.6), (1, 2, 6.4)):
        T.dot(round(x) + i + 1, yy + j + 1, 'ia_straw', v)


def straws(T, art, p):
    """The stalks that her sigh sets flying: out of her breath in low arcs to the right, and down again."""
    d = PLAN[art]['down']
    for n in range(34):
        a = p - SIGH + .3 - .9 * _hash(n, 1, 5)
        if not 0 < a < 2.9:
            continue
        v, w = _hash(n, 2, 5), _hash(n, 3, 5)
        x, y = 40 + (4 + 7.5 * v) * a, 46 + 5 * w + d - (5.5 * _hash(n, 4, 5) + 1) * a + 1.9 * a * a
        u = 1.2 + _hash(n, 5, 5)
        k = np.sin(5 * _hash(n, 6, 5) + 1.3 * a) * .8
        for t in np.arange(-u, u + .1, .6):
            T.dot(x + t, y + k * t, 'ia_straw', 4.6 + 3.0 * _hash(n, 7, 5))


def sigh(im, art, p):
    """The breath itself, pale in the cold, out of the snout and to the right."""
    a = {SIGH: (43, 44.5, 3.2, 1.7, .5), SIGH + 1: (48, 43, 5.0, 2.4, .34), SIGH + 2: (53, 41, 5.6, 2.6, .16)}.get(p)
    if a:
        x, y, rx, ry, k = a
        q = (k * np.clip(1.6 * (1 - ((XX - x) / rx) ** 2 - ((YY - y - PLAN[art]['down']) / ry) ** 2), 0, 1))[..., None]
        im[:] = im * (1 - q) + np.array(rgb(pk.shade('ia_sow', 9.6))) * q


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the barn')


if __name__ == '__main__':
    skies = {'dark barn boards': [(y, pk.shade('ia_oldboards', s)) for y, s in ((4, 2.1), (12, 2.1), (24, 2.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
