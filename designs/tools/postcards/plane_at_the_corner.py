"""plane-at-the-corner: one of the Kansas series, held for the week of 11 June 2029. A little yellow plane waits at the corner behind a tractor while a hen crosses, thinks again and walks back.

The picture. Early morning in a village with one narrow paved road and grass on both sides. At the left stands an eight-sided red sign without a mark. Before it waits a small old tractor, dusty blue, its driver whole on the seat: a man with white hair and a green shirt. Behind it, just as politely, stands a small yellow plane on its big front wheels, tail down, the high wing over the cabin, and in the window the pilot, a woman with brown hair and a headset. Its propeller ticks over. A low house with a porch and a chimney stands behind: that is where breakfast is. In front of them all, a white hen.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The hen has stopped on the road that crosses in front of them, right where they want to go, and looks at the queue. The driver lifts a hand from the wheel and shows her on, twice: after you. She walks on, her head going before her, over the edge and into the grass; the foot on the ground keeps its place while she passes over it, two pixels a pose. The plane's rudder wags like an impatient foot. She pecks. The exhaust puffs, the tractor rolls forward two pixels and stops, for the hen looks over her shoulder, turns round and walks back onto the road. The driver's head sinks, the pilot leans forward to see what the matter is, and the tractor backs up to give the hen her room. The plane has no reverse, so it stays where it stands.

How the loop closes. She is back on the road, turns to the queue and looks at it. That is the first frame. She never finishes crossing.

The propeller, seen from the side, is one upright blade that grows and shrinks as it turns: half its height is 3, 5, 3 and 1 rows, four poses to a turn of the blade.

The face. The light text pair stands on the deep morning sky; the wing, the exhaust and its puff lie below row 28, the sign stands at the left edge. The art version opens the sky and shows the porch with its lit windows, the chimney and two thin clouds.

Facts, each from a page that was read. Kansas Tourism: visitors use a native grass runway as the landing strip and the streets as taxiways. State Aviation Journal: arriving aircraft turn right at the end of the runway and taxi about a quarter of a mile into the village, and the writer could not remember ever having had to stop an airplane at a stop sign before; people come for breakfast. Short Field, a site for pilots: stop at the intersection, for cars use the road too, and the sign on that side is extra tall for planes that ride high. National Air and Space Museum: a light high-wing plane is 6.8 m long and 2 m high with a span of 10.7 m; the Museum of Flight calls the type a tandem two-seat airplane for training. TractorData: one small old tractor is 292 cm long and 132 cm high. Dimensions.com: a domestic chicken stands 25 to 37 cm high.

What is licence. None of the pages speaks of a tractor in the queue or of a hen. The sign is turned toward us, or it would be a line. The village is drawn as no particular place, and nobody is a real person; plane and tractor are of no make, and there is no lettering.

Sizes. The tractor is 19 px long, about 6.5 px to the metre. At that scale the plane would be 44 px long and 13 high; it is drawn 31 long and 22 high, shorter and taller than life, so that it stands whole in the queue and the pilot has a face. Heads are about three times life size. The hen is 9 to 10 px high, four times too big for the road she stands on: she is nearer to us, and it is her road.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'plane-at-the-corner'
FRAMES, SPEED = 48, 200
META = {"title": "Give Way", "category": "cartoon",
        "description": "Early morning in a Kansas village with one road, where small planes land on the grass and taxi to breakfast. At the corner, by a plain red sign, a little yellow plane waits politely behind an old tractor, its propeller ticking over. A white hen is crossing. The driver waves her on. She reaches the grass, thinks again, and walks right back. "
                       "#kansas #plane #tractor #hen #morning #breakfast #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ks_junecrown': pk.make_ramp(['#08302C', '#155036', '#2F7E34', '#6CB038', '#B4DA5C', '#F2FAB8']),
    'ks_shortgrass': pk.make_ramp(['#1E4A38', '#3C7242', '#6A9C48', '#9CC25C', '#CCDE8C', '#F6F8D0']),
    'ks_tractorred': pk.make_ramp(['#3C0E1C', '#7C1620', '#B82420', '#E04C30', '#F49A72', '#FFE6D0']),
    # ---- carried over through Greece's opener from earlier series, colours unchanged
    'ks_rowbrick': pk.make_ramp(['#44201E', '#7C3A2C', '#B05C40', '#D4865E', '#EEB690', '#FFE8D0']),
    'ks_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'ks_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ks_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'ks_lastsnow': pk.make_ramp(['#44507C', '#7884A8', '#AAB2C6', '#D4D4D4', '#F4EEDE', '#FFFDF4']),
    'ks_lakedawn': pk.make_ramp(['#3E4A68', '#6E7890', '#A0A4B0', '#CCC4C0', '#ECDCC8', '#FFF6E4']),
    'ks_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'ks_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'ks_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ks_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'ks_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ks_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ks_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ks_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ks_moon': pk.make_ramp(['#3A3458', '#7A6480', '#C08C7C', '#EEBC7E', '#FCE2A8', '#FFFAE4']),
    'ks_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('ks_junecrown', 'ks_icemorning',)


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


# ---- the story, pose by pose (32 poses). HEN: how she stands, her left column, the row of her feet, and whether she faces left
HEN = {0: ('look', 5, 1, 1, -1), 4: ('stand', 5, 1, 1, -1), 5: ('step', 6, 1, 0, None), 6: ('walk', 8, 1, -2, 2), 7: ('step', 10, 1, None, 0), 8: ('walk', 12, 1, 2, -2), 9: ('step', 14, 1, 0, None),
       10: ('walk', 16, 1, -2, 2), 11: ('step', 18, 1, None, 0), 12: ('stand', 19, 1, 1, -1), 13: ('peck', 19, 1, 1, -1), 15: ('stand', 19, 1, 1, -1), 17: ('round', 19, 1, 1, -1),
       19: ('stand', 19, -1, 1, -1), 21: ('step', 18, -1, None, 0), 22: ('walk', 16, -1, -2, 2), 23: ('step', 14, -1, 0, None), 24: ('walk', 12, -1, 2, -2), 25: ('step', 10, -1, None, 0),
       26: ('walk', 8, -1, -2, 2), 27: ('step', 6, -1, 0, None), 28: ('stand', 5, -1, 1, -1), 30: ('look', 5, 1, 1, -1)}
#      columns the tractor has rolled forward: it starts when she is on the grass, stops short, and backs up again to give her room. A plane has no reverse, so it stays where it is
ROLL = {0: -1, 16: 0, 18: 1, 22: 0, 24: -1}
#      the puff over the exhaust: how old it is
PUFF = {0: 0, 14: 1, 15: 2, 16: 3, 17: 4, 18: 0, 22: 1, 23: 2, 24: 3, 25: 4, 26: 0}
DRIVER = {0: 'wheel', 2: 'raised', 4: 'after', 5: 'raised', 6: 'after', 8: 'wheel'}
BOW = {0: 0, 21: 1, 28: 0}            # his head sinks when she turns round
RUDDER = {0: 0, 8: 1, 9: 0, 10: -1, 11: 0, 12: 1, 13: 0, 27: 1, 28: 0, 29: -1, 30: 0}
LEAN = {0: 0, 19: 1, 27: 0}           # the pilot leans forward to see what the matter is
BLADE = (3, 5, 3, 1)                  # half the height of the propeller, seen from the side as it turns

UP = 4          # rows the near scene stands higher in the art version
YELLOW, BLUE, STEEL, HAIR = 'ks_cloth_yellow', 'ks_shirtblue', 'ks_steel', 'ks_hair'


def box(x0, y0, x1, y1):
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def disc(x, y, r):
    return np.hypot(XX - x, YY - y) <= r


def between(top, foot):
    """Everything between two lines, each given by its corners."""
    return (YY >= np.round(np.interp(XX, *zip(*top)))) & (YY <= np.round(np.interp(XX, *zip(*foot)))) & (XX >= top[0][0]) & (XX <= top[-1][0])


# ---- the hen
WHITE = 'ks_lastsnow'
PLUME = {'w': (WHITE, 9), 'v': (WHITE, 6.6), 'V': (WHITE, 4.6), 'r': ('ks_tractorred', 4.6), 'e': (HAIR, .4), 'o': ('ks_tangerine', 5), 'O': ('ks_tangerine', 3)}
FOOT = 61       # the row she walks on
HENS = {
    'stand': ['.....r..', 'w...rww.', 'ww..wewo', 'wwwwwwr.', 'wwwwwww.', '.vvvvv..'],
    'look': ['.....r..', '....rww.', 'w...wewo', 'ww..wwr.', 'wwwwwww.', 'wwwwwww.', '.vvvvv..'],
    'round': ['.....r..', 'w...wwr.', 'ww.oeww.', 'wwwwrww.', 'wwwwwww.', '.vvvvv..'],
    'walk': ['......r..', 'w....rww.', 'ww...wewo', 'wwwwwwwr.', 'wwwwwww..', '.vvvvv...'],
    'step': ['.....r..', 'w...rww.', 'ww..wewo', 'wwwwwwr.', 'wwwwwww.', '.vvvvv..'],
    'peck': ['w........', 'ww.......', 'wwwwww...', 'wwwwwwwr.', '.vvvvwwwr', '......wew', '......www', '........o'],
}


def hen(T, q):
    """Which body, the column of her middle, which way she goes, and where her near and far foot stand from there (None: lifted). A foot on the ground keeps its column while she passes over it."""
    how, c, way, near_foot, far_foot = at_pose(HEN, q)
    for at, tone in ((far_foot, 'O'), (near_foot, 'o')):
        leg = ((c - 2 * way, 2), (c - 2 * way, 1), (c - way, 1), (c, 1)) if at is None else ((c + at, 2), (c + at, 1), (c + at, 0), (c + at + way, 0))
        for x, up in leg:
            T.dot(x, FOOT - up, *PLUME[tone])
    rows = HENS[how]
    w = len(rows[0])
    T.sprite(rows, c - 3 if way > 0 else c + 4 - w, FOOT if how == 'peck' else FOOT - 3, PLUME, flip=way < 0)


# ---- the tractor and its driver, heading left
SHIRT = 'ks_paint_green', 5
OLD = {'h': (HAIR, 9.4), 'H': (HAIR, 8), 's': ('ks_skinchestnut', 5), 'S': ('ks_skinchestnut', 4), 'e': (HAIR, .3), 'o': SHIRT, 'O': (SHIRT[0], 3.6), 't': ('ks_denim', 2.6), 'T': ('ks_denim', 1.6)}
HIM = ['..hhhh.', '.hhhhhh', '.ssshhh', '.sesshh', 'sssssh.', '.sssss.', '..SS...']
#      his near arm, ten pixels that share edges in every pose: seven of sleeve, down from the shoulder, round the elbow and along; three of hand
REACH = {'wheel': ((23, 37), (23, 38), (23, 39), (23, 40), (22, 40), (21, 40), (20, 40), (19, 40), (19, 39), (18, 39)),
         'raised': ((23, 37), (23, 38), (22, 38), (21, 38), (20, 38), (19, 38), (19, 37), (18, 37), (18, 36), (17, 36)),
         'after': ((23, 37), (23, 38), (22, 38), (21, 38), (20, 38), (19, 38), (18, 38), (17, 38), (16, 38), (16, 37))}


def tractor(T, q):
    s = Tones()
    s.put(box(11, 52, 29, 52), STEEL, 2.6)
    s.put(between([(11, 42), (19, 41)], [(11, 45), (19, 46)]), BLUE, 3)
    s.put(between([(11, 42), (19, 41)], [(11, 42), (19, 41)]), BLUE, 5)
    s.put(box(10, 42, 10, 45), STEEL, 6)
    s.put(box(14, 46, 26, 47), BLUE, 1.6)
    s.put(box(13, 35, 13, 41), STEEL, 2)
    driver(s, q)
    for x, y, r in ((13, 48.5, 2.9), (24, 47, 4.6)):
        s.put(disc(x, y, r), HAIR, .9)
        s.put(disc(x, y, r - 1.9), STEEL, 6)
        s.put(disc(x, y, .6), STEEL, 3)
    d = -at_pose(ROLL, q)
    for i, name in enumerate(s.names):
        T.put(np.roll(s.name == i, d, 1), name, np.roll(s.step, d, 1))
    puff(T, 13 + d, at_pose(PUFF, q))


#      four ages of one puff, each a lopsided little cloud drifting to the right: left column, rows
SMOKE = {1: (0, 33, ['pp']), 2: (0, 33, ['.pp', 'ppp']), 3: (1, 32, ['.ppp', 'pppp', 'pp..']), 4: (3, 30, ['pp.', '.pp'])}


def puff(T, x, age):
    if age:
        a, foot, rows = SMOKE[age]
        T.sprite(rows, x + a, foot, {'p': ('ks_lakedawn', 4.5 + .5 * age)})


def driver(T, q):
    low = at_pose(BOW, q)
    T.put(box(21, 37, 25, 42), *SHIRT)
    T.put(box(25, 37, 25, 42), *OLD['O'])
    T.put(box(18, 43, 25, 44), *OLD['t'])
    T.put(box(18, 45, 19, 46), *OLD['T'])
    T.sprite(HIM, 19, 36 + low, OLD)
    for x, y in ((17, 39), (18, 40)):
        T.dot(x, y, HAIR, 1)
    for i, (x, y) in enumerate(REACH[at_pose(DRIVER, q)]):
        T.dot(x, y, *OLD['O' if i < 7 else 's'])


# ---- the plane, heading left, its tail on the ground
HER = {'h': (HAIR, 3), 'k': (STEEL, 1), 'c': (STEEL, 7), 's': ('ks_skinolive', 5), 'S': ('ks_skinolive', 4), 'e': (HAIR, .3), 'o': ('ks_cloth_teal', 5)}
PILOT = ['..hhkh.', '.hhhkhh', '.sshkhh', '.seschh', 'sssschh', '.sssshh', '.ooooo.']


def plane(T, q):
    top = [(35, 39), (40, 38), (43, 34), (51, 35), (53, 39), (57, 43), (63, 45)]
    foot = [(35, 44), (38, 45), (51, 46), (60, 49), (63, 49)]
    fin = between([(56, 43), (59, 38), (61, 35), (62, 35), (63, 37)], [(56, 45), (63, 47)])
    T.put(fin, YELLOW, 6.4)
    r = at_pose(RUDDER, q)
    T.put(fin & (XX >= 61), YELLOW, 5 if not r else 7.6 if r > 0 else 3.4)
    body = between(top, foot)
    T.put(body, YELLOW, 6)
    T.put(body & (YY >= np.interp(XX, *zip(*foot)) - 1.4), YELLOW, 3.8)
    T.put(box(35, 39, 38, 45) & body, YELLOW, 7)
    T.put(box(39, 38, 39, 45) & body, YELLOW, 4)
    T.put(box(37, 45, 38, 46), STEEL, 2)
    T.put(box(43, 35, 50, 41), 'ks_icemorning', 5)
    T.put(box(41, 36, 41, 37) & body, 'ks_icemorning', 6.5)
    T.sprite(PILOT, 44 - at_pose(LEAN, q), 41, HER)
    T.put(between([(36, 30), (55, 33), (57, 34)], [(36, 30), (43, 32), (57, 34)]), YELLOW, 7.6)
    T.put(between([(37, 31), (43, 33), (56, 35)], [(37, 31), (43, 33), (56, 35)]), YELLOW, 1.4)
    for i in range(9):
        T.dot(53.4 - i * .3, 37 + i, YELLOW, 2)
    T.put(box(56, 45, 63, 45), YELLOW, 8)
    T.put(box(56, 46, 63, 46), YELLOW, 2.4)
    T.dot(44, 46, HAIR, 1)
    T.put(disc(43, 48.5, 2.9), HAIR, .9)
    T.put(disc(43, 48.5, 1.1), STEEL, 6)
    T.put(box(61, 50, 62, 51), HAIR, 1)
    h = BLADE[q % 4]
    T.put(box(34, 41, 34, 42), STEEL, 2)
    T.put(box(33, 41 - h, 33, 41) | box(34, 42, 34, 42 + h), STEEL, 8)


# ---- the road, the sign, the village
def far(T, art):
    d = UP if art else 0
    T.put(YY < 64, 'ks_moon', np.interp(YY, *(((0, 12, 25, 31, 37), (0, .2, .6, 2.8, 5)) if not art else ((0, 14, 26, 40), (2.2, 3.6, 5.4, 6.8)))))
    if art:
        for x0, x1, y in ((3, 19, 9), (7, 15, 8), (20, 34, 14), (24, 31, 13)):
            T.put(box(x0, y, x1, y), 'ks_moon', 7 if y % 2 else 5.5)
    T.put(between([(8, 42), (14, 41), (22, 42), (28, 39)], [(8, 45), (28, 45)]), 'ks_junecrown', 4)
    trees = (np.hypot((XX - 34) / 6.4, (YY - 36 + d) / 7) <= 1) | (np.hypot((XX - 42) / 7, (YY - 34 + d) / 8) <= 1) | box(29, 38 - d, 48, 45 - d)
    T.put(trees, 'ks_junecrown', whole(2.4 + 2 * (vn(XX, YY, 2.6, 4) - .5), 1))
    house(T, art)
    T.put(YY >= 43 - d, 'ks_shortgrass', 4)
    T.put(YY >= 47 - d, 'ks_shortgrass', whole(4.6 + 1.1 * (vn(XX, YY * 2.4, 4, 9) - .5), 2))
    edge = 57 - d + np.maximum(0, 14 - XX) ** 2 / 5
    road = (YY >= 46 - d) & (YY <= edge)
    T.put(road, STEEL, whole(4.7 + 1.0 * (vn(XX, YY * 2.2, 4, 6) - .5), 2))
    T.put(road & (YY > edge - 1), STEEL, 6)
    for x, a in ((17, 0), (27, 1), (33, 0), (46, 1), (59, 1)):                  # tufts over the soft edge of the road
        T.sprite(['g..', 'gg.', 'ggg'], x, 58 - d, {'g': ('ks_shortgrass', 4.5)}, flip=a)


def house(T, art):
    slate = STEEL
    y, x = (14, 41) if art else (25, 48)
    foot = y + 5
    if art:
        T.put(box(54, 9, 56, 14), 'ks_rowbrick', 3)
        T.sprite(['...pppp', '.ppppp.', 'pppp...', '.pp....'], 56, 8, {'p': ('ks_lakedawn', 5)})
    T.put(box(x + 1, foot, 63, 46), 'ks_lakedawn', 2)                           # the wall behind the porch, in shade
    if art:
        for a in (43, 50, 57):
            T.put(box(a + 1, foot + 2, a + 3, foot + 5), 'ks_honeywood', 7)
    for a in range(x + 1, 64, 7 if art else 6):
        T.put(box(a, foot, a, 46), 'ks_lakedawn', 6)
    T.put(between([(x - 1, foot), (x + 4, y), (63, y)], [(x - 1, foot), (63, foot)]), slate, 3)
    T.put(box(x - 1, foot, 63, foot), 'ks_lakedawn', 6)


def sign(T):
    T.put(box(4, 34, 4, 43), STEEL, 6)
    T.put(box(5, 34, 5, 43), STEEL, 3.6)
    o = box(1, 26, 8, 33) & (np.abs(XX - 4.5) + np.abs(YY - 29.5) <= 5.2)
    T.put(o, 'ks_tractorred', 4)
    T.put(o & (np.abs(XX - 4.5) + np.abs(YY - 29.5) >= 4.9) | o & (XX == 1) | o & (YY == 26), 'ks_tractorred', 5)


def near(T, q):
    T.put(box(41, 52, 63, 52), STEEL, 2.6)
    sign(T)
    tractor(T, q)
    plane(T, q)
    hen(T, q)


def scene(p, art):
    T, S = Tones(), Tones()
    far(T, art)
    near(S, p)
    up = UP if art else 0
    for i, name in enumerate(S.names):
        T.put(np.roll(S.name == i, -up, 0), name, np.roll(S.step, -up, 0))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'give way')


if __name__ == '__main__':
    skies = {'the early sky': [(y, pk.shade('ks_moon', s)) for y, s in ((0, 0), (12, .2), (24, .6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
