"""kolache-kitchen: a grandfather presses his thumb into round after round of dough, a child comes along behind with a spoon of poppy seed, cherry and apricot, and the last one gets far too much; a morning in a farm kitchen near Wilber, Nebraska, on a 64x64 LED panel.

The picture. A long wooden table lies across the panel, and we stand in front of it. On it is a tray with two rows of three rounds, seen a little from above, a plate with three golden ones at the right, and a small bowl of crumbs at the left. Behind it stand a grandfather in a blue shirt with rolled sleeves and a green apron, and on a stool a child in a coral shirt with dark plaits and a teal dish of the three fillings. The wall is deep green; the blue oven has a warm window with the next tray in it, and through the window over the child lies a farmyard in March: straw-coloured ground, a bare tree, a red barn.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). He works from right to left, bending over the table, a thumb pressed into each round; the child follows two rounds behind and fills them: apricot, cherry, cherry, poppy, poppy, apricot. When all are pressed he turns his back to look at the oven. The child looks at his back, and gives the last one a second spoon, and a third, until it runs over its side. He turns round, and his hand stops in the air above it. He looks at the child; the child looks at the ceiling and shuffles away. He takes a pinch of crumbs from the bowl and sprinkles them on it as if it had to be so, and carries the tray to the oven.

How the loop closes. He comes back with cloth mitts and the tray that was baked before: six golden ones, and among them one that stands higher than the rest and has run out over the tray to the next. So it was no accident this time either. The child laughs. He carries that tray off to the stove side and brings the next one, raw, from its warm place there, and the first pose is back. The tray never slides or jumps: it is on the table, or in his two hands, or behind his back.

The face version. The table fills the lower quarter and all that moves stays below row 28. The clock and the date stand on the plain green wall; the window is a narrow strip at the right edge and the jars a piece of shelf at the left, both outside the digits.

Facts used.
- Wilber: the University of Nebraska's Czech heritage project calls it the state and national Czech Capital, names it as one of the few small towns there with both a bakery and a meat market, maps the bakeries that make kolache, and says that polka music plays on its streets. Hence the tune, a light polka.
- Kolache: Iowa PBS describes the commonest kind as round, about 4 inches across, cut from the dough at two and a half, with a dent pressed in the middle, a heaping tablespoon of filling, and prune, poppy seed, cherry and apricot as fillings, baked at 350 F until light golden brown. Taste of Home presses the dent with the fingers. Utah State Magazine puts a generous pinch of crumbs, posipka, on the filling before the last rise.
- Sizes: a half sheet pan is 18 by 13 inches with a rim of about an inch (GoFoodservice); a kitchen table is about 30 inches high (Hunker); American men are on average 68.9 inches tall (CDC, National Center for Health Statistics); a child of six is about 115 cm (CDC growth charts).

Sizes in pixels. Bodies are at about 22 px to the metre: 99 cm of the grandfather would show above the table, and on the art version it is 21 px; the child shows 17 px, which is a child of six on a stool of about 40 cm. Every arm is two bones of one length: 6.7 px each for him, 5.8 px each for the child, in every pose. Heads are drawn twice as large as that, 10 px, so that they have an eye and a mouth. The tray, 38 px for 18 inches, and the rounds, 9 px for 4 inches, share a scale of their own, about four times that of the bodies: they are what the picture is about, and a true one would be two pixels wide.

Departures from life. Six rounds lie on a tray that would hold a dozen or more. One batch is raw, filled and baked within ten seconds. The overfull one is larger than its spoonfuls. The hands are a pixel wider than the wrists.

Set here: `JAM`, `bun` and `big`, the rounds from raw to overrun; `pan` and `edgewise`, the tray on the table and in the hands; `GRAND` and `KID`, who does what at each pose; `arm` with `elbow`, which raises an error when a hand is out of reach.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'kolache-kitchen'
FRAMES, SPEED = 48, 200
META = {"title": "Kolache Morning", "category": "creative",
        "description": "Early morning in a farm kitchen near Wilber, Nebraska. A grandfather presses a thumb into each round of dough and a child follows with a spoon: cherry, apricot, poppy seed. Then he turns to look into the oven, and the last one gets far too much. He says nothing and puts crumbs on it, as if that were how it is done. The oven tells the rest. "
                       "#kolache #nebraska #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ne_hidewood': pk.make_ramp(['#140E1C', '#30202A', '#523632', '#84583E', '#C08E62', '#F4D4A4']),
    'ne_strawgrass': pk.make_ramp(['#33243A', '#664638', '#9E7440', '#D2A852', '#F2D586', '#FFF6CE']),
    'ne_bun': pk.make_ramp(['#6A3420', '#AA6428', '#DC9C48', '#F4CC88', '#FCE8C2', '#FFFAEC']),
    'ne_poppyseed': pk.make_ramp(['#12101C', '#26222E', '#44404C', '#6E6874', '#A49EA4', '#DEDAD8']),
    'ne_apricotjam': pk.make_ramp(['#8A3A0E', '#CC6A12', '#F29A28', '#FFC04E', '#FFE092', '#FFF8DA']),
    'ne_sourcherry': pk.make_ramp(['#2C0A1E', '#641430', '#A02440', '#CC5264', '#F09CA0', '#FFE4DE']),
    'ne_tapchrome': pk.make_ramp(['#1A1C2E', '#424C62', '#788498', '#AEB8C2', '#DEE2E2', '#FFFFFA']),
    'ne_stubbledawn': pk.make_ramp(['#4E78AC', '#82A6CA', '#B2CAD8', '#DADFD6', '#F4ECD2', '#FFFBEC']),
    'ne_turfwall': pk.make_ramp(['#20182A', '#443230', '#6E5440', '#A08258', '#D4B47A', '#FAE8BA']),
    'ne_marqueebulb': pk.make_ramp(['#4A2424', '#94501E', '#DE8C26', '#FFC04C', '#FFE698', '#FFFDE8']),
    # ---- carried over through Ohio's opener from earlier series, colours unchanged
    'ne_elmbark': pk.make_ramp(['#1A1826', '#38323E', '#625A58', '#94897A', '#C8BCA0', '#F0E8CC']),
    'ne_slatewater': pk.make_ramp(['#101C36', '#24405E', '#466C88', '#7C9CAE', '#BCCED2', '#F2F6EE']),
    'ne_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ne_fir': pk.make_ramp(['#081A28', '#123440', '#24544C', '#4E7C58', '#90A870', '#E6DCA0']),
    'ne_dough': pk.make_ramp(['#645070', '#9E8488', '#CEB294', '#EAD4AE', '#F8EACE', '#FFFAEC']),
    'ne_barnred': pk.make_ramp(['#2C0E24', '#641A2C', '#A82A30', '#D84C40', '#F28E74', '#FCD2BC']),
    'ne_shutter_green': pk.make_ramp(['#0A1C26', '#143830', '#245A44', '#4C8464', '#94B490', '#DEE8CC']),
    'ne_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'ne_skin': pk.make_ramp(['#30162C', '#663430', '#A25E3C', '#D69462', '#F6C49A', '#FFE9D2']),
    'ne_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ne_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ne_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
})
# drawn in quarter steps
FINE = ('ne_stubbledawn',)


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


# ---- the plan of each version: the row of the table's back edge
EDGE = {False: 48, True: 41}
WALL = 'ne_fir'


def at_pose(table, p):
    """The entry of a table {pose: value} that holds at pose p; before its first pose, the last one holds."""
    keys = sorted(table)
    past = [k for k in keys if k <= p]
    return table[past[-1] if past else keys[-1]]


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    px, py = XX + .5 - a[0], YY + .5 - a[1]
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip((px * dx + py * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
    return np.hypot(px - t * dx, py - t * dy) <= r


# ---- the rounds. L lit rim, w dough, v shaded foot, o filling, O its gloss, k crumbs
RAW = ['..LLLLL..', '.LLLLwww.', 'LLwwwwwww', 'wwwwwwwwv', '.wwwwwvv.', '..vvvvv..']
DENT = ['..LLLLL..', '.LvvvvLw.', 'LvuuuuwLw', 'wLwwwwLwv', '.wwLLwvv.', '..vvvvv..']
FULL = ['..LLLLL..', '.LoooooL.', 'LoOooooow', 'wooooooov', '.woooowv.', '..vvvvv..']
JAM = {'cherry': ('ne_sourcherry', 3.4, 7.2), 'apricot': ('ne_apricotjam', 3.4, 8.0), 'poppy': ('ne_poppyseed', 2.2, 5.6)}
# the six rounds: middle column, row (0 at the back, 1 in front), filling
BUNS = ((33, 0, 'apricot'), (38, 1, 'cherry'), (23, 0, 'cherry'), (28, 1, 'poppy'), (13, 0, 'poppy'), (18, 1, 'apricot'))
TOP = (2, 9)
LAST = 5
TRAY = (7, 44)


def dough(baked):
    return ('ne_bun', 4.7, 3.7, 2.5, 3.2) if baked else ('ne_dough', 5.8, 5.2, 3.0, 3.9)


def bun(T, x, y, state, kind, baked=False):
    """One round, 9 by 6 pixels, its top row y: raw, pressed or filled."""
    n, a, b, c, d = dough(baked)
    j, o, g = JAM[kind]
    T.sprite({'raw': RAW, 'dent': DENT, 'full': FULL}[state], x - 4, y + 5, dict(L=(n, a), w=(n, b), v=(n, c), u=(n, d), o=(j, o), O=(j, g)))


# the last one, spoon after spoon: heaped, then higher than its rim, then down its side and over the tray
HEAP = {1: ['..ooooo..', '.LoOoooL.', 'LoooooooL', 'wooooooov', '.woooowv.', '..vvvvv..'],
        2: ['...ooo...', '..oOOoo..', '.oOooooo.', 'LoooooooL', 'LoooooooL', 'wwoooowwv', '.wwwwwwv.', '..vvvvv..'],
        3: ['...oooo..', '.ooOOooo.', '.oOooooo.', 'LoooooooL', 'LooooooqL', 'wwoooqqqv', '.wwwwwqq.', '..vvvvqqq']}
CRUMBS = ((1, -2), (1, 0), (3, 1), (0, 2), (-2, 1))


def big(T, x, y, n, crumbs=0, baked=False):
    """The overfull one at stage n: the dough ring stays round, the filling stands above it, a tongue goes over the rim into a flat puddle."""
    d, a, b, c, _ = dough(baked)
    j, o, g = JAM['apricot']
    top = 1 if n == 1 else 2
    T.sprite(HEAP[n], x - 4, y - top - 1 + len(HEAP[n]), dict(L=(d, a), w=(d, b), v=(d, c), o=(j, o + .3), O=(j, g), q=(j, 2.3)))
    for u, v in CRUMBS[:crumbs]:
        T.dot(x + u, y + v, 'ne_dough', 7.0)


# ---- the hands and arms
WHO = {'elder': dict(skin='ne_skin', s=5.0, shirt='ne_denim', c=4.5, apron=('ne_shutter_green', 4.4), bone=6.7),
       'child': dict(skin='ne_skin', s=5.7, shirt='ne_coral', c=3.3, apron=('ne_coral', 3.3), bone=5.8)}


def elbow(a, c, bone, side):
    """The elbow between shoulder a and hand c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone:
        raise ValueError(f'the hand at {c} is out of reach: {d:.1f} px for two bones of {bone}')
    h = float(np.sqrt(bone ** 2 - d * d / 4)) * side
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def arm(T, who, a, c, bone, side, ahead=False):
    """Rolled sleeve to the elbow, bare forearm to the hand at c, a dark line under both; ahead: seen from behind, the forearm held in front of the body, out of sight."""
    W = WHO[who]
    b = elbow(a, c, bone, side)
    up, low = along(a, b, 1.9), along(b, c, 1.45) & (not ahead)
    T.put((shifted(low, 0, 1) | shifted(low, -side, 0)) & ~low, W['skin'], W['s'] - 2.4)
    T.put(low, W['skin'], W['s'] - .3)
    T.put((shifted(up, 0, 1) | shifted(up, 1, 0) | shifted(up, -1, 0)) & ~up & ~low, W['shirt'], W['c'] - (1.8 if who == 'elder' else 1.5))
    T.put(up, W['shirt'], W['c'] + .4)
    T.put(up & ~shifted(up, 0, 1), W['shirt'], W['c'] + (.8 if who == 'elder' else .6))


# hands, facing right: s skin, t lit thumb, z the shade between fingers. The thumb goes down into the dough, the fingers rest over it
PRESS = ['.sss...', 'ssssss.', 'sssszss', '.tt.zss', '.tt..z.', '.tt....']
OPEN = ['.ss....', 'ssssss.', 'ssszsss', '.t..zzs', '.t.....']
GRIP = ['.ss.', 'ssss', 'szsz']
HANG = ['.ss.', 'ssss', 'ssss', 's.zs']
PINCH = ['.ss.', 'ssss', '.sts', '..t.']


def hand(T, who, rows, x, foot, flip=False):
    W = WHO[who]
    k, s = W['skin'], W['s']
    return T.sprite(rows, x, foot, dict(s=(k, s), t=(k, s + .8), z=(k, s - 1.6)), flip=flip)


# ---- heads, facing right. h hair, H lit hair, s skin, S lit skin, n nose, m mouth, y eye, z closed eye, t the tie of a plait
ELDER = {'work': ['...hhhhh..', '..hHHhhhh.', '.hhhhsSSS.', '.hhhssSSS.', '.hhsssssS.', '.hhsssysS.', '..ssssssSn', '..sssssss.', '...ssmms..', '...ssss...'],
         'side': ['...hhhhh..', '..hHHhhhh.', '.hhhhsSSS.', '.hhhssSSS.', '.hhsssysS.', '.hhsssssSn', '..ssssssS.', '..sssmms..', '...sssss..', '...ssss...'],
         'back': ['...hhhh...', '..hhHHhh..', '.hhHhhhhh.', '.hhhhhhhh.', '.hhhhhhhh.', 'shhhhhhhhs', 'shhhhhhhhs', '..hhhhhh..', '..ssssss..', '...ssss...']}
CHILD = {'work': ['...hhhhh..', '..hhhhHhh.', '.hhhhhhhhh', '.hhhhhssS.', '.hhhhssss.', '.hhhsssys.', '.hhhssssSn', '.hhsssmms.', '...sssss..'],
         'side': ['...hhhhh..', '..hhhhHhh.', '.hhhhhhhhh', '.hhhhhssS.', '.hhhsssys.', '.hhhssssSn', '.hhhsssss.', '.hhsssmms.', '...sssss..'],
         'grin': ['...hhhhh..', '..hhhhHhh.', '.hhhhhhhhh', '.hhhhhssS.', '.hhhssszs.', '.hhhssssSn', '.hhhsmsss.', '.hhssmmm..', '...sssss..'],
         'up': ['...hhhhh..', '..hhhhHhh.', '.hhhhhssS.', '.hhhsssys.', '.hhhssssSn', '.hhhsssss.', '.hhhsssmm.', '.hhhsssss.', '.hhsssss..', '...ssss...']}


def head(T, who, x, foot, look, left=False):
    W = WHO[who]
    k, s = W['skin'], W['s']
    hair = {'elder': ('ne_elmbark', 6.8), 'child': ('ne_hair', 1.4)}[who]
    T.sprite((ELDER if who == 'elder' else CHILD)[look], x, foot, dict(h=hair, H=(hair[0], hair[1] + 1.0), s=(k, s), S=(k, s + .5), n=(k, s + .7), m=(k, s - .9), y=('ne_hair', 0), z=(k, s - 2)), flip=left)


# ---- what each does, by pose. The grandfather: middle column, how far he bends, where he looks, what his near hand does
GRAND = {0: (28, 8, 'work', 'move'), 1: (29, 8, 'work', ('press', 0)), 2: (27, 6, 'work', ('press', 1)), 3: (24, 7, 'work', 'move'), 4: (19, 6, 'work', ('press', 2)),
         5: (18, 6, 'work', ('press', 3)), 6: (18, 6, 'work', 'move'), 7: (13, 6, 'work', ('press', 4)), 8: (12, 7, 'work', ('press', 5)), 9: (11, 8, 'side', 'rest'),
         10: (11, 0, 'left', 'rest'), 11: (9, 0, 'back', 'oven'), 18: (9, 0, 'left', 'rest'), 19: (10, 8, 'work', 'stop'), 20: (10, 8, 'side', 'stop'), 21: (9, 8, 'side', 'pinch'),
         22: (12, 7, 'work', 'bring'), 23: (17, 7, 'work', 'crumbs'), 24: (19, 7, 'side', 'tray'), 25: (21, 0, 'back', 'oven'), 26: (25, 9, 'side', 'gold'), 27: (25, 8, 'work', 'set'),
         28: (25, 9, 'side', 'rims'), 30: (25, 9, 'side', 'gold'), 31: (27, 0, 'back', 'oven')}
KID = {0: (48, 0, 'side', 'dip'), 1: (48, 0, 'work', 'dip'), 3: (48, 8, 'work', ('fill', 0)), 4: (48, 0, 'work', 'dip'), 5: (48, 6, 'work', ('fill', 1)),
       6: (42, 0, 'work', 'dip'), 7: (42, 8, 'work', ('fill', 2)), 8: (38, 7, 'work', 'dip'), 9: (38, 6, 'work', ('fill', 3)), 10: (35, 0, 'work', 'dip'), 11: (32, 8, 'work', ('fill', 4)),
       12: (29, 7, 'work', 'dip'), 13: (26, 6, 'work', ('fill', 5)), 14: (26, 0, 'side', 'dip'), 15: (26, 6, 'work', ('fill', 5)), 16: (26, 6, 'side', ('fill', 5)), 17: (26, 0, 'work', 'dip'),
       18: (28, 0, 'side', 'dip'), 19: (28, 0, 'up', 'dip'), 20: (31, 0, 'up', 'dip'), 21: (34, 0, 'up', 'dip'), 25: (38, 0, 'side', 'dip'), 26: (39, 0, 'side', 'dip'),
       27: (39, 0, 'work', 'dip'), 28: (42, 0, 'grin', 'dip'), 29: (45, 0, 'grin', 'dip'), 31: (48, 0, 'side', 'dip')}
PRESSED = (1, 2, 4, 5, 7, 8)
FILLED = (3, 5, 7, 9, 11, 13)


def torso(T, who, x, sy, E, back=False):
    W = WHO[who]
    w = 6 if who == 'elder' else 5
    T.put(box(x - w + 1, sy, x + w - 1, E), W['shirt'], W['c'])
    T.put(box(x - w, sy + 1, x + w, E), W['shirt'], W['c'])
    T.put(box(x - w + 1, sy, x + w - 1, sy), W['shirt'], W['c'] + .6)
    if back:
        T.put(box(x - 4, sy + 6, x + 4, sy + 6), *W['apron'])
        for u in (-3, 3):
            T.put(box(x + u, sy, x + u, sy + 6), *W['apron'])
        return
    T.put(box(x - w + 3, sy + 3, x + w - 3, E), *W['apron'])
    for u in (3 - w, w - 3):
        T.put(box(x + u, sy, x + u, sy + 2), *W['apron'])


def grand(T, art, p):
    E = EDGE[art]
    x, bend, look, does = at_pose(GRAND, p)
    sy = stand('elder', art, p)
    torso(T, 'elder', x, sy, E, look == 'back')
    fx = {'work': x - 3 + (0 < bend < 8), 'side': x - 4, 'left': x - 5, 'back': x - 4}[look]
    head(T, 'elder', fx, sy, 'side' if look == 'left' else look, look == 'left')


def kid(T, art, p):
    E = EDGE[art]
    x, bend, look, does = at_pose(KID, p)
    sy = stand('child', art, p)
    T.put(box(x + 4, sy - 5, x + 5, sy + 3), 'ne_hair', 1.4)                     # the far plait
    torso(T, 'child', x, sy, E)
    head(T, 'child', x - 5 - (0 < bend < 6), sy, look, True)


def plait(T, art, p):
    """The near plait lies in front of the shoulder, over the sleeve; the other hangs down the back."""
    x, bend, _, _ = at_pose(KID, p)
    sy = stand('child', art, p)
    T.put(box(x, sy - 1, x + 1, sy + 4), 'ne_hair', 1.4)
    T.put(box(x + 1, sy, x + 1, sy) | box(x, sy + 2, x, sy + 2), 'ne_hair', 2.4)
    T.put(box(x, sy + 3, x + 1, sy + 3), 'ne_cloth_teal', 6)


def stand(who, art, p):
    """The row of somebody's shoulders: 0 upright (taller on the art version, which has the room), else so many rows above the table's edge."""
    up = at_pose(GRAND if who == 'elder' else KID, p)[1]
    return EDGE[art] - (up or {'elder': (10, 11), 'child': (8, 8)}[who][art])


MITT = ['.MMM.', 'MMMMm', 'MMMMm', '.MMm.']


def grand_arms(T, art, p):
    E = EDGE[art]
    x, bend, look, does = at_pose(GRAND, p)
    sy, W = stand('elder', art, p), WHO['elder']
    A, B, k = (x - 5, sy + 2), (x + 5, sy + 2), W['bone']
    if look == 'back':
        for a, s in ((A, 1), (B, -1)):
            arm(T, 'elder', a, (a[0] + 2 * s, sy + 6), k, s, True)
        return
    if does in ('tray', 'gold', 'rims', 'set'):
        y = E + 1
        for a, s in ((A, 1), (B, -1)):
            c = (25.5 - (10 if does == 'tray' else 12) * s, y)
            arm(T, 'elder', a, c, k, -s)
        if does in ('tray', 'gold'):
            edgewise(T, E, 25, does == 'gold')
        for s in (1, -1):
            c = (25.5 - (10 if does == 'tray' else 12) * s, y)
            if does == 'tray':
                hand(T, 'elder', GRIP, int(c[0] - 1.5), y + 1)
            else:
                T.sprite(MITT, int(c[0] - 2), y + 1, dict(M=('ne_cloth_teal', 5.0), m=('ne_cloth_teal', 3.4)), flip=s > 0)
        return
    rest = (x - 4, min(E + 4, sy + 13)) if x < 12 else (x - 5, E + 1)
    if does not in ('pinch', 'bring', 'crumbs'):
        arm(T, 'elder', A, rest, k, 1)
        hand(T, 'elder', GRIP, int(rest[0]) - 2, int(rest[1]) + 1)
    if does in ('rest', 'lift'):
        c = (x + 9, E + 1)
        arm(T, 'elder', B, c, k, 1)
        hand(T, 'elder', GRIP, int(c[0]) - 1, int(c[1]) + 1)
    elif does == 'move':
        c = (x + 2.5, E + 1)
        arm(T, 'elder', B, c, k, -1)
        hand(T, 'elder', OPEN, x - 3, E + 4, True)
    elif does == 'stop':                                                      # in the air above the overfull one
        c = (18, E)
        arm(T, 'elder', B, c, k, -1)
        hand(T, 'elder', HANG, 16, E + 3)
    elif does[0] == 'press':
        cx, row, _ = BUNS[does[1]]
        tip = E + TOP[row] + 3
        left = B[0] > cx + 1                                                  # the forearm comes from the right: the fingers point left
        c = (cx + (1.5 if left else -.5), tip - 4.0)
        arm(T, 'elder', B, c, k, -1)
        hand(T, 'elder', PRESS, cx - (4 if left else 2), tip, left)
    else:
        if does == 'pinch':
            arm(T, 'elder', B, (x + 1, E - 1), k, -1)                         # the other hand on his apron
            hand(T, 'elder', GRIP, x - 1, E, True)
        else:
            arm(T, 'elder', B, (x + 8, E + 1), k, 1)                          # or on the table's edge
            hand(T, 'elder', GRIP, x + 7, E + 2)
        c = {'pinch': (4, E + 6), 'bring': (12, E + 1), 'crumbs': (17, E + 1)}[does]
        arm(T, 'elder', A, c, k, 1)
        hand(T, 'elder', PINCH, int(c[0]) - 1, int(c[1]) + 2 + (does == 'pinch'))
        if does == 'crumbs':
            for u, v in ((18, 4), (20, 5), (17, 6), (19, 6)):
                T.dot(u, E + v, 'ne_dough', 8.0)


def dish(T, x, y):
    T.sprite(['ooovvggg', 'WWWWWWWW', '.wwwwww.'], x, y, dict(o=('ne_apricotjam', 3.6), g=('ne_poppyseed', 2), v=('ne_sourcherry', 3.6), W=('ne_cloth_teal', 5.4), w=('ne_cloth_teal', 3.0)))


def kid_arms(T, art, p):
    E = EDGE[art]
    x, bend, look, does = at_pose(KID, p)
    sy, k = stand('child', art, p), WHO['child']['bone']
    A, B = (x - 4, sy + 2), (x + 3, sy + 2)
    if does == 'dip':
        c = (x - 2, sy + 4)
        arm(T, 'child', A, c, k, 1)
        for i in (0, 1):
            T.dot(x + i, sy + 4 + i, 'ne_tapchrome', 7)
        hand(T, 'child', ['ss.', 'sss'], int(c[0]) - 1, int(c[1]))
    else:
        cx, row, kind = BUNS[does[1]]
        y = E + TOP[row] + 1
        c = (cx + 6, y - 3)
        arm(T, 'child', A, c, k, 1 if row else -1)
        for i, u in ((4, 7), (3, 7), (2, 8), (1, 8)):
            T.dot(cx + i, y - i + 1, 'ne_tapchrome', u)
        T.dot(cx + 1, y - 1, *JAM[kind][:2])
        hand(T, 'child', ['ss.', 'sss', '.zs'], cx + 4, y - 2)
    # the near arm: elbow low at the side, the forearm forward, the dish level on the hand with the thumb over its side
    c = (x - 1, sy + 8)
    arm(T, 'child', B, c, k, -1)
    dish(T, x - 6, sy + 7)
    hand(T, 'child', ['..t.', 'ssss'], x - 3, sy + 8)


def plate(T, E):
    """Three of the first batch, cooling at the end of the table."""
    d = ((XX + .5 - 55) / 9.0) ** 2 + ((YY + .5 - (E + 10)) / 5.4) ** 2
    T.put(shifted(d < 1, 0, 1), 'ne_turfwall', 3.6)
    T.put(d < 1, 'ne_paint_cream', 6.4)
    T.put(d < .62, 'ne_paint_cream', 5.0)
    for x, y, kind in ((50, E + 3, 'cherry'), (59, E + 4, 'apricot'), (54, E + 9, 'poppy')):
        bun(T, x, y, 'full', kind, True)


def crumb_bowl(T, E):
    """The crumbs for the top, in a small bowl at his end of the table."""
    T.sprite(['..kkk..', '.kkjkk.', 'WWWWWWW', 'BBBBBBB', '.BBBBB.', '..BBB..'], -1, E + 12, dict(k=('ne_dough', 5.6), j=('ne_dough', 4.0), W=('ne_cloth_teal', 5.4), B=('ne_cloth_teal', 3.4)))


def table(T, art):
    E = EDGE[art]
    n = 'ne_turfwall'
    T.put(box(0, E, 63, 63), n, whole(7.2 + .5 * (vn(XX, YY * 7, 9, 3) - .5), 4))
    T.put(box(0, E, 63, E), n, 7.6)
    for y in (E + 5, E + 11):
        T.put(box(0, y, 63, y), n, 6.4)
    plate(T, E)
    crumb_bowl(T, E)
    if art:
        T.put(box(0, E + 17, 63, E + 17), n, 7.4)
        T.put(box(0, E + 18, 63, E + 19), n, 4.0)
        T.put(box(0, E + 20, 63, 63), n, 1.0)


def pan(T, E, baked, p):
    """The tray seen a little from above, with what is on it."""
    a, b = TRAY
    T.put(box(a, E + 1, b, E + 15), 'ne_tapchrome', 5.0)
    T.put(box(a + 1, E + 2, b - 1, E + 14), 'ne_tapchrome', 3.4)
    T.put(box(a + 1, E + 1, b - 1, E + 1), 'ne_tapchrome', 6.4)
    T.put(box(a, E + 16, b, E + 16), 'ne_turfwall', 5.0)
    for i, (x, row, kind) in enumerate(BUNS):
        state = 'full' if baked or FILLED[i] <= p <= 25 else 'dent' if PRESSED[i] <= p <= 25 else 'raw'
        y = E + TOP[row]
        bun(T, x, y, state, kind, baked)
        if i == LAST and not baked and 15 <= p <= 25:
            big(T, x, y, 1 if p == 15 else 2 if p == 16 else 3, 0 if p < 23 else 5)
    if baked:
        big(T, BUNS[LAST][0], E + TOP[1], 3, 5, True)
        T.put(box(23, E + 14, 25, E + 14), 'ne_apricotjam', 2.3)            # the puddle has run on to the next one


def edgewise(T, E, x, baked):
    """The tray carried level with the eye: its long side, the tops of the rounds showing over it."""
    y = E + 1
    n, l = dough(baked)[:2]
    for cx, kind in ((-12, 'poppy'), (-2, 'cherry'), (8, 'apricot'), (-7, 'apricot'), (3, 'poppy'), (13, 'cherry')):
        j, o, _ = JAM[kind]
        T.sprite(['LoooooL.'], x + cx - 4, y - 1, dict(L=(n, l), o=(j, o)))
    if baked:
        T.sprite(['..ooooo..', '.oOOoooo.', '.ooooooo.'], x - 11, y - 1, dict(o=('ne_apricotjam', 3.0), O=('ne_apricotjam', 6)))
    T.put(box(x - 18, y, x + 19, y + 2), 'ne_tapchrome', 3.6)
    T.put(box(x - 18, y, x + 19, y), 'ne_tapchrome', 5.4)


def room(T, art, p):
    E = EDGE[art]
    T.put(box(0, 0, 63, 63), WALL, 3.4)
    window(T, art)
    shelf(T, art)
    oven(T, E, p)


TREE = ['..o.....o.', '..oo.o.oo.', 'o..o.o.o..', '.oooooo..o', '...ooo.oo.', 'oo..oooo..', '..oooo....', '....oo....', '....oo....', '....oo....', '...oooo...']
BARN = ['...rrrr...', '..rrrrrrr.', '.rrrrrrrrr', '.iiiiiiiii', '.iiiwwiiii', '.iiiwwiiii', '.iiiwwiiii']


def window(T, art):
    """Two panes of unlike height; outside a straw field, a bare tree and a barn in early light."""
    E = EDGE[art]
    a, t, s = (39, 1, E - 19) if art else (56, 4, E - 14)
    n = 'ne_paint_cream'
    T.put(box(a, t, 63, s), n, 6.0)
    b = 61 if art else 63
    g = box(a + 2, t + 2, b, s - 2)
    T.put(g, 'ne_stubbledawn', whole(np.interp(YY, (t, s - 7), (2.0, 7.0)), 2))
    out = Tones()
    hill = s - 8 + np.round(.9 * np.sin(XX / 5.0))
    out.put(YY >= hill, 'ne_strawgrass', 5.0)
    out.put((YY >= hill) & (YY == s - 4), 'ne_strawgrass', 4.0)
    out.put(YY == hill, 'ne_strawgrass', 6.4)
    key = dict(o=('ne_hidewood', 3.0), r=('ne_barnred', 3.0), i=('ne_barnred', 4.4), w=('ne_hidewood', 2.0))
    out.sprite(TREE, 42 if art else 57, s - 5, key)
    if art:
        out.sprite(BARN, 52, s - 5, key)
    for i, m in enumerate(out.names):
        on = g & (out.step >= 0) & (out.name == i)
        T.put(on, m, out.step)
    T.put(box(a, t + 6, 63, t + 6), n, 6.0)
    T.put(box(a, t + 7, 63, t + 7) & g, n, 3.6)
    T.put(box(a, t, 63, t) | box(a, t, a, s), n, 7.4)
    T.put(box(a - 1, s, 63, s), n, 8.0)
    T.put(box(a - 1, s + 1, 63, s + 1), n, 4.2)


def shelf(T, art):
    """The three fillings in jars, on a board."""
    y = 14 if art else 20
    a, b = (3, 26) if art else (0, 9)
    T.put(box(a, y, b, y), 'ne_turfwall', 7.0)
    T.put(box(a, y + 1, b, y + 1), 'ne_turfwall', 3.6)
    for x, kind in ((5, 'poppy'), (12, 'cherry'), (19, 'apricot')) if art else ((-2, 'poppy'), (4, 'apricot')):
        j, o, g = JAM[kind]
        T.put(box(x + 1, y - 7, x + 4, y - 6), 'ne_tapchrome', 5.0)
        T.put(box(x, y - 5, x + 5, y - 1), j, o)
        T.put(box(x, y - 5, x + 5, y - 5), 'ne_tapchrome', 5.6)
        T.put(box(x + 1, y - 4, x + 1, y - 2), j, o + 2.4)


OVEN = (4, 31)


def oven(T, E, p):
    """A blue enamel oven built into the wall: a rail, a door with a window, and the tray in it turning golden."""
    a, b = OVEN
    n = 'ne_slatewater'
    T.put(box(a, E - 21, b, E), n, 2.6)
    T.put(box(a, E - 21, b, E - 21), n, 4.0)
    T.put(box(a + 2, E - 18, b - 2, E - 18), 'ne_tapchrome', 5.4)
    T.put(box(a + 2, E - 17, b - 2, E - 17), n, 1.4)
    T.put(box(a + 4, E - 15, b - 4, E - 4), 'ne_hidewood', 2.4)
    glow = np.clip(2.5 - .7 * abs(YY - (E - 7)), .4, 2.4)                        # low, round the tray; the rest nearly dark
    T.put(box(a + 5, E - 14, b - 5, E - 5), 'ne_marqueebulb', whole(glow + .5 * (p in (25, 31)), 2))      # brighter with the door open
    done = ((p - 25) % BEATS) / 30                                              # from pale to golden while the next tray is made
    T.put(box(a + 5, E - 6, b - 5, E - 6), 'ne_hidewood', 2.4)
    for x, kind in ((12, 'cherry'), (18, 'apricot'), (24, 'poppy')):
        T.put(box(x - 2, E - 7, x + 2, E - 7) | box(x - 1, E - 8, x + 1, E - 8), 'ne_bun', whole(5.0 - 1.6 * done, 2) * np.ones((N, N)))
        T.dot(x, E - 8, *JAM[kind][:2])


def steam(im, E, p, free):
    """Short white wafts rising from the golden rounds, only where `free`: before the wall and the oven, never over a person."""
    for x, first in ((13, 27), (9, 29)):
        t = p - first
        if 0 <= t <= 3:
            y = E - 2 - 3 * t
            w = .5 * (box(x - 2, y, x + 2, y) | box(x - 1, y - 1, x + 3, y - 1)) + .5 * (box(x - 1, y, x + 1, y) | box(x, y - 1, x + 2, y - 1))
            a = (w * (.85, .8, .6, .35)[t] * free)[..., None]
            im[:] = im * (1 - a) + np.array([255., 250, 240]) * a


START = 8                                                                     # the pose the loop opens with


def scene(p, art):
    p = (p + START) % BEATS
    E = EDGE[art]
    T = Tones()
    room(T, art, p)
    kid(T, art, p)
    grand(T, art, p)
    table(T, art)
    if p <= 23 or 27 <= p <= 29:
        pan(T, E, 26 < p < 30, p)
    kid_arms(T, art, p)
    plait(T, art, p)
    grand_arms(T, art, p)
    im = np.zeros((N, N, 3))
    T.lay(im)
    if 26 <= p:
        P = Tones()
        for part in (kid, grand, kid_arms, grand_arms):
            part(P, art, p)
        steam(im, E, p, P.step < 0)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'kolache morning')


if __name__ == '__main__':
    walls = {'kitchen wall': [(y, pk.shade(WALL, 3.4)) for y in (0, 27)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
