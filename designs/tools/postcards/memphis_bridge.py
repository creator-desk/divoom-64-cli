"""memphis-bridge: Memphis at Dusk, for the Tennessee series.

The picture. The great double-arched bridge at Memphis, seen from low over the Mississippi and well to one side. Its two
tied steel arches run away from us to the left: the near one sweeps across the panel and out past its right edge, the far
one is about half as large beyond the middle pier. Each arch is a deep violet truss, a dark rib above and below with light
between, dipping to a saddle over the pier, with thin hangers down to a level deck. Small warm lamps follow the upper
ribs. Behind is a cool dusk, violet-blue to lilac to rose, over a low dark tree line. The wide river holds the same
colours, darker, with the lamps running down it in long broken streaks.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): the arch lamps soften, then come up
again one after another from the banks to the middle pier. Under them a towboat pushes a flat raft of barges down the
river in clean 2 px steps, its wake trembling the streaks it has crossed; the next tow comes in under the near arch as
this one leaves. Frame 0: every lamp lit, the tow under the near arch.

The face. The same bridge, lower, under a plain lilac sky; nothing at x 10-54 above row 28 moves.

The bridge is one plane for each side of it, in lengths of a span: every sample of a pixel is carried back to its place
along the bridge and its height (`Side.at`), so the two arches, the hangers and the deck share one perspective.
Sky, steel, trees and water are each kept as steps of one ramp (`Tones`), and the lamps' light on the river has a ramp of
its own from violet through rose to gold, so it never turns grey or khaki.
Text: the series' day pair, on the sky's steps 5.0 and up.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'memphis-bridge'
FRAMES, SPEED = 48, 200
META = {"title": "Memphis at Dusk", "category": "creative",
        "description": "Warm lamps follow the two great arches of the bridge at Memphis over the Mississippi at dusk, "
                       "as a towboat pushes its barges beneath. #tennessee #memphis #pixelart"}
# the series' day pair, dark on pale: a hemlock-green clock and a russet date
TEXT = ('#06302E', '#581A08')

pk.register_ramps({
    # a cool dusk: violet-blue (0-3), lilac (4-5), rose-lilac (6-7), rose to a last peach (8-10)
    'tn_memphis_sky': pk.make_ramp(['#4A4AA6', '#6E62BE', '#9684D2', '#C49ED8', '#E6A8D2', '#F8B4C6', '#FFCCC6']),
    # violet steel: deep (0-2), violet (3-5), its edge in the last light (6-8), rose-cream (9-10)
    'tn_memphis_steel': pk.make_ramp(['#1E1848', '#33286A', '#564092', '#8462B0', '#C08CC4', '#F0C0CC']),
    # trees, piers' shade and hulls: blue-violet dark
    'tn_memphis_bank': pk.make_ramp(['#181A46', '#24305E', '#3A4A7A', '#66689A', '#A088B4']),
    # the river: deep violet-blue (0-3), violet (4-5), mauve and rose (6-8), the sky's shine (9-10)
    'tn_memphis_river': pk.make_ramp(['#241E5E', '#3E3486', '#6450A6', '#9670BA', '#CC8EBE', '#F4B2BC']),
    # lamps on steel and on water: violet (0-2), rose (3-5), coral-amber (6-7), gold to cream (8-10)
    'tn_memphis_glow': pk.make_ramp(['#4A3890', '#8A4C9E', '#D06A92', '#F8946C', '#FFC860', '#FFF0B4']),
    # the tow's paint: maroon (0-2), brick (3-5), coral (6-7), cream (9-10)
    'tn_memphis_paint': pk.make_ramp(['#3A1440', '#7A2448', '#BC4450', '#EE8468', '#FFD0A0', '#FFF4DC']),
})


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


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


class Tones:
    """A painting kept as ramp and step for each pixel instead of colour, so that light can be laid on afterwards along
    each material's own ramp and never turns grey. A step of -1: nothing."""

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

    def copy(self):
        T = Tones()
        T.step, T.name, T.names = self.step.copy(), self.name.copy(), list(self.names)
        return T

    def lay(self, im):
        for i, name in enumerate(self.names):
            on = self.name == i
            im[on] = colours(name, whole(self.step, 4))[on]


# ---- the plan: rows and pixels at the near pier, where one length of the bridge's own scale is 1

PLAN = {
    True: dict(horizon=32, x0=74.0, run=52.0, shrink=0.59, deck=12.0, rise=22.0, eye=6.0, off=(4.6, 0.030),
               sky=[(0, 1.2), (10, 3.6), (20, 6.4), (28, 9.0), (32, 10)], tow=(29, 46), clouds=[(11, 8, 20, 2.6, 3.6), (33, 4, 15, 2.0, 2.2)],
               town=[(38, 42, 3, 5.4), (47, 49, 5, 6.0), (50, 54, 4, 5.4)], windows=[(39, 2), (48, 4)]),
    False: dict(horizon=46, x0=74.0, run=52.0, shrink=0.59, deck=9.8, rise=13.2, eye=4.4, off=(4.0, 0.030),
                sky=[(0, 4.6), (12, 5.8), (24, 7.4), (36, 9.0), (46, 10)], tow=(29, 57), clouds=[],
                town=[(38, 42, 3, 5.4), (47, 49, 5, 6.0), (50, 54, 4, 5.4)], windows=[(39, 2), (48, 4)]),
}


class Side:
    """One side of the bridge as a plane: s spans along it from the near pier, z its height over our eye."""

    def __init__(self, P, far=False):
        dx, ds = P['off'] if far else (0, 0)
        self.x0, self.c, self.hor = P['x0'] + dx, P['shrink'] * (1 - ds), P['horizon']
        self.b = 32 * self.c - P['run'] + 0.0
        # x = (x0 + b s) / (1 + c s)
        self.k = 1 - ds

    def at(self, x, y):
        s = (self.x0 - x) / (self.c * x - self.b)
        return s, (self.hor - y) * (1 + self.c * s) / self.k

    def to(self, s, z):
        w = 1 + self.c * s
        return (self.x0 + self.b * s) / w, self.hor - z * self.k / w


def arch(s, P):
    """The upper and lower rib over the deck, in the near pier's pixels, at s spans along (two arches, 0..2)."""
    u = np.clip(s, 0, 2) % 1.0
    u = np.where(s >= 2, 1.0, u)
    v = np.abs(2 * u - 1)
    inner = np.abs(s - 1) < 0.5                          # the halves that meet over the middle pier
    sad = np.where(inner, 0.27, 0.10)
    up = P['rise'] * (sad + (1 - sad) * (1 - v ** 2.1))
    low = P['rise'] * (0.80 * (1 - v ** 2.0)) - 1.0
    on = (s >= 0) & (s <= 2)
    return np.where(on, up, -9), np.where(on, low, -9)


S = 6                                                    # samples along each side of a pixel
_sub = (np.arange(S) + 0.5) / S - 0.5
SX = (XX[..., None, None] + _sub[None, None, None, :])
SY = (YY[..., None, None] + _sub[None, None, :, None])


def cover(mask):
    return np.broadcast_to(mask, (N, N, S, S)).mean((2, 3))


def steel(T, P, far=False):
    """One side of the bridge: hangers, the arches' two ribs with the web between, and the deck."""
    side = Side(P, far)
    s, z = side.at(SX, SY)
    w = 1 + side.c * s
    up, low = arch(s, P)
    h = z - P['deck']
    # vertical gap in panel pixels, flattened by the slope so that a rib keeps its width
    e = 0.01
    slope = np.abs((arch(s + e, P)[0] - arch(s - e, P)[0]) / (2 * e) / (P['run'] - 0.0))
    lean = np.sqrt(1 + np.minimum(slope, 1.6) ** 2)
    span = (s >= 0) & (s <= 2)
    d_up, d_low = (up - h) / w / lean, (h - low) / w / lean
    body = span & (d_up >= 0) & (d_low >= 0) & (h >= 0)
    if far:
        T.put(cover(body & (d_up < 1.1)) > 0.45, 'tn_memphis_steel', 6.4)
        return
    # hangers: a thin line at each panel point, closer together in the far arch on the panel, so fewer there
    for i in range(2):
        for j in range(1, 8):
            q = i + j / 8.0
            if i == 1 and j % 2:
                continue
            x, a = side.to(q, P['deck'])
            _, b = side.to(q, P['deck'] + float(arch(np.array(q), P)[1]))
            x = round(x)
            T.put((XX == x) & (YY <= a) & (YY >= b), 'tn_memphis_steel', 6.6 if i == 0 else 7.2)
    T.put(cover(body) > 0.42, 'tn_memphis_steel', 5.4)                   # the web between the ribs
    web = (np.floor(s * 22) % 2 == 0)
    T.put((cover(body) > 0.6) & (cover(web) > 0.5), 'tn_memphis_steel', 3.8)
    T.put(cover(body & (d_low < 1.0)) > 0.42, 'tn_memphis_steel', 2.0)
    T.put(cover(body & (d_up < 1.15)) > 0.42, 'tn_memphis_steel', 1.0)


def deck(T, P):
    side = Side(P)
    s, z = side.at(SX, SY)
    h = z - P['deck']
    T.put(cover((h < 0.6) & (h > -3.4)) > 0.5, 'tn_memphis_steel', 2.0)
    T.put(cover((h < 0.6) & (h > -0.9)) > 0.5, 'tn_memphis_steel', 4.4)


def piers(T, P):
    side, back = Side(P), Side(P, True)
    for q in (2.0, 1.0, 0.0):
        x, top = side.to(q, P['deck'] - 3.2)
        xb, _ = back.to(q, 0)
        _, foot = side.to(q, -P['eye'])
        w = 1 + side.c * q
        a, b = x - 2.6 / w, xb + 2.2 / w
        on = (XX >= round(a)) & (XX <= round(b)) & (YY >= round(top)) & (YY <= round(foot))
        T.put(on, 'tn_memphis_steel', 3.0)
        T.put(on & (XX < round(a) + max(1, round(2.4 / w))), 'tn_memphis_steel', 6.6)
        T.put(on & (YY == round(top)), 'tn_memphis_steel', 1.6)


def bank(T, P):
    """The far bank: one low hazy tree line with an uneven crest, and three unlike low buildings behind it."""
    hor = P['horizon']
    for x0, x1, high, step in P['town']:
        T.put((XX >= x0) & (XX <= x1) & (YY < hor) & (YY >= hor - high), 'tn_memphis_bank', step)
    top = 1.2 + 1.6 * vn(XX, 0 * XX, 9, 4) + 1.2 * vn(XX, 0 * XX, 4.3, 9)
    T.put((YY < hor) & (YY >= np.round(hor - top)), 'tn_memphis_bank', 4.4)
    T.put((YY < hor) & (YY >= np.round(hor - 0.5 * top)), 'tn_memphis_bank', 2.6)
    for x, up in P['windows']:
        T.dot(x, hor - up, 'tn_memphis_glow', 7.6)


def river(T, P):
    """The wide river: rose under the far bank to deep violet at our feet, in long level bars."""
    hor = P['horizon']
    d = np.clip((YY - hor) / (N - hor), 0, 1)
    wave = vn(XX * 0.2 + 3, YY, 1.5, 31) - 0.5
    s = 8.8 - 6.4 * d ** 0.75 + wave * (2.2 + 1.2 * d)
    T.put(YY >= hor, 'tn_memphis_river', whole(s, 1))
    side, back = Side(P), Side(P, True)
    for q in (2.0, 1.0):                                 # the piers' dark mirror, broken by the bars
        w = 1 + side.c * q
        x, foot = side.to(q, -P['eye'])
        a, b = round(x - 2.6 / w), round(back.to(q, 0)[0] + 2.2 / w)
        j = YY - round(foot)
        slip = np.round(1.6 * (vn(0 * XX, YY, 1.7, 40) - 0.5))
        on = (j > 0) & (j < 15 / w) & (XX >= a + slip) & (XX <= b + slip) & (vn(XX * 0.3, YY, 1.2, 8) > 0.10 + 0.03 * j * w)
        T.put(on, 'tn_memphis_river', np.clip(3.2 + 0.1 * j, 0, s - 1))


def lamps(P):
    """(s, x, row) of each lamp along the near side's upper rib, from the near pier to the far one."""
    side = Side(P)
    out = []
    for i, n in ((0, 11), (1, 7)):
        for j in range(n):
            q = i + (j + 0.5) / n
            x, y = side.to(q, P['deck'] + float(arch(np.array(q), P)[0]))
            if -1 <= x < N:
                out.append((q, int(round(x)), int(round(y + 0.35))))
    return out


def lit(q, p):
    """How bright the lamp at q spans along is, 0..1: all soften together, then come up one after another from the two
    banks to the middle pier."""
    soft = ease((p - 4) / 6.0)
    up = ease((p - 12 - 12 * (1 - abs(q - 1))) / 5.0)
    return 1 - 0.85 * float(soft * (1 - up))


# ---- the tow, 33 px from the rake of the first barge to the towboat's stern, pushing to the left

TOW = ['.........................ppppp...',
       '.........................wwwws...',
       '.........................ccccs.k.',
       '.......................ccccccs.o.',
       '.......................cnnnnns.k.',
       '.tttttt.ttttttt.tttttccccccccccss',
       'hhhhhhhkhhhhhhhkhhhhhkcnncnncnnsz',
       'hhhhhhhkhhhhhhhkhhhhhkrrrrrrrrrrr',
       '.bbbbbbkbbbbbbbkbbbbbkmmmmmmmmmm.']
TOW_INK = {'o': ('tn_memphis_paint', 5.6), 'w': ('tn_memphis_glow', 7.4), 'c': ('tn_memphis_paint', 9.6),
           's': ('tn_memphis_steel', 7.6), 'z': ('tn_memphis_steel', 5.6), 'n': ('tn_memphis_steel', 4.4),
           'p': ('tn_memphis_steel', 1.6), 'k': ('tn_memphis_steel', 0.6),
           't': ('tn_memphis_bank', 8.0), 'h': ('tn_memphis_paint', 4.8), 'b': ('tn_memphis_paint', 1.4),
           'r': ('tn_memphis_paint', 3.0), 'm': ('tn_memphis_paint', 0.4)}


def tow(T, x0, row, light):
    """The tow with its bow at x0 and its waterline on `row`; it wraps round the panel, so the next one follows.
    light: the streaks on the river, which the wake leaves clear, or the two would make crosses."""
    wide = len(TOW[0])
    for x in range(wide + 1):                            # still dark water under the hulls
        T.dot((x0 + x) % N, row + 1, 'tn_memphis_river', 1.6)
    for x in range(2, wide - 2):
        if (x * 5) % 7 < 5:
            T.dot((x0 + x) % N, row + 2, 'tn_memphis_river', 2.4)
    for j, line in enumerate(TOW):
        for i, ch in enumerate(line):
            if ch in TOW_INK:
                T.dot((x0 + i) % N, row - len(TOW) + 1 + j, *TOW_INK[ch])
    for x, y, step in ((-1, 0, 8.6), (-2, 1, 7.6), (-1, 1, 8.2)):      # water heaped at the first barge's rake
        T.dot((x0 + x) % N, row + y, 'tn_memphis_river', step)
    for x, n, y, step in ((0, 4, 0, 9.2), (3, 5, 1, 8.4), (7, 5, 0, 7.8), (9, 5, 2, 7.2), (14, 5, 1, 6.6)):
        dash = [(x0 + wide + x + i) % N for i in range(n)]              # a short wake
        dash = [c for c in dash if not any(light[min(N - 1, row + y + b), (c + a) % N] > 0
                                           for a in (-1, 0, 1) for b in (-1, 0, 1))]
        for c in dash if len(dash) > 2 else []:
            T.dot(c, row + y, 'tn_memphis_river', step)
    for x, n, y, step in ((25, 3, 2, 7.0), (26, 2, 3, 6.0)):            # the wheelhouse lamp on the water
        for i in range(n):
            T.dot((x0 + x + i) % N, row + y, 'tn_memphis_glow', step)


def columns(P):
    """The long broken columns of lamplight on the river, one under every lamp with room for it: (s of the lamp, column,
    the row where its mirror image stands, pieces), each piece (first row, last row, shift). Pieces are three to seven
    rows long with a dark row between and neighbours one pixel out of line, so no two make a cross."""
    hor, out, last = P['horizon'], [], 99
    for i, (q, x, y) in enumerate(lamps(P)):
        if last - x < 6 or 0.8 < q < 1:                  # only one beside the middle pier: two would be eyes
            continue
        last = x
        r, pieces, shift = hor + 2 + i * 2 % 3, [], 0
        while r < N:
            a, b = (float(_hash(i * 1.0, len(pieces) * 1.0, sd)) for sd in (5, 6))
            rows = 3 + int(a * 4.99)
            shift = 0 if shift else (-1 if b < 0.5 else 1)
            pieces.append((r, r + rows - 1, shift))
            r += rows + 1
        out.append((q, x, hor + 0.50 * (hor - y) + 4, pieces))
    return out


def streaks(P, p, x0):
    """Steps of tn_memphis_glow for the lamps' light on the river (0: none), gold and two pixels wide where a lamp's
    image stands, thinning to rose away from it. Each piece trembles for a while after the tow has crossed its column."""
    out = np.zeros((N, N))
    stern = x0 + len(TOW[0])
    for q, x, mid, pieces in columns(P):
        power = lit(q, p)
        behind = (x - stern) % N                         # columns of water since the stern passed
        for n, (r0, r1, shift) in enumerate(pieces):
            if 1 <= behind <= 19 and r0 <= P['tow'][1] + 9 and r1 >= P['tow'][1] - 6:
                shift = -shift if shift else (1 if n % 2 else -1)
            for r in range(r0, min(N, r1 + 1)):
                near = math.exp(-((r - mid) / (0.30 * (N - P['horizon']) + 3)) ** 2)
                step = 3.0 + 6.4 * near * (0.2 + 0.8 * power) + 0.4 * math.sin(2 * math.pi * (p / BEATS + 0.37 * n + 0.21 * x))
                if r < mid and near < 0.62:              # no loose scraps on the bright water under the far bank
                    continue
                for c, less in ((0, 0.0), (1, 1.6)) if near > 0.45 else ((0, 0.0),):
                    if 0 <= x + shift + c < N:
                        out[r, x + shift + c] = max(out[r, x + shift + c], step - less)
    return out


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        T = Tones()
        st = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
        T.put(YY < N, 'tn_memphis_sky', whole(st, 4))
        for i, (cx, cy, half, deep, step) in enumerate(P['clouds']):
            u = np.clip(np.abs(XX - cx) / half, 0, 1)
            body = np.round(deep * (1 - u ** 2) * (0.7 + 0.6 * vn(XX, 0 * XX, 6, 20 + i)))
            on = (YY <= cy) & (YY > cy - body)
            T.put(on, 'tn_memphis_sky', step + 0.8 * (YY == cy))
        bank(T, P)
        river(T, P)
        steel(T, P, True)
        piers(T, P)
        steel(T, P)
        deck(T, P)
        _STILL[art] = T
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    T = still(art).copy()
    side = P['tow'][0] - 2 * p
    for q, x, y in lamps(P):
        a = lit(q, p)
        T.dot(x, y, 'tn_memphis_glow', 5.0 + 4.7 * a)
        if 0 <= x < N and y + 1 < N:
            T.dot(x, y + 1, 'tn_memphis_glow', 2.6 + 3.6 * a)
    im = np.zeros((N, N, 3))
    T.lay(im)
    g = streaks(P, p, side)
    for x in range(-2, len(TOW[0]) + 2):                 # calm water round the tow, so that no streak touches it
        g[P['tow'][1] - (10 if x > 19 else 5):P['tow'][1] + (5 if 23 < x < 30 else 2), (side + x) % N] = 0
    g[T.name != T.index('tn_memphis_river')] = 0
    for x in range(N):                                   # what the tow or a pier leaves of a piece is three rows or none
        r = 0
        while r < N:
            e = r
            while e < N and g[e, x] > 0:
                e += 1
            if 0 < e - r < 3 and e < N:
                g[r:e, x] = 0
            r = e + 1
    light = colours('tn_memphis_glow', whole(g, 2))
    luma = np.array([0.299, 0.587, 0.114])
    on = (g > 0) & (light @ luma > im @ luma + 6)
    im[on] = light[on]
    B = Tones()
    tow(B, side, P['tow'][1], g)
    B.lay(im)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'river')


if __name__ == '__main__':
    skies = {'dusk': [(y, pk.shade('tn_memphis_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
