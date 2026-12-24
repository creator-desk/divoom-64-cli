"""sod-house-spring: an old house built of cut turf stands empty on the prairie near Comstock, Nebraska, its roof a small meadow, a meadowlark singing on the stovepipe while the rain moves off and one flower after another opens in the light; held for 22 March 2029, on a 64x64 LED panel.

The picture. The leaving rain hangs as a slate and violet curtain over the whole land, and under it runs a band of yellow light along the horizon. In front of it stands a low, broad house with a turf gable on the left, a plain board door left of the middle and one small window that mirrors the band. The roof is wet new grass with last year's straw, small white pussytoes, a yellow false dandelion and three violet pasqueflowers against the light. On the slightly crooked stovepipe sits one bird with a bright yellow breast. The grass in front stands in a few unlike tufts, wet and calm between them. No smoke, nobody at home.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The low sun comes through gaps in the leaving cloud, and the light creeps along the house from left to right. The meadowlark sings a phrase, and the first flower opens; it sings again, and the second opens; again, and the third. The last bud, the one beside its pipe, stays shut. The bird bends down and looks at it, tilts its head, then stands up and sings straight at it: the light arrives, and the bud opens into the biggest flower of all. We see the light do it. The bird plainly thinks it was the song. Then the next cloud's shade comes along the roof, the flowers fold one after another, the bird looks round after them, and begins all over again. Three times a loop a drop gathers on the lowest blade at the corner of the roof, falls straight down and bends a blade in the grass.

How the loop closes. The rain never quite goes: a gap of 34 columns of light and 30 of shade pass over the land two columns a pose, 64 in a loop, so the shade that leaves at the right is followed by the next from the left. The veils of rain repeat every 32 columns and move one column a pose. Frame 0 stands in the middle of the tale, where the last bud begins to open.

The face. The clock and the date stand on the plain part of the curtain with the light text pair, and nothing moves there. The light band, the house, the pipe and the bird lie wholly below row 28; the wall and the roof are each one row lower than on the art version. There the veils of rain hang through the whole sky and there is more ground in front.

Facts, each from a page that was read. Wikipedia on a sod house near Comstock: 8.8 by 9.5 m, walls 69 cm thick at the ground and 51 cm at the top, blocks about 60 by 40 by 8 to 10 cm. Mother Earth News on sod building in Custer County: walls seven or eight feet high; after the first good rain the roof was covered with waving grass. American Heritage: a sod roof turned green with the spring rains and even bore wildflowers; doors of three or four boards. The Nebraska State Historical Society's leaflet: windows flush with the outside of the wall. The Prairie Ecologist, a Nebraska site: prairie false dandelion in flower on 30 March 2024, pasqueflower on 2 April, pussytoes about the same days. Plantlife: the European pasqueflower opens to follow the sun by day and closes at night. Kansas Wildflowers: false dandelion 4 to 12 inches tall, heads 1 to 2 inches wide. The Audubon field guide: western meadowlark 19 to 26 cm long, yellow breast with a black V, short tail. Audubon Great Plains: it comes back to its nesting grounds in March and April; the male sings from a fence post.

Sizes. The house has 5.5 px to the metre: the front wall is 42 px long, about 7.6 m, the wall 12 or 13 rows high, 2.2 to 2.4 m, the door 5 by 8 rows on the face and 5 by 10 on the art version.

Where it departs from them. The bird is 8 rows high, 9 when it sings, and 10 px from beak to tail, where it would be little more than one, so it is about eight times larger than life, and the pasqueflowers, 5 and 7 px high, would stand about a metre tall; at their true size neither could be seen. The turfs are three rows high and six to eleven px long, five or six times too thick, or they would be a grey haze; most of their joints are left out. The pipe is 2 px wide; its true width was not looked up. Flowers take many minutes to open and close, and the closing under a cloud is our step from the closing at night. In the week of the picture the first of them would just be starting. The house is no portrait of any real one.

Taken from the opener of Nebraska: most of the ramps `ne_*` and the light text pair. New here: the ramp `ne_liftgold`, the moving light `sunlit`, the house in `wall`, `door`, `window`, `roof` and `pipe`, `flowers` with `BLOOM` and `HALF`, and the meadowlark `BIRD`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sod-house-spring'
FRAMES, SPEED = 48, 200
META = {"title": "House of Grass", "category": "nature",
        "description": "The rain moves off over the prairie near Comstock, Nebraska, and low sun comes in under the cloud. An old house of cut turf stands empty, its roof a small meadow. On the crooked stovepipe a western meadowlark sings, and as the light creeps along the roof one flower after another opens. The last bud, right beside the pipe, stays shut. The bird looks down, tilts its head and sings straight at it. "
                       "#meadowlark #nebraska #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ne_busyellow': pk.make_ramp(['#4A2420', '#8C5018', '#D08C18', '#F4B830', '#FFDC74', '#FFF6CA']),
    'ne_henbrown': pk.make_ramp(['#22162A', '#503428', '#865C3A', '#BC9060', '#E6C89C', '#FEF2DA']),
    'ne_yucca': pk.make_ramp(['#18243A', '#34485A', '#5E7264', '#96A078', '#CCCA9C', '#F4F0D2']),
    'ne_railshine': pk.make_ramp(['#141A30', '#303E5C', '#5C6E8E', '#98A8BC', '#D2DADC', '#FFFCEE']),
    'ne_stationmarble': pk.make_ramp(['#3A3040', '#6E5E62', '#A28E82', '#D0BCA2', '#F0E2C6', '#FFFCF0']),
    'ne_cornstubble': pk.make_ramp(['#3C2C36', '#705646', '#A6865C', '#D0B47E', '#EEDCAC', '#FFF8E0']),
    'ne_whooper': pk.make_ramp(['#5C6888', '#8E9AB2', '#BEC6CE', '#E4E4DE', '#FAF6EA', '#FFFFFC']),
    'ne_turfwall': pk.make_ramp(['#20182A', '#443230', '#6E5440', '#A08258', '#D4B47A', '#FAE8BA']),
    'ne_roofgreen': pk.make_ramp(['#142A34', '#2C5240', '#568244', '#92B254', '#CCD87C', '#F6F6C6']),
    'ne_liftgold': pk.make_ramp(['#20284A', '#40486E', '#746E90', '#C09688', '#F8C85E', '#FFF0AE']),
    # ---- carried over through Ohio's opener from earlier series, colours unchanged
    'ne_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
})
# drawn in quarter steps
FINE = ('ne_liftgold',)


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

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


# ---- the plan of each version: rows of the horizon, the foot of the front wall, the eaves, the ridge and the top of the stovepipe
class Plan:
    def __init__(self, art):
        self.art = art
        self.horizon, self.foot, self.eaves, self.ridge, self.pipe = (41, 53, 40, 33, 29) if art else (46, 58, 46, 40, 38)
        self.band = self.horizon - (11 if art else 9)


LEFT, APEX, CORNER, RIGHT = 6, 12, 18, 59      # the end wall runs from LEFT to CORNER under a low gable at APEX, the front wall from CORNER to RIGHT
PIPE = 48                            # left column of the stovepipe
START = 23                           # the pose of the tale that stands in frame 0


def at_pose(table, p):
    """The state of a table of (first pose, state) at pose p."""
    return [v for q, v in table if q <= p][-1]


def steps(stops, at):
    """A step for each place from (place, step) stops."""
    return np.interp(at, [r for r, _ in stops], [v for _, v in stops])


def sunlit(p, x=XX, soft=8.0):
    """How much of the low sun reaches column x: gaps in the leaving cloud drift to the right by two columns a pose, 64 in a loop, light 34 wide."""
    u = (np.asarray(x, float) - 2 * p - 6) % 64          # 0 at the front edge of the shade behind the light
    d = np.minimum(u - 26, 60 - u)                       # columns inside the light
    return np.clip(d / soft + .5, 0, 1)


# ---- sky and land
VEIL = np.interp(np.arange(32), (0, 2, 5, 7, 10, 13, 15, 18, 21, 23, 26, 29, 32), (.1, .5, .8, .45, 1.0, .9, .5, .75, .2, 0, .35, .1, .1))      # how thick the rain hangs, repeated every 32 columns


def sky(T, P, p):
    h = P.horizon
    if P.art:
        base = steps([(0, 0.9), (9, 1.3), (20, 2.1), (P.band - 1, 3.0), (P.band + 2, 6.2), (P.band + 5, 8.4), (h, 9.2)], YY)
    else:
        base = steps([(0, 1.0), (12, 1.3), (25, 1.7), (P.band - 2, 2.3), (P.band, 3.6), (P.band + 2, 6.8), (P.band + 5, 8.6), (h, 9.2)], YY)
    u = (XX - np.floor((h - YY) / 2) - p) % 32            # veils of rain hang back to the left, one column in two rows, and move one column a pose
    veil = VEIL[u.astype(int)]
    hem = np.clip((YY - (P.band - 7)) / 7, 0, 1)          # it hangs over the light under the cloud
    right = np.clip((XX - 4) / 50, 0, 1)
    if P.art:
        base = base + .5 * (vn(XX, YY * 2.4, 11, 77) - .5) * (1 - hem) - veil * (.6 * (1 - hem) * (YY > 5) + hem * (.5 + 2.6 * right))
    else:
        free = np.where((YY < 28), 0, 1)
        base = base - veil * free * hem * (.4 + 2.4 * right)
    T.put(YY <= h, 'ne_liftgold', whole(base, 4))


def land(T, P):
    h = P.horizon
    far = h - 1.2 * vn(XX, XX * 0, 15, 4) - .6
    T.put((YY >= far) & (YY <= h + 1), 'ne_yucca', 3.2 + .8 * vn(XX, YY * 3, 7, 5))
    g = YY > h + 1
    d = (YY - h) / (64 - h)
    T.put(g, 'ne_roofgreen', 3.6 - 1.2 * d + .9 * (vn(XX, YY * 3, 9, 9) - .5))
    for x, dy, kind in TUFTS:
        tuft(T, TUFT[kind], x, P.foot + dy)


# grass in front stands in unlike tufts: (column, row of the root below the foot of the house, kind)
TUFT = {'five': ['....s...', '.s..s..s', '.sg.sgs.', 'ggsgsggg', '.gggggg.'], 'four': ['..s...', '..s.s.', 'g.sgsg', '.gggg.'], 'three': ['....s', '.s.s.', 'ggsgg', '.ggg.'], 'new': ['h....', 'h..h.', 'gh.hg', '.ggg.'], 'two': ['..h', 'h.h', 'g.h', '.gg']}
STRAW = {'s': ('ne_cornstubble', 3.2), 'h': ('ne_roofgreen', 4.9)}
TUFTS = ((0, -4, 'three'), (60, -1, 'four'), (54, 6, 'five'), (44, 3, 'two'), (34, 5, 'four'), (21, 7, 'new'), (46, 10, 'three'), (25, 10, 'five'), (5, 8, 'four'))


def tuft(T, rows, x, foot):
    """Single blades out of a clump (g) that is one step darker than the ground it stands on."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == 'g':
                T.lift(box(x + i, foot - len(rows) + 1 + j, x + i, foot - len(rows) + 1 + j), -1.0)
    T.sprite(rows, x, foot, STRAW)


DRIP = 17                                                 # the tip of the overhang at the corner, where a drop gathers
DROP = [(0, 0), (3, 1), (6, 2), (7, 3), (8, 0), (13, 1), (16, 2), (17, 3), (18, 0), (25, 1), (28, 2), (29, 3), (30, 0)]
NOD = [(0, 0), (8, 1), (10, 0), (18, 1), (20, 0), (30, 1)]


def drip(T, P, p):
    """A drop hangs from the lowest blade at the corner of the roof, then falls straight into the grass, where it bends a blade."""
    tip = P.eaves + 4
    tuft(T, ['.....', 'hh..h', 'g.hhg', '.ggg.'] if at_pose(NOD, p) else ['..h..', '..h.h', 'g.hhg', '.ggg.'], DRIP - 2, P.foot + 3)
    for y in range(P.eaves, tip):
        T.dot(DRIP, y, 'ne_roofgreen', 3.2)
    q = at_pose(DROP, p)
    if q:
        y = tip + (0, 4, 8)[q - 1]
        T.put(box(DRIP, y, DRIP, y + (q > 1)), 'ne_railshine', 7.4)


# ---- the house
def eave(P, x):
    """Row of the lower edge of the roof, soft and uneven."""
    return P.eaves + .9 * np.sin(x * .16 + .6) + .7 * np.sin(x * .41)


def crest(P, x):
    """Row of the upper edge of the roof: a low sagging ridge, falling away over the end wall on the left and rounded on the right."""
    y = P.ridge + 1.1 * np.sin((x - 14) * .15) + .5 * np.sin(x * .52)
    return y + np.clip(APEX - x, 0, 12) * .95 + np.clip(x - 55, 0, 12) ** 1.7 * .3


def foot(P, x):
    return P.foot - np.clip(CORNER - x, 0, 20) * .38


def wall(T, P):
    bulge = np.array([0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0])[((P.foot - YY) // 2).astype(int) % 12]      # the edges belly out by a pixel here and there
    top, end = crest(P, XX), foot(P, XX)
    batter = (P.foot - YY) * .08
    front = (XX >= CORNER) & (XX <= RIGHT - 1 - batter + bulge) & (YY >= top + 2) & (YY <= P.foot)
    side = (XX >= LEFT + 1 + batter - bulge) & (XX < CORNER) & (YY >= top + 1) & (YY <= end)
    rng = np.random.default_rng(8)
    for on, s0, slope, wide in ((front, 3.0, 0.0, (6, 12)), (side, 4.0, .38, (4, 7))):
        s = np.full((N, N), s0)
        v = np.floor(P.foot - YY - np.clip(CORNER - XX, 0, 20) * slope + .5).astype(int)
        row, up = v // 3, v % 3
        for r in range(8):                               # turfs three rows high, of unlike length, in two close tones of one brown
            x, shade = (CORNER if slope == 0 else LEFT) - int(rng.integers(1, 6)), 0
            while x < 64:
                w = int(rng.integers(*wide))
                in_row = (row == r) & (XX >= x) & (XX < x + w)
                s[in_row] += .5 * shade
                s[in_row & (up == 0) & (XX < x + 1 + w // 3)] -= 1      # a joint shows round one corner of the turf, a third of its length
                if slope == 0 and rng.random() < .6:
                    s[in_row & (XX == x) & (up == 1)] -= 1
                shade = 1 - shade if rng.random() < .7 else shade
                x += w
        T.put(on, 'ne_turfwall', s)
    T.put((XX == CORNER) & front, 'ne_turfwall', 3.5)      # the upright corner, worn round
    for x, r in ROOTS:                                    # small tufts and roots that hang over the joints
        T.sprite(['ggg', '.gr', '.r.'], x, P.foot - 3 * r + 2, {'g': ('ne_roofgreen', 2.1), 'r': ('ne_cornstubble', 2.0)})
    T.lift(front & (YY <= eave(P, XX) + 2), -1.0)          # shade under the overhang


ROOTS = ((21, 3), (37, 1), (51, 2), (10, 3))


def door(T, P):
    x, y = 27, P.foot
    h = 11 if P.art else 9
    T.put(box(x - 1, y - h, x + 6, y), 'ne_turfwall', 1.2)       # deep reveal
    T.put(box(x - 1, y - h, x - 1, y), 'ne_turfwall', 5.0)       # its left cheek catches the light
    for i, s in enumerate((4.0, 3.0, 4.2, 3.4, 3.8)):
        T.put(box(x + i, y - h + 1, x + i, y - 1), 'ne_stationmarble', s + .3 * (vn(XX, YY, 3, 50 + i) - .5))
    T.dot(x + 4, y - h // 2, 'ne_turfwall', 1.0)
    T.put(box(x - 1, y, x + 6, y), 'ne_turfwall', 4.6)           # sill of trodden earth


def window(T, P):
    x, y = 40, P.foot - (9 if P.art else 7)
    T.put(box(x - 1, y - 1, x + 7, y + 4), 'ne_turfwall', 1.2)
    T.put(box(x - 1, y - 1, x - 1, y + 4), 'ne_turfwall', 4.6)
    T.put(box(x, y, x + 6, y + 3), 'ne_stationmarble', 2.8)
    T.put(box(x + 1, y + 1, x + 5, y + 2), 'ne_liftgold', 2.6)
    T.put(box(x + 1, y + 2, x + 4, y + 2), 'ne_liftgold', 8.4 - .6 * (XX - x - 1))      # the light band, mirrored low in the pane
    T.put(box(x - 1, y + 4, x + 7, y + 4), 'ne_turfwall', 5.2)


def roof(T, P):
    top, low = crest(P, XX), eave(P, XX)
    hang = 1.7 * vn(XX * 2.3, XX * 0, 1.7, 61)
    slope = (YY <= low + hang) & (XX >= APEX + (YY - P.ridge) * .75)          # the side that faces us
    on = (YY >= top) & (XX <= RIGHT + 1) & (XX >= LEFT - 1) & (slope | (YY <= top + 1.4 + .6 * hang))
    d = (YY - top) / np.maximum(1, low - top)
    s = 4.5 - 1.2 * d + 1.5 * (vn(XX + YY * .4, YY * 1.4, 2.6, 62) - .5)
    T.put(on, 'ne_roofgreen', s)
    T.put(on & slope & (YY > low - .2), 'ne_roofgreen', 2.3 + 1.4 * vn(XX * 2, YY, 2, 65))
    old = on & (vn(XX, YY * 1.5, 4, 66) > .70)
    T.put(old & (vn(XX * 2, YY, 2, 71) > .5), 'ne_cornstubble', s - .3)
    rng = np.random.default_rng(23)
    for x in range(LEFT, RIGHT + 1):                      # blades along the ridge
        if rng.random() < .62 and abs(x - PIPE) > 2:
            y = int(np.ceil(crest(P, np.array(float(x)))))
            for k in range(1, 2 + (rng.random() < .35)):
                T.dot(x, y - k, 'ne_cornstubble' if rng.random() < .22 else 'ne_roofgreen', 4.6 + .5 * k)
    for x, k in ((20, 4), (35, 4), (54, 3)):              # pussytoes, small and white, low in the grass, open all the time
        y = int(crest(P, np.array(float(x)))) + k
        T.dot(x, y, 'ne_whooper', 5.2)
        T.dot(x + 1, y, 'ne_whooper', 4.4)
        T.dot(x, y + 1, 'ne_roofgreen', 1.8)


def pipe(T, P):
    y1 = P.ridge + 5
    for y in range(P.pipe, y1 + 1):
        dx = 0 if y < P.pipe + (y1 - P.pipe) * .55 else 1
        for i, s in enumerate((6.0, 2.8)):
            T.dot(PIPE + dx + i, y, 'ne_railshine', s)
    T.put(box(PIPE, y1 + 1, PIPE + 3, y1 + 1), 'ne_roofgreen', 1.6)


# ---- flowers that open in the light: (column, rows over the ridge line, kind)
BLOOM = {'pasque': (['.v.v.v.', 'vvlvlvv', '.vlylv.', '..vvv..', '...g...', '...g...', '..gg...'], ['.......', '.......', '..vv...', '.vvvg..', '..v.g..', '...g...', '..gg...']),
         'small': (['.v.v.', 'vvlvv', '.vyv.', '..g..', '..g..'], ['.....', '.....', '.vv..', '..g..', '..g..']),
         'gold': (['.yyy.', 'yyYyy', '.yyy.', '..g..', '..g..'], ['.....', '.....', '..y..', '..g..', '..g..'])}
HALF = {'pasque': ['.......', '..v.v..', '..vlv..', '..vvv..', '...g...', '...g...', '..gg...'], 'small': ['.....', '..v..', '.vlv.', '..g..', '..g..'], 'gold': ['.....', '.yyy.', '..y..', '..g..', '..g..']}
INK = {'v': ('ne_jacaranda', 4.2), 'l': ('ne_jacaranda', 6.6), 'y': ('ne_busyellow', 5.6), 'Y': ('ne_busyellow', 4.2), 'g': ('ne_roofgreen', 2.6)}
FLOWERS = ((18, 0, 'small', 5, 26), (25, 5, 'gold', 9, 28), (31, 0, 'small', 13, 30), (39, 1, 'pasque', 22, 1))


def flowers(T, P, p):
    for x, low, kind, opens, shuts in FLOWERS:
        q = (p - opens) % 32
        gone = (shuts - opens) % 32
        rows = HALF[kind] if q in (0, 1) or gone <= q < gone + 2 else BLOOM[kind][0] if q < gone else BLOOM[kind][1]
        y = int(np.ceil(crest(P, np.array(float(x))))) + low
        T.sprite(rows, x - len(rows[0]) // 2, y, INK)


# ---- the meadowlark, facing left
BIRD = {
    'stand': ['...ccc....',
              '..wwwcc...',
              'ooyyewb...',
              '..yyywbb..',
              '..kkkkbbb.',
              '..ykkybbbb',
              '...yyyy.dd',
              '....ll....'],
    'sing': ['...ccc....',
             '.o.wwcc...',
             '..owewb...',
             '...yywbb..',
             '.ooyyybbb.',
             '..kkkkbbb.',
             '..ykkybbbb',
             '...yyyy.dd',
             '....ll....'],
    'down': ['........dd',
             '......bbd.',
             '...cbbbb..',
             '..cwwbbby.',
             '..wewbbyy.',
             '..yykkyy..',
             '.o.kkyy...',
             'o...ll....'],
    'tilt': ['...ccc....',
             '..cwwcb...',
             '..wewwbb..',
             '.oyyybbb..',
             'o.kkkkbbb.',
             '..ykkybbbb',
             '...yyyy.dd',
             '....ll....'],
    'back': ['...cccc...',
             '..ccwww...',
             '..bbweyoo.',
             '..bwyyy...',
             '..kkkkbbb.',
             '..ykkybbbb',
             '...yyyy.dd',
             '....ll....']}
COAT = {'c': ('ne_henbrown', 1.2), 'w': ('ne_henbrown', 7.6), 'e': ('ne_henbrown', 0.0), 'o': ('ne_railshine', 6.6), 'y': ('ne_busyellow', 6.2), 'k': ('ne_henbrown', 0.0),
        'b': ('ne_henbrown', 3.8), 'd': ('ne_henbrown', 2.0), 'l': ('ne_henbrown', 5.4)}
ACT = [(0, 'stand'), (3, 'sing'), (5, 'stand'), (7, 'sing'), (9, 'stand'), (11, 'sing'), (13, 'stand'), (15, 'down'), (17, 'tilt'), (19, 'sing'), (21, 'stand'), (22, 'sing'), (25, 'stand'), (28, 'back'), (31, 'stand')]


def bird(T, P, p):
    T.sprite(BIRD[at_pose(ACT, p)], PIPE - 4, P.pipe - 1, COAT)


GAIN = {'ne_roofgreen': 2.7, 'ne_cornstubble': 2.4, 'ne_turfwall': 2.0, 'ne_yucca': 1.6, 'ne_stationmarble': 1.3, 'ne_railshine': .8, 'ne_henbrown': .7, 'ne_busyellow': .8, 'ne_jacaranda': .5, 'ne_whooper': 1.2}


def scene(p, art):
    s = (p + START) % BEATS
    P = Plan(art)
    T = Tones()
    sky(T, P, s)
    land(T, P)
    wall(T, P)
    door(T, P)
    window(T, P)
    roof(T, P)
    pipe(T, P)
    flowers(T, P, s)
    bird(T, P, s)
    L = sunlit(s, XX + np.where(YY > foot(P, XX), .7 * (YY - P.horizon), 0) + 2 * vn(YY, YY * 0, 3, 8))      # the edge of the light lies aslant on the ground
    for n, g in GAIN.items():
        T.lift(T.isa(n), g * L)
    drip(T, P, s)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'house of grass')


if __name__ == '__main__':
    boards = {'leaving rain': [(y, pk.shade('ne_liftgold', s)) for y, s in ((0, 1.0), (25, 1.75))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=boards)
    pk.finish(problems, code)
