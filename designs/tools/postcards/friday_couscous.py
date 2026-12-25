"""friday-couscous: a family of six round one great dish of couscous, and the smallest child, who eats only from the part in front of it and gets as far as the pumpkin on the other side; for Friday 12 May 2028 in the Morocco series, on a 64x64 LED panel.

The picture. Midday in a cool plastered room; on the left the door stands open to a sunny courtyard with an orange tree in a pot. A low round table, and on it one enormous green-glazed dish with a golden heap of couscous, cabbage, courgette, carrot, a turnip and one thick wedge of pumpkin. Behind it sit the grandmother in a lilac headscarf, the father with a short black beard and a cream shirt, the mother with long dark hair and a green blouse, and a girl of ten with a plait and a yellow top. At the right end sits the grandfather, white hair and grey jumper, at the left end kneels the smallest one, curls and a red-orange jumper.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). Everybody eats from the part in front of them. So does the smallest: spoon by spoon the trench goes on through the heap, straight ahead and down to the green glaze, until the child lies half across the rim. The grandfather eats round the pumpkin, which he is saving. Then the trench is under it. The pumpkin has nothing left to stand on, tips, and comes down the trench, which falls toward the child, who has to back away in front of it. Now it lies in the part in front of the child, and is eaten there from one end, in three bites. The grandmother has seen it and smiles. The grandfather reaches over for his pumpkin, looks along the empty trench to the other end, and laughs.

How the loop closes. The mother takes a bowl from under the table and tips a second helping over the heap: the couscous runs into the trench and fills it from the far end, and a new piece of pumpkin lies in front of the grandfather. The smallest one puts the spoon in, straight ahead.

The face. The light text pair stands on the shaded wall, which is a plain gradient; the door ends at column 6, clear of the digits. Heads begin at row 27 and nothing moves above row 28 beside the text. The art version is the same table ten rows higher, with a shelf, the steam rising to the ceiling and the floor in front.

Facts, from pages that were read. UNESCO's list of the intangible heritage (2020, Algeria, Mauritania, Morocco and Tunisia): couscous stands for sharing meals and being together, with vegetables by region, season and occasion, and dishes of clay or wood. MWN Lifestyle (2025): the Friday meal at midday round one large dish with carrots, courgettes, turnips, pumpkin or cabbage, a table at which grandparents see their grandchildren. The Yale Globalist: on Friday people go home for lunch, whole families eat out of one dish, the gsaa. A Northwestern University study-abroad page: a large earthenware platter in the middle of the table, spoons for all, carrots, cabbage, pumpkin and potatoes in it. What's4Eats: the seven vegetables are onion, carrot, turnip, cabbage, courgette, pumpkin and tomato, laid on a mound. Rough Guides: take only what is immediately in front of you, eat with the right hand, shoes off indoors. Seen only in search results, pages not opened: a shop for Moroccan pottery gives its largest couscous dish as 47 cm wide and 7 cm high; old low round tables are 25 to 38 cm high and 70 to 88 cm across. Read: National Center for Health Statistics, series 11, number 249: sitting height 92 cm for men, 74 cm for a girl of ten, 60 cm at five.

Sizes. The grandfather is 25 px from crown to floor, so about 28 px to the metre at the two ends of the table. The dish is 45 px wide: 1.6 m at that scale, more than three times a real one, because the picture is about it. The wedge of pumpkin is as wide as a head. Everybody eats with the right hand: the arm on the left for those who face us, the near one for the child, the far one for the grandfather.

Set here: `lane`, the line of a trench that falls to one side, so that what is undermined slides by itself; `heap` with a trench dug to a given column; `steam` as noise that rises and closes after one loop, only on the wall behind everybody.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'friday-couscous'
FRAMES, SPEED = 48, 200
META = {"title": "Friday Couscous", "category": "creative",
        "description": "Friday midday in Morocco: the whole family round one enormous dish of couscous. The rule is that everybody eats from the part in front of them, and the smallest one keeps to it. It is just that this part is getting longer and longer, straight through the heap, until the big piece of pumpkin that grandfather was saving for last has nothing left to stand on. "
                       "#morocco #couscous #family #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'ma_damask': pk.make_ramp(['#5A1644', '#9E2E68', '#DE5E92', '#F896B6', '#FFCAD4', '#FFF2EE']),
    'ma_jutesack': pk.make_ramp(['#3E2C3A', '#745648', '#B08E68', '#DABE90', '#F4E2BC', '#FFF8E2']),
    'ma_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'ma_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'ma_skinchestnut': pk.make_ramp(['#241620', '#503226', '#855836', '#B4855A', '#DCB488', '#FAE2C2']),
    'ma_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'ma_mintsprig': pk.make_ramp(['#0C3A30', '#18684A', '#3A9C64', '#80C88C', '#C4E8BC', '#F4FEEC']),
    'ma_courtwall': pk.make_ramp(['#1A2C40', '#34506A', '#647E90', '#A0ACA8', '#DCD6C0', '#FFF8E8']),
    'ma_semolina': pk.make_ramp(['#6C3E1E', '#A8702C', '#DAA648', '#F4CC78', '#FEE8B2', '#FFFBEA']),
    'ma_pumpkin': pk.make_ramp(['#6E220E', '#B44610', '#EC7A1C', '#FEAA48', '#FFD690', '#FFF6E0']),
    'ma_seawall': pk.make_ramp(['#54443E', '#8E7050', '#C4A070', '#E4C898', '#F8E8C6', '#FFFCEE']),
    'ma_tilecobalt': pk.make_ramp(['#081646', '#103488', '#1E5CC4', '#5A92E4', '#A8CCF6', '#F2FAFF']),
    'ma_tileemerald': pk.make_ramp(['#062A2A', '#0C5444', '#1A8660', '#5AB688', '#AAE0BC', '#F2FEF2']),
    'ma_clayback': pk.make_ramp(['#4C2A2A', '#85504A', '#BC8068', '#DEAE90', '#F4D8BE', '#FFF6EA']),
    # ---- carried over through North Carolina's opener from earlier series, colours unchanged
    'ma_rampleaf': pk.make_ramp(['#12402C', '#22703A', '#4CA04A', '#8CC86A', '#C8E8A4', '#F6FEE4']),
    'ma_vermilion': pk.make_ramp(['#460C2C', '#9A2432', '#E64A30', '#FF7A58', '#FFB69C', '#FFE8DC']),
    'ma_jacaranda': pk.make_ramp(['#2A1E5C', '#583C96', '#8C66C8', '#B694E2', '#DAC4F2', '#F8EEFC']),
    'ma_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'ma_darkwood': pk.make_ramp(['#1A1426', '#3A2A32', '#66483C', '#967050', '#C8A074', '#F0D6A8']),
    'ma_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'ma_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'ma_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'ma_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'ma_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'ma_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'ma_honeywood': pk.make_ramp(['#3A1C22', '#7C3E22', '#C47A30', '#EBAE50', '#FBD68A', '#FFF0C2']),
})
# drawn in quarter steps
FINE = ('ma_courtwall',)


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


# ---- the plan, in the rows of the face version; the art version lifts everybody and opens the room above and the floor below
LIFT = {False: 0, True: 10}


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def disc(x, y, a, b):
    """An ellipse about (x, y) in pixel corners, with half axes a and b."""
    return ((XX + .5 - x) / a) ** 2 + ((YY + .5 - y) / b) ** 2 <= 1


HAIR = ('ma_hair', 1.0)


def person(skin, tone, cloth, step, **more):
    """The letters of one person's sprites: s skin, S its shade, m mouth, e eye, h hair, H its light, c cloth, C and D its shades."""
    return {'s': (skin, tone), 'S': (skin, tone - .5), 'm': (skin, tone - 1.0), 'E': (skin, tone - 2.4), 'e': ('ma_hair', .6), 'h': HAIR, 'H': ('ma_hair', 2.4),
            'c': (cloth, step), 'l': (cloth, step + 1), 'C': (cloth, step - 1), 'D': (cloth, step - 2.0), **more}


WHO = {'gran': person('ma_skinwheat', 5.8, 'ma_cloth_plum', 3.4, v=('ma_jacaranda', 6.6), V=('ma_jacaranda', 5.2)),
       'dad': person('ma_skincoffee', 5.2, 'ma_jutesack', 7.4, D=('ma_jutesack', 4.4), b=('ma_hair', .8)),
       'mum': person('ma_skinolive', 5.8, 'ma_tileemerald', 4.4),
       'girl': person('ma_skinchestnut', 6.0, 'ma_cloth_yellow', 6.0, r=('ma_cloth_red', 5)),
       'tot': person('ma_skinchestnut', 5.4, 'ma_vermilion', 4.6),
       'pa': person('ma_skinchestnut', 5.0, 'ma_steel', 5.0, w=('ma_cloth_white', 8.6), W=('ma_cloth_white', 6.4))}

HEAD = {'gran': ['..vvvv..', '.vvvvvv.', 'vvssssvv', 'vsessesV', 'vssSsssV', 'vssssssV', 'vssmmssV', 'vvssssvV', '.VvvvvV.'],
        'dad': ['.hhhh.', 'hhhhhh', 'hssssh', 'sesses', 'ssSsss', 'bssssb', 'bbmmbb', '.bbbb.'],
        'mum': ['..hhhh..', '.hhhhhh.', 'hhsssshh', 'hsessesh', 'hssSsssh', 'hssssssh', 'hssmmssh', 'hhsssshh', 'hh.ss.hh', 'hh....hh'],
        'girl': ['.hhhh..', 'hhhhhh.', 'hssssh.', 'sesses.', 'ssSsssh', 'ssssssh', 'ssmmssh', '.ssss.h'],
        'tot': ['..hHhh..', '.hhhhHh.', 'hHhhhhh.', 'hhhhsss.', 'hhHsses.', 'hhssssss', '.hssmms.', '..ssss..'],
        'pa': ['..wwww..', '.wwwwww.', '.sswwwww', '.sssswwW', '.sesswWW', 'ssssssW.', '.smmsss.', '.sssss..']}

ARMS = []


def joint(a, c, bone, side):
    """The elbow between shoulder a and wrist c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'the hand at {c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    return (a[0] + c[0]) / 2 - dy / (d or 1) * h, (a[1] + c[1]) / 2 + dx / (d or 1) * h


def along(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


def spoon(T, hand, tip, load, whole=False):
    """A metal spoon from the hand to the middle of its bowl, with a little of a ramp in it, or None; 'in': the bowl is in a mouth, 'deep': it is in the heap. whole: the handle goes in full steps, so that no pixel stands alone."""
    n = int(round(max(abs(tip[0] - hand[0]), abs(tip[1] - hand[1]))))
    for i in range(1, n):
        T.dot(hand[0] + (tip[0] - hand[0]) * i / n, hand[1] + (tip[1] - hand[1]) * i / n, 'ma_steel', 6.6)
        if whole:
            T.dot(hand[0] + (tip[0] - hand[0]) * (i - 1) / n, hand[1] + (tip[1] - hand[1]) * i / n, 'ma_steel', 6.6)
    if load == 'deep':
        return
    if load == 'in':                                                         # the bowl is in the mouth
        return T.dot(*tip, 'ma_steel', 5.6)
    d = 1 if tip[0] >= hand[0] else -1
    for i in (0, -d):
        T.dot(tip[0] + i, tip[1], 'ma_steel', 8.2)
        if load:
            T.dot(tip[0] + i, tip[1] - 1, *load)


def arm(T, who, a, c, side, up, far=False, hand=((0, 0), (1, 0), (0, 1), (1, 1)), edge=None, line=True):
    """A sleeve from shoulder a over the elbow to wrist c, and the fist. edge: a dark line beside and under the sleeve where it lies on this mask; line: False a soft one, None a soft one in front only."""
    C, b = WHO[who], joint(a, c, BONE[who], side)
    ARMS.append((who, 'far' if far else 'near', a, b, c))
    a, b, c = ((q[0], q[1] - up) for q in (a, b, c))
    if edge is not None:
        on = along(a, b, .9) | along(b, c, .8)
        side = shifted(on, -1, 0) if line is None else shifted(on, 0, 1) | shifted(on, 1, 0) | shifted(on, -1, 0)
        T.put(side & edge, *C['D' if line else 'C'])
    T.put(along(a, b, .9) | along(b, c, .8), *C['C' if far else 'l' if line else 'c'])
    for i, j in hand:
        T.dot(np.floor(c[0] + .5) + i, np.floor(c[1] + .5) + j, C['s'][0], C['s'][1] - .5 * (j > 0))


# ---- those behind the dish: middle column, top row of the head, half the width of the shoulders, rows from the head's top to the shoulder
SEAT = {'gran': (17, 28, 4.5, 9), 'dad': (27, 27, 5.5, 8), 'mum': (38, 28, 4.5, 8), 'girl': (47, 30, 3.5, 8)}
BONE = {'gran': 3.9, 'dad': 4.3, 'mum': 4.2, 'girl': 3.7, 'tot': 4.2, 'pa': 4.5}
CREAM = ('ma_semolina', 6.6)
ORANGE = ('ma_pumpkin', 5.0)


def trunk(who):
    x, top, w, n = SEAT[who]
    y = top + n
    return box(x - w + .5, y + 1, x + w - .5, 44) | box(x - w + 1.5, y, x + w - 1.5, y)


SMILE = {'gran': {3: 'vessessV', 5: 'vsSssSsV'}, 'mum': {5: 'hsSssSsh'}, 'girl': {5: 'sSssSsh'}}


def behind(T, who, up, smile, down=False):
    """One of the four behind the dish: body, the arm that rests under the table's edge, the head. smile: the corners of the mouth go up, and the grandmother looks at the smallest. down: both arms are under the table."""
    C, (x, top, w, n) = WHO[who], SEAT[who]
    y = top + n - up
    on = shifted(trunk(who), 0, -up)
    T.put(on, *C['c'])
    T.put(on & (XX > x + w - 2), *C['l'])                                    # the sleeve of the resting arm
    T.put(on & (XX > x + w - 3) & (XX <= x + w - 2) & (YY > y + 2), *C['D'])
    if down:
        T.put(on & (XX < x - w + 2), *C['l'])
        T.put(on & (XX >= x - w + 2) & (XX < x - w + 3) & (YY > y + 2), *C['D'])
    for i in (-1, 0):
        T.dot(x + i, y, *C['S'])
    if who == 'dad':
        T.put((XX == x) & (YY > y) & (YY < y + 4), *C['C'])
    rows = HEAD[who]
    if smile:
        rows = [SMILE[who].get(j, r) for j, r in enumerate(rows)]
    T.sprite(rows, x - 3 if who in ('dad', 'girl') else x - 4, top - up + len(rows) - 1, C)
    if who == 'girl':
        for j, k in enumerate('hHhHhr'):
            T.dot(x + 3 - (j > 1), top + 7 + j - up, *C[k])


def eats(T, who, how, load, up):
    """The eating arm of one behind the dish, over the table: the spoon in the heap or at the mouth."""
    x, top, w, n = SEAT[who]
    a, edge = (x - w + 1.0, top + n + 1.5), shifted(trunk(who), 0, -up)
    if how == 'dish':
        x += who == 'girl'                 # her elbow stays clear of her mother
        c = (x - 1.0, 42.6)
        arm(T, who, a, c, 1, up, edge=edge)
        spoon(T, (x, 43 - up), (x + 2 - 3 * (who == 'girl'), 46 - up), None)
    else:
        c = (x - 2.0, top + n + 1.6)
        arm(T, who, a, c, 1, up, edge=edge)
        spoon(T, (c[0] + 1, c[1] - up), (x, top + 6 - up), 'in')


def serves(T, how, up):
    """The mother with both hands: under the table for the bowl, holding it, or tipping it over the heap."""
    x, top, w, n = SEAT['mum']
    a, b, edge = (x - w + 1.8, top + n + 1.5), (x + w - 2.4, top + n + 1.5), shifted(trunk('mum'), 0, -up)
    lo, hi = {'up': (44.6, 44.6), 'tip': (44.6, 43.8), 'back': (44.6, 44.6)}[how]
    arm(T, 'mum', a, (x - w + 1.6, lo), 1, up, edge=edge, hand=())
    arm(T, 'mum', b, (x + w - 2.4, hi), -1, up, edge=edge, hand=())
    L = {'B': ('ma_tilecobalt', 5.4), 'd': ('ma_tilecobalt', 3.4), 'k': ('ma_tilecobalt', 1.6), 'y': ('ma_semolina', 6.6), 'Y': ('ma_semolina', 5), 'i': ('ma_pumpkin', 7.2), 'p': ('ma_pumpkin', 5.0), 'g': ('ma_pumpkin', 1.8), 's': WHO['mum']['s']}
    rows = {'up': ['......ii..', '.y.iiippg.', 'yyyppppgYy', 'BBBBBBBBBB', 'dBBBBBBBBd', 'sdBBBBBBds', 'ssddddddss'],
            'tip': ['.......BBB', '....BBBBBs', 'yyBBBBBBds', 'YykBBBBdd.', 'syyddddd..', 'ssY.......'],
            'back': ['BBBBBBBBBB', 'dkkkkkkkkd', 'sdBBBBBBds', 'ssddddddss']}[how]
    T.sprite(rows, x - 5, 45 - up, L)


# ---- the table, the dish and the heap
DX, DY = 32, 53


def table(T, up, art):
    """The low round table, seen a little from above."""
    y = DY + 1 - up
    if art:
        for x0 in (15, 45):
            T.put(box(x0, y + 8, x0 + 2, y + 15), 'ma_darkwood', 2.4)
        T.put(disc(DX, y + 2.6, 27, 11), 'ma_darkwood', 2.6)
    T.put(disc(DX, y, 27, 11.4), 'ma_honeywood', 4.6)


def dish(T, up):
    """One great glazed dish: its wall, its rim and the hollow."""
    y = DY - up
    T.put(disc(DX, y + 1.6, 22, 9.6), 'ma_tileemerald', 2.0)
    T.put(disc(DX, y, 22.5, 9.6), 'ma_tileemerald', 5.0 - 1.2 * (XX - DX) / 22)
    T.put(disc(DX, y + .2, 20.6, 8.2), 'ma_tileemerald', 2.4)


def heap_mask(up):
    y, q = DY - up, np.clip(1 - np.abs((XX + .5 - DX) / 19) ** 2.3, 0, 1)
    return (YY + .5 >= y + 1.5 - 10.8 * q ** .9) & (YY + .5 <= y + 1 + 6.4 * q ** .5) & (q > 0)


VEG = {'pumpkin': ['......yy.', 'y....yypg', 'yyyyyyppg', 'gppppppPg', '.gPPPPgg.', '..gggg...'],
       'tipped': ['.....yy.', '....yypg', '...yyppg', '.yyyppPg', 'yypppPg.', 'gPPPgg..', '.ggg....'],
       'half': ['...yy.', '..yypg', '.yyppg', '..ppPg', '.PPgg.', 'ggg...'],
       'bit': ['yy.', 'ypg', '.pg', '.Pg', 'gg.'],
       'carrot': ['kK....', '.kKK..', '..jkkK', '....jj'],
       'courgette': ['.qQQQ.', 'qQQQQR', '.RRRR.'],
       'cabbage': ['..aAa..', '.aAAaAb', 'aAbaAAb', '.bAAbb.'],
       'turnip': ['tTT.', 'tTTu', '.Tu.']}
VEGS = {'y': ('ma_pumpkin', 7.2), 'Y': ('ma_pumpkin', 6.4), 'p': ('ma_pumpkin', 5.2), 'P': ('ma_pumpkin', 4.2), 'g': ('ma_pumpkin', 1.8), 'k': ('ma_pumpkin', 3.4), 'K': ('ma_pumpkin', 4.4), 'j': ('ma_pumpkin', 2.0),
        'q': ('ma_rampleaf', 6.4), 'Q': ('ma_rampleaf', 4.6), 'R': ('ma_rampleaf', 2.6), 'a': ('ma_mintsprig', 7.4), 'A': ('ma_mintsprig', 6.0), 'b': ('ma_mintsprig', 4.0),
        't': ('ma_cloth_white', 9), 'T': ('ma_cloth_white', 7.4), 'u': ('ma_damask', 4.6)}


def lane(x):
    """The row the spoon digs at in a column of the trench: it falls toward the smallest."""
    return 57.4 - 3.4 * (x - 10) / 30


# the trench dug all the way, from column 10 on: its first row, the row where the green of the dish begins, its last row; in bites of unlike size, open to the rim at the child and narrow at the far end
TOP = [54, 54, 54, 53, 53, 53, 53, 52, 52, 52, 53, 53, 52, 52, 51, 51, 51, 52, 52, 51, 51, 50, 50, 50, 51, 51, 50, 50, 50, 51, 52]
DISH = [55, 55, 55, 56, 56, 55, 55, 55, 54, 54, 55, 55, 55, 54, 54, 55, 55, 54, 54, 54, 53, 53, 54, 54, 53, 53, 53, 52, 52, 53, 53]
LOW = [61, 61, 61, 61, 61, 61, 61, 61, 61, 58, 57, 57, 58, 58, 57, 57, 57, 56, 56, 57, 57, 56, 56, 55, 55, 55, 54, 54, 54, 53, 53]
CRUMBS = ((20, 1), (23, 1), (28, 1), (29, 2), (32, 1), (36, 1), (37, 2))


def trench(T, up, dug, on):
    """The hole as far as column `dug`: couscous in shade on its far wall, and at the bottom the green glaze of the dish."""
    grain = vn(XX, YY + up, 1.2, 5)
    for x in range(10, dug + 1):
        e = dug - x
        a, b = TOP[x - 10] + (2 if e == 0 else e == 1), LOW[x - 10] - (e == 0) - (e < 3) - 2 * (e < 4 and x < 22)
        green = 64 if e < 3 else DISH[x - 10] + (2 if e < 5 else e < 8)
        for y in range(a, b + 1):
            if on[y - up, x]:
                if y >= green:
                    T.dot(x, y - up, 'ma_tileemerald', 3.4 if y == green else 5.2)
                else:
                    T.dot(x, y - up, 'ma_semolina', (2.4 if y == a else 3.7) + .7 * (grain[y - up, x] - .5))
    for x, d in CRUMBS:
        if x < dug - 1 and on[LOW[x - 10] + d - up, x]:
            T.dot(x, LOW[x - 10] + d - up, 'ma_semolina', 7.8)


def heap(T, up, dug):
    """The heap of couscous with its vegetables, and the trench dug into it as far as column `dug`."""
    on, y = heap_mask(up), DY - up
    u, v = (XX + .5 - DX) / 19, (YY + .5 - y) / 8
    T.put(on, 'ma_semolina', 5.9 - 1.0 * u - 2.2 * np.clip(v, 0, 1) ** 1.6 + .7 * np.clip(-v, 0, 1) + 1.0 * (vn(XX, YY + up, 1.2, 5) - .5))
    for kind, x, foot in (('cabbage', 28, 48), ('courgette', 19, 50), ('carrot', 38, 49), ('courgette', 43, 58), ('turnip', 24, 61), ('carrot', 34, 61)):
        T.sprite(VEG[kind], x, foot - up, VEGS)
    if dug:
        trench(T, up, dug, on)


# ---- the smallest and the grandfather
FACE = {'full': {5: 'hhssssss', 6: '.hssmmss', 7: '..sssss.'}, 'chew': {6: '.hsssmms', 7: '..sssss.'},
        'laugh': {4: '.sEsswWW', 5: 'ssssSsW.', 6: '.mmmsss.'}}


FACE['laughs'] = FACE['laugh']


def head(who, face):
    return [FACE.get(face, {}).get(j, r) for j, r in enumerate(HEAD[who])]


def tot(T, lean, how, tip, load, face, up):
    """The smallest, kneeling at the table's edge and reaching ever farther over it. tip: the last column of the spoon."""
    C, dn = WHO['tot'], lean // 4
    x = 5 + lean
    for j in range(4):
        T.put(box(0, 61 + j - up, 7 + (j > 1), 61 + j - up), 'ma_denim', 3.4 - .8 * (j == 3))
    for j in range(9):
        q = round(lean * max(0, 1 - j / 8) ** .8)
        T.put(box(q, 52 + dn + j - up, q + 8 - (j == 0), 52 + dn + j - up), *C['c'])
        T.put(box(q, 52 + dn + j - up, q + 1, 52 + dn + j - up), *C['C'])
    T.sprite(head('tot', face), x - 2, 51 + dn - up, C)
    a = (x + 1.4, 53.6 + dn)
    if how == 'dig':
        c, t = (tip - 9.0, 53.0 + (lean < 5)), (tip, round(lane(tip)))
    else:
        c, t = (x + 8.0, 55.4 + dn), (x + 6, 49 + dn)
    arm(T, 'tot', a, c, 1, up, edge=box(0, 52 - up, 40, 63), line=False)
    spoon(T, (c[0] + 1, c[1] - up), (t[0], t[1] - up), load)


def pa(T, how, lean, load, face, up):
    """The grandfather, cross-legged at the other end, in profile to the left; the spoon in his right hand, on the far side."""
    C = WHO['pa']
    if how == 'dish':
        c, t, load = (51.0 - lean, 48.6), (44 - 2 * lean, 51 + lean), 'deep'
    else:
        c, t = (52.0 - lean, 46.4), (54 - lean, 42)
    spoon(T, (np.floor(c[0] + .5), np.floor(c[1] + .5) - up), (t[0], t[1] - up), load, True)
    arm(T, 'pa', (58.0 - lean, 46.4), c, -1, up, far=True)                   # its shoulder is behind the chest
    for j in range(12):
        q = 57 - (j > 1) - round(lean * (1 - j / 11))
        T.put(box(q, 44 + j - up, 63, 44 + j - up), *C['c'])
    T.put(box(53, 57 - up, 63, 60 - up) | box(55, 56 - up, 63, 56 - up), 'ma_denim', 3.4)
    T.put(box(53, 60 - up, 63, 60 - up), 'ma_denim', 2.2)
    look = 1 if face == 'look' else -1 if face == 'laugh' else 0
    T.put(box(57 - lean, 42 - up, 60 - lean, 44 - up), *C['S'])
    T.sprite(head('pa', face), 55 - lean, 43 + look - up, C)
    arm(T, 'pa', (60.0 - lean, 46.6), (56.6, 54.0), -1, up, edge=box(50, 44 - up, 63, 55 - up), line=None)


# ---- the room
WALL = {False: ((0, .2), (12, .6), (25, 1.2), (44, 1.6)), True: ((0, 1.6), (14, 1.4), (30, 1.4), (44, 1.6))}


LEAVES = ['..LlL...', '.LlllLL.', 'LlolllLL', 'llllLlLL', 'LllLlloL', 'LLllllLL', '.LolLLL.', '..LLLL..']


def room(T, art, up):
    """The shaded room; on the left the door to the courtyard in the sun, with an orange tree in a pot."""
    T.put(np.ones((N, N), bool), 'ma_courtwall', np.interp(YY, *zip(*WALL[art])))
    w, foot, top = (9, 45 - up, -1) if art else (6, 45, 3)
    T.put(box(0, top, w, foot), 'ma_courtwall', 7.4)
    T.put(box(0, top + 1, w - 1, foot), 'ma_seawall', 6.8 - .4 * (YY - top) / 30)
    T.put(box(0, foot - 6, w - 1, foot), 'ma_clayback', 6.4)
    y = foot - 3
    T.put(box(1, y - 12, 1, y - 3), 'ma_darkwood', 4)
    T.sprite(LEAVES, -2, y - 9, {'L': ('ma_rampleaf', 3.4), 'l': ('ma_rampleaf', 5.0), 'o': ('ma_pumpkin', 4.4)})
    T.sprite(['tttt', 'tttT', 'ttT.'], 0, y, {'t': ('ma_clayback', 3.6), 'T': ('ma_clayback', 2.4)})
    T.put(YY > foot, 'ma_clayback', 3.4)
    if art:
        T.put(YY > 48, 'ma_jutesack', 4.4 + .9 * np.isin(YY, (51, 52, 59, 60)))
        T.put(box(43, 13, 62, 13), 'ma_honeywood', 5)
        T.put(box(43, 14, 62, 14), 'ma_darkwood', 2)
        T.sprite(['...tt...', '..tTTT..', '.tTTTTu.', '.uuuuuu.', 'tTTTTTTu', 'tTTTTTTu', '.TTTTTu.'], 45, 12, {'t': ('ma_steel', 8), 'T': ('ma_steel', 5.6), 'u': ('ma_steel', 3.4)})
        T.sprite(['tT.tT', 'tT.tT', 'TT.TT'], 55, 12, {'t': ('ma_courtwall', 6.6), 'T': ('ma_courtwall', 4.6)})


def steam(im, wall, p, art):
    """Torn wafts that rise from the heap, half a row a frame, and thin out; only over the pixels `wall`, so behind everybody and everything."""
    top, foot, high = (0, 34, 48) if art else (27, 45, 48)
    x, y = XX + 1.6 * np.sin(YY / 5.0 + p * np.pi / 16), YY + p * high / 32
    gx, gy = x / 4.0, y / 6.0
    x0, y0 = np.floor(gx), np.floor(gy)
    tx, ty = (q * q * (3 - 2 * q) for q in (gx - x0, gy - y0))
    a, b, c, d = (_hash(x0 + i, np.mod(y0 + j, high / 6), 8) for j in (0, 1) for i in (0, 1))
    n = (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty
    rise = np.clip((foot + 1 - YY) / (foot - top), 0, 1)
    side = np.clip(1.25 - ((XX - 32) / (17 + 5 * rise)) ** 2, 0, 1)
    k = np.clip((n - (.46 if art else .5)) * 3.2, 0, 1) * side * (1 - rise) ** .8 * (rise > 0) * (.46 if art else .6)
    k = np.where(wall, np.round(k * 16) / 16, 0)[..., None]
    im[:] = im * (1 - k) + np.array([236., 238., 230.]) * k


# ---- what happens, pose by pose
#          first pose: how far the child leans, what the arm does, the column the spoon reaches, what is in it, the face
TOT_AT = {0: (0, 'dig', 22, None, 0), 1: (0, 'mouth', 0, CREAM, 0), 2: (0, 'mouth', 0, None, 'chew'),
          3: (3, 'dig', 25, None, 0), 4: (3, 'mouth', 0, CREAM, 0), 5: (3, 'mouth', 0, None, 'chew'),
          6: (6, 'dig', 29, None, 0), 7: (6, 'mouth', 0, CREAM, 0), 8: (6, 'mouth', 0, None, 'chew'),
          9: (9, 'dig', 32, None, 0), 10: (9, 'mouth', 0, CREAM, 0), 12: (6, 'mouth', 0, None, 0), 13: (3, 'mouth', 0, None, 0), 14: (0, 'mouth', 0, None, 0),
          16: (0, 'dig', 19, None, 0), 17: (0, 'mouth', 0, ORANGE, 0), 18: (0, 'dig', 21, None, 'chew'), 19: (0, 'mouth', 0, ORANGE, 0),
          20: (0, 'dig', 23, None, 'chew'), 21: (0, 'mouth', 0, ORANGE, 0), 22: (0, 'mouth', 0, None, 'full'), 26: (0, 'mouth', 0, None, 'chew'),
          29: (0, 'dig', 19, None, 0), 30: (0, 'mouth', 0, CREAM, 0), 31: (0, 'mouth', 0, None, 'chew')}
DUG = {0: 22, 3: 25, 6: 29, 9: 32, 12: 40, 26: 27, 27: 19, 28: 0, 29: 19}               # the last column of the trench
#         first pose: which piece of pumpkin, its left column and its foot
WEDGE = {0: ('pumpkin', 33, 56), 11: ('tipped', 31, 57), 12: ('tipped', 26, 57), 13: ('pumpkin', 21, 58), 14: ('pumpkin', 17, 59), 17: ('half', 20, 59), 19: ('bit', 23, 58), 21: None, 26: ('pumpkin', 34, 52), 27: ('pumpkin', 33, 56)}
PA_AT = {0: ('dish', 0, None, 0), 2: ('mouth', 0, CREAM, 0), 4: ('dish', 0, None, 0), 7: ('mouth', 0, CREAM, 0), 9: ('dish', 0, None, 0), 12: ('mouth', 0, CREAM, 0), 14: ('dish', 0, None, 0),
         15: ('dish', 1, None, 0), 16: ('dish', 2, None, 'look'), 21: ('dish', 1, None, 0), 22: ('dish', 0, None, 0), 23: ('dish', 0, None, 'laugh'), 24: ('dish', 0, None, 'laughs'), 25: ('dish', 0, None, 'laugh'), 26: ('dish', 0, None, 'laughs'), 28: ('dish', 0, None, 0), 30: ('dish', 0, None, 0)}
HAPPY = {'gran': ((17, 28),), 'mum': ((22, 31),), 'girl': ((3, 10), (12, 20), (22, 29))}       # the poses in which they smile
EAT_AT = {'gran': {0: 'dish', 4: 'mouth', 6: 'dish', 12: 'mouth', 14: 'dish', 28: 'mouth', 30: 'dish'},
          'dad': {0: 'mouth', 1: 'dish', 8: 'mouth', 10: 'dish', 17: 'mouth', 19: 'dish', 25: 'mouth', 27: 'dish'},
          'mum': {0: 'dish', 5: 'mouth', 7: 'dish', 15: 'mouth', 17: 'dish', 23: 'down', 24: 'up', 25: 'tip', 27: 'back', 28: 'down', 29: 'dish'},
          'girl': {0: 'dish', 2: 'mouth', 3: 'dish', 10: 'mouth', 12: 'dish', 20: 'mouth', 22: 'dish', 29: 'mouth', 31: 'dish'}}


def scene(p, art):
    p = (p + 6) % BEATS                                                      # the loop opens with the trench half dug
    up = LIFT[art]
    T = Tones()
    room(T, art, up)
    wall, bare = (T.name == T.index('ma_courtwall')) & (XX > 10), T.step.copy()
    for who in SEAT:
        behind(T, who, up, any(a <= p < b for a, b in HAPPY.get(who, ())), at_pose(EAT_AT[who], p) == 'down')
    table(T, up, art)
    dish(T, up)
    heap(T, up, at_pose(DUG, p))
    piece = at_pose(WEDGE, p)
    if piece:
        T.sprite(VEG[piece[0]], piece[1], piece[2] - up, VEGS)
    for who in SEAT:
        how = at_pose(EAT_AT[who], p)
        if how in ('dish', 'mouth'):
            eats(T, who, how, p in EAT_AT[who], up)
        elif how != 'down':
            serves(T, how, up)
    if p in (25, 26):                                                        # the fresh couscous runs out of the bowl and down the heap
        T.sprite(['yy.', 'yYy', '.yy'] if p == 25 else ['yy..', 'yYy.', '.yyY', 'yYyy', 'yyYyy', 'yyyYyy', '.yYyyy', '..yy.y'], 32 - 2 * (p == 26), 47 + 5 * (p == 26) - up, {'y': ('ma_semolina', 8), 'Y': ('ma_semolina', 6.4)})
    pa(T, *at_pose(PA_AT, p), up)
    tot(T, *at_pose(TOT_AT, p), up)
    im = np.zeros((N, N, 3))
    T.lay(im)
    steam(im, wall & (T.name == T.index('ma_courtwall')) & (T.step == bare), p, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'friday couscous')


if __name__ == '__main__':
    skies = {'the shaded wall': [(y, pk.shade('ma_courtwall', s)) for y, s in WALL[False]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
