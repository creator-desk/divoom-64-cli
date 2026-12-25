"""songkran-street: on the first day of Songkran two big buckets of water cancel each other out beside Chiang Mai's old moat, and one thin squirt from the smallest child leaves nobody dry; Water Festival, for the Thailand series, 13 April 2028, on a 64x64 LED panel.

The picture. Hot midday under old trees. An open yellow pickup stands at the kerb, seen from the side and cut by the left edge behind its cab. On its bed stand three friends in flowered shirts: the first by the cab, with a bun, in violet; the second with both forearms on the rim of an open blue barrel, in lime; the third at the back, in red, with an orange bucket. Behind the tailgate a second barrel carries a wide pink tub, full to the brim. On the pavement opposite stand a mother in pink with a violet bucket, a father in blue with a lime one, and between them and the truck the smallest child, with a fringe and a yellow swim shirt, holding a water toy, a clear blue tank on a pink body, in front of the chest with both hands. Behind them lie the still green moat and a worn corner of the old brick wall.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The friend in red and the mother throw their buckets at the same moment. The two arcs touch in mid-air, open into a crown and fall in strands into the family's basin. Everybody stares; nobody is wet. Then the child, whom nobody has been watching, gives one thin squirt, a bent line of drops over the calm water. It comes down on the rim of the pink tub, which wobbles once and then goes over on its side and pours over all three friends. The friend in red pushes it back, too hard, and the rest goes in three long arcs over child, mother and father. Everybody laughs, the child last, as surprised as the others.

How the loop closes. The tub is set upright and filled again with two buckets from the open barrel, the mother dips hers into the basin that the first water fell into, the heat dries shirts and hair, and both sides stand ready again with full buckets, as in frame 0.

The face. Clock and date stand on the canopy of the old trees in deep shade, in the light text pair, behind the digits in two close tones. Its lower edge ends about row 27; wall, moat, people and all the water lie below it. The art version stands nine rows higher: the canopy has small patches of light between its leaves, and the street lies open in front, with a few wet patches that mirror truck, trunk and shirts.

Songkran is also a time of quiet visits home and of paying respect to elders, with a little scented water over their hands, which this picture leaves out on purpose.

Facts, each from a page that was read. Wikipedia on Songkran in Thailand: the festival is held every year on 13 April, with the holiday running on to the 15th; it marks the sun's passage into Aries, the traditional new year; water stands for washing away bad luck, families come home, and there are water fights along Chiang Mai's moat. The travel site alittleadrift.com: pickups full of people creep round the moat for hours, throwing buckets at walkers and being soaked by them; barrels of water stand along the way, and buckets are the main tool. Nomado's page on the walls and the moat: the moat is roughly 20 metres wide with trees along its banks, a raised square bastion stands at each of the four corners, and what is old is worn brick in uneven courses. Wikivoyage: the moat runs for about 6.5 km, some 1.6 km a side, and the wall is left in pieces at the gates and corners. WeatherSpark: April is the hottest month there, with an average high of 97 F, 36 C. Wikipedia on a common mid-size pickup: 4.9 to 5.3 m long and 1.7 to 1.9 m high. Wikipedia on drums: the common size holds 200 litres, and plastic ones are blow-moulded. A seller's listing for such a drum, seen in search results only: 0.92 m high and 0.59 m across.

Sizes, at about 11 px to the metre. The grown-ups are 19 px, 1.7 m, those on the truck hidden below the hip by its side; the child is 14 px, 1.3 m, with a head as large as the others' so that the face can be read. The roof of the cab is 19 px up, 1.7 m; of the truck's length of some 5.3 m the picture has 3.5 m, which is 38 px. The barrels are 7 px across, 0.64 m, and stand up to 9 px over the bed. The buckets are 5 px wide and 4 high, 0.45 m, about half as large again as real ones; the tub is 9 px across, 0.8 m, in every position; the water toy, 5 px, is some two times life size.

Where it departs from them. A real tub of that size would not be moved by one thin squirt; that it is, is the joke. The moat is drawn 13 rows high from a raised eye, which makes it look narrower than it is. The brick is cleaner and warmer than the old wall. Street, truck and people are our own and copy no real ones.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'songkran-street'
FRAMES, SPEED = 48, 200
META = {"title": "Water Festival", "category": "holiday",
        "description": "Songkran, the Thai new year, under the old trees by Chiang Mai's moat. Friends on a pickup and a family on the kerb throw their buckets at the very same moment, and the water meets in the middle and drops neatly into a basin. Nobody is wet. Then the smallest child gives one thin squirt, a brimming tub starts to rock, and nobody is dry. "
                       "#songkran #thailand #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'th_hornblack': pk.make_ramp(['#0C1020', '#262C3C', '#565C68', '#98988E', '#DEDAC2', '#FFFCEC']),
    'th_jungleshade': pk.make_ramp(['#081C28', '#123834', '#245E44', '#528A50', '#98BC6C', '#E4ECB4']),
    'th_awninglime': pk.make_ramp(['#184430', '#347434', '#74AC34', '#B6D84E', '#E6F294', '#FCFFDC']),
    'th_awningpink': pk.make_ramp(['#501440', '#9C2064', '#E23E86', '#FF80AC', '#FFBCCA', '#FFF0EC']),
    'th_awningsky': pk.make_ramp(['#143A68', '#1E6C9C', '#3AA4CC', '#84D0DE', '#C6ECE6', '#F4FEF6']),
    'th_middayhot': pk.make_ramp(['#10509C', '#2482C6', '#5CB0DE', '#A0D6E8', '#DAEEEA', '#FFFDF2']),
    'th_splash': pk.make_ramp(['#1E6494', '#3E9ABE', '#7CC8D6', '#B6E6E4', '#E2F8F0', '#FFFFFC']),
    'th_moatwall': pk.make_ramp(['#42202E', '#7E4040', '#BC7452', '#E6AC74', '#FAD8A6', '#FFF6E0']),
    'th_greenbay': pk.make_ramp(['#08344C', '#0E6668', '#2A9C88', '#70CCA4', '#BEEABE', '#F8F8D8']),
    'th_mangoflesh': pk.make_ramp(['#8C3C10', '#D27412', '#F8A420', '#FFC842', '#FFE684', '#FFFAD8']),
    'th_coconutrice': pk.make_ramp(['#5E5468', '#948A92', '#C6BCB2', '#E8E0CE', '#FAF6E6', '#FFFFFA']),
    'th_dryfield': pk.make_ramp(['#3E2C32', '#74563E', '#AE8850', '#D8B870', '#F2DDA4', '#FFF8DC']),
    'th_yardnoon': pk.make_ramp(['#503C46', '#8A6C60', '#C09E80', '#E4CAA4', '#F8EACA', '#FFFDF0']),
    'th_parasolred': pk.make_ramp(['#4A1428', '#922434', '#D64A3E', '#F6845E', '#FFC09A', '#FFF0DC']),
    'th_parasolteal': pk.make_ramp(['#0E3446', '#146468', '#2C9A8E', '#70C8AE', '#BCE8CC', '#F6FCE8']),
    'th_parasolviolet': pk.make_ramp(['#2A1A50', '#563482', '#8A5CB6', '#BC92D4', '#E2C8E8', '#FCF4F8']),
    'th_showergold': pk.make_ramp(['#5C4418', '#A07C14', '#E4B81C', '#FCDC4A', '#FFF092', '#FFFCDA']),
    'th_leafmorning': pk.make_ramp(['#1C4234', '#42703C', '#82A048', '#C2CA6E', '#F2E8A4', '#FFFBDE']),
    'th_noodleboat': pk.make_ramp(['#1A1220', '#422428', '#74402E', '#AE7244', '#E2B274', '#FCEBC0']),
    'th_skinfair': pk.make_ramp(['#38202E', '#744A3C', '#B47C54', '#E0AE7C', '#F8D6AC', '#FFF2DC']),
    'th_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'th_skinbrown': pk.make_ramp(['#26121F', '#54302C', '#8A5436', '#B87E52', '#E0B082', '#FCE4C2']),
    'th_skindark': pk.make_ramp(['#1A0E1C', '#3C2026', '#66402E', '#946442', '#C49870', '#F2D6B2']),
    # ---- carried over through Nebraska's opener from earlier series, colours unchanged
    'th_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'th_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'th_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
})
# drawn in quarter steps
FINE = ('th_middayhot', 'th_leafmorning',)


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

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out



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


# ---- the plan. Truck, people and water are one drawing in the rows of the face; the art version stands UP rows higher and shows more of the street
UP = {True: 9, False: 0}
WALL_TOP, MOAT, BANK, GROUND = 28, 33, 46, 59                                 # first rows of the old wall, the moat, the near bank; the row the tyres stand on


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def lay_down(T, R, up):
    """Everything painted in R over T, moved up by some rows."""
    for i, n in enumerate(R.names):
        on = shifted((R.step >= 0) & (R.name == i), 0, -up)
        T.put(on, n, np.roll(R.step, -up, 0))


# ---- the street under the trees
def canopy(T, art):
    """The old trees along the moat: broad calm masses of leaves in deep shade with a ragged lower edge, and one thick trunk at the left behind the cab, out of the way of the water."""
    u = UP[art]
    line = ((0, 17), (8, 15), (16, 13), (24, 14), (31, 12), (39, 14), (47, 15), (55, 14), (63, 16)) if art else ((0, 27), (9, 28), (16, 26), (30, 27), (40, 28), (50, 27), (56, 26), (63, 27))
    edge = np.interp(XX, *zip(*line)) + 2.6 * (vn(XX / 2.4, 0 * XX, 1.0, 3) - .5)
    trunk = box(0, 0, 3, BANK - u) & (XX <= 3 - (YY + u < 34))
    T.put(trunk, 'th_noodleboat', whole(2.8 + 1.2 * (XX < 1) - .8 * (XX > 1) + .8 * (vn(XX / 1.2, YY / 4.0, 1.0, 9) > .6), 2))
    on = YY < np.round(edge)
    s = np.interp(YY, (0, 12, 25, 31), (1.5, 1.9, 2.5, 3.4)) + .6 * art
    mass = vn(XX / 6.0, YY / 4.0, 1.0, 21)
    if art:
        lit = (mass > .5) & ~shifted(mass > .5, 0, 1)
        s = s + .9 * (mass > .5) - .5 * (mass < .28) + 1.1 * lit
    else:
        s = s + np.where(box(9, 0, 55, 25), .35 * (mass > .55), .9 * (mass > .55) - .5 * (mass < .3))
    s = s + 1.2 * (on & ~shifted(on, 0, -1))
    T.put(on, 'th_jungleshade', whole(s, 2))
    if art:                                                                   # small unlike patches of light between the leaves
        for x, y, rows in LIGHT:
            T.sprite(rows, x, y + len(rows) - 1, dict(g=('th_jungleshade', 4.6), a=('th_leafmorning', 5.0), b=('th_middayhot', 7.0)))


LIGHT = ((10, 9, ['.gg..', 'gaagg', '.gbag']), (21, 6, ['gg.', 'gag', '.ga']), (30, 10, ['.gaag.', 'gabbag', '..gag.']), (44, 7, ['.g..', 'gabg', '.gag', '..g.']), (53, 11, ['.gag', 'gbag', 'gag.']), (57, 5, ['gg', '.g']))


def backdrop(T, art):
    u = UP[art]
    r = YY + u
    leaf = vn(XX / 3.0, r / 2.0, 1.0, 40)
    T.put(YY >= 0, 'th_leafmorning', whole(3.0 + 1.2 * (leaf > .55) - .6 * (leaf < .25), 2))
    # what is left of the old brick wall across the water: a corner with a level, slightly broken top, then a low run
    top = np.where(XX < 47, 30, 27) + (vn(XX / 1.5, 0 * XX, 1.0, 44) > .68)
    wall = (r >= top) & (r < MOAT)
    course = np.mod(r, 2) == 1
    brick = 5.2 - 1.1 * (XX < 50) + .5 * (vn(XX / 3.0, r / 2.0, 1.0, 45) > .55)
    T.put(wall, 'th_moatwall', whole(brick - .7 * course - .7 * (~course & (np.mod(XX + 2 * np.floor(r / 2), 5) == 0)) + .9 * (r <= top + .5), 2))
    # the moat: calm water, the wall and the trees upside down in it, a few level gleams
    w = (r >= MOAT) & (r < BANK)
    s = np.interp(r, (MOAT, MOAT + 3, 40, BANK), (4.6, 3.5, 3.0, 2.5)) + .7 * (vn(XX / 8.0, YY * 1.6, 1.0, 50) > .7)
    T.put(w, 'th_greenbay', whole(s, 2))
    T.put(w & (r == MOAT), 'th_greenbay', 1.6)
    # the near bank: a strip of grass, then the hot street
    T.put(r >= BANK, 'th_yardnoon', 5.0)
    T.put((r >= BANK) & (r < BANK + 2), 'th_awninglime', whole(2.4 + 1.2 * (vn(XX / 1.6, 0 * XX, 1.0, 52) > .5), 2))
    T.put((r >= BANK + 2) & (r < BANK + 3), 'th_yardnoon', 7.4)               # the far kerb in the sun
    road = r >= BANK + 3
    s = np.interp(r, (BANK + 3, GROUND, 63, 68), (3.6, 4.4, 5.6, 6.0))
    dap = vn((XX + YY) / 7.0, r / 2.6, 1.0, 60)                              # shade of the leaves on it
    T.put(road, 'th_yardnoon', whole(s + 1.0 * (dap > .6) - .6 * (dap < .3), 2))
    # the pavement on the family's side
    x0 = 46 - .35 * (r - 58)
    pave = (r >= BANK + 4) & (r <= 59) & (XX >= x0)
    T.put(pave, 'th_yardnoon', whole(6.0 - .8 * (np.mod(XX + .4 * r, 9) < 1), 2))
    T.put((r > 58) & (r <= 60) & (XX >= x0), 'th_yardnoon', 7.8)
    T.put((r > 59) & (r <= 61) & (XX >= x0), 'th_yardnoon', 2.6)


TRUCK = 'th_showergold'


def truck(R):
    """The open pickup from the side, cut by the left edge behind its cab: a low bed with a rail, one wheel, a shut tailgate."""
    R.put(box(0, 57, 37, 59), 'th_yardnoon', 1.0)                             # its shade at noon, straight under it
    R.put(box(0, 53, 35, 54), 'th_hornblack', 1.2)
    R.put(box(6, 46, 37, 52), TRUCK, 4.0)
    R.put(box(6, 46, 37, 46), TRUCK, 7.0)
    R.put(box(6, 47, 37, 47), TRUCK, 3.0)
    R.put(box(6, 51, 37, 52), TRUCK, 2.6)
    R.put(box(37, 47, 37, 52), TRUCK, 2.2)
    R.put(box(36, 48, 37, 49), 'th_cloth_red', 5.0)
    R.put(box(35, 53, 37, 53), 'th_hornblack', 6.0)                           # the bumper
    R.put(box(0, 40, 4, 53), TRUCK, 4.4)                                      # the back of the cab
    R.put(box(0, 40, 4, 40), TRUCK, 7.0)
    R.put(box(0, 42, 2, 46), 'th_awningsky', 1.4)
    R.put(box(0, 42, 1, 43), 'th_awningsky', 4.0)
    R.put(box(0, 51, 4, 53), TRUCK, 2.6)
    R.put(box(5, 47, 5, 53), 'th_hornblack', 1.0)
    d = np.hypot(XX - 21.5, YY - 55.5)
    R.put((d < 5.2) & (YY < 54) & (YY > 50), 'th_hornblack', .6)
    R.put(d < 4.2, 'th_hornblack', 1.6)
    R.put(d < 2.4, 'th_hornblack', 6.0)
    R.put(d < 1.2, 'th_hornblack', 3.0)


def barrel(R, x, top, water):
    """A round blue water barrel with a dark rim, seven wide."""
    R.put(box(x, top, x + 6, 50), 'th_awningsky', 2.6)
    R.put(box(x + 1, top, x + 2, 50), 'th_awningsky', 4.0)
    R.put(box(x + 6, top, x + 6, 50), 'th_awningsky', 1.4)
    R.put(box(x, top, x + 6, top), 'th_awningsky', .4)
    if water:
        R.put(box(x + 1, top, x + 5, top), 'th_splash', 4.4)
    R.put(box(x, top + 3, x + 6, top + 3), 'th_awningsky', 1.8)


# ---- the people. h hair, H its light, s skin, S lit, n nose, m mouth, e eye, z shut eye, c shirt, C lit, d shade, o the large soft dots on it, t shorts, k sandals
def ink(ramp, skin, hair, shirt, tone, dot, dots, legs, lt):
    return dict(s=(ramp, skin), S=(ramp, skin + .7), D=(ramp, skin - 1.0), n=(ramp, skin + .4), m=(ramp, skin - .5), M=(ramp, skin - 1.0), z=(ramp, skin - 1.0), e=('th_hair', 0), h=('th_hair', hair), H=('th_hair', hair + 1.0),
                c=(shirt, tone), C=(shirt, tone + .9), d=(shirt, tone - 1.2), o=(dot, dots), t=(legs, lt), T=(legs, lt - 1.0), k=('th_hornblack', 3.0))


WHO = {'ann': ink('th_skinbrown', 5.4, .6, 'th_parasolviolet', 4.4, 'th_showergold', 6.4, 'th_denim', 3.0),
       'bo': ink('th_skintan', 6.0, 1.2, 'th_awninglime', 4.4, 'th_coconutrice', 8.0, 'th_denim', 3.0),
       'cai': ink('th_skindark', 5.0, .3, 'th_parasolred', 4.6, 'th_coconutrice', 7.6, 'th_denim', 3.0),
       'mum': ink('th_skintan', 5.6, .8, 'th_awningpink', 4.4, 'th_coconutrice', 8.4, 'th_denim', 3.6),
       'dad': ink('th_skinbrown', 4.8, .4, 'th_awningsky', 3.0, 'th_mangoflesh', 5.0, 'th_dryfield', 3.0),
       'kid': ink('th_skinfair', 6.0, .7, 'th_mangoflesh', 6.6, 'th_mangoflesh', 6.6, 'th_awningpink', 3.6)}
# heads, seven rows: hair, hair, forehead, eye, nose, mouth, chin; the mouth is half a step darker than the skin, a smile has its corners a row higher
SIDE = {'look': ['.hhhh..', 'hhHhhh.', 'hhhsss.', 'hhsses.', 'hhssssn', '.hsmms.', '..sss..'],
        'grin': ['.hhhh..', 'hhHhhh.', 'hhhsss.', 'hhsses.', 'hhmsssn', '.hsmms.', '..sss..'],
        'laugh': ['.hhhh..', 'hhHhhh.', 'hhhsss.', 'hhsszs.', 'hhmsssn', '.hsmms.', '..sss..'],
        'up': ['.hhhh..', 'hhHsss.', 'hhsses.', 'hhssssn', '.hsmms.', '..ssss.', '..sss..'],
        'oh': ['.hhhh..', 'hhHhhh.', 'hhhsss.', 'hhsses.', 'hhssssn', '.hssMs.', '..sss..']}
FRONT = {'look': ['.hhhh.', 'hhHhhh', 'hsssss', 'sesses', 'sssnss', 'ssmmss', '.ssss.'],
         'grin': ['.hhhh.', 'hhHhhh', 'hsssss', 'sesses', 'smsnms', 'ssmmss', '.ssss.'],
         'laugh': ['.hhhh.', 'hhHhhh', 'hsssss', 'szsszs', 'smsnms', 'ssmmss', '.ssss.'],
         'oh': ['.hhhh.', 'hhHhhh', 'hsssss', 'sesses', 'sssnss', 'sssMss', '.ssss.']}
BEHIND = {'ann': (['.hh', 'hHh'], -1, -1), 'kid': (['hh', 'hh'], -1, 5)}   # hair at the back of the head: rows, column, first row
SHIRT = {'ann': ['.dcccC', 'dooccC', 'doocoo', 'dcccoo', 'dcoocC', 'dcoocC'],
         'bo': ['.ccccC', 'dcoocC', 'dcooCC', 'dcccoo', 'doocoo', 'doocC.'],
         'cai': ['.dcccC', 'dcccoo', 'doocoo', 'doocC.', 'dccoo.', 'dccoo.'],
         'mum': ['.dcccC', 'dccooC', 'dccooC', 'doocCC', 'doocCC', 'dccccC'],
         'dad': ['.ccccC', 'dooccC', 'doocoo', 'dcccoo', 'dcoocC', 'dcoocC'],
         'kid': ['.cccC.', 'dcccC.', 'dcccC.', 'dcccC.']}
LEGS = ['.tttt.', '.tttt.', '.TT.tt', '.DD.ss', '.DD.ss', '.kk.kk']
SHORT = ['.tttt.', '.DD.ss', '.kk.kk']
FACES = [np.zeros((N, N), bool)]                                             # where the faces of the pose are: water never covers them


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


def arm(T, who, a, c, bone, side, thumb=(0, -1), far=False, over=False):
    """An arm from shoulder a to hand c: two bones, a short sleeve on the upper one, a hand with a thumb. far: the arm behind the body, a step darker; over: it lies on the body and has a shaded line under it."""
    C, b = WHO[who], elbow(a, c, bone, side)
    ramp, s = C['s']
    s = s - .8 if far else s + .5
    if over:
        for x, y in stroke(a, b):
            T.dot(x, y + 1, *C['d'])
    for x, y in stroke(a, b) + stroke(b, c):
        T.dot(x, y, ramp, s)
    half = (a[0] + .55 * (b[0] - a[0]), a[1] + .55 * (b[1] - a[1]))
    for x, y in stroke(a, half):
        T.dot(x, y, *(C['d'] if far else C['C']))
    x, y = int(np.floor(c[0] + .5)), int(np.floor(c[1] + .5))
    T.dot(x, y, ramp, s + .4)
    T.dot(x + thumb[0], y + thumb[1], ramp, s + .4)


def wet(C, much):
    """The same person soaked: shirt and hair a little darker."""
    return {k: (n, v - much * (k in 'cCdotTH')) for k, (n, v) in C.items()}


def person(T, who, x, foot, face, view='right', legs=LEGS, soaked=0.0):
    """Head, shirt and legs from their sheets, x the first column of the head, foot the lowest row. The shirt is behind the head's chin."""
    C, left = wet(WHO[who], soaked), view == 'left'
    rows = SHIRT[who] + (legs or [])
    T.sprite(rows, x, foot, C, left)
    y = foot - len(rows)
    FACES[-1] |= box(x - left, y - 4, x + 5 + (view == 'right'), y)
    if view == 'front':
        T.sprite(FRONT[face], x, y, C)
        return
    if who in BEHIND:
        r, dx, dy = BEHIND[who]
        w = len(r[0])
        T.sprite(r, x + dx if not left else x + 5 - dx - w + 1, y - 6 + dy + len(r) - 1, C, left)
    T.sprite(SIDE[face], x - left, y, C, left)


# ---- buckets, tub and basin: b body, B lit, r rim, w water inside, i the dark inside
BUCKET = {'up': ['rwwwr', 'bbbBb', 'bbbBb', '.bBb.'],
          'right': ['.bbr.', 'bbbir', 'BBbir', '.bbr.'],
          'left': ['.rbb.', 'ribbb', 'ribBB', '.rbb.'],
          'pour': ['.bb..', 'bBbb.', '.bbir', '..br.'],
          'low': ['rwwwr', 'bbbBb']}


def bucket(T, how, x, y, ramp, tone, full):
    """A plastic bucket five wide, its first column x and first row y."""
    rows = BUCKET[how]
    T.sprite(rows, x, y + len(rows) - 1, dict(b=(ramp, tone), B=(ramp, tone + 1.4), r=(ramp, tone + 2.2), i=(ramp, 1.0), w=('th_splash', 7.0) if full else (ramp, 1.0)))


# the tub, its rim nine across in every state: first the rows, then column and row of the upper left corner; tilted to the right it is the mirror image
TUB = {'up': (['.rwwwwwr.', 'rwwwwwwwr', 'brrrrrrrb', '.bbbbbBb.', '..bbbbb..'], 29, 36),
       'tilt': (['......rr.', '...rrwwwr', '.rwwwwrrb', 'rwwrrrbbb', 'brrbbbbBb', '..bbbbb..'], 29, 35),
       'steep': (['....rrr..', '...rwwwr.', '..rwwwrbb', '.rwwwrbBb', 'rwwwrbbbb', 'rwwrbbbb.', '.rrbbb...'], 29, 34),
       'side': (['.rrr....', 'rrirrb..', 'riiirbb.', 'riiirbbb', 'riiirbbb', 'riiirbbb', 'riiirdd.', 'rrirrd..', '.rrr....'], 30, 32)}
# the tub's state by pose, whether it leans to the right, and whether it is full
TUBS = {0: ('up', 0, 1), 12: ('tilt', 0, 1), 13: ('tilt', 1, 1), 14: ('steep', 0, 1), 15: ('side', 0, 0), 17: ('steep', 1, 1), 18: ('side', 1, 0), 22: ('tilt', 1, 0), 23: ('up', 0, 0), 26: ('up', 0, 1)}


def tub(T, p):
    how, right, full = at_pose(TUBS, p)
    rows, x, y = TUB[how]
    ramp, tone = 'th_awningpink', 4.2
    T.sprite(rows, x, y + len(rows) - 1, dict(b=(ramp, tone), B=(ramp, tone + 1.6), d=(ramp, tone - 1.4), r=(ramp, tone + 2.4), i=(ramp, 1.0), w=('th_splash', 7.0) if full else (ramp, 1.0)), bool(right))


# ---- who does what, by pose
def dry(p, start):
    """How wet somebody is who is soaked at pose `start`: the heat dries shirts and hair again by the end of the loop."""
    return 0.0 if p < start else max(0.0, min(1.2, .15 * (31 - p)))


def ann(T, p):
    """The friend by the cab, both hands on the rail."""
    face = 'grin' if p < 5 else 'laugh' if 16 <= p < 25 else 'oh' if p < 16 else 'look'
    arm(T, 'ann', (10, 40.4), (12.6, 46.4), 3.5, 1, thumb=(-1, 0), far=True)
    person(T, 'ann', 6, 45, face, legs=None, soaked=dry(p, 15))


def ann_hand(T, p):
    """Its near arm: sleeve down from the shoulder, elbow, the forearm forward along the rail."""
    arm(T, 'ann', (8, 41.2), (11.6, 45.2), 3.5, 1, thumb=(1, 0))


def bo(T, p):
    """The friend behind the open barrel, seen from the front, forearms on its rim; ducks when the water comes, and shakes with laughter."""
    face = 'grin' if p < 5 else 'laugh' if 16 <= p < 26 else 'oh' if p < 16 else 'look'
    down = int(p in (15, 16, 17, 20, 21))
    person(T, 'bo', 14, 45 + down, face, 'front', legs=None, soaked=dry(p, 15))
    barrel(T, 13, 43, True)
    arm(T, 'bo', (14, 40 + down), (15.4, 42.4), 3.5, 1, thumb=(0, -1))
    arm(T, 'bo', (19, 40 + down), (17.6, 42.4), 3.5, -1, thumb=(0, -1))


CAI = {0: 'hold', 2: 'throw', 5: 'hold', 7: 'rest', 16: 'push', 24: 'dip', 25: 'pour', 26: 'dip', 27: 'pour', 28: 'dip', 29: 'hold'}


def cai(T, p):
    """The friend at the back of the truck, who throws, is soaked, pushes the tub back too hard and fills it again."""
    how = at_pose(CAI, p)
    face = 'grin' if p < 5 else 'laugh' if 18 <= p < 24 else 'oh' if p < 18 else 'look'
    high = how in ('throw', 'pour')                                           # leaning back a little, so that the raised arms stay clear of the face
    x, y, left = 21 - high, 45, how == 'dip'
    near, off = ((25, 40.6), (26, 40.4)) if high else ((23.6, 40.6), (25.2, 40.4)) if not left else ((24.4, 40.6), (22.4, 40.4))
    far = {'hold': (27, 43), 'throw': (29.4, 35.4), 'rest': (27.6, 46.6), 'push': (30, 38.4), 'dip': (18, 40), 'pour': (29.4, 35.4)}[how]
    if how == 'rest':
        arm(T, 'cai', off, far, 3.5, -1, thumb=(0, -1), far=True)
    else:
        arm(T, 'cai', off, far, 3.5, 1 if not left else -1, far=True)
    person(T, 'cai', x, y, face, 'left' if left else 'right', legs=None, soaked=dry(p, 15))
    full = p < 2 or p >= 29
    ramp, tone = 'th_mangoflesh', 3.2
    if how == 'hold':
        bucket(T, 'up', 24, 42, ramp, tone, full)
        arm(T, 'cai', near, (24, 44), 3.5, 1, thumb=(1, 0))
    elif how == 'throw':
        bucket(T, 'right', 29, 32, ramp, tone, False)
        arm(T, 'cai', near, (28.6, 35.6), 3.5, 1)
    elif how == 'rest':
        arm(T, 'cai', near, (22.6, 45), 3.5, 1, thumb=(1, 0))
    elif how == 'dip':
        bucket(T, 'low', 14, 41, ramp, tone, True)
        arm(T, 'cai', near, (19, 41), 3.5, -1)
    elif how == 'pour':
        bucket(T, 'pour', 30, 32, ramp, tone, False)
        arm(T, 'cai', near, (28.6, 35.6), 3.5, 1)


def cai_hand(T, p):
    """The arm that pushes or sets the tub, over it: the hand lies on the tub."""
    how = at_pose(CAI, p)
    if how == 'push':
        arm(T, 'cai', (23.6, 40.6), (30, 38.4), 3.5, 1)


MUM = {0: 'hold', 2: 'throw', 5: 'hold', 25: 'dip', 28: 'hold'}


def mum(T, p):
    how = at_pose(MUM, p)
    face = 'grin' if p < 5 else 'laugh' if 20 <= p < 26 else 'oh' if p < 20 else 'look'
    x, foot = 49, 57
    near, off = (52.4, 47.2), (50.6, 47.2)
    ramp, tone = 'th_parasolviolet', 4.6
    far = {'hold': (46, 47), 'throw': (45, 43.6), 'dip': (49.4, 53.6)}[how]
    arm(T, 'mum', off, far, 3.5, -1, far=True)
    person(T, 'mum', x, foot, face, 'left', soaked=dry(p, 21))
    if how == 'hold':
        bucket(T, 'up', 42, 45, ramp, tone, p < 2 or p >= 28)
        arm(T, 'mum', near, (46, 47.8), 3.5, -1)
    elif how == 'throw':
        bucket(T, 'left', 42, 41, ramp, tone, False)
        arm(T, 'mum', (52, 47.4), (46, 44.8), 3.5, -1)
    else:
        bucket(T, 'low', 49, 55, ramp, tone, True)
        arm(T, 'mum', (52, 47.4), (50.6, 54), 3.5, -1)


def dad(T, p):
    """The father, whole in the picture, a full bucket hanging from one hand at his side."""
    face = 'grin' if p < 5 else 'laugh' if 20 <= p < 27 else 'oh' if p < 20 else 'look'
    person(T, 'dad', 56, 57, face, 'front', soaked=dry(p, 21))
    arm(T, 'dad', (56, 47), (56, 53), 3.5, 1, thumb=(0, -1))
    T.sprite(['rwwr', 'bbBb', 'bbBb', '.bb.'], 60, 57, dict(b=('th_awninglime', 4.4), B=('th_awninglime', 5.8), r=('th_awninglime', 6.6), w=('th_splash', 7.0)))
    arm(T, 'dad', (61.4, 47), (62, 53), 3.5, -1, thumb=(0, -1))


def toy(T, x, y, up):
    """The water toy: a round clear blue tank on a straight pink body five long, its front end the nose."""
    lg = dict(t=('th_awningsky', 5.6), A=('th_awningsky', 9.0), a=('th_awningsky', 5.0), d=('th_awningsky', 3.8), q=('th_awningpink', 5.0))
    rows = ['..tt.', '.tAaa', 'qaadd', '.qq..', '...qq'] if up else ['..tt.', '.tAaa', '.aadd', '..qqq', 'qq...']
    T.sprite(rows, x, y + len(rows) - 1, lg)


SQUIRT = 9                                                                    # the pose in which the thin squirt leaves the toy; it lasts four poses


def kid(T, p):
    """The smallest: nobody looks at them. The toy is held in front of the chest with both hands, its nose down, and goes up once."""
    up = SQUIRT <= p < SQUIRT + 4                                             # only while water leaves it
    face = 'up' if up else 'oh' if 13 <= p < 21 else 'laugh' if 21 <= p < 27 else 'grin' if p > 26 else 'look'
    x, foot, lean = 43, 63, int(up)                                           # it leans back a pixel and looks up at the tub
    much = dry(p, 21)
    C = wet(WHO['kid'], much)
    T.sprite(SHORT, x, foot, C, True)
    arm(T, 'kid', (44 + lean, 57.8), (40.4 + lean, 59.6), 2.2, -1, far=True)
    person(T, 'kid', x + lean, foot - len(SHORT), face, 'left', soaked=much, legs=None)
    toy(T, 37 + lean, 56, up)
    arm(T, 'kid', (45.4 + lean, 57.6), (41.8 + lean, 59.6), 2.2, -1, thumb=(0, -1) if up else (-1, 0), over=True)
    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):                           # its near sleeve
        T.dot(46 + lean + dx - 1, 57 + dy, 'th_mangoflesh', 4.4 - much * .6)


# ---- the water. It is painted on a sheet of its own, so that no gap in it is ever closed in
def strands(W, p, start, last, src, vels, g, seed, floor=63, drag=0.0, drift=0.0, gap=.34, clear=None):
    """Thrown water as thin strands: from pose `start` on water leaves src for `last` poses with each velocity of vels, and what left together keeps its own arc. Each strand has gaps."""
    for i, (vx, vy) in enumerate(vels):
        for k in range(int(last * 14)):
            if float(_hash(i, k // 4, seed)) < gap:
                continue
            t = p - start - k / 14
            if t < 0:
                break
            x = src[0] + (vx * (1 - np.exp(-drag * t)) / drag if drag else vx * t) + drift * t
            y = src[1] + .8 * (i % 3 - 1) + vy * t + .5 * g * t * t
            X, Y = int(round(x)), int(round(y))
            if y <= floor and 0 <= X < N and 0 <= Y < N and not (clear is not None and clear[Y, X]):
                W.dot(X, Y, 'th_splash', (8.8, 7.6, 6.6)[int(3 * float(_hash(i, k // 3, seed + 1)))])


def closed(on, most=4):
    """The gaps of at most `most` pixels that the water closes in."""
    out, seen = [], on.copy()
    for y, x in zip(*np.nonzero(~on)):
        if seen[y, x]:
            continue
        seen[y, x], todo, hole, edge = True, [(y, x)], [], False
        while todo:
            a, b = todo.pop()
            hole.append((a, b))
            for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if not (0 <= c < N and 0 <= d < N):
                    edge = True
                elif not seen[c, d]:
                    seen[c, d] = True
                    todo.append((c, d))
        if not edge and len(hole) <= most:
            out.append(hole)
    return out


def fan(n, vx, vy, bend=0.0):
    """n velocities spread evenly between two pairs; bend: how much faster upward those in the middle are."""
    return [(vx[0] + (vx[1] - vx[0]) * i / (n - 1), vy[0] + (vy[1] - vy[0]) * i / (n - 1) - bend * (1 - (2 * i / (n - 1) - 1) ** 2)) for i in range(n)]


WAY = ((38, 57), (38, 55), (39, 53), (40, 51), (40, 49), (40, 47), (40, 45), (41, 43), (41, 41), (40, 39), (40, 37), (39, 35), (38, 33), (36, 31), (34, 31), (33, 33), (32, 35))    # of the one thin squirt, drop by drop: the child swings the toy, so it bends, up over the water and down into the tub


def squirt(W, p):
    """A curved line of drops from the toy to the rim of the tub, two wide where it leaves; then it bursts on the rim."""
    q = p - SQUIRT
    if not 0 <= q < 4:
        return
    for i, (x, y) in enumerate(WAY[:(6, 11, 15, 17)[q]]):
        W.dot(x, y, 'th_splash', 9.0)
        if (i + q) % 3:
            W.dot(x, y - 1, 'th_splash', 7.2 if y < 47 else 5.6)
        if i < 2:
            W.dot(x + 1, y - 1, 'th_splash', 6.0)
    for x, y in ((), (), (), ((29, 34), (33, 35), (28, 32), (34, 33), (30, 31)))[q]:
        W.dot(x, y, 'th_splash', 8.0)


# the two sheets have met: first a crown, then its points fly outward and turn down
CROWN = {5: (34, ['...a.........', '.b.a...b...a.', '..a.b..a..b..', '..ab..aa.b..a', '...aabab.b..b', '....bacaa....']),
         6: (33, ['....b.....a....', '..ba...b...ab..', '.a....a......b.', '.b....b..a....a', 'a........b....b', 'b...a..........', 'c...b.....a...c', '..........b....'])}


def water(p, clear):
    """All the water that flies, falls and splashes at pose p."""
    W = Tones()
    if p < 5:                                                                 # two buckets at once, one arc from each side; their tips touch
        strands(W, p, 1.6, 2.6, (34, 33.4), fan(5, (2.4, 1.9), (-3.0, -1.7)), 1.9, 5, gap=.34, clear=clear)
        strands(W, p, 1.6, 2.6, (44, 41), fan(4, (-2.8, -1.9), (-4.2, -4.8)), .5, 6, gap=.34, clear=clear)
    off_child = clear | box(0, 49, 49, 63) | box(0, 0, 37, 63)                # it comes down in the basin and wets nobody
    if p in CROWN:
        x0, rows = CROWN[p]
        W.sprite(rows, x0, 27 + len(rows), dict(a=('th_splash', 8.8), b=('th_splash', 7.6), c=('th_splash', 6.6)))
    if p > 6:
        strands(W, p, 3.8, 1.3, (40, 33), fan(8, (-8.4, 7.0), (-1.4, -1.4), 3.6), 3.2, 7, 57, drag=1.4, drift=1.8, gap=.36, clear=off_child | box(49, 45, 63, 54))
    strands(W, p, 8.4, .4, (50.5, 56), fan(4, (-1.6, 1.6), (-1.6, -1.6), .8), 3.0, 8, 57, gap=.5, clear=off_child)
    squirt(W, p)
    trunk = clear | (XX < 5)
    for k, vx in enumerate((-2.4, -5.2, -8.2)):                               # over the friends, one arc for each
        strands(W, p, 14.4, 1.7, (30, 34), fan(3, (vx - .8, vx + .8), (-2.4, -3.6)), 2.6, 20 + k, 45, gap=.5, clear=trunk)
    for k, vx in enumerate((1.7, 4.0, 6.0)):                                  # and over the family
        strands(W, p, 17.6, 1.9, (37, 34), fan(3, (vx - .6, vx + .6), (-2.5, -3.5)), 3.0, 30 + k, 59, gap=.42, clear=clear)
    strands(W, p, 21.6, .8, (51, 59), fan(8, (-5.0, 5.0), (-1.4, -1.4), 1.6), 2.6, 12, 60, clear=clear)
    if p in (25, 27):
        W.put(box(35, 35, 35, 36), 'th_splash', 7.6)
    for hole in closed(W.step >= 0):
        for y, x in hole:
            if not clear[y, x]:
                W.dot(x, y, 'th_splash', 6.6)
    return W


# ---- wet patches on the street, seen in the art version only: middle, half width and half height, in the rows of the face
PATCHES = ((13, 65.4, 8, 1.7), (27, 69.0, 4, .9), (48, 65.2, 5, 1.2), (57, 67.4, 5, 1.3), (3, 70.4, 4, 1.2), (43, 70.8, 4, .9))
DRIPS = {3: (49, 65), 8: (47, 65), 10: (57, 67), 17: (12, 65), 19: (27, 69), 21: (56, 68), 23: (9, 66), 24: (49, 65), 27: (16, 65)}    # pose: where a drop falls into one


def patches(T, R, p, u):
    """Wet patches that mirror the truck, the trunk and the shirts in dim colours, a ring where a drop falls in."""
    r = YY + u
    for k, (x, y, w, h) in enumerate(PATCHES):
        d = np.hypot((XX - x) / w, (r - y) / h) + .6 * (vn(XX / 2.5, r, 1.0, 70 + k) - .5)
        T.put((d >= 1) & (d < 1.3) & (r > GROUND + 3), 'th_yardnoon', 3.6)
        for Y, X in zip(*np.nonzero((d < 1) & (r > GROUND + 3))):
            m = 2 * GROUND - int(Y + u) - 4                                    # the row that is mirrored here
            if k == 4 and X < 4:
                T.dot(X, Y, 'th_noodleboat', 2.6)
            elif k in (0, 2, 3) and float(vn(X / 3.2, Y * 1.3, 1.0, 91)) > .55 and R.step[m, X] >= 0 and R.names[R.name[m, X]] not in ('th_hornblack', 'th_hair'):
                T.dot(X, Y, R.names[R.name[m, X]], R.step[m, X] * .66)
            else:
                T.dot(X, Y, 'th_splash', 4.2 + 1.4 * (float(vn(X / 4.0, Y * 1.4, 1.0, 92)) > .55))
    for q, dx in ((p, (0,)), (p - 1, (-1, 0, 1)), (p - 2, (-2, 2))):
        if q in DRIPS:
            x, y = DRIPS[q]
            for i in dx:
                T.dot(x + i, y - u - (q == p) * 2, 'th_splash', 7.0)


def basin(T, p):
    """The family's low round basin on the kerb."""
    ramp = 'th_parasolteal'
    T.sprite(['rwwwwr', 'bbbBbb', '.bbBb.'], 48, 59, dict(b=(ramp, 3.2), B=(ramp, 5.0), r=(ramp, 6.0), w=('th_splash', 6.6)))


_STILL = {}


def still(art):
    if art not in _STILL:
        T = Tones()
        backdrop(T, art)
        canopy(T, art)
        _STILL[art] = T
    return _STILL[art]


def scene(p, art):
    p %= BEATS
    T, R = still(art).copy(), Tones()
    FACES[-1] = np.zeros((N, N), bool)
    ann(R, p)
    bo(R, p)
    cai(R, p)
    barrel(R, 30, 41, False)
    tub(R, p)
    cai_hand(R, p)
    truck(R)
    ann_hand(R, p)
    dad(R, p)
    mum(R, p)
    basin(R, p)
    kid(R, p)
    if art:
        patches(T, R, p, UP[art])
    W = water(p, FACES[-1])
    if not art:
        W.step[box(10, 0, 54, 27)] = -1
    for S in (R, W):
        lay_down(T, S, UP[art])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'water festival')


if __name__ == '__main__':
    walls = {'the canopy': [(y, pk.shade('th_jungleshade', s)) for y, s in ((0, 1.5), (25, 2.9))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
