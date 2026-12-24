"""lefse-griddle: a grandmother holds a thin round of lefse up to a snowy window on a long flat stick, and a child waves behind it; North Dakota, held for January 2029, on a 64x64 LED panel.

The picture. A kitchen with a yellow wall and a low wide window, flat snow and a far barn beyond it. On the wooden counter stand a round aluminium griddle, a round board in its cloth with flour on it, a grooved rolling pin, a bowl of flour, and between them a plate of folded rounds under a striped towel. The grandmother, iron-grey bob, purple jumper, green apron, works at the left with the stick; the child, black pigtails, striped red jumper, blue apron, at the board on the right.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A round is thin enough when light and shapes come through it. She holds it up to the window to look, and through it comes the child's shadow, waving. She waves back. But the waving hand was full of flour, and it has been snowing on the child behind there: when she lowers the round to the griddle the child stands white, hand still up. They look at each other. The grandmother leans over and blows once; the cloud drifts off the hair and settles on the board, which wanted flour anyway. The child dusts the rest by hand, rolls out the next one, the pin going to and fro, while the grandmother turns the first, brown freckles up, folds it over the stick and slides it under the towel.

How the loop closes. The new round is lifted off the board, the child dusts the board under it with a handful, and still has the hand full on going round behind the dough to look: that is where it began. Flour comes from the bowl to the hand, from the hand to the hair, from the hair to the board. One round goes onto the stack in each loop: it is a millimetre or two thick and the stack is 5 px of about 2 cm each, so it does not show; the hot round lifts the towel by two rows with its steam, and the towel sinks as it cools.

The face. The same kitchen seventeen rows lower; clock and date stand on the plain wall above the window with the dark text pair, and nothing changes at x 10-54 above row 28.

Sizes. About 52 px to the metre at the people. The round is 24 px, 0.46 m; the griddle 28 px, 0.54 m; the stick 35 px, 0.67 m.

Where it departs from fact. Rounds are 0.30 to 0.36 m across and griddles 0.41 m, sticks 0.61 m: the round and the griddle are a third larger here so that a shadow fits on the dough. A round browns in a minute or so on each side, here in three seconds. Butter and sugar, and rolling it up to eat, come later and are not in the picture.

New here: the ramps `nd_goldwall`, `nd_lefse`, `nd_freckle`, `nd_griddletop`, `nd_silverhair`, `nd_cobalt`; `hung` (a round over a stick, folded where the stick lies, clear before the window, with the shadow taken from the mask of whoever stands behind), `flat`, `freckles` (one list of places for the lying and the hanging round), `griddle`, `board`, `stack`, `pin`, `gran` and `child` with their arms, FLOUR with DUSTY (flour that builds up on a figure), `powder`, and ORDER.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lefse-griddle'
FRAMES, SPEED = 48, 200
META = {"title": "Lefse Day", "category": "creative",
        "description": "A grandmother holds a round of lefse up to the snowy window to see if it is thin enough, and somebody waves through it. Flour, a hot griddle and a warm stack under a cloth in North Dakota. "
                       "#northdakota #baking #pixelart"}
# the text pair for pale walls: clock, date
TEXT = ('#0A1844', '#4A0C28')
pk.register_ramps({
    # ---- new here
    'nd_cobalt': pk.make_ramp(['#141A50', '#223884', '#3A60B4', '#6890CE', '#A6C2DE', '#EAF0EC']),
    'nd_freckle': pk.make_ramp(['#4E2820', '#7E4826', '#AC7038', '#CC9A5C', '#E6C692', '#FAEACA']),
    'nd_goldwall': pk.make_ramp(['#4A3642', '#82593E', '#B48440', '#D4A654', '#EACB88', '#FCF0CC']),
    'nd_griddletop': pk.make_ramp(['#3C4254', '#5C6474', '#7E8690', '#A2A6A8', '#C6C6C0', '#ECE8DC']),
    'nd_lefse': pk.make_ramp(['#6E4C48', '#97705C', '#C49E7C', '#E4C69E', '#F8E6C6', '#FFF9EA']),
    'nd_silverhair': pk.make_ramp(['#2A2C40', '#4A4E62', '#74788A', '#A2A6B0', '#CCCCD0', '#F2F0EE']),
    # ---- from the opener of the series
    'nd_dough': pk.make_ramp(['#80664E', '#B09272', '#D8BE98', '#EEDCBC', '#FAF0DA', '#FFFCF2']),
    'nd_drift': pk.make_ramp(['#4A5C90', '#7288B4', '#A2B4D0', '#CED6E0', '#F0EAE0', '#FFF9EA']),
    'nd_griddle': pk.make_ramp(['#14141E', '#282A36', '#424652', '#666C76', '#9A9EA2', '#D8D6CE']),
    'nd_paleday': pk.make_ramp(['#4E6E9C', '#6F90B8', '#98B2CE', '#C0CEDA', '#E2E2DC', '#FAF0DC']),
    # ---- from France's opener (fr_*), colours unchanged
    'nd_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'nd_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'nd_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nd_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
    'nd_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nd_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'nd_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nd_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'nd_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'nd_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'nd_timber': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'nd_wool': pk.make_ramp(['#2E2A3E', '#5A5058', '#8E7E74', '#BEAC94', '#E4D6BC', '#FCF6E4']),
})
# drawn in quarter steps
FINE = ('nd_drift', 'nd_goldwall', 'nd_paleday',)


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


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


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


# ---- heads. s skin, l lit, n nose, S ear and shade, k a dark strand, m mouth, c its corner, e eye, d a lid; h H hair
GRAN = ['....hhhhh....',
        '..hhHHHhhh...',
        '.hHHhhhHHhh..',
        '.hHhhhhhhHhs.',
        'hHhhHhhhhsss.',
        'hHhHhhhhssss.',
        'hHhHhhhSssel.',
        'hhHhhhssssssn',
        'hhHhhhsssssS.',
        '.hhHhhssssss.',
        '.khhkhssssm..',
        '..kk.ksssss..',
        '......ssss...']
CHILD = ['..hhhhhhh..',
         '.hhHhhhHhh.',
         '.hHhhhhhHh.',
         '.hhhhshhhh.',
         '.hhhssshhh.',
         '.hhsssssHh.',
         '.hsssssssh.',
         '.hseslsesh.',
         '..sssnsss..',
         '..sssssss..',
         '..sscmcss..',
         '...sssss...',
         '....sss....']
# the same head turned to its right (to the left of the picture)
CHILDSIDE = ['..hhhhhhh..',
             '.hhHhhhhhh.',
             '.hhhhhhhHh.',
             '.sshhhhhhh.',
             '.ssshhhhhh.',
             '.sssshhhhh.',
             '.lesssShhh.',
             'nsssssShhh.',
             '.ssssssshh.',
             '.ssssssss..',
             '.mcsssss...',
             '..sssss....',
             '...ssss....']
# a pigtail, standing out from the side of the head
TAIL = ['yh.',
        'hhh',
        'hHh',
        '.Hh',
        '.h.']

# ---- the plan of each version. gran, kid: the rows their heads begin on; top: the counter's back edge; high: the row the stick is held up on; the griddle, the board, the stack; the window
PLAN = {True: dict(gran=11, kid=17, top=42, high=14, grid=(21, 55, 14.0, 5.8), board=(50, 55, 14.0, 5.8), stack=46, win=(20, 3, 66, 37)),
        False: dict(gran=28, kid=32, top=50, high=30, grid=(21, 58, 14.0, 4.4), board=(50, 58, 14.0, 4.4), stack=52, win=(20, 28, 66, 46))}
R = 12.0                                # half the width of a round

# ---- the story, pose by pose (32 poses). The round that hangs on the stick: its middle, how far down it has come from the window (0) to the griddle (1), and how far off its middle the stick lies
HANG = {**{p: (39, 0.0, 5) for p in range(5)}, 5: (38, 0.1, 5), 6: (37, 0.24, 5), 7: (33, 0.4, 4), 8: (30, 0.55, 3), 9: (27, 0.7, 2), 10: (23, 0.87, 1), 11: (21, 1.0, 0),
        21: (21, 1.12, 0), 24: (22, 1.12, 0), 25: (30, 1.0, 0), 27: (45, 1.12, 0), 28: (45, 0.87, 0), 29: (44, 0.84, 0), 30: (44, 0.65, 0), 31: (38, 0.53, 1), 32: (37, 0.17, 3)}
FLAT = {11: 0.5, **{p: 1.0 for p in range(12, 21)}, 21: 0.5, 22: 1.0, 23: 1.0, 24: 0.5}                                      # the share of it that lies on the griddle
BROWN = {p: 1.0 for p in range(21, 26)}                                                                                      # how brown its upper side is
DOUGH = {22: 3.0, 23: 6.0, 24: 9.5, 25: 12.0, 26: 12.0, 27: 12.0}                                                             # the next one on the board: half its width
CLOTH = {25: 1, 26: 2, 27: 2, 28: 1}                                                                                         # the towel over the stack, lifted by a hot round
# the face is lower, so there the round and the child take their own steps on the way back up
FACE_HANG = {27: (48, 1.07, 0), 28: (45, 0.73, 0), 29: (44, 0.68, 0), 30: (44, 0.6, 2), 31: (43, 0.57, 2), 32: (39, 0.35, 2)}
FACE_KID = {29: 46, 31: 42}
DUSTY = {0: 0.1, 1: 0.25, 2: 0.4, 3: 0.6, 4: 0.8, **{p: 1.0 for p in range(5, 15)}, 15: 0.5, 16: 0.25, 17: 0.12}              # how much flour lies on the child
PIN = {True: {23: -1, 24: 0, 25: -2}, False: {23: 0, 24: 1, 25: -1}}                                                                                          # the pin on the board, rows from its middle
KID_X = {**{p: 36 for p in range(17)}, 17: 38, 18: 41, 19: 44, **{q: 46 for q in range(20, 29)}, 29: 45, 30: 44, 31: 41, 32: 39}
KID_LOOK = ['up'] * 10 + ['side', 'side', 'hand', 'side', 'shut', 'shut', 'shut', 'glad', 'glad'] + ['down'] * 9 + ['up'] * 5
GRAN_LOOK = ['look', 'glad', 'glad', 'glad', 'look', 'look', 'down', 'down', 'down', 'down', 'look', 'down', 'look', 'look', 'puff', 'puff', 'puff', 'glad', 'glad', 'down', 'down', 'down', 'down', 'glad', 'down', 'down', 'down', 'down', 'down', 'down', 'look', 'look', 'look']
# the story is told in 33 poses; the loop shows 32 of them, the one after the long look left out
ORDER = [p for p in range(33) if p != 13]
assert len(KID_LOOK) == len(GRAN_LOOK) == 33 and len(ORDER) == BEATS


def thick(a, b, ra, rb):
    """The pixels of a limb from a to b, half widths ra and rb."""
    (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
    return np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= ra + (rb - ra) * t


def solid(T, on, name, v):
    """A soft body: lit along its upper edge and on the side to the window, darker at the far one."""
    T.put(on, name, whole(v + 0.7 * (on & ~shifted(on, 0, 1)) + 0.4 * (on & ~shifted(on, -1, 0)) - 0.8 * (on & ~shifted(on, 1, 0)), 2))


def room(T, art, p):
    """A yellow wall, a low wide window with snow beyond it, a wooden counter."""
    q = PLAN[art]
    x0, y0, x1, y1 = q['win']
    T.put(YY >= 0, 'nd_goldwall', 4.25)
    T.put(box(x0 - 2, y0 - 2, x1, y1 + 2), 'nd_wool', 6.6)
    T.put(box(x0 - 2, y0 - 2, x0 - 2, y1 + 2), 'nd_wool', 4.6)
    T.put(box(x0 - 1, y0 - 1, x1, y0 - 1) | box(x0 - 1, y0 - 1, x0 - 1, y1), 'nd_wool', 4.8)
    on = box(x0, y0, x1, y1)
    h = y1 - (9 if art else 6)                                                # the horizon
    T.put(on, 'nd_paleday', whole(1.85 + 1.7 * (YY - y0) / (h - y0), 4))
    T.put(on & (YY > h), 'nd_drift', whole(4.65 - 0.10 * (YY - h) - 0.9 * (YY > h + 3.5 + 1.6 * np.sin(XX / 8.0 + 0.6)), 4))
    T.sprite(['..rwwww..', '.rrrwwww.', 'rrrrrwwww', 'rrdrrRRRR', 'rrdrrRRRR'], 53, h + 2, dict(w=('nd_drift', 7.0), r=('nd_cloth_rust', 4.4), R=('nd_cloth_rust', 3.2), d=('nd_cloth_rust', 1.6)))      # a far barn
    heap = y1 - np.round(0.4 + 1.8 * vn(XX / 8.0, 0 * XX, 1.0, 4))
    T.put(on & (YY > heap), 'nd_drift', whole(6.4 - 0.9 * (YY > heap + 1), 2))                                              # snow on the ledge outside
    T.put(box(x0 - 3, y1 + 1, x1, y1 + 2), 'nd_wool', whole(7.6 - 2.2 * (YY == y1 + 2), 2))
    T.put(box(x0 - 2, y1 + 3, x1, y1 + 3), 'nd_goldwall', 3.2)
    T.put(YY >= q['top'], 'nd_timber', whole(5.0 + 0.5 * (vn(XX / 9.0, YY / 1.3, 1.0, 7) - 0.5) - 0.02 * (YY - q['top']), 2))
    T.put(YY == q['top'], 'nd_timber', 6.4)


def oval(x, y, a, b):
    return ((XX - x) / a) ** 2 + ((YY - y) / b) ** 2 <= 1.0


def griddle(T, art):
    """A large round aluminium griddle on short feet, its rim, a dark handle and one small lamp."""
    x, y, a, b = PLAN[art]['grid']
    T.put(oval(x, y + 2, a + 0.6, b + 0.4), 'nd_timber', 2.4)
    T.put(oval(x, y + 1, a + 0.6, b + 0.2), 'nd_griddle', 2.6)
    T.put(box(x - a - 3, y, x - a, y + 1), 'nd_griddle', whole(3.4 - 1.4 * (YY > y), 2))
    T.put(oval(x, y, a + 0.4, b), 'nd_griddletop', 7.4)
    T.put(oval(x, y, a - 0.7, b - 0.7), 'nd_griddletop', whole(5.2 + 0.5 * ((XX - x) - 2 * (YY - y) > 6), 2))
    for i, j in ((-6, -2), (-5, -2), (3, 1), (4, 1), (8, -1), (-2, 2)):                    # scorched flour
        T.dot(x + i, y + j, 'nd_wool', 4.6)
    T.put(box(x + 1, round(y + b), x + 2, round(y + b)), 'nd_cloth_red', 5.4)


def board(T, art, p):
    """The round board in its white cloth, flour on it."""
    x, y, a, b = PLAN[art]['board']
    T.put(oval(x, y + 1, a + 0.6, b + 0.3), 'nd_timber', 2.6)
    T.put(oval(x, y, a + 0.4, b), 'nd_wool', 6.6)
    on = oval(x, y, a - 0.7, b - 0.7)
    much = {18: 0.3, 19: 0.5, 20: 0.6, 21: 0.8, 27: 0.5, 28: 0.7, 29: 0.9, 17: 0.2, 16: 0.2, 15: 0.2}.get(p, 1.0 if p > 21 else 0.95 - 0.05 * p)
    T.put(on, 'nd_wool', whole(5.6 + 0.9 * (vn(XX / 3.4, YY / 1.6, 1.0, 9) - 0.5), 2))
    T.put(on & (np.hypot((XX - x) / a, (YY - y) / b) + 0.7 * vn(XX / 2.6, YY / 1.3, 1.0, 13) < 0.55 + 0.45 * much), 'nd_wool', 7.6)


def stack(T, art, p):
    """Rounds folded in half, one on the other, under a striped towel; a hot one lifts the towel until it has cooled."""
    y = PLAN[art]['stack']
    up = CLOTH.get(p, 0)
    x0, x1 = 27, 43
    T.put(box(x0 - 1, y + 3, x1 + 1, y + 3), 'nd_paint_blue', 4.6)
    for k in range(5 + up):
        r = y + 2 - k
        T.put(box(x0 + (0, 1, 0, 1, 2, 2, 3)[k], r, x1 - (k % 2), r), 'nd_dough', whole((5.4, 3.4, 6.0, 3.6, 6.0, 4.0, 6.0)[k] - 1.2 * (_hash(XX, 0 * XX + k, 5) > 0.8), 2))
    t = y - 3 - up
    edge = x0 + 5 + (YY - t) * 0.7
    on = (YY >= t) & (YY <= y + 2) & (XX >= edge) & (XX <= x1 + 1 + (YY > t + 2)) & ~((YY == t) & (XX > x1 - 1))
    T.put(on, 'nd_cloth_white', whole(6.4 - 0.3 * (YY - t) + 0.8 * (YY == t), 2))
    for i in (9, 13):
        T.put(on & (XX == np.round(x0 + i + (YY - t) * 0.35)), 'nd_paint_blue', 5.0)


# the freckles: where on the round (-1 to 1), how large, how dark. By hand, uneven, thicker at one side
SPOTS = [(-0.62, -0.20, 1, 3.4), (-0.38, 0.40, 2, 3.0), (-0.28, 0.52, 2, 3.8), (-0.18, -0.50, 1, 4.4), (0.06, 0.10, 1, 3.6), (0.40, 0.62, 2, 3.6), (0.46, -0.34, 2, 3.0), (0.60, -0.24, 2, 4.0), (0.72, 0.30, 1, 3.4),
         (-0.76, 0.24, 1, 4.6), (-0.04, 0.80, 2, 3.4), (0.26, -0.70, 1, 3.8), (0.30, 0.20, 1, 5.2), (-0.52, 0.06, 2, 5.4), (0.12, 0.44, 2, 5.4), (-0.52, -0.56, 1, 4.6), (0.80, 0.02, 1, 5.0), (0.02, -0.26, 2, 5.4)]


def freckles(T, on, at, brown):
    """Brown freckles; `at` turns a place on the round into a pixel."""
    for u, v, big, tone in SPOTS:
        x, y = at(u, v)
        for i in range(big):
            c, r = int(round(x)) + i, int(round(y))
            if 0 <= c < N and 0 <= r < N and on[r, c]:
                T.dot(c, r, 'nd_freckle', tone + 0.4 + 4.0 * (1 - brown))


def flat(T, art, p, where, r, brown, part=1.0):
    """A round lying on the griddle or the board, half its width r."""
    x, y, a, b = PLAN[art][where]
    on = oval(x, y - 0.3, r + 0.3, r * (b - 1.0) / R + 0.2)
    on &= YY >= y - 0.3 + (1 - 2 * part) * b
    T.put(on, 'nd_dough', whole(4.5 + 0.6 * (vn(XX / 3.0, YY / 1.5, 1.0, 21) - 0.5) + 0.8 * (on & ~shifted(on, 0, 1)) - 1.2 * (on & ~shifted(on, 0, -1)), 2))
    if brown:
        freckles(T, on, lambda u, v: (x + u * R, y + v * (b - 1.0)), brown)
    return on


def way(art, p):
    return HANG[p] if art else FACE_HANG.get(p, HANG[p])


def kid_x(art, p):
    return KID_X[p] if art else FACE_KID.get(p, KID_X[p])


def kid_row(art, p):
    """The first row of the child's head: at the board the child bends down to it in the art, and on the face, where it lies just under the shoulders, stands up tall over it."""
    return PLAN[art]['kid'] + ({24: 1, 25: 1, 26: 1} if art else {17: -1, 18: -2, 19: -3, **{q: -4 for q in range(20, 30)}, 30: -3, 31: -2, 32: -1}).get(p, 0)


def hung(T, art, p, shade):
    """A round hanging over the stick, its hem a little uneven; before the window it lets the light through, and the dark shape of whoever stands behind it. Returns the stick's row."""
    x, down, off = way(art, p)
    s = hang_row(art, p)
    y = YY - s
    hem = np.array([0.0, 0.6, 1.0, 0.4, -0.6, -1.0, -0.3, 0.8])[(XX - x).astype(int) % 8] * np.clip(y / 5.0, 0, 1)
    tight = 1.0 - 0.12 * np.clip(1 - y / 6.0, 0, 1) * (off < 3)                   # gathered a little at the stick
    front = (y >= 0) & (np.abs(XX - x) <= tight * np.sqrt(np.clip(R * R - (y - hem - off) ** 2, 0, None))) & (y <= R + off - 0.4 + hem)
    back = (y >= 0) & (np.abs(XX - x) <= np.sqrt(np.clip(R * R - (y + off) ** 2, 0, None))) & (y <= R - off)
    if p == 25:                                                               # it comes to rest on the plate
        front &= YY <= PLAN[art]['stack'] + 2
    brown = BROWN.get(p, 0)
    fold = np.select([XX == x - 8, XX == x - 7, XX == x + 8, XX == x + 9, XX == x - 1 + (y > 6)], [-1.0, 0.5, -1.0, 0.5, -0.8 * (down > 0.6)], 0.0) * (y > 1)
    if down < 0.7:                                                            # the light comes through it
        v = 6.3 + 0.7 * (vn(XX / 4.0, YY / 3.0, 1.0, 31) - 0.5) - 1.0 * back + fold - 0.9 * (front & ~shifted(front, 0, -1))
        T.put(front, 'nd_lefse', whole(v, 2))
        core = shade & shifted(shade, 1, 0) & shifted(shade, -1, 0) & shifted(shade, 0, 1) & shifted(shade, 0, -1)
        T.put(front & shade, 'nd_lefse', whole(np.where(core, 3.4, 4.6) + 0.7 * fold - 0.5 * back, 2))      # a shadow in the dough, soft at its edge, the folds running through it
    else:
        T.put(front, 'nd_dough', whole(4.5 + fold + 0.9 * (y == 0) - 1.2 * (front & ~shifted(front, 0, -1)), 2))
    if brown:
        freckles(T, front, lambda u, v: (x + u * R, s + v * R), brown)
    return s


GRANSKIN, KIDSKIN = 4.0, 6.6


def ink(v, hair, light):
    return dict(s=('nd_skin', v), l=('nd_skin', v + 0.7), S=('nd_skin', v - 0.8), n=('nd_skin', v + 0.9), m=('nd_skin', v - 2.2), c=('nd_skin', v - 0.8), d=('nd_skin', v - 1.7), e=('nd_hair', 0.0), h=hair, H=light, x=('nd_skin', 0.6), k=(hair[0], hair[1] - 1.4))


def gran_head(T, x, y, look):
    rows = [list(r) for r in GRAN]
    if look == 'down':
        rows[6][10], rows[7][10] = 'd', 'e'
    if look == 'glad':
        rows[10][10], rows[9][10] = 'm', 'S'
    if look == 'puff':
        rows[6][10] = 'd'
        rows[9][9] = rows[9][10] = rows[10][8] = rows[10][9] = 'l'
        rows[10][10], rows[10][11] = 's', 'm'
    T.sprite([''.join(r) for r in rows], x, y + len(rows) - 1, ink(GRANSKIN, ('nd_silverhair', 4.6), ('nd_silverhair', 6.0)))


GRANBONE, KIDBONE = 10.5, 10.0            # half an arm, shoulder to elbow and elbow to the middle of the hand, the same for both arms and in every pose
NEAR = 0.75                               # how much of its length a forearm shows that comes toward us over the counter


def elbow(a, h, side, bone, fore=1.0):
    """The elbow between shoulder a and hand h: below and before the line between them for side 1 when the hand is up, behind it when it is down. The build stops when the hand is out of reach."""
    dx, dy = h[0] - a[0], h[1] - a[1]
    far, low = np.hypot(dx, dy), bone * fore
    assert bone - low <= far <= bone + low + 0.05, ('out of reach', a, h, round(float(far), 1))
    along = (bone ** 2 - low ** 2 + far ** 2) / (2 * far)
    out = side * np.sqrt(max(bone ** 2 - along ** 2, 0))
    return a[0] + (dx * along - dy * out) / far, a[1] + (dy * along + dx * out) / far


def arm(T, a, h, side, bone, name, v, tone, hand=True, fore=1.0, behind=None):
    """A sleeve pushed up below the elbow, its pale cuff, a bare forearm and a hand whose middle is h. `behind`: the row of an edge that hides what is below it."""
    b = np.array(elbow(a, h, side, bone, fore), float)
    a, h = np.array(a, float), np.array(h, float)
    d = (h - b) / np.hypot(*(h - b))
    c, m = h - 0.4 * d, b + (h - b) * 0.45
    see = YY >= 0 if behind is None else YY < behind
    solid(T, thick(a, b, 2.4, 2.1) & see, name, v)
    solid(T, thick(m, c, 1.3, 1.1) & see, 'nd_skin', tone)
    solid(T, (thick(a, b, 2.4, 2.1) & ~thick(m, c, 2.1, 1.9) | thick(b, m, 2.0, 1.8)) & see, name, v)
    T.put(thick(m, m + d * 0.4, 1.7, 1.7) & see, name, v + 2.4)
    if hand:
        solid(T, thick(c, c + d * 0.8, 1.6, 1.5) & see, 'nd_skin', tone + 0.5)


# an open hand held up, its thumb to the left
HAND = ['.s.s.',
        '.s.ss',
        '.ssss',
        'sssss',
        '.sss.',
        '.cs..']


def gran(T, art, p):
    """The grandmother behind the counter at the left, turned to the round."""
    q = PLAN[art]
    x, y = gran_at(art, p)
    k = q['top']
    on = poly([(x + 1, y + 13), (x + 9, y + 13), (x + 13, y + 16), (x + 13, k + 1), (0, k + 1), (0, y + 15)])
    solid(T, on, 'nd_cloth_plum', 4.0)
    bib = box(x + 3, y + 17, x + 12, k) | box(x + 3, y + 13, x + 3, y + 17) | box(x + 10, y + 13, x + 10, y + 17)
    T.put(bib, 'nd_cloth_green', whole(5.8 + 0.6 * (YY == y + 17) - 0.7 * (XX == x + 3), 2))
    T.put(box(x + 4, y + 12, x + 8, y + 13), 'nd_skin', GRANSKIN - 0.8)
    gran_head(T, x, y + (1 if p == 15 else 0), GRAN_LOOK[p])


LEAN = {True: {14: 1, 15: 3, 16: 1, 21: 1, 22: 2, 23: 3, 24: 4, 25: 4, 26: 4, 27: 4, 28: 3, 29: 3, 30: 2, 31: 2, 32: 1}, False: {14: 1, 15: 3, 16: 1, 26: 1, 27: 2, 28: 2, 29: 2, 30: 1}}
DIP = {23: 1, 24: 1, 25: 1, 26: 1, 27: 1, 28: 1}                                                                              # rows she bends down in the art, where the board lies lower


def gran_at(art, p):
    """The first column of her head and its first row: she leans in to blow, and to reach over the board."""
    return 4 + LEAN[art].get(p, 0), PLAN[art]['gran'] + (DIP.get(p, 0) if art else 0)


def grip(T, x, y, tone):
    """A hand closed round the stick."""
    T.sprite(['.ss.', 'ssss', 'sssc', '.cc.'], x - 1, y + 2, dict(s=('nd_skin', tone + 0.5), c=('nd_skin', tone - 0.5)))


def gran_stick(T, art, p):
    """The stick, long, thin and flat. Gives its row, the column of the hand on it and whether that is the hand of the far arm."""
    q = PLAN[art]
    gx, y = gran_at(art, p)
    gy = q['grid'][1]
    rest = gy - (8 if art else 6)                                             # the stick's place between the griddle and her
    if p in HANG or p in (20, 22, 26):
        x = {20: 21, 22: 21, 26: 45 if art else 47}.get(p, (way(art, p)[0] if p in HANG else 0))
        s = {20: rest + (1 if art else 2), 22: rest + 1, 26: q['board'][1] - (7 if art else 4)}.get(p) or hang_row(art, p)
        hx = max(x - 18, gx + 14 if s < y + 14 else 9)                          # beside her face her hand stays in front of it
        hx -= 2 * (p == 25 and not art)                                         # close to the sleeve that comes up from behind the counter
        x0 = hx - 1
        T.put(box(x0, s, x + 15, s), 'nd_timber', 7.6)
        T.put(box(x0, s + 1, x + 15, s + 1), 'nd_timber', 5.2)
        return s, hx, p < 7 or p > 25
    T.put(box(0, rest, 27, rest), 'nd_timber', 7.6)
    T.put(box(0, rest + 1, 27, rest + 1), 'nd_timber', 5.2)
    return rest, 11 if art else 9, False


def hang_row(art, p):
    q = PLAN[art]
    return int(round(q['high'] + (q['grid'][1] - 11 - q['high']) * way(art, p)[1]))


def child(T, art, p, flour):
    """The child: braids, a red jumper with cream stripes, a cobalt apron; flour on hair, shoulders, apron and the tip of the nose."""
    q = PLAN[art]
    x, y, k = kid_x(art, p), kid_row(art, p), q['top']
    look = KID_LOOK[p]
    on = poly([(x - 4, y + 13), (x + 5, y + 13), (x + 7.5, y + 15.5), (x + 7.5, k + 1), (x - 6.5, k + 1), (x - 6.5, y + 15.5)])
    solid(T, on, 'nd_cloth_red', 4.4)
    T.put(on & ((YY - y) % 3 == 0), 'nd_wool', 7.0)
    for side, out in ((-1, 0), (1, 1)):                                       # the arms that hang down behind the counter
        if not 19 <= p <= 28 and (side < 0 or 15 <= p <= 18):
            solid(T, thick((x + 5 * side + out, y + 16), (x + 6.4 * side + out, y + 21), 1.7, 1.6) | thick((x + 6.4 * side + out, y + 21), (x + 5.5 * side + out, k + 1), 1.6, 1.5), 'nd_cloth_red', 4.6)
    T.put(box(x - 4, y + 17, x + 4, k) | box(x - 4, y + 13, x - 4, y + 17) | box(x + 4, y + 13, x + 4, y + 17), 'nd_cobalt', whole(3.8 + 0.6 * (YY == y + 17), 2))
    T.put(box(x - 2, y + 12, x + 2, y + 13), 'nd_skin', KIDSKIN - 0.8)
    side = look in ('side', 'shut') or look == 'glad' and p == 16
    rows = [list(r) for r in (CHILDSIDE if side else CHILD)]
    if side:
        if look == 'shut':
            rows[6][2] = 'd'
        if look == 'glad':
            rows[10][1], rows[9][2] = 'm', 'c'
    else:
        if look == 'down':
            for i in (3, 7):
                rows[7][i], rows[8][i] = 'c', 'e'
        if look == 'hand':
            rows[7] = list('.hsesslseh.')
        if look == 'glad':
            rows[10][4] = rows[10][5] = rows[10][6] = 'c'
            rows[9][3] = rows[9][7] = 'c'
        if look == 'up':
            rows[10][5] = 'm'
    hair, light = ('nd_hair', 1.0), ('nd_hair', 2.6)
    leg = dict(h=hair, H=light, y=('nd_paint_yellow', 5.6))
    if side:
        T.sprite(TAIL, x + 5, y + 8, leg)
    else:
        T.sprite(TAIL, x + 5, y + 8, leg)
        T.sprite(TAIL, x - 7, y + 8, leg, flip=True)
    T.sprite([''.join(r) for r in rows], x - 5, y + len(rows) - 1, ink(KIDSKIN, hair, light))
    if flour:
        for n, (i, j, v) in enumerate(FLOUR):
            if (n * 7) % len(FLOUR) < flour * len(FLOUR) and not (side and i < 0 and 2 < j < 9):
                T.dot(x + i, y + j, 'nd_drift', v)
        if flour > 0.5:
            T.dot(x - 5 if side else x, y + (7 if side else 8), 'nd_drift', 8.8)


# where the flour lies: columns from the middle, rows from the crown
FLOUR = [(-3, 0, 8.4), (-2, 0, 8.8), (-1, 0, 8.8), (0, 0, 8.6), (1, 0, 8.4), (-3, 1, 8.8), (-2, 1, 8.8), (-1, 1, 8.8), (0, 1, 8.8), (-3, 2, 8.2), (-2, 2, 8.4), (3, 1, 8.6), (4, 2, 8.4), (3, 2, 8.8), (2, 1, 8.8), (4, 3, 8.2), (0, 2, 8.0), (-4, 3, 8.0), (-3, 4, 7.6), (4, 5, 8.0),
         (6, 5, 8.4), (7, 6, 8.0), (-6, 15, 8.6), (-5, 14, 8.8), (-4, 14, 8.0), (-5, 15, 8.0), (5, 14, 8.6), (4, 14, 8.8), (6, 15, 8.0), (-6, 16, 8.0),
         (-3, 18, 8.4), (-2, 18, 8.6), (-2, 19, 8.0), (1, 20, 8.4), (2, 20, 8.4), (2, 21, 8.0), (3, 18, 8.0), (-1, 22, 8.0), (-3, 23, 8.0), (0, 17, 7.6)]


def child_hand(T, art, p):
    """The hand held up behind the round, open and waving; a fist when it comes."""
    x, y = kid_x(art, p), kid_row(art, p)
    sw = {2: 1, 3: 1, 12: 1}.get(p, 0)
    arm(T, (x + 6, y + 17), (x + 11, y + 11), 1, KIDBONE, 'nd_cloth_red', 4.8, KIDSKIN, hand=False)
    rows = HAND if p <= 28 else ['.....', '.....', '.sss.', '.ssss', '.sss.', '.cs..']
    T.sprite([r[1:] + '.' if sw and j > 3 else r for j, r in enumerate(rows)], x + 9 + sw, y + 13, dict(s=('nd_skin', KIDSKIN + 0.5), c=('nd_skin', KIDSKIN - 0.6)))


def pin_row(art, p):
    _, y, _, b = PLAN[art]['board']
    return int(round(y + PIN[art][p] - 1)) if p in PIN[art] else int(y - b - 1)


def pin(T, art, p):
    """The grooved rolling pin: on the board under two hands, or lying behind it."""
    x, r = PLAN[art]['board'][0], pin_row(art, p)
    T.put(box(x - 7, r + 2, x + 8, r + 2), 'nd_timber' if p not in PIN[art] else 'nd_dough', 3.8)
    T.put(box(x - 10, r, x + 10, r), 'nd_cloth_red', 5.0)
    T.put(box(x - 7, r - 1, x + 7, r + 1), 'nd_timber', whole(np.select([YY == r - 1, YY == r], [8.8, 8.6], 8.0) - 0.8 * (XX % 2 == 0), 2))
    return r


def child_arms(T, art, p, r):
    """What the child's hands do at the board: the ball, the pin, the flour."""
    q = PLAN[art]
    x, y = kid_x(art, p), kid_row(art, p)
    bx, by = q['board'][:2]
    left, right, rest = (x - 5, y + 17), (x + 6, y + 17), q['top'] + (3 if art else 5)
    if 22 < p < (27 if art else 26):
        hands = (bx - 9, r - 0.5), (bx + 9, r - 0.5)
    elif p == 22:
        hands = (bx - 3, by - 2.5), (bx + 3, by - 2.5)
    elif p == 20:
        hands = (x - 6, rest), (60, q['top'] + 3) if art else (61.5, q['top'] + 2.5)
    elif p == 21:
        hands = (x - 6, rest), (55, q['top'] + 5) if art else (53, q['top'] + 7)
    elif p in (19, 26, 27, 28):
        hands = (x - 6, rest), (x + 6, rest)
    else:
        return
    for a, h, side in zip((left, right), hands, (1, 1 if p == 20 else -1)):    # elbows out, but for the hand in the bowl
        short = np.hypot(h[0] - a[0], h[1] - a[1]) < KIDBONE * 1.6
        arm(T, a, h, side, KIDBONE, 'nd_cloth_red', 4.8, KIDSKIN, fore=NEAR if short else 1.0)


def bowl(T, art):
    """The bowl of flour at the right edge."""
    y = PLAN[art]['top'] + (1 if art else 0)
    T.put(box(59, y, 63, y), 'nd_drift', 8.0)
    T.put(box(58, y + 1, 63, y + 4) & ~((YY == y + 4) & (XX < 60)), 'nd_cloth_teal', whole(4.4 - 0.5 * (YY - y - 1) + 1.0 * (YY == y + 1), 2))


# the cloud of flour: pose: its puffs (column, row from the child's crown, radius, how thick)
CLOUD = {15: [(41, -1, 2.6, 0.75), (44, 2, 2.2, 0.6), (38, -1, 1.4, 0.6)], 16: [(44, 2, 3.4, 0.7), (48, 6, 3.4, 0.6), (43, 8, 1.6, 0.5)], 17: [(49, 14, 3.8, 0.45), (52, 19, 3.2, 0.4)], 18: [(51, 28, 4.6, 0.35)]}
# grains that fall from the waving hand: (column from the middle, first row, pose it starts)
GRAINS = [(8, 14, 0), (11, 15, 1), (9, 16, 2), (7, 13, 3), (12, 15, 4), (4, 17, 2), (-1, 19, 4), (10, 18, 5)]


def powder(im, art, p):
    """Flour in the air, over everything."""
    q = PLAN[art]
    white = colours('nd_drift', np.array(8.8))
    for x, y, r, a in CLOUD.get(p, ()):
        d = np.hypot(XX - x, (YY - q['kid'] - y) * 1.1) + 1.3 * (vn(XX / 1.7, YY / 1.7, 1.0, p) - 0.5)
        k = (np.clip(r + 0.7 - d, 0, 1) * a)[..., None]
        k = np.round(k * 6) / 6 * (1 if art else (YY >= 28)[..., None])
        im = im * (1 - k) + white * k
    if p <= 6:                                                                # from the waving hand: dark behind the round, white below it
        for x, y, t in GRAINS:
            x, y = 36 + x, q['kid'] + y + 3 * (p - t)
            if t <= p and y < q['top']:
                im[y, x] = 0.25 * im[y, x] + 0.75 * white if y > hang_row(art, p) + 16 else 0.62 * im[y, x]
    if p in (21, 28, 29):                                                     # on to the board
        for n in range(9):
            x, y = 49 + (n * 7) % 11, q['top'] + 6 + (n * 5 + p) % (9 if art else 6)
            im[y, x] = 0.25 * im[y, x] + 0.75 * white
    return im


def steam(im, art, p):
    """Two thin threads from the griddle while a round lies on it."""
    if p < 11 or p > 24:
        return im
    x, y, _, b = PLAN[art]['grid']
    much = min(1.0, (p - 10) / 3, (25 - p) / 3)
    for x0, high, ph in ((x - 5, 19 if art else 14, 0), (x + 5, 15 if art else 11, 3)):
        h = y - 2 - YY
        c = x0 + 1.6 * np.sin((h + p * 1.0) * 2 * np.pi / 12 + ph) * np.clip(h / 5, 0, 1)
        k = np.clip(1.3 - np.abs(XX - c), 0, 1) * np.clip(h / 3, 0, 1) * np.clip((high - h) / 6, 0, 1) * (h >= 0) * 0.42 * much
        k = (np.round(k * 10) / 10)[..., None]
        im = im * (1 - k) + np.array([244, 240, 230.0]) * k
    return im


def scene(k, art):
    """One picture: the k-th of the loop's 32."""
    p = ORDER[k % BEATS]
    q = PLAN[art]
    T = Tones()
    room(T, art, p)
    base = T.copy()
    U = Tones()
    child(U, art, p, DUSTY.get(p, 0))
    if p <= 14 or p > 28:
        child_hand(U, art, p)
    kid = U.step >= 0
    for i, name in enumerate(U.names):
        T.put(kid & (U.name == i), name, U.step)
    gran(T, art, p)
    low = YY >= q['top']                                                      # the counter covers what stands behind it
    for i, name in enumerate(base.names):
        T.put(low & (base.name == i), name, base.step)
    bowl(T, art)
    griddle(T, art)
    board(T, art, p)
    if p not in PIN[art]:                                                          # the pin lies behind the stack
        pin(T, art, p)
    if p == 25:                                                               # the finished round goes in under the towel
        hung(T, art, p, kid)
    stack(T, art, p)
    if p in DOUGH:
        flat(T, art, p, 'board', DOUGH[p], 0, 0.6 if p == 27 else 1.0)
    if p in FLAT:
        flat(T, art, p, 'grid', R, BROWN.get(p, 0), FLAT[p])
    r = pin(T, art, p) if p in PIN[art] else pin_row(art, p)
    child_arms(T, art, p, r)
    s, hx, far = gran_stick(T, art, p)
    if p in HANG and p != 25:
        hung(T, art, p, kid)
    gx, y = gran_at(art, p)
    near, top = (gx + 3, y + 17), q['top']
    plum = (1, GRANBONE, 'nd_cloth_plum')
    over = 1.0 if art else NEAR
    if far and p not in range(1, 4):                                          # the near hand rests on the counter
        arm(T, near, (gx + 10, top) if art else (gx + 4.5, top + 1.5), *plum, 4.8, GRANSKIN, fore=over)
    arm(T, (gx + 12, y + 17) if far else near, (hx + 0.5, s + 0.5), *plum, 4.4 if far else 4.8, GRANSKIN, hand=False, fore=over if s >= top else 1.0, behind=top if s < top and (art or p in (9, 10, 25)) else None)
    grip(T, hx, s, GRANSKIN)
    if p in range(1, 4):                                                      # she waves back
        arm(T, near, (gx + 9, y + 22), *plum, 5.2, GRANSKIN, hand=False)
        T.sprite(HAND, gx + 7 + (p == 2), y + 24, dict(s=('nd_skin', GRANSKIN + 0.8), c=('nd_skin', GRANSKIN - 0.6)))
    im = np.zeros((N, N, 3))
    T.lay(im)
    return steam(powder(im, art, p), art, p)


# The 240 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '1280 0E80 2080 1980 7780 8880 1C80 8480 9080 1E80 9280 9880 1F80 1780 2880 2880 2A80 3680 2E80 3180 3D80 3680 2680 2F80 3A80 6080 B480 3C80 3F80 4B80 4380 3B80 4780 4480 B880 AE80 4580 3280 3480 4680 6C80 BA80 4680 7880 B480 4B80 8880 5080 5380 8480 BB80 5680 4880 4D80 5880 8480 B980 5C80 2680 3180 5F80 6380 7680 6280 9E80 5880 6380 5180 5280 6580 3980 7D80 6680 3480 3080 6680 4880 3C80 6780 5F80 6780 6980 9080 BE80 6B80 7580 8380 6B80 8C80 B480 6F80 9080 B880 7080 4080 8680 7180 A680 6680 7280 5280 4180 7380 A880 6380 7480 9480 BB80 7580 3E80 3380 7680 6980 6B80 7A80 9880 BE80 7C80 4880 9080 7E80 5C80 4680 7F7F 9D7F C080 7F80 6280 5280 7F80 AE80 7480 8080 7180 6F80 8080 8480 9480 8080 B080 7080 8380 6E80 5780 8480 4980 3680 8480 A180 C380 8580 8880 8B80 8880 5683 9A7E 8980 3D80 3280 8980 A57F C67E 8A80 6B80 5680 8A80 9E80 C280 8B80 8480 8680 8C80 7280 6280 8D80 B780 7D80 8E7F AA7F C880 8E80 B780 8380 9080 9680 9C80 9080 A480 C680 9280 7580 6080 9380 5480 3980 9480 6380 A380 967C A982 C97C 9680 7A80 6680 9780 7080 5C80 9780 AE80 C880 9906 8157 72D0 9980 9E80 A280 9A80 8A80 7C80 9C00 B080 C9C0 9C80 BF80 9180 9D80 6380 4A80 9D80 9680 9680 A053 B4E4 CCA1 A060 708F AC60 A080 6680 3480 A180 7480 3F80 A180 8880 7680 A280 5E80 3C80 A280 7C80 5980 A280 7C80 6480 A280 A680 B080 A380 9480 8780 A480 2B80 3680 A680 7380 5C80 A680 8D80 7B80 A680 9577 847D A880 B880 D280 A92A BA9C CD9C A980 7480 4580 AA80 8080 5080 AB80 8880 6780 AC80 7080 3880 AC80 7E80 B680 AC80 9E80 9180 AD80 9780 8680 AD80 BC80 D47E AE80 8780 6C80 AE80 B980 CD80 AF80 6C80 4680 AF80 8880 5B80 AF80 8880 6280 AF80 A880 A580 B080 8280 6D80 B080 9279 727B B231 BF44 D11D B280 8C80 6180 B280 A080 8C80 B380 9380 7580 B480 3080 3680 B480 5A80 3880 B480 7A80 4180 B680 7980 5680 B6ED C36D D0B6 B880 8880 4280 B880 8C80 BE80 B8A4 C4DB D712 B96A A880 95A6 B980 9280 7480 BA80 9280 7E80 BA80 9980 7180 BA80 9D80 7C80 BB80 8A80 6F80 BB80 9980 7880 BB80 9F80 8380 BC4F C81E D336 BC7F 947F 6B7F BC80 7980 4F80 BC80 8580 4A80 BD80 8680 6680 BD80 BE80 BA80 BE80 9380 5380 BE80 A380 8780 BE80 AC80 9480 BF19 B019 9DE6 BF80 3A80 3980 BF80 7380 5480 C106 9D80 7757 C280 9080 5A80 C280 9A80 5D80 C280 C380 BE80 C2E4 CBEF D632 C380 9880 8080 C380 9B80 C680 C381 CE80 DC7D C3EE AA9B 9111 C480 9080 5380 C480 9380 7680 C480 9E80 7C80 C480 B680 C280 C499 A867 8570 C4AD 9D5B 6376 C780 9180 6D80 C880 A080 7480 C880 B680 9E80 C880 C880 C380 C880 D180 DD80 C93D BB3D A953 C980 8680 5880 CA80 4380 3C80 CA80 A780 7480 CB80 A080 8680 CC80 9A80 5C80 CC80 A880 8480 CC80 B096 9096 CCE5 D320 D738 CD80 9D80 7C80 CD80 AB80 7880 CD9C C12A B047 CE80 AA80 CE80 CE80 B380 8E80 CE80 CD80 C780 CFE6 D5C8 D94B D080 A380 6A80 D080 B280 8480 D080 BF80 C480 D0C9 ACED 8812 D17D C17E A882 D280 AE80 8180 D280 B980 9780 D280 B980 9C80 D28D D748 DAE5 D380 D280 CC80 D400 C800 B8FF D480 B280 8D80 D55B D9C1 DB54 D580 4C80 3F80 D67F DB7F E07E D680 9480 6280 D680 BF80 A080 D780 CA80 B580 D872 BE56 988D D880 B480 8580 D880 B980 9280 D9C9 C612 AAA4 DA80 CC7F B280 DC80 BB80 8E80 DC80 BC80 9680 DC80 C880 C680 DD80 CF80 B780 DE80 A080 7080 DE80 C67F A180 DF6A E07E E070 E044 D2CE BB93 E080 5680 4280 E080 CA80 A880 E35B E336 DEED E386 CD80 AA83 E451 D84C C38F E480 C680 9E80 E499 CFE6 B033 E598 D398 B680 E65B DD28 CE12 E680 AC80 7E80 E7B0 D7A4 BCE1 E83A E5FC E0E4 E880 D280 C880 E880 D480 B380 E980 CE80 A880 EA80 D780 B880 EB8D C572 BA80 EC6B DD42 C257 EC80 7680 5A80 EE5B E35B CFED EE6B DC72 BC86 EE80 B880 8C80 EE80 D680 B280 EEBB E0CE C780 EF93 E76C D820 F080 BA80 4180 F0A7 EAA8 E095 F480 D280 C280 F480 E080 CD80 F480 EE80 E285 F67E F07E E47E F680 C480 9A80'.split()]).reshape(-1, 3)


def hold(im):
    """Every pixel in the nearest of the held colours."""
    near = ((im[..., None, :] - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin(-1)
    return HELD[near] // 256


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: hold(np.clip(scene(p, art), 0, 255).round()) for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'lefse')


if __name__ == '__main__':
    skies = {'gold wall': [(y, pk.shade('nd_goldwall', s)) for y, s in ((4, 4.25), (25, 4.25))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
