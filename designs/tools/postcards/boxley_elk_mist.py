"""boxley-elk-mist: bull elk in a misty hay meadow at dawn, an old barn behind them and the sun just on the bluffs; Boxley Valley, Arkansas, on a 64x64 LED panel.

The picture. The valley floor is still blue. A big bull stands side on in the near third, tan, dark in the neck and mane, pale in the rump, his antlers swept back against the mist; a younger
one grazes to the left and a third stands half way to the trees, a grey shape. A hay barn with a rusted tin roof is half sunk in the mist, copper oaks and bare trees follow the river, and
behind them stands a wall of pale limestone whose top has caught the first sun: the gold comes down it and stops at a ragged edge.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Mist slides left in two layers, the near one faster, and its thick middle hides the far bull. As it clears, the near
bull lifts his head, stretches his neck and bugles, with a puff of breath; the far one turns his head to him; the young one takes a step to the next mouthful; three crows cross. The gold comes a
row or two further down the bluff and brightens, then settles back as the mist goes by.

The loop closes without a jump because each layer of mist moves exactly one of its own lengths (64 and 96 columns), the crows fly 96 columns and are off the panel when they start again, the
young bull shifts his forefoot back under him, and the light, the heads and the breath are all back at rest.

The face. Plain sky holds the clock, in the series' light pair; nothing changes above row 29, so the bluffs beside the clock keep one light. The elk are as large as in the art.

The place. Boxley Valley on the upper Buffalo River, Newton County: a flat floor of hayfields, a historic district with big hay barns from before 1930, limestone bluffs and wooded slopes on both
sides, elk brought back from 1981. The bluff and the barn are invented ones of the right kind, not a survey.

Scale. The near bull at about 10.5 px a metre: 1.45 m at the shoulder is 15 rows, the antler tips 31 rows up. The young one is at about 6.5 px a metre, the far one at about 4, the barn at 2 (its ridge
8 m = 16 rows), the bluffs at about 0.4. The eye is 2.7 m up, on a bank beside the meadow, so that the near bull's antler tips stand at the horizon, against the mist.

Helpers for later designs: `bull`, `HEADS`, `ANTLERS`, `GRAZE`, `FAR` (elk at three sizes), `bluffs` (a cliff the sun is coming down), `barn`, `ripple`, `slow`, `fast` and `veil` (mist whose grain
slides with it and repeats exactly), `trees`, `breath`, `crows`."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'boxley-elk-mist'
FRAMES, SPEED = 48, 200
META = {"title": "Boxley Valley", "category": "nature",
        "description": "Dawn in Boxley Valley in the Ozarks: a bull elk bugles in a misty hay meadow, an old barn stands half sunk in the mist and the bluffs go gold. "
                       "#arkansas #elk #pixelart"}
# the series' light text pair: behind the clock the sky is still the slate blue before sunrise
TEXT = ('#FFF6EA', '#FFD482')

pk.register_ramps({
    # ---- from the series' opener, hawksbill_crag.py
    'ar_dawn': pk.make_ramp(['#33456A', '#5C7296', '#8C9EB8', '#C2B8BA', '#F0CCAA', '#FFEBCB']),
    'ar_mist': pk.make_ramp(['#46587A', '#6C82A2', '#98AABE', '#C4C8C8', '#EADCC2', '#FFF3DA']),
    'ar_oak': pk.make_ramp(['#26203C', '#4E2E40', '#883F34', '#C0652F', '#EA9C48', '#FFDC92']),
    'ar_far': pk.make_ramp(['#3E5074', '#5F7494', '#8A93A4', '#B89C90', '#DEB68E', '#F8DEB4']),
    'ar_pine': pk.make_ramp(['#0E1C2A', '#183440', '#2A5048', '#4A6E4A', '#829258', '#C6C286']),
    'ar_bark': pk.make_ramp(['#191524', '#322A36', '#544642', '#7E6854', '#B0946E', '#E6CC9C']),
    'ar_bluff': pk.make_ramp(['#24263C', '#444860', '#6E6C76', '#A2947E', '#D8C098', '#FCEBC4']),
    'ar_slate': pk.make_ramp(['#121826', '#263044', '#424E62', '#687280', '#9CA09E', '#D8D0BC']),
    'ar_steam': pk.make_ramp(['#3E4868', '#6A7694', '#9CA4B4', '#CEC8C2', '#F2DEBC', '#FFF6E2']),
    'ar_elk': pk.make_ramp(['#1E1620', '#42302E', '#6E5038', '#A27C50', '#D0AC7C', '#F4E2BC']),
    # ---- this valley's own
    # first sun on pale limestone: plum shade (0-2), rose (3-4), amber (5-6), gold (7-8), cream (9-10)
    'ar_boxley_gold': pk.make_ramp(['#4A4660', '#86687A', '#BE8468', '#E6A858', '#FCD07A', '#FFEDB4']),
    # hay stubble before the sun reaches it: slate (0-1), dun (3-4), straw (5-6), pale straw (7-8)
    'ar_boxley_hay': pk.make_ramp(['#262A40', '#4A4854', '#76695A', '#A28E66', '#CEB882', '#F0DEAC']),
    # boards that lost their paint long ago: slate shade (0-2), silver grey (5-7)
    'ar_boxley_board': pk.make_ramp(['#1C1E2E', '#343848', '#565A66', '#807F80', '#ACA69A', '#DED4BE']),
    # rusted tin: umber (2), rust (4-5), pale rust (7)
    'ar_boxley_rust': pk.make_ramp(['#2A1C2A', '#4C2E34', '#7A4638', '#A66A48', '#CC9870', '#ECCDA4']),
})
FINE = ('ar_dawn', 'ar_mist', 'ar_far', 'ar_steam')         # quarter steps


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

    def isa(self, *names):
        return np.isin(self.name, [self.index(n) for n in names])


def poly(pts):
    """The pixels whose middles lie inside a polygon of (x, row) corners."""
    on = np.zeros((N, N), bool)
    j = len(pts) - 1
    for i, (xi, yi) in enumerate(pts):
        xj, yj = pts[j]
        if yi != yj:
            on ^= ((yi + 0.0 > YY + 0.5) != (yj + 0.0 > YY + 0.5)) & (XX + 0.5 < (xj - xi) * (YY + 0.5 - yi) / (yj - yi) + xi)
        j = i
    return on


def box(x0, y0, x1, y1):
    """The pixels from column x0 to x1 and row y0 to y1, all four included."""
    return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)


def shifted(mask, dx, dy):
    """A mask moved by whole pixels (dx right, dy down), nothing wrapping round."""
    out = np.zeros_like(mask)
    h, w = mask.shape
    ys, xs = slice(max(0, dy), min(h, h + dy)), slice(max(0, dx), min(w, w + dx))
    yo, xo = slice(max(0, -dy), min(h, h - dy)), slice(max(0, -dx), min(w, w - dx))
    out[ys, xs] = mask[yo, xo]
    return out


def curve(pts, x):
    """A line through (x, row) points, straight between them (in any order of x)."""
    pts = sorted(pts)
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


# ---- the elk

# the near bull, side on, facing left. BODY hangs under a head: its first column is column 5 of the head's rows. His back is on the first row; the last seven rows are his legs, which the mist
# thins toward the hooves.
BODY = ['hHhhhTTTT.....TTT...',
        'hhHhhTTTTTTTTTTTTTR.',
        '.hhHhtTTTTTTTTTTtRRR',
        '.hhhhtttTTTTTTtttRRR',
        '.hhHhhtttttttttuttRr',
        '..hhhhttttttttuttttr',
        '..hhhbuutttttttutttt',
        '...hhbbbuuuuuuuutttu',
        '...dddbbbbbb..fuuttd',
        '...dd..f......f.uudd',
        '...dd..f.....ff..dd.',
        '...dd..f.....f...dd.',
        '...d...f.....f...d..',
        '...d...f.....f...d..',
        '..dd..ff....ff..dd..']
# his head and neck in each pose; the row under the last one is the first row of BODY
HEADS = {
    'stand': ['......EE....',
              '....nnnE....',
              '.nnnennhh...',
              'mnnnnnhhh...',
              'mnnn.hhhhh..',
              '....hhhhhh..',
              '.....hhhhhh.'],
    'low': ['............',
            '......EE....',
            '....nnnEh...',
            '..nnennhhh..',
            '.nnnnnhhhhh.',
            'mnnn.hhhhhh.',
            'mm...hhhhhh.'],
    'lift': ['............',
             '......EE....',
             '.nn.nnnEh...',
             'mnnnnennhh..',
             'mnnnnnhhhh..',
             '...nnhhhhh..',
             '.....hhhhhh.'],
    'bugle': ['mnn.........',
              '.nnnn.......',
              'n..nnenEE...',
              '.nn.nnnnhh..',
              '..nnnnhhhhh.',
              '....hhhhhhh.',
              '.....hhhhhh.'],
}
# his antlers: strokes from the brow, (column, row) in the head's own grid: the near beam, its tines, and the foot of the far beam behind them
ANTLERS = {
    'stand': ([(6, 0), (7, -2), (9, -4), (12, -6), (15, -8), (17, -10)],
              [[(6, 0), (4, -1), (2, -3)], [(7, -2), (6, -4), (5, -5)], [(9, -4), (9, -7), (10, -8)], [(13, -6), (13, -9), (14, -11)], [(15, -8), (19, -8)]],
              [(5, 0), (5, -1)]),
    'low': ([(6, 1), (7, -1), (9, -3), (11, -5), (13, -7), (15, -10)],
            [[(6, 1), (4, 0), (2, -2)], [(7, -1), (5, -3), (4, -4)], [(9, -3), (8, -6), (8, -7)], [(11, -5), (11, -8), (12, -10)], [(13, -7), (17, -8)]],
            [(5, 1), (5, 0)]),
    'lift': ([(6, 1), (8, -1), (11, -3), (14, -4), (17, -5), (19, -7)],
             [[(6, 1), (5, -1), (4, -3)], [(8, -1), (7, -3), (7, -5)], [(11, -3), (11, -6), (12, -7)], [(15, -4), (15, -7), (16, -9)], [(17, -5), (21, -5)]],
             [(5, 1), (5, 0)]),
    'bugle': ([(7, 2), (10, 0), (13, -1), (17, -1), (20, -2), (22, -4)],
              [[(6, 1), (6, -2), (7, -3)], [(10, 0), (10, -3), (11, -4)], [(13, -1), (14, -4), (15, -5)], [(17, -1), (18, -4), (20, -6)], [(20, -2), (24, -1)]],
              [(6, 2), (6, 1)]),
}
INK = dict(h=('ar_elk', 1.7), H=('ar_elk', 2.0), u=('ar_elk', 4.5), n=('ar_elk', 3.6), m=('ar_elk', 0.4), e=('ar_elk', 0.0), E=('ar_elk', 4.8), T=('ar_elk', 6.4), t=('ar_elk', 5.4), b=('ar_elk', 3.2),
           R=('ar_elk', 9.0), r=('ar_elk', 8.2), d=('ar_elk', 1.8), f=('ar_elk', 2.6), a=('ar_elk', 3.0), A=('ar_elk', 8.6))

# a younger bull half way out, facing right, his head down in the hay, his antlers standing up and back from it: at rest, a forefoot lifted, and a step on, reaching for the next mouthful
RACK = ['.........A..A........',
        '.........a..a..A.....',
        '..........aa..a..A...',
        '...........aaa..a....']
GRAZE = {
    'stand': RACK + [
        '.TTTTTTTT...aaaa.....',
        'RTTTTTTTTT....aa.....',
        'RRtttttttthh...aE....',
        'rttttttttthhhhnnn....',
        '.ttttttbbbhhhhnen....',
        '.ddtbbbb.dd.hhnnn....',
        '.d.f....fd....nnn....',
        '.d.f....fd.....nm....',
        '.d.f....fd...........',
        'dd.f...ffd...........'],
    'lift': RACK + [
        '.TTTTTTTT...aaaa.....',
        'RTTTTTTTTT....aa.....',
        'RRtttttttthh...aE....',
        'rttttttttthhhhnnn....',
        '.ttttttbbbhhhhnen....',
        '.ddtbbbb.ddd.hnnn....',
        '.d.f....f..d..nnn....',
        '.d.f....f.dd...nm....',
        '.d.f....f............',
        'dd.f...ff............'],
    'step': ['.' + r[:-1] for r in RACK] + [
        '..TTTTTTTT...aaaa....',
        'RTTTTTTTTTT....aa....',
        'RRttttttttthh...aE...',
        'rtttttttttthhhhnnn...',
        '.tttttttbbbhhhhnen...',
        '.ddtbbbbb.dd.hhnnn...',
        '.d..f....f.d...nnn...',
        '.d..f....f.d....nm...',
        '.d..f....f..d........',
        'dd..f...ff..dd.......'],
}
# the far bull, facing left, in the mist: his head to the left, toward us, and round to the right, to the caller
FAR = {
    'left': ['......A...',
             '...A..aA..',
             '.A.a.aa...',
             '.a.aaa....',
             'mnnah.....',
             '.hhh......',
             '..hhTTTTT.',
             '..hhtttttR',
             '..htttttt.',
             '..d.f..fd.',
             '..d.f..fd.',
             '..d.f..fd.'],
    'front': ['..........',
              'A.....A...',
              'a.A..Aa...',
              '.aa.aa....',
              '..nnn.....',
              '..hnh.....',
              '..hhTTTTT.',
              '..hhtttttR',
              '..htttttt.',
              '..d.f..fd.',
              '..d.f..fd.',
              '..d.f..fd.'],
    'right': ['.A........',
              'Aa..A.....',
              '.aa.a.A...',
              '..aaa.a...',
              '...hannm..',
              '..hhh.....',
              '..hhTTTTT.',
              '..hhtttttR',
              '..htttttt.',
              '..d.f..fd.',
              '..d.f..fd.',
              '..d.f..fd.'],
}


def stroke(T, pts, step, tip=None):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0))
        for i in range(n + 1):
            T.dot(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, 'ar_elk', step)
    if tip is not None:
        T.dot(*pts[-1], 'ar_elk', tip)


def bull(T, x0, foot, pose):
    """The near bull, his hooves on row `foot`: body, antlers, then the head over their roots."""
    top = foot + 1 - len(BODY) - len(HEADS[pose])
    T.sprite(BODY, x0 + 5, foot, INK)
    beam, tines, far = [[(x0 + a, top + b) for a, b in s] if not isinstance(s[0], list) else [[(x0 + a, top + b) for a, b in t] for t in s] for s in ANTLERS[pose]]
    stroke(T, far, 2.6)
    stroke(T, [(x + 1, y) for x, y in beam[:3]], 2.0)
    for t in tines:
        stroke(T, t, 3.2, 9)
    stroke(T, beam, 2.6, 9)
    T.sprite(HEADS[pose], x0, top + len(HEADS[pose]) - 1, INK)


# ---- the plan of each version

PLAN = {
    True: dict(sky=[(0, 0.0), (8, 0.9), (16, 2.1), (24, 4.4)],
               rim=[(0, 5), (6, 3.6), (13, 4.4), (20, 7), (27, 9), (32, 13), (37, 16), (40, 21), (44, 26)], cliff=11, foot=33, line=[(0, 13), (12, 12), (24, 14), (34, 17), (44, 22)],
               ridge=[(30, 24), (40, 21), (48, 18.5), (56, 17), (64, 14.5)], horizon=34, barn=(0, 0), bull=(31, 61), graze=(1, 56), far=(20, 46), crows=8, still=0),
    False: dict(sky=[(0, 0.0), (12, 0.4), (25, 1.0), (28, 1.6), (32, 3.6), (37, 5.8)],
                rim=[(0, 16.5), (4, 17), (6, 18.6), (7, 19.4), (8, 24), (10, 28.4), (20, 29.6), (28, 31), (34, 34), (38, 37), (42, 40)], cliff=8, foot=41, line=[(0, 27), (7, 28.5), (10, 33.5), (24, 34), (34, 37), (42, 40)],
                ridge=[(30, 40), (40, 38), (48, 36.5), (56, 34), (60, 31), (64, 28)], horizon=42, barn=(0, 8), bull=(31, 62), graze=(1, 61), far=(20, 53), crows=29, still=29),
}


def bluffs(P, warm, drop):
    """The wall of bluffs across the river: oaks along the rim, a cliff of pale limestone in broad broken faces, copper woods on the slope under it. The sun has reached down to `line`
    (moved by `drop` rows); everything below it is still in the blue of the valley. warm: steps added to what is lit."""
    T = Tones()
    # the farther ridge down the valley, pale with distance
    r = np.round(curve(P['ridge'], XX) + 1.2 * (vn(XX, 0 * XX, 4.0, 5) - 0.5))
    on = (YY >= r) & (YY < P['foot'] + 3)
    lit = YY < r + 2.4 + 2.0 * vn(XX, 0 * XX, 5.0, 8) + 0.6 * drop
    T.put(on, 'ar_far', whole(3.3 + 0.10 * (YY - r) + 0.9 * (vn(XX, YY, 3.0, 6) - 0.5), 4))
    T.put(on & lit, 'ar_far', whole(7.2 + warm + 1.2 * (vn(XX, YY, 2.4, 7) - 0.5), 4))
    rim = curve(P['rim'], XX)
    crest = np.round(rim + 1.8 * (vn(XX, 0 * XX, 2.6, 21) - 0.5))
    base = P['foot'] + 2
    # faces: each buttress its own width, tone, top and foot
    edges = [-3, 3, 8, 11, 17, 21, 27, 30, 35, 38, 43, 50]
    tone = [0.2, -0.7, 0.5, -0.2, 0.8, -0.5, 0.3, -0.8, 0.4, -0.4, 0.2]
    face = np.zeros((N, N), int)
    lean = 0.18 * (YY - (P['rim'][0][1] + 6 if P['still'] else rim))
    for i, e in enumerate(edges[1:-1]):
        face[XX - lean + 1.4 * (vn(YY, 0 * YY + i, 3.0, 33) - 0.5) >= e] = i + 1
    t = np.array(tone)[face]
    hang = np.array([1.2, 0, 1.6, .4, .8, 0, 1.4, .2, 1, 0, 0])[face]
    low = rim + P['cliff'] * (1 + 0.18 * np.array([0, 1, -1, .6, -.6, 1, -.4, .8, 0, .5, 0])[face]) + 1.6 * (vn(XX, 0 * XX, 3.0, 41) - 0.5)
    hill = (YY >= crest) & (YY < base) & (XX < P['rim'][-1][0] + 1)
    # the sun's edge: lower on the faces that stand forward, ragged on the woods
    edge = curve(P['line'], XX) + drop + 1.6 * t + 1.6 * (vn(XX, 0 * XX, 2.2, 51) - 0.5)
    sun = np.clip((edge - YY) / 2.0 + 0.5, 0, 1)
    # woods over everything first
    wood = vn(XX, YY * 1.25, 2.7, 61)
    pines = vn(XX, YY, 6.0, 63) > 0.66
    for m, name, dark, light in ((hill & ~pines, 'ar_oak', 2.0, 6.6), (hill & pines, 'ar_pine', 2.2, 5.6)):
        T.put(m, name, whole(dark + 2.0 * (wood - 0.4), 2))
        T.put(m & (sun >= 0.5), name, whole(light + warm + 2.6 * (wood - 0.5), 2))
    # the cliff: ledges at their own height on each face, joints between the faces
    rock = hill & (YY >= rim + 2 + hang) & (YY < low)
    course = np.round(YY - rim + 3 * vn(face * 7.0, 0 * YY, 1.0, 71)) % (4 + face % 3)
    grain = vn(XX * 1.0, YY * 0.7, 2.2, 73) - 0.5
    s = t + 0.9 * grain - 0.9 * (course == 0)
    joint = (face != np.roll(face, 1, axis=1)) & (vn(XX * 0 + face, YY, 3.0, 77) > 0.3)
    T.put(rock, 'ar_bluff', whole(3.7 + 0.8 * s - 1.2 * joint, 2))
    g = rock & (sun > 0)
    T.put(g, 'ar_boxley_gold', whole(3.4 + (3.9 + warm + 1.0 * s) * np.clip(sun * 1.4 - 0.2, 0, 1) - 2.0 * joint, 2))
    # cedars that hang on in the cracks
    for x, y in ((27, 7),):
        yy = curve(P['rim'], np.array(float(x))) + y * P['cliff'] / 11
        for dx, dy, st in ((0, 0, 2.6), (1, 0, 2.0), (0, 1, 2.0), (1, 1, 1.6), (-1, 1, 2.4)):
            if P['still'] == 0:
                T.dot(x + dx, yy + dy, 'ar_pine', st + 1.6 * (yy + dy < edge[min(63, int(yy + dy)), x]))
    im = np.zeros((N, N, 3))
    T.lay(im)
    # the valley's blue air, thicker toward the foot, thin where the sun is
    a = np.clip(0.16 + 0.44 * (YY - crest) / np.maximum(base - crest, 1), 0, 0.62) * np.where(hill, 1 - 0.75 * sun, 1)
    a = np.where(on & ~hill, np.where(lit, 0.15, 0.32 + 0.03 * (YY - r)), a)
    a = np.round(np.clip(a, 0, 0.7) * 12)[..., None] / 12
    im = im * (1 - a) + colours('ar_mist', np.full((N, N), 0.7)) * a
    return im, hill | on


# the trees along the river: (column, height, half width of the crown, kind); 0 copper, 1 bare, 2 cedar
TREES = [(-1, 12, 4, 0), (43, 9, 3.0, 1), (23, 14, 3.6, 0), (27, 10, 2.6, 1), (30, 10, 2.8, 0), (34, 9, 2.6, 1), (38, 10, 3.2, 1), (48, 6, 2.6, 1), (54, 9, 3.0, 1), (60, 11, 3.6, 0), (64, 12, 3.2, 1)]


def trees(T, V, foot, clear):
    """T: trunks and leaves; V: how thick the twigs of the bare ones veil what is behind them. clear: leave out the bare ones behind the near bull's antlers."""
    for i, (x, h, w, kind) in enumerate(TREES):
        if clear and 32 < x < 57:
            continue
        cy, ry = foot - h * 0.60, h * 0.42
        d = ((XX - x) / w) ** 2 + ((YY - cy) / ry) ** 2
        edge = 0.62 + 0.8 * vn(XX, YY, 2.0, 90 + i)
        light = -0.5 * (XX - x) / w - 0.8 * (YY - cy) / ry
        if kind == 0:
            T.put((np.abs(XX - x) < 0.6) & (YY > cy) & (YY <= foot), 'ar_bark', 2.0)
            T.put(d < edge, 'ar_oak', whole(3.2 + 1.3 * light + 1.4 * (vn(XX, YY, 1.7, 95 + i) - 0.5), 2))
        elif kind == 2:
            on = (np.abs(XX - x) < 0.4 + (YY - foot + h) * 0.28 + 0.4 * np.sin(YY * 2.2)) & (YY >= foot - h) & (YY <= foot)
            T.put(on, 'ar_pine', whole(2.2 - 0.4 * (XX - x), 2))
        else:                                              # bare: a pale trunk that leans a little and a haze of twigs, no forks
            V[d < edge] = np.maximum(V, 0.55 + 0.25 * (vn(XX, YY, 1.4, 97 + i) - 0.5))[d < edge]
            for q in np.arange(0, h * 0.72, 0.5):
                T.dot(x + 1.2 * (q / h) ** 1.5, foot - q, 'ar_bark', 6.2 - 0.28 * q)


def barn(T, ox, oy):
    """An old hay barn seen a little from one end: a long roof of rusted tin, silver grey boards, a low shed along its left side, a dark doorway off the middle."""
    P = lambda *pts: poly([(x + ox, y + oy) for x, y in pts])
    x, y = XX - ox, YY - oy
    board = vn(x, 0 * x, 1.1, 111) - 0.5
    T.put(P((15, 22), (23, 30), (23, 40), (17, 40), (17, 29)), 'ar_boxley_board', whole(3.0 + 1.6 * board, 2))      # the gable end, boarded up to the ridge
    T.put(P((2, 29), (17, 29), (17, 40), (2, 40)), 'ar_boxley_board', whole(4.4 + 2.2 * board, 2))
    T.put(P((-4, 33), (2, 32), (2, 40), (-4, 40)), 'ar_boxley_board', whole(3.2 + 1.6 * board, 2))
    T.put(P((5, 32), (10, 32), (10, 40), (5, 40)), 'ar_boxley_board', 0.6)
    roof = P((3, 22), (16, 22), (18, 30), (1, 30))
    u = x + 0.22 * (y - 22) * np.where(x < 10, 1, -0.3)
    rust = vn(u, y * 0.25, 1.6, 113) + 0.6 * (vn(x, y, 4.0, 115) - 0.5)
    T.put(roof, 'ar_boxley_rust', whole(5.2 + 2.4 * (rust - 0.5) - 0.10 * (y - 22), 2))
    T.put(roof & (rust < 0.30), 'ar_boxley_board', whole(5.6 + 0.8 * board, 2))
    T.put(roof & (y < 23), 'ar_boxley_rust', 7.0)
    T.put(P((1, 30), (18, 30), (18, 31), (1, 31)), 'ar_boxley_board', 1.4)
    T.put(P((15.2, 22), (17, 22), (24.4, 30), (23, 31)), 'ar_boxley_rust', 3.4)                             # the roof's edge over the gable
    T.put(P((-5, 33), (1.6, 30.6), (2, 32.4), (-5, 35)), 'ar_boxley_rust', whole(4.4 + 1.6 * board, 2))


def meadow(T, h):
    """Hay stubble on the valley floor: pale and flat far off, in long soft swells, coarser toward us, with a few tufts the mower missed."""
    d = np.maximum(YY - h, 0.5)
    lie = vn(XX * 9 / d ** 0.9 + 3, 40 / d, 1.6, 121) - 0.5
    fine = vn(XX, YY * 2.0, 1.8, 123) - 0.5
    T.put(YY >= h, 'ar_boxley_hay', whole(4.1 - 0.06 * d + 1.9 * lie + 0.05 * d * fine, 2))


# (column, foot, blades): each blade where it stands, how it leans, how tall
TUFTS = ((4, 63, ((-2, -1, 3), (0, 0, 5), (1, 2, 4))), (26, 63, ((-1, -2, 4), (1, 1, 6))), (60, 63, ((-1, -2, 5), (1, 0, 3), (2, 2, 6))))


def tufts(T):
    for x, foot, blades in TUFTS:
        for at, lean, h in blades:
            for q in range(h):
                T.dot(x + at + lean * (q / h) ** 1.5, foot - q, 'ar_boxley_hay', 3.0 + 3.0 * q / h)


def ripple(x, y, sx, sy, cells, seed):
    """Value noise that repeats every `cells` cells of width sx along x: the grain of a bank of mist, which slides with it."""
    fx, fy = x / sx, y / sy
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = ease(fx - x0), ease(fy - y0)
    v = lambda i, j: _hash(np.mod(i, cells), j, seed)
    return (v(x0, y0) * (1 - tx) + v(x0 + 1, y0) * tx) * (1 - ty) + (v(x0, y0 + 1) * (1 - tx) + v(x0 + 1, y0 + 1) * tx) * ty


def slow(p):
    """The far layer, 64 columns a loop: thickness 0..1 at each pixel."""
    x = XX + 64 * p / BEATS
    return np.clip(0.30 + 0.55 * ripple(x, 0 * x, 16, 1, 4, 3) + 0.45 * (ripple(x, YY, 8, 2.6, 8, 5) - 0.5), 0, 1)


def fast(p):
    """The near layer, 96 columns a loop: one deep bank and a thinner one."""
    x = XX + 96 * p / BEATS
    a = np.mod(x - 52 + 48, 96) - 48
    b = np.mod(x - 98 + 48, 96) - 48
    k = np.maximum(np.exp(-(a / 13.0) ** 2), 0.5 * np.exp(-(b / 10.0) ** 2))
    return np.clip(k + 0.75 * (ripple(x, YY, 8, 2.4, 12, 9) - 0.5) * (0.3 + k), 0, 1)


def veil(out, a, step):
    a = np.round(np.clip(a, 0, 1) * 12)[..., None] / 12
    return out * (1 - a) + colours('ar_mist', whole(np.broadcast_to(step, (N, N)), 4)) * a


CROW = [['k..k', '.kk.'], ['kk..', '..kk'], ['.kk.', 'k..k']]
FLOCK = [(0, 1, 0), (6, 0, 1), (13, 1, 2)]


def crows(T, row, p, art):
    """A few crows cross the valley from right to left, one crossing a loop: 96 columns, so each is off the panel when it starts again."""
    for dx, dy, ph in FLOCK:
        x = (66 + dx - 3 * (p - 4)) % 96
        x = x - 96 if x > 80 else x
        climb = int(round(max(0, 46 - x) * 0.25)) if art else 0                        # up and over the lit rim, never across it
        T.sprite(CROW[(p + ph) % 3], x, row + (dy * 2 - 1 if art else 0) + dy + 1 - climb, dict(k=('ar_slate', 1.6)))


BULL = ['stand'] * 6 + ['low'] * 3 + ['stand'] * 2 + ['lift'] * 2 + ['bugle'] * 7 + ['lift'] * 2 + ['stand'] * 10
GRAZING = ['stand'] * 9 + ['lift'] * 2 + ['step'] * 12 + ['lift'] * 2 + ['stand'] * 7
HEADTURN = ['left'] * 15 + ['front'] * 1 + ['right'] * 10 + ['front'] * 1 + ['left'] * 5


def light(p):
    """How far the sun has come on, 0..1: up slowly to the call and back as the mist goes by."""
    return float(ease(np.array((p - 4) / 10.0)) - ease(np.array((p - 19) / 11.0)))


def breath(out, x, y, p):
    """The puff that goes out with the call: it leaves the mouth as a narrow wisp, rises and leans left, widens and thins away."""
    q = p - 13
    if not 0 <= q <= 9:
        return out
    grow = q / 9
    cx, cy = x - 1.0 - 3.4 * grow ** 0.8, y - 1.0 - 9.0 * grow
    along, across = 2.0 + 4.0 * grow, 0.9 + 1.5 * grow
    u, v = (XX - cx) * 0.5 + (YY - cy) * 0.87, -(XX - cx) * 0.87 + (YY - cy) * 0.5
    d = (u / along) ** 2 + (v / across) ** 2 + 0.7 * (vn(XX + 2 * q, YY, 2.0, 131) - 0.5)
    a = np.clip(1.25 - d, 0, 1) * 0.72 * (1 - grow) ** 0.8
    a = np.round(a * 10)[..., None] / 10
    return out * (1 - a) + colours('ar_steam', np.full((N, N), 8.0)) * a


_STILL = {}


def ground(art):
    """What never moves: the river trees, the barn, the meadow. Its colours and where it is painted, in two depths (trees; barn and meadow)."""
    if art not in _STILL:
        P = PLAN[art]
        A, B, C, twigs = Tones(), Tones(), Tones(), np.zeros((N, N))
        trees(A, twigs, P['horizon'] + 2, not art)
        meadow(B, P['horizon'])
        barn(C, *P['barn'])
        _STILL[art] = []
        for T in (A, B, C):
            im = np.zeros((N, N, 3))
            T.lay(im)
            _STILL[art].append((im, T.step >= 0))
        _STILL[art].append(twigs[..., None])
    return _STILL[art]


def grey(out, rows, x0, foot, a):
    """An animal in the mist: its own colours, `a` of the mist's blue already in them."""
    T = Tones()
    T.sprite(rows, x0, foot, INK)
    on = T.step >= 0
    im = np.zeros((N, N, 3))
    T.lay(im)
    out[on] = (im * (1 - a) + colours('ar_mist', np.full((N, N), 2.6)) * a)[on]


def scene(art, p=0):
    P = PLAN[art]
    h = P['horizon']
    S = Tones()
    S.put(YY < N, 'ar_dawn', whole(np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']]), 4))
    out = np.zeros((N, N, 3))
    S.lay(out)
    b, on = bluffs(P, 0.9 * light(p), 1.8 * light(p))
    if P['still']:                                         # beside the clock the bluffs keep one light
        b0, _ = bluffs(P, 0.45, 0.9)
        b = np.where((YY < P['still'])[..., None], b0, b)
    out[on] = b[on]
    K = Tones()
    crows(K, P['crows'], p, art)
    m = K.step >= 0
    im = np.zeros((N, N, 3))
    K.lay(im)
    out[m & (YY >= P['still'])] = im[m & (YY >= P['still'])]
    (tr, ton), (me, mon), (ba, bon), twigs = ground(art)
    rise = YY - h
    # a still bank behind the river trees, so that they stand clear of the slope
    out = veil(out, np.clip((rise + 10) / 10, 0, 1) * 0.5 * (YY >= P['still']) * (rise < 4), 2.2)
    out = out * (1 - twigs) + colours('ar_bark', np.full((N, N), 3.4)) * twigs
    out[ton] = tr[ton]
    out[mon] = me[mon]
    # the far layer: over the trees' feet, slow
    w1, w2 = slow(p), fast(p)
    out = veil(out, np.clip((rise + 1.5 + 5 * w1) / 5, 0, 1) * np.clip((11 - rise) / 8, 0, 1) * (0.30 + 0.62 * w1), 1.4 + 1.5 * w1)
    out[bon] = ba[bon]
    # over the barn's foot
    out = veil(out, np.clip((rise + 0.5 + 3 * w1) / 5, 0, 1) * np.clip((12 - rise) / 6, 0, 1) * (0.22 + 0.6 * w1), 1.4 + 1.5 * w1)
    grey(out, FAR[HEADTURN[p]], *P['far'], 0.22)
    out = veil(out, np.clip((YY - P['far'][1] + 2) / 4, 0, 1) * np.clip((P['far'][1] + 5 - YY) / 4, 0, 1) * (0.35 + 0.4 * w1), 2.1 + 1.2 * w1)
    # the near layer: faster, thick enough in its middle to hide the far bull
    out = veil(out, np.clip((rise + 1 + 5 * w2) / 5, 0, 1) * np.clip((21 - rise) / 9, 0, 1) * np.clip(1.25 * w2, 0, 0.96), 1.5 + 1.55 * w2)
    G = Tones()
    G.sprite(GRAZE[GRAZING[p]], P['graze'][0], P['graze'][1], INK)
    bull(G, *P['bull'], BULL[p])
    G.lay(out)
    # and thin about the hooves of the near ones
    low = np.round(np.interp(XX, [18, 34], [P['graze'][1], P['bull'][1]]))
    out = veil(out, np.clip((YY - low + 5) / 5, 0, 1) * np.clip((low + 5 - YY) / 5, 0, 1) * (0.18 + 0.5 * w2 + 0.2 * w1), 1.7 + 0.8 * w2)
    t = Tones()
    tufts(t)
    t.lay(out)
    return breath(out, P['bull'][0], P['bull'][1] - 20, p)


def frame_at(p, art):
    return scene(art, p)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'valley')


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(pk.shade('ar_dawn', i / 10))) for t in TEXT for i in range(0, 12)) >= 4.55
    skies = {'ozark dawn': [(y, pk.shade('ar_dawn', s)) for y, s in PLAN[False]['sky']]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies)
    pk.finish(problems, code)
