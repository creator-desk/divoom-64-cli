"""prairie-chicken-bus: an old yellow school bus stands in the grass of the Nebraska Sandhills at sunrise with a face at every window, and in front of it prairie chickens stamp, puff out their orange cheeks and leap at each other, until a hen walks through the middle of the show without a look; for 21 March 2028, on a 64x64 LED panel.

The picture. We stand outside, low, on the far side of the dancing ground: the birds are near and large, the bus is behind them, whole, and in it sit the people who came to watch. Five windows, five faces: a deep brown one under a plum hat, a pale one with auburn hair, a dark one under a pink hat, a grey-haired one under a teal hat, a tan one with dark brown hair. The bus is plain: no word, no lamp, no sign on it, a little rust along the hem and a bleached patch on the roof. The light comes from the right.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Two cocks stand face to face, stamp, bow and fill their orange cheeks. Both crouch and leap, wings raised, and in the bus one head after another goes up with them. In the air the second cock turns; it lands with its back to the other and dances on for nobody. Only when both are down does a hen stroll in from the left; she passes the first cock, crosses the empty ground and goes right past the second, and never turns her head. As she passes, each cock lets its cheeks down and stands and stares after her, and so does everybody in the bus.

How the loop closes. The hen goes out at the right. The cocks shake their feathers, the second one turns round, both walk back to their places and begin again; the heads in the bus turn back to them one by one. The ground is left to the two of them until the next hen comes.

The face. The clock and the date stand on plain sky with the dark text pair. The bus begins at row 28 and has the size it has on the art version; the birds have it too, and stand two rows lower. The room comes from the ground: the birds' tails stand before the bus's hem instead of below it, the leap is two rows lower, the cocks stand where no raised tail meets a black wheel, and the hen walks along the front, before the cocks, because there is no earth left behind them. On the art version there is a sky with thin clouds and a whole dancing ground, and she walks behind the cocks with a clear row of earth between.

Facts, each from a page that was read. Dusty Trails, North Platte: the group watches the dance from a bus that serves as the blind, is there before sunrise and stays about three hours. Visit North Platte: the tours of 2027 run from 16 March to 17 April. Pheasants Forever in Nebraska: the display lasts from late March to early May, on open, slightly raised ground with short grass. The Konza Prairie research station in Kansas: 16.5 to 18 inches long, ground that is bare or has cover under 15 cm, peak visits of cocks in March, April and May; the cock raises the feathers of its neck, fills the air sacs, lowers its wings and stamps, and short upright flights called flutter-jumps go with it. The Audubon field guide: 16.1 to 18.9 inches; it lowers its head, raises its tail, stamps and may leap into the air. Dimensions.com: 31 to 33.5 cm tall. North Dakota Game and Fish: a short rounded tail and a body barred all over. Wikipedia: 43 cm long, the hen without the orange comb and neck patch; a current school bus of one make 7.8 to 12.7 m long and about 3.3 m high.

Sizes. The bus is 60 px long with its bumpers and 23 high, 7 px to the metre: a short one of about 8.5 m. The near cocks are 19 px from tail to beak for 43 cm, 44 px to the metre, because they stand about six times nearer; the hen is drawn 13 long, smaller than life beside them, paler and greyer, so that nobody takes her for a third cock. In the leap the feet are 7 or 8 px over the ground on the art version, under 20 cm.

Where it departs from them. The faces are drawn 6 px wide where the scale of the bus gives less than 2, or nobody could be seen. The neck feathers are 4 px long, one slanting pair behind the eye that leans over the crown and lies flat along the neck when the cheeks are down. Real cocks stamp far faster than two beats a second. A hen draws the cocks to dance harder; that they stop and stare is our joke. In the week of the picture few hens come yet.

Taken from the opener of Nebraska: most of the ramps `ne_*` and the dark text pair. New here: the ramps `ne_hengrey`, `ne_auburn` and `ne_cloudrose`, `bus`, `riders` with `FACE`, the birds `COCK`, `LEAP`, `HEN` with `barred`, `edge` and `shadow`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'prairie-chicken-bus'
FRAMES, SPEED = 48, 200
META = {"title": "Front-Row Seats", "category": "nature",
        "description": "Sunrise in the Sandhills of Nebraska. An old yellow bus stands in the straw-gold grass with a face at every window, and in front of it two prairie chickens stamp, puff out their orange cheeks and leap at each other. One lands the wrong way round and dances on for nobody. Then a hen strolls right through the show without a look, and everybody, cocks and people, stares after her. "
                       "#prairiechicken #nebraska #pixelart"}
# the series' text pair for this light
TEXT = ('#0A1844', '#4A0C28')

pk.register_ramps({
    # ---- new in this series
    'ne_hidewood': pk.make_ramp(['#140E1C', '#30202A', '#523632', '#84583E', '#C08E62', '#F4D4A4']),
    'ne_cloudrose': pk.make_ramp(['#6C6E98', '#A294AE', '#D0B2B6', '#EECAB0', '#FCE0B6', '#FFF6DC']),
    'ne_cranegrey': pk.make_ramp(['#1C2034', '#3E465C', '#686E80', '#9896A0', '#C8C0BE', '#F6EADE']),
    'ne_strawdawn': pk.make_ramp(['#5A6E9C', '#8C9AB6', '#BCBCC0', '#E4D2B4', '#FAE6B4', '#FFF8DC']),
    'ne_strawgrass': pk.make_ramp(['#33243A', '#664638', '#9E7440', '#D2A852', '#F2D586', '#FFF6CE']),
    'ne_busyellow': pk.make_ramp(['#4A2420', '#8C5018', '#D08C18', '#F4B830', '#FFDC74', '#FFF6CA']),
    'ne_henbrown': pk.make_ramp(['#22162A', '#503428', '#865C3A', '#BC9060', '#E6C89C', '#FEF2DA']),
    'ne_cheekorange': pk.make_ramp(['#6A2A14', '#B4500E', '#EE8414', '#FFB040', '#FFD890', '#FFF4D8']),
    'ne_hengrey': pk.make_ramp(['#2A2230', '#5E4A42', '#967E68', '#CAB090', '#E8D8B8', '#FCF4E0']),
    'ne_auburn': pk.make_ramp(['#2A1420', '#5A2A22', '#8E4628', '#BC6E3A', '#E2A468', '#F8DEB4']),
    'ne_shakepink': pk.make_ramp(['#7A3450', '#B85C7C', '#E88CA4', '#FAB6C0', '#FFDADA', '#FFF8F2']),
    'ne_dunegrass': pk.make_ramp(['#2A3440', '#525A48', '#84845A', '#B8AE76', '#E0D2A0', '#FCF4D4']),
    'ne_blowoutsand': pk.make_ramp(['#523E48', '#8A6A5A', '#BC9672', '#DEBE92', '#F4DEB8', '#FFF8E4']),
    # ---- carried over through Ohio's opener from earlier series, colours unchanged
    'ne_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'ne_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'ne_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'ne_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'ne_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ne_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ne_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ne_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ne_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'ne_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ne_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('ne_cloudrose', 'ne_strawdawn')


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

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out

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


# ---- the plan of each version: the bus's roof row, the row the cocks dance on, the hen's row, how much lower they leap, and the first and last row of the dancing ground
PLAN = {True: dict(roof=14, dance=60, hen=43, leap=0, patch=(39, 63)), False: dict(roof=28, dance=62, hen=63, leap=2, patch=(50, 64))}
SKY = {True: ((0, 8, 16, 24, 32, 36), (0.6, 2.4, 4.6, 6.0, 7.2, 7.8)), False: ((0, 12, 25, 31, 37, 42), (1.4, 1.7, 2.3, 3.2, 4.8, 5.8))}
B = 'ne_busyellow'
H = 'ne_henbrown'


CLOUDS = ((34, 39, 3, .4), (43, 46, 3, .4), (30, 48, 4, .7), (6, 12, 7, .4), (16, 20, 7, .4), (3, 24, 8, .7), (49, 54, 10, .3), (59, 63, 10, .3), (45, 63, 11, .5))      # first and last column, row, how much lighter than the sky


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def disc(x, y, a, b):
    """The pixels of an ellipse round (x, y)."""
    return ((XX + .5 - x) / a) ** 2 + ((YY + .5 - y) / b) ** 2 <= 1


# ---- the land
def land(T, art):
    """Sky with the light coming from the right, low rounded dunes, and straw-gold grass."""
    hor = PLAN[art]['roof'] + 16
    s = np.interp(YY, *SKY[art]) + np.clip((YY - 26 + 24 * art) / 14, 0, 1) * 2.0 * (XX / 63 - .3)
    T.put(YY >= 0, 'ne_strawdawn', whole(s, 4))
    if art:                                                                    # a few thin clouds, rose from below
        for x0, x1, y, c in CLOUDS:
            T.put(box(x0, y, x1, y), 'ne_cloudrose', whole(s + c, 4))
    x = XX
    far = hor - 4.2 - 2.2 * np.sin(x / 10.0 + 2.2) - 1.0 * np.sin(x / 4.9)
    T.put(YY >= np.round(far), 'ne_dunegrass', whole(4.4 + .9 * x / 63, 2))
    near = hor - .8 + 1.8 * np.sin(x / 12.0 + 3.6)
    T.put(YY >= np.round(near), 'ne_strawgrass', whole(5.2 + .7 * (vn(x / 7, YY / 1.5, 1.0, 3) - .5), 2))
    T.put(YY >= hor + 2, 'ne_strawgrass', whole(np.interp(YY, (hor, 63), (4.4 if art else 4.0, 2.8)) + .8 * (vn(x / 5.0, YY / 1.6, 1.0, 5) - .5), 2))


def ground(T, art):
    """The dancing ground: a pale worn patch with a ragged edge of grass."""
    a, b = PLAN[art]['patch']
    w = (YY + .5 - (a + b) / 2) / ((b - a) / 2)
    e = 33 * np.sqrt(np.clip(1 - w * w, 0, 1)) + 5 * (vn(XX / 4.0, YY, 1.0, 9) - .5)
    T.put((np.abs(XX + .5 - 32) < e) & (np.abs(w) < 1), 'ne_blowoutsand', whole((3.6 if art else 3.2) + .7 * (vn(XX / 6.0, YY / 1.4, 1.0, 10) - .5) + .4 * XX / 63, 2))


TUFTS = {True: ((2, 41, 4), (15, 40, 3), (27, 41, 3), (36, 40, 4), (57, 40, 4), (62, 45, 5), (0, 52, 5), (1, 63, 6), (12, 63, 3), (50, 63, 3), (62, 62, 6), (59, 63, 4)),
         False: ((2, 50, 4), (61, 51, 5), (0, 60, 5), (3, 63, 5), (62, 63, 6), (58, 63, 3))}


def tufts(T, art):
    """Bunches of dry grass, three or four bent blades each, lit from the right."""
    for x, y, h in TUFTS[art]:
        for d, k, s in ((-1, h - 1, 3.0), (2, h - 2, 4.6), (0, h, 5.4), (1, h - 1, 6.2)):
            for j in range(max(1, k)):
                T.dot(x + d + (np.sign(d) * (j > k - 2)), y - j, 'ne_strawgrass', s)


# ---- the bus, facing left. x0 its nose, five windows
X0, FIRST, PITCH, WINDOWS = 2, 13, 9, 5


def bus(T, art):
    """An old yellow school bus without a word on it: round roof, a face's room behind every window, a bonnet, two wheels in the grass."""
    y = PLAN[art]['roof']
    x1 = FIRST + PITCH * WINDOWS                                               # its last column
    w0, w1, sk = y + 3, y + 11, y + 18
    fade = .5 * (vn(XX / 6.0, YY / 2.0, 1.0, 21) - .5)
    T.put(box(X0 - 1, sk + 1, x1 - 3, sk + 3), 'ne_strawgrass', 2.4)           # its shade in the grass
    for a, b, r in ((4, 2, 0), (2, 1, 1), (1, 0, 2)):                          # the rounded roof
        T.put(box(FIRST - 2 + a, y + r, x1 - b, y + r), B, whole((8.0, 7.2, 6.2)[r] + fade, 2))
    T.put(box(FIRST - 2, y + 3, x1, sk), B, whole(5.4 + fade, 2))
    T.put(box(X0 + 3, w1 - 1, FIRST - 2, w1 - 1), B, 7.6)                      # the bonnet
    T.put(box(X0 + 1, w1, FIRST - 2, w1), B, 6.8)
    T.put(box(X0, w1 + 1, FIRST - 2, sk), B, whole(5.2 + fade, 2))
    T.put(box(FIRST - 3, y + 5, FIRST - 3, w1 - 2) | box(FIRST - 4, y + 8, FIRST - 4, w1 - 2), 'ne_hidewood', 3.0)   # the windscreen, seen from the side
    T.put(box(X0, w1 + 4, x1, w1 + 4), B, whole(4.4 + fade, 2))                 # one soft crease along the side
    T.put(box(X0, sk, x1, sk), B, 4.0)
    T.put(box(x1, y + 4, x1, sk - 1), B, 8.0)                                  # the sun on its back
    T.put(box(X0 - 1, sk - 1, X0 + 2, sk), 'ne_cranegrey', 3.4)
    T.put(box(x1, sk - 1, x1 + 1, sk), 'ne_cranegrey', 4.4)
    for x, r, s in ((FIRST + 4, sk - 1, 3.4), (FIRST + 5, sk - 1, 3.4), (FIRST + 19, sk - 1, 3.4), (x1 - 3, sk - 1, 3.0), (x1 - 2, sk - 1, 3.0), (x1 - 2, sk - 2, 3.8), (X0 + 1, sk - 3, 3.8)):
        T.dot(x, r, B, s)                                                      # rust along the hem
    T.put(box(FIRST + 14, y, FIRST + 24, y) | box(FIRST + 16, y + 1, FIRST + 21, y + 1), B, 8.6)      # where the sun has bleached the roof
    for i in range(WINDOWS):
        T.put(box(FIRST + PITCH * i, w0, FIRST + PITCH * i + 7, w1), 'ne_hidewood', .4)
    for c in (X0 + 7, x1 - 9):
        T.put(disc(c, sk + 1, 5.1, 5.1) & (YY <= sk), B, 3.4)
        T.put(disc(c, sk + 1, 4.1, 4.1), 'ne_elmbark', 1.2)
        T.put(disc(c, sk + 1, 2.1, 2.1), 'ne_elmbark', 3.8)
        for d, h in enumerate((1, 2, 1, 1, 2, 1, 2, 1, 1, 2)):                 # it stands in the grass
            T.put(box(int(c) + d - 5, sk + 5 - h, int(c) + d - 5, sk + 4), 'ne_strawgrass', 4.0 + (d % 3) * .5)


# ---- the people in the windows. s skin, n nose, m mouth, e eye, h hair or hat, j its lit side, r hair under a hat, c coat
FACE = {'down': ['.hhjj.', 'hhhhjj', 'rrrrrr', 'rssssr', 'sesses', 'ssmmss', '.ssss.'],
        'up': ['.hhjj.', 'hhhhjj', 'rssssr', 'sesses', 'ssnnss', 'ssmmss', '.ssss.'],
        'right': ['.hhjj.', 'hhhhjj', 'rrrsss', 'rrsses', 'rssssn', 'rssmms', '.ssss.'],
        'left': ['.hhjj.', 'hhhhjj', 'sssrrr', 'sessrr', 'nssssr', 'smmssr', '.ssss.']}


def ink(ramp, skin, hair, hat, coat):
    return dict(s=(ramp, skin), n=(ramp, skin + .7), m=(ramp, skin - .8), e=('ne_hair', 0), r=hair, h=hat, j=(hat[0], hat[1] + 1.0), c=coat)


WHO = [ink('ne_skindeep', 4.8, ('ne_hair', 2.4), ('ne_cloth_plum', 4.4), ('ne_paint_red', 4.0)),
       ink('ne_skinrose', 6.8, ('ne_auburn', 4.0), ('ne_auburn', 4.0), ('ne_denim', 4.6)),
       ink('ne_skindeep', 4.0, ('ne_hair', 2.4), ('ne_shakepink', 4.0), ('ne_paint_cream', 6.0)),
       ink('ne_skin', 6.8, ('ne_cranegrey', 8.0), ('ne_cloth_teal', 4.2), ('ne_cloth_green', 4.0)),
       ink('ne_skin', 5.0, ('ne_hair', 2.4), ('ne_hair', 2.4), ('ne_cloth_teal', 3.4))]


RISE, SINK = (8, 9, 9, 10, 7), (13, 13, 14, 15, 15)                              # when each head goes up with the leap, and when it is down again
BACK = (31, 30, 31, 30, 29)                                                   # when each has done looking after the hen


def riders(T, art, p):
    """A face at every window, a clear column on either side; they look at the dance, rise with every leap, and turn after the hen."""
    w1 = PLAN[art]['roof'] + 11
    for i, who in enumerate(WHO):
        x = FIRST + PITCH * i + 1
        up = int(RISE[i] <= p < SINK[i])
        look = 'up' if up else 'down'
        if 15 + i % 2 <= p < BACK[i]:
            look = 'right' if hen_at(p) + 6 > x + 3 else 'left'
        T.put(box(x, w1 - up, x + 5, w1), *who['c'])
        T.put(box(x - 1, w1, x + 6, w1), *who['c'])
        T.sprite(FACE[look], x, w1 - 1 - up, who)


# ---- the birds, facing right. t tail, T its pale tips, p neck feather, q the far one, h crown, e eye, z pale line, i bill, g brown, G lit brown, k bar, w pale belly, y brow, o cheek, O its light, j leg, f foot, x wing's tips, V its edge, U its light
COCK = {'boom': ["TTtTtTT............",
                 "ttttttt............",
                 ".tttttt............",
                 "..tttt........pq...",
                 "...tttGGGg...pq....",
                 "...ttgGGGGGgpqhyh..",
                 "...wGGGGGGGppzzehi.",
                 "..wgGGGGGGGoozzz...",
                 "..ggGGGGGGGooOOoz..",
                 "..kgGGGGGGGoOOOog..",
                 "..kkgGGGGGGGooog...",
                 "...kkggGGgggggg....",
                 ".....wzzwzzw......."],
        'rise': ["TTtTtTT............",
                 "ttttttt............",
                 ".tttttt.......pq...",
                 "..tttt.......pq....",
                 "...tttGGGg..pqhyh..",
                 "...ttgGGGGGppzzehi.",
                 "...wGGGGGGGGgzzzz..",
                 "..wgGGGGGGGGgoozz..",
                 "..ggGGGGGGGGoOOog..",
                 "..kgGGGGGGGGgoogg..",
                 "..kkgGGGGGGGGggg...",
                 "...kkggGGggggg.....",
                 ".....wzzwzzw......."],
        'crouch': ["TTtTtTT............",
                 "ttttttt............",
                 ".tttttt............",
                 "..tttt.GGg....pq...",
                 "...ttGGGGGG..pq....",
                 "..wwGGGGGGGGpqhyh..",
                 "..wgGGGGGGGppzzehi.",
                 "..kgGGGGGGGoOozzz..",
                 "..kkgGGGGGGoOOog...",
                 "...kkggGgggggoo....",
                 "....zwwzwwzz......."],
        'look': [".............hh....",
                 "............hhyh...",
                 "............pzehi..",
                 "...........ppzzz...",
                 "..........GppGGg...",
                 ".....gGGGGGGpGGGg..",
                 "T..gGGGGGGGGGGGGGg.",
                 "TTgGGGGGGGGGGGGGGg.",
                 "TttgGGGGGGGGGGGGGg.",
                 ".ttkgGGGGGGGGGGGgg.",
                 "..tkkgGGGGGGGGGgg..",
                 "....kkgggGGggggg...",
                 ".....wzzwwzzw......"],
        'shake': ["TT.TtTT............",
                 "ttttttt............",
                 ".ttttt..g....p.....",
                 "..ttttg.GgG.pqhh...",
                 "g..ttGGGGGGgphyh...",
                 "..gGGGGGGGGGpzehi..",
                 ".ggGGGGGGGGGgzzz...",
                 "g.gGGGGGGGGGGgzg...",
                 ".kgGGGGGGGGGGGGg.g.",
                 "k.kgGGGGGGGGGGg....",
                 ".kkgGGGGGGGGgg.g...",
                 "...kwggGgggwg......",
                 "..z.wz.wwzw.z......"]}
LEGS = {'both': [".......j..j........", ".......j..j........", ".......ff.ff......."],
        'near': [".......j..j........", ".......j.jj........", ".......ff.ff......."],
        'far': [".......j..j........", ".......jj.j........", ".......ff.ff......."]}
LEAP = {'up': ["...xxx.............",
                 "..xVVVx............",
                 "..xVUUVx...........",
                 "..xVUUUVx.....pq...",
                 "...xVUUUVx...pq....",
                 "...xxVUUUVx.pqhyh..",
                 "Tt..xVUUUUVppzzehi.",
                 "Tttt.xVUUUVGoozzz..",
                 "tttttgVUUUVGoOOoz..",
                 "TttttgGVVVGGoOOo...",
                 "Tt...wwgGGGGGoog...",
                 "......kwgGGGGGg....",
                 "......zwwkwwzz.....",
                 ".......zwwwz.......",
                 "........j...j......",
                 ".........j...j.....",
                 ".........ff..ff...."],
        'down': ["TTtTtTT............",
                 "ttttttt.......pq...",
                 ".tttttt......pq....",
                 "..tttt.GGGg.pqhyh..",
                 "...ttGGGGGGppzzehi.",
                 "...tGGVVVVVVgzzzz..",
                 "...wgVUUUUUUVgooz..",
                 "....VUUUUUUUUVog...",
                 "...VUUUUUUUUVGgg...",
                 "..xVUVUUUVVVGGg....",
                 ".xVxVxVVxwggg......",
                 ".x.xx.xwwwwwz......",
                 ".......zwwwz.......",
                 "........j..j.......",
                 "........j..j.......",
                 "........ff.ff......"]}
HEN = ["........hh...",
       ".......hhehi.",
       ".......pzzz..",
       "......GppzG..",
       "...gGGGGGGGg.",
       "T.gGGGGGGGGGg",
       "TtgGGGGGGGGGg",
       ".tkGGGGGGGGGg",
       "..kkgGGGGGgg.",
       "...kkggGggg..",
       "....zwwwwz..."]
STEP = (["......j..j...", ".....jf..ff.."], [".......jj....", ".......ff...."])


def barred(rows):
    """Short dark bars across the feathers of the body, slanting back and broken, none in line with the next."""
    out = []
    for j, row in enumerate(rows):
        out.append(''.join('k' if c in 'gGU' and (i * 2 - j) % 6 < 2 and _hash((i * 2 - j) // 6, j, 4) > .3 else c for i, c in enumerate(row)))
    return out


COCK = {k: barred(v) for k, v in COCK.items()}
LEAP = {k: barred(v) for k, v in LEAP.items()}
HEN = barred(HEN)


def feathers(ramp=H, up=0.0):
    """What the letters of the birds stand for."""
    return dict(t=(ramp, 1.0), T=(ramp, 7.6), p=(ramp, .8), q=(ramp, 2.6), h=(ramp, 4.0), y=('ne_cheekorange', 4.8), z=(ramp, 8.0), e=(ramp, 0), i=(ramp, 1.6), g=(ramp, 4.6 + up), G=(ramp, 5.6 + up), k=(ramp, 3.6 + up), w=(ramp, 6.8), o=('ne_cheekorange', 4.4), O=('ne_cheekorange', 6.0),
                j=(ramp, 2.8), f=(ramp, 1.8), x=(ramp, 2.4 + up), V=(ramp, 4.0 + up), U=(ramp, 6.4 + up))


# what each cock does, by pose: how it holds itself, where its left column stands, which way it faces; on the face a and b go their own ways, so that no raised tail stands before a black wheel
ACT = {'A': {0: 'boom', 2: 'rise', 3: 'boom', 5: 'crouch', 7: 'up', 9: 'down', 11: 'crouch', 13: 'boom', 14: 'rise', 15: 'look', 25: 'shake', 26: 'rise', 30: 'boom'},
       'a': {0: 'boom', 2: 'rise', 3: 'boom', 5: 'crouch', 7: 'up', 9: 'down', 11: 'crouch', 15: 'look', 26: 'shake', 27: 'rise', 30: 'boom'},
       'B': {0: 'rise', 1: 'boom', 4: 'rise', 5: 'boom', 6: 'crouch', 8: 'up', 10: 'down', 12: 'crouch', 14: 'rise', 15: 'boom', 17: 'rise', 18: 'boom', 22: 'rise', 24: 'look', 28: 'shake', 29: 'rise'}}
ACT['b'] = ACT['B']
WAY = {'A': {0: 13, 7: 12, 9: 9, 11: 3, 26: 6, 27: 10, 28: 13}, 'B': {0: 34, 8: 35, 10: 42, 12: 45, 29: 40, 30: 37, 31: 35},
       'a': {0: 20, 7: 18, 9: 13, 11: 4, 25: 8, 26: 13, 27: 17, 28: 19, 31: 20}, 'b': {0: 41, 10: 38, 29: 41}}
UP = {'up': 7, 'down': 8}                                                     # how high its feet are over the ground in the leap
RIGHT = {'A': {0: 1}, 'B': {0: 0, 10: 1, 29: 0}}
RIGHT.update(a=RIGHT['A'], b=RIGHT['B'])


def shadow(T, x0, x1, y):
    """A bird's shadow, long and soft toward the left."""
    on = box(x0, y, x1, y) | box(x0 - 5, y + 1, x1 - 3, y + 1)
    T.lift(on & T.isa('ne_blowoutsand', 'ne_strawgrass'), -1.0)


def edge(T, on, step=3.4):
    """A dark line round a bird where it stands before another one, so that the two never melt together."""
    ring = shifted(on, 1, 0) | shifted(on, -1, 0) | shifted(on, 0, 1) | shifted(on, 0, -1)
    T.put(ring & ~on & T.isa(H), H, step)


def cock(T, art, p, who):
    x, foot = at_pose(WAY[who], p), PLAN[art]['dance']
    how, right = at_pose(ACT[who], p), at_pose(RIGHT[who], p)
    shadow(T, x + 3, x + 12, foot)
    if how in UP:
        edge(T, T.sprite(LEAP[how], x, foot - UP[how] + PLAN[art]['leap'], feathers(), flip=not right))
        return
    legs = 'both'
    if how in ('boom', 'rise'):
        legs = ('near', 'far')[(p + (who in 'Bb')) % 2]
    low = {'crouch': 1}.get(how, 0)
    on = T.sprite(LEGS[legs][low:], x, foot, feathers(), flip=not right)
    edge(T, on | T.sprite(COCK[how], x, foot - 3 + low, feathers(), flip=not right))


def hen_at(p):
    """The left column of the hen that walks through, five columns a pose, at pose p; she sets off when both cocks are down."""
    return 5 * (p - 14)


def hen(T, art, p):
    """She strolls past both cocks and out at the right: behind them on the art version, on the face in front."""
    foot, x = PLAN[art]['hen'], hen_at(p)
    if -13 < x < N:
        shadow(T, x + 2, x + 9, foot)
        fur = feathers('ne_hengrey', .4)
        on = T.sprite(STEP[p % 2], x, foot, fur)
        edge(T, on | T.sprite(HEN, x, foot - 2, fur), 2.0)


def still(art):
    if art not in _STILL:
        T = Tones()
        land(T, art)
        ground(T, art)
        bus(T, art)
        tufts(T, art)
        _STILL[art] = T
    return _STILL[art]


_STILL = {}


def scene(p, art):
    p %= BEATS
    T = still(art).copy()
    riders(T, art, p)
    if art:
        hen(T, art, p)
    for who in 'AB' if art else 'ab':
        cock(T, art, p, who)
    if not art:
        hen(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the dancing ground')


if __name__ == '__main__':
    sky = {'straw dawn': [(int(r), pk.shade('ne_strawdawn', s)) for r, s in zip(*SKY[False])]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=sky)
    pk.finish(problems, code)
