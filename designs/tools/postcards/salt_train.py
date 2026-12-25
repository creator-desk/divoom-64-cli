"""salt-train: one of the Kansas series, held for the week of 11 June 2029. A little train has stopped beside a heap of salt deep in an old mine, every visitor may take one lump no bigger than a hard hat, and one of them is measuring very carefully. For a 64x64 LED panel.

The picture. A wide gallery cut in rock salt: a level dark ceiling, three warm bulbs under it, walls of uneven grey and white layers that dip a little, a squared pillar with a dark way off beside it. A small open train of our own, an orange battery engine and two teal cars, stands on its rail. In it sit the driver and six visitors, all unlike, in white and yellow hard hats, each visitor with a small lump on the rim of the car. In front of them a heap of angular lumps lies in the light. Before it, at a block as high as his waist, stands a bald man of sixty in a blue shirt with his yellow hat in his hands. Everybody watches him.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). He holds the hat over the lump and lets it down: the lump sticks out at the right by a hair. He turns the hat round: it sticks out at the left. He turns it back: the right again. He takes the hat up in one hand and with the other stands the lump on end, puts the hat over it, and nothing sticks out at either side. The visitors sit up, one after another. He puts his hat on and lifts the lump. Meanwhile the light of the driver's hand lamp has wandered along the wall and comes to rest on the heap, and crystal faces flash there one by one.

How the loop closes. Better make sure: he sets the lump down again, on its broad side, and takes off his hat. All the visitors sink back a row together, the driver last, and the lamp goes out. On its broad side the lump is of course too wide again.

The face. The light text pair stands on the dark ceiling, one even tone; the bulbs hang below it, and nothing moves above row 28 between columns 10 and 54. The art version lowers no figure and lifts the ceiling instead: sixteen more rows of striped wall.

Facts, each from a page that was read. The museum in the mine, its pages on attractions and on visits: 650 feet down, 90 seconds in the hoist; hard hats at all times below ground; a 15-minute train ride on original rails through the old workings; a 30-minute tram tour on which every visitor collects a souvenir piece of salt; 68 degrees Fahrenheit all year. Kansas Geological Survey, Salt in Kansas: the salt was laid down in the Permian, about 275 million years ago, where a sea dried up faster than it was filled; about four fifths of the rock is salt and much of the rest shale; it is mined in a pattern of square rooms and square pillars. Kansas Geological Survey, Bulletin 214: light and dark bands in the salt, from clay or anhydrite. Wikipedia on the mine: the souvenir comes from a salt pile where the tour stops; ceilings of 11 to 17 feet.

Not found in a source: that a piece may be no bigger than a hard hat, which is the rule of this picture, and that the pile lies on the train's way. The museum's page has the souvenir on the tram tour; here one little train does both.

Sizes. The man stands nearest, 17 px for about 1.7 m, so 10 px to the metre; the train stands behind him at about 7 px to the metre. His hat is 7 px or 0.7 m long, more than twice life, because the picture turns on it; the lump is 8 by 4 px lying and 6 by 5 px standing. The wall of the art version is 34 px or 4.9 m high, a little under the highest ceiling named. The layers are far thicker than in life, where they are often a finger wide or less.

Where it departs from life. The breathing gear every visitor carries is left out. The train, its colours and everybody in it are ours, the place is drawn from no photograph, and there is no lettering.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'salt-train'
FRAMES, SPEED = 48, 200
META = {"title": "As Big as a Hat", "category": "creative",
        "description": "Down in the old salt mine at Hutchinson the little train has stopped beside the heap. Each visitor may take one piece of salt, no bigger than a hard hat. Six visitors have theirs and sit in the train. The seventh has taken off his hat and is measuring very carefully. The lump sticks out at one side, then at the other. He stands it on end, and it fits. Better make sure, though: off comes the hat again, and the whole train sighs. "
                       "#kansas #saltmine #train #hardhat #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ks_saltmine': pk.make_ramp(['#100E1C', '#2E2C3C', '#625C64', '#A89884', '#E6D0A4', '#FFFAEA']),
    'ks_rosesalt': pk.make_ramp(['#3A3250', '#6E5C7C', '#A88E9E', '#D6C0BE', '#F4E8DA', '#FFFDF4']),
    # ---- carried over through Greece's opener from earlier series, colours unchanged
    'ks_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'ks_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'ks_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'ks_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ks_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ks_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'ks_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'ks_lastsnow': pk.make_ramp(['#44507C', '#7884A8', '#AAB2C6', '#D4D4D4', '#F4EEDE', '#FFFDF4']),
    'ks_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'ks_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ks_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ks_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'ks_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'ks_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ks_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ks_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ks_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'ks_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('ks_saltmine', 'ks_rosesalt',)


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


# ---- the story, pose by pose (32 poses); the loop opens with the hat over the lump
#      the hat: its left column, the row of its brim, and which way its peak points (1 right, -1 left); 'head' when it is worn, a column forward while his hand is at the brim
HAT = {0: (27, 52, 1), 2: (28, 57, 1), 4: (29, 57, -1), 6: (28, 57, 1), 8: (27, 52, 1), 9: (27, 51, 1), 13: (28, 56, 1), 18: (27, 51, 1), 19: (18, 47, 1), 20: 'head', 28: (18, 47, 1), 29: (27, 52, 1)}
#      the lump: lying flat, tipped, standing on end, or carried on end; left column and lowest row
LUMP = {0: ('flat', 28, 57), 10: ('tip', 28, 57), 11: ('end', 28, 57), 21: ('end', 28, 55), 26: ('flat', 28, 57)}
#      the arms: near, far
ARMS = {0: 'over', 2: 'down', 4: 'turn', 6: 'down', 8: 'over', 9: 'tip', 12: 'over', 13: 'down', 18: 'over', 19: 'don', 20: 'take', 21: 'carry', 26: 'take', 28: 'don', 29: 'over'}
#      he peers: the head a column forward
PEER = {0: 0, 2: 1, 8: 0, 13: 1, 15: 0, 29: 0}
#      rows the visitors sit up when it fits, one after another, and sink again all together, the driver last
UP = 15
SIGH = 28


# ---- the gallery
ROCK, SALT = 'ks_saltmine', 'ks_rosesalt'
BANDS = ((0, 2), (2, 2), (4, 3), (7, 3), (10, 2), (12, 2), (14, 4), (18, 3), (21, 2), (23, 3), (26, 3), (29, 2), (31, 3), (34, 3), (37, 2), (39, 3), (42, 9))
LAMPS = (14.5, 37.5, 61.5)


def bands(y):
    """The wall's level layers by row: grey and white by turns, uneven in thickness, 1 for a white one."""
    out = np.zeros_like(y)
    for i, (a, n) in enumerate(BANDS):
        out = np.where((y >= a) & (y < a + n), i % 2, out)
    return out


def gallery(T, art, q):
    top = 10 if art else 26
    b = bands(np.round(YY + (XX - 30) * .035 + .9 * (vn(YY, 0 * YY, 2.2, 9) - .5)))                                 # the layers dip a little, by a row at a time
    T.put(YY < 64, ROCK, whole(np.interp(YY, (0, 12, 25), (1.2, 1.6, 2.2) if not art else (1.0, 2.0, 2.0)), 4))
    wall = (YY >= top) & (YY < 45)
    T.put(wall, ROCK, 2.4 + 2.35 * b)
    # a dark way off to the next gallery, and the squared pillar beside it
    T.put(wall & (XX >= 40) & (XX < 47) & (YY >= top + 1), ROCK, 1.0 + .5 * b)
    T.put(wall & (XX >= 47) & (XX < 50), ROCK, 1.9 + 1.0 * b)
    T.put(YY == top, ROCK, 1.0)
    # the floor of trodden salt
    f = 1.9 + .8 * (np.hypot((XX - 30) / 22, (YY - 60) / 6) < 1) + .5 * (vn(XX * .6, YY * 1.6, 3, 8) > .6)
    T.put(YY >= 45, ROCK, f)


def glow(im, T, art, q):
    """The warm light of the three lamps on the wall, in even rings."""
    top = 10 if art else 26
    wall = np.isin(T.name, [T.index(ROCK)]) & (YY > top) & (YY < 45)
    L = np.zeros((N, N))
    for x in LAMPS:
        r = np.hypot(XX - x, (YY - top - 1) * (.9 if art else 1.0))
        L = np.maximum(L, np.clip(1.15 - r / (17 if art else 13), 0, 1))
    x, s = beam(q)
    y = 21 if art else 33
    L = L + (YY >= (0 if art else 28)) * s * np.clip(1.3 - np.hypot((XX - x) / 9, (YY - y) / 7), 0, .8)
    L = np.round(np.where(wall, L, 0) * 5) / 5
    im *= 1 + L[..., None] * np.array((.50, .37, .16))
    im[wall] = np.clip(im[wall], 0, 235)


def beam(q):
    """Where the driver's hand lamp points on the wall, and how strongly: it glides from left to right and comes to rest on the heap."""
    x = np.interp(q, (0, 20, 31), (8, 58, 58))
    return x, float(np.interp(q, (0, 1, 26, 28, 31), (0, .5, .5, 0, 0)))


#      lumps of the heap, angular: a lit top, b the side toward the lamps, c a side in half light, d shade, e the seam under it
ROCKS = {'big': ['....aaaaaa.', '..aaaaaaacd', 'aaaaaaaccdd', 'bbbbbbccddd', 'bbbbbbccddd', 'bbbbbbccdd.', '.bbbbbccd..', '.eeeeeee...'],
         'slab': ['......aaaa', '...aaaaacd', 'aaaaaaaccd', 'bbbbbbbcdd', '.bbbbbbcd.', '..eeeeee..'],
         'tall': ['...aa..', '..aaac.', '.aaaacc', '.bbbccd', 'bbbbcdd', 'bbbbcdd', 'bbbbcd.', '.eeeee.'],
         'mid': ['..aaaa..', 'aaaaaacd', 'bbbbbccd', 'bbbbbcdd', '.bbbbcd.', '.eeeee..'],
         'low': ['..aaa.', 'aaaacd', 'bbbbcd', '.eeee.'],
         'bit': ['.aac', 'bbbd', 'eee.']}
TONE = dict(a=8.0, b=6.2, c=4.8, d=3.4, e=1.2)
#      kind, left column, lowest row, mirrored, how much darker: from the back of the heap to its front
HEAP = (('tall', 59, 47, 0, .6), ('slab', 52, 50, 1, 1.0), ('mid', 58, 52, 0, 0), ('mid', 47, 54, 0, .8), ('tall', 53, 57, 0, .2), ('mid', 60, 57, 1, .8), ('tall', 45, 59, 1, .6), ('mid', 41, 61, 0, .2),
        ('big', 53, 63, 0, .2), ('low', 49, 62, 1, .4), ('bit', 46, 62, 0, 0), ('low', 62, 62, 0, .4), ('bit', 40, 62, 1, .6))
#      crystal faces that flash once, one after another, while the light rests on the heap: column, row, pose
GLINTS = (47, 50, 19), (57, 46, 20), (60, 41, 21), (43, 57, 22), (53, 51, 23), (60, 50, 24), (49, 52, 25), (58, 57, 26)


def heap(T, q):
    T.put((YY >= np.interp(XX, (43, 50, 56, 63), (62, 53, 45, 43))) & (YY <= 62) & (XX >= 43), SALT, 1.6)
    on = np.zeros((N, N), bool)
    for kind, x, foot, flip, dark in HEAP:
        on |= T.sprite(ROCKS[kind], x, foot, {c: (SALT, t - dark) for c, t in TONE.items()}, flip=bool(flip))
    x, s = beam(q)
    T.lift(on & (np.hypot((XX - x) / 12, (YY - 51) / 10) < 1), 2.0 * s)
    for x, y, k in GLINTS:
        for i, j in ((0, 0), (1, 0), (0, 1)) if q == k else ((0, 0),):
            if on[y + j, x + i]:
                T.dot(x + i, y + j, SALT, 10 if q == k else 9.2)
    T.sprite(['kkkkkkkllll.', 'mmmmmnmmmmmn', 'mmmnnnmmmnnn', 'mmmnnnnmmnnn', 'nnnnnnnnnnnn'], 27, 62, {'k': (SALT, 5.6), 'l': (SALT, 5.0), 'm': (SALT, 4.0), 'n': (SALT, 3.2)})


# ---- the train
CAR, LOCO = 'ks_cloth_teal', 'ks_tangerine'
RAIL = 45


def train(T):
    T.put(YY == RAIL, 'ks_steel', 5)
    T.put(YY == RAIL + 1, ROCK, 1)
    for x in range(2, 64, 6):
        T.dot(x, RAIL + 1, 'ks_dog', 2)
    for a, b in ((16, 36), (39, 60)):
        car(T, CAR, a, b, 39, (a + 3, b - 5), 0)
    for x in (14, 15, 37, 38):
        T.dot(x, 42, 'ks_steel', 3)
    car(T, LOCO, -1, 13, 39, (1, 9), .4)
    T.put((XX <= 2) & (YY >= 36) & (YY <= 38), LOCO, 3.6)                       # the hood over the batteries
    T.put((XX <= 2) & (YY == 36), LOCO, 5)


def car(T, ramp, a, b, top, wheels, up):
    on = (XX >= a) & (XX <= b) & (YY >= top) & (YY <= 43) & ~((YY == 43) & ((XX == a) | (XX == b)))
    T.put(on, ramp, 3.0 + up)
    T.put(on & (YY == top), ramp, 5.4 + up)
    T.put(on & (YY == 43), ramp, 1.6)
    for w in wheels:
        T.put((XX >= w) & (XX <= w + 2) & (YY >= 43) & (YY <= 44), 'ks_hair', 1)
        T.dot(w + 1, 43, 'ks_steel', 4)


def who(skin, step, hair, tone, shirt, st, hat):
    y = ('ks_cloth_yellow', 6.4) if hat == 'y' else ('ks_lastsnow', 8.6)
    return dict(s=(skin, step), n=(skin, step - .4), S=(skin, step - .9), e=('ks_hair', .2), h=(hair, tone), H=(hair, tone - .8), o=(shirt, st), O=(shirt, st - 1.1), y=y, Y=(y[0], y[1] + 1.2), b=(y[0], y[1] - 1.8))


#      seat: left column, which way they look, hair, person
CREW = ((4, 1, 'bob', who('ks_skinolive', 5, 'ks_hair', 3.2, 'ks_mustard', 5, 'w')),
        (16, 1, 'bob', who('ks_skinwheat', 5.6, 'ks_hair', .8, 'ks_coral', 5, 'y')),
        (23, 1, 'short', who('ks_skincoffee', 4.7, 'ks_hair', .6, 'ks_cloth_yellow', 6, 'w')),
        (30, 1, 'short', who('ks_skinlight', 5.2, 'ks_hair', 9, 'ks_tangerine', 4.6, 'y')),
        (39, -1, 'long', who('ks_skinlight', 5.4, 'ks_ginger', 3.6, 'ks_cloth_plum', 4.4, 'w')),
        (47, -1, 'short', who('ks_skinchestnut', 5, 'ks_hair', .8, 'ks_paint_green', 6.4, 'y')),
        (55, -1, 'long', who('ks_skinolive', 5, 'ks_hair', 2.6, 'ks_coral', 6, 'w')))
FACES = {'short': ['.yYyy.', 'yyyyy.', 'bbbbbb', 'hhsss.', 'hhses.', '.ssssn', '.ssss.'],
         'bob': ['.yYyy.', 'yyyyy.', 'bbbbbb', 'hhsss.', 'hhses.', 'hhsssn', 'hhsss.'],
         'long': ['.yYyy.', 'yyyyy.', 'bbbbbb', 'hhsss.', 'hhses.', 'hhsssn', 'hhsss.']}


#      the small lump each of them has on the rim of the car
LOW = {2: 1, 4: 1}
LITTLE = (3, 0, 8.2), (4, 0, 7.4), (5, 0, 5.4), (4, -1, 9.4), (5, -1, 7.4)


def visitor(T, i, q):
    x, way, hair, k = CREW[i]
    up = (1 if UP + (i * 2) % 5 // 2 <= q < SIGH + (i == 0) else 0) - LOW.get(i, 0)
    m = (lambda c: x + c) if way > 0 else (lambda c: x + 5 - c)
    for j in range(4):
        for c in range(0 if j else 1, 5):
            T.dot(m(c), min(39, 36 + j - up), *k['O' if c < 1 else 'o'])
    T.sprite(FACES[hair], x, 35 - up, k, flip=way < 0)
    if hair == 'long':
        for j in range(3):
            T.dot(m(0), 36 + j - up, *k['h'])
            T.dot(m(1), 36 + j - up, *k['H'])
    if i == 0:
        torch(T, k, q, up)
    if i:                                                                       # each has a small lump, held on the rim
        T.dot(m(2), 38, *k['s'])


def torch(T, k, q, up):
    """The driver's hand lamp, held upright and pointed at the wall; it goes out with the sigh."""
    lit = beam(q)[1] > .1
    for x, y in ((8, 37), (8, 38), (9, 38), (10, 38), (11, 38), (12, 38)):
        T.dot(x, y - up, *k['O'])
    T.dot(12, 37 - up, *k['s'])
    T.dot(13, 37 - up, *k['s'])
    for x in (12, 13):
        T.dot(x, 36 - up, 'ks_steel', 1.6)
        T.dot(x, 35 - up, *(('ks_cloth_yellow', 8.6) if lit else ('ks_steel', 4)))


# ---- the one who measures
SHIRT = 'ks_shirtblue'
MAN = dict(s=('ks_skincoffee', 4.8), S=('ks_skincoffee', 3.8), l=('ks_skincoffee', 6.2), n=('ks_skincoffee', 4.4), e=('ks_hair', 0), o=(SHIRT, 4.2), O=(SHIRT, 3.0), f=(SHIRT, 2.4), t=('ks_dog', 5.0), T=('ks_dog', 3.8), k=('ks_hair', 1.6))
HEAD = ['..sss..', '.ssssl.', 'ssssss.', 'sssses.', 'ssSsssn', '.sssss.', '..SS...']
HATS = ['.yYy...', 'yyYyyy.', 'yyyyyy.', 'bbbbbbb']
YEL = dict(y=('ks_cloth_yellow', 6), Y=('ks_cloth_yellow', 8), b=('ks_cloth_yellow', 4.2))
LUMPS = {'flat': ['..WWWWw.', 'WWWwwwgG', 'wwwwwggG', '.wwwwgG.'], 'tip': ['...WW..', '.WWWwgG', 'WWwwwgG', '.wwwgG.', '..wwG..'], 'end': ['..WW..', '.WWwg.', 'WWwwgG', 'wwwwgG', 'wwwggG']}
STONE = dict(W=(SALT, 9.6), w=(SALT, 8.6), g=(SALT, 6.2), G=(SALT, 4.8))
#      arms as steps from the shoulder, one pixel each, eight pixels in all: d down, u up, r right, l left
#      near arm: its shoulder's row, the way, and the pixels its hand has beside the last one of the way
NEARARM = {'over': (54, 'drrrruu', ((1, 0),)), 'down': (54, 'ddrrrrr', ()), 'turn': (54, 'ddrrrrr', ()), 'tip': (54, 'ddrrrrr', ((0, 1),)), 'don': (53, 'rrruuuu', ((0, -1), (-1, -1))), 'take': (54, 'ddrrrrr', ((0, 1),)), 'carry': (54, 'drrrrru', ((0, 1),))}
FARARM = {'over': 'rrrurrr', 'down': 'rrrdrrr', 'turn': 'rrrdrrr', 'tip': 'rrrurrr', 'don': 'ddrrrrr', 'take': 'rrrdrrr', 'carry': 'rrrurrr'}
GO = dict(d=(0, 1), u=(0, -1), r=(1, 0), l=(-1, 0))


def way(a, steps):
    out = [a]
    for c in steps:
        out.append((out[-1][0] + GO[c][0], out[-1][1] + GO[c][1]))
    if len(set(out)) != 8:
        raise ValueError(f'an arm of {len(set(out))} pixels: {steps}')
    return out


def man(T, q):
    k, how, x, foot = MAN, at_pose(ARMS, q), 18, 62
    far = way((x + 4, 53), FARARM[how])
    for i, p in enumerate(far):
        T.dot(*p, *k['f' if i < 6 else 'S'])
    for j in range(5):
        for c, t in ((0, 'T'), (1, 'T'), (3, 't'), (4, 't')):
            T.dot(x + c, foot - j, *k['k' if j == 0 else t])
    T.dot(x + 5, foot, *k['k'])
    T.dot(x + 2, foot, *k['k'])
    T.dot(x + 2, foot - 4, *k['t'])
    T.dot(x + 2, foot - 3, *k['T'])
    for j in range(6):
        for c in range(5):
            if j or c > 0:
                T.dot(x + c, 53 + j - (j == 5), *k['O' if c == 0 else 'o'])
    T.sprite(HEAD[-1:], x - 1, 52, k)
    T.sprite(HEAD[:-1], x - 1 + at_pose(PEER, q), 51, k)


def near_arm(T, q):
    row, steps, hand = NEARARM[at_pose(ARMS, q)]
    arm = way((22, row), steps)
    for p in arm[:-1]:
        T.dot(*p, *MAN['O'])
    x, y = arm[-1]
    for i, j in ((0, 0),) + hand:
        T.dot(x + i, y + j, *MAN['s'])


def lump(T, q):
    kind, x, row = at_pose(LUMP, q)
    T.sprite(LUMPS[kind], x, row, STONE)


def hat(T, q):
    h = at_pose(HAT, q)
    if h == 'head':
        T.sprite(HATS, 17, 47, YEL)
    else:
        T.sprite(HATS, h[0], h[1], YEL, flip=h[2] < 0)


def lamp(im, x, top):
    """A round bulb under the ceiling."""
    a = int(x)
    im[top, a:a + 2] = rgb(pk.shade('ks_hair', 2))
    im[top + 1, a:a + 2] = rgb('#FFE8A8')


def scene(p, art):
    q = p % BEATS
    T = Tones()
    gallery(T, art, q)
    for i in range(len(CREW)):
        visitor(T, i, q)
    train(T)
    for x, way, *_ in CREW[1:]:
        for c, j, s in LITTLE:
            T.dot(x + c if way > 0 else x + 5 - c, 39 + j, SALT, s)
    heap(T, q)
    man(T, q)
    lump(T, q)
    hat(T, q)
    near_arm(T, q)
    im = np.zeros((N, N, 3))
    T.lay(im)
    glow(im, T, art, q)
    for x in LAMPS:
        lamp(im, x, 10 if art else 26)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'as big as a hat')


if __name__ == '__main__':
    skies = {'the dark ceiling': [(y, pk.shade(ROCK, s)) for y, s in ((0, 1.2), (12, 1.6), (24, 2.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
