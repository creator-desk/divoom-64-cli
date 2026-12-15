"""hat-shop-window: Hat Shop Window, in the Kentucky series.

The picture. Late afternoon in race week. A hat shop's window is crowded with enormous spring hats, lit warm from inside: a wide
mint brim with a long curling ostrich plume, a lilac swirl with a tall spray of feathers, a huge rose-pink brim tipped up with
a blush peony, a sunny yellow brim with daisies and a cream saucer with a coral bow. They sit on thin
brass stands. The shopfront is blue-green timber under a plain cream awning with a scalloped edge. Its glass door, at the
right, has a small brass bell on a spring. No lettering, sign or price anywhere.

Something alive. A small cream and tan dog stands on the pavement with its head up, staring in, and its tail wags.

The story, once a loop (48 frames at 200 ms). Frame 0: the dog stares. A breath of air swings the bell twice on its spring
and sways the feathers; the cream hat turns slowly on its stand until its bow is on the other side; the dog tips its head the
other way and sits down to look; the hat turns back, and the dog stands up again.

The face. The awning is let down over the top of the picture, so that the clock and the date sit on plain cream canvas (the
series' day pair), and the same window is drawn again below it at a smaller size. Nothing at x 10-54 above row 28 changes.

How it is made. Each hat is a small solid (brim and crown, turned from a profile) seen a little from above on a 6 x 6
sub-pixel grid; every pixel goes whole to the material that covers most of it, at a whole step of that material's ramp. So
the turning hat is the same solid at each angle. Flowers, bows, the bell and the dog are drawn by hand.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'hat-shop-window'
FRAMES, SPEED = 48, 200
META = {"title": "Hat Shop Window", "category": "creative",
        "description": "A shop window in Kentucky crowded with enormous spring hats, all flowers and feathers, with a bell on "
                       "the door and a small dog staring in. #kentucky #hats #pixelart"}
# the series' day pair, dark on pale (bluegrass_foals.py): an oak-brown clock and a deep blue date
TEXT = ('#3C1A0A', '#06304A')
TEXT_MIN_LUMA = 0.295

pk.register_ramps({
    # the series' ramps used here
    'ky_oak': pk.make_ramp(['#1A1220', '#3C2228', '#6E3C2A', '#A86434', '#DC9C54', '#FBDCA0']),
    'ky_lamp': pk.make_ramp(['#3A1420', '#80301E', '#C8601C', '#F59A2A', '#FFCC60', '#FFF1BC']),
    'ky_rose': pk.make_ramp(['#40103C', '#861C50', '#CC3A64', '#F07888', '#FCB8B4', '#FFEAE0']),
    # this shop's own: hats
    'ky_hat_mint': pk.make_ramp(['#0C4450', '#1A7672', '#3FAE92', '#86DAB4', '#D2F6D8', '#F6FFEC']),
    'ky_hat_lilac': pk.make_ramp(['#32205E', '#5C3E98', '#8C6CC8', '#B898E4', '#DCC6F6', '#F8EEFF']),
    'ky_hat_sun': pk.make_ramp(['#7A341C', '#B86A1C', '#EAA822', '#FFD044', '#FFE982', '#FFFAD0']),
    'ky_hat_cream': pk.make_ramp(['#5C3A58', '#987080', '#CCAA9E', '#F0DABE', '#FFF2DA', '#FFFDF2']),
    'ky_hat_coral': pk.make_ramp(['#5C1230', '#A4243C', '#E24A42', '#FF7C5C', '#FFB090', '#FFE0CC']),
    # the shop: lamplit back wall, plum through rose to amber; painted timber; awning canvas; pavement in evening sun
    'ky_hat_wall': pk.make_ramp(['#321634', '#5E2A44', '#964A48', '#CC7E50', '#F0B470', '#FFE4AC']),
    'ky_hat_timber': pk.make_ramp(['#06222E', '#0E3C48', '#1C5C62', '#37807C', '#6CAE9C', '#B6DCC0']),
    'ky_hat_canvas': pk.make_ramp(['#7C607C', '#AE8E98', '#DAB08E', '#F3D3A4', '#FDE9C6', '#FFF8E6']),
    'ky_hat_pavement': pk.make_ramp(['#3C3658', '#6A5C78', '#9C8488', '#CCAA90', '#EED0A0', '#FFEDC4']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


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


class Tones:
    """A painting kept as ramp and step for each pixel, so that light and shade are laid on along each material's own ramp."""

    def __init__(self):
        self.step = np.zeros((N, N))
        self.name = np.full((N, N), -1)
        self.names = []

    def index(self, name):
        if name not in self.names:
            self.names.append(name)
        return self.names.index(name)

    def put(self, on, name, step):
        self.step[on] = np.broadcast_to(np.clip(step, 0, 10), (N, N))[on]
        self.name[on] = self.index(name)

    def box(self, x0, y0, x1, y1, name, step):
        self.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), name, step)

    def dot(self, x, y, name, step):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < N and 0 <= y < N:
            self.step[y, x], self.name[y, x] = min(10, max(0, step)), self.index(name)

    def sprite(self, rows, x0, y0, legend):
        """A hand-drawn sprite of letters, its top left at (x0, y0); legend: {letter: (ramp, step)}."""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    self.dot(x0 + i, y0 + j, *legend[ch])

    def shade(self, on, by):
        self.step[on] = np.clip(self.step + by, 0, 10)[on]

    def copy(self):
        t = Tones()
        t.step, t.name, t.names = self.step.copy(), self.name.copy(), list(self.names)
        return t

    def image(self):
        im = np.zeros((N, N, 3))
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, np.round(self.step * 2) / 2)[on]
        return im


# ---- the hats: small solids on a sub-pixel grid

SUB = 6
LIGHT = np.array([0.42, 0.72, 0.55]) / math.sqrt(0.42 ** 2 + 0.72 ** 2 + 0.55 ** 2)     # right, up, toward us


class Grid:
    """Surfaces gathered as points, then seen on a 6 x 6 sub-pixel grid: the nearest point wins, and each pixel goes whole to
    the material that covers most of it."""

    def __init__(self):
        self.pts = []

    def add(self, sx, sy, depth, ramp, step):
        a = np.broadcast_arrays(sx, sy, depth, step)
        self.pts.append([np.ravel(v) for v in a] + [ramp])

    def lay(self, T, window, shadow=None):
        """Print it into a painting inside window (x0, y0, x1, y1). shadow: (dx, dy, steps), the shade it casts behind it."""
        names = sorted({p[4] for p in self.pts})
        g = N * SUB
        mat, tone = np.full((g, g), -1), np.zeros((g, g))
        sx, sy, dp, st = (np.concatenate([p[i] for p in self.pts]) for i in range(4))
        nm = np.concatenate([np.full(len(p[0]), names.index(p[4])) for p in self.pts])
        ix, iy = np.floor(sx * SUB).astype(int), np.floor(sy * SUB).astype(int)
        ok = (ix >= 0) & (ix < g) & (iy >= 0) & (iy < g)
        o = np.argsort(dp[ok], kind='stable')
        ix, iy, st, nm = ix[ok][o], iy[ok][o], st[ok][o], nm[ok][o]
        mat[iy, ix], tone[iy, ix] = nm, st
        m = mat.reshape(N, SUB, N, SUB).transpose(0, 2, 1, 3).reshape(N, N, -1)
        t = tone.reshape(N, SUB, N, SUB).transpose(0, 2, 1, 3).reshape(N, N, -1)
        count = np.stack([(m == i).sum(-1) for i in range(len(names))])
        best = count.argmax(0)
        x0, y0, x1, y1 = window
        inside = (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
        on = (count.sum(0) >= SUB * SUB * 0.48) & inside
        if shadow:
            dx, dy, by = shadow
            cast = np.zeros_like(on)
            cast[max(0, dy):, max(0, dx):N + min(0, dx)] = on[:N - max(0, dy), max(0, -dx):N - max(0, dx)]
            T.shade(cast & inside & ~on, by)
        crown = on & np.isin(best, [i for i, name in enumerate(names) if name.endswith('#crown')])
        near = np.zeros_like(on)                          # a darker line on the brim, round the top and shaded side of the crown
        for dx, dy in ((0, 1), (1, 0), (1, 1), (-1, 1)):
            near |= np.roll(crown, (-dy, -dx), (0, 1))
        for i, name in enumerate(names):
            w = (m == i)
            mean = (t * w).sum(-1) / np.maximum(1, w.sum(-1))
            T.put(on & (best == i), name.split('#')[0], np.round(mean - 1.7 * (near & name.endswith('#brim'))))
        return on


def turned(P, yaw, pitch, roll, at):
    """Points (right, up, toward us) turned about the stand by yaw, seen from pitch above and rolled on the panel, then put at
    `at`: (screen column, screen row, depth)."""
    x, y, z = P
    x, z = x * math.cos(yaw) + z * math.sin(yaw), -x * math.sin(yaw) + z * math.cos(yaw)
    y, z = y * math.cos(pitch) - z * math.sin(pitch), y * math.sin(pitch) + z * math.cos(pitch)
    x, y = x * math.cos(roll) - y * math.sin(roll), x * math.sin(roll) + y * math.cos(roll)
    return x + at[0], at[1] - y, z


def normal(P, yaw, pitch, roll):
    X, Y, Z = turned(P, yaw, pitch, roll, (0, 0))
    V = np.stack([X, -Y, Z], -1)
    a, b = np.gradient(V, axis=0), np.gradient(V, axis=1)
    n = np.cross(a, b)
    return n / np.maximum(1e-9, np.linalg.norm(n, axis=-1, keepdims=True))


def hat(G, H, at, size, yaw=0.0):
    """One hat: its brim and crown. H: the brim's ramp (brim) and step (tone), how deep it dips (dip: rows up at the rim, in
    brim radii), its waves (waves: how many, how high, where), the crown's profile (crown: (radius, height) pairs, in brim
    radii), the band (band: ramp, step, top height), the view from above (pitch) and lean (roll); at: the crown's foot on the
    panel; size: the brim's radius in pixels."""
    pitch, roll = H['pitch'], H['roll']
    th = np.linspace(0, 2 * math.pi, 1000)
    inner = H['crown'][0][0]
    R, TH = np.meshgrid(np.linspace(inner * 0.9, 1, 190), th, indexing='ij')
    q = np.clip((R - inner) / (1 - inner), 0, 1)
    n, high, where = H['waves']
    oval = 1 + H.get('oval', 0) * np.cos(2 * TH)
    Y = H['dip'] * q ** 2 + high * q ** 2 * np.sin(n * TH + where)
    if 'flip' in H:                                       # one side of the brim swept up
        a, up, wide = H['flip']
        Y = Y + up * q ** 1.6 * np.exp(-((np.angle(np.exp(1j * (TH - a)))) / wide) ** 2)
    P = np.stack([R * np.cos(TH) * oval, Y, R * np.sin(TH)]) * size
    nn = normal(P, yaw, pitch, roll)
    up = normal(np.stack([R * np.cos(TH), 0 * R, R * np.sin(TH)]), yaw, pitch, roll)
    sign = np.sign((up * [0, 1, 0.3]).sum(-1, keepdims=True))        # the brim's upper side
    nn = nn * sign
    under = nn[..., 2] < 0
    lit = (np.where(under[..., None], -nn, nn) @ LIGHT)
    step = H['tone'] + 4.2 * (lit - 0.75) - 1.6 * np.clip(1 - q / 0.22, 0, 1) + H.get('rim', 0.8) * (q > 0.9)
    # the crown's soft shade on the brim, behind it and down to the left
    away = TH - yaw
    step = step - 1.5 * np.clip(1 - q / 0.45, 0, 1) * np.clip(0.3 - np.sin(away) - 0.6 * np.cos(away), 0, 1)
    step = np.where(under, H['tone'] - 3.2 + 1.5 * lit, step)
    if 'rings' in H:
        step = step + 0.7 * np.sign(np.sin(q * H['rings'] * 2 * math.pi)) * (q < 0.9)
    G.add(*turned(P, yaw, pitch, roll, at), H['brim'] + '#brim', step)
    # the rim's own thickness, a darker line along the near edge
    rim = np.stack([np.cos(th) * (1 + H.get('oval', 0) * np.cos(2 * th)), (Y[-1]), np.sin(th)]) * size
    X, Yr, Z = turned(rim, yaw, pitch, roll, at)
    for d in np.linspace(0, H.get('edge', 0.55), 5):
        G.add(X, Yr + d, Z - 0.02, H['brim'], H['tone'] - 2.2)
    # the crown
    pr = np.array(H['crown'], float)
    s = np.linspace(0, len(pr) - 1, 260)
    rad, hi = np.interp(s, np.arange(len(pr)), pr[:, 0]), np.interp(s, np.arange(len(pr)), pr[:, 1])
    A, TT = np.meshgrid(np.arange(260), th, indexing='ij')
    P = np.stack([rad[A] * np.cos(TT), hi[A], rad[A] * np.sin(TT)]) * size
    nn = normal(P, yaw, pitch, roll)
    nn = np.where(nn[..., 2:] < 0, -nn, nn)
    step = H.get('top', H['tone']) + 4.4 * (nn @ LIGHT - 0.72)
    if 'swirl' in H:
        step = step + 1.1 * np.sign(np.sin(TT * 2 + hi[A] * H['swirl']))
    X, Yc, Z = turned(P, yaw, pitch, roll, at)
    ramp, tone, top = H['band']
    band = hi[A] < top
    G.add(X[~band], Yc[~band], Z[~band], H['brim'] + '#crown', step[~band])
    G.add(X[band], Yc[band], Z[band] + 0.01, ramp, (tone + 4.0 * (nn @ LIGHT - 0.72))[band])


def plume(G, path, width, ramp, tone, depth=50, barbs=9, curl=0.8):
    """A feather along a smooth path of (x, row) points, root first: barbs swept toward the tip, ragged on both sides, light
    along its upper edge. width: half its width in pixels along its length, as values spread evenly."""
    p = np.array(path, float)
    t = np.linspace(0, len(p) - 1, 500)
    from_to = np.arange(len(p))
    m = np.gradient(p, axis=0)
    i = np.clip(t.astype(int), 0, len(p) - 2)
    f = (t - i)[:, None]
    q = ((2 * f ** 3 - 3 * f ** 2 + 1) * p[i] + (f ** 3 - 2 * f ** 2 + f) * m[i]
         + (3 * f ** 2 - 2 * f ** 3) * p[i + 1] + (f ** 3 - f ** 2) * m[i + 1])
    d = np.gradient(q, axis=0)
    d = d / np.linalg.norm(d, axis=1, keepdims=True)
    nrm = np.stack([d[:, 1], -d[:, 0]], 1)
    u = t / (len(p) - 1)
    w = np.interp(u, np.linspace(0, 1, len(width)), width)
    side = np.linspace(-1, 1, 41)
    U, S = np.meshgrid(u, side, indexing='ij')
    rag = 1 - 0.34 * (0.5 + 0.5 * np.sin(U * barbs * 2 * math.pi + 1.4 * np.sign(S)))
    W = (w[:, None] * S) * rag
    X = q[:, 0:1] + nrm[:, 0:1] * W + d[:, 0:1] * np.abs(S) * w[:, None] * curl
    Y = q[:, 1:2] + nrm[:, 1:2] * W + d[:, 1:2] * np.abs(S) * w[:, None] * curl
    above = -nrm[:, 1:2] * S                              # this side of the quill faces up
    step = tone + 1.5 * above - 0.9 * (np.abs(S) < 0.12) + 0.7 * np.sin(U * barbs * 2 * math.pi)
    G.add(X, Y, depth + U, ramp, step)


HATS = {
    'mint': dict(brim='ky_hat_mint', tone=6.2, top=7.4, dip=0.05, waves=(2, 0.05, 0.6), pitch=0.40, roll=-0.07, oval=0.02,
                 crown=[(0.42, 0), (0.42, 0.18), (0.41, 0.50), (0.38, 0.66), (0.28, 0.73), (0.0, 0.75)], band=('ky_hat_mint', 1.6, 0.18)),
    'lilac': dict(brim='ky_hat_lilac', tone=6.4, dip=-0.14, waves=(3, 0.05, 0.2), pitch=0.42, roll=0.10,
                  crown=[(0.50, 0.06), (0.50, 0.14), (0.49, 0.38), (0.45, 0.52), (0.30, 0.61), (0.0, 0.64)], swirl=9.0,
                  band=('ky_hat_sun', 6.0, 0.20)),
    'rose': dict(brim='ky_rose', tone=6.2, top=7.2, dip=0.02, waves=(2, 0.03, 2.6), pitch=0.50, roll=0.17, flip=(3.5, 0.26, 0.9),
                 crown=[(0.41, 0), (0.41, 0.16), (0.40, 0.42), (0.34, 0.60), (0.20, 0.71), (0.0, 0.74)], band=('ky_rose', 3.4, 0.15)),
    'sun': dict(brim='ky_hat_sun', tone=6.4, top=6.8, dip=-0.06, waves=(2, 0.04, 1.2), pitch=0.46, roll=-0.15,
                crown=[(0.43, 0), (0.43, 0.16), (0.42, 0.42), (0.35, 0.60), (0.20, 0.70), (0.0, 0.73)], band=('ky_hat_mint', 2.6, 0.18)),
    'cream': dict(brim='ky_hat_cream', tone=7.6, dip=0.10, waves=(2, 0.045, 0.4), pitch=0.40, roll=0.03,
                  crown=[(0.40, 0), (0.40, 0.18), (0.39, 0.60), (0.36, 0.70), (0.22, 0.75), (0.0, 0.76)], band=('ky_hat_coral', 4.6, 0.20)),
}

# ---- drawn by hand: flowers, bows, bell and dog

FLOWER = {'a': ('ky_rose', 5), 'b': ('ky_rose', 6.5), 'c': ('ky_rose', 8), 'd': ('ky_rose', 9), 'e': ('ky_rose', 10),
          'f': ('ky_rose', 3.5), 'g': ('ky_hat_mint', 2), 'h': ('ky_hat_mint', 4)}
PEONY = {True: ['...cdd....',
                '..deedbc..',
                '.cedbcddc.',
                'bddcbaceeb',
                'cdcbfbcddc',
                'bcdcbbdecb',
                'gbcdeedcbh',
                'hgbccdcbhg',
                '.h.gbb.g..'],
         False: ['..dd..',
                 '.dedc.',
                 'cdbaec',
                 'bcbbdc',
                 'hbcdcg',
                 '.ghb..']}
DAISY = {'w': ('ky_hat_cream', 9.6), 'v': ('ky_hat_cream', 7), 'y': ('ky_lamp', 7), 'o': ('ky_lamp', 5.5),
         'g': ('ky_hat_mint', 3.5), 'h': ('ky_hat_mint', 5)}
DAISIES = {True: ['..ww.w.....',
                  '.gwyywwg...',
                  '.wwyow.ww.w',
                  '.gwwvwgwyyw',
                  'hw.w.gwwyow',
                  'wyoww.gwvwg',
                  'wwyv.hw.w.h',
                  '.vw.wg.gh..'],
           False: ['.ww.w..',
                   'wwyyw..',
                   '.wywgww',
                   'gwgwwyw',
                   '.hg.wvw']}
# the mint hat's ostrich plume: w its full upper edge in the light, q the quill, v the barbs hanging from it, o their shade
PLUME = {'w': ('ky_hat_cream', 9.6), 'v': ('ky_hat_cream', 7.6), 'o': ('ky_hat_cream', 5.8), 'q': ('ky_hat_cream', 4.6)}
PLUMES = {True: ['.....wwwww.......',
                 '...wwwwwwwwww....',
                 '..wwqqqqqwwwww...',
                 '.wqqvvwvvqqwwww..',
                 '.qvvowvvwvvqwwww.',
                 'qvo.vowvowvvqwww.',
                 'qv..v.vv.vowvqww.',
                 'q....v.o..vv.vww.',
                 '......v....o.vvw.',
                 '............vvw..',
                 '............ov...'],
          False: ['...wwwww...',
                  '.wwwwwwwww.',
                  'wqqqqqwwwww',
                  'qvvwvvqqwww',
                  'q.v.ovwvqww',
                  '....v.vo.vw',
                  '.........v.']}
BOW = {'a': ('ky_hat_coral', 2.5), 'b': ('ky_hat_coral', 4), 'c': ('ky_hat_coral', 5.5), 'd': ('ky_hat_coral', 7)}
BOWS = {True: {0: ['.cdd....dd.',
                   'cddcc..dddc',
                   'ddbaccccadd',
                   'dcbacbbcabc',
                   '.cccabaccc.',
                   '...bc.cb...',
                   '..bcc..cc..',
                   '..bc....b..'],
               1: ['.dd...dd.',
                   'cddc.dddc',
                   'ddbaccadd',
                   'dcbacbabc',
                   '.ccabaccc',
                   '...cb.cb.',
                   '..bcc.cc.',
                   '..bc...b.'],
               2: ['.dd.dd.',
                   'cdccddc',
                   'dbacbad',
                   'cbacbac',
                   '.ccabc.',
                   '..bccb.',
                   '..bc.c.',
                   '..b..b.']},
        False: {0: ['dd...dd', 'ddcacdd', 'cdbabdc', '.c...c.'],
                1: ['dd..dd', 'ddacdd', 'cdabdc', '.c..c.'],
                2: ['d..dd', 'dacdd', 'cabdc', '.c.c.']}}
DOG = {'C': ('ky_hat_cream', 9), 'S': ('ky_hat_cream', 5.5), 'D': ('ky_hat_cream', 3.5), 'T': ('ky_oak', 6.5),
       'E': ('ky_oak', 4.5), 'N': ('ky_oak', 0.5)}
# The dog, seen from a little behind, its nose up toward the window. The head is drawn to the left and mirrored; `back` is the
# back of the head, passed as it turns. The body stands, sinks and sits; the tail is laid on its own.
HEAD = {'side': ['..E..E',
                 '..TTTE',
                 'NCCTTT',
                 '.CCTT.'],
        'back': ['.E..E.',
                 '.TTTT.',
                 '.TTTT.',
                 '..CC..']}
BODY = {'stand': ['.CCC.....',
                  '.CCCTTCC.',
                  '.CCTTTCC.',
                  '.SCCCCCS.',
                  '.C.S.CC..',
                  '.C.S..C.S',
                  '.C.S..C.S'],
        'sink': ['.CCC.....',
                 '.CCCC....',
                 '.CCCTTC..',
                 '.CCTTTCC.',
                 '.SCCCCCS.',
                 '.C.S.CCS.',
                 '.C.S..C.S'],
        'sit': ['.CCC.....',
                '.CCCC....',
                '.CCTTC...',
                '.CCTTTC..',
                '.SCCTCC..',
                '.C.SCCCS.',
                '.C.SCCC..']}
TAIL = {('stand', 0): [(7, 4), (7, 3), (8, 2), (8, 1)], ('stand', 1): [(7, 4), (7, 3), (6, 2), (6, 1)],
        ('sink', 0): [(7, 6), (8, 5), (8, 4)], ('sink', 1): [(7, 6), (8, 5), (8, 4)],
        ('sit', 0): [(7, 10), (8, 10), (9, 9)], ('sit', 1): [(7, 10), (8, 9), (8, 8)]}


def dog(T, x, foot, look, pose, wag):
    """The dog with its feet on row `foot`. look: 'left', 'back' or 'right'; pose: a BODY; wag: 0 or 1."""
    top = foot - 10
    for i in range(-5, 8):                                # its long shadow, away from the low sun on the right
        T.shade((XX == x + i) & ((YY == foot) | ((YY == foot + 1) & (i < 5))), -1.5)
    T.sprite(BODY[pose], x + 1, top + 4, DOG)
    for a, b in TAIL[pose, wag]:
        T.dot(x + a, top + b, *DOG['C'])
    rows = HEAD['back' if look == 'back' else 'side']
    T.sprite([q[::-1] for q in rows] if look == 'right' else rows, x + (1 if look == 'right' else 0), top, DOG)


def bell(T, x, y, lean):
    """The brass bell on its coiled spring, hung at (x, y); lean: how many pixels it has swung to one side."""
    for j, i in enumerate((0, 1, 0, -1, 0, 1)):
        T.dot(x + i + lean * (j / 6) ** 1.5, y + j, 'ky_lamp', 8 if j % 2 else 6)
    T.sprite(['..a..', '.abb.', '.abb.', 'aabbc', '..d..'], x - 2 + lean, y + 6,
             {'a': ('ky_lamp', 9.5), 'b': ('ky_lamp', 7), 'c': ('ky_lamp', 5), 'd': ('ky_lamp', 4)})


# ---- where everything stands

# window: the glass (x0, y0, x1, y1). hats, far to near: name, the crown's foot, the brim's radius.
PLAN = {
    True: dict(
        window=(2, 8, 48, 50), sill=51, street=57, door=(53, 63), awning=5, bell=(59, 12),
        hats=[('mint', (14, 23), 11.4), ('lilac', (37, 25.5), 10), ('rose', (25.5, 36), 14), ('sun', (12.5, 45), 10.6),
              ('cream', (37.5, 45.5), 10.8)],
        dog=(20, 61)),
    False: dict(
        window=(2, 28, 48, 53), sill=54, street=58, door=(53, 63), awning=26, bell=(59, 32),
        hats=[('mint', (11, 39.5), 8), ('lilac', (38.5, 38.8), 7.2), ('rose', (26, 45), 9.4), ('sun', (11, 50.5), 7.6),
              ('cream', (39.8, 50.8), 7.4)],
        dog=(21, 62)),
}


def shop(art):
    """The still parts behind the hats: the lamplit room with its stands, the timber front, the door and the street."""
    P = PLAN[art]
    T = Tones()
    x0, y0, x1, y1 = P['window']
    T.box(0, 0, 63, 63, 'ky_hat_timber', 3)
    # the room: lamplight from above the middle, deep plum at the lower corners
    cx, cy = (x0 + x1) / 2, y0 + 2
    d = np.hypot((XX - cx) / (x1 - x0), (YY - cy) / (1.25 * (y1 - y0)))
    T.put((XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1), 'ky_hat_wall', np.round((7.8 - 5.6 * d) * 2) / 2)
    T.box(x0, y1 - 1, x1, y1, 'ky_hat_wall', 6)
    for name, (hx, hy), r in P['hats']:                   # thin brass stands
        for y in range(int(hy), y1 - 1):
            T.dot(hx, y, 'ky_lamp', 2 if name == 'rose' else 5)      # dim where it stands above the dog's head
            T.dot(hx + 1, y, 'ky_lamp', 1 if name == 'rose' else 2.5)
        if name != 'rose':
            T.box(hx - 2, y1 - 1, hx + 3, y1 - 1, 'ky_lamp', 4)
    return T


def front(T, art):
    """The shopfront round the glass: frame, panel under the window, door, awning and pavement."""
    P = PLAN[art]
    x0, y0, x1, y1 = P['window']
    sill, street, (d0, d1) = P['sill'], P['street'], P['door']
    T.box(0, y0, x0 - 1, 63, 'ky_hat_timber', 4)
    T.box(x0 - 1, y0, x0 - 1, y1, 'ky_hat_timber', 2)
    T.box(x1 + 1, y0, d0 - 1, 63, 'ky_hat_timber', 4)
    T.box(x1 + 1, y0, x1 + 1, y1, 'ky_hat_timber', 6.5)
    T.box(d0 - 1, y0, d0 - 1, 63, 'ky_hat_timber', 1)
    T.box(0, sill, d0 - 2, street - 1, 'ky_hat_timber', 3)
    T.box(0, sill, d0 - 2, sill, 'ky_hat_timber', 7)
    T.box(0, sill + 1, d0 - 2, sill + 1, 'ky_hat_timber', 1.5)
    # the door: a timber leaf round one tall pane, the shop's light dimmer behind it
    T.box(d0, y0, d1, street, 'ky_hat_timber', 4.5)
    T.box(d0, y0, d0, street, 'ky_hat_timber', 6)
    g0, g1, gy = d0 + 2, 63, sill - 5 if art else sill - 4
    T.put((XX >= g0) & (XX <= g1) & (YY >= y0) & (YY <= gy), 'ky_hat_wall', np.round(3.4 - 1.6 * (YY - y0) / (gy - y0)))
    T.box(g0 - 1, y0, g0 - 1, gy, 'ky_hat_timber', 2)
    T.box(g0, gy + 1, g1, gy + 1, 'ky_hat_timber', 7)
    for y in range(gy - (12 if art else 7), gy + 1):      # a soft sheen of sky low on the glass
        for x in range(g0, 64):
            if 0 <= (x - g0) + (y - gy) + (9 if art else 5) <= 2:
                T.dot(x, y, 'ky_hat_wall', 4.5)
    hy = gy - 4
    T.box(d0 + 0, hy, d0 + 0, hy + 2, 'ky_lamp', 8)
    # the pavement: broad flags in low sun
    T.box(0, street, 63, 63, 'ky_hat_pavement', 5)
    T.box(0, street, 63, street, 'ky_hat_pavement', 3.5)
    T.put((YY > street) & (vn(XX, YY * 2.5, 9, 4) > 0.55), 'ky_hat_pavement', 6)
    for x in (9, 31, 50):
        for y in range(street + 1, 64):
            T.dot(x - (y - street) // 2, y, 'ky_hat_pavement', 4)
    # the awning: plain cream canvas with a scalloped hem, its shade on what is under it
    a = P['awning']
    T.shade((YY >= y0) & (YY <= y0 + 2), -1.5)
    hang = a + 4 + np.where(np.abs((XX % 8) - 3.5) < 3, 1, 0) + np.where(np.abs((XX % 8) - 3.5) < 2, 1, 0) - 1
    slant = 0 if art else 14
    edge = slant * (1 - YY / a)
    T.put((YY <= hang), 'ky_hat_canvas', 5.5)
    T.put((YY < a) & ((XX < edge) | (XX > 63 - edge)), 'ky_hat_timber', 4)
    body = (YY < a) & (XX >= edge) & (XX <= 63 - edge)
    T.put(body, 'ky_hat_canvas', np.round((6.0 - 1.0 * YY / a) * 2) / 2)
    T.put(YY == a, 'ky_hat_canvas', 4.5)
    if not art:                                           # seams, clear of the text
        for top, foot in ((15.5, 5), (47.5, 58)):
            for y in range(a):
                x = top + (foot - top) * y / a
                T.dot(x, y, 'ky_hat_canvas', 5)
    T.put((YY > a) & (YY == hang), 'ky_hat_coral', 5)
    T.put((YY == hang + 1) & (YY > a), 'ky_hat_wall', 1)
    return T


def trims(G, name, at, r, wind, behind):
    """The plumes of a hat, behind its crown or before it. wind: 0, 1 or 2, how far they lean."""
    x, y = at
    if name == 'lilac' and behind:
        a = .05 * wind                                    # a spray of three tall plumes, fanned out from the band
        for ramp, tone, tip, up, w in (('ky_hat_mint', 7, 1.04, .86, .13), ('ky_rose', 6.8, .66, 1.26, .13), ('ky_hat_sun', 7.6, .12, 1.46, .13)):
            x0, y0 = x + .20 * r, y - .30 * r
            plume(G, [(x0, y0), (x0 + (.42 * tip + .3 * a) * r, y - .72 * up * r), (x0 + (tip - .12 + a) * r, y - up * r)],
                  [.04 * r, w * r, w * r, .05 * r], ramp, tone, depth=-50, barbs=4)


def frame_at(p, art):
    P = PLAN[art]
    S = STORY[p]
    T = shop(art)
    x0, y0, x1, y1 = P['window']
    for name, at, r in P['hats']:
        if name == 'mint':                                # its tip lifts and settles in the moving air
            rows = PLUMES[art]
            lift = [round(S['wind'] * (i / len(rows[0])) ** 1.5) for i in range(len(rows[0]))]
            for i, up in enumerate(lift):
                T.sprite([q[i] for q in rows], (17 if art else 13) + i, (12 if art else 32) - up, PLUME)
        G = Grid()
        hat(G, HATS[name], at, r, S['yaw'] if name == 'cream' else 0.0)
        trims(G, name, at, r, S['wind'], True)
        trims(G, name, at, r, S['wind'], False)
        G.lay(T, P['window'], (-2, 2, -1.2) if art else (-1, 1, -1.2))
        x, y = at
        if name == 'rose':
            rows = PEONY[art]
            T.sprite(rows, *((int(x - 12), int(y - 11)) if art else (int(x - 8), int(y - 7))), FLOWER)
        if name == 'sun':
            T.sprite(DAISIES[art], *((int(x - 1), int(y - 5)) if art else (int(x), int(y - 4))), DAISY)
        if name == 'cream':
            a = S['yaw']
            rows = BOWS[art][min(2, int(round(abs(a) / 0.45)))]
            rows = [q[::-1] for q in rows] if a < 0 else rows
            T.sprite(rows, int(round(x + .58 * r * math.sin(a) - (len(rows[0]) - 1) / 2)), int(y - (4 if art else 2)), BOW)
    front(T, art)
    bell(T, *P['bell'], S['bell'])
    dog(T, *P['dog'], S['look'], S['pose'], p // 2 % 2)
    return T.image()


# ---- the story, by pose of the loop

# the bell swings twice on its spring, the second time less
BELL = [0, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 1, 0, -1, -1] + [0] * 17
# the same breath of air leans the plumes, and lets them back
WIND = [0, 0, 0, .5, 1, 1.5, 2, 2, 2, 1.5, 1, 1, 1, 1.5, 1.5, 1, .5] + [0] * 15
# the cream hat turns on its stand until its bow is at the left, rests there, and turns back
YAW = [0.5] * 9 + [0.5 - 0.175 * i for i in range(1, 9)] + [-0.9] * 5 + [-0.9 + 0.175 * i for i in range(1, 9)] + [0.5] * 2
LOOK = ['left'] * 9 + ['back'] + ['right'] * 14 + ['back'] + ['left'] * 7
POSE = ['stand'] * 13 + ['sink'] + ['sit'] * 12 + ['sink'] + ['stand'] * 5
STORY = [dict(zip(('bell', 'wind', 'yaw', 'look', 'pose'), q)) for q in zip(BELL, WIND, YAW, LOOK, POSE)]

_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = [np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)]
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'window')


if __name__ == '__main__':
    assert len(STORY) == BEATS
    canvas = {'canvas': [(y, hexc(film(False)[0][y, 32])) for y in range(0, 26)]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=canvas)
    pk.finish(problems, code)
