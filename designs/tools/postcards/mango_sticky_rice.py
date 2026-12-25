"""mango-sticky-rice: at a night cart the peel comes off a ripe mango in one long curl and the whole queue bends down after it; Mango and Sticky Rice, for the Thailand series, 15 April 2028, on a 64x64 LED panel.

The picture. One bulb hangs from the hem of a small cart's roof and makes a pool of warm light in a dark blue night. Behind the cart stands the cook, black hair under a pink headscarf, violet sleeves, a white apron, beside a heap of golden mangoes. On the board in front, larger than anything else, lies a blue plate. At the end of the cart three faces of unlike height look at it from the side: an older man in green, a teenager in grey, a child in red with one hand on the edge.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The cook draws a peeler along a mango and the peel hangs down over the plate, longer and longer, orange outside and pale inside. The queue goes down after its lower end, first the child, then the teenager, then the man, and holds its breath. The curl does not break. It is held up for everybody to see and dropped behind the board. Then come five long golden slices, two spoons of warm rice, and a slow thread of coconut cream, which bends the queue once more; a few crisp yellow beans on one shoulder. The plate slides past two hopeful faces to the smallest one, who empties it in three spoonfuls, while the other two nod along with the spoon.

How the loop closes. Two are still waiting and the plate is empty, so the cook draws it back, takes the top mango from the heap and holds it over the plate, as in frame 0. The heap gets its top back in between: after the slicing the left hand brings a new mango from under the cart and lays it in the dip between two others.

The face. Clock and date stand on the plain night sky in the light text pair. Roof, bulb and everything that moves lie below row 25, the light of the bulb below row 27. The art version stands nine rows higher and shows the thickness of the roof, two dark gables across the street, the wheel, and feet on the ground.

Facts, from pages that were read unless it says otherwise. Wikipedia on mango sticky rice: the rice is scooped onto a plate, mango slices are laid on top or to the side, coconut milk is drizzled over it and crispy yellow mung beans are strewn on; Nam Dok Mai and Ok Rong are the usual kinds; in Thailand it is eaten most in April and May, the peak of the season. Wikipedia on Nam Dok Mai: an elongated fruit with a prominent beak. A nursery's page on the same kind, guacalina.com: 6 to 7 inches long, tapering to a point, golden yellow when ripe, now and then with a reddish blush. Sellers' listings, seen in search results only: small steel vending carts are 1.2 to 1.9 m long and 0.7 to 0.9 m deep.

Sizes. Heads are 8 to 9 px high, so by the heads there are some 38 px to the metre, while the bodies are shortened: the cook shows 19 px above the board, the man is 38 px, the teenager 33 and the child 25. By the measure of the heads a mango of 0.17 m comes to 6 px; in the hand it is drawn 8 px long and 6 high, held aslant, and in the heap the fruits lie level, 7 or 8 px long and 5 high. A plate of 0.25 m comes to 10 px and is drawn 27 px wide, two and a half times life size, because the dish is what the picture is about. The board is 43 px, cut by the left edge.

Where it departs from them. One mango gives two thick sides and more slices than five. Nobody empties such a plate in three spoonfuls. A peel in one piece from end to end is the cook's showpiece here; we found no page that says it is usual. Cart, clothes and people are our own and copy no real ones, and nothing carries any writing.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mango-sticky-rice'
FRAMES, SPEED = 48, 200
META = {"title": "Mango and Sticky Rice", "category": "everyday",
        "description": "A warm night in Thailand, one bulb over a small cart. The peel comes off a ripe mango in one long curl, longer and longer, and the whole queue bends down after it and holds its breath. Then golden slices, warm rice, a slow thread of coconut cream. The plate slides past two hopeful noses to the smallest one, spoon ready. The cook reaches for the next mango. "
                       "#mango #thailand #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

# the ramps this picture uses
pk.register_ramps({
    'th_karstrock': pk.make_ramp(['#1C2C3C', '#3E5460', '#6C8288', '#A2B0AC', '#D4D8C6', '#F8F4DE']),
    'th_hornblack': pk.make_ramp(['#0C1020', '#262C3C', '#565C68', '#98988E', '#DEDAC2', '#FFFCEC']),
    'th_awninglime': pk.make_ramp(['#184430', '#347434', '#74AC34', '#B6D84E', '#E6F294', '#FCFFDC']),
    'th_awningpink': pk.make_ramp(['#501440', '#9C2064', '#E23E86', '#FF80AC', '#FFBCCA', '#FFF0EC']),
    'th_awningsky': pk.make_ramp(['#143A68', '#1E6C9C', '#3AA4CC', '#84D0DE', '#C6ECE6', '#F4FEF6']),
    'th_bulbnight': pk.make_ramp(['#120E22', '#30203A', '#663A40', '#B4703E', '#F2BA5C', '#FFF2C2']),
    'th_mangoflesh': pk.make_ramp(['#8C3C10', '#D27412', '#F8A420', '#FFC842', '#FFE684', '#FFFAD8']),
    'th_coconutrice': pk.make_ramp(['#5E5468', '#948A92', '#C6BCB2', '#E8E0CE', '#FAF6E6', '#FFFFFA']),
    'th_rainnight': pk.make_ramp(['#0C0E26', '#1E2048', '#403A70', '#7C5E92', '#C68E9E', '#FADCC4']),
    'th_dryfield': pk.make_ramp(['#3E2C32', '#74563E', '#AE8850', '#D8B870', '#F2DDA4', '#FFF8DC']),
    'th_teakshade': pk.make_ramp(['#1C121E', '#40262A', '#6E4236', '#A26C4A', '#D8A876', '#FAE2B6']),
    'th_parasolred': pk.make_ramp(['#4A1428', '#922434', '#D64A3E', '#F6845E', '#FFC09A', '#FFF0DC']),
    'th_parasolteal': pk.make_ramp(['#0E3446', '#146468', '#2C9A8E', '#70C8AE', '#BCE8CC', '#F6FCE8']),
    'th_parasolviolet': pk.make_ramp(['#2A1A50', '#563482', '#8A5CB6', '#BC92D4', '#E2C8E8', '#FCF4F8']),
    'th_showergold': pk.make_ramp(['#5C4418', '#A07C14', '#E4B81C', '#FCDC4A', '#FFF092', '#FFFCDA']),
    'th_noodleboat': pk.make_ramp(['#1A1220', '#422428', '#74402E', '#AE7244', '#E2B274', '#FCEBC0']),
    'th_skinfair': pk.make_ramp(['#38202E', '#744A3C', '#B47C54', '#E0AE7C', '#F8D6AC', '#FFF2DC']),
    'th_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'th_skinbrown': pk.make_ramp(['#26121F', '#54302C', '#8A5436', '#B87E52', '#E0B082', '#FCE4C2']),
    'th_railshine': pk.make_ramp(['#141A30', '#303E5C', '#5C6E8E', '#98A8BC', '#D2DADC', '#FFFCEE']),
    'th_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'th_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
})
# drawn in quarter steps
FINE = ('th_bulbnight', 'th_rainnight')


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


# ---- the plan. All is laid out in the rows of the face, down to row 72; the art version stands UP rows higher and shows the wheel, the ground and more of the night
UP = {True: 9, False: 0}
BOARD, FRONT, GROUND = 48, 60, 68                                             # first rows of the board and of the cart's front; the row the street begins at
LIFT = [0]


def bx(x0, y0, x1, y1):
    """A box in the rows of the face, wherever the version puts it."""
    return box(x0, y0 - LIFT[0], x1, y1 - LIFT[0])


class Sheet(Tones):
    """Tones whose single pixels and sprites are given in the rows of the face."""

    def dot(self, x, y, name, step):
        Tones.dot(self, x, y - LIFT[0], name, step)

    def among(self, name):
        """Where the painting shows this ramp."""
        return self.name == self.index(name)

    def over(self, x, y, name):
        y -= LIFT[0]
        return 0 <= x < N and 0 <= y < N and bool(self.among(name)[int(y), int(x)])


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the night
def night(T, art):
    r = YY + LIFT[0]
    s = np.interp(YY, (0, 12, 25, 34, 44), (.6, 1.1, 1.7, 2.2, 2.4))
    T.put(YY >= 0, 'th_rainnight', whole(s, 4))
    if art:                                                                   # the gables of two houses across the street, a step lighter than the sky, everybody out at the carts
        for x0, x1, eave in ((3, 20, 19), (48, 63, 17)):
            T.put((XX >= x0) & (XX <= x1) & (r <= 48) & (r > eave - np.minimum(XX - x0, x1 - XX) / 2), 'th_rainnight', 2.25)
    # the light of the bulb on the air, in close steps; the roof stops it, and past the roof's end it spreads no higher than the straight line from the bulb over the edge
    d = np.hypot((XX - BULB[0]) / 1.25, r - BULB[1] - 5)
    g = 5.4 - d / 5.2
    T.put((g > 1.4) & (r > 28 - np.clip(XX - 46, 0, 64) * .3) & (art | (r > 27)), 'th_bulbnight', whole(g, 4))


BULB = (38, 32)


def roof(T, art):
    """The cart's small roof: a slack cloth on two posts, its hem lit from below."""
    ramp = 'th_denim'
    T.put(bx(0, 26, 45, 27), ramp, 1.6)
    T.put(bx(0, 28, 46, 28), ramp, whole(np.interp(np.abs(XX - BULB[0]), (0, 34), (4.6, 2.2)), 2))
    T.put(bx(0, 29, 46, 29) & (np.mod(XX, 5) < 3), ramp, whole(np.interp(np.abs(XX - BULB[0]), (0, 34), (3.6, 1.6)), 2))
    if art:
        T.put(bx(0, 24, 43, 25), ramp, 2.4)
        T.put(bx(0, 23, 41, 23), ramp, 3.2)
    T.put(bx(1, 30, 1, BOARD), 'th_noodleboat', 3.4)
    T.put(bx(2, 30, 2, BOARD), 'th_noodleboat', 2.4)


def bulb(T):
    x, y = BULB
    T.put(bx(x, 29, x, 29), 'th_hornblack', 1.0)
    T.put(bx(x, 30, x, 30), 'th_hornblack', 3.0)
    T.sprite(['.b.', 'bcb', 'bcb', 'bcb', '.b.'], x - 1, y + 3, dict(b=('th_bulbnight', 8.6), c=('th_bulbnight', 10)))


# ---- the cart
def cart(T):
    lit = np.interp(np.hypot(XX - 30, (YY + LIFT[0] - 50) * 1.6), (0, 12, 34), (4.4, 4.0, 2.6))
    r = YY + LIFT[0]
    T.put(bx(0, BOARD, 43, FRONT - 1) & (XX <= 41 + (r - BOARD) / 6), 'th_teakshade', whole(lit - .5 * (np.mod(r - BOARD, 4) == 3), 2))
    T.put(bx(0, FRONT, 43, FRONT), 'th_teakshade', 6.0)
    T.put(bx(0, FRONT + 1, 43, 68), 'th_parasolteal', whole(2.6 - .5 * (r > 65) - .5 * (r == FRONT + 1), 2))
    T.put(bx(43, FRONT + 1, 43, 68), 'th_parasolteal', 1.4)
    for x in (13, 28):                                                        # panels of the front
        T.put(bx(x, FRONT + 2, x, 67), 'th_parasolteal', 1.6)


def street(T):
    r = YY + LIFT[0]
    d = np.hypot((XX - 44) / 2.2, r - 70)
    T.put(r >= GROUND - 2, 'th_rainnight', 1.4)
    T.put((r >= GROUND - 2) & (d < 19), 'th_bulbnight', whole(np.clip(4.4 - d / 6, 1.6, 4), 2))
    T.put(bx(0, 69, 42, 70), 'th_rainnight', .6)


def wheel(T):
    r = YY + LIFT[0]
    d = np.hypot(XX - 9.5, r - 67.5)
    T.put((d < 6.2) & (r < 73), 'th_hornblack', .8)
    T.put(d < 4.4, 'th_hornblack', 3.6)
    T.put(d < 1.2, 'th_hornblack', 1.6)


# ---- the mangoes. y skin, Y light along the upper edge, o the darker underside, r the blush
MANGO = ['.YYY....', 'yYYyY...', 'yyyyyY..', 'yyyyyyY.', '.oyyyyyo', '...oooo.']    # in the hand: an egg held aslant, its round end up at the left, falling away to a point at the lower right


def mango(T, x, foot, skin=99):
    """The mango in the hand. skin: how far the peel still goes, up to a border that runs slanting across, golden flesh beyond it. A dark orange line goes round it below, and only on the white apron."""
    on = {(i, j): (ch, i + .7 * j >= skin) for j, row in enumerate(MANGO) for i, ch in enumerate(row) if ch != '.'}
    y0 = foot - len(MANGO) + 1
    for i, j in on:
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            if j > 2 and T.over(x + i + dx, y0 + j + dy, 'th_coconutrice'):
                T.dot(x + i + dx, y0 + j + dy, 'th_mangoflesh', 1.6)
    for (i, j), (ch, peeled) in on.items():
        T.dot(x + i, y0 + j, 'th_mangoflesh', dict(y=(4.6, 6.8), Y=(6.4, 8.4), o=(3.0, 5.4))[ch][peeled])


# in the heap: plump fruits lying level, blunt and red at the stalk, a slight beak at the other end
SKIN = dict(y=('th_mangoflesh', 4.6), Y=('th_mangoflesh', 6.4), o=('th_mangoflesh', 2.8), r=('th_parasolred', 4.6))
LYING = {'whole': ['.YYYy...', 'yYYyyyy.', 'yyyyyyyy', 'ryyyyyoo', '.roooo..'],
         'tucked': ['.YYYy..', 'yYYyyy.', 'yyyyyyy', 'ryyyyoo', '.rooo..'],       # its tip is under the cook's arm
         'laid': ['.YYY....', 'yYYyyy..', 'yyyyyyy.', 'ryyyyyoo', '.rooooo.'],
         'low': ['.YYYy..', 'yYYyyy.', 'yyyyyyy', 'rroooo.', '.oooo..'],          # its foot is behind the board
         'edge': ['yYYYyy.', 'yyyyyyy', 'rroooo.', '.oooo..']}                    # and this one's top under the fruit above it
HEAP = (('edge', -2, 48, 0), ('low', 13, 48, 0), ('low', 6, 48, 1), ('whole', -3, 43, 0), ('whole', 10, 43, 0))    # which, first column, lowest row, turned round or not
TOP = ('laid', 4, 42, 0)                                                      # the one that is taken next, in the dip between the two upper ones
HELD = {14: ('laid', 5, 42, 0), 15: TOP, 30: TOP}                             # and on its way there and back in the hand


def lying(T, kind, x, foot, turned):
    """One mango of the heap with a dark line round it."""
    dark = dict.fromkeys('yYor', ('th_teakshade', .8))
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        T.sprite(LYING[kind], x + dx, foot + dy, dark, turned)
    T.sprite(LYING[kind], x, foot, SKIN, turned)


def heap(T, p):
    """The heap of mangoes; each has a dark line round it. The left hand lays a new one on it, and takes it again at the end."""
    T.put(bx(4, 43, 9, 47), 'th_teakshade', .8)                               # the dark between them
    if 15 < p < 30:
        lying(T, *TOP)                                                        # the arm rests behind the heap
        x = 19 + at_pose(LEAN, p)
        arm(T, 'cook', (x - 1, 40.5), (x - 2, 48), 1, ())
    for one in HEAP[:-1] + ((('tucked',) + HEAP[-1][1:],) if p in (14, 15, 30) else HEAP[-1:]):
        lying(T, *one)
    if p in (14, 15, 30):                                                     # the whole arm in front of the heap, from the shoulder to the hand
        x = 19 + at_pose(LEAN, p)
        lying(T, *HELD[p])
        for y in (40, 41, 42):
            T.dot(x, y, *WHO['cook']['c'])
        a, c = (x - 1, 40.5), (11 if p == 14 else 9, 43)
        t = Sheet()
        arm(t, 'cook', a, c, -1)
        on = t.name >= 0
        near = np.zeros((N, N), bool)
        near[1:] |= on[:-1]
        near[:-1] |= on[1:]
        near[:, 1:] |= on[:, :-1]
        near[:, :-1] |= on[:, 1:]
        T.put(near & T.among('th_mangoflesh'), 'th_teakshade', .8)
        arm(T, 'cook', a, c, -1)
    if p == 11:                                                               # the peel goes down behind the board
        x = 19 + at_pose(LEAN, p)
        curl(T, x + 11, 45, 6)
        arm(T, 'cook', (x + 9, 40.5), (x + 11, 49), -1)


# ---- arms: two bones of one length for each person, two pixels thick
def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])) * 2)) + 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


def limb(T, a, b, ink, dark, wide):
    """A line two pixels thick (one, if not wide): its lower or right-hand pixel is the darker one."""
    flat = abs(b[0] - a[0]) > abs(b[1] - a[1])
    if wide:
        for x, y in stroke(a, b):
            T.dot(x + (not flat), y + flat, *dark)
    for x, y in stroke(a, b):
        T.dot(x, y, *ink)


BONE = {'cook': 5.2, 'man': 4.6, 'teen': 4.6, 'kid': 3.6}


def arm(T, who, a, c, side, hand=('ss', 'ss')):
    """An arm from shoulder a to hand c: a sleeve over most of the upper arm, elbow, forearm, and a hand wider than the wrist or, on the child, with a thumb."""
    C, b, wide = WHO[who], elbow(a, c, BONE[who], side), who != 'kid'
    ramp, s = C['s']
    skin, dark = (ramp, s + .5), (ramp, s - .6)
    limb(T, b, c, skin, dark, wide)
    end = (a[0] + .6 * (b[0] - a[0]), a[1] + .6 * (b[1] - a[1]))
    limb(T, end, b, skin, dark, wide)
    limb(T, a, end, C['c'], C['d'], True)
    grip(T, who, c, hand)


def grip(T, who, c, hand=('ss', 'ss')):
    """A hand by itself, its first pixel at c."""
    ramp, s = WHO[who]['s']
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    for j, row in enumerate(hand):
        for i, ch in enumerate(row):
            if ch == 's':
                T.dot(x + i, y + j, ramp, s + .8 - .5 * j)


# ---- the people. h hair, H its light, s skin, S lit, n nose, m mouth, e eye, z shut eye, c shirt, C lit, d shade, t trousers
def ink(ramp, skin, hair, shirt, tone, legs, lt):
    return dict(s=(ramp, skin), S=(ramp, skin + .6), n=(ramp, skin + .5), m=(ramp, skin - .6), M=(ramp, skin - 1.2), z=(ramp, skin - 1.4), e=('th_hair', 0), h=('th_hair', hair), H=('th_hair', hair + 1.2),
                c=(shirt, tone), C=(shirt, tone + 1.0), d=(shirt, tone - 1.2), t=(legs, lt), T=(legs, lt - 1.0))


WHO = {'cook': ink('th_skinbrown', 5.6, .4, 'th_parasolviolet', 4.4, 'th_denim', 2.0),
       'man': ink('th_skintan', 5.4, 8.0, 'th_awninglime', 3.0, 'th_dryfield', 2.0),
       'teen': ink('th_skinfair', 5.6, .6, 'th_karstrock', 4.0, 'th_denim', 2.4),
       'kid': ink('th_skinbrown', 5.8, .5, 'th_parasolred', 4.6, 'th_awningsky', 2.4)}
WHO['cook'].update(p=('th_awningpink', 4.8), P=('th_awningpink', 6.2), q=('th_awningpink', 4.0), w=('th_coconutrice', 6.4), W=('th_coconutrice', 7.4), v=('th_coconutrice', 4.4))
COOK = {'look': ['..ppPPp..', '.pPPPPpp.', 'pPPPPpppp', 'qpppphhhh', 'qhsssssSh', 'hssessesh', '.ssssnSs.', '.sssmmSs.', '..sssSS..'],
        'grin': ['..ppPPp..', '.pPPPPpp.', 'pPPPPpppp', 'qpppphhhh', 'qhsssssSh', 'hssessesh', '.ssssnSs.', '.ssmmmSs.', '..sssSS..']}
# heads in profile, looking to the left, eight rows and the nose
HAIR = {'man': ['...HHhh..', '..HHhhhh.', '.SSSShhh.', '.SSssShhh', '.SessshhH'],
        'teen': ['..HHhhh..', '.HHhhhhh.', '.Hhhhhhhh', '.SSshhhhh', '.Sesshhhh'],
        'kid': ['...hhhh..', '.hHHhhhh.', '.HHhhhhhh', '.SSshhhhh', '.Sesshhhh']}
MOUTH = {'look': ['nSssssshh', '.Smmsssh.', '.Ssssss..'], 'o': ['nSssssshh', '.SMssssh.', '.Ssssss..'], 'grin': ['nSssmsshh', '.Smmsssh.', '.Ssssss..']}


def shaped(who, x, y, face, T, shut=False):
    rows = HAIR[who] + MOUTH[face]
    if shut:
        rows = [r.replace('e', 'z') for r in rows]
    T.sprite(rows, x, y + 7, WHO[who])


def body(T, who, x, top, hip, foot, lean, wide=9):
    """A side-on trunk that bends from the hip: the shoulders go forward with the head, the hip stays. x: its first column upright."""
    C = WHO[who]
    for y in range(top, foot + 1):
        t = max(0.0, (hip - y) / (hip - top))
        dx = int(round(-lean * t))
        w = wide - (y == top) * 2 - (y > hip)
        x0 = x + dx + (y == top)
        for i in range(w):
            k = 'C' if i < 2 else 'd' if i > w - 3 else 'c'
            if y > hip:
                k = 'T' if i in (0, 4) or i > 5 else 't'
            if y == foot:
                T.dot(x0 + i - (i < 1), y, 'th_hornblack', 1.6 + (i < 4))
                continue
            T.dot(x0 + i, y, *C[k])


# how far each bends to the left and how far down, by pose: after the curl, after the ladle, after the spoon
BEND = {'man': {0: (0, 0), 3: (2, 0), 5: (4, 1), 7: (5, 1), 8: (6, 2), 10: (5, 1), 12: (4, 1), 13: (3, 1), 14: (2, 1), 16: (1, 0), 17: (0, 0), 18: (2, 1), 20: (4, 1), 23: (3, 1), 25: (1, 1), 26: (0, 0), 27: (2, 1), 29: (1, 1), 30: (0, 0)},
        'teen': {0: (0, 0), 2: (1, 0), 4: (3, 1), 6: (5, 1), 7: (6, 2), 9: (4, 2), 10: (3, 1), 12: (2, 1), 16: (1, 1), 19: (4, 1), 22: (3, 1), 24: (1, 1), 26: (0, 0), 27: (2, 1), 29: (1, 1), 31: (0, 0)},
        'kid': {0: (0, 0), 1: (1, 0), 3: (3, 0), 4: (3, 1), 5: (4, 1), 7: (5, 2), 9: (3, 2), 10: (2, 1), 11: (1, 1), 16: (0, 0), 17: (1, 1), 18: (3, 1), 21: (2, 1), 23: (1, 1), 24: (0, 1), 25: (0, 0)}}
FACE = {'man': {0: 'look', 5: 'o', 10: 'grin', 13: 'look', 18: 'o', 21: 'grin', 23: 'look', 27: 'o', 31: 'look'},
        'teen': {0: 'look', 4: 'o', 9: 'grin', 12: 'look', 17: 'o', 21: 'grin', 23: 'look', 27: 'o', 30: 'look'},
        'kid': {0: 'look', 3: 'o', 9: 'grin', 12: 'look', 17: 'o', 21: 'grin'}}


def man(T, p):
    lean, down = at_pose(BEND['man'], p)
    body(T, 'man', 55, 37 + down, 53, 66, lean)
    arm(T, 'man', (58.5 - lean, 39 + down), (61.5 - lean / 2, 46.4), -1)
    shaped('man', 54 - lean, 29 + down, at_pose(FACE['man'], p), T)


def teen(T, p):
    lean, down = at_pose(BEND['teen'], p)
    body(T, 'teen', 50, 45 + down, 59, 69, lean)
    arm(T, 'teen', (53.5 - lean, 47 + down), (56.5 - lean / 2, 54.4), -1)
    shaped('teen', 49 - lean, 37 + down, at_pose(FACE['teen'], p), T)


SPOON = {22: 'wait', 23: 'dip', 24: 'eat', 25: 'dip', 26: 'eat', 27: 'dip', 28: 'eat', 29: 'wait', 30: 'rest'}


def kid(T, p):
    lean, down = at_pose(BEND['kid'], p)
    how = at_pose({0: 'rest', **SPOON}, p)
    body(T, 'kid', 46, 55 + down, 64, 71, lean, 8)
    shaped('kid', 45 - lean, 47 + down, 'look' if how == 'eat' else at_pose(FACE['kid'], p), T, how == 'eat')
    a = (48.5 - lean, 57.4 + down)
    c = {'rest': (42.4 - (0, 0, 0, 2.5, 3.2, 4.2)[lean], 58), 'wait': (42.4, 57), 'dip': (42, 56), 'eat': (42, 55 + down)}[how]
    arm(T, 'kid', a, c, -1, hand=('ss',))
    if how != 'rest':
        x, y = int(c[0]), int(c[1])
        way = {'wait': ((0, -1), (-1, -2), (-2, -2), (-3, -3)), 'dip': ((0, -1), (-1, -2), (-2, -3), (-3, -4), (-4, -4)), 'eat': ((1, -1), (2, -2), (3, -2))}[how]
        for k, (dx, dy) in enumerate(way):                                    # the handle, then the bowl; in the mouth it lies level, the hand below it
            T.dot(x + dx, y + dy, 'th_railshine', 6.4 + (k > len(way) - 3))


# ---- the cook
LEAN = {0: 3, 4: 4, 6: 5, 10: 4, 11: 2, 12: 1, 13: -1, 14: -2, 15: -3, 17: -4, 18: -6, 23: -5, 25: -4, 29: -3, 31: -1}
PEEL = (11, 8.8, 7.8, 6.8, 5.8, 4.8, 3.8, 2.8, 1.8)                            # how much of the skin is left by pose, measured along the fruit from the round end


def cook_body(T, p):
    lean = at_pose(LEAN, p)
    x, C = 19 + lean, WHO['cook']
    rows = ['.cwccccwc.', 'ccwccccwcC', 'ccwwwwwwcC', 'dcwwwwwWcC', 'dcwwwwwWcC', 'dcwwwwwWcC', 'dcwwwwwWcC', 'dcvwwwwWcC', 'dcvwwwwWcC', 'dcvwwwwWcC']
    T.sprite(rows, x, 48, C)
    T.sprite(['pp.', '.pp', '.pq'], x - 2, 37, C)                             # the knot of the scarf
    T.sprite(COOK['grin' if 9 <= p < 12 or p >= 21 else 'look'], x, 38, C)


def cook_arms(T, p):
    """Both arms, and what the hands hold. The upper arms hang beside the body; from the waist the forearms come up and in."""
    x = 19 + at_pose(LEAN, p)
    L, R = (x - 1, 40.5), (x + 9, 40.5)
    if p < 14 or p == 31:                                                     # a mango held at the chest by its round end
        arm(T, 'cook', L, (x + 1, 42), 1, ())
        if p < 9 or p > 11:
            c = (x + 7 - (4 < p < 9), 41 + (p > 11))
            arm(T, 'cook', R, c, -1, ())
        mango(T, x + 1, 45, skin=99 if p == 31 else PEEL[p] if p < 9 else -1)
        grip(T, 'cook', (x, 42), ('ss', '.s', 'ss'))
        if p < 9:
            if p:
                curl(T, x + (0, 5, 4, 4, 3, 3, 2, 2, 1)[p], 46, (0, 3, 4, 6, 7, 9, 10, 11, 13)[p])
            for k in range(2):                                                # the peeler, from the hand to the edge of the skin
                T.dot(c[0] - 1 - k, 42, 'th_railshine', 5.0)
            grip(T, 'cook', c)
        elif p < 11:
            arm(T, 'cook', R, (36, 39), 1)
            curl(T, 36, 41, 13, 1)
        elif p in (12, 13):
            for k in range(4):                                                # the knife, flat, its point away from the queue
                T.dot(c[0] - 1 - k, 44, 'th_railshine', 7.0 + (k > 0))
            grip(T, 'cook', (c[0], 43))
        elif p == 31:
            grip(T, 'cook', c)
    elif 14 < p < 21:
        c = (28 if p < 17 else 26 if p < 18 else 25, 41)
        ladle(T, p, c[0])
        arm(T, 'cook', R, c, 1)
    else:
        arm(T, 'cook', R, (plate_at(p) + 2 if 20 < p < 23 or 27 < p < 30 else x + 10, 48), -1)


COIL = ['oOo....', '.oOOoo.', '...oooo', '.....oo', '...pppo', '.pppp..', 'opp....']


def curl(T, x, y, n, start=0):
    """The peel in one long curl, n rows of a flat spring: orange outside in front, pale inside behind."""
    for j in range(n):
        for i, ch in enumerate(COIL[(j + start) % 7]):
            if ch != '.':
                T.dot(x + i, y + j, 'th_mangoflesh', {'o': 2.4, 'O': 3.6, 'p': 8.4}[ch])


def ladle(T, p, x):
    """What the right hand holds, x its column: the rice spoon with a small heap on it, then the ladle, a round bowl of cream; from both a handle rises to the hand, and the cream falls from the front lip as a slow thread."""
    metal = ('th_teakshade', 8.0) if p < 18 else ('th_railshine', 6.4)
    for y in (43, 44, 45):
        T.dot(x + 1 + (y > 43 + (p > 17)), y, *metal)
    rice, cream, dark = ('th_coconutrice', 7.0), ('th_coconutrice', 9.6), ('th_railshine', 5.0)
    if p < 18:
        T.sprite(['.ww.', 'wwww', '.ss.'] if p < 17 else ['s..s', '.ss.'], x + 2, 47, dict(w=rice, s=metal))
        return
    T.sprite(['sccs', '.gg.'], x + 2, 47, dict(c=cream, s=metal, g=dark))
    for y in range(47, 50):
        T.dot(x + 5, y, 'th_coconutrice', 8.0)


# ---- the dish
def plate_at(p):
    return at_pose({0: 19, 21: 22, 22: 25, 28: 23, 29: 21, 30: 19}, p)


PLATE = 'th_awningsky'
LEFT = {24: (3, 2), 26: (1, 1), 28: (0, 0)}                                   # what is still on the plate after each spoonful: slices, rice


def dish(T, p):
    cx, cy = plate_at(p), 54
    r = YY + LIFT[0]
    T.put(((XX - cx) / 13.8) ** 2 + ((r - cy - 1) / 5.6) ** 2 <= 1, 'th_teakshade', 2.0)
    d = ((XX - cx) / 13.4) ** 2 + ((r - cy) / 5.4) ** 2
    T.put(d <= 1, PLATE, 4.6)
    T.put(((XX - cx) / 11.6) ** 2 + ((r - cy) / 4.2) ** 2 <= 1, PLATE, 2.6)
    slices, rice = (0, 0) if p < 12 else ((2, 4)[p - 12], 0) if p < 14 else (5, 0) if p < 16 else (5, 2) if p < 17 else (5, 3) if p < 24 else at_pose(LEFT, p)
    if slices:
        sliced(T, cx - 11, 57, slices)
    if rice:
        mound(T, cx + 4, 58, rice, (0, 1, 3, 4)[min(3, max(0, p - 17))])


def sliced(T, x, foot, n):
    """One side of a ripe mango in five slices of one height with round ends, leaning one behind the other like a fan, one thin darker line between two; n: how many are there, from the left."""
    for i in range(n):
        for k in range(3 if i < n - 1 or n == 1 else 2):
            low, high = (1, 5) if (i, k) == (0, 0) or k == 2 or k == 1 and i == n - 1 > 0 else (0, 6)    # each has round ends; the first is round to the left, the last to the right
            for j in range(low, high + 1):
                T.dot(x + 3 * i + k , foot - j, 'th_mangoflesh', 2.9 if k == 2 and n > 1 else 4.4 if j == low else 6.6 if j > high - 2 else 5.4)


RICE = {3: ['..wwww...', '.wWWwwww.', 'wWWwwwwwv', 'wWwwwwwwv', 'wwwwwWwwv', 'wwwwwwwvv', 'wwwWwwwvv', 'vwwwwvvvv', '.vwwvvvv.', '..vvvv...'],
        2: ['..wwww...', '.wwWwwww.', 'wwWwwwwwv', 'wwwwWwwvv', 'vwwwwvvv.', '.vvwvvv..'],
        1: ['....ww...', '..wWWww..', '..wwwvv..', '..vwwv...']}
CREAM = ['..CCCC...', '.CCCCCCc.', '.CCCCCcc.', '..CCCccc.', '..CC.cc..', '..CC..c..', '...C.....', '...C.....']
BEANS = ((5, 0), (7, 1), (4, 1), (6, 2), (7, 3))


def mound(T, x, foot, size, cream):
    """Sticky rice, a soft mound with loose grains at its foot; cream: how far the coconut cream has run."""
    rows = RICE[size]
    T.sprite(rows, x, foot, dict(w=('th_coconutrice', 5.4), W=('th_coconutrice', 6.4), v=('th_coconutrice', 4.4)))
    if size == 3 and cream:
        got = CREAM[:(2, 4, 6, 8)[cream - 1]]
        T.sprite(got, x, foot - 10 + len(got), dict(C=('th_coconutrice', 10), c=('th_coconutrice', 8.8)))
        if cream > 3:
            for a, b in BEANS:
                T.dot(x + a, foot - 9 + b, 'th_showergold', 4.0)


def scene(p, art):
    p %= BEATS
    LIFT[0] = UP[art]
    T = Sheet()
    night(T, art)
    if art:
        street(T)
    roof(T, art)
    bulb(T)
    man(T, p)
    teen(T, p)
    cook_body(T, p)
    heap(T, p)
    cart(T)
    if art:
        wheel(T)
    dish(T, p)
    cook_arms(T, p)
    kid(T, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'mango and sticky rice')


if __name__ == '__main__':
    walls = {'the night': [(y, pk.shade('th_rainnight', s)) for y, s in ((0, .6), (12, 1.1), (25, 1.8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
