"""square-bookshop: a customer carries new books out into the rain with the umbrella held over the bag instead of their own head, and a reader on the balcony watches them go; Oxford, Mississippi, for 25 February 2029, on a 64x64 LED panel.

The picture. A wet blue evening on a town square. The corner of an old two-storey brick building glows from inside: tall windows full of books on both floors, a balcony under a tin roof along the upper one. There a reader sits in a chair under a small green lamp, a book in both hands. Below, the pavement carries the gold of the windows in broken streaks, and people pass under umbrellas.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The customer comes out with a paper bag of books, looks up at the rain, opens the yellow umbrella and holds it over the bag. The hair gets wet. The reader looks up, watches, smiles, and turns a page. An older neighbour and a child walk by under their own umbrellas.

How the loop closes. The customer goes home to the left, and comes back from there later for more, this time dry under the umbrella; shuts it at the door, goes in, takes a book from the shelf behind the window, and comes out again with a bag. The two neighbours leave on the left and come round again from the right. The reader's page is always turned forward.

The face. The same building at the same size stands low, from row 28 down; clock and date stand on the plain evening sky with the light text pair. The art version lifts it, shows more of the brick and gives the wet pavement seventeen rows.

Facts, each from a page or paper that was read. The nomination of the Oxford Courthouse Square Historic District to the National Register: two-storey brick commercial buildings of the 1870s and 1880s with corbelled and toothed cornices, plain porches along the shops, some with a balcony on the upper floor. The building here is none of them. Preservation Brief 11 of the National Park Service: shop fronts of the 19th century have a door flanked by display windows raised off the ground on panels, in thin frames of iron or wood. Milwaukee's design guidelines for commercial buildings: a ground floor at least 14 feet high. OSHA 1910.29: a guard rail 42 inches high, 3 more or less. The U.S. Access Board: a door at least 80 inches high and 32 wide. Umbrella Heaven, a shop: a walking umbrella 104 cm across and 89.5 cm long, with 8 panels. Wikipedia on book sizes: 6 by 9 inches for a hardback. The health statistics centre of the CDC: women 63.5 inches tall on average, men 68.9.

Sizes. The customer is 14 px tall, about 8 px to the metre; by that the umbrella of 13 px is 1.6 m across, half as wide again as a real one, because the heads are larger than life too. The door is 13 px or 1.6 m on the face and 15 px on the art version; each floor is 13 to 16 px, under half its real height, so that two floors, the reader and the street fit one panel. The rail is 3 px, less than half its height, or it would hide the book.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'square-bookshop'
FRAMES, SPEED = 48, 200
META = {"title": "Books on the Square", "category": "creative",
        "description": "A wet evening on a town square in Mississippi: an old brick bookshop glows through the rain, and somebody reads on the balcony under the roof. A customer comes out with a bag of new books, opens an umbrella and holds it over the books. The hair can dry later. "
                       "#mississippi #books #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ms_carnpurple': pk.make_ramp(['#1C0E3C', '#42206E', '#7238A8', '#A264CC', '#D2A2DE', '#F8E2EE']),
    'ms_carngreen': pk.make_ramp(['#06262C', '#0E4A40', '#1E7E4C', '#52B056', '#A6D876', '#F0F6BC']),
    'ms_carngold': pk.make_ramp(['#3C1C30', '#80481E', '#C8861C', '#F2B830', '#FFE07C', '#FFF8D0']),
    'ms_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ms_wetbrick': pk.make_ramp(['#2A1430', '#582A3A', '#8E4840', '#BC7660', '#DCAE98', '#F6E6DC']),
    'ms_nightfield': pk.make_ramp(['#0A0E24', '#141E40', '#263460', '#4A5684', '#8A8CAA', '#D8CCC4']),
    'ms_greenglass': pk.make_ramp(['#08302A', '#0E5C3C', '#2C9450', '#70C470', '#B8E69A', '#F6FAD6']),
    'ms_husk': pk.make_ramp(['#402A30', '#78583C', '#B28E54', '#DCBE7C', '#F4E2AE', '#FFFAE0']),
    'ms_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'ms_camellia': pk.make_ramp(['#3C0A2C', '#861438', '#CC2A48', '#EE6078', '#FAAAB2', '#FFE8E2']),
    'ms_wetevening': pk.make_ramp(['#10162E', '#232E50', '#42527A', '#7A7C9A', '#C8A894', '#FFE2AC']),
    'ms_shelfwarm': pk.make_ramp(['#321A28', '#6A3A2E', '#AA6C38', '#DEA452', '#FAD88E', '#FFF6D2']),
    # ---- carried over through Mexico's opener from earlier series, colours unchanged
    'ms_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'ms_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ms_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'ms_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ms_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ms_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ms_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ms_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ms_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ms_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('ms_nightfield', 'ms_wetevening',)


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


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version

# rows. top: the cornice; roof: the balcony's tin roof; floor: the balcony's boards; base: the first row of pavement; walk: the feet of those who pass; near: the feet of the customer in the street
PLAN = {True: dict(top=6, roof=14, floor=30, base=47, walk=49, near=52, sky=[(0, 1.4), (6, 2.2), (14, 3.2), (30, 4.2), (46, 4.6)]),
        False: dict(top=28, roof=31, floor=45, base=60, walk=61, near=63, sky=[(0, 1.5), (12, 2.1), (25, 3.1), (34, 4.0), (46, 4.6)])}
LEFT, EDGE, SIDE = 0, 49, 58                                                  # columns: the front from LEFT to EDGE, the side wall from there to SIDE
DOOR = (13, 19)
UPPER = ((4, 10), (16, 23), (28, 32))                                         # glass of the upper windows
SHOP = ((3, 9), (23, 46))                                                     # glass of the shop windows


def at_pose(table, p):
    return table[max(q for q in table if q <= p)]


def stack(T, B, on):
    """Lay the painted pixels of B over T where `on` allows, keeping ramp and step."""
    m = (B.step >= 0) & on
    for i, n in enumerate(B.names):
        k = m & (B.name == i)
        if k.any():
            T.put(k, n, B.step)


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


# ---- the shop
SPINES = (('ms_cloth_teal', 3.4), ('ms_coral', 3.6), ('ms_paint_cream', 5.8), ('ms_denim', 3.6), ('ms_cloth_plum', 3.6), ('ms_carngold', 3.4), ('ms_greenglass', 3.2), ('ms_wetbrick', 3.4))


def books(T, x0, x1, foot, tall, seed):
    """One shelf: blank spines of unequal height, width and colour, here and there a gap, a leaning book or two lying flat."""
    x, last, leant = x0, None, False
    while x <= x1:
        r = [float(_hash(x, seed, q)) for q in range(5)]
        c = SPINES[int(r[0] * len(SPINES))]
        if c == last:
            c = SPINES[(SPINES.index(c) + 3) % len(SPINES)]
        wide = 2 if r[1] > .42 else 1
        high = tall - int(r[2] * 2.6)
        if r[3] < .16 and x > x0:                                             # a gap
            x += 1 + (r[4] > .5)
            last = None
            continue
        if r[3] > .86 and x + 2 <= x1:                                        # two books lying flat
            T.put(box(x, foot, x + 2, foot), c[0], c[1])
            T.put(box(x, foot - 1, x + 1, foot - 1), 'ms_paint_cream', 5.4)
            x += 3
        elif r[3] > .81 and x + 2 <= x1 and not leant:                                      # one that leans on its neighbour
            T.put((XX >= x) & (XX <= x + 2) & (YY == foot - (XX - x)), c[0], c[1] + .4)
            leant = True
            x += 3
        else:
            T.put(box(x, foot - high + 1, min(x + wide - 1, x1), foot), c[0], c[1])
            if wide == 2 and r[4] > .5:
                T.put(box(x, foot - high + 1, x, foot), c[0], c[1] + 1.0)
            x += wide
        last = c


def lit(T, x0, y0, x1, y1, shelves, seed):
    """A tall window without bars: lamplight, shelves of books, a dark painted frame."""
    T.put(box(x0 - 1, y0 - 1, x1 + 1, y1 + 1), 'ms_seaglaze', 1.6)
    T.put(box(x0 - 1, y0 - 1, x1 + 1, y0 - 1), 'ms_seaglaze', 3.0)
    glow = 7.8 - .10 * (YY - y0) - .9 * np.clip(np.abs(XX + .5 - (x0 + x1 + 1) / 2) / ((x1 - x0 + 1) / 2) - .55, 0, 1)
    T.put(box(x0, y0, x1, y1), 'ms_shelfwarm', whole(glow, 2))
    for i, (foot, tall) in enumerate(shelves):
        books(T, x0, x1, foot, tall, seed + 7 * i)
        T.put(box(x0, foot + 1, x1, foot + 1), 'ms_shelfwarm', 3.6)


def shop(T, art):
    P = PLAN[art]
    top, roof, floor, base = P['top'], P['roof'], P['floor'], P['base']
    # sky, and far off along the side street low dark roofs with one lit window
    T.put(YY < N, 'ms_wetevening', whole(np.broadcast_to(sky_steps(P['sky'], YY[:, 0])[:, None], (N, N)), 4))
    T.put((YY >= base - 12 - 3 * (XX > 60)) & (XX > EDGE), 'ms_nightfield', 3.4)
    T.put(box(61, base - 9, 62, base - 7), 'ms_shelfwarm', 6.0)
    # the side wall runs away from us: its lines fall towards the right
    d = np.clip((XX - EDGE) / (SIDE - EDGE), 0, 1)
    side = (XX > EDGE) & (XX <= SIDE) & (YY >= top + 1 + np.round(6 * d)) & (YY < base)
    T.put(side, 'ms_wetbrick', whole(1.7 - .5 * (np.mod(YY - np.round(3 * d), 3) == 2), 2))
    T.put(side & (YY <= top + 2 + np.round(6 * d)), 'ms_wetbrick', 3.2)
    for a, b in ((roof + 5, floor - 2), (floor + 6, base - 3)):
        T.put(box(53, a, 55, b), 'ms_shelfwarm', 5.8)
        T.put(box(53, (a + b) // 2 + 1, 55, (a + b) // 2 + 1), 'ms_shelfwarm', 3.6)
        T.put(box(53, b - 1, 54, b), 'ms_wetbrick', 3.4)
        T.put(box(55, b - 2, 55, b), 'ms_denim', 3.4)
    # the front: old brick, wet, courses with short joints
    front = box(LEFT, top, EDGE, base - 1)
    course = np.floor((YY - top) / 2)
    joint = (np.mod(YY - top, 2) == 1)
    T.put(front, 'ms_wetbrick', whole(3.0 + .9 * (_hash(np.floor((XX + 2 * np.mod(course, 2)) / 4), course, 3) - .5) - .5 * joint, 2))
    T.put(box(LEFT - 1, top, EDGE + 1, top), 'ms_wetbrick', 5.6)
    T.put(box(LEFT, top + 1, EDGE, top + 1), 'ms_wetbrick', 1.6)
    if art:                                                                   # a row of brick teeth under the cornice, and a plain band
        T.put(front & (YY == top + 2) & (XX % 3 != 0), 'ms_wetbrick', 3.8)
        T.put(box(LEFT, top + 3, EDGE, top + 3), 'ms_wetbrick', 1.8)
    # upper windows
    for i, (a, b) in enumerate(UPPER):
        y0 = roof + 3 if art else roof + 2
        lit(T, a, y0, b, floor - 1, ((y0 + 4, 4), (floor - 3, 4)), (11, 26, 40)[i])
    # the lamplight on the wall where the reader sits
    k = np.clip(1.15 - np.hypot((XX + .5 - 38) / 9, (YY - roof - 5) / 8.5), 0, 1)
    T.lift(T.isa('ms_wetbrick') & (YY > roof) & (YY < floor) & (XX <= EDGE), whole(2.4 * k, 2))
    # ground floor: a painted wooden front, two windows of unlike width and the door between them
    T.put(box(LEFT, floor + 1, EDGE, base - 1), 'ms_seaglaze', 1.6)
    T.put(box(LEFT, floor + 1, EDGE, floor + 1), 'ms_seaglaze', .4)
    for i, (a, b) in enumerate(SHOP):
        lit(T, a, floor + 3, b, base - 3, ((floor + (7 if art else 6), 4), (base - 4, 4)), (72, 121)[i])
    T.put(box(LEFT, base - 1, EDGE, base - 1), 'ms_seaglaze', .8)
    # balcony: a tin roof, boards, posts that end on the rail
    T.put(box(LEFT - 1, roof - (2 if art else 1), EDGE + 1, roof), 'ms_steel', 2.6)
    T.put(box(LEFT - 1, roof - (2 if art else 1), EDGE + 1, roof - (2 if art else 1)), 'ms_steel', 4.8)
    T.lift(box(LEFT - 1, roof - 2, EDGE + 1, roof) & T.isa('ms_steel') & (XX % 6 == 2), .8)
    T.put(box(LEFT, roof + 1, EDGE, roof + 1), 'ms_wetbrick', 1.0)
    T.put(box(LEFT - 1, floor, EDGE + 1, floor), 'ms_paint_cream', 5.0)
    for x in (1, 13, 25, 49):
        T.put(box(x, roof + 1, x, floor - 4), 'ms_paint_cream', 3.6)
    for x in (49,):
        T.put(box(x, floor + 1, x, base - 1), 'ms_paint_cream', 3.0)


def rail(T, art):
    """The balcony's rail, in front of the reader's lap: a pale line on slim, quiet balusters."""
    f = PLAN[art]['floor']
    T.lift(box(LEFT, f - 2, EDGE, f - 1) & (XX % 3 == 1), -1.2)
    T.put(box(LEFT, f - 3, EDGE, f - 3), 'ms_paint_cream', 4.4)


def door(T, art, how):
    """The shop's door: 0 shut, 1 ajar, 2 open, when the light of the shop falls out."""
    f, b = PLAN[art]['floor'], PLAN[art]['base']
    a, z = DOOR
    T.put(box(a - 1, f + 2, z + 1, b - 1), 'ms_paint_cream', 3.4)
    T.put(box(a, f + 2, z, b - 1), 'ms_shelfwarm', whole(7.6 - .12 * (YY - f), 2))
    if how < 2:
        w = (6, 3)[how]
        T.put(box(a, f + 2, a + w, b - 1), 'ms_camellia', 2.0)
        T.put(box(a + 1, f + 4, a + w - 1, b - 6), 'ms_shelfwarm', 6.4)
        T.put(box(a + 1, b - 4, a + w - 1, b - 3), 'ms_camellia', 2.8)
        if how == 0:
            T.dot(z - 1, b - 5, 'ms_carngold', 7)
    T.put(box(a, b - 1, z, b - 1), 'ms_paint_cream', 4.6 if how == 2 else 3.0)


def pavement(T, art, p):
    """Wet paving: the dusk in it, and upside down the lights of the shop, broken into streaks."""
    P = PLAN[art]
    w = P['base']
    wet = YY >= w
    d = YY - w
    T.put(wet, 'ms_wetevening', whole(3.4 - .05 * d + .8 * (vn(XX / 7, YY * 1.7, 1.0, 8) - .5), 4))
    T.put(wet & (XX > LEFT) & (XX < EDGE) & (d < 13), 'ms_wetevening', whole(2.6 + .8 * (vn(XX / 6, YY * 1.9, 1.0, 9) - .5), 4))
    T.put(YY == w, 'ms_wetevening', 4.6)
    reach = 14 if art else 4
    for n, (a, b, s) in enumerate(((3, 9, 6.0), (13, 19, 5.6), (23, 46, 6.2))):
        for r in range(1, reach):
            y = w + r
            if y >= N:
                break
            wob = at_pose({0: 0, 8: 1, 16: 0, 24: 1}, (p + 5 * r + 3 * n) % BEATS)       # a row at a time, by one pixel
            if n < 2:                                                         # a narrow light: whole dashes of unlike length with bare rows between, for ragged gaps would turn into letters
                if r not in (3, 6, 8, 11, 12):
                    l, k = (int(3 * _hash(r, q, 70 + n)) for q in (1, 2))
                    T.put(box(a + l, y, b - k, y), 'ms_shelfwarm', s - .17 * r - .9 * (r % 2))
                continue
            for x in range(a, b + 1):
                hole = _hash(np.floor((x + 2 * r) / 3), r, 60 + n)
                if hole > .30 + .025 * r:
                    q = x + wob
                    if a <= q <= b:
                        T.dot(q, y, 'ms_shelfwarm', s - .17 * r - 1.4 * (hole < .55) - .5 * (r % 2))


RINGS = ((55, 3, 0), (33, 9, 9), (10, 12, 18), (49, 12, 23), (22, 7, 27), (60, 10, 13))


def rain(T, art, p):
    """Few slow strokes, uneven, none before the clock, and small rings where drops meet the pavement."""
    P = PLAN[art]
    for i in range(22 if art else 16):
        x = int(64 * _hash(i, 1, 90))
        y = int((64 * _hash(i, 2, 90) + 4 * p * (1 + i % 2) / 2) % 64)
        s = np.zeros((N, N), bool)
        s[max(0, y - 1 - i % 2):y + 1, x] = True
        s &= (YY < P['base'])
        if not art:
            s &= ~((XX > 8) & (XX < 56) & (YY < 29))
        s &= (XX > EDGE + 1) | (YY < P['top']) | ((YY > P['floor'] + 1) & T.isa('ms_seaglaze', 'ms_camellia'))      # none under the balcony's roof, none across the cornice or a lit window
        T.put(s, 'ms_wetevening', np.where(T.isa('ms_wetevening'), T.step + 1.6, 4.4))
    for x, d, q in RINGS:
        k = (p - q) % BEATS
        y = P['base'] + d
        if k < 3 and y < N:
            T.lift(box(x - k, y, x + k, y) & ~((k > 0) & (np.abs(XX - x) < k)), 1.4)


# ---- the people, fourteen rows high. Letters: h hair, H lit hair, s skin, n nose, m mouth, u smile, k neck, e eye
def ink(skin, hair):
    return dict(h=('ms_hair', hair), H=('ms_hair', hair + 1.3), s=('ms_skin', skin), n=('ms_skin', skin + .6), m=('ms_skin', skin - .9), u=('ms_skin', skin - .5), k=('ms_skin', skin - .9), e=('ms_hair', 0))


CROP = ['.hhhh.',
        'hhHHhh',
        'hhhsss',
        'hhsses',
        '.hsssn',
        '..smm.']
CROP_UP = ['.hhhs.',                                                          # looking up at the rain
           'hhHsss',
           'hhhses',
           'hhsssn',
           '.hssm.',
           '..sss.']
ELDER = ['.hhhh.',
         'hHHhhh',
         'hhhsss',
         'hhsses',
         'h.sssn',
         '..smm.']
CHILD = ['.hhhh.',
         'hhHhhh',
         'hhsess',
         'hhsssn',
         '..smm.']
READS = ['..hhhh.',                                                           # bent to the book
         '.hhHHhh',
         'hhhhhhs',
         'hhhhsss',
         '.hhsses',
         '..hsssn']
WATCHES = ['..hhhh.',                                                         # looking up from it, with a smile
           '.hhHHhh',
           'hhhhsss',
           'hhhsses',
           '..hsssn',
           '..ksus.']
BONE = 2.5                                                                    # a grown-up's; a child's arm is shorter, as its body is
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand


def arm(T, who, a, c, side, cloth, skin, dim=0.0, bone=BONE):
    """An arm of two bones of one length: a sleeve to the wrist and a hand of two pixels. a, c: the middles of the shoulder's and the hand's pixel."""
    e = elbow(a, c, bone, side)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    T.put(along(a, e, .6) | along(e, c, .5), cloth[0], cloth[1] - dim)
    x, y = int(np.floor(c[0])), int(np.floor(c[1]))
    T.put(box(x, y, x, y + 1), 'ms_skin', skin + .5 - dim)


WHO = {'buyer': dict(head=CROP, ink=ink(4.0, .5), coat=('ms_denim', 5.0), sleeve=6.4, legs=('ms_haywood', 4.0), brolly='ms_carngold'),
       'elder': dict(head=ELDER, ink=ink(6.0, 7.4), coat=('ms_cloth_plum', 4.2), sleeve=5.8, legs=('ms_denim', 2.6), brolly='ms_cloth_teal'),
       'child': dict(head=CHILD, ink=ink(5.6, 1.6), coat=('ms_coral', 4.6), sleeve=5.8, legs=('ms_denim', 3.0), brolly='ms_carnpurple')}
STRIDE = {0: ((-1, -1), (1, 1)), 1: ((0, -1), (0, 1)), 2: ((-1, -1), (0, 0))}   # columns of (knee, shoe) of the far and the near leg: stepping, passing, standing


def body(T, x, foot, who, face, step, head=None, tall=4):
    """Legs, coat and head of a person seen from the side; x: middle column."""
    W = WHO[who]
    far, near = STRIDE[step]
    for (k, s), dim in ((far, 1.0), (near, 0)):
        for j in range(1, tall):
            T.dot(x + face * (k if j < 2 else k // 2 if k < 0 else 0), foot - j, W['legs'][0], W['legs'][1] - dim)
        T.dot(x + face * s, foot, 'ms_hair', 1.0)
        T.dot(x + face * (s + 1), foot, 'ms_hair', 1.0)
    c, s = W['coat']
    h = tall                                                                  # rows of coat
    T.put(box(x - 1, foot - tall - h + 1, x + 1, foot - tall - h + 1), c, s + 1.0)
    T.put(box(x - 2 + (face > 0), foot - tall - h + 2, x + 1 + (face > 0), foot - tall), c, s) if tall > 3 else T.put(box(x - 1, foot - tall - h + 2, x + 1, foot - tall), c, s)
    T.put(box(x - 2, foot - tall, x + 2, foot - tall), c, s - .6)
    rows = head or W['head']
    T.sprite(rows, x - 3 if face > 0 else x - 2, foot - tall - h, W['ink'], face < 0)


OPEN = ['......t......',
        '.....LDD.....',
        '...LdDDDdD...',
        '..LLdDDDdDD..',
        '.LLdDDDDDdDD.',
        'dLLdDDDDDdDDd',
        'd...d...d...d']
SMALL = ['....t....',
         '...LDD...',
         '.LdDDDdD.',
         'dLdDDDdDd',
         'd..d.d..d']
HALF = ['...t...',
        '...D...',
        '..LdD..',
        '..LdD..',
        '.LLdDD.',
        '.LdDDd.',
        '.d.d.d.']


def brolly(T, x, tip, rows, name, face):
    """An umbrella from above its tip: a shallow dome, darker ribs, points at the rim."""
    T.sprite(rows, x - len(rows[0]) // 2, tip + len(rows) - 1, dict(D=(name, 5.0), L=(name, 6.6), d=(name, 3.4), t=('ms_steel', 6.0)), face < 0)


def shaft(T, hand, top):
    T.put(along(hand, top, .5), 'ms_steel', 6.0)


def passer(T, who, x, foot, step):
    """Somebody who walks by to the left under an open umbrella."""
    W = WHO[who]
    tall = 4 if who == 'elder' else 3
    y = foot - 2 * tall + 1                                                   # the row of the shoulder
    big = who == 'elder'
    bone = BONE if big else 2.0
    c = lambda i, j: (x - i + .5, y + j + .5)
    arm(T, who, c(1, 0), c(4, 2) if big else c(4, 1.3), -1, (W['coat'][0], W['sleeve']), W['ink']['s'][1], 1.2, bone)      # both hands on the shaft
    body(T, x, foot, who, -1, step, None, tall)
    hand = c(4, 1)
    shaft(T, (hand[0], hand[1] + 1), (hand[0], y - (9 if big else 8)))
    brolly(T, x - 2, y - (14 if big else 11), OPEN if big else SMALL, W['brolly'], -1)
    arm(T, who, c(0 if big else .6, .3), hand, -1, (W['coat'][0], W['sleeve']), W['ink']['s'][1], 0, bone)


def bag(T, x, y, face):
    """A paper bag of books, held in the arm: soft top edge, three books looking out."""
    T.sprite(['.t.l.', '.tpl.', 'BBBBB', 'dbbbb', 'dbbbb', 'dbbb.'], x - 2, y, dict(B=('ms_husk', 6.4), b=('ms_husk', 5.2), d=('ms_husk', 4.0), t=('ms_cloth_teal', 5.0), p=('ms_camellia', 4.4), l=('ms_paint_cream', 7.6)), face < 0)


def buyer(T, x, foot, how, step):
    """The customer. how: 'come' under the umbrella, 'fold' at the door, 'in' stepping inside, 'out' with the bag, 'peer' up at the rain from the doorstep, 'look' at it from the street, 'half' the umbrella going up, 'go' with it held over the bag."""
    W = WHO['buyer']
    face = 1 if how in ('come', 'fold', 'in') else -1
    y = foot - 7
    c = lambda i, j: (x + face * i + .5, y + j + .5)
    cloth, skin = (W['coat'][0], W['sleeve']), W['ink']['s'][1]
    side = face
    if how in ('come', 'fold', 'in'):
        arm(T, 'buyer', c(1, 0), c(4, 2) if how == 'come' else c(1.6, 4), side, cloth, skin, 1.2 if how == 'come' else 2.0)
        body(T, x, foot, 'buyer', face, step)
        if how == 'come':
            hand = c(4, 1)
            shaft(T, (hand[0], hand[1] + 1), (hand[0], y - 9))
            brolly(T, x + 2 * face, y - 14, OPEN, W['brolly'], face)
        else:
            hand = c(2, 4)
            furled(T, hand, foot, face)
        arm(T, 'buyer', c(0, .3), hand, side, cloth, skin)
        return
    body(T, x, foot, 'buyer', face, step, CROP_UP if how in ('peer', 'look') else None)
    if how in ('out', 'peer', 'look'):                                                # the shut umbrella hangs from the far hand, the bag lies in the near arm
        hand = c(-2, 4)
        furled(T, hand, foot, -face)
        arm(T, 'buyer', c(-1, .3), hand, side, cloth, skin, 1.0)
    else:
        hand = c(4, -1)
        if how == 'half':
            shaft(T, hand, c(6, -5))
            brolly(T, x + 7 * face, y - 11, HALF, W['brolly'], face)
        else:
            T.dot(x, foot - 13, 'ms_hair', 4.6)                               # wet hair: rain runs over it
            T.dot(x + face * (1 - 2 * step), foot - 15 - step, 'ms_wetevening', 8.0)
            shaft(T, hand, c(7, -8))
            brolly(T, x + 8 * face, y - 14, OPEN, W['brolly'], face)
        arm(T, 'buyer', c(1, .3), hand, side, cloth, skin, 1.0)
    bag(T, x + 4 * face, y + 5, face)
    arm(T, 'buyer', c(0, .3), c(3, 3), side, cloth, skin)


def browse(T, art, x, how):
    """The customer inside, seen through the shop window from the knees up. how: 'walk', 'reach' for a book, 'take' it down, 'back' to the door."""
    P = PLAN[art]
    a, b = SHOP[1]
    glass = box(a, P['floor'] + 3, b, P['base'] - 3)
    U = Tones()
    face = -1 if how == 'back' else 1
    foot = P['base'] + 1
    y = foot - 7
    W = WHO['buyer']
    c = lambda i, j: (x + face * i + .5, y + j + .5)
    cloth, skin = (W['coat'][0], W['sleeve']), W['ink']['s'][1]
    arm(U, 'buyer', c(1, 0), c(1.6, 4), face, cloth, skin, 2.0)
    body(U, x, foot, 'buyer', face, 2)
    hand = c(*{'walk': (1, 4), 'reach': (4, -2), 'take': (4, 1), 'back': (3, 2)}[how])
    if how in ('take', 'back'):
        px, py = int(hand[0]) + (face > 0) - 2 * (face < 0), int(hand[1]) - 2
        U.put(box(px, py, px + 1, py + 3), 'ms_cloth_teal', 4.4)
    arm(U, 'buyer', c(0, .3), hand, face, cloth, skin)
    stack(T, U, glass)


def furled(T, hand, foot, face):
    """The shut umbrella, held low by its crook, the point down."""
    x, y = hand
    T.put(along((x, y), (x + face * 2.6, foot - .4), .6), WHO['buyer']['brolly'], 5.4)
    T.dot(x + face * 3.1 - .5, foot, 'ms_steel', 6.0)


def reader(T, art, how):
    """The reader in a chair under the lamp, a book in both hands. how: 'read', 'watch', 'turn1', 'turn2'."""
    f = PLAN[art]['floor']
    x, y = 42, f - 6                                                          # the middle of the back and the row of the shoulder
    skin = 3.4
    wool = ('ms_cloth_red', 5.2)
    # the lamp on its cord
    r = PLAN[art]['roof']
    T.put(box(36, r + 1, 36, r + 1), 'ms_steel', 1.0)
    T.put(box(35, r + 2, 37, r + 2), 'ms_carngreen', 3.4)
    T.put(box(35, r + 3, 37, r + 3), 'ms_lamp', 9.0)
    # the chair, legs and lap
    T.put(box(x + 3, y, x + 3, f - 1), 'ms_haywood', 5.4)
    T.put(box(x - 1, f - 2, x + 3, f - 2), 'ms_haywood', 4.6)
    T.put(box(x - 1, f - 1, x - 1, f - 1), 'ms_haywood', 4.0)
    T.put(box(x - 4, f - 3, x + 2, f - 3), 'ms_denim', 4.6)
    T.put(box(x - 4, f - 2, x - 4, f - 1), 'ms_denim', 4.0)
    T.put(box(x - 6, f - 1, x - 4, f - 1), 'ms_hair', 1.0)
    T.put(box(x - 1, y, x + 1, y), *wool)
    T.put(box(x - 1, y + 1, x + 2, f - 4), wool[0], wool[1] - .4)
    c = lambda i, j: (x - i + .5, y + j + .5)
    # the far arm, the book, the near arm
    up = how == 'watch'
    arm(T, 'reader', c(0, 0), c(4, 1), -1, (wool[0], 4.0), skin, .4)
    T.sprite(WATCHES if up else READS, x - 3, y - 1, ink(skin, .4), True)
    T.put(box(x - 6, y + 1, x - 3, y + 1), 'ms_paint_cream', 8.0)              # the pages, and the cover under them
    T.put(box(x - 6, y + 2, x - 3, y + 2), 'ms_cloth_teal', 4.4)
    T.dot(x - 7, y, 'ms_paint_cream', 7.6)
    if how == 'turn1':
        T.dot(x - 4, y, 'ms_paint_cream', 8.6)
    if how == 'turn2':
        T.dot(x - 6, y, 'ms_paint_cream', 8.6)
    arm(T, 'reader', c(-.4, .4), c(3, 2), -1, (wool[0], 6.4), skin)


def shade(T, x, foot, base):
    """The dark reflection under somebody's feet: the lights of the shop are broken there."""
    for r in range(1, 9):
        w = 2 - (r % 3 == 0)
        T.lift(box(x - w, foot + r, x + w, foot + r) & (YY >= base) & T.isa('ms_shelfwarm', 'ms_wetevening'), whole(-(1.5 - .14 * r), 2))


# ---- the tale, by pose
BUYER = {0: (15, 'go'), 1: (13, 'go'), 2: (11, 'go'), 3: (9, 'go'), 4: (6, 'go'), 5: (3, 'go'), 6: (0, 'go'), 7: (-3, 'go'), 8: None,
         16: (-3, 'come'), 17: (1, 'come'), 18: (5, 'come'), 19: (9, 'come'), 20: (13, 'fold'), 21: (16, 'in'), 22: None,
         27: (16, 'out'), 28: (16, 'peer'), 29: (16, 'look'), 30: (16, 'half'), 31: (16, 'go')}
INSIDE = {22: (26, 'walk'), 23: (31, 'reach'), 24: (31, 'take'), 25: (27, 'back')}
OPENS = {0: 0, 20: 1, 21: 2, 22: 1, 23: 0, 25: 1, 26: 2, 30: 1, 31: 0}
READER = {0: 'watch', 7: 'read', 9: 'turn1', 10: 'turn2', 11: 'read', 28: 'watch'}


def still(art):
    if art not in _STILL:
        T = Tones()
        shop(T, art)
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = still(art)
    door(T, art, at_pose(OPENS, p))
    pavement(T, art, p)
    rain(T, art, p)
    if p in INSIDE:
        browse(T, art, *INSIDE[p])
    reader(T, art, at_pose(READER, p))
    rail(T, art)
    b = at_pose(BUYER, p)
    inside = b and b[1] in ('in', 'out', 'peer')
    if inside:
        buyer(T, b[0], P['base'], b[1], 2)
    for who, x0 in (('child', 59), ('elder', 49)):                            # they are five poses ahead, so that the street is clear before the customer comes back
        q = (p + 5) % BEATS
        x = x0 - 3 * q if q < 26 else x0 + 3 * (BEATS - q)
        if -9 < x < 72:
            shade(T, x, P['walk'], P['base'])
            passer(T, who, x, P['walk'], p % 2)
    if b and not inside:
        shade(T, b[0], P['near'], P['base'])
        buyer(T, b[0], P['near'] - (1 if b[1] in ('fold', 'look', 'half') else 0), b[1], 2 if b[1] in ('fold', 'look', 'half') else p % 2)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'books on the square')


if __name__ == '__main__':
    skies = {'wet evening': [(r, pk.shade('ms_wetevening', s)) for r, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
