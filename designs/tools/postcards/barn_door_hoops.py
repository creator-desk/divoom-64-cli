"""barn-door-hoops: two children and their grandfather play basketball at a hoop nailed to an old tobacco barn in the last light, one bulb over it, moths at the bulb and hens in the yard; design four of the North Carolina series, for 6 April 2028, on a 64x64 LED panel.

The picture. A high violet evening sky goes down through rose to a strip of gold over far woods and a dull straw field. At the right stands a barn of squared logs with clay between them, tall and narrow, without a window, with a tin roof. Low on its front, small against it, a grey plank board is nailed up with a rusty ring and a short net; one bare bulb hangs over it and lays a soft warm stain on the logs. In the yard, from left to right: the grandfather, white hair, a plum cardigan open over a pale shirt; the girl, two puffs with teal ties, a yellow shirt; the boy, short hair, a light-blue shirt; and at the edge two hens, one white, one red-brown. The ball is orange with one curved seam and is the brightest thing that moves.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). The grandfather has already turned to go in. The girl holds the ball out to his back: one more. He looks over his shoulder. She sinks, lifts the ball before her brow, jumps and throws; it comes down on the far side of the rim, hops off and drops among the hens, who flutter up. The red one hops aside, back by the barn's foot, and watches. The white one turns round, looks at the thing, puts her neck down and her breast against it, and shoves. It rolls to the boy, who squats for it and passes it on to his sister, and she gives it to the old man. He throws it from where he stands, over both their heads, straight down through the net.

How the loop closes. The ball falls out of the net, bounces once on the dirt into the boy's hands, goes to the girl, and she holds it out to a grandfather who has turned to go in. One more.

The face and the art version. The people, the hoop, the hens and the ground are the same in both. The barn is one shape in both, but on the art version it stands 48 px high, and on the face 39, with its ridge on row 17 beside the date, and it and its hoop stand three columns further right, so that the roof falls away from the digits with three clear columns at the closest. On the face nothing moves above row 28: the ball and the moths stay below it, and the throws rise higher on the art version.

Scale. The people stand on row 61 at 10.9 px to the metre: the grandfather 19 px for 1.75 m, the girl 14 and the boy 13 for some 1.3 and 1.2 m. The barn stands farther off, its foot on row 55, at 7.5 px to the metre; both agree with an eye at the height of the grandfather's. The ring is 19 px above the barn's foot, 2.5 m. On the art version the barn is 48 px high for the 46 of a true one of 6.1 m, but its front is 19 px wide in both versions for a true 37, because the children need the yard. Larger than life: the ball, 4 px for 2.6, the ring, 6 px for 3.4, in the same measure so that one still fits the other, and the hens, 7 px for some 4.

Facts, each from a page or paper that was read. The South Carolina Department of Archives and History, in its paper on the tobacco barns of the next state south: barns typically 16 by 16 feet and 20 feet high, of logs with notched ends, no windows, two small doors less than five feet tall usually in the gable ends, sheds along three or all walls. Our State magazine: in North Carolina 20 feet square of hewn logs and mortar, tall, narrow, gabled, unpainted, windowless and weathered. A barn circular of North Carolina's agricultural extension service: tin roofs, and a ventilator along the ridge. timeanddate.com for Greensboro on 6 April: sunset at 7:45 in the evening, the end of civil twilight at 8:11. Common rules of the game: a ring 18 inches across at 10 feet, lower for the young; a ball of 27 to 30 inches round.

Where it departs from them. The small gable door, the sheds and the ridge ventilator are left out, the door because a hoop over a dark opening is a face. The ring hangs lower than the rules want, as a home-made one may. Nobody is in a team's shirt, and barn, people and yard are our own and copy no real place or family.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'barn-door-hoops'
FRAMES, SPEED = 48, 200
META = {"title": "One More Shot", "category": "creative",
        "description": "Last light in the North Carolina Piedmont, and one bulb over a hoop nailed to an old tobacco barn. Grandfather has already turned to go in. One more, says the girl, and misses. The ball rolls in among the hens, and one of them has had enough and shoves it back with her breast. So now it is his turn, from right over there. Of course nobody goes in. "
                       "#northcarolina #basketball #barn #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'nc_dunesky': pk.make_ramp(['#123674', '#1C549E', '#3C82C4', '#7EB6DC', '#BEDEE6', '#F4F8EE']),
    'nc_barndusk': pk.make_ramp(['#1A1E46', '#383870', '#6E568E', '#BA7A8A', '#F0AE7C', '#FFE6B2']),
    'nc_barnboard': pk.make_ramp(['#1E1A24', '#42363C', '#6E5A56', '#A08876', '#D2BC9C', '#F6EAD0']),
    'nc_bulbdusk': pk.make_ramp(['#2A1A30', '#5E3A38', '#A06A3C', '#DCA04A', '#FFD680', '#FFF8DA']),
    'nc_barewoods': pk.make_ramp(['#2A2632', '#4E4650', '#7C7070', '#AA9E90', '#D4CAB2', '#F6F2DE']),
    'nc_viaduct': pk.make_ramp(['#3E4656', '#6A7078', '#9A9C9A', '#C6C4B8', '#E8E4D4', '#FEFCF2']),
    'nc_skinwalnut': pk.make_ramp(['#1C1018', '#42241F', '#70432C', '#A06C46', '#D0A074', '#F6DAB6']),
    'nc_duskyard': pk.make_ramp(['#2A2238', '#4C3C50', '#7A6064', '#A6867A', '#D0B298', '#F4E2C4']),
    'nc_duskfield': pk.make_ramp(['#22283A', '#3E4A50', '#6E7660', '#A4A074', '#D4C694', '#F6ECC8']),
    'nc_oldball': pk.make_ramp(['#4A1620', '#96321A', '#DC661A', '#FF9430', '#FFC070', '#FFECC0']),
    # ---- carried over through Thailand's opener from earlier series, colours unchanged
    'nc_tinshade': pk.make_ramp(['#142430', '#2E4650', '#587276', '#92A498', '#D2D4B4', '#FBF8E0']),
    'nc_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'nc_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'nc_cloth_red': pk.make_ramp(['#381030', '#761C36', '#B43036', '#E05642', '#F99672', '#FFDABE']),
    'nc_cloth_yellow': pk.make_ramp(['#4E303C', '#966434', '#D89E32', '#FACA4E', '#FFE794', '#FFF9D8']),
    'nc_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'nc_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'nc_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'nc_cloth_rust': pk.make_ramp(['#30162E', '#6A2C32', '#A84E32', '#D67C48', '#F4B07C', '#FFE2BE']),
})
# drawn in quarter steps
FINE = ('nc_dunesky', 'nc_barndusk',)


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

    def copy(self):
        out = Tones()
        out.step, out.name, out.names = self.step.copy(), self.name.copy(), list(self.names)
        return out


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


# ---- the plan. The people stand on row 61, 10.9 px to the metre; the barn stands farther back, its foot on row 55, 7.5 px to the metre; both agree with an eye at row 42
FOOT, SILL = 61, 55
RING = {False: (52.5, 37), True: (49.5, 37)}                                  # the middle of the ring and the row of its front rim, on the face (False) and the art version (True)
FRONT = {False: (43, 61, 52), True: (40, 58, 49)}                             # the barn's front: its left edge, its near corner, the column of its ridge; on the face three columns further from the date


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- limbs: two bones of one length each, the joint found from both ends
def joint(a, c, bone, side):
    """The elbow or knee between a and c for two bones of one length; side: 1 to the right of the way from a to c, -1 to the left."""
    dx, dy = c[0] - a[0], c[1] - a[1]
    d = float(np.hypot(dx, dy))
    if d > 2 * bone + 1e-6:
        raise ValueError(f'{c} is out of reach of {a}: {d:.2f} px for two bones of {bone}')
    h = float(np.sqrt(max(0, bone ** 2 - d * d / 4))) * side
    d = d or 1
    return (a[0] + c[0]) / 2 - dy / d * h, (a[1] + c[1]) / 2 + dx / d * h


def bar(a, b, r):
    """The pixels within r of the line from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = np.clip(((XX - a[0]) * dx + (YY - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1)
    return np.hypot(XX - a[0] - t * dx, YY - a[1] - t * dy) <= r


def near_px(v):
    return int(np.floor(v + .5))


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])))) or 1
    return [(near_px(a[0] + (b[0] - a[0]) * i / n), near_px(a[1] + (b[1] - a[1]) * i / n)) for i in range(n + 1)]


# ---- the three people, each drawn facing right on a sheet of its own round column X0, its shoes on row Y0, then set down either way round
X0, Y0 = 32, 40


def ink(ramp, skin, hair, top, legs):
    """h hair, s skin, n nose, m mouth, M open mouth, e eye, d shut eye, w shirt, W lit, v shade, c the shirt in an open cardigan, t hair tie, r trousers, b shoe."""
    return dict(h=hair, s=(ramp, skin), n=(ramp, skin), m=(ramp, skin - .6), M=(ramp, skin - 1.6), e=('nc_hair', 0), d=(ramp, skin - 2.4),
                w=top, W=(top[0], top[1] + 1.0), v=(top[0], top[1] - 1.2), c=('nc_cloth_white', 6.4), t=('nc_cloth_teal', 5.4), r=legs, b=('nc_hair', 2.2))


WHO = {'grandfather': ink('nc_skinwalnut', 5.0, ('nc_viaduct', 7.4), ('nc_cloth_plum', 3.6), ('nc_denim', 2.0)),
       'girl': ink('nc_skinwalnut', 5.4, ('nc_hair', .5), ('nc_cloth_yellow', 5.6), ('nc_cloth_teal', 2.4)),
       'boy': ink('nc_skinwalnut', 4.8, ('nc_hair', .4), ('nc_dunesky', 5.8), ('nc_barewoods', 1.0))}
# hip: the row of the hip joint above the shoes; torso: rows from shoulder to hip; arm, leg: each of their two bones
SIZE = {'grandfather': dict(hip=-7, torso=5, arm=3.1, leg=2.97), 'girl': dict(hip=-5, torso=3, arm=2.5, leg=2.3), 'boy': dict(hip=-4, torso=3, arm=2.2, leg=1.9)}
HEAD = {'grandfather': ['.hhhh.', 'hhhhh.', 'hhsss.', 'hsses.', 'hssssn', '.smms.', '.ssss.'],
        'girl': ['...hhhh.', '..hhhhh.', '..hhsss.', '..hsses.', '..hssssn', '...smms.'],
        'boy': ['..hhhh.', '.hhhhh.', '.hhsss.', '.hsses.', '.hssssn', '..smms.']}
PUFFS = ((-2, 0), (-1, 0), (-3, 1), (-2, 1), (-1, 1), (-3, 2), (-2, 2), (-3, 4), (-4, 4), (-5, 5), (-4, 5), (-3, 5), (-4, 6), (-3, 6))


def laugh(rows):
    """The same head laughing: the eye shut, the mouth open."""
    return [w.replace('ses', 'sds').replace('mm', 'MM') for w in rows]


ARMS = {}


def limb(T, who, a, c, side, far):
    """An arm from shoulder a to hand c in a long sleeve, with a bare fist a pixel wider than the wrist."""
    C, b = WHO[who], joint(a, c, SIZE[who]['arm'], side)
    ARMS.setdefault(who, []).append((a, b, c))
    for q in stroke(a, b) + stroke(b, c)[:-1]:
        T.dot(*q, *C['v' if far else 'W'])
    x, y = near_px(c[0]), near_px(c[1])
    for i, j in ((0, 0), (1, 0), (0, -1), (1, -1)) if who == 'grandfather' and not far else ((0, 0), (0, -1)) if abs(c[0] - b[0]) > abs(c[1] - b[1]) else ((0, 0), (1, 0)):
        T.dot(x + i, y + j, C['s'][0], C['s'][1] - (.7 if far else -.3))


def leg(T, who, a, c, far, bone, toe=(1, 0)):
    """A leg from hip a to ankle c in long trousers, and a shoe with heel and toe."""
    C, b = WHO[who], joint(a, c, bone, -1)
    r = (.95, .8) if who == 'grandfather' else (.7, .6)
    T.put((bar(a, b, r[0]) | bar(b, c, r[1])) & (YY < Y0 + min(0, near_px(c[1] - Y0) + 1)), C['r'][0], C['r'][1] + (1.0 if far else 0))
    x, y = near_px(c[0]), near_px(c[1]) + 1
    for i, j in ((0, 0), toe):
        T.dot(x + i, y + j, C['b'][0], C['b'][1] + (.8 if far else 0))


def ball(T, x, y, turn):
    """The ball, four pixels across, its middle at x, y, with one curved seam that turns as it rolls."""
    u, v = near_px(x - 1.5), near_px(y - 1.5)
    for j in range(4):
        for i in range(4):
            if (i in (0, 3)) + (j in (0, 3)) < 2:
                T.dot(u + i, v + j, 'nc_oldball', 6.6 - .5 * j - .3 * i)
    for i, j in SEAM[int(turn) % 4]:
        T.dot(u + i, v + j, 'nc_oldball', 3.4)


SEAM = (((1, 0), (2, 1), (2, 2), (1, 3)), ((3, 1), (2, 2), (1, 3)), ((2, 0), (1, 1), (1, 2), (2, 3)), ((0, 1), (1, 2), (2, 3)))


def person(T, who, near, far, legs=None, dip=0, lean=0, nod=0, look=1, face='', held=None, elbows=(1, 1), up=0, toes=((1, 0), (1, 0))):
    """One person facing right on the sheet T. near, far: the hands, from the shoulders; legs: the ankles of the near and far leg; dip: how far the hips sink; lean: how far the shoulders are ahead;
    look -1: the head turned round; held: the middle of the ball, from the shoulders; up: feet off the ground."""
    C, S = WHO[who], SIZE[who]
    hy = Y0 + S['hip'] + dip - up
    top = hy - S['torso'] + 1                                                 # the row of the shoulders
    big = who == 'grandfather'
    sx = X0 + lean
    a, b = (sx - .4, top + .4), (sx + 1.4, top + .4)
    limb(T, who, b, (b[0] + far[0], b[1] + far[1]), elbows[1], True)
    legs = legs or ((-1.2, 0), (1.2, 0)) if big else legs or ((-1, 0), (1, 0))
    for k in (1, 0):
        x = X0 + (.6 if k else -.6)
        leg(T, who, (x, hy + .2), (X0 + legs[k][0], Y0 - 1 + legs[k][1] - up), k == 1, S['leg'], toes[k])
    for j in range(S['torso']):
        q = near_px(lean * (S['torso'] - 1 - j) / (S['torso'] - 1))
        T.sprite([('vwwwc' if j < 2 else 'vwwww') if big else ('vwww' if j else '.www')], X0 - 2 + q + (not big), top + j, C)
    T.sprite(['rrrr'] if big else ['rrr'], X0 - 1 - big, hy + (not big), C)
    head = laugh(HEAD[who]) if face == 'laugh' else HEAD[who]
    hx = sx - len(head[0]) + 4 if look > 0 else sx - 2
    T.sprite(head, hx, top - 1 + nod, C, look < 0)
    if who == 'girl':                                                         # two puffs, the near one behind the ear, the other beyond the crown
        for i, j in PUFFS:
            T.dot(sx + look * i + (look < 0), top - 8 + j + nod, 'nc_hair', 2.0 if j in (0, 4) else .8)
        for i, j in ((-1, 2), (-2, 5)):                                       # their ties
            T.dot(sx + look * i + (look < 0), top - 8 + j + nod, *C['t'])
    if held:
        ball(T, sx + held[0], top + held[1], held[2] if len(held) > 2 else 0)
    limb(T, who, a, (a[0] + near[0], a[1] + near[1]), elbows[0], False)


def place(T, L, cx, foot, d):
    """Set a sheet down: its middle column on cx, its shoes on row foot, facing right (d 1) or left (-1)."""
    for y, x in zip(*np.nonzero(L.name >= 0)):
        u, w = cx + d * (x - X0), foot + y - Y0
        if 0 <= u < N and 0 <= w < N:
            T.dot(u, w, L.names[L.name[y, x]], L.step[y, x])


# ---- the evening, the barn and its hoop
SKY = {False: ((0, 12, 25, 29, 34, 40, 43), (0, .6, 1.6, 2.8, 4.8, 7.0, 7.6)), True: ((0, 10, 22, 32, 40, 43), (.2, 1.4, 3.4, 5.4, 7.2, 7.8))}
EAVE, RIDGE = {False: 26, True: 17}, {False: 17, True: 8}
LAMP = {False: (52, 29), True: (49, 27)}


def backdrop(T, art):
    T.put(YY >= 0, 'nc_barndusk', whole(np.interp(YY, *SKY[art]), 4))
    wood = 2.2 + 3.4 * vn(XX / 8.0, 0 * XX, 1.0, 5) + 1.4 * vn(XX / 2.6, 0 * XX, 1.0, 6)
    T.put((YY >= 45 - wood) & (YY <= 45), 'nc_barndusk', 3.4)
    T.put((YY >= 46.4 - wood * .6) & (YY <= 45), 'nc_barndusk', 2.6)
    if art:                                                                   # two long thin clouds that still have the light
        for x, y, a, b in ((14, 24.5, 17, 1.3), (30, 28.2, 13, 1.0), (4, 13.4, 13, .9)):
            T.lift((np.abs(XX - x) / a) ** 2 + ((YY - y - .8 * np.sin(XX / 5.0)) / b) ** 2 < 1, .8)
    T.put((YY >= 45) & (YY <= 53), 'nc_duskfield', whole(6.6 - (YY - 45) * .12 - .6 * (vn(XX / 9.0, YY * .9, 1.0, 3) > .6), 2))
    yard = 53 + (vn(XX / 7.0, 0 * XX, 1.0, 11) > .5)
    T.put(YY >= yard, 'nc_duskyard', whole(np.interp(YY, (53, 58, 63), (5.0, 4.4, 3.6)) - .5 * (vn(XX / 7.0, YY / 1.2, 1.0, 8) > .64), 2))
    barn(T, art)


def barn(T, art):
    """The barn: a front of old boards on squared logs, a tin roof whose far slope is not seen, one side falling away to the right."""
    e, r = EAVE[art], RIDGE[art]
    left, corner, peak = FRONT[art]
    slope = (e - r) / (peak - left + .5)
    rake = r + np.abs(XX - peak) * slope                                      # the edge of the front gable
    front = (XX >= left) & (XX <= corner) & (YY >= rake) & (YY <= SILL)
    side = (XX > corner) & (YY >= e) & (YY <= SILL - (XX - corner) * .3)
    course = (YY - e) % 4
    T.put(front, 'nc_barnboard', 3.4)
    logs = front & (YY > e)
    T.put(logs, 'nc_barnboard', whole(3.4 - .5 * (vn(XX / 6.0, np.floor((YY - e) / 4) * 3.1, 1.0, 4) > .55), 2))
    T.put(logs & (course == 0), 'nc_barnboard', whole(4.4 - .5 * (vn(XX / 4.0, YY * 1.7, 1.0, 9) > .5), 2))      # clay between the logs
    T.put(front & (YY <= e) & (XX % 4 == 3), 'nc_barnboard', 2.6)             # upright boards in the gable
    T.put(side, 'nc_barnboard', 1.8)
    T.put(side & (course == 0), 'nc_barnboard', 2.4)
    T.put(front & (YY == SILL), 'nc_barewoods', whole(2.6 + 1.0 * vn(XX / 2.2, 0 * XX, 1.0, 12), 2))
    roof = (XX > peak) & (YY <= e) & (YY >= r) & (YY < rake)                     # the near slope of tin
    T.put(roof, 'nc_tinshade', whole(4.0 - .5 * ((XX - (YY - r) / slope) % 4 < 1), 2))
    T.put((np.abs(YY - np.round(rake)) < .6) & (XX >= left - 1) & (XX <= corner + 1), 'nc_tinshade', 6.0)
    T.put((XX > corner) & (YY == e), 'nc_tinshade', 2.0)
    x, y = LAMP[art]
    # the board: grey planks, nailed up
    u, v = int(RING[art][0] - 4.5), int(RING[art][1])
    T.put(box(u, v - 5, u + 9, v), 'nc_viaduct', 5.0)
    T.put(box(u, v - 5, u + 9, v - 5), 'nc_viaduct', 6.0)
    T.put(box(u, v - 2, u + 9, v - 2), 'nc_viaduct', 4.2)
    for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):
        T.dot(x + i, y + j, 'nc_bulbdusk', 9.4 if j else 8.8)
    T.dot(x, y - 1, 'nc_barnboard', 1.0)
    T.dot(x + 1, y - 1, 'nc_barnboard', 1.0)


NET = {'hang': ('XxXxXx', '.XxXx.', '.xXxX.', '..Xx..'), 'in': ('XxXxXx', 'X....X', 'x....x', '.X..X.'), 'swing': ('XxXxXx', '..XxXx', '..xXxX', '...XxX')}


def hoop(T, art, front, how='hang'):
    """The ring: its far rim before the ball, its near rim and the short net after it."""
    x, y = int(RING[art][0] - 2.5), RING[art][1]
    if not front:
        T.put(box(x + 1, y - 1, x + 4, y - 1), 'nc_oldball', 1.6)
        return
    for j, row in enumerate(NET[how]):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(x + i, y + 1 + j, 'nc_cloth_white', 7.4 if ch == 'X' else 3.6)
    T.put(box(x, y, x + 5, y), 'nc_oldball', 3.4)


def glow(im, T, art):
    """The bulb's light on the wall round it: a soft stain that fades out before it has an edge."""
    x, y = LAMP[art]
    g = np.exp(-(((XX - x - .5) / 7.0) ** 2 + ((YY - y - 1.5) / 7.5) ** 2) * 1.1)
    on = np.isin(T.name, [T.index(n) for n in ('nc_barnboard', 'nc_tinshade', 'nc_viaduct')]) & (XX >= FRONT[art][0] - 1) & (XX <= FRONT[art][1] + 1)
    g = np.where(T.name == T.index('nc_viaduct'), g * .45, g)
    g = np.where(on, np.round(np.clip(g - .06, 0, 1) * 24) / 24, 0)[..., None]
    im += g * .55 * (np.array(rgb('#F6A848'), float) - im * .55)


# ---- hens and moths
HEN = {'peck': ['t.......', 'tbbbb...', 'tbbbbbc.', '.wwbbheh', '..l.l..y'],
       'look': ['....c..', 't..heh.', 'tb.hhhy', 'tbbbbb.', '.wwbb..', '..l.l..'],
       'shove': ['tt......', 'tbb.....', 'tbbbbc..', '.wbbheh.', '..wbbhh.', '..l.l...'],
       'hop': ['....c..', '.w.heh.', 'twwhhhy', 'tbwwbb.', '.bbbb..', '..l.l..']}


def hen(T, x, foot, how, d, coat, tone):
    C = dict(b=(coat, tone), t=(coat, tone - 2.0), w=(coat, tone - 1.0), h=(coat, tone + .6), e=('nc_hair', 0), c=('nc_cloth_red', 4.6), y=('nc_cloth_yellow', 4.6), l=('nc_cloth_yellow', 3.0))
    rows = [r.ljust(8, '.') for r in HEN[how]]
    T.sprite(rows, x - 3 if d > 0 else x - 4, foot, C, d < 0)


def moths(T, p, art):
    """Two or three pale moths, slow, in the bulb's light and out of the ball's way; never a blink."""
    x, y = LAMP[art]
    ways = ((-6.5, 11.5, 1.4, 1.6, 1, 0), (7.0, 1.0, 1.4, 2.0, -1, 9), (4.5, -5.0, 2.4, 1.2, 1, 20)) if art else ((-6.5, 9.0, 1.4, 1.8, 1, 0), (7.0, 1.0, 1.4, 2.0, -1, 3))
    for n, (u, v, a, b, s, k) in enumerate(ways):
        t = 2 * np.pi * (s * p + k) / 32
        i, j = near_px(x + .5 + u + a * np.cos(t)), near_px(y + v + b * np.sin(t))
        T.dot(i, j, 'nc_cloth_white', 7.6)
        T.dot(i + (1 if n else -1), j - (p // 4 + n) % 2, 'nc_cloth_white', 5.4)


# ---- what happens, pose by pose
COLUMN = {'grandfather': 9, 'girl': 23, 'boy': 36}
HANG = dict(near=(-1.5, 4.2), far=(-.9, 3.6))                                 # waiting: the arms hang, the near hand beside the thigh, the far one behind the body
FORWARD = dict(near=(4.0, 1.8), far=(3.8, 1.2))
CHEST = dict(near=(4.0, 1.4), far=(3.6, .8), held=(6.4, .5))
BROW = dict(near=(4.6, -1.5), far=(4.2, -2.2), held=(6.7, -4.0), dip=1)
UP = dict(near=(4.4, -2.0), far=(3.9, -2.8))
POSE = {'watch': HANG, 'wait': dict(near=(-1.5, 3.2), far=(-.9, 2.6)), 'ready': FORWARD, 'take': FORWARD, 'chest': CHEST, 'dip': dict(CHEST, dip=1), 'show': dict(near=(4.6, .2), far=(4.2, -.6), held=(6.2, -1.4)), 'brow': BROW,
        'throw': dict(UP, held=(6.6, -4.6), up=1, toes=((0, 1), (0, 1))), 'after': dict(near=(4.6, -.6), far=(3.4, -3.2)), 'give': dict(near=(4.0, 1.6), far=(3.8, 1.0), held=(6.4, .6)),
        'stoop': dict(dip=2, lean=2, near=(3.3, 2.8), far=(3.0, 2.8), held=(5.6, 2.6), legs=((-1.6, 0), (1.2, 0))),
        'cheer': dict(near=(-2.9, 3.4), far=(3.6, -3.0), face='laugh'), 'hop': dict(near=(-2.9, 3.4), far=(3.6, -3.0), face='laugh', up=1, toes=((0, 1), (0, 1)))}
BIG = {'go': dict(near=(-2.7, 5.1), far=(-1.0, 4.9), legs=((-1.6, 0), (1.6, 0))), 'glance': dict(near=(-2.6, 5.2), far=(-1.0, 4.9), look=-1),
       'turned': dict(near=(-2.6, 5.2), far=(-1.0, 4.9)), 'reach': dict(near=(4.4, 4.0), far=(3.6, 3.2), lean=2),
       'dip': dict(near=(4.6, 2.2), far=(4.2, 1.8), held=(6.2, 1.2), dip=1), 'brow': dict(near=(5.8, -1.0), far=(5.4, -1.8), held=(7.6, -4.0)),
       'throw': dict(near=(5.8, -2.0), far=(5.0, -3.4), held=(7.4, -5.4), legs=((-2.0, -1), (1.2, 0)), toes=((0, 1), (1, 0))), 'after': dict(near=(5.7, -1.4), far=(5.0, -3.0)), 'glad': dict(near=(5.6, -2.2), far=(-1.0, 4.9), face='laugh')}
ACTS = {'grandfather': {0: ('go', -1), 1: ('glance', -1), 8: ('turned', 1), 17: ('reach', 1), 18: ('dip', 1), 19: ('brow', 1), 20: ('throw', 1), 21: ('after', 1), 23: ('turned', 1), 27: ('glad', 1), 30: ('go', -1)},
        'girl': {0: ('show', -1), 1: ('dip', 1), 2: ('brow', 1), 3: ('throw', 1), 4: ('after', 1), 6: ('watch', 1), 15: ('take', 1), 16: ('chest', 1), 17: ('give', -1), 18: ('watch', -1), 22: ('watch', 1), 26: ('hop', 1), 27: ('cheer', 1), 28: ('hop', 1), 29: ('watch', 1), 30: ('take', 1), 31: ('chest', 1)},
        'boy': {0: ('wait', -1), 2: ('wait', 1), 12: ('ready', 1), 13: ('stoop', 1), 14: ('chest', 1), 15: ('give', -1), 16: ('wait', -1), 22: ('wait', 1), 28: ('ready', 1), 29: ('chest', 1), 30: ('give', -1), 31: ('wait', -1)}}


def act(who, p):
    """How somebody stands at pose p, and which way."""
    how, d = at_pose(ACTS[who], p)
    return (BIG if who == 'grandfather' else POSE)[how], d


def in_hand(who, p):
    """Where the ball is in somebody's hands at pose p."""
    kw, d = act(who, p)
    S = SIZE[who]
    return COLUMN[who] + d * (kw.get('lean', 0) + kw['held'][0]), FOOT + S['hip'] - S['torso'] + 1 + kw.get('dip', 0) - kw.get('up', 0) + kw['held'][1]


def arc(a, b, t, high):
    """A throw from a to b at time t, 0 to 1, as high above the straight line as given."""
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - 4 * high * t * (1 - t)


def loose(art):
    """The ball on its own after each throw, pose by pose: off the rim and among the hens, along the yard; through the net and down to the boy."""
    x = RING[art][0]
    return {6: (x + 2.5, 34.4), 7: (x + 5.5, 33), 8: (x + 3.5, 46.5), 9: (52.5, 59.5), 10: (52.5, 59.5), 11: (52.5, 59.5), 12: (47.5, 59.5), 25: (x, 34.5), 26: (x, 39.5), 27: (x - 1.5, 46.5), 28: (46, 59.5)}


def flying(p, art):
    """Where the ball is when nobody holds it; None when somebody does."""
    if p in (4, 5):
        return arc(in_hand('girl', 3), loose(art)[6], {4: .27, 5: .63}[p], 8 if art else 5.5)
    if 21 <= p <= 24:
        return arc(in_hand('grandfather', 20), loose(art)[25], {21: .17, 22: .38, 23: .6, 24: .8}[p], 13 if art else 8.6)
    return loose(art).get(p)


# hens: column of the feet, row, how, which way
WHITE = {0: (59, 62, 'peck', 1), 4: (59, 62, 'look', 1), 6: (59, 62, 'peck', 1), 8: (59, 62, 'look', 1), 9: (59, 61, 'hop', 1), 10: (59, 62, 'look', -1), 11: (58, 62, 'shove', -1), 12: (56, 62, 'shove', -1), 13: (58, 62, 'look', -1), 14: (59, 62, 'look', -1), 16: (59, 62, 'look', 1), 19: (59, 62, 'peck', 1), 24: (59, 62, 'look', 1), 26: (59, 62, 'peck', 1)}
RUST = {0: (50, 56, 'look', -1), 3: (50, 56, 'peck', -1), 8: (50, 56, 'look', 1), 9: (47, 54, 'hop', 1), 10: (47, 56, 'look', 1), 14: (50, 56, 'look', 1), 18: (50, 56, 'look', -1), 21: (50, 56, 'peck', -1), 26: (50, 56, 'look', -1)}


def scene(p, art):
    p %= BEATS
    T = still(art).copy()
    im = np.zeros((N, N, 3))
    b = flying(p, art)
    hoop(T, art, False)
    if b and p in (25, 26):
        ball(T, *b, p)
    hoop(T, art, True, {26: 'in', 27: 'swing'}.get(p, 'hang'))
    moths(T, p, art)
    x, y, how, d = at_pose(RUST, p)
    hen(T, x, y, how, d, 'nc_cloth_rust', 4.0)
    for who, x in COLUMN.items():
        L = Tones()
        kw, d = act(who, p)
        T.lift(box(x - 3, FOOT + 1, x + 3, FOOT + 1), -1.0)
        person(L, who, **kw)
        place(T, L, x, FOOT, d)
    if b and p not in (25, 26):
        ball(T, *b, p)
    x, y, how, d = at_pose(WHITE, p)
    hen(T, x, y, how, d, 'nc_cloth_white', 7.0)
    T.lay(im)
    glow(im, T, art)
    return im


_STILL = {}


def still(art):
    if art not in _STILL:
        _STILL[art] = Tones()
        backdrop(_STILL[art], art)
    return _STILL[art]


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'one more shot')


if __name__ == '__main__':
    skies = {'the high sky': [(y, pk.shade('nc_barndusk', s)) for y, s in ((0, 0), (12, .6), (25, 1.6))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=skies)
    pk.finish(problems, code)
