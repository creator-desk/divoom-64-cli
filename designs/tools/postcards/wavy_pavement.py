"""wavy-pavement: everybody goes up and down over a wave in a brick pavement without noticing, but for a girl who goes back to do it again; one of the Delaware series, held for the week of 28 May 2029, on a 64x64 LED panel.

The picture. Morning shade in front of an old brick house in New Castle: a green door with a pale sill, a sash window between green shutters, dull rose-brown brick with a few flat spots of sun. At the right, near us, the grey trunk of a great tree. Its root runs from the foot of the trunk along under the edge of the brick pavement and has lifted it into one clear wave. The courses of the pavement follow the wave; the courses of the house and the kerb below stay level, so that the wave is seen.

The story (48 frames at 200 ms). A jogger, a mother with a pram, an old woman with a small grey dog and a young man with a wheeled suitcase come by one after another. Each of them goes up and down over the wave and looks straight ahead. Last comes a girl in a green dress. She runs over it, stops at its foot, turns her head and looks back at it, runs back over it, turns round, and goes over it once more. How the loop closes: her last run takes her on her way behind the trunk, and the jogger is already coming.

The timetable. Everybody moves in a beat of three frames, two that move and one that holds. The mother, the old woman and the young man take nine columns a beat, the jogger fifteen and the girl about as many. They follow each other closely, at times with no clear column between a foot and the wheel or the nose behind it, but nobody ever stands in front of another. While the girl runs over, looks back, runs back and starts again, fifteen frames, nobody else is on the wave. A step takes one beat; a foot that is planted keeps its place on the ground until it is lifted, so nobody glides. The girl pushes off at the foot of the wave and leaps over its crest with both feet in the air; from her hem to her sole it is three steps in every pose.

The wave is one function, `ground(x)`: the row of the pavement's upper edge at a column. Soles, tyres, paws, the bricks and the root take their height from it, and whoever goes up leans forward by a column, whoever goes down leans back.

The face. The light text pair stands on plain shaded brick; the upper windows, the string course and most of the leaves belong to the art version. Heads, the highest thing that moves, stay below row 28, also on top of the wave. Nothing at columns 10 to 54 above row 28 ever changes.

Facts, each from a page that was read. New Castle Historical Society: the sidewalks in the old town are brick and are often uneven. City of New Castle, plan of its Tree Advisory Commission: the older trees on the town's sidewalks are mostly sycamores, maples, oaks, zelkovas and ashes. National Register inventory of the historic district: brick dwellings of two and three storeys in the Federal manner became the preferred form early in the nineteenth century. University extension service on the London plane: trunks grow to three feet across and more. Arboriculture and Urban Forestry: roots under paving crack or lift it and people trip over it.

Sizes. 9.5 px to the metre. Grown-ups 16 or 17 rows (1.7 to 1.8 m), the girl 12 (1.25 m), the door 20 rows with its frame (2.1 m), the pram 9 columns and 9 rows (0.95 m), the suitcase about 5 px long without its handle (0.55 m), the trunk 9 to 11 columns in the picture (about 1 m), wider at its foot.

Where it departs from them. The wave is larger than life: 5 rows over 26 columns are about half a metre over 2.7 m, by our estimate at least twice the real thing (no page gave the height of such a wave; in one trial a slab had risen by 3 cm); at true height it would be one or two rows and nobody would see it. The dog, 9 columns, would be almost a metre long and is about one and a half times too large. The pavement is seen as if cut along the kerb, so that its courses and the root show. They pass at a brisk pace, about 1.6 m a second, and closer together than on a quiet morning. The house is our own and no known building; the tree is no certain kind.

Set here for the series: `ground` and `on`, `reach` and `arm` (three pixels to the elbow, three to the hand, all joined by their edges, in every pose), `leg` with a sole that follows the ground, `pram` and `dog`, which lean the way they stand, and `suitcase`, one straight stick from the wheel to the hand.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'wavy-pavement'
FRAMES, SPEED = 48, 200
META = {"title": "The Wavy Pavement", "category": "creative",
        "description": "Morning shade on a street of old brick houses in New Castle, Delaware. The roots of a great tree have lifted the brick pavement into a small wave. Everybody who comes by goes up and down over it without looking: a jogger, a pram, an old lady with her dog, a suitcase on wheels. Only the girl in the green dress has noticed. She stops, looks back, and goes to do it again. "
                       "#delaware #newcastle #street #dogwalk #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'dl_shadybrick': pk.make_ramp(['#2A1C26', '#54303A', '#865048', '#B47A66', '#E2B08E', '#FFE8CA']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'dl_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'dl_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'dl_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'dl_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'dl_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'dl_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'dl_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'dl_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'dl_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'dl_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'dl_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'dl_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'dl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'dl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'dl_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'dl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'dl_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'dl_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('dl_shadybrick',)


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


BEATS = FRAMES                        # each figure keeps the three-frame beat for itself (two frames that move, one that holds), so a pose is a frame


# ---- the ground. One function gives its height; everything that stands, rolls or lies on the pavement asks it
FLAT, CREST, MIDDLE, HALF = 54, 5, 35, 13


def ground(x):
    """The row of the pavement's upper edge at a column (or an array of columns): level, and one wave where the roots lift it."""
    t = np.clip((np.asarray(x, float) - MIDDLE) / HALF, -1, 1)
    return FLAT - np.floor(CREST * np.cos(t * np.pi / 2) ** 2 + .5).astype(int)


def on(x):
    """The row in which a sole, a paw or a tyre at column x stands."""
    return int(ground(round(x))) - 1


# ---- the street
def sway(k, late=0):
    """One column to and fro in four seconds: the leaves, and with them their spots of sun."""
    return int((k + late) % 24 >= 12)


def window(T, x, y, h):
    """A sash window of ten columns between two shutters: one level bar, no upright one."""
    T.put(box(x, y, x + 11, y + h), 'dl_shadybrick', 3.8)
    T.put(box(x + 1, y + 1, x + 10, y + h - 1), 'dl_hardstone', 2.2)
    T.put(box(x + 1, y + 1, x + 10, y + h - 1) & (XX - x + (YY - y) * .8 < 7) & (XX - x + (YY - y) * .8 > 3), 'dl_hardstone', 3.0)
    T.put(box(x + 1, y + h // 2, x + 10, y + h // 2), 'dl_shadybrick', 3.6)
    T.put(box(x - 1, y + h + 1, x + 12, y + h + 1), 'dl_shadybrick', 5.2)
    for q in (x - 5, x + 13):
        T.put(box(q, y, q + 3, y + h), 'dl_paint_green', 2.4)
        T.lift(box(q, y, q + 3, y + h) & (YY.astype(int) % 2 == 0), -.4)


def house(T, k, art):
    T.put(YY >= 0, 'dl_shadybrick', np.interp(YY, [0, 26, 34, 53], [2.6, 2.6, 2.5, 2.3]))
    y, x = YY.astype(int), XX.astype(int)
    if art:
        T.lift((y % 3 == 2) & (vn(x // 5, y, 2.2, 3) > .4), -.25)
        T.put(box(0, 26, 63, 27), 'dl_shadybrick', 4.0)
        T.lift(box(0, 27, 63, 27), -1.0)
        window(T, 25, 7, 14)
        window(T, 1, 7, 14)
    else:
        T.lift((y % 3 == 2) & (y > 28) & (vn(x // 5, y, 2.2, 3) > .4), -.25)
    window(T, 25, 31, 12)
    # the door with its pale sill
    T.put(box(3, 32, 13, 53), 'dl_shadybrick', 4.4)
    T.put(box(4, 33, 12, 52), 'dl_paint_green', 2.5)
    T.put(box(5, 35, 11, 41) | box(5, 44, 11, 50), 'dl_paint_green', 2.0)
    T.put(box(2, 53, 14, 53), 'dl_shadybrick', 5.4)
    for i, (cx, cy, a, b) in enumerate(WALLSPOTS):
        if art or cy > 28:
            T.lift(spot(cx + sway(k, 5 * i), cy, a, b), .6)


#        spots of sun: left column, row, columns, rows. Flat, with a step in the outline, never a round one
WALLSPOTS = ((44, 34, 7, 2), (17, 47, 6, 2), (39, 48, 6, 1), (17, 23, 7, 2), (43, 23, 6, 2), (3, 25, 6, 1), (45, 17, 6, 2))
FLOORSPOTS = ((3, 56, 7, 2), (15, 58, 6, 2), (23, 54, 6, 2), (35, 51, 7, 2), (44, 56, 5, 2))


def spot(x, y, n, h):
    return box(x, y, x + n - 1, y) | (box(x + 1, y + 1, x + n, y + h - 1) if h > 1 else False)


def pavement(T, k, art):
    d = YY - ground(XX)                                      # rows below the upper edge: the courses follow it
    y, x = YY.astype(int), XX.astype(int)
    T.put(d >= 0, 'dl_dog', 1.8)                             # the earth under the lifted bricks
    row = (d - 1).astype(int) // 3
    T.put((d >= 1) & (d <= 6), 'dl_shadybrick', 5.6 - .4 * row)
    joint = (d >= 1) & (d <= 6) & ((d - 1) % 3 != 2) & ((x + 4 * row) % 8 == 0)
    T.lift(joint, -.6)
    T.lift((d == 3) | (d == 6), -1.2)
    for i, (cx, cy, a, b) in enumerate(FLOORSPOTS):
        T.lift(spot(cx + sway(k, 7 * i), cy, a, b) & (d >= 1) & (d <= 6), 1.3)
    T.put(d == 0, 'dl_shadybrick', 7.6)
    T.put(y >= 61, 'dl_greystone', 6.6)
    T.put(y >= 62, 'dl_greystone', 4.0)
    T.lift((y == 62) & (x % 9 < 5), .5)


def tree(T, k, art):
    # the root that lifts the bricks: out of the trunk, under the crest and away
    x = XX
    top = np.where(x < 41, ground(x) + 7, np.floor(np.interp(x, [41, 46, 49, 52], [57, 58, 57, 54]) + .5))
    root = (YY >= top) & (YY <= 60) & (x >= 26) & (x <= 55)
    T.put(root, 'dl_elmbark', 4.0)
    T.lift(root & (YY == top), 1.2)
    T.lift(root & (YY == top + 2) & (x % 9 < 6), -.9)
    T.lift(root & (YY >= top + 3), -.5)
    left = np.interp(YY, [0, 30, 46, 54, 61], [55, 54.5, 53.5, 52, 48.6])
    bole = (XX >= left) & (YY <= 61)
    T.put(bole, 'dl_elmbark', 3.2)
    t = XX - left
    T.lift(bole & (t < 1), 1.6)
    T.lift(bole & (t >= 1) & (t < 3), .8)
    T.lift(bole & (t >= 7.4), -.8)
    for x0, y0, n in ((58, 3, 8), (60, 9, 10), (57, 17, 9), (62, 14, 9), (59, 25, 10), (61, 32, 9), (56, 33, 9), (58, 42, 9), (62, 45, 9), (55, 47, 7), (60, 53, 7)):
        T.lift(bole & box(x0, y0, x0, y0 + n), -1.0)


#        clumps of leaves: middle, half width, half height, tone
LEAVES = {True: ((60, 3, 12, 7, 4.2), (48, 1, 11, 6, 4.6), (34, 0, 11, 4.4, 4.2), (18, -1, 12, 5, 4.6), (3, 0, 9, 6, 4.2), (58, 13, 8, 3.6, 5.2), (45, 6, 5, 2.4, 5.8), (61, 7, 6, 3, 6.2), (24, 2, 6, 2, 5.8), (6, 3, 5, 2, 6.0), (50, 1, 5, 2, 6.4), (36, 1, 4, 1.4, 6.2)),
          False: ((62, 2, 8, 6, 4.4), (47, -1, 12, 3.6, 4.2), (24, -2, 16, 4.4, 4.6), (4, -1, 9, 6, 4.2), (61, 12, 5.5, 3, 5.2), (61, 5, 5, 2.4, 6.2), (3, 2, 4, 1.8, 6.0), (24, 0, 7, 1.4, 6.0), (44, 0, 6, 1.4, 5.8), (61, 21, 4.6, 2.6, 4.8))}


def leaves(T, k, art):
    for i, (cx, cy, a, b, tone) in enumerate(LEAVES[art]):
        at = cx + (sway(k, 5 * i) if art else 0)
        rough = ((XX - at) / a) ** 2 + ((YY - cy) / b) ** 2 + (vn(XX - at + 40, YY, 1.7, i) - .5) * .9
        T.put(rough < 1, 'dl_livewoods', tone + (vn(XX - at + 40, YY, 2.4, i + 9) > .6) * .8)


# ---- people. Everything is told from the body's middle column c and the row of the ground under it, looking right; face=-1 turns it round
def limb(T, pts, tone, wide=1, face=1):
    """A line of pixels through the joints, `wide` columns."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(np.ceil(max(abs(x1 - x0), abs(y1 - y0)))))
        for i in range(n + 1):
            x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n
            for w in range(wide):
                T.dot(np.floor(x + .5) - w * face, np.floor(y + .5), *tone)


def leg(T, hip, foot, up, tone, shoe, face, bend=0, bare=False, toe=2):
    """From the hip (column, row) over the knee to a foot at column `foot`, `up` rows off the ground; a sole that stands follows the ground under it."""
    y = on(foot) - up
    knee = ((hip[0] + foot) / 2 + bend * face, (hip[1] + y - 1) / 2)
    limb(T, [hip, knee, (foot, y - 1)], tone, 1 if bare else 2, face)
    for i in range(toe + 1):
        x = foot + face * (i - 1)
        T.dot(x, y if up else on(x), *shoe)


BONE = 3                              # steps from the shoulder to the elbow and from the elbow to the hand, each to a pixel that shares an edge


def steps(a, b):
    """The pixels from a (left out) to b, each sharing an edge with the one before it, as near to the straight line as may be."""
    out, (x, y), (dx, dy) = [], a, (b[0] - a[0], b[1] - a[1])
    i = j = 0
    while (i, j) != (abs(dx), abs(dy)):
        if j == abs(dy) or i < abs(dx) and (i + .5) * abs(dy) < (j + .5) * abs(dx):
            i += 1
        else:
            j += 1
        out.append((x + i * int(np.sign(dx)), y + j * int(np.sign(dy))))
    return out


def reach(s, h, pull=(0, -.15)):
    """Elbow and hand of an arm from the shoulder s that wants to have its hand at h: the hand goes as near as the arm is long, the elbow stays near the line between them, on the side of the pull."""
    hands = [(x, y) for x in range(s[0] - 6, s[0] + 7) for y in range(s[1] - 6, s[1] + 7) if abs(x - s[0]) + abs(y - s[1]) in (2, 4, 6)]
    hand = min(hands, key=lambda q: (q[0] - h[0]) ** 2 + (q[1] - h[1]) ** 2 * 1.2)
    elbows = [(s[0] + x, s[1] + y) for x, y in ((x, y) for x in range(-3, 4) for y in range(-3, 4)) if abs(x) + abs(y) == BONE
              and abs(s[0] + x - hand[0]) + abs(s[1] + y - hand[1]) == BONE]
    return min(elbows, key=lambda q: np.hypot(q[0] - (s[0] + hand[0]) / 2, q[1] - (s[1] + hand[1]) / 2) + pull[0] * q[0] + pull[1] * q[1]), hand


def arm(T, s, e, h, sleeve, fore, skin, face):
    """Shoulder, elbow, hand (columns, rows): one joined line, three steps to the elbow and three to the hand in every pose, or the build stops. The hand is two pixels."""
    for a, b in ((s, e), (e, h)):
        if abs(a[0] - b[0]) + abs(a[1] - b[1]) != BONE:
            raise ValueError(f'arm out of reach: {a} {b}')
    for x, y in [s] + steps(s, e):
        T.dot(x, y, *sleeve)
    for x, y in steps(e, h):
        T.dot(x, y, *fore)
    T.dot(*h, *skin)
    T.dot(h[0] + face, h[1], *skin)


HEAD = {
    'jogger': ['.rrrr.', 'rrrrs.', 'rrsss.', 'rrses.', 'rsssss', '.ssss.', '.mm...'],
    'mother': ['.rRRr.', 'rrrrs.', 'rrsss.', 'rrses.', 'rrssss', 'rrsss.', 'r.mm..'],
    'old': ['.rRRr.', 'rrrrs.', 'rrses.', 'rrssss', '.ssss.', '.mm...'],
    'red': ['.rRRr.', 'rrrrs.', 'rrsss.', 'rrses.', 'rsssss', '.ssss.', '.mm...'],
    'girl': ['.rrr...', 'rrRrrr.', 'Rrrses.', '.rrssss', 'r.ssss.']}
WHO = {
    'jogger': dict(skin=('dl_skincoffee', 5.4), hair=('dl_hair', .6), top=('dl_tangerine', 4.6), legs=('dl_denim', 2.2), shoe=('dl_hardstone', 6)),
    'mother': dict(skin=('dl_skinwheat', 5.6), hair=('dl_hair', .8), top=('dl_denim', 4.2), legs=('dl_greystone', 3.2), shoe=('dl_hardstone', 3.4)),
    'old': dict(skin=('dl_skinlight', 5.4), hair=('dl_hair', 9.4), top=('dl_cloth_plum', 4), legs=('dl_greystone', 3.1), shoe=('dl_dog', 2.8)),
    'red': dict(skin=('dl_skinlight', 5.4), hair=('dl_ginger', 3.4), top=('dl_cloth_teal', 3), legs=('dl_denim', 2.0), shoe=('dl_dog', 3.6)),
    'girl': dict(skin=('dl_skinolive', 5), hair=('dl_hair', 4.8), top=('dl_paint_green', 5), legs=('dl_skinolive', 4.4), shoe=('dl_hardstone', 8))}


def step_of(tone, by):
    return tone[0], tone[1] + by


def slope(c, face):
    """How far the ground rises toward the front under somebody at column c: -1, 0 or 1."""
    return int(np.sign(ground(c - 3 * face) - ground(c + 3 * face)))


def head(T, who, x, row, face):
    w = WHO[who]
    L = {'r': w['hair'], 'R': step_of(w['hair'], .8 if w['hair'][1] < 9 else -.4), 's': w['skin'], 'm': step_of(w['skin'], -1), 'e': ('dl_hair', 0)}
    for j, r in enumerate(HEAD[who]):
        for i, ch in enumerate(r):
            if ch in L:
                T.dot(x + face * (i - 2), row + j, *L[ch])


def trunk(T, who, c, row, lean, rows, face, back=-2, front=1):
    """The upper body: `rows` rows from `row` down, the upper half moved by the lean."""
    w = WHO[who]
    for j in range(rows):
        for i in range(back, front + 1):
            if (j, i) in ((0, back), (0, front)):
                continue
            T.dot(c + face * (i + (lean if j < rows // 2 else 0)), row + j, *step_of(w['top'], -.5 if i == back else 0))


#        the walk, a step of nine columns in three frames: (front foot, its height, bend), (hind foot, its height, bend) for the pose with the foot
#        set down, which holds, and for the leg that swings through. A planted foot keeps its place on the ground
LONG = (((4, 0, 0), (-5, 0, 1)), ((0, 0, 0), (-1, 2, 2)))
SHORT = (((3, 0, 0), (-4, 1, 1)), ((-1, 0, 0), (-3, 1, 1)))


def walker(T, who, c, k, legs=6, body=5):
    """Somebody who walks, at pose k of the walk; returns what the arms need: column and row of the shoulder, and the lean."""
    w = WHO[who]
    a, b = (LONG if who == 'red' else SHORT)[k % 2]
    near = (k // 2) % 2
    lean = slope(c, 1)
    down = on(c - 4) < on(c)
    if down:
        a, b = [(f, 0 if f < -2 else up, bend) for f, up, bend in (a, b)]     # downhill the hind foot, higher up, is only just leaving the ground
    base = min([on(c)] + [on(c + f) + 1 for f, up, _ in (a, b) if not up and (f > -3 or not down)])     # no planted leg is folded up: the body rises with the higher foot
    base = max(on(c) - 1 if down else base, on(c) - 1)                                 # and never by more than a row, or the next pose would kneel
    hip = base - legs + 1
    for i, (f, up, bend) in sorted(enumerate((a, b)), key=lambda q: q[0] == near):
        leg(T, (c - (k % 2 and who != 'red'), hip), c + f, up, step_of(w['legs'], 0 if i == near else -.9), step_of(w['shoe'], 0 if i == near else -1.2), 1, bend)
    top = hip - body
    trunk(T, who, c, top, lean, body, 1)
    head(T, who, c + lean, top - len(HEAD[who]), 1)
    return c + lean, top, lean


def jogger(T, c, k):
    w = WHO['jogger']
    base, lean = on(c), slope(c, 1) + 1
    hip = base - 5
    q, near = k % 2, (k // 2) % 2
    feet = ((3, 0, 1), (-5, 3, 2)) if q == 0 else ((-4, 0, .5), (3, 2, 2))
    top = hip - 5
    x = c + min(lean, 1)
    #        elbows at a right angle: one fist before the chest, the other elbow behind the back
    pump = {1: ((1, 2), (3, 1)), 0: ((-2, 1), (-1, 3))}
    swing = near if q == 0 else 1 - near                     # the arm swings with the other leg
    def pull(which, at, sleeve, skin):
        s, (e, h) = (x + at, top + 1), pump[which]
        arm(T, s, (s[0] + e[0], s[1] + e[1]), (s[0] + h[0], s[1] + h[1]), sleeve, skin, skin, 1)
    pull(swing, 1 if swing else -2, step_of(w['top'], -1.4), step_of(w['skin'], -1))
    for i, (f, up, bend) in sorted(enumerate(feet), key=lambda z: z[0] == near):
        leg(T, (c, hip), c + f, up, step_of(w['legs'], 0 if i == near else -.9), step_of(w['shoe'], 0 if i == near else -1.4), 1, bend)
    trunk(T, 'jogger', c, top, lean, 5, 1)
    head(T, 'jogger', c + lean, top - len(HEAD['jogger']), 1)
    pull(1 - swing, 0 if 1 - swing else -1, step_of(w['top'], 1), w['skin'])


def wheel(T, x, size=4):
    """A wheel whose middle is at column x + 1.5: it stands on the highest ground under its tyre."""
    y = min(on(x + 1), on(x + 2))
    y = min(y, on(x) + 1, on(x + 3) + 1)
    for j, r in enumerate(['.oo.', 'ohho', 'ohho', '.oo.']):
        for i, ch in enumerate(r):
            if ch != '.':
                T.dot(x + i, y - 3 + j, *(('dl_hardstone', 1.4) if ch == 'o' else ('dl_hardstone', 3.5)))
    return y


PRAM = ['....hhhh.', '...hhhhHH', '...hhhHHH', 'bbbbbHHHH', 'BBBBBBBBB', '.BBBBBBB.']


def pram(T, x):
    """Its tub leans the way its two wheels stand. Returns the grip of its handle and where the handle joins."""
    a, b = on(x + 1.5), on(x + 6.5)
    tilt = max(-2, min(2, b - a))
    row = [int(np.floor((a + b) / 2 + tilt * (min(i, 5.5) - 4) / 5 + .5)) - 4 for i in range(-3, 9)]
    for i in (2, 6):
        limb(T, [(x + i, row[i + 3]), (x + i, row[i + 3] + 2)], ('dl_hardstone', 3))
    wheel(T, x)
    wheel(T, x + 5)
    L = {'h': ('dl_mustard', 3.6), 'H': ('dl_mustard', 3.0), 'B': ('dl_mustard', 2.5), 'b': ('dl_mustard', 3.9)}
    for i in range(9):
        for j, r in enumerate(PRAM):
            if r[i] in L:
                T.dot(x + i, row[i + 3] - 5 + j, *L[r[i]])
    return (x - 2, row[1] - 4), (x, row[3] - 2)


def mother(T, c, k):
    x, top, lean = walker(T, 'mother', c, k)
    w = WHO['mother']
    s = (x, top + 1)
    grip, joint = pram(T, c + 6)
    e, h = reach(s, (grip[0], max(grip[1], top + 2)))
    limb(T, [(h[0] + 1, h[1]), joint], ('dl_hardstone', 4))
    arm(T, s, e, h, step_of(w['top'], .6), step_of(w['top'], .6), w['skin'], 1)


LEAD = ('dl_cloth_red', 3.4)


def dog(T, x, k):
    """The small grey dog from its tail at column x: the back leans between hind and fore paws. Returns its collar."""
    g, d, l = ('dl_greystone', 3.4), ('dl_greystone', 2.2), ('dl_greystone', 4.2)
    q = k % 4
    hind, fore = x + 1, x + 5
    a, b = on(hind), on(fore)
    row = [int(np.floor(a + (b - a) * (i - 1) / 4 + .5)) - 2 for i in range(9)]
    for px, i, tone in ((hind + (1, 2, 1, 0)[q], 1, d), (fore + (0, -1, 0, 1)[q], 5, d), (hind + (0, 0, 1, 1)[q], 1, g), (fore + (1, 1, 0, 0)[q], 5, g)):
        limb(T, [(px, row[i]), (px, on(px))], tone)
    for i in range(1, 6):
        for j, t in enumerate((g, g, l)):
            T.dot(x + i, row[i] - 2 + j, *t)
    limb(T, [(x, row[1] - 2 - (k // 2) % 2), (x, row[1] - 3 - (k // 2) % 2)], g)
    y = row[6]
    for j, r in enumerate(['dgg..', 'dgkg.', 'dggll', '.gl..']):
        for i, ch in enumerate(r):
            if ch != '.':
                T.dot(x + 4 + i, y - 5 + j, *{'g': g, 'd': d, 'l': l, 'k': ('dl_hair', 0)}[ch])
    T.dot(x + 8, y - 3, 'dl_hair', 0)
    T.dot(x + 4, y - 3, *LEAD)
    T.dot(x + 4, y - 2, *LEAD)
    return (x + 3, y - 4), [v - 2 for v in row]


def old(T, c, k):
    x, top, lean = walker(T, 'old', c, k, legs=5)
    w = WHO['old']
    x0 = c + 5
    n, back = dog(T, x0, k)
    s = (x, top + 1)
    #        the lead: one thin line from the fist to the collar; the fist goes up until the line is clear of the back
    for row, d in ((top + 2, 1), (top + 1, 1), (top, 1), (top, 0)):
        e, h = reach(s, (x + 4 + (n[1] > top + 4), row))
        a = (h[0] + 1, h[1] + d)
        if all(a[1] + (n[1] - a[1]) * (q - a[0]) / max(1, n[0] - a[0]) < back[q - x0] - 1.4 for q in range(max(a[0], x0 + 1), n[0])):
            break
    limb(T, [a, n], LEAD)
    arm(T, s, e, h, step_of(w['top'], .6), step_of(w['top'], .6), w['skin'], 1)


STICK = 8.8                           # the case and its handle are one straight stick of one length


def wheel_of(h):
    """Where the stick from the hand h reaches the ground behind."""
    x = min(range(h[0] - 8, h[0] - 1), key=lambda q: abs(np.hypot(h[0] - q, h[1] - on(q)) - STICK))
    return x, min(on(x), on(x + 1))


def lie(h):
    """How steeply the case stands, in degrees."""
    x, y = wheel_of(h)
    return np.degrees(np.arctan2(y - h[1], h[0] - x))


def suitcase(T, h):
    x, y = wheel_of(h)
    d = np.hypot(h[0] - x, h[1] - y)
    u, v = (h[0] - x) / d, (h[1] - y) / d
    limb(T, [(x + u * 4, y + v * 4), h], ('dl_hardstone', 4.8))
    a, b = (XX - x) * u + (YY - y) * v, (YY - y) * u - (XX - x) * v
    case = (a > .6) & (a < 5.2) & (b > -1.9) & (b < 1.3) & ((a < 4.4) | (abs(b + .3) < 1.1))
    T.put(case, 'dl_cloth_red', 3.4)
    T.put(case & (b < -.9), 'dl_cloth_red', 4.2)
    T.dot(x, y, 'dl_hair', 1.4)


def young(T, c, k):
    x, top, lean = walker(T, 'red', c, k)
    w = WHO['red']
    s = (x - 1, top + 1)
    #        the hand goes down uphill and up downhill, so that the case never lies down
    h = min(((s[0] + a, s[1] + b) for a, b in ((-3, 3), (-4, 2), (-5, 1), (-3, 1), (-4, 0), (-3, -1))), key=lambda h: abs(lie(h) - 50))
    suitcase(T, h)
    e, h = reach(s, h, (.3, 0))
    arm(T, s, e, h, step_of(w['top'], .5), step_of(w['top'], .5), w['skin'], -1)


SWING = (((2, 1), (2, 2), (3, 2), (4, 2), (4, 1)), ((-2, 0), (-2, 1), (-3, 1), (-3, 2), (-3, 3)),
         ((0, 0), (0, 1), (1, 1), (2, 1), (3, 1)), ((-1, 0), (-2, 0), (-2, 1), (-3, 1), (-3, 2)))
HANG = (((2, 0), (2, 1), (2, 2), (3, 2), (3, 3)), ((-2, 0), (-2, 1), (-3, 1), (-3, 2), (-3, 3)))
JOY = (((2, 1), (3, 1), (4, 1), (5, 1), (5, 0)), ((-2, 1), (-3, 1), (-4, 1), (-5, 1), (-5, 0)))


#        the girl's legs: (leg in front, leg behind), each from the hem down as columns before the middle of the dress and rows below its hem: two pixels
#        of skin and a shoe of two, three steps from hem to sole in every pose. The first pixel of a shoe that stands is the one that bears her
RUN = {'land': (((1, 1), (2, 2), (2, 3), (3, 3)), ((-1, 1), (-2, 2), (-3, 2), (-4, 2))),       # down on the foot in front, the other heel up behind
       'push': (((2, 1), (3, 1), (3, 2), (4, 2)), ((-2, 1), (-3, 2), (-4, 3), (-5, 3))),       # off the foot behind, the other knee up in front
       'climb': (((2, 1), (3, 0), (4, 0), (5, 0)), ((0, 1), (-1, 2), (-1, 3), (-2, 3))),       # the same on the slope, the foot nearly under her
       'leap': (((2, 1), (3, 1), (4, 1), (5, 1)), ((-2, 1), (-3, 1), (-4, 2), (-5, 2)))}        # over the crest, both feet in the air
AIR = 44                              # the row of the hem in the leap


def girl(T, c, do, k, face, look):
    """The girl; `do` is a pose of RUN with the leg that is in front, 'near' or 'far', or 'stand'."""
    w = WHO['girl']
    lean = slope(c, face)
    near = (k // 2) % 2
    if do == 'stand':
        lean, hip = 0, on(c) - 3
        for i, (f, up, bend) in sorted(enumerate(((1, 0, 0), (-1, 0, 0))), key=lambda z: z[0] == near):
            leg(T, (c + np.sign(f) * face * .6, hip), c + f * face, up, step_of(w['legs'], 0 if i == near else -.8), step_of(w['shoe'], 0 if i == near else -1.4), face, bend, True, 1)
    else:
        pose, lead = do.split()
        pair = RUN[pose]
        bears = pair[0 if pose == 'land' else 1][2]
        hip = AIR if pose == 'leap' else on(c + face * bears[0]) - 3
        for q, mine in sorted(zip(pair, (lead == 'near', lead != 'near')), key=lambda z: z[1]):
            for i, (a, b) in enumerate(q):
                T.dot(c + face * a, hip + b, *(step_of(w['legs'], 0 if mine else -.8) if i < 2 else step_of(w['shoe'], 0 if mine else -1.4)))
    top = hip - 3
    for j, (a, b) in enumerate(((-1, 1), (-1, 1), (-2, 1), (-2, 2))):
        for i in range(a, b + 1):
            T.dot(c + face * (i + (lean if j < 2 else 0)), top + j, *step_of(w['top'], -1.2 if j == 3 else -.6 if i == a else 0))
    x = c + face * lean
    #        five pixels an arm, each sharing an edge with the next. She runs with bent elbows, near and far arm swapping with the stride;
    #        on the way back both go out to the sides, for joy; when she stands they hang beside the dress
    if do == 'stand':
        pair = ((0, HANG[0]), (0, HANG[1]))
    elif face < 0:
        pair = ((0, JOY[0]), (0, JOY[1]))
    else:
        pair = ((-.8, SWING[1 - near]), (0, SWING[2 + near]))
    for by, q in pair:
        for i, (a, b) in enumerate(q):
            T.dot(x + face * a, top + b, *(step_of(w['skin'], by) if i > 1 else step_of(w['top'], .8 + by)))
    head(T, 'girl', x, top - 5, look)


# ---- who is where. Everybody: column at frame 0 of the count, frame of the beat, columns after one and after two moves; the third frame holds
WALKERS = ((jogger, -5, 0, (0, 7, 15)), (mother, -20, 0, (0, 4, 9)), (old, -42, 1, (0, 4, 9)), (young, -56, 2, (0, 4, 9)))


def crowd(k):
    """Who is in the picture at frame k: the drawing, the middle column and the pose of the walk."""
    out = []
    t = k % FRAMES
    for u in (t, t + FRAMES):
        for fn, c, late, way in WALKERS:
            n, m = divmod(u + late, 3)
            c = c - way[2] * late // 3 + way[2] * n + way[m]
            if -24 < c < 78:
                out.append((fn, c, 2 * n + m))
    return out


START = 7                             # the loop begins with the jogger on the wave
#        the girl: from which frame on (column, what, facing, looking), and the pose of the run
GIRL = {28: (-8, 'land near', 1, 1), 29: (-1, 'push far', 1, 1), 30: (7, 'land far', 1, 1), 32: (14, 'push near', 1, 1), 33: (22, 'land near', 1, 1),
        35: (26, 'climb far', 1, 1), 36: (38, 'leap far', 1, 1), 38: (44, 'stand', 1, 1), 39: (44, 'stand', 1, -1),
        43: (43, 'climb far', -1, -1), 44: (31, 'leap far', -1, -1), 46: (22, 'stand', -1, -1), 47: (22, 'stand', 1, 1),
        49: (24, 'climb far', 1, 1), 50: (36, 'leap far', 1, 1), 52: (45, 'land far', 1, 1), 53: (52, 'push near', 1, 1), 55: (62, 'land near', 1, 1)}


def folk(T, k):
    for fn, c, u in crowd(k):
        fn(T, c, u)
    for u in (k, k + FRAMES):
        if 28 <= u < 56:
            q = max(q for q in GIRL if q <= u)
            c, do, face, look = GIRL[q]
            girl(T, c, do, sorted(GIRL).index(q), face, look)


def scene(p, art):
    p = (p + START) % FRAMES
    T = Tones()
    house(T, p, art)
    pavement(T, p, art)
    folk(T, p)
    tree(T, p, art)
    leaves(T, p, art)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(scene(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the wavy pavement')


if __name__ == '__main__':
    skies = {'old brick in tree shade': [(y, pk.shade('dl_shadybrick', s)) for y, s in ((0, 2.1), (26, 2.1))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
