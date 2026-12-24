"""erie-ice-shove: the wind pushes Lake Erie's last ice onto the beach, blue plates slide over each other into a heap, a rust-coloured dog barks at it, and open water shines behind; a design of the Ohio series for 12 March 2028, on a 64x64 LED panel.

The picture. A grey-gold beach in front, with a rim of old snow, pebbles, a silver branch and the dog's own footprints. On the right a low lopsided heap of broad blue plates, 9 to 19 px long, with snow on top and glowing left ends, which runs out of the picture. Behind it open water in level wind streaks, a path of low light on the left, and flat plates still afloat that push. Over the lake hangs the slate-blue back of a storm cloud with a clear gap of pale gold under it.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The dog barks. With each swell the drifting ice comes a pixel nearer and one plate rides up at the back of the heap, a small bit of ice on it, until it tips over the crest and comes to rest along its slope. The dog hops back. All lies still; it comes nearer with a stretched neck to sniff, and the small bit drops off the plate, clinks down the heap and slides right to its paws. It jumps back, bows and barks at the little piece instead of the heap.

How the loop closes. A wash of the lake, a wide thin sheet with the sand showing through, runs up between dog and heap, just reaches the bit with its tip and carries it back round the end of the heap, behind the ice. The sand it leaves is dark and dries within three poses. The dog's paws stay dry. The swell eases, the plate slips back the way it came, tilting as it went, and the drifting ice draws off. The dog has walked back to where it stood. The next push brings the same plate up again with a bit of ice on its back.

The face. Clock and date stand on the cloud with the light text pair, and nothing changes at columns 10-54 above row 28. The horizon lies at row 34. The art version lifts the lake to row 25 and draws the heap 1.4 times as high.

Light. The Ohio shore looks north over the lake, so the sun is never over the water at noon. Here it is evening: worked out for 41.5 degrees north, the sun stands 11 degrees up in the west-south-west at half past six by summer time. We look west-north-west along a beach, so it is just outside the picture on the left and a little ahead of us. It lights the left end of every plate and lays the path on the water at the left.

Facts, each from a page or report that was read. The United States Geological Survey, Open-File Report 93-539, winter work on the Ohio shore of Lake Erie: large plates and sheets of ice are typical there; ridges of slabs pushed on top of each other near the beach were 1 to 2 m high, at one place at least 2 m; slabs were 20 to 30 cm thick, clear skim ice 1 to 10 cm, and pancakes 1 to 2 m across. The Weather Channel: ice shoves come with the break-up from late winter to the middle of spring, need wind of 25 miles an hour or more that lasts, and work very slowly. National Geographic: strong wind drives broken ice ashore, farthest on gently sloping beaches. WHIO and the Toledo Blade: in January 2018 wind piled slabs on the Ohio shore, by the first report over 30 feet high. Cottage Life: plates stacking on Lake Superior's shore sound much like breaking glass. The United Kennel Club: a Brittany, a dog of the size meant here, stands 17.5 to 20.5 inches at the withers.

Sizes. The dog is 8 px at the withers for about half a metre, so 16 px to the metre. At that scale the heap is about 1.4 m high on the face and 1.7 on the art version, more where it stands farther off; plates are 0.6 to 1.2 m long and 0.2 to 0.3 m thick. The dog's nose is never nearer to the heap than 10 px.

Where it departs from them. A real shove takes minutes for what is shown in three seconds. The plate that rides up slips back farther than a real one would. The heap is one of the low ones; nothing like the 30 feet of the news is meant.

New here: the ramps `oh_stormgap`, `oh_eriesand` and `oh_rustdog`; `slab`, a broad tilted plate with a lit end and snow; `tidy`, which takes stray pixels out from between plates; `lake`, streaks that travel one way; `tongue`, `front` and `water_on_sand`, a thin wash that runs up the beach and the sheen it leaves; a dog of 12 rows in eight drawings.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'erie-ice-shove'
FRAMES, SPEED = 48, 200
META = {"title": "The Ice Comes Ashore", "category": "nature",
        "description": "Mid-March on the Ohio shore of Lake Erie. The wind pushes the last ice onto the beach, one blue plate slides up over the others and tips, and a rust-coloured dog has plenty to say about it. When all is quiet it comes closer to sniff, and one small bit of ice slides right to its paws. "
                       "#lakeerie #ohio #pixelart"}
# the series' text pairs: dark for pale mist, haze, noon and thaw skies; light for shaded rock, night, dusk, halls and workshops
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'oh_lastsnow': pk.make_ramp(['#44507C', '#7884A8', '#AAB2C6', '#D4D4D4', '#F4EEDE', '#FFFDF4']),
    'oh_shoveice': pk.make_ramp(['#123A66', '#2A6EA4', '#5CA6CC', '#9ED2E2', '#DAF0EE', '#FFFEF2']),
    'oh_erieopen': pk.make_ramp(['#0E2440', '#24486A', '#467694', '#7EA6B6', '#C2D6D2', '#FCF6DE']),
    'oh_stormgap': pk.make_ramp(['#1E2C50', '#364B74', '#60759A', '#A5A6B0', '#F2D2A2', '#FFF6DA']),
    'oh_eriesand': pk.make_ramp(['#2A2A42', '#54505E', '#847668', '#B69E7C', '#E2CC9E', '#FFF4D6']),
    'oh_rustdog': pk.make_ramp(['#26121C', '#5A2826', '#9C4A28', '#D47E3C', '#F4B878', '#FFEECC']),
    # ---- carried over through the Netherlands's opener from earlier series, colours unchanged
    'oh_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'oh_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'oh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'oh_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('oh_eriesand',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version
# sky: the row where the lake begins; heap: how much higher than life-size-on-the-face the heap is drawn; base: the row its foot stands on
PLAN = {True: dict(sky=25, heap=1.42, wide=1.1, base=53), False: dict(sky=34, heap=1.0, wide=1.0, base=53)}
GAP = {True: [(0, 1.0), (9, 2.0), (15, 3.2), (19, 5.4), (22, 7.6), (25, 8.6)], False: [(0, 1.2), (12, 1.8), (24, 2.6), (28, 4.0), (31, 7.0), (34, 8.4)]}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def sky(T, art):
    """The back of the storm's cloud, dark and level, and the clear gap under it that the light comes through, brightest on the left."""
    h = PLAN[art]['sky']
    s = sky_steps(GAP[art], YY + (.9 * (vn(XX / 13, YY / 3, 1.0, 5) - .5) + 1.2 * np.exp(-XX / 22)) * np.clip((YY - (6 if art else 25)) / 5, 0, 1) * 1.6)
    if art:
        s = s + .8 * (vn(XX / 15, YY / 2.4, 1.0, 9) - .5) * np.clip((h - 3 - YY) / 6, 0, 1)
    T.put(YY < h, 'oh_stormgap', s)


# ---- the lake
def shore(x):
    """The row of the waterline on the open beach left of the heap."""
    return 44.4 + .13 * x + .8 * np.sin(x / 4.3)


def lake(T, art, p):
    """Open water in level wind streaks that all travel to the left, and a path of low light at the left."""
    h = PLAN[art]['sky']
    on = (YY >= h) & (YY < 56)
    deep = np.maximum(YY - h, 0) / (46 - h)
    u = np.mod(XX + (p + 1) // 2 + np.floor(16 * _hash(YY, 0 * YY, 3)), 16)
    cell = np.floor(u / 4)
    r = _hash(cell, YY, 11)
    dash = (u - 4 * cell) < 1.5 + 2.5 * _hash(cell, YY, 12)
    s = 4.6 - 2.0 * deep + 1.0 * (dash & (r > .5)) - .5 * (dash & (r < .2))
    path = np.exp(-((XX - 9) / (6 + 9 * deep)) ** 2)
    s = s + 1.6 * path + 3.0 * path * (dash & (r > .35))
    s = np.where(YY == h, 6.8 + 2.0 * np.exp(-((XX - 9) / 14) ** 2), s)
    T.put(on, 'oh_erieopen', np.minimum(s, 9.4))


# how far the thin sheet of a wash has run up the sand, by pose, from 0 to 1; and how wet it leaves the sand it draws back from
WASH = {0: 0, 23: .2, 24: .48, 25: .8, 26: 1, 28: .74, 29: .42, 30: .14, 31: 0}
SHEEN = {0: 0, 28: 1, 29: .8, 30: .5, 31: .25}


def tongue():
    """The edge of the wash at its longest: a wide lopsided curve with its tip at the bit of ice, nowhere steeper than one row in two columns."""
    d = XX - 27
    e = 57.2 - np.where(d < 0, .48, .36) * (np.sqrt(d * d + 16) - 4)
    return shore(XX) + .8 * np.log1p(np.exp((e - shore(XX)) / .8))


def front(p):
    """The row the water reaches at each column."""
    return shore(XX) + at_pose(WASH, p) * (tongue() - shore(XX))


def beach(T, p):
    line = shore(XX)
    wet = np.clip((line + 4 + 9 * np.clip((XX - 2) / 24, 0, 1) + 5 * (vn(XX / 9, YY / 1.2, 1.0, 14) - .5) - YY) / 5, 0, 1)
    dry = 4.7 - .05 * (YY - 46) + 1.0 * (vn(XX / 11, YY / 1.3, 1.0, 44) - .5) - .05 * np.maximum(XX - 30, 0)
    T.put(YY >= line, 'oh_eriesand', dry - 1.1 * wet)
    for x, y, s in ((25, 62, 2.4), (36, 60, 2.6), (57, 62, 2.2)):         # pebbles
        T.dot(x, y, 'oh_eriesand', s)
        T.dot(x + 1, y, 'oh_eriesand', s - .8)
        T.dot(x, y - 1, 'oh_eriesand', 6.4)


def water_on_sand(T, p):
    """The wash: wet sand seen through a thin sheet with the sky glinting in it, broken foam at its edge, and the sheen it leaves behind."""
    line, edge = shore(XX), front(p)
    sand = YY >= line
    T.lift(sand & (YY < tongue()) & (YY >= edge), -1.3 * at_pose(SHEEN, p))
    if at_pose(WASH, p):
        sheet = sand & (YY < edge)
        T.lift(sheet, -1.0)
        start = 34 * _hash(YY, 0 * YY, 37)                                    # one or two level glints in a row, paler towards the lake
        glint = (np.mod(XX - start, 17) < 3 + 5 * _hash(YY, 0 * YY, 38)) & ((_hash(YY, 0 * YY, 39) > .2) | (YY < line + 3))
        T.put(sheet & glint & (YY < edge - 2), 'oh_stormgap', 5.6 - .12 * (YY - line))
        T.put(sheet & (YY < line + 1), 'oh_erieopen', 5.0)
    foam = (YY >= edge - 1) & (YY < edge)
    T.put(foam & ((at_pose(WASH, p) == 0) | (_hash(np.floor(XX / 2), 0 * XX, 6) > .25)), 'oh_lastsnow', 5.4)
    rim = line + .4 + 2.4 * vn(XX / 3.4, 0 * XX, 1.0, 71)
    T.put(sand & (YY < rim) & (XX < 15), 'oh_lastsnow', 5.0 - .9 * (YY - line) + 1.4 * np.exp(-XX / 8))        # old snow, which stays where it lies


PRINTS = ((0, 62), (4, 61), (7, 62), (11, 61), (14, 62), (17, 61), (20, 62))                            # where the dog has walked to and fro


def driftwood(T):
    """A silver branch half in the sand, forked at its near end and thinning out to the right."""
    for x in range(42, 61):
        y = round(60.4 - .10 * (x - 42) - .5 * np.sin((x - 42) / 6))
        T.dot(x, y + 1, 'oh_elmbark', 1.8)
        T.dot(x, y, 'oh_elmbark', 5.0 - .06 * (x - 42))
        if 44 < x < 54:
            T.dot(x, y - 1, 'oh_elmbark', 6.6)
    for x, y in ((41, 58), (42, 58), (43, 59)):
        T.dot(x, y, 'oh_elmbark', 5.8)


# ---- the ice
def slab(T, x, y, long, deg, thick, tone, snow, deep=(1.5, 2.0), till=N):
    """A broad plate. (x, y): the lower left corner of its edge; deg: how far its right end is lifted; deep: how far the top runs back, to the right and up; snow: the step of the snow on top; till: the first column it may not enter."""
    a = np.radians(deg)
    ux, uy, nx, ny = np.cos(a), -np.sin(a), -np.sin(a), -np.cos(a)
    P = [(x, y), (x + long * ux, y + long * uy)]
    Q = [(a + thick * nx, b + thick * ny) for a, b in P]
    R = [(a + deep[0], b - deep[1]) for a, b in Q]
    seen = XX < till
    T.put(seen & poly([(P[0][0] - .6, P[0][1] + 1.1), (P[1][0] + .6, P[1][1] + 1.1), (Q[1][0] + .6, Q[1][1]), (Q[0][0] - .6, Q[0][1])]), 'oh_shoveice', .9)     # the dark gap round it
    top = seen & poly([Q[0], Q[1], R[1], R[0]])
    along = ((XX + .5 - x) * ux + (YY + .5 - y) * uy) / long
    T.put(top, 'oh_lastsnow', snow - 1.6 * along)
    edge = seen & poly([P[0], P[1], Q[1], Q[0]])
    up = ((XX + .5 - x) * nx + (YY + .5 - y) * ny) / thick
    T.put(edge, 'oh_shoveice', tone + 2.4 * np.clip(1 - along * 3.0, 0, 1) + 1.6 * (along * long < 1.1) + 1.2 * (up - .5) + .7 * (vn(XX / 2.5, YY / 2.5, 1.0, 31) - .5))
    return top | edge


# the heap from the back to the front: column, height of the lower left corner over the foot, length, tilt, thickness, tone, snow. The plate that rides up lies behind them all
HEAP = [(43, 10, 13, 13, 3.2, 3.0, 6.4), (36, 7.6, 12, 22, 3, 4.0, 7.2), (52, 7.4, 14, -21, 4.6, 2.6, 6.2),
        (47, 6.4, 13, -5, 3.4, 3.0, 6.4), (32, 3.2, 16, 9, 3, 4.6, 7.6), (57, 1.5, 12, 9, 3.0, 3.2, 5.8), (35, 0, 9, 4, 2.6, 3.0, 6.0), (43, -.3, 17, -7, 3.4, 4.0, 6.8)]
# the plate that rides up: how far it has come, its tilt, and how far it has sunk onto the slope of the crest, by pose
RIDE = {0: (0, -22, 0), 1: (1, -22, 0), 2: (2, -22, 0), 4: (3.4, -22, 0), 5: (5, -22, 0), 7: (6.4, -22, 0), 8: (8, -20, 0), 9: (9, -10, .5), 10: (9, 4, 2.5), 11: (9, 17, 4),
        21: (9, 8, 3), 22: (8.4, -5, 1.2), 23: (8, -11, .5), 24: (7, -20, 0), 25: (6, -22, 0), 26: (5, -22, 0), 27: (4, -22, 0), 28: (3, -22, 0), 29: (2, -22, 0), 30: (1, -22, 0)}
# the ice still afloat that pushes: columns it has come, by pose; it comes with each swell and eases off again
PUSH = {0: 0, 1: 1, 4: 2, 7: 3, 22: 2, 25: 1, 29: 0}


def floes(T, art, p):
    """Two flat plates afloat behind the heap, snow on top, pressed against it by every swell."""
    h = PLAN[art]['sky']
    go = at_pose(PUSH, p)
    for x, y, long, s in ((61, h + 3, 9, 5.8), (55, h + 8, 14, 6.6)):
        on = box(x - go, y, x - go + long, y + 1)
        T.put(on, 'oh_lastsnow', s)
        T.put(box(x - go + 1, y + 2, x - go + long, y + 2), 'oh_shoveice', 4.4)
        T.put(box(x - go + 1, y + 3, x - go + long, y + 3), 'oh_erieopen', 1.6)


# the small bit of ice, once it is off the plate: column of its left side and row of its foot, by pose; on the heap it lies on the plate until pose 15
SLIDE = {18: (28, 53), 19: (25, 55), 20: (22, 58), 28: (23, 56), 29: (26, 53), 30: (29, 50), 31: (32, 47)}


def bit(T, x, y, before=None):
    """A piece no longer than a paw print or two, snow still on it."""
    under = T.copy()
    T.sprite(['.ww.', 'wWWb', 'WBBb'], x, y, dict(w=('oh_lastsnow', 9.0), W=('oh_shoveice', 7.6), B=('oh_shoveice', 4.8), b=('oh_shoveice', 3.0)))
    if before is not None:
        T.step[before], T.name[before] = under.step[before], under.name[before]


def tidy(T):
    """No single pixels of gap or of snow left over between two plates: each takes the tone beside it."""
    ice = T.isa('oh_shoveice', 'oh_lastsnow')
    tone = np.where(T.isa('oh_lastsnow'), T.step + 2, T.step)
    for y in range(28, 54):
        for x in range(33, 62):
            around = ((y, x - 1), (y - 1, x), (y + 1, x), (y, x + 1))
            if ice[y, x] and all(abs(tone[y, x] - tone[q]) > 1.4 for q in around if ice[q]) and ice[around[0]] and ice[around[3]]:
                T.step[y, x], T.name[y, x] = T.step[y, x - 1], T.name[y, x - 1]


def heap(T, art, p):
    P = PLAN[art]
    k, w, b = P['heap'], P['wide'], P['base']
    core = poly([(35, b), (36, b - 6 * k), (43, b - 12 * k), (54, b - 12 * k), (57, b - 6 * k), (66, b - 4 * k), (66, b + 1), (40, b + 1)])
    T.put(core, 'oh_shoveice', 1.2 + .8 * (vn(XX / 3, YY / 2, 1.0, 51) - .5))
    go, tilt, sunk = at_pose(RIDE, p)
    px, py = 45.5 - go * .95, b - 13.6 * k + (.5 if art else 0) - go * .22 + sunk
    slab(T, px, py, 15, tilt, 3.4, 5.4, 8.0, till=55)
    before = np.zeros((N, N), bool)                                           # what stands before that plate, and before the bit of ice on it
    for x, h, long, deg, thick, tone, snow in HEAP:
        before |= slab(T, x, b - h * k, long * w, deg, thick * (1 + (k - 1) * .5), tone, snow, (1.5, 2.0 * (1 + (k - 1) * .6)))
    tidy(T)
    if 7 <= p < 16:
        r = 9 if p < 12 else 9 - 2 * (p - 11)
        bit(T, round(px + r), round(py - 4 - r * np.sin(np.radians(tilt))), before)
    elif p in (16, 17):
        bit(T, *(((36, round(b - 13 * k)), (32, round(b - 7 * k)))[p - 16]))


# ---- the dog: o coat, l its sunlit edge, d its shaded side, E ear, c cream, e eye, n nose, v collar, m the open mouth
COAT = dict(o=('oh_rustdog', 4.2), l=('oh_rustdog', 6.6), d=('oh_rustdog', 2.6), E=('oh_rustdog', 1.4), c=('oh_paint_cream', 7.4), C=('oh_paint_cream', 5.4), e=('oh_hair', .2), n=('oh_hair', .2), v=('oh_cloth_teal', 5.0), m=('oh_rustdog', .4))
LEGS = ['..oood....ooC....', '..lo.dd...loC....', '..lo..d...loC....', '..cc..cC..cccC...']
DOG = {
    'stand': ['..........Eoo....',
              '.l.......EEooeo..',
              'lo.......EEoooccn',
              '.o.......dEooccc.',
              '.ollllllllvvcc...',
              '..ooooooooovcc...',
              '..oooooooooocc...',
              '..oooooddooocC...'] + LEGS,
    'bark': ['...........Eoo....',
             'l.........EEooeocn',
             'lo........EEoooccc',
             '.o.......ddEoommm.',
             '.ollllllllvvocc...',
             '..ooooooooovcc....',
             '..oooooooooocc....',
             '..oooooddooocC....'] + LEGS,
    'alert': ['..........EEo....',
              '.........EEooeo..',
              '.........dooooccn',
              '..........oooccc.',
              '..llllllllvvcc...',
              '.oooooooooovcc...',
              'looooooooooocc...',
              'l.oooooddooocC...'] + LEGS,
    'step': ['..........Eoo....',
             '.l.......EEooeo..',
             'lo.......EEoooccn',
             '.o.......dEooccc.',
             '.ollllllllvvcc...',
             '..ooooooooovcc...',
             '..oooooooooocc...',
             '..oooooddooocC...',
             '..oood....ooC....',
             '...lod....dlo....',
             '...ldo....C.lo...',
             '..cC.cc..cC..cc..'],
    'hop': ['.........EEoo....',
            'l.......EEoooeo..',
            'lo.......dooooccn',
            '.o........oooccc.',
            '.ollllllllvvcc...',
            '..ooooooooovcc...',
            '..oooooooooocc...',
            '..oooooddooooocc.',
            '.lood.....dd.C...',
            '.lo.dd......CC...',
            '..cc.cC..........'],
    'sniff': ['l..................',
              'lo.................',
              '.ollllllll.........',
              '..ooooooool.Eoo....',
              '..ooooooooovEEooo..',
              '..ooooooooovEEoeoc.',
              '..oooooddooodEooccn',
              '..oood....ooC.ccc..',
              '..lo.dd....loC.....',
              '..lo..d....loC.....',
              '..cc..cC...cccC....'],
    'bow': ['l................',
            '.l.......Eoo.....',
            '.oll....EEooeo...',
            '..oool..EEoooccn.',
            '..oooooldEooccc..',
            '..oooooooovvcc...',
            '..ooooooooovcc...',
            '..ooodoooooocc...',
            '..lodd..dooooc...',
            '..lo.d...ddooo...',
            '..lo.d.....dlooo.',
            '..cc.cC....CC..cc'],
    'bowbark': ['.l.......Eoo.....',
                '.l......EEooeocn.',
                '.oll....EEoooccc.',
                '..oool..dEoommm..',
                '..oooooldddoocc..',
                '..oooooooovvcc...',
                '..ooooooooovcc...',
                '..ooodoooooocc...',
                '..lodd..dooooc...',
                '..lo.d...ddooo...',
                '..lo.d.....dlooo.',
                '..cc.cC....CC..cc'],
}
# what it does, by pose: drawing, column, rows off the ground
DOES = {0: ('bark', 2, 0), 1: ('stand', 2, 0), 2: ('bark', 2, 0), 3: ('stand', 2, 0), 5: ('bark', 2, 0), 6: ('stand', 2, 0), 7: ('bark', 2, 0), 8: ('stand', 2, 0), 9: ('alert', 2, 0), 10: ('hop', 0, 2), 11: ('alert', -1, 0), 14: ('step', 1, 0), 15: ('stand', 2, 0),
        16: ('sniff', 3, 0), 21: ('hop', 0, 2), 22: ('alert', -1, 0), 23: ('bowbark', -1, 0), 24: ('bow', -1, 0), 25: ('bowbark', -1, 0), 26: ('bow', -1, 0), 27: ('alert', -1, 0), 28: ('step', 0, 0), 30: ('stand', 1, 0), 31: ('stand', 2, 0)}


def dog(T, p):
    name, x, up = at_pose(DOES, p)
    for a, b in PRINTS:
        T.lift(box(a, b, a + 1, b), -1.2)
    T.lift(box(x + 2, 61, x + 14, 61) & T.isa('oh_eriesand'), -1.4)            # its shadow
    T.sprite(DOG[name], x, 60 - up, COAT)


def scene(p, art):
    p %= BEATS
    T = Tones()
    sky(T, art)
    lake(T, art, p)
    floes(T, art, p)
    beach(T, p)
    water_on_sand(T, p)
    driftwood(T)
    if p >= 28:                                                               # the wash carries the bit out, behind the end of the heap
        bit(T, *at_pose(SLIDE, p))
    heap(T, art, p)
    if 18 <= p < 28:
        bit(T, *at_pose(SLIDE, p))
    dog(T, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ice shove')


if __name__ == '__main__':
    skies = {'storm cloud': [(y, pk.shade('oh_stormgap', float(sky_steps(GAP[False], y)))) for y in (0, 12, 25)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
