"""whitewash-lane: one of the Greece series, for 5 June 2028. A painter whitens the joints of a village lane on Sifnos, backwards, and ends on the doorstep with wet paint on every side; a neighbour lets down a coffee in a basket. For a 64x64 LED panel.

The picture. Late morning, a hard white sun, a deep blue sky. At the left a house wholly in blue shade with bougainvillea hanging over its edge, a pot of basil on the yard wall, then a white house in the sun with a door of plain blue boards and two steps before it, the right side of it in the shade of a balcony. The lane is paved with grey stones of many sides, and a net of joints runs between them: dull grey where the old coat is worn, bright white where the new one is wet. A woman of forty in a coral shirt with rolled sleeves works along it bent over a brush. On the balcony stands a man of seventy with white hair, a light green shirt and grey trousers, a cup in his hand.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She dabs and draws the brush along the joints and goes back a pace each time, so that the white grows from the left and she never treads on it; her heel pushes the tin along behind her. By her own house she picks the tin up and steps backwards on to the step, puts it down at the far end behind her, and from there paints the last joints at its foot. Then she stands up, brush in the tin, and looks at it: very neat. She looks the other way. She lifts a foot over the white with both arms out, holds it there, a hand at her chin, and takes it back. The neighbour has been leaning over the rail for a while. He puts his cup into the basket and pays out the rope hand over hand; she looks up, moves the tin out of the way, sits down beside the place where it lands, takes the cup out and drinks, and the lane dries.

How the loop closes. Lime that dries on worn stone goes dull: while she drinks, the net fades in six even steps to the grey of the old coat. She puts the empty cup back in the basket, takes her tin and walks over the dry stones to the far end while he draws the basket up, takes the cup out and holds his next one; and she starts again. That a coat is worn in the time of one coffee is the joke of the loop and not a fact.

The face. The light text pair stands on the deep top of the sky. The walls end at row 27 and below, the neighbour, his cup and the basket keep to columns 55 and up, so nothing moves beside the clock. In the art version the wall and the bougainvillea stand higher and a house with one shuttered window looks over the yard wall.

Facts, each from a page that was read. Greek National Tourism Organisation, on Sifnos: white-washed villages, and in Apollonia stone-paved alleys full of bougainvilleas. Hellenic Ministry of Culture, on the Kastro of Sifnos: narrow streets, narrow houses of two or three storeys one room wide, windows and balconies added later. A local information site of the island: before Easter houses, courtyards and lanes are whitewashed, and volunteers and householders refresh the joints in the paving. A site on the Aegean islands names lime as the building material there.

Not found in a source of that kind: the width of a lane, which is a guess here at about two and a half metres; what the paint for the joints is made of today; a basket let down from a balcony on Sifnos. The custom of the basket is documented for Naples. Here it is the neighbour's own idea.

Sizes. 12.3 px to the metre for people, stones and basket: the painter 20 px for about 1.65 m, most stones 6 to 9 px or 0.5 to 0.7 m, the basket 7 px or 0.55 m, which is large so that the cup is seen. The door is 18 rows and lower than life, and so is the balcony, 32 rows or 2.6 m over the step.

Where it departs from them. The whitening is done before Easter, in spring; this is a second coat in June. The balcony belongs to the house next door, seen from its end. There is no chapel, no dome, no flag and no lettering, and it is no particular house.

Set here for the series: the ramps `gr_limewall` and `gr_aegeansky`, white in three tones, the light text pair on the deep sky; `paving`, stones with many sides whose joints meet in threes; `arm`, which bends at an elbow between two equal bones and stops the build when a hand is out of reach.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'whitewash-lane'
FRAMES, SPEED = 48, 200
META = {"title": "Painted In", "category": "creative",
        "description": "A village lane on Sifnos, late in the morning. Somebody in a coral shirt paints the joints between the paving stones white, backwards, very neatly, until her heel meets her own doorstep. She stands up and looks: wet paint on every side, one foot in the air and nowhere to put it. The neighbour on the balcony opposite has seen it coming. Down comes a basket on a rope with a coffee in it, and that is just how long a coat of lime takes to dry. "
                       "#greece #sifnos #cyclades #coffee #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'gr_limewall': pk.make_ramp(['#1E3670', '#44649E', '#8CA6CE', '#C4D0E0', '#ECECE4', '#FFFDF2']),
    'gr_aegeansky': pk.make_ramp(['#102660', '#1A4A96', '#2E78C6', '#62A8E2', '#A6D4F0', '#E8F6F6']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'gr_peony': pk.make_ramp(['#5A1E48', '#A43C70', '#E0709C', '#F6A8C0', '#FCD8DE', '#FFFAF6']),
    'gr_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
    'gr_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'gr_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'gr_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'gr_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'gr_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'gr_clay': pk.make_ramp(['#34182A', '#6E3630', '#A86040', '#CE9062', '#ECC496', '#FFF0D2']),
    'gr_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'gr_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'gr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'gr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'gr_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'gr_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'gr_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('gr_limewall', 'gr_aegeansky',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the story, pose by pose (32 poses). LANE and STEP are the rows her soles stand on
LANE, STEP = 59, 53
#      her: pose: (how, column of her grid, row of her feet)
HERS = {0: ('dab', 1, LANE), 1: ('draw', 1, LANE), 2: ('nudge', 6, LANE), 3: ('dab', 10, LANE), 4: ('draw', 10, LANE), 5: ('nudge', 15, LANE), 6: ('dab', 19, LANE), 7: ('draw', 19, LANE),
        8: ('back up', 28, 56), 9: ('dab', 30, STEP), 10: ('front', 34, STEP), 11: ('front', 37, STEP), 12: ('left', 38, STEP), 13: ('right', 38, STEP), 14: ('lift', 37, STEP), 15: ('think', 37, STEP),
        16: ('down', 37, STEP), 17: ('up', 37, STEP), 19: ('up', 40, STEP), 20: ('sit', 44, STEP), 21: ('wait', 44, STEP), 22: ('take', 44, STEP), 23: ('hold', 44, STEP), 24: ('drink', 44, STEP), 25: ('hold', 44, STEP),
        26: ('drink', 44, STEP), 27: ('take', 44, STEP), 28: ('walk', 31, 56), 29: ('stride', 26, LANE), 30: ('walk', 18, LANE), 31: ('stride', 10, LANE)}
#      the tin: pose: (column, row of its foot, brush in it); None while she carries it
TIN = {0: (18, 60, 0), 2: (26, 60, 0), 3: (27, 60, 0), 5: (35, 60, 0), 6: (36, 60, 0), 8: None, 9: (56, 52, 0), 12: (56, 52, 3), 19: (37, 52, 3), 28: None}
#      the front of the white: joints up to this column are wet
FRONT = {0: 3, 1: 8, 3: 12, 4: 18, 6: 22, 7: 29, 8: 32, 9: 33, 10: 44, 11: 64}
#      how white: the step of the painted joints while they dry
OLD = 6.4
DRY = {0: 10, 22: 9.4, 23: 8.8, 24: 8.2, 25: 7.6, 26: 7.0, 27: OLD}
#      the row the basket's foot hangs or stands on; whether the cup is in it, 1 full, 2 empty; and the neighbour
DOWN = {0: 21, 17: 26, 18: 33, 19: 40, 20: 46, 21: 52, 29: 45, 30: 37, 31: 29}
CUP = {0: 0, 17: 1, 23: 0, 27: 2}
HIS = {0: 'watch', 12: 'lean', 15: 'nod', 16: 'give', 17: 'high', 18: 'low', 19: 'high', 20: 'low', 21: 'rest', 29: 'high', 30: 'low', 31: 'high'}


def seg(a, b, r):
    """The pixels within r of the line from a to b (points in columns and rows, a pixel's middle at .5)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX + .5 - a[0]) * dx + (YY + .5 - a[1]) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - a[0] - t * dx, YY + .5 - a[1] - t * dy) <= r


# ---- the paving: stones with many sides, smaller toward the wall
SEED = 7
FOOT = 47


def paving():
    """The label of the stone at every pixel, and the joints between them."""
    d = YY - FOOT + .5
    v = d / (3.6 + d * .07)                                                   # rows of stones from the wall forward
    u = (XX - 40) / (6.4 + d * .13)
    lab = np.zeros((N, N))
    best = np.full((N, N), 9e9)
    n = 0
    for j in range(-1, 7):
        for i in range(-9, 8):
            a, b = (float(_hash(i, j, SEED + k)) - .5 for k in (0, 1))
            pu, pv = i + .5 * (j % 2) + .62 * a, j + .5 + .55 * b
            q = np.hypot(u - pu, (v - pv) * 1.05)
            n += 1
            m = q < best
            best[m], lab[m] = q[m], n
    joint = np.zeros((N, N), bool)
    joint[:, :-1] |= lab[:, :-1] != lab[:, 1:]
    joint[:-1] |= lab[:-1] != lab[1:]
    return lab, joint & (YY >= FOOT)


LAB, JOINT = paving()


def floor(T, p, art):
    T.put(YY >= FOOT, 'gr_steel', whole(4.5 + 1.0 * (_hash(LAB, 3, 5) - .5) + .25 * (vn(XX / 1.5, YY, 1.0, 4) > .6), 2))
    old = JOINT & (YY >= FOOT)
    T.put(old, 'gr_steel', OLD)
    front = at_pose(FRONT, p)
    wet = old & (XX <= front + (YY - 55) * .25)
    s = at_pose(DRY, p)
    if s >= 10:
        T.put(wet, 'gr_limewall', 9.4)
    else:
        T.put(wet, 'gr_steel', s)
    # the shade of the house at the right
    T.lift((YY >= FOOT) & (XX > 61 - (YY - 55) * .5) & ~wet, -1.5)


def house(T, p, art):
    if art:
        T.put(YY < FOOT, 'gr_aegeansky', whole(np.interp(YY, (0, 14, 26), (.4, 1.4, 3.0)), 4))
        # a house farther up, in half shade, with one shuttered window
        T.put((XX >= 12) & (XX <= 33) & (YY >= 12), 'gr_limewall', np.where(XX < 27, 4.0, 5.4))
        T.put((XX >= 12) & (XX <= 33) & (YY == 12), 'gr_limewall', np.where(XX < 27, 6.0, 8.6))
        T.put((XX >= 20) & (XX <= 24) & (YY >= 15) & (YY <= 20), 'gr_boatblue', np.where(XX == 22, 1.6, 3.0))
    else:
        T.put(YY < FOOT, 'gr_aegeansky', whole(np.interp(YY, (0, 12, 25, 31), (0, .3, 1.0, 2.0)), 4))
    # her house: lime in the sun, a lower yard wall beside it
    top = np.where(XX < 27, 30, 27) - (6 if art else 0)
    wall = (YY >= top) & (YY < FOOT)
    T.put(wall, 'gr_limewall', 7.6)
    T.put(wall & (YY == top), 'gr_limewall', 9.4)
    T.put(wall & (YY >= 45), 'gr_limewall', 7.0)
    # the shade: of the house at the left, deep over the lane's mouth, and of the balcony
    T.put(wall & (XX < (24 if art else 17) - (YY - 30) * .35) & (YY > top), 'gr_limewall', 3.4 if art else 4.0)
    T.put(wall & (XX > 53 - (YY - 22) * .1) & (YY < 46), 'gr_limewall', 3.6)
    # the blue door of plain boards, and two white steps before it
    T.put((XX >= 40) & (XX <= 51) & (YY >= 29) & (YY < FOOT), 'gr_limewall', 9.4)
    T.put((XX >= 41) & (XX <= 50) & (YY >= 30) & (YY < FOOT), 'gr_boatblue', 3.8)
    T.put(((XX == 44) | (XX == 47)) & (YY >= 30) & (YY < FOOT), 'gr_boatblue', 2.8)
    T.put((XX >= 41) & (XX <= 50) & (YY == 30), 'gr_boatblue', 2.0)
    # the house at the left, all in blue shade
    roof = 5 if art else 20
    T.put((XX <= 8) & (YY < 51 - XX * .4) & (YY >= roof), 'gr_limewall', whole(2.4 + .12 * XX, 2))
    T.put((XX <= 8) & (YY == roof), 'gr_limewall', 6.0)


def steps(T):
    T.put((XX >= 37) & (XX <= 61) & (YY >= 47) & (YY <= 53), 'gr_limewall', 7.4)
    T.put((XX >= 37) & (XX <= 61) & (YY == 53), 'gr_limewall', 8.6)
    T.put((XX >= 37) & (XX <= 61) & (YY >= 54) & (YY <= 55), 'gr_limewall', 4.6)
    T.put((XX > 53 - (YY - 47) * .4) & (XX <= 61) & (YY >= 47) & (YY <= 53), 'gr_limewall', whole(np.where(YY == 53, 5.4, 4.6), 2))
    T.put((XX >= 39) & (XX <= 52) & (YY >= 46) & (YY <= 48), 'gr_limewall', 8.8)
    T.put((XX >= 39) & (XX <= 52) & (YY >= 49) & (YY <= 50), 'gr_limewall', 5.4)


PINK = {'p': ('gr_peony', 3.0), 'q': ('gr_peony', 4.2), 'd': ('gr_peony', 1.4), 'g': ('gr_youngleaf', 2.4), 'G': ('gr_youngleaf', 3.6)}


def plants(T, art):
    r = 5 if art else 20
    T.sprite(['.pqp..g...', 'pqppGqp...', 'ppdgppqpG.', 'gdppqpdpp.', '.gpd.pp.d.', '..d.g.p...', '......d...'], 0, r + 5, PINK)
    T.sprite(['..Gg.', '.GGgG', 'gGgGg', 'GgGgg', 'ooooo', '.ttu.'], 13, 23 if art else 29, {**PINK, 'o': ('gr_clay', 5.6), 't': ('gr_clay', 4.6), 'u': ('gr_clay', 3.4)})


RAIL = 12


def balcony(T, p, art):
    """The balcony opposite: a white slab, blue balusters under a rail, and behind them the neighbour."""
    T.put((XX >= 62) & (YY < 57), 'gr_limewall', 2.2)
    neighbour(T, at_pose(HIS, p))
    T.put((XX >= 50) & (YY == RAIL), 'gr_boatblue', 4.6)
    T.put((XX >= 50) & (YY > RAIL) & (YY < 21) & ((XX - 50) % 3 == 0), 'gr_boatblue', 3.6)
    T.put((XX >= 49) & (YY >= 21) & (YY <= 22), 'gr_limewall', 8.4)
    T.put((XX >= 49) & (YY == 23), 'gr_limewall', 3.4)
    basket(T, 55, at_pose(DOWN, p), at_pose(CUP, p))
    hands(T, at_pose(HIS, p))


OLDER = {'w': ('gr_hair', 9.4), 'W': ('gr_hair', 8.2), 's': ('gr_skinwheat', 5.2), 'S': ('gr_skinwheat', 4.4), 'm': ('gr_skinwheat', 4.0), 'e': ('gr_hair', .6), 'n': ('gr_skinwheat', 5.2)}
OLDHEAD = ['..wwww.', '.wwwwww', '.ssswWW', '.sessSW', 'nssssSW', '.smmss.', '.ssss..']
NOD = ['..www..', '.wwwwww', '.wwwwWW', '.ssswWW', '.sessSW', 'nssssS.', '.smms..']
SHIRT = ('gr_paint_green', 6.4), ('gr_paint_green', 5.0), ('gr_paint_green', 3.4)
REACH = 3.5
#      the rows of his near and his far hand on the rope; None: that arm is behind him
HOLD = {'high': (11.6, 15.6), 'low': (16.9, 12.6), 'give': (14.9, None)}


def neighbour(T, how):
    """Turned to the lane: head, shirt to the hip, trousers of warm grey with two legs."""
    T.put((XX >= 60) & (YY == 17) | (XX >= 63) & (YY >= 17) & (YY < 21), 'gr_wool', 4.4)
    T.put((XX >= 60) & (XX <= 61) & (YY >= 18) & (YY < 21), 'gr_wool', 3.4)
    T.put(poly([(59.6, 10), (62, 9), (64, 10), (64, 17), (60, 17)]), *SHIRT[0])
    dx, dy = {'watch': (0, 0), 'lean': (-1, 1), 'nod': (-1, 1), 'give': (-1, 1)}.get(how, (0, 0))
    T.dot(60, 9, *OLDER['S'])
    T.dot(61, 9, *OLDER['S'])
    T.sprite(NOD if how in ('nod', 'give', 'high', 'low') else OLDHEAD, 57 + dx, 8 + dy, OLDER)


CHINA = {'w': ('gr_limewall', 10), 'v': ('gr_limewall', 5.4), 'h': ('gr_limewall', 8.6), 'k': ('gr_hair', 2.6)}
CUPS = {'see': ['wkkw.', 'wwwvh', 'wwwv.'], 'drink': ['.www.', 'wwwvh', 'wwwv.']}


def hands(T, how):
    """His near arm: the hand under the cup or on the rope; paying out and drawing in, near and far hand change places."""
    a, c = (62.2, 11.4), (58, HOLD.get(how, (13.6, 0))[0])
    e = elbow(a, c, -1, REACH)
    T.put(seg((a[0] - .9, a[1] + 1.4), (e[0] - .7, e[1] + .9), .9) & (T.name == T.index('gr_paint_green')), *SHIRT[2])
    far = HOLD.get(how, (0, None))[1]
    if far:
        f = Tones()
        arm(f, (62, 11.4), (58, far), -1, SHIRT[2], OLDER['S'], 0, 0, REACH)
        T.put((f.step >= 0) & (XX < 60), *OLDER['S'])
    h = arm(T, a, c, -1, SHIRT[1], OLDER['s'], 0, 0, REACH)
    if far:
        green = T.name == T.index('gr_paint_green')
        T.put(green & (T.step > 6) & np.roll(green & (T.step == SHIRT[1][1]), 1, 0), *SHIRT[2])
    if how in ('watch', 'lean', 'nod', 'give'):
        T.sprite(CUPS['see'], h[0] - 2, h[1] - 1, CHINA)


WEAVE = {'o': ('gr_straw', 6.4), 'r': ('gr_straw', 3.0), 'l': ('gr_straw', 5.2), 'd': ('gr_straw', 2.4)}


ROPE = ('gr_wool', 6.4)


def basket(T, x, foot, cup):
    """A small woven basket: the rope to the top of the handle, the handle, the rim, two rows of weave; the cup stands in it at the left."""
    T.put((foot > 21) & (XX == x + 3) & (YY >= 13) & (YY <= foot - 5), *ROPE)
    T.sprite(['..rrr..', '.r...r.', 'r.....r', 'ooooooo', 'ldldldl', '.ldldl.'], x, foot, WEAVE)
    if cup:
        T.sprite(['wkkw' if cup == 1 else 'wvvw', 'wwwv'], x + 1, foot - 3, CHINA)


SKIN = {'s': ('gr_skinolive', 5.0), 'S': ('gr_skinolive', 4.2), 'm': ('gr_skinolive', 4.0), 'n': ('gr_skinolive', 5.0), 'e': ('gr_hair', 0.4), 'h': ('gr_hair', 2.0), 'H': ('gr_hair', 2.8), 'c': ('gr_coral', 5.6), 'b': ('gr_coral', 4.8)}
HEAD = ['..hhHh...', '.hhhhhh..', '.sshhhhh.', '.sesshhch', 'nssssh.hh', '.smmss..h', '.ssss....']
LOW = ['...hhH...', '.hhhhhhc.', '.hhhhhhhh', '.sesshh.h', 'nssssh...', '.smmss...', '..sss....']
SLEEVE, CORAL, SHADED, LEG, FAR = ('gr_coral', 5.7), ('gr_coral', 5.0), ('gr_coral', 3.6), ('gr_denim', 2.0), ('gr_denim', 1.2)
BONE = 3.6


def elbow(a, c, side, bone=BONE):
    """The elbow between shoulder a and hand c, both bones of one length, on the given side; stops the build when the hand is out of reach."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = np.hypot(dx, dy)
    if d > 2 * bone + .01:
        raise ValueError(f'hand {c} is {d:.1f} from shoulder {a}, the arm is {2 * bone}')
    h = np.sqrt(max(0, bone * bone - d * d / 4))
    return (a[0] + dx / 2 - side * dy / d * h, a[1] + dy / 2 + side * dx / d * h)


def arm(T, a, c, side, sleeve, skin, x, y, bone=BONE):
    """Rolled sleeve to the elbow, bare forearm, a hand of 2 by 2. Gives the hand's upper left pixel."""
    e = elbow(a, c, side, bone)
    q = lambda v: (x + v[0], y + v[1])
    T.put(seg(q(e), q(c), .85), *skin)
    T.put(seg(q(a), q(e), 1.05), *sleeve)
    hx, hy = np.floor(x + c[0] - .5), np.floor(y + c[1] - .5)
    T.put((XX >= hx) & (XX <= hx + 1) & (YY >= hy) & (YY <= hy + 1), *skin)
    return hx, hy


def leg(T, hip, knee, foot, tone, x, y, toe=-1):
    q = lambda v: (x + v[0], y + v[1])
    T.put((seg(q(hip), q(knee), 1.6) | seg(q(knee), q(foot), 1.15)) & (YY < np.floor(y + foot[1]) + 1), *tone)
    fx, fy = np.floor(x + foot[0]), np.floor(y + foot[1])
    T.dot(fx, fy, *SKIN['S'])
    for i in (-1, 0, 1):
        T.dot(fx + toe * i, fy + 1, 'gr_honeywood', 2.4 if tone is LEG else 1.6)
    T.dot(fx + toe, fy, *SKIN['S'])


def tin(T, x, foot, stick):
    if stick:
        T.put((XX == x + stick) & (YY > foot - 10) & (YY < foot - 4), 'gr_honeywood', 1.8)
    T.sprite(['.kkk.', 'k...k', 'wwwww', 'gGggd', 'gGggd', 'gggdd'], x, foot, {'k': ('gr_steel', 3), 'w': ('gr_limewall', 9.6), 'g': ('gr_cloth_teal', 4.4), 'G': ('gr_cloth_teal', 6), 'd': ('gr_cloth_teal', 2.8)})


def bent(T, how, x, y, foot):
    """Bent over the brush: back sloping to the head, knees bent, the far hand on the knee. 'front': lower still, for the joints below the step."""
    back, low = 3.6 * (how == 'nudge'), 2 * (how == 'front')
    leg(T, (15.4, 12 + low), (13.4 + back * .8, 15.5), (15.0 + back, 19), FAR, x, y)
    leg(T, (15.4, 12.4 + low), (11, 15.2 + low / 2), (12.2, 19), LEG, x, y)
    y += low
    T.put(poly([(x + a, y + b) for a, b in ((7, 8), (10, 6.4), (16.6, 9), (16.9, 12), (13, 14), (8, 12))]), *CORAL)
    T.put(poly([(x + a, y + b) for a, b in ((8, 11), (13, 12.6), (13, 14), (8, 12.4))]), *SHADED)
    T.put(seg((x + 15.4, y + 12.4), (x + 11, y + 15.2 - low / 2), 1.6), *LEG)
    arm(T, (9.5, 10.4), (11, 14.6), 1, SHADED, SKIN['S'], x, y)
    T.sprite(LOW, x + 1, y + 10, SKIN)
    h = arm(T, (8.5, 9.6), {'dab': (4.4, 15.4), 'draw': (6.4, 15.4), 'nudge': (6.0, 14.4), 'front': (5.4, 15.6)}[how], -1, CORAL, SKIN['s'], x, y)
    brush(T, h, {'dab': (h[0] - 3, foot + 1), 'draw': (h[0] - 2, foot + 1), 'nudge': (h[0] - 3, foot - 1), 'front': (h[0] - 1, foot + 4)}[how])


#        upright, facing left: far leg and near leg (hip, knee, foot), near hand and side of its elbow, far hand and side, head and its shift
PLAIN = ((5.6, 13), (5.6, 16), (5.8, 19)), ((3.8, 13), (3.6, 16), (3.4, 19))
OUT = ((5.2, 13), (5.2, 16), (5.4, 19)), ((3.8, 13), (.6, 14.4), (-1.4, 17.2))
PACE = ((5.6, 13), (6.8, 15.8), (9.0, 18.6)), ((3.8, 13), (2.6, 16), (1.4, 19))
REST, CHIN, WIDE, SWING, AHEAD = ((7.4, 15.4), -1), ((1.4, 8.4), -1), ((11.9, 11.4), -1), ((8.6, 14.4), -1), ((-1.6, 14.0), -1)
UPRIGHT = {'left': (PLAIN, REST, None, 'level', (0, 0), 0), 'right': (PLAIN, REST, None, 'level', (0, 0), 1), 'down': (PLAIN, REST, None, 'low', (0, 1), 0), 'up': (PLAIN, REST, None, 'level', (0, -1), 1),
           'lift': (OUT, WIDE, ((-3.2, 11.4), -1), 'low', (0, 1), 0), 'think': (OUT, CHIN, None, 'low', (0, 1), 0),
           'walk': (PACE, SWING, AHEAD, 'level', (0, 0), 0), 'stride': (PLAIN, SWING, AHEAD, 'level', (0, 0), 0), 'back up': (PACE, SWING, AHEAD, 'low', (0, 1), 0)}


def upright(T, how, x, y):
    (a, b), near, far, head, (hx, hy), flip = UPRIGHT[how]
    m = (lambda v: (9 - v[0], v[1])) if flip else (lambda v: v)
    turn = -1 if flip else 1
    leg(T, *map(m, a), FAR, x, y, -turn)
    if far:
        c, side = far
        if how in ('walk', 'stride', 'back up'):
            tin(T, x - 3, y + 19, 1)
        arm(T, (2.8, 8.8), c, side, SHADED, SKIN['S'], x, y)
    T.put(poly([(x + a, y + b) for a, b in map(m, ((2.4, 7.4), (6.6, 7.4), (7.4, 14), (2, 14)))]), *CORAL)
    leg(T, *map(m, b), LEG, x, y, -turn)
    T.put(poly([(x + a, y + b) for a, b in map(m, ((2.2, 11), (7.2, 11), (7.4, 14), (2, 14)))]), *CORAL)
    for i in (3, 4, 5):
        for j in range(min(0, hy), 1):
            T.dot(x + i, y + 7 + j, *SKIN['S'])
    T.sprite({'level': HEAD, 'low': LOW}[head], x - 1 + hx + 2 * flip, y + 6 + hy, SKIN, flip=flip)
    (c, side), at = near, m((5.6, 8.8))
    c, side = m(c), side * turn
    e = elbow(at, c, side)
    T.put(seg((x + at[0] - .6 * turn, y + 9.2), (x + e[0] - .6 * turn, y + e[1] + .4), 1.05) & (T.name == T.index('gr_coral')), *SHADED)
    arm(T, at, c, side, SLEEVE, SKIN['s'], x, y)


#      sitting on the upper step, facing right: lean of the trunk, near hand, head
SEAT = {'sit': (0, (7.8, 13.0), 'level'), 'wait': (0, (7.8, 13.0), 'low'), 'take': (1, (11.0, 14.0), 'low'), 'hold': (0, (7.8, 11.4), 'level'), 'drink': (0, (10.5, 10.3), 'level')}


def seated(T, how, x, y):
    lean, c, head = SEAT[how]
    leg(T, (3.6, 15.2), (8.0, 14.0), (8.6, 19), FAR, x, y, 1)
    T.put(poly([(x + a, y + b) for a, b in ((1.8 + lean, 9.4), (6 + lean, 9.4), (6.2, 15.6), (2.4, 15.6))]), *CORAL)
    leg(T, (3.4, 15.4), (7.0, 14.2), (7.0, 19), LEG, x, y, 1)
    for i in (3, 4, 5):
        T.dot(x + i + lean, y + 9, *SKIN['S'])
    T.sprite({'level': HEAD, 'low': LOW}[head], x + lean, y + 8 + (head == 'low'), SKIN, flip=True)
    h = arm(T, (3.8 + lean, 10.6), c, 1, SHADED, SKIN['s'], x, y)
    if how in ('hold', 'drink'):
        T.sprite(*((CUPS['see'], h[0] + 1, h[1] + 1) if how == 'hold' else (CUPS['drink'], x + 8, y + 8)), CHINA)


def painter(T, p, art):
    how, x, foot = at_pose(HERS, p)
    y = foot - 20
    if how in SEAT:
        seated(T, how, x, y)
    elif how in UPRIGHT:
        upright(T, how, x, y)
    else:
        bent(T, how, x, y, foot)


def brush(T, h, tip):
    """A short handle from the fist down to a flat brush whose bristles end on `tip`, moved to the nearest joint when there is paving under it."""
    near = [(abs(i) + 1.5 * abs(j), i, j) for i in range(-2, 3) for j in range(-1, 3) if tip[1] > 53 and JOINT[int(tip[1]) + j, min(63, max(1, int(tip[0]) + i))]]
    if near:
        tip = (tip[0] + min(near)[1], tip[1] + min(near)[2])
    y0, y1 = int(h[1]) + 2, int(tip[1]) - 1
    for k in range(y0, y1):
        a, b = (h[0] + .5 + (tip[0] - h[0]) * (r - y0 + .5) / (y1 - y0 + .5) for r in (k, k + .8))
        T.put((YY == k) & (XX >= np.floor(min(a, b))) & (XX <= np.floor(max(a, b))), 'gr_honeywood', 1.8)
    T.put((XX >= tip[0] - 1) & (XX <= tip[0] + 1) & (YY == tip[1] - 1), 'gr_steel', 2.4)
    T.put((XX >= tip[0] - 1) & (XX <= tip[0] + 1) & (YY == tip[1]), 'gr_limewall', 10)


def scene(p, art):
    p = p % BEATS
    T = Tones()
    house(T, p, art)
    floor(T, p, art)
    steps(T)
    plants(T, art)
    at = at_pose(TIN, p)
    if at:
        tin(T, *at)
    painter(T, p, art)
    balcony(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'painted in')


if __name__ == '__main__':
    skies = {'the deep sky': [(y, pk.shade('gr_aegeansky', s)) for y, s in ((0, 0), (24, 1.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
