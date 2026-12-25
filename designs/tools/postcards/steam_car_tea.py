"""steam-car-tea: an old open steam car stops in a green lane, and the driver makes tea from it for the back seats; one of the Delaware series, for 4 June 2028, on a 64x64 LED panel.

The picture. A June forenoon in a lane near Yorklyn: a high clipped hedge, cow parsley in the verge, two sandy tracks with grass between them. Across the lane stands an old open touring car, seen from the side with both wheels: a bonnet that rounds down to the front with two leather straps, a brass lamp on a bracket over the front mudguard, a cowl with a brass edge, a side cut down in a curve before each of the three benches, rounded leather backs, the hood folded on a rounded tail, mudguards that run in one sweep down into the running board and up again, tall thin wheels with nine cream spokes. It is deep blue-green. Three passengers sit in it, seen down to the chest over the low side: a boy of ten with black hair in a teal shirt, an old man with a white beard in a blue one, a young woman with a red plait in a plum one. The driver stands nearer to us on the grass between the tracks, a woman of fifty with a silver bob, a brown jacket and driving glasses pushed up into her hair. Everybody wears today's clothes.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The driver is bent at the side of the car and holds a red teapot under a small brass tap, one hand on the pot and the other on the lever. A thread of hot water runs, a little white cloud goes up and grows until it hides her face. When it has gone she stands upright, and her glasses are white with mist. Each passenger has a mug. The boy bends and hands his down, she fills it, he takes it up again and passes it back, while the old man gives him an empty one for it; the old man passes the full one on to the last bench in the same way. So the second goes down and up and back to the old man, and the third is the boy's. A full mug has a wisp of steam over it. No hand ever holds more than one. All three drink at once with their eyes shut, and the car answers with the largest puff of all, as if it had some too. Meanwhile she turns the pot upside down over her palm: one drop. There was enough for everybody but the one who made it.

How the loop closes. The three let their empty mugs sink into their laps, as they hold them in the first frame. The pot is empty too, and she is at the tap again for another round.

The face. The light text pair stands on the hedge, which is dark and quite still above the heads; the picture stands five rows lower than in the art version, which shows the top of the hedge, far woods and the sky. Nothing at columns 10 to 54 above row 28 ever changes: the puffs drift off along the left edge.

Facts, each from a page that was read. A museum of steam cars at Yorklyn: open touring cars of 1910 to 1915 with wheelbases of 112, 115 and 136 inches, the longest a wagon with rows of benches. A reprinted service manual of the time for another steam car: wheelbases of 104 and 122 inches, tyres of 32 and 36 inches; the used steam carries oil from the cylinders back into the water tank, and the boiler is to be blown off twice a week. A museum's article on a later steam car: the boiler stood under the bonnet at the front, and the car ran without noise. Delaware Department of Transportation and the National Scenic Byway Foundation: the byway of the Red Clay Valley is made of twenty-eight secondary roads among wooded slopes and meadows, and Yorklyn lies on it.

The water. By that manual the water of the boiler is not fit to drink. So the tap here belongs to a small copper coil of its own, which the steam heats from outside and which is filled with clean water. That is our own fitting. No page was found that shows anybody making tea from such a car, and none is claimed.

Sizes, at about 10.3 px to the metre. The driver is 18 rows tall upright, 1.7 m; a wheel is 11 px, 1.07 m or 42 inches, where life has 32 to 36: taller, so that nine thin spokes find room; the wheelbase 33 px, 3.2 m or 126 inches; the car 51 px from lamp to tail, 4.9 m, being drawn a little long for its three benches; the seat backs stand 1.6 m high, which is 17 rows. A mug is 3 px wide, 29 cm in life where 9 cm would be right, and the pot is as much too large, or nobody would see them.

Where it departs from them. The faces have an eye and a nose and no mouth, which at this size would only make a heavy jaw. The car is a mixture of our own and no maker's model, and it wears no name, badge or plate. It has neither windscreen nor steering wheel, since both would stand in front of the boy and his mug; so he sits on the front bench, where the driver sat. The steam is always white and comes in round puffs; real steam is thinner and torn. A hedge so high and so evenly clipped is rarer in that valley than woods and open meadow.

Set here for the series: the ramps `dl_*` listed below as new and the light text pair on a hedge; one table for each thing that is handed on (`NEAR`, `AWAY`, `DRIVER`), so that a mug is always in exactly one place; the mudguards and the edge of the body as two tables of points (`SWEEP`, `EDGE`).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'steam-car-tea'
FRAMES, SPEED = 48, 200
META = {"title": "Tea from the Engine", "category": "creative",
        "description": "A green lane at Yorklyn, Delaware, on a June forenoon. A tall old open steam car has stopped by the hedge, hissing softly. The driver holds a teapot under a small brass tap, a white cloud goes up, and then the cups travel: from hand to hand to the back seat. Everybody drinks, and the car gives a puff as if it had some too. Only the one who made the tea gets a single drop. "
                       "#delaware #steamcar #tea #countrylane #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'dl_shipside': pk.make_ramp(['#0C2428', '#1E4A4C', '#3E7672', '#78A69A', '#B6D0C2', '#ECF4EA']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'dl_benchbrass': pk.make_ramp(['#1C1A12', '#4C3C16', '#94721E', '#D2A636', '#F4DA7C', '#FFFBDE']),
    'dl_bridgeboards': pk.make_ramp(['#221E20', '#484040', '#746A60', '#A0968A', '#CCC4B4', '#F4F0E2']),
    'dl_fountainnoon': pk.make_ramp(['#0A3C94', '#1A5EC0', '#4488DC', '#88B8EE', '#CCE2F8', '#FAFEFF']),
    'dl_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'dl_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'dl_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'dl_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'dl_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'dl_kitepaper': pk.make_ramp(['#6A5048', '#A48264', '#D6B888', '#F2DEB2', '#FDF2D8', '#FFFEF6']),
    'dl_seedling': pk.make_ramp(['#12302E', '#24563E', '#488246', '#84AE58', '#C4D484', '#F2F6C8']),
    'dl_driftsand': pk.make_ramp(['#443E68', '#7A6A86', '#B49A94', '#DEC2A0', '#F8E2B8', '#FFF8E2']),
    'dl_friedgold': pk.make_ramp(['#44200E', '#8A4A16', '#C88028', '#ECB050', '#FCDC96', '#FFF6D6']),
    'dl_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'dl_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'dl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'dl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'dl_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'dl_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'dl_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'dl_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
})
# drawn in quarter steps
FINE = ('dl_benchbrass', 'dl_fountainnoon',)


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


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def at_pose(table, p):
    """What a table of {first pose: state} says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels whose centres lie within r of the line from pixel a to pixel b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


# ---- the plan. One drawing for both versions; the art version stands UP rows higher and shows the top of the hedge
UP = {True: 5, False: 0}
GROUND = 55                                                                   # the row on which the tyres stand
NEARER = 3                                                                    # rows by which the driver's side of the picture lies nearer to us


def ramped(stops, y):
    ys, ss = zip(*stops)
    return np.interp(y, ys, ss)


HEDGE = ((0, .4), (12, .8), (25, 1.6), (31, 2.6), (37, 3.4), (50, 3.6))


def hedge(T, art, u):
    T.put(YY >= 0, 'dl_seedling', whole(ramped(HEDGE, YY), 4))
    if art:
        sky = YY < 15
        T.put(sky, 'dl_fountainnoon', whole(ramped(((0, 4.6), (15, 7.0)), YY), 4))
        far = 13 - 3.2 * vn(XX / 9, 0 * XX, 1.0, 3) - 1.5 * vn(XX / 3, 0 * XX, 1.0, 5)
        T.put(YY >= far, 'dl_livewoods', whole(4.6 + .5 * (vn(XX / 3, YY / 2, 1.0, 7) > .6), 2))
        T.put(YY >= 19 + .9 * (vn(XX / 4, 0 * XX, 1.0, 2) > .5), 'dl_seedling', whole(ramped(((18, 3.6), (28, 3.0), (50, 3.2)), YY), 2))
        T.put((YY >= 19) & (YY <= 20) & (T.name == T.index('dl_seedling')), 'dl_seedling', 5.4)
    calm = 18 if art else 29
    leaf = vn(XX / 2.6, YY / 1.7, 1.0, 11)
    on = (YY > calm + 2) & (YY < GROUND - u - 4)
    T.lift(on & (leaf > .68), .8)
    T.lift(on & (leaf < .28), -.8)


#        cow parsley in the verge: column and rows of the head over the lane
PARSLEY = ((1, 14), (4, 8), (59, 9), (61, 13))
UMBEL = (['.ww.', 'wvww', '.gg.', '..g.'], ['.www.', 'wwvvw', '..g.g', '..gg.'])


def parsley(T, g):
    for i, (x, h) in enumerate(PARSLEY):
        T.put(box(x, g - h + 3, x, g - 4), 'dl_seedling', 5.4)
        T.sprite(UMBEL[i % 2], x - 2, g - h + 3, {'w': ('dl_fencewhite', 6.4), 'v': ('dl_fencewhite', 5.4), 'g': ('dl_seedling', 5.4)})


def lane(T, u):
    g = GROUND - u
    edge = g - 5 + (vn(XX / 2.5, 0 * XX, 1.0, 4) > .55)
    T.put(YY >= edge, 'dl_seedling', whole(5.0 + .6 * (vn(XX / 2, YY, 1.0, 6) > .6), 2))
    T.put(YY >= g - 2, 'dl_driftsand', whole(5.4 + .5 * (vn(XX / 5, YY, 1.0, 8) > .6), 2))
    rough = g + 2 + (vn(XX / 2.0, 0 * XX, 1.0, 9) > .6)
    T.put(YY >= rough, 'dl_seedling', whole(5.0 + .6 * (vn(XX / 2, YY, 1.0, 10) > .55), 2))
    T.put(YY >= g + NEARER + 5, 'dl_driftsand', whole(6.0 + .5 * (vn(XX / 5, YY, 1.0, 12) > .6), 2))
    if u:
        T.put(YY >= g + NEARER + 9 + (vn(XX / 2.0, 0 * XX, 1.0, 14) > .6), 'dl_seedling', whole(4.6 + .6 * (vn(XX / 2, YY, 1.0, 15) > .55), 2))


# ---- the car, looking left: a touring car of the 1910s, a mixture of our own, no maker's model. Columns are those of the picture, rows count from the lane
BODY, BRASS, HIDE = 'dl_shipside', 'dl_benchbrass', 'dl_dog'
AXLES = (16, 49)
R = 5
SIDE = 16                                                                     # rows from the lane to the top of the seat backs and the cowl
SEAT = {'boy': 28, 'man': 38, 'woman': 48}
#        the upper edge of the body: column and rows over the lane; between two benches it is cut down in a shallow curve
EDGE = ((11, 9), (12, 11), (13, 12.6), (15, 13.6), (18, 14.4), (21, 15), (22, 16), (24, 16), (25, 14.6), (27, 13), (30, 13), (32, 14), (35, 14), (37, 13), (40, 13), (42, 14), (45, 14), (47, 13), (50, 13), (52, 14), (54, 14), (56, 12.4), (57, 10.6), (58, 9))
#        the mudguards, one sweep from the front wheel down to the running board and up over the rear wheel
SWEEP = ((9, 9), (10, 10.4), (11, 11.4), (13, 12), (18, 12), (20, 11.4), (22, 9.6), (24, 7), (26, 4.8), (28, 4), (37, 4), (39, 4.8), (41, 7), (43, 9.6), (45, 11.4), (47, 12), (51, 12), (53, 11.4), (55, 9.6), (56, 8))
SPOKES = 9


def wheel(T, cx, g):
    """Eleven columns across: a tyre one pixel thick, thin spokes and a brass hub, with the dark under the car between them."""
    cy = g - R
    far = np.hypot(XX - cx, YY - cy)
    T.put(far <= R + .4, BODY, .9)
    for i in range(SPOKES):
        a = 2 * np.pi * (i + .25) / SPOKES
        T.put(along((cx, cy), (cx + 4.2 * np.cos(a), cy + 4.2 * np.sin(a)), .42) & (far <= R - .6), 'dl_kitepaper', 5.4)
    T.put((far <= R + .4) & (far > R - .6), 'dl_bridgeboards', 1.6)
    T.dot(cx, cy, BRASS, 6)


def car(T, g):
    T.put(box(10, g, 55, g) | box(13, g + 1, 52, g + 1), 'dl_driftsand', 2.6)           # its cool shade on the lane
    top = np.round(g - ramped(EDGE, XX))
    body = (XX >= 11) & (XX <= 58) & (YY >= top) & (YY <= g - 5) & ~((XX >= 55) & (YY > g - 9)) & ~((XX <= 11) & (YY > g - 7))
    T.put(body, BODY, 3.0)
    T.put(body & (XX <= 21), BODY, 3.8)
    T.put(body & (YY == top), BODY, 6)
    T.put(box(13, g - 4, 53, g - 4), BODY, .3)                                           # the frame under the floor
    T.put(box(22, g - 14, 22, g - 11), BRASS, 5)                                          # the brass edge of the cowl, two straps round the bonnet
    for x in (15, 19):
        T.put(body & (XX == x) & (YY < g - 11), HIDE, 2.4)
    T.put(box(26, g - 10, 32, g - 10), 'dl_kitepaper', 5)                                 # its line ends at the door, or it would lie on the driver's head
    for x in (33, 43):
        T.put(box(x, g - 12, x, g - 6), BODY, 1.2)
    line = np.round(g - ramped(SWEEP, XX))                                               # the mudguards
    span = (XX >= 9) & (XX <= 56)
    low = np.where((XX > 9) & (XX < 56), np.maximum(np.roll(line, 1, 1), np.roll(line, -1, 1)), 0)
    guard = span & (YY >= line) & (YY <= np.maximum(line + 1, low - 1))
    T.put(guard, BODY, 1.4)
    T.put(span & (YY == line), BODY, 6.4)
    for cx in AXLES:
        wheel(T, cx, g)
    T.sprite(['.hhhh.', 'hddddh', '...ddd'], 53, g - 14, {'h': (HIDE, 4.8), 'd': (HIDE, 2.8)})   # the folded hood, a bow on the tail
    T.sprite(['BbB', 'Bbb', 'Bbb', '..b'], 8, g - 11, {'b': (BRASS, 5), 'B': (BRASS, 9)})      # the lamp on its bracket
    T.put(box(24, g - 7, 27, g - 7), BRASS, 7)                                           # the tap: its lever, body and spout
    T.put(box(24, g - 6, 25, g - 6), BRASS, 5.4)
    T.dot(24, g - 5, BRASS, 5)


# ---- the people, all drawn looking right and turned round where they look left
HEADS = {
    'driver': ['..hHHh..', '.hGgGgh.', '.hhhhss.', '.hhhses.', '.hhssssn', '.hhssss.', '.hhssss.', '..hsss..'],
    'boy': ['.hhhh..', 'hhhhhh.', 'hhhsss.', 'hhsses.', '.sssssn', '.sssss.', '.sssss.', '..sss..'],
    'man': ['.hhhh..', 'hhhsss.', 'hhssss.', 'hssses.', '.sssssn', '.wssss.', '.wwwww.', '..www..'],
    'woman': ['..hhhh..', '.hhhhhh.', '.hhhsss.', '.hhsses.', '.hhssssn', 'phsssss.', 'phsssss.', 'p..sss..', 'b.......'],
}
TORSO = ['.jjjj.', 'jjjjjj', 'djjjjj', 'djjjjj', 'djjjjj', 'djjjjj', 'djjjjj']


def ink(skin, st, hair, h, coat, legs=None):
    return {'s': (skin, st), 'n': (skin, st + .5), 'l': (skin, st - .9), 'e': ('dl_hair', 0), 'h': (hair, h), 'H': (hair, h + .8), 'p': (hair, h + .6), 'j': coat, 'd': (coat[0], coat[1] - 1.0),
            'g': ('dl_shirtblue', 3), 'G': ('dl_hair', 1.0), 'w': ('dl_hair', 9.2), 'b': ('dl_cloth_teal', 6), 't': legs, 'u': legs and (legs[0], legs[1] - .8), 'k': ('dl_dog', 1.2)}


WHO = {'driver': ink('dl_skinlight', 5.4, 'dl_denim', 8.4, ('dl_dog', 5), ('dl_denim', 3.4)),
       'boy': ink('dl_skinchestnut', 5, 'dl_hair', .8, ('dl_cloth_teal', 5)),
       'man': ink('dl_skinchestnut', 5, 'dl_hair', 9.0, ('dl_shirtblue', 3.8)),
       'woman': ink('dl_skinlight', 5.4, 'dl_ginger', 4, ('dl_cloth_plum', 4.4))}
BONE = {'driver': 4.2, 'boy': 3.4, 'man': 3.8, 'woman': 3.8}


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone:
        raise ValueError(f'the hand at {c} is out of reach from {a}: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(bone ** 2 - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def limb(T, who, a, c, side, far=False):
    """An arm of two bones from shoulder a to hand c in the sleeve's colour, a darker line under it, then a hand two pixels square with its corner at c."""
    C = WHO[who]
    b = elbow(a, c, BONE[who], side)
    on = along(a, b, .8) | along(b, c, .75)
    if not far:
        T.put(np.roll(on, 1, 0) & ~on, C['j'][0], C['j'][1] - 1.8)
    T.put(on, C['j'][0], C['j'][1] + (-.9 if far else .9))
    x, y = round(c[0]), round(c[1])
    T.put(box(x, y, x + 1, y + 1), C['s'][0], C['s'][1] - (.5 if far else 0))


# ---- cups and pot
def mug(T, x, top, full=False, handle=True):
    """An enamel mug three columns wide and three rows high from column x and row `top`: cream, a dark blue rim, its handle at the left; a wisp stands over a full one."""
    T.put(box(x, top, x + 2, top + 2), 'dl_cloth_white', 8.6)
    T.put(box(x + 2, top + 1, x + 2, top + 2), 'dl_cloth_white', 6.6)
    T.put(box(x, top, x + 2, top), 'dl_shirtblue', 1.6)
    if handle:
        T.dot(x - 1, top + 1, 'dl_cloth_white', 7)
    if full:
        T.dot(x + 1, top - 1, 'dl_fencewhite', 6)
        T.dot(x, top - 2, 'dl_fencewhite', 5)


POT = {'level': ['..kkk..', 's.ccc..', 'scCccoo', '.cccc.o', '.ddddoo'],
       'open': ['..kkk..', 's.ccc..', 'scCccoo', '.cccc.o', '.ddddoo'],
       'pour': ['.kk....', '.cccc..', 'scCccoo', 's.ccc.o', '..dddoo'],
       'over': ['..ddd..', '.ccccoo', '.ccCc.o', 'scccc.o', 's.kkkoo']}
INK = {'c': ('dl_paint_red', 6), 'C': ('dl_paint_red', 8), 'd': ('dl_paint_red', 4.4), 's': ('dl_paint_red', 5), 'o': ('dl_paint_red', 4.4), 'k': ('dl_hair', 1.4)}


def pot(T, x, y, how):
    """The pot whose lowest row is y and whose leftmost column is x; its handle is at the right."""
    T.sprite(POT[how], x, y, INK)


# ---- steam
def disc(cx, cy, r):
    return np.hypot(XX - cx, YY - cy) <= r


def puff(T, x, y, r, thin=0.0):
    """One soft round cloud: a smaller ball beside a larger one, each lit from the left above and pale blue on its shaded side."""
    for cx, cy, q in ((round(x + r * .95), y + max(1, round(r * .3)), r * .7), (x, y, r)):
        q = max(q, float(np.hypot(int(q), 1)) + .01)                                     # no single pixels at the four ends of a ball, which would make a plus
        T.put(disc(cx, cy, q), 'dl_fencewhite', 5.6 - thin)
        T.put(disc(cx, cy, q) & disc(cx - q * .3, cy - q * .3, q * .95), 'dl_fencewhite', 6.6 - thin)
        T.put(disc(cx, cy, q) & disc(cx - q * .4, cy - q * .45, q * .6), 'dl_fencewhite', 7.6 - 1.4 * thin)


# the soft hiss behind the bonnet: pose at which a puff is born and its size; the largest is the car's answer to the sip
HISS = ((2, 1.0), (7, .8), (12, 1.0), (17, .8), (24, 1.35), (29, .8))
RISE = ((17, 37, 1.6, 0), (16, 36, 2.0, 0), (14, 35, 2.3, 0), (12, 34, 2.5, 0), (9, 33, 2.6, 0), (6, 32, 2.6, .3), (4, 29, 2.3, .7), (4, 26, 2.3, 1.1), (4, 22, 2.2, 1.6), (4, 19, 2.0, 2.1))
# the cloud at the tap: pose: column, row over the lane, size
CLOUD = {0: ((23, 12, 1.3),), 1: ((22, 13, 1.7),), 2: ((22, 13, 2.0), (28, 16, 1.5)), 3: ((22, 14, 2.3), (29, 15, 2.2)), 4: ((21, 15, 2.5), (29, 13, 3.1)), 5: ((21, 16, 2.4), (30, 12, 3.8)), 6: ((17, 18, 2.0), (27, 14, 2.9)), 7: ((16, 20, 1.7),), 8: ()}


def hiss(T, p, u):
    for born, big in HISS:
        k = (p - born) % BEATS
        if k < len(RISE):
            x, y, r, thin = RISE[k]
            puff(T, x, y - u, r * big, thin)


# ---- the story, pose by pose
#        what each passenger's near and far hand do and the mug in it: 0 none, 1 empty, 2 full. When two hands touch, the one who gives has the mug here; when the driver is one of them, it stands in DRIVER
NEAR = {'boy': {0: ('lap', 1), 8: ('down', 0), 9: ('rest', 0), 11: ('down', 0), 12: ('hold', 2), 13: ('back', 2), 14: ('down', 0), 15: ('rest', 0), 17: ('down', 0), 18: ('hold', 2), 19: ('back', 2), 20: ('down', 0), 21: ('rest', 0), 23: ('down', 0),
                24: ('hold', 2), 25: ('sip', 1), 28: ('lap', 1)},
        'man': {0: ('lap', 1), 12: ('hold', 1), 13: ('hold', 0), 14: ('hold', 2), 15: ('back', 2), 16: ('rest', 0), 19: ('hold', 0), 20: ('lap', 2), 25: ('sip', 1), 28: ('lap', 1)},
        'woman': {0: ('lap', 1), 14: ('hold', 1), 15: ('hold', 0), 16: ('lap', 2), 25: ('sip', 1), 28: ('lap', 1)}}
AWAY = {'boy': {0: None, 12: ('back', 0), 13: ('hold', 1), 14: None, 18: ('back', 0), 19: ('hold', 1), 20: None},
        'man': {0: None, 14: ('back', 0), 15: ('hold', 1), 19: None},
        'woman': {0: None}}
#        corner of the hand from the seat's column and the row of the seat backs, then the mug's left column and its rim in the same way
PLACES = {'rest': (-1, 1, 0, 0), 'lap': (0, 0, -3, -1), 'hold': (-3, -2, -6, -3), 'sip': (-4, -3, -6, -5), 'back': (2, -2, 4, -3), 'down': (2, 4, 0, 0)}


def reach(T, who, t, how, n, far):
    cx = SEAT[who]
    hx, hy, x, y = PLACES[how]
    limb(T, who, (cx, t - 2.4), (cx + hx, t + hy), 1 if how == 'back' else -1, far)
    if n:
        mug(T, cx + x, t + y, n == 2, how != 'back')


def rider(T, who, p, t):
    """One passenger with seat back, far arm, chest and head; the near arm comes later, so that no neighbour's chest covers it."""
    cx = SEAT[who]
    how, away = at_pose(NEAR[who], p)[0], at_pose(AWAY[who], p)
    seat, t = t, t + (how == 'down')                                                     # he bends to reach over the side
    T.sprite(['.ll', 'lll', 'lld', 'lld', 'lld'], cx + 4, seat + 3, {'l': (HIDE, 3.4), 'd': (HIDE, 2.2)})       # the rounded leather back
    T.sprite(TORSO[:len(TORSO) - t + seat], cx - 2, seat + 3, WHO[who], flip=True)
    if away:
        reach(T, who, t, *away, True)
    rows = HEADS[who]
    look = how == 'back' or bool(away and away[0] == 'back')
    C = WHO[who] | ({'e': WHO[who]['l']} if how == 'sip' else {})
    T.sprite(rows, cx - 3 - (look and len(rows[0]) == 8), t - 4 + len(rows) - 7, C, flip=not look)


LEAN = ['.....jjjj.', '...jjjjjjj', '..jjjjjjj.', '..djjjjj..', '..djjjj...', '..ttdj....', '..ttttt...', '..uttttt..', '..uu..tt..', '..uu..tt..', '..kkk.kkk.']
STAND = ['..jjjj.', '.jjjjjj', '.djjjjj', '.djjjjj', '.djjjjj', '.djjjjj', '.uttttt', '.uu.ttt', '.uu..tt', '.uu..tt', '.kk.kkk']
#        the driver: at the tap or upright; the pot; the far hand; the mug in it (1 empty, 2 full)
DRIVER = {0: ('lean', 'tap', 'lever', 0), 7: ('stand', 'chest', 'under', 0), 8: ('stand', 'chest', 'up', 1), 9: ('stand', 'pour', 'low', 1), 11: ('stand', 'chest', 'up', 2), 12: ('stand', 'chest', 'under', 0), 14: ('stand', 'chest', 'up', 1),
          15: ('stand', 'pour', 'low', 1), 17: ('stand', 'chest', 'up', 2), 18: ('stand', 'chest', 'under', 0), 20: ('stand', 'chest', 'up', 1), 21: ('stand', 'pour', 'low', 1), 23: ('stand', 'chest', 'up', 2), 24: ('stand', 'chest', 'under', 0),
          25: ('stand', 'over', 'palm', 0), 28: ('stand', 'chest', 'under', 0), 31: ('lean', 'tap', 'lever', 0)}
#        the pot's left column, its lowest row over the lane and its drawing; the far hand's corner; the mug's left column and rim over the lane
POTS = {'tap': (22, 1, 'open'), 'chest': (29, 2, 'level'), 'pour': (30, 4, 'pour'), 'over': (28, 3, 'over')}
FAR = {'lever': (28, 10), 'under': (32, 1), 'up': (32, 11), 'low': (31, 2), 'palm': (32.4, 0)}
MUG = {'up': (29, 12), 'low': (28, 3)}


PACE = (7, 30)                                                                # the poses in which she stands two columns nearer to the tap, on her way from it and back
MIST = range(6, 14)                                                           # the poses in which her glasses are misted over


def driver(T, p, g):
    f = g + 4
    C = WHO['driver']
    pose, where, far, n = at_pose(DRIVER, p)
    lean = pose == 'lean'
    x = 33 if lean else 35 if p in PACE else 37
    dx = 0 if lean else x - 37
    s = (35.1 if lean else x + 1.5, f - (9.7 if far in ('lever', 'up') else 9))             # the shoulder goes up with a raised arm
    px, py, how = POTS[where]
    hx, hy = FAR[far]
    px, hx = px + dx, hx + dx
    T.sprite(LEAN if lean else STAND, x, f, C, flip=True)
    if p in MIST:
        C = C | {'g': ('dl_fencewhite', 7)}
    T.sprite(HEADS['driver'], 33 if lean else x - 1, f - (9 if lean else 10), C, flip=True)
    limb(T, 'driver', s, (hx, g - hy), -1, far=True)
    if n:
        mug(T, MUG[far][0], g - MUG[far][1], n == 2)
    pot(T, px, g - py, how)
    if where == 'pour':
        T.put(box(px - 1, g - py - 1, px - 1, g - 4), 'dl_friedgold', 2.4)
    if where == 'over':
        T.dot(32, g - (2 if p < 26 else 1), 'dl_friedgold', 3)
    limb(T, 'driver', (s[0] + (1 if lean else 1.5), f - 8.4), (px + 6.4, g - py - (1 if how == 'pour' else 2)), -1)
    if not lean:
        T.sprite(STAND[6:], x, f, C, flip=True)


def scene(p, art):
    p = p % BEATS
    u = UP[art]
    g = GROUND - u
    T = Tones()
    hedge(T, art, u)
    hiss(T, p, u)
    lane(T, u)
    parsley(T, g)
    t = g - SIDE
    for who in SEAT:
        rider(T, who, p, t)
    near = {who: at_pose(NEAR[who], p) for who in SEAT}
    for who in SEAT:
        if near[who][0] != 'down':
            reach(T, who, t, *near[who], False)
    car(T, g)
    if p in range(5):
        T.put(box(24, g - 4, 24, g - 3), 'dl_fencewhite', 7)
    driver(T, p, g + NEARER)
    if near['boy'][0] == 'down':                                                         # his arm comes down over the car's side
        reach(T, 'boy', t + 1, *near['boy'], False)
    for x, y, r in at_pose(CLOUD, p):
        puff(T, x, g + NEARER - y, r)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tea from the engine')


if __name__ == '__main__':
    skies = {'the hedge': [(y, pk.shade('dl_seedling', s)) for y, s in ((0, .4), (25, 1.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
