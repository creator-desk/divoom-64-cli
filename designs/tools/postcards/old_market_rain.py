"""old-market-rain: long iron awnings run along brick warehouses in Omaha's Old Market on a rainy evening; a flower seller tucks tulips under a cloth, a saxophone player plays in a lit doorway, and lamps and windows stand on their heads in the wet brick pavement; one tulip will not stay under, it wants to hear the music. For the Nebraska series, 25 March 2029, on a 64x64 LED panel.

The picture. One long flat iron canopy, hung from small plates on the wall by straight slanting rods, runs from edge to edge of an old brick warehouse; past the corner, against a blue-violet sky, stands the next warehouse with one tall lit window. Above and in front of it the evening is wet and blue. Under it, dry and golden: two buckets of yellow, white and pink tulips looking out from under a dull olive cloth; the seller, light brown of skin, with black hair in a low knot, in an ivory jumper and a green bib apron; a second stand, one wide tub of pink, yellow and red tulips under a smaller cloth, before a tall warm window; and in an open doorway the player, dark-skinned, with close-cropped black hair, in a cobalt jacket, with a tenor saxophone on a strap. In front, windows and lamps lie as soft upright columns straight under what they mirror, cut by a few level ripples.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The canopy leaks at the seam between two sheets, a drop at a time. A red tulip leans out from under the cloth towards the doorway and nods with the bell of the saxophone: bell up, flower up. A drop lands on its head. The seller tucks it in. The music goes on, and out it comes again; another drop, and it is tucked in once more, with the corner of the cloth drawn down. Then the player stops, lowers the horn and looks. In the silence the tulip creeps out by itself, farther than before, and waits. Both look at it. The seller gives in and folds the cloth down over the rim of the tub, so that the whole bunch can listen, and the player starts again.

How the loop closes. A drop hits the tulip once more, and the seller pulls the cloth back over the bunch; the stubborn one stays out, as in frame 0. Nothing is picked, given away or lost, so nothing has to come back. The tulip leans out for a reason: a cut tulip goes on growing and bends to the light, and the light is the doorway with the music in it.

The face. Clock and date stand on the calm dark brick above the canopy in the light text pair, with no window or lamp behind them. The canopy hangs at row 28 and everybody stands under it, whole. Nothing changes at columns 10-54 above row 28: rain falls there only beside the warehouse and in front, over the street. The art version stands five rows higher, hangs the canopy at its proper height and shows the windows of the storey above, rain falling past them, and more of the wet bricks.

Facts, each from a page that was read. Wikipedia on the Old Market: brick paving from the turn of the 20th century, metal coverings over the sidewalks on many of the buildings, two to six storeys, and performers with music on the sidewalks. U.S. Climate Data, normals of 1991 to 2020 for Omaha in March: 52 degrees Fahrenheit by day and 30 by night, 1.79 inches of rain and melted snow on 8 days. Saxtalk: a tenor saxophone is about 36 inches long with neck and mouthpiece, an alto 25.5. M Florist: Triumph tulips have stems of 16 to 20 inches, Darwin hybrids of 22 to 26; cut stems grow 1 to 3 inches more and bend to the light. Gardenista: a galvanized flower bucket of 14 inches. Wikipedia on storeys: about 3.9 m from floor to floor in commercial buildings.

Sizes. 12 px to the metre. A grown person of 1.75 m is 21 px. The tenor of 0.91 m is 11 px, and it is drawn 11 high. A bucket of 0.36 m is 4 px, drawn 5; the tub is as high and 7 px wide. The longest stem is about 8 px, 0.66 m, a tall Darwin hybrid. The sill of the upper windows lies 41 px over the pavement, 3.4 m.

Where it departs from them. A tulip's cup is 3 px, some four times life, or it could not be told from a bead; the bell of the horn is wider than life for the same reason, and heads are large so that faces can be read. The canopy is 34 px over the pavement on the art version, 2.8 m; on the face only 22 px, 1.8 m, lower than any real one, to leave the wall to the clock. No page with the true height of these canopies was found. The front, the doorway and the two people are made up and belong to no real place or person, and no sign is shown.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'old-market-rain'
FRAMES, SPEED = 48, 200
META = {"title": "The Old Market", "category": "creative",
        "description": "A rainy evening in Omaha's Old Market: long iron awnings run along brick warehouses, and lamps stand on their heads in the wet brick street. In a doorway somebody plays the saxophone. The flower seller tucks the tulips under a cloth, but one of them wants to hear the music. "
                       "#saxophone #tulips #omaha #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ne_cabwarm': pk.make_ramp(['#1E1426', '#46282C', '#7C4830', '#BC7C40', '#F0BA68', '#FFEEC0']),
    'ne_snoweve': pk.make_ramp(['#141C3E', '#2C3866', '#525E90', '#8A8EB2', '#C8BEC8', '#FAECDC']),
    'ne_marketbrick': pk.make_ramp(['#1C1428', '#42283A', '#724446', '#A67058', '#DCA878', '#FCE4B8']),
    'ne_brickwet': pk.make_ramp(['#12142A', '#2C2C48', '#564A62', '#967068', '#E4AE6E', '#FFEEC0']),
    'ne_awningiron': pk.make_ramp(['#0E1624', '#20323A', '#3E5656', '#708680', '#AEB8A6', '#ECEAD0']),
    # ---- carried over through Ohio's opener from earlier series, colours unchanged
    'ne_rainpane': pk.make_ramp(['#0E1830', '#223652', '#425E7C', '#7690A4', '#B4C6CA', '#F2F6EC']),
    'ne_brass': pk.make_ramp(['#32201C', '#745018', '#B88A20', '#E8C244', '#FFEA96', '#FFFCE4']),
    'ne_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'ne_tulipred': pk.make_ramp(['#42081E', '#8E1228', '#D8242C', '#F85A44', '#FFA48C', '#FFE2D4']),
    'ne_tulipyellow': pk.make_ramp(['#4A3A12', '#947214', '#E0B41A', '#FFDC38', '#FFEE92', '#FFFBE0']),
    'ne_tulippink': pk.make_ramp(['#34104A', '#7A2470', '#C44494', '#F07EB4', '#FCB8D2', '#FFECEE']),
    'ne_tulipleaf': pk.make_ramp(['#0C2632', '#1C4E48', '#3A7E5C', '#7AAE7E', '#BCD8A8', '#F0F6DA']),
    'ne_cobaltglass': pk.make_ramp(['#0C1050', '#1A2C9A', '#2E58D2', '#5E92EC', '#A8CCF8', '#F0F8F8']),
    'ne_wetevening': pk.make_ramp(['#10162E', '#232E50', '#42527A', '#7A7C9A', '#C8A894', '#FFE2AC']),
    'ne_wetstone': pk.make_ramp(['#141626', '#2C3048', '#50526A', '#966C5E', '#E09C58', '#FFE0A0']),
    'ne_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'ne_tin': pk.make_ramp(['#1E283E', '#3E4C60', '#687884', '#98A4A8', '#CACCC2', '#F6F0DE']),
    'ne_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'ne_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'ne_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ne_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ne_dunegrass': pk.make_ramp(['#2A3440', '#525A48', '#84845A', '#B8AE76', '#E0D2A0', '#FCF4D4']),
    'ne_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ne_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ne_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ne_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ne_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('ne_snoweve', 'ne_wetevening', 'ne_wetstone',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- the plan. Rows are those of the face; the art version stands UP rows higher and hangs its canopy at its true height
UP = {True: 5, False: 0}
CANOPY = {True: 12, False: 28}                                                # the first row of the canopy's front edge
FOOT, KERB = 53, 56                                                           # the row people stand on, and the kerb
END = 57                                                                      # the last column of the near warehouse
DOOR, PANE = (43, 55), (24, 31)                                               # columns of the doorway and of the window behind the flowers
SEAM = 33                                                                     # the column where two sheets of the canopy meet and leak
BRICK, STREET, IRON = 'ne_marketbrick', 'ne_brickwet', 'ne_awningiron'


# ---- the front
def bricks(on, T, base):
    """Quiet brick: two close tones in long level patches, no joints."""
    T.put(on, BRICK, base + np.where(vn(XX / 5.0, YY, 1.6, 3) > .56, .25, 0))


def arched(x0, y0, x1, y1):
    """A tall opening with a softly arched top."""
    m = (x0 + x1) / 2
    return box(x0, y0, x1, y1) & (YY >= y0 + np.round(1.7 * (np.abs(XX - m) / ((x1 - x0) / 2 + .01)) ** 2.4))


def front(T, art):
    u, c = UP[art], CANOPY[art]
    T.put(YY >= 0, 'ne_snoweve', np.interp(YY, (0, 20, 45), (1.0, 2.2, 3.8)))
    # the next warehouse, over the crossing
    far = box(END + 1, 13 if art else 17, 63, FOOT - u)
    T.put(far, BRICK, 2.75)
    T.put(box(END + 1, 13 if art else 17, 63, 13 if art else 17), BRICK, 4.0)
    y = 28 - u
    T.put(box(60, y, 62, y + 12), 'ne_window', whole(np.interp(YY, (y, y + 12), (6.4, 4.8)), 2))
    T.put(box(59, y + 13, 63, y + 13), BRICK, 4.5)
    # the near warehouse
    wall = box(0, 0, END, FOOT - u)
    up = np.interp(YY, (0, 12, 25, 31), (1.5, 1.75, 2.25, 2.5) if not art else (2.0, 2.25, 2.5, 2.5))
    bricks(wall, T, whole(up, 4))
    T.put(box(END, 0, END, FOOT - u), BRICK, 3.75)
    if art:
        for x, lit in ((5, 5.4), (20, 1.0), (35, 6.6), (49, 2.2)):
            on = arched(x, -3, x + 5, 6)
            T.put(box(x - 1, 7, x + 6, 7), BRICK, 4.75)
            if lit > 3:
                T.put(on, 'ne_window', np.interp(YY, (0, 6), (lit, lit - 1.2)))
            else:
                T.put(on, 'ne_wetevening', lit + 1.4)
            T.put(on & (XX == x + 2) & (lit < 6), BRICK, 2.0)
    # under the canopy the wall is dry and lit by the lamps
    under = box(0, c + 4, END - 1, FOOT - u)
    glow = sum(np.clip(1 - np.hypot(XX - x, (YY - c - 6) * .8) / 15, 0, 1) for x in LAMPS)
    bricks(under, T, whole(2.75 + 1.5 * np.minimum(glow, 1.2), 4))
    # the window behind the flowers and the doorway
    top = 33 if not art else 22
    pane = arched(PANE[0], top, PANE[1], 47 - u)
    T.put(arched(PANE[0] - 1, top - 1, PANE[1] + 1, 48 - u), BRICK, 2.0)
    T.put(pane, 'ne_window', whole(np.interp(YY, (top, 47 - u), (6.8, 5.6)), 4))
    T.put(pane & (XX == PANE[0] + 3), BRICK, 3.0)
    top = 33 if not art else 19
    T.put(arched(DOOR[0] - 1, top - 1, DOOR[1] + 1, FOOT - u), BRICK, 1.75)
    door = arched(DOOR[0], top, DOOR[1], FOOT - u)
    T.put(door, 'ne_window', whole(np.interp(YY, (top, FOOT - u), (6.0, 4.6)) - .25 * np.abs(XX - 49.5) / 2, 4))
    leaf = door & (XX > DOOR[1] - 3)                                          # the door itself, opened inward
    T.put(leaf, 'ne_honeywood', 2.6)
    T.put(leaf & (XX == DOOR[1] - 2), 'ne_honeywood', 4.4)
    T.put(door & ~leaf & (YY > FOOT - 4 - u), 'ne_window', 3.75)                # the floor inside


LAMPS = (3.5, 37.5)                                                           # between two columns: the shades are an even number wide


RODS = {True: (12, 27, 42), False: (4, 48)}                                    # where each rod leaves its plate on the wall


def canopy(T, art):
    """One long flat iron roof over the pavement: a wet lit edge, a dark front, a warm underside, and rods that hold it from the wall above."""
    c = CANOPY[art]
    for x in RODS[art]:
        T.put(box(x - 1, c - 9, x, c - 8), IRON, 3.0)
        for j in range(1, 8):
            T.dot(x + j, c - 8 + j, IRON, 1.6)
    T.put(box(0, c, END, c), IRON, 6.4)
    T.put(box(0, c + 1, END, c + 1), IRON, 2.6)
    T.put(box(0, c + 2, END - 1, c + 2), 'ne_cabwarm', 5.0)
    T.put(box(0, c + 3, END - 1, c + 3), 'ne_cabwarm', 4.25)
    T.put(box(SEAM, c, SEAM, c + 1), IRON, .6)
    for x in LAMPS:
        for j, half in enumerate((1, 2, 3)):
            T.put((np.abs(XX - x) < half) & (YY == c + 4 + j), IRON, 1.2)
        T.put((np.abs(XX - x) < 2) & (YY == c + 7), 'ne_lamp', 9.0)


def ground(T, art):
    u = UP[art]
    walk = box(0, FOOT + 1 - u, 63, KERB - 1 - u)
    glow = sum(np.clip(1 - np.abs(XX - x) / 16, 0, 1) for x in (3, 28, 49))
    T.put(walk, 'ne_wetstone', whole(3.75 + 2.25 * np.minimum(glow, 1), 4))
    T.put(box(0, KERB - u, 63, KERB - u), 'ne_wetstone', 1.4)
    st = YY > KERB - u
    T.put(st, STREET, 1.75 + np.where(vn(XX / 9.0, YY, 1.5, 8) > .55, .5, 0))


# ---- what stands on its head in the wet bricks: x0, x1, how bright just under the kerb, and how far down the ripples cut it
STREAKS = ((43, 52, 7.4, (.35, .7)), (24, 31, 7.2, (.28, .82)), (2, 5, 8.8, (.2, .65)), (36, 39, 8.8, (.45, .8)), (60, 62, 6.6, (.3, .62)))


def mirror(T, art, p):
    """One soft upright column under each light, paler rows first, cut by a few level ripples; its edges breathe by one pixel."""
    first, last = KERB + 1 - UP[art], N - 1
    for n, (x0, x1, lit, gaps) in enumerate(STREAKS):
        wide, cuts = x1 - x0 > 5, [round(g * (last - first)) for g in gaps]
        for y in range(first, last + 1):
            r = y - first
            left, right = ((p // 4 + n + r // 4) % 4 == 0) * wide, ((p // 4 + n + r // 4) % 4 == 2) * wide
            tone = lit - (lit - 2.6) * np.floor((y - first) / (last - first) * 4.99) / 5
            T.put(box(x0 + left, y, x1 - right, y), STREET, whole(tone - (tone - 1.75) * (.6 if r in cuts else 0), 4))


# ---- rain
def rain(T, art, p):
    """Sparse short slanted strokes where a lamp lights them: over the street and beside the warehouse, on the art version also above the canopy; never under it."""
    u, c = UP[art], CANOPY[art]
    for n in range(26):
        x0, s = (n * 23 + 5) % 64, (n * 11) % 16
        y = ((p + s) % 16) * 4
        x = x0 - (p + s) % 16
        spots = [((x - (j > 1)) % 64, y + j) for j in range(4)]
        near = any(abs(X - x - (Y - c + 8)) <= 3 for X, Y in spots for x in RODS[art])   # three clear columns on both sides of a rod
        lit = max((T.step[Y, X] for X, Y in spots if 0 <= Y < N), default=0)
        for X, Y in spots:
            if not 0 <= Y < N or (X <= END and Y < c and (n % 2 or near)) or lit > (4.5 if Y < KERB - u else 2.5):
                continue                                                      # it is seen against the dark, never against a lit window or its reflection
            open_ = X > END or Y > KERB - u or (art and Y < c)
            if open_ and T.step[Y, X] < 4.5:
                T.dot(X, Y, 'ne_rainpane', 3.5 if Y < KERB else 4.0)
    for n, (x, r, s) in enumerate(((9, 3, 0), (20, 5, 9), (56, 4, 4), (13, 6, 20), (14, 9, 25), (56, 8, 28))):
        q, y = (p + s) % 16, KERB + r - u                                     # rings in the street, between the reflections
        if y < N and q < 3:
            w = (1, 2, 3)[q]
            for X in ((x,) if q == 0 else (x - w, x + w)):
                T.dot(X, y, STREET, 5.0 - q)
                if q == 2:
                    T.dot(X + (1 if X < x else -1), y, STREET, 3.6)


def drip(T, art, p):
    """The seam leaks: every eighth pose a drop falls straight down and makes a ring on the pavement, unless the stubborn tulip is in its way."""
    u, c = UP[art], CANOPY[art]
    q = p % 8                                                                 # it reaches the height of the flower at q = 3
    fx, fy = at_pose(NOD, p)
    T.put(box(SEAM - 2, FOOT + 1 - u, SEAM + 2, FOOT + 2 - u), 'ne_wetstone', 2.6)
    top, end = c + 3, FOOT + 1 - u
    if q == 3 and fx == 32:                                                   # the stubborn tulip gets it on the head
        for x, y in ((SEAM - 3, fy - 3), (SEAM + 1, fy - 4)):
            T.dot(x, y - u, 'ne_rainpane', 8.6)
    elif q < 5:
        y = (top, (top + 36 - u) // 2, 36 - u, 45 - u, end - 2)[q]
        T.dot(SEAM, y, 'ne_rainpane', 8.6)
        T.dot(SEAM, y + 1, 'ne_rainpane', 9.6)
    elif q < 7:
        for x in ((-1, 0, 1) if q == 5 else (-2, 2)):
            T.dot(SEAM + x, end, 'ne_rainpane', 7.6 if q == 5 else 6.0)


# ---- the tulips
CUP = ['a.b', 'abb', 'abb']
RED, YELLOW, PINK, WHITE = (dict(a=(r, s + 1.2), b=(r, s)) for r, s in (('ne_tulipred', 4.6), ('ne_tulipyellow', 5.6), ('ne_tulippink', 5.4), ('ne_cloth_white', 7.2)))
LEAF = 'ne_tulipleaf'


def bucket(T, x, y, w):
    """A plain metal bucket, a little narrower at its foot."""
    T.put(box(x, y, x + w - 1, y + 4), 'ne_tin', 3.4)
    T.put(box(x, y, x + w - 1, y), 'ne_tin', 6.4)
    T.put(box(x + 1, y + 1, x + 1, y + 4), 'ne_tin', 5.2)
    T.put(box(x, y + 4, x, y + 4) | box(x + w - 1, y + 4, x + w - 1, y + 4), 'ne_marketbrick', 1.6)


def leaves(T, x, y, w):
    T.put(box(x, y - 4, x + w - 1, y - 1), LEAF, 2.0)
    for i in range(w):
        T.put(box(x + i, y - (1, 3, 2, 1, 3, 2)[i % 6], x + i, y - 1), LEAF, (3.6, 5.0, 2.8)[i % 3])


def cloth(T, x0, x1, top, hem, drops):
    """One smooth cloth of two close tones: its top follows what lies under it, long folds run down, the hem is straight, and corners hang over the rim. drops: the columns that hang low."""
    x = XX - x0
    crest = top + np.round(.9 - .9 * np.sin(np.pi * (x + .5) / (x1 - x0 + 1)) + .45 * np.cos(x * 1.1)) + (x == 0)
    low = np.isin(XX, drops)
    on = (XX >= x0) & (XX <= x1) & (YY >= crest) & (YY <= np.where(low, hem + 5, hem))
    fold = np.isin(x, FOLDS) & (YY > crest + 1)
    T.put(on, CLOTH, np.where(fold, 4.0, 5.0))


CLOTH, FOLDS = 'ne_dunegrass', (2, 5, 9)


def loose(T, x, u, state, held):
    """The smaller cloth of the right stand: spread flat over the flowers with its near corner drawn down to the hand (row `held`),
    half lowered, or folded over the rim of the tub."""
    top, hem = {'on': (40 - (XX > x + 1) - (XX > x + 4), np.where(XX < x + 2, held, np.where(XX == x + 8, 47, 41))),
                'half': (42, 44), 'back': (45, 47)}[state]
    T.put((XX >= x) & (XX <= x + 8) & (YY >= top - u) & (YY <= hem - u), CLOTH, np.where(np.isin(XX - x, (3, 6)) & (YY > top - u), 4.0, 5.0))


# the stubborn one: where the foot of its cup is, pose by pose; None: under the cloth but for the tips
TIP = (29, 43)
NOD = {0: (32, 41), 1: (32, 39), 2: (32, 41), 3: (32, 42), 4: (31, 42), 5: (30, 42), 6: (30, 43), 7: TIP, 9: (30, 42), 10: (32, 39), 11: (32, 42), 12: (31, 42), 13: (30, 42), 14: (30, 43), 15: TIP,
       18: (30, 42), 19: (31, 41), 20: (32, 40), 21: (32, 39), 24: (32, 40), 25: (32, 41), 26: (32, 39), 27: (32, 42), 28: (32, 39), 29: (32, 41), 30: (32, 40), 31: (32, 40)}
COVER = {0: 'on', 22: 'half', 23: 'back', 30: 'half', 31: 'on'}


def flowers(T, p, u, part):
    y = 46 - u
    if part == 'back':
        T.put(box(0, 51 - u, 10, 51 - u) | box(23, 51 - u, 29, 51 - u), 'ne_honeywood', 4.4)
        T.put(box(0, 52 - u, 10, 52 - u) | box(23, 52 - u, 29, 52 - u), 'ne_honeywood', 1.6)
        T.put(box(1, 53 - u, 1, 53 - u) | box(9, 53 - u, 9, 53 - u) | box(24, 53 - u, 24, 53 - u) | box(28, 53 - u, 28, 53 - u), 'ne_honeywood', 2.4)
        T.put(box(0, y - 4, 10, y - 1), LEAF, 1.4)
        for x, stem, c in ((0, 2, YELLOW), (4, 4, WHITE), (8, 9, PINK)):
            T.dot(stem, y - 1, LEAF, 5.0)
            T.sprite(CUP, x, y - 2, c)
        bucket(T, 0, y, 5)
        bucket(T, 6, y, 5)
        cloth(T, 0, 11, 36 - u, 41 - u, (11,))
        return
    leaves(T, 23, y, 7)
    if at_pose(COVER, p) == 'back':                                           # what the cloth uncovers
        T.put(box(23, y - 3, 23, y - 1), LEAF, 5.0)
        T.sprite(CUP, 22, y - 3, YELLOW)
    T.dot(26, y - 1, LEAF, 5.0)
    T.sprite(CUP, 25, y - 2, PINK)
    T.put(box(23, y, 29, y + 4), 'ne_tin', 3.4)                               # one wide tub
    T.put(box(23, y, 29, y), 'ne_tin', 6.4)
    T.put(box(24, y + 1, 24, y + 4), 'ne_tin', 5.2)


def stubborn(T, p, u):
    x, y = at_pose(NOD, p)
    a = (29.0, 45.6 - u)
    for t in np.linspace(0, 1, 24):                                           # its stem: up out of the bucket, then over
        X = a[0] + (x + .5 - a[0]) * t ** 1.8
        Y = a[1] + (y + 1 - u - a[1]) * (1 - (1 - t) ** 1.8)
        T.dot(int(X), int(Y), LEAF, 5.0)
    T.sprite(CUP, x - 1, y - u, RED)


# ---- the people. s skin, n nose, m mouth, e eye, z shut eye, r hair, R lit hair, c coat, d its shade, a sleeve, t trousers, k shoe
def ink(ramp, skin, hair, h, coat, legs, shoe):
    return dict(s=(ramp, skin), n=(ramp, skin + .5), m=(ramp, skin - .9), e=('ne_hair', 0), z=(ramp, skin - 2.0), r=(hair, h), R=(hair, h + 1.2), c=coat, d=(coat[0], coat[1] - 1.4), a=(coat[0], coat[1] + (1.75 if coat is COAT else 1.0)),
                t=legs, u=(legs[0], legs[1] - 1.0), k=shoe, K=(shoe[0], shoe[1] - 1.8))


COAT = ('ne_cobaltglass', 2.75)
WHO = {'seller': ink('ne_skin', 5.6, 'ne_hair', .6, ('ne_paint_cream', 6.0), ('ne_denim', 2.6), ('ne_hair', 1.0)),
       'player': ink('ne_skindeep', 4.8, 'ne_hair', .4, COAT, ('ne_greystone', 3.4), ('ne_paint_cream', 7.0))}
WHO['seller'].update(w=('ne_cloth_green', 3.2), W=('ne_cloth_green', 4.2), g=('ne_greystone', 1.6), R=('ne_hair', 2.4))
HEAD = {'seller': ['...rrrr..', '..rrrrrr.', '..rrgrrr.', '..rgrsss.', '..rrsess.', 'rRrsssssn', 'rrrssmms.', '.r..sss..'],
        'player': ['..rrr...', '.rrrrr..', '.rrrsss.', '.rsssss.', '.ssssEs.', '..sssssn', '..sssMF.', '..ssss..']}
TRUNK = ['..cccc..', '.dcccccc', '.dcccccc', '.dccccc.', '.dccccc.', '.dccccc.', '.ddcccc.']
APRON = ['..ccwc..', '.dcccwW.', '.dccwwwW', '.dccwwwW', 'WdccwwwW', 'wwwwwwwW', 'WdccwwwW']
SKIRT = ['.ttwwwW.', '.uuwwwW.', '.uuwwwW.', '.uu.ttt.', '.uu.ttt.', '.KK.kkkk']
LEGS = ['.tttttt.', '.uu.ttt.', '.uu.ttt.', '.uu.ttt.', '.uu.ttt.', '.KK.kkkk']


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(bone ** 2 - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


BONE = 4.3


def arm(T, who, a, c, bone, side, dim=0.0):
    """Two bones of one length from shoulder a to hand c with a dark line under the sleeve, then the hand, two pixels by two."""
    C = WHO[who]
    b = elbow(a, c, bone, side)
    on = along(a, b, 1.05) | along(b, c, .95)
    T.put(shifted(on, 0, 1) & ~on, C['c'][0], C['c'][1] - 2.4 - dim)
    T.put(on, C['a'][0], C['a'][1] - dim)
    f = 1 if c[0] >= a[0] else -1                                             # the hand: two pixels by three, a row higher than the wrist
    T.sprite(['ss' if f > 0 or a[0] - c[0] < 4 else 's.', 'ss', 'ss'], np.floor(c[0]) - (f < 0), np.floor(c[1]), dict(s=(C['s'][0], C['s'][1] - dim * .5)), flip=f < 0)
    return b


def standing(T, who, x, lean, u, flip=False, shut=False):
    """Head, coat and legs from the side; the trunk bends from the hips by lean columns, the feet stay."""
    C = dict(WHO[who])
    C['E'], C['M'] = C['z' if shut else 'e'], C['m']
    C['F'] = C['m' if shut else 's']
    T.sprite(SKIRT if who == 'seller' else LEGS, x, FOOT - u, C, flip=flip)
    rows = APRON if who == 'seller' else TRUNK
    for j, row in enumerate(rows):
        T.sprite([row], x + int(round(lean * (len(rows) - 1 - j) / (len(rows) - 1))), 41 + j - u, C, flip=flip)
    T.sprite(HEAD[who], x + lean - (who == 'seller'), 40 + (abs(lean) > 2) - u, C, flip=flip)


# ---- the seller
SX = 13
LEAN = {0: 1, 4: 2, 8: 1, 12: 2, 18: 1, 21: 0, 22: 2, 23: 1, 24: 0, 26: 1, 27: 0, 28: 1, 30: 2}
REACH = {0: (21.5, 43.5), 4: (22.5, 44.5), 8: (21.5, 43.5), 12: (22.5, 44.5), 18: (21.5, 43.5), 22: (22.5, 45.5), 23: (22.5, 46.5), 30: (22.5, 45.5), 31: (22.5, 43.5)}


def seller(T, p, u, part):
    n = at_pose(LEAN, p)
    if part == 'far':
        arm(T, 'seller', (SX + 5.0 + n, 42.8 - u), (22.5, (49.5 if at_pose(COVER, p) == 'on' else 46.5) - u), BONE, 1, 1.2)
    elif part == 'body':
        standing(T, 'seller', SX, n, u)
    else:
        c = at_pose(REACH, p)
        arm(T, 'seller', (SX + 3.0 + n, 42.8 - u), (c[0], c[1] - u), BONE, 1)
        T.put(box(SX + n + 5, 42 - u, SX + n + 6, 43 - u), *WHO['seller']['w'])   # the bib, in front of the shoulder


# ---- the player and the saxophone. The horn hangs from the mouth: k mouthpiece, g gold, G lit gold, o its shade, B the bell's rim
PX = 45
HORN = {'play': ['.......ggggk', '......gG....', '......Gg....', '......Go....', 'BBBBB.Gg....', 'BiiiB.Go....', '.Gig..Gg....', '.Ggo..Go....', '.Gggo.Gg....', '..GggGgo....', '...gggo.....'],
        'up': ['.......ggggk', '......gG....', '......Gg....', 'BBBBB.Go....', 'BiiiB.Gg....', '.Gig.Go.....', '.Ggo.Gg.....', '.Ggo.Go.....', '.GggGgo.....', '..gggo......'],
        'down': ['........gggk', '.......gG...', '.......Gg...', '.......Go...', '.BBBBB.Gg...', '.BiiiB.Go...', '..Gig..Gg...', '..Ggo..Go...', '..GggoGgo...', '...Ggggo....', '....ggo.....']}
GRIP = {'play': ((9.5, 3.0), (9.5, 6.5)), 'up': ((9.5, 2.5), (8.5, 6.0)), 'down': ((10.5, 3.0), (10.5, 6.5))}
#        what the horn does, pose by pose: its view, the player's lean (to the left: forward), and how far it hangs below the mouth
TUNE = {0: ('down', -1), 1: ('up', 1), 2: ('down', -1), 3: ('up', 1), 4: ('play', 0), 6: ('down', -1), 8: ('play', 0), 9: ('up', 0), 11: ('up', 1), 12: ('play', 0), 14: ('down', -1), 16: ('rest', 0),
        24: ('play', 0), 25: ('down', -1), 26: ('up', 1), 27: ('down', -1), 28: ('up', 1), 29: ('down', -1), 30: ('play', 0)}


def player(T, p, u):
    view, n = at_pose(TUNE, p)
    rest = view == 'rest'
    standing(T, 'player', PX, n, u, flip=True, shut=not rest)
    view = 'down' if rest else view
    x, y = PX + n - 11 + (2 if rest else 0), 39 + (2 if rest else 0) - u                   # its mouthpiece meets the mouth's row, one column before it
    hi, lo = GRIP[view]

    G = {'k': ('ne_hair', 0), 'g': ('ne_brass', 5.4), 'G': ('ne_brass', 7.6), 'o': ('ne_brass', 2.2), 'B': ('ne_brass', 8.8), 'i': ('ne_brass', .8)}
    T.put(along((PX + 4.5 + n, 41.0 - u), (x + 9.0, y + 3.5), .5), COAT[0], 1.0)                  # the strap
    if not rest:                                                              # no lit speck of the doorway between the two sleeves
        T.put(box(PX + n - 3, 43 - u, PX + n, 45 - u), COAT[0], 1.5)
    T.sprite(HORN[view], x, y + len(HORN[view]) - 1, G)
    arm(T, 'player', (PX + 2.5 + n, 43.0 - u), (x + lo[0], y + lo[1]), BONE, -1, 1.2)
    arm(T, 'player', (PX + 4.0 + n, 43.0 - u), (x + hi[0], y + hi[1]), BONE, -1)


def still(art):
    if art not in _STILL:
        T = Tones()
        front(T, art)
        ground(T, art)
        canopy(T, art)
        _STILL[art] = T
    return _STILL[art]


_STILL = {}


def scene(p, art):
    u = UP[art]
    T = still(art).copy()
    mirror(T, art, p)
    rain(T, art, p)
    flowers(T, p, u, 'back')
    flowers(T, p, u, 'front')
    seller(T, p, u, 'body')
    out = at_pose(NOD, p)[0] >= 30                                            # leaning out in front of the hem, or tucked under it
    if not out or at_pose(COVER, p) == 'back':
        stubborn(T, p, u)
    loose(T, 22, u, at_pose(COVER, p), int(at_pose(REACH, p)[1]) - 1)
    if out and at_pose(COVER, p) != 'back':
        stubborn(T, p, u)
    seller(T, p, u, 'far')
    seller(T, p, u, 'near')
    player(T, p, u)
    drip(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the old market')


if __name__ == '__main__':
    boards = {'brick wall': [(y, pk.shade(BRICK, s)) for y, s in ((0, 2.0), (27, 3.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=boards)
    pk.finish(problems, code)
