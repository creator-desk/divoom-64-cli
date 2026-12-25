"""pollen-day: a cat walks up over a parked car that lies under yellow pine pollen, leaves one line of paw prints, and sits down on the only clean boards in the street, until the pines let go again; design seven of the North Carolina series, for 9 April 2028, on a 64x64 LED panel.

The picture. Noon in a gold haze, somewhere in Raleigh. Dark pines hang over a street. A small rounded blue car stands at the kerb, seen from the side and a little from above, so that its whole upper side shows: bonnet, windscreen, roof, rear window. There the pollen lies as dust, a dull greenish yellow in soft patches that run out unevenly; the car's own blue shows at the rims, in thin places and on its side. Behind it stands a house with grey-blue boards and a porch; the film lies on the boards, on the steps, on the rim of a birdbath, along the kerb and on the hedge. On the porch a young man with short black dreadlocks and a lilac shirt sweeps. The cat is grey and white.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The porch is almost swept. The cat comes over the bonnet, up the windscreen, along the roof and down the back, and every step wipes the film down to the blue. It leaps onto the porch, looks at the swept boards and sits down on them, its paws yellow. The young man stands the broom beside him and looks at the cat. Then the wind: the pines stir one after the other, and a wide thin sheet of gold air sinks out of them over everything. He shuts his eyes. The prints fill up, the swept boards are yellow again, and so is the cat's back. He laughs, the cat shakes itself, gets down and trots off behind the car, only the tip of its tail in sight, and he starts to sweep.

How the loop closes. By the pollen itself: what the cat and the broom have wiped off, the pines put back. Behind the car the cat has walked to the front again and hops onto the bonnet, and the porch is nearly swept when it reaches the roof.

The face and the art version. The street, the car, the people and the story are the same in both, eight rows higher on the art version, which shows more of the street in front. On the face the crowns close to one calm dark wall that carries clock and date in the light text pair; nothing changes there above row 28. On the art version one sees into the crowns, with trunks and gold air between the boughs, and the gust starts higher.

Scale, 9.6 px to the metre for all that stands together. The car is 40 px long for the 38 of a true one of 4.0 m and 15 px high for 1.5 m, with 5 rows of upper side behind its edge; its wheels are 6 px, 0.63 m. The young man is 17 px, 1.77 m, his arm 6.2 px from shoulder to hand, 0.65 m. The birdbath is 7 px, 0.73 m. Larger than life, because the story turns on them: the cat stands 5 px at the shoulder for the 2.4 of a true one, and a print is one or two px wide for a third of a pixel, with one print every 4 or 5 px, all in one line.

Facts, from pages that were read or from a search engine's extract of them. NC State Extension, on the pine pollen season: tree pollen peaks between late March and early April; pine is the most visible part of it and makes the yellow dust on cars and decks; its grains are two to three times larger than those of hardwoods; counts rise after sunrise and wind lifts the grains. NC State Extension Publications: the pollen settles as a yellow film on cars, pavements and furniture. The North Carolina State Climate Office, on April 2019: a yellow cloud over the landscape, and windy days that spread it. A field guide to tracks on the domestic cat: front print 1.5 by 1.375 inches. Encyclopedia pages: a cat stands 23 to 25 cm at the shoulder and sets the hind paw close to the print of the fore paw. Data sheets of five small hatchbacks: 3.88 to 4.07 m long, 1.43 to 1.51 m high.

Where it departs from them. A gust in life is a matter of seconds and needs many to lay a film as thick as this one; here one does it. The car is of no make and has no plate, and house, garden and street are our own and copy no real place.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'pollen-day'
FRAMES, SPEED = 48, 200
META = {"title": "Pollen Day", "category": "creative",
        "description": "Early April in Raleigh, North Carolina, and everything lies under a thin yellow film of pine pollen. The porch is almost swept. Then the cat comes up over the bonnet, the windscreen and the roof, leaves one neat line of paw prints all along the car, and sits down on the only clean boards in the street. The young man looks at her. The pines look at them both, and let go again. "
                       "#northcarolina #raleigh #cat #spring #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nc_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'nc_pineshade': pk.make_ramp(['#0E2024', '#1C3C36', '#345E48', '#668656', '#AEB472', '#EEE8B8']),
    'nc_boatplank': pk.make_ramp(['#4E2A24', '#8E5632', '#C88C4E', '#E8BC7C', '#F8E0B0', '#FFF8E2']),
    'nc_pollennoon': pk.make_ramp(['#587884', '#90A48E', '#C4C286', '#E6DA94', '#F8EEBC', '#FFFCE6']),
    'nc_pollenstone': pk.make_ramp(['#4A4848', '#7A7660', '#ACA468', '#D2C872', '#ECE4A0', '#FCFADA']),
    'nc_clinicwall': pk.make_ramp(['#2C465C', '#567890', '#8EACB8', '#C2D6D4', '#E8F0E8', '#FEFEF8']),
    'nc_pollendust': pk.make_ramp(['#223C62', '#4C7CB0', '#8A9A88', '#BAB46C', '#D8D094', '#F6F2CE']),
    'nc_pinebark': pk.make_ramp(['#241A22', '#4C322E', '#7E5440', '#AC8060', '#D8B88C', '#F6E8C8']),
    # ---- carried over through Thailand's opener from earlier series, colours unchanged
    'nc_skinbrown': pk.make_ramp(['#26121F', '#54302C', '#8A5436', '#B87E52', '#E0B082', '#FCE4C2']),
    'nc_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'nc_newgrass': pk.make_ramp(['#2C2652', '#48486A', '#5A7854', '#92A652', '#D0CA78', '#F6EAB6']),
    'nc_palestone': pk.make_ramp(['#3E3450', '#6E5A6C', '#A48A84', '#CEB294', '#EAD4AC', '#FCF0D2']),
    'nc_asphalt': pk.make_ramp(['#12182C', '#262E44', '#444C5E', '#6E747E', '#A4A4A2', '#DCD6C6']),
    'nc_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'nc_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'nc_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nc_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nc_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nc_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'nc_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'nc_barncat': pk.make_ramp(['#0A0A16', '#1C1A2A', '#38324A', '#6A6072', '#AEA09A', '#F2E6D0']),
})
# drawn in quarter steps
FINE = ('nc_pineshade', 'nc_pollennoon', 'nc_clinicwall',)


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


# the canvas: 64 columns and H rows; the face shows its first 64 rows, the art version its last 64
H = 72
YY, XX = np.mgrid[0:H, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade follow each material's own ramp. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((H, N), -1.0)
        self.name = np.full((H, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (H, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < H:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((H, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    x, y = int(round(x0 + i)), int(round(foot - len(rows) + 1 + j))
                    self.dot(x, y, legend[ch][0], legend[ch][1])
                    if 0 <= x < N and 0 <= y < H:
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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def near_px(v):
    return int(np.floor(v + .5))


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])))) or 1
    return [(near_px(a[0] + (b[0] - a[0]) * i / n), near_px(a[1] + (b[1] - a[1]) * i / n)) for i in range(n + 1)]


# ---- the plan, 9.6 px to the metre. The car's wheels stand on row GROUND, the porch boards are seen on rows 47 to 50, the young man stands on row BOARD
GROUND, BOARD = 61, 49
BARK, PINE, HAZE, FILM, STONE, BLUE, WALL = 'nc_pinebark', 'nc_pineshade', 'nc_pollennoon', 'nc_pollendust', 'nc_pollenstone', 'nc_paint_blue', 'nc_clinicwall'

# ---- the car, facing left: the row of the near edge of its upper side, by column; the upper side is seen DEEP rows deep behind it
EDGE = ((2, 55), (3, 54), (5, 53), (11, 52), (12, 51.4), (18, 46.4), (20, 46), (33, 46), (35, 46.6), (39, 51.8), (40, 53), (41, 55))
DEEP = 5
FRONT, TAIL = 2, 41
WHEELS = (10, 34)


def edge(x):
    return np.interp(x, [a for a, _ in EDGE], [b for _, b in EDGE])


def tread(x):
    """The row on which a paw stands on the car at column x: the middle of its upper side."""
    return near_px(edge(x)) - 3


def car(T):
    e = np.floor(edge(XX) + .5)
    on = (XX >= FRONT) & (XX <= TAIL)
    T.put(box(3, GROUND, 41, GROUND + 1), 'nc_asphalt', 1.4)                    # its shadow
    side = on & (YY >= e) & (YY <= GROUND - 2)
    T.put(side, BLUE, whole(np.interp(YY, (51, 54, 59), (5.0, 4.2, 2.8)), 2))
    T.put(side & (YY == 55) & (XX > 3) & (abs(XX - 23) > 1), BLUE, 5.4)                            # a crease along the doors
    T.put(on & (YY == GROUND - 2), BLUE, 1.6)
    # the dust: thickest along the middle of the upper side, in soft patches; at the rims and in thin places the blue shows, and it runs out unevenly
    top = on & (YY < e) & (YY >= e - DEEP)
    T.put(top, BLUE, whole(np.interp(YY - e, (-DEEP, -1), (4.6, 5.4)), 2))
    glass = top & (YY > e - DEEP) & (((XX >= 12) & (XX <= 18)) | ((XX >= 36) & (XX <= 39)))
    T.put(glass, 'nc_glass', 3.4)                                             # windscreen and rear window
    low = 2.6 * (vn(XX, XX * 0, 2.6, 41) - .5)
    lie = np.interp(YY - e - low, (-DEEP - 1, -DEEP + 1, -3, -1, 1.2), (2.6, 5.4, 5.9, 4.9, 1.8)) + 3.0 * (vn(XX * .8, YY * 1.3, 2.6, 33) - .5) - .6 * glass
    lie = whole(np.minimum(lie, 6.0))
    T.put(on & (YY >= e - DEEP) & (YY <= e + 2) & (lie >= 3), FILM, lie)
    # two side windows
    for a, b in ((14, 22), (24, 34)):
        w = (XX >= a) & (XX <= b) & (YY > e) & (YY <= 50)
        T.put(w, 'nc_glass', whole(1.6 + .8 * ((XX + YY) % 9 < 2), 2))
        T.put(w & (YY == 50), FILM, 3.0)                                      # some lies along the sill
    T.put(box(23, 51, 23, 58), BLUE, 2.6)                                     # the door, and its handle
    T.put(box(20, 53, 21, 53), BLUE, 6.4)
    T.put(box(2, 55, 2, 56), 'nc_cloth_white', 7.0)                           # lamps, seen from the side
    T.put(box(41, 54, 41, 55), 'nc_cloth_red', 4.2)
    T.put(box(1, 58, 3, 58) | box(40, 58, 42, 58), BLUE, 1.8)
    for x in WHEELS:
        d = np.hypot(XX - x, YY - (GROUND - 3))
        T.put((d <= 4.1) & (YY >= 55) & (YY <= GROUND - 2), BLUE, .8)
        T.put(d <= 3.2, 'nc_asphalt', 1.2)
        T.put(d <= 1.5, 'nc_asphalt', 6.4)
        T.put(d <= .5, 'nc_asphalt', 3.6)


# ---- the prints: one line, a step every four or five columns, left and right only one row apart
STEPS = ((5, 2), (9, 2), (14, 1), (18, 2), (22, 2), (27, 2), (31, 2), (35, 1), (38, 2))        # column and width


def filled(p, row):
    """How far the pollen of the gust has filled what lies at a row: 0 not yet, 1 as before."""
    return float(np.clip((p - 9.5 - (row - 31) / 3) / 2, 0, 1)) if 9 <= p < 26 else 0.0


def prints(T, p):
    """The line over the car: a print stands where the cat has stepped, from the pose in which it has gone past until the gust has filled it."""
    for i, (x, w) in enumerate(STEPS):
        done = (p - 26) % 32 if p >= 26 or p < 24 else -1                      # poses since the cat jumped up
        if done * 3 + 1 < x:
            continue
        f = filled(p, tread(x))
        if f >= 1 or 20 <= p < 26:
            continue
        for u in range(w):
            T.dot(x + u, tread(x + u) - i % 2, FILM, .2 + 4.8 * f)


# ---- the porch
CLEAN = {0: 42, 9: 42, 22: 50, 24: 48, 26: 46, 29: 44, 31: 43}
LAST = 52


def boards(T, p):
    """The porch floor: the film, the swept piece with its grain, the little heap before the broom, and what the cat brings in."""
    y0, y1 = 47, 50
    T.put(box(34, y0, 63, y1), STONE, whole(4.8 - .5 * (vn(XX, YY * 2, 3.0, 31) > .6), 2))
    a = at_pose(CLEAN, p)
    for y in range(y0, y1 + 1):
        f = filled(p, y)
        if f < 1 and not 20 <= p < 22:
            m = box(a + (y1 - y) // 2, y, LAST, y)
            T.put(m, 'nc_denim', whole(4.4 - .8 * ((y - y0) % 2) , 2))
            if f:
                T.put(m & (_hash(XX, YY, 3) < f), STONE, 4.4)
    if p >= 22 or p < 4:
        for u, v in ((-1, 0), (-2, 0), (-1, -1)):
            T.dot(a + u, y1 - 1 + v, STONE, 6.2)
    if 6 <= p < 20:
        for x, y in ((42, 49), (45, 48)):
            if filled(p, y) < 1:
                T.dot(x, y, STONE, 6.0)
                T.dot(x + 1, y, STONE, 6.0)


def house(T):
    T.put(box(35, 31, 63, 47), WALL, 3.4)
    T.put(box(35, 31, 63, 47) & (YY % 3 == 1), WALL, 3.0)                      # boards one over the other
    T.put(box(35, 31, 63, 32), WALL, 1.8)                                     # shade under the eave
    T.put(box(42, 33, 47, 37), 'nc_cloth_white', 6.0)                          # the window
    T.put(box(43, 34, 46, 36), 'nc_glass', 2.0)
    T.put(box(43, 34, 46, 34), 'nc_glass', 3.0)


def roof(T):
    r = 27 + (XX < 35)
    T.put((XX >= 31) & (YY >= r) & (YY <= 29), 'nc_asphalt', whole(3.2 + .6 * (vn(XX, YY, 2.6, 4) > .5), 2))
    T.put((XX >= 31) & (YY == r), STONE, 3.6)
    T.put((XX >= 31) & (YY == 30), 'nc_cloth_white', 5.6)


def porch(T):
    """What stands before the boards: skirt, steps, posts, rail and birdbath."""
    T.put(box(34, 51, 63, 51), 'nc_cloth_white', 5.0)
    T.put(box(34, 52, 63, 56), 'nc_livewoods', 1.4)
    for y, a, b in ((53, 43, 51), (55, 43, 52)):
        T.put(box(a, y - 1, b, y), STONE, 4.8)
        T.put(box(a, y, b, y), STONE, 2.0)
    for x in (39, 62):
        T.put(box(x, 31, x, 50), 'nc_cloth_white', 6.4)
        T.put(box(x + 1, 31, x + 1, 50), 'nc_cloth_white', 4.8)


def birdbath(T):
    x, y = 58, 59
    for j, (a, b) in enumerate(((-4, 4), (-4, 4), (-3, 3), (-1, 1), (0, 1), (0, 1), (-2, 2))):
        T.put(box(x + a, y - 6 + j, x + b, y - 6 + j), 'nc_hardstone', 5.6 - .35 * j)
    T.put(box(x - 4, y - 6, x + 4, y - 6), STONE, 6.4)
    T.put(box(x - 2, y - 6, x + 1, y - 6), 'nc_glass', 6.0)


# ---- the pines
def pad(T, x, y, w, h, s, seed, lit=1.0):
    """One bough of a pine from the side: a wide level mass of needles, lighter on top, ragged below, its edge yellow with the flowers that shed."""
    i = XX - x
    top = y + np.round(h * .5 * (np.abs(i) / (w / 2)) ** 2 + 3.2 * vn(i + 40, 0 * i, 2.2, seed) - 1.6)
    low = y + h - np.round(h * .45 * (np.abs(i) / (w / 2)) ** 2) + np.round(2.6 * _hash(i, 0 * i, seed + 2)) - 1
    on = (np.abs(i) <= w / 2) & (YY >= top) & (YY <= low)
    T.put(on, PINE, whole(s + lit * np.interp(YY - top, (0, 1, 2, 4), (1.3, .7, 0, -.7)) + 1.5 * (vn(i, YY * 2.2, 2.0, seed) - .5), 2))
    T.put(on & (YY == top) & (_hash(i, 0 * i, seed + 5) > .78), STONE, 3.2)


# the boughs: middle, top row, width, height, tone; those of the face hang at its sides and under the text
BOUGHS = {False: ((3, 21, 13, 6, 2.4), (62, 14, 11, 6, 2.2), (60, 21, 15, 5, 2.6), (8, 30, 17, 5, 3.0), (24, 30, 15, 4, 2.8)),
          True: ((5, 6, 23, 8, 1.8), (30, 7, 28, 8, 2.0), (56, 6, 25, 9, 1.8), (18, 13, 22, 8, 2.2), (43, 14, 25, 8, 2.2), (0, 17, 21, 8, 2.4), (62, 18, 19, 8, 2.4), (28, 20, 21, 7, 2.6), (9, 24, 19, 7, 2.8), (45, 22, 17, 5, 2.6), (25, 27, 15, 5, 2.8))}


def pines(T, art):
    if art:
        T.put(YY < 33, HAZE, whole(np.interp(YY, (8, 33), (3.2, 4.4)), 4))
        far = vn(XX * .8, YY * 1.5, 4.0, 53)
        T.put((YY < 31) & (far > np.interp(YY, (8, 14, 24, 28), (.44, .1, .1, .44))), PINE, whole(4.6 + .5 * (far > .6), 2))     # the trees behind, in the haze
        for x, w in ((18, 2), (40, 2), (55, 2)):
            T.put(box(x, 0, x + w - 1, 36), BARK, 4.0)
        return
    T.put(YY < 33, HAZE, 4.4)
    low = 28 + 3.0 * (vn(XX, XX * 0, 5.0, 5) - .3)
    n = vn(XX, YY * 1.4, 5.0, 21)
    s = np.interp(YY, (0, 12, 25, 31), (1.0, 1.4, 2.0, 2.8)) + np.where(n > .6, .25, 0) - np.where(n < .36, .25, 0)
    T.put(YY < low, PINE, whole(s, 4))


def boughs(T, p, art):
    for i, (x, y, w, h, s) in enumerate(BOUGHS[art]):
        dx = -1 if p in (9 + i % 4, 10 + i % 4) and (art or i != 2) else 0       # one after the other they are shaken; on the face not the one that reaches to the date
        pad(T, x + dx, y, w, h, s, 3 * i + 1)


def garden(T):
    """Behind the car on the left: the gold air, a far trunk or two, a hedge, a strip of lawn, the pavement; before it the street."""
    T.put(box(0, 30, 34, 60), HAZE, whole(4.4 - (YY - 30) * .04, 4))
    far = 34.5 - 4.5 * vn(XX, XX * 0, 2.6, 19)
    T.put((XX < 35) & (YY >= far) & (YY < 45), HAZE, whole(2.4 + .5 * (vn(XX, YY, 2.2, 23) > .5), 4))    # far trees in the gold air
    for x, w, s in ((12, 2, 3.2), (30, 1, 3.8), (21, 1, 4.0)):
        T.put(box(x, 28, x + w - 1, 42), BARK, s + 1)
    h = 37 + 2.4 * vn(XX, XX * 0, 4.0, 8)
    T.put((XX < 35) & (YY >= h) & (YY < 58), 'nc_livewoods', whole(3.4 - .8 * (vn(XX, YY, 2.6, 12) > .55), 2))
    T.put((XX < 35) & (YY >= h) & (YY < h + 1), STONE, 3.4)                    # yellow on the hedge, too
    T.put(box(4, 0, 6, 56), BARK, 2.4)
    T.put(box(4, 0, 4, 56), BARK, 4.0)
    T.put(box(0, 56, 63, 57), 'nc_newgrass', whole(5.0 + .8 * (vn(XX, YY, 2.4, 6) > .5), 2))
    T.put(YY >= 58, STONE, 4.6)
    T.put(YY >= 60, 'nc_asphalt', whole(4.2 - .4 * (vn(XX * .5, YY, 2.6, 7) > .55), 2))
    d = (YY - 60) + 1.6 * vn(XX, YY * 0, 6.0, 3)
    T.put((YY >= 60) & (d < 2), STONE, 3.4)
    T.put((YY >= 63) & (vn(XX * .16, YY, 1.5, 14) > .6), STONE, 1.6)


# ---- the cat, facing right; its feet are the last row
CATINK = dict(g=('nc_barncat', 5.4), G=('nc_barncat', 4.2), w=('nc_cloth_white', 8.4), v=('nc_cloth_white', 3.6), e=('nc_barncat', .4), n=('nc_palestone', 4.4), p=('nc_cloth_white', 7.6), q=('nc_barncat', 3.4), y=(STONE, 5.6), Y=(STONE, 4.4))
WALK = {0: ['g......g.g', 'g......gggg', 'g......gegn', '.gggggggwww', '.ggggggww..', '.gwwwwwww..', 'g..q..w..v.', 'p..q..p..v.'],
        1: ['.g.....g.g', 'g......gggg', 'g......gegn', '.gggggggwww', '.ggggggww..', '.gwwwwwww..', '..g.q.w.v..', '..p.q.p.v..']}
SIT = ['..g.g..', '..gggg.', '..gegn.', '..gwww.', '.gggw..', '.ggww..', 'gggww..', 'gggwy..', '.ggyyy.']
DUSTY = ['..Y.g..', '..ggYg.', '..gegn.', '..gwww.', '.Yggw..', '.gYww..', 'Yggww..', 'gggwy..', '.ggyyy.']
LEAP = ['.......g.g.', 'gg.....gggg', '..g....gegn', '..ggggggwww', '.gggggwww..', 'Gg.wwww.vw.', 'Yy.......Yy']


def cat(T, p):
    if p >= 27 or p < 5:                                                      # along the car: every leg on its own row, the head as one piece
        x = 9 + 3 * ((p - 27) % 32)
        rows = WALK[p % 2]
        base = [tread(x - 5 + i) for i in range(11)]
        a, b = tread(x - 4), tread(x + 3)
        for i in range(11):
            by = near_px(a + (b - a) * (max(i, 1) - 1) / 7) if i < 7 else b
            if rows[7][i] != '.':                                             # a leg reaches from the belly to its own paw
                for y in range(by - 1 if i < 9 or base[i] == by else max(by - 3, min(by - 2, base[i] - 1)), base[i]):
                    T.dot(x - 5 + i, y, *CATINK[rows[6][i]])
            for j, row in enumerate(rows):
                ch = row[i] if i < len(row) else '.'
                if ch in CATINK and j != 6:
                    T.dot(x - 5 + i, (base[i] if j == 7 else by) - 7 + j, *CATINK[ch])
        return
    if p == 26:
        T.sprite(LEAP, 1, 49, CATINK)
    elif p == 5:
        T.sprite(LEAP, 36, 47, CATINK)
    elif p == 6:
        T.sprite(WALK[1], 38, 48, CATINK)
    elif p < 21:
        T.sprite(DUSTY if 15 <= p < 20 else SIT, 41, 49, CATINK)
        if p == 20:                                                           # and shakes it off
            for x, y in ((40, 43), (42, 41), (46, 38), (49, 41), (39, 46)):
                T.dot(x, y, STONE, 6.0)


def behind(T, p):
    """The way back: down from the porch and along the far side of the car, only the tail in sight."""
    if p == 21:
        T.sprite(WALK[0], 36, 53, CATINK, True)
    elif p == 22:
        T.sprite(WALK[1], 28, 55, CATINK, True)
    elif p in (24, 25):
        x = 11 if p == 24 else 6
        for y in (45, 46, 47, 48):
            T.dot(x + (y == 45), y, *CATINK['g'])


# ---- the young man, drawn facing right on a sheet of his own round column X0, his shoes on row Y0
X0, Y0 = 32, 40
ARM = 3.1                                                                     # each of the two bones
SKIN, SHIRT = 'nc_skinbrown', 'nc_cloth_plum'
MAN = dict(s=(SKIN, 4.6), n=(SKIN, 4.6), m=(SKIN, 4.0), M=(SKIN, 2.8), e=('nc_hair', 0), d=(SKIN, 2.2), h=('nc_hair', 1.2), H=('nc_hair', 2.8), w=(SHIRT, 6.0), v=(SHIRT, 4.8), b=('nc_hair', 2.0))
HEAD = ['..HhHh..', '.hHhHhH.', 'HhHhHss.', 'HhHhses.', 'HhHhsssn', 'HhHssmm.', '.hMssss.']
ARMS = []


def joint(a, c, bone, side):
    """The elbow or knee between a and c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'{c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    d = d or 1
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def limb(T, a, c, side, far):
    """An arm in a long sleeve from shoulder a to hand c, with a fist two pixels each way."""
    b = joint(a, c, ARM, side)
    ARMS.append((a, b, c))
    ramp, s = MAN['v' if far else 'w']
    for q in stroke(a, b) + stroke(b, c)[:-1]:
        T.dot(*q, ramp, s - .4 if far else s + 1.4)
    x, y = near_px(c[0]), near_px(c[1])
    for i, j in ((0, 0), (1, 0), (0, -1), (1, -1)):
        T.dot(x + i, y + j, SKIN, 4.0 if far else 5.0)


def broom(T, top, foot):
    """A broom: a pale pole and a flat head of straw that stands on the boards."""
    end = (foot[0] - (foot[0] - top[0]) * .2, foot[1] - 3)
    for q in stroke(top, end):
        T.dot(*q, 'nc_boatplank', 6.8)
    x = near_px(foot[0])
    for j, (a, b) in enumerate(((-1, 0), (-1, 1), (-1, 1))):
        for i in range(a, b + 1):
            T.dot(x + i, foot[1] - 2 + j, 'nc_boatplank', 4.6 - .8 * (i % 2) if j else 1.6)


# pose: top and foot of the broom, where along it the far and near hand hold it (None: the near arm hangs), lean, face
HOW = {'pull': ((4.3, -8.6), (9.0, 0), (.32, .06), 0, ''), 'push': ((5.3, -8.6), (10.6, 0), (.32, .06), 1, ''),
       'hold': ((5.9, -11.2), (5.4, 0), (.1, None), 0, ''), 'shut': ((5.9, -11.2), (5.4, 0), (.1, None), 0, 'shut'), 'laugh': ((5.9, -11.2), (5.4, 0), (.1, None), 0, 'laugh')}


def young_man(T, how):
    top, foot, (f, n), lean, face = HOW[how]
    top, foot = (X0 + top[0], Y0 + top[1]), (X0 + foot[0], Y0)
    hip, sh = Y0 - 6, Y0 - 10
    sx = X0 + lean
    on = lambda t: (top[0] + (foot[0] - top[0]) * t, top[1] + (foot[1] - top[1]) * t)
    far, near = (sx + 1.4, sh + .4), (sx - .4, sh + .4)
    for k in (1, 0):                                                          # legs, the far one first
        x = X0 + (1 if k else -1)
        for y in range(hip, Y0):
            for i in (0, 1):
                T.dot(x + i, y, 'nc_palestone', 2.4 if k else 1.6)
        for i in (0, 1, 2) if k else (0, 1):
            T.dot(x + i, Y0, *MAN['b'])
    limb(T, far, on(f), 1, True)
    broom(T, top, foot)
    x, y = near_px(on(f)[0]), near_px(on(f)[1])
    for i, j in ((0, 0), (1, 0), (0, -1), (1, -1)):                            # the far fist closes round the pole
        T.dot(x + i, y + j, SKIN, 4.2)
    for j in range(5):
        T.sprite(['vwwww' if j else '.wwww'], X0 - 2 + (lean if j < 3 else 0), sh + j, MAN)
    head = [r.replace('e', 'd') if face else r for r in HEAD]
    if face == 'laugh':
        head = [r.replace('mm', 'MM') for r in head]
    T.sprite(head, sx - 4, sh - 1, MAN)
    limb(T, near, (near[0] - 1.6, near[1] + 5.4) if n is None else on(n), 1, False)


ACT = {0: 'pull', 2: 'push', 3: 'pull', 4: 'hold', 13: 'shut', 18: 'hold', 19: 'laugh', 22: 'pull', 23: 'push', 24: 'pull', 25: 'push', 26: 'pull', 28: 'push', 29: 'pull', 31: 'push'}
WHERE = {0: 54, 4: 56, 26: 55, 29: 54}


def place(T, L, cx, foot, d):
    """Set a sheet down: its middle column on cx, its shoes on row foot, facing right (d 1) or left (-1)."""
    for y, x in zip(*np.nonzero(L.name >= 0)):
        T.dot(cx + d * (x - X0), foot + y - Y0, L.names[L.name[y, x]], L.step[y, x])


def veil(im, p, art):
    """The gust: one wide thin level sheet of gold air that sinks from the boughs to the street and thins out on its way."""
    if not 9 <= p <= 22:
        return
    mid = 26 + 3 * (p - 9) + 1.6 * np.sin(XX / 9.0 + p * .5) + .8 * np.sin(XX / 4.1 - p * .7)
    a = np.clip(1.15 - np.abs(YY - mid) / 4.0, 0, 1) * min(1, (p - 8) / 2, (23 - p) / 2)
    a = np.where((YY >= 29) | art, a, 0) * np.where((XX >= 35) & (YY >= 31) & (YY <= 50), np.where(YY < 43, .25, .5), 1)      # thinner under the porch roof
    im += (np.round(a * 5) / 5 * np.interp(p, (14, 20), (.45, .26)))[..., None] * (np.array(rgb('#EEE29C'), float) - im)


START = 2                                                                     # the loop opens with the cat well along the roof and its prints behind it


def scene(p, art):
    p = (p + START) % BEATS
    T = still(art).copy()
    boards(T, p)
    porch(T)
    birdbath(T)
    L = Tones()
    ARMS.clear()
    young_man(L, at_pose(ACT, p))
    place(T, L, at_pose(WHERE, p), BOARD, -1)
    behind(T, p)
    car(T)
    prints(T, p)
    cat(T, p)
    boughs(T, p, art)
    im = np.zeros((H, N, 3))
    T.lay(im)
    veil(im, p, art)
    return im[H - N:] if art else im[:N]


_STILL = {}


def still(art):
    if art not in _STILL:
        T = _STILL[art] = Tones()
        garden(T)
        pines(T, art)
        house(T)
        roof(T)
    return _STILL[art]


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the gust')


if __name__ == '__main__':
    skies = {'the pines': [(y, pk.shade('nc_pineshade', s)) for y, s in ((0, 1.0), (12, 1.4), (25, 2.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
