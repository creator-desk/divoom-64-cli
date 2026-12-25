"""mirror-cardinal: a red cardinal fights the red cardinal in the mirror of an old farm truck until a sock hangs over it, and then sees the other mirror; one of the Indiana series, held for 19 May 2029, on a 64x64 LED panel.

The picture. The end of a day in May, slate above and gold low down. On a strip of grass at the edge of a field of young corn stands an old farm truck, blue-green and faded, its tailgate four weathered boards between two posts with a chain on each side, two bales of straw behind it, and to the left and right of the cab a big mirror stands out on an arm. We look at the truck from behind, because that is the side on which mirrors have their glass; from in front one would see their backs, and from the side only one of them. It has no badge, no plate and no letters. The glass shows what lies behind us, the blue side of the evening sky over a dark wood, with one streak of light across it. One small bird is the only red thing in the picture, twice when it looks into a mirror.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The bird sits on the arm of the left mirror and sees another one in the glass. It puffs itself up; the other does the same at the same moment. It flies at him, once with its wings up and once head down, and stops a pixel short of the frame, and so does he. A farmer comes along with one long knitted sock in his hand, grey with two mustard stripes, looks, and pulls it up over the mirror from below; the wool stretches to twice its width. The bird looks round the wool: gone. It flies up on the roof, stands there chest out and sings. Then it turns its head to the other side, and there is another one. Its crest goes flat, a point behind the head, and its bill stays open.

How the loop closes. The farmer has watched it with one hand raised: he has one sock and the truck has two mirrors. He takes the sock off again and goes home for the pair. With the wool gone the first rival is back in his glass, the bird sees it from the roof and flies down to its old place, and all of it begins again.

The face. The light text pair stands on the slate of the sky, which turns to gold only below the date. The bird on the roof is highest at row 28, so nothing moves beside the clock. The art version lifts truck, field and people by eight rows, lays thin clouds lit from below into the sky and lets the next field begin at our feet, each plant with its leaves.

Facts, each from a page that was read unless it says otherwise. Indiana Historical Bureau: the cardinal has been the state bird since 1933; it stays all year and nests in thickets. Maryland Department of Natural Resources: males attack their reflections in windows and car mirrors, mostly in spring and early summer; a cover that breaks up the reflection helps. Audubon: cardinals and robins are known for sparring with their reflections in the breeding season; fold the mirror in or put a paper bag over it. Penn State Extension: cover the glass, though the bird will often move on to the next one, which is this story. Purdue University, Department of Agronomy: at the end of May 2021 much of the corn in Indiana was up and beginning to grow leaves, plants with one to three collared leaves; on 24 May 2026 a little over half of the planted corn was up, the earliest fields with four to six leaves and those of mid-May just coming. University of Arizona Cooperative Extension: 5 to 10 cm high with two leaves, 20 to 30 cm with five. Animal Diversity Web, University of Michigan: a male is 22 to 23.5 cm long, with a black mask, an orange-red cone of a bill and a crest that it raises and lowers when alarmed. The pages of the Cornell Lab of Ornithology could not be read.

Sizes. The farmer, 16 rows and a straw hat of three, stands for 1.75 m, 9.5 px to the metre, and the truck keeps to that: 25 rows for about 2.6 m to the roof, 27 columns for about 2.8 m with the round fenders, a little wide. A cardinal of 22 cm would be two pixels long and a truck's mirror of about 25 cm two and a half. Both are drawn about four times life size, bird, mirrors and the sock alike, so that they fit each other and the bird can be told from its reflection. The corn on the field is 1 to 2 px for 5 to 10 cm, about twice life size; the plants at the front of the art version stand close to us.

Where it departs from them. The bird does not strike the glass here. Strictly, a mirror would show it from the front when we see it from the side; both are drawn in profile, bill to bill, because that is how one sees what it believes.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mirror-cardinal'
FRAMES, SPEED = 48, 200
META = {"title": "The Rival", "category": "nature",
        "description": "Evening sun over young corn in Indiana, an old farm truck and one very small general in red. A cardinal has found another cardinal in the wing mirror and will not have it: he puffs up, the other puffs up, he flies at him, the other flies at him. The farmer pulls a sock over the mirror. Victory! The bird stands on the roof with his chest out, until he looks to the other side. "
                       "#indiana #cardinal #birds #farm #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'in_washedsky': pk.make_ramp(['#20385A', '#40628A', '#84A8BE', '#BCD6D4', '#E8ECD2', '#FFF8E0']),
    'in_youngcorn': pk.make_ramp(['#38241E', '#6A4A2C', '#648A34', '#8CC044', '#C4E27C', '#F4F8D2']),
    'in_petrol': pk.make_ramp(['#0C2230', '#12465A', '#1E7086', '#4EA0AE', '#A0D0D2', '#E8F6F0']),
    'in_cardinalred': pk.make_ramp(['#3C0818', '#84101E', '#C81E22', '#F04A34', '#FF947A', '#FFE0D0']),
    # ---- carried over through Maryland's opener from earlier series, colours unchanged
    'in_goldevening': pk.make_ramp(['#1E3658', '#4A5A78', '#9A8A8C', '#E2AE78', '#FFD98A', '#FFF8D8']),
    'in_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'in_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'in_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'in_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'in_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'in_barnboard': pk.make_ramp(['#1E1A24', '#42363C', '#6E5A56', '#A08876', '#D2BC9C', '#F6EAD0']),
    'in_barewoods': pk.make_ramp(['#2A2632', '#4E4650', '#7C7070', '#AA9E90', '#D4CAB2', '#F6F2DE']),
    'in_seaglaze': pk.make_ramp(['#0E3240', '#1E5E60', '#3E9484', '#7CC0A4', '#C0E2C4', '#F8FAE4']),
    'in_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'in_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'in_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'in_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'in_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('in_washedsky', 'in_goldevening',)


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


# ---- the plan. UP lifts everything but the sky by so many rows on the art version; all rows below are the face's
UP = {False: 0, True: 8}
HORIZON = 41
HEADLAND = 53
MIDDLE = 38                                    # the truck's middle column
LEFT, RIGHT = 9, 53                            # first column of each mirror, ten wide
TOP = 39                                       # their first row, twelve high
ROOF = 37


# ---- what happens, pose by pose (32 poses)
#       bird: view, column of the bill's tip, row of the feet, which way it faces
BIRD = {0: ('perch', 23, 49, 'l'), 1: ('puff', 23, 49, 'l'), 2: ('up', 22, 47, 'l'), 3: ('down', 20, 47, 'l'), 4: ('perch', 23, 49, 'l'), 5: ('peer', 22, 49, 'l'),
        6: ('dart', 21, 45, 'l'), 7: ('down', 20, 46, 'l'), 8: ('puff', 23, 49, 'l'), 11: ('perch', 23, 49, 'l'), 13: ('puff', 23, 49, 'l'), 15: ('peer', 22, 49, 'l'),
        17: ('up', 32, 41, 'r'), 18: ('perch', 35, 36, 'l'), 19: ('proud', 34, 36, 'l'), 20: ('sing', 34, 36, 'l'), 21: ('proud', 34, 36, 'l'), 22: ('turn', 43, 36, 'r'),
        24: ('cross', 44, 36, 'r'), 27: ('perch', 35, 36, 'l'), 28: ('up', 28, 43, 'l'), 29: ('perch', 23, 49, 'l')}
#       farmer: pose, first column, which way he faces
HIM = {0: None, 8: ('carry', -6, 'r'), 9: ('carry', -3, 'r'), 10: ('carry', -1, 'r'), 12: ('lift', 0, 'r'), 13: ('pull', 0, 'r'), 14: ('on', 0, 'r'), 15: ('think', 0, 'r'),
       18: ('up', 0, 'r'), 26: ('on', 0, 'r'), 27: ('pull', 0, 'r'), 28: ('carry', 0, 'r'), 29: ('carry', -2, 'l'), 30: ('carry', -5, 'l'), 31: None}
SOCK = {0: None, 12: 'low', 13: 'half', 14: 'on', 27: 'half', 28: None}


SKY = {False: ((0, 0), (12, .2), (25, .9), (31, 3.4), (37, 5.8), (42, 7.6)), True: ((0, .4), (10, 1.6), (20, 3.8), (27, 5.8), (33, 7.6))}


CLOUDS = ((5, 34, 60), (6, 30, 63), (7, 37, 63), (13, 0, 17), (14, 0, 24), (15, 3, 20), (19, 45, 63), (20, 40, 63), (21, 47, 60), (24, 6, 26), (25, 2, 21))


def sky(T, art):
    T.put(YY < 60, 'in_goldevening', whole(np.interp(YY, *zip(*SKY[art])), 4))
    if art:                                                    # long thin clouds, lit from below by the sun that has just gone behind us and the wood
        for r, x0, x1 in CLOUDS:
            below = (r + 1, x0, x1) not in [(q, a, b) for q, a, b in CLOUDS] and not any(q == r + 1 for q, _, _ in CLOUDS)
            T.lift((YY == r) & (XX >= x0) & (XX <= x1), 1.6 if below else .9)


def field(T, art):
    """Young corn in rows that run together behind the truck, a far wood, and the grassy headland the truck stands on."""
    y, h, e = YY + UP[art], HORIZON, HEADLAND
    wood = h - 2 - np.round(1.6 * vn(XX / 5.0, 0 * XX, 1.0, 5) + 1.4 * (np.abs(XX - 5) < 9))
    T.put((y >= wood) & (y < h), 'in_livewoods', whole(2.0 + 1.4 * (vn(XX / 2.0, YY, 1.0, 8) > .55) + .8 * (y < wood + 1), 2))
    T.put((y >= h) & (y < e), 'in_youngcorn', whole(np.interp(y, (h, e), (2.0, 1.0)) + .5 * (np.abs(XX - 28) < 16), 2))
    deep = (y - h + 1.6) / (e - h)                             # the rows of corn run together behind the truck
    place = (XX - MIDDLE) / (11.0 * np.maximum(deep, .05)) + .5
    row = (y >= h + 2) & (y < e) & (np.abs(place - np.round(place)) < .19)
    T.put((y >= h) & (y < h + 2), 'in_youngcorn', 3.4)
    T.put(row, 'in_youngcorn', whole(4.6 + .5 * (np.abs(XX - 28) < 16) + 2.2 * ((XX + 2 * np.floor(y)) % 3 == 0), 2))
    T.put(y >= e, 'in_youngleaf', whole(2.6 + 1.0 * (vn(XX / 3.0, YY * 1.4, 1.0, 21) > .6) - .05 * (y - e) + .5 * (np.abs(XX - 28) < 17 - y % 3), 2))         # the last light: before the truck and to its left
    if art:                                                    # the next field begins at our feet
        near = YY >= 57 - (vn(XX / 3.0, 0 * XX, 1.0, 13) > .5)
        T.put(near, 'in_youngcorn', whole(1.9 + .6 * (vn(XX / 2.5, YY, 1.0, 3) > .62), 2))
        for foot, first, gap, rows in ((59, 4, 9, PLANTS[0]), (63, 0, 12, PLANTS[1])):
            for i, x in enumerate(range(first, 66, gap)):
                T.sprite(rows, x - 3, foot, CORN, i % 2 == 1)


PLANTS = ['w....', '.l.lw', '..m..'], ['...ww..', '.lm..l.', 'w.ml...', '...m...']
CORN = {'w': ('in_youngcorn', 7.4), 'l': ('in_youngcorn', 6.4), 'm': ('in_youngcorn', 4.4)}


def truck(T, art):
    """An old farm truck of our own from behind: that is the side on which its mirrors have their glass."""
    u, y = np.abs(XX - MIDDLE), YY + UP[art]
    left = XX < MIDDLE - 5
    P = 'in_seaglaze'
    T.put((y == 61) & (u <= 13), 'in_youngleaf', 1.0)
    # wheels, and the dark under the bed
    T.put((u <= 8) & (y >= 57) & (y <= 59), 'in_steel', .6)
    T.put((u >= 8) & (u <= 11) & (y >= 55) & (y <= 61), 'in_steel', 1.2)
    T.put((u >= 9) & (u <= 10) & (y == 61), 'in_steel', .6)
    T.put((u == 9) & (y >= 58) & (y <= 60), 'in_steel', 2.2)
    # the cab stands behind the bed: roof, posts, one low window
    cab = (y >= ROOF) & (y <= 48) & (u <= np.where(y == ROOF, 6, 7))
    T.put(cab, P, np.where(left, 5.5, 5.0))
    T.put(cab & (y == ROOF), P, 7.0)
    T.put(cab & (u == 7) & (XX > MIDDLE), P, 3.4)
    pane = (y >= 39) & (y <= 43) & (u <= np.where(y == 39, 4, 5))
    T.put(pane, 'in_petrol', np.where(y == 39, 2.5, 3.5))
    T.put(pane & (np.abs(XX + y - 74) <= 1) & (y < 43), 'in_petrol', 5.5)
    # two bales of straw in the bed, each with its two strings
    for a, b, r in ((-7, -1, 45), (1, 7, 44)):
        x = XX - MIDDLE
        T.put((x >= a) & (x <= b) & (y >= r) & (y <= 48), 'in_straw', np.where(y == r, 7.0, 5.5) - .5 * ((XX + 2 * y) % 5 == 0))
        T.put(((x == a + 2) | (x == b - 2)) & (y >= r) & (y <= 48), 'in_straw', np.where(y == r, 3.5, 2.5))
    T.put((XX == MIDDLE) & (y >= 45) & (y <= 48), 'in_straw', .5)
    # the bed: a tailgate of four upright boards between two posts, a chain on each side; round old fenders over the wheels
    gate = (u <= 7) & (y >= 48) & (y <= 56)
    board = np.floor((XX - MIDDLE + 7) / 4)
    T.put(gate, 'in_barnboard', np.choose(board.clip(0, 3).astype(int), (7.0, 6.0, 6.5, 6.0)) - .5 * (vn(XX * 3, YY / 3.0, 1.0, 4) > .62))
    T.put(gate & (y == 48), 'in_barnboard', 8.0)
    T.put(gate & ((XX - MIDDLE + 7) % 4 == 3), 'in_barnboard', 1.0)
    T.put((u >= 8) & (u <= 9) & (y >= 47) & (y <= 57), P, np.where(left, 5.5, 5.0))
    T.put((u >= 8) & (u <= 9) & (y == 47), P, 7.0)
    T.put((u <= 9) & (y == 57), P, 2.8)
    for q, r, tone in ((7, 49, 7.5), (6, 50, 5.5), (6, 51, 7.5), (7, 52, 5.5)):
        T.put((u == q) & (y == r), 'in_steel', tone)
    f = (u >= 10) & (u <= np.where(y == 52, 11, np.where(y == 53, 12, 13))) & (y >= 52) & (y <= 57)
    T.put(f, P, np.where(y == 52, 6.6, np.where(left, 5.5, 4.5)))
    T.put((u == 10) & (y > 52) & (y < 58), P, 3.0)
    T.put((u <= 11) & (y == 58), 'in_steel', np.where(left, 6.0, 5.0))


def mirrors(T, art, glass):
    """Two mirrors on arms, about four times life size. `glass(T, side)` puts into the glass what it shows."""
    for side, x0 in (('l', LEFT), ('r', RIGHT)):
        inner = (x0 + 9, MIDDLE - 10) if side == 'l' else (MIDDLE + 10, x0)
        y = YY + UP[art]
        T.put((XX >= inner[0]) & (XX <= inner[1]) & (y == 50), 'in_steel', 3.0)
        T.put((XX >= inner[0]) & (XX <= inner[1]) & (y == 49 + 2) & (np.abs(XX - MIDDLE) < 12), 'in_steel', 2.0)
        frame = (XX >= x0) & (XX < x0 + 10) & (y >= TOP) & (y < TOP + 12)
        corner = ((XX == x0) | (XX == x0 + 9)) & ((y == TOP) | (y == TOP + 11))
        T.put(frame & ~corner, 'in_steel', 2.0)
        T.put(frame & ~corner & (y == TOP), 'in_steel', 5.0)
        pane = (XX > x0) & (XX < x0 + 9) & (y > TOP) & (y < TOP + 11)
        T.put(pane, 'in_washedsky', whole(np.interp(y, (TOP + 1, TOP + 7), (3.0, 5.2)), 2))                 # what lies behind us: the sky,
        T.put(pane & (XX + y == x0 + TOP + 9) & (y < TOP + 7), 'in_washedsky', 5.8)                         # a streak of light on the glass,
        T.put(pane & (y >= TOP + 7 + (XX % 5 > 2)), 'in_livewoods', 2.5)                                    # a wood and the grass before it
        T.put(pane & (y >= TOP + 9), 'in_livewoods', 4.0)
        B = Tones()
        glass(B, side)
        on = pane & (B.step >= 0)
        for i, n in enumerate(B.names):
            T.put(on & (B.name == i), n, B.step)


# ---- the cardinal, drawn facing left; the tip of the bill is the first column
RED = 'in_cardinalred'
FEATHER = {'r': (RED, 4.6), 'R': (RED, 5.6), 'd': (RED, 3.4), 'D': (RED, 2.4), 'k': ('in_hair', .2), 'o': ('in_tangerine', 7.0), 'e': ('in_hair', .2), 'l': ('in_darkwood', 3.0)}
PALE = {**FEATHER, 'r': (RED, 6.0), 'R': (RED, 7.0), 'd': (RED, 4.8), 'D': (RED, 4.0), 'k': ('in_hair', 1.4), 'e': ('in_hair', 1.4)}
VIEW = {'perch': ['....r.....', '...rr.....', '..rrer....', 'ookrrr....', '.okRrr....', '..kRrdd...', '..RRrddd..', '...RrrDd..', '...l.l.DD.'],
        'puff': ['....r.....', '...rrr....', '..rrerr...', 'ookrrrr...', '.okRrrdd..', '.RkRrrddd.', '.RRRRrddd.', '..RRRrrDDd', '...l.l..DD'],
        'up': ['.......dd.', '......ddd.', '...r.dddd.', '..rr.ddd..', '..rrerdd..', 'ookrrrdd..', '.okRrrr...', '..kRRrrr..', '..RRRrrdd.', '...RRr..DD'],
        'down': ['....r.....', '...rr.....', '..rrer....', 'ookrrrr...', '.okRrrrr..', '..kRdddrr.', '..RRddddrD', '...RRdddd.', '......ddd.', '.......d..'],
        'dart': ['.......ddd', '.....ddddd', '....dddd..', '..rrrdd...', '..rrerrr..', 'ookrrrrrr.', '.okRRRrrdD', '..kRRrr..D'],
        'peer': ['....rr....', '...rr.....', '..rrer....', 'ookrrrr...', '.okRrrrd..', '..kRrrrdd.', '...RRrrddd', '....RrrDDd', '....l.l..D'],
        'proud': ['.....r....', '....rrr...', 'oorrerr...', '.okrrrr...', '..kRrrr...', '.RRRrrdd..', 'RRRRrrddd.', '.RRRrrDDd.', '...l.l..DD'],
        'sing': ['oo...r....', '.oorrr....', '..krerr...', 'ookrrrr...', '..kRrrr...', '.RRRrrdd..', 'RRRRrrddd.', '.RRRrrDDd.', '...l.l..DD'],
        'turn': ['....r.....', '...rr.....', '..rrer....', 'ookrrr....', '.okRrr....', '..kRrrdd..', '.RRRrrddd.', '..RRrrDDd.', '...l.l..D.'],
        'cross': ['..rrrr....', 'oorerrrr..', '..krrr....', 'ookRrrd...', '.RRRrrddd.', '.RRRrrdddd', '..RRrrDDdd', '...l.l...D']}


def bird(T, p, art):
    view, x, foot, way = at_pose(BIRD, p)
    rows = VIEW[view]
    T.sprite(rows, x if way == 'l' else x - 9, foot - UP[art], FEATHER, way == 'r')


def other(p, art):
    """What the glass of each mirror shows: the same view, turned round, as far behind the glass as the bird stands before it."""
    view, x, foot, way = at_pose(BIRD, p)

    def glass(B, side):
        if side == 'l' and way == 'l' and foot > 44:
            far = x - (LEFT + 10)
            B.sprite(VIEW[view], LEFT + 8 - far // 2 - 9 + 1, foot - UP[art], PALE, True)
        if side == 'r' and way == 'r' and p >= 22:
            B.sprite(VIEW[view], RIGHT + 1, 49 - UP[art], PALE)
    return glass


# ---- the farmer, drawn facing right, 19 rows with the hat
MAN = {'c': ('in_straw', 5.6), 'C': ('in_straw', 6.6), 'b': ('in_darkwood', 2.0), 'B': ('in_straw', 4.6), 'h': ('in_hair', 6.0), 's': ('in_skinolive', 5.0), 'z': ('in_skinolive', 4.2), 'n': ('in_skinolive', 5.4), 'e': ('in_hair', .4),
       'm': ('in_skinolive', 4.5), 'g': ('in_mosswool', 4.6), 'G': ('in_mosswool', 3.8), 'L': ('in_mosswool', 5.0), 't': ('in_denim', 1.6), 'T': ('in_denim', 2.4), 'k': ('in_darkwood', 1.4)}
HEAD = ['..CCCc...', '..bbbb...', 'BBBBBBBB.', '.hhses...', '.hzsssn..', '..ssss...', '..ssms...', '..ssss...']
LOOKUP = ['.CCCc....', '.bbbbBB..', 'BBBBBs...', '.hhsesn..', '.hzsss...', '..ssss...', '..ssms...', '..sss....']      # the head back, the hat tipped with it
BODY = ['..gggg...', '.GggggL..', '.GggggL..', '.GggggL..', '.GggggL..', '.GgggL...']
LEGS = {'stand': ['..tTTT...', '..tTTT...', '..tt.TT..', '..tt.TT..', '..kk.kkk.'], 'toes': ['..tTTT...', '..tTTT...', '..tt.TT..', '..tt.TT..', '..tt.TT..', '...k..kk.'], 'walk': ['..tTTT...', '..tTTTT..', '.ttt.TT..', '.tt...TT.', '.kk...kk.']}
BONE = 3.6


def joint(s, h):
    """The elbow of an arm of two bones of BONE pixels between shoulder and hand; stops the build when the hand is out of reach."""
    dx, dy = h[0] - s[0], h[1] - s[1]
    d = np.hypot(dx, dy)
    if d > 2 * BONE or d < 1:
        raise ValueError(f'hand {h} is {d:.2f} from shoulder {s}, the arm is {2 * BONE}')
    k = np.sqrt(BONE ** 2 - d * d / 4) / d
    return (s[0] + h[0]) / 2 - dy * k, (s[1] + h[1]) / 2 + dx * k


NEAR, FAR = (4.0, 9.6), (5.0, 9.6)
#        near hand, far hand (None: hidden by the body)
REACH = {'carry': ((8.4, 7.0), None), 'lift': ((8.4, 7.2), (11.0, 7.2)), 'pull': ((8.4, 5.2), (10.4, 5.2)), 'on': ((8.2, 4.2), (8.4, 7.2)), 'think': ((6.4, 8.3), None), 'up': ((6.4, 8.3), None)}


def limb(T, s, h, put, step):
    e = joint(s, h)
    for a, b, tone in ((s, e, step), (e, h, step + .4)):
        for t in np.linspace(0, 1, 9):
            for k in (0, 1):
                put(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + k, 'in_mosswool', tone)
    for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):
        put(h[0] + i, h[1] + j, 'in_skinolive', (5.4 if j == 0 else 4.8) - (step < 4))      # the far hand in shade


# one sock of heather wool: long and narrow in the hand, stretched on the mirror; its foot points to the truck
WOOL = {'w': ('in_barewoods', 6.0), 'u': ('in_barewoods', 6.5), 'v': ('in_barewoods', 5.0), 'x': ('in_barewoods', 7.5), 'y': ('in_straw', 3.5)}
INHAND = ['wuw..', 'w....', 'w....', 'yyy..', 'wwv..', 'yyy..', 'wwv..', 'wwv..', 'xwwv.', 'xwwwx', '.wwxx']


def farmer(T, p, art):
    at = at_pose(HIM, p)
    if at is None:
        return
    pose, x0, way = at
    foot = 59 - UP[art]
    y0 = foot - 18 - (pose in ('on', 'pull'))

    def put(x, y, name, step):
        x = int(np.floor(x))
        T.dot(x0 + (x if way == 'r' else 8 - x), y0 + int(np.floor(y)), name, step)
    near, far = REACH[pose]
    T.sprite(LEGS['toes' if pose in ('on', 'pull') else 'walk' if x0 != 0 and p % 2 == 0 else 'stand'], x0, foot, MAN, way == 'l')
    if far:
        limb(T, FAR, far, put, 3.4)
    T.sprite(BODY, x0, y0 + 13, MAN, way == 'l')
    if pose == 'up':                                           # looking up at the roof: the head back and higher, a neck shows
        for k in (3, 4):
            put(k, 7, 'in_skinolive', 4.4)
    T.sprite(LOOKUP if pose == 'up' else HEAD, x0, y0 + 7 - (pose == 'up'), MAN, way == 'l')
    limb(T, NEAR, near, put, 5.8)
    if pose == 'carry':
        for j, row in enumerate(INHAND):
            for i, ch in enumerate(row):
                if ch in WOOL:
                    put(near[0] - 1 + i, near[1] - 1 + j, *WOOL[ch])


def sock(T, p, art):
    """The sock over the left mirror: pulled up from below, cuff first, the foot hangs."""
    at = at_pose(SOCK, p)
    if at is None:
        return
    T.sprite(SOCKS[at], LEFT, {'low': 58, 'half': 57, 'on': 54}[at] - UP[art], WOOL)


CUFF, STRIPE, LEG = 'wuwuwuwuwuw...', 'yyyyyyyyyyy...', ('wwwuwwwwwvv...', 'wuwwwwuwwvv...')
SOCKS = {'low': [CUFF, CUFF, STRIPE, '.wwwwwwwwv....', '..yyyyyyy.....', '...wwwwv......', '...wwwwv......', '...wwwwv......', '...xwwwvx.....', '...xxwwwxx....', '....vvvxx.....'],
         'half': [CUFF, CUFF, STRIPE, LEG[0], STRIPE, LEG[1], '.wwwwwwwvv....', '..wwwwwwv.....', '..wwwwwwv.....', '..xwwwwwwv....', '..xxwwwwwxx...', '..xxwwwwwxxx..', '...xvvvvvxx...'],
         'on': [CUFF, CUFF, STRIPE, LEG[0], STRIPE, *LEG * 3, 'xwwwuwwwwwv...', 'xxwwwwwuwwwwx.', 'xxxwwwwwwwwxxx', '.xxwwwwwwwwxxx', '..xvvvvvvvvxx.']}


def scene(p, art):
    p = p % BEATS
    T = Tones()
    sky(T, art)
    field(T, art)
    truck(T, art)
    mirrors(T, art, other(p, art))
    sock(T, p, art)
    farmer(T, p, art)
    bird(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the bird and its rival')


if __name__ == '__main__':
    skies = {'slate over gold': [(y, pk.shade('in_goldevening', s)) for y, s in ((0, 0), (24, .9))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
