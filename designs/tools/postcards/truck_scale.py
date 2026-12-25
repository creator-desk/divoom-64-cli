"""truck-scale: one of the Kansas series, for 16 June 2028. The dog jumps down from a loaded truck on the scale, and the needle drops a hair; it jumps in again, and up it goes.

The picture. A hot blue afternoon at a country elevator, a tall pale wooden house with sloping shoulders, a small head house and a low shed. Before it stands a fat old round-fendered truck, red, with wooden sides and one golden hill of wheat, on a flat grey platform that ends in plain sight. The driver, an old man with white hair, a blue cap and a dull green shirt, sits in the open cab with a white dog that has a brown ear and a blue collar. On the green scale house hangs the dial, a quarter of a round with five plain ticks and one long dark needle, no numbers. In the little window beside it a woman with black hair and a white shirt has her chin in her hand.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Nothing moves; the needle rests. The dog ducks, leaps over the fender and is off the platform: at the moment its four paws leave the truck the needle falls three rows, with one pose of overshoot. The dog looks up at the dial and the window. The driver bows his head toward it and pats the seat, twice; the dog leaps in, and as it lands the needle climbs back. Now the woman lifts her chin, lays her forearm on the sill and looks: it might be settled. Down goes the dog. Her chin goes back into her hand, the driver's cap slides down over his eyes. The dog thinks it over with one forepaw on the platform's edge, and the needle stands in between.

How the loop closes. The dog jumps in and sits, the needle climbs, the cap comes up. That is the first frame. The dog cannot decide.

The needle falls and rises with the dog because the pivot lies at the right and the needle points left: less weight, lower tip. Pivot and length stay. In the poses in which it steps, only the dog moves with it.

The face. The light text pair stands on the high blue; elevator, truck, dial and window keep clear of the digits, everything that moves lies below row 28. The art version shows the whole elevator and two clouds.

Facts, each from a page or document that was read. Virginia Administrative Code on grain handlers: gross weight is taken before unloading, tare after it, net is the difference, and each lot gets a weight ticket. United States Department of Agriculture, survey of farm grain trucks in the central plains: a single-axle truck with wheat had an average loaded weight of 28,280 pounds. Kansas Historical Society, article on country elevators: most were of wood, and a scale room for weights and grades belonged to them. National Register of Historic Places, a wooden elevator with its scale house in Edwards County: the scale lay in front of the scale house, a frame building 8 feet tall. Encyclopedia of the Great Plains: work houses 40 to 60 feet high with a head house of 15 to 20 feet on top. A university course on freight, after the national design guide: a single-unit truck is 30 feet long and 11 to 13.5 feet high. PetMD: medium dogs weigh 20 to 60 pounds. NIST Handbook 44: on vehicle scales without a class mark the division is at most 20 pounds up to 200,000 pounds of capacity.

What is licence. A dog of 40 pounds is about a seven-hundredth of that truck. On a real scale it would be a division or two of 20 pounds, but if this quarter round stood for 80,000 pounds it would be a twentieth of a degree; here the needle swings by 19 degrees, some four hundred times too far. One forepaw would show nothing at all.

Sizes. The truck is 38 px long and 23 high, about 4 px to the metre in length; the cab is much too tall for it, so that a face has room. Heads are 6 to 7 px wide, some six times the truck's scale, the dog is 9 to 12 px long, about three times. The elevator would be 70 to 100 px high; it is drawn at 45 in the art version and stands farther off. Nobody is a real person, the place is none in particular, the truck is of no make, and there is no lettering.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'truck-scale'
FRAMES, SPEED = 48, 200
META = {"title": "Minus One Dog", "category": "cartoon",
        "description": "A hot blue afternoon in Kansas. A fat old red truck heaped with wheat stands on the big scale at a country elevator, and the long needle rests. The dog jumps down from the cab, and the needle drops a hair. The dog jumps in again, and up it goes. At the little window somebody waits, chin in hand, for the dog to decide. "
                       "#kansas #wheat #harvest #dog #truck #summer #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ks_ripewheat': pk.make_ramp(['#5A3420', '#9A6426', '#D09430', '#E8BC54', '#F6DC92', '#FFF8DC']),
    'ks_tractorred': pk.make_ramp(['#3C0E1C', '#7C1620', '#B82420', '#E04C30', '#F49A72', '#FFE6D0']),
    'ks_fluffnoon': pk.make_ramp(['#12343C', '#2C5C54', '#5C8A70', '#9AB89A', '#D6E0CC', '#FFFFFA']),
    # ---- carried over through Greece's opener from earlier series, colours unchanged
    'ks_limewall': pk.make_ramp(['#1E3670', '#44649E', '#8CA6CE', '#C4D0E0', '#ECECE4', '#FFFDF2']),
    'ks_dryearth': pk.make_ramp(['#4A3830', '#846C50', '#B69C72', '#DAC698', '#F0E4C0', '#FFFBE8']),
    'ks_doorlight': pk.make_ramp(['#1A1820', '#38302E', '#6C5C4C', '#AE9A7C', '#ECDCB4', '#FFFCEA']),
    'ks_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'ks_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ks_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'ks_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'ks_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'ks_lastsnow': pk.make_ramp(['#44507C', '#7884A8', '#AAB2C6', '#D4D4D4', '#F4EEDE', '#FFFDF4']),
    'ks_lakedawn': pk.make_ramp(['#3E4A68', '#6E7890', '#A0A4B0', '#CCC4C0', '#ECDCC8', '#FFF6E4']),
    'ks_bigsky': pk.make_ramp(['#1A3E86', '#3266B4', '#5890D0', '#8EBAE2', '#C6DCEA', '#F4F4EC']),
    'ks_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ks_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'ks_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ks_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ks_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('ks_fluffnoon', 'ks_limewall', 'ks_doorlight', 'ks_bigsky')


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


# ---- the story, pose by pose (32 poses). DOG: how it is drawn, its left column, the row of its paws; on the ground it stands beyond the platform's end
IN, OUT = (18, 50), (42, 61)
DOG = {0: ('sit', *IN), 4: ('lean', *IN), 5: ('leap', 24, 48), 6: ('dive', 36, 57), 7: ('land', *OUT), 8: ('up', *OUT), 10: ('back', *OUT), 12: ('climb', 40, 60), 13: ('over', 23, 50),
       14: ('in', *IN), 15: ('sit', *IN), 18: ('lean', *IN), 19: ('leap', 24, 48), 20: ('dive', 36, 57), 21: ('land', *OUT), 22: ('up', *OUT), 23: ('back', *OUT), 24: ('paw', 39, 61),
       28: ('climb', 40, 60), 29: ('over', 23, 50), 30: ('in', *IN), 31: ('sit', *IN)}
#      rows the needle's tip hangs below its rest: it falls when the four paws leave the truck, and climbs when they land in it
NEEDLE = {0: 0, 5: 4, 6: 3, 14: 0, 19: 4, 20: 3, 24: 1, 28: 3, 30: 0}
DRIVER = {0: 'ahead', 8: 'down', 9: 'pat', 10: 'lift', 11: 'pat', 12: 'down', 15: 'ahead', 21: 'down', 23: 'slump', 31: 'ahead'}
WOMAN = {0: 'rest', 16: 'look', 23: 'rest'}

UP = 5          # rows the near scene stands higher in the art version

WHITE, COAT, RED, WALL = 'ks_lastsnow', 'ks_dog', 'ks_tractorred', 'ks_fluffnoon'


def box(x0, y0, x1, y1):
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def disc(x, y, r):
    return np.hypot(XX - x, YY - y) <= r


# ---- the dial: a quarter of a round, its pivot in the lower right corner, the needle pointing left, so that it falls and rises with the weight
PIVOT = 49, 43
TIPS = {0: (41, 38), 1: (40, 39), 3: (40, 41), 4: (40, 42)}


def dial(T, q):
    x, y = PIVOT
    r = np.hypot(XX - x, YY - y)
    face = box(x - 11, y - 11, x + 2, y + 2) & ((r <= 11.4) | (XX > x) | (YY > y))
    inner = face & np.roll(face, 1, 0) & np.roll(face, -1, 0) & np.roll(face, 1, 1) & np.roll(face, -1, 1)
    T.put(face, 'ks_steel', 1.4)
    T.put(inner, 'ks_cloth_white', 8.6)
    for d in (0, 20, 44, 62, 80):
        T.dot(x - 9.3 * np.cos(np.radians(d)), y - 9.3 * np.sin(np.radians(d)), 'ks_steel', 3.5)
    a, b = TIPS[at_pose(NEEDLE, q)]
    n = max(abs(a - x), abs(b - y))
    for i in range(n + 1):
        T.dot(x + (a - x) * i / n, y + (b - y) * i / n, 'ks_hair', .4)
    T.put(box(x - 1, y - 1, x, y), 'ks_hair', .4)


# ---- the dog
FUR = {'w': (WHITE, 8.6), 'W': (WHITE, 6.6), 'g': (WHITE, 5.0), 'b': (COAT, 3.4), 'e': ('ks_hair', .4), 'n': ('ks_hair', .6), 'c': ('ks_boatblue', 3.6)}
DOGS = {
    'sit': ['.bww...', 'bbwew..', 'bwwwwwn', '.cccc..', '.wwwww.', 'Wwwwwg.', 'WWww.wg'],
    'lean': ['W......bw..', 'wwww..bbwew', 'wwwwwwccwwn', 'WwwwwwwcW..', 'WWwWwg.ww..'],
    'leap': ['........bw..', 'Ww.....bbwew', '.Wwwwwwcwwwwn', '..wwwwwccww.', '.Ww......ww.', 'gg.......gg.'],
    'dive': ['gW........', '.Wwww.....', '..wwwwcb..', '...wwwbbww.', '.....wcwwew', '.....Wg.wwn', '......Wg...'],
    'land': ['WW.........', '.Wwww..bww.', '..wwwwcbwew', '..Wwwwwcwwwn', '.Ww..ww.g...', '.Wg..w..g...'],
    'up': ['.......wwewn', 'w.....bwwww.', 'W.....bbww..', '.wwwwwccc...', '.wwwwwww....', '.Wwwwwww....', '.W.g..w.g...', '.W.g..w.g...'],
    'climb': ['.......bww..', '......bbwew.', '......bwwwwn', '....wwccc...', '...wwwwwww..', '..wwwwww.ww.', '.Wwwww......', '.WWw........', 'WW.g........', 'W..g........'],
    'over': ['.........bw..', '........bbwew', 'W.wwwwwwccwwwn', '.wwwwwwwccw...', '.WWwwwww.ww...', '..gW....g.w...'],
    'in': ['....bww...', '...bbwew..', 'W.wwwwwwwn', '.Wwwwcc...', '.WWwwww...', '.Wg..w.g..'],
    'paw': ['.......wwewn..', 'w.....bwwww...', 'W.....bbww..ww', '.wwwwwccc.www.', '.wwwwwwwwww...', '.Wwwwwww......', '.W.g...g......', '.W.g...g......'],
}
DOGS['back'] = DOGS['up']
LEFT = {'back', 'climb', 'over', 'in', 'paw'}


def dog(T, q):
    how, x, foot = at_pose(DOG, q)
    rows = DOGS[how]
    w = max(len(r) for r in rows)
    T.sprite([r.ljust(w, '.') for r in rows], x, foot, FUR, flip=how in LEFT)


# ---- the truck
def truck(T, q):
    T.put(box(2, 52, 36, 57), 'ks_steel', .3)                                   # the one deep shadow under it
    top = 33.6 + 8.4 * np.abs((XX - 7.4) / 8.6) ** 2.2 + .9 * (vn(XX, 0 * XX, 1.7, 3) - .5)
    heap = (YY >= top) & (YY <= 42) & (XX <= 15)
    T.put(heap, 'ks_ripewheat', whole(np.clip(7.6 - .3 * (YY - 34) - .13 * (XX - 5) + 2.2 * (vn(XX, YY, 1.5, 5) - .5), 3.6, 8), 1))
    for i, (a, b) in enumerate(((42, 44), (45, 47), (48, 50))):
        T.put(box(0, a, 16, b), 'ks_honeywood', 3.4 - .3 * i)
        T.put(box(0, b, 16, b), 'ks_honeywood', 1.8)
    T.put(box(0, 51, 17, 52), RED, 2.6)
    T.put(box(17, 37, 30, 52) | box(18, 36, 29, 36) | box(30, 39, 30, 43), RED, 4.4)
    T.put(box(18, 35, 28, 35), RED, 5.6)
    T.put(box(19, 37, 28, 51), 'ks_doorlight', 1.4)
    T.put(box(17, 51, 29, 51), RED, 5.4)
    nose = box(30, 44, 37, 52) & ~box(37, 44, 37, 45) & ~box(36, 44, 36, 44)
    T.put(nose, RED, 4.2)
    T.put(box(30, 44, 35, 44), RED, 5.6)
    T.put(box(37, 46, 37, 50), 'ks_steel', 7)
    T.put(box(35, 46, 36, 47), 'ks_steel', 6.5)
    T.put(box(18, 52, 29, 53), RED, 2.4)
    driver(T, q)
    for x in (6, 33):
        T.put((np.hypot(XX - x, YY - 53) <= 6.2) & (YY <= 52), RED, 3.4 if x < 9 else 4.8)
        T.put((np.hypot(XX - x, YY - 53) <= 6.2) & (np.hypot(XX - x, YY - 53) > 5.3) & (YY <= 50), RED, 4.6 if x < 9 else 5.8)
        T.put(disc(x, 53, 4.6), 'ks_hair', .7)
        T.put(disc(x, 53, 1.5), 'ks_steel', 7)


SHIRT = 'ks_fluffnoon', 4.25
OLD = {'h': ('ks_hair', 9.6), 's': ('ks_skinlight', 5.6), 'S': ('ks_skinlight', 4.4), 'e': ('ks_hair', .4), 'c': ('ks_shirtblue', 3.6), 'C': ('ks_shirtblue', 2.4), 'o': SHIRT, 'O': (SHIRT[0], SHIRT[1] - 1)}
HIM = {'ahead': ['.cccc..', 'cccccC.', 'hhssss.', 'hhsses.', '.ssssss', '.sssss.', '..SS...'], 'slump': ['.cccc..', 'cccccC.', 'hhsssss', '.sssss.', '..SS...']}


#      his near arm, seven pixels: two down to the elbow, four along the forearm to the hand; on the wheel, or patting the seat beside him
REACH = {'wheel': ((23, 46), (23, 47), (23, 48), (24, 48), (25, 48), (26, 48), (27, 48)), 'pat': ((23, 46), (23, 47), (23, 48), (22, 48), (21, 48), (20, 48), (19, 48)),
         'lift': ((23, 46), (23, 47), (23, 48), (22, 48), (21, 48), (20, 48), (20, 47))}


def driver(T, q):
    how = at_pose(DRIVER, q)
    low = how != 'ahead'
    T.put(box(19, 49, 25, 50), 'ks_mustard', 2.5)
    T.put(box(19, 49, 25, 49), 'ks_mustard', 3.5)
    T.put(box(21, 45, 25, 50), *OLD['o'])
    for x, y in ((28, 45), (28, 46), (27, 47), (27, 48)):
        T.dot(x, y, 'ks_steel', 4.5)
    T.sprite(HIM['slump' if how == 'slump' else 'ahead'], 21, 44 + low, OLD)
    for i, (x, y) in enumerate(REACH[how if how in REACH else 'wheel']):
        T.dot(x, y, *OLD['O' if i < 5 else 's'])


# ---- the scale house and the woman in its window
HER = {'h': ('ks_hair', .7), 's': ('ks_skinchestnut', 5.2), 'S': ('ks_skinchestnut', 4.0), 'e': ('ks_hair', .1), 'o': (WHITE, 8), 'O': (WHITE, 5.5)}
HEAD = ['..hhhh.', '.hhhhhh', '.ssshhh', '.seshhh', 'sssshhh', '.sssshh', '...SShh']


def house(T, q):
    wall = box(38, 31, 63, 56)
    T.put(wall, WALL, 2.75)
    T.put(wall & (YY % 4 == 0), WALL, 2.25)
    T.put(box(37, 29, 63, 30), 'ks_steel', 3)
    T.put(box(37, 29, 63, 29), 'ks_steel', 5)
    T.put(box(38, 31, 63, 31), WALL, 1)
    dial(T, q)
    T.put(box(53, 33, 63, 47), WALL, 6)
    T.put(box(54, 34, 62, 46), 'ks_steel', 3)
    woman(T, q)
    T.put(box(52, 47, 63, 47), WALL, 7)
    T.put(box(53, 48, 63, 48), WALL, 1)


#      her far arm, twelve pixels that share edges: six of sleeve to the elbow, four of bare forearm, two of hand; chin in hand, or laid along the sill.
#      The near arm lies along the sill and never moves: sleeve to the wrist, the hand before the shirt
CHIN = ((57, 44), (56, 44), (56, 45), (55, 45), (55, 46), (54, 46), (54, 45), (54, 44), (54, 43), (55, 43), (55, 42), (56, 42))
SILL = ((60, 42), (59, 42), (58, 42), (58, 43), (58, 44), (58, 45), (57, 45), (56, 45), (55, 45), (54, 45), (54, 46), (55, 46))
LYING = ((62, 43), (62, 44), (62, 45), (62, 46), (61, 46), (60, 46), (59, 46), (58, 46), (57, 46), (56, 46))


def woman(T, q):
    rest = at_pose(WOMAN, q) == 'rest'
    T.put(box(58, 42, 62, 46), WHITE, 8)
    T.sprite(HEAD[:6] if rest else HEAD, 55, 41, HER)
    for i, (x, y) in enumerate(CHIN if rest else SILL):
        T.dot(x, y, *HER['O' if i < 6 else 'S' if rest == (i > 9) else 's'])
    for i, (x, y) in enumerate(LYING):
        T.dot(x, y, *(HER['s'] if i > 7 else (WHITE, 7.5)))


# ---- far things
def far(T, art):
    T.put(YY < 64, 'ks_bigsky', np.interp(YY, *((0, 12, 25, 31, 37), (0, 0, .2, 2.6, 4.4)) if not art else ((0, 20, 40), (.8, 2.6, 5))))
    pale, roof = 'ks_lakedawn', 'ks_steel'
    if art:                                                                     # a tall wooden house, its shoulders sloping up to the head house, a low shed at its side
        body, eave = box(2, 14, 24, 50), 14 - np.maximum(0, np.minimum(XX - 2, 24 - XX)) * .6
        head, gable = box(8, 5, 18, 12), 5 - np.minimum(XX - 7, 19 - XX) * .6
        e = body | ((YY >= eave) & (YY < 14) & (XX >= 2) & (XX <= 24)) | head | ((YY >= gable) & (YY < 5) & (XX >= 8) & (XX <= 18))
    else:
        e = box(0, 11, 8, 50) | ((YY >= 11 - (8 - XX) * .6) & (YY < 11) & (XX <= 8)) | box(0, 4, 3, 10)
    T.put(e, pale, 6.6)
    T.put(e & (YY % 4 == 1), pale, 6.0)
    side = (e & (XX >= (21 if art else 7))) | (e & art & (XX >= 16) & (YY <= 10))
    T.put(side, pale, 4.6)
    T.put(side & (YY % 4 == 1), pale, 4)
    T.put((e | np.roll(e, -1, 0)) & ~np.roll(e, 1, 0), roof, 4)
    x, y = (25, 21) if art else (9, 28)                                         # the low drive shed leans on it
    shed = (XX >= x) & (XX <= x + 12) & (YY >= y + .5 * (XX - x)) & (YY <= 50)
    T.put(shed, pale, 5.5)
    T.put(shed & (YY % 4 == 1), pale, 5)
    T.put(shed & (YY < y + 1.5 + .5 * (XX - x)), roof, 4)
    if art:                                                                     # the head house has one small window; two fair-weather clouds with flat feet
        T.put(box(12, 7, 14, 9), roof, 3)
        for x, y, w, h in ((45, 15, 6.4, 4.4), (52, 15, 6.4, 8.4), (59, 15, 6.4, 5.6), (33, 6, 4.4, 2.4), (37, 6, 3.4, 3.4)):
            c = (np.hypot((XX - x) / w, (YY - y) / h) <= 1) & (YY <= y)
            T.put(c, 'ks_limewall', np.where(YY >= y - 1, 5.5, np.where(YY >= y - 3, 7.25, 8.25)))
    row = 50 - (UP if art else 0)
    T.put(YY >= row - 1, 'ks_ripewheat', 6)
    T.put(YY >= row + 3, 'ks_dryearth', whole(3.6 + 1.2 * (vn(XX, YY * 2, 3, 8) - .5), 2))


def near(T, q):
    house(T, q)
    T.put(box(0, 56, 40, 59), 'ks_steel', 5.6)
    T.put(box(0, 60, 40, 60), 'ks_steel', 1)
    T.put(box(40, 57, 40, 60), 'ks_steel', 2)
    truck(T, q)
    T.put(box(41, 62, 54, 62) if at_pose(DOG, q)[2] == 61 else box(0, 0, -1, -1), 'ks_dryearth', 1.6)
    dog(T, q)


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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'minus one dog')


if __name__ == '__main__':
    skies = {'the high blue': [(y, pk.shade('ks_bigsky', s)) for y, s in ((0, 0), (24, .2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
