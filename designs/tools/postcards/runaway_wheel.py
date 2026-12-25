"""runaway-wheel: a crew practises a pit stop on a plain open-wheeled car on a May evening in Indianapolis, and the fourth wheel rolls off; for 18 May 2028, on a 64x64 LED panel.

The picture. Last sun from the left, slate sky over a band of gold, a plain concrete wall. A long low car of our own in one plain coral red stands on two short jacks, its nose to the left, its cockpit empty. Four people in petrol blue are about it: in front at the left a tall woman with a red ponytail, behind the car a man with a black beard and a broad bald man, at the right a young woman with short black hair, on one knee. At the right a low white fence comes to an end, and beside its last post, on the same ground, stands a child with fair curls, a green T-shirt and a pink ice lolly. In front of the car the concrete is empty: that is the wheel's way.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). One wheel is on, two, three, a pose each. The fourth slips from the arms of the woman at the left, drops, bounces once and rolls away before the car. Everybody freezes in the pose they are in: her arms are still a ring round nothing, the beard has both hands on the hair, the bald man and the young woman keep their hands on wheels that are on. Only the heads turn after the wheel, one after another as it goes by. It slows, wobbles, and the child puts one foot on it and goes on with the lolly. Nothing moves for a second. Then the same foot gives it a push, it rolls the whole way back, the heads turn back, and she bends down and has it in her arms.

How the loop closes. The fourth wheel goes on, the car is let down off its jacks, and since this is practice it goes up again at once and the wheels come off, first the beard's, then hers and the bald man's, then the young woman's: that is where the next go starts. The same four wheels go off and on, none is added and none vanishes.

The face. The light text pair stands on the deep slate top of the sky; the gold band begins under the date, at row 28, and wall, people and car take the 34 rows below it. Nothing moves above row 32. The art version raises the ground by five rows and has evening clouds and a line of trees behind the wall.

Facts, each from a page that was read. Indianapolis Motor Speedway's specification of an oval car of 2012: 5012 mm long, 2011 mm wide, 1128 mm high; wheels of 15 inches, 10 wide in front and 14 at the back; tyres 25.8 and 28.0 inches across, of 18 and 23 pounds. An engine maker's page on the later car: about 201.7 inches long and 40 high, 75.75 to 76.5 wide on ovals, wheelbase 117.5 to 121.5. The series' rule book of 2017 gives the same wheelbase and rim widths. National Public Radio, 2016: a stop takes six people, at the wheels, the air jack and the fuel hose, and about seven seconds for four tyres and fuel. The calendar of timeanddate.com: on 18 May the sun sets in Indianapolis at 8:55 in the evening, at 297 degrees, in the west-northwest.

Sizes. The car is 42 columns with its wings for about 5 m, 8.4 px to the metre. The woman at the left is 17 rows and stands nearest of the crew, those behind the car would be 15 to 16; the child is 12 rows for about 1.15 m. The wheels are 9 px for 0.66 to 0.71 m, half as large again as the car's length would have them, or their turning could not be seen; and the body is a third too high for its length.

Where it departs from them. A real crew has six people, a hose for fuel and a wheel gun with a hose for air at every wheel; here are four people and no tools, so that nothing long is held and nothing lies in the wheel's way. The car stands on two feet under its floor, as real ones do on jacks of their own. The place is no known one: no stand, no tower, no bricks, no flag; the car has no number, letter, stripe or maker's shape.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'runaway-wheel'
FRAMES, SPEED = 48, 200
META = {"title": "Four Wheels", "category": "creative",
        "description": "A May evening in Indianapolis, and a crew in petrol blue practises a pit stop on a plain open-wheeled car. One wheel on, two, three, all in a blink. The fourth slips away and rolls off down the lane. Everybody freezes, and only the heads turn after it. At the end of a low fence a child stops it with one foot, without looking up from an ice lolly, and then sends it all the way back. "
                       "#indiana #indianapolis #pitstop #racecar #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'in_peony': pk.make_ramp(['#5A1E48', '#A43C70', '#E0709C', '#F6A8C0', '#FCD8DE', '#FFFAF6']),
    'in_petrol': pk.make_ramp(['#0C2230', '#12465A', '#1E7086', '#4EA0AE', '#A0D0D2', '#E8F6F0']),
    'in_concrete': pk.make_ramp(['#2C2A3C', '#54505E', '#86807E', '#B8A894', '#E4CCA4', '#FFF2D0']),
    # ---- carried over through Maryland's opener from earlier series, colours unchanged
    'in_goldevening': pk.make_ramp(['#1E3658', '#4A5A78', '#9A8A8C', '#E2AE78', '#FFD98A', '#FFF8D8']),
    'in_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'in_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'in_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'in_livewoods': pk.make_ramp(['#14282E', '#24443C', '#40664A', '#748C5C', '#B4BC86', '#ECEAC8']),
    'in_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'in_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'in_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'in_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'in_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'in_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'in_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'in_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'in_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'in_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('in_concrete', 'in_goldevening',)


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
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- the plan: every row below is the face's; the art version stands UP rows higher
UP = {False: 0, True: 5}
FRONT, REAR = (17, 47), (42, 47)          # hubs of the near wheels while the car stands on its jacks
FAR = {'beard': (20, 42), 'bald': (46, 42)}
PAINT = 'in_coral'                        # the car, all of it
EIGHTH = 9 * np.pi / 8                    # columns a wheel of nine rolls in an eighth of a turn


# ---- what happens, pose by pose (32 poses). DOWN: rows the car is let down
DOWN = {0: 0, 29: 1, 30: 0}
#        the fourth wheel: column and row of its middle, 1 when it wobbles
WHEEL = {0: (12, 45, 0), 3: (14, 48, 1), 4: (15, 58, 0), 5: (18, 55.5, 0), 6: (21.5, 58, 0), 7: (25, 58, 0), 8: (28.5, 58, 0), 9: (32, 58, 0), 10: (35.5, 58, 0), 11: (38.5, 58, 0),
         12: (41.5, 58, 0), 13: (44, 58, 0), 14: (45, 58, 1), 15: (46, 58, 0), 18: (45, 58, 0), 19: (42.5, 58, 0), 20: (39.5, 58, 0), 21: (36.5, 58, 0), 22: (33.5, 58, 0), 23: (30.5, 58, 0),
         24: (27.5, 58, 0), 25: (24.5, 58, 0), 26: (21, 58, 0), 27: (16, 55, 0), 28: (13, 45, 0), 29: (17, 47, 0), 31: (12, 45, 0)}
ON = {'beard': {0: 1, 30: 0}, 'bald': {0: 0, 1: 1, 31: 0}, 'young': {0: 0, 2: 1}}
DOES = {'loser': {0: 'hold', 3: 'slip', 4: 'lost', 27: 'catch', 28: 'hold', 29: 'set', 31: 'hold'}, 'beard': {0: 'set', 1: 'rest', 4: 'freeze', 28: 'rest', 29: 'set', 30: 'hold'},
        'bald': {0: 'hold', 1: 'set', 31: 'hold'}, 'young': {0: 'hold', 2: 'set', 4: 'freeze', 28: 'set'}}
#        which way each head looks: 1 right, -1 left; one after another as the wheel goes by, and back
LOOK = {'loser': {0: 1}, 'beard': {0: -1, 8: 1, 25: -1}, 'bald': {0: 1, 4: -1, 12: 1, 20: -1, 30: 1}, 'young': {0: -1, 14: 1, 19: -1}}
CHILD = {0: 'lick', 6: 'stand', 9: 'lick', 13: 'ready', 14: 'stop', 18: 'push', 20: 'stand', 24: 'lick', 27: 'stand'}

SKY = {False: ((0, 0), (12, .2), (25, .9), (28, 3.4), (30, 6.6)), True: ((0, 0), (7, .6), (13, 2.0), (18, 4.0), (24, 6.4))}
#        the trees far behind the wall in the art version: height over the wall at every fourth column
WOOD = (3, 4, 3, 2, 2, 3, 5, 5, 4, 2, 1, 2, 3, 3, 2, 3, 4)
CLOUDS = ((5, 14, 27, .8), (6, 6, 34, 1.2), (7, 11, 22, .6), (11, 41, 57, 1.0), (12, 33, 63, 1.4), (13, 46, 61, .6), (17, 0, 14, 1.0), (18, 0, 24, .8))


def ground(T, p, art):
    """Evening sky, the plain wall along the lane, and the concrete in the last sun, which comes from the left."""
    u = UP[art]
    T.put(YY >= 0, 'in_goldevening', whole(np.interp(YY, *zip(*SKY[art])), 4))
    top = 31 - u
    if art:
        for y, x0, x1, by in CLOUDS:
            T.lift((YY == y) & (XX >= x0) & (XX <= x1), by)
        tall = np.round(np.interp(XX, np.arange(len(WOOD)) * 4, WOOD) + 1.2 * vn(XX / 1.5, 0 * XX, 1.0, 4) - .6)
        T.put(YY >= top - tall, 'in_livewoods', whole(2.0 + 1.6 * (vn(XX / 2.2, YY / 1.4, 1.0, 8) > .55), 2))
    T.put(YY >= top, 'in_concrete', whole(np.interp(XX, (0, 30, 63), (4.8, 4.2, 3.6)), 2))
    T.put(YY == top, 'in_concrete', 7.6)
    T.put((YY > top + 1) & (XX % 21 == 12), 'in_concrete', 3.2)
    foot = 42 - u
    T.put(YY >= foot, 'in_concrete', whole(np.interp(YY, (foot, foot + 8, 63), (5.2, 6.0, 5.4)), 4))
    T.put(YY == foot, 'in_concrete', 2.8)
    T.put(YY == 53 - u, 'in_concrete', 4.6)
    if art:
        T.put(YY == 61, 'in_concrete', 4.6)


def shade(T, x0, x1, y):
    """A long evening shadow on the concrete, to the right of what throws it."""
    T.lift(box(x0, y, x1, y) & (T.name == T.index('in_concrete')), -1.6)


def disc(cx, cy, a, b):
    return ((XX - cx) / a) ** 2 + ((YY - cy) / b) ** 2 <= 1


def wheel(T, cx, cy, wobble=0, turn=0.0, size=4.6, far=0.0):
    """A fat black wheel with a paler rim and one light mark that goes round with it; when it wobbles it is a pixel narrower on each side."""
    cx, cy = np.floor(cx + .5), np.floor(cy + .5)
    wide = size - wobble
    tyre = disc(cx, cy, wide, size)
    T.put(tyre, 'in_steel', .3 + far)
    T.put(tyre & (YY < cy) & (XX < cx) & ~disc(cx + 1, cy + 1, wide, size), 'in_steel', 2.4 + far)
    T.put(disc(cx, cy, 2.4 - .8 * wobble, 2.4), 'in_steel', 6.0 - far)
    T.dot(cx, cy, 'in_steel', 3.0)
    a = turn * np.pi / 4 - np.pi / 2
    T.dot(cx + 2.4 * np.cos(a) * wide / size, cy + 2.4 * np.sin(a), 'in_cloth_yellow', 7.4)


def hub(T, cx, cy, far=0.0):
    """The end of an axle that has no wheel."""
    T.put(disc(cx, cy, 2.3, 2.3), 'in_steel', 2.6 + far)
    T.put(box(cx - 1, cy - 1, cx, cy), 'in_steel', 6.4 - far)


def car(T, p, art):
    d = at_pose(DOWN, p) - UP[art]
    x = XX
    top = np.round(np.interp(x, (8, 15, 22, 28, 33, 34, 36, 40, 45, 48), (46.4, 45.4, 44, 43, 43, 40, 40, 42, 44, 44.6))) + d
    low = np.round(np.interp(x, (8, 14, 24, 47), (47.6, 48.4, 49.4, 49.4))) + d
    on = (x >= 8) & (x <= 47) & (YY >= top) & (YY <= low)
    T.put(on, PAINT, 4.2)
    T.put(on & (YY == top), PAINT, 6.0)
    T.put(on & (YY == low), PAINT, 2.4)
    # the side pod with its dark mouth, the empty cockpit behind a low screen
    T.put(on & (x >= 28) & (x <= 40) & (YY == 46 + d), PAINT, 5.4)
    T.put(on & (x >= 26) & (x <= 27) & (YY >= 46 + d) & (YY <= 48 + d), PAINT, 1.4)
    T.put((x >= 30) & (x <= 33) & (YY == 43 + d), 'in_steel', .6)
    T.put((x >= 28) & (x <= 29) & (YY == 42 + d), 'in_steel', 7.0)
    # wings, low and plain; the arms of the front axle
    T.put((x >= 7) & (x <= 12) & (YY == 49 + d), PAINT, 3.4)
    T.put((x >= 45) & (x <= 48) & (YY == 43 + d), PAINT, 6.0)
    T.put((x == 48) & (YY >= 44 + d) & (YY <= 46 + d), PAINT, 3.4)
    if not at_pose(DOWN, p):                                                   # it stands on two short jacks
        for a in (23, 34):
            T.put((x >= a) & (x <= a + 1) & (YY >= 50 + d) & (YY <= 52 + d), 'in_steel', 5.0)
            T.put((x >= a - 1) & (x <= a + 2) & (YY == 52 + d), 'in_steel', 3.0)


# ---- people. Heads in profile, facing right; two arms each, of two bones of one length
def tones(skin, s, hair, h):
    return {'h': (hair, h), 'H': (hair, h + 1.2), 's': (skin, s), 'e': ('in_hair', 0.0), 'm': (skin, s - 1.2), 'n': (skin, s - .5), 't': ('in_petrol', 6.0), 'b': ('in_hair', 3.2)}


WHO = {'loser': (tones('in_skinlight', 5.4, 'in_ginger', 4.0), 2.9), 'beard': (tones('in_skinolive', 5.0, 'in_hair', .8), 2.7),
       'bald': (tones('in_skincoffee', 4.7, 'in_hair', .4), 2.7), 'young': (tones('in_skinwheat', 5.6, 'in_hair', .8), 2.7), 'child': (tones('in_skinlight', 5.4, 'in_straw', 4.6), 2.0)}
HEAD = {'loser': ['..Hhhh.', '.hhhhss', 'hthhses', 'h.hhsssn', 'h..ssm.', '...ss..'],
        'beard': ['.hhhh.', 'hhhhss', 'hhsses', '.nbsss', '..bbmb', '..bbb.'],
        'freeze': ['.hhhh.', '.hhhh.', '.hssh.', '.ssesn', '.sbbs.', '..bb..'],
        'bald': ['..sss..', '.sssss.', '.snses.', '.ssssss', '.sssss.', '.ssssm.', '..ssss.', '..nn...'],
        'young': ['.hhhh.', 'hhhhhh', 'hhhses', 'hhhsss', '..ssm.', '..ss..'],
        'child': ['.hHhH.', 'HhhhhH', 'hhhses', '.hhsss', '..ssm.']}


def joint(a, c, bone, way):
    """The elbow between shoulder a and hand c; of the two places it can be, the one farther to the left ('l'), to the right ('r') or down ('d')."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = np.hypot(dx, dy)
    if not .5 < d <= 2 * bone:
        raise ValueError(f'hand out of reach: {a} {c} is {d:.2f}, the arm {2 * bone:.2f}')
    k = np.sqrt(bone ** 2 - d * d / 4) / d
    two = [((a[0] + c[0]) / 2 - dy * k * i, (a[1] + c[1]) / 2 + dx * k * i) for i in (1, -1)]
    return max(two, key={'l': lambda e: -e[0], 'r': lambda e: e[0], 'd': lambda e: e[1]}[way])


def arm(T, who, a, c, way, hand=1, far=False):
    """A sleeve to the wrist (the child's ends at the elbow) and a hand two pixels wide, whose fingers point right (1) or left (-1)."""
    skin, bone = WHO[who][0]['s'], WHO[who][1]
    e = joint(a, c, bone, way)
    cloth = ('in_petrol', 2.2 if far else 5.2)
    for q, r, tone in ((a, e, cloth if who != 'child' else ('in_cloth_green', 6.4)), (e, c, cloth if who != 'child' else skin)):
        for t in np.linspace(0, 1, 9):
            T.dot(np.floor(q[0] + (r[0] - q[0]) * t), np.floor(q[1] + (r[1] - q[1]) * t), *tone)
    for k in (0, hand):
        T.dot(np.floor(c[0]) + k, np.floor(c[1]), skin[0], skin[1] - (.8 if far else 0))


def torso(T, x, top, w, h, legs=0):
    """Overalls, lit from the left; legs parted, the far one darker."""
    T.put(box(x, top, x + w - 1, top + h - 1), 'in_petrol', 3.4)
    T.put(box(x, top, x + w - 1, top), 'in_petrol', 4.2)
    T.put(box(x + w - 1, top + 1, x + w - 1, top + h - 1), 'in_petrol', 2.4)
    if legs:
        y = top + h
        T.put(box(x, y, x + 1, y + legs - 1), 'in_petrol', 3.2)
        T.put(box(x + w - 2, y, x + w - 1, y + legs - 1), 'in_petrol', 2.0)
        T.put(box(x, y + legs, x + 1, y + legs), 'in_hair', 1.4)
        T.put(box(x + w - 2, y + legs, x + w, y + legs), 'in_hair', .8)


def beard(T, p, art, front):
    s, y, x = at_pose(DOES['beard'], p), 33 - UP[art], 24
    if not front:
        torso(T, x, y + 6, 6, 8)
        T.sprite(HEAD['freeze' if s == 'freeze' else 'beard'], x, y + 5, WHO['beard'][0], flip=at_pose(LOOK['beard'], p) == -1)
        return
    a, b = (x + .5, y + 7.5), (x + 5.5, y + 7.5)
    if s == 'freeze':                                                          # both hands on the hair, the elbows out
        arm(T, 'beard', (x + .1, y + 5.2), (x + .4, y + .5), 'l', 1)
        arm(T, 'beard', (x + 5.9, y + 5.2), (x + 5.6, y + .5), 'r', -1)
    elif s == 'rest':
        arm(T, 'beard', a, (x - 3.5, y + 6.5), 'd', 1)
        arm(T, 'beard', b, (x + 4.5, y + 9.5), 'r', -1)
    else:
        up = 0 if s == 'set' else -2
        arm(T, 'beard', a, (x - 3.5, y + 6.5 + up), 'd', -1)
        arm(T, 'beard', b, (x + 1.5, y + 10.5 + up), 'r', -1)


def bald(T, p, art, front):
    s, y, x = at_pose(DOES['bald'], p), 34 - UP[art], 37
    far = {'hold': (x + 8.2, y + 2.6), 'set': (x + 8.5, y + 4.4)}[s]
    if not front:
        torso(T, x - 1, y + 6, 8, 6)
        T.sprite(HEAD['bald'], x, y + 6, WHO['bald'][0], flip=at_pose(LOOK['bald'], p) == -1)
        arm(T, 'bald', (x + 6.5, y + 7.5), far, 'r', 1)                         # this arm reaches round behind the wheel
        return
    for k in (0, 1):
        T.dot(np.floor(far[0]) + k, np.floor(far[1]), *WHO['bald'][0]['s'])
    arm(T, 'bald', (x + 1.2, y + 6.6), (x + 6.0, y + 7.6), 'd', 1)               # both hands stay on his wheel: his is on


KNEEL = ['.TTTT...', '.TTTTT..', '.TTTTT..', 'LLLTTT..', 'L..LLLL.', 'L...LLLb', 'bb......']


def young(T, p, art, front):
    """She kneels on one knee, the other up before her."""
    s, y, x = at_pose(DOES['young'], p), 38 - UP[art], 48
    if not front:
        T.sprite(KNEEL, x, y + 12, {'T': ('in_petrol', 3.4), 'L': ('in_petrol', 2.2), 'b': ('in_hair', 1.4)})
        T.put(box(x + 1, y + 6, x + 4, y + 6), 'in_petrol', 4.2)
        arm(T, 'young', (x + 2.2, y + 7.0), (x - 2.6, y + 6.4), 'd', -1, True)
        T.sprite(HEAD['young'], x + 1, y + 5, WHO['young'][0], flip=at_pose(LOOK['young'], p) == -1)
        return
    arm(T, 'young', (x + 3.5, y + 7.5), (x - 1.1, y + (8.5 if s == 'freeze' else 9.5)), 'd', -1)


def crouch(T, x, top):
    """The same overalls and legs as torso() with four rows of leg, two rows lower: the chest forward, the seat back, the knees two columns ahead of the shoes, which stay where they stood."""
    for j, by in enumerate((2, 2, 1, 0, -1, -1)):
        y = top + j
        T.put(box(x + by, y, x + by + 4, y), 'in_petrol', 4.2 if j == 0 else 3.4)
        T.put(box(x + by + 4, y, x + by + 4, y), 'in_petrol', 4.2 if j == 0 else 2.4)
    y = top + 6
    for x0, hip, thigh, shoe in ((x + 3, 0, 2.0, .8), (x, -1, 3.2, 1.4)):
        T.put(box(x0 + hip + 1, y - 1, x0 + 3, y - 1), 'in_petrol', thigh)       # the thigh runs forward to the knee
        T.put(box(x0 + 2, y, x0 + 3, y), 'in_petrol', thigh)
        T.put(box(x0 + 1, y + 1, x0 + 2, y + 1), 'in_petrol', thigh)
        T.put(box(x0, y + 2, x0 + (2 if x0 > x else 1), y + 2), 'in_hair', shoe)


def loser(T, p, art, front):
    s, x = at_pose(DOES['loser'], p), 1
    y = 38 - UP[art] + (2 if s == 'catch' else 0)
    lean = 2 if s == 'catch' else 1 if s in ('slip', 'set') else 0
    a, b = (x + 3.5 + lean, y + 7.5), (x + 4.5 + lean, y + (6.6 if s == 'lost' else 7.2))
    far, near = {'hold': ((x + 9.2, y + 4.2), (x + 7.5, y + 10.5)), 'slip': ((x + 9.5, y + 4.5), (x + 8.9, y + 7.0)), 'lost': ((x + 8.9, y + 2.95), (x + 8.0, y + 5.6)),
                 'catch': ((x + 9.9, y + 10.0), (x + 9.2, y + 11.6)), 'set': ((x + 10.6, y + 5.0), (x + 9.8, y + 6.8))}[s]
    if not front:
        if s == 'catch':
            crouch(T, x + 1, y + 6)
        else:
            torso(T, x + 1, y + 6, 5, 6, 4)
        if lean == 1:
            T.put(box(x + 2, y + 6, x + 6, y + 9), 'in_petrol', 3.4)
        arm(T, 'loser', b, far, 'd', 1, True)
        T.sprite(HEAD['loser'], x - 1 + lean, y + 5, WHO['loser'][0])
    else:
        arm(T, 'loser', a, near, 'd', 1)


# ---- the child, twelve rows, beside the end post of the fence
def child(T, p, art):
    s, x, y = at_pose(CHILD, p), 54, 51 - UP[art]
    skin = WHO['child'][0]['s']
    G = 'in_cloth_green'
    T.put(box(x + 1, y + 5, x + 4, y + 7), G, 4.2)
    T.put(box(x + 4, y + 5, x + 4, y + 7), G, 3.0)
    T.put(box(x + 1, y + 8, x + 4, y + 8), 'in_denim', 3.0)
    T.put(box(x + 3, y + 9, x + 3, y + 10), skin[0], skin[1] - 1)
    T.put(box(x + 2, y + 11, x + 3, y + 11), 'in_coral', 2.6)
    shoe = ('in_coral', 4.0)
    if s in ('stop', 'ready', 'push'):                                         # the knee bent, the sole on the wheel
        fy = {'ready': 1, 'stop': 0, 'push': 0}[s]
        for a, b in ((1, 8), (0, 7), (-1, 7), (-2, 8 + fy)) if s != 'push' else ((1, 8), (0, 8), (-1, 8), (-2, 8), (-3, 8)):
            T.dot(x + a, y + b, *(skin if a < 0 else ('in_denim', 3.6)))
        T.put(box(x - 3 - (s == 'push'), y + 7 + fy, x - 3 - (s == 'push'), y + 9 + fy), *shoe)
    else:
        T.put(box(x + 1, y + 9, x + 1, y + 10), *skin)
        T.put(box(x, y + 11, x + 1, y + 11), *shoe)
    T.sprite(HEAD['child'], x, y + 4, WHO['child'][0], flip=True)
    # the ice lolly
    ly = y + 4 if s == 'stand' else y + 3
    T.put(box(x - 3, ly - 2, x - 2, ly), 'in_peony', 4.0)
    T.put(box(x - 3, ly - 2, x - 3, ly - 1), 'in_peony', 6.0)
    T.dot(x - 2, ly + 1, 'in_straw', 7.4)
    arm(T, 'child', (x + 1.5, y + 5.5), (x - 1.5, ly + 2.5), 'd', -1)


def fence(T, art):
    """The end of a low fence, on the child's own ground; its boards run out of the picture."""
    u = UP[art]
    for r in (57, 60):
        T.put(box(62, r - u, 63, r - u), 'in_paint_cream', 5.0)
        T.put(box(62, r + 1 - u, 63, r + 1 - u), 'in_paint_cream', 2.2)
    T.put(box(60, 56 - u, 60, 62 - u), 'in_paint_cream', 6.2)
    T.put(box(61, 56 - u, 61, 62 - u), 'in_paint_cream', 3.4)


def scene(p, art):
    p = p % BEATS
    T = Tones()
    u = UP[art]
    ground(T, p, art)
    fence(T, art)
    for x0, x1, y in ((12, 50, 50), (15, 54, 51), (20, 55, 52), (6, 20, 54), (49, 57, 51), (56, 63, 62), (56, 63, 63)):
        shade(T, x0, x1, y - u)
    crew = {'beard': beard, 'bald': bald}
    for who in crew:
        crew[who](T, p, art, False)
    for who, (cx, cy) in FAR.items():
        if at_pose(ON[who], p):
            wheel(T, cx, cy - u, size=4.3, far=.5)
        else:
            hub(T, cx, cy - u, .8)
    car(T, p, art)
    for who, (cx, cy) in FAR.items():
        if not at_pose(ON[who], p):
            wheel(T, cx + (who == 'beard'), cy - 2 - u, size=4.3, far=.5)
        crew[who](T, p, art, True)
    d = at_pose(DOWN, p)
    young(T, p, art, False)
    if at_pose(ON['young'], p):
        wheel(T, REAR[0], REAR[1] + d - u)
    else:
        hub(T, REAR[0], REAR[1] - u)
        wheel(T, REAR[0] + 3, REAR[1] + 1 - u)
    young(T, p, art, True)
    cx, cy, wobble = at_pose(WHEEL, p)
    loser(T, p, art, False)
    if cy > 54:
        shade(T, round(cx) - 2, round(cx) + 8, 62 - u)
    if (cx, cy) != FRONT:
        hub(T, FRONT[0], FRONT[1] - u)
    wheel(T, cx, cy + (d if (cx, cy) == FRONT else 0) - u, wobble, 0 if cy < 50 else (cx - 15) / EIGHTH)
    loser(T, p, art, True)
    child(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'the fourth wheel')


if __name__ == '__main__':
    skies = {'the evening sky': [(y, pk.shade('in_goldevening', s)) for y, s in ((0, 0), (12, .2), (24, .9))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
