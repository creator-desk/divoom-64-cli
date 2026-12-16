"""Science Fair: a model volcano foams over at the school science fair while its maker laughs; a solar system mobile turns overhead and a blue ribbon hangs on her board.

The picture: a school gym on a fair afternoon. The wall is one calm deep teal, under a long high window with upright bars only and a hoop on its board; the floor is warm varnished maple with a pale painted line. Two far tables carry their own
folding boards as soft flat shapes. On the near table, on a blue tray and a green papier-mache base with small paper trees, stands a child's model volcano of painted paper strips in flat chocolate tones. Behind it a folding display board of blue
card in three panels: a cream sheet with the volcano cut open on the left wing, a sheet of three plain bars on the right one, and a round pleated blue rosette with two tails pinned above the bars. No letters or numbers anywhere.
Its maker, a girl of about ten with dark brown skin and her hair tied up in a bun, wears safety goggles (a mid teal frame, two tinted lenses with her skin showing through, a warm bridge between them and a grey strap) and a white coat too big for her over a lilac shirt. A solar system mobile hangs on a thread from the
ceiling: a lamp-yellow ball and six unlike balls on thin arms, one with a ring.

Why deep teal: the series' other indoor scenes are pale or blue (Classroom's honey light, New Pencils' pale desk, Packed Lunch's aqua and blue check), so a dark blue-green gym wall sets this one apart; it also makes the pink foam, the blue
board and the yellow mobile stand out, and on the face it is a plain ground for a cream clock and a pale gold date (7.4:1 and 6.0:1).

Scale: about 36 px to the metre at the table in both versions: the volcano is 0.5 m from rim to foot (18 rows), the girl 1.35 m tall, seen from the waist up behind the table (a face of 8 rows under her hair, 4.5 to 5 heads tall). The face
shows the same table and the same girl at the same size, lower on the panel; the wall above holds the text.

The story, one a loop (48 frames at 200 ms, 32 poses on a beat of three frames, the third held). Frame 0 shows the foam at its fullest: a round froth of unlike cream bubbles on the rim, wider than tall, two short fat tongues and a small drip, and the
girl laughing with a hand up and a small closed smile. The heap sinks back into the mouth while the tongues slide down and drain into the tray, where a pink pool gathers, settles flat and goes out as its bubbles burst. With the cone clean she watches
with a yellow cup, tips the next measure into the mouth, a first bubble rises at the rim, the foam swells and the tongues run down again until it is as it began. Nothing appears or vanishes at the join: the foam of frame 47 grows into frame 0.
The mobile goes round by exactly one turn a loop, a pose at a time. The girl changes only on the beat's held frame, when the foam stands still.

The face: the same table lower down, the mobile turning in the right column below row 28; the plain wall holds the text, and nothing changes at x 10-54 above row 28 or within 2 px of any pixel the digits can light.

Helpers: Cone (the volcano's surface as places from rim to foot and round its side), foam (bubbles as shaded balls along the cone), mobile, board, rod (a limb on a fine grid), Tones (painting by ramp and step).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'science-fair'
FRAMES, SPEED = 48, 200
META = {"title": "Science Fair", "category": "everyday",
        "description": "A model volcano foams over at the school science fair while its maker laughs, a solar system mobile turns and a blue ribbon hangs on the board. "
                       "#backtoschool #science #pixelart"}
# cream and pale gold on the gym's deep teal wall
TEXT = ('#FFF8E4', '#FFDF8C')

pk.register_ramps({
    # the gym's wall: night teal (0-2), deep teal (3-5), window light on paint (6-10)
    'bs_fair_wall': pk.make_ramp(['#0C2E40', '#104656', '#17606A', '#2B7F82', '#5FA8A0', '#BFE0CC']),
    # the gym floor, varnished maple: plum shade (0-2), honey (4-6), pale shine (8-10)
    'bs_fair_floor': pk.make_ramp(['#5A3048', '#8C4C40', '#BC7844', '#DFA25C', '#F4CC88', '#FFF0C4']),
    # papier-mache: plum brown (0-2), chocolate (3-5), clay (6-8), dry paint (9-10)
    'bs_fair_clay': pk.make_ramp(['#2C1630', '#54283A', '#804234', '#AC6640', '#D69A66', '#F4D2A4']),
    'bs_fair_moss': pk.make_ramp(['#0E3038', '#175438', '#2E8040', '#64AE48', '#A8D662', '#EAF6A8']),
    # the foam: raspberry shade (0-2), coral (3-5), peach pink (6-8), cream (9-10)
    'bs_fair_foam': pk.make_ramp(['#9A2C58', '#D8506A', '#F87C74', '#FFA68C', '#FFCEB4', '#FFF4E4']),
    # board and coat: blue-violet shade (0-3), cream (6-10)
    'bs_fair_card': pk.make_ramp(['#50508A', '#807EAE', '#B4AEC6', '#DCD4D0', '#F6EEDC', '#FFFDF2']),
    'bs_fair_blue': pk.make_ramp(['#141A5C', '#1E3698', '#2A5CD4', '#4C8CF0', '#90C0FC', '#DCF0FF']),
    'bs_fair_sun': pk.make_ramp(['#8C3C28', '#D0701C', '#F8A41C', '#FFCC3C', '#FFE884', '#FFFBDC']),
    'bs_fair_plum': pk.make_ramp(['#24103C', '#44205C', '#6C3888', '#9A60B8', '#C89AE0', '#F0D8FA']),
    'bs_fair_skin': pk.make_ramp(['#2A1020', '#5C2E2C', '#8E4E34', '#BC7846', '#E2A678', '#FFDABA']),
    'bs_fair_hair': pk.make_ramp(['#120C22', '#2C1A34', '#4E2E40', '#8E4C34', '#D8924A', '#F8DC9C']),
    # the goggles' lens: her skin seen through pale blue-green plastic, never whiter than half way
    'bs_fair_lens': pk.make_ramp(['#3A2C34', '#5E4A4A', '#7E7268', '#9C9A8C', '#B8BEB0', '#D2DED2']),
    # the foam: cream with a pink-orange tint, its shade a soft coral
    'bs_fair_froth': pk.make_ramp(['#B05A5C', '#D88A7A', '#F2B49C', '#FCD2BC', '#FFE8D8', '#FFF8F0']),
    'bs_fair_glass': pk.make_ramp(['#17445C', '#2C7C90', '#58B4BC', '#96DCD8', '#CCF4EC', '#FAFFFC']),
})
WALL, FLOOR, CLAY, MOSS, FOAM, CARD, BLUE, SUN, PLUM, SKIN, HAIR, GLASS, LENS, FROTH = (
    'bs_fair_' + w for w in ('wall', 'floor', 'clay', 'moss', 'foam', 'card', 'blue', 'sun', 'plum', 'skin', 'hair', 'glass', 'lens', 'froth'))
FINE = (WALL,)                         # laid in quarter steps; the others in half steps
YY, XX = np.mgrid[0:N, 0:N].astype(float)
S = 4                                  # samples along each side of a panel pixel
FY, FX = (np.mgrid[0:N * S, 0:N * S] + 0.5) / S - 0.5


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.floor(np.asarray(step) * per + 0.5) / per


def vn(x, y, scale=4.0, seed=0):
    """Smooth noise in 0..1 over arrays of places."""
    x, y = np.broadcast_arrays(np.asarray(x, float) / scale, np.asarray(y, float) / scale)
    x0, y0 = np.floor(x), np.floor(y)

    def h(a, b):
        v = np.sin(a * 127.1 + b * 311.7 + seed * 74.7) * 43758.5453
        return v - np.floor(v)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    return (h(x0, y0) * (1 - tx) + h(x0 + 1, y0) * tx) * (1 - ty) + (h(x0, y0 + 1) * (1 - tx) + h(x0 + 1, y0 + 1) * tx) * ty


def most(on):
    """Which panel pixels a fine mask covers by half or more."""
    return on.reshape(N, S, N, S).mean((1, 3)) >= 0.5


def mean(values, on):
    """The mean of fine values over the covered part of each panel pixel."""
    w = on.reshape(N, S, N, S).sum((1, 3))
    return (np.where(on, values, 0).reshape(N, S, N, S).sum((1, 3))) / np.maximum(w, 1)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade are laid along each material's own ramp and never turn grey. A step of -1: nothing."""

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

    def box(self, x0, y0, x1, y1, name, step):
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

    def dot(self, x, y, name, step):
        x, y = int(x), int(y)
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def lift(self, on, by):
        on = on & (self.step >= 0)
        self.step[on] = np.clip(self.step + by, 0, 10)[on]

    def sprite(self, rows, x0, y0, legend):
        """A hand-drawn sprite of letters, its first row on row `y0`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def copy(self):
        t = Tones()
        t.step, t.name, t.names = self.step.copy(), self.name.copy(), list(self.names)
        return t

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = (self.name == i) & (self.step >= 0)
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the plan of each version

PLAN = {
    True: dict(foot=36, back=49, front=57, vol=dict(cx=30.5, top=32.0, tall=18.0, rim=3.2, wide=14.6, flat=0.24),
               board=dict(fold=(23, 38), out=(14, 47), top=18, end=47, slant=3), girl=(0, 17), mobile=(47, 8, 1.0)),
    False: dict(foot=39, back=55, front=62, vol=dict(cx=28.5, top=36.0, tall=18.0, rim=3.2, wide=14.6, flat=0.24),
                board=dict(fold=(21, 36), out=(13, 44), top=29, end=53, slant=2), girl=(0, 26), mobile=(56, 35, 0.62)),
}


# ---- the gym

def far_table(T, x, row, w, cloth, card, pic):
    """A table across the gym: a board in three panels on it, all in soft flat tones."""
    h = max(4, int(w * 0.6))
    T.box(x, row - 3, x + w, row, *cloth)
    T.box(x, row - 3, x + w, row - 3, cloth[0], cloth[1] + 1.5)
    T.put((XX >= x) & (XX <= x + w) & (YY == row + 1), FLOOR, 3.0)
    T.box(x + 1, row - 3 - h, x + w - 1, row - 4, *card)
    T.box(x + 1, row - 3 - h, x + 2, row - 4, card[0], card[1] - 1.5)
    T.box(x + w - 2, row - 3 - h, x + w - 1, row - 4, card[0], card[1] - 1.5)
    T.box(x + w // 2 - 1, row - 1 - h, x + w // 2 + 1, row - 5, *pic)


HOOP = [                               # the hoop on the far wall: a board, an orange ring and its net
    'WWWWWWWW',
    'WwwwwwwW',
    'WwkkkkwW',
    'WwkwwkwW',
    'WWooooWW',
    '..nNnN..',
    '..Nn.n..',
    '...nN...']


def gym(T, P, art):
    foot = P['foot']
    # the wall: calm paint, a little lighter toward the floor, a darker pad along its foot
    T.put(YY < foot, WALL, whole(np.interp(YY, [0, 26, foot], [3.4, 3.4, 4.6]), 4))
    T.box(0, foot - 1, 63, foot - 1, WALL, 2.4)
    T.put(YY >= foot, FLOOR, whole(np.interp(YY, [foot, foot + 12], [6.8, 5.6]), 2))
    ink = dict(W=(WALL, 8.4), w=(WALL, 7.0), k=(WALL, 4.6), o=(SUN, 3.2), n=(WALL, 8.4), N=(WALL, 6.6))
    # the court's painted lines: the side line and a bend of the key
    u = (YY - foot) / 10
    T.put((YY >= foot + 2) & (np.abs(XX - (60 - 34 * u)) < 0.9 + u), CARD, 8.4)
    if art:
        T.sprite(HOOP, 53, 22, ink)
        window(T, 1, 2, 18, 11)
        far_table(T, 49, 41, 8, (PLUM, 5.4), (SUN, 7.4), (FOAM, 4.6))
        far_table(T, 58, 45, 9, (BLUE, 5.0), (CARD, 8.0), (MOSS, 5.4))
    else:
        T.sprite(HOOP, 1, 10, ink)
        far_table(T, 45, 46, 7, (PLUM, 5.4), (SUN, 7.4), (FOAM, 4.6))
        far_table(T, 55, 49, 9, (BLUE, 5.0), (CARD, 8.0), (MOSS, 5.4))


def window(T, x0, y0, x1, y1):
    """A long high window with upright bars only, the late-summer sky behind it."""
    T.box(x0 - 1, y0 - 1, x1 + 1, y1 + 1, WALL, 2.2)
    T.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), GLASS, whole(np.interp(YY, [y0, y1], [5.6, 8.8]), 1))
    for x in range(x0 + 5, x1, 6):
        T.box(x, y0, x, y1, WALL, 2.2)
    T.box(x0 - 1, y1 + 1, x1 + 1, y1 + 1, WALL, 6.6)


# ---- the board behind the volcano

ROSETTE = [
    '..bBb..',
    '.BbBbb.',
    'bBwwbBd',
    'BbwWWbb',
    'bBwWwBd',
    '.bbBbd.',
    '..dbd..',
    '..B.b..',
    '.Bb.bd.',
    '.B...d.']


def board(T, P, art):
    """A folding display board of blue card: the middle panel faces us, the two wings come toward us. Plain pictures on cream paper: the volcano cut open, and three bars."""
    B = P['board']
    (f0, f1), (o0, o1), top, end, sl = B['fold'], B['out'], B['top'], B['end'], B['slant']
    T.box(f0, top, f1, end, BLUE, 6.6)
    for x in range(o0, o1 + 1):
        if f0 <= x <= f1:
            continue
        u = (f0 - x) / (f0 - o0) if x < f0 else (x - f1) / (o1 - f1)
        a, b = int(round(top - sl * u)), int(round(end + sl * u))
        T.box(x, a, x, b, BLUE, 5.6 if x < f0 else 7.4)
        T.box(x, a, x, a, BLUE, 7.5 if x < f0 else 9.4)
    T.box(f0, top, f1, top, BLUE, 8.8)
    T.box(f0, top, f0, end, BLUE, 4.0)
    T.box(f1, top, f1, end, BLUE, 5.0)
    # the section drawing on the left wing
    h = 9 if art else 8
    T.box(o0 + 1, top - 1, f0 - 2, top + h, CARD, 7.0)
    T.sprite(SECTION, o0 + 1, top + h - 8, dict(c=(CLAY, 4.4), r=(FOAM, 3.4), g=(MOSS, 4.4), b=(GLASS, 5.0)))
    # the bars on the right one, and the ribbon pinned over the top of their sheet
    T.box(f1 + 2, top + 5, o1 - 1, end - (6 if art else 3), CARD, 9.0)
    chart(T, f1 + 2, end - (8 if art else 4), art)
    T.sprite(ROSETTE, f1 + 2, top - 1, ROSE)


SECTION = [
    '...r...',
    '...r...',
    '..crc..',
    '..crc..',
    '.ccrcc.',
    '.crrrc.',
    'ccrrrcc',
    'ggggggg']
ROSE = dict(b=(BLUE, 3.6), B=(BLUE, 5.0), d=(BLUE, 1.8), w=(CARD, 8.0), W=(CARD, 10))


def chart(T, x, row, art):
    for i, (h, r, s) in enumerate(((2, SUN, 5.0), (5 if art else 4, FOAM, 3.6), (3, MOSS, 5.0))):
        T.box(x + 1 + 2 * i, row - h, x + 2 + 2 * i, row - 1, r, s)
    T.box(x, row, x + 6, row, CARD, 1.5)


# ---- the table and the volcano

def table(T, P):
    b, f = P['back'], P['front']
    T.put((YY >= b) & (YY <= f), CARD, whole(np.interp(YY, [b, f], [4.6, 5.6]), 2))
    T.box(0, f, 63, f, CARD, 8.0)
    T.put(YY > f, PLUM, whole(3.0 + 1.4 * np.sin(XX * 0.9 + 1.6 * np.sin(XX * 0.31)) - 0.2 * (YY - f), 2))
    T.box(0, f + 1, 63, f + 1, PLUM, 1.4)


class Cone:
    """The volcano's surface: t runs from 0 at the rim to 1 at the foot, phi from -90 degrees at the left edge to 90 at the right."""

    def __init__(self, V):
        self.V = V
        self.t = np.full((N * S, N * S), -1.0)
        self.phi = np.zeros((N * S, N * S))
        for t in np.linspace(0, 1, 220):
            w = self.half(t)
            u = (FX - V['cx']) / w
            row = V['top'] + V['tall'] * t + V['flat'] * w * np.sqrt(np.clip(1 - u * u, 0, 1))
            on = (np.abs(u) <= 1) & (np.abs(FY - row) < 0.4)
            self.t[on], self.phi[on] = t, np.arcsin(np.clip(u, -1, 1))[on]

    def half(self, t):
        V = self.V
        return V['rim'] + (V['wide'] - V['rim']) * (0.38 * t + 0.62 * t ** 2.1)

    def spot(self, t, phi):
        """Where a place on the surface lies on the panel."""
        w = self.half(t)
        return self.V['cx'] + w * np.sin(phi), self.V['top'] + self.V['tall'] * t + self.V['flat'] * w * np.cos(phi)


TREE = ['..L..', '.Lm..', '.Lmd.', 'Lmmd.', 'LmmdD', '..o..']


def volcano(T, P, cone):
    V = P['vol']
    cx = V['cx']
    foot = V['top'] + V['tall']
    # tray and base board
    w = V['wide'] + 4
    tray = ((FX - cx) / (w + 1.5)) ** 2 + ((FY - foot - 1.0) / 4.4) ** 2 <= 1
    T.lift(most(((FX - cx - 2) / (w + 2.5)) ** 2 + ((FY - foot - 2.4) / 4.4) ** 2 <= 1), -2.0)
    T.put(most(tray | (np.abs(FX - cx) <= w + 1) & False), BLUE, 3.0)
    T.put(most(tray & (((FX - cx) / (w + 1.5)) ** 2 + ((FY - foot - 2.0) / 4.4) ** 2 > 1)), BLUE, 5.0)
    T.put(most(((FX - cx) / w) ** 2 + ((FY - foot - 0.4) / 3.4) ** 2 <= 1), MOSS, 5.0)
    on = cone.t >= 0
    hit = most(on)
    t, phi = mean(cone.t, on), mean(cone.phi, on)
    # strips of painted paper, each in one flat tone
    col, row = np.floor(phi * 3.2 + 0.5 * np.floor(t * 5)), np.floor(t * 5 + 0.5 * vn(phi, t, 0.6, 3))
    strip = vn(col * 7.3, row * 5.1, 1.0, 11)
    light = 5.2 - 2.6 * np.sin(phi + 0.15) + 2.2 * (strip - 0.5)
    T.put(hit, CLAY, whole(light, 1))
    green = t > 0.80 - 0.10 * np.sin(phi * 5 + 0.8) - 0.06 * np.sin(phi * 11)
    T.put(hit & green, MOSS, whole(5.6 - 2.4 * np.sin(phi + 0.2) + 1.2 * (strip - 0.5), 1))
    # the mouth: a dark hollow with a lit near lip
    r = V['rim']
    hole = ((FX - cx) / r) ** 2 + ((FY - V['top']) / max(1.1, V['flat'] * r)) ** 2 <= 1
    T.put(most(hole), CLAY, 0.6)


def trees(T, P):
    V = P['vol']
    cx, foot = V['cx'], V['top'] + V['tall']
    ink = dict(L=(MOSS, 7.6), m=(MOSS, 5.0), d=(MOSS, 3.2), D=(MOSS, 2.0), o=(CLAY, 3.0))
    for dx, dy, cut in ((-V['wide'] - 2.6, -1, 0), (V['wide'] - 2.2, 0, 0), (-V['wide'] + 3.6, 2, 2)):
        rows = TREE[cut:] if cut else TREE
        T.sprite(rows, int(round(cx + dx)), int(round(foot + dy)) - len(rows) + 1, ink)


# ---- the foam. Poses 0-31: full, sinking, quiet, a first bubble, swelling, running down

TONGUES = ((-0.88, 0.40, 2.5), (0.80, 0.52, 2.6), (0.10, 0.20, 1.5))       # place round the cone, how far down, how thick
# pose by pose: the heap on the rim, how far the tongues reach, how far they have drained (0 none, 1 all down), the pool in the tray
DOME = (1, 1, 1, 1, .95, .85, .7, .55, .4, .28, .16, .06) + (-1,) * 12 + (.04, .14, .3, .5, .7, .85, .95, 1)
HEAD = (1,) * 12 + (0,) * 15 + (.2, .45, .7, .88, .97)
DRAIN = (0, 0, 0, 0, .08, .2, .34, .5, .65, .8, .92, 1) + (0,) * 20
POOL = (0, 0, 0, 0, 0, 0, .2, .35, .5, .65, .8, .9, 1, 1, .9, .75, .6, .45, .3, .15) + (0,) * 12


PILE = ((-4.8, 1.4, 2.3), (4.6, 1.6, 2.4), (-2.4, 0.8, 2.6), (2.2, 1.0, 2.7), (0.0, 1.6, 2.9), (-1.0, -1.0, 2.4), (1.7, -0.8, 2.2), (-3.6, -0.2, 1.9), (3.7, 0.0, 1.8), (0.3, -1.8, 2.0))


def foam(T, P, cone, p):
    """Pale rounded foam: a pile of unlike bubbles on the rim and three soft tongues, each bubble lit from above left."""
    V = P['vol']
    size = V['wide'] / 14.6
    balls = []
    d = DOME[p]
    cx, top = V['cx'], V['top']
    for i, (phi, far, q) in enumerate(TONGUES):
        reach = far + (1.02 - far) * DRAIN[p] ** 2
        b = HEAD[p] * reach
        a = b * DRAIN[p] ** 0.8
        if b - a <= 0.03:
            continue
        n = 9
        for j in range(n + 1):
            u = a + (b - a) * j / n
            x, y = cone.spot(u, phi * (0.92 + 0.10 * u) + 0.10 * np.sin(u * 6 + i * 2))
            swell = 0.86 + 0.16 * np.sin(j * 2.4 + i * 1.7) + (0.36 if j == n else 0)
            balls.append((x, y - 0.5 * size, q * size * swell * (1 - 0.35 * DRAIN[p]), j % 3 * 0.5))
    if d > 0.2:
        for j, (dx, dy, q) in enumerate(PILE):
            balls.append((cx + 1.35 * dx * size * d ** 1.5, top - 1.2 * d + dy * size * d + 1.2 * (1 - d), q * size * (0.45 + 0.55 * d), j % 3 * 0.5))
    elif d > 0:
        balls.append((cx - 0.4, top + 0.2 - 3 * d, 1.4 + d, 0))
    pool = POOL[p]
    if pool:
        foot, w = top + V['tall'], V['wide'] + 4
        tray = ((FX - cx) / (w + 1.5)) ** 2 + ((FY - foot - 1.0) / 4.4) ** 2 <= 1
        base = ((FX - cx) / w) ** 2 + ((FY - foot - 0.4) / 3.4) ** 2 <= 1
        on = most(tray & ~base & (FY > foot + 0.5) & (np.abs(FX - cx - 1) < (w + 1) * pool))
        T.put(on, FROTH, whole(6.0 + 1.6 * vn(XX, YY, 1.3, 33) - 0.8 * (1 - pool)))
    if not balls:
        return
    z, tone = np.full((N * S, N * S), -1.0), np.zeros((N * S, N * S))
    for x, y, r, more in balls:
        h = r * r - (FX - x) ** 2 - (FY - y) ** 2
        hz = np.where(h > 0, np.sqrt(np.maximum(h, 0)) + 0.4 * r, -1)
        new = hz > z
        z = np.where(new, hz, z)
        tone = np.where(new, 6.2 + more - (FX - x) / r * 1.7 - (FY - y) / r * 2.5, tone)
    on = z >= 0
    hit = most(on)
    near = sum(np.roll(hit, q, a).astype(int) for q in (1, -1) for a in (0, 1))
    hit |= near == 4                    # no pinholes
    under = np.roll(np.roll(hit, 1, 0), 1, 1) & ~hit
    T.lift(under & np.isin(T.name, [T.index(CLAY), T.index(MOSS)]), -1.5)
    T.put(hit, FROTH, whole(np.clip(mean(tone, on), 3.0, 9.6)))


# ---- the solar system mobile

PLANETS = (                            # arm length, height on the stem, angle in turns, look
    (6.4, 4.0, 0.04, 'rust'),
    (8.6, -3.4, 0.20, 'green'),
    (11.0, 1.8, 0.37, 'blue'),
    (13.2, -1.2, 0.55, 'ring'),
    (8.2, 4.8, 0.73, 'plum'),
    (13.0, -4.6, 0.88, 'mint'))
LOOK = dict(
    rust=(['Aa', 'ab'], FOAM, 4.6), green=(['Aab', 'aab', 'abb'], MOSS, 6.0), blue=(['.Aa.', 'Aaab', 'aabb', '.bb.'], BLUE, 5.0),
    ring=(['..Aa..', '.Aaabr', 'raabbr', 'rrrrr.', '..bb..'], FLOOR, 5.6), plum=(['Aab', 'aab', 'abb'], PLUM, 6.0), mint=(['.Aa.', 'Aaab', 'aabb', '.bb.'], GLASS, 5.6))


def ball(T, x, y, r, ramp, step):
    on = (FX - x) ** 2 + (FY - y) ** 2 <= r * r
    tone = step + 2.0 * (-(FX - x) * 0.6 - (FY - y) * 0.8) / r
    T.put(most(on), ramp, whole(mean(tone, on)))


def wire(T, x0, y0, x1, y1, ramp, step):
    n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
    for j in range(n + 1):
        T.dot(np.floor(x0 + (x1 - x0) * j / n + 0.5), np.floor(y0 + (y1 - y0) * j / n + 0.5), ramp, step)


def mobile(T, P, p):
    """The solar system on its thread: six unlike balls on thin arms round a lamp-yellow one, all turning together, one whole turn a loop."""
    cx, cy, size = P['mobile']
    wire(T, cx, 0, cx, cy, CARD, 4.4)
    parts = []
    for arm, high, at, look in PLANETS:
        a = 2 * np.pi * (at + p / 32)
        parts.append((np.sin(a), cx + arm * size * np.cos(a), cy + high * size + 0.22 * arm * size * np.sin(a), look))
    parts.sort(key=lambda q: q[0])

    def hang(z, x, y, look):
        rows, ramp, step = LOOK[look]
        u = 2.6 * size / max(0.1, np.hypot(x - cx, y - cy))
        if u < 1:
            wire(T, cx + (x - cx) * u, cy + (y - cy) * u, x, y, CARD, 5.5 if z > 0 else 3.6)
        T.sprite(rows, int(np.floor(x - len(rows[0]) / 2 + 1)), int(np.floor(y - len(rows) / 2 + 1)),
                 dict(A=(ramp, step + 2.4), a=(ramp, step), b=(ramp, step - 2), r=(SUN, 8.4)))
    for q in parts:
        if q[0] <= 0:
            hang(*q)
    ball(T, cx + 0.5 * (size < 0.9), cy + 0.5 * (size < 0.9), 3.5 * size + 0.3, SUN, 7.4)
    for q in parts:
        if q[0] > 0:
            hang(*q)


# ---- the girl who built it

HAIR_ROWS = [
    '..hHHh.....',
    '.hhhHHh....',
    '.hhhhhh....',
    '..yyyy.....',
    '..hhhhHHh..',
    '.hhhhhhHHh.',
    'hhhhSSSSSh.',
    'hkFFFFFFFF.']
HEADS = dict(                          # goggles: two tinted lenses with her skin showing through, a warm bridge between the eyes, a grey strap
    laugh=HAIR_ROWS + [
        'hhFLlSSlLF.',
        'hhFlesselF.',
        '.hFFFsSFFF.',
        '..dssSSSs..',
        '..dsmttms..',
        '...dsSSs...'],
    watch=HAIR_ROWS + [
        'hhFLlSSlLF.',
        'hhFlesselF.',
        '.hFFFsSFFF.',
        '..dssSSSs..',
        '..dssmmss..',
        '...dsSSs...'])
HEADS['pour'] = HEADS['watch']
GIRL = dict(h=(HAIR, 0.8), H=(HAIR, 2.8), y=(SUN, 5.6), S=(SKIN, 4.8), s=(SKIN, 3.8), d=(SKIN, 2.6), e=(HAIR, 0.0),
            F=(GLASS, 3.0), L=(LENS, 6.0), l=(LENS, 5.0), k=(CARD, 2.4), m=(SKIN, 3.0), t=(CARD, 6.0))


def rod(T, pts, r0, r1, ramp, light, dark):
    """A limb through hand-set points, lit above and shaded below."""
    best = np.full((N * S, N * S), 9.0)
    side = np.zeros((N * S, N * S))
    m = len(pts) - 1
    for j in range(m):
        (x0, y0), (x1, y1) = pts[j], pts[j + 1]
        dx, dy = x1 - x0, y1 - y0
        u = np.clip(((FX - x0) * dx + (FY - y0) * dy) / (dx * dx + dy * dy + 1e-9), 0, 1)
        r = r0 + (r1 - r0) * (j + u) / m
        q = np.hypot(FX - x0 - u * dx, FY - y0 - u * dy) / r
        new = q < best
        best = np.where(new, q, best)
        side = np.where(new, FY - y0 - u * dy, side)
    on = best <= 1
    T.put(most(on), ramp, np.where(mean(side, on) > 0.35, dark, light))


CUP = dict(level=['WWW', 'wwv', 'wwv', '.v.'], tip=['.WW.', 'Wwww', 'wwvv', '.vvv'])


def girl(T, P, art, pose):
    """The volcano's maker, 1.35 m: a white coat too big for her, safety goggles and her hair tied up. Poses: laugh, watch, pour."""
    x, y = P['girl']
    V = P['vol']
    dx, dy = dict(laugh=(0, 0), watch=(2, 1), pour=(2, 1))[pose]
    body = dx // 2
    bottom = P['back'] + 1
    sh = y + dy + 14                   # the shoulders' row
    for j, (a, b) in enumerate(((3, 9), (2, 11), (1, 12), (1, 12))):
        T.box(x + a + body, sh + j, x + b + body, sh + j, CARD, 8.0)
    T.box(x + 1 + body, sh + 4, x + 12 + body, bottom, CARD, 8.0)
    for j, (a, b) in enumerate(((4, 9), (5, 9), (5, 9), (6, 9), (6, 8), (7, 8), (7, 7))):
        T.box(x + a + body, sh + j, x + b + body, sh + j, PLUM, 6.4)
        T.dot(x + a - 1 + body, sh + j, CARD, 5.4)
        T.dot(x + b + 1 + body, sh + j, CARD, 9.8)
    T.box(x + 7 + body, sh + 7, x + 7 + body, bottom, CARD, 5.4)
    T.box(x + 5 + dx, y + dy + 14, x + 7 + dx, y + dy + 14, SKIN, 2.4)
    T.sprite(HEADS[pose], x + dx, y + dy, GIRL)
    # the arm away from us holds nothing; the near one carries the cup or waves
    s0 = (x + 10.5 + body, sh + 3.2)
    cup = dict(W=(SUN, 9.0), w=(SUN, 6.4), v=(SUN, 4.0))
    if pose == 'laugh':
        rod(T, [s0, (x + 14.0, sh + 6.0), (x + 15.5, sh + 3.0)], 1.7, 1.4, CARD, 9.0, 6.0)
        T.sprite(['S.S.', 'SSsS', '.Ss.'], x + 14, sh - 1, GIRL)
    elif pose == 'watch':
        rod(T, [s0, (x + 13.0, sh + 7.0), (x + 12.5, sh + 5.0)], 1.7, 1.5, CARD, 9.0, 6.0)
        T.sprite(CUP['level'], x + 12, sh + 2, cup)
    else:
        hx, hy = V['cx'] - 7.5, V['top'] - 6.5
        rod(T, [s0, ((s0[0] + hx) / 2, (s0[1] + hy) / 2 + 2.0), (hx - 1.5, hy + 1.0)], 1.7, 1.4, CARD, 9.0, 6.0)
        T.sprite(['SS', 'Ss'], int(hx), int(hy), GIRL)
        T.sprite(CUP['tip'], int(hx) + 2, int(hy) - 1, cup)
        T.box(int(hx) + 6, int(hy) + 1, int(hx) + 6, V['top'], GLASS, 8.4)


# ---- one frame

def step_of(k):
    """The pose of frame k: 32 a loop on a beat of three frames, the third held."""
    return k // 3 * 2 + min(k % 3, 1)


_STILL = {}


def picture(art, k=0):
    P = PLAN[art]
    p = step_of(k)
    if art not in _STILL:
        _STILL[art] = Cone(P['vol'])
    cone = _STILL[art]
    T = Tones()
    gym(T, P, art)
    mobile(T, P, p)
    board(T, P, art)
    table(T, P)
    g = (k + 1) // 3 % 16                # she changes on the beat's held frame, when the foam stands still
    girl(T, P, art, 'laugh' if g <= 6 or g >= 15 else 'pour' if 10 <= g <= 12 else 'watch')
    volcano(T, P, cone)
    foam(T, P, cone, p)
    trees(T, P)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def paint_version(v):
    frames = []
    for k in range(FRAMES):
        im = picture(v.art, k)
        frames.append({(x, y): hexc(tuple(int(c + 0.5) for c in im[y, x])) for y in range(N) for x in range(N)})
    pk.press(v, frames, 'fair')


def ground():
    """The face's wall as stops of (row, colour), for the check of the text."""
    im = picture(False)
    return [(y, hexc(tuple(int(c + 0.5) for c in im[y, 31]))) for y in range(26)]


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, FRAMES, SPEED, text=TEXT, skies={'wall': ground()})
    pk.finish(problems, code)
