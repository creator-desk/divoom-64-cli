"""four-chairs: one of the Greece series, held for 6 June 2029. Under a huge plane tree on a square in Pelion an old man sits on four chairs like a small king, and gives them up to his guests one at a time, until a small girl looks at the one he is sitting on. For a 64x64 LED panel.

The picture. Deep green shade at midday: a dark crown over everything, a lighter garden far behind at the left over a low wall, at the right a plastered house with a slate roof and one pair of teal shutters, grey flagstones with round pale patches where the sun comes through. In the middle the trunk, 20 px wide, in patches of grey, olive and cream. Before it four plain wooden chairs with straw seats, all four one sprite and its mirror, painted blue so that they can be counted: his own, one under each arm, one under his feet. He is about eighty, with white hair, a white shirt and a brown waistcoat.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). He dozes, enthroned. A tall woman with black curls in a green dress comes from the right and asks for the chair under one of his arms; he draws in the arm and she carries it off. By then a man with a baby on his forearm has come from the left and asks for the next one, and takes it away with him. A small girl with a plait and a yellow shirt follows and lays a hand on the third: the feet come down, and she draws it past her out of the way, stands before him and looks at the last chair for a long time. He looks at it, he looks at her; he gets up, stands behind it and offers it as well. She shakes her head. It was not that she wanted it: it was the only one he had left.

How the loop closes. The woman has come back with her chair and has seen it all from the edge of the picture; she puts it back under his arm. The girl pushes hers back to its place, the man brings his, the arms go out again, the feet go up and he shuts his eyes before the last of them is out of sight. He gave three away and has all four, which is why it can begin again.

The face. The light text pair stands on the dark crown, which hangs down to row 28 and does not change. Everybody walks below it. In the art version everything stands four rows higher, the limbs part under heaps of leaves and the house shows its whole window.

Facts, each from a page that was read. Greek National Tourism Organisation, on Pelion: squares shaded by ancient plane trees, villages built of stone, cobbled paths, roofs of slate. A local information site of Volos, on Tsagarada: the plane tree in its square, about a thousand years old according to foresters, has a trunk 14 m round. Royal Horticultural Society, on a form of the oriental plane: flaking bark with patches of grey, olive green and brown. Wikipedia, on planes: the bark peels in irregular patches, and many Greek villages have such a tree in the main square. A Greek furniture shop: the traditional coffee house chair is of beech with a straw seat, 40.5 by 43 cm, 88 cm high, the seat at 49 cm.

Not found, in English or in Greek: that a man ought to have four chairs. That is the joke here and not a custom. The blue paint is a choice as well; brown chairs were drawn first and sank into the trunk and the flagstones.

Sizes. 11.4 px to the metre: the chair 10 px for 0.88 m, the old man 23 px standing, about 2 m and so a head too tall, because his legs are 10 or 11 px from the waistcoat to the sole whether he sits, stretches them out or stands, the girl 15 px for 1.3 m. The trunk, 20 px or 1.75 m, is a big tree and yet much thinner than the one at Tsagarada, about 4.5 m through.

Where it departs from them. It is no particular square and no particular tree. The coffee house itself is out of the picture, and there is no table, sign, church or lettering. The sunlit patches move by one column and back, less than they would in an afternoon.

Set here for the series: the ramp `gr_sunstone`, stone and bark in a patch of sun; the chair in two directions, `sits` for one to four chairs, and `arm`, one joined line with as many pixels to the elbow as from there to the wrist, which stops the build when a hand is out of reach.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'four-chairs'
FRAMES, SPEED = 48, 200
META = {"title": "Four Chairs", "category": "creative",
        "description": "Under a huge plane tree on a square in Pelion an old man sits as one should: one chair for himself, one for each arm and one for his feet. Then the guests come. A tall woman could use a chair. So could a man with a baby. So could a small girl. He gives them up one at a time, until the girl comes back, stands before him and looks at the one he is sitting on. He gets up and offers that as well. She shakes her head: she has seen that it is the only one he has left. "
                       "#greece #pelion #planetree #village #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new here: flagstone and bark where the sun comes through, the paving's grey with a little yellow
    'gr_sunstone': pk.make_ramp(['#504E50', '#7E7870', '#A69C82', '#D2C698', '#EADFB2', '#FFF8DC']),
    # ---- new in this series
    'gr_dryearth': pk.make_ramp(['#4A3830', '#846C50', '#B69C72', '#DAC698', '#F0E4C0', '#FFFBE8']),
    'gr_planeshade': pk.make_ramp(['#0C2420', '#1C4A36', '#3E7840', '#82AE4E', '#D4DE86', '#FFFED6']),
    # ---- carried over through Indiana's opener from earlier series, colours unchanged
    'gr_skinolive': pk.make_ramp(['#3A2430', '#80543E', '#C48E64', '#EABE8E', '#FBDDB6', '#FFF4E0']),
    'gr_skinwheat': pk.make_ramp(['#321E28', '#6C4430', '#AC7648', '#D8A470', '#F2CC9C', '#FFEED4']),
    'gr_skincoffee': pk.make_ramp(['#1A1018', '#3A241E', '#64422C', '#94694A', '#C89C76', '#F2D6B4']),
    'gr_boatblue': pk.make_ramp(['#0A1E5C', '#1440A0', '#2470D8', '#62A6F0', '#B0D6FA', '#F2FAFE']),
    'gr_shirtblue': pk.make_ramp(['#1C2C5C', '#38609C', '#6C9CD0', '#A6CAE8', '#D8EAF2', '#FAFEFC']),
    'gr_skinlight': pk.make_ramp(['#44262E', '#8A5848', '#CC8E6E', '#F0BC98', '#FFDEC2', '#FFF6EA']),
    'gr_sycamore': pk.make_ramp(['#3A3E48', '#6A6C6A', '#9E9C8E', '#CECAB6', '#F0ECDA', '#FFFFF6']),
    'gr_driftsand': pk.make_ramp(['#443E68', '#7A6A86', '#B49A94', '#DEC2A0', '#F8E2B8', '#FFF8E2']),
    'gr_coral': pk.make_ramp(['#3E1034', '#84264A', '#CC4C56', '#F2806C', '#FCBE9C', '#FFEAD2']),
    'gr_steel': pk.make_ramp(['#182036', '#323F56', '#566678', '#84929C', '#BAC0BE', '#EEEADC']),
    'gr_greystone': pk.make_ramp(['#282A44', '#504E60', '#7E7878', '#ACA294', '#D6CAB0', '#F8EED2']),
    'gr_paint_green': pk.make_ramp(['#0E2430', '#1A4A3E', '#32744E', '#649E62', '#AACA8C', '#EAF2CE']),
    'gr_dog': pk.make_ramp(['#22142A', '#4E2E30', '#885436', '#BC8656', '#E8C89C', '#FFF8E6']),
    'gr_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'gr_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'gr_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'gr_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'gr_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'gr_straw': pk.make_ramp(['#3E2630', '#7C5430', '#B88A3C', '#E0B656', '#F6DC90', '#FFF6D2']),
    'gr_planebark': pk.make_ramp(['#2C2E34', '#4C5048', '#747660', '#A09E80', '#CCC6A6', '#F2ECD4']),
})
# drawn in quarter steps
FINE = ('gr_planeshade',)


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
        self.up = 0                      # rows everything that is drawn pixel by pixel stands higher

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y)) - self.up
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


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


def by(tone, d):
    return tone[0], tone[1] + d


# ---- the chair: ladder back, straw seat, four thin legs; one sprite and its mirror. Looking right: the back is at the left
CHAIR = ['p..p....',
         'prrp....',
         'p..p....',
         'prrp....',
         'p.lsssss',
         'pooooood',
         'p..q.p.q',
         'p..q.p.q',
         'p..q.p.q',
         'p....p..']
WOOD = {'p': ('gr_boatblue', 5.4), 'r': ('gr_boatblue', 4.8), 'q': ('gr_boatblue', 3.4), 's': ('gr_straw', 6.4), 'l': ('gr_straw', 5.4), 'o': ('gr_straw', 4.6), 'd': ('gr_boatblue', 5)}


def chair(T, x, foot, left=False):
    """Its left edge at column x, its near feet on row `foot`; left: it looks to the left."""
    T.sprite(CHAIR, x, foot, WOOD, flip=left)


# ---- the people. c: the middle column, F: the row of the soles; face -1: to the left
WHO = {'old': dict(skin=('gr_skinolive', 5), hair=('gr_hair', 9.4), top=('gr_cloth_white', 6.6), vest=('gr_dog', 2.6), legs=('gr_denim', 2.2), shoe=('gr_dog', 1.4), bone=3, high=15),
       'woman': dict(skin=('gr_skincoffee', 4.7), hair=('gr_hair', .6), top=('gr_paint_green', 5), legs=('gr_skincoffee', 4.4), shoe=('gr_coral', 3.4), bone=3, high=12),
       'father': dict(skin=('gr_skinlight', 5.4), hair=('gr_straw', 4), top=('gr_shirtblue', 3), legs=('gr_driftsand', 2.6), shoe=('gr_dog', 2), bone=3, high=11),
       'girl': dict(skin=('gr_skinwheat', 5.6), hair=('gr_hair', 3), top=('gr_cloth_yellow', 6), legs=('gr_denim', 4), shoe=('gr_coral', 4), bone=2, high=8)}
HEAD = {'old': {'level': ['..www..', '.wwwww.', '.ssswWW', '.sessWW', 'nsssSsW', '.ggss..', '.sss...'],
                'shut': ['..www..', '.wwwww.', '.ssswWW', '.sSssWW', 'nsssSsW', '.ggss..', '.sss...']},
        'woman': {'level': ['..hhHhh..', '.hhhhhhH.', '.sshhHhhh', '.sesshhhH', 'nssssShhh', '.smmshHh.', '.ssss.h..']},
        'father': {'level': ['..hhhh.', '.hhhhhh', '.ssshhh', '.sesshh', 'nsssSsh', '.smss..', '.ssss..']},
        'girl': {'level': ['.hhhh..', '.hhhhhh', '.ssshhh', '.sessSh', 'nsssshh', '.sss..h']}}


def limb(T, pts, tone, wide=1, face=1):
    """A line of pixels through the joints, `wide` columns."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(np.ceil(max(abs(x1 - x0), abs(y1 - y0)))))
        for i in range(n + 1):
            x, y = x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n
            for w in range(wide):
                T.dot(np.floor(x + .5) - w * face, np.floor(y + .5), *tone)


def steps(a, b):
    """The pixels from a (left out) to b, each sharing an edge with the one before it, as near to the straight line as may be."""
    out, (x, y), (dx, dy) = [], a, (b[0] - a[0], b[1] - a[1])
    i = j = 0
    while (i, j) != (abs(dx), abs(dy)):
        if j == abs(dy) or i < abs(dx) and (i + .5) * abs(dy) < (j + .5) * abs(dx):
            i += 1
        else:
            j += 1
        out.append((x + i * int(np.sign(dx)), y + j * int(np.sign(dy))))
    return out


def arm(T, who, s, e, h, face, far=False, droop=False):
    """Shoulder, elbow, hand (from the shoulder, forward counts): one joined line, as many pixels to the elbow as to the hand, and one more for the hand's width; or the build stops."""
    w = WHO[who]
    out = face if h[0] > e[0] else -face
    e, h = (s[0] + face * e[0], s[1] + e[1]), (s[0] + face * h[0], s[1] + h[1])
    for a, b in ((s, e), (e, h)):
        if abs(a[0] - b[0]) + abs(a[1] - b[1]) != w['bone']:
            raise ValueError(f'arm out of reach: {who} {a} {b}')
    L = [s] + steps(s, e) + steps(e, h)
    n = len(L) - 1 if who == 'old' else w['bone']
    for i, (x, y) in enumerate(L):
        T.dot(x, y, *(by(w['top'], -1.6 if far else .8) if i < n else by(w['skin'], -.6 if far else 0)))
    T.dot(h[0] + (0 if droop else out), h[1] + droop, *by(w['skin'], -.6 if far else 0))


def head(T, who, x, foot, face, how='level'):
    """x: the column over the middle of the trunk; foot: the row of the chin."""
    w = WHO[who]
    rows = HEAD[who]['level' if how == 'down' else how]
    L = {'h': w['hair'], 'H': by(w['hair'], 1.2), 'w': w['hair'], 'W': by(w['hair'], -.6), 's': w['skin'], 'n': w['skin'], 'S': by(w['skin'], -.6), 'm': by(w['skin'], -.5 if who == 'father' else -.7), 'e': ('gr_hair', .4), 'g': ('gr_hair', 7.2)}
    foot += how == 'down'                            # the whole head sinks a row
    T.sprite(rows, x - 3 if face < 0 else x + 3 - len(rows[0]) + 1, foot, L, flip=face > 0)
    if who == 'girl':
        for j, t in enumerate((w['hair'], w['hair'], ('gr_coral', 5))):
            T.dot(x - face * 3, foot + 1 + j, *t)


#      two feet from the middle: standing, and two paces
GAIT = {'stand': (1, -1), 'a': (2, -2), 'b': (-1, 1)}


def legs(T, who, c, hip, F, face, gait):
    """From the hip to the soles, the same rows in every pose; the far leg a step darker."""
    w = WHO[who]
    for f, d in ((GAIT[gait][1], -.9), (GAIT[gait][0], 0)):
        x = c + face * f
        if who in ('woman', 'girl'):
            limb(T, [(c + face * f * .5, hip), (x, F - 1)], by(w['skin'], d), 2 if who == 'woman' else 1, face)
        else:
            limb(T, [(c + face * f * .5, hip), (x, F - 1)], by(w['legs'], d), 2, face)
        for i in range(3 if who != 'girl' else 2):
            T.dot(x + face * (i - 1), F, *by(w['shoe'], d * .8))


BODY = {'old': ['..wv..', '.wwvv.', '.wvvvv', '.wvvvv', '.vvvvv', '.vvvvu'],
        'woman': ['.sttt.', '.ttttt', '.ttttt', '.ttttd', '.ttttd', '.ttttd', '.ttttd', 'tttttd', 'tttttd'],
        'father': ['.tsst.', 'tttttt', 'tttttd', 'tttttd', 'tttttd', 'tttttd'],
        'girl': ['.tttt', '.tttt', '.tttd', '.tttd', '.LLLl', '.LLLl']}


def trunk(T, who, c, foot, face):
    w = WHO[who]
    L = {'s': w['skin'], 't': w['top'], 'd': by(w['top'], -1.2), 'w': w['top'], 'v': w.get('vest', w['top']), 'u': by(w.get('vest', w['top']), -1), 'L': w['legs'], 'l': by(w['legs'], -1)}
    rows = BODY[who]
    T.sprite(rows, c - 3 if face < 0 else c + 3 - len(rows[0]) + 1, foot, L, flip=face > 0)


#      elbow and hand from the shoulder
HANG, ASK, RAIL, SHOW, GRIP, BACK, IN, KNEE, UPON = ((-1, 2), (-1, 5)), ((1, 2), (4, 2)), ((1, 2), (2, 4)), ((1, 2), (3, 1)), ((1, 2), (3, 3)), ((-1, 2), (-3, 3)), ((-1, 2), (2, 2)), ((1, 2), (3, 3)), ((2, 1), (4, 0))


def person(T, who, c, F, face, gait='stand', near=HANG, far=None, look=None, how='level'):
    """Somebody on two legs."""
    w = WHO[who]
    top = F - w['high']
    foot = top + len(BODY[who]) - 1
    if far:
        arm(T, who, (c + face, top + 1), *far, face, True)
    legs(T, who, c, foot + 1, F, face, gait)
    trunk(T, who, c, foot, face)
    head(T, who, c, top - 1, look or face, how)
    if near:
        arm(T, who, (c, top + 1), *near, face)


BABY = {'h': ('gr_straw', 3.4), 's': ('gr_skinlight', 5.6), 'e': ('gr_hair', .4), 'c': ('gr_coral', 5), 'l': ('gr_cloth_yellow', 6), 'k': ('gr_cloth_yellow', 4.6), 'f': ('gr_skinlight', 5.6), 'g': ('gr_skinlight', 4.8)}
#      on the forearm, its back against his upper arm, two short legs hanging down; looking to the left
SMALL = ['.hhh.',
         'ssshh',
         'sessh',
         '.sss.',
         '..ccc',
         '..ccc',
         'lkccc']
SHINS = ['l..', 'f.k', '..g']


def father(T, c, F, gait='stand', near=HANG, face=1):
    """The man with the baby: it sits on his bent left forearm, close to his chest, clear of his face; the other arm is for the chair. face: where he looks and walks."""
    top = F - WHO['father']['high']
    legs(T, 'father', c, F - 5, F, face, gait)
    trunk(T, 'father', c, F - 6, 1)
    head(T, 'father', c, top - 1, face)
    T.sprite(SMALL, c - 8, top + 3, BABY)
    arm(T, 'father', (c - 2, top + 2), (-1, 2), (-4, 2), 1)
    T.sprite(SHINS, c - 8, top + 6, BABY)
    arm(T, 'father', (c + 3, top + 1), *near, 1)


# ---- the old man, in the middle of it all
OWN, GROUND = 32, 58


def sits(T, right, left, feet, how, face):
    """On his own chair: right and left: that arm lies on a chair; feet: they lie on the fourth, and he sits a column further forward."""
    c, w, hip = OWN + 4 - feet, WHO['old'], GROUND - 5
    s = (c - 1, hip - 5)
    arm(T, 'old', s, *(UPON if left else KNEE), -1, True)
    dark = by(w['legs'], -1)
    if feet:
        for down, tone, shoe in ((0, dark, by(w['shoe'], -.8)), (1, w['legs'], w['shoe'])):
            limb(T, [(c, hip), (c - 5, hip - 1 + down), (c - 10, hip + 3 + down)], tone, 2, 1)
            T.sprite(['k..', 'kk.', 'kkk'], c - 13, hip + 3 + down, {'k': shoe})
    else:
        for x, t in ((c - 4, dark), (c - 6, w['legs'])):
            limb(T, [(c, hip), (x, hip), (x, GROUND - 1)], t, 2, 1)
            for i in range(3):
                T.dot(x - 2 + i, GROUND, *(w['shoe'] if t != dark else by(w['shoe'], -.8)))
    trunk(T, 'old', c, hip, -1)
    head(T, 'old', OWN + 4, hip - 6, face, how)
    if right:
        arm(T, 'old', (OWN + 4, hip - 5), (-3, 0), (-6, 0), -1)
    else:
        arm(T, 'old', (c + 1, hip - 5), *IN, -1)


# ---- the square: dark crown, light garden far behind at the left, a house in the shade at the right, grey flagstones, spots of sun
def cells(x, y, w, h, seed):
    """An uneven net of cells about w by h: the label at every pixel."""
    best, lab, n = np.full((N, N), 9e9), np.zeros((N, N)), 0
    for j in range(-1, int(N / h) + 2):
        for i in range(-1, int(N / w) + 2):
            u, v = (float(_hash(i, j, seed + k)) - .5 for k in (0, 1))
            q = np.hypot(x - (i + .5 * (j % 2) + .5 + .7 * u) * w, (y - (j + .5 + .7 * v) * h) * w / h)
            n += 1
            m = q < best
            best[m], lab[m] = q[m], n
    return lab


def paving(floor):
    """The label of the flagstone at every pixel, and the joints: many sides, smaller toward the back, joints that meet in threes."""
    d = np.maximum(YY - floor, 0) + .5
    v, u = d / (3.4 + d * .08), (XX - 34) / (7 + d * .16)
    best, lab, n = np.full((N, N), 9e9), np.zeros((N, N)), 0
    for j in range(-1, 7):
        for i in range(-8, 8):
            a, b = (float(_hash(i, j, 7 + k)) - .5 for k in (0, 1))
            q = np.hypot(u - i - .5 * (j % 2) - .5 - .6 * a, (v - j - .5 - .5 * b) * 1.05)
            n += 1
            m = q < best
            best[m], lab[m] = q[m], n
    joint = np.zeros((N, N), bool)
    joint[:, :-1] |= lab[:, :-1] != lab[:, 1:]
    joint[:-1] |= lab[:-1] != lab[1:]
    return lab, joint


#      spots of sun, round with a soft edge: column, row, half width, half height
SPOTS = (6, 59.5, 4, 1.7), (27, 61.6, 3.2, 1.4), (55, 61, 4.4, 1.6), (9, 50.4, 3, 1.1), (58, 51, 3, 1.1), (39, 65.4, 4.6, 1.3)
BARKSPOTS = (30, 36.5, 1.2, 2.4), (41.5, 31.2, 2, 1.1)


def drift(p):
    """The spots of sun go a column to the right and come back, at the holds of the story."""
    return 1 if 16 <= p <= 30 else 0


def spots(T, p, which, on=True):
    for x, y, a, b in which:
        r = np.hypot((XX - x - drift(p)) / a, (YY + T.up - y) / b) + .1 * np.sin(3 * np.arctan2(YY + T.up - y, XX - x - drift(p)) + x)
        T.put(on & (r <= 1.42), 'gr_sunstone', 4)
        T.put(on & (r <= 1), 'gr_sunstone', 5)


#      the crown: heaps of leaves (column, row, half width, half height, step), the farther ones first
ART_CROWN = ((7, 11, 12, 6, 1.8), (27, 9, 9, 5, 1.6), (45, 8, 9, 5, 1.7), (59, 9, 9, 5, 1.8), (18, 7, 10, 6, 1.3), (37, 6, 10, 6, 1.4), (53, 5, 9, 6, 1.4), (3, 4, 11, 6, 1.0), (62, 2, 9, 5, 1.0), (30, 2, 13, 5, .9), (14, 0, 12, 4, .7), (47, 0, 12, 4, .7))


def crown(T, art):
    if not art:
        on = YY < 28.5
        for x, y, a, b in ((5, 27, 9, 3.4), (20, 27.6, 7, 3.8), (33, 27.4, 5.4, 5), (44, 27.6, 5, 3.8), (57, 27, 9, 2.6)):
            on |= np.hypot((XX - x) / a, (YY - y) / b) + .1 * np.sin(XX * 1.9 + x) <= 1
        T.put(on, 'gr_planeshade', whole(np.interp(YY, (0, 12, 25, 28), (.8, 1.2, 1.8, 2.0)) - .5 * (on & ~shifted(on, 0, -1) & (YY > 26)), 4))
        return
    for x, y, a, b, t in ART_CROWN:
        r = np.hypot((XX - x) / a, (YY - y) / b) + .13 * np.sin(XX * 1.7 + YY * .8 + x) + .1 * np.sin(YY * 1.9 - XX * .6)
        T.put(r <= 1, 'gr_planeshade', whole(t + .7 * ((YY - y) / b < -.35) - .5 * ((YY - y) / b > .4), 4))


def backdrop(T, p, art):
    floor = 47 - T.up
    T.put(YY < floor, 'gr_planeshade', whole(np.interp(YY, (0, 14, 22, 30, 43), (1.0, 1.6, 2.8, 4.0, 4.6)) if art else np.interp(YY, (0, 25, 29, 33, 45), (.8, 1.8, 3.4, 4.2, 4.6)), 4))
    # bushes and a low stone wall at the far edge of the square
    T.put((YY < floor) & (YY > floor - 7 - 2.4 * np.sin(XX / 3.1) - 1.4 * np.sin(XX / 1.3)) & (XX < 30), 'gr_planeshade', whole(3.3 + .5 * (vn(XX, YY, 2.6, 5) > .55), 4))
    T.put((YY < floor) & (YY >= floor - 3) & (XX < 30), 'gr_planebark', whole(3.0 + .9 * (_hash(cells(XX, YY, 5, 2, 3), 1, 2) > .5) + .6 * (YY == floor - 3), 2))
    # the house: plaster in the shade over a stone foot, slate at the eaves, one pair of shutters
    roof = 15 if art else 28
    T.put((XX >= 50) & (YY >= roof) & (YY < floor), 'gr_dryearth', np.where(YY > floor - 3, 3.2, np.where(XX < 52, 4.6, 4.1)))
    T.put((XX >= 49) & (YY >= roof) & (YY <= roof + 1), 'gr_steel', np.where(YY == roof, 4.4, 2.6))
    s = roof + (5 if art else 1)
    h = 7 if art else 4
    T.put((XX >= 57) & (XX <= 62) & (YY >= s) & (YY < s + h), 'gr_cloth_teal', np.where(XX == 59, 1.4, 2.8))
    T.put((XX >= 56) & (XX <= 63) & (YY == s + h), 'gr_dryearth', 5.4)
    lab, joint = paving(floor)
    T.put(YY >= floor, 'gr_greystone', whole(3.5 + .9 * (_hash(lab, 3, 5) - .5), 2))
    T.put((YY >= floor) & joint, 'gr_greystone', 2.6)
    spots(T, p, SPOTS)


TRUNK = 27, 46


def tree(T, p, art):
    """One huge trunk in patches of grey, olive and cream, and the crown that hangs over everything."""
    y = YY + T.up
    flare = np.clip((y - 47) * .5, 0, 3)
    x0 = TRUNK[0] + .8 * np.sin(y / 5) - flare
    x1 = TRUNK[1] + .8 * np.sin(y / 6 + 2) + flare
    # limbs go out to both sides into the leaves
    x0 -= np.clip((27 if art else 35) - y, 0, 40) * (.9 if art else 1.3)
    x1 += np.clip((26 if art else 34) - y, 0, 40) * (.9 if art else .8)
    on = (XX >= x0) & (XX <= x1) & (y < 53 + .8 * np.sin(XX / 2))
    if art:                                            # and part, with leaves far behind between them
        on &= ~((y < 23) & (np.abs(XX - 30 + (23 - y) * .5) < (23 - y) * .42)) & ~((y < 22) & (np.abs(XX - 43.5 - (22 - y) * .5) < (22 - y) * .42))
    lab = cells(XX + 1.1 * np.sin(y / 2.3), y + .8 * np.sin(XX), 3.8, 4.6, 24)
    k = _hash(lab, 1, 7)
    shade = -.6 * (XX > x1 - 5) - .7 * (XX > x1 - 2) + .3 * (XX < x0 + 3)
    calm = (XX > 31) & (XX < 45) & (y > 36) & (y < 48)      # nothing pale behind his head
    for ramp, step, m in (('gr_planebark', 2.7, (k < .4) & (y <= 45)), ('gr_sycamore', 2.7, (k < .4) & (y > 45) | (k >= .4) & (k < .72) | (k >= .72) & (calm | (y > 46) | (YY < 32) & (not art))), ('gr_sycamore', 5.0, (k >= .72) & ~(calm | (y > 46) | (YY < 32) & (not art)))):
        T.put(on & m, ramp, whole(step + shade + .2 * ((k < .4) & (y > 45)) - .5 * calm * (ramp == 'gr_sycamore'), 2))
    spots(T, p, BARKSPOTS, on)
    crown(T, art)


# ---- the story, pose by pose (32 poses). The chairs: column, foot, looking left; None: out of the picture
RIGHT = {0: (44, 56, 0), 4: (44, 56, 1), 5: (49, 56, 1), 6: (54, 56, 1), 7: (59, 56, 1), 8: None, 16: (61, 56, 1), 17: (56, 56, 1), 18: (51, 56, 1), 22: (47, 56, 1), 23: (44, 56, 1), 24: (44, 56, 0)}
LEFT = {0: (23, 53, 0), 9: (18, 48, 0), 10: (13, 48, 0), 11: (8, 48, 0), 12: (3, 48, 0), 13: (-2, 48, 0), 14: (-7, 48, 0), 15: None, 21: (-7, 48, 0), 22: (-2, 48, 0), 23: (3, 48, 0), 24: (8, 48, 0), 25: (13, 48, 0), 26: (18, 48, 0), 27: (23, 53, 0)}
FEET = {0: (17, 63, 0), 10: (14, 63, 0), 12: (10, 63, 0), 13: (7, 63, 0), 22: (10, 63, 0), 23: (14, 63, 0), 27: (17, 63, 0)}
#      him: an arm on the right chair, on the far one, feet up, head, where he looks; None: he stands behind his chair
OLD = {0: (1, 1, 1, 'shut', -1), 1: (1, 1, 1, 'level', 1), 4: (0, 1, 1, 'level', 1), 6: (0, 1, 1, 'level', -1), 8: (0, 0, 1, 'level', -1), 10: (0, 0, 0, 'level', -1), 17: (0, 0, 0, 'down', -1), 18: (0, 0, 0, 'level', -1), 19: None,
       21: (0, 0, 0, 'level', -1), 22: (0, 0, 0, 'level', 1), 24: (1, 0, 0, 'level', 1), 25: (1, 0, 0, 'level', -1), 28: (1, 1, 0, 'level', -1), 29: (1, 1, 1, 'level', -1), 31: (1, 1, 1, 'shut', -1)}
#      the guests: column, row of the soles, where they walk, gait, the arm for the chair
WOMAN = {0: None, 1: (64, 56, -1, 'a', HANG), 2: (60, 56, -1, 'b', HANG), 3: (56, 56, -1, 'stand', ASK), 4: (55, 56, -1, 'stand', GRIP), 5: (60, 56, 1, 'a', BACK), 6: (65, 56, 1, 'b', BACK), 7: (70, 56, 1, 'a', BACK), 8: None,
         17: (67, 56, -1, 'a', GRIP), 18: (62, 56, -1, 'stand', GRIP), 22: (58, 56, -1, 'a', GRIP), 23: (55, 56, -1, 'stand', GRIP), 24: (59, 56, 1, 'a', HANG), 25: (62, 56, -1, 'stand', HANG), 30: (67, 56, 1, 'a', HANG), 31: None}
FATHER = {0: None, 4: (1, 47, 1, 'a', HANG), 5: (6, 47, 1, 'b', HANG), 6: (11, 47, 1, 'a', HANG), 7: (16, 51, 1, 'stand', SHOW), 8: (17, 52, 1, 'stand', GRIP), 9: (12, 47, -1, 'a', GRIP), 10: (7, 47, -1, 'b', GRIP), 11: (2, 47, -1, 'a', GRIP), 12: (-3, 47, -1, 'b', GRIP),
          13: None, 23: (-3, 47, 1, 'b', GRIP), 24: (2, 47, 1, 'a', GRIP), 25: (7, 47, 1, 'b', GRIP), 26: (12, 47, 1, 'a', GRIP), 27: (17, 52, 1, 'stand', GRIP), 28: (12, 47, -1, 'a', HANG), 29: (7, 47, -1, 'b', HANG), 30: (2, 47, -1, 'a', HANG), 31: (-3, 47, -1, 'b', HANG)}
HOLD, PULL = ((1, 1), (3, 1)), ((-1, 1), (-3, 1))
SMALLHANG = ((-1, 1), (-1, 3))
GIRL = {0: None, 7: (0, 63, 1, 'a', 'level', SMALLHANG), 8: (5, 63, 1, 'b', 'level', SMALLHANG), 9: (10, 63, 1, 'stand', 'level', SMALLHANG), 10: (10, 63, 1, 'stand', 'level', HOLD), 12: (15, 63, 1, 'a', 'level', PULL),
        13: (20, 63, 1, 'stand', 'level', SMALLHANG), 15: (20, 63, 1, 'stand', 'down', SMALLHANG), 18: (20, 63, 1, 'stand', 'level', SMALLHANG), 20: (20, 63, 1, 'stand', 'aside', SMALLHANG),
        22: (15, 63, -1, 'a', 'level', SMALLHANG), 23: (10, 63, 1, 'stand', 'level', HOLD), 27: (5, 63, 1, 'stand', 'level', SMALLHANG), 30: (0, 63, -1, 'a', 'level', SMALLHANG), 31: None}


def scene(p, art):
    p = p % BEATS
    T = Tones()
    T.up = 4 if art else 0
    backdrop(T, p, art)
    tree(T, p, art)
    w, f, g, o = (at_pose(t, p) for t in (WOMAN, FATHER, GIRL, OLD))
    if f:
        father(T, f[0], f[1], f[3], f[4], f[2])
    if at_pose(LEFT, p):
        chair(T, *at_pose(LEFT, p))
    if f:                                              # his hand on the rail
        arm(T, 'father', (f[0] + 3, f[1] - WHO['father']['high'] + 1), *f[4], 1)
    for q in (at_pose(FEET, p), at_pose(RIGHT, p), (OWN, GROUND, True)):
        if q:
            chair(T, *q)
    if w:
        person(T, 'woman', *w[:4], near=w[4])
    if o:
        sits(T, *o)
    else:
        person(T, 'old', OWN + 9, GROUND, -1, near=RAIL)
        chair(T, OWN, GROUND, True)
        arm(T, 'old', (OWN + 9, GROUND - WHO['old']['high'] + 1), *RAIL, -1)
    if g:
        aside = g[4] == 'aside'
        person(T, 'girl', *g[:4], near=g[5], how='level' if aside else g[4], look=-1 if aside else None)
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
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'four chairs')


if __name__ == '__main__':
    skies = {'the shade': [(y, pk.shade('gr_planeshade', s)) for y, s in ((0, .8), (24, 1.8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
