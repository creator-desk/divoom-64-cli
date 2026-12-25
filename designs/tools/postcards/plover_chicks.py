"""plover-chicks: three plover chicks run off over the wet sand, their parent peeps once, and then it stands there with eight legs; one of the Delaware series, held for the week of 28 May 2029, on a 64x64 LED panel.

The picture. A high clear morning on the closed beach at the Point of Cape Henlopen. From the back to the front: blue sky, pale over the horizon, the sea in long level swells, one line of surf, bright dry sand with a low dune and beach grass, a slack rope on short posts, and in front a wide sheet of wet grey-beige sand with the sky in it in a few flat strips and the last of a wave along its edge. On the wet sand stands a piping plover, the colour of the dry sand, with one black neck band, a black bar over the brow, a stubby orange bill with a black tip and orange legs. Round it run three chicks, white balls under a sandy cap on long thin legs, pale blue-grey on the side away from the sun. Far off behind the rope a birdwatcher, a young woman with a black ponytail and a sand-green jacket, bends to a telescope on three legs.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Each chick has its own way of running. One sprints straight to the left edge, stands, and sprints back. One goes down to the foam and comes up again in front of it. One wanders off to the right in a curve with stops. The parent looks after the first over its shoulder, then after the others, and in frames 12 to 14 it opens its bill once. The chicks stop where they are, turn round, and come running from both sides. At the first one that slips in under the wings the parent rises by a row, and with each it grows a little wider and fuller: four legs, six, eight. The hem of the wings and the breast hangs a row lower at both sides, like a skirt, and is open over the parent's own legs; all eight stand on the same ground. From frame 24 to frame 35 the eight legs stand quite still. Behind the rope the watcher lowers the telescope, lifts her head and laughs with shaking shoulders, one hand on the telescope and the other hanging at her side.

How the loop closes. A white ball comes out at the back and is off to the left, the next one leaves in front, then the last; the watcher bends to her telescope, and everything begins again. The foam runs in once and out once.

The face. The light text pair stands on the deep sky, which turns pale only below the date. The horizon lies thirteen rows lower than in the art version and the sky has no cloud; the birds, their ways and the watcher are the same. Nothing at columns 10 to 54 above row 28 ever changes.

Facts, each from a page that was read. Delaware Department of Natural Resources and Environmental Control: the Point is closed from the first of March, the ocean side until the first of September and the bay side until the first of October; the dunes lie behind low fencing; the first nest of 2016 at the Point was announced as hatched on 31 May; the parents do not feed the chicks, which look for small animals between the tide lines while the adults keep watch. Partnership for the Delaware Estuary: an adult is about 17 cm long, sand-coloured above and white below, with a black bar on the forehead and a single black breast band, and the chicks look like tiny cotton balls on toothpicks and walk and feed themselves within hours. Connecticut Department of Energy and Environmental Protection: the bill is orange with a black tip, the feet are orange, and of the call often only the peep is heard. Audubon: 15 to 18 cm; both parents brood the young in cool weather; people should stay at least 50 m from shorebird chicks. Tern and Plover Conservation Partnership at the University of Nebraska: chicks are white below and buff and grey above, with a black bill and pale orange legs.

Sizes. In front about 84 px to the metre: the plover is 15 columns from tail to bill, which is its 17 to 18 cm, and 14 rows high; with the wings open and sunk it is 15 columns wide without the bill. A chick's ball is 5 columns, 6 cm at that scale; no page gave its length. The watcher is 10 rows for 1.65 m, about a fourteenth of the birds' scale: she would stand some 50 m away when the birds are 3 or 4 m from the eye.

Where it departs from them. A person that far off would stand much nearer to the horizon; she stands lower so that sand and rope lie round her. The chicks' legs are pale orange in life; here they are dark brown, so that they can be told from the parent's and counted. The parent's legs have no feet, and it stands a little too upright. A brood is often four; the plan has three. Chicks slip in under a parent that crouches, and are seldom all in one row. The rope stands for the park's low plastic fencing.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'plover-chicks'
FRAMES, SPEED = 48, 200
META = {"title": "Cotton Balls", "category": "nature",
        "description": "A wide morning beach at the Point of Cape Henlopen, Delaware, closed to walkers while the plovers raise their young. Three piping plover chicks, cotton balls on long legs, run off in three directions. The parent peeps once. All three come running and slip in underneath, until one small bird stands there with eight legs. Far off behind the rope a birdwatcher looks up from the telescope and laughs. "
                       "#delaware #pipingplover #birds #beach #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'dl_wetshore': pk.make_ramp(['#3E3642', '#786A70', '#9F9087', '#C8B8A8', '#E4D6C2', '#FFF6E4']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'dl_bridgeboards': pk.make_ramp(['#221E20', '#484040', '#746A60', '#A0968A', '#CCC4B4', '#F4F0E2']),
    'dl_fountainnoon': pk.make_ramp(['#0A3C94', '#1A5EC0', '#4488DC', '#88B8EE', '#CCE2F8', '#FAFEFF']),
    'dl_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'dl_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'dl_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'dl_duneoats': pk.make_ramp(['#2E3E30', '#566634', '#889044', '#BCB864', '#E6DC9C', '#FBF8DA']),
    'dl_kitepaper': pk.make_ramp(['#6A5048', '#A48264', '#D6B888', '#F2DEB2', '#FDF2D8', '#FFFEF6']),
    'dl_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'dl_driftsand': pk.make_ramp(['#443E68', '#7A6A86', '#B49A94', '#DEC2A0', '#F8E2B8', '#FFF8E2']),
    'dl_foam': pk.make_ramp(['#4C6080', '#7C92AA', '#ACBCC8', '#D2DADA', '#ECEEE8', '#FEFCF4']),
    'dl_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'dl_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'dl_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'dl_shoreice': pk.make_ramp(['#3A5478', '#6480A4', '#93AECA', '#BFD2DE', '#EAE4E0', '#FFF2DC']),
})
# drawn in quarter steps
FINE = ('dl_fountainnoon', 'dl_foam', 'dl_shoreice', 'dl_kitepaper')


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


# ---- the plan, face and art: the horizon, the surf far off, the first row of wet sand, the watcher's feet, the row the parent stands on
HORIZON = {False: 29, True: 16}
SURF = {False: 37, True: 28}
WET = {False: 45, True: 38}
HER_FEET = {False: 40, True: 32}
FEET = {False: 58, True: 57}
SKY = {False: ((0, 0), (12, 0), (23, .2), (24, .75), (25, 1.75), (26, 2.75), (27, 3.75), (28, 5)), True: ((0, 0), (6, .5), (10, 1.5), (11, 3.25), (15, 5.25))}


def sky(T, art):
    T.put(YY < HORIZON[art], 'dl_fountainnoon', whole(np.interp(YY, *zip(*SKY[art])), 4))
    if art:
        for y, x0, x1, by in CLOUD:
            T.lift((YY == y) & (XX >= x0) & (XX <= x1), by)


#       thin high cloud: row, first and last column, steps lighter
CLOUD = ((5, 6, 21, 1.5), (6, 10, 29, .75), (9, 40, 58, 1.5), (10, 36, 52, .75), (12, 4, 15, 1.0), (13, 24, 46, 1.0))


def sea(T, p, art):
    h, s = HORIZON[art], SURF[art]
    T.put((YY >= h) & (YY <= s), 'dl_fencewhite', whole(np.interp((YY - h) / (s - h), (0, .3, 1), (1.0, 1.5, 2.1) if art else (1.2, 2.0, 2.7)), 4))
    # long level swells, a little lighter; they stay where they are
    for i in range(12):
        y, x, n = h + 1 + (i * 7) % (s - h - 2), int(_hash(i, 1, 3) * 60), 4 + int(_hash(i, 2, 3) * 9)
        T.lift((YY == y) & ((XX - x) % N < n), .75 if i % 3 else -.5)
    T.put((YY == s) | ((YY == s - 1) & (vn(XX / 7.0, YY * 0, 1.0, 5) > .45)), 'dl_foam', 6.25)


def beach(T, p, art):
    s, w = SURF[art], WET[art]
    T.put(YY > s, 'dl_kitepaper', 3.75 if art else 5.0)
    T.put(YY == s + 1, 'dl_kitepaper', 3.8)
    for i in range(14):                                                  # ripples of the wind in the dry sand
        y, x, n = s + 2 + (i * 5) % max(1, w - s - 2), _hash(i, 2, 9) * N, 3 + int(_hash(i, 3, 9) * 6)
        if not 0 < y - HER_FEET[art] < 5:                                # none behind the rope's posts, where it would make a cross of them
            T.put((YY == y) & ((XX - x) % N < n), 'dl_kitepaper', 3.25 if i % 2 else 5.0)
    # the wet sand: grey-beige with a hint of violet, its upper edge in one long bend, and near the foam the sky in it in a few flat strips
    edge = w - np.round(1.6 * np.sin((XX - 6) / 15.0))
    T.put(YY >= edge, 'dl_wetshore', 4.0 - .5 * (vn(XX / 9.0, YY / 1.4, 1.0, 6) > .6))
    T.put(YY == edge, 'dl_kitepaper', 3.4)
    for dy, x0, x1 in SHINE:
        T.put((YY == FEET[art] + dy) & (XX >= x0) & (XX <= x1), 'dl_shoreice', 5.75)


#       the sky on the wet sand: rows below the parent's ground, first and last column
SHINE = ((1, 6, 15), (2, 12, 23), (2, 44, 58), (3, 24, 37), (4, 32, 47))


def dune(T, art):
    """A low dune with beach grass at the left, behind the rope, and what the last high tide left along the wet sand."""
    y = HER_FEET[art] + 1 - np.round(5.4 * np.cos(np.clip((XX + 2) / 24.0, 0, np.pi / 2)))
    on = (YY >= y) & (YY <= HER_FEET[art]) & (XX < 32)
    T.put(on, 'dl_kitepaper', whole(3.4 + .3 * (YY - y), 2))
    T.put(on & (YY == y), 'dl_kitepaper', 5.8)
    for x, blades in GRASS:
        for dx, n, lean in blades:
            for j in range(n):
                T.dot(x + dx + (lean if j >= n - 1 else 0), y[0, x] - j, 'dl_duneoats', 5.0 if j == n - 1 else 4.0 if dx % 2 else 2.8)
    for x, w in WRACK:
        e = WET[art] - round(1.6 * float(np.sin((x - 6) / 15.0))) + 1
        T.put((YY == e) & (XX >= x) & (XX < x + w), 'dl_duneoats', 1.6)


#       tufts of beach grass: column, and each blade's column in it, height and lean
GRASS = ((2, ((-1, 4, -1), (0, 5, 0), (1, 3, 1), (2, 5, 1))), (9, ((0, 3, -1), (1, 5, 0), (2, 4, 1))), (17, ((0, 3, -1), (1, 4, 1))), (22, ((0, 2, 0), (1, 3, 1))))
#       dark dry weed along the tide line: first column, length
WRACK = ((2, 3), (7, 1), (17, 2), (22, 4), (43, 2), (47, 1), (51, 2))


def foam(T, p, art):
    """The last thin sheet of a wave in front, in long flat arcs."""
    y = np.round(at_pose(TIDE, p) + 1.7 * np.cos((XX - 40) / 17.0))
    T.put(YY > y, 'dl_shoreice', whole(3.6 + .5 * (vn(XX / 8.0, YY, 1.0, 11) > .55), 2))
    T.put(YY == y, 'dl_foam', 5.75)


#       row of the foam's edge, pose by pose: in slowly, out more slowly
TIDE = {0: 62, 3: 61, 5: 60, 8: 61, 11: 62}


def rope(T, art):
    """The closed part: short posts and one slack line tied to their tops, low, this side of the watcher."""
    y = HER_FEET[art] + 1
    for x in range(-9, N + 17, 17):
        for i in range(1, 17):
            T.dot(x + i, y + (i in range(4, 14)), 'dl_kitepaper', 2.4)
        for j in range(4):
            T.dot(x, y + j, 'dl_bridgeboards', 7.6 if j == 0 else 3.4)


# ---- the watcher far off, looking left. Drawn whole and small: h hair, s skin, e the eye, E the same shut, j jacket, t trousers, b boots
HER = {'h': ('dl_hair', .8), 'H': ('dl_hair', 2.0), 's': ('dl_skinwheat', 5.0), 'e': ('dl_hair', .8), 'E': ('dl_hair', 5.7), 'j': ('dl_mosswool', 5.0), 'J': ('dl_mosswool', 3.8), 't': ('dl_denim', 2.4), 'T': ('dl_denim', 1.6), 'b': ('dl_hair', 2.4), 'g': ('dl_steel', 1.8), 'G': ('dl_steel', 3.4), 'q': ('dl_bridgeboards', 4.0)}
HER_HEAD = {'level': ['..hhhh..', '.sshhhH.', '.esshhH.', 'sssh..H.', '.ssjjj..'], 'back': ['...hhhh.', '..sshhhH', '..sEshhH', '.ssssh.H', '..ssjj..']}
TRUNK = ['jjjj', 'jjjj']
STANCE = ['tttt', 't.TT', 'b.bb']
#       the telescope on its three legs: at her eye, and lowered
SCOPE = {'up': ['....gq', '..ggg.', 'GGgg..', 'GG.q..', '...q..', '..qq..', '..q.q.', '.q..q.'], 'down': ['....q.', '...gg.', '..ggg.', '.GGg..', '.Gqq..', '..q.q.', '.q..q.']}
BONE = 1.6


def joint(a, c, side):
    """The elbow between shoulder a and hand c, both bones of one length."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * BONE + .01:
        raise ValueError(f'a hand out of reach: {d:.2f} of {2 * BONE:.2f}')
    h = np.sqrt(max(0, BONE * BONE - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / max(d, .01) * h, (a[1] + c[1]) / 2 + dx / max(d, .01) * h


def arm(T, a, c, side, sleeve):
    e = joint(a, c, side)
    for u, v in ((a, e), (e, c)):
        for i in range(5):
            T.dot(u[0] + (v[0] - u[0]) * i / 4, u[1] + (v[1] - u[1]) * i / 4, *HER[sleeve])
    T.dot(c[0], c[1], *HER['s'])


def watcher(T, p, art):
    """She stands behind the rope; the far hand stays on the telescope, the near one hangs down her back and goes with the shoulders."""
    pose, bob = at_pose(LAUGH, p)
    x, foot = HER_X[art], HER_FEET[art]
    top = foot - 9 + bob
    T.sprite(SCOPE['up' if pose == 'level' else 'down'], x - 7, foot, HER)
    T.sprite(STANCE, x, foot, HER)
    T.sprite(TRUNK, x, foot - 3 + bob, HER)
    T.sprite(STANCE[:1], x, foot - 2, HER)
    T.sprite(HER_HEAD[pose], x - 2, top + 4, HER)
    arm(T, (x, top + 5), (x - 2.6, top + 4) if pose == 'level' else (x - 3, foot - 3), -1, 'J')
    arm(T, (x + 3, top + 4.8), (x + (3.2 if pose == 'level' else 4), top + 7.4), -1, 'J')


HER_X = {False: 53, True: 53}
#       pose: (head, rows the shoulders have dropped)
LAUGH = {0: ('level', 0), 21: ('back', 0), 22: ('back', 1), 23: ('back', 0), 24: ('back', 1), 25: ('back', 0), 26: ('back', 1), 27: ('back', 0), 30: ('level', 0)}


# ---- the birds, drawn by hand, looking right. Column 6 is the parent's first leg, column 8 the second, in every drawing
P_INK = {'S': ('dl_driftsand', 7.4), 's': ('dl_driftsand', 6.0), 'd': ('dl_driftsand', 4.6), 'D': ('dl_driftsand', 4.0), 'w': ('dl_foam', 9.4), 'v': ('dl_fencewhite', 4.5), 'k': ('dl_hair', .8), 'K': ('dl_hair', 2.4), 'e': ('dl_hair', 0),
         'o': ('dl_tangerine', 5.0), 'b': ('dl_hair', .8), 'O': ('dl_tangerine', 5.8), 'l': ('dl_hair', 3.0)}
C_INK = {'t': ('dl_driftsand', 7.0), 'c': ('dl_driftsand', 5.0), 'w': ('dl_foam', 9.6), 'v': ('dl_fencewhite', 4.0), 'e': ('dl_hair', 0), 'b': ('dl_hair', 1.4), 'l': ('dl_hair', 3.0)}
HEAD = {'on': ['.SSSS...', 'SSSSKK..', 'Ssssww..', 'Ssewwwob', '.wwww...'],
        'peep': ['.SSSS...', 'SSSSKK..', 'Sssswwob', 'SsewwwO.', '.wwww.ob', '.wwww...']}
#       the body without its legs, by how many legs are under it: the wings open and sink like a skirt
BODY = {2: ['...SSSSkkkkk...', '.SSsssssdkwv...', 'Sssssssddwwwv..', '.dsssdddwwwv...', '..dDdwwwwvv....', '...vwwwwvv.....'],
        4: ['...SSSSkkkkk...', '.SSsssssdkwv...', 'SSssssssddwwv..', 'ssssssssddwwwv.', '.dsdsdsdddwwwv.', '..vddvddvwwvv..'],
        6: ['...SSSSkkkkk...', '.SSsssssdkwwv..', 'SSssssssssdwwv.', 'Sssssssssddwwwv', 'ssssssdsdddwwwv', '.sdsdsdsdddwwwv', 'ddvddvwddvwwwvv'],
        8: ['...SSSSkkkkk...', '.SSSsssssdkwv..', 'SSsssssssssdwv.', 'Sssssssssssdwwv', 'ssssssssdsddwwv', 'sdsdsdsdsddwwwv', 'ddvddvwddvwwwvv']}
#       the hem that hangs a row lower at both sides, open over the parent's own legs
HEM = {4: '...dv.....vv...', 6: 'dvddv.....vwvvv', 8: 'dvddv.....vwvvv'}
CHICK = {'apart': ['.ttt.', 'ttwew.', 'wwwwwb', 'wwwww.', '.www..', '.l.l..', '.l..l.', 'l...l.'],
         'cross': ['.ttt.', 'ttwew.', 'wwwwwb', 'wwwww.', '.www..', '..l...', '..l...', '.l.l..'],
         'stand': ['.ttt.', 'ttwew.', 'wwwwwb', 'wwwww.', '.www..', '.l.l..', '.l.l..', '.l.l..']}
#       the shade on a chick's ball, on the side away from the sun whichever way it looks
BALL_SHADE = ['....v', '...vv', '.vvv.', '', '', '']
#       the columns of the legs a chick puts beside the parent's, which stand in 6 and 8: together every second column from 0 to 14
UNDER = {'a': (0, 2), 'b': (4, 10), 'c': (12, 14)}


def pad(rows):
    n = max(map(len, rows))
    return [r.ljust(n, '.') for r in rows]


def shade(T, x0, x1, y):
    """A flat soft shade on the wet sand, one row under the feet."""
    T.lift((YY == y) & (XX >= x0) & (XX <= x1), -1.0)


def parent(T, x, foot, guests, head='on', back=False):
    """x: the column of the first orange leg; guests: the chicks under it; back: the head turned over the shoulder. With the peep the neck is a row longer."""
    n = 2 + 2 * len(guests)
    low = foot - 3 - (n > 2)
    shade(T, x - 5, x + 9, foot + 1)
    for c in guests:
        for col in UNDER[c]:
            for y in range(foot - 2, foot + 1):
                T.dot(x - 6 + col, y, *P_INK['l'])
    for col in (6, 8):
        for y in range(low + 1, foot + 1):
            T.dot(x - 6 + col, y, *P_INK['O'])
    T.sprite(BODY[n] + [HEM[n]] if guests else BODY[n], x - 6, low + (n > 2), P_INK)
    T.sprite(pad(HEAD[head]), x - 2 if back else x + 1, low - len(BODY[n]), P_INK, flip=back)


def chick(T, x, foot, pose, left=False):
    """x: the ball's first column."""
    shade(T, x, x + 5, foot + 1)
    T.sprite(pad(CHICK[pose]), x - left, foot, C_INK, flip=left)
    T.sprite(BALL_SHADE, x, foot, C_INK)


# ---- the story, pose by pose, frame 0 at START. A chick: (column of the ball, rows from the parent's ground, looks left, stands); None: it is under the parent
START, X = 4, 30
L, R, S = True, False, True
RUNS = {'a': {0: (2, -1, L, S), 2: (4, -1, R), 3: (9, -1, R), 4: (14, -1, R), 5: (13, -1, L), 6: (8, -1, L), 7: (3, -1, L), 8: (2, -1, L, S), 10: (5, -1, R), 11: (9, -1, R), 12: (11, -1, R, S), 15: (13, -1, R), 16: (16, -1, R), 17: (18, -1, R), 18: (20, -1, R), 19: None,
              28: (19, -1, L), 29: (13, -1, L), 30: (8, -1, L), 31: (3, -1, L)},
        'b': {0: (39, 0, R), 1: (41, 2, R), 2: (42, 3, R), 3: (43, 3, R, S), 5: (42, 1, L), 6: (41, -1, L), 7: (41, -1, R, S), 8: (41, 1, R), 9: (42, 3, R), 10: (43, 3, R, S), 11: (45, 2, R), 12: (45, 2, R, S), 13: (45, 2, L, S), 15: (41, 1, L), 16: (35, 0, L, S), 17: None},
        'c': {0: (47, -3, R), 1: (50, -4, R), 2: (51, -4, R, S), 3: (54, -5, R), 4: (57, -4, R), 5: (57, -4, L, S), 7: (56, -2, L), 8: (54, -1, L), 9: (55, -2, R), 10: (56, -3, R), 11: (57, -3, R), 12: (57, -3, R, S), 13: (57, -3, L, S), 15: (54, -2, L), 16: (50, -1, L), 17: (45, 0, L), 18: (40, 0, L), 19: (37, 0, L, S), 20: None,
              30: (39, 0, R), 31: (43, -1, R)}}
#       the parent: head, looks back
PARENT = {0: ('on', False), 4: ('on', True), 8: ('on', False), 12: ('peep', False), 14: ('on', False)}


def birds(T, p, art):
    f = FEET[art]
    at = {c: at_pose(t, p) for c, t in RUNS.items()}
    line = [(f, 'p', None)] + [(f + v[1] - .5 * (v[1] == 0), c, v) for c, v in at.items() if v]
    for _, c, v in sorted(line, key=lambda q: q[0]):
        if c == 'p':
            head, back = at_pose(PARENT, p)
            parent(T, X, f, [k for k in 'abc' if not at[k]], head, back)
        else:
            chick(T, v[0], f + v[1], 'stand' if len(v) > 3 else ('apart', 'cross')[(p + (c == 'b')) % 2], v[2])


def scene(p, art):
    p = (p + START) % BEATS
    T = Tones()
    sky(T, art)
    sea(T, p, art)
    beach(T, p, art)
    dune(T, art)
    watcher(T, p, art)
    rope(T, art)
    foam(T, p, art)
    birds(T, p, art)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'cotton balls')


if __name__ == '__main__':
    skies = {'the high morning sky': [(y, pk.shade('dl_fountainnoon', s)) for y, s in ((0, 0), (25, .2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
