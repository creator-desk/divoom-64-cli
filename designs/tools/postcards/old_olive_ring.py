"""old-olive-ring: one of the Greece series, held for 8 June 2029. Children stretch hand in hand round the trunk of a very old olive tree on Crete and are one arm short, until a hand in a striped sleeve comes out of the hollow in the trunk and closes the ring. For a 64x64 LED panel.

The picture. A soft morning in an olive grove. In the middle stands a huge twisted trunk of silver grey ropes of wood, spreading into roots, with one tall dark hollow a little to the right of its middle, and a round crown of small silver green leaves over it with pale specks of blossom. Six children lean round its foot. In front, on the left, one with black curls in a yellow shirt; on the right the smallest, with a brown bob and a blue shirt. At the sides a fair plait and a pink shirt, red hair and a green shirt. Behind the trunk a blue cap and a teal shirt, short black hair and a violet shirt, of whom the head and a shoulder show. With the one in the hollow, brown hair and a shirt striped in orange and white, they are seven.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The two in front stretch toward each other, a free arm out straight and the whole chain leaning with them; they lean back and try once more, and five columns stay between the two hands. They stand up. The child in yellow turns round and looks up at the trunk, then the smallest looks into the hollow. Fingers appear on its edge. A hand in a striped sleeve waves to the left and to the right, twice; both in front hop. The hand goes down, and only fingers are left on the edge. Then a laughing child stands in the hollow with both arms out, one to each side, and takes the two hands that were too far apart. The ring is closed, and a pull goes through it: all seven swing to one side, to the other and back.

How the loop closes. The hands let go and the child is gone but for the fingers on the edge; a hand waves once more, then fingers again, then nothing. The one in yellow looks into the hollow, where nobody is to be seen; then the two in front turn to each other and stretch out their arms, and are one arm short again. Whoever is in the tree has not come out, so nothing has to be put back. Each falling flower drops one row in a pose and has made its way once when the loop ends.

The face. The crown comes down low and stands in deep shade behind the light text pair, lit only at its rim. Nothing moves beside the clock: the flowers begin to fall below row 28. The art version has the whole crown in the light with sky round it. The children, the trunk and the story are the same in both.

Facts, each from a page or a paper that was read. A guide to Crete gives an olive tree there a trunk of 4.2 m across and 10.6 m round at 0.8 m above the ground, and 4.5 m across at the base, and names another with a huge hole in it. An article in Frontiers in Plant Science: the oldest wood in the middle of an olive trunk usually rots away, so the age of such a tree cannot be read from its rings; ages of hundreds and even thousands of years are often assumed, the girth is no reliable measure, and radiocarbon seldom finds wood older than 300 years. A paper in Climatic Change on olives on Crete: they flower on average between the first and the last days of May at sites 45 to 624 m above the sea. The flora pages of the University of Oldenburg: flowers in May and June, small, yellowish white, with four petals; leaves dark green above and silver grey beneath. A study of children of 8 to 18 years, published by Cambridge: the span of the arms is a few centimetres less than the height.

Not found in a source of that kind: that children measure an old tree with their arms on Crete. It is what children do with a big tree.

Sizes. 11 px to the metre. The children are 15 px or about 1.35 m, the smallest 14, with heads a third larger than life so that the faces are seen. The trunk is 28 px or 2.5 m across at the height of 0.8 m, which makes it about 8 m round, and about 40 px or 3.6 m at the roots: smaller than the tree of the guide. Children of that height reach about 1.25 m from hand to hand, so six of them make 7.5 m and are short of it by half a metre, which is the five columns of the gap.

Where it departs from them. The crown is rounder and closer than that of an old olive tree. The eighth of June is late for the flowers, as in a grove high in the hills. A hand is two rows high, larger than life, so that the joints are seen. It is no particular tree, and no sign, fence, wall or building stands near it.

Set here: `path`, which lays an arm of a fixed number of pixels from shoulder to hand and can start downward, so that it slants; `HOLD`, a bent arm for whoever stands behind; `joint`, which finds where the hands of two neighbours meet side by side. `path` and `joint` stop the build when an arm does not reach, except the two that are meant not to.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'old-olive-ring'
FRAMES, SPEED = 48, 200
META = {"title": "Older than Everybody", "category": "nature",
        "description": "An old olive tree on Crete, early in June. Six children stretch hand in hand round its trunk and are one arm short. "
                       "Then somebody waves a striped sleeve from the hollow inside the tree, takes the last two hands, and the ring is closed. "
                       "#greece #crete #olivetree #children #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'gr_dryearth': pk.make_ramp(['#4A3830', '#846C50', '#B69C72', '#DAC698', '#F0E4C0', '#FFFBE8']),
    'gr_peony': pk.make_ramp(['#5A1E48', '#A43C70', '#E0709C', '#F6A8C0', '#FCD8DE', '#FFFAF6']),
    'gr_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'gr_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'gr_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'gr_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'gr_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'gr_viaduct': pk.make_ramp(['#3E4656', '#6A7078', '#9A9C9A', '#C6C4B8', '#E8E4D4', '#FEFCF2']),
    'gr_hollowrock': pk.make_ramp(['#12141C', '#28282E', '#484442', '#766A5A', '#B2A284', '#EEE2C2']),
    'gr_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'gr_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'gr_rainlight': pk.make_ramp(['#263A40', '#48625F', '#7A928A', '#AABCAE', '#D4DECC', '#F6F8E8']),
    'gr_violetshade': pk.make_ramp(['#1E1A40', '#383264', '#5A5088', '#8274A8', '#B0A0C4', '#DED2DE']),
    'gr_morning': pk.make_ramp(['#5480B0', '#84AACC', '#B2CAD8', '#DADCD2', '#F8E6C6', '#FFF6E0']),
    'gr_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'gr_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'gr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'gr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'gr_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'gr_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'gr_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'gr_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'gr_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('gr_hollowrock', 'gr_rainlight', 'gr_morning')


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


# ---- the story, pose by pose (32 poses). Two beside the gap, two at the sides, two behind the trunk
#      how far the two on the left lean toward the gap, the one beside it and the one at the side; the two on the right the other way
LEAN = {0: 2, 2: 1, 3: 2, 5: 1, 6: 0, 17: 1, 27: 0, 30: 1, 31: 2}
#      the pull that swings the whole closed ring to one side and back
SWAY = {0: 0, 20: 1, 21: 0, 22: -1, 23: 0, 24: 1, 25: 0}
#      the free hand of each of the two, from the shoulder
FREE = {0: (4, 0), 5: (3, 1), 6: (1, 3), 16: (3, 1), 17: (4, 0), 26: (3, 1), 27: (1, 3), 30: (3, 1), 31: (4, 0)}
#      where each of the two beside the gap looks: 'in' to the gap, 'out' to the neighbour, 'back' into the hollow
LOOKS = {0: ('in', 'in'), 6: ('back', 'in'), 8: ('in', 'back'), 10: ('in', 'in'), 28: ('in', 'back'), 29: ('back', 'in'), 30: ('in', 'in')}
SIDES = {0: ('in', 'in'), 28: ('out', 'in'), 29: ('in', 'in')}
#      which way the one in the hollow laughs: 1 to our right
TURN = {0: 1, 20: 0, 23: 1}
#      hops of the two: rows off the ground
HOP = {0: (0, 0), 11: (0, 1), 12: (1, 0), 13: (0, 0)}
#      the hands from the hollow
HANDS = {0: None, 9: 'fingers', 10: 'left', 11: 'right', 12: 'left', 13: 'right', 14: 'fingers', 16: 'take', 26: 'fingers', 27: 'left', 28: 'fingers', 29: None}


# ---- the tree
BARK = 'gr_viaduct'
LEAF = 'gr_rainlight'
#        row: left and right edge of the trunk
EDGE = ((20, 22.0, 41.0), (27, 21.5, 41.5), (34, 20.5, 42.0), (41, 20.5, 42.5), (47, 19.0, 44.0), (51, 15.5, 47.5), (54, 13.0, 51.0), (57, 10.5, 53.5))
ROWS, LEFT, RIGHT = (np.array([e[i] for e in EDGE]) for i in range(3))
#        the hollow, row by row from the top: first and last column
HOLE = {38: (34, 35), 39: (32, 36), 40: (31, 36), 41: (30, 36), 42: (29, 36), 43: (29, 36), 44: (29, 36), 45: (29, 36), 46: (28, 36), 47: (28, 37), 48: (28, 37), 49: (28, 37), 50: (28, 37), 51: (28, 37), 52: (28, 37), 53: (27, 37), 54: (27, 37), 55: (28, 37), 56: (29, 35)}
HOLLOW = np.zeros((N, N), bool)
for _y, (_a, _b) in HOLE.items():
    HOLLOW[_y, _a:_b + 1] = True
#        how far down the roots reach, column by column from the left foot to the right
ROOTS = dict(zip(range(10, 55), (55, 56, 56, 57, 57, 57, 56, 55, 55, 56, 57, 58, 58, 58, 57, 57, 56, 56, 56, 56, 56, 56, 56, 56, 56, 56, 56, 56, 57, 58, 58, 58, 57, 56, 56, 57, 58, 58, 57, 56, 56, 57, 57, 56, 55)))


def trunk(T, art):
    a, b = np.interp(YY, ROWS, LEFT), np.interp(YY, ROWS, RIGHT)
    foot = np.vectorize(lambda x: ROOTS.get(int(x), 0))(XX)
    on = (XX + .5 >= a) & (XX + .5 <= b) & (YY >= 18) & (YY <= foot)
    u = np.clip((XX + .5 - a) / (b - a), 0, 1)
    # ropes of wood: they wind round the trunk, wider in the middle, and wobble
    w = np.arcsin(np.clip(2 * u - 1, -1, 1)) / np.pi + .5
    f = w * 6.2 + (YY - 57) * .085 + .55 * vn(XX, YY, 9, 3)
    t, k = f - np.floor(f), np.floor(f)
    s = np.select([t < .16, t < .5, t < .8], [1.2, 4.6, 3.7], 2.7)
    s = s + 1.0 * (_hash(k, 2, 5) - .5) + .5 * (vn(XX * 1.4, YY * .5, 2, 8) > .62)
    s = s + np.interp(u, (0, .25, .6, 1), (.3, .6, -.1, -1.1)) - (.8 if art else 1.2) * (YY < 31) - .6 * (YY < 28)
    T.put(on, BARK, whole(np.clip(s, .8, 6), 2))
    rim = (np.roll(HOLLOW, 1, 1) | np.roll(HOLLOW, -1, 1) | np.roll(HOLLOW, 1, 0) | np.roll(HOLLOW, -1, 0)) & ~HOLLOW & on
    T.put(rim, BARK, np.where(XX < 32, 5.4, 4.2))
    T.put(HOLLOW & on, 'gr_hollowrock', whole(np.interp(YY, (38, 46, 56), (.2, .5, 1.4)), 2))


ROUND = ((32, 8, 13, 7.5), (19, 10, 11, 7), (46, 10, 11, 7), (8, 16, 8.5, 6.5), (56, 16, 8.5, 6.5), (24, 18, 9, 5), (41, 18, 9, 5), (14, 23, 9, 5), (50, 23, 9, 5), (32, 22, 8, 4), (22, 25, 7, 3.4), (43, 25, 7, 3.4))
NEAR = ((3, 5, 9, 8), (61, 5, 9, 8), (2, 17, 8, 7), (62, 17, 8, 7), (32, 6, 26, 24), (13, 21, 12, 8), (51, 21, 12, 8), (6, 26, 8, 5), (58, 26, 8, 5), (18, 28, 8, 4), (46, 28, 8, 4), (32, 27, 9, 4))


def crown(T, art):
    """Leaves in round masses, each a cloud of small dots, lit from the upper left."""
    on = np.zeros((N, N), bool)
    s = np.zeros((N, N))
    for i, (cx, cy, rx, ry) in enumerate(ROUND if art else NEAR):
        r = np.hypot((XX + .5 - cx) / rx, (YY + .5 - cy) / ry) + .3 * (vn(XX, YY, 2.0, i) - .5)
        m = r < 1
        on |= m
        v = 2.85 - 2.2 * (YY - cy) / ry - .8 * (XX - cx) / rx - 1.2 * r ** 2 + 2.4 * (_hash(XX, YY, 30 + i) - .5)
        s = np.where(m, v, s)
    on |= bool(art) & (np.hypot((XX - 32) / 14, (YY - 15) / 6) < 1)
    s = np.maximum(s, 1.0)
    bloom = on & (_hash(XX, YY, 71) > .972) & (s > 3)
    if not art:                                           # deep shade behind the clock: the same leaves, almost without light, brighter outward
        d = np.clip((np.hypot((XX - 31.5) / 27, np.maximum(YY - 8, 0) / 22) - .84) / .34, 0, 1)
        d = np.maximum(d, np.clip((YY - 25) / 5, 0, 1)) + .5 * (vn(XX, YY, 3, 44) - .5) * ((XX < 9) | (XX > 54))
        s = s * np.clip(d, 0, 1) + np.clip(1 - d, 0, 1) * (.17 * s - .1)
    s = whole(np.clip(s, .0, 7.0), 2)
    s = np.where(bloom & (bool(art) | (YY > 28) | (XX < 7) | (XX > 57)), 8.5, s)
    for _ in range(4):                                    # no five dots of a leaf mass stand as a cross: the middle one takes a corner's tone
        five = np.stack([np.roll(s, d, (0, 1)) for d in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))])
        four = np.stack([np.roll(s, d, (0, 1)) for d in ((1, 1), (1, -1), (-1, 1), (-1, -1))])
        s = np.where((five.min(0) > four.max(0)) | (five.max(0) < four.min(0)), four[0], s)
    T.put(on, LEAF, s)


def ground(T, art):
    T.put(YY < 52, 'gr_morning', whole(np.interp(YY, (0, 26, 40, 50), (1.8, 2.6, 4.2, 5.4) if art else (3.0, 4.0, 5.4, 6.4)), 2))
    far = YY > 36 + 3 * np.sin(XX * .11 + 1) - 2 * vn(XX, YY * 0, 5, 2)
    T.put(far & (YY < 52), LEAF, 4.5)
    near = YY > 41 + 2 * np.sin(XX * .3) - 3 * vn(XX, YY * 0, 4, 7)
    T.put(near & (YY < 52), LEAF, whole(3.0 + 1.0 * (vn(XX, YY, 2, 9) - .5), 2))
    T.put(YY >= 50, 'gr_dryearth', whole((4.0 if art else 4.6) + 1.2 * (vn(XX * .6, YY * 1.6, 2, 12) - .5) - (YY < 52) * .6, 2))


#        falling flowers: column, row at pose 0, the last row before it is behind somebody or on the pale foot of the trunk; a row a pose, so that each is back after one loop
FALLING = ((2, 40, 60), (10, 56, 38), (24, 33, 45), (40, 49, 46), (54, 30, 38), (61, 51, 60))
LAIN = (3, 61), (12, 62), (31, 60), (36, 62), (51, 62), (61, 57)


def flowers(T, p, art):
    for x, y in LAIN:
        T.dot(x, y, 'gr_cloth_white', 6.4)
    for i, (x, y, end) in enumerate(FALLING):
        r = 29 + (y - 29 + p) % BEATS
        if r <= end:
            T.dot(x + round(.8 * np.sin((r + 3 * i) * .7)), r, 'gr_cloth_white', 8.4)


# ---- the children. A child's grid: x is the left column of a body four wide, foot the row the shoes stand on
def kid(skin, step, shirt, tone, trousers, head, **more):
    return {**dict(s=(skin, step), S=(skin, step - .8), n=(skin, step), e=('gr_hair', .2), o=(shirt, tone), O=(shirt, tone - 1.3), k=('gr_hair', 1.6), t=trousers, head=head, arm=5, body=4, leg=2), **more}


KIDS = {
    'curls': kid('gr_skincoffee', 4.9, 'gr_cloth_yellow', 6.2, ('gr_denim', 4), ['.hhhhh.', 'hhhhhh.', 'hhhsss.', 'hhsses.', '.hssssn', '.sssss.', '..SS...'], h=('gr_hair', .5), k=('gr_cloth_teal', 3)),
    'bob': kid('gr_skinolive', 5.2, 'gr_boatblue', 4.4, ('gr_dog', 3), ['.hhhh..', 'hhhhhh.', 'hhssss.', 'hhsses.', 'hhssssn', 'hhssss.', '..SS...'], h=('gr_hair', 3.2), body=3, arm=4),
    'plait': kid('gr_skinlight', 5.6, 'gr_peony', 4.0, ('gr_denim', 3), ['.hhhh..', 'hhhhhh.', 'hhssss.', 'hssses.', 'hhssssn', 'h.ssss.', 'h.SS...'], h=('gr_straw', 6)),
    'red': kid('gr_skinlight', 5.8, 'gr_paint_green', 5.0, ('gr_denim', 2.4), ['.hhhhh.', 'hhhhhh.', 'hhssss.', 'hssses.', '.sssssn', '.sssss.', '..SS...'], h=('gr_ginger', 4.2)),
    'cap': kid('gr_skinchestnut', 5.0, 'gr_cloth_teal', 5.0, None, ['.cccc..', 'ccccccc', 'hhssss.', 'hssses.', '.sssssn', '.sssss.', '..SS...'], h=('gr_hair', .8), c=('gr_boatblue', 3.4)),
    'short': kid('gr_skinwheat', 5.2, 'gr_violetshade', 5.0, None, ['.hhhh..', 'hhhhhh.', 'hhhsss.', 'hssses.', '.sssssn', '.sssss.', '..SS...'], h=('gr_hair', 1.0)),
}
AWAY = ['.hhhh..', 'hhhhhh.', 'hhhhhh.', 'hhhhhh.', 'hhhhhh.', '.hhhh..', '..SS...']


def path(a, c, n, steep=False):
    """The n pixels of an arm from shoulder a to hand c, each sharing an edge with the next; what is too long for the way hangs down at the elbow."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    spare = n - 1 - abs(dx) - abs(dy)
    if spare < 0 or spare % 2:
        raise ValueError(f'an arm of {n} pixels does not end at {c} from {a}')
    sx, sy = (1 if dx > 0 else -1), (1 if dy > 0 else -1)
    if spare:
        half = abs(dx) // 2
        down, up = spare // 2 + max(dy, 0), spare // 2 + max(-dy, 0)
        steps = [(sx, 0)] * min(1, half) + [(0, 1)] * down + [(sx, 0)] * (abs(dx) - min(1, half)) + [(0, -1)] * up
    else:
        steps, x, y = [], 0, 0
        while (x, y) != (abs(dx), abs(dy)):
            if y == abs(dy) or (not (steep and y == 0) and x < abs(dx) and (2 * x + 1) * abs(dy) <= (2 * y + 1) * abs(dx)):
                x += 1
                steps.append((sx, 0))
            else:
                y += 1
                steps.append((0, sy))
    out = [a]
    for i, j in steps:
        out.append((out[-1][0] + i, out[-1][1] + j))
    return out


def joint(a, b, n, m, least=0):
    """Where the hands of two neighbours meet, a the shoulder on the left and b the one on the right: side by side, edge to edge, as low and as midway as both arms allow, not above row `least`."""
    best = None
    for x in range(a[0], b[0]):
        for y in range(max(least, min(a[1], b[1]) - 3), max(a[1], b[1]) + 5):
            for d in (0, -1, 1):
                p, q = n - 1 - abs(x - a[0]) - abs(y - a[1]), m - 1 - abs(x + 1 - b[0]) - abs(y + d - b[1])
                if min(p, q) >= 0 and p % 2 == q % 2 == 0:
                    v = (p + q + abs(2 * x + 1 - a[0] - b[0]) - .6 * y + .5 * abs(d), x, y, d)
                    best = min(best or v, v)
    if best is None:
        raise ValueError(f'two hands do not meet between {a} and {b}')
    _, x, y, d = best
    return (x, y), (x + 1, y + d)


def shoulder(who, x, foot, lean, side):
    c = KIDS[who]
    top = foot - c['leg'] - 1 - c['body']
    return (x + lean - 1, top) if side == 'l' else (x + lean + 4, top)


def child(T, who, x, foot, lean, look, hop=0):
    """A child without the arms: legs stay, the body leans by `lean` columns, the head looks 'l', 'r' or 'b' (away from us: hair only)."""
    c = KIDS[who]
    b, g = c['body'], c['leg']
    foot -= hop
    top = foot - g - 1 - b                                # the row of the shorts is foot - g - 1
    for i in (0, 3):
        for j in range(g):
            T.dot(x + i, foot - 1 - j, *c['s' if i == 0 else 'S'])
        T.dot(x + i, foot, *c['k'])
    for i in range(4 if c['t'] else 0):                   # none for the two behind the trunk: a neighbour stands before it
        T.dot(x + i, foot - g - 1, *c['t'])
    for j in range(b):
        d = round(lean * (1 - j / b))
        for i in range(4):
            T.dot(x + i + d, top + j, *c['O' if i == 3 else 'o'])
    rows = [r if look != 'l' else r[::-1] for r in (AWAY if look == 'b' else c['head'])]
    T.sprite(rows, x + lean - 1 - (look == 'l'), top - 1, c)


def arm(T, who, way, far=False, tip=1):
    """Two pixels of sleeve, two of forearm, and a hand two rows high; `tip` says on which side of the last pixel the hand goes on: 1 below, -1 above."""
    k = KIDS[who]
    for i, q in enumerate(way):
        T.dot(*q, *k[('O' if far else 'o') if i < 2 else ('S' if far else 's')])
    T.dot(way[-1][0], way[-1][1] + tip, *k['S' if far else 's'])


#        the hands held behind: from the far shoulder of the one at the side; that arm, and the arm of the one behind the trunk, with the elbow away from the first
REACH = (0, 0), (1, 0), (2, 0), (2, -1), (3, -1)
HOLD = (4, -5), (5, -5), (5, -4), (5, -3), (4, -3)


STRIPE = {'w': ('gr_cloth_white', 7.6), 'o': ('gr_tangerine', 4.0), 's': ('gr_skinlight', 5.2), 'S': ('gr_skinlight', 4.4), 'n': ('gr_skinlight', 5.2), 'h': ('gr_hair', 4.8), 'e': ('gr_skinlight', 1.2), 't': ('gr_denim', .7)}
#        the arms from the hollow, three stripes of two rows and a hand: rows and upper left corner
UP = 's.s..', 's.s.s', '.sss.', '.oo..', '.oo..', '..ww.', '..ww.', '...oo', '...oo'
SLEEVES = {'fingers': ((('ss', 'ss', 'ss'), 36, 45, 0),), 'left': ((UP, 30, 43, 0),), 'right': ((UP, 32, 42, 1),)}
LAUGH = ['.hhhh..', 'hhhhhh.', 'hhssss.', 'hssses.', '.sssssn', '.sssss.', '..SS...']
#        shoulders, body and both arms down, the dark between them; a stripe on a sleeve is a row lower than on the chest, and the legs are lost in the dark
OUT = ['...oooo...', '..oooooo..', '.o.wwww.o.', '.w.oooo.w.', 'oo.oooo.oo', 'oo.wwww.oo', 'ww.oooo.ww', 'sss.tt.sss', 'ss..tt..ss']


def hollow_hands(T, how, by, right):
    if how == 'take':
        T.sprite(OUT, 28 + by, 55, STRIPE)
        T.sprite(LAUGH, (30 if right else 29) + by, 46, STRIPE, flip=not right)
        return
    for rows, x, y, flip in SLEEVES[how]:
        T.sprite(rows, x, y + len(rows) - 1, STRIPE, flip=bool(flip))


#        who, column, row of the shoes; the left three from the gap round to the back, then the right three
RING = (('curls', 19, 62), ('plait', 8, 61), ('cap', 14, 55)), (('bob', 41, 62), ('red', 52, 61), ('short', 46, 55))


def scene(p, art):
    p = p % BEATS
    T = Tones()
    ground(T, art)
    lean, hop, how, sway = at_pose(LEAN, p), at_pose(HOP, p), at_pose(HANDS, p), at_pose(SWAY, p)
    looks = at_pose(LOOKS, p), at_pose(SIDES, p)
    #        whoever is behind the trunk leans a column further out than the neighbour whose hand they hold
    lean = [[sway + lean, sway + lean, sway + lean - 1], [sway - lean, sway - lean, sway - lean + 1]]
    closed = how == 'take' and p > 16
    for side in (0, 1):
        who, x, foot = RING[side][2]
        child(T, who, x, foot, lean[side][2], 'rl'[1 - side])
    trunk(T, art)
    crown(T, art)
    flowers(T, p, art)
    if how:
        hollow_hands(T, how, sway, at_pose(TURN, p))
    for side in (0, 1):
        s = -1 if side else 1
        inner, outer = 'rl' if s > 0 else 'lr'
        look = {'in': inner, 'out': outer, 'back': 'b'}
        (a, ax, af), (b, bx, bf), (c, cx, cf) = RING[side]
        la, lb, lc = lean[side]
        hands = (lambda P, Q, n, m, y=0: joint(P, Q, n, m, y)) if s > 0 else (lambda P, Q, n, m, y=0: joint(Q, P, m, n, y)[::-1])
        # the far hands: the one at the side holds the one behind the trunk
        A = shoulder(b, bx, bf, lb, inner)
        arm(T, c, [(A[0] + s * i, A[1] + j) for i, j in HOLD], True)
        far = [(A[0] + s * i, A[1] + j) for i, j in REACH]
        child(T, b, bx, bf, lb, look[looks[1][side]])
        arm(T, b, far, True, -1)
        child(T, a, ax, af, la, look[looks[0][side]], hop[side])
        n = KIDS[a]['arm']
        A, B = (A[0], A[1] + 1), shoulder(a, ax, af - hop[side], la, outer)
        h = hands(A, B, 5, n)
        T.dot(A[0] - s, A[1] + 1, *KIDS[b]['oO'[s > 0]])            # the armpit, when the body leans
        arm(T, b, path(A, h[0], 5, True))
        arm(T, a, path(B, h[1], n))
        g = shoulder(a, ax, af - hop[side], la, inner)
        dx, dy = at_pose(FREE, p)
        if n == 4:
            dx, dy = (dx - 1, dy) if dx > 1 else (dx, dy - 1)
        end = g[0] + s * dx, g[1] + dy
        arm(T, a, path(g, end, n))
        if closed:
            own = {end, (end[0], end[1] + 1)}
            block = {(28 + sway + i, 47 + j) for j, r in enumerate(OUT) for i, c in enumerate(r) if c == 's' and i // 5 == side} - own      # the hand from the hollow
            if min(abs(u - x) + abs(v - y) for x, y in block for u, v in own) != 1:
                raise ValueError(f'pose {p}: the hand at {end} does not touch the one from the hollow')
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'older than everybody')


if __name__ == '__main__':
    skies = {'the shade of the crown': [(y, pk.shade(LEAF, s)) for y, s in ((0, 0), (24, .6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
