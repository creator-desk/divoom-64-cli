"""sponge-trick: one of the Greece series, held for 7 June 2029. On the quay at Kalymnos an old diver sets a big golden sponge in a full bucket and lifts it out: the bucket is empty. For a 64x64 LED panel.

The picture. A bright morning, a deep blue sea, a pale stone quay. At the left, a step higher than the rest, stands a man of about seventy-five with short white hair, a faded blue shirt and sand trousers rolled up above his bare feet, a crate of small pale sponges behind him. In front of him is a plain metal bucket, seen a little from above so that the water in it, or none, can be read. A girl of six with a black bob and a red-orange dress watches from the other side. Across the water lies a dry island with a few white houses, and a small white boat with a pink band is moored between.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). He lowers the pale dry sponge into the full bucket, one hand at its side and one on top; the water sinks in three steps and the sponge swells and turns from pale sand to a deep golden tan. He lifts it out, holds it up and looks the other way, very innocent. She bends over the rim and looks into the bucket, crouches and tips it to look underneath, pulls it aside and walks round behind it. She comes out below the sponge, turns up both palms, thinks with a hand at her chin, looks up, and waits. He looks down at her and presses, and the water is where it went: one thick blue gush, as wide as the sponge, that breaks on her head and springs off to both sides, and then drops. She throws up her arms and hops, and he laughs with his head back.

How the loop closes. She goes back to the bucket and pushes it under the sponge again, and he presses the rest into it until it stands at the brim. What fell on her and on the stones is left out of the sum: the bucket is full again all the same, and she and the quay are dry within two seconds.

The face. The light text pair stands on the deep top of the morning sky. Everything that moves is at row 30 or below. In the art version the scene stands six rows higher, the sky is lighter, and two sponges lie drying on the stones in front.

Facts, each from a page that was read. Greek National Tourism Organisation, on Kalymnos: famous for its sponge-diving tradition, which shaped the island and was a thriving trade from the middle of the 19th century into the early 20th; divers went out in spring and came home in autumn; the port is Pothia, the land is barren and rocky. FAO, on bath sponges: the Greek bathing sponge is generally round and can grow wider than 35 cm, the honeycomb sponge wider than 30 cm with openings spread unevenly over it, and such sponges take up 20 to 35 times their own weight of water. A reference site of dimensions gives the bath sponge as 10 to 35 cm across and 8 to 18 cm high.

Not found: a page that says a sponge can empty a bucket. That is our trick. By the FAO's figure a dry sponge of 200 grams would hold 4 to 7 litres, which is a small bucket; the weight is our guess. The sand colour is that of a cleaned sponge as shops show it, and no page that was read gives it.

Sizes. About 12.5 px to the metre for the people: the diver 22 px for 1.7 m, the girl 14 px for 1.12 m. The sponge is 10 px wide dry and 11 px full, some 80 to 90 cm, more than twice the largest that the pages give. The bucket is 12 px wide and 10 high, 95 by 80 cm, a tub by that scale. Both are large so that the water and the holes can be seen, and they are large together.

Where it departs from life. A sponge held up like that would drip all the while, and this one keeps it to itself until it is pressed. The people are nobody in particular, and the quay is no particular quay. There is no diving gear, no church, no monument and no lettering.

Set here: `arm`, which bends at an elbow between two fixed bones, has the same number of pixels in every pose and stops the build when a hand is out of reach; a sponge in three shapes and three tones of one ramp; `gush`, falling water drawn by hand for each beat.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'sponge-trick'
FRAMES, SPEED = 48, 200
META = {"title": "Where the Water Went", "category": "creative",
        "description": "A bright morning on the quay at Kalymnos. An old diver sets a big golden sponge in a full bucket and lifts it out, and the bucket is empty. A small girl looks into it, underneath it and behind it. Then she stands exactly below the sponge and looks up. "
                       "#greece #kalymnos #sponge #magictrick #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'gr_limewall': pk.make_ramp(['#1E3670', '#44649E', '#8CA6CE', '#C4D0E0', '#ECECE4', '#FFFDF2']),
    'gr_noonsea': pk.make_ramp(['#081C4C', '#0C3E84', '#1468B4', '#3C9CD0', '#90D0E4', '#F0FCF6']),
    'gr_dryearth': pk.make_ramp(['#4A3830', '#846C50', '#B69C72', '#DAC698', '#F0E4C0', '#FFFBE8']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'gr_peony': pk.make_ramp(['#5A1E48', '#A43C70', '#E0709C', '#F6A8C0', '#FCD8DE', '#FFFAF6']),
    'gr_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'gr_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'gr_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'gr_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'gr_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'gr_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'gr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'gr_straw': pk.make_ramp(['#3A2A2C', '#70543A', '#A48048', '#D0AE68', '#EACD98', '#FAF0DA']),
})
# drawn in quarter steps
FINE = ('gr_limewall',)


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


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the story, pose by pose (32 poses). Rows are the face's; the art version stands UP rows higher
UP = 6
GROUND, STEP = 60, 54                 # the rows her feet and his stand on
S = 17                                # the column of his front shoulder when he stands upright
SPOT, ASIDE = S + 2, S + 15           # the bucket's left column below the sponge, and after she has pulled it away
#      him: (attitude, head, column the head is moved by)
HIS = {0: ('press', 'down', 0), 1: ('hold', 'down', 0), 2: ('half', 'down', 0), 3: ('dip', 'down', 0), 6: ('half', 'level', 0), 7: ('hold', 'away', 0), 18: ('hold', 'level', 0), 20: ('hold', 'down', 0), 21: ('press', 'down', 0),
       23: ('press', 'laugh', 0), 24: ('press', 'laugh', 1), 25: ('press', 'laugh', 0), 26: ('press', 'laugh', 1), 27: ('hold', 'level', 0), 30: ('press', 'down', 0)}
#      the sponge: (shape, how wet)
WET = {0: ('pressed', 'dry'), 1: ('dry', 'dry'), 3: ('pressed', 'dry'), 4: ('pressed', 'half'), 5: ('full', 'full'), 21: ('pressed', 'full'), 24: ('pressed', 'half'), 27: ('full', 'half'), 30: ('pressed', 'half')}
#      the water in the bucket, 3 to the brim, 0 none; and where the bucket is: (column, 0 upright or 1 tilted)
LEVEL = {0: 2, 1: 3, 4: 2, 5: 1, 6: 0, 31: 1}
PAIL_AT = {0: (SPOT, 0), 10: (SPOT, 1), 12: (S + 10, 0), 13: (ASIDE, 0), 28: (S + 10, 0), 29: (SPOT, 0)}
#      her: (drawing, column, row of her feet)
HERS = {0: ('stand', S + 15, GROUND), 8: ('bend', S + 10, GROUND), 10: ('crouch', S + 13, GROUND), 12: ('haul', S + 21, GROUND), 13: ('pull', S + 26, GROUND),
        14: ('stand', S + 16, GROUND - 4), 15: ('stand', S + 14, GROUND - 4), 16: ('shrug', S + 1, GROUND), 18: ('think', S + 3, GROUND), 19: ('up', S + 3, GROUND), 23: ('laugh', S + 1, GROUND), 24: ('hop', S + 1, GROUND - 1),
        25: ('laugh', S + 1, GROUND), 26: ('hop', S + 1, GROUND - 1), 27: ('pull', S + 26, GROUND), 28: ('push', S + 21, GROUND), 29: ('pull', S + 15, GROUND), 30: ('stand', S + 15, GROUND)}

# ---- the sponge: one lump, highest right of the middle, with holes at its edge. y body, l light, h pores, a step and a half darker in the same hue, s the under side
SPONGE = {
    'dry': ['.....ll...', '...llyyll.', '.lllyyhyyl', 'lyyhyyyyy.', '.yyyyyhyyy', 'yhyyhyyyy.', 'yyyyyyyhys', '.yss.ysss.'],
    'full': ['......ll...', '....llyyll.', '.lllyyyhyyl', 'lyyhyyyyyy.', 'yyyyyhyyhyy', '.yhyyyyyyyy', 'yyyyhyyhyy.', 'yhyyyyyyyss', '.yys.yssss.'],
    'pressed': ['....ll..', '..llyyl.', '.lyyhyyl', 'lyyyyyy.', 'yyhyyhyy', '.yyyyyys', 'yyyhyyhs', '.yysyss.'],
}
TONES = {'dry': 7.5, 'half': 6.6, 'full': 5.6}


def sponge(T, how, tone, x, foot):
    t = TONES[tone]
    T.sprite(SPONGE[how], x, foot, {'l': ('gr_straw', t + .8), 'y': ('gr_straw', t), 'h': ('gr_straw', t - 1.5), 's': ('gr_straw', t - 1.1)})


# ---- the bucket, seen a little from above: rim, inside, body. i, j, k: the inside from the back wall to the front
PAIL = ['...RRRRRR...', '.RRiiiiiiRR.', 'RjjjjjjjjjjR', 'rRkkkkkkkkRr', 'mrRRRRRRRRrd', '.mMmmmmmmdd.', '.mMmmmmmmdd.', '.muuuuuuuud.', '..Mmmmmmdd..', '..Mmmmmmdd..']


TILTED = ['......RRRR...', '...RRRiiiRR..', '..RiiijjjjR..', '.RjjjjjkkkRr.', 'RjjkkkkkRRRd.', 'RkkkkRRRmmdd.', 'rRRRRmmmmmdd.', '.mMmmmmmuudd.', '..mMmmuummmd.', '..muuummmmd..', '...Mmmmmdvv..', '...Mmmvvvv...']


def pail(T, x, foot, level, tilt=0):
    dark = {'i': ('gr_steel', 2.6), 'j': ('gr_steel', 1.6), 'k': ('gr_steel', 1.0)}
    wet = {'i': ('gr_boatblue', 7.6), 'j': ('gr_boatblue', 6.4), 'k': ('gr_boatblue', 5.6)}
    leg = {'R': ('gr_steel', 8.6), 'r': ('gr_steel', 6.8), 'm': ('gr_steel', 6.2), 'M': ('gr_steel', 7.8), 'd': ('gr_steel', 4.4), 'u': ('gr_steel', 4.6), 'v': ('gr_greystone', 4.6)}
    for n, k in enumerate('kji'):
        leg[k] = wet[k] if level > n else dark[k]
    T.sprite(TILTED if tilt else PAIL, x, foot, leg)
    if level == 3:
        for i in (4, 5):
            T.dot(x + i, foot - 8, 'gr_boatblue', 9.4)


# ---- the diver. Heads look left here and are turned; w, W hair, s, S skin, m the mouth, e the eye
OLD = {'w': ('gr_hair', 9.4), 'W': ('gr_hair', 8.8), 's': ('gr_skinchestnut', 5), 'S': ('gr_skinchestnut', 4.4), 'm': ('gr_skinchestnut', 4.2), 'e': ('gr_hair', .6), 'n': ('gr_skinchestnut', 5.2)}
OLDHEAD = {'level': ['..wwww.', '.wwwwww', '.ssswWW', '.sessSW', 'nssssSW', '.smmss.', '.ssss..'],
           'down': ['..www..', '.wwwwww', '.wwwwWW', '.ssswWW', '.sessSW', 'nssssS.', '.smss..'],
           'laugh': ['..wwww.', '.ssswww', '.sessWW', 'nsssssW', '.mmssS.', '.ssss..', '...ss..']}
SHIRT, SHADE, LIGHT = ('gr_shirtblue', 5.0), ('gr_shirtblue', 3.8), ('gr_shirtblue', 6.2)
TROUSERS, FARLEG = ('gr_dryearth', 3.2), ('gr_dryearth', 2.2)
UPPER, FORE = 4.4, 4.5


def seg(a, b):
    """The distance of every pixel's middle from the line between two points."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX + .5 - a[0]) * dx + (YY + .5 - a[1]) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - a[0] - t * dx, YY + .5 - a[1] - t * dy)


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


def nearest(d, n):
    """The n pixels nearest to a line: every arm has the same number of pixels in every pose."""
    on = np.zeros(N * N, bool)
    on[np.argsort(np.round(d, 3), axis=None, kind='stable')[:n]] = True
    return on.reshape(N, N)


def arm(T, a, c, sleeve, skin, side=-1):
    """Shoulder a, hand c (the upper left of its four pixels): two bones of fixed length, 9 pixels of upper arm and 8 of forearm, the last 4 of them bare wrist, and 4 of hand. Stops the build when the hand is out of reach."""
    q = (c[0] + 1, c[1] + 1)
    dx, dy = q[0] - a[0], q[1] - a[1]
    d = np.hypot(dx, dy)
    if d > UPPER + FORE:
        raise ValueError(f'hand {c} is {d:.1f} from the shoulder {a}')
    t = (d * d + UPPER ** 2 - FORE ** 2) / (2 * d)
    h = np.sqrt(max(0, UPPER ** 2 - t * t))
    e = (a[0] + dx / d * t + side * dy / d * h, a[1] + dy / d * t - side * dx / d * h)
    hand = (XX >= c[0]) & (XX <= c[0] + 1) & (YY >= c[1]) & (YY <= c[1] + 1)
    fore = nearest(seg(e, q) + 99 * hand, 8)
    up = nearest(seg(a, e) + 99 * (hand | fore), 9)
    T.put(up, *sleeve)
    T.put(fore, *sleeve)
    T.put(nearest(np.hypot(XX + .5 - q[0], YY + .5 - q[1]) + 99 * ~fore, 4), *skin)
    T.put(hand, skin[0], 6.0)
    ring = np.zeros((N, N), bool)
    for sh, ax in ((1, 0), (-1, 0), (1, 1), (-1, 1)):
        ring |= np.roll(hand, sh, ax)
    on = ring & ~hand & (T.name == T.index('gr_straw'))                                 # the sponge gives a little under the fingers
    T.step[on] = np.maximum(T.step[on] - 1, 4)


#      attitude: (hip column, hip row, front shoulder, crown row, head column, hands: rear and front, sponge column and foot)
POSE = {'hold': (S - 5, 48, (S + 1, 41), 33, S - 7, (S + 3, 37), (S + 8, 37), S + 2, 38),
        'press': (S - 5, 48, (S + 1, 41), 33, S - 7, (S + 3, 37), (S + 7, 37), S + 3, 38),
        'half': (S - 5, 49, (S + 2, 42), 34, S - 5, (S + 4, 44), (S + 9, 44), S + 3, 44),
        'dip': (S - 6, 49, (S + 2.4, 44), 37, S - 2, (S + 3, 48), (S + 10, 45), S + 4, 53)}


def diver(T, p, o):
    how, look, dx = at_pose(HIS, p)
    hx, hy, (sx, sy), crown, x0, rear, front, gx, foot = POSE[how]
    hy, sy, crown, foot = hy - o, sy - o, crown - o, foot - o
    step = STEP - o
    # legs: the far one a step darker; trousers rolled over the ankle, bare feet
    bent = how in ('dip', 'half')
    for x, tone, skin in ((hx + 1, FARLEG, OLD['S']), (hx + 3.4, TROUSERS, OLD['s'])):
        knee = (x + 1.2 + 1.4 * bent, hy + 2.6)
        T.put((np.minimum(seg((x + .6, hy), knee), seg(knee, (x + .8, step - 1.4))) <= 1.2) & (YY < step - 2), *tone)
        for i in (1, 2):
            T.dot(x, step - i, *skin)
            T.dot(x + 1, step - i, *skin)
        for i in range(3):
            T.dot(x + i, step, *skin)
    # the arm behind, trunk, neck, head
    T.put(poly([(sx - 5, sy), (sx + 1, sy), (hx + 5.6, hy + 1), (hx - .4, hy + 1)]), *SHIRT)
    sponge(T, *at_pose(WET, p), gx, foot)
    gush(T, p, o)
    for i in (3, 4, 5):
        T.dot(x0 + i, sy - 1, *OLD['S'])
    T.sprite(OLDHEAD['level' if look == 'away' else look], x0 + dx, crown + 6, OLD, flip=look != 'away')
    arm(T, (sx - 3, sy + 1.4), (rear[0], rear[1] - o), SHADE, OLD['S'])
    arm(T, (sx + .4, sy + 1.4), (front[0], front[1] - o), LIGHT, OLD['s'], side=1 if how == 'dip' else -1)


# ---- the girl, looking left. h, H hair, a the near arm, A the far one, d, D the dress, o the far leg
GIRL = {
    'stand': ['...hhhh..', '..hhhhhh.', '..ssshhh.', '..seshhh.', '.nssshhh.', '..ssshh..', '...ssdd..', '..adddd..', '..adddd..', '..addddD.', '..adddDD.', '.aa.s..o.', '....s..o.', '...ss.oo.'],
    'bend': ['..hhhh.....', '.hhhhhh....', 'sshhhhhd...', 'sesshhddd..', 'nssshaddDd.', 'sss.aaddDD.', '...aa.dddDD', '...a..ddddD', '.......ddDD', '.......s.o.', '.......s.o.', '......ssoo.'],
    'crouch': ['....hhhh..', '...hhhhhh.', '...ssshhh.', '...seshhh.', '..nssshhhd', '...ssshddD', '....aaddDD', '.aaaa.ddDD', '....ssdddD', '....s.sddD', '...ss.ssoo'],
    'pull': ['...hhhh..', '..hhhhhh.', '..ssshhh.', '..seshhh.', '.nssshhh.', '..ssshh..', '...ssdd..', 'a.aaddd..', 'aaadddd..', '...ddddD.', '...dddDD.', '....s..o.', '....s..o.', '...ss.oo.'],
    # halfway with the bucket, five columns before 'pull': backward with it, the far heel up, and forward again, the near heel up. The foot that bears her keeps its column
    'haul': ['...hhhh...', '..hhhhhh..', '..ssshhh..', '..seshhh..', '.nssshhh..', '..ssshh...', '...ssdd...', 'a.aaddd...', 'aaadddd...', '...ddddD..', '...dddDD..', '...o....s.', '..oo.....s', '.o......ss'],
    'push': ['...hhhh...', '..hhhhhh..', '..ssshhh..', '..seshhh..', '.nssshhh..', '..ssshh...', '...ssdd...', 'a.aaddd...', 'aaadddd...', '...ddddD..', '...dddDD..', '..o....s..', '.o......ss', 'oo......s.'],
    'shrug': ['.....hhhh....', '....hhhhhh...', '....ssshhh...', '....seshhh...', '...nssshhh...', '....ssshh....', '.....ssdd....', '.a..adddda..a', '.aaaakdddaaaa', '.....ddddD...', '.....dddDD...', '......s..o...', '......s..o...', '.....ss.oo...'],
    'think': ['...hhhh..', '..hhhhhh.', '..ssshhh.', '..seshhh.', '.nssshhh.', '..ssshh..', '.a.ssdd..', '.a.addd..', '.aaaddd..', '...ddddD.', '...dddDD.', '....s..o.', '....s..o.', '...ss.oo.'],
    'up': ['...hhhhh..', '..ssshhhh.', '.nseshhhh.', '..ssshhhh.', '..ssshhh..', '...sshh...', '....sdd...', '..adddd...', '..adddd...', '..addddD..', '..adddDD..', '.aa.s..o..', '....s..o..', '...ss.oo..'],
    'laugh': ['.....hhhhh...', '....ssshhhh..', '...nseshhhh..', '....ssshhhh..', '..a.ssshhh.a.', '..aa.sshh..a.', '...aa.sdd.aa.', '....addddaa..', '.....dddd....', '.....ddddD...', '.....dddDD...', '......s..o...', '......s..o...', '.....ss.oo...'],
}


def girl(T, p, o):
    how, x, foot = at_pose(HERS, p)
    wet = at_pose(SOAKED, p)
    leg = {'h': ('gr_hair', 1.0 - .6 * wet), 'H': ('gr_hair', 2.4), 's': ('gr_skinchestnut', 5.6), 'S': ('gr_skinchestnut', 4.6), 'n': ('gr_skinchestnut', 5.6), 'e': ('gr_hair', .4), 'a': ('gr_skinchestnut', 6.4), 'o': ('gr_skinchestnut', 4.6),
           'd': ('gr_tangerine', 4.4 - wet), 'k': ('gr_tangerine', 4.4 - wet), 'D': ('gr_tangerine', 3.4 - wet)}
    T.sprite(GIRL['laugh' if how == 'hop' else how], x, foot - o, leg)
    for c, row in BEADS.get(p, ()):
        T.dot(S + c, row - o, 'gr_boatblue', 7.4)


# ---- the falling water. A drop: (column from S, pose in which it leaves the sponge, row it ends on, length); it falls FALL rows a pose
FALL = 5
OVER_HER = [(2, 22, 60, 2), (13, 22, 60, 1), (2, 23, 60, 3), (12, 23, 60, 2), (14, 23, 60, 2), (1, 24, 60, 1), (13, 24, 60, 3), (2, 24, 60, 1), (14, 25, 60, 1), (3, 25, 60, 2), (6, 25, 46, 2), (9, 25, 46, 2), (7, 26, 46, 1), (10, 26, 46, 2)]
INTO_IT = [(8, 29, 53, 1), (5, 30, 53, 3), (9, 30, 53, 3), (10, 30, 53, 1), (6, 30, 53, 2), (7, 31, 53, 3), (4, 31, 53, 2), (10, 31, 53, 3), (5, 31, 53, 1), (8, 31, 53, 2), (6, 32, 52, 3), (9, 32, 52, 2), (7, 32, 52, 1)]


# the gush, from the sponge's under side at row 39 to her hair, a column no wider than the sponge, and an arc that springs off to each side: W white, b, c, m ever deeper blue; columns from S
GUSH = {21: ['....mcbmcb', '....cbmcmc', '.....bmcbm', '.....m.cb', '.......cW', '', '.......b'],
        22: ['....mcbmcbm', '....mcbmcbm', '....ccbmccm', '.....cmbcmW', '.....mbcmc', '..c..mcmbcbm.c', '.b.c.cbmccm.b.b', '.m..WcmbcmcW..m'],
        23: ['....cmbcmcb', '....cmbcmcb', '....Wmccmbc', '.....mbcmbc', '....mbccmc', '..bc.bcmcbm.cb', '.c..ccmbcmc.c..c', 'm...WcbmcWcW...m', 'm..............m'],
        24: ['....bcmcbm', '....bcmcbm', '....mcmcbcW', '.....cbmcb', '.....cbmccm', '.cb..cmbcm..bc', 'm..cWbcmcbWc..m', 'm.............m'],
        25: ['', '.....m.cb', '.....c.cbm', '......mcb', '.....cmbc', '.....mcbmc', '..cb..bmcb.bc', '.m..WcmccWW..m', '.m...........m']}
WATER = {'W': (10, 6.0), 'b': (8.0, 5.4), 'c': (6.9, 4.9), 'm': (5.8, 4.4)}                  # over the sea, over the pale stone


def on_stone(T, x, y):
    return T.name[y, x] == T.index('gr_greystone')


def gush(T, p, o):
    for i, row in enumerate(GUSH.get(p, ())):
        for c, k in enumerate(row):
            if k != '.':
                x, y = S + c, 39 + i - o
                T.dot(x, y, 'gr_boatblue', WATER[k][int(on_stone(T, x, y))])


def water(T, p, o):
    up = at_pose(HERS, p)[0] == 'hop'
    for c, born, end, n in OVER_HER + INTO_IT + [(c, b - BEATS, e, n) for c, b, e, n in INTO_IT]:
        end -= up and end < 50
        top = 46 if c < 5 or c > 10 else 45 if c < 8 else 41
        head = top + (c * c * 3 + born) % 5 + FALL * (p - born)
        if p < born or head - n + 1 > end + FALL - 2:
            continue
        for row in range(head - n + 1, head + 1):
            if top <= row <= end:
                x, y = S + c, row - o
                T.dot(x, y, 'gr_boatblue', (4.6 if row < head else 5.4) if on_stone(T, x, y) else (7.4 if row < head else 9.4))
        if head > end and end < 50 and c in (6, 9):                                     # it breaks on her hair: a pixel to one side
            T.dot(S + c + (1 if c > 6 else -1), end - 1 - o, 'gr_boatblue', 8.6)


SOAKED = {0: 0, 22: 1, 30: .5}
BEADS = {22: ((7, 48),), 23: ((9, 54), (7, 55)), 24: ((7, 47), (6, 54), (10, 50)), 25: ((7, 56), (9, 54), (10, 50)), 26: ((10, 49), (7, 54), (9, 56)), 27: ((32, 50), (31, 56)), 28: ((27, 50), (25, 56)), 29: ((19, 57),)}


STONE = 'gr_greystone'
#      the wet patch on the quay: pose: half its width
PATCH = {0: 0, 23: 3, 24: 5, 30: 4, 31: 2}
SMALL = {'l': ('gr_straw', 8.4), 'm': ('gr_straw', 7.6), 'h': ('gr_straw', 6.2), 's': ('gr_straw', 6.4), 'w': (STONE, 5.0), 'W': (STONE, 6.2), 'v': (STONE, 3.0)}
CRATE = ['.lml..ll.', 'lmhmllmhm', 'mmmmsmmms', 'WWWWWWWWW', 'vvvvvvvvv', 'wWwwwWwww', 'vvvvvvvvv', 'wwWwwwwWw']
DRYING = ['..ll.lm.....lm..', '.lmmlmhm..llmmm.', 'lmhmmmmms.mmhmms', 'vssmsmssv.vsmssv']
BOAT = ['.......kk.....', 'R......kk....R', 'wRRRRRRRRRRRRw', '.wwwwwwwwwwww.', '..ssssssssss..']


def place(T, p, art):
    o = UP if art else 0
    edge, sea = 47 - o, 36 - o
    if art:
        T.put(YY < 64, 'gr_boatblue', whole(np.interp(YY, (0, 12, 22, 30), (2.0, 3.0, 4.4, 5.6)), 4))
    else:
        T.put(YY < 64, 'gr_boatblue', whole(np.interp(YY, (0, 12, 25, 31, 36), (.6, .9, 1.4, 2.4, 3.4)), 4))
    # the island opposite, bare and dry, with a few white houses at the water
    top = sea - np.round(np.interp(XX, (33, 38, 43, 47, 50, 55, 59, 64), (0, 2, 3, 6, 5, 3.4, 6, 7.4)))
    T.put((YY >= top) & (YY < sea), 'gr_dryearth', np.where(YY <= top + (XX % 4 < 2), 3.8, 3.0))
    for x, h in ((44, 1), (46, 2), (47, 1), (49, 2), (52, 1), (53, 2), (57, 1), (60, 2), (61, 2)):
        T.put((XX == x) & (YY < sea) & (YY >= sea - h), 'gr_limewall', 7.4 if x % 2 else 6.0)
    T.put((YY >= sea) & (YY < edge), 'gr_noonsea', whole(np.interp(YY, (sea, edge), (3.0, 4.0)), 2))
    T.put((YY >= sea) & (YY < edge) & (YY % 3 == 1) & (vn(XX / 3, YY, 2.0, 3) > .62), 'gr_noonsea', 4.6)
    T.sprite(BOAT, 45, 42 - o, {'w': ('gr_limewall', 7.4), 'R': ('gr_peony', 4.0), 's': ('gr_noonsea', 2.0), 'k': ('gr_limewall', 6)})
    # the quay: pale stone, its edge in the light, few joints
    T.put(YY >= edge, STONE, 7.8)
    T.put(YY == edge, STONE, 9.0)
    T.put((YY == edge + 6) & (XX > S + 1), STONE, 7.0)
    for c, a, b in ((40, 1, 5), (26, 1, 5), (56, 1, 5), (34, 7, 15), (52, 7, 15)):
        T.put((XX == c) & (YY >= edge + a) & (YY <= edge + b), STONE, 7.0)
    T.sprite(['.lkkkk.', 'lkkkkkK', '..KKK..', '..kkK..', '..kkK..', '.kkkkK.'], 55, 52 - o, {'l': ('gr_steel', 6.6), 'k': ('gr_steel', 5.2), 'K': ('gr_steel', 4.0)})
    if art:
        T.put(YY >= 57, STONE, 7.2)
        T.put((YY == 57) | (YY > 57) & ((XX == 23) | (XX == 60)), STONE, 6.4)
        T.sprite(DRYING, 39, 62, {**SMALL, 'v': (STONE, 5.4)})
    w = at_pose(PATCH, p)
    if w:
        T.put((np.abs(XX - S - 7.5) <= w - 1.5 * np.abs(YY - 61 + o)) & (YY >= 60 - o), STONE, 6.0)
    # the higher level he stands on, and his crate
    T.put((XX <= S + 1) & (YY >= 50 - o) & (YY <= 54 - o), STONE, 8.8)
    T.put((XX <= S + 1) & (YY == 55 - o), STONE, 9.4)
    T.put((XX <= S + 1) & (YY >= 56 - o) & (YY <= 60 - o), STONE, 5.6)
    T.put((XX == 8) & (YY >= 56 - o) & (YY <= 60 - o), STONE, 4.8)
    T.sprite(CRATE, 0, 53 - o, SMALL)


def scene(p, art):
    p = p % BEATS
    T = Tones()
    o = UP if art else 0
    place(T, p, art)
    x, tilt = at_pose(PAIL_AT, p)
    far = at_pose(HERS, p)[2] < GROUND - 1
    if far:
        girl(T, p, o)
    pail(T, x, GROUND - o, at_pose(LEVEL, p), tilt)
    diver(T, p, o)
    if not far:
        girl(T, p, o)
    water(T, p, o)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'where the water went')


if __name__ == '__main__':
    skies = {'the deep sky': [(y, pk.shade('gr_boatblue', s)) for y, s in ((0, .6), (24, 1.4))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
