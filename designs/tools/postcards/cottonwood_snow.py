"""cottonwood-snow: one of the Kansas series, for 13 June 2028. Two children have a snowball fight with cottonwood fluff at noon in June.

The cottonwood is the state tree of Kansas and grows all over the state, 70 to 100 feet high; old bark is ashy gray and
deeply furrowed between broad ridges, the leaves are triangles, and the female trees let go of their cotton in May or early
June (Kansas Forest Service). The Kansas Historical Society says the cotton gives an appearance of snow; the National Park
Service, that it piles up in small drifts; Purdue Extension, that it lies on roads and paths for about two weeks. Trunks of
three to six feet and more stand along streams (Kansas Wildflowers and Grasses): here one of thirteen dots, at about twelve
dots to the metre, beside children of eight and nine, 128 and 133 centimetres in the growth tables of the CDC.

The ball is eight dots, and each of them becomes one speck: a throw against the breeze runs out, and the breeze carries the
specks up and back over the creek. The only hit is a flake that lands by itself on the boy's hat.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'cottonwood-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Snow in June", "category": "nature",
        "description": "Noon in the middle of June, and it is snowing in Kansas: the big old cottonwoods along the creek are letting go of their fluff, and it lies white along the farm lane. Two children in shorts have fetched their winter hats for a snowball fight. She throws, he ducks behind the trunk, and the ball comes apart in the air and sails off over the creek. The only hit of the day comes down by itself, on his bobble. "
                       "#kansas #cottonwood #june #summer #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ks_shortgrass': pk.make_ramp(['#1E4A38', '#3C7242', '#6A9C48', '#9CC25C', '#CCDE8C', '#F6F8D0']),
    'ks_fluffnoon': pk.make_ramp(['#12343C', '#2C5C54', '#5C8A70', '#9AB89A', '#D6E0CC', '#FFFFFA']),
    # ---- carried over through Greece's opener from earlier series, colours unchanged
    'ks_dryearth': pk.make_ramp(['#4A3830', '#846C50', '#B69C72', '#DAC698', '#F0E4C0', '#FFFBE8']),
    'ks_canalwater': pk.make_ramp(['#06343E', '#0C5E68', '#1C8C90', '#58B8B0', '#A6DCD0', '#EEFCF4']),
    'ks_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ks_pumpkin': pk.make_ramp(['#6E220E', '#B44610', '#EC7A1C', '#FEAA48', '#FFD690', '#FFF6E0']),
    'ks_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'ks_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'ks_maplebark': pk.make_ramp(['#1E1A2A', '#443C44', '#70665F', '#A0948A', '#CEC2AC', '#F4ECD6']),
    'ks_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'ks_elmgreen': pk.make_ramp(['#0E2C2E', '#275838', '#568A38', '#96BE48', '#CEE286', '#F6FAD4']),
    'ks_carngreen': pk.make_ramp(['#06262C', '#0E4A40', '#1E7E4C', '#52B056', '#A6D876', '#F0F6BC']),
    'ks_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'ks_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'ks_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'ks_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ks_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ks_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ks_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'ks_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('ks_fluffnoon', 'ks_icemorning',)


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


# ---- the story, pose by pose (32 poses), counted from the moment she reaches into the fluff; the loop opens at pose OPEN
OPEN = 9
#      she: how she stands, what the arms do, where she looks
HER_BODY = {0: 'crouch', 4: 'half', 5: 'stand', 10: 'step', 14: 'stand', 30: 'half', 31: 'crouch'}
HER_ARMS = {0: 'gather', 4: 'press', 7: 'back', 10: 'throw', 11: 'after', 14: 'hang', 16: 'wonder', 23: 'hang', 24: 'point', 26: 'hang', 30: 'low', 31: 'gather'}
HER_LOOK = {0: 'down', 5: 'level', 14: 'level', 15: 'up', 19: 'over', 24: 'level', 31: 'down'}
#      he: column of his body, row of his soles, how he stands, arms, look
HIS_X = {0: 25, 6: 23, 7: 21, 8: 17, 20: 19, 21: 22, 22: 25}
HIS_FOOT = {0: 56, 6: 55, 7: 54, 20: 54, 21: 55, 22: 56}
HIS_BODY = {0: 'stand', 6: 'run', 7: 'run2', 8: 'crouch', 15: 'lean', 20: 'run2', 21: 'run', 22: 'stand'}
HIS_ARMS = {0: 'hang', 6: 'run', 8: 'hold', 14: 'hold', 20: 'run', 22: 'wonder', 28: 'hang'}
HIS_LOOK = {0: 'level', 16: 'up', 26: 'high', 28: 'level'}


# ---- the two children. A head is six columns and the nose; from the bobble: two rows of bobble, two of crown, the ribbed cuff, forehead, eye, nose, chin
def who(skin, step, hair, tone, shirt, st, short, sh, shoe, hat, ht, cuff, bob):
    return dict(s=(skin, step), S=(skin, step - .9), e=('ks_hair', .2), n=(skin, step), h=(hair, tone), H=(hair, tone + .9), o=(shirt, st), O=(shirt, st - 1.1),
                b=(short, sh), B=(short, sh - .9), k=shoe, K=(shoe[0], shoe[1] - 1), g=(hat, ht), G=(hat, ht - 1), c=(hat, cuff), C=(hat, cuff - 1.2), p=bob, P=(bob[0], bob[1] - 1))


GIRL = who('ks_skincoffee', 4.7, 'ks_hair', .6, 'ks_cloth_yellow', 6.0, 'ks_boatblue', 3.0, ('ks_coral', 4.6), 'ks_carngreen', 5.0, 8.0, ('ks_carngreen', 8.8))
BOY = who('ks_skinlight', 5.4, 'ks_straw', 5.4, 'ks_cloth_teal', 4.6, 'ks_dog', 2.6, ('ks_denim', 1.6), 'ks_pumpkin', 3.2, 6.8, ('ks_tangerine', 6.0))
CAP = ['..pp...', '..PP...', 'Ggggg..', 'Gggggg.']
HEAD = {'level': CAP + ['cCcCcc.', 'hhssss.', 'hhsses.', 'hhssssn', '.hssss.'],
        'up': ['.pp....', '.PP....', 'Ggggg..', 'Ggcccc.', 'cccsss.', 'hhsses.', 'hhssssn', 'hhssss.', '.hsss..'],
        'high': ['pp.....', 'PPggg..', 'Ggggg..', 'Ggcccc.', 'cccsss.', 'hhsses.', 'hhssssn', '.hsss..', '..ss...']}
HEAD['down'] = HEAD['level']
CURL = {'level': ((-1, 6), (-1, 7), (0, 8)), 'up': ((-1, 5), (-1, 6), (-1, 7), (0, 8))}

#      bodies: rows from the soles up to the shoulders, first column -1; where the front and the back shoulder are; where the head's chin is
BODY = {'stand': (['.ooooo.', '.Ooooo.', '.Ooooo.', '.Ooooo.', '.Bbbbb.', '.BB.bb.', '.ss.SS.', '.ss.SS.', '.ss.SS.', '.kk.KKK'], (5, -9), (-1, -9), (0, -11)),
        'step': (['..ooooo', '..Ooooo', '.Ooooo.', '.Ooooo.', '.Bbbbb.', '.BB.bb.', '.ss..SS', 'ss...SS', 'ss...SS', 'kk...KKK'], (6, -9), (0, -9), (1, -11)),
        'half': (['..oooo.', '.Ooooo.', '.Oooo..', '.Oooo..', 'BBbbbb.', 'BBbbbbs', '.ss.ss.', '.ss.ss.', '.kk.KKK'], (5, -8), (-1, -7), (1, -10)),
        'crouch': (['..oooo.', '.Ooooo.', '.Oooo..', 'BBbbbs.', 'BBbbss.', '.ss.ss.', '.kk.KKK'], (5, -6), (-1, -5), (1, -8)),
        'lean': (['....ooooo', '...Ooooo', '..Ooooo', '.Ooooo.', '.Bbbbb.', '.BB.bb.', '.ss.SS.', '.ss.SS.', '.ss.SS.', '.kk.KKK'], (7, -9), (2, -9), (3, -11)),
        'run': (['.ooooo.', '.Ooooo.', '.Ooooo.', '.Ooooo.', '.Bbbbb.', '.BB.bb.', 'ss...SS', 's....SS', 'k....SS', '.....KKK'], (5, -9), (-1, -9), (0, -11)),
        'run2': (['.ooooo.', '.Ooooo.', '.Ooooo.', '.Ooooo.', '.Bbbbb.', '.Bbbbb.', '..ssSS.', '..ssS..', '..ssK..', '..kkk..'], (5, -9), (-1, -9), (0, -11))}
#      arms: six pixels from the shoulder to the hand, each sharing an edge with the next, then the thumb; two of sleeve. Offsets from the shoulder, forward positive
ARM = {'hang': (((0, 0), (0, 1), (0, 2), (1, 2), (1, 3), (1, 4), (2, 4)), ((0, 0), (0, 1), (-1, 1), (-1, 2), (-1, 3), (-1, 4), (-2, 4))),
       'gather': (((0, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4), (2, 4)), None),
       'low': (((0, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4), (2, 4)), None),
       'press': (((-2, 0), (-2, 1), (-1, 1), (0, 1), (1, 1), (2, 1), (2, 0)), None),
       'back': (((0, 0), (0, 1), (1, 1), (2, 1), (2, 0), (3, 0), (3, -1)), ((0, 0), (-1, 0), (-2, 0), (-2, -1), (-3, -1), (-3, -2), (-2, -2))),
       'throw': (((0, 0), (1, 0), (2, 0), (2, -1), (3, -1), (4, -1), (4, -2)), ((0, 0), (0, 1), (-1, 1), (-1, 2), (-2, 2), (-2, 3), (-3, 3))),
       'after': (((0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2), (3, 3)), ((0, 0), (0, 1), (-1, 1), (-1, 2), (-2, 2), (-2, 3), (-3, 3))),
       'wonder': (((0, 0), (0, 1), (1, 1), (2, 1), (2, 0), (3, 0), (3, -1)), ((0, 0), (0, 1), (-1, 1), (-2, 1), (-2, 0), (-3, 0), (-3, -1))),
       'point': (((0, 0), (0, 1), (1, 1), (1, 0), (2, 0), (2, -1), (3, -1)), ((0, 0), (0, 1), (-1, 1), (-1, 2), (-1, 3), (-1, 4), (-2, 4))),
       'run': (((0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 1), (3, 1)), ((0, 0), (0, 1), (-1, 1), (-1, 2), (-2, 2), (-2, 1), (-3, 1))),
       'hold': (None, None)}


def limb(T, k, at, way, m, foot, far, bent=False):
    for i, (a, b) in enumerate(way):
        T.dot(m(at[0] + a), foot + at[1] + b, *k[('O' if far or bent else 'o') if i < 2 + bent else ('S' if far else 's')])


def kid(T, k, x, foot, body, arms, look, left, turn=False, dip=0):
    """One child: x the left column of a body five wide, foot the row of the soles; left: facing left; turn: the head looks over the shoulder; dip: rows the head sinks between the shoulders."""
    rows, front, back, chin = BODY[body]
    chin = chin[0], chin[1] + dip
    m = (lambda i: x + 4 - i) if left else (lambda i: x + i)
    fore, rear = ARM[arms]
    if rear:
        limb(T, k, back, rear, m, foot, arms != 'hang')
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(m(i - 1), foot - len(rows) + 1 + j, *k[ch])
    for i in () if dip else (2, 3):
        T.dot(m(i + chin[0]), foot + chin[1] + 1, *k['S'])
    face = HEAD[look]
    west = left != turn
    x0 = m(chin[0]) - 6 if left and west else m(chin[0]) - 5 if left else m(chin[0]) if not west else m(chin[0]) - 1
    T.sprite(face, x0, foot + chin[1], k, flip=west)
    if k is GIRL:                                                               # her curls stand out a little behind the ear
        for i, j in CURL['up' if look in ('up', 'high') else 'level']:
            T.dot(x0 + (6 - i if west else i), foot + chin[1] - 8 + j, *k['h'])
    if fore:
        limb(T, k, front, fore, m, foot, False, arms == 'press')       # before the shirt the sleeve goes to the elbow, a tone darker


# ---- the ball: eight pixels in a square of three with one corner missing; each of them becomes one speck
BITS = ((-1, -1), (0, -1), (-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (1, 1))
FLUFF = 'ks_fluffnoon'
#      in flight: pose, middle of the ball
FLY = {10: (38, 45), 11: (35, 44)}
#      after that the way of each speck, pose by pose
LOOSE = 12
#      the first three poses of coming apart, drawn by hand: middle, then the place of each speck about it
APART = (((33, 43), ((-2, -1), (0, -1), (-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (2, 1))),
         ((32, 43), ((-3, -1), (0, -2), (-2, 0), (0, 0), (2, -1), (-1, 2), (1, 1), (3, 1))),
         ((32, 43), ((-4, -1), (-1, -4), (-3, 1), (0, 0), (2, -2), (-3, 3), (1, 2), (4, 1))))
#      then the breeze has them: rows each climbs, how readily it goes along
CLIMB = (11, .98), (8.6, 1.14), (12, .94), (10, 1.04), (9.4, 1.26), (13.2, 1.0), (12.4, 1.1), (10.6, 1.2)


def speck_way(n):
    """Where speck n is, t poses after the ball begins to loosen: the throw runs out, the breeze takes over and carries it up and back over the creek."""
    out = [(x + b[n][0], y + b[n][1]) for (x, y), b in APART]
    x, y = out[-1]
    rise, quick = CLIMB[n]
    vx, vy = (out[2][i] - out[1][i] for i in (0, 1))
    for t in range(3, 40):
        x += .5 * vx * .55 ** (t - 3) + min(1, (t - 2) / 5) * 1.85 * quick
        y += .5 * vy * .55 ** (t - 3) - (rise / 9 if t < 12 else 0) + (.4 * np.sin(t * .8 + n * 1.7) if t > 11 else 0)
        out.append((round(x), round(y)))
    return out


WAYS = [speck_way(n) for n in range(8)]


def ball(T, x, y, wide=False):
    for a, b in BITS:
        T.dot(x + a, y + b, FLUFF, 7.4 if (a, b) == (0, 1) else 9.6)
    if wide:
        T.dot(x + 2, y, FLUFF, 9.0)


def specks(T, q):
    for way in WAYS:
        for t in (q - LOOSE, q - LOOSE + BEATS):
            if 0 <= t < len(way) and way[t][0] < N:
                T.dot(*way[t], FLUFF, 9.6)


# ---- the falling fluff: one row a beat, each on its own way: first column, first row, columns drifted in all, wobble, first pose, last row
FALL = ((2, 0, 7, 0, 0, 60), (57, 0, 5, 1, 9, 60), (30, 35, 8, 3, 6, 52))
#      the one flake that lands on his bobble
HIT = 25


def flakes(T, q):
    for x0, y0, drift, w, first, last in FALL:
        for t in range((q - first) % BEATS, 2 * (last - y0), BEATS):
            f = t / (2 * (last - y0))
            T.dot(x0 + drift * f + 1.3 * np.sin(t * .23 + w * 1.9), y0 + t // 2, FLUFF, 9.6)


def flake(T, q, look):
    """It comes down where nobody looks, and sits on the bobble until he runs again."""
    if q >= HIT or q < 6:
        for i in range(3):
            T.dot((25 if look == 'high' else 27) + i, 36, FLUFF, 9.8 - 1.4 * (i == 0))
    elif q >= HIT - 15:
        t = HIT - q
        T.dot(28 - .55 * t + .8 * np.sin(t * .8), 36 - (t + 1) // 2, FLUFF, 9.8)


# ---- the place
BARK, LEAF = 'ks_maplebark', 'ks_elmgreen'
FIVE, FOUR = ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)), ((1, 1), (1, -1), (-1, 1), (-1, -1))


def uncross(s, rounds=5):
    """No five dots of one tone stand as a cross: the middle one takes a corner's tone."""
    for _ in range(rounds):
        five, four = (np.stack([np.roll(s, d, (0, 1)) for d in D]) for D in (FIVE, FOUR))
        s = np.where((five.min(0) > four.max(0)) | (five.max(0) < four.min(0)), four[0], s)
    return s


def leaves(T, masses, seed, base, lit, lo, hi):
    """Leaf masses: ellipses with a ragged edge, lit from behind and above."""
    on, s = np.zeros((N, N), bool), np.zeros((N, N))
    for i, (cx, cy, rx, ry) in enumerate(masses):
        r = np.hypot((XX + .5 - cx) / rx, (YY + .5 - cy) / ry) + .4 * (vn(XX, YY, 2.2, seed + i) - .5)
        m = r < 1
        v = base - lit * (YY - cy) / ry + .5 * lit * (XX - cx) / rx + 2.4 * (vn(XX, YY, 1.6, seed + 30 + i) - .5)
        s, on = np.where(m, v, s), on | m
    T.put(on, LEAF, uncross(whole(np.clip(s, lo, hi), 1)))
    return on


def far_trunks(T):
    for x, w, top in ((36, 2.4, 22), (55, 3.4, 20)):
        for bend, y0 in ((.0, 36), (.5, 27), (-.45, 25)):
            on = (np.abs(XX + .5 - x - (y0 - YY) * bend) < w / (2 if not bend else 3) + (YY > 33) * .6) & (YY >= top) & (YY < y0)
            T.put(on, BARK, np.where(XX + .5 < x, 2.6, 4.2))


def far_side(T, art):
    """Beyond the creek: a dark wood, two more old cottonwoods before it with the sun in their crowns, a sunny bank."""
    T.put(YY < 42, 'ks_icemorning', whole(np.interp(YY, (0, 14, 30), (4.8, 5.7, 7.0)), 4))
    row = 30 - 1.6 * np.sin(XX * .21 + 2) - 2 * (vn(XX, 0 * XX, 3, 8) - .5)
    T.put((YY >= row) & (YY < 36), LEAF, uncross(whole(2.0 + 1.6 * (vn(XX, YY, 2.4, 9) - .5) + .6 * (YY < row + 1.5), 1)))
    far_trunks(T)
    if art:
        leaves(T, FAR, 143, 4.0, 1.7, 2, 7)
    T.put((YY >= 34) & (YY <= 35), LEAF, whole(np.where(vn(XX, YY, 3, 4) > .45, 6, 5), 1))


def creek(T):
    s = 3.2 - .7 * (YY - 36) / 7
    long = vn(XX * .32 + YY * 2.7, YY * 3.1, 1.6, 14)
    s = np.where(long > .68, s + 1.5, s) - .8 * (YY == 36)
    T.put((YY >= 36) & (YY <= 45), 'ks_canalwater', whole(s, 2))


def ripples(T, q):
    """The creek runs: short level dashes that slide along, one column a beat."""
    for i, (x, y, n) in enumerate(((3, 38, 3), (23, 40, 4), (31, 37, 3), (41, 39, 5), (52, 37, 3), (59, 40, 4), (33, 42, 4), (56, 42, 3))):
        for j in range(n):
            T.dot((x + q // 2 + j) % 64 if i % 2 else (x + (q + 1) // 2 + j) % 64, y, 'ks_canalwater', 5.0)


def ground(T):
    edge = 43 + (vn(XX, 0 * XX, 4, 21) > .4)
    g = 4.6 + 1.5 * (vn(XX, YY * 1.7, 3.4, 12) - .5) - 1.9 * ((np.hypot((XX - 13) / 25, (YY - 53) / 8) < 1) & (vn(XX, YY * 1.5, 3.6, 17) < .66))
    T.put(YY >= edge, 'ks_shortgrass', uncross(whole(g, 1)))


def lane_row(x):
    return 53.5 + .9 * np.sin(np.asarray(x, float) * .09 + .6)


#      the drifts, low and round: row from the lane's far edge, then middle, half width and height of each
DRIFT = (0, ((34, 4.5, 2.5), (57.5, 7, 3.1))), (4, ((9, 6, 1.4), (29, 7, 1.7), (55, 5, 1.6))), (9, ((3, 5, 1.8), (17, 8, 2.7), (31, 4, 1.3), (45, 8, 2.6), (61, 5, 2.2)))


def lane(T):
    """Two earth ruts with grass between them, and the fluff that has gathered along their edges."""
    v = YY - lane_row(XX)
    dirt = ((v >= 0) & (v < 3)) | ((v >= 5) & (v < 8))
    shade = (np.hypot((XX - 13) / 25, (YY - 53) / 8) < 1) & (vn(XX, YY * 1.5, 3.6, 17) < .66)
    T.put(dirt, 'ks_dryearth', whole(5.4 + .8 * (vn(XX, YY * 2, 2.6, 41) - .5) - 1.6 * shade, 2))
    sun = np.zeros((N, N))
    for foot, domes in DRIFT:                                                   # a drift: its foot on one line, its back round and a little uneven
        high = np.max([h * np.sqrt(np.clip(1 - ((XX - c) / w) ** 2, 0, 1)) for c, w, h in domes], 0)
        high = high + 1.1 * (_hash(XX, 0 * XX, foot + 3) - .5) * (high > .2)
        up = np.round(foot + lane_row(XX)) - YY
        on = (up >= 0) & (up < high)
        sun = np.where(on, np.where((up < 1) & (high > 1.4), 7.6, 9.4), sun)
    heap = (np.hypot((XX - 40.5) / 4.4, (YY - 58.4) / 3) < 1) & (YY <= 58)
    sun = np.where(heap, np.where(YY == 58, 7.4, 9.4), sun)
    foot = (np.hypot((XX - 19) / 3, (YY - 56) / 2.6) < 1) & (YY <= 56) | (np.hypot((XX - 4) / 6, (YY - 56) / 2.6) < 1) & (YY <= 56)
    sun = np.where(foot, np.where(YY == 56, 7.4, 9.0), sun)
    loose = (_hash(XX, YY, 77) > .965) & (XX > 24) & (v > -4) & (v < 11)
    sun = np.where(loose & (sun == 0), 8.6, sun)
    thick = sun > 0
    T.put(thick, FLUFF, whole(sun - 1.2 * (shade & (XX < 22)), 2))


def trunk(T, art, top=0):
    """The old cottonwood: thirteen columns, broad ridges between furrows that meet and part, a fork, roots."""
    left = np.interp(YY, (0, 20, 26, 44, 52, 56), (8, 7, 5, 5, 3.6, 1.2))
    right = np.interp(YY, (0, 14, 24, 44, 52, 56), (16, 17, 18, 18, 19.6, 22.4))
    on = (XX >= left) & (XX <= right) & (YY <= 55 - (np.abs(XX - 12) > 8) + (np.abs(XX - 12) < 3))
    dx, dy = -13, -22                                                           # the second stem of the fork leans out to the left
    t = np.clip(((XX - 9) * dx + (YY - 25) * dy) / (dx * dx + dy * dy), 0, 1)
    second = np.hypot(XX - 9 - t * dx, YY - 25 - t * dy) < 3.6 - .8 * t
    u = np.where(second & ~on, .15 + .5 * (np.hypot(XX - 9 - t * dx, YY - 25 - t * dy) < 1.6), (XX - left) / (right - left))
    s = 3.0 + 2.2 * u + .8 * (vn(XX, YY * .5, 1.5, 6) - .5)
    for j in range(5):
        way = left + (j + .55) * (right - left) / 5 + 1.25 * np.sin(YY * .3 + np.pi * j + .5 * np.sin(YY * .13 + j))
        d = XX - np.round(way)
        s = np.where((d == 0) & ~(second & ~on), 1.2 + u, np.where(d == 1, s + .6, s))
    s = np.where((second & ~on) & (np.mod(np.round(XX - YY * .55), 3) == 0), 1.4, s)
    s = np.where((XX >= right - .9) & (vn(XX * 0, YY, 2.6, 5) > .3), 6.4, s)
    if not art:                                                                 # it goes up into the shade beside the clock
        s = np.clip(s, .8, 6.4) * np.interp(YY, (4, 32), (.3, 1))
    T.put((on | second) & (YY >= top), BARK, whole(np.clip(s, .6, 6.4), 2))


FAR = ((36, 17, 12, 9), (30, 23, 8, 5), (57, 14, 11, 11), (48, 22, 8, 5), (62, 24, 7, 5))
ROUND = ((3, 2, 12, 9), (14, 0, 14, 8), (32, 0, 14, 7), (52, -1, 14, 7), (24, 7, 8, 5), (1, 17, 5, 6))
RIM = ((4, 27, 7, 4), (31, 27.6, 8, 2.1), (46, 27.4, 9, 2.3), (60, 25, 8, 5), (62, 12, 5, 10), (1, 10, 5, 13), (22, 27.6, 5, 2))


#      what is left of the sky under the crowns in the face: three small holes at three heights, clear of the trunks
HOLES = (28, 31), (29, 31), (29, 30), (42, 30), (43, 30), (47, 32), (48, 32), (48, 33)


def close_hedge(T):
    """The face: hedge and crown shade meet, and the two far trunks run up into the shade."""
    T.put((YY >= 28) & (YY < 34) & (XX > 17), LEAF, uncross(whole(1.9 + 1.5 * (vn(XX, YY, 2.4, 9) - .5), 1)))
    leaves(T, RIM, 80, 2.6, 1.4, 1, 6)
    for x0, x1, top in ((35, 36, 24), (53, 56, 22)):
        on = (XX >= x0) & (XX <= x1)
        T.put(on & (YY >= top) & (YY < 26), FLUFF, whole(np.interp(YY, (top, 25), (.75, .25)), 4))      # up there only a darker tone of the shade
        T.put(on & (YY >= 26) & (YY < 34), BARK, whole(np.where(XX < (x0 + x1 + 1) / 2, 2.6, 4.2) * np.interp(YY, (26, 31), (.3, 1)), 2))
    for x, y in HOLES:
        T.dot(x, y, 'ks_icemorning', 5.4)


def scene(p, art):
    q = (p + OPEN) % BEATS
    T = Tones()
    far_side(T, art)
    creek(T)
    ripples(T, q)
    ground(T)
    lane(T)
    if art:
        leaves(T, ROUND, 60, 3.0, 1.6, 1, 6)
    else:
        T.put((YY < 27) & ((YY < 26) | (XX < 60)), FLUFF, whole(np.interp(YY, (0, 12, 25, 27), (.2, .5, 1.0, 1.2)), 4))
        close_hedge(T)
    trunk(T, art)
    flakes(T, q)
    # he is behind the trunk or before it
    hidden = 7 <= q <= 20
    if hidden:
        kid(T, BOY, at_pose(HIS_X, q), at_pose(HIS_FOOT, q), at_pose(HIS_BODY, q), at_pose(HIS_ARMS, q), at_pose(HIS_LOOK, q), q == 7)
        trunk(T, art, 34)
        if 8 <= q < 20:
            y = at_pose({8: 48, 15: 46}, q)
            for x, r in ((18, y), (17, y), (18, y + 1)):
                T.dot(x, r, *BOY['s'])
    else:
        kid(T, BOY, at_pose(HIS_X, q), at_pose(HIS_FOOT, q), at_pose(HIS_BODY, q), at_pose(HIS_ARMS, q), at_pose(HIS_LOOK, q), q == 6)
    flake(T, q, at_pose(HIS_LOOK, q))
    specks(T, q)
    look = at_pose(HER_LOOK, q)
    kid(T, GIRL, 46, 58, at_pose(HER_BODY, q), at_pose(HER_ARMS, q), 'up' if look == 'over' else look, True, look == 'over', q in (26, 28))      # she laughs: the shoulders shake, the eyes stay open
    if 2 <= q < 4:
        ball(T, 41, 55, True)
    elif 4 <= q < 7:
        y = 50 if q < 5 else 49
        ball(T, 41, y)
        for j in (y - 1, y):                                                    # of the far arm only the fingers show, round the ball
            T.dot(39, j, *GIRL['S'])
    elif 7 <= q < 10:
        ball(T, 55, 45)
    elif q in FLY:
        ball(T, *FLY[q])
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'snow in june')


if __name__ == '__main__':
    skies = {'the shade of the crowns': [(y, pk.shade(FLUFF, s)) for y, s in ((0, .2), (24, 1.0))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
