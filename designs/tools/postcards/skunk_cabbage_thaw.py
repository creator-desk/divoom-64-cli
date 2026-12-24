"""skunk-cabbage-thaw: five maroon hoods of skunk cabbage in the last snow of a small wetland, each in its own ring of thawed mud, a wisp of steam, and the year's first honey bee going in to warm up; an Ohio fen in early March, for 5 March 2029, on a 64x64 LED panel.

The picture. We lie on the snow at the height of the plants. The large hood stands near the middle in a wide ring of wet mud and old leaves: a thick shell with broken green and yellow veins that run from the tip round the belly, its bent tip hanging over a narrow slit, and half hidden in the slit a broad ochre knob of small flowers. A furled green leaf stands beside it. Four smaller hoods lean other ways farther off. Warm breath wells out of the slit in loose wafts and drifts over the bent tip, against dark water where the brown thaw stream comes out of the wood; the stream winds behind the plants and round to the front, with level strokes of sky in it, tufts of last year's sedge on its banks and a wet wood beyond.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The bee sits on the snow at the rim, stiff with cold. It walks over the thawed mud and into the slit, until only its striped back and its wings show, and the knob glows a little warmer. Meanwhile water gathers on the bent tip as a drop, which falls into the puddle right behind the bee. The splash brings it out, head first and yellow with pollen, and it flies off low over the snow to the left, the way it came.

How the loop closes. The bee is out of the picture for a moment, comes back clean from the same side, and lands on the rim where it sat at the start. The drop swells anew each time from nothing to two pixels. The steam and the strokes on the water run through a whole number of rounds. Nothing is lost that has to grow back.

The face. The clock and the date stand on the shaded foot of the wood with the light text pair; nothing changes at columns 10-54 above row 28. The art version lifts the snow line by seven rows and lets the low sun in behind the trunks.

Facts, each from a page that was read. Ohio State University's Buckeye Yard and Garden Line: the blooms are 4 to 6 inches tall, purple-brown with dark green spots, stand at the surface of the soil, may start in late January to early February while the ground is frozen or under snow, and the leaves come in late March and early April. A blog on Ohio's geology and nature: they bloom through snow at Ross Lake Fen in February and March. Wisconsin Horticulture (University of Wisconsin): the hood is twisted, with a narrow opening on one side, maroon and mottled or streaked with yellow or green; the inside is about 20 degrees warmer than the air for nearly two weeks; the rolled leaves are bright green. Illinois Wildflowers: the hood is half as wide as it is tall, the knob rounded and about 2 inches long. A review in Biology Letters: the knob keeps itself between 22.7 and 26.2 degrees Celsius while the air ranges over 37 degrees. Wikipedia: it melts the ice in a circle round the hood. Tufts University and the University of Illinois Extension: honey bees are often seen at the flowers and take pollen there, though they hardly pollinate them. The University of Wisconsin-Milwaukee field station: early honey bees go in to warm up; the plant grows on hummocks and even in standing water; it also sends up green, cone-shaped buds. BioKIDS, University of Michigan: a worker is 10 to 15 mm long. Hydrastis at ohioplants.org and Trek Ohio on Cedar Bog: skunk cabbage in the swamp forest of a fen, with sedge meadows beside it.

Sizes. The large hood is 23 px for about 13 cm, so 1.8 px to the centimetre; it is 15 px wide. Its knob would be 9 px long, of which 6 show. The mud ring is about 32 px, 18 cm. The small hoods are 11, 9, 6 and 5 px.

Where it departs from them. A bee would be 2 to 3 px long there. It is 8 px without its feelers, about 3.5 times life, or nobody would see it. No page gave the width of the melted ring; 18 cm is a guess. The steam is drawn stronger than it would show on most days. A drop from the tip is ours, and so is the time: the whole visit takes ten seconds. The furled leaf is a little ahead of the leaves' usual weeks.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'skunk-cabbage-thaw'
FRAMES, SPEED = 48, 200
META = {"title": "The Plant That Melts Snow", "category": "nature",
        "description": "Early March in a small Ohio wetland. Skunk cabbage makes its own heat, and each maroon hood stands in a ring of thawed mud in the snow. The year's first honey bee sits on the rim, stiff with cold, then walks into the warmest hood and stays until a drop of meltwater splashes behind it. Out it comes, yellow with pollen, flies home, and soon is back for more. "
                       "#skunkcabbage #ohio #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'oh_meltice': pk.make_ramp(['#1A3A5E', '#34648E', '#6096B8', '#98C2D6', '#CCE4EA', '#F8FEFC']),
    'oh_meltpool': pk.make_ramp(['#142430', '#2C4650', '#4C6C74', '#7E9A9C', '#B4C8C4', '#EEF4EC']),
    'oh_springsun': pk.make_ramp(['#566A90', '#8494AC', '#B4B8B8', '#DCD4BA', '#F8E8BC', '#FFFAE4']),
    'oh_leaflitter': pk.make_ramp(['#20162A', '#46323A', '#745448', '#A48060', '#D2B48C', '#F4E6C8']),
    'oh_thawbrown': pk.make_ramp(['#1C1A26', '#40342E', '#6E5840', '#A08A66', '#CCC4AA', '#F4F6EE']),
    'oh_thawsnow': pk.make_ramp(['#2E4C62', '#6C909E', '#A6C6CC', '#D6E6E2', '#F6F4E4', '#FFFFF6']),
    'oh_spathe': pk.make_ramp(['#1C0A1C', '#40162A', '#6C2434', '#94443A', '#C09448', '#ECDC88']),
    'oh_spathegreen': pk.make_ramp(['#12201E', '#2A4626', '#54702C', '#8CA23E', '#CCD070', '#F6F4C0']),
    'oh_spadix': pk.make_ramp(['#34181A', '#6E4020', '#AC7424', '#E0AC34', '#FADC6C', '#FFF8C8']),
    'oh_honeybee': pk.make_ramp(['#180E16', '#3C2018', '#8A4C16', '#DC8E24', '#F6CC6C', '#FFF2C4']),
    # ---- carried over through the Netherlands's opener from earlier series, colours unchanged
    'oh_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'oh_enginesteam': pk.make_ramp(['#5A6884', '#8E9AAC', '#BEC2C2', '#E2DCCE', '#F8F0DC', '#FFFCF0']),
    'oh_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'oh_marshstraw': pk.make_ramp(['#382C34', '#685442', '#9C8252', '#C8AC70', '#E6D09C', '#FAF0D0']),
})
# drawn in quarter steps
FINE = ()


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


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


# ---- the plan of each version
# wood: the row where the far snow begins; big: middle column and foot row of the large hood; water: (row, left column, right column) of the channel
PLAN = {True: dict(wood=20, big=(33, 53),
                   water=[(23, -9, 12), (25, -9, 33), (27, 10, 50), (29, 26, 58), (32, 44, 63), (36, 51, 68), (42, 54, 72), (48, 50, 74), (54, 42, 74), (58, 26, 74), (61, 8, 74), (64, -6, 74)]),
        False: dict(wood=27, big=(33, 57),
                    water=[(31, -9, 8), (32.5, -9, 28), (34, 4, 46), (36.5, 26, 55), (39, 47, 61), (42, 53, 66), (47, 56, 72), (52, 55, 74), (57, 50, 74), (60, 44, 74), (64, 34, 74)])}
# the smaller hoods: kind, middle column, foot row; tufts of sedge: column, row, kind, turned round
SMALL = {True: (('mid', 50, 45), ('low', 11, 36), ('far', 44, 24), ('bud', 58, 26)),
         False: (('mid', 50, 50), ('low', 9, 39), ('far', 44, 30), ('bud', 58, 33))}
TUFTS = {True: ((3, 27, 'wide', False), (60, 41, 'wide', True), (22, 25, 'low', False)), False: ((2, 34, 'low', True), (60, 46, 'wide', True), (24, 32, 'low', False))}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- the wet wood behind
TRUNKS = ((3, 3.0, 1.5, 3.4), (13, 1.2, -1, 2.6), (20, 2.2, 1, 3.0), (29, .8, 2, 2.4), (36, 3.2, -1.5, 3.2), (45, 1.1, 1, 2.6), (52, 1.8, -2, 3.0), (61, 3.4, 1, 3.6))


def wood(T, art):
    """The foot of a wet wood in shade, soft and dark: trunks of unlike width, wet leaves between them, old snow far in."""
    f = PLAN[art]['wood']
    up = 1.0 if art else 0
    T.put(YY >= 0, 'oh_thawbrown', whole(np.interp(YY, (0, f - 8, f), (1.0, 1.8, 2.4)) + up * np.interp(YY, (0, f - 6, f), (2.2, 1.0, .2)) + .8 * (vn(XX / 6, YY / 4, 1.0, 3) - .5), 2))
    if art:                                                                   # low sun behind the wood
        far = 9 + 4 * (vn(XX / 7.0, 0 * XX, 1.0, 6) - .5) + 3 * (vn(XX / 1.3, 0 * XX, 1.0, 7) - .5)
        T.put(YY < far + 4 + 2 * vn(XX / 2, 0 * XX, 1.0, 8), 'oh_haywood', 4.0)
        T.put(YY < far, 'oh_springsun', whole(5.6 - .10 * YY, 2))
    for x, wide, lean, tone in TRUNKS:
        on = along((x + lean, -3), (x, f + 1), wide / 2 + .3)
        side = (XX + .5 - x - lean * (f - YY) / (f + 3)) / wide
        T.put(on, 'oh_elmbark', whole(tone - 1.0 + (.9 if art else .3) * (side < -.05) + .5 * (vn(XX / 1.5, YY / 5, 1.0, 9) - .5), 2))
        T.put(on & (side < -.1) & (YY > f - 9 - 5 * _hash(x, 0, 2)) & (vn(XX, YY / 2, 1.5, 5) > .4), 'oh_spathegreen', 2.2 if art else 1.8)      # moss on the foot


# ---- the snow, the rings and the water
def bank(art):
    """The row where the snow begins at every column."""
    return PLAN[art]['wood'] + np.round(2.6 * (vn(XX[0] / 9.0, 0 * XX[0], 1.0, 14) - .5) + 1.2 * (vn(XX[0] / 3.0, 0 * XX[0], 1.0, 15) - .5))[None, :]


def channel(art):
    w = PLAN[art]['water']
    r, a, b = (np.array(v, float) for v in zip(*w))
    wob = 1.6 * (vn(YY / 2.2, 0 * YY, 1.0, 71) - .5)
    left = np.interp(YY, r, a) + wob
    right = np.interp(YY, r, b) + 1.8 * (vn(YY / 2.6, 0 * YY, 1.0, 72) - .5)
    return (XX >= left) & (XX <= right) & (YY >= r[0]) | inlet(art)


def inlet(art):
    """Where the water comes out of the wood, behind the tip of the large hood: dark, so that the steam shows against it."""
    cx, foot = PLAN[art]['big']
    u = (YY - bank(art)) / (foot - 22 - bank(art))
    left = cx + np.interp(u, (0, .3, .6, 1), (-6, -7, -7, -10)) + 1.6 * (vn(YY / 1.6, 0 * YY, 1.0, 74) - .5)
    right = cx + np.interp(u, (0, .35, .65, 1), (5, 3, 6, 13)) + 1.6 * (vn(YY / 1.6, 0 * YY, 1.0, 76) - .5)
    return (u >= 0) & (YY <= foot - 20) & (XX >= left) & (XX <= right)


def ring(cx, foot, a, b, seed):
    """0 at the middle of a melted ring, 1 at its uneven rim."""
    ang = np.arctan2((YY - foot) / b, (XX - cx) / a)
    return np.hypot((XX - cx) / a, (YY - foot) / b) + .22 * (vn(9 + 1.6 * np.cos(ang), 9 + 1.6 * np.sin(ang), 1.0, seed) - .5) + .12 * (vn(XX / 1.7, YY / 1.7, 1.0, seed + 3) - .5)


RING = {'mid': (9.5, 4.0), 'low': (8.0, 3.2), 'far': (6.5, 2.1), 'bud': (5.0, 1.8)}


def rings(art):
    """The rim distance of the nearest ring at every pixel."""
    cx, foot = PLAN[art]['big']
    d = ring(cx - 1, foot - 1, 16.0, 6.4, 7)
    for i, (kind, x, y) in enumerate(SMALL[art]):
        d = np.minimum(d, ring(x, y - .4, *RING[kind], 11 + i))
    return d


def snow(T, art):
    on = YY >= bank(art)
    f = PLAN[art]['wood']
    roll = vn(XX / 11.0, YY / 4.0, 1.0, 31) + .5 * vn(XX / 5.0, YY / 2.0, 1.0, 32) - .75
    T.put(on, 'oh_thawsnow', whole(np.interp(YY, (f, f + 12, 63), (6.0, 6.8, 6.4)) + 1.5 * roll, 2))
    d = rings(art)
    wet = on & channel(art)
    mud = on & (d < 1) & ~wet
    # the snow's thickness: where it ends on the far side of a hole a row of blue shade shows under the lit rim
    hole = mud | wet
    rim = on & ~hole
    T.put(rim & shifted(hole, 0, 1) & ~shifted(hole, 0, -1), 'oh_thawsnow', 8.2)
    T.put(rim & shifted(hole, 0, -1), 'oh_thawsnow', 3.4)
    T.put(rim & shifted(hole, 0, -2) & ~shifted(hole, 0, -1), 'oh_thawsnow', 7.8)
    # wet mud, blacker toward the plant, with old leaves
    T.put(mud, 'oh_leaflitter', whole(1.9 + 1.0 * (vn(XX / 3.0, YY / 1.2, 1.0, 41) - .5) + .9 * np.clip(d - .6, 0, 1), 2))
    leaf = _hash(np.floor((XX + 2 * (YY % 3)) / 3), YY, 47)
    T.put(mud & (leaf > .84), 'oh_leaflitter', 4.0)
    T.put(mud & (leaf < .10), 'oh_leaflitter', 3.2)
    return wet


def shadows(T, art):
    """Low sun from the left: each hood throws a cool shade to the right."""
    cx, foot = PLAN[art]['big']
    for x, y, long, wide in [(cx + 5, foot - 1, 15, 2.4)] + [(x, y, {'mid': 9, 'low': 7, 'far': 5, 'bud': 4}[k], 1.2) for k, x, y in SMALL[art]]:
        T.lift(along((x, y), (x + long, y + long * .12), wide) & T.isa('oh_thawsnow') & (T.step > 4), -2.6)


def water(T, art, p, wet):
    """Slow brown water: under the far bank a dull mirror of the trunks, farther out broken pools of pale sky, and thin strokes that drift along the bend."""
    f = PLAN[art]['wood']
    T.put(wet, 'oh_thawbrown', whole(2.4 + .9 * (vn(XX / 9, YY / 1.5, 1.0, 51) - .5), 2))
    sky = vn(XX / 9.0, YY / 1.25, 1.0, 57) + .07 * (vn(XX / 2.0, YY * 1.0, 1.0, 58) - .5)
    dark = inlet(art)
    T.put(dark, 'oh_thawbrown', whole(1.9 + 1.6 * (vn(XX / 6, YY / 1.1, 1.0, 55) - .5), 2))
    wet = wet & ~dark
    T.put(wet & (sky > .60), 'oh_meltpool', 3.4)
    T.put(wet & (sky > .69), 'oh_meltpool', 5.4)
    for x, wide, lean, _ in TRUNKS:                                           # the stout trunks stand on their heads in it
        if wide > 1.5:
            T.put(wet & (np.abs(XX + .8 * np.sin(YY * 2.1) - x + lean) < wide / 2) & (YY < f + 17) & (sky < .74), 'oh_thawbrown', 1.4)
    for y in range(N):
        near = np.clip((y - f) / (63 - f), 0, 1)
        if y % 4 != 1 or near < .3:
            continue
        x0 = int(_hash(y, 0, 53) * 32) + p
        T.put(wet & (YY == y) & ((XX - x0) % 32 < 2 + 3 * near), 'oh_meltpool', 7.4)


# ---- the hoods: columns of the shell left and right of its middle, row by row from the tip down to the mud; the slit: {row: columns}; the knob in it; the veins: (tone, rows left out, points (row, column) from the tip down); a dark fold
HOODS = {
    'big': dict(shell=[(-5, -2), (-7, 0), (-8, 1), (-8, 2), (-8, 3), (-6, 4), (-6, 4), (-6, 5), (-7, 5), (-7, 6), (-7, 6), (-7, 7), (-7, 7), (-7, 7), (-7, 7), (-7, 7), (-7, 7), (-7, 7), (-7, 7), (-7, 6), (-7, 6), (-6, 5), (-5, 4)],
                slit={4: (-4, -4), 5: (-4, -3), 6: (-5, -3), 7: (-5, -3), 8: (-5, -3), 9: (-6, -3), 10: (-6, -3), 11: (-6, -3), 12: (-6, -3), 13: (-6, -3), 14: (-6, -3), 15: (-6, -3), 16: (-6, -4), 17: (-6, -4), 18: (-5, -5)},
                knob={11: (-4, -3), 12: (-5, -3), 13: (-5, -3), 14: (-5, -3), 15: (-5, -3), 16: (-5, -4)},
                veins=[(5.4, (8, 15), [(2, -2), (4, 0), (7, 2), (11, 3.6), (16, 3.6), (20, 2)]), (5.0, (16,), [(10, 2), (12, 1), (18, 0), (21, -2)]),
                       (2.8, (13,), [(7, 4), (9, 5.2), (13, 6), (17, 5.6)]), (4.4, (12, 13), [(9, -7), (16, -7), (18, -6), (21, -4.4)])]),
    'mid': dict(shell=[(2, 3), (1, 4), (-1, 5), (-3, 5), (-4, 5), (-5, 5), (-5, 5), (-6, 5), (-6, 5), (-5, 5), (-4, 4)],
                veins=[(5.4, (5,), [(1, 2), (3, -1), (6, -3.6), (8, -4)]), (4.4, (6,), [(3, 2), (5, .6), (9, -.6)])]),
    'low': dict(shell=[(-2, -1), (-3, 1), (-4, 2), (-5, 3), (-5, 3), (-5, 4), (-5, 4), (-5, 4), (-4, 3)],
                veins=[(5.0, (5,), [(2, 0), (4, 1), (7, 1)]), (3.4, (), [(4, 3), (6, 3)]), (4.4, (), [(4, -4), (5, -4)])], fold=[(3, -1), (4, -1), (5, -2), (6, -2), (7, -3)]),
    'far': dict(shell=[(0, 1), (-1, 2), (-2, 2), (-2, 3), (-2, 3), (-1, 2)], veins=[(4.8, (), [(2, -1), (4, -2)]), (4.0, (), [(3, 1), (4, 1)])]),
    'bud': dict(shell=[(-1, 0), (-1, 1), (-2, 1), (-2, 1), (-1, 1)], veins=[(4.6, (), [(2, -1), (3, -1)])])}


def hood(T, kind, cx, foot, glow=0.0):
    """One hood: a thick shell, round in the belly and bent at the tip, with broken green and yellow veins that run from the tip round the belly; in the narrow slit at the side of the large one a broad knob set with small flowers."""
    H = HOODS[kind]
    tall = len(H['shell'])
    top = foot - tall + 1
    for r, (a, b) in enumerate(H['shell']):
        for c in range(a, b + 1):
            u = (c - a + .5) / (b - a + 1)
            T.dot(cx + c, top + r, 'oh_spathe', 4.2 - 3.6 * abs(u - .25) - 1.1 * (u > .8) + .6 * (r < tall * .2) - .6 * (r > tall - 3))
    for tone, gaps, points in H['veins'] + ([(None, (), H['fold'])] if 'fold' in H else []):
        rows, cols = zip(*points)
        for r in range(rows[0], rows[-1] + 1):
            if r not in gaps:
                at = (cx + np.floor(np.interp(r, rows, cols) + .5), top + r)
                if tone is None:
                    T.dot(*at, 'oh_spathe', 1.2)
                else:
                    T.dot(*at, 'oh_spathegreen', tone - .9 * (r < 4) - 1.0 * (r > tall - 4))
    for r, (a, b) in H.get('slit', {}).items():
        for c in range(a, b + 1):
            T.dot(cx + c, top + r, 'oh_spathe', .5 + .9 * glow)
        T.dot(cx + b + 1, top + r, 'oh_spathegreen', 5.4 if r % 5 else 4.4)          # the folded edge of the shell, lit
    for r, (a, b) in H.get('knob', {}).items():
        for c in range(a, b + 1):
            T.dot(cx + c, top + r, 'oh_spadix', 4.6 - .35 * (c - a) + glow - 1.2 * ((2 * r + c) % 5 in (0, 3)))


SPIKE = ['..g.', '..G.', '.gG.', '.gGk', 'ygGk', 'ygGk', 'ygGk', 'ygGk', '.gGk', '.gkk']


def hoods(T, art, glow):
    for kind, x, y in sorted(SMALL[art], key=lambda h: h[2]):
        hood(T, kind, x, y)
    cx, foot = PLAN[art]['big']
    T.sprite(SPIKE, cx + 8, foot + 1, dict(y=('oh_spathegreen', 7.4), g=('oh_spathegreen', 5.8), G=('oh_spathegreen', 4.4), k=('oh_spathegreen', 2.4)))
    hood(T, 'big', cx, foot, glow)


TUFT = {'wide': ['...s....s..', '.s..s.Ss..s', '..sSs.SsSs.', 's.SSsSSsS..', '.sSkSsSkSSs', '..kSkSSkSk.', '...kkSkkk..'], 'low': ['..s..s..', '..s.ss.s', 's.sSsS.s', '.sSsSSs.', '..SkSk..', '...kk...']}


def tussock(T, x, foot, kind, turned):
    """A tuft of last year's sedge: dead straw blades over a dark foot."""
    rows = TUFT[kind]
    T.sprite(rows, x - len(rows[0]) // 2, foot, dict(s=('oh_marshstraw', 6.2), S=('oh_marshstraw', 4.4), k=('oh_marshstraw', 1.8)), flip=turned)


# ---- the drop: steam gathers on the bent tip as water
DROP = {0: 0, 3: 1, 6: 2, 9: 3, 10: 4, 11: 5, 12: 6, 13: 7, 14: 8, 15: 0}      # by pose: 1-3 it swells, 4-5 it falls, 6-8 it splashes


def puddle(T, art, p):
    """Meltwater in the ring under the tip; one drop a loop swells on the tip, falls and throws up a small splash."""
    cx, foot = PLAN[art]['big']
    x, y = cx - 9, foot
    on = (np.hypot((XX - x) / 5.2, (YY - y - .4) / 1.6) < 1) & T.isa('oh_leaflitter')
    T.put(on, 'oh_meltpool', 2.6)
    n = at_pose(DROP, p)
    if n in (6, 7, 8):
        w = {6: 2, 7: 3, 8: 5}[n]
        T.put(on & (YY == y + (n > 6)) & (np.abs(XX - x) <= w) & (np.abs(XX - x) >= w - 2), 'oh_meltpool', 7.6 - .7 * (n - 6))
        for dx, dy in {6: ((-1, -2), (1, -1)), 7: ((-2, -4), (1, -3)), 8: ((-3, -1),)}[n]:
            T.dot(x + dx, y + dy, 'oh_meltice', 9.0)
    else:
        T.put(on & (YY == y + 1) & (np.abs(XX - x + 1) <= 1), 'oh_meltpool', 5.6)
    return n


def drop(T, art, n):
    cx, foot = PLAN[art]['big']
    x, top = cx - 8, foot - 17
    if n in (2, 3, 4, 5):
        for y in {2: (top,), 3: (top, top + 1), 4: (top + 6, top + 7), 5: (top + 13, top + 14)}[n]:
            T.dot(x, y, 'oh_meltice', 4.2 if T.name[y, x] == T.index('oh_thawsnow') else 8.6)
    elif n == 1:
        T.dot(x, top - 1, 'oh_meltice', 6.0)


# ---- steam: the wafts of a loop: (pose of birth, size, sideways drift); fuller while the bee is inside and after it has left
WAFTS = ((1, .85, .6), (8, 1.0, -.4), (14, 1.12, .8), (20, 1.05, -.2), (27, .85, .3))
LIFE = 16


def steam(im, art, p, plant):
    """Warm breath from the slit: loose rounded wafts, each born small under the bent tip, wider and paler as it drifts over the tip, and gone a few rows above it."""
    cx, foot = PLAN[art]['big']
    top, rise = foot - 22, 10.5 if art else 9
    veil = np.zeros((N, N))
    for born, size, drift in WAFTS:
        t = ((p - born) % BEATS) / LIFE
        if t >= 1:
            continue
        x = cx - 5.5 + 5.5 * t + drift * np.sin(np.pi * t)
        y = top + 3.5 - rise * t
        rx, ry = size * (1.0 + 3.4 * t ** .7), size * (.8 + (1.5 if art else 1.1) * t ** .7)
        d = np.minimum(np.hypot((XX - x) / rx, (YY - y) / ry), np.hypot((XX - x - .55 * rx) / (.75 * rx), (YY - y + .55 * ry) / (.8 * ry)))
        d = d + .5 * (vn(XX / 2.4, (YY + p) / 1.8, 1.0, born) - .5)
        veil = np.maximum(veil, np.clip(1.25 - d, 0, 1) * np.interp(t, (0, .15, .6, 1), (.45, .9, 1, .2)))
    a = np.select([veil > .55, veil > .3, veil > .12], [.86, .5, .2], 0) * (YY >= (0 if art else 28))
    a = np.where(plant, np.minimum(a, .4), a)                                  # thin in front of the hood, or it looks like a cap of snow
    im[:] = im * (1 - a[..., None]) + np.where(a[..., None] > .6, (212., 230., 238.), (176., 210., 232.)) * a[..., None]


# ---- the bee, written as letters: A amber band, D dark band, t furry thorax, H head, q feeler, w and v wing, l leg, P pollen
WALK = ['...wv...q', '.wwwvttq.', '.ADAttHH.', 'DADAttHH.']
STEP = ['..l.l.l..', '.l.l.l...']
FLY = ['....wv...', '...wwv..q', '...wvttq.', '.ADAttHH.', 'DADAttHH.', '..DA.l.l.']
TAIL = ['..wv', '.wwv', '.ADA', 'DADA', '.l.l']
PEEP = ['q...', '.q..', '.HHP', '.HPP', '..PP', '..l.']


def bee_ink(yellow, shine):
    f = ('oh_spadix', 7.2)
    return dict(A=('oh_honeybee', 5.8), D=('oh_honeybee', .8), t=f if yellow else ('oh_honeybee', 4.0), H=('oh_honeybee', 1.8), q=('oh_honeybee', .6), l=f if yellow else ('oh_honeybee', .6),
                w=('oh_enginesteam', 3.6 + shine), v=('oh_enginesteam', 2.6 + shine), P=f)


# where the bee is, by pose: (how, columns from the middle of the large hood, rows above its foot, faces left, dusted)
DOING = {0: ('cold', -24, -2), 3: ('walk', -22, -1), 4: ('walk', -19, 0), 5: ('walk', -16, 0), 6: ('walk', -14, -1), 7: ('in', -8, -2), 8: ('in', -7, -3), 10: ('in', -7, -2), 11: ('in', -7, -3), 14: ('peep', -8, -3),
         15: ('back', -14, -1), 16: ('back', -16, 0), 17: ('off', -18, -3), 18: ('off', -21, -5), 19: ('off', -24, -7), 20: ('off', -27, -8), 21: ('off', -30, -9), 22: ('off', -33, -9), 23: ('off', -36, -9), 24: ('off', -39, -9),
         25: ('off', -42, -9), 26: ('fly', -40, -9), 27: ('fly', -37, -9), 28: ('fly', -34, -9), 29: ('fly', -31, -8), 30: ('fly', -28, -6), 31: ('fly', -26, -4)}


def bee(T, art, p):
    cx, foot = PLAN[art]['big']
    how, dx, dy = at_pose(DOING, p)
    left = how in ('peep', 'back', 'off')
    ink = bee_ink(left, .5 * (p % 2) if how in ('fly', 'off') else 0)
    rows = {'cold': WALK + STEP[:1], 'walk': WALK + [STEP[p % 2]], 'back': WALK + [STEP[p % 2]], 'in': TAIL, 'peep': PEEP}.get(how, FLY)
    if how in ('cold', 'walk'):
        T.lift(box(cx + dx + 1, foot + dy + 1, cx + dx + 7, foot + dy + 1) & T.isa('oh_thawsnow'), -1.6)
    T.sprite(rows, cx + dx, foot + dy, ink, flip=left and how != 'peep')


def scene(p, art):
    p %= BEATS
    T = Tones()
    wood(T, art)
    wet = snow(T, art)
    shadows(T, art)
    water(T, art, p, wet)
    glow = at_pose({0: 0, 8: .7, 9: 1.4, 16: .7, 18: 0}, p)
    for t in TUFTS[art]:
        tussock(T, *t)
    n = puddle(T, art, p)
    hoods(T, art, glow)
    drop(T, art, n)
    bee(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    steam(im, art, p, T.isa('oh_spathe', 'oh_spathegreen'))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'thaw')


if __name__ == '__main__':
    shade = {'wet wood': [(y, pk.shade('oh_thawbrown', 2.4)) for y in (0, 27)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=shade)
    pk.finish(problems, code)
