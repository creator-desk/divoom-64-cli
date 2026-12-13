"""whipped-coffee: a poster of one tall, clear glass of iced milk under a thick crown of whipped coffee, golden brown
and glossy, swept up in soft folds to a curled peak. The ground is plain mint with one big peach round behind the
glass. Beside it stand a blue bowl with the rest of the whip and a balloon whisk, a striped paper straw, and a saucer
with two butter biscuits. A sparrow calls.

The story, once a loop. Everything keeps one beat of three frames, two that may change and one that holds, so 48
frames are 32 poses, by turns 0.2 and 0.4 s long (p is the pose):
  p 0-1    quiet: the peak wobbles
  p 2-9    the sparrow lands on the bowl's rim, looks left, looks right, and pecks at the whip: a brown moustache
  p 9-13   a hand brings the spoon, and stops; sparrow and spoon look at each other
  p 15-17  the sparrow leaves with dignity, moustache and all
  p 17-21  the spoon folds the crown down, and broad brown ribbons curl through the milk to the ice; the straw turns
  p 22-29  the whisk lifts a dollop out of the bowl, sinks it on to the glass, and draws up the new peak as it leaves
  p 24-31  the milk clears from the bottom up, as the ribbons rise into the crown

The face has the glass below the date; the art version's glass is taller and its crown fills the top of the panel."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coffee_kit as ck  # noqa: E402
from coffee_kit import C, rgb, hexc  # noqa: E402

SLUG = 'whipped-coffee'
N, POSES = 48, 32
META = {"title": "Whipped Coffee", "category": "everyday",
        "description": "A glossy swirl of whipped coffee on a tall glass of iced milk, and a sparrow who leaves with "
                       "a moustache. #whippedcoffee #coffee #pixelart"}
TEXT = ('#0A1840', '#5C0A38')


def col(h):
    return np.array(rgb(h), float)


def cols(*hs):
    return [col(h) for h in hs]


# ---- colours, shadow to full light

WHIP = cols('#7C3A1A', '#A35324', '#C56F2E', '#DE8D3C', '#EFA951', '#FAC474', '#FFDF9F', '#FFF6DC')
MINT, TABLE = cols('#C9F0DE', '#B4E6D2'), cols('#F9BFA0', '#F3AC8C', '#E79678')
ROUND = col('#FFD8B8')
MILK = cols('#C3CEE6', '#DDE4F2', '#F3F4F8', '#FFFEFA')
ICE = cols('#8FBEDD', '#B4D8EC', '#D5ECF6', '#FFFFFF')
GLASS = cols('#4E9AA0', '#86C4C4', '#C4E8E2', '#FFFFFF')
MARBLE = cols('#FFFEFA', '#FBEBD3', '#F3D4AC', '#E7B983', '#D69A5C')
BOWL = cols('#3F56A8', '#5C78CC', '#7F9CE4', '#A9C0F4', '#E6EEFF')
STRAW = cols('#E8506A', '#B83450', '#FFF8F2', '#E4D4DC')
BISCUIT = cols('#A8622A', '#D08E44', '#EDB868', '#FBD894')
PLATE = cols('#B8A4C4', '#E0D2E6', '#FFFAFC')
STEEL = cols('#4A5278', '#7F8AB0', '#B9C4DE', '#F8FBFF')
GRIP = cols('#17655F', '#23897E', '#4FB8A6')
SKIN = cols('#4E2A22', '#753F2E', '#9E5C40', '#B97A54')
SLEEVE = cols('#C9583F', '#F08A66', '#FFB08C')


def mixc(a, b, t):
    return a + (b - a) * t


def step(ramp, s):
    return ramp[max(0, min(len(ramp) - 1, int(math.floor(s + .5))))]


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def key(p, *stops):
    """The value at pose p along stops (pose, value), easing from one to the next."""
    if p <= stops[0][0]:
        return stops[0][1]
    for (p0, a), (p1, b) in zip(stops, stops[1:]):
        if p <= p1:
            return a + (b - a) * ease((p - p0) / (p1 - p0))
    return stops[-1][1]


def dot(im, x, y, c):
    x, y = int(math.floor(x + .5)), int(math.floor(y + .5))
    if 0 <= x < 64 and 0 <= y < 64:
        im[y, x] = c


YY, XX = np.mgrid[0:64, 0:64].astype(float)


# ---- where things stand

class Plan:
    def __init__(self, art):
        self.art = art
        # the glass: middle, half-widths at rim and foot, rim row, foot row
        self.cx, self.top, self.low, self.rim, self.foot = (24, 11, 8.6, 27, 59) if art else (24, 7.4, 6.5, 42, 61)
        # the crown is drawn in its own space, then scaled
        self.sx, self.sy = (1, 1) if art else (.74, .57)

    def half(self, y):
        t = (y - self.rim) / (self.foot - self.rim)
        return self.top + (self.low - self.top) * t


PLANS = {art: Plan(art) for art in (False, True)}


# ---- the ground

TABLE_Y = 54


def ground(art):
    im = np.zeros((64, 64, 3))
    im[:] = MINT[0]
    x, y, r = (26.5, 29.5, 25) if art else (25.5, 54.5, 25.2)
    im[np.hypot(XX - x, YY - y) <= r] = ROUND
    im[TABLE_Y:] = TABLE[0]
    im[TABLE_Y] = col('#FFD2B6')
    return im


def shadow(im, x0, x1, y, c=TABLE[2]):
    for yy, a, b in ((y, x0, x1), (y + 1, x0 + 3, x1 + 3)):
        for x in range(a, b + 1):
            dot(im, x, yy, c if yy == y else TABLE[1])


# ---- whipped coffee: folds are soft tubes, shaded as if round

LIGHT = np.array([-.52, -.66, .54])


def curve(pts, n=40):
    """A smooth line (Catmull-Rom) through points (x, y, radius)."""
    q = [np.array(a, float) for a in pts]
    q = [2 * q[0] - q[1]] + q + [2 * q[-1] - q[-2]]
    out = []
    for i in range(1, len(q) - 2):
        for t in np.linspace(0, 1, n, endpoint=False):
            a, b, c, d = q[i - 1:i + 3]
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - 3 * c + d - a) * t ** 3))
    return np.array(out + [q[-2]])


def fold(im, pts, place, lift=0.0, clip=None, shine=0.0):
    """One fold through pts (x, y, radius) in the crown's space; place = (x0, y0, sx, sy) puts it on the panel."""
    x0, y0, sx, sy = place
    line = curve(pts)
    X, Y = (XX - x0) / sx, (YY - y0) / sy
    r = np.maximum(line[:, 2], .8 / min(sx, sy))
    d = np.hypot(X[..., None] - line[:, 0], Y[..., None] - line[:, 1]) / r
    i = d.argmin(-1)
    near = np.take_along_axis(d, i[..., None], -1)[..., 0]
    inside = near <= 1.0
    if clip is not None:
        inside &= clip
    nx, ny = (X - line[i, 0]) / r[i], (Y - line[i, 1]) / r[i]
    nz = np.sqrt(np.maximum(0, 1 - nx * nx - ny * ny))
    lit = nx * LIGHT[0] + ny * LIGHT[1] + nz * LIGHT[2]
    s = 1.9 + 3.8 * lit + lift
    gloss = np.clip((lit - .88 + .04 * shine) / .08, 0, 1)
    s = np.where(gloss > 0, np.maximum(s, 6 + gloss * 1.2), s)
    pad = np.pad(inside, 1).astype(int)
    inside &= pad[:-2, 1:-1] + pad[2:, 1:-1] + pad[1:-1, :-2] + pad[1:-1, 2:] > 1      # no stray pixels on its edge
    for y, x in zip(*np.nonzero(inside)):
        im[y, x] = step(WHIP, s[y, x])


# the crown at rest, back to front: points (x, y, radius) from the middle of the glass's rim, and how much lighter
BACK = (((12, -5, 5), (0, -8, 6), (-9, -6, 5)), -.8)
TOP = (((-6.5, -14.5, 2.8), (-1, -12.5, 3.8), (4, -13.2, 3.4), (7.4, -16, 2.1), (8.2, -17.2, 1.4)), 0)
MIDDLE = (((-9, -10.2, 3.8), (-3, -7, 4.8), (5, -7.3, 4.6), (10.8, -10.8, 3), (11.8, -12.4, 2)), 0)
BROAD = (((-7.5, -10.6, 4.4), (-2, -8.6, 5.6), (4.5, -9.4, 5.2), (8.6, -12, 4)), .1)    # the face's, in place of both
HOLLOW = (((-8, -10, 4.6), (-3.5, -8, 5.4), (1.5, -5, 4.6), (7, -7.5, 3.8), (9.6, -12.5, 2.2)), .1)     # and where the spoon left it
LIP = (((-11.5, -4.2, 4.6), (-7, -.2, 5.2), (2.5, .2, 5.2), (11.8, -4.2, 4.6)), .1)
DRIP = (((-6.2, 2, 2.2), (-6.4, 5, 1.7), (-6.4, 7.6, 2.5)), .2)


def wobble(p):
    """How far the peak's tip sways, in px: softly at first, a little after the new one is drawn."""
    return {0: .9, 1: 0, 2: -.9, 3: -.5, 4: .4, 5: .8, 6: .2, 7: -.5, 8: -.2, 29: -1.1, 30: -.2, 31: .9}.get(p, 0)


def tall(p, art):
    """How high the crown stands, 1 at rest."""
    low = .61 if art else .78
    return key(p, (17, 1), (18, .92), (20, low + .02), (25, low), (26, low + .1), (28, 1))


def peak(p):
    """The curled peak at pose p, or None while it is folded in."""
    if 19 <= p < 27:
        return None
    if p == 27:                                           # drawn up towards the whisk
        return ((2, -14, 3.4), (2, -18, 2.8), (5, -22, 2), (9, -25, 1.4)), .1
    if p == 28:
        return ((2, -15, 3.2), (-.5, -18, 2.8), (2, -22.5, 1.9), (6, -24, 1.4), (10, -23.5, 1)), .1
    w = wobble(p)
    if p == 18:                                           # under the spoon
        return ((2, -14, 3.2), (-2, -15.5, 2.8), (-2, -18, 2), (2, -19.5, 1.5), (6, -18.5, 1), (7, -16.5, .7)), .1
    return ((2, -15, 3.2), (-1.5, -17.5, 2.8), (-1 + .5 * w, -21, 2), (3 + w, -23, 1.5), (6.5 + w, -22, 1), (7 + w, -19.8, .7)), .1


def stout(top):
    """The same peak with more body, for the face's smaller crown."""
    return (tuple((x, y, r * 1.35 + .3) for x, y, r in top[0]), top[1]) if top else None


def crown(im, plan, p, between=None):
    """The crown of whipped coffee. between(im) draws what is stuck in it, behind its front folds."""
    h = tall(p, plan.art)
    place = (plan.cx, plan.rim, plan.sx * (1 + .12 * (1 - h)), plan.sy * h)
    top = peak(p) if plan.art else stout(peak(p))
    landed = (((-4.5, -16.5, 4.6), (1, -19, 6.2), (6.5, -16.5, 4.4)), .1) if p == 26 else None
    for part in (BACK, landed, top, TOP, between, MIDDLE, LIP, DRIP) if plan.art else (BACK, landed, top, between, HOLLOW if 19 <= p < 27 else BROAD, LIP, DRIP):
        if callable(part):
            part(im)
        elif part:
            where = (plan.cx, plan.rim, plan.sx, plan.sy) if part is DRIP else place
            fold(im, part[0], where, part[1], shine=math.cos(2 * math.pi * p / POSES))      # its light swells once a loop


# ---- the glass

WARM_ICE = cols('#CC9A78', '#E6C0A0', '#F6DEC6', '#FFFFFF')
HALF_ICE = cols('#B7A9B8', '#D2CBD6', '#E8E0E4', '#FFFFFF')


def cube(im, x0, y0, size, turn, inside, warm):
    """A cube of ice in milk: a pale blue square with one bright edge and one shaded one, tan while coffee is round it
    (warm, 0-1)."""
    ca, sa = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    h = size / 2
    ramp = ICE if warm < .25 else HALF_ICE if warm < .6 else WARM_ICE
    for y in range(64):
        for x in range(64):
            a, b = (x - x0) * ca + (y - y0) * sa, (y - y0) * ca - (x - x0) * sa
            if max(abs(a), abs(b)) > h or abs(a) + abs(b) > 2 * h - .8 or not inside(x, y):
                continue
            im[y, x] = ramp[3 if -b > h - 1 or -a > h - 1 else 0 if b > h - 1 or a > h - 1 else 2 if b < 0 else 1]


# ribbons of coffee in the milk: points (across in half-widths, down 0-1, half-width of the ribbon), and when each starts
RIBBONS = ((17.2, ((-.50, -.05, .22), (-.66, .14, .20), (-.30, .32, .20), (.34, .44, .20), (.50, .62, .18), (.05, .78, .17), (-.50, .72, .12))),
           (18.4, ((.50, -.05, .20), (.74, .10, .18), (.46, .24, .16), (.08, .18, .11))),
           (19.2, ((-.70, .52, .13), (-.76, .68, .17), (-.45, .90, .16), (.30, .95, .15), (.72, .84, .12))))


def marble(plan):
    """For each pixel of the milk: how much coffee reaches it (0-1) and the pose when it does."""
    deep = plan.foot - 2 - plan.rim
    much, when = np.zeros((64, 64)), np.full((64, 64), 99.0)
    long = deep / plan.top                                # a px is a px both ways
    for start, pts in RIBBONS:
        line = curve(pts)
        for y in range(plan.rim, plan.foot - 1):
            for x in range(64):
                e, v = (x - plan.cx) / plan.half(y), (y - plan.rim) / deep
                if abs(e) >= 1:
                    continue
                d = np.hypot(e - line[:, 0], (v - line[:, 1]) * long) / line[:, 2]
                i = int(d.argmin())
                m = math.exp(-(d[i] / 1.15) ** 2 * .8)
                if m > much[y, x]:
                    much[y, x], when[y, x] = m, start + 4 * i / len(line) + .8 * min(1.5, d[i])
    return much, when


MARBLES = {}


def coffee_at(plan, p, x, y):
    """How much coffee is in the milk at (x, y) at pose p: it comes once, and clears once from the bottom up."""
    if plan.art not in MARBLES:
        MARBLES[plan.art] = marble(plan)
    much, when = MARBLES[plan.art]
    v = (y - plan.rim) / (plan.foot - 2 - plan.rim)
    return much[y, x] * ease((p - when[y, x]) / 2.2) * (1 - ease((p - 24.4 - 3.4 * (1 - v)) / 2.6))


def glass(im, plan, p):
    cx = plan.cx
    for y in range(plan.rim, plan.foot + 1):
        hw = plan.half(y)
        a, b = math.ceil(cx - hw), math.floor(cx + hw)
        for x in range(a, b + 1):
            e = (x - cx) / hw
            if y == plan.foot and x in (a, b):
                continue
            if y >= plan.foot - 1:
                c = GLASS[2 if e < .2 else 1] if y < plan.foot else GLASS[1 if e < .2 else 0]
            elif x == a:
                c = GLASS[1]
            elif x == b:
                c = GLASS[0]
            else:
                c = MILK[3] if e < .35 else MILK[2] if e < .68 else MILK[1]
                m = coffee_at(plan, p, x, y)
                if m > .14:
                    c = step(MARBLE, 4.6 * m - (0 if e < .68 else -.5))
            im[y, x] = c

    def inside(x, y):
        return abs(x - cx) < plan.half(y) - 1 and y < plan.foot - 1
    z = 8 if plan.art else 5.6
    for x, y, t in ICES[plan.art]:
        v = 1 - y / (plan.foot - plan.rim)
        cube(im, cx + x, plan.foot - y, z, t, inside, ease((p - 18 - 3.4 * v) / 2.4) * (1 - ease((p - 24.4 - 3.4 * (1 - v)) / 2.6)))
    for y in range(plan.rim + 5, plan.foot - 4):
        a = math.ceil(cx - plan.half(y))
        dot(im, a + 2, y, GLASS[3])


ICES = {True: ((-3.5, 6.5, 14), (4.2, 9, -20), (-2, 15, -10)), False: ((-2.2, 4.6, 14), (2, 10, -20))}


# ---- round the glass

def along(x, y, deg, t):
    """The point t px along a line from (x, y), deg degrees up from the right."""
    return x + t * math.cos(math.radians(deg)), y - t * math.sin(math.radians(deg))


def straw(im, plan, turn=0):
    """A striped paper straw standing in the glass, leaning left, its stripes turned by `turn` px."""
    (x0, y0), (x1, y1) = ((16, 30), (8, 1)) if plan.art else ((17.5, 41), (12, 28))
    length = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / length, (y1 - y0) / length
    for y in range(64):
        for x in range(64):
            t, s = (x - x0) * ux + (y - y0) * uy, (x - x0) * -uy + (y - y0) * ux
            if 0 <= t <= length and abs(s) <= 1.6:
                red = (t + s * .9 + turn) % 6 < 3
                im[y, x] = STRAW[(0 if red else 2) + (1 if s > .6 else 0)]


def saucer(im):
    for y, a, b, c in ((59, 0, 13, PLATE[2]), (60, 0, 13, PLATE[1]), (61, 2, 11, PLATE[0])):
        for x in range(a, b + 1):
            dot(im, x, y, c)
    biscuit(im, 4, 54.5)
    biscuit(im, 9, 55.5)


def biscuit(im, x0, y0):
    for y in range(64):
        for x in range(64):
            d = math.hypot(x - x0, y - y0)
            if d <= 4.4:
                s = 2 if d < 3.4 else 1 if (x - x0) + (y - y0) < 2 else 0
                if d < 3.4 and (x - x0) + (y - y0) < -2.5:
                    s = 3
                im[y, x] = BISCUIT[s]
    for a, b in ((-1, -1), (1, 1), (1.6, -1), (-1.4, 1.2)):
        dot(im, x0 + a, y0 + b, BISCUIT[1])


BX, BY = 51, 49                                          # the middle of the bowl's rim


def bowl(im):
    for y in range(BY, BY + 13):
        v = y - BY
        hw = 11.4 if v == 0 else 11 * math.sqrt(max(0, 1 - (max(0, v - 1) / 12.5) ** 2)) if v < 11 else 5
        for x in range(math.ceil(BX - hw), math.floor(BX + hw) + 1):
            e = (x - BX) / hw
            c = BOWL[4 if e < -.1 else 3] if v == 0 else step(BOWL, 2.5 - 1.6 * max(0, e + .1) - .09 * v + (.8 if -.75 < e < -.5 and 2 < v < 7 else 0))
            if v == 11:
                c = BOWL[0]
            dot(im, x, y, c)


def whip_in_bowl(im):
    place = (BX, BY, 1, 1)
    clip = YY < BY
    fold(im, ((-7, 1, 3), (0, 0, 4), (7, 1, 3)), place, clip=clip)
    fold(im, ((-5, 0, 2.4), (-1, -2, 2.8), (4, 0, 2)), place, .3, clip=clip)


def whisk(im, x0, y0, deg, blob=1.0):
    """A balloon whisk: the end of its wires at (x0, y0), its handle pointing `deg` degrees up from the right."""
    a = math.radians(deg)
    ux, uy = math.cos(a), -math.sin(a)

    def wide(t):                                          # the balloon's half-width, t px from its end
        return 4.2 * math.sqrt(max(0, 1 - ((4.4 - t) / 4.4) ** 2)) if t < 4.4 else .6 + 3.6 * (.5 + .5 * math.cos(math.pi * (t - 4.4) / 7.6))
    for y in range(64):
        for x in range(64):
            t, s = (x - x0) * ux + (y - y0) * uy, (x - x0) * -uy + (y - y0) * ux
            if blob and .4 < t < 1.5 + 5.5 * blob and abs(s) < wide(t):
                im[y, x] = WHIP[6 if s < -1.6 else 5 if s < .4 else 3]
            elif 11.5 <= t < 14 and abs(s) <= 1.5:
                im[y, x] = STEEL[2 if s < 0 else 0]
            elif 14 <= t < 25 and abs(s) <= 1.6:
                im[y, x] = GRIP[2 if s < -.5 else 1 if s < .6 else 0]
    for part, c in ((0, STEEL[2]), (1, STEEL[0]), (-1, STEEL[1])):
        for t in np.linspace(0, 12, 60):
            dot(im, x0 + t * ux - part * wide(t) * uy, y0 + t * uy + part * wide(t) * ux, c)


def dollop(im, x0, y0, deg):
    """A great blob of whip caught in the whisk's wires, hanging to a soft point."""
    x, y = along(x0, y0, deg, 4)
    fold(im, ((1.5, -.6, 4.4), (-.6, 1.8, 4.6), (-1.2, 5.2, 3), (0, 8, 1.5), (1.6, 9.2, .8)), (x, y, 1, 1), .1)


def spoon(im, x0, y0, deg):
    """A long spoon, its tip at (x0, y0), its handle pointing `deg` degrees up from the right."""
    a = math.radians(deg)
    ux, uy = math.cos(a), -math.sin(a)
    for y in range(64):
        for x in range(64):
            t, s = (x - x0) * ux + (y - y0) * uy, (x - x0) * -uy + (y - y0) * ux
            e = math.hypot((t - 3.4) / 3.9, s / 2.6)
            if e <= 1:
                im[y, x] = STEEL[3] if s < -.4 and t < 4.6 and e < .8 else STEEL[2] if s < .9 else STEEL[1]
                if e > .78 and s > .8:
                    im[y, x] = STEEL[0]
            elif 6.5 <= t < 22 and -1 <= s < 1:
                im[y, x] = STEEL[2 if s < 0 else 0]


# ---- the hand

HOLD = ('..lllL....',
        '.lLLLLLm..',
        'lLmLmLLLmm',
        'LLdLdLmLmm',
        'lLdmdmdLmm',
        'LmdmdmdLmm',
        '.d.ddmLmm.',
        '...ddmmd..')


def hand(im, x0, y0, deg):
    """A hand holding something at (x0, y0), its forearm going out to the right at `deg` degrees, in a short sleeve."""
    a = math.radians(deg)
    ux, uy = math.cos(a), -math.sin(a)
    for y in range(64):
        for x in range(64):
            t, s = (x - x0 - 1) * ux + (y - y0) * uy, (x - x0 - 1) * -uy + (y - y0) * ux
            if 0 <= t < 7 and abs(s) <= 2.6:
                im[y, x] = SKIN[3 if s < -1 else 2 if s < 1.4 else 1]
            elif t >= 7 and abs(s) <= 4.2:
                im[y, x] = SLEEVE[2 if s < -2 or t < 8 else 1 if s < 2.4 else 0]
    pal = {'L': SKIN[2], 'l': SKIN[3], 'm': SKIN[1], 'd': SKIN[0]}
    for j, row in enumerate(HOLD):
        for i, ch in enumerate(row):
            if ch != '.':
                dot(im, round(x0) - 5 + i, round(y0) - 4 + j, pal[ch])


# where the spoon's tip is and how it slants: pose: (x, y, degrees)
SPOON = {True: {9: (59, 29, 17), 10: (52, 31, 17), 11: (45, 33, 17), 17: (38, 14, 20), 18: (28, 14, 28), 19: (25, 20, 32),
                20: (32, 12, 22), 21: (50, 16, 17)},
         False: {9: (59, 29, 17), 10: (52, 31, 17), 11: (45, 33, 17), 17: (38, 35, 8), 18: (29, 37, 7), 19: (26, 40, 11),
                 20: (34, 37, 9), 21: (50, 33, 14)}}
REST = (49, 46, 45)
WHISK = {True: {23: (48, 35, 38), 24: (38, 19, 25), 25: (27, 5, 14), 26: (25, 10, 18), 27: (33, 4, 18), 28: (44, 10, 24)},
         False: {23: (48, 38, 32), 24: (39, 35, 10), 25: (28, 33.5, 3), 26: (27, 35, 4), 27: (34, 34, 4), 28: (44, 36, 13)}}


# ---- the sparrow

BIRDS = {
    'sit': ('....cccc..',
            '...cccccc.',
            '...cwwKwb.',
            '...wwwwkbb',
            '..nwwwkk..',
            '.nNneeeee.',
            'nnNNneeee.',
            'nnnnneee..',
            '....f.f...'),
    'up': ('......ccb.',
           '....ccKbb.',
           '...ccwwk..',
           '...cwwwk..',
           '..nwwwk...',
           '.nNneeeee.',
           'nnNNneeee.',
           'nnnnneee..',
           '....f.f...'),
    'front': ('...cccc...',
              '..cccccc..',
              '..cKwwKc..',
              'm.wwBBww.m',
              '.mmmBBmmm.',
              '..wwwwww..',
              '.Nneeeenn.',
              '.nneeeenn.',
              '...f..f...'),
    'peck': ('..........',
             '..........',
             '..nnnn....',
             '.nNNnccc..',
             'nnNnncccc.',
             'nnneecwKw.',
             '..eeewwwbb',
             '...ee....b',
             '...f.f....'),
    'high': ('..nn......',
             '..nNn.....',
             '...nNncc..',
             '...nNcccc.',
             'nn.eecwKw.',
             '.nneewwkbb',
             '..eeeekk..',
             '...eeee...'),
    'low': ('..........',
            '.....cccc.',
            'nn..ccwKw.',
            '.nneewwkbb',
            '..eNNeek..',
            '..nNNee...',
            '.nNN......',
            '.nn.......')}
FEATHER = {'c': col('#A8542C'), 'w': col('#FFF8EC'), 'K': col('#24182C'), 'k': col('#3C2C38'), 'b': col('#5A4A58'), 'B': col('#E09A50'),
           'n': col('#7A4A34'), 'N': col('#B8845C'), 'e': col('#EAD6C4'), 'f': col('#B4583C'), 'm': col('#94461A')}


def sparrow(im, name, x0, y0, left=False, whip=False):
    for j, row in enumerate(BIRDS[name]):
        for i, ch in enumerate(row[::-1] if left else row):
            if ch != '.':
                if whip and ch == 'k' and name != 'front':
                    ch = 'm'
                dot(im, x0 + i, y0 + j, FEATHER[ch])


BIRD = {2: ('high', 57, 46, True), 3: ('low', 49, 48, True), 4: ('high', 40, 38, True), 5: ('sit', 38, 40, True),
        6: ('sit', 38, 40, True), 7: ('sit', 38, 40), 8: ('peck', 38, 40), 9: ('sit', 38, 40, False, True),
        10: ('front', 38, 40), 11: ('front', 38, 40), 12: ('up', 38, 40), 13: ('up', 38, 40), 14: ('front', 38, 40),
        15: ('high', 45, 47, False, True), 16: ('low', 51, 49, False, True), 17: ('high', 58, 46, False, True)}


def frame(p, art):
    """Pose p of one version: a 64 x 64 x 3 picture."""
    plan = PLANS[art]
    im = ground(art)
    shadow(im, 18, 37, 60)
    shadow(im, 46, 60, 61)
    saucer(im)
    straw(im, plan, round(key(p, (17, 0), (23, 6))))
    glass(im, plan, p)
    at = SPOON[art].get(11 if 11 <= p <= 16 else p)
    deep = at if p in (18, 19) else None
    crown(im, plan, p, (lambda a: spoon(a, *deep)) if deep else None)
    w = WHISK[art].get(p)
    if not w:
        whisk(im, *REST)
    whip_in_bowl(im)
    bowl(im)
    if p in BIRD:
        sparrow(im, *BIRD[p])
    if p == 22 or p == 29:                                # the hand takes the whisk, or lets it go
        hand(im, *along(*REST, 18), 35)
    if w:
        if p < 26:
            dollop(im, *w)
            whisk(im, *w, blob=0)
        else:
            whisk(im, *w, blob=.3)
        hand(im, *along(*w, 20), w[2] + 14)
    if at:
        if not deep:
            spoon(im, *at)
        hand(im, *along(*at, 18), at[2] + 14)
    return np.clip(np.round(im), 0, 255)


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def paint(v):
    """The still pixels are the backdrop; every pixel that changes is in the one moving layer."""
    poses = [{(x, y): hexc(im[y, x]) for y in range(64) for x in range(64)} for im in (frame(p, v.art) for p in range(POSES))]
    moving = {q for q in poses[0] if any(f[q] != poses[0][q] for f in poses)}
    if not v.art:
        stray = sorted(q for q in moving if 10 <= q[0] <= 54 and q[1] < 28)
        assert not stray, f'something moves by the clock: {stray}'
    for q, c in poses[0].items():
        if q not in moving:
            v.back.put(*q, C(c))
    v.anim('life', [{q: poses[pose(k)][q] for q in moving} for k in range(N)], lit=False)


if __name__ == '__main__':
    _, problems, code = ck.build(SLUG, paint, META, n=N, speed_ms=200, text=TEXT, background='#C9F0DE')
    if problems or code:
        sys.exit(f'PROBLEMS: {problems} check exit {code}')
