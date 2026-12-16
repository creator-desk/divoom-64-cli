"""monterey-harbour: sea lions heaped on a floating dock, fishing boats and the old wooden wharf under a pink sky.

The picture. A still evening in Monterey's harbour, seen from just above the water. The old wharf runs in from the right on tall
dark piles, with low plain sheds in faded red, cream and blue on its deck, blue-violet shade beneath it and gold light slipping
between the piles. Small working boats with white, blue-green and coral hulls ride at their moorings. On a floating dock in front lies
a pile of sea lions, one over another, heads at unlike angles, and one sits up on top. The pink and lilac sky is doubled in the
water in long broken bars.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). A soft swell comes through: the boats rock one after
another, and it lifts a sea lion to the left end of the dock. It hauls out and shoves; the bottom row shuffles along, one after
another, and those on top are jogged up a row; the last one slides off at the far end with a small splash, and the one on top barks.
The one that slid off swims back along the dock to where the first came out, so that the loop has no join.

The face. Plain pink sky behind the clock and the date, the wharf low on the right, the boats under row 28 or in the side column.
Nothing at x 10-54 above row 28 changes.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'monterey-harbour'
FRAMES, SPEED = 48, 200
META = {"title": "Monterey Harbour", "category": "nature",
        "description": "Sea lions lie heaped on a floating dock below the old wharf in Monterey, while fishing boats rock at their "
                       "moorings under a pink evening sky. #sealions #harbour #pixelart"}
TEXT = ('#2C1660', '#581E08')         # the series' day and sunset pair, dark on pale
TEXT_MIN_LUMA = 0.34

pk.register_ramps({
    # pink evening sky: lilac (0-3), pink (4-6), peach (7-8), gold (9-10); safe behind the text from step 1.5
    'ca_monterey_sky': pk.make_ramp(['#9088CC', '#B8A4DC', '#DCA6D4', '#F4A6BE', '#FFC2A6', '#FFE6B8']),
    # the same sky in still water: violet-blue (0-3), lilac (4-5), pink (6-8), peach to gold (9-10)
    'ca_monterey_water': pk.make_ramp(['#262862', '#4A4A96', '#7C74BE', '#B890CC', '#EEAABC', '#FFDCA8']),
    # the wharf's old timber and the shade under it: night violet (0-3), plum (4-5), lit brown (6-8), gold edge (9-10)
    'ca_monterey_timber': pk.make_ramp(['#17133A', '#2C2558', '#4C3A70', '#805670', '#BC8472', '#F6C48C']),
    'ca_monterey_red': pk.make_ramp(['#3A1A40', '#6A2848', '#9C3E4A', '#C45E56', '#E48E70', '#FFC89C']),
    'ca_monterey_cream': pk.make_ramp(['#544880', '#8676A4', '#BCA2B6', '#E6CABC', '#FBE6C8', '#FFF6DC']),
    'ca_monterey_blue': pk.make_ramp(['#1E285C', '#2C4884', '#4674A8', '#74A2C0', '#B0CACC', '#F0E4CC']),
    'ca_monterey_teal': pk.make_ramp(['#122C50', '#185268', '#288488', '#58B0A4', '#A4D4B8', '#F0F0CC']),
    'ca_monterey_coral': pk.make_ramp(['#4A1C48', '#8C3054', '#CE4E58', '#F07A64', '#FFAC84', '#FFDCB0']),
    # sea lions: wet black-brown (0-2), warm brown (3-5), tan (6-7), pale lit back (8-10)
    'ca_monterey_lion': pk.make_ramp(['#24132C', '#482436', '#7A4038', '#AA683E', '#D8A064', '#FCDEA6']),
})
FINE = ('ca_monterey_sky',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour. A step of -1: nothing."""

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

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


SKY, WATER, TIMBER = 'ca_monterey_sky', 'ca_monterey_water', 'ca_monterey_timber'
RED, CREAM, BLUE = 'ca_monterey_red', 'ca_monterey_cream', 'ca_monterey_blue'
TEAL, CORAL, COAT = 'ca_monterey_teal', 'ca_monterey_coral', 'ca_monterey_lion'


# ---- the wharf

def wharf(T, W, hor):
    """The wharf in perspective, running away from the right edge to a vanishing point on the horizon at column W['far']. Its
    deck is W['deck'] rows above the horizon at the right edge and its piles stand W['foot'] rows below it; it ends at W['end']."""
    s = (XX - W['far']) / (N - W['far'])
    top = np.round(hor - W['deck'] * s)
    foot = np.round(hor + W['foot'] * s)
    beam = np.round(top + 1 + 2.2 * s)
    on = XX >= W['end']
    # the shade beneath: dark under the deck, then the far light over the water, then shaded water
    glow = hor - 3.4 * s - 0.8
    T.put(on & (YY > beam) & (YY < glow), TIMBER, whole(1.2 + 2.2 * np.clip((YY - beam) / np.maximum(1, glow - beam), 0, 1)))
    T.put(on & (YY >= glow) & (YY <= hor), SKY, whole(np.where(YY > hor - 2 * s, 9.6, 8.0), 4))
    T.put(on & (YY > hor) & (YY <= foot), TIMBER, whole(3.0 + 1.6 * (vn(XX * 0.3, YY, 1.3, 5) - 0.5), 2))
    def place(z):
        return W['far'] + (N - W['far']) / z
    z = 0.9
    while place(z) > W['end']:                                  # the far row of piles, thin and hazy
        x = int(round(place(z + 0.09)))
        for y in range(int(beam[0, min(63, max(0, x))]) + 1, int(round(hor + 0.5 * W['foot'] * (x - W['far']) / (N - W['far']))) + 1):
            if x >= W['end']:
                T.dot(x, y, TIMBER, 3.2)
        # gold light on the water between them
        g = int(round(place(z + 0.045)))
        if g >= W['end'] and abs(g - W['mast']) > 4:            # none behind the coral boat's mast: they would cross it
            for j, y in enumerate(range(hor + 1, int(hor + 1 + 0.55 * (foot[0, min(63, max(0, g))] - hor)), 2)):
                for i in range(-1 if j % 2 else 0, 2 if x > 44 and j < 2 else 1):
                    T.dot(g + i, y, WATER, 9.4 - 0.5 * j)
        z += W['gap']
    z = 0.985
    while place(z) > W['end'] - 1:                              # the near row: round piles, a lit edge toward the sun on the left
        x, wide = place(z), max(1, int(round(3.2 / z)))
        x0 = int(round(x - wide))
        size = 1 / z
        for i in range(wide):
            for y in range(int(round(hor - W['deck'] * size)) + 1, int(round(hor + W['foot'] * size)) + 1):
                t = 4.8 if i == 0 and wide > 1 else 0.8 if i == wide - 1 else 2.0
                wet = y > hor + 0.55 * W['foot'] * size
                T.dot(x0 + i, y, TIMBER, t - 1.2 * wet)
        z += W['gap']
    T.put(on & (YY > top) & (YY <= beam), TIMBER, 2.2)          # the beam under the deck
    T.put(on & (YY == beam) & (beam > top + 1), TIMBER, 0.8)
    T.put(on & (YY == top), TIMBER, 8.6)                        # the deck's lit edge


def shed(T, W, hor, S):
    """One plain shed on the wharf between columns x (left) and x (right): its long side to the water, a low roof, one wide door."""
    far, wide = W['far'], N - W['far']

    def row(x, up):                                             # the panel row of a height `up` (in rows at the right edge) over the deck
        return hor - (W['deck'] + up) * (x - far) / wide
    a, b = S['x']
    h, r, ramp, t = S['tall'], S['roof'], S['ramp'], S['step']
    if S.get('gable'):                                          # its narrow front to the water
        m = a + 0.46 * (b - a)
        T.put(poly([(a, row(a, 0)), (a, row(a, h)), (m, row(m, h + r)), (b, row(b, h)), (b, row(b, 0))]), ramp, t)
        for x in range(int(math.ceil(a)) - 1, int(b) + 1):
            up = h + r * (1 - abs(x + 0.5 - m) / (m - a if x + 0.5 < m else b - m))
            y = int(round(row(x, max(h * 0.9, up)))) - 1
            T.dot(x, y, TIMBER, 8.0 if x < m else 4.4)
            T.dot(x, y + 1, ramp, t - 2.4)
    else:
        T.put(poly([(a, row(a, 0)), (a, row(a, h)), (b, row(b, h)), (b, row(b, 0))]), ramp, t)
        roof = poly([(a - 1, row(a, h)), (a + 0.2 * (b - a), row(a + 0.2 * (b - a), h + r)), (b, row(b, h + r)), (b, row(b, h))])
        T.put(roof, S['top'][0], S['top'][1])
        for x in range(int(round(a)), int(round(b)) + 1):
            T.dot(x, round(row(x, h)), ramp, t - 2.8)
    for k, x in enumerate(range(int(math.ceil(a)), int(b) + 1)):  # boards, very quiet
        if k % 3 == 2:
            for y in range(int(round(row(x, h))) + 2, int(round(row(x, 0)))):
                if T.name[min(63, y), min(63, x)] == T.index(ramp):
                    T.dot(x, y, ramp, t - 0.9)
    for (x0, x1, up0, up1, name, step) in S['cut']:             # doors and windows: columns, heights, tone
        for x in range(x0, x1 + 1):
            for y in range(int(round(row(x1, up1))), int(round(row(x, up0)))):
                T.dot(x, y, name, step)


# ---- the boats: hand-drawn, bow to the left, wheelhouse forward

BOAT = {
    'white': dict(rows=['....RRRRRRR........',
                        '....wwwwwcd........',
                        '....cccccdd........',
                        'TT..cccccdd.......T',
                        'hTTTTTTTTTTTTTTTTTT',
                        '.hhhhhhhhhhhhhhhhs.',
                        '.shhhhhhhhhhhhhhss.',
                        '..gggggggggggggggg.',
                        '..kkkkkkkkkkkkkkk..'],
                  spar=3.6, cover=(CORAL, 5.4), mast=(12, 4, 17), boom=(13, 2, 19, 5)),
    'coral': dict(rows=['...TTTTTTT.......',
                        '...wwwwwcd.......',
                        'L..cccccdd.......',
                        'LL.cccccdd......L',
                        'oLLLLLLLLLLLLLLLL',
                        '.ooooooooooooooe.',
                        '.ooooooooooooee..',
                        '..eeeeeeeeeeeee..',
                        '..kkkkkkkkkkkk...'],
                  spar=8.6, cover=(TEAL, 5.4), mast=(11, 4, 14), boom=(12, 2, 17, 5)),
    'small': dict(rows=['..RRRR....',
                        '..wwcd....',
                        'h.cccd...h',
                        'Thhhhhhhhh',
                        '.TTTTTTTg.',
                        '..kkkkkk..'],
                  spar=3.6, cover=(CREAM, 7.0), mast=(7, 3, 9), boom=(8, 1, 10, 3)),
}
BOAT_INK = dict(R=(RED, 6.4), c=(CREAM, 8.2), d=(CREAM, 3.6), w=(BLUE, 1.6), T=(TEAL, 4.2), h=(CREAM, 8.8), s=(CREAM, 4.4), g=(TEAL, 3.0),
                k=(TIMBER, 0.8), L=(CREAM, 8.6), o=(CORAL, 5.4), e=(CORAL, 3.0))


def boat(kind, x, foot, tilt=0, lift=0, tall=None):
    """The pixels of a boat as {(x, row): (ramp, step)}. tilt: its bow a row down and its stern a row up (1) or the other way (-1), the mast leaning
    with it; lift: rows the swell raises it; tall: its mast's rows, if not its own."""
    B, out = BOAT[kind], {}
    rows = B['rows']
    wide = len(rows[0])
    top = foot - len(rows) + 1

    def put(c, r, ink):
        down = int(round(1.5 * tilt * (0.5 - c / (wide - 1))))
        out[x + c, r + down - lift] = ink
    mx, deck, high = B['mast']
    high = tall or high
    lean = -tilt
    for h in range(high):
        r = top + deck - 1 - h
        put(mx + (lean if h > 0.55 * high else 0), r, (TIMBER, B['spar']))
    x0, up0, x1, up1 = B['boom']
    for c in range(x0, x1 + 1):                                  # the boom, aslant from the mast's foot, its sail furled under it
        u = int(round(up0 + (up1 - up0) * (c - x0) / (x1 - x0)))
        put(c, top + deck - u, (TIMBER, 3.4))
        if c > x0:
            put(c, top + deck - u + 1, B['cover'])
    for j, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch != '.':
                put(c, top + j, BOAT_INK[ch])
    return out


# ---- the sea lions, all drawn facing right: l pale lit back, m coat, s shade, n muzzle, k nose, eye and flippers, o open mouth

LION = {
    # lying on its belly, chin on whatever lies ahead
    'lie': ['..........lll...',
            '.........lmmkmn.',
            '.........mmmmmnk',
            '......lllmmmnn..',
            '..lllmmmmmmmm...',
            '.lmmmmmmmmmms...',
            'kmmmmmmmmsmms...',
            'kk.sssssskkkk...'],
    # the same with its nose lifted
    'gaze': ['.............nk.',
             '..........llnnn.',
             '.........lmkmm..',
             '.........mmmm...',
             '......lllmmmm...',
             '..lllmmmmmmmm...',
             '.lmmmmmmmmmms...',
             'kmmmmmmmmsmms...',
             'kk.sssssskkkk...'],
    # the same with its head lifted clear, one long flipper (p) over the edge of the planks
    'perk': ['..........lll....',
             '.........llmkmn..',
             '.........lmmmmnnk',
             '.........lmmmnn..',
             '.........lmmm....',
             '.....lllmmmmm....',
             '..lllmmmmmmmm....',
             '.lmmmmmmmmmms....',
             'kmmmmmmmppmmm....',
             'kk.ssssssppss....',
             '..........ppp....',
             '...........ppp...'],
    # resting, its neck up and its head level, one flipper over the edge
    'rest': ['...........lll...',
             '..........lmmkmn.',
             '..........lmmmnnk',
             '....lll...lmmnn..',
             '.lllmmmllmmmm....',
             'lmmmmmmmmmmmm....',
             'kmmmmmmmppmms....',
             'kk.sssssspps.....',
             '..........ppp....',
             '...........ppp...'],
    # nose to the sky, the neck one long slope, facing left into the sun
    'nose': ['k..............',
             'nnl............',
             '.nnml..........',
             '..nkmm.........',
             '..lmmmm........',
             '...lmmmm.......',
             '...lmmmmm......',
             '..lmmmmmmmlll..',
             '..lmmmmmmmmmml.',
             '..lmmmmmmmmmmml',
             '...smmsmmmmmmmk',
             '...kkk.ssssss.k'],
    # the one on top, sitting up: a thick neck, a deep chest (c, lit from the water) and the foreflippers spread
    'sit': ['.......lnnnk',
            '.....llmmnn.',
            '....lmmkmn..',
            '....lmmmc...',
            '....lmmmc...',
            '....lmmmmc..',
            '....lmmmmmc.',
            '...lmmmmmmc.',
            '..lmmmmmmmc.',
            '.lmmmmsmmmk.',
            'kmmmms.smkkk',
            'kk.ss..kk.kk'],
    'bark': ['.........nnk',
             '.......lnn..',
             '.....llmnoo.',
             '....lmkmooo.',
             '....lmmmnnnn',
             '....lmmmcn..',
             '....lmmmmc..',
             '....lmmmmmc.',
             '...lmmmmmmc.',
             '..lmmmmmmmc.',
             '.lmmmmsmmmk.',
             'kmmmms.smkkk',
             'kk.ss..kk.kk'],
    # coming out of the water at the dock's left end: head and neck, then the chest over the edge
    'rise': ['.....lll..',
             '....lmmkmn',
             '....lmmmnk',
             '....lmmm..',
             '...lmmmm..',
             '...lmmmm..',
             '..wmmmmw..'],
    'haul': ['..........lll..',
             '.........lmmkmn',
             '.......llmmmmnk',
             '......lmmmmmn..',
             '.....lmmmmmm...',
             '....lmmmmmmmk..',
             '...lmmmmmsskkk.',
             '..lmmmmms......',
             '.lmmmmms.......',
             'wmmmmsww.......'],
    # going in at the right end, head first
    'slip': ['..llll.........',
             'klmmmmmll......',
             'kkmmmmmmmll....',
             '..smmmmmmmml...',
             '....sskmmmmml..',
             '......kksmmmkm.',
             '.........ssmmnn',
             '...........snnk'],
    'tail': ['kk......',
             '.kkl....',
             '..lmml..',
             '...mmmm.',
             '..wwmmww'],
    # swimming to the left, only the head out
    'swim': ['..ll...',
             'nkmmm..',
             'knmmmw.',
             'wwwwwww'],
}
INK = dict(l=8.6, m=5.2, c=7.0, s=3.2, n=8.6, p=9.0, k=0.6, o=0.2)



def lion(out, pose, x, foot, coat=0.0, flip=False, seam=True):
    """Lay one sea lion into {(x, row): (ramp, step)}, its last row on row `foot`. coat: steps lighter or darker than mid-brown.
    seam: a thin line of shade on what lies behind it, above and beside it, so that the bodies stay apart."""
    rows = LION[pose]
    new = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch != '.':
                new[x + i, foot - len(rows) + 1 + j] = (WATER, 7.8) if ch == 'w' else (COAT, max(0.0, INK[ch] + (coat if ch in 'lmsc' else 0)))
    if seam:
        for (a, r) in new:
            for q in ((a - 1, r), (a + 1, r), (a, r - 1)):
                if q in out and q not in new and out[q][0] == COAT:
                    out[q] = (COAT, 1.0)
    out.update(new)


# the pile, far ones first: (pose, x, rows over the dock, coat, flip, part of the bottom row)
PLAN = {
    True: dict(
        hor=27, sky=[(0, 1.6), (8, 3.2), (16, 5.6), (22, 7.6), (27, 9.4)], clouds=[(16, 8, 15, 2.2), (34, 3.5, 10, 1.6)],
        hills=[(-1, 24.2), (8, 24.2), (12, 25), (22, 25), (28, 26), (40, 25)],
        sea=[(0, 9.0), (3, 8.0), (9, 7.0), (18, 6.0), (36, 4.4)],
        wharf=dict(far=-6, deck=13, foot=13, end=31, gap=0.16, mast=57),
        sheds=[dict(x=(32, 37), tall=6.4, roof=3.0, ramp=BLUE, step=5.0, top=(TIMBER, 6.6), cut=[(33, 34, 0, 4.4, TIMBER, 1.6)]),
               dict(x=(39, 48), tall=7.0, roof=4.6, ramp=CREAM, step=7.2, gable=True, cut=[(42, 45, 0, 5.0, RED, 3.4)]),
               dict(x=(50, 66), tall=8.4, roof=4.6, ramp=RED, step=5.0, top=(TIMBER, 6.8), cut=[(53, 57, 0, 6.2, TIMBER, 1.6)])],
        boats=[('small', 20, 32, 1), ('white', 1, 38, 4), ('coral', 46, 46, 9, 11)],
        dock=(7, 40, 55), swell=[(0, 28), (2, 32), (6, 38), (10, 46), (14, 56), (18, 66)]),
    False: dict(
        hor=39, sky=[(0, 1.8), (10, 2.8), (20, 4.6), (28, 6.0), (34, 7.4), (39, 9.0)], clouds=[],
        hills=[(-1, 36.2), (8, 36.2), (12, 37), (22, 37), (28, 38), (40, 37)],
        sea=[(0, 8.6), (3, 7.0), (8, 5.8), (14, 4.8), (24, 3.8)],
        wharf=dict(far=-6, deck=9.4, foot=8, end=30, gap=0.16, mast=57),
        sheds=[dict(x=(31.6, 37.4), tall=5.0, roof=2.2, ramp=BLUE, step=5.0, top=(TIMBER, 6.6), cut=[(33, 34, 0, 3.6, TIMBER, 1.6)]),
               dict(x=(39.6, 47), tall=4.6, roof=2.0, ramp=CREAM, step=7.2, top=(TIMBER, 6.8), cut=[(42, 44, 0, 3.4, RED, 3.4)]),
               dict(x=(56, 66), tall=7.0, roof=4.0, ramp=RED, step=5.0, top=(TIMBER, 6.8), cut=[(59, 62, 0, 5.2, TIMBER, 1.6)])],
        boats=[('white', -5, 44, 4), ('coral', 46, 54, 9, 8)],
        dock=(8, 41, 57), swell=[(0, 40), (5, 47), (10, 54), (14, 59), (18, 67)]),
}
# the places of the bottom row: columns from the dock's left end, pose and coat (a wet one dries as it moves along)
ROW = [(-2, 'perk', -1.1), (8, 'lie', -1.0), (18, 'gaze', -0.7)]
# when each of them moves on: its first pose, and the columns it goes at that pose and the next ones
HAUL, SHOVE = 13, 17


def dips(p):
    """Rows the dock sinks under the newcomer's weight."""
    return 1 if HAUL + 2 <= p <= SHOVE + 1 else 0


def heap(P, p):
    """The pile at pose p as {(x, row): (ramp, step)}, far ones first, and what is in the water at the dock's ends."""
    out = {}
    x0, x1, top = P['dock']
    f = top - 1 + dips(p)
    late = dips(p) - dips(p - 1)                                 # those on top settle a pose after the dock

    def place(n, start):                                         # (column, pose, coat) of the one that lies in place n at the loop's start
        q = p - start
        a, b = ROW[n], ROW[n + 1]
        if q < 0:
            return a
        if q == 0:
            return (a[0] + b[0]) // 2, 'lie', (a[2] + b[2]) / 2
        return b
    back, mid = place(1, SHOVE + 2), place(0, SHOVE)

    def up(start):                                               # rows over their place: jogged up one while another passes beneath
        return late + (1 if start <= p < start + 2 else 0)
    lion(out, back[1], x0 + back[0], f, back[2])
    if p < SHOVE + 4:                                            # the last one, until it has gone
        q = p - SHOVE - 3
        if q < 0:
            lion(out, ROW[2][1], x0 + ROW[2][0], f - late, ROW[2][2])
        else:
            lion(out, 'lie', x0 + ROW[2][0] + 5, f, ROW[2][2])
    if p >= SHOVE:
        lion(out, mid[1], x0 + mid[0], f, mid[2])
    lion(out, 'nose', x0 + 1, f - 3 - up(SHOVE), 1.6)
    lion(out, 'bark' if p in (24, 25, 28, 29) else 'sit', x0 + 10, top - 7 - (SHOVE < p < SHOVE + 3), -1.4)
    lion(out, 'rest', x0 + 9, f + 2 - late, 1.8)
    if p < SHOVE:
        lion(out, mid[1], x0 + mid[0], f + 2, mid[2])
    cols = sorted({c for c, _ in out})                           # no water shows through the pile
    for c in cols:
        high = min(y for a, y in out if a == c)
        for y in range(high + 1, f + (late > 0)):
            if (c, y) not in out and any((c - i, y) in out for i in range(1, 8)) and any((c + i, y) in out for i in range(1, 8)):
                out[c, y] = (COAT, 1.0)
    for c in cols:                                               # nor through a slit between two necks
        for y in range(f - 1, f - 24, -1):
            if (c, y) not in out and (c, y + 1) in out and any((c - i, y) in out for i in (1, 2)) and (c + 1, y) in out:
                out[c, y] = (COAT, 1.0)
    wet = -2.2
    if p >= SHOVE:                                               # the newcomer, in the first place
        lion(out, 'perk', x0 + ROW[0][0], f + 2, -1.7 if p < SHOVE + 4 else ROW[0][2])
    elif p == SHOVE - 1:
        lion(out, 'lie', x0 + ROW[0][0] - 3, f, wet)
    elif p >= HAUL + 1:
        lion(out, 'haul', x0 - 8, f + 3, wet)
    elif p == HAUL:
        lion(out, 'rise', x0 - 9, f + 4, wet)
    if p == SHOVE + 4:
        lion(out, 'slip', x1 - 4, f + 4, ROW[2][2])
    elif p == SHOVE + 5:
        lion(out, 'tail', x1 + 2, f + 4, ROW[2][2] - 1)
    return out


def swimmer(P, p):
    """The one that slid off, swimming back along the front of the dock."""
    out = {}
    x0, x1, top = P['dock']
    q = (p - (SHOVE + 9)) % BEATS
    last = (HAUL - 1 - (SHOVE + 9)) % BEATS
    if q <= last:
        x = x1 + 1 - int(round((x1 - x0 + 9) * q / last))
        lion(out, 'swim', x, top + 6, -1.8)
    return out


def dock(P):
    """The floating dock: a pale worn edge, planks end on, a dark side and floats in the water."""
    out = {}
    x0, x1, top = P['dock']
    for x in range(x0, x1 + 1):
        out[x, top] = (TIMBER, 8.8 if x % 5 else 7.6)
        out[x, top + 1] = (TIMBER, 5.4 if x % 5 else 3.4)
        out[x, top + 2] = (TIMBER, 2.0 if (x - x0) % 12 < 9 else 0.8)
    return out


# ---- the film

def mirror(im, src, water, foot, reach, strength, seed, slip=0, squash=1.0):
    """Lay the reflection of pixels `src` {(x, row): (ramp, step)} standing on row `foot` into the water below it, as broken level bars: pairs of rows
    slipped by whole pixels, thinner and more water-coloured toward us."""
    for (x, r), (name, step) in src.items():
        d = int(round((foot - r) * squash))
        if d < 0 or d >= reach:
            continue
        y = foot + 1 + d
        s = int(round(2.2 * (float(_hash(y // 2, 3, seed)) - 0.5))) + (slip if y // 2 % 2 else 0)
        a = strength * (1 - 0.75 * d / reach)
        if float(_hash(y, x // 3, seed + 1)) < 0.16 + 0.4 * d / reach:
            a *= 0.3
        if 0 <= x + s < N and 0 <= y < N and water[y, x + s]:
            c = colours(name, np.array(max(0, step - 1.0)))
            im[y, x + s] = im[y, x + s] * (1 - a) + c * a


_STILL = {}


def still(art):
    """Sky, hills, water and wharf, which never move, and the mask of open water."""
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    hor = P['hor']
    T = Tones()
    s = np.interp(YY, *zip(*P['sky']))
    for i, (cx, cy, half, deep) in enumerate(P['clouds']):      # thin drifts, lit along their lower edge
        u = (XX - cx) / half
        y0 = cy - 0.05 * (XX - cx)
        body = deep * np.clip(1 - u ** 2, 0, 1) * (0.6 + 0.8 * vn(XX, 0 * XX, 5, 70 + i))
        s = np.where((np.abs(u) < 1) & (YY <= np.round(y0)) & (YY > np.round(y0 - body)), s + 1.2 + 1.2 * (YY >= np.round(y0)), s)
    T.put(YY <= hor, SKY, whole(np.clip(s, 0, 9.8), 4))
    top = np.round(np.interp(XX, *zip(*P['hills'])) + 0.6 * (vn(XX, 0 * XX, 6, 3) - 0.5))
    T.put((YY >= top) & (YY <= hor), WATER, np.where(YY > hor - 1, 5.2, 4.4))
    d = YY - hor
    w = np.interp(d, *zip(*P['sea'])) + 2.6 * (vn(XX * 0.16, YY, 1.1, 9) - 0.5) + 0.8 * (vn(XX * 0.3, YY, 1.0, 12) - 0.5)
    T.put(YY > hor, WATER, whole(w, 2))
    R = Tones()
    wharf(R, P['wharf'], hor)
    for S in P['sheds']:
        shed(R, P['wharf'], hor, S)
    im = np.zeros((N, N, 3))
    T.lay(im)
    water = (YY > hor) & (R.step < 0)
    # the wharf's own long reflection
    W = P['wharf']
    size = (XX - W['far']) / (N - W['far'])
    foot = np.round(hor + W['foot'] * size)
    deep = np.round((YY - foot - 1) * 1.0)
    on = water & (XX >= W['end'] - 1)
    base = im.copy()
    R.lay(im)
    full = im.copy()
    for y, x in zip(*np.nonzero(on)):
        s = int(round(1.6 * (float(_hash(y // 2, 8, 4)) - 0.5)))
        c = min(N - 1, max(W['end'], x + s))
        r = int(foot[y, c] - deep[y, c])
        if r < 0 or r > foot[y, c]:
            continue
        t = min(1, deep[y, x] / 28)
        a = 0.56 * (1 - 0.7 * t)
        if float(vn(np.array(x * 0.17), np.array(float(y)), 1.0, 6)) < 0.22 + 0.30 * t:     # long bars of sky across it
            a = 0.0
        calm = colours(WATER, np.array(whole(6.2 - 2.0 * t, 2)))
        im[y, x] = calm * (1 - a) + full[r, c] * a * np.array([0.94, 0.9, 1.0]) if a else base[y, x]
    _STILL[art] = im, water
    return _STILL[art]


def ink(im, src, where=None):
    for (x, y), (name, step) in src.items():
        if 0 <= x < N and 0 <= y < N and (where is None or where[y, x]):
            im[y, x] = colours(name, np.array(float(step)))


# how a boat goes over the swell, pose by pose from when it comes: (tilt, lift)
ROCK = [(-1, 0), (0, 1), (0, 1), (1, 0), (1, 0), (0, 0)]
# the splash, pose by pose: (column, rows up, tone)
SPLASH = [[(-1, 0, 9), (0, 1, 9), (0, 2, 8), (3, 0, 8), (4, 1, 9), (4, 2, 9), (5, 0, 8), (5, 1, 8)],
          [(c, 0, 9) for c in range(-2, 7)] + [(c, 1, 8) for c in range(-1, 6)] + [(0, 2, 9), (1, 2, 9), (1, 3, 9), (3, 2, 8), (4, 2, 9), (4, 3, 9), (4, 4, 9), (5, 5, 9),
                                                                                  (0, 4, 8), (-2, 3, 9), (7, 3, 9), (-3, 1, 9)],
          [(c, 0, 9) for c in range(-3, 8)] + [(0, 1, 8), (1, 1, 9), (4, 1, 8), (-3, 2, 8), (7, 1, 9), (3, 3, 8)],
          [(-4, 0, 8), (-3, 0, 9), (-2, 0, 8), (6, 0, 8), (7, 0, 9), (8, 0, 8), (1, -1, 8), (2, -1, 9), (3, -1, 8)]]


def frame_at(p, art):
    P = PLAN[art]
    im, water = still(art)
    im = im.copy()
    crest = np.interp(p, *zip(*P['swell']), right=99) - 0.08 * (XX - 30) if p else 99 + 0 * XX     # the swell: a lit back over a shaded front
    d = np.round(YY - crest)
    on = water & (vn(XX, 0 * XX + p, 7.0, 31) > 0.25)
    for band, c, a in ((d == 0, 9.0, 0.75), (d == 1, 3.2, 0.5)):
        m = on & band
        im[m] = im[m] * (1 - a) + colours(WATER, np.array(c)) * a
    for kind, x, foot, when, *tall in P['boats']:             # the coral one's mast ends below the gold gap behind it
        tilt, lift = ROCK[p - when] if 0 <= p - when < len(ROCK) else (0, 0)
        B = boat(kind, x, foot, tilt, lift, *tall)
        mirror(im, B, YY > foot, foot, 26, 0.6, x + 30)
        ink(im, B)
    x0, x1, top = P['dock']
    H, D = heap(P, p), dock(dict(P, dock=(x0, x1, top + dips(p))))
    both = dict(H)
    both.update(D)
    mirror(im, both, YY > top + 2, top + 2, 12, 0.7, 5)
    ink(im, D)
    ink(im, H)
    q = p - SHOVE - 5
    if 0 <= q < len(SPLASH):
        for c, r, t in SPLASH[q]:
            x, y = x1 + 4 + c, top + 3 - r
            if 0 <= x < N and 0 <= y < N:
                im[y, x] = colours(CREAM, np.array(float(t)))
    ink(im, swimmer(P, p))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'harbour')


if __name__ == '__main__':
    lit = film(False)[0][4:26, 10:55] / 255.0                  # the sky behind the text
    lit = np.where(lit <= 0.04045, lit / 12.92, ((lit + 0.055) / 1.055) ** 2.4) @ np.array([0.2126, 0.7152, 0.0722])
    assert lit.min() >= TEXT_MIN_LUMA, lit.min()
    skies = {'evening': [(y, pk.shade(SKY, s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
