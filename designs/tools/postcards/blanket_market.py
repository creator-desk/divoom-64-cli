"""blanket-market: a grandfather finds a hat among the toys on a children's blanket, feels his bald head, understands, and buys it back; then he puts it down to clap for a very small violin; Amsterdam on King's Day, for 27 April 2029, on a 64x64 LED panel.

The picture. Mid-morning sun on a brick pavement before a dark brick house with a stone plinth. A yellow blanket lies on the ground with a stuffed elephant, a ball, a toy boat with a red sail and a green hat. Behind it a child in orange sells, and another in pink, eyes shut, plays a very small violin. In front of it stands a grandfather in a blue cardigan. Orange paper pennants hang overhead. The hat is the only green thing there is.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The grandfather, bareheaded, bends to look at the hat. He straightens up, feels the top of his head, pats it, and understands: it is his own. The child holds out a hand. He pays one coin, bends, picks the hat up and puts it on, and all is well. The violin has gone on playing all the while. So he lifts the hat to the violinist; and because one cannot clap with a hat in one hand, he sets it down on the nearest place there is, straightens up and claps for her, three times, with a broad smile.

How the loop closes. In view, by what people do. The nearest place was the blanket. While he claps, the child who keeps the shop sits down on the heels, sees a hat lying a little out of line, and draws it straight among the toys. When the grandfather looks down again there is a fine green hat for sale. Nobody cheats: he put it there himself, and that is also how it came to be there the first time.

The face. The same people at the same size, four rows lower, before plain brick. The clock and the date stand on the dark brick with the light text pair, and nothing changes at columns 10-54 above row 28; the bunting sags at both sides of the clock and stays above it. The art version adds a blue door behind the violinist, a window with a slant of sun on the wall beside it, and more pavement.

Facts, each from a page or document that was read. The municipality of Amsterdam, designation decree on the free markets of King's Day 2026, Gemeenteblad 2026 no. 77154: the free market is allowed everywhere that day from 06.00 to 20.00 unless stated otherwise, so nobody asks for a permit; bridges stay clear; two dozen places are for children up to 16 only. I amsterdam on the free markets: they are for furniture, clothes, games, stuffed toys and other things, and in the Vondelpark children sell the toys they are tired of. I amsterdam on the rules of the day: second-hand goods anywhere in the city as long as no entrance is blocked. Thomann's guide to violins for beginners: about 425 mm overall for an eighth size and 460 mm for a quarter size, for ages 4 to 6 and 5 to 7. Gear4music's size table: bows of 48.9 and 57.2 cm. The CDC growth reference, stature for age: at six years a median of 115.7 cm for boys and 115.0 for girls, at nine 133.7 and 133.1. Homedeal on paving bricks: waalformaat 210 by 50 mm, dikformaat 210 by 70 mm. ANWB's shop: a picnic blanket of about 200 by 150 cm.

Sizes, at 16.5 px to the metre. The grandfather: 29 px, 1.76 m. The violinist: 21 px, 1.27 m, a small nine-year-old. The seller: 19 px, 1.15 m, about six. The violin: 8 px, 0.48 m; a quarter size would be 7.6 px. The bow: 8.6 px, 0.52 m, between the two sizes in the table. The blanket: 34 px along the back and 39 along the front, 2.1 to 2.4 m. A paving brick, 21 cm, would be 3.5 px: drawn 3 at the wall and 6 in front.

Where it departs from them. Heads are 7 to 8 px, about twice life, or no face could be read, and the hat, 9 px across, is as much too large as the head it fits. The violin is a quarter size to within half a pixel. A child of nine would have outgrown that size, which is the point of it. No page with the size of a man's hat could be opened, so none is given. A coin is one bright pixel. The bricks are lengthened toward us more than perspective asks, to keep the ground calm.

Set here for the series: the light pair on nl_quaybrick; `trunk` (a back that rounds as it bends from the hip), `hat`, `blanket`, `pennant`.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'blanket-market'
FRAMES, SPEED = 48, 200
META = {"title": "Blanket Market", "category": "holiday",
        "description": "Mid-morning on King's Day in Amsterdam: two children keep shop on a yellow blanket full of old toys, orange bunting overhead, and one of them plays a very small violin. A grandfather stops at a fine green hat. He feels his own head, and understands. He pays, he puts it on, he takes it off to the music, and sets it down to clap. Oh dear. "
                       "#kingsday #amsterdam #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nl_noonsky': pk.make_ramp(['#1E4C94', '#3E78C2', '#6AA2DC', '#9CC6E8', '#CCE2EC', '#F6F4E4']),
    'nl_quaybrick': pk.make_ramp(['#1A1220', '#38222C', '#64383A', '#9A5E50', '#CE9A7C', '#F4DEC2']),
    'nl_hardstone': pk.make_ramp(['#222A3E', '#465068', '#727E8E', '#A4AEB0', '#D6D8CC', '#FAF6E6']),
    'nl_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'nl_amber': pk.make_ramp(['#5A240E', '#AA5606', '#EE940A', '#FFC024', '#FFDE7E', '#FFF7D8']),
    'nl_vermilion': pk.make_ramp(['#460C2C', '#9A2432', '#E64A30', '#FF7A58', '#FFB69C', '#FFE8DC']),
    'nl_elmgreen': pk.make_ramp(['#0E2C2E', '#275838', '#568A38', '#96BE48', '#CEE286', '#F6FAD4']),
    'nl_nightblue': pk.make_ramp(['#0A1028', '#162650', '#28467E', '#4C76AE', '#96B4D2', '#E6EEF0']),
    'nl_hullwhite': pk.make_ramp(['#3E4468', '#707898', '#A6ACB8', '#D8D6CC', '#F6F0DE', '#FFFDF2']),
    'nl_brass': pk.make_ramp(['#32201C', '#745018', '#B88A20', '#E8C244', '#FFEA96', '#FFFCE4']),
    'nl_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'nl_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'nl_tulipred': pk.make_ramp(['#42081E', '#8E1228', '#D8242C', '#F85A44', '#FFA48C', '#FFE2D4']),
    'nl_tulipyellow': pk.make_ramp(['#4A3A12', '#947214', '#E0B41A', '#FFDC38', '#FFEE92', '#FFFBE0']),
    'nl_tulippink': pk.make_ramp(['#34104A', '#7A2470', '#C44494', '#F07EB4', '#FCB8D2', '#FFECEE']),
    'nl_clinker': pk.make_ramp(['#301A2C', '#643A3A', '#9A5E4C', '#C48C6E', '#E6C0A0', '#FCEEDA']),
    # ---- carried over through Mississippi's opener from earlier series, colours unchanged
    'nl_haywood': pk.make_ramp(['#241C2E', '#483A46', '#766260', '#A28C7C', '#CEB89A', '#F6E4C0']),
    'nl_varnish': pk.make_ramp(['#2E1626', '#6A3226', '#AE622C', '#DC9640', '#F6CC7C', '#FFF2CC']),
    'nl_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nl_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
})
# drawn in quarter steps
FINE = ('nl_noonsky',)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(np.asarray(ix, float) * 127.1 + np.asarray(iy, float) * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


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


# ---- the plan of each version. Everything is written in the rows of the face; the art version lifts the street by `up` rows
PLAN = {True: dict(up=4), False: dict(up=0)}
FOOT = 50                                                                     # the last row of the wall's stone plinth


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def stack(T, B, dx=0, dy=0):
    """Lay the painted pixels of B over T, moved by whole pixels, keeping ramp and step."""
    on = B.step >= 0
    step = np.roll(B.step, (dy, dx), (0, 1))
    for i, n in enumerate(B.names):
        k = shifted(on & (B.name == i), dx, dy)
        if k.any():
            T.put(k, n, np.where(k, step, 0))


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


def elbow(a, b, bone, side=1):
    """The elbow of an arm of two equal bones between shoulder and hand; the build stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = max(np.hypot(dx, dy), .1)
    assert far <= 2 * bone + .05, ('out of reach', a, b, round(float(far), 1))
    out = side * np.sqrt(max(bone ** 2 - far ** 2 / 4, 0)) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


BONE = {'grandfather': 5.3, 'seller': 3.4, 'violinist': 3.7}
ARMS = {}                                                                     # the length of every arm drawn, from shoulder to hand


def arm(T, who, a, c, side, cloth, skin, dim=0.0, bare=False):
    """An arm of two bones of one length: a sleeve to the wrist (bare: to the elbow) and a hand of its own shape, wider than the wrist."""
    e = elbow(a, c, BONE[who], side)
    ARMS.setdefault(who, set()).add(round(float(np.hypot(e[0] - a[0], e[1] - a[1]) + np.hypot(c[0] - e[0], c[1] - e[1])), 1))
    near = max(np.hypot(c[0] - e[0], c[1] - e[1]), .1)
    w = 1.05 if who == 'grandfather' else .75
    wrist = (c[0] - .5 * (c[0] - e[0]) / near, c[1] - .5 * (c[1] - e[1]) / near)
    upper, fore = along(a, e, w), along(e, wrist, w - .1)
    on = upper | fore
    edge = (shifted(on, 0, 1) | shifted(on, 1, 0) | shifted(on, -1, 0)) & ~on & T.isa(cloth[0]) & (dim == 0)
    T.lift(edge, -1.4)                                                        # the shade round a sleeve parts it from the body
    T.put(fore, *((skin[0], skin[1] - dim) if bare else (cloth[0], cloth[1] - dim)))
    T.put(upper, cloth[0], cloth[1] - dim)
    fist(T, c, skin, dim)
    return e


def fist(T, c, skin, dim=0.0):
    x, y = int(np.floor(c[0] - .5)), int(np.floor(c[1] - .5))
    T.put(box(x, y, x + 1, y + 1), skin[0], skin[1] + .4 - dim)


# ---- wall, plinth and pavement
def wall(T):
    """Dark brick in quiet courses: long bricks that differ by half a step, no light joints."""
    f = FOOT
    row = np.floor(YY / 2)
    brick = np.floor((XX + 3 * np.mod(row, 2)) / 7)
    T.put(YY <= f, 'nl_quaybrick', whole(3.5 + .012 * YY + .5 * (_hash(brick, row, 3) > .74) - .5 * (_hash(brick, row, 5) > .88), 2))
    T.put(box(0, f - 3, 63, f), 'nl_hardstone', 4.4)
    T.put(box(0, f - 3, 63, f - 3), 'nl_hardstone', 6.0)
    T.put(box(0, f, 63, f), 'nl_hardstone', 2.6)


def front(T):
    """The art version's house: a dark blue door in a stone frame at the left, one tall window at the right."""
    line = 26 - .6 * (63 - XX)                                                # a slant of sun on the wall, upper right
    T.lift((YY <= line) & (XX > 32), 2.2)
    T.put(box(0, 9, 22, FOOT), 'nl_hardstone', 5.4)
    T.put(box(0, 9, 21, 9) | box(21, 9, 21, FOOT), 'nl_hardstone', 8.0)
    T.put(box(22, 9, 22, FOOT), 'nl_hardstone', 3.4)
    T.put(box(0, 11, 20, FOOT - 1), 'nl_nightblue', 3.0)
    T.put(box(0, 11, 20, 11) | box(20, 11, 20, FOOT - 1), 'nl_nightblue', 2.0)
    T.put(box(19, 12, 19, FOOT - 1), 'nl_nightblue', 5.4)
    T.put(box(3, 15, 16, 27), 'nl_nightblue', 2.4)
    T.put(box(4, 16, 16, 27), 'nl_nightblue', 3.4)
    x0, x1, y0, y1 = 33, 53, 6, 26
    T.put(box(x0 - 1, y0 - 2, x1 + 1, y0 - 1), 'nl_hardstone', 4.4)
    T.lift(box(x1 + 1, y0 + 1, x1 + 2, y1 + 3) & (YY <= line), -2.4)          # the frame's shadow in it
    T.put(box(x0, y0, x1, y1), 'nl_hullwhite', 7.4)
    T.put(box(x0 + 2, y0 + 1, x1 - 2, y1 - 1), 'nl_nightblue', 3.4)
    T.put(box(x0 + 2, y0 + 1, x1 - 2, y1 - 1) & (np.mod(XX + YY + 3, 23) < 7), 'nl_nightblue', 5.0)
    T.put(box(x0 + 2, y0 + 12, x1 - 2, y0 + 12), 'nl_hullwhite', 6.4)
    T.put(box(x0 - 1, y1 + 1, x1 + 1, y1 + 1), 'nl_hardstone', 7.4)
    T.put(box(x0 - 1, y1 + 2, x1 + 1, y1 + 2), 'nl_quaybrick', 1.6)


def pavement(T):
    """Street bricks laid in level courses that open toward us; one in five a little lighter or darker."""
    y = FOOT + 1
    edge = [y, y + 1, y + 2, y + 4, y + 6, y + 8, y + 11, y + 14, y + 17]
    for i, (a, b) in enumerate(zip(edge, edge[1:])):
        long = 3 + .45 * i
        n = np.floor((XX + (i % 2) * long / 2) / long)
        h = _hash(n, i, 9)
        T.put((YY >= a) & (YY < b), 'nl_clinker', whole((6.2 if i < 3 else 7.6) + .5 * (h > .78) - .5 * (h < .2), 2))
        if b - a > 2:
            T.put((YY == b - 1) & (_hash(n, i, 12) > .35), 'nl_clinker', 6.6)
    T.put(YY >= edge[-1], 'nl_clinker', 7.6)


def shade_under(T, x, y, a, by=-2.6):
    """The short hard shadow of the morning sun, thrown to the right and a little back from what stands on (x, y)."""
    back = y - YY
    T.lift((back >= 0) & (back <= 1) & (XX >= x + 2 * back) & (XX <= x + a + 2 * back), by)


BLANKET = dict(back=55, front=62, x0=15, x1=48)


def blanket(T):
    """A yellow blanket with two broad pale stripes at each end, a fold and a fringe."""
    b = BLANKET
    d = YY - b['back']
    left, right = b['x0'] - .55 * d, b['x1'] + .15 * d
    low = b['front'] - np.isin(XX, (20, 21, 22, 23, 24, 38, 39, 40))          # the hem lies a little uneven
    on = (d >= 0) & (YY <= low) & (XX >= np.round(left)) & (XX <= np.round(right))
    T.lift((shifted(on, 0, 1) | shifted(on, 1, 0)) & ~on, -2.4)
    T.put(on, 'nl_tulipyellow', 6.2)
    u = (XX + .5 - left) / (right - left)
    T.put(on & (((u > .04) & (u < .1)) | ((u > .15) & (u < .19)) | ((u > .91) & (u < .97))), 'nl_tulipyellow', 8.4)      # woven stripes
    T.put(on & (np.abs(XX - 24 + .8 * d) < .7) & (d > 3), 'nl_tulipyellow', 5.2)                  # one soft fold
    T.put(on & (np.abs(XX - 37 - .8 * d) < .7) & (d > 5), 'nl_tulipyellow', 5.2)


# ---- toys: plain shapes, nobody's brand. g grey, G lit grey, d dark, e eye
ELEPHANT = ['.ggg......',
            'gggEE.ggg.',
            'gegEEEgggg',
            'gggEEEgggg',
            'g.gEEggggg',
            'g...gggggd',
            'gg..gg.gg.']
BOAT = ['...wk..',
        '..wwk..',
        '.wwwk..',
        'wwwwk..',
        'bbbbbbb',
        '.BBBBB.']
BALL = ['.RR.',
        'RRrr',
        'rrrr',
        '.dd.']


def toys(T):
    G = dict(g=('nl_nightblue', 5.6), E=('nl_nightblue', 7.6), d=('nl_nightblue', 4.0), e=('nl_hair', 0))
    for x, y, a in ((21, 59, 2), (28, 61, 2), (34, 62, 2)):
        shade_under(T, x, y, a, -1.6)
    T.sprite(ELEPHANT, 13, 59, G)
    T.sprite(BALL, 32, 62, dict(r=('nl_cloth_plum', 5.0), R=('nl_cloth_plum', 7.0), d=('nl_cloth_plum', 3.4)))
    T.sprite(BOAT, 23, 61, dict(w=('nl_tulipred', 5.4), k=('nl_varnish', 2.0), b=('nl_varnish', 4.0), B=('nl_varnish', 2.6)))


# ---- the hat: the same drawing on the blanket, in the hand and on the head. L lit crown, f felt, b band
HAT = ['..LLfff..',
       '.LLffffd.',
       '.bbbbbbb.',
       'LfffffffD']
FELT = dict(L=('nl_elmgreen', 6.0), f=('nl_elmgreen', 4.6), d=('nl_elmgreen', 3.4), D=('nl_elmgreen', 3.8), b=('nl_elmgreen', 1.4))


def hat(T, x, foot):
    """x: the middle column, foot: the brim's row."""
    T.sprite(HAT, x - 4, foot, FELT)


# ---- people. Letters: h hair, H lit hair, s skin, S lit skin, n nose, m mouth, e eye, c a closed eye, w white hair
def ink(skin, hair, locks='nl_hair', **more):
    r, s = skin
    return dict(h=(locks, hair), H=(locks, hair + 1.3), s=(r, s), S=(r, s + .8), n=(r, s + .7), m=(r, s - .9), M=(r, s - 3.0), e=('nl_hair', 0), c=(r, s - 2.4), w=('nl_hair', 9.4), **more)


SKIN = dict(grandfather=('nl_skindeep', 6.0), seller=('nl_skinrose', 6.6), violinist=('nl_skin', 5.6))
CLOTH = dict(grandfather=('nl_noonsky', 3.8), seller=('nl_tangerine', 5.2), violinist=('nl_tulippink', 5.0))

GRAN = {'side': ['..sSSs..',
                 '.sSSsss.',
                 '.wsssss.',
                 'wwwsses.',
                 'wwsssssn',
                 '.wsssss.',
                 '..ssmms.',
                 '..ssss..'],
        'down': ['..sSss..',
                 '.sSSsss.',
                 'wwsssss.',
                 'wwwsssss',
                 'wwwsses.',
                 '.wsssssn',
                 '..sssmm.',
                 '...sss..'],
        'smile': ['..sSSs..',
                  '.sSSsss.',
                  '.wsssss.',
                  'wwwsses.',
                  'wwsssssn',
                  '.wssMss.',
                  '..ssMMM.',
                  '..ssss..'],
        'front': ['..sSSs..',
                  '.sSSsss.',
                  '.ssssss.',
                  'wsessesw',
                  'wssnsssw',
                  '.ssssss.',
                  '.ssmmss.',
                  '..ssss..'],
        'glad': ['..sSSs..',
                 '.sSSsss.',
                 '.ssssss.',
                 'wsessesw',
                 'wssnsssw',
                 '.sMssMs.',
                 '.ssMMss.',
                 '..ssss..']}
SELL = {'side': ['.hhhh..',
                 'hhHHhh.',
                 'hhhhss.',
                 'hhsses.',
                 'hssssn.',
                 '.ssmms.',
                 '..sss..'],
        'down': ['..hhhh..',
                 '.hhHHhh.',
                 '.hhhhhh.',
                 '.hhhsss.',
                 '..hsses.',
                 '..ssssn.',
                 '...smm..']}
PLAY = ['.hhhh..',
        'hhHHhh.',
        'hhhhss.',
        'hhssss.',
        'hhsscsn',
        '.hsmms.',
        '..ssss.']


# ---- the grandfather. His feet never leave their place; he looks left
GX, GF = 55, 62
SPINE = 9.2                                                                   # from hip to shoulder


def trunk(B, hip, lean, cloth):
    """A back that rounds as it bends; lean in degrees from upright. Returns the shoulder."""
    a = np.radians(lean)
    top = (hip[0] - SPINE * np.sin(a), hip[1] - SPINE * np.cos(a))
    bulge = 2.4 * np.sin(a)
    mid = ((hip[0] + top[0]) / 2 + bulge * np.cos(a), (hip[1] + top[1]) / 2 - bulge * np.sin(a))
    on = np.zeros((N, N), bool)
    for t in np.linspace(0, 1, 14):
        c = [(1 - t) ** 2 * hip[i] + 2 * t * (1 - t) * mid[i] + t * t * top[i] for i in (0, 1)]
        on |= np.hypot(XX + .5 - c[0], YY + .5 - c[1]) <= 3.0 + .3 * np.sin(np.pi * t)
    B.put(on, *cloth)
    B.lift(on & ~shifted(on, 0, 1), 1.0)
    B.lift(on & ~shifted(on, 0, -1), -.8)
    return top


def legs_side(B, hip):
    t = ('nl_haywood', 3.0)
    for x, dim in ((GX - 1.5, .9), (GX + 1.6, 0)):
        knee = (x - .6 + .3 * (hip[0] - GX), GF - 5.6)
        B.put(along((hip[0] + (.8 if dim == 0 else -.8), hip[1] + .5), knee, 1.7) | along(knee, (x, GF - 1.4), 1.4), t[0], t[1] - dim)
        B.put(box(int(x) - 3, GF - 1, int(x) + 1, GF) & ~box(int(x) - 3, GF - 1, int(x) - 3, GF - 1), 'nl_hair', 2.6 - dim)


def grandfather(p):
    """Everything he does, by pose. Returns his painting and what lies in his hand."""
    B = Tones()
    how = at_pose(GRAND, p)
    cloth, skin = CLOTH['grandfather'], SKIN['grandfather']
    face = ink(skin, 8.0)
    if how in FRONT:                                                          # he has turned to us
        x, y = GX - 1, 42
        for k in (-1, 1):
            B.put(box(x + (-3 if k < 0 else 1), 51, x + (-1 if k < 0 else 3), GF - 1), 'nl_haywood', 3.0 - .5 * (k < 0))
            B.put(box(x + (-4 if k < 0 else 1), GF - 1, x + (-1 if k < 0 else 4), GF), 'nl_hair', 2.6)
        near, far, look, h, bow = FRONT[how]
        k = y + bow
        aside = look in ('side', 'smile')                                     # his face turned to the violinist
        if not far:
            arm(B, 'grandfather', (x - 3.4, y + 2), (x - 5.4, y + 11.6), 1, cloth, (skin[0], skin[1] - 1.6))
        on = box(x - 4, y, x + 4, 51) & ~((YY == y) & (np.abs(XX - x) > 3))
        B.put(on, *cloth)
        B.put(on & (YY == y), cloth[0], cloth[1] + 1.0)
        B.put(on & (YY > y) & (XX == x), 'nl_hullwhite', 7.4)
        B.put(box(x - 1, y, x + 1, y), 'nl_hullwhite', 8.4)
        B.sprite(GRAN[look], x - 4 if aside else x - 3, k - 1, face, aside)
        if h:
            hat(B, x + (h == 'on'), k - (6 if h == 'on' else 9))
        if far:
            arm(B, 'grandfather', (x - 3.6, y + 2), (x + far[0], y + far[1]), 1, (cloth[0], cloth[1] + .6), (skin[0], skin[1] + .5))
        low = near[1] > 9                                                     # a hand before the pavement is darker
        arm(B, 'grandfather', (x + 4.6, y + 1.8), (x + near[0], y + near[1]), -1 if near[1] > 0 else 1, (cloth[0], cloth[1] + .6), (skin[0], skin[1] + (-1.6 if low else .5)))
        return B
    lean, sink, near, side, far, look, hx, hy, h = SIDE[how]
    hip = (GX + .5 + sink * .8, 51.0 + sink)
    legs_side(B, hip)
    a = np.radians(lean)
    top = (hip[0] - SPINE * np.sin(a), hip[1] - SPINE * np.cos(a))
    arm(B, 'grandfather', (top[0] - .8, top[1] + 1.6), far, -1, cloth, skin, 1.6)
    trunk(B, hip, lean, cloth)
    B.sprite(GRAN[look], hx, hy, face, True)
    if h:
        hat(B, *h)
    arm(B, 'grandfather', (top[0] + .6, top[1] + 1.4), near, side, (cloth[0], cloth[1] + .6), (skin[0], skin[1] - (1.4 if how in ('look', 'purse') else 0)))
    return B


# seen from the side: lean, how deep the hips sink, near hand, its elbow's side, far hand, face, the face's left column and chin row, the hat in his hand
HX, HF = 42, 57                                                               # where the hat lies on the blanket: its middle column and its lowest row
SIDE = {'look': (24, 0, (55.8, 52.2), -1, (52.8, 54.4), 'down', 45, 43, None),
        'purse': (18, 0, (54.4, 51.4), -1, (52.8, 53.6), 'side', 46, 42, None),
        'pay': (34, 0, (42.0, 45.0), -1, (52.8, 54.2), 'side', 43, 43, None),
        'take': (62, 1, (44.0, 55.4), -1, (53.4, 56.0), 'down', 40, 50, None),
        'lift': (36, 0, (43.4, 50.0), -1, (52.8, 54.4), 'down', 43, 44, (42, 52)),
        'lay': (62, 1, (46.0, 55.4), -1, (53.4, 56.0), 'down', 40, 50, None)}
# seen from the front: near hand and far hand (None: it hangs) from the middle of the collar, face, hat, how far the head bows
FRONT = {'feel': ((3.6, -6.4), None, 'front', None, 1), 'pat': ((3.6, -7.4), None, 'front', None, 1), 'don': ((5.6, -5.0), None, 'front', 'on', 0),
         'proud': ((6.4, 11.4), None, 'glad', 'on', 0), 'tip': ((5.0, -7.0), None, 'side', 'over', 1),
         'open': ((3.6, 2.6), (-2.6, 2.6), 'smile', None, 0), 'clap': ((1.6, 3.0), (-.4, 3.0), 'smile', None, 0)}


# ---- the child who sells, behind the blanket
def seller(p):
    B = Tones()
    near, side, far, look, down = SELLER[at_pose(SELLS, p)]
    x, f = 32, 54
    cloth, skin = CLOTH['seller'], SKIN['seller']
    if down:                                                                  # sitting on the heels: shoes stay, knees come forward
        cx, y = x + 3, f - 7
        B.put(box(x - 2, f - 1, x - 1, f), 'nl_hullwhite', 7.6)
        B.put(box(x, f, x + 5, f), 'nl_haywood', 2.0)
        B.put(box(x, f - 2, x + 5, f - 1) & ~box(x + 5, f - 2, x + 5, f - 2), 'nl_haywood', 3.6)
    else:
        cx, y = x, f - 11
        for k, dim in ((2, .8), (-1, 0)):
            B.put(box(x + k - 1, f - 5, x + k, f - 1), 'nl_haywood', 3.4 - dim)
            B.put(box(x + k - 1, f, x + k + 1, f), 'nl_hullwhite', 7.6 - dim)
        B.put(box(x - 2, f - 6, x + 2, f - 5), 'nl_haywood', 3.4)
    arm(B, 'seller', (cx + 1.2, y + 1.8), far, 1, cloth, skin, 1.2, True)
    B.put(box(cx - 2, y, cx + 2, y + 2) | box(cx - 2 - down, y + 3, cx + 2 - down, y + 5 - down), *cloth)
    B.put(box(cx - 1, y, cx + 2, y), cloth[0], cloth[1] + 1.0)
    B.sprite(SELL[look], cx - 3, y - 1, ink(skin, 4.4))
    arm(B, 'seller', (cx - .2, y + 1.6), near, side, (cloth[0], cloth[1] + .8), skin, 0, True)
    return B


# near hand, its elbow's side, far hand, face, sitting on the heels
SELLER = {'wait': ((31.0, 50.8), 1, (34.4, 50.4), 'side', 0),
          'ask': ((37.8, 45.8), 1, (34.4, 50.4), 'side', 0),
          'have': ((36.0, 46.8), 1, (34.4, 50.4), 'side', 0),
          'reach': ((40.0, 52.9), 1, (37.4, 53.0), 'down', 1),
          'set': ((39.2, 53.6), 1, (37.4, 53.0), 'down', 1)}


# ---- the violinist
FIDDLE = ['.VvVV...',
          'VvvvvkkS',
          '.vv.v..s']
BOW = 8.6                                                                     # its length, the same in every pose
DRAWN = (.66, -.75)                                                           # the bow's direction, from the hand to the tip


def violinist(p):
    B = Tones()
    x, f = 8, 57
    skin, dress = SKIN['violinist'], CLOTH['violinist']
    for k, dim in ((2, .8), (-1, 0)):
        B.put(box(x + k - 1, f - 4, x + k, f - 1), 'nl_nightblue', 3.4 - dim)
        B.put(box(x + k - 1, f, x + k + 1, f), 'nl_hullwhite', 7.6 - dim)
    y = f - 13
    vx, vy = x + 2, y                                                         # the violin's end under the chin
    B.sprite(['.hh', 'hhh', 'hhh', 'hh.'], x - 6, y - 3, ink(skin, .6))       # her hair tied at the back
    B.dot(x - 4, y - 3, 'nl_tangerine', 6.0)
    arm(B, 'violinist', (x + 1.8, y + 2.2), (vx + 5.8, vy + 2.4), 1, dress, skin, 1.8)
    B.put(box(x - 2, y, x + 2, f - 5), *dress)
    B.put(box(x - 3, f - 7, x + 3, f - 5), *dress)
    B.put(box(x - 3, f - 5, x + 3, f - 5), dress[0], dress[1] - 1.0)
    B.put(box(x, y, x + 2, y), 'nl_hullwhite', 8.4)
    B.sprite(PLAY, x - 3, y - 1, ink(skin, .6))
    B.sprite(FIDDLE, vx, vy + 1, dict(V=('nl_varnish', 7.0), v=('nl_varnish', 5.2), k=('nl_hair', 1.0), S=('nl_varnish', 6.0), s=('nl_varnish', 3.8)))
    fist(B, (vx + 5.8, vy + 2.6), skin)
    s = at_pose(STROKE, p)
    at = (vx + 3.0, vy + .5)
    hand = (at[0] - s * BOW * DRAWN[0], at[1] - s * BOW * DRAWN[1])
    n = int(round(-BOW * DRAWN[1]))
    for i in range(n + 1):
        B.dot(np.floor(hand[0]) + np.round(.88 * i), np.floor(hand[1]) - i, 'nl_haywood', 9.4)
    arm(B, 'violinist', (x - .2, y + 2.0), hand, 1, (dress[0], dress[1] + 2.0), skin)
    return B


# ---- bunting
def pennant(T, x, y, tone, sway=0):
    """One small paper pennant: a flat top on the cord, one soft point."""
    name, s = (('nl_tangerine', 5.4), ('nl_amber', 5.6), ('nl_vermilion', 5.2), ('nl_tangerine', 7.0))[tone]
    for j, (a, b) in enumerate(((0, 4), (0, 4), (1, 3), (2, 2))):
        for u in range(a, b + 1):
            T.dot(x + u + (sway if j > 1 else 0), y + j, name, s + (.6 if u == a else 0) - .4 * (j == 0))


STRINGS = {False: [([(-6, 1), (6, 5), (17, 0), (31, -3)], [(-2, 0), (5, 1), (12, 3), (20, 2)]), ([(31, -3), (46, 1), (57, 5), (70, 2)], [(38, 0), (45, 1), (52, 3), (59, 0)])],
           True: [([(-8, 2), (4, 7), (14, 7), (27, -3)], [(-3, 1), (4, 0), (12, 2), (19, 3)]), ([(27, -3), (38, 7), (52, 9), (70, 0)], [(31, 1), (36, 0), (44, 2), (51, 3), (59, 0)])]}


def bunting(T, art, p):
    for i, (cord, flags) in enumerate(STRINGS[art][::-1]):
        xs, ys = zip(*cord)
        y = np.round(np.interp(XX[0], xs, ys)) if not art else np.round(np.polyval(np.polyfit(xs, ys, 3), XX[0]))
        for x in range(N):
            T.dot(x, y[x], 'nl_haywood', 7.0)
        for j, (x, tone) in enumerate(flags):
            free = art or x < 5 or x > 55
            sway = at_pose({0: 0, 6: 1, 12: 0, 20: -1, 26: 0}, (p + 5 * j + 9 * i) % BEATS) if free else 0
            if not art and x < 10:
                sway = min(sway, 0)
            pennant(T, x, int(y[min(63, max(0, x + 2))]) + 1, tone, sway)


# ---- the tale, by pose
GRAND = {0: 'look', 2: 'feel', 3: 'pat', 4: 'feel', 6: 'purse', 7: 'pay', 9: 'take', 10: 'lift', 11: 'don', 12: 'proud', 14: 'tip', 16: 'lift', 17: 'lay',
         18: 'open', 20: 'clap', 22: 'open', 24: 'clap', 26: 'open', 28: 'clap', 30: 'look'}
SELLS = {0: 'wait', 6: 'ask', 9: 'have', 11: 'wait', 22: 'reach', 24: 'set', 27: 'wait'}
LIES = {0: (HX, HF), 10: None, 17: (HX + 2, HF), 24: (HX, HF)}            # the hat on the blanket
COIN = {0: None, 7: (39, 44), 8: (38, 44), 9: (36, 45), 11: None}
STROKE = {k: (.2, .4, .6, .4)[k % 4] for k in range(32)}


def scene(p, art):
    p %= BEATS
    S = Tones()
    pavement(S)
    wall(S)
    if art:
        front(S)
    for x, y, a in ((10, 57, 5), (34, 54, 4), (GX + 2, GF, 6)):
        shade_under(S, x, y, a)
    stack(S, violinist(p))
    stack(S, seller(p))
    blanket(S)
    toys(S)
    lies = at_pose(LIES, p)
    if lies:
        shade_under(S, lies[0] + 3, lies[1], 2, -1.6)
        hat(S, *lies)
    stack(S, grandfather(p))
    if at_pose(COIN, p):
        S.dot(*at_pose(COIN, p), 'nl_brass', 9.4)
    T = Tones()
    up = PLAN[art]['up']
    T.put(YY >= 0, 'nl_quaybrick', 3.0)
    P = Tones()
    pavement(P)
    stack(T, P)
    stack(T, S, 0, -up)
    bunting(T, art, p)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'blanket market')


if __name__ == '__main__':
    walls = {'brick': [(0, pk.shade('nl_quaybrick', 2.6)), (28, pk.shade('nl_quaybrick', 3.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
