"""fiddle-ceilidh: two fiddlers, a piano and a step dancer in a small Cape Breton hall at night, for the Nova Scotia series.

The picture. A little wooden hall in warm lamplight: a rose wall over cream boards, a low stage and a floor of honey planks. An older woman with white hair and a tall young man stand side by side with
their fiddles; behind them on the left someone plays an upright piano, seen from the back, with a jar of purple and pink lupins on top. A step dancer keeps her arms at her sides on the floor in front. On the
right the door stands open on a deep blue night: stars, a path, and one lamp on a post.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat, so a beat is 600 ms and the tune runs at the same 100 beats a minute). The dancer does one short figure, heel, toe, heel, toe,
three shuffles and a small hop, then rests and starts again. The two bows never move together. The pianist's shoulders rock. Someone walks up to the door, stands listening and goes back the way they came,
and a moth circles the lamp outside.

How the loop closes: every part is a table of 32 poses that ends where it began, and the moth goes round the lamp twice.

The face. Clock and date lie on the plain rose wall in one even tone, dark on light (TEXT of the series). Heads and bows stay below row 28; the lamp, the lupins and the door's top stand in the side columns.

Parts to copy: `fiddler` (a drawing plus a bow arm and a bow set by joints, so that one drawing plays three strokes), FIDDLE in two slants, `piano` and PIANIST (a player from behind with the keys showing on both
sides), STEPS (a step dancer's feet), `doorway` (a night seen through a door), `jar`.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'fiddle-ceilidh'
FRAMES, SPEED = 48, 200
META = {"title": "Cape Breton Fiddles", "category": "creative",
        "description": "Two fiddlers, a piano and a step dancer in a small Cape Breton hall at night, lupins in a jar and the door open to the dark. "
                       "#capebreton #fiddle #pixelart"}
# the series' day and evening pair, dark on light: a clock in deep lupin violet and a date in mailbox wine
TEXT = ('#2C0E58', '#620A2C')

# The series' ramps (from lupin_road.py): shadow .. full light, 11 steps (0-10); the ns_ceilidh ramps are this picture's own.
pk.register_ramps({
    'ns_night': pk.make_ramp(['#0C1238', '#1A2264', '#303A90', '#5860B4', '#9484CC', '#E8A8C4']),
    'ns_night_ground': pk.make_ramp(['#0A143C', '#142A5C', '#204872', '#3C7090', '#7CAAB0', '#D0E6DC']),
    'ns_lupin': pk.make_ramp(['#281450', '#482490', '#6E3CC4', '#986CE8', '#C8A8F8', '#F6E8FF']),
    'ns_pink': pk.make_ramp(['#4A1250', '#8C2472', '#D0448E', '#F47CB0', '#FFB4CE', '#FFEAEC']),
    'ns_meadow': pk.make_ramp(['#1E2A5C', '#1A5A64', '#2A8C5C', '#68B854', '#B4DA68', '#F6F4A8']),
    'ns_red': pk.make_ramp(['#440E3E', '#8E1A40', '#D62A3A', '#F85844', '#FFA078', '#FFE2C0']),
    'ns_ochre': pk.make_ramp(['#6C2A40', '#B45A2C', '#E88E28', '#FFBC3C', '#FFDE80', '#FFF8D4']),
    'ns_blue': pk.make_ramp(['#141C60', '#1C4298', '#2874D0', '#58A8EC', '#A4D6FA', '#F2FAF4']),
    'ns_white': pk.make_ramp(['#5C76B8', '#8CA6D8', '#BCCEEC', '#E0E8F4', '#FCF2E6', '#FFFEF4']),
    'ns_roof': pk.make_ramp(['#10143C', '#242C64', '#444C90', '#747EB8', '#B0B0D4', '#FFDEC8']),
    'ns_lamp': pk.make_ramp(['#3C1850', '#8E3054', '#E05E38', '#FFA236', '#FFD66C', '#FFF8D2']),
    'ns_skin': pk.make_ramp(['#3A182E', '#6C3432', '#A45A3A', '#D88C60', '#FABE98', '#FFE8D4']),
    'ns_wool': pk.make_ramp(['#40183E', '#84303E', '#CA5E3A', '#F0984E', '#FAD28E', '#FFF6DE']),
    'ns_denim': pk.make_ramp(['#10163E', '#1C346C', '#34609E', '#6496CA', '#ACCEE8', '#FCF8EA']),
    # painted wall in lamplight: plum (0-2), old rose (3-4), rose (5-6), peach (7-8), cream (9-10)
    'ns_ceilidh_wall': pk.make_ramp(['#54205A', '#98486C', '#D07C84', '#F2AA98', '#FFD2B4', '#FFF2DC']),
    # floor and stage boards: plum (0-2), rose (3-4), honey rose (5-6), honey (7-8), gold cream (9-10)
    'ns_ceilidh_board': pk.make_ramp(['#48184C', '#86345A', '#C25E5C', '#EC9656', '#FFC872', '#FFECB4']),
    # dark polished wood: ink plum (0-2), plum (3-4), wine rose (5-6), shine (7-10)
    'ns_ceilidh_piano': pk.make_ramp(['#1A0E36', '#38164A', '#642650', '#984658', '#DA8070', '#FFCCA4']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop, two to a beat
YY, XX = np.mgrid[0:N, 0:N].astype(float)


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that lamplight is laid on along each material's own ramp and never turns grey. A step of -1: nothing."""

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
        x, y = int(math.floor(x + 0.5)), int(math.floor(y + 0.5))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, y0, legend):
        """A hand-drawn sprite of letters, its first row on row y0; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def lay(self, im):
        """Colour it over im, in half steps."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, np.round(self.step * 4) / 4)[on]


def over(A, B, seam=None):
    """Lay the painting B over A. seam: steps taken from A in the 1 px round B, so that a figure stands clear of what is behind it."""
    on = B.step >= 0
    if seam:
        pad = np.pad(on, 1)
        edge = (pad[1:-1, :-2] | pad[1:-1, 2:] | pad[:-2, 1:-1]) & ~on & (A.step >= 0)
        A.step[edge] = np.maximum(0, A.step[edge] - seam)
    A.step[on] = B.step[on]
    for i, n in enumerate(B.names):
        A.name[on & (B.name == i)] = A.index(n)


# ---- the people. A drawing's letters: capitals are lit, small letters the same thing in shade. H hair, S skin, J top, N trousers, K shoes, E eye, M mouth.

def cloth(hair, skin, top, legs, shoe=('ns_roof', 0.4), shade=1.6):
    """A figure's legend."""
    def low(c, d):
        return c[0], max(0, c[1] - d)
    a = ('ns_skin', skin)
    return {'H': hair, 'h': low(hair, shade), 'S': a, 's': low(a, 1.6), 'E': ('ns_skin', 0.2), 'M': ('ns_pink', 4.6) if skin > 5 else ('ns_red', 1.6), 'C': ('ns_pink', 7.0) if skin > 6 else low(a, 0.8), 'J': top, 'j': low(top, shade), 'l': low(top, -1.0),
            'N': legs, 'n': low(legs, 1.2), 'K': shoe, 'k': low(shoe, -2.4), 'W': ('ns_white', 9.0),
            'F': ('ns_lamp', 5.2), 'G': ('ns_lamp', 6.4), 'f': ('ns_lamp', 3.2), 'D': ('ns_ceilidh_piano', 0.6), 'd': ('ns_ceilidh_piano', 2.2)}


ELDER = ['...HHHHH.....',
         '..HHHHHHHh...',
         '.HHHHHHHHHh..',
         '.HHHHhSSSHh..',
         '.HHHhSSSSSh..',
         '.HHhSSESSES..',
         '.HHhSSSSSSS..',
         '.hHhSCSSSSs..',
         '..hhSSSMSs...',
         '....jSSSj....',
         '..JJJJSJJJ...',
         '.JJJJJJJJJJ..',
         'JJJJJJJJJJJj.',
         'JJJJJJJJJJJj.',
         'JJJJJJJJJJJj.',
         'JJJJJJJJJJJj.',
         '.JJJJJJJJJjj.',
         '.jJJJJJJJJj..',
         '..NNNNNNNNn..',
         '..NNNNnNNNn..',
         '..NNNn.NNNn..',
         '..NNNn.NNNn..',
         '..NNNn.NNnn..',
         '..NNNn.NNn...',
         '..NNn..NNn...',
         '..KKk..KKk...',
         '.KKKK..KKKK..']
YOUNG = ['....HHHHH...',
         '..HHHHHHHH..',
         '.HHHHHHHHHh.',
         '.HHHHSSSHHh.',
         '.HHSSSSSSHh.',
         '..SSESSESS..',
         '..SSSSSSSs..',
         '..sSSMMSSs..',
         '...SSSSSs...',
         '....sSSs....',
         '..JJJSSJJJ..',
         '.JJJJJJJJJj.',
         '.JJJJJJJJJj.',
         '.JJJJJJJJJj.',
         '.JJJJJJJJJj.',
         '.JJJJJJJJJj.',
         '.JJJJJJJJjj.',
         '..JJJJJJJj..',
         '..jJJJJJjj..',
         '..NNNNNNNn..',
         '..NNNnNNNn..',
         '..NNNn.NNn..',
         '..NNn..NNn..',
         '..NNn..NNn..',
         '..NNn..NNn..',
         '..NNn..NNn..',
         '..KKk..KKk..',
         '.KKKK..KKKK.']
# the fiddle, nearly level and sloping down steeply: an orange body with a waist, a dark neck and scroll
LEVEL = ['.FFF.........',
         'FGGGF.FF.....',
         'FGGGGGGGF....',
         'fGGGGGGGGDDD.',
         '.fFFFGGGF.DDD',
         '..fff.ff....d']
STEEP = ['.FFF......',
         'FGGGF.....',
         'FGGGGF....',
         'fGGGGF....',
         '.fFGGGGF..',
         '..fGGGGGD.',
         '...fGGGFDD',
         '....fff.DD',
         '.........d']

# what makes one player unlike the other. fiddle: its drawing and place; cross: where the bow meets the strings; slant: the bow's angle above level; arm: shoulder, then elbow and distance from hand to strings for
# the three strokes; grip: the left arm's joints, ending at the neck of the fiddle. Columns and rows are the drawing's own.
PLAYERS = {
    'elder': dict(rows=ELDER, fiddle=(LEVEL, 6, 8), cross=(11.0, 10.4), slant=60, shoulder=(2.2, 12.0), elbows=[(0.6, 15.0), (0.2, 16.4), (0.4, 17.4)], far=(3.0, 6.0, 9.0), grip=[(10.5, 13.5), (13.0, 16.0), (15.2, 13.0)],
                  small=(9, 13, 15, 21, 23), bow=14),
    'young': dict(rows=YOUNG, fiddle=(STEEP, 6, 8), cross=(9.6, 11.2), slant=17, shoulder=(1.8, 12.0), elbows=[(0.2, 16.0), (-0.8, 16.4), (-1.8, 16.0)], far=(5.0, 7.5, 10.0), grip=[(10.4, 13.0), (12.6, 18.6), (14.4, 15.6)],
                  small=(9, 13, 15, 22, 24), bow=13)}
# the strokes by pose: n the hand near the strings, m half way, f the arm drawn right out. The older player saws short and steady, the younger one draws longer bows.
BOWS = {'elder': 'mnnmmffmmnnmffmmnnmffmmnnmmffmmn', 'young': 'ffmmnnnmmffmmmnnnmmffmmmnnnmmfff'}
assert all(len(s) == BEATS for s in BOWS.values())


def stroke(T, pts, wide, name, step):
    """A limb: a rounded line through joints, each pixel whole when its middle is inside."""
    on = np.zeros((N, N), bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = x1 - x0, y1 - y0
        t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
        on |= np.hypot(XX - x0 - t * dx, YY - y0 - t * dy) <= wide / 2
    T.put(on, name, step)


def fiddler(who, x0, foot, stroke_no, ink, small, nod=0):
    """One player with the bow in one of three strokes; foot: the row of the soles; small: the face's size, a few rows left out; nod: the head and fiddle a row lower."""
    Q = PLAYERS[who]
    drop = Q['small'] if small else ()
    rows = [r for i, r in enumerate(Q['rows']) if i not in drop]
    top = foot - len(rows) + 1

    def at(p):                                            # a joint of the drawing, on the panel
        return x0 + p[0], top + p[1] - sum(1 for d in drop if d < p[1])
    T = Tones()
    T.sprite(rows, x0, top, ink)
    J, dark = ink['J'], ink['j']
    grip = [at(p) for p in Q['grip']]
    stroke(T, grip, 2.6, *dark)
    art, fx, fy = Q['fiddle']
    fx, fy = at((fx, fy))
    T.sprite(art, fx, fy, ink)
    T.dot(grip[-1][0], grip[-1][1], *ink['S'])
    T.dot(grip[-1][0] - 1, grip[-1][1], *ink['S'])
    cx, cy = at(Q['cross'])
    a = math.radians(Q['slant'])
    far = Q['far'][stroke_no]
    hx, hy = cx - far * math.cos(a), cy + far * math.sin(a)
    steep = abs(math.sin(a)) > abs(math.cos(a))
    for i in range(int(round(Q['bow'] * max(abs(math.cos(a)), math.sin(a)))) + 1):                    # one pixel a row, or a column, so the stick never breaks
        u = i / (math.sin(a) if steep else math.cos(a))
        T.dot(hx + u * math.cos(a), hy - u * math.sin(a), 'ns_ceilidh_piano', 0.8)
    arm = [at(Q['shoulder']), at(Q['elbows'][stroke_no]), (hx - 1, hy)]
    stroke(T, arm, 4.6, *dark)
    stroke(T, arm, 2.8, J[0], J[1] + 0.8)
    for q in ((0, 0), (1, 0), (0, 1), (1, 1)):
        T.dot(math.floor(hx) + q[0], math.floor(hy) + q[1], *ink['S'])
    return T


# the step dancer, 13 wide: the body never changes but for the ponytail; the feet do the work
DANCER = ['....HHHHH....',
          '...HHHHHHH...',
          '...HHHHHHh...',
          '...HSSSSSh...',
          '...SESSSES...',
          '...SSSSSSS...',
          '....SSMMS....',
          '.....SSS.....',
          '...JJJSJJJ...',
          '..JJJJJJJJj..',
          '..SJJJJJJjS..',
          '..SJJJJJJjS..',
          '..S.JJJJj.S..',
          '..S.JJJJj.S..',
          '..SJJJJJJjS..',
          '..JJJJJJJJj..',
          '.JJJJJJJJJjj.']
TAIL = {False: [(10, 2), (10, 3), (11, 3), (11, 4), (11, 5)], True: [(10, 3), (11, 3), (11, 4), (12, 4), (12, 5)]}
STEPS = {
    'rest': ['....NN.NN....'] * 5 + ['....KK.KK....', '...KKK.KKK...'],
    'heel right': ['....NN.NN....', '....NN.NNN...', '....NN..NNN..', '....NN...NN.K', '....NN...NNKK', '....KK...KKK.', '...KKK...KK..'],
    'toe right': ['....NN.NN....', '....NNNNN....', '....NNNN.....', '...NNNN......', '..NN.NN......', '..KK.KK......', '...K.KKK.....'],
    'shuffle right': ['....NN.NN....', '....NN.NN....', '....NN..NN...', '....NN..NN...', '....NN...NN..', '....KK...KKK.', '...KKK.....K.'],
    'hop': ['....NN.NN....', '....NN.NNN...', '....NN..NN...', '....NN.NN....', '....NN.KK....', '....KK.......', '....K........'],
}
for _step in ('heel', 'toe', 'shuffle'):
    STEPS[_step + ' left'] = [r[::-1] for r in STEPS[_step + ' right']]
# (feet, rows off the floor) by pose
FIGURE = ([('heel right', 0)] * 2 + [('rest', 0)] + [('toe right', 0)] * 2 + [('rest', 0)] + [('heel left', 0)] * 2 + [('rest', 0)] + [('toe left', 0)] * 2 + [('rest', 0)]
          + [('shuffle right', 0), ('rest', 0), ('shuffle left', 0), ('rest', 0), ('shuffle right', 0), ('rest', 0)] + [('hop', 3)] * 2 + [('rest', 0)] * 8 + [('shuffle left', 0)] * 2 + [('rest', 0)] * 2)
assert len(FIGURE) == BEATS


def dancer(x0, foot, p, ink, small):
    feet, up = FIGURE[p]
    up = min(up, 2) if small else up
    T = Tones()
    rows = [r for i, r in enumerate(DANCER) if not (small and i in (12, 13))] + STEPS[feet]
    top = foot - len(rows) + 1 - up
    for x, y in TAIL[up > 0]:
        T.dot(x0 + x, top + y, *ink['H'])
    T.sprite(rows, x0, top, ink)
    return T


PIANIST = ['..HHHH..',
           '.HHHHHh.',
           '.HHHHHh.',
           '.HHHHHh.',
           '.sHHHhs.',
           '..sSSs..',
           '.JJJJJj.',
           'JJJJJJJj',
           'JJJJJJJj',
           'JjJJJJjj',
           'JjJJJJjj',
           '.JJJJJj.',
           '.JJJJJj.',
           '.NNNNNn.',
           'DDDDDDDD',
           '.dNN.Nd.',
           '.d.N.Nd.',
           '.d.K.Kd.',
           '.d....d.']


def pianist(x0, foot, p, ink):
    """The player from behind, the hands on the keys at both sides; the shoulders rock a pixel from side to side and the hands take turns, a beat each way."""
    T = Tones()
    lean = (0, 1, 1, 0)[p // 2 % 4]
    top = foot - len(PIANIST) + 1
    for q, dy in ((-1, lean), (8, 1 - lean)):
        T.dot(x0 + q + (1 if q < 0 else -1), top + 9, *ink['J' if q < 0 else 'j'])
        T.dot(x0 + q, top + 8 + dy, *ink['S'])
    T.sprite(PIANIST[13:], x0, top + 13, ink)
    T.sprite(PIANIST[6:13], x0, top + 6, ink)
    T.sprite(PIANIST[:6], x0 + lean, top, ink)
    return T


# the one at the door: side view facing left, standing and in mid-step
LISTENER = ['..HHHH.', '.HHHHHH', '.HHHHHH', '.SSHHHH', 'SESSHHH', 'SSSSHH.', '.SSSS..', '..SS...', '.JJJJ..', 'JJJJJJ.', 'JJJJJJj', 'JJJjJJj', 'JJJjJJj', 'JJJjJJj', 'JJJSJJj', '.JJJJj.', '.NNNNn.', '.NNNNn.', '.NNNn..',
            '.NNNn..', '.NNNn..', 'KKKKk..']
STRIDE = LISTENER[:17] + ['.NNNNn.', '.NNNnn.', 'NNN.Nn.', 'NN...nn', 'KK...KK']
# how far to the right of the doorway's middle the listener stands, by pose (None: away in the dark); turned round to leave
VISIT = {8: 9, 9: 7, 10: 5, 11: 3, 12: 1, 13: 0, **{q: 0 for q in range(14, 24)}, 24: 1, 25: 3, 26: 5, 27: 7, 28: 9}

INKS = {'elder': cloth(('ns_white', 8.8), 8.2, ('ns_blue', 5.6), ('ns_denim', 2.6)),
        'young': cloth(('ns_ceilidh_piano', 0.6), 3.8, ('ns_meadow', 4.6), ('ns_denim', 4.2)),
        'dancer': cloth(('ns_ceilidh_piano', 1.2), 7.0, ('ns_lupin', 5.6), ('ns_denim', 1.0)),
        'pianist': cloth(('ns_ochre', 4.4), 8.0, ('ns_red', 6.2), ('ns_denim', 2.0)),
        'listener': cloth(('ns_wool', 1.4), 7.4, ('ns_ochre', 6.2), ('ns_denim', 3.4))}


# ---- the hall

def room(T, P):
    """The rose wall over cream boards, lit by the hanging lamps; the stage and the floor in honey planks."""
    up = 0 * XX
    for x, y in P['lamps']:
        up = np.maximum(up, np.exp(-(np.hypot(XX - x, (YY - y - 4)) / P['reach']) ** 2))
    glow = P['glow'] * up * np.clip((YY - P['plain']) / 8.0, 0, 1)
    if not P['face']:
        glow = P['glow'] * up
    T.put(YY < 64, 'ns_ceilidh_wall', P['wall'] + np.round(glow * 4) / 4)
    r = P['rail']
    T.put(YY >= r, 'ns_ceilidh_wall', 7.6 - 0.9 * (XX % 5 == 2) + 0.6 * up)
    T.put(YY == r, 'ns_ceilidh_wall', 9.2)
    T.put(YY == r + 1, 'ns_ceilidh_wall', 5.6)
    b = P['base']
    T.put(YY == b - 1, 'ns_ceilidh_wall', 4.4)
    # the floor: long planks running toward us
    d = np.exp(-np.hypot((XX - P['pool'][0]) / 30.0, (YY - P['pool'][1]) / 13.0) ** 2)
    s = 5.4 + 2.4 * d
    row = (YY - b).astype(int)
    for q, x0 in ((2, 0), (6, 0), (11, 0), (16, 0)):
        s = s - 1.0 * ((row == q) & (np.abs(XX - (11 * q) % 57) > 4))
    T.put(YY >= b, 'ns_ceilidh_board', s)
    a, c, edge = P['stage']                                # its back row, its front row, its right end
    right = edge - (c - YY) * 0.5
    T.put((YY >= a) & (YY <= c) & (XX <= right), 'ns_ceilidh_board', 6.8 + 1.4 * d - 0.9 * ((YY.astype(int) - a) % 3 == 1) * ((XX + 9 * YY) % 37 > 5))
    T.put((YY == c) & (XX <= edge), 'ns_ceilidh_board', 8.8)
    T.put((YY > c) & (YY <= c + 3) & (XX <= edge), 'ns_ceilidh_board', 2.6 + 0.5 * (YY == c + 1))
    T.put((YY == c + 4) & (XX <= edge + 1), 'ns_ceilidh_board', 4.0)


SHADE = ['...jj...', '..kllk..', '.klmmml.', 'klmmnnnl', '.rsssrr.', '...ss...']


def lamp(T, x, y):
    """A plain hanging lamp with an enamel shade; (x, y): its left middle column and the row of its rim."""
    T.box(x, 0, x, y - 4, 'ns_ceilidh_piano', 1.6)
    T.sprite(SHADE, x - 3, y - 4, dict({ch: ('ns_meadow', s) for ch, s in zip('jklmn', (1, 1.6, 2.6, 3.4, 4.4))}, r=('ns_lamp', 8), s=('ns_lamp', 9.6)))


def doorway(T, P, p):
    """The open door: a pale frame, the night behind it and the door's own leaf swung in toward us on the right. Outside: stars, a dark hill, a path, a lamp on a post with a moth round it, and someone who listens."""
    x0, x1, top, b = P['door']
    G = Tones()
    inside = (XX >= x0) & (XX <= x1) & (YY >= top) & (YY < b)
    h = b - top
    G.put(inside, 'ns_night', np.round((1.0 + 4.2 * np.clip((YY - top) / (0.62 * h), 0, 1) ** 1.3) * 2) / 2)
    for x, y, s in P['stars']:
        G.dot(x0 + x, top + y, 'ns_night', s)
    hill = P['hill'] + 0.35 * (x1 - XX) * 0.5
    G.put(inside & (YY >= hill), 'ns_night_ground', 2.6)
    G.put(inside & (YY >= hill + 1), 'ns_night_ground', 1.8)
    path = [(P['hill'] + 1, x1 - 2.5, 0.6), (P['hill'] + 4, x1 - 4.0, 1.1), (b, x0 + 3.0, 3.2)]
    mid = np.interp(YY, [q[0] for q in path], [q[1] for q in path])
    half = np.interp(YY, [q[0] for q in path], [q[2] for q in path])
    way = inside & (YY >= path[0][0]) & (np.abs(XX - mid) <= half)
    G.put(way, 'ns_night_ground', 5.4 + 1.6 * np.clip((YY - b + 4) / 4, 0, 1))
    G.put(inside & (YY >= b - 2), 'ns_ceilidh_board', 5.0 + (YY - b + 2))           # the hall's light on the step
    lx, ly = P['post']
    G.box(lx, ly + 2, lx, P['hill'] + 3, 'ns_roof', 0.4)
    near = np.hypot(XX - lx - 0.5, YY - ly - 0.5)
    halo = inside & (near < 4.6) & (G.name == G.index('ns_night'))
    G.step[halo] += np.round(2.6 * (1 - near[halo] / 4.6) * 2) / 2
    for q in ((0, 0), (1, 0), (0, 1), (1, 1)):
        G.dot(lx + q[0], ly + q[1], 'ns_lamp', 9.4 if q[1] == 0 else 8.0)
    a = 2 * math.pi * (2 * p / BEATS) + 0.4
    G.dot(lx + 0.5 + 2.9 * math.cos(a), ly + 0.4 + 2.9 * math.sin(a), 'ns_white', 8.4)
    if p in VISIT:
        out = VISIT[p]
        rows = LISTENER if out == 0 else STRIDE if p % 2 else LISTENER
        if p >= 24:
            rows = [r[::-1] for r in rows]
        G.sprite(rows, P['stand'] + out, b - len(rows), INKS['listener'])
    G.step[~inside] = -1
    over(T, G)
    frame = (XX >= x0 - 2) & (XX < x0) & (YY >= top - 2) & (YY < b)
    T.put(frame, 'ns_ceilidh_wall', 9.2 - 2.4 * (XX == x0 - 1))
    T.put((YY >= top - 2) & (YY < top) & (XX >= x0 - 2), 'ns_ceilidh_wall', 9.2 - 2.4 * (YY == top - 1))
    leaf = (XX > x1) & (YY >= top - (XX - x1) * 0.8) & (YY <= b + (XX - x1) * 0.9)
    T.put(leaf, 'ns_blue', 3.0)
    T.put(leaf & (XX == x1 + 1), 'ns_blue', 5.4)
    m = (top + b) // 2
    T.put(leaf & (XX >= x1 + 3) & (((YY >= top + 3) & (YY <= m - 2)) | ((YY >= m + 6) & (YY <= b - 3))), 'ns_blue', 2.2)
    T.dot(x1 + 2, (top + b) // 2 + 3, 'ns_lamp', 8)


def piano(T, P):
    """An upright piano against the back wall: lid, plain front, a strip of keys on its shelf, and the case below."""
    x0, x1, top, foot = P['piano']
    T.box(x0, top, x1, foot, 'ns_ceilidh_piano', 4.2)
    T.box(x0, top, x1 + 1, top, 'ns_ceilidh_piano', 7.0)
    T.box(x0, top + 1, x1, top + 1, 'ns_ceilidh_piano', 1.0)
    T.box(x1, top + 1, x1, foot, 'ns_ceilidh_piano', 5.8)
    k = P['keys']
    T.box(x0, top + 2, x1 - 2, k - 2, 'ns_ceilidh_piano', 2.6)                      # the front panel, and the case below the keys
    T.box(x0, k + 4, x1 - 2, foot - 2, 'ns_ceilidh_piano', 2.4)
    T.box(x1 - 5, top + 2, x1 - 2, k - 3, 'ns_white', 8.6)                          # a sheet of music, turned a little to the lamp
    T.box(x1 - 5, top + 2, x1 - 5, k - 3, 'ns_white', 6.0)
    T.box(x0, k - 1, x1, k - 1, 'ns_ceilidh_piano', 0.6)
    T.box(x0, k, x1 + 1, k + 1, 'ns_white', 8.6)
    for x in range(x0, x1 + 1):
        if (x - x0) % 7 in (1, 3, 5):
            T.dot(x, k, 'ns_ceilidh_piano', 0.4)
    T.box(x0, k + 2, x1 + 1, k + 2, 'ns_ceilidh_piano', 5.6)
    T.box(x0, k + 3, x1, k + 3, 'ns_ceilidh_piano', 0.6)
    T.box(x0, foot - 1, x1, foot, 'ns_ceilidh_piano', 1.0)


# lupins cut for the jar, each drawn by hand: j to s are steps 0 to 9 of its ramp
SPRIG = [['.r.', '.q.', 'pr.', 'pqr', 'oqp', 'npq', 'opq', '.no'], ['.r', '.q', 'pr', 'oq', 'pq', 'no'], ['r.', 'q.', 'rp', 'qo', 'qp', 'on'], ['.r.', 'pq.', 'oqr', 'npq', 'opq', '.no']]


def jar(T, P):
    """Purple and pink lupins in a glass jar on the piano."""
    x, y = P['jar']
    for drawing, dx, up, hue in P['sprigs']:
        rows = SPRIG[drawing]
        for q in range(up):
            T.dot(x + dx + (0 if dx > 1 else 1), y - 4 - q, 'ns_meadow', 4.6)
        T.sprite(rows, x + dx, y - 4 - up - len(rows) + 1, {ch: (hue, i) for i, ch in enumerate('jklmnopqrs')})
    for dx, dy, s in ((-1, -5, 5.2), (0, -4, 6), (5, -5, 5.0), (4, -4, 4), (2, -4, 3.6), (3, -5, 5.4)):
        T.dot(x + dx, y + dy, 'ns_meadow', s)
    T.sprite(['tttt', 'uvvw', 'uvvw', '.uw.'], x, y - 3, dict(t=('ns_white', 8.8), u=('ns_blue', 6.8), v=('ns_meadow', 4.4), w=('ns_white', 8.0)))


def shadow(T, x, y, wide, deep=1.2):
    """A soft shadow on the boards under someone."""
    on = (np.abs(XX - x) / wide) ** 2 + (np.abs(YY - y) / 1.2) ** 2 <= 1
    on &= T.name == T.index('ns_ceilidh_board')
    T.step[on] -= deep


# ---- the two versions

PLAN = {
    True: dict(face=False, wall=4.2, plain=0, glow=3.0, reach=15.0, lamps=[(27, 9)], rail=31, base=45, stage=(42, 47, 46), pool=(26, 56), door=(53, 59, 13, 46), hill=33,
               stars=[(1, 3, 8.5), (5, 1, 7), (1, 11, 7.5), (2, 17, 6.5)], post=(57, 19), stand=53, piano=(0, 16, 28, 45), keys=37, jar=(1, 27), sprigs=[(1, -1, 2, 'ns_pink'), (0, 1, 4, 'ns_lupin'), (3, 4, 1, 'ns_pink'), (2, 5, 5, 'ns_lupin')],
               pianist=(4, 46), at=dict(elder=(17, 46), young=(33, 46)), dance=(40, 62)),
    False: dict(face=True, wall=5.2, plain=26, glow=2.0, reach=15.0, lamps=[(4, 11)], rail=39, base=49, stage=(47, 52, 46), pool=(30, 59), door=(55, 61, 19, 49), hill=38,
                stars=[(1, 2, 8.5), (0, 8, 7), (2, 13, 7)], post=(59, 24), stand=55, piano=(0, 16, 36, 50), keys=42, jar=(1, 35), sprigs=[(1, -1, 1, 'ns_pink'), (0, 1, 2, 'ns_lupin'), (3, 4, 0, 'ns_pink'), (2, 5, 3, 'ns_lupin')],
                pianist=(4, 52), at=dict(elder=(17, 51), young=(33, 51)), dance=(43, 62)),
}

_STILL = {}


def still(art):
    """What never moves."""
    if art not in _STILL:
        P, T = PLAN[art], Tones()
        room(T, P)
        for x, y in P['lamps']:
            lamp(T, x, y)
        piano(T, P)
        jar(T, P)
        for x, y in P['at'].values():
            shadow(T, x + 6, y, 7)
        shadow(T, P['pianist'][0] + 5, P['pianist'][1], 6)
        _STILL[art] = T
    return _STILL[art]


def frame_at(p, art):
    P, T = PLAN[art], Tones()
    over(T, still(art))
    doorway(T, P, p)
    over(T, pianist(*P['pianist'], p, INKS['pianist']), 1.0)
    for who in ('young', 'elder'):
        over(T, fiddler(who, *P['at'][who], 'nmf'.index(BOWS[who][p]), INKS[who], P['face']), 1.4)
    shadow(T, P['dance'][0] + 6, P['dance'][1], 7, 1.6)
    over(T, dancer(*P['dance'], p, INKS['dancer'], P['face']), 1.4)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'ceilidh')


if __name__ == '__main__':
    wall = pk.shade('ns_ceilidh_wall', PLAN[False]['wall'])
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies={'hall wall': [(0, wall), (26, wall)]})
    pk.finish(problems, code)
