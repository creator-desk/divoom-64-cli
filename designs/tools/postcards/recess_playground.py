"""Recess: a playground at recess on a bright late-summer day: one child high on a swing, one waving from the top of the slide, one hopping the chalk squares, and a red ball thrown over the fence and back. Back to School, the fifth design.

The picture: a plum-violet swing set seen three quarters from the side, its top bar level on one row, its legs two symmetrical A shapes; one child on the swing, both chains one length from fixed points on the bar. A teal ladder, a platform and one smooth yellow chute on the right, a child at the top waving. In front, on violet-grey tarmac, six chalk squares with no numbers, laid as single and double squares with gaps so that no cross forms; a child hops between their ends. On the left a child in a wheelchair throws and catches the red ball. Behind: a warm terracotta soft surface, a sea-green board fence, gardens and open blue sky, a tree just turning at the right edge.

Scale: the swing set is 2.5 m high, 37 rows in the art (15 px to the metre) and 29 on the face (12 px); its chains are 1.5 m. The children nearer us stand at about 16 px to the metre in the art and 13 on the face: the hopper is 1.35 m, 22 px in the art (heads of 5 rows, 4.4 heads tall) and 17 px on the face (4-row heads, 4.25 heads). The wheelchair's wheel is 0.6 m across.

The story, one a loop: the swing goes through two whole arcs, slow at the ends (frame 0 near its highest point forward), the child stretching her legs going forward and tucking them going back. The child in the wheelchair has just thrown the ball: it sails up and drops behind the fence; somebody out of sight throws it back over, the child catches it with both arms up, holds it in her lap, lifts it and throws again, so it is back in the air where it began. The hopper bends, leaps, lands at the far end, turns and hops back; the child on the slide waves twice. The swing changes on the first two frames of each three-frame beat and everybody else on the third (`sw`, `hold`).

The face: the same yard lower down, the clock and date on plain sky; the ball's flight stays in the left side column there.

Helpers: Tones (from First Day), rods and figure (children as tapering rods through hand-set joints in metres, with hand-drawn heads), swing_place and swinger (a pendulum arc and the body on it), ball_at (the throw and its return), chair (a wheelchair with dim slanting spokes), court (the hopscotch squares), lone_visits (drops a pixel's one-frame visits where two come close).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'recess-playground'
FRAMES, SPEED = 48, 200
META = {"title": "Recess", "category": "everyday",
        "description": "Recess on a bright late-summer day: one child swings high, one waves from the top of the slide, one hops over the chalk squares, and a red ball sails over the fence and back. "
                       "#backtoschool #playground #pixelart"}
# white and pale lemon on a clear blue sky
TEXT = ('#FFFFFF', '#FFF2B0')

pk.register_ramps({
    # a clear noon sky: deep azure (0-3), blue (4-6), pale aqua to cream low down (7-10)
    'bs_recess_sky': pk.make_ramp(['#1C52AC', '#2868BE', '#3C86D4', '#6CB2E8', '#A8D8EE', '#E2F2E4']),
    # tarmac in sun: violet-grey
    'bs_recess_tarmac': pk.make_ramp(['#2C2A4C', '#454466', '#625F80', '#827E98', '#A6A0B0', '#D0C8CC']),
    # the soft play surface: terracotta to apricot
    'bs_recess_soft': pk.make_ramp(['#5A2444', '#8E3C4C', '#BC5C50', '#DC8460', '#F0AE82', '#FCD8B0']),
    # the swing's frame: plum to orchid
    'bs_recess_frame': pk.make_ramp(['#2A1450', '#4C2280', '#7636AC', '#A256CC', '#CE8CE6', '#F2CCFA']),
    'bs_recess_slide': pk.make_ramp(['#7A3A14', '#B8640E', '#E89410', '#FFC02C', '#FFDE6C', '#FFF6C0']),
    'bs_recess_steel': pk.make_ramp(['#1E1E3C', '#3A3C62', '#5E6488', '#8C94AE', '#BCC4D0', '#F0F4F4']),
    'bs_recess_fence': pk.make_ramp(['#1C4456', '#2C6470', '#488A8C', '#74AEA4', '#A6D0BC', '#DCF0DA']),
    'bs_recess_leaf': pk.make_ramp(['#12302E', '#1C5234', '#367C38', '#62A23C', '#A0CA4A', '#E4EC86']),
    'bs_recess_turn': pk.make_ramp(['#56182A', '#A02C26', '#D85028', '#F48A30', '#FFBC4C', '#FFE890']),
    'bs_recess_ball': pk.make_ramp(['#5C0C30', '#98142E', '#D8202E', '#F8483C', '#FF8C70', '#FFE0D0']),
    # the series' children (First Day) and their clothes
    'bs_kid_skin': pk.make_ramp(['#2A1020', '#5C2E2C', '#8E4E34', '#BC7846', '#E2A678', '#FFDABA']),
    'bs_kid_hair': pk.make_ramp(['#160E26', '#2E1A30', '#5C2E30', '#A2522E', '#DC9448', '#F8DC9C']),
    'bs_kid_red': pk.make_ramp(['#4A1038', '#8C1C42', '#CE2C42', '#F45850', '#FF9484', '#FFD2C4']),
    'bs_kid_blue': pk.make_ramp(['#141C58', '#1C3A96', '#2462CC', '#3E92EC', '#86C2FA', '#D4EEFF']),
    'bs_kid_teal': pk.make_ramp(['#0C2E4C', '#0C5668', '#128A88', '#2EBEA6', '#86E4C6', '#DCFAEA']),
    'bs_kid_violet': pk.make_ramp(['#281650', '#4A2C86', '#7448B8', '#A074DC', '#CCA8F2', '#F0E2FF']),
    'bs_kid_green': pk.make_ramp(['#0E2E38', '#145440', '#268046', '#56AE4E', '#A2D66E', '#E6F6B4']),
    'bs_kid_cream': pk.make_ramp(['#4A4474', '#78709A', '#AEA4B4', '#DCD0C8', '#F8EEDC', '#FFFEF4']),
    'bs_kid_denim': pk.make_ramp(['#161A42', '#28346A', '#3E5490', '#5C7CB4', '#8CA8D0', '#C6D6EA']),
})
SKY, TARMAC, SOFT, FRAME, SLIDE, STEEL, FENCE, LEAF, TURN, BALL = (
    'bs_recess_' + w for w in ('sky', 'tarmac', 'soft', 'frame', 'slide', 'steel', 'fence', 'leaf', 'turn', 'ball'))
SKIN, HAIR, RED, BLUE, TEAL, VIOLET, GREEN, CREAM, DENIM = (
    'bs_kid_' + w for w in ('skin', 'hair', 'red', 'blue', 'teal', 'violet', 'green', 'cream', 'denim'))
FINE = (SKY,)                          # laid in quarter steps; the others in half steps
YY, XX = np.mgrid[0:N, 0:N].astype(float)
SUN = (0.62, -0.78)                    # toward the sun, high on the right


def colours(name, step):
    """The colour of a ramp at an array of steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, 9.9999)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def whole(step, per=1.0):
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.floor(np.asarray(step) * per + 0.5) / per


def vn(x, y, scale=4.0, seed=0):
    """Smooth noise in 0..1 over arrays of places."""
    x, y = np.broadcast_arrays(np.asarray(x, float) / scale, np.asarray(y, float) / scale)
    x0, y0 = np.floor(x), np.floor(y)

    def h(a, b):
        v = np.sin(a * 127.1 + b * 311.7 + seed * 74.7) * 43758.5453
        return v - np.floor(v)
    tx, ty = x - x0, y - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    return (h(x0, y0) * (1 - tx) + h(x0 + 1, y0) * tx) * (1 - ty) + (h(x0, y0 + 1) * (1 - tx) + h(x0 + 1, y0 + 1) * tx) * ty


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light and shade are laid along each material's own ramp and never turn grey. A step of -1: nothing."""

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
        x, y = int(x), int(y)
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def lift(self, on, by):
        on = on & (self.step >= 0)
        self.step[on] = np.clip(self.step + by, 0, 10)[on]

    def sprite(self, rows, x0, foot, legend):
        """A hand-drawn sprite of letters, its last row on row `foot`; legend: {letter: (ramp, step)}."""
        y0 = foot - len(rows) + 1
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def line(self, x0, y0, x1, y1, name, step):
        for x, y in pk.line(x0, y0, x1, y1):
            self.dot(x, y, name, step)

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = (self.name == i) & (self.step >= 0)
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the plan of each version, in pixels. s: pixels to the metre where the swing stands

PLAN = {
    True: dict(s=15.0, bar=17, ends=(10, 38), pivot=24, foot=54, chain=23, fence=(33, 43), far=29, soft=46, chair=(9, 61, 17.0), slide=dict(foot=53, top=34, x=(56, 63), end=47),
               hop=(36, 46, 60, 16.0), sky=[(0, 1.8), (12, 3.4), (22, 5.6), (32, 8.8)]),
    False: dict(s=12.0, bar=28, ends=(11, 35), pivot=23, foot=57, chain=18, fence=(39, 47), far=36, soft=49, chair=(7, 62, 13.5), slide=dict(foot=56, top=41, x=(57, 63), end=49),
                hop=(34, 44, 61, 13.0), sky=[(0, 0.6), (25, 1.8), (28, 4.2), (32, 6.6), (37, 9.0)]),
}


# ---- figures: rods in metres through hand-set joints, each pixel whole to the rod that covers most of it

Q = 6                                  # samples to a pixel each way


def rods(T, parts):
    """Draw tapering rods (x0, y0, r0, x1, y1, r1, ramp, lit, shade), in pixels, far ones first."""
    g = (np.arange(N * Q) + 0.5) / Q - 0.5
    xs = [p[0] for p in parts] + [p[3] for p in parts]
    ys = [p[1] for p in parts] + [p[4] for p in parts]
    a0, a1 = max(0, int(min(xs)) - 4), min(N, int(max(xs)) + 6)
    b0, b1 = max(0, int(min(ys)) - 4), min(N, int(max(ys)) + 6)
    if a1 <= a0 or b1 <= b0:
        return
    X, Y = np.meshgrid(g[a0 * Q:a1 * Q], g[b0 * Q:b1 * Q])
    own = np.full(X.shape, -1)
    for i, (x0, y0, r0, x1, y1, r1, *_) in enumerate(parts):
        dx, dy = x1 - x0, y1 - y0
        n = dx * dx + dy * dy + 1e-9
        t = np.clip(((X - x0) * dx + (Y - y0) * dy) / n, 0, 1)
        ox, oy = X - x0 - t * dx, Y - y0 - t * dy
        on = np.hypot(ox, oy) <= r0 + (r1 - r0) * t
        lit = ox * SUN[0] + oy * SUN[1] > -0.05 * (r0 + r1)
        own[on] = 2 * i + lit[on]
    h, w = b1 - b0, a1 - a0
    cells = own.reshape(h, Q, w, Q).transpose(0, 2, 1, 3).reshape(h, w, Q * Q)
    for j in range(h):
        for i in range(w):
            c = cells[j, i]
            c = c[c >= 0]
            if len(c) < 0.5 * Q * Q:
                continue
            part = np.bincount(c // 2).argmax()
            lit = (c[c // 2 == part] % 2).mean() >= 0.5
            _, _, _, _, _, _, ramp, hi, lo = parts[part]
            T.dot(a0 + i, b0 + j, ramp, hi if lit else lo)


# heads face right; the sun is on the right too. h hair, H lit hair, s skin, S lit skin, e eye, z neck and shade
HEADS = {
    # the child on the swing: dark skin, black hair in one puff behind
    'fly': {True: ['..hhHH..',
                   'hhhhhhH.',
                   'hhhhsSS.',
                   '.h.hseS.',
                   '...ssSS.',
                   '....zs..'],
            False: ['hhhHH.',
                    'hhhsS.',
                    'h.heS.',
                    '..sSS.']},
    # the ball's thrower: light tan skin, brown hair under nothing
    'chair': {True: ['.hhhH.',
                     'hhhhHH',
                     'hhhsSS',
                     'hhsseS',
                     '.hsSSS',
                     '..zsS.'],
              False: ['.hhH.',
                      'hhhHH',
                      'hhseS',
                      '.sSS.']},
    # at the top of the slide: fair, red-blond, looking our way
    'slide': {True: ['.hhhHH.',
                     'hhhhhHH',
                     'hhSSShH',
                     'hseSeSH',
                     'hsSSSSh',
                     '..sSS..'],
              False: ['.hhHH.',
                      'hhSShH',
                      'heSSeH',
                      '.sSSs.']},
    # the hopper: brown skin, black hair in two plaits
    'hop': {True: ['.hhhH.',
                   'hhhhhH',
                   'hhhsSS',
                   'hhsseS',
                   'h.sSSS',
                   'h..sS.'],
            False: ['.hhH.',
                    'hhhhS',
                    'hhseS',
                    'h.SS.']},
}
INKS = {
    'fly': dict(h=(HAIR, 0.8), H=(HAIR, 2.6), s=(SKIN, 3.8), S=(SKIN, 5.2), e=(HAIR, 0.0), z=(SKIN, 2.8)),
    'chair': dict(h=(HAIR, 3.4), H=(HAIR, 5.0), s=(SKIN, 7.0), S=(SKIN, 8.2), e=(HAIR, 0.0), z=(SKIN, 5.8)),
    'slide': dict(h=(HAIR, 5.6), H=(HAIR, 7.0), s=(SKIN, 7.8), S=(SKIN, 9.0), e=(HAIR, 0.6), z=(SKIN, 6.8)),
    'hop': dict(h=(HAIR, 0.6), H=(HAIR, 2.0), s=(SKIN, 5.2), S=(SKIN, 6.4), e=(HAIR, 0.0), z=(SKIN, 4.4)),
}
# clothes: top, sleeves, legs (cloth to the knee), shins, shoes, each as ramp, lit, shade
WEAR = {
    'fly': dict(top=(SLIDE, 8.0, 6.4), leg=(TEAL, 5.6, 4.2), shin=(TEAL, 5.6, 4.2), shoe=(CREAM, 9.2, 7.4), arm=(SKIN, 5.2, 3.8)),
    'chair': dict(top=(GREEN, 6.8, 5.2), leg=(DENIM, 4.4, 3.0), shin=(DENIM, 4.4, 3.0), shoe=(RED, 6.0, 4.4), arm=(SKIN, 8.2, 7.0)),
    'slide': dict(top=(VIOLET, 6.8, 5.2), leg=(BLUE, 4.4, 3.0), shin=(SKIN, 9.0, 7.8), shoe=(CREAM, 9.0, 7.0), arm=(SKIN, 9.0, 7.8)),
    'hop': dict(top=(CREAM, 9.2, 7.6), leg=(RED, 7.4, 5.6), shin=(SKIN, 6.4, 5.2), shoe=(BLUE, 5.0, 3.6), arm=(SKIN, 6.4, 5.2)),
}


def figure(T, who, art, at, s, joints, flip=False, behind=(), head=(0, 0)):
    """A child. joints, in metres from `at` (x forward, y up): hip, neck, el, ha (near elbow and hand), el2, ha2 (far), kn, an, kn2, an2 (near and far knee and ankle), to, to2 (the toes, from the ankle)."""
    m = -1 if flip else 1
    w = WEAR[who]
    k = max(1.0, 13.5 / s)            # limbs never thinner than a pixel

    def p(q):
        return at[0] + m * q[0] * s, at[1] - q[1] * s

    def rod(a, b, r0, r1, wear, dark=0.0):
        (x0, y0), (x1, y1) = p(a), p(b)
        return (x0, y0, r0 * s * k, x1, y1, r1 * s * k, wear[0], wear[1] - dark, wear[2] - dark)
    J = dict(joints)
    sh = (J['neck'][0], J['neck'][1] - 0.05)
    parts = []
    for e, h, dark, n in ((J.get('el2'), J.get('ha2'), 1.0, 'a'),):
        if e:
            parts += [rod(sh, e, .05, .045, w['top'], dark), rod(e, h, .04, .04, w['arm'], dark * .6)]
    for kn, an, to, dark in ((J['kn2'], J['an2'], J.get('to2', (.09, 0)), 1.2), (J['kn'], J['an'], J.get('to', (.09, 0)), 0.0)):
        parts += [rod(J['hip'], kn, .075, .055, w['leg'], dark), rod(kn, an, .048, .042, w['shin'], dark), rod(an, (an[0] + to[0], an[1] + to[1]), .045, .045, w['shoe'], dark)]
    parts.append(rod(J['hip'], (J['neck'][0], J['neck'][1] - .03), .095, .10, w['top']))
    rods(T, parts)
    rows = HEADS[who][art]
    if flip:
        rows = [r[::-1] for r in rows]
    nx, ny = p(J['neck'])
    wide = len(rows[0])
    x0 = int(round(nx - (wide - 1) / 2 + head[0] * m))
    T.sprite(rows, x0, int(round(ny)) + head[1], INKS[who])
    if 'el' in J:
        rods(T, [rod(sh, J['el'], .05, .045, w['top']), rod(J['el'], J['ha'], .04, .042, w['arm'])])


# ---- the swing

def sw(k):
    """The swing's pose on frame k: it changes on the first two frames of each beat of three and holds on the third, sixteen poses an arc, two arcs a loop."""
    return (k % FRAMES // 3 * 2 + min(k % 3, 1)) % 16


def hold(k):
    """The last third frame of a beat at or before k: everybody else changes pose only on the frame the swing holds."""
    return (k - (k + 1) % 3) % FRAMES


# a whole arc is sixteen poses: slow at the ends, quick at the bottom; 1 is the highest point forward
ARC = (1.0, 1.0, 0.84, 0.46, 0.0, -0.46, -0.84, -1.0, -1.0, -1.0, -0.84, -0.46, 0.0, 0.46, 0.84, 1.0)
HIGH = math.radians(54)
TURNED = 0.80                          # the arc seen from three quarters: its breadth is drawn in
# what the body does on each of the sixteen frames: how far the trunk leans back from the chains (degrees) and how straight the legs are (0 tucked, 1 stretched)
LEAN = (10, 10, 4, -4, -8, -10, -12, -12, -10, -2, 10, 24, 32, 30, 20, 12)
LEGS = (1, 1, .7, .35, .1, 0, 0, 0, 0, .25, .6, .9, 1, 1, 1, 1)


def swing_place(P, k):
    a = HIGH * ARC[sw(k)]
    return a, (P['pivot'] + P['chain'] * math.sin(a) * TURNED, P['bar'] + P['chain'] * math.cos(a))


def swinger(k):
    """The joints of the child on the swing, from the seat, in metres."""
    a = HIGH * ARC[sw(k)]
    lean, ext = math.radians(LEAN[sw(k)]), LEGS[sw(k)]
    f = (math.cos(a), math.sin(a))
    u = (-math.sin(a), math.cos(a))

    def at(forward, up):
        return (f[0] * forward + u[0] * up, f[1] * forward + u[1] * up)
    hip = at(0, .07)
    tr = (u[0] * math.cos(lean) - f[0] * math.sin(lean), u[1] * math.cos(lean) - f[1] * math.sin(lean))
    neck = (hip[0] + .40 * tr[0], hip[1] + .40 * tr[1])
    kn = at(.30, .06)
    q = math.radians(-112 + 108 * ext)                    # the shin, from straight forward
    an = (kn[0] + .30 * (f[0] * math.cos(q) + u[0] * math.sin(q)), kn[1] + .30 * (f[1] * math.cos(q) + u[1] * math.sin(q)))
    t = q + math.radians(70 - 10 * ext)
    to = (.09 * (f[0] * math.cos(t) + u[0] * math.sin(t)), .09 * (f[1] * math.cos(t) + u[1] * math.sin(t)))
    ha = at(.02, .46)
    el = ((neck[0] + ha[0]) / 2 + .05 * f[0] - .03 * u[0], (neck[1] + ha[1]) / 2 + .05 * f[1] - .08)
    return dict(hip=hip, neck=neck, kn=kn, an=an, kn2=(kn[0] - .03, kn[1] + .03), an2=(an[0] - .03, an[1] + .04), to=to, to2=to, el=el, ha=ha)


def frame_of_swing(T, P):
    b, f = P['bar'], P['foot']
    for x, far in ((P['ends'][1], 1.0), (P['ends'][0], 0.0)):
        for side in (-1, 1):           # each leg one straight line, a pixel out every three rows, the two of an A mirror images
            for y in range(b, f + 1):
                c = x + side * ((y - b) // 3)
                T.dot(c, y, FRAME, 5.4 - far)
                T.dot(c - side, y, FRAME, 3.8 - far)
    T.box(P['ends'][0] - 2, b, P['ends'][1] + 2, b, FRAME, 7.6)
    T.box(P['ends'][0] - 2, b + 1, P['ends'][1] + 2, b + 1, FRAME, 4.0)


def swing(T, P, art, k):
    _, (x, y) = swing_place(P, k)
    gap = 2 if art else 1
    # the far chain, the seat, the near chain down to the hand, the child
    T.line(P['pivot'] + gap, P['bar'] + 2, x + gap, y, STEEL, 4.0)
    a = HIGH * ARC[sw(k)]
    r = 0.13 * P['s']
    rods(T, [(x - r * math.cos(a), y + r * math.sin(a) + .6, .9, x + r * math.cos(a), y - r * math.sin(a) + .6, .9, STEEL, 2.6, 1.4)])
    hand = swinger(k)['ha']
    T.line(P['pivot'] - gap, P['bar'] + 2, x + hand[0] * P['s'], y - hand[1] * P['s'], STEEL, 2.6)
    figure(T, 'fly', art, (x, y), P['s'], swinger(k))
    T.line(x - r * math.cos(a), y + 1 + r * math.sin(a), x + r * math.cos(a), y + 1 - r * math.sin(a), STEEL, 1.4)      # the seat under her


# ---- the ball and the child who throws it

def ball_at(P, art, k):
    """Column, row and radius of the ball, or None while it is out of sight; hidden behind the fence from `down` on."""
    cx, cy, s = P['chair']
    hand = (cx + 2, cy - 1.28 * s)
    # a throw as one smooth curve: out past the near A's leg, up clear of the bar, and down behind the fence beyond the swing set
    path = [hand, (-24, -5), (52, -12), (49, P['fence'][0] + 3)] if art else [hand, (-6, 10), (8, -8), (3.5, P['fence'][0] + 3)]
    r0, r1 = (2.95, 2.3) if art else (2.3, 1.6)

    def arc(t):
        w = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3)
        x = sum(q * p[0] for q, p in zip(w, path))
        y = sum(q * p[1] for q, p in zip(w, path))
        return x, y, r0 if t < .45 else r1
    k %= FRAMES
    if k >= 43 or k <= 7:
        return arc(((k - 43) % FRAMES + 1) / 13)
    if 21 <= k <= 32:
        return arc((33 - k) / 13)
    if 33 <= k <= 42:
        lap = 1.0 if 35 <= hold(k) <= 38 else 0.0
        low = (cx + .30 * s, cy - .72 * s)
        return hand[0] + (low[0] - hand[0]) * lap, hand[1] + (low[1] - hand[1]) * lap, r0
    return None


def ball(T, x, y, r):
    odd = r < 1.8 or r > 2.4           # four and six pixels wide stand between pixels, five on one
    x, y = (math.floor(x) + .5, math.floor(y) + .5) if odd else (round(x), round(y))
    on = np.hypot(XX - x, YY - y) <= r
    q = (XX - x) * SUN[0] + (YY - y) * SUN[1]
    T.put(on, BALL, np.where(q > 0.45 * r, 7.4, np.where(q > -0.45 * r, 5.4, 3.6)))


def thrower(k):
    """The child in the wheelchair: joints in metres from the ground under the big wheel's middle."""
    base = dict(hip=(0, .50), neck=(-.02, .93), kn=(.30, .52), an=(.36, .22), kn2=(.32, .54), an2=(.39, .24))
    k = hold(k)
    up = dict(el=(.16, 1.04), ha=(.18, 1.24), el2=(.20, 1.0), ha2=(.27, 1.20))
    half = dict(el=(.16, .76), ha=(.30, .94), el2=(.19, .78), ha2=(.34, .96))
    lap = dict(el=(.08, .70), ha=(.26, .72), el2=(.12, .70), ha2=(.32, .76))
    rest = dict(el=(-.06, .70), ha=(.10, .60), el2=(.1, .70), ha2=(.24, .60))
    pose = up if k >= 40 or k <= 3 or 29 <= k <= 33 else half if k in (4, 5, 27, 28, 34, 39) else lap if 35 <= k <= 38 else rest
    return dict(base, **pose)


def chair(T, P, art, k):
    cx, cy, s = P['chair']
    r = .30 * s
    # the far wheel's edge, the back and the push handle, the frame
    T.line(cx - .20 * s, cy - .48 * s, cx - .24 * s, cy - .92 * s, STEEL, 2.4)
    T.line(cx - .24 * s, cy - .92 * s, cx - .34 * s, cy - .92 * s, STEEL, 1.4)
    T.line(cx - .16 * s, cy - .45 * s, cx + .30 * s, cy - .45 * s, STEEL, 2.4)
    T.line(cx + .30 * s, cy - .45 * s, cx + .42 * s, cy - .14 * s, STEEL, 5.0)
    T.line(cx + .42 * s, cy - .14 * s, cx + .54 * s, cy - .14 * s, STEEL, 2.4)
    figure(T, 'chair', art, (cx, cy), s, thrower(k))
    d = np.hypot(XX - cx, YY - (cy - r + .5))
    ring = (d <= r) & (d > r - 1.15)
    for q in range(4):                 # dim slanting spokes
        a = math.radians(22 + 90 * q)
        T.line(cx, cy - r + .5, cx + (r - 1) * math.cos(a), cy - r + .5 + (r - 1) * math.sin(a), STEEL, 4.6)
    T.put(ring, STEEL, 1.2)
    T.put(ring & (XX + YY * 0 > cx) & (YY < cy - r), STEEL, 3.4)
    T.put(d <= (1.2 if art else .8), STEEL, 8.4)
    f = np.hypot(XX - (cx + .34 * s), YY - (cy - 1))
    T.put(f <= 1.2, STEEL, 1.6)


# ---- the slide

def slide(T, P, art, k):
    S = P['slide']
    (x0, x1), top, foot, end = S['x'], S['top'], S['foot'], S['end']
    # steps on the right, two posts, the platform
    for x in (x0, x1):
        T.box(x, top, x, foot, TEAL, 4.0 if x == x0 else 5.4)
    for y in range(foot - 3, top + 2, -4):
        T.box(x0 + 1, y, x1 - 1, y, TEAL, 7.4)
        T.box(x0 + 1, y + 1, x1 - 1, y + 1, TEAL, 3.0)
    T.box(x0 - 1, top, x1, top, TEAL, 7.4)
    T.box(x0 - 1, top + 1, x1, top + 1, TEAL, 3.4)
    slider(T, P, art, k)
    # one smooth chute, level at its foot
    for x in range(end, x0 + 1):
        t = (x0 - x) / (x0 - end)
        y = top + (foot - 3 - top) * (1 - (1 - t) ** 1.7)
        y = int(round(y))
        for j, v in ((-2, 5.0), (-1, 8.0), (0, 9.2), (1, 6.4), (2, 4.2)):      # the far rim, the bed, the near rim and its side
            T.dot(x, y + j, SLIDE, v)
    T.box(end + 2, foot - 1, end + 2, foot, TEAL, 3.4)


def slider(T, P, art, k):
    S = P['slide']
    out = (k + 1) // 6 % 8 in (1, 3)                      # two waves, changing only on the beat's held frames
    ha = (.30, .74) if out else (.20, .80)
    J = dict(hip=(0, .09), neck=(-.02, .47), kn=(.26, .10), an=(.46, -.06), kn2=(.24, .13), an2=(.43, 0), to=(.04, .08), to2=(.04, .08), el=(-.02, .22), ha=(.08, .08),
             el2=(.16, .52), ha2=ha)
    figure(T, 'slide', art, (S['x'][0] + 3, S['top'] - 1), 14.5 if art else 11.5, J, flip=True)


# ---- hopscotch

def court(T, P, art):
    """Six chalk squares lying on the tarmac: two side by side, one, one, two side by side. Cells in metres along and across, seen at a slant."""
    if art:
        x, y, w, d, sk = 20, 63, 8, 4, 0.5
        cells = [(0, 0), (0, 1), (1, .5), (2, .5), (3, 0), (3, 1)]
    else:
        x, y, w, d, sk = 18, 63, 8, 3, 0.5
        cells = [(0, 0), (0, 1), (1, .5), (2, .5), (3, 0), (3, 1)]
    inks = [(CREAM, 8.8), (RED, 8.0), (SLIDE, 8.4), (CREAM, 8.8), (BLUE, 8.2), (CREAM, 8.8)]
    for (i, j), (ramp, step) in zip(cells, inks):
        low = y - int(j * (d + 1))
        for q in range(d + 1):
            row = low - q
            a = x + i * (w + 2) + int(sk * (63 - row) + .5)
            if q in (0, d):
                T.box(a, row, a + w, row, ramp, step)
            else:
                T.dot(a, row, ramp, step)
                T.dot(a + w, row, ramp, step)


HOPS = {
    'stand': dict(hip=(0, .60), neck=(0, 1.0), kn=(.04, .33), an=(0, .05), kn2=(.16, .40), an2=(-.02, .28), el=(-.14, .76), ha=(-.22, .60), el2=(.14, .78), ha2=(.26, .68)),
    'bend': dict(hip=(-.06, .50), neck=(.04, .88), kn=(.12, .30), an=(0, .05), kn2=(.14, .30), an2=(-.10, .16), el=(-.16, .70), ha=(-.30, .60), el2=(.02, .66), ha2=(-.12, .54)),
    'leap': dict(hip=(0, .74), neck=(.06, 1.13), kn=(.20, .56), an=(.10, .30), kn2=(-.06, .46), an2=(-.24, .34), el=(-.16, .96), ha=(-.30, 1.06), el2=(.22, 1.10), ha2=(.32, 1.24)),
    'land': dict(hip=(-.02, .54), neck=(.04, .93), kn=(.12, .33), an=(.04, .05), kn2=(.02, .30), an2=(-.14, .05), el=(-.18, .84), ha=(-.32, .90), el2=(.20, .84), ha2=(.34, .92)),
}


def hopper(T, P, art, k):
    x0, x1, foot, s = P['hop']
    k = hold(k)
    # (from frame, pose, place along the hop, facing right)
    plan = [(0, 'stand', 0, 0), (2, 'stand', 0, 1), (5, 'bend', 0, 1), (8, 'leap', .5, 1), (11, 'land', 1, 1), (14, 'stand', 1, 1), (26, 'stand', 1, 0), (29, 'bend', 1, 0), (32, 'leap', .5, 0), (35, 'land', 0, 0), (38, 'stand', 0, 0)]
    _, pose, at, right = [p for p in plan if p[0] <= k][-1]
    figure(T, 'hop', art, (x0 + (x1 - x0) * at, foot), s, HOPS[pose], flip=not right)


# ---- the yard behind

def crown(T, blobs, seed, turned):
    """A tree's crown: overlapping clumps (x, y, radius), far ones first, each shaded as a ball lit from the right, with ragged leafy edges; `turned` lists the clumps whose sunny tips have gone orange."""
    for i, (cx, cy, r) in enumerate(blobs):
        dx, dy = XX - cx, YY - cy
        ang = np.arctan2(dy, dx)
        edge = r * (0.86 + 0.34 * vn(ang * 3.2 + 9, r, 1.0, seed + i)) + 2.0 * (vn(XX, YY, 1.7, seed + 40 + i) - 0.5)
        d = np.hypot(dx, dy * 1.12)
        on = d <= edge
        side = 5.0 + 1.4 * dx / r - 2.2 * dy / r + 2.6 * (vn(XX, YY, 2.2, seed + 80) - 0.5)
        T.put(on, LEAF, whole(np.clip(side, 1.6, 8.0)))
        a = turned.get(i, 0.0)
        if a:
            out = 0.55 * d / edge + 0.22 * (0.3 * dx - dy) / r + 0.95 * vn(XX, YY, 3.0, seed + 120)
            T.put(on & (out > 1.45 - 0.75 * a), TURN, whole(np.clip(side + 0.4, 3.2, 8.0)))


TREE = {
    True: ([(64, 2, 9), (55, 4, 6), (60, 12, 7), (52, 10, 4.5), (64, 19, 6)], {1: .7, 3: .95, 2: .4}),
    False: ([(65, 3, 7), (60, 8, 4.5), (64, 14, 6.5), (60, 19, 3.5), (65, 22, 4)], {1: .8, 3: .9, 2: .3}),
}


CLOUD = [
    '...CCCC........',
    '..cCCCCC.CCC...',
    'cccCCCCCCCCCC..',
    'ccccccCCcccCCCC',
    'ddccccccccccc..',
    '..ddddcccddd...']


def backdrop(T, P, art):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    T.put(YY < N, SKY, whole(s, 4))
    top, foot = P['fence']
    if art:
        T.sprite(CLOUD, 0, 14, dict(c=(SKY, 7.6), C=(SKY, 9.4), d=(SKY, 6.0)))
    # far gardens over the fence: round, hazy and low
    for x, w, h in ((2, 8, 1), (14, 9, 3), (27, 8, 2), (41, 10, 3), (55, 11, 4)):
        T.put((np.hypot((XX - x) / w, (YY - top) / (h + 1.2)) <= 1) & (YY < top), LEAF, whole(6.6 - 0.12 * (YY - P['far'])))
    # the fence: plain boards under one level cap
    board = XX % 5
    T.box(0, top, 63, foot, FENCE, 5.6)
    T.put((YY > top) & (YY <= foot) & (board == 0), FENCE, 4.4)
    T.box(0, top, 63, top, FENCE, 8.0)
    T.box(0, top + 1, 63, top + 1, FENCE, 4.0)
    T.box(0, foot, 63, foot, FENCE, 2.6)
    # the ground: tarmac, and a warm soft surface under the swing and the slide
    T.box(0, foot + 1, 63, 63, TARMAC, 6.0)
    T.put((YY > foot) & (vn(XX, YY * 2.2, 5.0, 12) > 0.66), TARMAC, 5.4)
    near = P['foot'] + 1.5
    T.put((YY > foot + 1) & (YY <= near), SOFT, 6.0)
    T.put((YY > foot + 1) & (YY <= near) & (vn(XX, YY * 2.2, 6.0, 4) > 0.62), SOFT, 6.6)
    T.put(YY == math.floor(near), SOFT, 3.6)


def shade(T, x, y, w, h, by):
    """A soft shadow on the ground."""
    T.lift((np.hypot((XX - x) / w, (YY - y) / h) <= 1), -by)


def picture(art, k=0):
    P = PLAN[art]
    k %= FRAMES
    T = Tones()
    backdrop(T, P, art)
    B = Tones()
    b = ball_at(P, art, k)
    away = k <= 7 or 21 <= k <= 26
    if b and away:                     # far off: beyond the swing, and behind the fence once it is down
        ball(B, *b)
        on = (B.step >= 0) & (YY < P['fence'][0])
        T.put(on, BALL, B.step)
    crown(T, *[TREE[art][0], 23, TREE[art][1]])
    court(T, P, art)
    _, (sx, _) = swing_place(P, k)
    S = P['slide']
    shade(T, sx - 4, P['foot'] - 1, 7, 1.6, 1.5)
    shade(T, (S['end'] + S['x'][1]) / 2 - 3, S['foot'] + .4, 10, 1.4, 1.5)
    slide(T, P, art, k)
    frame_of_swing(T, P)
    swing(T, P, art, k)
    cx, cy, s = P['chair']
    shade(T, cx + 1, cy, .7 * s, 1.3, 1.8)
    hopper(T, P, art, k)
    if b and not away:
        ball(T, *b)
    chair(T, P, art, k)
    im = np.zeros((N, N, 3))
    T.lay(im)
    return im


def lone_visits(ims):
    """Drop a pixel's one-frame visits to a darker or lighter colour when two of them fall within six frames or a faint one comes among big changes: where the swing's quick poses graze a pixel twice it would blink faster than twice a second."""
    a = np.stack(ims)
    lum = a @ [0.299, 0.587, 0.114]
    a0, a1 = lum - np.roll(lum, 1, 0), lum - np.roll(lum, -1, 0)
    gap = np.minimum(np.abs(a0), np.abs(a1)) * (a0 * a1 > 0)                    # how much darker or lighter than both neighbours
    lone, faint = gap > 12, (gap > 4) & (gap <= 12)
    step = np.abs(lum - np.roll(lum, 1, 0)) > 12
    busy = sum(np.roll(step, d, 0).astype(int) for d in range(-3, 3))
    near = faint & (busy >= 3)                                                 # a faint visit among big changes
    for d in range(1, 7):
        near |= lone & (np.roll(lone, d, 0) | np.roll(lone, -d, 0))
    for k, y, x in zip(*np.nonzero(near)):
        a[k, y, x] = a[k - 1, y, x]
    return list(a)


def paint_version(v):
    frames = []
    for k, im in enumerate(lone_visits([picture(v.art, k) for k in range(FRAMES)])):
        frames.append({(x, y): hexc(tuple(int(c + 0.5) for c in im[y, x])) for y in range(N) for x in range(N)})
    pk.press(v, frames, 'playground')


def ground():
    """The face's sky as stops of (row, colour), for the check of the text."""
    im = picture(False)
    return [(y, hexc(tuple(int(c + 0.5) for c in im[y, 31]))) for y in range(26)]


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, FRAMES, SPEED, text=TEXT, skies={'noon': ground()})
    pk.finish(problems, code)
