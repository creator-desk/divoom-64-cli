"""rooftop-hero: a caped hero of our own leaps from roof to roof at sunrise, on a 64x64 LED panel.

The picture. Two near rooftops with a narrow lane between them, seen from a little above the parapets. On the right one stand a pigeon loft and a bent air duct, with a wooden water tank on its stilts just behind; on the left one the stair hut
with its small lamp and two pots of greenery, and behind it a taller house with washing on its roof. Behind are three depths of a skyline of our own in violet, rose and peach, and the sun half up at its foot. Down in the lane's blue shade a small
car stands in the street, and a neighbour on a balcony has come out with a cup.

The hero is nobody's but ours: a woman of about forty with brown skin and dark curls tied back, in a plain marigold top and boots, dark teal leggings and gloves, and a short teal cape with a pale mint lining, cut longer on one side. No mask, no
belt, no letter and no sign on the chest. She is 1.75 m: 22 px from sole to crown at 12.6 px a metre, and 20 px from toe to toe in the leap, with 14 px of cape behind her. The gap is 27 px, 2.1 m. The neighbour is twice as far from us as she is
(8 px show above the balcony's edge) and so is the tank; the stair hut stands at the back of its roof, where its door of 17 px is 2 m.

The story, once a loop (48 frames at 200 ms, 32 poses on a beat of three frames). She runs in from the right, pushes off at the parapet and floats across the gap, one knee up, the cape snapping through a new shape in every pose; she lands in a soft
crouch on both feet with an open hand down, gets up and runs on out of the picture. The pigeons go up as she comes; the neighbour looks up and lifts the cup. Then the roof is quiet, the pigeons come back one by one, the light that had grown a little
settles, and she comes in again. The view stands still and she crosses it from edge to edge, so the loop closes by construction; a panel travelling with her would move every roof at once, several times the flash limit. The film starts in mid-leap
(FIRST). She moves on two frames of each three and the pigeons on the third, so the two never add up.

The face. The same roofs four rows lower, below the plain dawn sky that holds the clock and the date in one dark pair (TEXT). The tank and the washing stand in the side columns; nothing at x 10-54 above row 28 changes.

Everything is laid out with her running to the right; film() turns the finished frames over, so that she leaps toward the left, ahead of the sun."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'rooftop-hero'
FRAMES, SPEED = 48, 200
FIRST = 12                            # the story's frame that the film starts on
META = {"title": "Rooftop Hero", "category": "creative",
        "description": "A caped hero leaps from rooftop to rooftop as the sun comes up behind the city, pigeons scatter, and a neighbour with a morning cup looks up. #superhero #movienight #pixelart"}
TEXT = ('#0C2440', '#48062E')

# Ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    'fm_hero_sky': pk.make_ramp(['#7C6CBC', '#AE88CC', '#DE9CC0', '#F8B4A4', '#FFD6A4', '#FFF4D8']),
    'fm_hero_haze': pk.make_ramp(['#5C4C98', '#8460A8', '#B478B0', '#DC94A8', '#F8B89C', '#FFDCAC']),
    'fm_hero_dusk': pk.make_ramp(['#141A4C', '#242C6C', '#3A428C', '#5A5CA8', '#8A80C0', '#C8B0D8']),
    'fm_hero_brick': pk.make_ramp(['#2A1848', '#4A2460', '#743670', '#A85478', '#E08C7C', '#FFD09C']),
    'fm_hero_wood': pk.make_ramp(['#2E1A40', '#543048', '#80484C', '#B06C50', '#E4A468', '#FFE0A4']),
    'fm_hero_teal': pk.make_ramp(['#062838', '#0A4450', '#0E6A70', '#2C9C94', '#84D4BC', '#E4FFE4']),
    'fm_hero_gold': pk.make_ramp(['#5C2838', '#9C4C28', '#DC8418', '#F8B024', '#FFD860', '#FFF8C8']),
    'fm_hero_skin': pk.make_ramp(['#24102C', '#4C2430', '#784030', '#A8623C', '#DC9860', '#FFD8A0']),
    'fm_hero_lamp': pk.make_ramp(['#242C6C', '#5C3C74', '#A85868', '#EC9850', '#FFD070', '#FFF8D0']),
    'fm_hero_leaf': pk.make_ramp(['#102C40', '#1C4C4C', '#34744C', '#64A050', '#A8CC68', '#F0F0A8']),
    'fm_hero_bird': pk.make_ramp(['#2A2454', '#443C70', '#6C6490', '#9C94B4', '#D0C4D0', '#FFF0E4']),
})
FINE = ('fm_hero_sky',)               # ramps laid in quarter steps; the others in half steps
SKY, HAZE, DUSK, BRICK, WOOD, TEAL, GOLD, SKIN, LAMP, LEAF, BIRD = (
    'fm_hero_' + n for n in ('sky', 'haze', 'dusk', 'brick', 'wood', 'teal', 'gold', 'skin', 'lamp', 'leaf', 'bird'))


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    return np.round(np.asarray(step) * per) / per


def near(v):
    return int(np.floor(v + 0.5))


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel, so that light can be laid on along each material's own ramp."""

    def __init__(self, other=None):
        self.step = other.step.copy() if other else np.full((N, N), -1.0)
        self.name = other.name.copy() if other else np.full((N, N), -1)
        self.names = other.names if other else []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def box(self, x0, y0, x1, y1, name, step):
        """Columns x0..x1 and rows y0..y1, ends included."""
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

    def dot(self, x, y, name, step):
        x, y = near(x), near(y)
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, foot - len(rows) + 1 + j, *legend[ch])

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the hero: angles set by hand for every pose, one set of bones, a hand-drawn head and a hand-drawn cape

# Bones in px at 12.6 px a metre: she is 1.75 m, 22 px from sole to crown when upright.
THIGH, SHIN, TRUNK, UPPER, FORE = 5.4, 5.3, 6.0, 3.5, 3.3
# Every pose: the trunk's lean; thigh, shin and foot of the near leg and of the far leg; upper arm and forearm, near and far. Degrees from straight down (the trunk: from straight up), forward is positive.
POSES = {
    'run1': dict(lean=14, near=(48, 8, 90), far=(-22, -72, 20), arm=(-50, 20), other=(40, 118), cape='stream'),
    'run2': dict(lean=12, near=(6, -24, 80), far=(34, -62, 30), arm=(-20, 45), other=(5, 85), cape='wave'),
    'run3': dict(lean=14, far=(48, 8, 90), near=(-22, -72, 20), other=(-50, 20), arm=(40, 118), cape='whip'),
    'run4': dict(lean=12, far=(6, -24, 80), near=(34, -62, 30), other=(-20, 45), arm=(5, 85), cape='stream'),
    'push': dict(lean=10, near=(-26, -38, 40), far=(86, 4, 70), arm=(60, 112), other=(-50, -20), cape='pull'),
    'rise': dict(lean=10, near=(-42, -62, 10), far=(94, 18, 70), arm=(80, 122), other=(-62, -40), cape='pull'),
    'float': dict(lean=8, near=(-48, -84, 0), far=(92, 34, 70), arm=(74, 104), other=(-78, -70), cape='full'),
    'glide': dict(lean=8, near=(-40, -82, 0), far=(84, 44, 80), arm=(80, 100), other=(-84, -96), cape='snap'),
    'fall': dict(lean=6, near=(-24, -64, 10), far=(66, 42, 84), arm=(96, 120), other=(-96, -122), cape='lift'),
    'reach': dict(lean=6, near=(0, -46, 30), far=(44, 24, 88), arm=(88, 120), other=(-92, -124), cape='lift'),
    'touch': dict(lean=22, near=(34, -30, 70), far=(60, -6, 90), arm=(58, 84), other=(-70, -60), cape='above'),
    'crouch': dict(lean=60, near=(74, -62, 64), far=(102, -8, 90), arm=(64, 16), other=(-60, -30), cape='fold'),
    'up': dict(lean=36, near=(-10, -50, 40), far=(74, -8, 90), arm=(-40, 10), other=(30, 90), cape='drape'),
}
# The cape: outline, then the lining where it turns over, then fold lines; px from the nape, right and up.
CAPES = {
    'stream': ([(1, 0), (-3, 1.2), (-7, 0.4), (-10.5, 1.6), (-13.5, 0.6), (-12.5, -2.0), (-9.5, -4.2), (-6, -4.4), (-2.4, -5.6)], [(-13.5, 0.6), (-12.5, -2.0), (-9.5, -4.2), (-10.4, -1.4)], [((-3, -1.4), (-9, -1.0))]),
    'wave': ([(1, 0), (-3, 0.2), (-6.5, 1.8), (-10, 1.4), (-13, -1.0), (-13.2, -3.6), (-9.5, -3.0), (-6, -3.6), (-2.4, -6.0)], [(-13, -1.0), (-13.2, -3.6), (-9.5, -3.0), (-10, -1.0)], [((-3, -2.2), (-8.6, -0.6))]),
    'whip': ([(1, 0), (-3, 0.6), (-6.5, -0.6), (-9.5, 0.4), (-12, 3.4), (-13.4, 1.0), (-11.6, -2.4), (-8, -4.6), (-2.4, -5.8)], [(-9.5, 0.4), (-12, 3.4), (-13.4, 1.0), (-11.6, -1.4)], [((-3, -2.0), (-8.6, -2.2))]),
    'pull': ([(1, 0), (-2.6, -0.4), (-6, -2.6), (-9.4, -5.4), (-12.4, -6.4), (-11.4, -9.2), (-8, -9.8), (-5, -8.6), (-2, -6.4)], [(-9.4, -5.4), (-12.4, -6.4), (-11.4, -9.2), (-9, -8.2)], [((-2.6, -2.8), (-8, -7.2))]),
    'full': ([(1, 0), (-3, 2.6), (-7, 3.8), (-11, 3.2), (-14.5, 4.2), (-14, 0.6), (-12.6, -2.6), (-9, -4.8), (-5, -5.0), (-2, -5.8)], [(-11, 3.2), (-14.5, 4.2), (-14, 0.6), (-12.6, -2.6), (-11.2, -0.4)], [((-2.6, -1.0), (-9.4, 1.0)), ((-3.4, -3.6), (-9.0, -2.4))]),
    'snap': ([(1, 0), (-3, 2.0), (-6.4, 2.2), (-9, 0.2), (-11.6, 0.6), (-14, 3.8), (-14.8, 1.0), (-13, -3.2), (-9, -4.6), (-5.4, -3.8), (-2, -5.6)], [(-11.6, 0.6), (-14, 3.8), (-14.8, 1.0), (-13, -3.2), (-12, -1.4)], [((-2.6, -1.2), (-9.6, -2.0))]),
    'crest': ([(1, 0), (-3, 1.4), (-6.5, 3.8), (-10, 3.2), (-13.4, 0.8), (-14.2, -2.4), (-11, -2.2), (-8, -4.2), (-5, -5.2), (-2, -5.8)], [(-13.4, 0.8), (-14.2, -2.4), (-11, -2.2), (-8, -4.2), (-9.6, -0.8)], [((-2.6, -1.2), (-8, 0.8))]),
    'lift': ([(1, 0), (-2.4, 3.4), (-5.4, 5.2), (-9, 5.4), (-11.6, 7.2), (-12.4, 4.0), (-11, 0.6), (-8, -1.4), (-5, -3.0), (-2, -4.6)], [(-9, 5.4), (-11.6, 7.2), (-12.4, 4.0), (-11, 0.6), (-10, 3.0)], [((-2.4, 0.2), (-8.6, 2.6))]),
    'above': ([(1, 0), (-1.4, 3.8), (-4, 6.2), (-7.4, 7.0), (-9.4, 8.2), (-10, 5.0), (-8.4, 1.8), (-6, -0.4), (-3, -3.4)], [(-7.4, 7.0), (-9.4, 8.2), (-10, 5.0), (-8.4, 1.8), (-7.8, 4.4)], [((-2.2, 0.8), (-6.4, 4.0))]),
    'fold': ([(1.4, 0.6), (-2, 1.4), (-5.6, 1.2), (-9, -0.6), (-11.4, -3.6), (-12.4, -7.0), (-9.8, -6.0), (-7.4, -4.6), (-3, -3.4)], [(-11.4, -3.6), (-12.4, -7.0), (-9.8, -6.0), (-9.6, -4.2)], [((-2, -0.8), (-8.4, -2.6))]),
    'drape': ([(1, 0), (-2.6, 0.2), (-5.6, -1.8), (-8.6, -5.0), (-11.6, -6.8), (-10.6, -9.2), (-7.4, -8.6), (-4.6, -7.6), (-2, -6.0)], [(-8.6, -5.0), (-11.6, -6.8), (-10.6, -9.2), (-8.6, -7.2)], [((-2.4, -2.2), (-7.2, -6.4))]),
}
# Her head, looking right: j the dark of the hair, k its curls, l the dawn on them; s z skin lit and shaded, e the eye, n the nose, m the corner of a smile.
HEADS = {
    'level': ['...kkl..', '.kjjjks.', 'kkjjsss.', 'jkjzses.', '.j.zsssn', '...zssm.'],
}
WEAR = dict(j=(SKIN, 0.2), k=(SKIN, 1.4), l=(SKIN, 4.4), s=(SKIN, 6.0), z=(SKIN, 4.2), e=(SKIN, 0.8), n=(SKIN, 7.4), m=(SKIN, 3.4))
PARTS = [(TEAL, 0.5), (TEAL, 1.5), (TEAL, 0.5), (TEAL, 2.0), (GOLD, 3.0), (GOLD, 5.6), (GOLD, 2.2), (GOLD, 4.2), (TEAL, 4.0), (TEAL, 5.5), (TEAL, 8.0), (TEAL, 2.5), (SKIN, 4.0), (SKIN, 5.6), (GOLD, 7.6)]
FAR_LEG, LEG, TOP, FAR_TOP, CAPE, LINING, FOLD, NECK, RIM = 0, 2, 4, 6, 8, 10, 11, 12, 14
FINER = 6
_GRID = (np.arange(N * FINER) + 0.5) / FINER - 0.5


def bone(p, deg, length):
    a = np.radians(deg)
    return p[0] + np.sin(a) * length, p[1] - np.cos(a) * length


def skeleton(pose):
    """The joints of a pose in px from the hips, right and up, and how far the lowest sole is below the hips."""
    J = POSES[pose]
    a = np.radians(J['lean'])
    neck = (np.sin(a) * TRUNK, np.cos(a) * TRUNK)
    out = {'neck': neck}
    for leg in ('near', 'far'):
        t, s, f = J[leg]
        knee = bone((0.3 if leg == 'near' else 0.0, 0), t, THIGH)
        heel = bone(knee, s, SHIN)
        out[leg] = (knee, heel, bone(heel, f, 1.9))
    for arm in ('arm', 'other'):
        u, f = J[arm]
        shoulder = (neck[0] + (-0.3 if arm == 'arm' else 0.3), neck[1] - 1.0)
        elbow = bone(shoulder, u, UPPER)
        out[arm] = (shoulder, elbow, bone(elbow, f, FORE))
    out['sole'] = min(min(out[leg][1][1], out[leg][2][1]) for leg in ('near', 'far')) - 0.9
    return out


def inside(poly, gx, gy):
    on = np.zeros(gx.shape, bool)
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        cut = (y0 > gy) != (y1 > gy)
        with np.errstate(divide='ignore', invalid='ignore'):
            on ^= cut & (gx < (x1 - x0) * (gy - y0) / (y1 - y0) + x0)
    return on


def hero(T, pose, x, y, sun=1, flap=None):
    """The hero with her hips at column x, row y. Every solid is split into a shaded and a lit side (the sun is low, ahead of her at first and behind her after), each pixel whole to what covers most of it."""
    J, S = POSES[pose], skeleton(pose)
    gx, gy = np.meshgrid(_GRID - x, y - _GRID)
    part = np.full(gx.shape, -1)

    def rod(a, b, ra, rb, kind, edge=0.1, two=True):
        (ax, ay), (bx, by) = a, b
        dx, dy = bx - ax, by - ay
        t = np.clip(((gx - ax) * dx + (gy - ay) * dy) / max(dx * dx + dy * dy, 1e-6), 0, 1)
        ox, oy, r = gx - ax - t * dx, gy - ay - t * dy, ra + (rb - ra) * t
        on = np.hypot(ox, oy) < r
        part[on] = (kind + (two & (ox * 0.75 * sun + oy * 0.65 > -edge * r)))[on]

    def leg(which, kind, boot):
        knee, heel, toe = S[which]
        rod((0.3 if which == 'near' else 0.0, 0.2), knee, 2.05, 1.55, kind)
        mid = (knee[0] * 0.55 + heel[0] * 0.45, knee[1] * 0.55 + heel[1] * 0.45)
        rod(knee, mid, 1.5, 1.3, kind)
        rod(mid, heel, 1.4, 1.0, boot)
        rod(heel, toe, 1.0, 0.75, boot)

    def arm(which, kind, glove):
        shoulder, elbow, hand = S[which]
        rod(shoulder, elbow, 1.35, 1.1, kind)
        rod(elbow, hand, 1.05, 0.95, glove)

    def cape():
        nx, ny = S['neck']
        nape = (nx - 0.6, ny - 0.2)
        shape, lining, folds = CAPES[flap or J['cape']]
        at = [(nape[0] + a, nape[1] + b) for a, b in shape]
        on = inside(at, gx, gy)
        part[on] = CAPE
        part[on & ~inside([(a, b - 1.0) for a, b in at], gx, gy)] = CAPE + 1
        part[on & inside([(nape[0] + a, nape[1] + b) for a, b in lining], gx, gy)] = LINING
        for (a, b), (c, d) in folds:
            rod((nape[0] + a, nape[1] + b), (nape[0] + c, nape[1] + d), 0.5, 0.5, FOLD, two=False)

    arm('other', FAR_TOP, FAR_LEG)
    leg('far', FAR_LEG, FAR_TOP)
    cape()
    leg('near', LEG, TOP)
    nx, ny = S['neck']
    rod((0.1, 0.6), (nx * 0.55, ny * 0.55), 1.75, 1.6, TOP)
    rod((nx * 0.55, ny * 0.55), (nx * 0.86, ny * 0.86), 1.7, 2.0, TOP)
    rod((nx, ny), (nx + 0.5, ny + 1.0), 1.0, 1.0, NECK)
    arm('arm', TOP, CAPE)
    count = np.stack([(part == i).reshape(N, FINER, N, FINER).sum((1, 3)) for i in range(len(PARTS))])
    full = count.sum(0) >= 0.5 * FINER ** 2
    best = count.argmax(0)
    for i, (name, step) in enumerate(PARTS):
        T.put(full & (best == i), name, step)
    hx, hy = J.get('head', (0, 0))
    T.sprite(HEADS['level'], near(x + nx - 2.6 + hx), near(y - ny - 0.6 - hy), WEAR)


# ---- the city

def ranks(T, blocks, base, name, step, lit=0.0):
    """One depth of the skyline: blocks (first column, last column, top row), all in one flat tone with the side toward the sun a little lighter."""
    for x0, x1, top in blocks:
        T.box(x0, top, x1, base, name, step)
        if lit and x1 - x0 > 1:
            T.box(x1 if (x0 + x1) / 2 < MID else x0, top, x1 if (x0 + x1) / 2 < MID else x0, base, name, step + lit)


MID = 33.0                            # the column of the lane's far end; the sun comes up just beside it


def sky(T, P):
    T.put(YY < N, SKY, whole(np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]), 4))
    for x0, x1, y, up in P['clouds']:
        T.put((YY == y) & (XX >= x0) & (XX <= x1), SKY, T.step[int(y), 0] + up)


def sun(T, P):
    """The sun half up behind the far roofs, its light spreading along the horizon on the sky's own ramp."""
    x, y, r = P['sun']
    glow = 2.6 * np.exp(-(((XX - x) / 17.0) ** 2 + ((YY - y) / 10.0) ** 2))
    on = T.name == T.index(SKY)
    T.put(on, SKY, np.minimum(T.step + glow, np.maximum(T.step, 9.0)))
    T.put(np.hypot(XX - x, YY - y) < r, SKY, 10)


def lane(T, P):
    """The gap: three buildings a side run back to the lane's far end, with the street far below in blue shade. u is 1 at the near corner and 0 at the carishing point."""
    a, b, h = P['gap'][0], P['gap'][1], P['horizon']
    far = P['far']
    foot = h + P['deep'] * far
    half = (b - a) / 2 * far
    T.put((np.abs(XX - MID) <= half + 1) & (YY >= h - 1), HAZE, 5.4 - 3.4 * np.clip((YY - h) / 12, 0, 1))
    for x, y in ((-3, 4), (0, 3), (2, 6), (-1, 7), (-4, 8)):
        T.dot(MID + x, h + y, HAZE, 1.6)
    T.put((np.abs(XX - MID) <= half + 8) & (YY >= foot), DUSK, 3.8)
    for side, name in ((-1, 'left'), (1, 'right')):
        edge = a if side < 0 else b
        u = np.where((XX - MID) * side > 0, np.abs(XX - MID) / abs(edge - MID), 0)
        for u0, u1, up, tone in P['rows'][name]:                          # far to near: where each begins and ends, its roof below the eye, its tone
            front = (u >= u1) & (YY >= h + up * u1)
            T.put(front, HAZE, 1.6 if u1 > 0.6 else 2.4)                   # the front it turns to us, seen over the nearer roof
            T.put(front & (YY == near(h + up * u1) + 3) & (XX % 5 < 2), HAZE, 0.6)
            T.put(front & (YY < h + up * u1 + 1), HAZE, 6.0)
            on = (u >= u0) & (u < u1) & (YY >= h + up * u)
            T.put(on, DUSK, tone)
            T.put(on & (YY < h + up * u + 1), BRICK, 5.4)
        for q, y, step in P['lit'][name]:
            T.dot(MID + side * q, y, LAMP, step)


def street(T, P):
    """The street far down: a worn middle line and a small pale car seen from above."""
    h = P['horizon'] + P['deep'] * P['far']
    for i, y in enumerate(range(near(h) + 1, N, 3)):
        T.dot(MID - 2, y, DUSK, 6.0)
    x, y = P['car']
    for j, up in enumerate((7.5, 1.0, 7.0, 7.0)):
        T.box(x, y + j, x + 1, y + j, HAZE, up)


def roof_top(T, P, name):
    """The near roof as we see it from a little above: a floor that runs back toward the carishing point."""
    a, b, h = P['gap'][0], P['gap'][1], P['horizon']
    edge, roof = (a, P['left']) if name == 'left' else (b, P['right'])
    side = -1 if name == 'left' else 1
    u = (YY - h) / (roof + 1 - h)
    on = (u >= 0.7) & (YY <= roof) & ((XX - MID) * side >= abs(edge - MID) * u - 0.5)
    T.put(on, BRICK, 3.6)


def block(T, x0, x1, roof, seed):
    """A near building: the lit top of its parapet, a cornice, brick and the tops of the windows below."""
    T.box(x0, roof, x1, roof, BRICK, 7.0)
    T.box(x0, roof + 1, x1, roof + 1, BRICK, 3.4)
    T.box(x0, roof + 2, x1, N, BRICK, 1.8)
    for y in range(roof + 3, N, 2):
        for x in range(int(x0), int(x1) + 1):
            if (x * 3 + y * 5 + seed) % 11 < 2 and x0 <= x:
                T.dot(x, y, BRICK, 2.4)


def tank(T, x, foot, w, h, legs):
    """A wooden water tank on braced legs: staves lit toward the sun, two hoops, a low cone for a roof; one slanting brace to a bay."""
    for i in range(w):
        u = i / (w - 1)
        T.box(x + i, foot - legs - h + 1, x + i, foot - legs, WOOD, [1.6, 2.2, 2.2, 3.0, 2.6, 3.4, 3.4, 4.2, 4.2, 5.4, 6.6][int(u * 10)])
    for r in (2, h - 3):
        T.box(x, foot - legs - h + 1 + r, x + w - 1, foot - legs - h + 1 + r, WOOD, 1.4)
    n = 4
    for j in range(n):
        half = (w / 2 + 0.5) * (j + 0.6) / n
        cx = x + (w - 1) / 2
        T.put((np.abs(XX - cx) <= half) & (YY == foot - legs - h - n + 1 + j), DUSK, 2.0)
        T.put((XX - cx <= half) & (XX - cx > half - 1.6) & (YY == foot - legs - h - n + 1 + j), WOOD, 6.0)
    T.box(x, foot - legs + 1, x + w - 1, foot - legs + 1, DUSK, 1.0)
    for lx in (x + 1, x + w - 2):
        T.box(lx, foot - legs + 2, lx, foot, DUSK, 1.6)
    for i in np.arange(0, w - 4, 0.5):
        T.dot(x + 2 + i, foot - 1 - i * (legs - 3) / (w - 5), DUSK, 2.4)


# The pigeon loft: a sloping roof r, pale boards m, two open holes k, a pigeon w at home in one, a landing board n, short legs l.
LOFT = ['.....rrrrrrrR', 'rrrrrrrrrrrrR', '.mmmmmmmmmmM.', '.mkkkmmkkkmM.', '.mkkkmmkwkmM.', '.mkkkmmwwkmM.', '.nnnnnnnnnnN.', '.mMmmMmmMmmM.', '..l.......l..']
BOARDS = dict(r=(DUSK, 2.4), R=(DUSK, 6.0), m=(WOOD, 5.6), M=(WOOD, 7.6), k=(WOOD, 0.6), w=(BIRD, 7.0), n=(TEAL, 5.0), N=(TEAL, 7.0), l=(DUSK, 1.0))
WASH = [(0, ['aaaa', 'aaaa', '.aa.', '.aa.'], dict(a=(BRICK, 8.0))), (6, ['bbb', 'bbb', 'bbb', 'bbb', 'bbb'], dict(b=(SKY, 9.6))), (11, ['cccc', 'c.cc', 'c..c', 'c..c'], dict(c=(TEAL, 5.6)))]


def washing(T, x0, x1, y, foot, few):
    """A clothes line on the roof behind: a plain post, a sagging line that runs off the panel and the wash hanging from it."""
    T.box(x0, y - 1, x0, foot, DUSK, 2.4)
    for x in range(x0, x1 + 1):
        T.dot(x, y + (1.4 * np.sin(np.pi * (x - x0) / (x1 - x0)) if x > x0 else 0), DUSK, 4.4)
    for dx, rows, legend in WASH[:few]:
        T.sprite(rows, x0 + 1 + dx, near(y + 1.4 * np.sin(np.pi * (dx + 2) / (x1 - x0))) + len(rows), legend)


def hut(T, x0, x1, foot, top):
    """The stair hut: a sloping roof, a wall lit on the side toward the sun, a rose door and a small lamp above it."""
    for x in range(x0, x1 + 1):
        t = top + (x - x0) * 0.22
        T.box(x, near(t), x, foot, BRICK, 3.0 if x > x0 + 1 else 6.0)
        T.box(x, near(t) - 1, x, near(t), DUSK, 2.0 if x > x0 else 6.0)
    T.box(x0 + 3, foot - 17, x0 + 9, foot, DUSK, 1.2)
    T.box(x0 + 4, foot - 16, x0 + 8, foot, BRICK, 5.0)
    T.box(x0 + 5, foot - 20, x0 + 6, foot - 19, LAMP, 8.4)


def vent(T, x, foot):
    """An air duct with a bent top, steel, lit toward the sun."""
    for j, row in enumerate(['abbc.', 'abbbc', 'ab.dd', 'ab...', 'ab...', 'abb..']):
        for i, ch in enumerate(row):
            if ch != '.':
                T.dot(x + i, foot - 5 + j, DUSK, dict(a=4.5, b=7.0, c=9.6, d=0.8)[ch])


# Two pots of greenery by the stair: a leafy bush and a low one; leaves from shade u to light w, clay q and its lit side Q.
POTS = ['..vw....', '.vwwv...', 'uvvwwv..', 'uuvvvu.v', '.uuvu.vw', '..uu..uv', '.qqqQ.uu', '.qqqQ.qQ', '..qQ..qQ']
GREENS = dict(u=(LEAF, 2.0), v=(LEAF, 4.4), w=(LEAF, 6.6), q=(BRICK, 6.4), Q=(BRICK, 8.4))


# ---- the pigeons and the neighbour

BIRDS = {
    'up': ['.j.....', '.jj.k..', '..jjkk.', '..bbbbh', '.bbb...', 't......'],
    'down': ['....bbh', 'tbbbbj.', '..jjj..', '.kkj...', 'k......'],
    'sit': ['..hh', '.bbH', 'jjb.', 't.f.'],
}
PLUME = {True: dict(j=(BIRD, 3.6), k=(BIRD, 5.4), b=(BIRD, 1.6), t=(BIRD, 1.0), h=(BIRD, 1.0)),          # dark on the sky, pale on the walls
         False: dict(j=(BIRD, 7.4), k=(BIRD, 5.6), b=(BIRD, 8.6), t=(BIRD, 4.0), h=(BIRD, 4.0))}
PERCHED = dict(j=(BIRD, 5.4), b=(BIRD, 8.0), t=(BIRD, 3.0), h=(BIRD, 2.4), H=(BIRD, 5.0), f=(BRICK, 7.0))


def pigeons(T, P, p):
    for path in P['birds']:
        q = p if p >= path[0][0] else p + 32
        if q >= path[-1][0] or q < path[0][0]:
            T.sprite(BIRDS['sit'], path[0][1], path[0][2], PERCHED)
            continue
        i = max(n for n, v in enumerate(path) if v[0] <= q)
        (pa, xa, ya), (pb, xb, yb) = path[i], path[i + 1]
        u = (q - pa) / (pb - pa)
        x, y = near(xa + (xb - xa) * u), near(ya + (yb - ya) * u)
        rows = BIRDS['up' if (q // 2 + path[0][1] // 4) % 2 else 'down']
        if xb < xa:
            rows = [r[::-1] for r in rows]
        if x > -5:
            over_sky = T.name[min(N - 1, max(0, y - 1)), min(N - 1, max(0, x + 3))] == T.index(SKY)
            T.sprite(rows, x, y, PLUME[bool(over_sky)])


# The neighbour on a balcony, looking up to the left: h dark hair, s z skin, n the nose, r R a pale jumper, c the cup.
NEIGHBOUR = {
    'sip': ['..hhhh', '.nsehh', '..ssz.', '...z..', '..rrrR', '.crrrR', '..ssrR', '..rrrR'],
    'look': ['..sshh', '.nsehh', '..sszh', '...z..', '..rrrR', '.crrrR', '..ssrR', '..rrrR'],
    'cheer': ['c.sshh', 'snsehh', 's.sszh', '.r.z..', '.rrrrR', '..rrrR', '..rrrR', '..rrrR'],
}
CLOTHES = dict(h=(SKIN, 0.6), e=(SKIN, 2.0), s=(SKIN, 7.4), z=(SKIN, 5.6), n=(SKIN, 7.8), r=(GOLD, 8.6), R=(BRICK, 7.0), c=(SKY, 10))
WATCH = [(0, 'sip'), (4, 'look'), (8, 'cheer'), (15, 'look'), (22, 'sip')]


def neighbour(T, P, p):
    x, foot = P['balcony']
    T.sprite(NEIGHBOUR[[n for k, n in WATCH if k <= p][-1]], x - 1, foot - 3, CLOTHES)
    T.box(x - 1, foot - 2, x + 6, foot - 2, BRICK, 6.4)
    T.box(x - 1, foot - 1, x + 6, foot, BRICK, 2.6)
    T.box(x, foot + 1, x + 6, foot + 1, DUSK, 0.6)


def still(P):
    T = Tones()
    sky(T, P)
    sun(T, P)
    h = P['horizon']
    ranks(T, P['ranks'][0], h + 14, HAZE, 8.2, 0.8)
    ranks(T, P['ranks'][1], h + 14, HAZE, 5.6, 1.2)
    ranks(T, P['ranks'][2], h + 14, HAZE, 2.8, 1.4)
    washing(T, *P['wash'])
    for x, y, step in P['panes']:
        T.box(x, y, x, y + 1, LAMP if step > 4 else HAZE, step)
    tank(T, *P['tank'])
    lane(T, P)
    street(T, P)
    a, b = P['gap']
    roof_top(T, P, 'left')
    roof_top(T, P, 'right')
    block(T, 0, a, P['left'], 3)
    block(T, b, N - 1, P['right'], 8)
    hut(T, *P['hut'])
    T.sprite(POTS, *P['pots'], GREENS)
    vent(T, *P['vent'])
    T.sprite(LOFT, P['loft'][0], P['loft'][1], BOARDS)
    return T


# ---- the story: 32 poses a loop on a beat of three frames (two that change, one that holds)

ROAD = [('run1', -13), ('run2', -7), ('run3', -1), ('run4', 5), ('push', 12), ('rise', 17.5), ('float', 21, 'crest'), ('float', 24.5, 'snap'), ('float', 28), ('glide', 31, 'crest'), ('glide', 34), ('fall', 37.5), ('reach', 41.5),
        ('touch', 46, 'lift'), ('crouch', 49), ('crouch', 49.5), ('up', 52), ('run1', 57), ('run2', 63), ('run3', 69)]
AIR = range(5, 13)


def beat(k):
    return (k // 3 * 2 + min(k % 3, 1)) % 32


def scene(art, p, q=None):
    """One pose of the story, 0 to 31, as tones; q: the pigeons' own pose, which changes on the frame on which she holds still."""
    P = PLAN[art]
    if art not in _STILL:
        _STILL[art] = still(P)
    T = Tones(_STILL[art])
    x, y, _ = P['sun']
    up = 0.75 * (0.5 - 0.5 * np.cos(2 * np.pi * (p - 24) / 32)) * np.exp(-(((XX - x) / 22.0) ** 2 + ((YY - y) / 12.0) ** 2))
    for name in (SKY, HAZE):
        on = (T.name == T.index(name)) & (YY >= P['calm'])
        T.step[on] = np.minimum(T.step + up, 10)[on]
    neighbour(T, P, p)
    pigeons(T, P, p // 2 * 2 if q is None else q)
    if p < len(ROAD):
        pose, x, *flap = ROAD[p]
        if p in AIR:
            u = (p - AIR[0] + 0.6) / (len(AIR) + 0.4)
            a, b = P['left'] - 11.0, P['right'] - 11.0
            y = a + (b - a) * u - 4 * P['rise'] * u * (1 - u)
        else:
            y = (P['left'] if p < 5 else P['right']) + skeleton(pose)['sole'] - 0.5
        hero(T, pose, x, y, 1 if x < 40 else -1, *flap)
    return T


PLAN = {
    True: dict(
        calm=0, horizon=43.0, sky=[(0, 1.2), (10, 2.75), (20, 4.75), (28, 6.5), (36, 7.75), (44, 8.0)], clouds=[(20, 40, 8, 1.0), (26, 52, 9, 1.2), (8, 24, 15, 0.8)], sun=(40, 39, 4.6), deep=30.0, far=0.36,
        left=52, right=54, rows=dict(left=[(0.36, 0.5, -4, 3.0), (0.5, 0.7, 5, 2.4), (0.7, 1.01, 10, 1.6)], right=[(0.36, 0.54, 3, 3.0), (0.54, 0.7, -2, 2.4), (0.7, 1.01, 12, 1.6)]), lit=dict(left=[(7, 51, 7), (11, 56, 6)], right=[(8, 50, 7), (11, 59, 7)]), wash=(51, 63, 13, 20, 2), vent=(14, 51), balcony=(33, 60), car=(28, 56),
        birds=[[(2, 0, 42), (4, -7, 36), (6, -7, 10), (8, 3, 7), (10, 10, 3), (12, 17, -6), (13, -9, -6), (25, -7, 37), (26, -7, 38), (28, -5, 40), (30, 0, 42)],
               [(2, 5, 42), (4, 13, 20), (6, 19, 9), (8, 24, 3), (10, 28, -6), (11, -9, -6), (23, -7, 37), (24, -7, 37), (26, -2, 39), (28, 5, 42)],
               [(0, 10, 42), (2, 17, 32), (4, 24, 21), (6, 31, 12), (8, 37, 6), (10, 43, 2), (12, 50, -6), (13, -9, -6), (21, -7, 37), (22, -7, 37), (24, 2, 38), (26, 10, 42)],
               [(4, 46, 53), (6, 47, 43), (8, 53, 33), (10, 60, 25), (12, 66, 18), (22, 66, 40), (26, 46, 53)]],
        gap=(19, 46), rise=7.0,
        ranks=([(0, 6, 33), (7, 13, 30), (14, 18, 35), (19, 22, 37), (23, 25, 34), (26, 30, 38), (31, 36, 40), (37, 43, 41), (44, 47, 38), (48, 52, 32), (53, 63, 34)],
               [(0, 8, 28), (9, 14, 33), (15, 20, 37), (21, 24, 40), (25, 28, 42), (42, 45, 41), (46, 49, 36), (50, 55, 27), (56, 63, 30)],
               [(0, 12, 36), (13, 17, 41), (47, 49, 38), (50, 63, 20)]),
        panes=[(60, 23, 1.4), (57, 23, 1.4), (53, 23, 1.4), (53, 27, 7), (60, 27, 1.4), (49, 41, 6)], tank=(1, 36, 11, 11, 8), hut=(53, 63, 51, 27), pots=(49, 53), loft=(1, 51)),
    False: dict(
        calm=29, horizon=47.0, sky=[(0, 1.25), (12, 2.5), (24, 4.5), (32, 6.25), (40, 7.75), (48, 8.0)], clouds=[(0, 9, 12, 1.0)], sun=(40, 43, 4.6), deep=30.0, far=0.36,
        left=57, right=58, rows=dict(left=[(0.36, 0.5, -4, 3.0), (0.5, 0.7, 5, 2.4), (0.7, 1.01, 11, 1.6)], right=[(0.36, 0.54, 3, 3.0), (0.54, 0.7, -2, 2.4), (0.7, 1.01, 12, 1.6)]), lit=dict(left=[(7, 54, 7), (11, 60, 6)], right=[(8, 54, 7), (11, 62, 7)]), wash=(54, 63, 22, 28, 1), vent=(14, 56), balcony=(33, 62), car=(28, 60),
        birds=[[(2, 0, 47), (4, -5, 41), (6, -7, 38), (26, -7, 40), (28, -5, 43), (30, 0, 47)], [(0, 5, 47), (2, 2, 37), (4, -7, 33), (24, -7, 34), (26, 1, 38), (28, 5, 47)], [(4, 46, 57), (6, 47, 47), (8, 54, 37), (10, 60, 32), (12, 66, 28), (22, 66, 44), (26, 46, 57)]],
        gap=(19, 46), rise=4.0,
        ranks=([(0, 6, 37), (7, 13, 34), (14, 18, 39), (19, 22, 41), (23, 25, 38), (26, 30, 42), (31, 36, 44), (37, 43, 45), (44, 47, 42), (48, 52, 36), (53, 63, 38)],
               [(0, 8, 32), (9, 14, 37), (15, 20, 41), (21, 24, 44), (25, 28, 46), (42, 45, 45), (46, 49, 40), (50, 55, 33), (56, 63, 34)],
               [(0, 12, 40), (13, 17, 45), (47, 52, 42), (53, 63, 28)]),
        panes=[(59, 31, 1.4), (55, 31, 7), (50, 44, 6)], tank=(0, 40, 9, 10, 8), hut=(54, 63, 55, 31), pots=(49, 57), loft=(1, 56)),
}
_STILL, _FILM = {}, {}


def film(art):
    if art not in _FILM:
        out = []
        for k in range(FRAMES):
            im = np.zeros((N, N, 3))
            scene(art, beat(k + FIRST), (k + FIRST + 1) // 3 * 2 % 32).lay(im)
            out.append(np.clip(im, 0, 255).round()[:, ::-1])               # she runs from right to left
        _FILM[art] = np.stack(out)
    return _FILM[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'caped hero')


if __name__ == '__main__':
    skies = {'dawn': [(y, pk.shade(SKY, s)) for y, s in PLAN[False]['sky'][:3]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
