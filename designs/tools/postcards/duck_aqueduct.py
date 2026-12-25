"""duck-aqueduct: at Metamora an old canal crosses a creek inside a covered wooden bridge, and two lines of ducks meet there, one above and one below; one of the Indiana series, held for 20 May 2029, on a 64x64 LED panel.

The picture. A soft green forenoon. A long low wooden bridge with a pitched roof of grey sheets stands on two stone abutments. A level sheet of sky-blue water comes in from the left edge, runs through the bridge from end to end and goes out to the right edge, held in by a pale lip and, over the creek, by a trough of grey-brown boards, from which a drop falls now and then. Below it the creek comes out from under the bridge toward us, dark green, in the shade, between two uneven banks of grass and gravel that run forward and outward from the foot of each abutment; short light strokes come from under the beam and spread toward us with the current. Woods behind. No boat, nobody in it.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A line of ducks swims along the canal to the right and into the bridge: three brown hens and, last, one grey drake with a green head. In the creek another line swims to the left: three drakes and, last, one brown hen. The two lines halt, each duck close behind the one before it. A hen up there hangs her head over the edge and looks down; a drake down there looks up, neck stretched and head laid back. Then all of them do: heads down, heads up. All eight tilt their heads to the other side, at the same moment, and back: water over there, too? Then both lines go on, one duck after another. The last of each line stays a beat longer. Each of the two is of the other line's kind, and now they look at each other, slantwise, and tilt their heads once more. Then they hurry after their own.

How the loop closes. Nothing is taken back. The hurrying drake leaves the bridge at the right and the hen leaves the creek at the left while the next line is already coming in behind them; it stands in frame 0 where the first one stood.

The face. The light text pair stands on the deep shade of the woods. The bridge begins at row 27, below the date, and both waters, both lines and the bridge fit in the 37 rows from there; nothing moves above row 34. The art version raises the bridge by eight rows, opens a strip of pale sky over the trees and gives the creek and its banks more room.

Facts, each from a page or a picture that was looked at. Federal Highway Administration, byways photo library: a wooden covered aqueduct 70 feet long, Duck Creek 16 feet below, a metal roof with mottled red paint, red upright boards on the south side, the north side open framed. American Society of Civil Engineers, historic landmarks: a span of 71 feet, completed in 1847 after a flood had carried off an open trough, the oldest wooden covered aqueduct in the country, restored for visitors in 1948. Wikipedia: about 90 feet long over all, 25 feet high, water normally two to three feet deep in a trough of oak, a standing seam roof of the 20th century, the trough renewed in 2005. Historic American Engineering Record, survey IN-108, photographs of the north side and the east portal, looked at for facts of shape only: a long low roof, thin posts, a trough hung below, stone abutments, a creek with a bar of gravel, a long arch in the truss. Local radio reports: the canal has been dry for weeks at a time, and more than 14 million dollars are planned for the aqueduct, the dam and a lock. The National Register form, the site's page at an architectural historians' archive and a marker database could not be read. Mallard, Wikipedia: 50 to 65 cm long.

Sizes. The bridge is 45 columns between its outer posts for about 21.5 m, 2.1 px to the metre. From the lip of the canal to the creek's near water it is 9 or 10 rows for 16 feet, which is that scale. The bridge itself, from ridge to beam, is 21 rows where 16 would be right, a third too tall, so that a duck fits under the roof. A duck is 10 px long where life would show little more than one, so it is about eight times too large, or nobody would see its eye.

Where it departs from them. We look from the north, the open side, a little from above, so that the canal's surface shows; from the creek one would see only the trough. The roof is plain weathered grey and not red, which sets it apart from the library's two red bridges. The low railing and the leaning props of the trough are left out: posts and rails make crosses. The canal's banks are cut short, 9 columns on the left and 10 on the right. The canal is full.

The banks are drawn from the shape of the place, not from a survey. Set here for the series: the ramp `in_drakegreen`, a drake's head. `way` says how far each duck is past its halt, counted on through the loop; the heads hang on `HEADS`, one table for both lines, so the tilt is one moment.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'duck-aqueduct'
FRAMES, SPEED = 48, 200
META = {"title": "Water over Water", "category": "nature",
        "description": "At Metamora, Indiana, an old canal crosses a creek inside a covered wooden bridge. A line of brown ducks swims in at one end, and in the creek below a line of grey ones swims the other way. Both lines stop. Heads down, heads up, heads to one side: water over there, too? Then everybody goes on, except the last one of each line, who takes one more look at the other. "
                       "#indiana #metamora #canal #ducks #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'in_washedsky': pk.make_ramp(['#20385A', '#40628A', '#84A8BE', '#BCD6D4', '#E8ECD2', '#FFF8E0']),
    'in_wetlimestone': pk.make_ramp(['#323E4E', '#64707A', '#9EA298', '#D2CAB0', '#F2E8CC', '#FFFAEA']),
    'in_bridgeboards': pk.make_ramp(['#221E20', '#484040', '#746A60', '#A0968A', '#CCC4B4', '#F4F0E2']),
    'in_drakegreen': pk.make_ramp(['#06201E', '#0C4A3C', '#148058', '#46B27C', '#A2DEB0', '#ECFAE6']),
    # ---- carried over through Maryland's opener from earlier series, colours unchanged
    'in_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'in_buzzard': pk.make_ramp(['#1E1618', '#443230', '#745846', '#A88A68', '#DAC49C', '#FAF0D8']),
    'in_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'in_billgold': pk.make_ramp(['#5A3A1E', '#9C6E24', '#DCA838', '#F6D164', '#FFECA2', '#FFFAE0']),
    'in_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'in_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'in_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'in_greenwater': pk.make_ramp(['#0E2A2A', '#1C4A44', '#357062', '#629A82', '#A4C4A8', '#E6EAD0']),
    'in_sparrow': pk.make_ramp(['#1A121E', '#4A2822', '#8A4E2C', '#BA8658', '#DCC4A0', '#FBF0DC']),
})
# drawn in quarter steps
FINE = ('in_washedsky', 'in_greenwater',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan. UP: how many rows the bridge and the canal stand higher than on the face; POOL: row of the lower ducks' waterline
UP = {False: 0, True: 8}
POOL = {False: 60, True: 57}
POSTS = (9, 20, 31, 42, 53)
WEST, EAST = 9, 53                                                          # the outer posts of the bridge

WOODS = {False: ((0, .9), (12, 1.3), (25, 2.0), (31, 3.4), (37, 4.8)), True: ((0, 3.2), (8, 2.6), (17, 2.4), (28, 3.6))}


def woods(T, p, art):
    """Woods in three depths of one green: calm behind the clock, crowns with lit edges elsewhere."""
    s = np.interp(YY, *zip(*WOODS[art]))
    T.put(YY < 50, 'in_livewoods', whole(s, 4))
    u = UP[art]
    if art:
        T.put((YY < 5) & (XX < 50), 'in_washedsky', whole(6.0 + .22 * YY, 4))
    for x, y, a, b, lit in CROWNS[art]:
        d = ((XX - x) / a) ** 2 + ((YY - y) / b) ** 2 + .5 * (vn(XX, YY, 2.6, 3) - .5)
        on = d < 1
        T.put(on & (YY < 40 - u), 'in_livewoods', whole(np.clip(lit - .9 * (YY - y) / b - .5 * (XX - x) / a + .9 * (vn(XX, YY, 2.0, 8) - .5), 0, 10), 2))


CROWNS = {False: ((2, 27, 7, 8, 4.2), (62, 26, 7, 9, 3.8), (9, 33, 7, 6, 5.0), (56, 33, 7, 6, 4.4), (1, 36, 5, 5, 5.4), (63, 36, 4, 5, 5.0)),
          True: ((3, 6, 11, 8, 4.8), (20, 9, 10, 6, 4.4), (36, 10, 12, 6, 4.0), (52, 6, 9, 7, 4.2), (63, 5, 6, 9, 3.6), (0, 14, 8, 10, 4.6), (17, 12, 10, 7, 3.6), (38, 11, 11, 7, 3.4), (57, 15, 8, 9, 3.6), (3, 25, 6, 6, 5.0), (61, 25, 5, 6, 4.4))}


def canal(T, p, art):
    """The upper water: one level sheet from edge to edge that carries the sky, with grass behind and a pale stone lip in front."""
    u = UP[art]
    y = YY + u
    T.put((y >= 35) & (y <= 36), 'in_youngleaf', whole(3.8 + 1.2 * (vn(XX, YY, 2.2, 5) > .5) - 1.0 * (y == 36), 2))
    T.put((y >= 37) & (y <= 41), 'in_washedsky', np.where(y == 37, 4.0, 5.0))
    for x0, x1, r in ((0, 5, 39), (8, 12, 41), (50, 56, 41), (56, 62, 39)):
        T.put((y == r) & (XX >= x0) & (XX <= x1), 'in_washedsky', 6.0)


# ---- the banks of the creek: how many columns each one takes, by row (counted on the face; the art version has more rows below)
WEST_BANK = {False: ((53, 13), (54, 11), (55, 8), (56, 6), (57, 3), (58, 2), (63, 0)), True: ((53, 14), (55, 11), (57, 11), (59, 8), (62, 6), (65, 3), (68, 2), (71, 0))}
EAST_BANK = {False: ((53, 12), (54, 13), (55, 9), (56, 5), (57, 4), (58, 3), (63, 1)), True: ((53, 12), (55, 14), (57, 12), (59, 7), (62, 6), (65, 4), (68, 3), (71, 1))}


def banks(art):
    """The ground on both sides of the creek, and how far each pixel of it is from the water."""
    y = YY + UP[art]
    west = np.interp(y, *zip(*WEST_BANK[art])) + 1.4 * (vn(0 * XX, YY, 1.3, 31) - .5) - 1 - XX
    east = np.interp(y, *zip(*EAST_BANK[art])) + 1.4 * (vn(0 * XX, YY, 1.3, 37) - .5) - 1 - (63 - XX)
    dry = np.maximum(west, east)
    return (y >= 53) & (dry >= 0), dry


def bank(T, art, only=None):
    on, dry = banks(art)
    on = on if only is None else on & only
    grass = dry >= 5.5 * vn(XX, YY, 3.4, 47) - 1.2 + 2.6 * (XX > 31)             # gravel in patches, more of it on the right
    T.put(on, 'in_wetlimestone', whole(np.where(dry < .8, 2.8, 3.4 + 1.4 * (vn(XX, YY, 1.2, 43) - .4)), 2))
    T.put(on & grass, 'in_youngleaf', whole(1.7 + 1.7 * vn(XX, YY, 1.8, 45), 2))


# ---- the current: strokes that come out from under the beam, spread and run toward us. Each lane: (how far to the side it drifts, its phase)
LANES = ((-1.5, 1), (-1.05, 6), (-.7, 3), (-.32, 0), (.12, 5), (.5, 2), (.85, 7), (1.3, 4))


def creek(T, p, art):
    """The lower water: out from under the bridge toward us between its two banks, wider and wider, in shade."""
    y = YY + UP[art]
    tone = np.interp(y, (49, 52, 56, 64, 73), (1.2, 2.4, 3.5, 3.8, 4.2))
    T.put(y >= 49, 'in_greenwater', whole(tone, 2))
    # beyond the bridge the creek lies in the light again
    T.put((y == 49) & (np.abs(XX - 31) <= 18), 'in_livewoods', np.where(np.abs(XX - 33) < 11, 5.0, 3.0))
    T.put((y == 50) & (np.abs(XX - 33) <= 9), 'in_greenwater', 3.6)
    reach = 16 if art else 8
    for side, phase in LANES:
        for more in range(0, reach, 8):
            r = (p + phase + more) % reach
            for k in (0, 1, 2):
                a, b = (31 + side * (9 + 1.5 * (r + k + d)) for d in (0, 1))
                T.put((y == 50 + r + k) & (y < (58 if art else 54)) & (XX >= np.floor(min(a, b))) & (XX <= np.floor(max(a, b) - .3)), 'in_greenwater', whole(tone + (1.0, 1.7, 1.4)[k], 2))
    # farther out the ripples lie across, long and slow
    for i, (x, r, w) in enumerate(((27, 62, 9), (7, 63, 6), (50, 62, 8), (15, 70, 8), (40, 67, 10), (27, 71, 12))):
        dx = (p // 8 + i) % 4 - 1
        T.put((y == r) & (XX >= x + dx) & (XX < x + dx + w), 'in_greenwater', whole(tone + .9, 2))
    bank(T, art)


def tufts(T, art):
    """Bank and blades at the picture's edges, in front of the ducks that swim in and out behind them."""
    bank(T, art, YY >= POOL[art] - 5)
    for x, h, lean in ((0, 8, 0), (1, 5, 1), (3, 3, 0), (63, 7, 0), (62, 4, -1)):
        for k in range(h):
            T.dot(x + lean * (k // 3), POOL[art] + 2 - k, 'in_youngleaf', 2.4 + .4 * k)


def bridge_back(T, p, art):
    """Inside the bridge: the far wall of boards in shade, and the canal running through under the roof."""
    y = YY + UP[art]
    inside = (XX > WEST) & (XX < EAST)
    T.put(inside & (y >= 33) & (y <= 38), 'in_bridgeboards', np.where(XX % 4 == 0, .4, 1.2))
    # one long shallow arch of the truss along the far wall
    arch = 33.6 + 5.4 * ((XX - 31) / 22) ** 2
    T.put(inside & (np.abs(y - arch) < .95) & (y <= 38), 'in_bridgeboards', 3.0)
    T.put(inside & (y >= 38) & (y <= 41), 'in_washedsky', np.where(y == 38, 2.0, 2.8))


def bridge(T, p, art):
    y = YY + UP[art]
    # abutments and the walls that hold the canal up
    for x0, x1 in ((0, 11), (51, 63)):
        wall = (XX >= x0) & (XX <= x1) & (y >= 43) & (y <= 52)
        course = (y - 43) // 3
        T.put(wall, 'in_wetlimestone', whole(5.0 - .22 * (y - 43) + .8 * (_hash((XX + course * 3) // 6, course, 2) - .5) - (.9 if x0 else 0), 2))
        T.put(wall & (((y - 43) % 3 == 2) | ((XX + course * 3) % 6 == 0)), 'in_wetlimestone', 2.0)
    T.put(y == 42, 'in_wetlimestone', np.where(XX < 34, 7.4, 6.4))
    # the trough: upright boards under a level timber, a beam below, its shade over the creek
    span = (XX >= WEST) & (XX <= EAST)
    T.put(span & (y == 42), 'in_bridgeboards', 7.0)
    T.put(span & (y >= 43) & (y <= 46), 'in_bridgeboards', np.where((XX - 9) % 4 == 0, 2.6, np.where(y == 43, 3.8, 4.8)))
    T.put(span & (y == 47), 'in_bridgeboards', 2.0)
    T.put((XX > 11) & (XX < 51) & (y == 48), 'in_bridgeboards', .4)
    # posts with short braces
    for x in POSTS:
        T.put((XX == x) & (y >= 33) & (y <= 41), 'in_bridgeboards', 5.4)
        T.put((y == 33) & (np.abs(XX - x) <= 1) & span, 'in_bridgeboards', 4.0)
    # the roof: long, low, a slope of grey sheets with standing seams
    r = y - 27
    slope = (r >= 0) & (r <= 5) & (XX >= 8 - r * .4) & (XX <= 54 + r * .4)
    T.put(slope, 'in_bridgeboards', whole(np.where((XX - 9) % 4 == 0, 5.0, 6.6) - .12 * r - .6 * (XX > 36), 2))
    T.put(slope & (r == 0), 'in_bridgeboards', 7.6)
    T.put((r == 5) & slope, 'in_bridgeboards', 3.0)


# ---- the drops from the trough: (column, pose it lets go)
DRIPS = ((21, 3), (39, 13), (21, 19), (33, 27))


def drips(T, p, art):
    y0 = 48 - UP[art]
    for x, t in DRIPS:
        k = (p - t) % BEATS
        if k < 3:
            T.dot(x, y0 + 2 * k, 'in_greenwater', 7.6)
            T.dot(x, y0 + 2 * k + 1, 'in_greenwater', 7.6)


# ---- the ducks. Ten columns, looking right; row 5 is the waterline. Heads that look down hang over the trough's edge, two rows below it
SWIM = ['......hh..', '.....hehBB', 't....hhh..', 'tb.bbkkc..', 'rbwwwwccc.', '.rbbbbcc..']
DOWN = ['..........', '..........', 't.....hhh.', 'tb...khhh.', 'rbwwwckheh', '.rbbbb.hhh', '........BB', '.........B']
DTILT = ['..........', '..........', 't.....hhh.', 'tb...khehh', 'rbwwwckhhh', '.rbbbb.hh.', '......BB..', '......B...']
LOOK = ['.....hh.BB', '....hheBB.', '....hhh...', 't....nn...', 'tb.bbkkc..', 'rbwwwwccc.', '.rbbbbcc..']
LTILT = ['..BB.hh...', '...BBehh..', '.....hhh..', 't....nn...', 'tb.bbkkc..', 'rbwwwwccc.', '.rbbbbcc..']
#         shape: rows and how many of them lie below the waterline
SHAPES = {'swim': (SWIM, 0), 'down': (DOWN, 2), 'dtilt': (DTILT, 2), 'look': (LOOK, 0), 'ltilt': (LTILT, 0)}
HEN = {'h': ('in_buzzard', 6.0), 'n': ('in_buzzard', 5.4), 'e': ('in_hair', .2), 'B': ('in_tangerine', 5.0), 't': ('in_buzzard', 6.4), 'b': ('in_buzzard', 4.4), 'r': ('in_buzzard', 3.4), 'c': ('in_buzzard', 4.0), 'k': ('in_buzzard', 5.0), 'w': ('in_buzzard', 5.4)}
DRAKE = {'h': ('in_drakegreen', 4.6), 'n': ('in_drakegreen', 3.8), 'e': ('in_hair', .2), 'B': ('in_billgold', 6.0), 't': ('in_steel', 8.4), 'b': ('in_steel', 6.6), 'r': ('in_steel', 4.4), 'c': ('in_sparrow', 2.6), 'k': ('in_steel', 9.6), 'w': ('in_steel', 8.2)}
ODD = 3                                                                      # the last one of each line belongs to the other kind

STOP = (4, 5, 6, 7)                                                          # pose in which each of the four halts, close behind the one before it
GO = (16, 17, 17, 20)                                                        # and in which each of the four goes on
#        what the heads do: first pose, state
HEADS = {i: {0: 'swim', a: 'A', 12: 'B', 14: 'A', GO[i]: 'swim'} for i, a in enumerate((9, 8, 9, 10))}
HEADS[ODD] = {0: 'swim', 10: 'A', 12: 'B', 14: 'A', 17: 'B', 19: 'A', 20: 'swim'}


def way(i, t):
    """How far duck i is past its halt at pose t (counted on through the loop)."""
    if t < STOP[i]:
        return 3 * (t - STOP[i]) - (i == 2)
    if t < GO[i]:
        return 0
    return min(3 * (t - GO[0] + 1), 4 * (t - GO[i] + 1))


def duck(T, x, foot, kind, shape, flip, moving, wake):
    rows, below = SHAPES[shape]
    T.sprite(rows, x, foot + below, kind, flip)
    back, s = (x + 10, 1) if flip else (x - 1, -1)
    clear = np.min([np.abs(XX - q) for q in POSTS], axis=0) > 1 if not flip else XX >= 0          # no ripple across a post
    for k in (0, 1, 3) if moving else ():
        if 0 <= back + s * k < N:
            T.lift(clear & (YY == foot) & (XX == back + s * k), wake)
    T.lift(clear & (YY == foot + 1) & (XX >= x + 2) & (XX <= x + 6), wake)


def line(T, p, art, upper, leaning=False):
    """One line of four. Upper ducks that lean over the edge are drawn after the bridge, the others behind its posts."""
    foot = (40 - UP[art]) if upper else POOL[art]
    for t in (p - BEATS, p, p + BEATS):
        for i in range(4):
            w = way(i, t)
            x = 43 - 11 * i + w if upper else 9 + 11 * i - w
            state = at_pose(HEADS[i], max(t, 0))
            if not -14 < x < N + 4 or (state != 'swim' and upper) != leaning:
                continue
            shape = state if state == 'swim' else {'A': 'down', 'B': 'dtilt'}[state] if upper else {'A': 'look', 'B': 'ltilt'}[state]
            kind = HEN if upper != (i == ODD) else DRAKE
            duck(T, x, foot, kind, shape, not upper, way(i, t) != way(i, t - 1), .9)


def scene(p, art):
    p = p % BEATS
    T = Tones()
    woods(T, p, art)
    canal(T, p, art)
    creek(T, p, art)
    bridge_back(T, p, art)
    line(T, p, art, True)
    bridge(T, p, art)
    line(T, p, art, True, True)
    drips(T, p, art)
    line(T, p, art, False)
    tufts(T, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the two waters')


if __name__ == '__main__':
    skies = {'the woods': [(y, pk.shade('in_livewoods', s)) for y, s in ((0, .9), (12, 1.3), (24, 1.95))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
