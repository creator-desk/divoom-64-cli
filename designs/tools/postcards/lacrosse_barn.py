"""lacrosse-barn: Off the Barn Wall. A girl practises with a lacrosse stick against a red barn at dusk, and in the end it is a goat that sends the ball back; Maryland, held for 6 May 2029, on a 64x64 LED panel.

The picture. The big plain gable of a red barn with one lamp just lit, a dark loft door high up in it with some hay in the corner, the last light of the day low behind the roof. On the grass a girl of eleven with a black ponytail, a grey hoodie and green shorts, a stick with a net pocket at its end, and a white ball between her and the wall.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). She throws, the ball flies away from us to the wall, knocks on the boards and comes back, and she catches it. The next throw is higher and goes straight in at the loft door. Nothing. She takes the stick back over her shoulder, puts her feet together and looks up. A white goat comes out of the dark with some hay in its mouth, chews, looks down at her, looks right and left, and pushes the ball over the sill with its nose. It falls, bounces once, and she has it in the net.

How the loop closes. The goat stays to see what this was about. She throws again, close by the sill, and it follows the ball with its head, there and back. Its hay is eaten, so it goes in for more while she catches, and that is why the door is dark and empty again when the next throw comes. The ball is seen all the way, but for the pause inside. That it flies away from us and not along the wall is told by its size, 3 px across by the net and 2 at the wall, and by its shadow on the boards, which comes nearer with each step until the two meet and the boards behind light up.

The face. The light text pair stands on the deep upper sky; the barn is drawn lower and its roof begins under the date, so the peak, the lamp, the door and everybody in the picture stay in row 26 and below. The art version raises the roof by 24 rows and the sill of the loft door by 17, to nearly its true height.

Facts, each from a page that was read. Maryland State Archives, Maryland Manual On-Line: lacrosse is the state's team sport since 1 October 2004 (Chapter 272, Acts of 2004); Native peoples had played it for centuries when it was first written about in 1636. National Museum of the American Indian, its magazine: for the Haudenosaunee, whose game it is with other Native nations, lacrosse is a gift from the Creator, and they play it at home and as a nation of their own abroad; this picture shows only a practice ball and a barn. US Lacrosse, Girls' Youth Rulebook 2017: a stick measures 90 to 110 cm over all, the head is three-cornered and widens from the ball stop to its end, and match balls for girls are yellow, lime green or bright orange; a practice ball may be any colour, and here it is white because the wall is red. National Operating Committee on Standards for Athletic Equipment, standard ND049: ball 7.75 to 8 inches round, 6.3 to 6.5 cm across. Southern Pine Association, barn plans of 1923 (kept by the Washington State Department of Archaeology and Historic Preservation), measured in the drawing of a barn 30 feet wide: the loft door in the gable about 4.4 feet wide and 5 high with its frame, the sill about 9.7 feet above the ground. Pennsylvania Historical and Museum Commission, field guide to barns: a hay door is a large opening in the upper gable for loading the loft.

Sizes. The girl is 19 px for about 1.5 m, 12.7 px to the metre. Her stick would be 12.7 px at one metre and is 17 along its slant, its head 5 across where life would show 2 or 3, so that a net can be seen; the ball is 2 or 3 px where life would show 1. The barn stands farther off: on the art version the sill is 28 rows above the ground for 3 m, 9.5 px to the metre, and the door 14 wide and 14 high with its frame, where life would be 13 and 14. On the face the sill is only 11 rows up, about two fifths of that, to leave the sky to the clock. The goat's head and neck are 12 rows high with the horns, 11 on the face, about twice life.

Where it departs from them. Barn doors with crossed braces, windows and a ventilator are left out, because they make crosses and stop the ball. The lamp lights only the wall. A player of eleven would scoop a ball off the grass; here she takes it as it bounces up, because a stick laid low reads as a broom.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'lacrosse-barn'
FRAMES, SPEED = 48, 200
META = {"title": "Off the Barn Wall", "category": "nature",
        "description": "Dusk on a Maryland farm, the lamp just lit. A girl throws a ball at the side of a big red barn with her lacrosse stick, and the wall throws it back every time, until one throw goes straight in at the loft door. Nothing. Then a goat looks out, chewing, looks left and right, and nudges the ball over the sill with its nose. It stays for the next throw, too, and follows the ball with its whole head, there and back. "
                       "#maryland #lacrosse #barn #goat #pixelart"}
# the series' text pair for deep skies, shade, dusk and night: clock, date
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'md_shedlamp': pk.make_ramp(['#0C1220', '#2A2224', '#5E4030', '#A87840', '#ECC070', '#FFF6CC']),
    'md_loftdusk': pk.make_ramp(['#161A36', '#2C2E52', '#5C4C6E', '#A07482', '#E2A890', '#FFE6C4']),
    # ---- carried over through Missouri's opener from earlier series, colours unchanged
    'md_fencewhite': pk.make_ramp(['#30547C', '#668EB0', '#A2C2D0', '#DCE8E0', '#FEF8DC', '#FFFFF2']),
    'md_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'md_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'md_wadsilver': pk.make_ramp(['#44546C', '#728498', '#A0B0BA', '#CCD4D2', '#ECECE0', '#FFFEF4']),
    'md_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'md_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'md_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'md_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'md_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'md_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'md_cloth_green': pk.make_ramp(['#122830', '#1E4E3E', '#347248', '#629E58', '#A6C884', '#E8F2CC']),
    'md_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'md_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'md_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('md_shedlamp', 'md_loftdusk',)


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


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def sky_steps(stops, rows):
    """The sky's step at each row, from (row, step) stops."""
    return np.interp(rows, [r for r, _ in stops], [v for _, v in stops])


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


# ---- the plan of each version: the gable's peak, its breaks and its eave (column, row), the loft door (left column, upper row, sill), the foot of the wall, the lamp
PLAN = {False: dict(peak=(53, 27), knee=(12, 33), eave=(3, 43), door=(48, 32, 43), foot=54, lamp=(36, 35)),
        True: dict(peak=(50, 3), knee=(18, 13), eave=(4, 31), door=(45, 14, 26), foot=54, lamp=(34, 18))}
WIDE = 12                                                                    # the loft door's width
FEET = 61                                                                    # the row of her shoes
FIRST = 1                                                                    # the pose of the story with which the loop begins


# ---- dusk, the field, the barn
def roof(P, x):
    """The row of the roof's lower edge at a column."""
    (a, b), (c, d), (e, f) = P['peak'], P['knee'], P['eave']
    x = np.where(x > a, 2 * a - x, x)
    return np.interp(x, (e, c, a), (f, d, b))


def dusk(T, art):
    stops = ((0, 1.0), (8, 2.2), (16, 4.0), (26, 6.4), (36, 8.2), (46, 9.2)) if art else ((0, .2), (12, .8), (24, 1.8), (27, 3.6), (31, 6.2), (36, 8.0), (44, 9.2))
    T.put(YY >= 0, 'md_loftdusk', whole(sky_steps(stops, YY), 4))
    wood = 47 + np.round(1.6 * (vn(XX / 2.4, 0 * XX, 1.0, 5) - .5))
    T.put(YY >= wood, 'md_loftdusk', 3.0)


def barn(T, art):
    P = PLAN[art]
    r = np.maximum(roof(P, XX), P['peak'][1] + 1)                            # the ridge ends flat, not in a point
    wall = (YY >= r) & (XX > P['eave'][0]) & (YY <= P['foot'])
    board = np.floor(XX / 4)
    s = 3.8 + .4 * (_hash(board, 0 * board, 3) - .5) - .7 * (XX % 4 == 3)
    lx, ly = P['lamp']
    d = YY - ly - 2
    s = s + np.where(d >= 0, 1.2 * np.exp(-((XX - lx) / (4.5 + .6 * d)) ** 2 - (d / 18) ** 2), 0)
    T.put(wall, 'md_barnred', whole(s, 2))
    T.put(wall & (YY >= P['foot'] - 1), 'md_greystone', 1.6)                 # the stone footing
    T.put((YY >= r - 2) & (YY < r) & (XX >= P['eave'][0] - 1), 'md_steel', 1.6)
    T.put((YY >= r) & (YY < r + 1) & (XX > P['eave'][0]), 'md_wadsilver', 4.6)
    x, y, sill = P['door']
    T.put(box(x - 1, y - 1, x + WIDE, sill), 'md_wadsilver', 4.6)
    T.put(box(x, y, x + WIDE - 1, sill - 1), 'md_loftdusk', .4)
    T.sprite(['...h', '.hhH', 'hHhh'], x + WIDE - 4, sill - 1, {'h': ('md_straw', 4.6), 'H': ('md_straw', 6.0)})
    T.sprite(['.KKK.', '..k..', '.kkk.', 'kkkkk', '.www.'], lx - 2, ly, {'K': ('md_steel', 3.4), 'k': ('md_steel', 1.0), 'w': ('md_shedlamp', 9.0)})


def grass(T, art):
    foot = PLAN[art]['foot']
    T.put(YY > foot - (XX < 6), 'md_mosswool', whole(5.25 + 1.0 * (vn(XX / 3.0, YY / 1.1, 1.0, 21) - .5) - .12 * (YY - foot), 2))


# ---- the goat
GOAT = {'left': ['....KK.kk.',
                 '...K..kk..',
                 '..KK.kk...',
                 '..wwwwww..',
                 '..wewwwbbb',
                 '..wwwwwUbb',
                 '.wwwwwUU..',
                 'nwwwwUUUV.',
                 'nwww.UUUV.',
                 '.ww..UUUV.',
                 '..B..UUUV.',
                 '..B..UUUV.'],
        'down': ['....KK.kk.',
                 '...K..kk..',
                 '..KK.kk...',
                 '..wwwwww..',
                 '..wwwwwbbb',
                 '..wewwwUbb',
                 '..wwwwUU..',
                 '.wwwwUUUV.',
                 '.www.UUUV.',
                 'nwww.UUUV.',
                 'nww..UUUV.',
                 '.wBx.UUUV.',
                 '..B.......']}
CHEW = {'left': ['..ww.UUUV.', '...B.UUUV.', '...B.UUUV.'], 'down': ['nwww.UUUV.', '..wBxUUUV.', '...B......']}   # the jaw to the side
COAT = {'w': ('md_fencewhite', 8.0), 'U': ('md_greystone', 7.6), 'V': ('md_greystone', 6.4), 'b': ('md_dog', 4.4), 'k': ('md_steel', 8.0), 'K': ('md_steel', 6.4), 'e': ('md_hair', 0), 'n': ('md_dog', 4.4),
        'B': ('md_fencewhite', 7.0), 'h': ('md_straw', 6.0), 'x': ('md_loftdusk', 1.6)}   # x: the beard's shadow on the sill
DIM = {**COAT, 'w': ('md_greystone', 4.6), 'U': ('md_greystone', 3.4), 'V': ('md_greystone', 2.8), 'B': ('md_greystone', 3.8), 'b': ('md_dog', 2.6), 'n': ('md_dog', 2.4), 'k': ('md_steel', 4.0), 'K': ('md_steel', 3.0)}   # in the dark behind the door


# ---- the girl, 12 pixels to the metre, on a sheet of her own: looking right, the back of her head on column 20, her shoes on row 40
HEAD = ['..hHHh.',
        '.hHhhhh',
        '.hhhhss',
        '.hhsses',
        '.hssssss',
        '.hssmms',
        '..sssss',
        '..nss..']
HEAD_UP = ['..hHHh.',
           '.hHhhss',
           '.hhhses',
           '.hhsssss',
           '.hssmms',
           '.hsssss',
           '..sss..',
           '..nss..']
TAIL = ['c.', 'hc', 'Hh', 'hh', 'hh', '.h']
INK = {'h': ('md_hair', .8), 'H': ('md_hair', 2.4), 's': ('md_skinolive', 5.2), 'm': ('md_skinolive', 4.4), 'n': ('md_skinolive', 4.4), 'e': ('md_hair', 0), 'c': ('md_coral', 6.0),
       'g': ('md_greystone', 5.0), 'G': ('md_greystone', 3.8), 'a': ('md_greystone', 6.6), 'j': ('md_cloth_green', 4.6), 'J': ('md_cloth_green', 3.4),
       'S': ('md_skinolive', 4.2), 'f': ('md_cloth_white', 8.0), 'F': ('md_cloth_white', 6.4)}
BONE = 2.8


def joint(a, c, side):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 below the way to a hand on the right, -1 above it."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * BONE + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {BONE}')
    h = float(np.sqrt(max(0, BONE ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


# the stick in each pose: the butt (column, row on her sheet), its slope in degrees (90 upright, more: over the shoulder), how far up the lower and the upper hand are,
# the drawing of its head and where the throat lies in it, the elbows' sides
STICK = {'back': ((25, 33), 135, 0, 5.6), 'front': ((25, 32), 45, 1.4, 5.2), 'catch': ((25, 32), 50, 1.4, 5.0), 'rest': ((25, 33), 135, 0, 5.6)}
LONG = 12.0                                                                  # from the butt to the throat of the head
NET = {'back': (['.ww...', 'wn.ww.', 'n.n.w.', '.n.n.w', '..nww.'], (4, 4)), 'front': (['...ww.', '.ww.nw', '.w.n.n', 'w.n.n.', '.wwn..'], (1, 4))}
NET['catch'], NET['rest'] = NET['front'], NET['back']
KIT = {'w': ('md_cloth_teal', 6.4), 'n': ('md_cloth_white', 6.0), 's': ('md_steel', 8.0), 'B': ('md_fencewhite', 10)}
ARMS = []


def girl(T, x, pose, ball=False, up=False, apart=True):
    """Down on the picture with the back of her head on column x."""
    S = Tones()
    S.sprite(['.jjjJJ', '.jjjJJ', '.ss.SS', '.ss.SS', '.ss..SS', '.ff..FF'] if apart else ['.jjjJ', '.jjjJ', '.ssSS', '.ssSS', '.ssSS', '.ffFF'], 20, 40, INK)
    S.sprite(['..gggg', '.ggggg', '.ggggg', '.ggggg', '.GGGGg'], 20, 34, INK)
    S.sprite(HEAD_UP if up else HEAD, 20, 29, INK)
    S.sprite(TAIL, 19, 29, INK)
    (bx, by), deg, lo, hi = STICK[pose]
    c, d = np.cos(np.radians(deg)), -np.sin(np.radians(deg))
    at = lambda r: (bx + c * r, by + d * r)
    K = Tones()
    n = int(np.ceil(LONG * max(abs(c), abs(d))))
    for i in range(n + 1):
        if LONG * i / n < lo - .5:                                           # nothing sticks out under the lower hand
            continue
        q = at(LONG * i / n)
        K.dot(np.floor(q[0] + .5), np.floor(q[1] + .5), *KIT['s'])
    rows, (tx, ty) = NET[pose]
    q = at(LONG)
    hx, hy = int(np.floor(q[0] + c + .5)) - tx, int(np.floor(q[1] + d + .5)) - ty
    K.sprite(rows, hx, hy + len(rows) - 1, KIT)
    if ball:
        for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):
            K.dot(hx + 2 + i + (pose in ('front', 'catch')), hy + 1 + j, *KIT['B'])
    over = pose in ('back', 'rest')
    far, near = (24.4, 31.0), (22.6, 31.6) if over else (23.8, 30.8)
    lower, upper = at(lo), at(hi)
    if over:                                                                 # her hand closes round the end of the shaft
        lower = (lower[0], lower[1] - 1)
    e2, e1 = joint(far, lower, 1), joint(near, upper, -1 if over else 1)     # the far elbow is behind her chest
    S.put(box(24, 31, 25, 31), *INK['G'])
    S.put(along(near, e1, .8 if over else .95) | along(e1, upper, .8), *INK['a'])
    S.put(box(25, 29, 25 if over else 27, 29), *INK['G'])                    # the hood's edge under her chin
    if not over:
        S.dot(24, 31, *INK['G'])
    paste(S, K)
    if over:
        hand(S, lower, 'S', True)
    else:
        S.put(box(25, 31, 26, 31), *INK['S'])                                # one row high, three rows of hoodie under it
    hand(S, upper if not over else (upper[0] - 1, upper[1]), 's')
    ARMS.append((pose, near, e1, upper, far, e2, lower))
    paste(T, S, x - 20, FEET - 40)
    return hx + (3 if pose in ('front', 'catch') else 2) + x - 20, hy + 1 + FEET - 40


def hand(S, at, ink, small=False):
    x, y = int(np.floor(at[0] + .5)), int(np.floor(at[1] + .5))
    for i, j in ((0, 0), (1, 0), (0, 1), (1, 1))[:3 if small else 4]:
        S.dot(x + i, y + j, *INK[ink])


def paste(T, S, dx=0, dy=0):
    """One sheet of tones over another."""
    for v, h in zip(*np.nonzero(S.step >= 0)):
        T.dot(h + dx, v + dy, S.names[S.name[v, h]], S.step[v, h])


def head(T, view, x, foot, right=False, chew=False, hay=0, inside=None, low=False):
    """The goat's head and neck, the last row of the neck on row `foot`; inside: clipped to the dark of the door, as it comes and goes; low: a row shorter, under the lower door of the face."""
    rows = list(GOAT[view])
    if chew:
        rows[len(rows) - len(CHEW[view]):] = CHEW[view]
    if low:
        del rows[8 if view == 'down' else 10]
    S = Tones()
    S.sprite(rows, 30, 40 + (view == 'down'), COAT if inside is None else DIM, right)
    if hay:                                                                  # a stalk of hay in its mouth
        for i, j in ((-1, 0), (-2, 1)):
            S.dot(30 + i, 37 + 2 * (view == 'down') + j, *COAT['h'])
    if inside is not None:
        S.step[~shifted(inside, 30 - x, 40 - foot)] = -1
    paste(T, S, x - 30, foot - 40)


def goat(T, q, art):
    """What it does, pose by pose: comes to the sill with a stalk of hay, chews, looks at her, along the wall both ways, puts its nose to the ball; later it follows the next throw with its head, there and back, and goes in for more hay."""
    x, y, sill = PLAN[art]['door']
    dark = box(x, y, x + WIDE - 1, sill - 1)
    if q in (15, 0):
        head(T, 'left', x + 2, sill + 1, inside=dark, low=not art)
    elif 16 <= q:
        view, dx, right, chew, hay = {16: ('down', -2, 0, 0, 1), 17: ('down', -2, 0, 1, 0), 18: ('left', 1, 1, 0, 0), 19: ('left', -2, 0, 1, 0), 20: ('down', 2, 0, 0, 0), 21: ('down', 0, 0, 0, 0),
                                      22: ('down', -1, 0, 0, 0), 23: ('down', -1, 0, 0, 0), 24: ('down', -1, 0, 1, 0), 25: ('left', -2, 0, 0, 0), 26: ('left', -2, 0, 1, 0), 27: ('left', -2, 0, 0, 0),
                                      28: ('left', -2, 0, 0, 0), 29: ('down', 0, 0, 0, 0), 30: ('left', -2, 0, 0, 0), 31: ('left', -2, 0, 0, 0)}[q]
        head(T, view, x + dx, sill, bool(right), bool(chew), hay, low=not art)


# ---- the ball: three throws to a loop, each begun and ended at the net
HIT = {False: ((43, 40), (54, 38), (44, 37)), True: ((50, 35), (50, 21), (49, 30))}   # where each throw arrives; the second goes in at the door
ARC = {False: 3, True: 10}
OUT = {9: .3, 10: .56, 2: .3, 3: .68, 4: 1, 27: .3, 28: .68, 29: 1}
BACK = {5: .62, 6: .28, 30: .62, 31: .28}


def ball(T, q, art, net):
    """Away from us to the wall and back: large by the net, small at the boards, its shadow on the boards coming nearer until they touch."""
    x, y, sill = PLAN[art]['door']
    hit = HIT[art][0 if q < 7 else 1 if q < 15 else 2]
    t = OUT.get(q, BACK.get(q))
    if t is not None and t < .5 and not art:                                 # the way is short there: clear of the net at once
        t += .14
    red = T.name == T.index('md_barnred')
    if t is not None:
        bx, by = net[0] + (hit[0] - net[0]) * t, net[1] + (hit[1] - net[1]) * t - ARC[art] * t * (1 - t)
    elif q == 11:                                                            # in at the door, farther and in the dark
        T.dot(hit[0], hit[1], 'md_fencewhite', 5.0)
        T.dot(hit[0] + 1, hit[1], 'md_fencewhite', 4.0)
        return
    elif q in (20, 21, 22, 23, 24):
        ground = 57
        bx, by = {20: (x, sill - 2), 21: (x - 1, sill + 2), 22: (x - 2, (sill + ground) / 2 + 2), 23: (x - 4, ground - 1), 24: (x - 9, 47)}[q]
    else:
        return
    bx, by = int(np.floor(bx + .5)), int(np.floor(by + .5))
    if t is not None:
        if t == 1:                                                           # the knock: the two boards behind it
            left = 4 * int((bx - 1) // 4)
            T.lift(box(left, by - 5, left + 7, by + 6) & red, .5)
            T.lift(box(left, by - 3, left + 7, by + 4) & red, .5)
        far = (1 - t) / .7
        sx, sy = bx + 1 + round(4 * far), by + 2 + round(far)
        T.lift(box(sx, sy, sx + 1, sy) & red, -2)
    elif q == 23:
        T.lift(box(bx, by + 2, bx + 2, by + 2), -1.6)
    if t is not None and t < .5:
        T.put(box(bx - 1, by - 1, bx + 1, by + 1), 'md_cloth_white', 6.4)        # its round edge
        T.put(box(bx - 1, by, bx + 1, by) | box(bx, by - 1, bx, by + 1) | box(bx - 1, by - 1, bx, by), 'md_fencewhite', 10)
        return
    for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):
        T.dot(bx + i, by + j, 'md_fencewhite', 10 - (i + j == 2) * 1.4)


POSE = {0: 'catch', 1: 'back', 7: 'catch', 8: 'back', 24: 'catch', 25: 'catch', 26: 'back', **{q: 'rest' for q in range(13, 24)}}
HELD = (0, 1, 7, 8, 25, 26)                                                  # the ball is in the net


def scene(p, art):
    q = (p + FIRST) % BEATS
    T = Tones()
    dusk(T, art)
    barn(T, art)
    grass(T, art)
    T.lift(box(15, FEET + 1, 24, FEET + 1), -1.2)
    goat(T, q, art)
    net = girl(T, 16, POSE.get(q, 'front'), q in HELD, 11 <= q <= 21, apart=POSE.get(q) != 'rest')
    ball(T, q, art, net)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'off the barn wall')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('md_loftdusk', s)) for y, s in ((0, .2), (24, 1.7))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
