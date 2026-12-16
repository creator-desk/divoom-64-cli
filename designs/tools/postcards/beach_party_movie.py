"""Beach Party: friends twist on the sand by a surf shack with a glowing jukebox, tall boards and an old wood-panelled wagon. Opener of Film IV: Summer Matinee.

The picture: a still from a beach film that was never made. Late on a warm afternoon the sun stands low over a turquoise sea. On the left an open-fronted timber shack under a striped awning holds a jukebox, an arched cabinet of three lit tubes
(amber, coral, turquoise). Three unlike boards stand in the sand beside it, and a long wagon with honey-coloured panels is parked at the edge of the beach with a fourth board on its roof. The wagon is our own: no badge, grille or fins. Five
people dance in front, in plain shorts, tops and a sundress anyone could wear today; the decade is in the place, never in the clothes.

Scale: shack, boards and wagon share 6 px to the metre (the wagon 31 px or 5 m, the boards 14 to 21 px in the art, the jukebox 14 px). The dancers stand nearer: 10.5 px to the metre in the art, 9.4 on the face, so 18 and 16 px for 1.7 m.

The story, one a loop: the tubes swell one after another, each once; everyone twists on one shared step of 0.6 s, the second and fourth a frame after the others; the first dancer turns right round, then the third; the fifth throws a beach ball up from one side and
catches it; the wave rolls to the right with a tiny surfer on it and leaves the panel, and the next one comes out from behind the shack.

The face: calm turquoise sky for the clock and date, one leaning palm in the left column, the sun low in the right one, the horizon on row 28; nothing above it changes.

Helpers to reuse: dancer and figure (joints in three dimensions, set by hand, turned by `yaw` and drawn as tapering rods, each pixel whole to the rod that covers most of it, under a hand-drawn head), HEADS, JUKES, board, WAGON, WAVE with SURFER, palm.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'beach-party-movie'
FRAMES, SPEED = 48, 200
META = {"title": "Beach Party", "category": "creative",
        "description": "Friends twist on the sand by a surf shack with a glowing jukebox, tall striped boards and an old wood-panelled wagon, while a surfer rides the last wave of the afternoon. "
                       "#beach #surf #pixelart"}
# a clock in deep navy and a date in plum, for a clear turquoise sky
TEXT = ('#081440', '#38022C')

pk.register_ramps({
    # the sky: turquoise (0-3), pale aqua (4-5), cream (6-8), apricot (9-10)
    'fm_beach_sky': pk.make_ramp(['#0F7CA2', '#229CB8', '#54BEC6', '#A0DAC4', '#E6EAB4', '#FFE49C', '#FFC880']),
    # the sea: deep blue (0-2), blue green (3-5), turquoise (6-7), foam (8-10)
    'fm_beach_sea': pk.make_ramp(['#0B3C6C', '#0C5E90', '#1088A6', '#2CB6B4', '#86E2CC', '#F4FCE4']),
    # the sand: violet shade (0-1), rose (2-3), apricot (4-6), cream (7-10)
    'fm_beach_sand': pk.make_ramp(['#7A4A74', '#B0707C', '#D4967C', '#E8B486', '#F8D6A2', '#FFEFC8']),
    # timber: plum (0-1), brown (2-4), honey (5-7), pale (8-10)
    'fm_beach_wood': pk.make_ramp(['#321A38', '#642F38', '#9A543A', '#CC884A', '#F0BE76', '#FFE4AE']),
    'fm_beach_coral': pk.make_ramp(['#561640', '#9C2A4C', '#E0484E', '#FF7862', '#FFAE92', '#FFE2CC']),
    'fm_beach_teal': pk.make_ramp(['#0E2C50', '#105C78', '#189698', '#46CABA', '#A0EAD2', '#E8FCEC']),
    'fm_beach_yellow': pk.make_ramp(['#74343E', '#BE6C2C', '#F0A62A', '#FFD044', '#FFE98A', '#FFF8CC']),
    'fm_beach_cream': pk.make_ramp(['#544C86', '#908CB8', '#CCC2CC', '#F4E4CA', '#FFF4DE', '#FFFFF4']),
    'fm_beach_violet': pk.make_ramp(['#24164E', '#46307E', '#7450AE', '#A67CD0', '#D4B0EC', '#F6E6FC']),
    'fm_beach_ink': pk.make_ramp(['#100E2C', '#221C48', '#3A3468', '#5C5A92', '#9098C4', '#D4DCF0']),
    'fm_beach_skin': pk.make_ramp(['#2A1224', '#5A2A2E', '#8E4A38', '#BA6848', '#DC8A66', '#FFCCAE']),
    'fm_beach_hair': pk.make_ramp(['#180E26', '#36202E', '#6A3A30', '#A8603A', '#DCA05C', '#F8E0B0']),
    'fm_beach_leaf': pk.make_ramp(['#0A2C44', '#0E524C', '#20804C', '#58AE4C', '#AAD65C', '#F0F49C']),
    # the jukebox's light: plum (0-1), ember (2-3), orange (4-5), amber (6-7), cream (8-10)
    'fm_beach_glow': pk.make_ramp(['#341440', '#80304E', '#DC5C4A', '#FF9C3A', '#FFD266', '#FFF8D0']),
})
SKY, SEA, SAND, WOOD = 'fm_beach_sky', 'fm_beach_sea', 'fm_beach_sand', 'fm_beach_wood'
CORAL, TEAL, YELLOW, CREAM = 'fm_beach_coral', 'fm_beach_teal', 'fm_beach_yellow', 'fm_beach_cream'
VIOLET, INK, SKIN, HAIR, LEAF, GLOW = 'fm_beach_violet', 'fm_beach_ink', 'fm_beach_skin', 'fm_beach_hair', 'fm_beach_leaf', 'fm_beach_glow'
FINE = (SKY,)                          # ramps laid in quarter steps; the others in half steps
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light can be laid on along each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def copy(self):
        t = Tones()
        t.step, t.name, t.names = self.step.copy(), self.name.copy(), list(self.names)
        return t

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def row(self, y, x0, x1, name, step):
        for x in range(x0, x1 + 1):
            self.dot(x, y, name, step)

    def sprite(self, rows, x0, foot, legend, flip=False):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, *legend[ch])

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the plan of each version; rows count from the top

PLAN = {
    True: dict(sky=[(0, 0.5), (8, 2.0), (13, 4.0), (17, 6.0), (20, 8.0)], horizon=20, shore=33, foot=41, sun=(48, 12, 6.4),
               shack=dict(x0=0, x1=16, top=16, deep=6), boards=((31, 42, 1, 21, 2), (20, 42, -1, 20, 0), (26, 43, 0, 14, 1)), wagon=32,
               palms=(((1, 30), (5, 14), (11, 6), 8.5, 5), ((65, 34), (62, 18), (60, 7), 7.5, 8), ((19, 22), (21, 14), (26, 9), 5.0, 7)), feet=62, size=1.12),
    False: dict(sky=[(0, 0.5), (14, 2.0), (21, 3.5), (25, 6.0), (28, 8.0)], horizon=28, shore=39, foot=46, sun=(57, 23, 4.6),
                shack=dict(x0=0, x1=16, top=28, deep=4), boards=((31, 46, 1, 17, 2), (20, 46, -1, 16, 0), (26, 47, 0, 12, 1)), wagon=32,
                palms=(((2, 34), (1, 24), (4, 13), 6.0, 5), ), feet=63, size=1.0),
}


def backdrop(T, P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    x, y, r = P['sun']
    d = np.hypot(XX - x, YY - y)
    s = s + 2.0 * np.exp(-(np.maximum(d - r, 0) / 4.0) ** 2)
    T.put(YY < N, SKY, whole(np.clip(s, 0, 9), 4))
    T.put(d <= r, YELLOW, 8.4)
    T.put((d <= r - 1.6), YELLOW, 9.4)
    h, b = P['horizon'], P['shore']
    T.put(YY >= h, SEA, whole(np.interp(YY, [h, h + 2, b - 2, b], [1.0, 2.0, 4.0, 6.0]), 2))
    for i, w in enumerate((5, 3, 4, 2, 5, 3, 2, 4)):                    # the sun's path: broken level dashes
        yy = h + i
        off = (0, -1, 2, -2, 1, -1, 2, 0)[i]
        if yy < b:
            T.row(yy, int(x) + off - w // 2, int(x) + off - w // 2 + w - 1, SEA, 8.6 if i % 2 == 0 else 7.6)


# the wave, seen from the beach and rolling to the right: F foam, f foam in shade, L its lit lip, m and d its clear face
WAVE = [
    '......FFFF..........',
    '....FFLLLLF.........',
    '..FfFLLmmmLL........',
    '.FffFfLmdddmL.......',
    'FfFffFLmddddmmLL....',
    'fFffFffFmddddddmmLLL']
SURFER = [
    '..h.',
    '.ccs',
    's.t.',
    'bbbb']


PADDLE = ['sch.', 'bbbb']              # lying on the board; the surfer stands up once clear of the boards on the beach


def wave(T, P, at):
    """The wave with its surfer, its left end at column `at`."""
    foot = P['horizon'] + 5
    T.sprite(WAVE, at, foot, dict(F=(SEA, 9.6), f=(SEA, 8.2), L=(SEA, 8.0), m=(SEA, 6.6), d=(SEA, 5.2)))
    T.sprite(SURFER if at + 14 > 34 else PADDLE, at + 14, foot - (1 if P['size'] > 1 else 2), dict(h=(HAIR, 0.8), c=(CORAL, 4.4), s=(SKIN, 4.6), t=(INK, 1.4), b=(CREAM, 8.6)))


def beach(T, P):
    b, f = P['shore'], P['foot']
    T.put(YY >= b, SAND, whole(np.interp(YY, [b, f, f + 10, 63], [5.6, 5.2, 4.8, 4.0]), 2))
    T.put(YY == b, SEA, 9.0)
    T.put(YY == b + 1, SAND, 4.0)


# ---- a palm: a leaning trunk and drooping fronds

def palm(T, root, mid, crown, reach, seed):
    (x0, y0), (x1, _), (x2, y2) = root, mid, crown
    for y in range(int(y2), int(y0) + 1):
        t = (y0 - y) / (y0 - y2)
        x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * x1 + t * t * x2
        T.dot(x, y, WOOD, 3.0)
        T.dot(x + 1, y, WOOD, 5.6 if y % 3 else 4.2)
    for a, long, tone in ((200, 1.0, 2.6), (335, 1.0, 3.4), (160, 0.95, 3.4), (20, 0.95, 4.6), (238, 0.8, 3.4), (305, 0.85, 5.0), (120, 0.6, 2.6), (60, 0.65, 3.0)):
        r = math.radians(a)
        n = int(reach * long * 2)
        for i in range(1, n + 1):
            t = i / n
            x = x2 + 0.5 + math.cos(r) * reach * long * t
            y = y2 + math.sin(r) * reach * long * 0.62 * t + 0.42 * reach * t * t
            T.dot(x, y, LEAF, tone + 1.8 * (math.cos(r) > 0))
            drop = 2 if 0.2 < t < 0.75 else 1
            for j in range(1, drop + 1):
                if (i // 2 + seed) % 3 or j == 1 and t < 0.8:
                    T.dot(x, y + j, LEAF, tone - 0.6 * j)


# ---- the shack: posts, a dark room with the jukebox in it, a counter and a striped awning

# its own cabinet: three lit tubes under one rounded top, a amber, b coral and c a turquoise glass dome with a glint s; L the pale shelf of buttons right across it, g and r the slats of the grille, k dark wood
JUKES = {True: [
    '...aaaaa...',
    '.aabbbbbaa.',
    'aabbcccbbaa',
    'abbcccccbba',
    'abccccsccba',
    'abcccccccba',
    'LLLLLLLLLLL',
    'akkkkkkkkka',
    'abkgrgrgkba',
    'abkgrgrgkba',
    'abkgrgrgkba',
    'abkgrgrgkba',
    'aakkkkkkkaa',
    '.kk.....kk.'], False: [
    '..aaaaa..',
    '.abbbbba.',
    'abbcccbba',
    'abccsccba',
    'abcccccba',
    'LLLLLLLLL',
    'akkkkkkka',
    'abkgrgkba',
    'abkgrgkba',
    'aakkkkkaa',
    '.kk...kk.']}


def shack(T, P, lit=(0, 0, 0)):
    S = P['shack']
    x0, x1, top, deep, f = S['x0'], S['x1'], S['top'], S['deep'], P['foot']
    juke = JUKES[P['size'] > 1]
    jx = x1 - 2 - len(juke[0])
    for y in range(top + 2, f + 1):                                    # the room: planked back wall, lit by the jukebox
        for x in range(x0, x1):
            near = math.hypot((x - jx - 4) / 1.2, y - (f - 6))
            T.dot(x, y, WOOD if near > 10 else GLOW, (1.0 if near > 10 else 0.8 + 2.4 * max(0, 1 - near / 10) + 0.3 * sum(lit)) - 0.4 * ((x + 1) % 4 == 0))
    T.row(f, x0, x1, WOOD, 6.0)                                        # the floor's edge
    T.row(f + 1, x0, x1, WOOD, 2.0)
    for y in range(f - 5, f):                                          # the counter
        T.row(y, x0, x0 + 5, WOOD, 4.0 if y > f - 5 else 8.0)
    a, b, c = lit
    ink = dict(a=(GLOW, 6.0 + a), b=(CORAL, 4.6 + b), c=(TEAL, 5.0 + c), s=(TEAL, 9.0), L=(CREAM, 7.0), r=(CORAL, 3.4), k=(WOOD, 2.0), p=(CORAL, 5.6), g=(GLOW, 6.4))
    T.sprite(juke, jx, f - 1, ink)
    for x in (x1 - 1, x1):                                             # the corner post
        for y in range(top + 2, f + 1):
            T.dot(x, y, WOOD, 4.4 if x < x1 else 7.0)
    for j in range(deep):                                              # the awning: wide stripes, its edge scalloped
        y = top + j
        for x in range(x0, x1 + 1 + (j + 2) // 2):
            k = int((x + 60 - (j * 0.5 if x > 10 else 0)) // 4) % 2
            T.dot(x, y, CORAL if k else CREAM, (5.4 if k else 7.6) + (0.8 if j == 0 else 0) - 0.25 * j)
    y = top + deep
    for x in range(x0, x1 + 2 + deep // 2):
        q = (x + 60 - deep // 2) % 4
        k = int((x + 60 - (deep * 0.5 if x > 10 else 0)) // 4) % 2
        if q in (1, 2):
            T.dot(x, y, CORAL if k else CREAM, 3.6 if k else 5.4)


# ---- the boards: pointed noses, wide bodies, the tail in the sand; b body, e its shaded edge, s stripe

def board(T, x, foot, lean, long, look):
    """lean: the columns its nose stands to the right of its tail; look: which of the three patterns."""
    T.row(foot + 1, x - 5, x + 1, SAND, 3.0)
    for j in range(long):
        up, t = long - 1 - j, j / (long - 1)                           # up: rows below the nose; t: 0 at the sand, 1 at the nose
        half = 0 if up == 0 else 1 if up < 3 or j < 2 else 2
        mid = x + math.floor(lean * t + 0.5)
        for u in range(-half, half + 1):
            edge = -1.6 if u == -half and half else 0.8 if u == half else 0
            if look == 0:                                              # violet with a cream slash
                r, s = (CREAM, 7.2) if abs(t * 8 - 4.6 - u * 0.8) < 1.1 else (VIOLET, 4.8)
            elif look == 1:                                            # cream with a turquoise stripe down its middle
                r, s = (TEAL, 3.8) if u == 0 and up > 1 else (CREAM, 7.2)
            else:                                                      # coral, its lower part turquoise
                r, s = (TEAL, 4.6) if t < 0.46 - 0.05 * u else (CORAL, 4.8)
            T.dot(mid + u, foot - j, r, s + edge)


# ---- the wagon: our own long car, rounded, with honey panels in a dark frame; its nose to the right

WAGON = [
    '.....CCCCCCCCCCCCCCCC..........',
    '....CgGgpgGggpgGggpgGC.........',
    '...CgggGpggggpggggpgggC........',
    '..cffffffffffffffffffcvvvvvv...',
    '.cfWWWWfWWWWWfWWWWWfccccccccvv.',
    '.cfwwwwfwwwwwfwwwwwfccccccccccl',
    '.tfwwwwfwwwwwfwwwwwfcccccccccdl',
    'bbffkkkkfffffffffffffdkkkkddbbb',
    '.bdkooookeeeeeeeeeeeekooookddb.',
    '...kohhok............kohhok....',
    '....kkkk..............kkkk.....']


def wagon(T, x, foot):
    T.row(foot + 1, x + 1, x + 27, SAND, 2.4)
    T.row(foot, x + 2, x + 26, SAND, 2.0)
    ink = dict(C=(CREAM, 8.4), g=(INK, 4.4), G=(TEAL, 7.4), p=(CREAM, 6.4), c=(TEAL, 5.6), d=(TEAL, 3.6), e=(TEAL, 2.0), f=(WOOD, 3.0), W=(WOOD, 8.0), w=(WOOD, 6.6), b=(CREAM, 6.0),
               l=(YELLOW, 8.6), t=(CORAL, 4.6), k=(INK, 2.0), o=(CREAM, 7.2), h=(TEAL, 4.4), v=(TEAL, 7.2))
    T.sprite(WAGON, x, foot, ink)
    y = foot - len(WAGON)
    T.row(y, x + 3, x + 22, YELLOW, 4.6)
    T.row(y, x + 10, x + 13, CORAL, 4.0)
    T.row(y - 1, x + 5, x + 23, YELLOW, 6.8)
    T.row(y - 1, x + 10, x + 13, CORAL, 5.0)


# ---- the dancers: joints in three dimensions set by hand (x right, y up from the sand, z toward us, in panel pixels), each limb a tapering rod; every pixel goes whole to the limb that covers most of it

SS = 6


def turn(p, yaw, about=(0.0, 0.0)):
    c, s = math.cos(yaw), math.sin(yaw)
    x, z = p[0] - about[0], p[2] - about[1]
    return (about[0] + x * c + z * s, p[1], about[1] - x * s + z * c)


HEADS = {
    # six rows: two of hair, a forehead, the eyes, the cheeks and a lit chin. h hair, H hair in the light, s skin, S skin in the light, z skin in shade, e eye, m the soft shade under the nose
    'crop': dict(front=['.hhH.', 'hhhhH', 'hssSH', 'sesES', 'ssmSS', '.sSS.'], right=['.hhhH.', 'hhhhhH', 'hhhsSS', 'hhsseS', '.hssSS', '..sSS.'], back=['.hhH.', 'hhhhH', 'hhhhH', 'hhhhH', 'shhhS', '.zzs.']),
    'afro': dict(front=['.hhhhH.', 'hhhhhhH', 'hsssSSH', 'hsesESH', 'hssmSSh', '..sSS..'], right=['.hhhhH.', 'hhhhhhH', 'hhhhsSS', 'hhhsseS', 'hhhssSS', '...sSS.'], back=['.hhhhH.', 'hhhhhhH', 'hhhhhhH', 'hhhhhhH', 'hhhhhhh', '..zzs..']),
    'bob': dict(front=['.hhhhH.', 'hhhhhhH', 'hsssSSH', 'hsesESH', 'hssmSSH', 'hhsSShH'], right=['.hhhhH.', 'hhhhhhH', 'hhhhsSS', 'hhhsseS', 'hhhssSS', 'hhhsSS.'], back=['.hhhhH.', 'hhhhhhH', 'hhhhhhH', 'hhhhhhH', 'hhhhhhH', 'hhhhhhH']),
    'tail': dict(front=['.hhhH.', 'hhhhhH', 'hsssSH', 'hsesES', '.ssmSS', '..sSS.'], right=['..hhhH.', '.hhhhhH', 'hhhhsSS', 'hhhsseS', 'h.hssSS', 'h..sSS.'], back=['.hhhH.', 'hhhhhH', 'hhhhhH', 'hhhhhH', 'shhhhS', '..hh..']),
}


def dancer(look, t, yaw=0.0, arms='twist', lift=0):
    """The rods of one figure. t: -1 .. 1, how far the hips are twisted; yaw: how far the whole figure has turned round; arms: one of five habits."""
    big = look.get('big', 1.0)
    low = look.get('low', 0.5) + 0.5 * abs(t)                          # the knees give as the hips swing
    hy, sy = 6.8 - low, 10.8 - low
    hx = 0.8 * t
    R = []

    def limb(a, b, ra, rb, ramp, step, rank=0.0):
        R.append((a, b, ra, rb, ramp, step, rank))
    skin, top, leg = look['skin'], look['top'], look['leg']
    hip, sho = 0.6 * t, -0.55 * t
    feet = look.get('feet', 1.9)
    for side in (-1, 1):
        h = turn((side * 0.95 * big + hx, hy, 0), hip)
        kick = look.get('kick', 0.0) if side * t > 0.5 else 0.0
        f = (side * (feet + 0.6 * kick) + 0.2 * t, 0.5 + kick, side * (2.0 if arms == 'side' else -0.6 * t))
        k = ((h[0] + f[0]) / 2 + 1.1 * t + side * 0.4, 3.4 - 0.4 * low + 0.4 * kick, 0.8 + 1.2 * side if arms == 'side' else 1.0)
        limb(h, k, 1.25 * big, 1.05, *leg)
        limb(k, f, 0.95, 0.72, SKIN, skin)
        limb(f, (f[0], f[1] - 0.05, f[2] + 0.9) if arms == 'side' else (f[0] + 0.7 * side, f[1] - 0.05, 0.9), 0.62, 0.55, SKIN, skin)
    limb((hx - 0.8 * big, hy - 0.2, 0), (hx + 0.8 * big, hy - 0.2, 0), 1.2, 1.2, *leg, 0.8)
    limb((hx * 0.8, hy + 1.5, 0), (hx * 0.3, sy - 0.9, 0), 1.45 * big, 1.5 * big, *top, 0.1)
    if look.get('skirt'):
        limb((hx, hy + 0.2, 0), (hx + 0.6 * t, hy - 1.0, 0.4), 1.45 * big, 1.9 * big, *look['skirt'], 1.0)
    for side in (-1, 1):
        s = turn((side * 1.75 * (0.5 + 0.5 * big), sy - 0.4, 0), sho)
        w0 = 0.5 + 0.5 * big
        if arms == 'twist':                                            # elbows out, one hand up as the other goes down
            e = (side * 3.5 * w0, sy - 1.9, 0.2)
            w = (side * 4.3 * w0, sy + (0.9 if side * t > 0 else -4.2 if side * t < 0 else -2.0), 1.0)
        elif arms == 'clap':                                           # both hands over the head, wide and then together
            wide = abs(t) < 0.5
            e = (side * 3.4, sy + (0.8 if wide else 1.6), 0)
            w = (side * (4.7 if wide else 1.2) + 0.6 * t, sy + (3.8 if wide else 6.2), 0)
        elif arms == 'one':                                            # one hand high, the other on the hip
            e = (-3.7, sy + 0.4, 0) if side < 0 else (3.7, sy - 2.2, 0)
            w = (-5.2 + 0.7 * t, sy + 4.0, 0.4) if side < 0 else (1.9 + hx, hy + 0.4, 1.0)
        elif arms == 'out':                                            # both arms wide, tipping like a wing
            e = (side * 3.5 * w0, sy - 1.2 + 0.7 * side * t, 0)
            w = (side * 3.7 * w0, sy - 0.2 + 1.9 * side * t, 0.6)
        elif arms == 'side':                                           # seen from the side in a turn: one hand ahead, one behind
            e = (side * 1.4, sy - 2.4, side * 2.4)
            w = (side * 1.2, sy + (-1.0 if side > 0 else -3.8), side * 4.6)
        else:                                                          # a ball at the waist (0), at the hip (1), held out to the side (2) and up beside the head (3)
            e = ((side * 2.9, sy - 2.4, 0.6), (side * 2.7 + 0.4, sy - 2.4, 0.6), (3.4, sy - 2.0, 0.6), (3.4, sy - 0.8, 0.6))[lift]
            w = ((side * 1.9, sy - 4.2, 2.0), (side * 1.4 + 2.6, sy - 4.0, 2.0), (4.9, sy - 2.6, 1.0), (4.7, sy + 1.8, 1.0))[lift]
            if lift > 1 and side < 0:
                e, w = (-3.1, sy - 2.0, 0.2), (-3.5, sy - 4.4, 0.6)
        limb(s, e, 1.0, 0.85, *(look.get('sleeve') or (SKIN, skin)), -4.0 if arms == 'side' else -0.6 if arms in ('clap', 'out') else 0)
        limb(e, w, 0.85, 0.72, SKIN, skin, 0.4)
    R = [(turn(a, yaw), turn(b, yaw), ra, rb, ramp, step, rank) for a, b, ra, rb, ramp, step, rank in R]
    return R, (0.2 * t, sy + 0.2)


def figure(T, x, foot, look, pose, size=1.0):
    """Draw one dancer with the middle of the feet at column x and the soles on row `foot`. pose: the arguments of dancer()."""
    R, (nx, ny) = dancer(look, **pose)
    R = [(tuple(size * v for v in a), tuple(size * v for v in b), ra * (1 + 0.6 * (size - 1)), rb * (1 + 0.6 * (size - 1)), *rest) for a, b, ra, rb, *rest in R]
    nx, ny = nx * size, ny * size
    yaw = pose.get('yaw', 0.0)
    w, h = 24, 28
    owner = np.full((h * SS, w * SS), -1)
    gy, gx = np.mgrid[0:h * SS, 0:w * SS]
    px, py = (gx + 0.5) / SS - w / 2, h - 2 - (gy + 0.5) / SS          # x from the middle, y up from the sole
    R.append(((nx, ny - 0.6, 0), (nx, ny + 0.8, 0), 0.75, 0.75, SKIN, look['skin'] - 1.0, -0.2))
    order = sorted(range(len(R)), key=lambda i: (R[i][0][2] + R[i][1][2]) / 2 + R[i][6])
    for i in order:
        a, b, ra, rb = R[i][:4]
        dx, dy = b[0] - a[0], b[1] - a[1]
        q = np.clip(((px - a[0]) * dx + (py - a[1]) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1)
        owner[np.hypot(px - a[0] - q * dx, py - a[1] - q * dy) <= ra + (rb - ra) * q] = i
    grid = {}
    for r in range(h):
        for c in range(w):
            cell = owner[r * SS:(r + 1) * SS, c * SS:(c + 1) * SS]
            hits = cell[cell >= 0]
            if len(hits) >= SS * SS * 0.5:
                n = np.bincount(hits)
                grid[(c, r)] = int(np.argmax(n))
    for (c, r), i in grid.items():
        ramp, step = R[i][4], R[i][5]
        z = (R[i][0][2] + R[i][1][2]) / 2
        light = (0.8 if (c + 1, r) not in grid else 0) - (0.8 if (c - 1, r) not in grid else 0) - (0.9 if z < -0.5 else 0)
        T.dot(x - w // 2 + c, foot - (h - 3) + r, ramp, step + light)
    quarter = yaw % (2 * math.pi) / (math.pi / 2)
    view = 'front' if quarter < 0.5 or quarter > 3.5 else 'right' if quarter < 1.5 else 'back' if quarter < 2.5 else 'left'
    rows = HEADS[look['head']]['right' if view == 'left' else view]
    if view == 'left':
        rows = [r[::-1] for r in rows]
    s = look['skin']
    ink = dict(h=look['hair'], H=(look['hair'][0], look['hair'][1] + 1.4), s=(SKIN, s + 0.6), S=(SKIN, s + 1.2), z=(SKIN, s - 0.8), e=(HAIR, 0.2), E=(HAIR, 0.2), m=(SKIN, s - 0.5))
    hx = x - len(rows[0]) // 2 + int(math.floor(nx + 0.5))
    T.sprite(rows, hx, foot - int(math.floor(ny + 0.5)) - 0, ink)


LOOKS = [
    dict(skin=3.2, head='afro', hair=(HAIR, 0.8), top=(YELLOW, 6.4), leg=(TEAL, 4.2), arms='twist'),
    dict(skin=7.2, head='crop', hair=(HAIR, 4.6), top=(TEAL, 3.6), leg=(CREAM, 7.0), sleeve=(TEAL, 4.0), arms='clap'),
    dict(skin=5.4, head='bob', hair=(HAIR, 1.2), top=(CORAL, 4.4), leg=(CORAL, 3.4), skirt=(CORAL, 3.8), big=1.35, arms='out'),
    dict(skin=4.2, head='crop', hair=(HAIR, 0.6), top=(CREAM, 8.0), leg=(VIOLET, 2.8), sleeve=(CREAM, 7.4), big=1.1, arms='one'),
    dict(skin=6.0, head='tail', hair=(HAIR, 3.0), top=(VIOLET, 4.6), leg=(INK, 3.4), sleeve=(VIOLET, 4.6), arms='hold'),
]
PLACES = ((7, 0), (19, 0), (31, 0), (45, 1), (56, 0))                  # the column of each one's feet and how many rows further back they stand
SWAY = (0.3, 1, -0.3, -1)              # the twist, four steps of the beat long
PHASE = (2, 3, 1, 3, 1)                # where each dancer is in it at the start
LATE = (0, 1, 0, 1, 0)                 # half of them step a frame after the others, so that the picture never jumps as a whole
TURNS = {0: 3, 2: 9}                   # two of them turn right round: the step each one starts on
BALL = ['.rcc.', 'rrccy', 'trryy', 'ttryy', '.tty.']
TOSS = 18                              # the pose on which the ball leaves the hands
FLY = (5, 10, 14, 16, 17, 17, 16, 14, 10, 5)      # its height above the hand: it hangs over open water
LIFT = {-3: 1, -2: 2, -1: 3, 10: 3, 11: 2, 12: 1}          # the arms before the throw and after the catch
HOLD = ((0, 3.2), (3, 4.2), (5, 6.6), (5, 11.6))            # where the ball is in each: columns to the right of the feet, rows above the sole


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


def pose_of(i, k):
    """What dancer i does on frame k."""
    b = ((k - LATE[i]) % FRAMES) // 3
    p = dict(t=SWAY[(b + PHASE[i]) % 4], arms=LOOKS[i]['arms'])
    if i in TURNS and 0 <= b - TURNS[i] < 3:
        q = b - TURNS[i]
        p.update(yaw=math.pi / 2 * (q + 1), arms=p['arms'] if q == 1 else 'side')
    if i == 4:
        p['lift'] = lift_of(beat(k))
    return p


def lift_of(p):
    q = p - TOSS
    return 3 if 0 <= q < len(FLY) else LIFT.get(q, 0)


def glow_of(k):
    """How much each of the three tubes is lifted: one slow swell each in a loop, one after another."""
    return tuple(round(2 * 2.4 * pk.bump(k / FRAMES - c, 0.6)) / 2 for c in (-0.15, 0.18, 0.52))


def scene(art, k=0):
    P = PLAN[art]
    T = Tones()
    backdrop(T, P)
    at = (36 + 2 * beat(k)) % 64 - 2                                   # the wave goes out at the right as the next comes from behind the shack
    wave(T, P, at)
    for p in P['palms']:
        palm(T, *p)
    beach(T, P)
    wagon(T, P['wagon'], P['foot'])
    for b in P['boards']:
        board(T, *b)
    shack(T, P, glow_of(k))
    for x, up in PLACES:
        T.row(P['feet'] - up, x - 7, x + 1, SAND, 3.6)
    for i, (look, (x, up)) in enumerate(zip(LOOKS, PLACES)):
        figure(T, x, P['feet'] - up, look, pose_of(i, k), P['size'])
    p = beat(k)
    q = p - TOSS
    x, up = PLACES[4]
    aside, high = HOLD[lift_of(p)]
    high = round(P['size'] * high) + (FLY[q] if 0 <= q < len(FLY) else 0)
    T.sprite(BALL, x + aside - 2, P['feet'] - up - high, dict(r=(CORAL, 4.6), c=(CREAM, 8.4), y=(YELLOW, 6.6), t=(TEAL, 4.0)))
    return T


def picture(T):
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def paint_version(v):
    frames = []
    for k in range(FRAMES):
        im = picture(scene(v.art, k))
        frames.append({(x, y): hexc(tuple(int(c + 0.5) for c in im[y, x])) for y in range(N) for x in range(N)})
    pk.press(v, frames, 'party')


def ground():
    """The face's sky as stops of (row, colour), for the check of the text."""
    im = picture(scene(False))
    return [(y, hexc(tuple(int(c + 0.5) for c in im[y, 30]))) for y in range(27)]


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, FRAMES, SPEED, text=TEXT, skies={'beach': ground()})
    pk.finish(problems, code)
