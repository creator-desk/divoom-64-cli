"""salamander-night: on the first warm rainy night yellow-spotted salamanders walk over a closed park road through the light of low torches; one stops at a child's boot, the boot goes up, and the child counts on; Ohio, for 7 March 2028, on a 64x64 LED panel.

The picture. We stand on the wet road at a child's eye level and look along it into a dark wood. A road barrier with slanted cream and rust blocks on two A-shaped feet shuts it off, far back; one steady lamp burns on it. In front two files of blue-black salamanders with bright yellow spots, seen a little from above, cross from left to right through a pool of torchlight. A volunteer in a green raincoat kneels on one knee, another in a violet hood squats, each with a short torch held lamp down over the ground and the other hand on a knee. Between them stands a child in a pink raincoat and blue-green boots, counting on the fingers of one hand.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). One finger is up for the salamander that has just gone by in front. The next one, behind it, walks into the light and stops: a boot is in the way. The child looks down, lifts the boot slowly, stretches the other arm out for balance and stands on one leg while the salamander walks under it with all the time in the world. That makes two fingers.

How the loop closes. When the tail is past, the boot goes down and the hand closes. The child counts in twos: one finger goes up again for the one that has just gone by in front, and behind it the next is already walking up to the boot. In each file the next salamander does what the one before it did, 32 poses later, so that after one loop it stands exactly where that one stood.

The face. The clock and the date stand on the dark wood with the light text pair; nothing changes at columns 10-54 above row 28, and rain is drawn there only outside them. Far trunks behind the near ones are left out. The art version lifts the road by eight rows, sets the two files three rows farther apart and lets it rain in the wood.

Facts, each from a page that was read. The Ohio Division of Wildlife's field guide to amphibians: the spotted salamander is large and chunky, 15 to 20 cm long, with two irregular rows of yellow or greenish-yellow spots; it lives in low, moist woods all over Ohio and is seldom seen but in early spring, when many move to the breeding ponds, at night only. Ideastream Public Media: Brecksville Reservation puts up signs and closes roads on nights when it is rainy and above 45 degrees Fahrenheit; up to 450 people have come to look, and the danger is that animals get stepped on. Summit Metro Parks: light rain and more than 45 degrees; the parkway is then closed to vehicles. Cleveland Magazine: the first warm rain wakes them, between late February and early April; volunteers walk the places where people look on, and ask them not to touch; one camp hands out red lights, because white ones make salamanders pause. The Harris Center's handbook and question page for crossing brigades in New Hampshire: rain gear, a bright torch, an adult for each child, count the animals, and after standing still look round your feet for new arrivals. Integrative Organismal Biology, on the fire salamander: body held clear of the ground, only the tip of the tail touching, feet in diagonal couplets. Frontiers in Neurorobotics: at a faster walk the feet that stand diagonally opposite move nearly together.

Sizes. The child is 26 px for about 1.2 m, 22 px to the metre; the volunteers farther back stand at about 16 px to the metre and are 17 and 19 px high as they kneel and squat. The barrier is 18 px wide and 8 px high, about 2.3 by 1 m. A salamander of 18 cm would be 4 px at the child's boot and 5 to 6 px in front.

Where it departs from them. The salamanders are 22 and 26 px long, about five times life, or their spots and legs could not be seen. The feet move as at a faster walk, diagonal pairs together. The torches are warm white and not red, because the light has to show the wet ground; nobody shines one at an animal's eyes or at a face. A real crossing is ragged; here two files keep their distance.

Set here for the series: `BIG`, `MID`, `salamander`, `leg`, `foot_at`, `CHILD`, `HANDS`, `KNEELER`, `BENT`, `arm`, `torch`, `light`, `rings`. No new ramp.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'salamander-night'
FRAMES, SPEED = 48, 200
META = {"title": "Salamander Crossing", "category": "nature",
        "description": "The first warm rainy night of spring in Ohio. The park road is closed, and yellow-spotted salamanders walk across it through the light of low torches. A child counts them on wet fingers, until one stops at a boot that is in its way. The boot goes up, very slowly, and the count goes on. "
                       "#salamander #ohio #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'oh_wettarmac': pk.make_ramp(['#0C1222', '#1E283C', '#364256', '#5E6878', '#9A9EA0', '#EAE2C8']),
    'oh_torchpool': pk.make_ramp(['#1C1826', '#4A3C38', '#8A7048', '#CCA858', '#F4DE94', '#FFFBE2']),
    'oh_salamander': pk.make_ramp(['#0E0E1E', '#242638', '#46464E', '#B49A2C', '#FADC48', '#FFF6B4']),
    'oh_leaflitter': pk.make_ramp(['#20162A', '#46323A', '#745448', '#A48060', '#D2B48C', '#F4E6C8']),
    'oh_rainpane': pk.make_ramp(['#0E1830', '#223652', '#425E7C', '#7690A4', '#B4C6CA', '#F2F6EC']),
    # ---- carried over through the Netherlands's opener from earlier series, colours unchanged
    'oh_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'oh_skinrose': pk.make_ramp(['#361A30', '#70403E', '#AC6C5E', '#DC9E8A', '#F8CDB8', '#FFF0E2']),
    'oh_skindeep': pk.make_ramp(['#1C0E22', '#42222E', '#6E3E38', '#A0654E', '#D29C7A', '#F8DABC']),
    'oh_tulippink': pk.make_ramp(['#34104A', '#7A2470', '#C44494', '#F07EB4', '#FCB8D2', '#FFECEE']),
    'oh_blackiron': pk.make_ramp(['#0C0A14', '#221C24', '#40363A', '#6E5E58', '#AE9884', '#F0DEC2']),
    'oh_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'oh_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'oh_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'oh_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'oh_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'oh_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'oh_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'oh_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'oh_amberlamp': pk.make_ramp(['#2A2038', '#6A3A30', '#BC6A24', '#F4A030', '#FFD27A', '#FFF6D8']),
})
FINE = ()                                                                     # ramps drawn in quarter steps: none here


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


# ---- the plan of each version
# far: row where the road ends in the distance; kid: middle column and row of the child's near boot; lanes: rows of the feet of the story's salamander and of the one in front
PLAN = {True: dict(far=22, kid=(41, 47), left=(8, 39), right=(59, 38), lanes=(49, 60), pools=((20.5, 48.6, 14.5, 9.4, 1.0), (55, 40.5, 8, 2.8, .8))),
        False: dict(far=30, kid=(41, 53), left=(8, 46), right=(59, 46), lanes=(54, 62), pools=((20.5, 54.6, 14.5, 8.6, 1.0), (55, 48.0, 8, 2.6, .8)))}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    ax, ay = a
    dx, dy = b[0] - ax, b[1] - ay
    t = np.clip(((XX + .5 - ax) * dx + (YY + .5 - ay) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(XX + .5 - ax - t * dx, YY + .5 - ay - t * dy) <= r


# ---- wood, road, barrier
TRUNKS = ((2, 2.6, 5), (10, 1.2, -1), (16, 1.9, -3), (23, .9, 1), (29, 1.3, 2), (36, 1.0, -2), (42, 1.6, -4), (49, 1.0, 2), (55, 2.1, 3), (62, 2.8, 6))      # column, half width, rows the foot stands below the road's end


def wood(T, art):
    """A bare wood at night in rain: haze a little lighter toward the road, trunks darker than it."""
    f = PLAN[art]['far']
    T.put(YY >= 0, 'oh_rainpane', whole(np.interp(YY, (0, f - 14, f), (.8, 1.2, 2.2)), 4))
    for i in range(19 if art else 0):                                                       # trunks far back, a shade darker than the haze
        x = 3.4 * i + 2 * _hash(i, 2, 6)
        T.put((np.abs(XX + .5 - x - .8 * np.sin(YY / 9.0 + i)) < .6) & (YY < f), 'oh_rainpane', whole(np.interp(YY, (0, f - 14, f), (.5, .8, 1.5)), 4))
    for x, w, low in TRUNKS:
        lean = 1.6 * (_hash(x, 1, 3) - .5)
        mid = x + .5 + lean * (f - YY) / 14 + .5 * np.sin(YY / 5.0 + x)
        wide = w * (.75 + .25 * np.clip(YY / f, 0, 1))
        on = (np.abs(XX + .5 - mid) <= wide) & (YY <= f + low)
        T.put(on, 'oh_elmbark', .9 if w > 1.5 else 1.3)
        T.put(on & ~shifted(on, 1, 0) & (w > 1.5), 'oh_elmbark', 1.7)


def road(T, art):
    """The closed road runs away from us into the wood: wet, so that it holds the haze in level strokes; dark wet leaves on both verges."""
    f = PLAN[art]['far']
    d = (YY - f + 4) / 8.0
    half = 26 * d
    n = vn(XX / 7.0, YY / .9, 1.0, 21)
    T.put(YY >= f, 'oh_leaflitter', whole(1.0 + .9 * (vn(XX / 2.0, YY / 1.2, 1.0, 9) > .55), 2))
    on = (YY >= f) & (np.abs(XX - 31 + .8 * (vn(0 * XX, YY / 2.0, 1.0, 8) - .5)) <= half)
    T.put(on, 'oh_wettarmac', whole(np.interp(YY, (f, f + 5, f + 16, 63), (5.2, 4.8, 4.3, 4.2)) + .8 * (n > .68) - .5 * (n < .26), 2))
    return on


def light(art):
    """How much torchlight lies on the ground at every pixel, 0 to 1. It never changes."""
    L = np.zeros((N, N))
    for x, y, a, b, s in PLAN[art]['pools']:
        d = np.hypot((XX + .5 - x) / a, (YY + .5 - y) / b) + .16 * (vn(XX / 4.0, YY / .9, 1.0, 33) - .5)
        L = np.maximum(L, s * np.clip(1.25 * (1 - np.maximum(d, 0) ** 2.2), 0, 1))
    return L


def barrier(T, art):
    """A road barrier far back: one board with slanted light and rust blocks on two A-shaped feet, dark road below it, and at one end a small lamp that burns steadily."""
    f = PLAN[art]['far']
    for x in (15, 26):
        for j, half in enumerate((0, 1, 1, 2, 2)):
            for i in (-half, half):
                T.dot(x + i, f + j, 'oh_darkwood', 4.6)
    for j in range(3):
        for x in range(12, 30):
            T.dot(x, f - 3 + j, *(('oh_darkwood', 7.6) if (x + j) % 6 < 3 else ('oh_amberlamp', 3.6)))
    T.put(box(12, f - 5, 13, f - 4), 'oh_amberlamp', 7.4)


# ---- salamanders, facing right and seen a little from above. k body, u its shaded side, y spot, e the glint of the eye
BIG = ['........kkkkkkkkk.........',
       '....kkkyykkkyykkk..kkkkk..',
       'kkkkykkyykkkyykkkkyykkekk.',
       '.kkkkkkkkkyykkkyykkkkkkkkk',
       '........uuuuuuuuuuuuuuuuu.']
MID = ['.......kkkkkkk........',
       '...kkkyykkyykk..kkkk..',
       'kkkykkyykkyykkkyykkek.',
       '.kkkkkkkyykkkyykkkkkkk',
       '.......uuuuuuuuuuuuuu.']
SKIN = dict(k=('oh_salamander', 2.0), u=('oh_salamander', 1.2), y=('oh_salamander', 7.4), e=('oh_rainpane', 6.0))
KIND = {'big': dict(rows=BIG, hips=(8, 15), wag=7), 'mid': dict(rows=MID, hips=(7, 13), wag=6)}
STRIDE = 8                                                                    # columns the body goes while one foot does its whole round


def foot_at(nose, hip, turn):
    """Where a foot stands: on the ground for five columns of the way, then swung forward over three. Returns columns from the hip."""
    q = (nose + turn) % STRIDE
    if q < 5:
        return 2 - q
    return (0, 2, 3)[q - 5] - 1


def leg(T, x, y, side, dx):
    """A short leg that leaves the body sideways and bends at the knee; x, y: where it leaves, side: 1 toward us, -1 on the far side, where only the foot shows."""
    for i in (0, 1):
        if side > 0:
            T.dot(x + i + (dx > 0) - (dx < 0), y, 'oh_salamander', 1.6)
        T.dot(x + i + dx, y + side, 'oh_salamander', 1.6)


def salamander(T, kind, nose, foot):
    """One spotted salamander, its nose at a column, its near feet on a row. The feet go in diagonal pairs and stay where they are put; every spot belongs to the drawing of the body."""
    K = KIND[kind]
    rows = K['rows']
    x0, top = nose - len(rows[0]) + 1, foot - len(rows) - 1
    hind, fore = K['hips']
    for hip, turn in ((hind, 4), (fore, 0)):                                  # the two on the far side
        leg(T, x0 + hip - (hip == fore), top, -1, foot_at(nose, hip, turn))
    for i in range(len(rows[0])):
        bend = 0
        if i < K['wag']:                                                      # the tail swings once for every round of the feet
            bend = int(round((1 - (i - i % 2) / K['wag']) * 1.4 * np.sin(2 * np.pi * nose / 16.0)))
        for j, row in enumerate(rows):
            if row[i] != '.':
                T.dot(x0 + i, top + j + bend, *SKIN[row[i]])
    for hip, turn in ((hind, 0), (fore, 4)):
        leg(T, x0 + hip, foot - 1, 1, foot_at(nose, hip, turn) + (1 if hip == fore else -1))


# ---- people. p coat, P coat in the light, q coat in shade, h hair, s skin, n nose, e eye, m mouth, a the hood's rim, j trousers, b boot, B its lit edge
CHILD = {'hand': ['...pppp...',
                  '..PPPpppp.',
                  '.PPPppppqq',
                  '.hhhhpppqq',
                  '.sssshppqq',
                  '.sesshppqq',
                  'nssssappq.',
                  '.ssmmapq..',
                  '..sssaq...'],
         'down': ['..........',
                  '...pppp...',
                  '..PPPpppp.',
                  '.PPPppppqq',
                  '.hhhhpppqq',
                  '.sssshppqq',
                  '.sessappq.',
                  'nssssaqq..',
                  '.ssmmaq...']}
COAT = ['..Ppppq..',
        '..Pppppq.',
        '.PPppppq.',
        '.Pppppqq.',
        '.Pppppqq.',
        '.Pppppqq.',
        'PPpppppqq',
        'PPpppppqq',
        'Pppppppqq']
HANDS = {0: ['....', '....', '....', '.sss', 'SSss', '.ss.'],
         1: ['w...', 's...', 's...', 'ssss', 'SSss', '.ss.'],
         2: ['..w.', 'w.s.', 's.s.', 'ssss', 'SSss', '.ss.']}
WHO = {'child': dict(p=('oh_tulippink', 5.6), P=('oh_tulippink', 7.0), q=('oh_tulippink', 4.0), a=('oh_tulippink', 3.0), h=('oh_hair', .4), s=('oh_skindeep', 5.0), S=('oh_skindeep', 4.0), n=('oh_skindeep', 5.4), e=('oh_hair', 0), m=('oh_skindeep', 3.8),
                     j=('oh_denim', 4.6), J=('oh_denim', 4.0), b=('oh_cloth_teal', 6.0), B=('oh_cloth_teal', 7.4), d=('oh_cloth_teal', 4.0)),
       'left': dict(p=('oh_cloth_green', 5.0), P=('oh_cloth_green', 6.2), q=('oh_cloth_green', 3.6), h=('oh_cloth_white', 4.4), H=('oh_cloth_white', 3.4), s=('oh_skinrose', 6.4), S=('oh_skinrose', 5.4), n=('oh_skinrose', 6.8), e=('oh_hair', 0), m=('oh_skinrose', 5.0),
                    j=('oh_denim', 4.2), J=('oh_denim', 2.8), b=('oh_darkwood', 5.0), d=('oh_hair', 1.6)),
       'right': dict(p=('oh_cloth_plum', 5.0), P=('oh_cloth_plum', 6.4), q=('oh_cloth_plum', 3.6), a=('oh_cloth_plum', 3.0), h=('oh_hair', 1.6), s=('oh_skin', 6.0), S=('oh_skin', 5.0), n=('oh_skin', 6.4), e=('oh_hair', 0), m=('oh_skin', 4.6),
                     j=('oh_elmbark', 5.4), J=('oh_elmbark', 4.0), b=('oh_hair', 5.0), d=('oh_hair', 1.6))}
LENGTH = {'child': (4.6, 4.6), 'left': (4.3, 4.3), 'right': (4.2, 4.2)}                            # shoulder to elbow, elbow to the middle of the hand
ARMS = {}


def arm(T, who, name, a, c, side, tone, r=1.0):
    """An arm of two bones of fixed length from the shoulder a to the hand c, the elbow on the given side; the build stops when the hand is out of reach."""
    u, v = LENGTH[who]
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    assert abs(u - v) < d <= u + v + .05, (who, name, round(d, 2), 'out of reach')
    k = (u * u - v * v + d * d) / (2 * d)
    h = np.sqrt(max(0, u * u - k * k)) * side
    e = (a[0] + k * dx / d - h * dy / d, a[1] + k * dy / d + h * dx / d)
    ARMS.setdefault((who, name), {})[(round(c[0] - a[0], 1), round(c[1] - a[1], 1))] = round(u + v, 1), round(d, 1)
    C = WHO[who]
    on = along(a, e, r) | along(e, c, r)
    T.put(on, C['p'][0], tone)
    return e


# what the child does, by pose
FINGERS = {0: 1, 13: 2, 28: 0, 30: 1}
HEAD = {0: 'hand', 5: 'down', 13: 'hand', 17: 'down', 29: 'hand'}
LIFT = {0: 0, 6: 1, 7: 2, 8: 3, 27: 2, 28: 1, 29: 0}                        # the near leg: on the ground, heel up, half way, held high
KNEE = {1: ((-3.0, -6.0), (-1.6, -1)), 2: ((-6.4, -8.8), (-3.0, -4)), 3: ((-8.0, -10.0), (-7.0, -7))}
FARHAND = {0: (3.8, -5.4), 1: (6.4, -7.4), 2: (8.0, -8.6), 3: (7.6, -11.0)}


def boot(T, C, x, sole, tone=('b', 'B', 'd')):
    """A rubber boot, toe to the left, its sole on a row; x: the column of its heel's left pixel."""
    T.put(box(x, sole - 4, x + 2, sole), *C[tone[0]])
    T.put(box(x - 2, sole - 1, x + 2, sole), *C[tone[0]])
    T.put(box(x, sole - 4, x + 2, sole - 4), *C[tone[1]])
    T.put(box(x - 2, sole, x + 2, sole), *C[tone[2]])


def child(T, art, p):
    C = WHO['child']
    cx, f = PLAN[art]['kid']
    up = at_pose(LIFT, p)
    # the far leg stands throughout
    T.put(box(cx + 1, f - 9, cx + 3, f - 4), *C['J'])
    boot(T, C, cx + 1, f - 1, ('d', 'b', 'd'))
    hx, hy = FARHAND[up]
    arm(T, 'child', 'far', (cx + 2.0, f - 14.0), (cx + hx, f + hy), -1, C['q'][1] - .8, 1.0)
    T.sprite(['ss', 'sS'], round(cx + hx - .5), round(f + hy + .5), C)
    if up == 0:
        T.put(box(cx - 3, f - 8, cx - 1, f - 4), *C['j'])
        boot(T, C, cx - 3, f)
    else:
        (kx, ky), (bx, by) = KNEE[up]
        hip, knee, ankle = (cx - 2.0, f - 8.6), (cx + kx, f + ky), (cx + bx, f + by - 3)
    T.sprite(COAT, cx - 4, f - 8, C)
    if up:
        T.put(along(hip, knee, 1.5) | along(knee, ankle, 1.3), *C['j'])
        boot(T, C, round(cx + bx - 1), f + by)
    look = at_pose(HEAD, p)
    T.sprite(CHILD[look], cx - 5, f - 17, C)
    n = at_pose(FINGERS, p)
    c = (cx - 8.5, f - 15.5 + (2 if n == 0 else 0))
    a = (cx - 1.0, f - 14.5)
    e = arm(T, 'child', 'near', a, (c[0] + .5, c[1] + 1.0), -1, C['P'][1], 1.0)
    T.sprite(HANDS[n], round(c[0] - 2), round(c[1] + 1), dict(s=('oh_skindeep', 6.4), S=('oh_skindeep', 5.0), w=('oh_skindeep', 7.8)))
    return e


KNEELER = ['...hhhh......',
           '..hhhhhh.....',
           '.hhhhhss.....',
           '.hhhssss.....',
           '..hhsses.....',
           '..hsssssn....',
           '...sssmm.....',
           '..qqsss......',
           '.PPPpq.......',
           '.Pppppq......',
           '.Ppppppq.....',
           '.qpppppqjjj..',
           '.qppppqjjjjj.',
           '.qqqqqjJJjjj.',
           '..jjjjJ..jj..',
           '.jjjjJ...bb..',
           'bbjjj....bbb.']
BENT = ['..pppp.....',
        '.PPpppp....',
        '.PPpppp....',
        '.hhhppq....',
        '.ssshpq....',
        '.sesspq....',
        'nssssaq....',
        '.ssmma.....',
        '..ss.Ppp...',
        '....Ppppp..',
        '....Pppppp.',
        '....qpppppq',
        '.....qppppq',
        '...jjjjjjJq',
        '...jjjjjJJJ',
        '...jj..JJJ.',
        '...jj...JJ.',
        '...bb...bb.',
        '..bbb..bbb.']


def torch(T, x, y):
    """A short torch held from above, its lamp down."""
    T.put(box(x, y, x + 1, y + 1), 'oh_blackiron', 6.0)
    T.put(box(x - 1, y + 2, x + 2, y + 2), 'oh_blackiron', 7.4)
    T.put(box(x - 1, y + 3, x + 2, y + 3), 'oh_torchpool', 9.4)


def left(T, art, p):
    """The volunteer on the left kneels on one knee and holds a torch low over the road."""
    C = WHO['left']
    x, f = PLAN[art]['left']
    arm(T, 'left', 'far', (x - .5, f - 8.0), (x + 4.0, f - 5.6), 1, C['q'][1], 1.0)
    T.sprite(KNEELER, x - 6, f, C)
    T.sprite(['ss'], x + 3, f - 6, C)                                         # the other hand rests on the knee
    torch(T, x + 7, f - 4)
    arm(T, 'left', 'near', (x - 1.0, f - 8.4), (x + 7.0, f - 6.0), -1, C['P'][1], 1.0)
    T.sprite(['ss', 'sS'], x + 7, f - 5, C)


def right(T, art, p):
    """The volunteer on the right bends over a torch, the other hand on a knee."""
    C = WHO['right']
    x, f = PLAN[art]['right']
    torch(T, x - 7, f - 4)
    arm(T, 'right', 'far', (x - 1.0, f - 9.6), (x - 6.0, f - 5.6), -1, C['p'][1] - .6, 1.0)
    T.sprite(['ss', 'Ss'], x - 7, f - 5, C)
    T.sprite(BENT, x - 6, f, C)
    arm(T, 'right', 'near', (x + 1.4, f - 8.8), (x - 2.0, f - 5.2), -1, C['P'][1], 1.0)
    T.sprite(['ss', 'sS'], x - 3, f - 5, C)                                   # the other hand rests on the knee


# ---- rain, only where the light catches it: column, first row, rows a pose, pose it starts
RAIN = [(int(64 * _hash(i, 1, 5)), int(64 * _hash(i, 2, 5))) for i in range(15)]


def rain(T, art, p, keep):
    f = PLAN[art]['far']
    for x, y in RAIN:
        yy = (y + 4 * p) % 64
        xx = x - (yy // 4)
        for j in range(4):
            X, Y = int(xx - (j > 1)) % 64, yy + j
            if Y < N and not keep[Y, X] and (Y > f or X < 9 or X > 55 or art):
                T.dot(X, Y, 'oh_rainpane', 4.6 if Y > f + 1 else 3.2)


RINGS = ((6, 9, 0), (52, 26, 5), (27, 13, 11), (60, 21, 16), (3, 22, 21), (21, 9, 26), (47, 31, 9), (14, 31, 24))      # column, rows below the road's end, the pose the drop lands


def rings(T, art, p):
    """Drops that land on the wet road: a dot, then a small flat ring that widens and is gone."""
    f = PLAN[art]['far']
    road = T.isa('oh_wettarmac', 'oh_torchpool')
    for x, y, t in RINGS:
        q = (p - t) % BEATS
        if q > 3 or f + y > 62:
            continue
        on = np.zeros((N, N), bool)
        for i, j in (((0, 0),), ((-1, 0), (1, 0), (0, -1)), ((-2, 0), (2, 0), (-1, 1), (0, 1), (1, 1), (0, -1)), ((-3, 0), (3, 0), (-1, 1), (1, 1)))[q]:
            if 0 <= x + i < N:
                on[f + y + j, x + i] = True
        T.lift(on & road, (2.4, 1.8, 1.4, .8)[q])


def way(t):
    """Columns walked after t poses: three in every two poses."""
    return (3 * t + 1) // 2


def nose_at(t):
    """The column of the story salamander's nose at pose t: it walks, waits five poses at the boot, and walks on."""
    return 28 + (way(t) if t < 4 else 6 if t < 8 else way(t - 4))


START = 57


def front_at(t):
    """The nose of the one in front, which walks on without a stop; it takes its long steps when the one behind takes the short ones."""
    return START - 2 + way(t + 1)


def still(art):
    if art not in _STILL:
        T = Tones()
        wood(T, art)
        on = road(T, art)
        barrier(T, art)
        L = light(art) * on
        T.put(L > .12, 'oh_torchpool', whole(2.2 + 5.0 * L + .5 * (vn(XX / 5.0, YY / .8, 1.0, 14) - .5), 2))
        _STILL[art] = T
    return _STILL[art].copy()


_STILL = {}


def scene(p, art):
    p %= BEATS
    P = PLAN[art]
    T = still(art)
    rings(T, art, p)
    ground = T.name.copy()
    left(T, art, p)
    right(T, art, p)
    child(T, art, p)
    a, b = P['lanes']
    for k in (-1, 0, 1):
        salamander(T, 'mid', nose_at(p + 32 * k), a)
        salamander(T, 'big', front_at(p + 32 * k), b)
    rain(T, art, p, (T.name != ground) | T.isa('oh_amberlamp', 'oh_darkwood', 'oh_torchpool'))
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'salamander night')


if __name__ == '__main__':
    skies = {'night wood': [(y, pk.shade('oh_rainpane', 1.2)) for y in (0, 27)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
