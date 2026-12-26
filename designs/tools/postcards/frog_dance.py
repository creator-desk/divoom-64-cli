"""frog-dance: one of the Sweden series, for 23 June 2028. Midsummer Eve in Dalarna: a green meadow by a lake in long gold light, everybody hopping round the foot of a leafy pole with their hands flapping at their ears, and in front, on a wooden chair, a grandfather with a white beard who will not. Both palms on both knees, a shake of the head. Not with these.

The hop. A frame on the ground, straight legs, hands folded flat at the ears and a closed smile, which is how the loop starts; then two frames in the air, legs hanging together, both feet two pixels clear over a shadow that stays on the grass, fingers up, everybody laughing. That is 1.67 hops a second, all in step. The hands are the frog: beside the ears, thumb to the temple, elbows low and out. Nobody moves more than three or four pixels a pose, and nobody moves without a hop.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). A girl of the ring stands before him with two open hands, not touching; he smiles, shakes his head a pixel left and right, turned to her all the while, and pats his knee. She hops off backward, still beckoning. His toe taps, his head nods to the beat, his eyes go left and come back, and the smile becomes a laugh. He pushes himself up from the front edge of the chair, feet flat, both hands on his knees. Frame 16: the chair is empty. He hops into the open side of the ring, twice as high as anybody, his hair flying, and lands on one leg; the others give him room and face him. He hops back and drops onto the chair, laughing, both hands still flapping at his ears like the dancers', a toe tapping. The girl holds out her hands again, and his palms go down on his knees, as if nothing had been.

What is not so. The ring does not go round: it opens for him and closes again. A lap would hide people behind the pole for several hops and take longer than the loop.

The face. The clock and the date stand on the calm slate end of the evening sky. Nothing moves above row 28 between columns 10 and 54; the pole stands to the right of the digits, and the ring has one dancer fewer, the man, so that everybody stays whole inside the picture, clear of the pole and of each other. In the art all six are there, and the sky runs down to gold.

The pole. Only its leafy foot is here, cut by the upper edge: no crossbar and no hanging rings. In Dalarna the wreaths hang higher up than this picture reaches.

Facts, each from a page that was read. Visit Sweden, on midsummer in Dalarna: Midsummer Eve is always a Friday from 19 to 25 June, which in 2028 is the 23rd; strawberries and coffee belong to the day, and in one village the pole goes up in the early evening. Visit Dalarna: the pole at Leksand is 26 m tall, raised by hand, and the ring dances after it are the best of the evening, the frog one among them. Nordiska museet: people have danced round the pole since the 19th century at least, the word for it comes from decking with leaves and not from the month, and the frog song was first printed in a songbook in the 1920s. Time Out Sweden: grown people hop in a ring round the pole like frogs. sunrise-sunset.org: the latest sunset of the year at Mora is at about half past ten on 23 June, so this gold light is that of nine o'clock or so.

Not found in a source of that kind: the hands at the ears. That part is from general knowledge of the dance.

Sizes. About 8 px to the metre: 14 px for the grown-ups, 12 for the children, 16 for him with his hair. The Leksand pole would be some 210 px tall. The others clear the ground by 2 px, a quarter of a metre; he clears it by 4, half a metre, which is the joke. Heads are nearly half as large again as in life, so that they have faces, and the chair is 11 px high to match.

The six are told apart by hair, height and clothes: brown, fair, ash and red hair, short auburn under a wreath, and his white hair and beard over rosy cheeks. Clothes are of today, and the two leaf wreaths have single flowers, white and pink in one, white and yellow in the other. Nobody is a real person and the lake is none in particular.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'frog-dance'
FRAMES, SPEED = 48, 200
META = {"title": "Not with My Knees", "category": "holiday",
        "description": "Midsummer Eve in Dalarna, a meadow by a lake in long gold light. Everybody hops round the leafy pole like small frogs, hands flapping at their ears. One grandfather stays on his chair: both palms on his knees, a shake of the head, not with these. The music goes on, his foot taps, he looks away, he looks back. Then the chair is empty, and nobody hops higher. "
                       "#sweden #midsummer #dance #grandfather #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'sv_birchgold': pk.make_ramp(['#26381E', '#5A7228', '#9CAA34', '#DCCA4C', '#F8EA90', '#FFFCE0']),
    'sv_longgold': pk.make_ramp(['#2C3C58', '#6C6672', '#BA9068', '#F0BE68', '#FCE09A', '#FFF8DC']),
    'sv_pinecool': pk.make_ramp(['#0A2430', '#1C4848', '#40725E', '#80A078', '#C0D0A8', '#F2F8E0']),
    # ---- carried over through Kansas's opener from earlier series, colours unchanged
    'sv_junecrown': pk.make_ramp(['#08302C', '#155036', '#2F7E34', '#6CB038', '#B4DA5C', '#F2FAB8']),
    'sv_shortgrass': pk.make_ramp(['#1E4A38', '#3C7242', '#6A9C48', '#9CC25C', '#CCDE8C', '#F6F8D0']),
    'sv_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'sv_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'sv_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'sv_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'sv_tangerine': pk.make_ramp(['#4A1024', '#98300E', '#DA560A', '#FF8214', '#FFB65C', '#FFEAC8']),
    'sv_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'sv_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'sv_wallpink': pk.make_ramp(['#4E1C4A', '#9A2C66', '#DA4E82', '#F4869A', '#FCC0B4', '#FFEADA']),
    'sv_icemorning': pk.make_ramp(['#1E4E96', '#4484C6', '#86B8E2', '#B8D8EE', '#DEEAEE', '#FBF3E0']),
    'sv_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'sv_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'sv_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'sv_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'sv_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'sv_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'sv_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'sv_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'sv_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'sv_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
    'sv_ginger': pk.make_ramp(['#3C1A24', '#7C3626', '#C2642C', '#E8924A', '#F8CA90', '#FFF0D8']),
    'sv_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('sv_birchgold', 'sv_longgold', 'sv_pinecool', 'sv_junecrown', 'sv_icemorning',)


def beat(k):
    """A beat of three frames: one on the ground, where the loop starts, and two in the air."""
    k = (k + 2) % FRAMES
    return k // 3 * 2 + (k % 3 == 2)


BEATS = FRAMES // 3 * 2          # 32 poses a loop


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

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


GRASS, GOLD, LEAF, SKY = 'sv_shortgrass', 'sv_birchgold', 'sv_junecrown', 'sv_longgold'
# where things stand in each version: the pole and its foot, his chair's left edge and ground row, the spot before it, his spot in the ring, hers before him, the table's, the lake's near edge
AT = {False: dict(pole=59, foot=51, chair=(10, 61), up=(23, 61), star=(29, 62), asks=(33, 60), table=(0, 56), lake=36),
      True: dict(pole=42, foot=43, chair=(10, 62), up=(23, 62), star=(27, 57), asks=(33, 61), table=(0, 57), lake=26)}
# the ring round the pole's foot, open on the side toward him: where each one hops at first and where when he is in it; nobody passes behind the pole
RING = {False: {'aunt': ((23, 43), (17, 43)), 'boy': ((36, 43), (31, 43)), 'woman': ((49, 43), (46, 43)), 'girl': ((42, 61), (42, 61))},
        True: {'aunt': ((21, 36), (17, 38)), 'woman': ((34, 34), (30, 34)), 'boy': ((56, 36), (51, 34)), 'man': ((46, 50), (55, 50)), 'girl': ((40, 53), (40, 53))}}

#      the grandfather, pose by pose. On the chair: how far his head is moved over and up, eyes, mouth, the near hand, the far hand, toe
HIS = {0: (0, 0, 'her', 'smile', 'knee', 'knee', 0), 1: (-1, 0, 'her', 'smile', 'knee', 'knee', 0), 2: (1, 0, 'her', 'smile', 'knee', 'knee', 0), 3: (-1, 0, 'her', 'smile', 'knee', 'knee', 0),
       4: (0, 0, 'her', 'smile', 'pat', 'knee', 0), 5: (0, 0, 'her', 'smile', 'knee', 'knee', 0), 7: (0, -1, 'left', 'smile', 'knee', 'knee', 1), 8: (0, 0, 'left', 'smile', 'knee', 'knee', 0),
       9: (0, -1, 'her', 'laugh', 'knee', 'knee', 1), 10: 'rises',
       12: 'hops', 27: (0, 0, 'her', 'laugh', 'down', 'down', 1), 28: (0, 0, 'her', 'laugh', 'up', 'up', 0), 29: (0, 0, 'her', 'laugh', 'down', 'down', 1), 30: (0, 0, 'her', 'laugh', 'up', 'up', 0),
       31: (0, 0, 'her', 'laugh', 'down', 'down', 1)}
OFF, IN, OUT, THERE = 3, 9, 25, 31        # the child hops off backward, is in the ring, leaves it, is before him again
RISE, STAR, HOME = 12, 16, 21             # he is off the chair, is in the ring, starts back; he sits at pose 27
GO, FAR, BACK, NEARER = 3, 11, 23, 32     # the ring opens for him between the first two and closes again between the last


def between(a, b, t):
    t = min(max(t, 0), 1)
    return tuple(int(round(u + (v - u) * t)) for u, v in zip(a, b))


# ---- people. A dancer: rows from the crown to the soles, on the ground and in the air; arms and hands are drawn apart
MAN = ['....hhhh....', '...hhhhhh...', '...hhssss...', '...hsesse...', '....qnwwn...', '....ssmms...', '....cccc....', '....cccc....', '....cccc....']
WOMAN = ['....hhhh....', '...gwgygw...', '...hhssss...', '...hsesse...', '....qnwwn...', '....ssmms...', '....cccc....', '....cccc....', '...cccccc...']
AUNT = ['....hhhh....', '...ggwgpg...', '..hhhssss...', '..hhsesse...', '...hqnwwn...', '....ssmms...', '....cccc....', '....cccc....', '....cccc....']
STAND = ['....tttt....', '....T.tt....', '....T.tt....', '....T.tt....', '....KK.kk...']
JUMP = ['....tttt....', '....T.tt....', '....T.tt....', '....K.kk....']
GIRL = ['....hhhh....', '...hhhhhh...', '...hhssss...', '...hsesse...', '...hqnwwn...', '...hssmms...', '....cccc....', '....cccc....']
BOY = ['....hhhh....', '...hhhhhh...', '...hhssss...', '....sesse...', '....qnwwn...', '....ssmms...', '....cccc....', '....cccc....']
SKIRT = ['...cccccc...', '....s..s....', '....s..s....', '....KK.kk...']
KIDJUMP = ['...cccccc...', '.....s.s....', '.....K.k....']
SHORTS = ['....tttt....', '....T.tt....', '....s.ss....', '....KK.kk...']
KIDSJUMP = ['....tttt....', '....s.ss....', '....K.kk....']
HAIR = ['.....hhhh.....', '....hhhhhh....', '....hhssssh...']
FLYING = ['.....hhhh.h...', '....hhhhhhh...', '...hhhssssh...']
EYES = {'her': '....hsesse....', 'left': '....hesses....'}
MOUTH = {'smile': ['....hqnssn....', '....hhhNNh....', '.....hhhh.....'], 'laugh': ['....hqnwwn....', '....hhhmmh....', '.....hhhh.....']}
CHEST = ['.....cccc.....'] * 4
# he lands on one leg with the other knee up
HISLEGS = ['.....tttt.....', '.....ttttT....', '.....t...T....', '.....t..KK....', '.....t........', '.....kk.......']
HISJUMP = ['.....tttt.....', '.....T.tt.....', '.....T.tt.....', '.....T.tt.....', '.....K.kk.....']
# an arm is a chain of pixels, each sharing an edge with the next, from the shoulder down to a low elbow and up to the root of the hand: his ten long, a grown-up's eight, a child's seven
ARM = [(2, 0), (3, 0), (3, 1), (4, 1), (5, 1), (5, 0), (5, -1), (5, -2)]
KIDARM = ARM[1:]
HISARM = [(2, 0), (3, 0), (3, 1), (4, 1), (5, 1), (6, 1), (6, 0), (6, -1), (6, -2), (5, -2)]
# the open hand beside the ear, thumb at the temple: fingers up, or folded down; counted from its root
HAND = {'up': [(0, 0), (-1, -1), (0, -1), (1, -1), (0, -2), (1, -2), (1, -3)], 'down': [(0, 0), (-1, -1), (0, -1), (1, -1), (1, 0), (1, 1)]}
# a child's arms toward him: the near one, the far one, and the hand that beckons, open and curled
ASK = [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1)]
ASKFAR = [(2, 0), (3, 0), (4, 0), (4, -1), (5, -1), (6, -1), (7, -1)]
CALL = {'up': [(0, 0), (0, -1), (1, -1)], 'down': [(0, 0), (0, -1), (-1, -1)]}


def look(skin, hair, shirt, legs, shoe=('sv_cloth_white', 5.6), cheek=('sv_coral', 7), mouth=('sv_coral', 3), teeth=8.4):
    d = lambda a, b: (a[0], a[1] + b)
    return {'s': skin, 'f': d(skin, .8), 'e': ('sv_hair', .4), 'm': mouth, 'n': d(skin, -.6), 'N': ('sv_coral', 4.4), 'q': cheek, 'w': ('sv_cloth_white', teeth), 'h': hair, 'c': shirt, 'C': d(shirt, -.8), 'l': d(shirt, .6),
            't': legs, 'T': d(legs, -1.2), 'k': shoe, 'K': d(shoe, -1.6), 'g': (LEAF, 7), 'p': ('sv_wallpink', 7), 'y': ('sv_cloth_yellow', 6.6)}


WHO = {'girl': look(('sv_skinlight', 5.8), ('sv_hair', 5.4), ('sv_coral', 5.8), ('sv_skinlight', 5), cheek=('sv_coral', 6.6)),
       'man': look(('sv_skinlight', 5.6), ('sv_ginger', 4.4), ('sv_cloth_teal', 5.2), ('sv_denim', 5.6)),
       'woman': look(('sv_skinolive', 5), ('sv_ginger', 2), ('sv_cloth_yellow', 5.4), ('sv_cloth_white', 5.6), ('sv_tangerine', 5), cheek=('sv_coral', 6)),
       'boy': look(('sv_skinlight', 5.4), ('sv_straw', 6), ('sv_tangerine', 5.4), ('sv_denim', 5)),
       'aunt': look(('sv_skinolive', 5.4), ('sv_hair', 7.4), ('sv_jacaranda', 5.6), ('sv_cloth_plum', 5), cheek=('sv_coral', 6.6)),
       'grandfather': look(('sv_skinlight', 4.8), ('sv_hair', 9.4), ('sv_shirtblue', 5), ('sv_steel', 7), ('sv_dog', 3), cheek=('sv_coral', 5.6))}


def shadow(T, x, y, w):
    """Low sun from the left: a long shadow to the right that stays on the ground when the feet leave it."""
    on = ((YY == y + 1) & (XX >= x - w // 2) & (XX < x + w // 2 + 4)) | ((YY == y) & (XX > x - w // 2) & (XX < x + w // 2 + 1))
    T.lift(on & T.isa(GRASS, GOLD), -1.2)


def limb(T, x, y, side, chain, sleeve, hand, skin):
    """An arm from its chain, mirrored for the left side, with its hand; stops the build when two of its pixels do not share an edge."""
    for (a, b), (c, d) in zip(chain, chain[1:]):
        if abs(a - c) + abs(b - d) != 1:
            raise ValueError(f'the arm breaks between {a, b} and {c, d}')
    put = lambda i, j, c: T.dot(x + side * i - (side > 0), y + j, *c)
    for i, j in chain[:-1]:
        put(i, j, sleeve)
    for i, j in hand:
        put(chain[-1][0] + i, chain[-1][1] + j, skin)


def dancer(T, who, x, y, d, air, arms='flap'):
    w, kid = WHO[who], who in ('girl', 'boy')
    shadow(T, x, y, 6 if kid else 8)
    body = {'girl': GIRL, 'boy': BOY, 'man': MAN, 'woman': WOMAN, 'aunt': AUNT}[who]
    legs = {'girl': (SKIRT, KIDJUMP), 'boy': (SHORTS, KIDSJUMP)}.get(who, (STAND, JUMP))[air]
    if not air:       # the laugh is for the air; on the ground a closed smile
        body = [r.replace('nwwn', 'nssn').replace('mm', 'NN') for r in body]
    rows, foot, flap = body + legs, y - 2 * air, 'up' if air else 'down'
    T.sprite(rows, x - len(rows[0]) // 2, foot, w, flip=d < 0)
    s = foot - len(rows) + 7      # the row of the shoulders
    for side in (-1, 1):
        c = w['C' if side == d else 'c']
        if arms == 'flap' or (arms == 'calls' and side > 0):
            limb(T, x, s, side, KIDARM if kid else ARM, c, HAND[flap], w['f'])
        elif side < 0:
            limb(T, x, s, side, ASKFAR, c, CALL[flap] if arms == 'calls' else CALL['up'], w['f'])
        else:
            limb(T, x, s, -1, ASK, w['l'], CALL['up'], w['f'])


def leaps(T, x, y, air, leg):
    """The grandfather in the ring: twice as high as anybody, his hair on end."""
    w = WHO['grandfather']
    shadow(T, x, y, 9)
    head = (FLYING if air else HAIR) + [EYES['her']] + MOUTH['laugh' if air else 'smile'] + CHEST[1:]
    foot = y - 4 * air
    legs = HISJUMP if air else HISLEGS if leg else [r[::-1] for r in HISLEGS]
    T.sprite(legs, x - 7, foot, w)
    top = foot - len(legs)
    T.sprite(head, x - 7, top, w)
    for side in (-1, 1):
        limb(T, x, top - 3, side, HISARM, w['C' if side > 0 else 'c'], HAND['up' if air else 'down'], w['f'])


def pole(T, art):
    x, foot = AT[art]['pole'], AT[art]['foot']
    k = (XX + YY) % 7
    on = (XX >= x - 1 - (vn(YY, XX * 0, 1.6, 4) > .55)) & (XX <= x + 1 + (vn(YY, XX * 0, 1.7, 9) > .5)) & (YY <= foot)
    T.put(on, LEAF, whole(np.where(k < 2, 5, 3.4) - (XX - x) * .5 + .8 * (vn(XX, YY, 1.4, 3) - .5), 2))
    for y in range(3, foot - 1, 9):
        T.dot(x + y % 3 - 1, y, 'sv_cloth_white' if y % 2 else 'sv_wallpink', 8 if y % 2 else 6.4)
    T.put((np.abs(XX - x) <= 3 - (YY < foot)) & ((YY == foot) | (YY == foot - 1)), LEAF, whole(3.4 + (vn(XX, YY, 1.3, 7) - .5) * 2, 1))


def ground(T, art):
    top = AT[art]['lake']      # the near edge of the lake
    T.put(YY < top, SKY, whole(np.interp(YY, (0, 7, 15, 21), (.4, 1.3, 3.6, 5.8)) if art else np.interp(YY, (0, 12, 25, 31, 37), (0, .1, .3, 2.6, 5)), 4))
    h = top - 8 + 1.6 * np.sin(XX * .09 + 2.2) + .8 * np.sin(XX * .21)
    T.put((YY >= h) & (YY < top), 'sv_pinecool', whole(np.where(YY > h + 2, 2.6, 3.4) + art, 1))
    T.put((YY >= top - 4) & (YY < top + 1), 'sv_icemorning', whole(5.6 - .3 * (top - YY) + .8 * (vn(XX * .35, YY * 2, 1.5, 6) > .6), 2))
    n = vn(XX * .4, YY * 1.7, 3.0, 12)
    T.put(YY > top, GRASS, whole(np.interp(YY, (top, top + 9, 63), (5.4, 4.6, 3.6)) + 1.0 * (n > .66) - .6 * (n < .3), 2))
    m = vn(XX * .45, YY * 2.6, 2.4, 31)
    T.put((YY > top) & (YY < top + 10) & (m + np.interp(YY, (top, top + 10), (.5, -.4)) > .5), GOLD, whole(np.interp(YY, (top, top + 9), (5.8, 4.6)), 1))
    T.put(YY == top + 1, GRASS, 3)


def meadow(T, art):
    for i, (x, y) in enumerate(((2, 41), (9, 40), (17, 43), (24, 41), (56, 56), (3, 62), (30, 63), (37, 63), (45, 63), (52, 62), (61, 63), (22, 49))):
        T.dot(x, y - 6 * (art and y < 50), *(('sv_cloth_yellow', 7), ('sv_cloth_white', 8), ('sv_boatblue', 5))[i % 3])


# ---- the grandfather on his chair
SEAT = ['...cccc.....', '...cccc.....', '...cccc.....', '...cccc.....', '...tttttt...', '...ttttttTT.', '.......ttTT.', '.......ttTT.', '.......ttTT.', '.......kkkKK']
CHAIR = ['o...........', 'o...........', 'oo..........', 'o...........', 'oo..........', 'o...........', 'ooooooo.....', '.o....o.....', '.o....o.....', '.o....o.....']
# his hands to his knees, well forward: the near arm, the same one lifted for a pat, the far arm
NEAR = {'knee': [(3, 0), (3, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (5, 3), (6, 3), (7, 3)], 'pat': [(3, 0), (3, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1)]}
FARTHER = [(5, 0), (5, 1), (6, 1), (7, 1), (8, 1), (8, 2), (9, 2), (9, 3), (10, 3), (10, 4)]


def table(T, x, y):
    """A small round-topped table with a blue mug of coffee and a white bowl of strawberries."""
    T.sprite(['.....r.r.', 'bbb..RrRr', 'uuuu.wwww', 'uuu...ww.', 'ooooooooo', '.o.....o.', '.o.....o.', '.o.....o.'], x, y,
             {'o': ('sv_honeywood', 5), 'u': ('sv_boatblue', 4.4), 'b': ('sv_dog', 2), 'w': ('sv_cloth_white', 8), 'r': ('sv_cloth_red', 5), 'R': ('sv_cloth_red', 6)})


def seated(T, art, over, up, eyes, mouth, near, far, toe):
    x, y = AT[art]['chair']
    w = WHO['grandfather']
    shadow(T, x + 6, y, 12)
    T.sprite(CHAIR, x, y, {'o': ('sv_honeywood', 4)})
    T.sprite(SEAT[:-2] + ['.......ttTTk', '.......kk.KK'] if toe else SEAT, x, y, w)
    s = y - 9
    T.sprite(['......ss......'] + ['.....cccc.....'] * max(up, 0), x - 2, s - 1, w)
    if near in NEAR:
        limb(T, x + 1, s, 1, FARTHER, w['C'], [(0, 0), (-1, 0)], w['s'])
        limb(T, x + 1, s, 1, NEAR[near], w['l'], [(0, 0), (1, 0), (1, 1)], w['f'])
    T.sprite(HAIR + [EYES[eyes]] + MOUTH[mouth], x - 2 + over, s - 1 - up, w)
    if near in HAND:
        for side in (-1, 1):
            limb(T, x + 5, s - 1 - up, side, HISARM, w['C' if side > 0 else 'c'], HAND[near], w['f'])


# he pushes himself up from the front edge of the chair: feet flat, back straight, both arms reaching down to the knees
RISING = ['....cccc....', '....cccc....', '....cccc....', '....cccc....', '....tttt....', '....tttttTT.', '....tttttTT.', '.......ttTT.', '.......ttTT.', '.......ttTT.', '.......kkkKK']
PUSH = [(4, 0), (4, 1), (5, 1), (5, 2), (6, 2), (6, 3), (7, 3), (8, 3), (8, 4), (8, 5)]
PUSHFAR = [(6, 0), (7, 0), (7, 1), (8, 1), (8, 2), (9, 2), (9, 3), (9, 4), (10, 4), (10, 5)]


def rises(T, art):
    x, y = AT[art]['chair']
    w = WHO['grandfather']
    shadow(T, x + 6, y, 12)
    T.sprite(CHAIR, x, y, {'o': ('sv_honeywood', 4)})
    s = y - len(RISING) + 1
    T.sprite(RISING, x, y, w)
    limb(T, x + 1, s, 1, PUSHFAR, w['C'], [(0, 0)], w['s'])
    T.sprite(HAIR + [EYES['her']] + MOUTH['laugh'], x, s, w)
    limb(T, x + 1, s, 1, PUSH, w['l'], [(0, 0), (1, 0)], w['f'])


def scene(p, art):
    T = Tones()
    ground(T, art)
    meadow(T, art)
    a, air, his = AT[art], p % 2 == 0, at_pose(HIS, p)
    t = (p - GO) / (FAR - GO) if p < BACK else 1 - (p - BACK) / (NEARER - BACK)
    todo = [(a['foot'], 'pole', None, 0)]
    if his == 'hops':
        hx, hy = between(a['up'], a['star'], (p - RISE) / (STAR - RISE) if p <= HOME else 1 - (p - HOME) / (26 - HOME))
        todo.append((hy, 'grandfather', hx, 1))
    else:
        hx = a['up'][0] - 6
    for who, (one, two) in RING[art].items():
        x, y = between(one, two, t)
        if who == 'girl' and p < IN:
            x, y = between(a['asks'], one, (p - OFF) / (IN - OFF))
        elif who == 'girl' and p > OUT:
            x, y = between(one, a['asks'], (p - OUT) / (THERE - OUT))
        todo.append((y, who, x, 1 if x < hx else -1))
    table(T, *a['table'])
    if his == 'hops':
        T.sprite(CHAIR, *a['chair'], {'o': ('sv_honeywood', 4)})
    for y, who, x, d in sorted(todo, key=lambda t: t[0]):
        if who == 'pole':
            pole(T, art)
        elif who == 'grandfather':
            leaps(T, x, y, air, p // 2 % 2)
        elif who == 'girl' and (p < OFF or p >= THERE):
            dancer(T, who, x, y, d, False, 'asks')
        else:
            dancer(T, who, x, y, d, air, 'calls' if who == 'girl' and p < IN else 'flap')
    if his == 'rises':
        rises(T, art)
    elif his != 'hops':
        seated(T, art, *his)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'hop')


if __name__ == '__main__':
    skies = {'the evening sky': [(y, pk.shade(SKY, s)) for y, s in ((0, 0), (12, .1), (25, .3))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
