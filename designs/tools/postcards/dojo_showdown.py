"""Dojo Showdown: two friends spar in a courtyard while autumn leaves whirl round them. Film IV: Summer Matinee.

The picture: a low afternoon sun from the left. A plain timber hall with a slate-blue tiled roof and an open doorway, a low lime wall, one great maple in gold and crimson, swept earth, and at the left edge one round-topped training post bound with pale rope. In front two rivals who like each other: a tall woman in deep teal with a long black braid and an amber sash, and a stocky man in a warm white jacket and plum trousers with short chestnut hair and a blue sash. Both smile.

The scale: 13 px to the metre where they fight, so she is 23 px tall and he is 21. The one post (post_at) stands clear of both all through the loop.

The story, one a loop: each has an own half of the yard and they take turns. She kicks high into the air, he on guard well clear of it (frame 0); she leaps from both feet, splits her legs in the air and comes down where she stood, while he stands and watches; both on guard; then he does the same leap on his side while she stands and watches; both on guard; both stand straight, lean from the hip with a flat back and bow together, and come up the same way; guard. The kick lifts sixty leaves, which climb in one turn of a spiral round the two and settle where they lay, so the loop closes by construction. No blow lands, nobody falls, and there is always open ground between them; a foot on the ground keeps its place while the body moves over it.

The beat: she changes pose on the even frames and he on the odd ones, half of the leaves with each. A pixel therefore never goes on, off and on again within half a second, and no step moves more than one figure.

How the fighters are drawn: POSES holds the poses by hand as joints in pixels; figure() draws each limb as a tapering rod on a fine grid and gives every pixel whole to the part that covers most of it, darkens the seam where one limb lies over another, and puts a hand-drawn head on top. The same poses serve the face and the art version.

The face: plain sky behind the clock and date, the maple in the right column, and nothing moving at columns 10 to 54 above row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'dojo-showdown'
FRAMES, SPEED = 48, 200
META = {"title": "Dojo Showdown", "category": "creative",
        "description": "Two friends spar in a courtyard, gold and red leaves whirling round them, and finish with a bow. #martialarts #autumn #pixelart"}
TEXT = ('#1A1440', '#4C0826')

pk.register_ramps({
    # afternoon sky: soft blue (0-3), pale aqua (4-6), cream (7-10)
    'fm_dojo_sky': pk.make_ramp(['#5488BC', '#78ACD0', '#A2CCD6', '#D6DCC4', '#F6DCA4', '#FFE4B0']),
    # packed earth: plum shade (0-3), mauve (4-5), tan in the sun (6-8), pale gold (9-10)
    'fm_dojo_earth': pk.make_ramp(['#3E2A4A', '#6A4A62', '#9A7470', '#C09A78', '#DCBC8C', '#F2DCA8']),
    # timber: posts, hall
    'fm_dojo_wood': pk.make_ramp(['#2A1830', '#54303A', '#8A5240', '#BC7E4C', '#E4B070', '#FFE0A4']),
    # roof tiles: slate blue
    'fm_dojo_tile': pk.make_ramp(['#1C1E3C', '#30385C', '#4C5C80', '#7488A0', '#A8B8BC', '#E0E0CC']),
    # lime plaster of the low wall
    'fm_dojo_plaster': pk.make_ramp(['#5A4A6C', '#8C7890', '#BCA4A4', '#DCC8B0', '#F2E2C0', '#FFF4D8']),
    # maple leaves: plum (0-1), crimson (2-4), scarlet-orange (5-6), gold (7-8), pale gold (9-10)
    'fm_dojo_maple': pk.make_ramp(['#4A1438', '#8E1E3A', '#CC3A30', '#EC6C2C', '#FAAA38', '#FFDC74']),
    'fm_dojo_bark': pk.make_ramp(['#20162C', '#3C283C', '#5E404A', '#8A6258', '#BC9070', '#E8C498']),
    # her deep teal, his warm white, the sashes
    'fm_dojo_teal': pk.make_ramp(['#0A2238', '#0E3E54', '#145E6C', '#1E8084', '#3EA49C', '#8CD4BC']),
    'fm_dojo_white': pk.make_ramp(['#5C4C78', '#8A7CA4', '#B6A8BE', '#D6CAC8', '#EEE4D2', '#FFF8E6']),
    'fm_dojo_plum': pk.make_ramp(['#241A3C', '#3C2E58', '#5A4674', '#7C668E', '#A690AC', '#D4C4CC']),
    'fm_dojo_coral': pk.make_ramp(['#561030', '#8E1C3C', '#C83444', '#EC5A4C', '#FF9478', '#FFC8A8']),
    'fm_dojo_amber': pk.make_ramp(['#5A2A28', '#985028', '#D08428', '#F4B438', '#FFD868', '#FFF0B0']),
    'fm_dojo_dark': pk.make_ramp(['#160F24', '#261A34', '#3A2A44', '#5A465A', '#846C74', '#B49C94']),
    # his sash
    'fm_dojo_blue': pk.make_ramp(['#14204C', '#20387C', '#3058A4', '#4C80C4', '#84B0DC', '#C0D8EC']),
    # her brown skin and his tan skin share one ramp
    'fm_dojo_skin': pk.make_ramp(['#3A1C2A', '#68382E', '#96583C', '#C48258', '#E8AE80', '#FFD6AC']),
    'fm_dojo_chestnut': pk.make_ramp(['#2C1424', '#54242A', '#863E2C', '#B4602F', '#DC8E4C', '#F8C080']),
})
FINE = ('fm_dojo_sky',)


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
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
    """Round tones to whole steps, so that shapes stay crisp."""
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that a shadow can be laid on afterwards along
    each material's own ramp and never turns grey. A step of -1: nothing."""

    def __init__(self):
        self.step = np.full((N, N), -1.0)
        self.name = np.full((N, N), -1)
        self.names = []

    def copy(self):
        t = Tones()
        t.step, t.name, t.names = self.step.copy(), self.name.copy(), list(self.names)
        return t

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        """Paint the mask `on` with a ramp at a step (a number or an array)."""
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def dot(self, x, y, name, step):
        x, y = int(math.floor(x + 0.5)), int(math.floor(y + 0.5))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def lay(self, im):
        """Colour it over im."""
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4 if name in FINE else 2))[on]


# ---- the two fighters
#
# A pose is drawn by hand as joints in pixels, the figure facing right, its middle at x 0 and the ground at y 0, y up. Each
# limb is a tapering rod on a grid of 8 x 8 samples to the pixel; a pixel goes whole to the part that covers most of it, so
# the edges stay crisp. Heads are sprites.

SUB = 8
WIDE, HIGH, MID = 48, 40, 24          # the canvas a figure is drawn on, and the column of its middle
GX, GY = np.meshgrid((np.arange(WIDE * SUB) + 0.5) / SUB - MID, HIGH - (np.arange(HIGH * SUB) + 0.5) / SUB)

HEADS = {
    # her: black hair drawn back to a braid, brown skin, a small flat face over a neck; level, leaning, and bowed (face to the ground)
    'her': {
        'level': ['.hhhh.', 'hhhhss', 'hhhses', 'hhssss', 'hhsms.', '..ss..', '..ss..'],
        'lean': ['..hhh.', '.hhhhs', '.hhhss', 'hhhses', 'ssssss', 'sssm..'],
        'bow': ['.hhhh.', 'hhhhhh', 'sshhhh', 'sssssh', '.msses'],
    },
    # him: short chestnut hair, tan skin, a broad jaw
    'him': {
        'level': ['.hhhh.', 'hhhhhh', 'hhsses', 'hzssss', '.zsms.', '.zsss.'],
        'lean': ['..hhh.', '.hhhhs', '.hhhss', 'hhhses', 'ssssss', 'sssm..'],
        'bow': ['.hhhh.', 'hhhhhh', 'sshhhh', 'sssssh', '.msses'],
    },
}
WHO = {
    'her': dict(coat='fm_dojo_teal', main=5.6, shade=3.0, lit=7.0, legs=('fm_dojo_teal', 5.2, 2.8, 6.4), hair=('fm_dojo_dark', 0.6), skin=5.2, sash='fm_dojo_amber', shoe=('fm_dojo_dark', 1.0),
                tall=1.0, trunk=(2.5, 2.1), arm=(1.25, 1.1), leg=(1.75, 1.35)),
    'him': dict(coat='fm_dojo_white', main=6.4, shade=4.6, lit=8.4, legs=('fm_dojo_plum', 5.6, 3.6, 6.2), hair=('fm_dojo_chestnut', 2.6), skin=7.2, sash='fm_dojo_blue', shoe=('fm_dojo_dark', 1.6),
                tall=0.93, trunk=(3.2, 3.0), arm=(1.5, 1.3), leg=(2.05, 1.6)),
}

# hip, neck; near and far leg: knee, foot; near and far arm: elbow, hand; head: kind and where its middle lies from the neck;
# slim: how thick the trunk is seen from the side; up: how far the feet are off the ground; tail: the braid from the back of the head; toe: which way each shoe points
POSES = {
    'guard': dict(hip=(-0.8, 10), neck=(0, 17.2), near=((-3.2, 5.6), (-6, 1)), far=((3.6, 6), (4.6, 1)), arm=((1.2, 11.4), (3.8, 13.8)), off=((4.8, 13.6), (6, 18)), tail=((-3, 20), (-4.6, 17), (-4.4, 14))),
    'guard2': dict(hip=(-0.8, 9.2), neck=(0, 16.3), near=((-3.4, 5.2), (-6, 1)), far=((3.9, 5.8), (4.6, 1)), arm=((1.2, 10.6), (3.8, 12.9)), off=((4.8, 12.7), (6, 17.1)), tail=((-3, 19), (-4.8, 16.4), (-5, 13.4))),
    'chamber': dict(hip=(-1, 11), neck=(-2.6, 18.3), near=((4.2, 13.2), (3.6, 7.8)), far=((0, 6), (-0.6, 1)), arm=((-5.6, 14.4), (-3.4, 12)), off=((1.6, 14.8), (4.6, 16.8)), tail=((-5.6, 21), (-8, 19), (-9.2, 16.4))),
    'kick': dict(hip=(0, 11.6), neck=(-5, 17.4), near=((5.4, 16.4), (10, 21)), far=((0.6, 6), (-0.6, 1)), arm=((-8.6, 14), (-11.2, 11)), off=((-1.2, 15.4), (2.2, 16.8)), head=('level', (-0.4, 3.2)), tail=((-8, 20), (-10.6, 18.6), (-12.6, 15.8))),
    'ready': dict(hip=(-0.4, 9.8), neck=(-0.2, 16.9), near=((-3, 5.8), (-4.2, 1)), far=((3.7, 6), (4.6, 1)), arm=((1.6, 11.2), (4.8, 13.2)), off=((5, 13.4), (7.6, 17.8))),
    'fly': dict(hip=(0, 7.4), neck=(2, 14), near=((-4.6, 5.6), (-7.6, 9)), far=((5.2, 7.8), (10.6, 7.2)), arm=((-1.6, 10.2), (-5.2, 11.4)), off=((5.6, 12.6), (9, 14.4)), up=10, tail=((-1.4, 17), (-4.6, 16.6), (-7.4, 15.4))),
    'fall': dict(hip=(0, 7.4), neck=(2, 14), near=((-4.6, 5.6), (-7.6, 9)), far=((5.2, 7.8), (10.6, 7.2)), arm=((-1.6, 10.2), (-5.2, 11.4)), off=((5.6, 12.6), (9, 14.4)), up=7, tail=((-1.4, 17), (-4.6, 16.6), (-7.4, 15.4))),
    # his: the coat hides more of the hip, so the rear leg reaches further back
    'leap': dict(hip=(0, 7.4), neck=(2, 14), near=((-5.4, 5), (-9, 8.2)), far=((5.2, 7.8), (10.6, 7.2)), arm=((-1.6, 10.2), (-5.2, 11.4)), off=((5.6, 12.6), (9, 14.4)), up=10),
    'land': dict(hip=(0, 7.4), neck=(2, 14), near=((-5.4, 5), (-9, 8.2)), far=((5.2, 7.8), (10.6, 7.2)), arm=((-1.6, 10.2), (-5.2, 11.4)), off=((5.6, 12.6), (9, 14.4)), up=7),
    'stand': dict(hip=(0, 10.6), neck=(-0.1, 17.6), near=((-1.7, 6), (-2.7, 1)), far=((1.5, 6), (1.9, 1)), arm=((-3.4, 12.8), (-4.4, 8.8)), off=((3.3, 12.8), (4.3, 8.8)), tail=((-3, 21.4), (-4, 18.4), (-4, 15.2))),
    'lean': dict(hip=(-1.4, 10.6), neck=(3.3, 16.3), near=((-1.7, 6), (-2.7, 1)), far=((1.4, 6), (1.9, 1)), arm=((-0.4, 11.8), (-3.6, 8.6)), off=((1, 11.2), (2.6, 8.2)), head=('lean', (2, 2.4)), slim=0.85, tail=((2.4, 18.6), (0.6, 16.6), (-1.4, 14.6))),
    'bow': dict(hip=(-2, 10.4), neck=(4.7, 14), near=((-1.9, 6), (-2.7, 1)), far=((1.3, 6), (1.9, 1)), arm=((3.8, 10.4), (4, 6.8)), off=((5.8, 10.6), (6.2, 7)), head=('bow', (3, 0.9)), slim=0.78, tail=((4.6, 15.6), (2.8, 15), (0.4, 14))),
}


def rod(pts, r0, r1):
    """Samples inside a chain of tapering rods, and how far across it each lies toward the upper left light."""
    on, side = np.zeros(GX.shape, bool), np.zeros(GX.shape)
    n = len(pts) - 1
    for i, ((ax, ay), (bx, by)) in enumerate(zip(pts, pts[1:])):
        ux, uy = bx - ax, by - ay
        t = np.clip(((GX - ax) * ux + (GY - ay) * uy) / max(ux * ux + uy * uy, 1e-6), 0, 1)
        dx, dy = GX - ax - t * ux, GY - ay - t * uy
        r = r0 + (r1 - r0) * (i + t) / n
        new = dx * dx + dy * dy < r * r
        side = np.where(new, (-0.75 * dx + 0.66 * dy) / r, side)
        on |= new
    return on, side


def figure(who, pose, flip=False):
    """One fighter in one pose: {(column from the middle, rows above the ground): (ramp, step)}. The light stays on the left
    of the panel whichever way the figure faces."""
    W, P = WHO[who], POSES[pose]
    s = W['tall']
    sx = -1 if flip else 1

    def at(q):
        return (q[0] * sx, q[1] * s if q[1] > 1 else q[1])
    hip, neck = at(P['hip']), at(P['neck'])
    a0, a1 = W['arm']
    l0, l1 = W['leg']
    t0, t1 = (q * P.get('slim', 1) for q in W['trunk'])
    parts = []          # (samples, side, kind) back to front

    def leg(q, kind):
        knee, foot = at(q[0]), at(q[1])
        on, side = rod([hip, knee, (foot[0] + 0.15 * (knee[0] - foot[0]), foot[1] + 0.15 * (knee[1] - foot[1]))], l0, l1)
        dx, dy = foot[0] - knee[0], foot[1] - knee[1]
        if dy < -2.2:                     # a foot on the ground, or hanging, points ahead
            toe = (foot[0] + 1.5 * sx, foot[1] - 0.1)
        else:                             # a kicking foot: toes up
            toe = (foot[0] + 0.5 * sx * (1 if dx * sx > 0 else -1), foot[1] + (1.4 if dx * sx > 0 else 0.4))
        parts.append((on, side, kind))
        parts.append((rod([(foot[0] - (0.5 * sx if dy < -2.2 else 0), foot[1]), toe], 0.95, 0.75)[0], None, 'shoe'))

    def arm(q, kind, shoulder):
        elbow, hand = at(q[0]), at(q[1])
        cuff = 0.45 if who == 'her' else 0.5 if kind == 'arm' else 0.35
        near = (hand[0] + cuff * (elbow[0] - hand[0]), hand[1] + cuff * (elbow[1] - hand[1]))
        parts.append((rod([hand, hand], 1.0, 1.0)[0], None, 'hand' if kind == 'arm' else 'hand2'))
        if who == 'her':
            parts.append((*rod([shoulder, elbow, near], a0, a1), kind))
        else:                             # white on white: his forearm is a part of its own, so that it stands off the upper arm
            parts.append((*rod([shoulder, elbow], a0, a1), kind))
            parts.append((*rod([elbow, near], a1, 1.05), 'fore' if kind == 'arm' else 'fore2'))
    d = math.hypot(neck[0] - hip[0], neck[1] - hip[1])
    ux, uy = (neck[0] - hip[0]) / d, (neck[1] - hip[1]) / d
    top = (neck[0] - 1.6 * ux, neck[1] - 1.6 * uy)
    arm(P['off'], 'off', (top[0] + 1.0 * uy * sx, top[1] - 1.0 * ux * sx))
    leg(P['far'], 'far')
    leg(P['near'], 'leg')
    parts.append((*rod([(hip[0] - 0.8 * ux, hip[1] - 0.8 * uy), top], t1, t0), 'trunk'))
    along = (GX - hip[0]) * ux + (GY - hip[1]) * uy
    band = parts[-1][0] & (np.abs(GY - hip[1] - 1.1 if who == 'him' and 'slim' not in P else along - 1.2) < 0.75)          # his lies level but in the bow
    parts.append((band, None, 'sash'))
    arm(P['arm'], 'arm', (top[0] - 1.0 * uy * sx, top[1] + 0.6 * ux * sx))
    # a pixel goes to the part that shows most in it
    owner = np.full(GX.shape, -1)
    side = np.zeros(GX.shape)
    for i, (on, sd, _) in enumerate(parts):
        owner[on] = i
        if sd is not None:
            side[on] = sd[on]
    blocks = owner.reshape(HIGH, SUB, WIDE, SUB).transpose(0, 2, 1, 3).reshape(HIGH, WIDE, -1)
    sides = side.reshape(HIGH, SUB, WIDE, SUB).transpose(0, 2, 1, 3).reshape(HIGH, WIDE, -1)
    grid = {}
    for r in range(HIGH):
        for c in range(WIDE):
            b = blocks[r, c]
            if (b >= 0).sum() < 0.46 * SUB * SUB:
                continue
            count = np.bincount(b[b >= 0], minlength=len(parts))
            i = int(count.argmax())
            grid[(c - MID, HIGH - 1 - r)] = (i, float(sides[r, c][b == i].mean()))
    out = {}
    order = {'off': 0, 'far': 0, 'fore2': 0.5, 'leg': 1, 'trunk': 2, 'arm': 3, 'fore': 4}
    for (x, y), (i, sd) in grid.items():
        kind = parts[i][2]
        if kind == 'shoe':
            out[(x, y)] = W['shoe']
        elif kind in ('hand', 'hand2'):
            out[(x, y)] = ('fm_dojo_skin', W['skin'] + (0.6 if kind == 'hand' else -0.6))
        elif kind == 'sash':
            out[(x, y)] = (W['sash'], 5.6 if (x - 1, y) in grid else 7.0)
        else:
            back = kind in ('off', 'far')
            name, main, dark, lit = W['legs'] if kind in ('leg', 'far') else (W['coat'], W['main'], W['shade'], W['lit'])
            step = dark + 0.8 if back else main
            if kind in ('fore', 'fore2'):
                step = lit - (0.0 if kind == 'fore' else 1.0)
            elif sd > 0.45 and not back:
                step = lit
            elif sd < -0.45:
                step = dark
            # a seam where a nearer part lies over this one
            for q in ((x, y + 1), (x - 1, y), (x + 1, y)):
                if q in grid and parts[grid[q][0]][2] in order and order[parts[grid[q][0]][2]] > order[kind]:
                    step = dark - (0.6 if back else 1.4 if who == 'him' and kind not in ('leg', 'far') else 0.0)
            out[(x, y)] = (name, step)
    # the sash's loose end hangs at the side of the hip, at her back
    knot = [q for q, v in out.items() if v[0] == W['sash']]
    if knot and who == 'her' and pose not in ('stand', 'lean', 'bow'):
        x = (max if flip else min)(q[0] for q in knot)
        y = min(q[1] for q in knot if q[0] == x)
        for p in ((x, y - 1), (x, y - 2)):
            out[p] = (W['sash'], 4.4)
    # the braid, then the head over it
    if who == 'her':
        pts = [at(q) for q in P['tail']]
        head0 = (neck[0] + P.get('head', ('', (0.3, 3)))[1][0] * sx, neck[1] + (P['head'][1][1] if 'slim' in P else 3) * s)
        chain = [head0] + pts
        for (ax, ay), (bx, by) in zip(chain, chain[1:]):
            for t in np.linspace(0, 1, 8):
                out[(int(math.floor(ax + (bx - ax) * t)), int(math.floor(ay + (by - ay) * t)))] = W['hair']
        out[(int(math.floor(pts[-1][0])), int(math.floor(pts[-1][1])))] = ('fm_dojo_coral', 5.0)
    kind, (hx, hy) = P.get('head', ('level', (0.4, 3.1)))
    rows = HEADS[who][kind]
    w = len(rows[0])
    ink = dict(h=W['hair'], s=('fm_dojo_skin', W['skin']), z=('fm_dojo_skin', W['skin'] - 1.6), m=('fm_dojo_skin', W['skin'] - 2.0), e=('fm_dojo_dark', 0.4))
    x0 = int(math.floor(neck[0] + hx * sx - w / 2 + 0.5))
    y0 = int(math.floor(neck[1] + hy * s + len(rows) / 2 - 0.5 + 0.5)) - 1
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch in ink:
                out[(x0 + i, y0 - j)] = ink[ch]
    return {(x, y + P.get('up', 0)): v for (x, y), v in out.items()}


# ---- the story

# the story in 24 steps from frame 0: (pose, column, facing left). She moves on the even frames and he on
# the odd ones, so that each holds a pose for two frames and the two never change together
HER = [('kick', 24, 0), ('kick', 24, 0), ('guard2', 19, 0), ('fly', 19, 0), ('fall', 19, 0), ('guard2', 19, 0)] + [('guard', 19, 0)] * 8
HER += [('stand', 21, 0), ('lean', 21, 0)] + [('bow', 21, 0)] * 4 + [('lean', 21, 0), ('stand', 21, 0), ('guard', 19, 0), ('chamber', 24, 0)]
HIM = [('ready', 53, 1)] * 8 + [('guard2', 53, 1), ('leap', 53, 1), ('land', 53, 1), ('guard2', 53, 1), ('ready', 53, 1), ('ready', 53, 1)]
HIM += [('stand', 55, 1), ('lean', 55, 1)] + [('bow', 55, 1)] * 4 + [('lean', 55, 1), ('stand', 55, 1), ('ready', 53, 1), ('ready', 53, 1)]


# ---- the courtyard

PLAN = {
    True: dict(sun=5.7, falls=(35, 22), foot=57, horizon=24.0, sky=[(0, 1.6), (14, 3.4), (24, 5.6), (34, 7.4)], ground=36,
               hall=dict(ridge=9, eave=21, sill=34, left=-8, right=43, top=33, posts=(2, 12, 24, 36), door=(14, 23)),
               wall=(40, 64, 28, 36), hills=[(38, 26), (46, 23), (53, 25), (64, 21)],
               trunk=[(55.5, 42), (55, 36), (53.5, 28), (50, 20), (45, 13)], limb=[(54.5, 32), (58, 24), (62, 17)],
               crown=[(60, 4, 9), (50, 5, 9), (42, 7, 6.5), (62, 14, 8), (53, 13, 8), (45, 14, 5.5), (58, 21, 6), (40, 12, 4)]),
    False: dict(sun=5.25, falls=(36, 34), foot=59, horizon=29.0, sky=[(0, 0.4), (12, 1.0), (22, 2.0), (28, 3.6), (34, 6.4)], ground=41,
                hall=dict(ridge=27, eave=33, sill=40, left=-6, right=40, top=34, posts=(3, 12, 22, 33), door=(13, 21)),
                wall=(36, 64, 35, 41), hills=[(38, 32), (46, 29), (53, 31), (64, 28)],
                trunk=[(57, 44), (57, 40), (56, 34), (58, 24)], limb=[(56, 36), (52, 33), (49, 30)],
                crown=[(61, 9, 7.5), (54, 14, 6), (63, 17, 7), (52, 21, 5.5), (59, 23, 6.5), (54, 27, 4.5), (48, 28, 4), (63, 29, 4)]),
}
TALL = 1.25          # the post, in metres


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi > YY) != (yj > YY)) & (XX < (xj - xi) * (YY - yi) / (yj - yi) + xi)
        j = i
    return on


def hall(T, H):
    """A plain timber hall: a hipped roof of slate-blue tiles over honey boards, a wide open doorway, a stone step."""
    r0, r1 = H['ridge'], H['eave']
    u = np.clip((YY - r0) / (r1 - r0), 0, 1)
    right = H['right'] - (r1 - r0) * 0.95 * (1 - u) ** 1.35
    roof = (YY >= r0) & (YY <= r1) & (XX <= right)
    fan = (XX - 14) / (0.80 + 0.20 * u)          # the rows of tiles run down and a little outward
    s = np.where(np.mod(np.floor(fan), 3) == 0, 2.6, 4.4) + 0.8 * (XX < 12) - 0.8 * (u > 0.72)
    T.put(roof, 'fm_dojo_tile', whole(s, 1))
    T.put(roof & (YY < r0 + 1), 'fm_dojo_tile', 6.6)
    T.put(roof & (XX > right - 1.2), 'fm_dojo_tile', 2.0)
    T.put(roof & (YY == r1), 'fm_dojo_tile', np.where(np.mod(XX, 4) == 3, 5.6, 7.0))
    wall = (YY > r1) & (YY <= H['sill']) & (XX <= H['right'] - 4)
    T.put(wall, 'fm_dojo_wood', np.where(np.mod(XX, 3) == 1, 4.6, 5.6))
    a, b = H['door']
    inside = wall & (XX >= a) & (XX <= b)
    T.put(inside, 'fm_dojo_wood', whole(0.6 + 2.6 * np.clip((YY - H['sill'] + 3) / 3, 0, 1), 1))
    for x in H['posts']:
        for c in range(2 if r1 - r0 > 8 else 1):
            T.put(wall & (XX == x + c), 'fm_dojo_wood', 7.4 if c == 0 else 3.4)
    T.put(wall & (YY <= r1 + (2 if r1 - r0 > 8 else 1)), 'fm_dojo_wood', 1.6)
    T.put((YY > H['sill']) & (YY <= H['sill'] + 1) & (XX <= H['right'] - 2), 'fm_dojo_plaster', 6.4)
    T.put((YY > H['sill'] + 1) & (YY <= H['sill'] + 2) & (XX <= H['right'] - 2), 'fm_dojo_plaster', 2.4)


def maple(T, P):
    """The great maple: a forked trunk, then ragged clouds of leaves, gold toward the sun on the left, crimson below."""
    for pts, w in ((P['limb'], 1.6), (P['trunk'], 3.4)):
        ys = [q[1] for q in pts][::-1]
        xs = [q[0] for q in pts][::-1]
        c = np.interp(YY, ys, xs)
        half = w / 2 * np.interp(YY, [ys[0], ys[-1] - 4, ys[-1]], [0.6, 1.0, 1.5])
        on = (YY >= ys[0]) & (YY <= ys[-1]) & (np.abs(XX - c) <= half)
        T.put(on, 'fm_dojo_bark', np.where(XX < c - half + 1.1, 7.0, np.where(XX > c + half - 1.3, 2.0, 4.0)))
    before = T.copy()
    for k, (x, y, r) in enumerate(P['crown']):
        d = np.hypot(XX - x, 1.15 * (YY - y)) / r + 0.55 * (vn(XX, YY, 1.7, 3 + k) - 0.5)
        own = (0.62 * (XX - x) + 0.78 * (YY - y)) / r + 0.7 * (vn(XX, YY, 1.6, 23 + k) - 0.5)
        T.put(d < 1, 'fm_dojo_maple', np.select([own < -0.62, own < -0.2, own < 0.25, own < 0.62], [8.2, 6.4, 4.6, 2.8], 1.2))
    on = np.pad(T.name == T.index('fm_dojo_maple'), 1, mode='edge').astype(int)          # no loose specks round the crown
    near = sum(on[1 + b:N + 1 + b, 1 + a:N + 1 + a] for a in (-1, 0, 1) for b in (-1, 0, 1))
    stray = (on[1:-1, 1:-1] == 1) & (near < 5)
    T.put((on[1:-1, 1:-1] == 0) & (near > 6), 'fm_dojo_maple', 4.6)          # nor pinholes in it
    T.step[stray], T.name[stray] = before.step[stray], before.name[stray]


def post_at(P):
    """Where the post stands: 2.9 m from the middle of the yard, behind and to the left, seen by one small camera."""
    turn = math.radians(-64.3)
    s = 13 * 5.9 / (5.9 + 2.9 * math.cos(turn))
    return 32 + 2.9 * math.sin(turn) * s, P['horizon'] + (P['foot'] - P['horizon']) / 13 * s, s


def post(T, P, shade):
    x, y, s = post_at(P)
    x0, foot, tall = int(round(x - 1.5)), int(round(y)), int(round(TALL * s))
    for j in range(tall):
        for c in range(3):
            if j == tall - 1 and c != 1:
                continue
            name, step = 'fm_dojo_wood', (7.4, 5.4, 2.6)[c]
            if tall - 6 <= j <= tall - 4:          # a band of pale rope
                name, step = 'fm_dojo_plaster', step - 1.0
            T.dot(x0 + c, foot - j, name, step)
        for c in range(3):
            q = (int(round(x0 + c + 0.95 * j)), int(round(foot + 0.2 * j)))
            if 0 <= q[0] < N and 0 <= q[1] < N:
                shade[q[1], q[0]] = True


def earth(T, P):
    """Swept earth: plain in the sun, a little deeper toward us, with the broom's wide faint arcs."""
    top = P['ground']
    d = np.hypot((XX - 32) / 1.0, (YY - P['foot'] + 3) * 3.0)
    s = P['sun'] - 0.5 * (np.mod(d + 1.5 * vn(XX, YY, 7, 5), 11) < 1.6) + 0.5 * (YY < top + 3)
    T.put(YY > top, 'fm_dojo_earth', whole(s - 1.3 * (YY > 60.5 + 1.2 * vn(XX, 0 * XX, 5, 3)), 2))


def still(art):
    P = PLAN[art]
    T = Tones()
    s = np.interp(YY, *zip(*P['sky']))
    T.put(YY < N, 'fm_dojo_sky', whole(s, 4))
    crest = np.interp(XX, *zip(*P['hills'])) + 1.5 * (vn(XX, 0 * XX, 2.5, 8) - 0.5)
    T.put(YY >= crest, 'fm_dojo_tile', whole(6.4 + 0.8 * (vn(XX, YY, 3, 4) > 0.6), 1))
    a, b, r0, r1 = P['wall']
    on = (XX >= a) & (XX < b)
    T.put(on & (YY >= r0) & (YY <= r1), 'fm_dojo_plaster', np.where(YY > r1 - 2, 3.6, 5.2))
    T.put(on & (YY == r0 - 1), 'fm_dojo_tile', np.where(np.mod(XX, 3) == 0, 3.0, 5.4))
    T.put(on & (YY == r0), 'fm_dojo_tile', 2.0)
    hall(T, P['hall'])
    earth(T, P)
    T.put((YY > P['ground']) & (YY <= P['ground'] + np.where(XX < P['hall']['right'] - 2 + 2 * (YY - P['ground']), 4, 1)), 'fm_dojo_earth', 4.2)          # the hall's own shadow
    shade = np.zeros((N, N), bool)
    G = T.copy()
    post(G, P, shade)
    T.step = np.where(shade & (YY > P['ground'] + 1), T.step - 1.6, T.step)
    maple(T, P)
    post(T, P, shade)
    return T


# ---- the leaves

def ground_leaves(art):
    """Leaves lying on the earth: hand-counted scatter, thick under the tree, thin where they fight. (column, row, step)"""
    P, out = PLAN[art], []
    for x0, y0, n in ((9, P['ground'] + 5, 3), (60, P['ground'] + 12, 8), (3, P['foot'] - 1, 5), (56, 61, 6), (26, P['ground'] + 3, 2), (28, 62, 3)):
        for i in range(n):
            u, v = (float(_hash(float(i + x0), q, 7)) - 0.5 for q in (1.0, 2.0))
            x, y = int(x0 + 13 * u), int(y0 + 4 * v)
            if y > P['ground'] + 1:
                out += [(x + c, y, (3.2, 5.0, 7.0, 4.2)[i % 4]) for c in range(1 + i % 2)]
    return out


LEAVES, SEED = 60, 26


def whirl(art):
    """The leaves that fly: each rises from its own spot, goes once round the two in a slow spiral and settles where it lay.
    (home angle, radius, height, first pose, poses, step)"""
    out = []
    for i in range(LEAVES):
        u, v, w = (float(_hash(float(i), q, SEED)) for q in (1.0, 2.0, 3.0))
        j = (i + 0.7 * u) / LEAVES
        out.append((2 * math.pi * (1.6 * j + 0.04 * v), 18 + 10 * j + 8 * (w - 0.5), (4 + 34 * j + 9 * (v - 0.5)) * (1.0 if art else 0.78), -6 + int(4 * u), 32 + int(4 * v), (8.4, 6.4, 7.8, 4.6, 8.6, 6.8)[i % 6]))
    return out


# leaves that would flash past just where one of the two is about to be: {art: {pixel: the frames without them}}
LEFT_OUT = {
    False: {(32, 41): (10,)},
    True: {},
}


def leaf_at(art, L, p):
    """(column, row, in the air, on the far side) of a flying leaf at frame p."""
    turn, r, high, start, long, _ = L
    t = np.clip((p - start) / long, 0, 1)
    e = t * t * (3 - 2 * t)
    a = turn + 2 * math.pi * e
    up = high * math.sin(math.pi * t) ** 0.6
    r = r * (1 - 0.25 * math.sin(math.pi * t))
    foot = PLAN[art]['foot']
    return 32 + r * math.cos(a), foot - 2 + 0.20 * r * math.sin(a) + 5 * (r * 7.3 % 1 - 0.5) - up, 0 < t < 1, math.sin(a) < 0


SHOES = {W['shoe'] for W in WHO.values()}
_FEET = set()


def feet():
    """Where a foot stands at any time of the loop and three pixels round it, as (column, row from the feet's row): no leaf
    lies there, so none comes and goes under a step."""
    if not _FEET:
        for who, track in (('her', HER), ('him', HIM)):
            for pose, x, flip in set(track):
                _FEET.update((x + c + a, b - r) for (c, r), v in figure(who, pose, bool(flip)).items() if v in SHOES and r < 3 for a in range(-3, 4) for b in range(-3, 4))
    return _FEET


def under(k):
    """The pixels right below him while he is in the air, as (column, row from the feet's row): no leaf is there."""
    pose, x, flip = HIM[(k - 1) // 2 % len(HIM)]
    if pose not in ('leap', 'land'):
        return set()
    low = {}
    for c, r in figure('him', pose, bool(flip)):
        low[x + c] = min(r, low.get(x + c, r))
    return {(x, -r) for x, top in low.items() for r in range(-3, top)}


_UNDER = set().union(*(under(k) for k in range(FRAMES)))          # nor does one lie there at any time
_STILL = {}


def scene(art, k):
    """One frame as a picture: k is the frame."""
    if art not in _STILL:
        _STILL[art] = still(art), ground_leaves(art), whirl(art)
    T, lying, flying = _STILL[art]
    T = T.copy()
    P = PLAN[art]
    ground = T.name == T.index('fm_dojo_earth')
    people = []
    for who, track, step in (('her', HER, k // 2), ('him', HIM, (k - 1) // 2)):
        pose, x, flip = track[step % len(track)]
        people.append({(x + c, P['foot'] - r): v for (c, r), v in figure(who, pose, bool(flip)).items()})
    shade = np.zeros((N, N), bool)
    for f in people:
        for (x, y) in f:
            h = P['foot'] - y
            q = (int(round(x + 0.95 * h)), int(round(P['foot'] + 0.2 * h)))
            if 0 <= q[0] < N and 0 <= q[1] < N:
                shade[q[1], q[0]] = True
    T.step = np.where(shade & ground, np.minimum(T.step, P['sun'] - 1.2), T.step)
    taken = set().union(*people)
    for f in people:          # nor within three pixels of a hand or a foot
        taken |= {(x + a, y + b) for (x, y), v in f.items() if v[0] == 'fm_dojo_skin' or v in SHOES for a in range(-3, 4) for b in range(-3, 4)}
    for f in people:          # no leaf beside a face
        top = min(y for _, y in f)
        taken |= {(x + a, y + b) for x, y in f if y < top + 6 for a in range(-3, 4) for b in range(-4, 4)}
    for x, y, s in lying:
        if (x, y) not in taken and (x, y - P['foot']) not in feet() | _UNDER:
            T.dot(x, y, 'fm_dojo_maple', s)
    bare = T.copy()
    below = under(k)
    for i, L in enumerate(flying):
        p = (k + i % 2) // 2 * 2 - i % 2          # half of the leaves move on even frames, half on odd ones
        p -= FRAMES * (p >= 36)
        x, y, air, _ = leaf_at(art, L, p)
        x, y = int(round(x)), int(round(y))
        if not art and y < 29 and 9 < x < 55:
            continue
        for q in ([(x, y), (x + 1, y - (p // 2 % 2))] if air and i % 2 else [(x, y)]):
            if q not in taken and (q[0], q[1] - P['foot']) not in (below if air else feet() | _UNDER) and k not in LEFT_OUT[art].get(q, ()):
                T.dot(*q, 'fm_dojo_maple', L[5])
    q = (k - 30) % FRAMES // 2          # the one leaf that falls while they stand on guard
    if 0 <= q < 9:
        x, y = P['falls'][0] + int(round(2.2 * math.sin(0.9 * q))), P['falls'][1] + int(round(q * (P['foot'] + 2 - P['falls'][1]) / 8))
        for c in (0, 1):
            if (x + c, y) not in taken and (x + c, y - P['foot']) not in below:
                T.dot(x + c, y, 'fm_dojo_maple', 6.4 + c)
    for f in people:
        for (x, y), v in f.items():
            T.dot(x, y, *v)
    im = np.zeros((N, N, 3))
    T.lay(im)
    # a leaf that would make a small cross with what is round it is left out
    loose = ((T.step != bare.step) | (T.name != bare.name)) & (T.name == T.index('fm_dojo_maple'))
    g = im @ np.array([0.299, 0.587, 0.114])
    plain = np.zeros((N, N, 3))
    bare.lay(plain)
    for y in range(1, N - 1):
        for x in range(1, N - 1):
            arms = [(y, x), (y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)]
            if any(loose[q] for q in arms):
                a = [g[q] for q in arms]
                b = [g[y + j, x + i] for j in (-1, 1) for i in (-1, 1)]
                if min(a) > max(b) + 8 or max(a) < min(b) - 8:
                    for q in arms:
                        if loose[q]:
                            im[q], loose[q] = plain[q], False
                            g[q] = im[q] @ np.array([0.299, 0.587, 0.114])
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        F = np.stack([np.clip(scene(art, k), 0, 255).round() for k in range(FRAMES)])
        light = pk.lightness(list(F))
        for y in range(N):
            for x in range(N):          # where two movers follow each other too closely, a visit of one frame is left out
                at = pk._peaks(light[:, y, x], 8.0)
                if len(at) > 1 and min((b - a) % FRAMES for a, b in zip(at, at[1:] + at[:1])) < 3:
                    for k in range(FRAMES):
                        if abs(light[k - 1, y, x] - light[(k + 1) % FRAMES, y, x]) < 10:
                            seen, times = np.unique(F[:, y, x], axis=0, return_counts=True)
                            F[k, y, x] = seen[times.argmax()]          # what is there most of the loop
        _CACHE[art] = F
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'dojo')


if __name__ == '__main__':
    skies = {'afternoon': [(y, pk.shade('fm_dojo_sky', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
