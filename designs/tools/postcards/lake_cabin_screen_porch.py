"""Screen Porch: a card game on a lamplit screen porch by a lake in Minnesota, with moths at the mesh and the first rain on the water. Minnesota series.

The picture: a late August night with rain coming. The screen porch on the lake side of a plain wooden cabin is the one bright room: three bays of insect screen between four posts, over a low board wall, under a low shingled roof. A grandmother, a father and a girl play cards at a table with a green cloth under one hanging lamp. In front and to the right lies the lake, with the porch's light in it as broken level bands, a short dock, a rowing boat and a far shore of pines.

Scale: at the porch a metre is about 15 px, at the boat about 5: it lies further off, 9 rows under the horizon where the porch's own shore is 20 under it, both seen from about 1.5 m above the water.

The story, one a loop: the girl lays a card on the pile; the grandmother looks up, leans back and laughs softly, and the father turns to her and smiles; then the girl draws a card, so that her hand is full again. One moth flutters a small round and sits down, one comes in from the dark, settles and goes out again, one only changes its place. The rain begins with a ring or two, comes a little thicker and eases. No ring overlaps another.

The face: plain night sky for the clock and date, the roof three rows below them; nothing moves at columns 10 to 54 above row 28.

Helpers to copy: room, veil (an insect screen as a faint haze, no grid), house, NAN, RAY and MAY (people with cards, 11 to 14 px), MOTHS, RINGS with rain and streaks, PINE, gleams."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lake-cabin-screen-porch'
FRAMES, SPEED = 48, 200
META = {"title": "Screen Porch", "category": "nature",
        "description": "Three people play cards under one lamp on a screen porch by a lake in Minnesota, moths at the mesh, as the first rain starts on the water. #minnesota #cabin #pixelart"}
TEXT_LIGHT = ('#FFFAEC', '#FFC2DC')          # the series' pair for night: a clock in birch white, a date in fair-light pink

# ramps: shadow .. full light, 11 steps (0-10). The first are the series' own, copied from the opener.
pk.register_ramps({
    # pine and spruce, dark and lit: blue ink (0-1), deep pine (2-3), pine (4-5), lit green (6-7), gold green (8-10)
    'mn_pine': pk.make_ramp(['#0C2440', '#124642', '#24693E', '#4F943E', '#9CC252', '#E8E88C']),
    # porch boards, docks, logs: plum (0-1), brown (2-3), pine wood (4-5), honey (6-7), pale (8-10)
    'mn_wood': pk.make_ramp(['#2A1C3C', '#5C3C46', '#966648', '#CC9658', '#F2C884', '#FFEEC6']),
    # birch bark: slate marks (0-1), blue grey shade (2-4), pale grey (5-6), birch white (7-8), white (9-10)
    'mn_birch': pk.make_ramp(['#2C3450', '#6A7A9E', '#A6B4CC', '#DCE0E2', '#FBF4E4', '#FFFFF6']),
    # skin, every tone: deep brown (1-2), brown (3-4), warm mid tones (5-6), light tan (7), fair (8-9)
    'mn_skin': pk.make_ramp(['#381A2E', '#6E3C34', '#A66A46', '#D69A6A', '#F4C69C', '#FFEAD6']),
    # dark hair: black (0-1), dark brown (2-4), brown (5-6), chestnut light (7-10)
    'mn_hair': pk.make_ramp(['#0C0A20', '#26182E', '#4E3038', '#805444', '#B8865E', '#E8C294']),
    # grey hair: slate (0-2), grey (3-5), silver (6-8), white (9-10)
    'mn_grey_hair': pk.make_ramp(['#3C4058', '#686C82', '#989CAC', '#C4C8D0', '#E6E8E8', '#FFFEF8']),
    # red cloth: plum (0-1), crimson (2-3), red (4-5), warm red (6-7), pink light (8-10)
    'mn_red_cloth': pk.make_ramp(['#3C1240', '#8A1E40', '#D03C3C', '#F46A4E', '#FFA884', '#FFE2CC']),
    # blue cloth, jeans: navy (0-1), denim (2-3), blue (4-5), light blue (6-7), pale (8-10)
    'mn_blue_cloth': pk.make_ramp(['#121C4C', '#25447E', '#4474AE', '#7CA8D4', '#BAD6EC', '#F8F8F2']),
    # the green canoe, green paint and green cloth: ink green (0-1), deep green (2-3), green (4-5), leaf green (6-7), sunlit (8-10)
    'mn_canoe': pk.make_ramp(['#0A2A34', '#0F5440', '#1E8A48', '#58BC54', '#B2E278', '#F4FCC8']),
    # violet cloth: ink violet (0-1), plum (2-3), violet (4-5), lilac (6-7), pale (8-10)
    'mn_violet_cloth': pk.make_ramp(['#241A56', '#4E3484', '#8258B0', '#B692D4', '#E2CAEC', '#FFF6FA']),
    # roofs, iron, boots, tyres: ink (0-2), slate (3-5), sheen (6-7), pale (8-10)
    'mn_iron': pk.make_ramp(['#0A0E28', '#1E2A46', '#3C4C68', '#70829A', '#B2BEC8', '#F2EEE0']),
    # canvas packs, tents, hats of straw: violet brown (0-1), brown (2-3), tan (4-5), canvas (6-7), cream (8-10)
    'mn_canvas': pk.make_ramp(['#46345A', '#7E5E60', '#B8906A', '#E4C084', '#FBE4B0', '#FFFAE0']),
    # this picture's own. A night sky with rain coming: ink blue (0-1), deep blue (2-3), violet blue (4-5), slate lilac (6-7)
    'mn_porch_sky': pk.make_ramp(['#0B1440', '#152468', '#293E8C', '#5063A6', '#8F96C4', '#F2E4DC']),
    # the porch's back wall and whatever stands in its lamplight: plum (0-1), russet (2-4), amber (5-6), honey (7-8), cream (9-10)
    'mn_porch_wall': pk.make_ramp(['#33204A', '#743F4E', '#B86B44', '#EBA24C', '#FFD480', '#FFF6D6']),
    # the lake at night: blue black (0-1), navy (2-3), slate blue (4-5), steel (6-7), pale (8-10)
    'mn_porch_water': pk.make_ramp(['#080E2C', '#0F1E4E', '#1F3C78', '#4A6EA4', '#93B2D0', '#EAF0EC']),
    # the porch's light on that water: navy (0-1), plum (2-3), russet (4-5), amber (6-7), honey (8-10)
    'mn_porch_gleam': pk.make_ramp(['#0F1E4E', '#45305E', '#A2554C', '#EC963F', '#FFCE70', '#FFF2BC']),
    # night grass and the light that falls on it: blue green (0-2), olive (3-5), amber green (6-8)
    'mn_porch_grass': pk.make_ramp(['#0C2240', '#16403F', '#3E5C3C', '#8C8640', '#DDBB5C', '#FFE9A4']),
})
FINE = ('mn_porch_sky',)          # ramps laid in quarter steps; the others in half steps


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
    """A painting kept as ramp and step for each pixel instead of colour, so that light (a shaft of sun, a lamp, a
    shadow) can be laid on afterwards along each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def sprite(self, rows, x0, foot, legend, flip=False, light=0.0):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, legend[ch][0], legend[ch][1] + light)

    def lay(self, im, lift=None, only=None):
        """Colour it over im. lift: steps added per pixel; only: the ramps that take the lift."""
        for i, name in enumerate(self.names):
            on = self.name == i
            s = self.step
            if lift is not None and (only is None or name in only):
                s = s + lift
            im[on] = colours(name, whole(s, 4 if name in FINE else 2))[on]


# ---- the porch

POSTS = (0, 15, 30, 45)                       # the posts' columns: three bays of 14 px
MID = 22.5                                    # the middle of the porch, where the lamp hangs


def box(x0, x1, y0, y1):
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def room(T, P):
    """The lit room behind the screens: the cabin's own board wall, brightest round the lamp and russet in the corners, and the lamp itself: a cord, a wide flat shade, the light under it."""
    top, low = P['top'], P['low']
    d = np.hypot((XX - MID) / 23.0, (YY - low + 14) / 19.0)
    s = 8.2 - 4.4 * np.clip(d, 0, 1.2) ** 1.2 - 0.5 * ((low - YY) % 4 == 3)
    T.put(box(0, 45, top, low), 'mn_porch_wall', np.clip(whole(s, 2), 3, 8))
    for r in range(top, low - 19):
        T.dot(22, r, 'mn_hair', 2.0)
    T.sprite(['.tttTT.', 'ttttTTT', '.YYYYY.'], 19, low - 17, dict(t=('mn_canoe', 2.4), T=('mn_canoe', 3.8), Y=('mn_porch_wall', 10)))


def table(T, P):
    """The table in the middle bay, its green cloth bright under the lamp, two rows of top and one of edge, with cards lying on it: one by itself and the pile."""
    y = P['low'] - 2
    T.put(box(17, 28, y, y), 'mn_canoe', np.where(np.abs(XX - MID) < 4, 5.4, 4.6))
    T.put(box(16, 29, y + 1, y + 1), 'mn_canoe', 4.2)
    T.put(box(16, 29, y + 2, y + 2), 'mn_canoe', 1.6)
    T.sprite(['CCc'], 27, y, CARD)
    T.sprite(['cCC'], 22, y + 1, CARD)

# the people by hand, each pose whole, in letters: h H q hair, s S z skin, its lit and its shaded side, e eye, m mouth, v V w clothes, k a chair, C c x the cards in a hand
CARD = dict(c=('mn_birch', 6.6), C=('mn_birch', 9.0), x=('mn_violet_cloth', 3.6))
WHO = {
    'nan': dict(h=('mn_grey_hair', 5.0), H=('mn_grey_hair', 7.6), q=('mn_grey_hair', 3.2), z=('mn_skin', 5.8), s=('mn_skin', 7.4), S=('mn_skin', 8.6), e=('mn_hair', 2.6), m=('mn_skin', 5.0), l=('mn_skin', 3.8),
                w=('mn_violet_cloth', 2.2), v=('mn_violet_cloth', 4.2), V=('mn_violet_cloth', 6.0), k=('mn_wood', 1.6), **CARD),
    'ray': dict(h=('mn_hair', 0.8), H=('mn_hair', 2.8), z=('mn_skin', 2.0), s=('mn_skin', 3.2), S=('mn_skin', 4.4), e=('mn_hair', 0.0), m=('mn_skin', 2.2), w=('mn_red_cloth', 2.4), v=('mn_red_cloth', 4.0), V=('mn_red_cloth', 5.4), **CARD),
    'may': dict(h=('mn_hair', 1.4), H=('mn_hair', 3.6), q=('mn_hair', 0.8), z=('mn_skin', 4.6), s=('mn_skin', 6.0), S=('mn_skin', 7.2), e=('mn_hair', 0.8), m=('mn_skin', 4.2), w=('mn_blue_cloth', 2.6), v=('mn_blue_cloth', 4.6), V=('mn_blue_cloth', 6.8), k=('mn_wood', 1.6), **CARD),
}
NAN = {
    'rest': ['...hHHh......', '..hhHHHh.....', '.hhhhsSS.....', 'qhhssesS.....', 'qqhzssssS....', '.hhzsssS.....', '..qzzmS..CC..', '...zzsV.CCxCC', '.wvvvvvVCCxCC', 'wvvvvvvVCxCCx', 'wvvvvvvvCxCx.', 'wwvvvvvVVSS..', 'kwwvvvVVs....', 'kwwvvvv......'],
    'up': ['...hHHhS.....', '..hhHHsSS....', '.hhhhsesS....', 'qhhhssssSS...', 'qqhzsssSS....', '.hhzsssm.....', '..qzzsS..CC..', '...zzsV.CCxCC', '.wvvvvvVCCxCC', 'wvvvvvvVCxCCx', 'wvvvvvvvCxCx.', 'wwvvvvvVVSS..', 'kwwvvvVVs....', 'kwwvvvv......'],
    'laugh': ['..hHHhSS.....', '.hhHHsSSS....', '.hhhssllSS...', 'qhhhsssssS...', 'qqhzsssmS....', '.hqzzmmS.....', '..qzzs.......', '..wzsV...CC..', '.wvvvvVVCCxCC', 'wvvvvvvVCCxCC', 'wvvvvvvVCxCCx', 'wwvvvvvvCxCx.', 'kwwvvvVVVSS..', 'kwwvvvv..s...'],
}
RAY = {
    'rest': ['....hhhhh....', '...hhhhHHh...', '...hssssSh...', '...sesSseS...', '...ssssSSS...', '...zssmmsS...', 'CC..zssss....', 'CCxCCwssVVV..', 'CCxCCxvvvVVV.', 'xCCxCxvvvvVV.', '.xSSzwvvwsSS.'],
    'smile': ['....hhhhh....', '...hhhhHHh...', '...hssssSh...', '...essSesS...', '...ssssSSS...', '...zmssmsS...', 'CC..zmmss....', 'CCxCCwssVVV..', 'CCxCCxvvvVVV.', 'xCCxCxvvvvVV.', '.xSSzwvvwsSS.'],
}
MAY = {
    'rest': ['.....hHHh.....', '....hHHhhh....', '....SSshhhh...', '...Sesshhhq...', '...SsssshhqQ..', '....Smszh.qq..', '..CC..zz..q...', 'CCxCCVzz......', 'CCxCCVvvvw....', 'xCCxCVvvvvw...', '.xCxCvvvvvw...', '..SSVvvvvww.k.', '....svvvvww.k.'],
    'fewer': ['.....hHHh.....', '....hHHhhh....', '....SSshhhh...', '...Sesshhhq...', '...SsssshhqQ..', '....Smszh.qq..', '..CC..zz..q...', '.CxCCVzz......', '.CxCCVvvvw....', '.CCxCVvvvvw...', '..CxCvvvvvw...', '..SSVvvvvww.k.', '....svvvvww.k.'],
    'glad': ['.....hHHh.....', '....hHHhhh....', '....SSshhhh...', '...eSsshhhq...', '...SssmshhqQ..', '....mmszh.qq..', '..CC..zz..q...', '.CxCCVzz......', '.CxCCVvvvw....', '.CCxCVvvvvw...', '..CxCvvvvvw...', '..SSVvvvvww.k.', '....svvvvww.k.'],
    'reach': ['....hHHh......', '...hHHhhh.....', '...SSshhhh....', '..Sesshhhq....', '..SsssshhqQ...', '...Smszh.qq...', '.CC..zz..q....', 'CxCCVzz.......', 'CxCCVvvvw.....', 'VVVVvvvvvw....', 'wwwVvvvvvw....', '...vvvvvvww.k.', '....vvvvvww.k.'],
}


def who_does(p):
    """The story, pose by pose: (grandmother, father, girl, how far the girl's hand is out: 0, 1 part of the way, 2 at the pile, whether it holds a card)."""
    nan = 'up' if p in (10, 11, 20) else 'laugh' if 12 <= p <= 19 else 'rest'
    ray = 'smile' if 11 <= p <= 21 else 'rest'
    hand = {6: (1, 1), 7: (2, 1), 8: (2, 0), 9: (1, 0), 23: (1, 0), 24: (2, 0), 25: (2, 1), 26: (1, 1)}.get(p, (0, 0))
    may = 'reach' if hand[0] else 'glad' if 12 <= p <= 20 else 'fewer' if 6 < p < 27 else 'rest'
    return nan, ray, may, hand


def people(T, P, p):
    """The three at the table, the father behind it, each in the pose the story asks for."""
    low = P['low']
    nan, ray, may, (out, card) = who_does(p)
    T.sprite(RAY[ray], 16, low - 3, WHO['ray'])
    table(T, P)
    T.sprite(NAN[nan], 1, low, WHO['nan'])
    T.sprite(MAY[may], 31, low, WHO['may'])
    if out:                                                            # her arm, level, past the post to the pile; the card in her fingers
        x = 28 if out == 2 else 30
        y = low - 3 - (out == 1)
        for c in range(x, 32):
            T.dot(c, y, 'mn_skin', 6.6)
            T.dot(c, y + 1, 'mn_skin', 4.8)
        T.dot(x, y, 'mn_skin', 7.8)
        if card:
            T.sprite(['CC.', 'cCC'], x - 3, y + 1, CARD)


def veil(im, P):
    """The insect screen: a faint haze over everything in the room, a little stronger in one soft slanting band to a panel, never a grid."""
    u = np.mod(XX, 15) + 0.62 * (YY - P['low'] + 20)
    a = 0.08 + 0.13 * np.exp(-((u - 5.5) / 2.6) ** 2)
    a = (whole(a, 40) * box(0, 45, P['top'], P['low']))[..., None]
    return im * (1 - a) + np.array(rgb('#E8D2B8'), float) * a


def house(T, P):
    """What stands in front of the light: the low roof with its chimney, the eave on one row, the four posts, the rail that caps the low board wall, the dark crawl space, the steps at the lake end. A post ends on the rail and never crosses it."""
    top, low, r0, b = P['top'], P['low'], P['ridge'], P['boards']
    e = top - 1
    if P['chimney']:
        T.put(box(8, 12, P['chimney'], r0 + 1), 'mn_wood', np.where(XX > 10, 1.4, 2.6) + 1.0 * (vn(XX * 1.3, YY * 1.6, 1.4, 3) > 0.6))
        T.put(box(7, 13, P['chimney'], P['chimney']), 'mn_wood', 3.4)
    n = vn(XX / 1.8, YY * 1.7, 1.5, 5)
    T.put((YY >= r0) & (YY < e) & (XX <= 39 + 7.5 * (YY - r0) / max(e - r0, 1)), 'mn_iron', whole(2.8 + 0.6 * (n > 0.68) - 0.6 * (n < 0.3) + 1.2 * (YY == r0), 2))
    T.put(box(0, 47, e, e), 'mn_wood', 4.6)
    for x in POSTS:
        T.put(box(x, x, top, low), 'mn_wood', 1.6)
    T.put(box(0, 46, low + 1, low + 1), 'mn_wood', 6.0)
    T.put(box(0, 45, low + 2, low + 1 + b), 'mn_wood', np.where((YY - low) % 2 == 0, 2.8, 1.8))
    f = low + 2 + b
    T.put(box(0, 45, f, f), 'mn_wood', 0.4)
    for i in range(2):                                             # two treads, each with its dark riser
        T.put(box(46, 48 + 3 * i, f - 1 + 2 * i, f - 1 + 2 * i), 'mn_wood', 5.4 - i)
        T.put(box(46, 47 + 3 * i, f + 2 * i, f + 2 * i), 'mn_wood', 1.2)


# ---- lake and shore

def heavens(T, P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    T.put(YY < N, 'mn_porch_sky', whole(s, 4))

FAR = (3, 3, 4, 3, 3, 4, 5, 4, 4, 3, 4, 6, 5, 4, 5, 4, 3, 4, 5)          # the far pines' heights by hand, from column 45


def far_shore(T, P):
    hz = P['horizon']
    for i, h in enumerate(FAR):
        for y in range(hz - h, hz + 1):
            T.dot(45 + i, y, 'mn_pine', 1.6 if y == hz - h else 0.8)


# a tall white pine at night, by hand: ragged boughs out of step on its two sides, j its moonless inside, k the tufts the sky still finds
PINE = ['.....k......', '.....k......', '.....jk.....', '....jj......', '...kjjk.....', '.....jjjk...', '....jjj..k..', '..kkjjj.....', '.k..jjjjk...', '....jjjjjkk.', '..kjjjj...k.', 'kkjjjjjj....', '...jjjjjjk..', '..jjjjjjjjkk', '.kjjjjjj...k', 'k..jjjjjjk..', '..jjjjjjjjjk', 'kjjjjjjjjjjk', '..jjjjjjjjj.', '.jjjjjjjjjjk', 'kkjjjjjjjj..', '..jjjjjjjjkk']


def pine(T, x, top, rows, flip=False):
    """One of those pines, its tip at (x, top), as many rows of it as show; longer than the drawing, it goes on as the lower boughs."""
    for j in range(rows):
        row = PINE[j] if j < len(PINE) else PINE[14 + (j - len(PINE)) % 8]
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch != '.' and top + j >= 0:
                T.dot(x - (6 if flip else 5) + i, top + j, 'mn_pine', 1.5 if ch == 'k' else 0.5)


def lake(T, P):
    hz = P['horizon']
    u = np.clip((YY - hz) / (N - hz), 0, 1)
    n = vn(XX / 7.0, YY * 1.1, 1.0, 4)
    T.put(YY > hz, 'mn_porch_water', whole(4.2 - 2.4 * u + 0.5 * (n > 0.7) - 0.5 * (n < 0.24), 2))


def gleams(T, P, p):
    """The porch's light in the water: level pieces on every second row, broken, dimmer and narrower toward us; they sway a pixel in pairs of rows."""
    x = XX + np.round(0.8 * np.sin(2 * math.pi * p / BEATS + YY // 2 * 1.9))
    dist = YY - P['shore']
    n = vn(x / 4.2, YY * 1.7, 1.0, 12)
    on = (YY >= P['shore']) & (dist % 2 == 1) & (np.abs(x - 22) < 25 - P['narrow'] * dist) & (n > 0.34 + 0.02 * dist) & (T.name == T.index('mn_porch_water'))
    T.put(on, 'mn_porch_gleam', whole(np.clip(7.8 - 0.24 * dist + 1.0 * (n > 0.72) - 0.05 * np.abs(x - 22), 2.5, 9), 1))


def shore(T, P):
    """The grass under the porch with its light on it, and a few hand-laid stones at the water's edge."""
    top, low = np.interp(XX, *zip(*P['bank'])), np.interp(XX, *zip(*P['edge']))
    on = (YY >= top) & (YY <= low) & (XX <= P['edge'][-1][0])
    n = vn(XX, YY * 1.7, 3.4, 6)
    lit = 3.6 * np.exp(-((XX - 22) / 24.0) ** 2) * np.clip((YY - top) / 3.0, 0.2, 1)
    T.put(on, 'mn_porch_grass', whole(1.0 + lit + 1.0 * (n > 0.6) - 0.8 * (n < 0.3), 1))
    for x, y, w in P['stones']:
        T.put(box(x, x + w - 1, y, y + 1), 'mn_iron', np.where(YY == y, 4.6, 2.4))
        T.put(box(x + 1, x + w - 2, y - 1, y - 1), 'mn_iron', 5.6)


def dock(T, P):
    """A short plain dock side on, its deck on one level row, and the rowing boat tied in front of it: high bow to the right, low stern."""
    x, y = P['dock']
    for c in (x + 3, x + 7, x + 11):
        T.put(box(c, c, y + 1, y + 2), 'mn_wood', 1.0)
    T.put(box(x, x + 12, y, y), 'mn_wood', 5.6)
    bx, by = P['boat']
    T.sprite(['...........lL', 'll.......lLL.', 'kLllllllllLk.', '.kkkkkkkkkk..', '..nnnnnnnn...'], bx, by,
             dict(l=('mn_birch', 5.6), L=('mn_birch', 7.4), k=('mn_red_cloth', 3.2), n=('mn_iron', 0.2)))


# ---- moths and rain

# a moth by hand: o and O its wings, b its body. It sits with its wings folded back like a small tent, and flies with them up, level or down
MOTHS = {'sit': ['..b..', '.ObO.', 'OObOo'], 'open': ['..b..', 'OObOO', 'Oo.oO'], 'up': ['O...o', 'OO.oo', '.Obo.'], 'down': ['..b..', 'OOboo', 'O...o']}
MOTH = dict(o=('mn_canvas', 6.8), O=('mn_canvas', 9.4), b=('mn_wood', 3.0))
# where each moth is, pose by pose: (first pose, kind, column, rows above the board wall's rail); it stays until the next entry
FLIGHTS = (
    ((0, 'sit', 32, 17), (5, 'open', 32, 17), (6, 'up', 33, 18), (8, 'down', 35, 19), (10, 'up', 36, 17), (12, 'down', 34, 16), (14, 'open', 32, 17), (15, 'sit', 32, 17)),
    ((0, 'up', 51, 13), (2, 'down', 53, 15), (4, 'up', 52, 18), (6, 'down', 50, 20), (8, 'up', 47, 20), (10, 'down', 44, 18), (12, 'open', 40, 17), (13, 'sit', 40, 17), (21, 'open', 40, 17), (22, 'up', 42, 18), (24, 'down', 45, 16), (26, 'up', 47, 14), (28, 'down', 49, 12), (30, 'up', 50, 11)),
    ((0, 'sit', 3, 18), (16, 'open', 3, 18), (17, 'up', 5, 17), (19, 'down', 7, 18), (21, 'up', 6, 19), (23, 'open', 3, 18), (24, 'sit', 3, 18)),
)


def moths(T, P, p):
    """The moths where FLIGHTS has them at this pose."""
    for part in FLIGHTS:
        _, kind, x, h = [v for v in part if v[0] <= p][-1]
        T.sprite(MOTHS[kind], x, P['low'] - h + 2, MOTH)

# a ring of rain on the water at each of its ages, two poses each, by hand: a flat, broken ring, never closed; l to n the steps it adds to the water
RINGS = (['mnn'], ['.nnm.', 'n...m', '.mnn.'], ['..mnnm..', 'mm....ml', '........', 'm.....mm', '.mnnnm..'], ['...lmmml...', 'lm.......ml', '...........', 'm.........l', '.mm......ml', '...lmmmm...'], ['....llll.....', '.l.........l.', '.............', 'l...........l', '.............', '.ll.......ll.', '....lllll....'])
WET = dict(l=1.0, m=2.0, n=3.2)


def rain(T, P, p):
    """The rings. Each drop is (column, row, pose) where it meets the water: a ring spreads from there and wears away over 10 poses, on the water only."""
    water = T.index('mn_porch_water')
    s = T.step.copy()
    for x, y, t in P['drops']:
        age = (p - t) % BEATS
        if age < 10:
            rows = RINGS[age // 2]
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    c, r = x - len(row) // 2 + i, y - len(rows) // 2 + j
                    if ch in WET and 0 <= c < N and 0 <= r < N and T.name[r, c] == water:
                        T.step[r, c] = min(8, s[r, c] + WET[ch])


def streaks(im, P, p, dark):
    """The rain itself: 3 px a streak, coming down to its drop's place at a slant, 3 rows and 1 column a pose, so that no pixel lights twice; only in front of what is dark."""
    for x, y, t in P['drops'] + P['roof']:
        before = (t - p) % BEATS
        if 1 <= before <= 14:
            for j in range(3):
                r = y - 3 * before + j
                c = x + before - (j > 1)
                if 0 <= r and 0 <= c < N and dark[r, c] and im[r, c] @ (0.299, 0.587, 0.114) < 80:
                    im[r, c] = 0.64 * im[r, c] + 0.36 * np.array(rgb('#A9BCE4'), float)


PLAN = {
    True: dict(top=12, low=33, ridge=5, chimney=1, boards=3, horizon=25, sky=[(0, 1.6), (12, 2.8), (20, 4.2), (25, 5.2)], narrow=0.75,
               bank=((0, 37), (46, 37), (52, 33), (56, 34)), edge=((0, 45), (14, 44), (26, 44.6), (38, 43), (46, 42), (52, 38), (56, 35)), shore=45, dock=(50, 29), boat=(50, 34),
               stones=((2, 45, 5), (11, 44, 3), (31, 44, 4), (43, 42, 5), (51, 39, 3)), pines=((45, -2, 38, False), (36, 1, 8, True)),
               drops=((55, 48, 28), (54, 62, 30), (57, 54, 0), (30, 56, 3), (59, 47, 6), (10, 58, 8), (43, 54, 10), (60, 61, 12), (44, 46, 13), (42, 61, 15), (58, 52, 16), (5, 57, 18), (21, 62, 20), (37, 54, 22), (58, 40, 24)), roof=((30, 8, 6), (15, 10, 11), (38, 9, 14), (22, 7, 19), (5, 9, 26))),
    False: dict(top=30, low=49, ridge=26, chimney=None, boards=2, horizon=41, sky=[(0, 1.4), (20, 2.6), (30, 3.8), (41, 5.2)], narrow=1.5,
                bank=((0, 52), (46, 52), (52, 49), (56, 50)), edge=((0, 57), (14, 56), (26, 56.6), (38, 56), (46, 55), (52, 52), (56, 51)), shore=57, dock=(50, 45), boat=(50, 50),
                stones=((2, 57, 5), (11, 56, 3), (31, 57, 4), (43, 55, 5), (51, 53, 3)), pines=((3, 6, 24, False), (47, 27, 26, True)),
                drops=((57, 59, 28), (30, 61, 30), (42, 62, 1), (4, 62, 4), (59, 60, 7), (30, 61, 10), (42, 62, 12), (4, 61, 14), (55, 54, 16), (54, 62, 18), (6, 61, 24)), roof=()),
}


def frame_at(p, art):
    P = PLAN[art]
    im = np.zeros((N, N, 3))
    R = Tones()
    room(R, P)
    people(R, P, p)
    T = Tones()
    heavens(T, P)
    far_shore(T, P)
    lake(T, P)
    dock(T, P)
    gleams(T, P, p)
    for q in P['pines']:
        pine(T, *q)
    shore(T, P)
    rain(T, P, p)
    T.lay(im)
    R.lay(im)
    im = veil(im, P)
    H = Tones()
    house(H, P)
    H.lay(im)
    dark = ~box(0, 46, P['top'] - 1, P['low'] + 1) & ~box(45, 54, P['low'] + 2, P['low'] + 8) & (art | (YY >= 28) | (XX > 54) | (XX < 10))
    streaks(im, P, p, dark)
    M = Tones()
    moths(M, P, p)
    M.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'porch')

if __name__ == '__main__':
    skies = {'night': [(y, pk.shade('mn_porch_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
