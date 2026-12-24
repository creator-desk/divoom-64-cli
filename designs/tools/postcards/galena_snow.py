"""galena-snow: early dusk in Galena, Illinois, fresh snow on a hill of old brick houses, and a sled dog who has to stop at the hydrant; on a 64x64 LED panel.

The picture. We stand in a quiet side street at the foot of the bluff, our eye at a child's height, and look up the slope. Old brick houses stand in terraces under snowy roofs, smaller the higher they are, with a few gold windows. One long outdoor staircase climbs between the streets, with a landing and a lamp at each. The sun is down behind the left end of the hill: straw and pale green at the horizon, deep blue above. The lamp in the street has just come on.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A dog in harness trots along proudly with a child upright on a wooden sled. At the hydrant it stops dead to sniff. The street falls a little, so the sled slides gently on past it, and the rope turns it round: the child sits nose to nose with the dog. The child gets off and takes the rope; the dog hops onto the empty place, sits, and lets its tongue hang out. So the child hauls the sled in past the hydrant, turns and pulls it on up the street, with a delighted passenger.
At the top the dog hops down, the child sits on the sled again, the dog leans into its harness and the sled swings round behind it.

How the loop closes. Every change of place is seen. The hydrant is wholly hidden behind the riding dog for one pose and stands clear of it in all others. The sled goes left past the dog and comes back to the right by the same way; dog and child get off and on in view; the sled is turned twice, each time by its own rope, with a pose from the front between. The last pose is one step behind the first. The smoke takes one full turn in 32 poses. The sled's track of earlier rounds lies in the snow from the start.

The face. The hill rises only at the right and stays under the date; nothing changes at x 10-54 above row 28, where the clock and date have a plain blue sky and the light text pair. Street, sled and story are the same in both versions.

Facts, from written sources (a stairway walker's page on Galena and a page on its Green Street stairs, the encyclopedia's page on the historic district, pages on dog harnesses). The old town lies on a bluff in levels: Main Street, Bench Street, Prospect Street. Outdoor stairs join them: 191 steps by one count at Green Street, a lower flight of 43 and an upper one of 148. After fires in the 1850s new wooden buildings were banned downtown, so it is brick and stone. A pulling harness lies over chest and shoulders with a strap along each flank, and the line starts at its back end.

Sizes. The dog is 20 px from nose to rump and 9 to the shoulder; at 17 px to the metre that is 1.2 m and 0.55. The child is 19 px tall standing: 1.1 m. The sled is 15 px: 0.9 m. The lowest houses are 14 to 16 px, at 1.6 px to the metre some 9 to 10 m.

Where it departs from them. Heads are about twice too large, so that a face can be read. The stairs have some twenty steps instead of 191. The slope of the front street is gentler than the town's. The town's churches, its shops' signs and its presidential house are left out.

New here: the ramps il_husky and il_tangerine; `treads`, `stairs`, `house`, `lamps`, `warm`, `hydrant`, `rope`, `act`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'galena-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Galena", "category": "creative",
        "description": "Early dusk in Galena, Illinois: fresh snow on the brick terraces, lamps just lit along the stairs, and a sled dog who has to stop at the hydrant. "
                       "#snow #dog #pixelart"}
# the series' text pairs: light for deep blue, dusk, night, slate cloud and lamplit walls; dark for morning, late and overcast skies
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    'il_limestone': pk.make_ramp(['#3A3A4C', '#625F66', '#908A84', '#BAB0A0', '#DED4BE', '#F8F0DC']),
    'il_husky': pk.make_ramp(['#1C1E30', '#3A3C50', '#646676', '#9C9896', '#DAD0C0', '#FFF6E4']),   # the sled dog: warm grey saddle (2-4), cream (8-9)
    'il_tangerine': pk.make_ramp(['#4A1A2C', '#8E3428', '#D05A24', '#F28636', '#FCB670', '#FFE4BC']),   # the child's coat
    'il_bluehour': pk.make_ramp(['#0E1C4E', '#1C3678', '#325E9E', '#6490B4', '#AEC0B8', '#F6DCA8']),
    'il_snowshade': pk.make_ramp(['#26345A', '#42557E', '#6A7BA2', '#979FBE', '#C6BECE', '#F0DCDA']),
    'il_hillside': pk.make_ramp(['#1E2040', '#34355A', '#524E70', '#7A7086', '#AA9C9E', '#E0D2C2']),
    'il_brick': pk.make_ramp(['#30142C', '#642A30', '#9C4636', '#C8704C', '#E8A07A', '#FCD8B4']),
    'il_brickshade': pk.make_ramp(['#181630', '#342442', '#5A3850', '#865866', '#B48C8C', '#E4CCC0']),
    'il_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'il_shutter_black': pk.make_ramp(['#0A0C1A', '#1A1C2C', '#303442', '#545A66', '#8C9094', '#D0D0C8']),
    'il_slateroof': pk.make_ramp(['#161C34', '#2C3650', '#4A566E', '#707C8E', '#A2A8AE', '#DEDCD2']),
    'il_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'il_window': pk.make_ramp(['#3A1C38', '#74383A', '#BE6C36', '#EEA648', '#FFD47E', '#FFF4D2']),
    'il_lamp': pk.make_ramp(['#44243C', '#8C4838', '#D48436', '#F8BA54', '#FFE092', '#FFF9DE']),
    'il_glass': pk.make_ramp(['#0E1A34', '#203858', '#406280', '#7298AC', '#B0CACC', '#ECF4EA']),
    'il_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'il_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'il_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    # skin: deep brown 1-3, brown 4-5, tan 6-7, fair 8-9
    'il_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'il_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'il_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'il_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'il_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'il_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'il_smoke': pk.make_ramp(['#1E2238', '#3E4256', '#686A78', '#96949A', '#C4BEB8', '#EEE6D8']),
})
FINE = ('il_bluehour', 'il_snowshade')   # quarter steps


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


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


# ---- the plan of each version: the same street, sled and stairs; the art has the hill at its full height

# sky: (row, step) stops; brow: the hill's crest; street: the first row of the front street; stairs: (column, row) where each flight begins and ends; tiers: rows of the streets on the hill
PLAN = {
    True: dict(sky=[(0, 2.6), (5, 4.0), (10, 6.4), (14, 8.4), (20, 9.6)], street=43,
               brow=[(-1, 14), (8, 13), (18, 12), (30, 8), (42, 4), (54, 1), (66, -1)]),
    False: dict(sky=[(0, 1.6), (14, 2.8), (24, 3.9), (26, 5.8), (28, 8.0), (31, 9.4)], street=43,
                brow=[(-1, 29), (12, 28.6), (26, 28.4), (34, 27.4), (43, 26.4), (48, 22), (57, 12), (66, 7)]),
}
# a house: column, foot row, width, height to the eaves, rows of roof, kind ('side': eaves to us, 'gable': its end to us), depth of the long side in shade, ramp, step, windows (column, rows above the foot, height, lit), door column or None, chimney columns
HOUSES = {
    True: [
        # the top street
        (35, 15, 7, 4, 3, 'side', 0, 'il_brickshade', 4.6, [(1, 1, 2, 1), (4, 1, 2, 0)], None, [6]),
        (54, 10, 5, 4, 3, 'gable', 3, 'il_brickshade', 4.2, [(1, 1, 2, 0), (3, 1, 2, 1)], None, [6]),
        (20, 15, 7, 4, 2, 'side', 0, 'il_limestone', 2.8, [(1, 1, 2, 0), (5, 1, 2, 1)], None, [0]),
        # the middle street
        (-2, 28, 10, 7, 4, 'side', 0, 'il_brick', 2.6, [(3, 4, 2, 0), (7, 4, 2, 1), (4, 0, 2, 0)], None, [8]),
        (10, 28, 7, 7, 4, 'gable', 3, 'il_brickshade', 4.8, [(1, 4, 2, 1), (5, 4, 2, 0)], 3, [9]),
        (45, 29, 9, 6, 3, 'side', 0, 'il_brick', 3.0, [(1, 3, 2, 0), (4, 3, 2, 0), (7, 3, 2, 1)], 2, [8]),
        (57, 29, 6, 6, 3, 'gable', 3, 'il_paint_cream', 2.0, [(1, 3, 2, 1)], None, [7]),
        # the lower street
        (33, 42, 12, 10, 4, 'side', 0, 'il_brick', 3.4, [(1, 6, 3, 0), (5, 6, 3, 1), (9, 6, 3, 0), (9, 1, 3, 1), (1, 1, 3, 0)], 5, [0, 11]),
        (47, 42, 10, 10, 6, 'gable', 5, 'il_brickshade', 5.0, [(1, 6, 3, 1), (4, 6, 3, 0), (7, 6, 3, 0), (7, 1, 3, 0)], 2, [13]),
    ],
    False: [
        (56, 16, 7, 4, 3, 'side', 0, 'il_brickshade', 4.6, [(1, 1, 2, 1), (4, 1, 2, 0)], None, [1]),
        (-3, 42, 10, 7, 4, 'side', 0, 'il_brick', 2.6, [(4, 4, 2, 1), (8, 4, 2, 0)], None, [8]),
        (45, 33, 8, 4, 3, 'side', 0, 'il_brick', 2.8, [(1, 1, 2, 0), (4, 1, 2, 1), (6, 1, 2, 0)], None, [7]),
        (55, 34, 6, 5, 3, 'gable', 4, 'il_paint_cream', 2.0, [(1, 2, 2, 0)], None, [7]),
        (33, 42, 11, 8, 3, 'side', 0, 'il_brick', 3.4, [(1, 5, 2, 1), (5, 5, 2, 0), (8, 5, 2, 0), (8, 1, 3, 1)], 4, [0, 10]),
        (47, 42, 9, 7, 5, 'gable', 5, 'il_brickshade', 5.0, [(1, 4, 2, 0), (4, 4, 2, 1), (7, 4, 2, 0)], 2, [12]),
    ],
}
# the stairs, flight by flight from the bottom: steps, columns and rows a step, rows from tread to rail; a landing of three or four columns after each
STAIRS = {True: dict(x=4, y=42, flights=[(6, 3, 2, 4), (6, 3, 2, 3), (9, 2, 1, 2)], rest=(4, 3)),
          False: dict(x=11, y=42, flights=[(3, 3, 2, 4), (8, 2, 1, 2), (11, 2, 1, 2)], rest=(4, 3))}
# streets on the hill: first and last column, row
STREETS = {True: [(-1, 66, 29), (14, 46, 16), (50, 66, 11)], False: [(24, 66, 34), (53, 66, 17)]}


def sky(T, art):
    T.put(YY >= 0, 'il_bluehour', whole(sky_steps(PLAN[art]['sky'], YY), 4))


def brow(art):
    return curve(PLAN[art]['brow'], XX) + 1.3 * (vn(XX, 0 * XX, 2.1, 3) - 0.5)


def hill(T, art):
    """The bluff behind the houses: bare woods in plum grey, a ragged top, snow showing through on the ledges."""
    top = brow(art)
    on = (YY >= top) & (YY < PLAN[art]['street'])
    mass = vn((XX + 0.7 * YY) / 6.0, YY / 4.0, 1.0, 21) - 0.5
    fine = vn(XX / 1.5, YY / 2.6, 1.0, 22) - 0.5
    T.put(on, 'il_hillside', whole(3.2 + 1.4 * mass + 0.8 * fine + 0.8 * (YY - top < 1.5), 2))
    gap = vn((XX - 0.8 * YY) / 7.0, YY / 2.2, 1.0, 23)
    T.put(on & (gap > 0.62) & (YY - top > 2.0), 'il_snowshade', whole(3.4 + 3.0 * (gap - 0.62), 4))


def street(T, x0, x1, row):
    """A street along the hill: trodden snow with a low wall of limestone under it."""
    on = (XX >= x0) & (XX <= x1)
    T.put(on & (YY >= row - 1) & (YY <= row), 'il_snowshade', whole(5.4 + 0.8 * (YY < row) + 0.6 * (vn(XX, 0 * XX, 5.0, row) - 0.5), 4))
    T.put(on & (YY > row) & (YY <= row + 2), 'il_limestone', whole(2.6 - 0.5 * (YY - row - 1) + 0.9 * (vn(XX, YY, 1.6, row + 1) - 0.5), 2))


def house(T, x, foot, w, h, g, kind, deep, ramp, step, panes, door, stacks):
    """A brick house: a flat front to us, the roof under snow with bare slate at the ridge and the eaves, a chimney at one end, tall single panes."""
    eave = foot - h + 1
    peak = eave - g
    near = foot > 37
    white = 6.4 if near else 6.0
    for c in stacks:
        T.put(box(x + c, peak - 2, x + c + (1 if near else 0), eave), 'il_brickshade', 3.6)
        T.put(box(x + c, peak - 3, x + c + (1 if near else 0), peak - 3), 'il_snowshade', 7.4)
    front = box(x, eave, x + w - 1, foot)
    if kind == 'side':
        for j in range(g):
            a = (g - j) // 2
            T.put(box(x - 1 + a, peak + j, x + w - a, peak + j), 'il_snowshade', white + 0.7 - 0.3 * j)
        T.put(box(x + (g + 1) // 2 - 1, peak, x + w - (g + 1) // 2, peak), 'il_slateroof', 3.4)
    else:
        mid = x + (w - 1) / 2.0
        T.put(box(x + w, eave, x + w - 1 + deep, foot), ramp, step - 1.4)
        for j in range(g + 1):
            y, half = peak + j, (w / 2.0 + 0.6) * (j + 0.6) / (g + 0.6)
            a, b = np.ceil(mid - half - 0.01), np.floor(mid + half + 0.01)
            T.put(box(a, y, b, y), ramp, step + 0.2)
            T.put(box(b, y, b + deep, y), 'il_snowshade', white - 0.2 * j)
            T.put(box(a, y, a, y), 'il_snowshade', white + 0.8)
        T.put(box(x + w, eave + 1, x + w - 1 + deep, eave + 1), ramp, step - 2.0)
        front |= box(x, peak + 2, x + w - 1, eave) & T.isa(ramp)
    T.put(box(x, eave, x + w - 1, foot), ramp, step)
    if near:                                                                # a few courses of brick, half a step apart
        n = _hash(np.floor((XX + 2 * (YY % 2)) / 3), YY, 41)
        T.lift(front & T.isa(ramp) & (n > 0.72), -0.5)
        T.lift(front & T.isa(ramp) & (n < 0.12), 0.5)
    if kind == 'side':
        T.put(box(x, eave, x + w - 1, eave), ramp, step - 1.4)
    for c, up, tall, lit in panes:
        y1 = foot - up
        y0 = y1 - tall + 1
        wide = 1 if near and w > 9 else 0
        T.put(box(x + c, y0, x + c + wide, y1), 'il_window' if lit else 'il_glass', 6.0 if lit else 2.6)
        if lit and tall > 2:
            T.put(box(x + c, y0, x + c + wide, y0), 'il_window', 5.0)
        if near:
            T.put(box(x + c, y1 + 1, x + c + wide, y1 + 1), 'il_snowshade', 6.0)
    if door is not None:
        t = 4 if near else 3
        T.put(box(x + door, foot - t + 1, x + door + (1 if near else 0), foot), 'il_shutter_green', 3.6)


def treads(art):
    """The stairs as a list of (first column, last column, row, rows up to the rail, is a landing): each tread, and each landing."""
    S = STAIRS[art]
    x, y, out = S['x'], S['y'], []
    for i, (n, run, rise, rail) in enumerate(S['flights']):
        for _ in range(n):
            out.append((x, x + run - 1, y, rail, 0))
            x, y = x + run, y - rise
        if i < 2:
            out.append((x, x + S['rest'][i] - 1, y, rail, 1))
            x += S['rest'][i]
            y -= S['flights'][i + 1][2]
    return out


def stairs(T, art):
    """One long flight after another, climbing to the right, with a landing at every street: snow on the treads, limestone under them, and on the far side an iron rail with snow on it."""
    way = treads(art)
    above = YY < PLAN[art]['street']
    for a, b, y, rail, flat in way:                                          # the wall under the steps, then riser and tread
        T.put(box(a, y + 1, b, y + (4 if rail > 3 else 3 if rail > 2 else 2)) & above, 'il_limestone', 2.6)
        T.put(box(a, y + 1, b, y + 1) & above, 'il_limestone', 1.8)
        T.put(box(a, y, b, y), 'il_snowshade', 8.8)
        T.put(box(a, y, a, y), 'il_snowshade', 7.4)
    ends = [(way[0][0], way[0][2])] + [q for a, b, y, _, flat in way if flat for q in ((a, y), (b, y))] + [(way[-1][1], way[-1][2])]
    for x in range(ends[0][0], min(N, ends[-1][0] + 1)):                      # the rail: straight over each flight, level over each landing
        if any(abs(x - q[0]) < 3 for q in LAMPS[art]['far']):               # it stops at the lamps, so that it crosses no post
            continue
        up = next(q[3] for q in way if q[0] <= x <= q[1])
        y = int(round(float(curve(ends, x)) - up + 0.2))
        foot = next(q[2] for q in way if q[0] <= x <= q[1])
        near = x <= ends[1][0]
        if near and x % 6 == ends[0][0] % 6:
            T.put(box(x, y + 1, x, foot - 1), 'il_shutter_black', 3.4)
        T.dot(x, y, 'il_snowshade', 4.8 if near else 3.8)


def ground(x):
    """The row on which feet stand at a column of the front street, which falls gently to the left."""
    return int(round(60.6 - 3.0 * x / 63.0))


def front(T, art):
    """The front street in fresh snow, falling a little to the left; the sled's track of earlier rounds is in it from the start."""
    s = PLAN[art]['street']
    on = YY >= s
    fall = YY + 3.0 * (XX - 32) / 63.0 * np.clip((YY - s) / 12.0, 0, 1)
    st = 5.9 - 0.02 * (YY - s) + 1.1 * (vn((XX + 2 * fall) / 15.0, fall / 2.6, 1.0, 51) - 0.5)
    T.put(on, 'il_snowshade', whole(st, 4))
    T.put(YY == s, 'il_snowshade', 4.4)
    for x in range(N):                                                      # the track: the farther runner's line, paws beside it, the nearer runner's line
        y = ground(x)
        T.dot(x, y + 2, 'il_snowshade', 4.6 if _hash(x // 5, 1, 61) > 0.2 else 5.4)
        if x % 7 in (2, 3):
            T.dot(x, y - (x // 7) % 2, 'il_snowshade', 4.4)


LAMPS = {True: dict(near=(29, 43, 12), far=[(22, 30, 7), (46, 17, 6)]), False: dict(near=(27, 43, 12), far=[(22, 35, 7), (48, 25, 6)])}   # column, row of the foot, rows high


def lamps(T, art):
    """Plain lanterns on straight posts, no arm: one in the street, small ones on the landings of the stairs."""
    c, foot, h = LAMPS[art]['near']
    T.put(box(c, foot - h, c, foot), 'il_shutter_black', 1.8)
    T.put(box(c - 1, foot, c + 1, foot), 'il_shutter_black', 1.8)
    T.sprite(['.s.', 'kkk', 'gGg', 'gGg', 'ggg', '.k.'], c - 1, foot - h + 5, dict(s=('il_snowshade', 8.0), k=('il_shutter_black', 1.6), g=('il_lamp', 7.0), G=('il_lamp', 9.4)))
    for c, foot, h in LAMPS[art]['far']:
        T.put(box(c, foot - h + 2, c, foot - 1), 'il_shutter_black', 2.4)
        T.put(box(c, foot - h, c, foot - h + 1), 'il_lamp', 8.6)
        T.dot(c, foot - h - 1, 'il_shutter_black', 2.4)


def warm(im, art, T, who):
    """Lamplight laid over the finished picture, scaled by each pixel's own brightness, so that blue snow turns gold without an edge: a halo round each lantern and a pool on the street below the near one."""
    a = np.zeros((N, N))
    c, foot, h = LAMPS[art]['near']
    hub = foot - h + 2.5
    a = np.maximum(a, 0.42 * np.clip(1 - np.hypot(XX - c, YY - hub) / 9.0, 0, 1) * (YY < PLAN[art]['street']))
    a = np.maximum(a, 0.62 * np.clip(1 - np.hypot((XX - c) / 25.0, (YY - foot - 3) / 9.0), 0, 1) ** 0.9 * (YY >= PLAN[art]['street']))
    for c, foot, h in LAMPS[art]['far']:
        a = np.maximum(a, 0.45 * np.clip(1 - np.hypot(XX - c, YY - foot + h - 1) / 6.0, 0, 1))
    if not art:
        a = a * np.where((XX >= 10) & (XX <= 54), np.clip((YY - 25.0) / 4.0, 0, 1), 1)
    a = np.where(who, 0.3 * a, a)                                            # people, dog and sled keep their own colours
    a = np.where(T.isa('il_lamp', 'il_window'), 0, np.round(a * 16) / 16)
    lum = im @ [0.299, 0.587, 0.114]
    return im + (np.array([255.0, 178.0, 98.0]) * np.clip(0.26 + 0.62 * lum[..., None] / 120.0, 0, 1) - im) * a[..., None]


SMOKE = {True: [(17.5, 8, 9, 0.0)], False: [(58, 6, 9, 0.0)]}                # chimney's column, row above it, rows high, turn


def smoke(im, art, p):
    """Wood smoke, one thin unbroken column that widens, leans to the right and fades."""
    for x, y, tall, seed in SMOKE[art]:
        u = (y - YY) / tall
        mid = x + 4.0 * np.clip(u, 0, 1) ** 1.6 + 0.8 * u * np.sin(6.0 * u - 2 * np.pi * p / BEATS + seed)
        a = np.clip(1.25 - np.abs(XX - mid) / (0.8 + 1.5 * u), 0, 1) * np.clip(1 - u, 0, 1) ** 0.7 * (u >= 0) * 0.6
        a = np.round(a * 6) / 6
        im[:] = im * (1 - a[..., None]) + colours('il_smoke', np.full((N, N), 6.5)) * a[..., None]


HYDRANT = ['.ss.',
           'srrs',
           'RrrR',
           '.rr.',
           '.ryR',
           '.ryR',
           '.rrR',
           '.rrR',
           '.rrR',
           'RrrR']
POST = 13                                                                   # the hydrant's first column


def hydrant(T):
    foot = ground(POST) - 2
    T.sprite(HYDRANT, POST, foot, dict(s=('il_snowshade', 8.6), r=('il_paint_red', 5.0), R=('il_paint_red', 3.4), y=('il_paint_yellow', 5.0)))
    T.put(box(POST - 1, foot + 1, POST + 4, foot + 1), 'il_snowshade', 3.8)


# ---- the dog, the child and the sled, hand-drawn facing left; `flip` turns them to the right

DOG = {
    'trot1': ['....g..g............',
              '....gg.gg...........',
              '...gggggg.......ww..',
              '..wgeggGg......wgg..',
              'kwwwwggGg......gg...',
              '.wwwwwggg.....ggg...',
              '...wwwttggggggggg...',
              '....wwwtttttttttt...',
              '....wwwwtgggggggg...',
              '....WwwwtWggggggG...',
              '.....WWwwwwwwwwGG...',
              '.....ww.WWW...wGG...',
              '....ww...WW...ww.G..',
              '...ww....WW..ww..GG.',
              '...w......W..w....G.'],
    'trot2': ['....g..g............',
              '....gg.gg........w..',
              '...gggggg.......wgg.',
              '..wgeggGg......wgg..',
              'kwwwwggGg......gg...',
              '.wwwwwggg.....ggg...',
              '...wwwttggggggggg...',
              '....wwwtttttttttt...',
              '....wwwwtgggggggg...',
              '....WwwwtWggggggG...',
              '.....WWwwwwwwwwGG...',
              '.......wwWW..Gwww...',
              '......ww.WW..GG.ww..',
              '......ww..WW.G...ww.',
              '.......w...W.GG...w.'],
    'stand': ['....g..g............',
              '....gg.gg...........',
              '...gggggg.......ww..',
              '..wgeggGg......wgg..',
              'kwwwwggGg......gg...',
              '.wwwwwggg.....ggg...',
              '...wwwttggggggggg...',
              '....wwwtttttttttt...',
              '....wwwwtgggggggg...',
              '....WwwwtWggggggG...',
              '.....wWwwwwwwwwGG...',
              '.....ww.WW....wwGG..',
              '.....ww.WW....ww.G..',
              '.....ww.WW....ww.G..',
              '....www.WW...www.G..'],
    'sniff': ['................ww..',
              '...............wgg..',
              '...............gg...',
              '..............ggg...',
              '......g.gggggggggg..',
              '...g..gggttttttttt..',
              '...gggggwtgggggggg..',
              '..gggGgwwwtggggggG..',
              '.wgegggwwwwwwwwwGG..',
              'kwwwwg..ww.WW..wwGG.',
              '.wwww...ww.WW..ww.G.',
              '........ww.WW..ww.G.',
              '.......www.WW.www.G.'],
    'leap': ['.....g..g...........',
             '.....gg.gg..........',
             '....gggggg.......ww.',
             '...wgeggGg.....ggg..',
             '.kwwwwggGg...gggg...',
             '..wwwwwggttggggggg..',
             '....wwwwwtttttttggg.',
             '...wwwwwwwtgggggggg.',
             '.wwwwWWWwwwwwwwwGGGG',
             'ww..WWW.........ww.G',
             '.................ww.'],
    'sit': ['...g..g.......',
            '...gg.gg......',
            '..gggggg......',
            '.wgeggGg......',
            'kwwwwgGg......',
            '.wwwwwgg......',
            '..wwwwwttgg...',
            '....wwwttggg..',
            '....wwwtgggg..',
            '....wwwwtgggg.',
            '....wwWwwgggg.',
            '....wwWwwWggww',
            '...wwwWwwwwGgg'],
    'glad': ['...g..g.......',
             '...gg.gg......',
             '..gggggg......',
             '.wggggGg......',
             'kwwxxgGg......',
             '.wwwwwgg......',
             '..pp.wwttgg...',
             '...p.wwttggg..',
             '....wwwtgggg..',
             '....wwwwtgggg.',
             '....wwWwwgggw.',
             '....wwWwwWggww',
             '...wwwWwwwwGgg'],
}
SIDE = ['.....bb......',
        '....nnnn.....',
        '...nnnnnn....',
        '...cccccc....',
        '....lsssh....',
        '....lesss....',
        '...qlssshh...',
        '....vssshh...',
        '....lsssh....']
HOLD = ['....ooooo....', '...ooOoooo...', '..ooOOoooo...', 'mmoooOoooo...', 'mm..oooooo...', '....ooooo....', '....ddddd....']
CHILD = {
    'ride': SIDE + ['....ooooo....',
                    '...ooOoooo...',
                    '..oooOOooo...',
                    '.mmoooOooo...',
                    '.mmddddooo...',
                    '.dddddddddd..',
                    'kkdd..DDDDD..'],
    'pull1': SIDE + ['...ooooo.....',
                     '..ooOoooo....',
                     '..ooOOoooo...',
                     '..oooOoo.oomm',
                     '..ooooo...mm.',
                     '..ooooo......',
                     '..ddddd......',
                     '..dd.ddd.....',
                     '.dd...DDD....',
                     'kkk....kkk...'],
    'pull2': SIDE + ['...ooooo.....',
                     '..ooOoooo....',
                     '..ooOOoooo...',
                     '..oooOoo.oomm',
                     '..ooooo...mm.',
                     '..ooooo......',
                     '..ddddd......',
                     '...dddd......',
                     '...ddDD......',
                     '..kkkkk......'],
    'walk': SIDE + ['...ooooo.....',
                    '..oooOoo.....',
                    '..oooOooo....',
                    '..oooOooo....',
                    '..ooommoo....',
                    '..ooooo......',
                    '..ddddd......',
                    '..dd.ddd.....',
                    '.dd...DDD....',
                    'kkk....kkk...'],
    'hold': SIDE + HOLD + ['....dd.dd....', '....dd.DD....', '...kkk.kkk...'],
    'front': ['.....bb.....',
              '...nnnnnn...',
              '..nnnnnnnn..',
              '..cccccccc..',
              '..HsslssSH..',
              '..HesssesH..',
              '..HssqssSH..',
              '...ssssss...',
              '...ssuusS...',
              '....sssS....',
              '..oooooooo..',
              '.oooOooOooo.',
              '.oooOooOooo.',
              '.mmoOooOomm.',
              '.mmddddddmm.',
              '..ddd..ddd..',
              '..dkk..kkd..'],
}
SLED = {'side': ['i..............',
                 'itttttttttttttt',
                 'i..T....T...T..',
                 '.iiiiiiiiiiiiii'],
        'front': ['.i......i.',
                  '.itttttti.',
                  '.iTTTTTTi.',
                  '.i......i.']}
COAT = dict(g=('il_husky', 3.4), G=('il_husky', 2.4), w=('il_husky', 8.6), W=('il_husky', 6.4), k=('il_hair', 0.0), e=('il_hair', 0.0), x=('il_husky', 1.2), t=('il_cloth_teal', 4.6), p=('il_paint_red', 6.6))
WEAR = dict(b=('il_wool', 8.0), n=('il_denim', 2.0), c=('il_wool', 7.4), l=('il_skin', 5.6), s=('il_skin', 5.0), S=('il_skin', 4.4), q=('il_skin', 6.0), e=('il_hair', 0.0), m=('il_wool', 8.0), h=('il_hair', 2.4), H=('il_hair', 4.0), u=('il_skin', 3.4), v=('il_skin', 4.0), o=('il_tangerine', 5.4), O=('il_tangerine', 4.0),
            d=('il_cloth_plum', 3.0), D=('il_cloth_plum', 2.2), k=('il_shutter_black', 2.0))
WOOD = dict(t=('il_timber', 6.4), T=('il_timber', 4.0), i=('il_shutter_black', 2.4))


# pose by pose. dog: drawing, first column, rows off the street, faces right. sled: first column, 'l', 'r' or 'f' (its nose to the left, to the right, to us). child: drawing, first column (None: on the sled), faces right.
DOGS = [('trot1', 24, 0, 0), ('trot2', 22, 0, 0), ('trot1', 20, 0, 0), ('trot2', 19, 0, 0), ('stand', 18, 0, 0)] + [('sniff', 18, 0, 0)] * 7 + [('stand', 18, 0, 0)] * 3 + [('sniff', 18, 0, 0)] * 2 + \
    [('leap', 19, 1, 0), ('sit', None, 0, 1), ('glad', None, 0, 1), ('glad', None, 0, 1), ('sit', None, 0, 1), ('sit', None, 0, 1)] + [('glad', None, 0, 1)] * 6 + [('leap', 26, 3, 0), ('stand', 25, 0, 0), ('trot2', 25, 0, 0)]
SLEDS = [(47, 'l'), (45, 'l'), (43, 'l'), (42, 'l'), (40, 'l'), (38, 'l'), (33, 'l'), (26, 'l'), (20, 'l'), (14, 'l'), (6, 'l'), (2, 'l'), (-1, 'f')] + [(-2, 'r')] * 5 + [(-3, 'r')] * 3 + \
    [(6, 'r'), (17, 'r'), (18, 'r'), (20, 'r'), (22, 'r'), (24, 'r'), (27, 'r'), (31, 'r'), (36, 'r'), (45, 'f'), (48, 'l')]
KIDS = [('ride', None, 0)] * 12 + [('front', None, 0), ('ride', None, 1), ('ride', None, 1), ('walk', 9, 1), ('walk', 22, 1), ('hold', 30, 0), ('hold', 30, 0), ('hold', 31, 0),
                                   ('hold', 34, 0), ('hold', 34, 0), ('hold', 34, 0), ('pull1', 36, 1), ('pull2', 39, 1), ('pull1', 42, 1), ('hold', 45, 0), ('hold', 47, 0), ('hold', 48, 0), ('hold', 49, 0), ('front', None, 0), ('ride', None, 0)]
assert len(DOGS) == len(SLEDS) == len(KIDS) == BEATS


def rope(T, pts):
    """The one rope, every pixel touching the next, along (column, row) points."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
        for i in range(n + 1):
            T.dot(np.floor(x0 + (x1 - x0) * i / n + 0.5), np.floor(y0 + (y1 - y0) * i / n + 0.5), 'il_paint_yellow', 3.0)


def wag(rows):
    """The same dog with the tip of its tail a column to the left."""
    n = next(j for j, r in enumerate(rows) if 'tttttt' in r) - 3
    return [r[:13] + r[14:] + '.' if j < n else r for j, r in enumerate(rows)]


def act(T, art, p):
    how, dx, up, right = DOGS[p]
    sx, way = SLEDS[p]
    kid, cx, turn = KIDS[p]
    low = ground(sx + 7) + 2                                                # the sled's lane, two rows nearer to us than the dog's
    nose = (sx, low - 3) if way == 'l' else (sx + 14, low - 3)
    held = cx is not None and p >= 17
    if held:                                                                # the child behind the dog and the sled's lane, the rope from hand to sled
        foot = ground(cx + 6) + 1
        x0 = cx
        T.sprite(CHILD[kid], x0, foot, WEAR, flip=bool(turn))
        hand = (x0 + (0 if kid == 'hold' or turn else 12), foot - 6)
        if nose[0] < hand[0]:
            rope(T, [hand, nose])
    if dx is not None:
        foot = ground(dx + 9) - up
        rows = wag(DOG[how]) if p % 2 and p != 7 and how in ('sniff', 'stand') else DOG[how]
        if p == 17:                                                         # the tip of its tail would lie on the child's chin
            rows = rows[:2] + [rows[2][:14] + '......'] + rows[3:]
        T.put(box(dx + 5, foot + up + 1, dx + 17, foot + up + 1) & T.isa('il_snowshade'), 'il_snowshade', 3.6)
        T.sprite(rows, dx, foot, COAT)
        rump = (dx + 16, foot - len(rows) + 1 + next(j for j, r in enumerate(rows) if 'tttttt' in r))
        if way == 'l' and sx > rump[0]:
            mid = (rump[0] + sx) // 2
            rope(T, [rump, (mid, (rump[1] + nose[1]) // 2 + (1 if p < 5 else 3)), nose])
        elif p < 17:
            y = ground(rump[0]) + 1
            rope(T, [rump, (rump[0] + 2, y), (rump[0], y + 2), (nose[0], ground(nose[0]) + 3)])
    T.put(box(sx, low + 1, sx + 14, low + 1) & T.isa('il_snowshade'), 'il_snowshade', 3.4)
    T.sprite(SLED['front' if way == 'f' else 'side'], sx + (2 if way == 'f' else 0), low, WOOD, flip=way == 'r')
    if dx is None:
        T.sprite(DOG[how], sx + 1, low - 3, COAT, flip=True)
    if cx is None:
        if kid == 'front':
            T.sprite(CHILD[kid], sx + 1, low - 2, WEAR)
        else:
            T.sprite(CHILD[kid], sx + (0 if turn else 2), low - 3, WEAR, flip=bool(turn))
    elif not held:
        T.sprite(CHILD[kid], cx, ground(cx + 6) + 3, WEAR, flip=bool(turn))


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        sky(T, art)
        hill(T, art)
        for a, b, r in STREETS[art]:
            street(T, a, b, r)
        lots = HOUSES[art]
        for lot in [q for q in lots if q[1] < 37]:
            house(T, *lot)
        stairs(T, art)
        for lot in [q for q in lots if q[1] >= 37]:
            house(T, *lot)
        front(T, art)
        lamps(T, art)
        hydrant(T)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    T = still(art).copy()
    before = T.copy()
    act(T, art, p)
    who = ((T.name != before.name) | (T.step != before.step)) & ~T.isa('il_snowshade')
    im = np.zeros((N, N, 3))
    T.lay(im)
    smoke(im, art, p)
    return warm(im, art, T, who)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'sled and dog')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('il_bluehour', s)) for y, s in PLAN[False]['sky'] if y < 25]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
