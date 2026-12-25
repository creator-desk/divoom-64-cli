"""
boxing-gym-dawn: first training of the day at an open-air boxing gym in Thailand; two fighters kick pads in turn, the trainer counts, a fan turns, and a small child at the edge of the ring copies every kick one beat late; in the Thailand series, held for 15 April 2029, on a 64x64 LED panel.

The picture. The dark underside of a tin roof with its wavy eave, and below it a rose sky with the sun just over hazy trees and palms. A low ring with a slate blue canvas, a padded corner post and two level red ropes along its far side. On the left a woman with a black plait, violet vest and yellow shorts and a man with short black hair, pale lilac vest and blue shorts face each other; both are grown up. Each has a kick pad on the near forearm and a glove on the other hand, which guards the chin in a kick. Beside them the trainer, grey-haired, in a white vest, one fist raised to count; his own pad leans against the corner post. On the floor right of the ring the child in a green shirt and knee-length shorts, and above it a caged fan on a post of the roof.

The story (48 frames at 200 ms, on a three-frame beat, 32 poses). He kicks, her pad gives by a pixel; she kicks, his pad gives; the trainer's fist beats the count with a nod. The child copies each kick one beat late, wobbling. The third one carries it once round itself and it sits down on the floor, laughing. All three look over. The trainer takes his pad from the post, kneels at the edge of the ring and holds it out low. The child gets up, takes aim, takes its time and kicks: the smallest thump of the morning. And the grown man reels three pixels back, one foot in the air, arms out, eyes wide, as if struck by a truck, and then grins; it is his joke, and the fighters laugh.

How the loop closes. The trainer straightens, puts his pad back against the post and turns to the pair, the pads go up again, the child stands ready at the edge, and the next beat is hers. Nothing is lost or swapped.

The face. Clock and date stand on the shaded tin, with the light text pair; nothing moves above row 28 between columns 10 and 54. People, ring and fan are the same on both versions; the art has less roof, more sky, a second palm and the floor before the ring.

Courtesy. Every kick ends on the lower half of a pad held at the ribs; no foot comes near a head or points at one.

Facts, each from a page that was read. The stadium guide of Rajadamnern: rings of 4.9 to 6.1 m a side, training rings a little larger or smaller, four ropes at 45, 76, 107 and 137 cm, padded posts; Thai pads are thick curved pads strapped to the forearms. Martial Art Shop and Fightwear Shop, product pages: such pads measure 38 by 20 by 10 and 41 by 20 by 6 cm. Evolve University: the pads are held upright with the elbows tight at the body, and one braces as the kick lands. Breaking Muscle: the standing foot turns on its ball, its knee slightly bent, the hip rolls over, the shin lands just above the foot, the hand on the kicking side whips down and the other stays up near the chin. The Planet D on a gym in the south: an open-air building with a hot tin roof, a run at seven in the morning. The page of the Santai gym: morning training from seven to nine, with a run, skipping, bag work and pad work.

Sizes. A grown-up is 20 px for about 1.7 m, so close to 12 px to the metre; the child is 14 px, a little under 1.2 m. A pad of 40 by 20 by 10 cm would be 5 by 2 px seen from the side and is 5 by 4 here. The fan is 10 px, 85 cm across the cage, a large fan; no page read gives a size for it.

Where it departs from them. The ring is cut open: its near side and its right side are left out, and its platform is a hand high, a training ring. Two ropes instead of four, both lower than life, so that none passes a face or a neck. In real pad work one person holds two pads for the other; here each has one, so that they can kick in turn. The sun is only just rising, earlier than the start at seven that was read of. Colours are our own, and nobody here is a real person, team or gym.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'boxing-gym-dawn'
FRAMES, SPEED = 48, 200
META = {"title": "First Round", "category": "creative",
        "description": "Sunrise at an open-air boxing gym in Thailand. Under the tin roof two fighters kick pads in a steady beat, the trainer counts, the fan turns. At the edge of the ring a small child copies every kick one beat late, spins right round and sits down. So the trainer kneels and holds a pad down low. The child takes its time, kicks: the tiniest thump of the morning, and the big man reels back as if hit by a truck. "
                       "#thailand #muaythai #sunrise #morning #pixelart"}
# the series' text pair for this light
TEXT_LIGHT = ('#FFF8EA', '#FFDD98')

pk.register_ramps({
    # ---- new in this series
    'th_saltwhite': pk.make_ramp(['#565A8A', '#8A86AC', '#BCB0C6', '#E8D4D2', '#FCEEDE', '#FFFFFA']),
    'th_elephanthide': pk.make_ramp(['#1C1A32', '#3C384E', '#665E6C', '#98888A', '#CCB4A4', '#F6E4CA']),
    'th_tinshade': pk.make_ramp(['#142430', '#2E4650', '#587276', '#92A498', '#D2D4B4', '#FBF8E0']),
    'th_roseroof': pk.make_ramp(['#343A64', '#6C5C88', '#B07E9A', '#EAA69C', '#FFD6AE', '#FFF6DA']),
    'th_gymcanvas': pk.make_ramp(['#18243E', '#344A68', '#60799A', '#96AABA', '#CCD6D2', '#F8F8EC']),
    'th_padleather': pk.make_ramp(['#240E1C', '#561E28', '#963832', '#CC6A48', '#F2AC7C', '#FFE8CA']),
    'th_skintan': pk.make_ramp(['#301A2A', '#663C34', '#A46A42', '#D29A66', '#F0C898', '#FFEBCE']),
    'th_skinbrown': pk.make_ramp(['#26121F', '#54302C', '#8A5436', '#B87E52', '#E0B082', '#FCE4C2']),
    'th_skindark': pk.make_ramp(['#1A0E1C', '#3C2026', '#66402E', '#946442', '#C49870', '#F2D6B2']),
    'th_dawntrees': pk.make_ramp(['#26304A', '#445070', '#6C7490', '#9A90A2', '#D0ACA8', '#F6D6BE']),
    # ---- carried over through Nebraska's opener from earlier series, colours unchanged
    'th_paint_red': pk.make_ramp(['#340E2C', '#6E1A32', '#B02E34', '#DE523E', '#F6966E', '#FFDAB8']),
    'th_paint_yellow': pk.make_ramp(['#4A2C3A', '#92602E', '#D6982C', '#F8C648', '#FFE48C', '#FFF9D4']),
    'th_greens': pk.make_ramp(['#0C2428', '#1A4A30', '#388040', '#74B050', '#BCD880', '#F0F8CC']),
    'th_hair': pk.make_ramp(['#120E20', '#2C2030', '#54382C', '#865A3C', '#B8A08C', '#ECE6E0']),
    'th_denim': pk.make_ramp(['#161C3A', '#2A3A5E', '#465E86', '#728AA6', '#A6B6BE', '#E2E6DC']),
    'th_cloth_teal': pk.make_ramp(['#102C50', '#145C78', '#1E9298', '#50C4B6', '#A6E4CE', '#ECF8E8']),
    'th_cloth_white': pk.make_ramp(['#46467A', '#7E7CA8', '#B8ACC0', '#E8D2C8', '#FFEED2', '#FFFBEC']),
    'th_cloth_plum': pk.make_ramp(['#261442', '#4E2A6A', '#7C4890', '#AC7EB6', '#DAB8D6', '#F8ECEE']),
    'th_rinkblue': pk.make_ramp(['#10265C', '#1C4890', '#2E70C0', '#649EDA', '#A8CCEC', '#E8F4FA']),
})
# drawn in quarter steps
FINE = ('th_roseroof',)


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


# ---- the plan. Everything but the roof stands DY rows higher on the art version, where the roof is only a strip and the floor before the ring is seen
DY = {False: 0, True: -4}
MAT, GROUND = 57, 60                                                          # the row the fighters' feet stand on, and the child's


def at_pose(table, p):
    """What a table of (first pose: state) says at pose p."""
    return table[max(q for q in table if q <= p)]


# ---- limbs: two bones of one length each, the joint found from both ends
ARM, LEG = 2.9, 4.2                                                           # each half of a grown-up's arm and leg, in pixels
SMALL_ARM, SMALL_LEG = 2.1, 2.35                                               # the same for the child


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


def stroke(a, b):
    """Pixels of a line one pixel wide from a to b."""
    n = int(np.ceil(max(abs(b[0] - a[0]), abs(b[1] - a[1])))) or 1
    return [(int(np.floor(a[0] + (b[0] - a[0]) * i / n + .5)), int(np.floor(a[1] + (b[1] - a[1]) * i / n + .5))) for i in range(n + 1)]


# ---- the people, each drawn facing right on a sheet of its own round column X0, its feet on row Y0, then set down either way round
X0, Y0 = 32, 40


def ink(ramp, skin, hair, top, legs, glove=None):
    """h hair, s skin, n nose, m mouth, M open mouth, e eye, d shut eye, i the white of a wide eye, w shirt, W lit, v shade, r shorts, R lit, H hem, g glove."""
    return dict(h=('th_hair', hair), s=(ramp, skin), n=(ramp, skin), m=(ramp, skin - .7), M=(ramp, skin - 1.6), e=('th_hair', 0), d=(ramp, skin - 2.0), i=('th_cloth_white', 8.0),
                w=top, W=(top[0], top[1] + 1.0), v=(top[0], top[1] - 1.4), r=legs, R=(legs[0], legs[1] + 1.0), H=(legs[0], legs[1] - 1.8), g=glove)


WHO = {'she': ink('th_skinbrown', 5.0, .8, ('th_cloth_plum', 5.0), ('th_paint_yellow', 5.8), ('th_cloth_teal', 5.0)),
       'he': ink('th_skintan', 5.6, .5, ('th_saltwhite', 4.0), ('th_rinkblue', 4.0), ('th_cloth_teal', 5.0)),
       'trainer': ink('th_skindark', 5.0, 8.0, ('th_cloth_white', 8.4), ('th_denim', 2.0)),
       'child': ink('th_skinbrown', 5.8, .6, ('th_greens', 5.4), ('th_denim', 3.0))}
HEAD = {'she': ['.hhhh.', 'hhhhh.', 'hhsss.', 'hsses.', 'hssssn', 'hsmms.', 'hssss.'],
        'he': ['.hhhh.', 'hhhhhh', 'hhhss.', 'hsses.', 'hssssn', '.smms.', '.ssss.'],
        'trainer': ['.hhhh.', 'hhhhh.', 'hhsss.', 'hsses.', 'hssssn', '.smms.', '.ssss.'],
        'child': ['.hhhh.', 'hhhhh.', 'hhsss.', 'hsses.', 'hsssn.', '.smms.']}


def mood(rows, how):
    """The same head with another face. laugh: the eye shut, the mouth open; wide: the eye wide open, a grin."""
    if how == 'laugh':
        return [w.replace('ses', 'sds').replace('mm', 'MM') for w in rows]
    if how == 'wide':
        return [w.replace('ses', 'sei').replace('mm', 'MM') for w in rows]
    return rows


LEATHER = dict(c=('th_cloth_white', 7.0), C=('th_cloth_white', 8.6), p=('th_padleather', 1.6), P=('th_padleather', 3.0))

PAD = ['pPC.', 'pPCc', 'pPCc', 'ppCc', 'ppC.']
STRAPS = ['.pP', 'pPp', 'pPp', 'pPp', '.pp']                                    # the same pad from its strap side
LEANING = ['.PC', 'pPC', 'pPC', 'pPC', 'pp.']                                   # and stood against the post


def pad(T, x, y, back):
    """A kick pad on a forearm, its middle at x, y: a thick cushion four by five, pale where the kick lands; back: swung behind the body, only its dark strap side seen."""
    T.sprite(STRAPS if back else PAD, round(x - 1.5), round(y) + 2, LEATHER)


def limb(T, C, a, c, bone, side, far=0.0, sleeve=False):
    """An arm from shoulder a to hand c, bare or with a short sleeve."""
    b = joint(a, c, bone, side)
    for q in stroke(a, b) + stroke(b, c):
        T.dot(*q, C['s'][0], C['s'][1] + (.9 if not far else -far))
    for q in stroke(a, b)[:-1] if sleeve else ():
        T.dot(*q, *C['v' if far else 'W'])


def fist(T, C, c, far=0, open_=False):
    """A bare hand at c, two by two; open_: a finger more."""
    x, y = (int(np.floor(v + .5)) for v in c)
    for i, j in ((0, 0), (0, -1), (1, 0), (1, -1)) + (((0, -2),) if open_ else ()):
        T.dot(x + i, y + j, C['s'][0], C['s'][1] - far)


def glove(T, C, c):
    """A round glove, three by three, standing on the wrist c."""
    x, y = (int(np.floor(v + .5)) for v in c)
    T.sprite(['gg.', 'ggg', 'ggd'], x, y - 1, dict(g=C['g'], d=(C['g'][0], C['g'][1] - 1.4)))


def leg(T, C, a, c, side, bone=LEG, far=0.0, air=False, long=False, thick=.8, shorts=1.35, hem=.55):
    """A leg from hip a to ankle c: wide shorts to above the knee with a dark hem, bare shin, a foot with heel and toes. air: the foot of a kick, stretched along the shin, or toes up where a grown-up's lands; long: trousers."""
    b, shorts = joint(a, c, bone, side), shorts - .25 * (air and bone == LEG)
    skin, cloth = (C['s'][0], C['s'][1] - far), (C['r'][0], C['r'][1] - far)
    T.put(bar(b, c, thick + .2 * air), *(cloth if long else skin))
    T.put(bar(a, b, thick + .2), *(cloth if long else skin))
    x, y = (int(np.floor(v + .5)) for v in c)
    for i, j in ((0, 1), (1, 0), (1, -1), (2, -1)) if air and bone == LEG and not long and c[1] < a[1] else ((0, 1), (1, 0), (1, 1), (2, 0)) if air else ((-1, 1), (0, 1), (1, 1)) + (((2, 1),) if bone == LEG else ()):
        T.dot(x + i, y + j, *skin)
    if not long and bone == LEG and not air:                                  # one short leg of cloth, three across, its hem level
        top, foot = int(round(a[1])), int(round(a[1])) + 3
        for y in range(top, foot + 1):
            u = int(np.floor(a[0] + min(2, (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1])) + .5))
            for i in (-1, 0, 1):
                slit = far and i < 0 and y >= foot - 1                        # the shade between the two legs of the shorts
                T.dot(u + i, y, *((C['H'][0], C['H'][1] - far - 1.4 * bool(slit)) if y == foot or slit else cloth))
    elif not long:
        h, k = (((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)) for t in (hem, hem + .25))
        T.put(bar(h, k, shorts), C['H'][0], C['H'][1] - far)
        T.put(bar(a, h, shorts), *cloth)


def grown(T, who, hip=(0, -8), lean=0, back=(-2, -1), front=(2, -1), kick=None, near=(4.6, -11), far=None, face='', turn=0, nod=0, knees=(-1, -1), elbows=(1, 1), held=True, open_=False):
    """One grown-up facing right on the sheet T. hip: the hip joint; lean: how far the shoulders are ahead of it; back, front: the ankles; kick: the ankle of the kicking leg instead of the back one;
    near, far: where the two hands are, the near one in the pad if it is held; no far one: it is behind the pad; turn: the head looks over the shoulder."""
    C = WHO[who]
    P = lambda q: (X0 + q[0], Y0 + q[1])
    (hx, hy), long = hip, who == 'trainer'
    top = hy - 4                                                              # the row of the shoulders
    sx = hx + lean
    limb(T, C, P((sx if far and far[0] < sx else sx + 2, top + .6)), P(far or near), ARM, elbows[1], far=.6)
    if long:
        fist(T, C, P(far), .6, open_)
    elif far:
        glove(T, C, P(far))
    leg(T, C, P((hx + .6, hy)), P(front), knees[0], far=.9 if kick is None else 0, long=long, air=front[1] < -1)
    if kick is None:
        leg(T, C, P((hx - .6, hy)), P(back), knees[1], long=long)
    for j, row in enumerate(['swwws', 'vwwWw', 'vwwWw', 'vwwWw']):
        T.sprite([row], X0 + hx - 2 + int(round(lean * (4 - j) / 4)), Y0 + top + j, C)
    T.sprite(['rrrrR'], X0 + hx - 2, Y0 + hy, C)
    if kick is not None:
        leg(T, C, P((hx + .6, hy)), P(kick), knees[1], air=True, long=long)
    T.sprite(mood(HEAD[who], face), X0 + sx - 2, Y0 + top - 1 + nod, C, turn)
    if who == 'she':
        for w in range(-3, 4):                                                # a plait down the back
            T.dot(X0 + sx - 3 - (w > 1), Y0 + top + w + nod, 'th_hair', 2.6 if w % 2 else .8)
    limb(T, C, P((sx - (near[0] < 0) + (lean < -1 and kick is None), top + .8)), P(near), ARM, elbows[0])
    if held:
        pad(T, *P(near), near[0] < sx)
    else:
        fist(T, C, P(near), -.4)


# what a fighter does: guard, hold the pad out, take the kick, look over, laugh; load, knee, hit: the kick, the glove up before the chin
APART = dict(front=(3, -1), back=(-3, -1))
STAND = dict(guard=APART, hold=dict(APART, near=(5.2, -11)), give=dict(APART, near=(4.2, -11), lean=-1),
             load=dict(near=(5.2, -10), lean=1, hip=(0, -7), front=(3, -1), back=(-4, -1)),
             knee=dict(near=(-3.4, -8.4), lean=-1, hip=(1, -8), front=(1, -1), kick=(4.6, -4), far=(6.2, -12.2), elbows=(-1, 1)),
             hit=dict(near=(-4.6, -8.4), lean=-2, hip=(1, -8), front=(1, -1), kick=(9.0, -9), far=(5.2, -12.2), elbows=(-1, 1)),
             push=dict(near=(-4.6, -8.4), lean=-2, hip=(1, -8), front=(1, -1), kick=(9.8, -9), far=(5.2, -12.2), elbows=(-1, 1)),
             look=APART, laugh=dict(APART, face='laugh'), over=dict(APART, turn=1), glad=dict(APART, turn=1, face='laugh'))
# what the trainer does: count (the free hand up), beat (down, with a nod), turned; take the pad from the post or put it back; kneel with it down low, take the smallest of kicks; stagger and reel
SIDE = dict(near=(-2.8, -5.8), held=False)                                    # the free arm hangs beside the thigh
COACH = dict(count=dict(SIDE, far=(5.6, -15.2), elbows=(-1, 1)), beat=dict(SIDE, far=(6, -14), nod=1, elbows=(-1, 1)), turned=dict(SIDE, far=(4.8, -9.6), elbows=(-1, 1)),
             take=dict(lean=2, near=(4.2, -7), far=(6.6, -12), held=False), low=dict(hip=(-1, -6), lean=3, near=(5, -4.4), far=(6.2, -7.8), front=(3, -1), back=(-5, -1)),
             wide=dict(hip=(-1, -6), lean=2, near=(3.9, -4.4), far=(5.2, -7.8), front=(3, -1), back=(-5, -1), face='wide'),
             stagger=dict(lean=-2, near=(4.6, -11), far=(-6, -13), front=(5, -2), back=(-2, -1), face='wide', elbows=(1, -1), open_=True),
             reel=dict(lean=-3, near=(3.6, -11.4), far=(-8, -12.6), front=(6, -4), back=(-3, -1), face='wide', elbows=(1, -1), open_=True),
             steady=dict(lean=-1, near=(4.6, -11), far=(-5.4, -9), front=(3, -1), back=(-2, -1), face='laugh', elbows=(1, -1), open_=True))
FRONT = ['.hhhh.', 'hhhhhh', 'hssssh', 'sesses', 'ssssss', '.smms.']
BEHIND = ['.hhhh.', 'hhhhhh', 'hhhhhh', 'hhhhhh', 'hhhhhh', '.hhhh.']


def child(T, hip=(0, -5), lean=0, back=(-1, -1), front=(1, -1), kick=None, near=(1.6, -5), far=(3.6, -6), face='', view='side', knees=(-1, -1), elbows=(-1, 1)):
    """The child, facing right on the sheet T; view: side, front or back, as it spins."""
    C = WHO['child']
    P = lambda q: (X0 + q[0], Y0 + q[1])
    hx, hy = hip
    top, sx = hy - 2, hx + lean
    head = dict(side=HEAD['child'], front=FRONT, back=BEHIND)[view]
    kw = dict(bone=SMALL_LEG, thick=.6, shorts=1.0, hem=.6)
    limb(T, C, P((sx + 1, top + .5)), P(far), SMALL_ARM, elbows[1], far=.9, sleeve=True)
    leg(T, C, P((hx + .5, hy)), P(front), knees[0], far=.9 if kick is None else 0, **kw)
    if kick is None:
        leg(T, C, P((hx - .5, hy)), P(back), knees[1], **kw)
    for j, row in enumerate(['wwwW', 'vwwW']):
        T.sprite([row], X0 + hx - 1 + int(round(lean * (2 - j) / 2)), Y0 + top + j, C)
    if kick is not None:
        leg(T, C, P((hx + .5, hy)), P(kick), knees[1], air=True, **kw)
    T.sprite(['vwwW'], X0 + hx - 1, Y0 + hy, C)
    T.sprite(mood(head, face), X0 + sx - 2, Y0 + top - 1, C)
    limb(T, C, P((sx, top + .7)), P(near), SMALL_ARM, elbows[0], sleeve=True)
    T.dot(*P(near), *C['s'])


KID = dict(ready=dict(near=(2.8, -6.2), far=(3.9, -6.4), elbows=(1, 1)), aim=dict(lean=-1, near=(-3.6, -5.2), far=(3.6, -6.4), back=(-2, -1), front=(1, -1)), knee=dict(kick=(2.6, -2.8), near=(-3.4, -5.2), far=(4.4, -8)), out=dict(lean=-1, kick=(5, -5), near=(-3.8, -7), far=(4.0, -7.4), front=(0, -1)),
           back=dict(view='back', near=(-2.8, -6), far=(4.6, -6), front=(1, -1), back=(0, -1)), front=dict(view='front', near=(-2.8, -6), far=(4.6, -6), front=(1, -1), back=(-1, -1)),
           sit=dict(hip=(0, -1), near=(-2.6, -1), far=(3, -2), front=(4.6, -1), back=(4, -1), face='laugh'), cheer=dict(near=(-3.2, -8), far=(4.6, -8.2), face='laugh', elbows=(-1, 1)))


# ---- the gym
def rows(table):
    return whole(np.interp(YY, *zip(*table)), 4)


def roof(T, art):
    """The underside of the tin roof: soft ribs that run toward the light, two purlins, and the eave with its small waves."""
    foot = 11 if art else 26
    s = np.interp(YY, (0, foot * .5, foot), (.9, 1.2, 1.8))
    u = (XX - 31.5) / (1.0 + .55 * np.maximum(0, foot - YY) / foot)                        # the ribs draw together toward the eave
    s = s - .5 * ((u + 200) % 6 < 2)
    T.put(YY <= foot, 'th_tinshade', whole(s, 2))
    T.put(YY == foot - 1, 'th_tinshade', 1.0)
    T.put(box(0, 1, 63, 2) & (YY <= foot), 'th_tinshade', .5)
    T.put(YY == foot, 'th_tinshade', 3.0)
    T.put((YY == foot + 1) & (XX % 4 < 2), 'th_tinshade', 4.0)


PALM = ['..ff..ff.', '.ffgfff.f', 'ff.fgff..', 'f.fg.gff.', '..f...gf.', '.......f.']


def outside(T, art, dy):
    """The rose sky, a far line of trees in the haze, and the ground."""
    top = 11 if art else 26
    foot = 47 + dy
    T.put(YY > top, 'th_roseroof', rows(((top, 4.6), ((top + foot) / 2, 6.2), (foot - 4, 7.8), (foot, 8.2))))
    T.put((np.hypot(XX - 47, YY - foot + 8) <= 3.3) & (YY <= foot - 7), 'th_roseroof', 9.4)
    line = foot - 5 - 3.0 * vn(XX / 9.0, 0 * XX, 1.0, 15) - 1.0 * (vn(XX / 3.6, 0 * XX, 1.0, 6) > .5)
    T.put(YY >= line + 1, 'th_dawntrees', 5.2)
    line = foot - 2.5 - 2.6 * vn(XX / 6.0, 0 * XX, 1.0, 8) - 1.0 * (vn(XX / 3.1, 0 * XX, 1.0, 9) > .5)
    T.put(YY >= line + 1, 'th_dawntrees', 3.6)
    for x, y, d, s in ((15, 21, 1, 3.6), (31, 27, -1, 4.6)) if art else ((15, 30, 1, 3.6),):     # palms
        for i in range(foot - 5 - y):
            T.dot(x + d * round(1.6 * np.sin(i * .16)), y + 2 + i, 'th_dawntrees', s)
        T.sprite(PALM, x - 4, y + 4, dict(f=('th_dawntrees', s), g=('th_dawntrees', s - .8)), d < 0)


ROPES = (48, 51)


def ring(T, dy):
    """The low ring: canvas, its edge, a padded post in the far corner, two level ropes along the far side. The near side and the right one are left out."""
    edge = 45 + (YY - dy - 53) * .6                                           # the right edge of the canvas comes toward us
    T.put(YY >= 53 + dy, 'th_elephanthide', whole(3.6 - .6 * (vn(XX / 9.0, YY / 1.2, 1.0, 3) > .6), 2))
    T.put((YY >= 53 + dy) & (YY <= 58 + dy) & (XX <= edge), 'th_gymcanvas', whole(5.6 - .5 * (vn(XX / 7.0, YY / 1.4, 1.0, 2) > .62), 2))
    T.put((YY == 53 + dy) & (XX <= edge), 'th_gymcanvas', 6.6)
    T.put((YY >= 59 + dy) & (YY <= 61 + dy) & (XX <= edge), 'th_gymcanvas', 2.4)
    T.put((YY == 59 + dy) & (XX <= edge), 'th_gymcanvas', 3.6)
    for y in ROPES:
        T.put(box(0, y + dy, 43, y + dy), 'th_paint_red', 5.0)
    T.put(box(43, 42 + dy, 45, 53 + dy), 'th_gymcanvas', 2.6)
    T.put(box(43, 42 + dy, 43, 53 + dy), 'th_gymcanvas', 3.6)


def fan(T, p, x, y):
    """A round caged fan on its arm, three soft blades that turn by thirty degrees a pose."""
    d = np.hypot(XX - x, YY - y)
    T.put(d <= 4.9, 'th_tinshade', 3.4)
    T.put(d <= 4.0, 'th_tinshade', 4.6)
    a = np.degrees(np.arctan2(YY - y, XX - x)) - 30 * p + 10
    T.put((d <= 3.8) & ((a % 120) < 52), 'th_tinshade', 6.8)
    T.put(d <= .9, 'th_tinshade', 2.6)


def place(B, L, cx, foot, d):
    """Set a sheet down: its middle column on cx, its foot row on foot, facing right (d 1) or left (-1)."""
    for y, x in zip(*np.nonzero(L.name >= 0)):
        u, w = cx + d * (x - X0), foot + y - Y0
        if 0 <= u < N and 0 <= w < N:
            B.dot(u, w, L.names[L.name[y, x]], L.step[y, x])


# ---- who does what, pose by pose
SHE = {0: 'hold', 1: 'give', 2: 'hold', 3: 'knee', 4: 'hit', 5: 'push', 6: 'knee', 7: 'guard', 11: 'look', 23: 'laugh', 26: 'load', 27: 'knee', 28: 'hit', 29: 'push', 30: 'knee', 31: 'hold'}
HE = {0: 'hit', 1: 'push', 2: 'knee', 3: 'hold', 5: 'give', 6: 'hold', 7: 'guard', 10: 'over', 22: 'glad', 25: 'hold', 29: 'give', 30: 'load', 31: 'knee'}
COUNT = {0: ('beat', 38, -1), 2: ('count', 38, -1), 4: ('beat', 38, -1), 6: ('count', 38, -1), 9: ('turned', 38, 1), 13: ('take', 39, 1), 14: ('low', 40, 1), 21: ('wide', 40, 1), 22: ('stagger', 38, 1),
         23: ('reel', 37, 1), 25: ('steady', 38, 1), 26: ('take', 39, 1), 27: ('turned', 38, 1), 28: ('beat', 38, -1), 30: ('count', 38, -1)}
TOT = {0: ('out', 55, -1), 1: ('ready', 55, -1), 2: ('knee', 55, -1), 3: ('out', 55, -1), 5: ('ready', 55, -1), 6: ('knee', 55, -1), 7: ('out', 55, -1), 8: ('back', 55, 1), 9: ('front', 56, 1), 10: ('ready', 56, -1), 11: ('sit', 56, -1), 16: ('ready', 55, -1), 17: ('ready', 54, -1),
       18: ('aim', 54, -1), 20: ('knee', 54, -1), 21: ('out', 53, -1), 22: ('ready', 54, -1), 23: ('cheer', 54, -1), 27: ('ready', 55, -1), 30: ('knee', 55, -1), 31: ('out', 55, -1)}


def scene(p, art):
    p %= BEATS
    im = np.zeros((N, N, 3))
    dy = DY[art]
    T = Tones()
    outside(T, art, dy)
    ring(T, dy)
    roof(T, art)
    T.put(box(62, 28 + dy if not art else 12, 63, 58 + dy), 'th_tinshade', 1.4)                 # a post of the roof, and the fan on it
    fan(T, p, 57.5, 34.5 + dy)
    for who, table, x, d in (('she', SHE, 6, 1), ('he', HE, 23, -1)):
        L = Tones()
        grown(L, who, **STAND[at_pose(table, p)])
        place(T, L, x, MAT + dy, d)
    how, x, d = at_pose(COUNT, p)
    if not COACH[how].get('held', True):                                      # his pad waits against the post
        T.sprite(LEANING, 43, 54 + dy, LEATHER)
    L = Tones()
    grown(L, 'trainer', **COACH[how])
    place(T, L, x, MAT + dy, d)
    how, x, d = at_pose(TOT, p)
    L = Tones()
    child(L, **KID[how])
    place(T, L, x, GROUND + dy, d)
    T.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(scene(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'tin roof')


if __name__ == '__main__':
    walls = {'the shade under the tin roof': [(0, pk.shade('th_tinshade', .9)), (13, pk.shade('th_tinshade', 1.2)), (25, pk.shade('th_tinshade', 1.8))]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT_LIGHT, skies=walls)
    pk.finish(problems, code)
