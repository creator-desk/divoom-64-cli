"""katy-tunnel: three cyclists roll out of an old stone railway tunnel at Rocheport, Missouri, and the dog in the basket has its ears flying; of the Missouri series, for 19 April 2029, on a 64x64 LED panel.

The picture. The art version stands outside: a round-arched portal of dressed stone in a pale limestone bluff at the left, more bluffs going away upstream, spring green over all of it, and at the right the wide brown Missouri: the dark green of its far bank in the water, the sky on it in one broad pale sheet, then plain brown with two long streaks. A gravel path comes out of the dark without a step or an edge and bends past us. A white-haired woman in a teal helmet and a pink jacket carries a cream dog with brown ears in a straw basket on the bars; a dark-brown man in a yellow helmet and a blue shirt rides before her; a teenager in a violet helmet and a mustard jumper, a brown ponytail blown out behind, comes after.

The story (48 frames at 200 ms). In the tunnel the dog sits low, its head just over the rim and its ears hanging. At the edge of the light the wind catches it: the ears lift, then stream back and flap, it sits up with its paws on the rim, nose in the wind, and the eyes shut. The man ahead looks round over his shoulder, the woman lowers her eyes to it, and the teenager rides behind with a ponytail that does what the ears do.

How the loop closes. Always one more is on the way: when a rider has gone round the bend at the right, the next is small and dim in the dark. The three go through at 17, 15 and 16 frames apart, 48 together, so the last frame leads into the first as any other does.

The face. Seen from inside, because the dark lining is a wall the picture has anyway and carries the light text pair. The mouth of the tunnel opens below it, and the riders pass from the dark left through the day and round the corner of the right wall, always from the side and at the full size, so that the dog is seen as well as outside: ears down in the dark, flying in the light.

Why there is no beat of three frames here. Two large riders that move in one step change up to 8% of the panel by 20 L*. So each moves on every second frame, by 3 or 4 pixels, and the two that are large move in turn; the teenager waits one frame half-way to change over.

Facts, each from a page that was read. A survey of old railway bridges and tunnels: 243 feet (74 m) long, built in 1893, the west portal in stone, the east one in the bare rock, the lining of brick, stone and natural rock. A cycling site's listing: 12 feet wide and 16 feet high (3.7 by 4.9 m), lined with limestone blocks. National Park Service, Manitou Bluffs: limestone bluffs tower over the slow river just downstream from Rocheport, and the Katy Trail runs along that bank. Missouri Department of Natural Resources: the river is about 1,000 feet (300 m) wide today, about half of what it was, and is called the Big Muddy. Missouri Department of Conservation: the last two weeks of April are the best time for the flowering trees. The west portal is the one drawn, so the river lies at the right.

Sizes. Three builds: the man a row taller, broad in the shoulders; the woman upright, a row lower, with a round back, on a low step-through frame; the teenager slim and leaning forward to lower bars. Three sizes of rider with bicycle, from the ground to the top of the helmet: 12, 10 and 11 px in the tunnel, 17, 15 and 16 px on the first bend, 23, 21 and 22 px going past, each about 1.4 times the one before. At the large size that is about 12 px to the metre; the wheels are 7 px, 0.6 m. An arm is 28% of the height, 6.5, 5.9 and 6.2 px; 4 px and 3 px at the smaller sizes. At the small size, 6 px to the metre, the opening is 17 px wide and 26 px high, 2.8 by 4.3 m.

Where it departs from them. The heads are about twice life size, so that faces can be read, and the dog's head is about three times, or nobody could see its ears. The opening is a quarter narrower than life beside the riders. On the face it is drawn far wider than high, or only one rider would fit into the light. How far the leaves are out on this date was not found on a page; they are drawn as young green.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'katy-tunnel'
FRAMES, SPEED = 48, 200
META = {"title": "Out of the Tunnel", "category": "nature",
        "description": "April on the Katy Trail at Rocheport, Missouri. Three cyclists roll out of the old stone railway tunnel into green light, pale bluffs on one side and the wide brown Missouri River on the other. In the dark the dog in the basket sits low with its ears down. Then the wind catches it: ears back, nose in the wind, eyes shut. #missouri #katytrail #cycling #dog #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'mo_youngleaf': pk.make_ramp(['#0E4A36', '#2C7E3A', '#62AC3C', '#A6D24E', '#DEEE84', '#FAFFD2']),
    'mo_hollowshade': pk.make_ramp(['#08242C', '#123C40', '#2A5C50', '#5A8A60', '#A6BE78', '#F0F2B8']),
    'mo_moreltan': pk.make_ramp(['#3A2A1E', '#6A4C2A', '#A0793E', '#CCA862', '#ECD6A0', '#FEF8E0']),
    'mo_bigmuddy': pk.make_ramp(['#2E2A2A', '#5C4C40', '#8E7258', '#B89E80', '#DACBB4', '#F6F2E8']),
    'mo_chertbar': pk.make_ramp(['#44485A', '#7A7878', '#AEA494', '#D4C6AC', '#EFE4CA', '#FFFAEC']),
    # ---- carried over through Morocco's opener from earlier series, colours unchanged
    'mo_damask': pk.make_ramp(['#5A1644', '#9E2E68', '#DE5E92', '#F896B6', '#FFCAD4', '#FFF2EE']),
    'mo_mustard': pk.make_ramp(['#38281C', '#6E4A18', '#B07E1E', '#DCAE42', '#F2D88E', '#FFF6DC']),
    'mo_mosswool': pk.make_ramp(['#1C2A20', '#3A4E30', '#607A42', '#92A45E', '#C8CE96', '#F2F0D4']),
    'mo_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'mo_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'mo_harboursky': pk.make_ramp(['#0C3A7E', '#1C62B0', '#4A98D6', '#92C8E8', '#D2EAF0', '#FCFEFA']),
    'mo_castiron': pk.make_ramp(['#0E1016', '#22262C', '#42464A', '#72746E', '#ACA898', '#ECE6D2']),
    'mo_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'mo_limestone': pk.make_ramp(['#34526A', '#6A8A90', '#B0B8A8', '#D8CEB2', '#F0E4C6', '#FFFAEA']),
    'mo_bark': pk.make_ramp(['#1E1626', '#3C2C38', '#62484A', '#8E6C60', '#BC9A80', '#EACDA8']),
    'mo_palestone': pk.make_ramp(['#3E3450', '#6E5A6C', '#A48A84', '#CEB294', '#EAD4AC', '#FCF0D2']),
    'mo_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'mo_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'mo_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'mo_paint_blue': pk.make_ramp(['#121C4A', '#20407C', '#3A6CAE', '#6C9CC8', '#AACADC', '#ECF2E8']),
    'mo_paint_cream': pk.make_ramp(['#48405E', '#827688', '#BCAA9A', '#E6D2AC', '#FAEAC6', '#FFFAE6']),
    'mo_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'mo_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'mo_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'mo_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'mo_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'mo_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
})
# drawn in quarter steps
FINE = ('mo_hollowshade', 'mo_harboursky', 'mo_bigmuddy',)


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

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}. Returns its mask."""
        on = np.zeros((N, N), bool)
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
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


# ---- who rides, in the order in which they leave the tunnel: how many frames each is ahead of the one with the dog
AHEAD = {'man': 17, 'woman': 0, 'teen': -15}
DARK = ('mo_castiron', 2.4)
WHO = {'man': dict(c=('mo_paint_yellow', 6.4), v=('mo_paint_yellow', 3.0), C=('mo_paint_yellow', 4.6), h=('mo_hair', .6), H=('mo_hair', .6), s=('mo_skincoffee', 5.0), m=('mo_skincoffee', 4.2), e=('mo_hair', 0),
                   t=('mo_paint_blue', 5.0), T=('mo_paint_blue', 3.8), u=('mo_paint_blue', 6.4), j=('mo_greystone', 3.0), J=('mo_greystone', 1.8), b=('mo_cloth_white', 7.0), B=('mo_cloth_white', 4.0), f=('mo_cloth_teal', 5.0)),
       'woman': dict(c=('mo_cloth_teal', 5.0), v=('mo_cloth_teal', 1.8), C=('mo_cloth_teal', 3.4), h=('mo_hair', 9.4), H=('mo_hair', 8.2), s=('mo_skinlight', 6.0), m=('mo_skinlight', 5.0), e=('mo_hair', .6),
                     t=('mo_damask', 4.0), T=('mo_damask', 2.8), u=('mo_damask', 5.4), j=('mo_denim', 3.6), J=('mo_denim', 2.2), b=('mo_bark', 2.4), B=('mo_bark', 1.4), f=('mo_mosswool', 5.4)),
       'teen': dict(c=('mo_cloth_plum', 5.0), v=('mo_cloth_plum', 1.8), C=('mo_cloth_plum', 3.4), h=('mo_hair', 3.0), H=('mo_hair', 4.2), s=('mo_skinwheat', 6.0), m=('mo_skinwheat', 5.0), e=('mo_hair', 0),
                    t=('mo_mustard', 5.6), T=('mo_mustard', 4.2), u=('mo_mustard', 7.0), j=('mo_denim', 1.8), J=('mo_denim', .8), b=('mo_cloth_teal', 5.4), B=('mo_cloth_teal', 3.4), f=('mo_cloth_plum', 6.0))}
DOME = ['..cvcc..', '.cvccvc.', 'CCCCCCC.']                                    # a cycling helmet: two dark vents, no wider than the head
HEAD = {'man': DOME + ['.hhssss.', '.hssess.', '.sssssss', '..ssmms.', '..sssss.'],
        'man back': DOME + ['.ssssssh', '.sessesh', 'sssssss.', '.smmsss.', '.sssss..'],
        'woman': DOME + ['hhhssss.', 'hhssess.', 'hHhsssss', '.hhsmms.', '..sssss.'],
        'woman down': DOME + ['hhhssss.', 'hhsssss.', 'hHhssess', '.hhsmms.', '..sssss.'],
        'teen': DOME + ['.hhssss.', '.hssess.', 'hhssssss', 'h.ssmms.', '..sssss.']}


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


def joint(a, c, side, bone):
    """The knee or elbow between a and c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'{c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


# ---- the large size, 22 px from the ground to the top of the helmet: a bicycle from the side, riding to the right. On a sheet of its own the hind wheel begins at column 20 and the wheels stand on row 50
OX, G = 20, 50
WHEEL = ['..kkk..', '.k...k.', 'k.....k', 'k..n..k', 'k.....k', '.k...k.', '..kkk..']
RIM = [(3, 0), (5, 1), (6, 3), (5, 5), (3, 6), (1, 5), (0, 3), (1, 1)]        # where a small reflector goes round, clockwise
CRANK, HIP, SHIN = (28.5, 47.0), (27.0, 41.4), 3.7
# three builds: neck, grip, half an arm (28% of the height with both halves), the head's column and last row, the pieces of the back as from, to and half-width, and the shade down the back
BUILD = {'man': dict(neck=(29.4, 36.6), grip=(33.6, 40.6), bone=3.24, head=(25, 35), back=(((27.2, 40.4), (28.4, 38.6), 2.3), ((26.8, 38.2), (28.8, 37.4), 2.1)), shade=((25.4, 40.8), (25.6, 37.6))),
         'woman': dict(neck=(28.2, 38.6), grip=(33.6, 40.6), bone=2.96, head=(24, 37), back=(((26.5, 40.1), (26.6, 40.1), 2.9), ((27.4, 39.8), (28.0, 39.0), 1.7)), shade=((24.0, 40.8), (24.0, 39.2))),
         'teen': dict(neck=(30.4, 38.0), grip=(34.6, 41.6), bone=3.1, head=(27, 36), back=(((27.2, 40.8), (30.0, 38.2), 1.7),), shade=((25.8, 41.0), (27.0, 39.6)))}
#        the dog from its shoulders up, facing right, in a basket of three rows; its last row stands in the basket. c cream, w lit cream, r brown ear, e eye, x shut eye, o collar
DOG = {'low': ['..wwc...', '.rrwcc..', 'rrrcecw.', 'rrcccccn', 'rr.ooo..'],
       'lift': ['..wwc...', '.rrwcc..', 'rrrcecw.', 'rr.ccccn', '...ooo..', '..wcccc.'],
       'fly': ['....www...', 'rrrrwxwccn', '.rrrwwcccc', '....wccc..', '....ooo...', '...wcccc..', '..rwcccc..'],
       'flap': ['....www...', '..rrwxwccn', 'rrrrwwcccc', 'rr..wccc..', '....ooo...', '...wcccc..', '..rwcccc..']}
FUR = dict(c=('mo_paint_cream', 7.6), w=('mo_paint_cream', 9.0), r=('mo_moreltan', 2.2), e=('mo_hair', .6), x=('mo_moreltan', 1.0), o=('mo_cloth_teal', 3.6), n=('mo_hair', 0))


def leg(S, a, C, far):
    ped = CRANK[0] + 1.8 * np.cos(a), CRANK[1] + 1.8 * np.sin(a)
    ank = ped[0] - .4, ped[1] - 1.4
    knee = joint(HIP, ank, -1, SHIN)
    S.put(along(HIP, knee, 1.25), *C['J' if far else 'j'])
    S.put(along(knee, ank, .9), *C['J' if far else 'j'])
    x, y = int(np.floor(ped[0] + .5)), int(np.floor(ped[1] + .5))
    for i in (-1, 0, 1):
        S.dot(x + i, y, *C['B' if far else 'b'])


def large(who, turn, dog=None, back=False, down=False, tail=0):
    """One rider on a sheet. turn: how far the bicycle has rolled, in pixels; dog: how the dog holds itself; back: looks over the shoulder; down: looks at the dog."""
    S, C, B = Tones(), WHO[who], BUILD[who]
    a = 2 * np.pi * turn / 21.6                                               # one turn of the cranks to 21.6 px of way
    f = C['f']
    leg(S, a + np.pi, C, True)
    for x in (OX, OX + 12):
        S.sprite(WHEEL, x, G, {'k': DARK, 'n': ('mo_steel', 6)})
        i, j = RIM[int(np.floor(turn / 21.6 * 8 + (x > OX) * 3)) % 8]
        S.dot(x + i, G - 6 + j, 'mo_steel', 4)
    for u, v in (((23, 47), CRANK), (CRANK, (26.6, 43)), ((27.4, 45.4), (32.0, 44.0)) if who == 'woman' else ((26.8, 43.2), (32.2, 42.6)), (CRANK, (32.4, 43.4)), ((23, 47), (26.6, 43.4)), ((32, 41.6), (35, 47))):
        S.put(along(u, v, .5), *f)
    S.put((YY == 41) & (XX >= 25) & (XX <= 28), *DARK)
    if dog:
        S.put(along((37, 44), (35, 47), .5), 'mo_steel', 4)
    gx, gy = B['grip'][0] - 33.6, B['grip'][1] - 40.6
    for x in (32, 33, 34, 35):
        S.dot(x + gx, 41 + gy, *DARK)
    leg(S, a, C, False)
    for u, v, r in B['back']:
        S.put(along(u, v, r) & (YY < 43), *C['t'])
    S.put(along(*B['shade'], .6), *C['T'])
    if who == 'teen':                                                         # the ponytail, blown out behind
        S.sprite([['hH...', '.hHHh', '...hh'], ['.....', 'hHHHh', 'h..hh']][tail], 22, 35, C)
    S.sprite(HEAD[who + (' back' if back else ' down' if down else '')], *B['head'], C)
    if dog:
        S.sprite(['y.y.y.y', 'YyYyYyY', '.YYYYY.'], 36, 43, {'y': ('mo_straw', 6.0), 'Y': ('mo_straw', 4.2)})
        S.put((YY == 41) & (XX >= 36) & (XX <= 42), 'mo_straw', 7.0)
        rows = DOG[dog]
        S.sprite(rows, 36 - 2 * (dog in ('fly', 'flap')), 40, FUR)
        if dog in ('fly', 'flap'):                                            # both fore paws over the rim
            for x in (39, 41):
                S.dot(x, 41, *FUR['w'])
    e = joint(B['neck'], B['grip'], 1, B['bone'])
    S.put((along(B['neck'], e, .85) | along(e, B['grip'], .75)) & (YY <= 40 + gy), *C['u'])
    for x, y in ((33, 40), (34, 40), (34, 41)):
        S.dot(x + gx, y + gy, *C['s'])
    return S


# ---- the middle size, 15 px, and the small one, 10 px: the bicycle comes toward us, one thin wheel, two knees that go up and down
MIDDLE = {0: ['....ccc....', '...ccccc...', '...CCCCC...', '...hsssh...', '...hsssh...', '....sms....', '..tttttt...', '.uttttttu..', '.u.tttt.u..', '.zkkkkkkz..', '..jj..JJ...', '..jj.k.JJ..', '..jjkkkbb..', '...jk.k....', '..bbk.k....', '....kkk....'],
          1: ['....ccc....', '...ccccc...', '...CCCCC...', '...hsssh...', '...hsssh...', '....sms....', '..tttttt...', '.uttttttu..', '.u.tttt.u..', '.zkkkkkkz..', '..jj..JJ...', '.jj..k.JJ..', '.bbjkkkJJ..', '....k.kJ...', '....k.kBB..', '....kkk....']}
SMALL = {0: ['..ccc..', '..CCC..', '..sss..', '.ttttt.', 'uttttTu', 'z.ttt.z', '.kkkkk.', '.jj.J..', '.jjkbJ.', '.bbk...', '...k...'],
         1: ['..ccc..', '..CCC..', '..sss..', '.ttttt.', 'uttttTu', 'z.ttt.z', '.kkkkk.', '.j..JJ.', '.bjkJJ.', '...kBB.', '...k...']}
PUP = {'middle': ['.ccc.', 'rwwwr', 'rwnwr', 'yyyyy', 'YYYYY'], 'small': ['rwr', 'rnr', 'yyy']}


def lay(im, S, dx, dy, light):
    """Colour a sheet over the picture, moved by dx, dy. light: how much light is left at a column: 1 in the open, less in the tunnel; it darkens the colours themselves, so that white hair stays white hair."""
    sheet = np.zeros((N, N, 3))
    S.lay(sheet)
    for y, x in zip(*np.nonzero(S.step >= 0)):
        if 0 <= x + dx < N and 0 <= y + dy < N:
            im[y + dy, x + dx] = sheet[y, x] * light(x + dx)


def build(who, rows, mid):
    """The builds in the front view: the man a row taller and broad, the woman a row lower, the teenager narrow."""
    i, j = (6, 11) if mid else (3, 7)                                         # the shoulders, and a row of the legs
    if who == 'man':
        wide = ['.tttttttt..', '.tttttttt..', 'uttttttttu.', 'u.tttttt.u.', 'zkkkkkkkkz.'] if mid else ['.ttttt.', '.ttttt.', 'uttttTu', 'z.ttt.z']
        return rows[:i] + wide + rows[i + len(wide) - 1:]
    if who == 'teen':
        slim = ['...tttt....', '..uttttu...', '..u.tt.u...', '..zkkkkz...'] if mid else ['..ttt..', '.uttTu.', '.z.t.z.']
        return rows[:i] + slim + rows[i + len(slim):]
    return rows[:j] + rows[j + 1:]


def small(who, size, k):
    S, C = Tones(), WHO[who]
    ink = {**C, 'k': DARK, 'z': C['s'], 'h': C['s' if who == 'man' else 'h']}
    rows = build(who, (MIDDLE if size == 'middle' else SMALL)[k], size == 'middle')
    S.sprite(rows, 20, G, ink)
    if who == 'woman':
        if size == 'middle':
            S.sprite(PUP['middle'], 22, G - 3, {**FUR, 'y': ('mo_straw', 6.0), 'Y': ('mo_straw', 4.2)})
        else:
            S.sprite(PUP['small'], 22, G - 3, {**FUR, 'y': ('mo_straw', 5.0)})
    return S


# ---- where a rider is, b frames after coming into sight. Only one of the large riders moves at a time, each on every second frame, so that no step changes too much of the panel
FIRST = 14                                                                    # the frame at which a rider is first drawn large, outside


WAIT = {True: 25, False: 29}


def moves(b, who, art):
    """How often a large rider has moved on after b frames; the teenager waits one frame half-way and changes to the other beat."""
    return (b - (FIRST if art else 0) - (who == 'teen' and b >= WAIT[art])) // 2


# ---- what both versions share out of doors: river, far bank, leaves
def leaves(T, on, x0, y0, step, seed):
    """Young leaves in clumps inside a mask, lighter toward the top left."""
    n = vn((XX + 7) / 2.0, (YY + 3) / 1.6, 1.0, seed) - .5
    T.put(on, 'mo_youngleaf', whole(step + 2.8 * n - .12 * (YY - y0) + .03 * (x0 - XX), 2))


def river(T, top, foot, p, dashes, on=True, wide=4, bars=.62):
    """The wide brown river: under the far bank its dark reflection, then the sky in one broad pale sheet, wide rows of it, then brown water, darker and plainer toward us, with a few long level streaks that slide by a column now and then. top: its far edge at each column."""
    d = YY - top
    wet = (d >= 0) & (YY < foot) & on
    T.put(wet, 'mo_bigmuddy', whole(np.interp(d, (0, wide + 2, wide + 6, 20), (5.6, 5.2, 4.2, 3.2)), 2))
    sheet = wet & (d >= 2) & (d < wide + 2 + (vn(XX / 7.0, 0 * XX, 1.0, 23) > .55))
    T.put(sheet, 'mo_harboursky', whole(6.8 - .3 * (d - 2), 4))
    T.put(sheet & (d >= wide) & (vn(XX / 9.0, YY / 1.1, 1.0, 21) > bars), 'mo_bigmuddy', 6.4)
    T.put(wet & (d < 2), 'mo_hollowshade', whole(3.6 + .6 * (d > 0), 2))
    for i, (x, y, w, s) in enumerate(dashes):
        u = x + ((p + 17 * i) % 48 < 24)
        T.put(wet & (YY == y) & (XX >= u) & (XX < u + w), 'mo_harboursky', s)


def bluff(T, on, edge, lit, seed):
    """Pale limestone in level beds of unlike thickness with dark ledges, streaks and a few ferns. edge: column of the shaded side."""
    n = vn(XX / 5.0, YY / 2.6, 1.0, seed) - .5
    T.put(on, 'mo_limestone', whole(lit + 1.2 * n - 1.6 * (XX > edge), 2))
    for y, s in ((0, .8), (5, 1.6), (8, .8), (14, 1.6), (19, 1.0), (22, 1.6), (29, 1.0), (33, 1.4), (38, 1.0), (42, 1.6), (47, 1.0)):
        row = np.round(y + seed % 3 + 1.2 * (vn(XX / 7.0, 0 * XX + y, 1.0, seed + 1) - .5) * 2)
        T.put(on & (YY == row) & (vn(XX / 3.0, YY, 1.0, seed + 2) > .3), 'mo_limestone', lit - 1.3 - s)


# ---- the art version, from outside: the horizon on row 20, a path from the portal at the left round a bend to the right edge
MOUTH = (5, 21, 13, 38)                                                       # first and last column, crown and foot of the opening


def arch(x0, x1, crown, foot):
    """The inside of a round arch."""
    r = (x1 - x0 + 1) / 2
    cx = (x0 + x1) / 2
    return (XX >= x0) & (XX <= x1) & (YY <= foot) & ((YY >= crown + r) | (np.hypot(XX - cx, YY - crown - r + .5) <= r))


def path_edges():
    far = np.interp(XX, (0, 21, 25, 32, 42, 64), (38, 38, 41, 43.5, 45, 46))
    near = np.interp(XX, (-1, 0, 3, 8, 16, 28, 44, 64), (38, 44, 49, 53, 57, 60, 61.6, 62.6))
    return far, near


def outside(p):
    T = Tones()
    T.put(YY >= 0, 'mo_harboursky', whole(np.interp(YY, (0, 8, 18), (3.8, 4.8, 6.0)), 2))
    for x, y, w in ((38, 4, 14), (36, 5, 19), (41, 6, 11)):
        T.put((YY == y) & (XX >= x) & (XX < x + w), 'mo_harboursky', 8.6)
    # the far bank: bluffs that go away up the river on our side, low wooded hills on the other, nearer and higher to the right where the river bends
    hill = np.round(np.interp(XX, (24, 34, 42, 50, 58, 64), (15, 15.6, 16.4, 15.4, 14, 12.6)) + 1.6 * (vn(XX / 3.0, 0 * XX, 1.0, 5) - .5))
    top = np.round(np.interp(XX, (28, 38, 48, 56, 64), (21, 21, 21, 22, 23)))
    T.put((YY >= hill) & (YY < top), 'mo_hollowshade', whole(5.6 + 1.6 * (vn(XX / 2.4, YY / 1.6, 1.0, 6) - .5), 2))
    crest = np.round(top - np.interp(XX, (40, 52, 64), (2, 4, 7)) + 2.4 * (vn(XX / 2.6, 0 * XX, 1.0, 7) - .5))
    T.put((YY >= crest) & (YY < top), 'mo_youngleaf', whole(4.6 - .5 * (YY - crest) + 1.6 * (vn(XX / 2.0, YY / 1.3, 1.0, 7) - .5), 2))
    face = np.round(np.interp(XX, (28, 33, 34, 38, 39, 42), (11, 11.6, 13, 13.6, 16, 17)))
    on = (YY >= face) & (YY < 21) & (XX >= 26) & (XX < 42)
    T.put(on, 'mo_limestone', whole(5.6 - 1.0 * ((XX == 34) | (XX == 39) & (YY > 16)) - .8 * ((YY == 15) & (XX < 35)) - .8 * ((YY == 17) & (XX > 30)) - .6 * (YY > 18), 2))
    T.put((YY == face - 1) & (XX >= 26) & (XX < 42), 'mo_youngleaf', 4.0)
    T.put((YY == 20) & (XX >= 26) & (XX < 44), 'mo_youngleaf', 3.4)
    river(T, top, 44, p, ((36, 30, 22, 6.0), (47, 33, 14, 5.6)))
    # the near bluff with the tunnel
    side = np.round(np.interp(YY, (0, 5, 9, 14, 20, 27, 33, 40), (25, 26, 28, 28.4, 30, 30.6, 32.4, 34)) + 1.4 * (vn(0 * XX, YY / 2.2, 1.0, 11) - .5))
    rock = (XX <= side) & (YY >= 3) & (YY < 44)
    bluff(T, rock, 26, 5.2, 13)
    crown = np.round(6 + 2.4 * (vn(XX / 3.4, 0 * XX, 1.0, 14) - .5) * 2)
    leaves(T, (XX <= side + 1) & (YY < crown), 0, 0, 4.0, 15)
    for x, y, w, h in ((25, 16, 4, 2), (27, 28, 5, 3), (28, 34, 6, 5)):     # green on the ledges
        leaves(T, (XX >= x) & (XX <= side) & (YY < y + h) & (YY >= y + 2.4 * (vn(XX / 1.7, 0 * XX, 1.0, x) - .4)), x, y, 4.0, x)
    # the portal: dressed stones round the arch, and rings of lining that go into the dark
    x0, x1, top, foot = MOUTH
    ring = arch(x0 - 3, x1 + 3, top - 3, foot) & ~arch(x0, x1, top, foot)
    cx, cy = (x0 + x1) / 2, top + (x1 - x0 + 1) / 2
    ang = np.where(YY > cy, (YY - cy) / 3.6 + 9, np.arctan2(YY - cy, XX - cx) * 3.6)
    T.put(ring, 'mo_palestone', whole(6.2 - .9 * (np.floor(ang) % 2 > 0) - 1.0 * (XX > cx), 2))
    T.put(ring & (ang - np.floor(ang) < .28), 'mo_palestone', 4.0)
    for d, s in ((0, 2.6), (2, 1.6), (4, .8), (5, .2)):
        T.put(arch(x0 + d, x1 - d, top + d, foot - d // 2), 'mo_bigmuddy', s)
    # the path, its verges and the bank of the river
    far, near = path_edges()
    leaves(T, (YY >= far - 3 - 2.6 * (vn(XX / 3.0, 0 * XX, 1.0, 17) - .5)) & (XX > 24) & (YY < 48), 24, 40, 4.0, 18)
    leaves(T, YY >= near - .5, 0, 56, 3.4, 19)
    on = (YY >= far) & (YY < near)
    T.put(on, 'mo_chertbar', whole(4.2 + .8 * (vn(XX / 3.0, YY / 1.2, 1.0, 20) - .5) - 1.4 * (XX < 26 - .5 * (YY - 38)), 2))
    T.put(on & (YY == np.ceil(far)) & (XX > x1 + 3), 'mo_chertbar', 4.6)
    # the same gravel goes on inside, narrower and darker row by row, without an edge
    d = foot - YY + 2.6 * (vn(XX / 3.2, YY / 1.4, 1.0, 24) - .5) + .035 * (XX - cx) ** 2
    floor = (YY <= foot + 3) & (np.abs(XX - cx) < 8.7 - .8 * np.maximum(0, foot - YY))
    T.put(floor & (d <= .6), 'mo_chertbar', whole(np.interp(d, (-3.5, .6), (2.8, 1.5)), 2))
    T.put(floor & (d > .6) & (d < 4.6), 'mo_bigmuddy', whole(np.interp(d, (.6, 1.6, 2.6, 4.6), (2.4, 1.8, 1.2, .6)), 2))
    return T


# ---- the face version, from inside: the lining overhead, the mouth of the tunnel below it, the path out into the light
HOLE = (17, 57, 30, 57)


def inside_wall(T):
    """The lining from inside: courses of squared stone that run toward the mouth, almost one tone where the clock stands."""
    x0, x1, top, foot = HOLE
    T.put(YY >= 0, 'mo_bigmuddy', whole(np.interp(YY, (0, 12, 25, 31, 37, 64), (0, .4, 1.2, 1.6, 1.8, 1.4)), 4))
    left = XX < x0 - 4
    for i, y in enumerate((31, 37, 43, 49)):                                  # joints on the side wall, falling toward the mouth
        row = np.round(y + (XX / 13.0) * (45 - y) * .2)
        T.put(left & (YY == row), 'mo_bigmuddy', .8)
        T.put(left & (YY > row) & (YY < row + 6) & ((XX == 3 + 4 * (i % 2)) | (XX == 11 - 3 * (i % 2))), 'mo_bigmuddy', .8)


def arch2(d):
    """The mouth as a wide low arch, d pixels larger all round."""
    x0, x1, top, foot = HOLE
    cx, r, h = (x0 + x1) / 2, (x1 - x0) / 2 + d + .5, 15.5 + d
    cy = top + 15
    return (YY <= foot) & (np.abs(XX - cx) <= r) & ((YY >= cy) | (((XX - cx) / r) ** 2 + ((YY - cy) / h) ** 2 <= 1))


def inside(p):
    T = Tones()
    inside_wall(T)
    hole = arch2(0)
    T.put(hole, 'mo_harboursky', 8.0)
    hill = np.round(np.interp(XX, (16, 26, 32, 40, 50, 58), (29, 32, 35, 36.6, 34, 32)) + 1.8 * (vn(XX / 2.6, 0 * XX, 1.0, 31) - .5))
    T.put(hole & (YY >= hill), 'mo_hollowshade', whole(5.8 + 1.4 * (vn(XX / 2.4, YY / 1.6, 1.0, 6) - .5), 2))
    top = np.round(np.interp(XX, (26, 40, 58), (41, 41, 42)))
    crest = np.round(top - np.interp(XX, (26, 44, 58), (2, 4, 7)) + 2.4 * (vn(XX / 2.6, 0 * XX, 1.0, 32) - .5))
    T.put(hole & (YY >= crest), 'mo_youngleaf', whole(5.0 - .4 * (YY - crest) + 1.8 * (vn(XX / 2.0, YY / 1.5, 1.0, 32) - .5), 2))
    river(T, top, 53, p, (), hole, 3, 1)
    side = np.round(np.interp(YY, (28, 34, 40, 46, 52), (25, 26, 27.4, 28, 30)))
    bluff(T, hole & (XX <= side) & (YY >= 32), 25, 6.6, 13)
    leaves(T, hole & (YY >= 51 - 1.6 * (vn(XX / 2.6, 0 * XX, 1.0, 34) - .5)), 17, 51, 5.2, 35)
    # dressed stones round the mouth, seen from the dark: only their inner edge is lit
    x0, x1, top, foot = HOLE
    ring, cy = arch2(3) & ~hole, top + 15
    ang = np.where(YY > cy, (YY - cy) / 4.0 + 30, np.arctan2((YY - cy) * 1.3, XX - (x0 + x1) / 2) * 6.5)
    T.put(ring, 'mo_bigmuddy', whole(2.6 + .5 * (np.floor(ang) % 2), 2))
    T.put(ring & (ang - np.floor(ang) < .22), 'mo_bigmuddy', 1.2)
    T.put(arch2(1) & ~hole, 'mo_bigmuddy', 5.0)
    # the floor: gravel, dark by us, light where the day falls in
    light = np.clip((XX - 4 + .8 * (YY - 57)) / 16.0, 0, 1)
    T.put(YY >= 55, 'mo_chertbar', whole(.8 + 4.4 * light + .8 * (vn(XX / 3.0, YY / 1.2, 1.0, 36) - .5) - .5 * (YY >= 63), 2))
    near = (XX > HOLE[1]) & (YY >= 55)
    T.put(near, 'mo_bigmuddy', whole(1.6 + 3.4 * (XX == HOLE[1] + 1) - .8 * (YY == 59), 4))
    return T


OUT = ((14, 34, .4), (14, 34, .5), (13, 35, .6), (13, 36, .75), (13, 38, .9))   # the small size: column, foot and light at each move, still in the dark
NEAR = ((14, 42), (15, 45), (17, 49))                                         # the middle size, on the first bend of the path


def inward(u):
    """The light on somebody inside, by column: .5 at the left edge, full at the mouth."""
    return round(float(np.clip(.5 + .5 * (u - 3) / 14, .5, 1)) * 10) / 10


def scene(p, art):
    p %= FRAMES
    T = outside(p) if art else inside(p)
    riders = []
    for who in ('teen', 'woman', 'man'):
        b = (p + (20 if art else 23) + AHEAD[who]) % FRAMES
        if art and b < FIRST:
            n = b // 2
            if n < 5:
                x, y, l = OUT[n]
                riders.append((small(who, 'small', n % 2), x - 23, y - G, lambda u, l=l: l))
            elif n < 7:
                x, y = NEAR[n - 5]
                riders.append((small(who, 'middle', n % 2), x - 25, y - G, lambda u: 1.0))
            continue
        n = moves(b, who, art)
        if art:
            x, y = FIRST + int(3.3 * n), min(59, 57 + n // 2)
            dog = ('low', 'low', 'lift')[n] if n < 3 else ('fly', 'flap')[n % 2]
        else:
            x, y = -26 + int(3.42 * n + .3), 61
            dog = 'low' if x < -6 else 'lift' if x < -1 else ('fly', 'flap')[n % 2]
        kw = dict(dog=dog, down=24 <= b < 32) if who == 'woman' else dict(back=28 <= b < 44) if who == 'man' else dict(tail=n % 2)
        T.put((YY == y + 1) & (XX >= x) & (XX < x + 20) & (XX <= (N if art else HOLE[1])) & (T.step > 1), 'mo_chertbar', 3.6)
        riders.append((large(who, x, **kw), x - OX, y - G, (lambda u: 1.0) if art else inward))
    im = np.zeros((N, N, 3))
    T.lay(im)
    bare = im.copy()
    for one in riders:
        lay(im, *one)
    if not art:                                                              # whoever has gone out and round the corner is behind the right wall
        im[:, HOLE[1] + 1:] = bare[:, HOLE[1] + 1:]
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(FRAMES)}
        _CACHE[art] = np.stack([poses[k] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'out of the tunnel')


if __name__ == '__main__':
    skies = {'the tunnel lining': [(y, pk.shade('mo_bigmuddy', s)) for y, s in ((0, 0), (12, .4), (25, 1.2))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
