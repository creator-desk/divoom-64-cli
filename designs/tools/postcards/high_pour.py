"""high-pour: a host on a roof in Marrakech who pours mint tea from higher and higher, and then pours the first glass back into the pot; the second design of the Morocco series, for 9 May 2028, on a 64x64 LED panel.

The picture. Late afternoon on a flat roof. The sun is low on the right, behind a corner of the house, so most of the low wall lies in long violet shade and only its left end is still warm. Beyond the wall stand the flat roofs of the town, none of them tall, then the High Atlas in blue with the last of its snow: one broken row along the highest third of the ridge, two on the top peak, none lower down. A man of about sixty with short grey hair and a grey moustache, a white shirt and a dark waistcoat stands at a low brass tray. Two guests sit on low poufs: a young woman with black curls and a coral blouse, and a bald man in a sky-blue shirt. The thread of tea falls in front of blue mountains and violet shade only, never in front of a person.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses, counted here from the first drop). The spout starts just above the glass and goes up in five steps, the last one on his toes; the thread, one column wide and bent by one column, grows from 6 rows to 15. The guests lean back step by step, and at the top his hand comes up under his chin. A crown of foam stands above the rim, the tea stops, and the foam settles to one row. She has waited long enough: she leans in and reaches for it. He puts the pot down, lifts the lid off into his other hand, and his pouring hand is at the glass first. The first glass goes back into the pot, as it is really done, to mix the tea. Her hand goes back to her knee.

How the loop closes. The empty glass is set where it stood, the lid goes back on, the pot is lifted and comes over it, and he begins again. Nothing was lost: what was poured out is in the pot.

The arm. Both bones are 4.5 px in every pose, 9 px to the wrist and at most 12 to the far side of the fist; that length was fixed first and gave the highest pour. The height comes from shoulder, elbow and one row of tiptoe. For the glass he bends from the hips by four columns and two rows. `arm` raises ValueError when a wrist is out of reach.

The face. The light text pair stands on the late sky, a plain gradient that is deep down to row 25 and paler only just over the crest. The pot stays below row 28 at its highest. The people are the same on the art version, seven rows higher, with taller mountains and more of the roof in front.

Facts, each from a page that was read. SBS Food: pour a glass, pour it back into the pot, and do so again, so that the tea mixes; pour from high up, then lower, for the froth. The English Tea Store: start about two inches above the cup and raise the pot; practised servers pour from shoulder height or higher; the fall aerates the tea and makes a light foam. Little Red Cup Tea: the crown of bubbles is the mark of a properly made pot, a high pour is a sign of respect, and that it takes away bitterness is not supported. The Cryosphere (2017): snow lies from November to April or May in the highest parts of the High Atlas. Remote Sensing (2021): above 3500 m the snow season ends at the end of May. Wikipedia: Toubkal, 4167 m, is 63 km south of Marrakech and can be seen from it. The Moroccan building decree of 1964: walls round a roof are at least 1.20 m high on blocks of flats and at most 1.80 m on low houses.

Sizes, at 16 px to the metre. The host is 28 px, 1.75 m; the row more is in his face, so that the moustache, the mouth and the chin each have their own. The seated guests are 23 px with their large heads, 1.4 m, a little too tall. The highest thread is 15 px, 0.9 m, and the spout is then well above his shoulder. The tray stands at 0.35 m. The glass is 4 by 4 px and would be 1.3 px high in life, the pot 8 px and would be 3: both are about three times too large, or nobody could see the foam. The wall behind is 15 px, 0.95 m at the scale of the people, 1.2 m or more where it stands farther back. The mountains are drawn three to six times higher than the 3 to 4 degrees they take up from the town, and nearer.

Where it departs from them. The glass goes back once here and not three times. The glass is green with a gilt rim, because clear glass with gold tea and white foam was a glass of beer. The lid comes right off, because a lid standing open made the pot a silver duck.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'high-pour'
FRAMES, SPEED = 48, 200
META = {"title": "The High Pour", "category": "creative",
        "description": "Late afternoon on a flat roof in Marrakech, with a last line of snow on the Atlas. The host pours mint tea from higher and higher, the guests lean back, and the little glass gets its crown of foam. One of them reaches for it. Too soon: the first glass goes back into the pot, to mix the tea. "
                       "#morocco #minttea #marrakech #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ma_donkeygrey': pk.make_ramp(['#181A28', '#3A3C4E', '#6A6A78', '#9C9A9E', '#D0CAC2', '#F8F2E6']),
    'ma_jutesack': pk.make_ramp(['#3E2C3A', '#745648', '#B08E68', '#DABE90', '#F4E2BC', '#FFF8E2']),
    'ma_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'ma_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ma_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ma_lateroof': pk.make_ramp(['#46263E', '#8A4A48', '#CA8058', '#F0B47A', '#FEDFAE', '#FFF8E4']),
    'ma_lateshade': pk.make_ramp(['#1E1C3E', '#3C345E', '#6A5076', '#A07C8A', '#D6B09E', '#FAE4C8']),
    'ma_minttea': pk.make_ramp(['#4A260E', '#925014', '#D28C1E', '#F4C24A', '#FEE698', '#FFFCE6']),
    'ma_mintsprig': pk.make_ramp(['#0C3A30', '#18684A', '#3A9C64', '#80C88C', '#C4E8BC', '#F4FEEC']),
    'ma_farsnow': pk.make_ramp(['#34467C', '#566CA0', '#8494BC', '#B4B8D0', '#E2DEE2', '#FFFCF4']),
    'ma_semolina': pk.make_ramp(['#6C3E1E', '#A8702C', '#DAA648', '#F4CC78', '#FEE8B2', '#FFFBEA']),
    'ma_workshopdim': pk.make_ramp(['#14141E', '#2C2830', '#504644', '#84745E', '#C6B08A', '#F8ECD0']),
    'ma_lampbrass': pk.make_ramp(['#2E1A12', '#6A4418', '#AE7A20', '#E4B040', '#FEE084', '#FFFCDC']),
    'ma_tileemerald': pk.make_ramp(['#062A2A', '#0C5444', '#1A8660', '#5AB688', '#AAE0BC', '#F2FEF2']),
    'ma_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    # ---- carried over through North Carolina's opener from earlier series, colours unchanged
    'ma_tapchrome': pk.make_ramp(['#1A1C2E', '#424C62', '#788498', '#AEB8C2', '#DEE2E2', '#FFFFFA']),
    'ma_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'ma_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ma_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ma_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ma_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ma_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ma_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('ma_lateroof', 'ma_lateshade', 'ma_workshopdim',)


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

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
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

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


# ---- the plan, in the rows of the face version; the art version stands LIFT rows higher and shows more of the roof in front
LIFT = {False: 0, True: 7}
FLOOR, WALLTOP, WALLFOOT, TABLE = 62, 43, 57, 57                              # the row the shoes stand on, first row of the low wall, its last row, the row of the tray


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


# ---- sky, mountains, roofs
SKY = {False: ((0, 12, 25, 28, 32, 40), (.4, 1.0, 2.2, 2.8, 4.4, 6.0)), True: ((0, 6, 12, 18, 25), (1.6, 3.2, 5.2, 7.2, 8.6))}
CREST = {False: ((0, 4, 9, 13, 17, 21, 25, 29, 33, 38, 43, 47, 52, 57, 60, 64), (34, 32.4, 30.4, 31.6, 30, 31.8, 33.4, 32.6, 34.2, 35, 34.4, 36, 36.4, 36.4, 35.8, 35.4)),
         True: ((0, 4, 9, 13, 17, 21, 25, 29, 33, 38, 43, 47, 52, 57, 60, 64), (22, 20, 16.6, 18.4, 15.4, 18, 21, 19.6, 22.4, 24, 22.4, 25, 23, 25.4, 24, 26.4))}


def far(T, art, u):
    T.put(YY >= 0, 'ma_lateshade', whole(np.interp(YY, *SKY[art]), 4))
    x = XX
    top = np.round(np.interp(x, *CREST[art]) + 1.1 * (vn(x / 2.1, 0 * x, 1.0, 3) - .5))
    d = YY - top
    hill = d >= 0
    # ribs run down from the crest to both sides: a lit and a shaded face on each
    rib = np.sin(x * .74 + d * .42 + 2.4 * vn(x / 6.0, 0 * x, 1.0, 7)) + .5 * np.sin(x * 1.6 - d * .5)
    T.put(hill, 'ma_farsnow', whole(2.4 + .5 * np.clip(rib, -1, 1) + .06 * d, 2))
    # the last of the snow: one broken row on the highest third of the ridge, two on the top peak, none lower down
    high = top <= (18 if art else 31)
    snow = hill & high & (d < 1 + (np.abs(x - 17) <= 1)) & ((np.abs(x - 17) <= 1) | (rib > -.55))
    T.put(snow, 'ma_farsnow', whole(8.4 + .6 * np.clip(rib, -1, 1), 2))
    # foothills, then the flat roofs of the town, none of them tall
    low = np.round(37.4 + 1.2 * np.sin(x / 8.0 + 2) - u)
    T.put(YY >= low, 'ma_farsnow', whole(1.6 + .04 * (YY - low), 2))
    for a, b, h, n, t in ROOFS:
        y = WALLTOP - h - u
        T.put(box(a, y, b, WALLTOP - u), n, t)
        T.put(box(a, y, b, y), n, t + 1.4)
        T.put(box(b, y + 1, b, WALLTOP - u), n, t - 1.0)
    for a, y in ((1, 40), (15, 41), (61, 39)):
        T.dot(a, y - u, 'ma_lateshade', 1.4)


#        first and last column, height over our own wall, ramp, tone: some still in the sun, most in the shade
SUNNY, SHADY = 'ma_lateroof', 'ma_lateshade'
ROOFS = ((0, 7, 6, SUNNY, 4.2), (6, 11, 3, SHADY, 4.8), (12, 19, 4, SUNNY, 4.8), (20, 27, 5, SHADY, 4.2), (26, 32, 2, SHADY, 3.4), (33, 41, 3, SHADY, 2.8), (42, 48, 2, SHADY, 3.6), (49, 57, 4, SHADY, 3.2), (57, 63, 6, SUNNY, 3.8))


# ---- our own roof
def edge(y):
    """The column at which the shade begins on row y: the sun is low on the right, behind a corner of the house."""
    return 16.5 - .55 * (y - WALLTOP)


HERB = dict(L=('ma_mintsprig', 5.2), l=('ma_mintsprig', 3.8), d=('ma_mintsprig', 2.0), r=('ma_lateroof', 3.0), c=('ma_lateroof', 2.2), C=('ma_lateroof', 1.4))
TUB = ['...LL.....',
       '.LLlL.LL..',
       'LLlldLLlL.',
       'lldLLlldl.',
       '.dLLldLLld',
       '..dldddd..',
       '.rrrrrrrC.',
       '..ccccccC.']


SMALL = ['..LL.', '.LlLL', 'LldLl', 'lLldl', '.dldd', '.rrrr', '.cccc']


def roof(T, art, u):
    y = YY + u
    wall = (y >= WALLTOP) & (y <= WALLFOOT)
    grain = vn(XX / 3.0, y / 1.6, 1.0, 31) - .5
    T.put(wall, 'ma_lateshade', whole(2.6 + .5 * grain + .03 * (y - WALLTOP), 4))
    sun = wall & (XX < np.round(edge(y)))
    T.put(sun, 'ma_lateroof', whole(5.2 + 1.0 * grain - .03 * (y - WALLTOP), 4))
    T.put(y == WALLTOP, 'ma_lateshade', 3.75)
    T.put((y == WALLTOP) & (XX < edge(WALLTOP)), 'ma_lateroof', 7.6)
    T.put(y == WALLTOP + 1, 'ma_lateshade', 3.25)
    T.put((y == WALLTOP + 1) & (XX < edge(WALLTOP + 1)), 'ma_lateroof', 6.2)
    floor = y > WALLFOOT
    T.put(floor, 'ma_lateroof', whole(5.0 + .5 * (vn(XX / 6.0, y / 1.1, 1.0, 33) - .5) + .06 * (y - WALLFOOT), 4))
    T.put(y == WALLFOOT + 1, 'ma_lateroof', 3.6)
    for a, b in ((0, 14), (15, 28), (27, 45), (42, 56)):                      # everybody's shade falls to the left along the floor
        T.put((y == FLOOR) & (XX >= a) & (XX <= b), 'ma_lateroof', 3.0)
        T.put((y == FLOOR - 1) & (XX >= a + 2) & (XX <= b), 'ma_lateroof', 3.6)
    if art:
        T.sprite(TUB, 55, 63, HERB)
    else:
        T.sprite(SMALL, 59, FLOOR, HERB)


# ---- the tray on its low stand, the glass and the pot
METAL = dict(k=('ma_donkeygrey', 3.0), B=('ma_tapchrome', 8.0), W=('ma_tapchrome', 9.8), b=('ma_tapchrome', 5.8), d=('ma_tapchrome', 3.4), s=('ma_tapchrome', 8.0), t=('ma_tapchrome', 5.0), h=('ma_tapchrome', 2.4))
#      the fist closes on the handle: column 9, row 4 of the sprite
POT = {'level': ['.....k....',
                 '....BBb...',
                 's..BWBbb..',
                 'ss.dddddhh',
                 '.sBBBbbb.h',
                 '.tBWBbbbhh',
                 '..tBBbbd..',
                 '...ddddd..'],
       'open': ['s..kkkkk..',
                'ss.BBBbbtt',
                '.sBBBbbb.t',
                '.tBWBbbbtt',
                '..tBBbbd..',
                '...ddddd..'],
       'tip': ['......k...',
               '....BBbb..',
               '...BWBbbhh',
               's.dddddb.h',
               'ssBBBbbbhh',
               '.sBWBbbd..',
               '..tBbbd...',
               '....dd....']}
HOLD = {'level': (9, 4), 'open': (9, 2), 'tip': (9, 3)}


def pot(T, how, fx, fy, u):
    """The pot with its handle in a fist at column fx, row fy."""
    c, r = HOLD[how]
    rows = POT[how]
    T.sprite(rows, fx - c, fy - r + len(rows) - 1 - u, METAL)


def lid(T, x, y):
    """The lid by itself, a flat dome that hangs from a hand by its knob; x: its first column, y: its upper row."""
    T.sprite(['.k..', '.Bb.', 'BBbd'], x, y + 2, METAL)


GX = 33                                                                       # first column of the glass
BRASS = 'ma_lampbrass'


def tray(T, u):
    T.put(along((32, TABLE + 1 - u), (31, FLOOR - u), .6), 'ma_darkwood', 3.0)
    T.put(along((45, TABLE + 1 - u), (46, FLOOR - u), .6), 'ma_darkwood', 3.0)
    T.put(box(30, TABLE - u, 47, TABLE - u), BRASS, 6.6)
    T.put(box(31, TABLE + 1 - u, 46, TABLE + 1 - u), BRASS, 3.6)


def glass(T, x, foot, level, foam):
    """The small green glass, four columns and four rows, its last row on row `foot`. level: rows of tea in it, 0 to 2; foam: 1 inside the gilt rim, 2 a full row, 3 a crown over that row."""
    for j in range(4):
        for i in range(4):
            side = i in (0, 3)
            if j == 3 and foam > 1:
                T.dot(x + i, foot - j, 'ma_semolina', 8.0)
            elif j == 3 and side:
                T.dot(x + i, foot - j, *RIM)
            elif j == 0 or side:
                T.dot(x + i, foot - j, 'ma_tileemerald', 5.4 if i == 0 else 4.4)
            elif j <= level:
                T.dot(x + i, foot - j, *TEA)
            elif foam and j == level + 1:
                T.dot(x + i, foot - j, 'ma_semolina', 8.0)
            else:
                T.dot(x + i, foot - j, *DARK)
    if foam > 2:
        T.put(box(x + 1, foot - 4, x + 2, foot - 4), 'ma_semolina', 9.0)


RIM = (BRASS, 7.6)
TEA, DARK = ('ma_minttea', 4.8), ('ma_tileemerald', 1.8)                      # tea in the glass, and its inside where it is empty
#        the same glass tipped over: its foot at the upper right in the fist, its mouth with the gilt rim at the lower left
TIPPED = ['..GG', '.GTT', 'RttG', '.RRG']


def tipped(T, x, y, level):
    T.sprite(TIPPED, x, y + 3, dict(G=('ma_tileemerald', 5.0), R=RIM, t=TEA if level else DARK, T=TEA if level > 1 else DARK))


def thread(T, x0, y0, x1, y1):
    """The tea in the air: one column in every row, from (x0, y0) bent a little to (x1, y1)."""
    n = max(1, y1 - y0)
    for y in range(int(y0), int(y1) + 1):
        f = (y - y0) / n
        T.dot(round(x0 + (x1 - x0) * f ** .5), y, 'ma_minttea', 6.8 if y % 5 else 8.0)


# ---- the people. s skin, n nose, m mouth, e eye, r hair, R lit hair, c cloth, d its shade, a its light, t trousers, u the far leg, k shoe, K far shoe
def ink(ramp, skin, hair, h, cloth, legs, shoe, lit=2.0):
    return dict(s=(ramp, skin), n=(ramp, skin + .5), m=(ramp, skin - .8), q=(ramp, skin - .6), e=('ma_hair', 0), r=(hair, h), R=(hair, h + 1.2), c=cloth, d=(cloth[0], cloth[1] - 1.6), a=(cloth[0], cloth[1] + lit),
                t=legs, u=(legs[0], legs[1] - 1.0), k=shoe, K=(shoe[0], shoe[1] - 1.2))


WHO = {'host': dict(ink('ma_skinchestnut', 5.2, 'ma_donkeygrey', 6.8, ('ma_cloth_white', 8.0), ('ma_jutesack', 3.4), ('ma_hair', 2.4), 1.0),
                    v=('ma_workshopdim', 3.0), V=('ma_workshopdim', 4.0), m=('ma_skinchestnut', 4.7)),
       'she': ink('ma_skinolive', 5.4, 'ma_hair', .8, ('ma_cloth_red', 4.8), ('ma_cloth_white', 6.0), ('ma_hair', 2.6)),
       'he': ink('ma_skincoffee', 4.8, 'ma_skincoffee', 4.8, ('ma_shirtblue', 4.8), ('ma_denim', 2.6), ('ma_hair', 1.0))}
BONE = {'host': 4.5, 'she': 4.2, 'he': 4.4}                                   # both bones of both arms
WIDE = {'host': 1.3, 'she': 1.2, 'he': 1.2}
ARMS = []


def arm(T, who, a, c, side, dim=0.0):
    """A sleeve from shoulder a over the elbow to the wrist c: two bones of one length. side: 1 has the elbow to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d, bone = float(np.hypot(dx, dy)), BONE[who]
    if d > 2 * bone:
        raise ValueError(f'{who}: the wrist at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(bone ** 2 - d * d / 4)) * side
    b = (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h
    ARMS.append((who, a, b, c))
    C, r = WHO[who], WIDE[who]
    up, fore = along(a, b, r), along(b, c, r - .1)
    if who == 'host':
        T.put(shifted(up | fore, 0, 1), C['d'][0], C['d'][1] - dim)
    else:                                                                     # a dark fold between forearm and body
        T.put((shifted(fore, 0, 1) | shifted(fore, -1, 0)) & (YY < c[1] + 1) & (T.name == T.index(C['c'][0])), *C['d'])
    T.put(up, C['a'][0], C['a'][1] - dim - .8 * (who != 'host'))
    T.put(fore, C['a'][0], C['a'][1] - dim)


HOST = ['..rrrrr..',                                                          # the moustache in the tone of the hair, one solid shape centred under the eyes
        '.rRRrrrr.',
        '.rssssrrr',
        '.sessessr',
        '.sssssssq',
        '.ssrrssq.',
        '.srrrrss.',
        '.ssmmsss.',
        '..ssssss.']
CHEST = ['..vvcccvv..',
         '.vvvcccvvv.',
         '.vvvvcvvvv.',
         '.vvvvkvvvv.',
         '.vvvvvvvvv.',
         '.vvvvkvvvv.',
         '.vvvvvvvvv.',
         '..vvvkvvv..',
         '..vvvvvvv..']
LEGS = ['..kkkkkkk..',
        '..ttttttt..',
        '..ttttttt..',
        '..ttt.ttt..',
        '..ttt.ttt..',
        '..ttt.ttt..',
        '..ttt.ttt..',
        '..ttt.ttt..',
        '..ttt.ttt..',
        '.kkkk.kkkk.']
HX = 48                                                                       # first column of his body


def host(T, u, wrist, side, bend=0, rise=0, part='body'):
    """The host, turned half to the left. bend: how many columns the shoulders are over the tray; rise: 1 on his toes; wrist: of the pouring arm."""
    drop = {0: 0, 4: 2}[bend] - rise
    top = 44 + drop
    if part == 'arm':
        arm(T, 'host', (49.2 - bend, top + 1.4 - u), (wrist[0], wrist[1] - u), side)
        return
    C = WHO['host']
    legs = LEGS if not rise else LEGS[:3] + LEGS[3:4] + LEGS[3:]
    if rise:
        legs = legs[:-1] + ['..kkk.kkk..']
    T.sprite(legs, HX, FLOOR - u, C)
    n = 53 - top + (-rise)
    arm(T, 'host', (56.6 - bend, top + 1.4 - u), (58.6, 51.0 - rise - u), -1, .8)
    T.sprite(['ss', 'ss'], 57, 52 - rise - u, C)
    rows = CHEST[:n - 1] + CHEST[-1:] if n < 9 else CHEST
    for j, row in enumerate(rows):
        T.sprite([row], HX - int(round(bend * (1 - j / (len(rows) - 1)))), top + j - u, C)
    T.sprite(HOST, HX + 1 - bend - (bend > 0), top - 1 - u, C)


HEAD = {'she': ['..rrrrr..',
                '.rRrrRrr.',
                'rrrrRrrrr',
                'rRrrsssr.',
                'rrrssses.',
                'rrRsssssn',
                'rrrssmms.',
                '.rr.ssss.'],
        'he': ['..ssss...',
               '.snnsss..',
               '.sssssss.',
               '.sqssses.',
               '.sqsssssn',
               '.ssssmms.',
               '..ssssss.',
               '...ssss..']}
SEATED = ['..cccc...',
          '..ccccc..',
          '.dccccc..',
          '.dccccc..',
          '.dccccc..',
          '.dccccc..',
          '.dccccc..',
          '.dccccc..']
LAP = ['.ttttttttu.',
       '.tttttttttu',
       '........ttu',
       '........ttu',
       '........ttu',
       '........ttu',
       '........kkkK']
POUF = {'she': 'ma_cloth_teal', 'he': 'ma_cloth_rust'}


def guest(T, who, x, u, lean, wrist, side):
    """A guest on a low pouf, turned to the right; x: first column of the hips; lean: columns the shoulders are ahead of the hips (back: below 0); wrist from the shoulder."""
    C = dict(WHO[who])
    n = POUF[who]
    T.put(box(x, 58 - u, x + 7, 62 - u), n, 3.6)
    T.put(box(x + 1, 58 - u, x + 6, 58 - u), n, 4.8)
    T.put(box(x, 62 - u, x + 7, 62 - u), n, 2.4)
    T.sprite(LAP, x, FLOOR - u, C)
    for j, row in enumerate(SEATED):
        T.sprite([row], x + int(round(lean * (1 - j / 7))), 48 + j - u, C)
    low = int(abs(lean) > 2)
    T.sprite(HEAD[who], x - 1 + lean, 47 + low - u, C)
    a = (x + 3.4 + lean * .85, 49.6 + low - u)
    c = (x + 8.2, 54.0 - u) if wrist == KNEE else (a[0] + wrist[0], a[1] + wrist[1])
    arm(T, who, a, c, side)
    return c


def fist(T, who, x, y, rows=('ss', 'ss')):
    T.sprite(list(rows), x, y, WHO[who])


# ---- what happens, counted from the first drop
LAG = 12                                                                      # frame 0 shows the highest pour
#      first pose: fist of his pouring hand (column, row), how far he bends over the tray, is he on his toes
HIS = {0: (44, 48, 0, 0), 3: (44, 45, 0, 0), 5: (44, 42, 0, 0), 7: (44, 39, 0, 0), 9: (44, 37, 0, 0), 11: (44, 36, 0, 1), 16: (44, 37, 0, 0), 17: (44, 43, 0, 0), 18: (47, 53, 0, 0), 19: (43, 45, 0, 0), 20: (36, 51, 4, 0),
       21: (39, 43, 0, 0), 22: (44, 37, 0, 0), 28: (39, 43, 0, 0), 29: (36, 51, 4, 0), 30: (43, 48, 0, 0), 31: (45, 50, 0, 0)}
POTS = {0: 'level', 1: 'tip', 16: 'level', 19: 'open', 30: 'level'}           # the pot: in his hand up to pose 17, on the tray from 18 to 30
LEVEL = {0: 0, 3: 1, 7: 2, 25: 1, 26: 0}                                    # tea in the glass
FOAM = {0: 0, 5: 1, 9: 2, 12: 3, 16: 2, 22: 0}
#      first pose: lean, wrist from the shoulder, side of the elbow
KNEE, CHIN, OUT, NEAR = (5.6, 4.4), (3.6, -.6), (7.2, 1.6), (6.6, 3.4)
HERS = {0: (1, KNEE, 1), 3: (0, KNEE, 1), 5: (-1, KNEE, 1), 7: (-2, KNEE, 1), 11: (-3, KNEE, 1), 16: (-1, KNEE, 1), 17: (1, NEAR, 1), 18: (3, OUT, 1), 24: (2, NEAR, 1), 25: (1, KNEE, 1)}
THEIRS = {0: (0, KNEE, 1), 6: (-1, KNEE, 1), 10: (-2, KNEE, 1), 12: (-2, CHIN, 1), 18: (-1, KNEE, 1), 20: (0, KNEE, 1)}


def scene(p, art):
    q = (p + LAG) % BEATS
    u = LIFT[art]
    if art not in _STILL:
        _STILL[art] = Tones()
        far(_STILL[art], art, u)
        roof(_STILL[art], art, u)
    T = _STILL[art].copy()
    fx, fy, bend, rise = at_pose(HIS, q)
    how, level, foam = at_pose(POTS, q), at_pose(LEVEL, q), at_pose(FOAM, q)
    host(T, u, None, -1, bend, rise)
    tray(T, u)
    if 18 <= q <= 30:
        pot(T, how, 47, 53, u)
    if q <= 20 or q >= 29:
        glass(T, GX, TABLE - 1 - u, level, foam)
    elif q in (21, 28):
        glass(T, fx - 2, fy + 5 - u, level, foam)
    else:
        tipped(T, fx - 5, fy - 1 - u, level)
        if 23 <= q <= 26:
            thread(T, fx - 3, fy + 3 - u, fx - 2, 51 - u)
    host(T, u, (fx + 1.6, fy + .8 - .8 * (bend > 0)), 1 if bend else -1, bend, rise, part='arm')
    if q <= 17 or q == 31:
        pot(T, how, fx, fy, u)
    fist(T, 'host', fx - (18 < q < 31), fy + 1 - u, ('sss', 'sss', 'ss.'))
    if q == 19:
        lid(T, fx - 2, fy + 2 - u)
    elif 20 <= q <= 29:                                                       # in his other hand, at the hip: held by the edge, seen flat from inside, its upper left under the fist
        T.sprite(['.BB.', '.ttB', 'BttB', '.BB.'], 58, 54 - u, METAL)
    if how == 'tip':
        thread(T, fx - 9, fy + 2 - u, GX + 1, TABLE - 2 - level - max(0, foam - 1) - u)
    elif q == 16:
        thread(T, GX + 1, 46 - u, GX + 1, TABLE - 5 - u)                       # the last of it
    for who, x, table in (('he', 4, THEIRS), ('she', 17, HERS)):
        lean, w, side = at_pose(table, q)
        c = guest(T, who, x, u, lean, w, side)
        fist(T, who, int(c[0] + .5), int(c[1] + 1) - (w == CHIN))
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_STILL = {}
_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the high pour')


if __name__ == '__main__':
    skies = {'the late sky': [(y, pk.shade('ma_lateshade', s)) for y, s in ((0, .4), (12, 1.0), (25, 2.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
