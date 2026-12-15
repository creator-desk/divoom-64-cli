"""mount-st-helens: Mount St. Helens, in the Washington series.

The picture. Mount St. Helens from the north on a late-spring day: a broad, low, broken volcano. Its near wall is gone, so
we look straight into a wide horseshoe crater under a ragged rim, with a rounded lava dome on its floor and a fan of pale
pumice spilling out toward us. The sun is on the left: the left arm's inner wall is in violet shade, the right arm's is
lit. Old snow lies in streaks in the gullies. On the plain below, a stream has cut a winding gully through the ash, low
thickets of young alder are spreading, lupines flower near us, and elk cross in a loose line.

The story, once a loop (48 frames at 200 ms). One wisp of steam rises slowly from the dome, leans with the wind, thins and
thickens again. A cloud's shadow slides over the mountain and the plain from left to right. The elk walk and graze by
turns, each to the place of the one ahead of it, as one leaves on the right and one comes in on the left, so the last
frame runs into the first. Frame 0: no shadow, three elk, one of them grazing. The light and the steam move on the
series' three-frame beat (two frames that may change and a third that holds); each elk moves once every three frames.

The face. The same mountain from further back, right of the middle, so that the steam blows clear of the clock into the
right-hand margin; nothing at x 10-54 above row 28 changes.

Text: the series' dark pair on the pale day sky. The small helpers (colours, whole, vn, ease, beat) and the wa_sky,
wa_cloud, wa_snow, wa_grass, wa_water and wa_tulip_purple ramps are the opener's (skagit_tulips.py). This design's own:
- mountain: the volcano from hand-placed lines (skyline, the two arms, the ridges on each face), shaded by `faces`;
- plain, gully, thicket, lupine: the ground; ELK, WALK and herd: the elk and when each of them steps;
- steam and shadow: the two slow movers, the shadow as steps down each material's own ramp.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mount-st-helens'
FRAMES, SPEED = 48, 200
META = {"title": "Mount St. Helens", "category": "nature",
        "description": "Steam drifts from the dome in the open crater of Mount St. Helens as elk cross the plain below, "
                       "green again with young alder. #washington #mountsthelens #pixelart"}
# the series' pair, from the opener: dark on a pale sky, at relative luminance 0.275 or more
TEXT = ('#0A2440', '#520832')

pk.register_ramps({
    # the opener's ramps
    'wa_sky': pk.make_ramp(['#39508E', '#5580BE', '#82B0DC', '#B2D2EA', '#DCE8E6', '#FAEDC6', '#FFE39C']),
    'wa_cloud': pk.make_ramp(['#3A3868', '#5C5C94', '#8486BA', '#AEB0D8', '#D6D2E6', '#F8EADC', '#FFF8E8']),
    'wa_snow': pk.make_ramp(['#39487C', '#5A70AC', '#88A2D4', '#B8CAEA', '#EEDCE6', '#FFEADB', '#FFFCF2']),
    'wa_grass': pk.make_ramp(['#0E3440', '#17563F', '#2C8046', '#62AE48', '#A8D45E', '#E8F29C']),
    'wa_water': pk.make_ramp(['#12304E', '#1F5874', '#4488A0', '#84B8C8', '#C4DEE4', '#FAF6E2']),
    'wa_tulip_purple': pk.make_ramp(['#2C1456', '#4C2086', '#7634B4', '#A258D4', '#CE92EC', '#F2D2FA']),
    # the volcano's broken rock: violet-slate shade (0-3), lilac ash (4-5), warm ash grey (6-7), pumice in the sun (8-10)
    'wa_helens_rock': pk.make_ramp(['#2E2C54', '#4A4672', '#6F6890', '#9A8CA2', '#C2ACA6', '#E4CDB4', '#FBEBD0']),
    # the pumice plain: lilac hollows (0-3), ash (4-6), pale warm pumice (7-10)
    'wa_helens_plain': pk.make_ramp(['#544A6C', '#7E6E86', '#A8948F', '#CBB598', '#E6D3AC', '#F8ECCB']),
})


# ---- the series' small helpers, as in the opener

def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1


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


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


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

# ---- the mountain, in the art version's pixels: every line below is mapped onto the face by PLAN's place and size

SKYLINE = [(-30, 35), (-12, 31.4), (-4, 28.8), (2, 26.2), (6, 23.8), (9, 21.4), (12, 18.4), (14, 16.2), (16, 14.6), (18, 12.6), (20, 11.4), (22, 11),
           (23, 12.4), (25, 12.2), (27, 13.8), (29, 13.2), (31, 14.6), (33, 14), (35, 15.2), (37, 14.4), (39, 15.4), (41, 14.2), (43, 14), (45, 12.6),
           (48, 12.2), (51, 11.4), (53, 12), (55, 13.6), (58, 16.4), (61, 19.2), (65, 22.4), (71, 25.6), (82, 29.6)]
LEFT_EDGE = [(20, 10), (19.5, 14), (18, 19), (17.5, 24), (16, 28), (13.5, 32), (10, 36), (6, 41)]               # the near edge of the left arm
LEFT_FOOT = [(23.5, 10), (25, 15), (26.5, 20), (27, 24), (26, 27), (23.5, 31), (19, 35), (13, 40)]               # where its inner wall meets the floor
RIGHT_EDGE = [(52, 10), (52, 14), (53, 18), (53.5, 22), (55.5, 26), (58, 30), (61.5, 34), (67, 40)]
RIGHT_FOOT = [(48, 10), (47, 15), (46, 20), (46, 24), (47.5, 27), (50, 30), (54, 34), (60, 39)]
FLOOR = [(24, 25), (30, 25.4), (36, 24.6), (41, 25), (48, 25)]                                                   # the far wall's foot
# ridges down each face: points (x, row), the sun's side of each is lighter
FLANK_L = [[(17, 13), (13, 20), (7, 28), (1, 38)], [(19.5, 13), (17, 20), (12, 29), (6, 38)], [(10, 20), (4, 26), (-6, 33)], [(11, 25), (4, 33), (-3, 39)],
           [(-4, 29), (-14, 36)]]
FLANK_R = [[(55, 13.6), (58, 20), (62, 27), (69, 35)], [(53, 14), (56, 23), (60, 30), (66, 38)], [(61, 19), (66, 25), (73, 31)], [(59, 24), (65, 31), (71, 37)]]
WALL_L = [[(22, 12), (23, 18), (22, 24), (19, 30)], [(24.5, 14), (26, 20), (25.5, 25)], [(20, 19), (19.5, 25), (16, 32)]]
WALL_B = [[(28.5, 13), (29, 18), (31, 25)], [(32.5, 14), (33, 19), (32.5, 25)], [(37, 15), (36, 19), (37, 25)], [(40.5, 15), (41, 18), (39.5, 25)], [(44.5, 13), (43, 19), (43.5, 25)]]
WALL_R = [[(50.5, 12), (49.5, 18), (48, 24)], [(52, 16), (51, 21), (50.5, 26), (53, 31)], [(53.5, 22), (53, 27), (56, 32)]]
# old snow left in the gullies: points (x, row, width)
SNOW = [[(16, 15.5, 1.4), (13, 20, 1.6), (10, 24, 1)], [(9, 23, 1), (5, 27, 1.5), (0, 30, 1)], [(16, 22, 1), (12.5, 27, 1.5), (9, 31, 1)],
        [(55, 16, 1), (57, 20, 1.6), (60, 25, 1)], [(60, 20, 1), (63, 24, 1.6), (66, 27, 1)], [(57, 26, 1), (60, 30, 1.4)],
        [(31, 16, 1), (31.5, 20, 1.5), (32, 22, 1)], [(39, 17, 1), (38.5, 19, 1.4)], [(24.4, 16, 1), (24, 19, 1.4)], [(21, 24, 1), (19, 28, 1.4)]]
# the lava dome, drawn by hand: a dark to i bright
DOME = {True: ['....hhgf......',
               '..hiihgffe....',
               '.hiihgffede...',
               '.hihggfeeddc..',
               'hhgfggfeddcc..',
               'hggfffgedddcb.',
               'ggffeeedddccbb',
               '.gffee.edcccb.',
               '...fe....dc...'],
        False: ['...hhgf....',
                '.hiigffed..',
                '.hihgfeedc.',
                'hhggffedcc.',
                'gffgeeddccb',
                '.ff.eedcc..']}
RILLS = [(31, 25, 37), (36, 34.5, 34), (39, 42, 38), (44, 51, 36)]   # x at row 30 and at row 40, last row


def at(pts, y):
    return np.interp(y, [p[1] for p in pts], [p[0] for p in pts])


def faces(X, Y, ridges, lit, shade, seed, fall=0.3, grow=0.16):
    """A rock face as steps: left of its nearest ridge it looks to the sun, right of it away."""
    best, side = np.full(X.shape, 99.0), np.zeros(X.shape)
    for i, pts in enumerate(ridges):
        d = X - at(pts, Y) - 1.2 * (vn(Y, 0 * Y + 9 * i, 2.8, seed + i) - 0.5)
        near = np.abs(d) + 30 * (Y < pts[0][1]) + 30 * (Y > pts[-1][1] + 1)
        side, best = np.where(near < best, d, side), np.minimum(near, best)
    s = np.where(side <= 0, lit - fall * np.minimum(best, 6), shade + grow * np.minimum(best, 8))
    s = np.where(best > 25, (lit + shade) / 2, s)
    return s + 1.1 * (vn(X + 0.7 * Y, 1.3 * Y, 2.4, seed + 20) - 0.5)


class Scene:
    """A painting kept as ramp and step for each pixel, so that a cloud's shadow can be laid along each ramp."""

    def __init__(self):
        self.step, self.name, self.names = np.zeros((N, N)), np.full((N, N), -1), []

    def put(self, on, name, step):
        if name not in self.names:
            self.names.append(name)
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.names.index(name)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            on = np.zeros((N, N), bool)
            on[y, x] = True
            self.put(on, name, step)

    def lay(self, im, lift):
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step + lift, 2))[on]


def mountain(t, P):
    s = P['size']
    X, Y = (XX - P['x']) / s, (YY - P['y']) / s
    top = np.round(P['y'] + s * np.interp(X, [p[0] for p in SKYLINE], [p[1] for p in SKYLINE]))
    on = YY >= top
    le, lf, rf, re = (at(p, Y) for p in (LEFT_EDGE, LEFT_FOOT, RIGHT_FOOT, RIGHT_EDGE))
    lf, rf = np.maximum(le, lf), np.minimum(rf, re)
    R = 'wa_helens_rock'
    low = ease((Y - 24) / 14)
    t.put(on & (X < le), R, whole(faces(X, Y, FLANK_L, 9.0, 5.6, 3) - 0.6 * low))
    t.put(on & (X > re), R, whole(faces(X, Y, FLANK_R, 5.2, 2.6, 5) + 1.6 * low))
    floor = np.interp(X, [p[0] for p in FLOOR], [p[1] for p in FLOOR])
    inside = on & (X >= le) & (X <= re)
    back = inside & (Y < floor) & (X > lf - 1) & (X < rf + 1)
    b = faces(X, Y, WALL_B, 4.6, 2.6, 7, 0.25, 0.1) + 4.0 * ease((X - 31.5 - 0.35 * (25 - Y)) / 16)     # out of the left rim's shade into the sun
    b = b - 1.7 * ease((Y - 16.5) / 4) * ease((40.5 - X) / 4) * ease((X - 30) / 3)        # the hollow behind the dome
    bed = np.abs(Y - 18.6 - 0.10 * (X - 35) - 0.8 * (vn(X, 0 * X, 3, 70) - .5)) < 0.5
    t.put(back, R, whole(b - 1.2 * bed))
    ground = inside & (Y >= floor)
    fan = (X - 36) / np.maximum(6, Y - 12)                 # streaks that spread from the mouth
    t.put(ground, 'wa_helens_plain', whole(7.2 + 2.0 * (vn(fan * 17, Y * 0.22, 1.7, 31) - 0.5) - 2.6 * ease((X * 0.4 + 23 - Y) / 6 + 0) * 0))
    # the crater's floor is dark broken rock; below the dome it spills out as pale pumice
    t.put(ground & (Y < 28.6 + 2.2 * (vn(X, 0 * X, 3, 34) - 0.5)), R, whole(2.6 + 2.2 * ease((X - 38) / 5) + 1.2 * (vn(X, Y, 2.4, 35) - 0.5)))
    t.put(inside & (X <= lf) & ~back, R, whole(faces(X, Y, WALL_L, 4.0, 1.4, 9, 0.4, 0.22) + 1.0 * low))
    t.put(inside & (X >= rf) & ~back, R, whole(faces(X, Y, WALL_R, 9.2, 6.2, 11) - 0.5 * low))
    shade = ground & (X < lf + 4.5 - 0.14 * (Y - 24)) & (X > lf)       # the left wall's shadow on the floor
    t.put(shade, 'wa_helens_plain', 3.0)
    for i, pts in enumerate(SNOW):                         # old snow
        w = np.interp(Y, [p[1] for p in pts], [p[2] for p in pts])
        d = X - np.interp(Y, [p[1] for p in pts], [p[0] for p in pts])
        sn = on & (Y >= pts[0][1]) & (Y <= pts[-1][1]) & (np.abs(d) <= w / 2 + 0.1)
        t.put(sn & (X < le), 'wa_snow', 9.0)
        t.put(sn & (X >= le), 'wa_cloud', np.where(X < le, 9.0, np.where(X > re, 6.0, 5.6)))
    for x0, x1, reach in RILLS:                            # dry rills that run down the apron from the dome's foot
        d = X - (x0 + (x1 - x0) * (Y - 30) / 10.0) - 1.4 * (vn(Y, 0 * Y + x0, 2.6, 33) - 0.5)
        t.put(ground & ~shade & (Y > 29.5) & (Y < reach) & (np.abs(d) < 0.5), 'wa_helens_plain', 5.4)
    cx, cy = (36.8 * s + P['x'], 28.6 * s + P['y'])
    t.put(ground & (np.hypot((XX - cx - 6 * s) / (5.2 * s), (YY - cy) / 1.7) < 1), 'wa_helens_plain', 3.4)
    rows = DOME[P['art']]                                  # the dome, each letter a step of the rock
    x0, y0 = int(round(cx - len(rows[0]) / 2)), int(round(cy)) - len(rows) + 2
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                t.dot(x0 + i, y0 + j, R, 'abcdefghi'.index(ch) + 1)


# ---- the plain

def plain(t, P):
    y0 = P['foot']
    edge = y0 + 1.6 * (vn(XX, 0 * XX, 7, 41) - 0.5)
    on = YY >= np.round(edge)
    z = np.clip((YY - y0) / (N - y0), 0, 1)
    k = 1 / (0.35 + z)                                    # flatter with distance
    soft = vn(XX * k * 0.7, YY * k * 2.4, 7, 42)
    s = 6.8 + 2.6 * (soft - 0.5) + 0.4 * z
    t.put(on, 'wa_helens_plain', whole(s))
    green = vn(XX * k * 0.8 + 5, YY * k * 2.6, 6, 43) + 0.20 * z + 0.12 * ease((YY - 56) / 7)
    t.put(on & (green > 0.66), 'wa_grass', whole(6.9 + 1.2 * (soft - 0.5)))
    t.put(on & (green > 0.80), 'wa_grass', whole(5.7 + 1.2 * (soft - 0.5)))


def gully(t, pts, water=True):
    """A cut in the plain along points (x, row, depth): a pale lip, a dark bank that faces us, and a thread of water."""
    n = 60 * (len(pts) - 1)
    u = np.linspace(0, len(pts) - 1, n)
    q = np.array(pts, float)
    i = np.arange(len(pts))
    xs, ys, ds = (np.interp(u, i, q[:, j]) for j in range(3))
    ker = np.ones(31) / 31
    xs, ys = (np.convolve(np.pad(a, 15, mode='edge'), ker, 'valid') for a in (xs, ys))
    cells = {}
    for x, y, d in zip(xs, ys, ds):
        cells.setdefault(int(round(x)), {}).setdefault(int(round(y)), d)
    for part in (0, 1, 2):
        for x in sorted(cells):
            for y, d in sorted(cells[x].items()):
                dd = int(round(d))
                if part == 0:
                    t.dot(x, y - dd, 'wa_helens_plain', 9.4)
                elif part == 1:
                    for j in range(dd):
                        t.dot(x, y - j, 'wa_helens_plain', 1.6 + 0.9 * j)
                elif water:
                    t.dot(x, y + 1, 'wa_water', 8.0)


def thicket(t, x, foot, wide, high, seed, base=4.6):
    """A low alder thicket: overlapping rounded crowns, back to front, sunlit on the left and dark at the foot."""
    n = max(3, int(wide * 0.8))
    items = []
    for i in range(n):
        a = (i + 0.5) / n * 2 - 1
        h = high * (1 - 0.6 * a * a) * (0.65 + 0.5 * float(_hash(i, 1, seed)))
        items.append((h, x + a * wide / 2 + 0.8 * (float(_hash(i, 2, seed)) - .5)))
    for lay in (1.0, 0.5):
        for i, (h, cx) in enumerate(items):
            r = max(1.2, 0.30 * high + 0.5 * float(_hash(i, 3, seed)))
            cy = foot - h * lay + r * 0.6
            d = np.hypot((XX - cx) / (r * 1.15), (YY - cy) / r)
            s = base + 1.4 * (lay == 1.0) - 1.5 * (XX - cx) / r - 1.3 * (YY - cy) / r
            t.put((d < 1) & (YY <= foot), 'wa_grass', whole(np.clip(s, 1.5, 8.6)))
    t.put((np.abs(XX - x + 1) < wide * 0.36) & (YY == foot) & (foot < 60), 'wa_grass', 2.6)


LUPINE = [['.7.', '.76', '.65', '65.', '54.', '.g.', 'Gg.', '.gG'],
          ['.7.', '.76', '.65', '.54', '.g.', '.gG', 'Gg.'],
          ['7..', '76.', '65.', '54.', '.g.', 'GgG'],
          ['.7', '76', '65', 'gG']]
LEAF = {'g': ('wa_grass', 4.6), 'G': ('wa_grass', 6.4)}


def lupine(t, x, foot, kind):
    rows = LUPINE[kind]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in LEAF:
                t.dot(x + i, foot - len(rows) + 1 + j, *LEAF[ch])
            elif ch != '.':
                t.dot(x + i, foot - len(rows) + 1 + j, 'wa_tulip_purple', int(ch) + 0.5)


# ---- the elk

COAT = {'b': '#A8703F', 'B': '#C79257', 'n': '#54302A', 'r': '#F3DDB0', 'l': '#68443A', 'h': '#70452F', 'm': '#946A50'}
ELK = {
    'stand': ['.....n...',
              '.....nnhh',
              '.BBBBnn..',
              'rBBBBBn..',
              'rbbbbb...',
              '.lb..l...',
              '.l...l...',
              '.l...l...'],
    'walk': ['.....n...',
             '.....nnhh',
             '.BBBBnn..',
             'rBBBBBn..',
             'rbbbbb...',
             '.lb..lm..',
             'l.m..l.m.',
             'l.m..l.m.'],
    'lower': ['.........',
              '.........',
              '.BBBBnn..',
              'rBBBBnnhh',
              'rbbbbbn..',
              '.lb..l...',
              '.l...l...',
              '.l...l...'],
    'graze': ['.........',
              '.........',
              '.BBBB....',
              'rBBBBn...',
              'rbbbbnn..',
              '.lb..lnn.',
              '.l...l.n.',
              '.l...l.hh'],
}
# each elk walks to the place of the one ahead of it, so that the loop closes: where it starts, and its 16 beats
# (w two pixels on, . standing, h lowering its head, g grazing)
WALK = [(-12, '......wwwwwwwwww'), (8, '....wwwwwwwwwhgg'), (26, 'gggh.wwwwwwwww..'), (44, '.wwwwwwwwwww....')]


def herd(k):
    """(x, pose) of each elk in frame k; they change on unlike frames of the beat."""
    out = []
    for i, (x, plan) in enumerate(WALK):
        b = (k + 2 - (i % 3)) // 3 if k else 0
        b = min(b, 16)
        done = plan[:b].count('w')
        if b == 16:
            nx = WALK[(i + 1) % 4]
            pose = {'g': 'graze'}.get(nx[1][0], 'stand') if i < 3 else 'stand'
        else:
            pose = {'w': ('walk', 'stand')[done % 2], '.': 'stand', 'h': 'lower', 'g': 'graze'}[plan[b]]
        out.append((x + 2 * done, pose))
    return out


def elk(im, x, foot, pose):
    rows = ELK[pose]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            px, py = x + i, foot - len(rows) + 1 + j
            if ch in COAT and 0 <= px < N:
                im[py, px] = arr(COAT[ch])


# ---- clouds, steam and the cloud's shadow

def clouds(im, puffs):
    """Small fair-weather clouds: flattened rounds with a level base, cream toward the sun and lilac below."""
    for i, (cx, cy, r, more) in enumerate(puffs):
        u, v = (XX - cx) / r, (YY - cy) / (0.62 * r)
        d = np.hypot(u, v) + 0.2 * (vn(XX, YY, 2.6, 81 + i) - 0.5)
        on = (d < 1) & (YY <= puffs[0][1] + 1)
        im[on] = colours('wa_cloud', whole(np.clip(7.0 + more - 1.1 * u - 1.6 * v, 5, 9.4)))[on]


def steam(im, P, p):
    """One soft wisp from the dome: billows rise along a leaning line, widen and thin."""
    ph = p / BEATS
    for_row = P['steam']                                  # (x, row, half width, strength) from the dome up
    rows = [q[1] for q in for_row][::-1]
    cx, hw, st = (np.interp(YY, rows, [q[j] for q in for_row][::-1]) for j in (0, 2, 3))
    rise = YY + 24 * ph                                   # the billows come up 24 rows a loop
    w = rise * 2 * np.pi / 24
    cx = cx + (0.9 * np.sin(w) + 0.5 * np.sin(2 * w + 1)) * np.clip(hw / 3, 0.3, 1)
    d = np.abs(XX - cx) / (hw * (1 + 0.22 * np.sin(2 * w + 2.2)))
    a = st * (0.82 + 0.18 * np.sin(w + 0.6)) * (1 - 0.35 * np.sin(np.pi * ph) ** 2) * ease(1.25 - d)
    a = np.where((YY > rows[-1]) | (YY < rows[0]), 0, a)
    a = np.where(P['art'] | ~((XX >= 10) & (XX <= 54) & (YY < 28)), a, 0)
    a = np.round(a * 7)[..., None] / 7
    s = 8.4 - 1.8 * ease((XX - cx) / hw)
    im[:] = im * (1 - a) + colours('wa_cloud', whole(s, 2)) * a


def shadow(P, p):
    """How many steps a cloud's shadow takes off each pixel: it slides from left to right once, off the panel at both ends."""
    c = -34 + 132 * (p / BEATS)
    x = XX - c + 0.5 * (YY - 40)
    d = np.hypot(x / 25, (YY - 42) / 26) + 0.35 * (vn(XX - c, YY, 11, 51) - 0.5)
    a = 2.4 * ease((1.0 - d) / 0.45)
    return -np.where(P['art'], a, a * ease((YY - 28) / 5))


PLAN = {
    True: dict(art=True, x=0.0, y=0.0, size=1.0, foot=37.5, clouds=[(3, 8, 5, 0), (9, 6.6, 6, .5), (15, 8, 4.4, .3), (1, 9, 4, -.2)], sky=[(0, 1.8), (12, 3.2), (24, 5.2), (34, 6.8)], herd=54, wander=(0, 1, -1, 0),
               steam=[(37.5, 21, 1.4, .95), (38, 17, 2.1, .95), (39, 12, 2.9, .9), (42.5, 6, 3.8, .75), (47, 0, 5, .45), (49, -3, 5, .3)],
               gullies=[[(54, 39, 1), (46, 39.6, 1), (38, 42.4, 1.6), (29, 42, 2), (19, 44.6, 2), (9, 44.4, 2), (-4, 47.4, 3)]],
               thickets=[(6, 41, 12, 3), (56, 43, 15, 4), (46, 42, 6, 2.4), (60, 47, 9, 3.6), (-1, 63, 18, 7), (64, 63, 20, 8)],
               lupines=[(12, 63, 2), (16, 64, 0), (21, 62, 3), (28, 63, 1), (39, 64, 0), (44, 63, 2), (49, 64, 1)]),
    False: dict(art=False, x=20.0, y=20.6, size=0.77, foot=49.5, clouds=[(-1, 17, 5, 0), (4, 18, 3.6, .4)], sky=[(0, 2.5), (14, 2.9), (26, 3.9), (34, 5.2), (46, 7.2)], herd=59, wander=(0, 1, 0, 0),
                steam=[(48.6, 37.6, 1.2, .95), (50, 34, 1.6, .95), (53, 31, 1.9, .95), (57.6, 27, 2.2, .95), (60.2, 20, 2.6, .85), (62, 12, 3, .6), (63, 5, 3.2, .3)],
                gullies=[[(58, 49.8, 1), (49, 50, 1), (41, 52, 1.4), (32, 50.4, 1), (23, 52.2, 1.4), (12, 51.4, 1), (-4, 52.6, 1)]],
                thickets=[(4, 52, 12, 3), (57, 53, 14, 3.4), (47, 52, 5, 2), (0, 63, 14, 5), (64, 63, 14, 5)],
                lupines=[(11, 64, 3), (17, 64, 3), (22, 64, 3), (42, 64, 3), (48, 64, 3), (53, 64, 3)]),
}

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        sky = colours('wa_sky', whole(np.interp(YY, [r for r, _ in P['sky']], [s for _, s in P['sky']]), 2))
        clouds(sky, P['clouds'])
        t = Scene()
        mountain(t, P)
        plain(t, P)
        for g in P['gullies']:
            gully(t, g)
        for i, (x, f, w, h) in enumerate(P['thickets']):
            thicket(t, x, f, w, h, 60 + i)
        for q in P['lupines']:
            lupine(t, *q)
        _STILL[art] = sky, t
    return _STILL[art]


def frame_at(k, art):
    P, p = PLAN[art], beat(k)
    sky, t = still(art)
    im = sky.copy()
    t.lay(im, shadow(P, p))
    steam(im, P, p)
    for x, pose in herd(k):
        elk(im, x, P['herd'] + int(round(float(np.interp(x, [8, 26, 44, 60], P['wander'])))), pose)
    return im


def film(art):
    return np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'helens')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(ramp('wa_sky', 2.3 + i / 13))) for t in TEXT for i in range(101)) >= 4.5
    skies = {'day': [(y, ramp('wa_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = {hexc(c) for c in still(False)[0][0:28, 32]} | set(COAT.values())
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
