"""ruby-beach: Ruby Beach, of the Washington series.

The picture. Sunset after rain on the Olympic coast. Two great sea stacks stand in the shallows: a broad one, sheer at both
ends, with a cap of salal and a few wind-bent firs, and a tall one with a stepped shoulder on one side and a sheer wall
on the other; a small third lies farther out. Mist hangs at their feet. The low light comes from behind, between the two,
so the rock is dark plum with a coral edge toward the gap. The whole lower half is wet sand, a mirror of the sky from gold
through coral and rose to lilac, with the stacks' dark reflections standing on their heads in it. Silver drift logs, one
with its roots, lie on the damp sand at the right, and three black oystercatchers with long red bills work the edge of
the water.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): one long thin wave slides up the
sand at a slant, its edge a line of foam; behind the edge the sand shines brighter and the reflections come clear; it
stops short of the logs, then drains back and leaves the sand as it was. The birds walk a few steps away from it and
follow it down again, probing. Only the edge travels, so the mirror never changes all at once.

The face. The same beach, lower: the broad stack stays under the date, the tall one climbs the right side column and
runs off its edge, and nothing at x 10-54 above row 28 changes. The art version comes closer.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'ruby-beach'
FRAMES, SPEED = 48, 200
META = {"title": "Ruby Beach", "category": "nature",
        "description": "Sea stacks stand over the wet sand of Ruby Beach at sunset as one thin wave slides in and drains "
                       "away, and oystercatchers step back from it. #washington #ocean #pixelart"}
TEXT = ('#0A2440', '#520832')         # the series' pair, dark on a pale sky: relative luminance 0.275 or more behind it

# shadow (0) .. full light (10)
pk.register_ramps({
    # the sunset: lilac (0-1), rose (2-3), coral (4-5), gold (6-8), pale gold (9-10); all of it safe behind the text
    'wa_ruby_sky': pk.make_ramp(['#B295D6', '#D69CC8', '#F59EAE', '#FF9C82', '#FFB566', '#FFD57C', '#FFF1BA']),
    # the same light in wet sand: violet (0-1), mauve (2-3), rose (4-5), coral (6-7), gold to shine (8-10)
    'wa_ruby_mirror': pk.make_ramp(['#5E4686', '#8A62A2', '#BC7CAE', '#E48C9E', '#F9997E', '#FFC07A', '#FFEBB8']),
    # rain cloud, lit from below: lilac (0-3), rose (4-6), coral-gold rim (8-10); all safe behind the text
    'wa_ruby_cloud': pk.make_ramp(['#A08EC8', '#B49CD0', '#CDA4CC', '#EFA8B0', '#FFB890', '#FFDC9C']),
    # wet rock against the light: plum-black (0-2), plum (3-5), mauve-brown (6-7), coral edge (8-10)
    'wa_ruby_rock': pk.make_ramp(['#1C1232', '#2E1D44', '#472C56', '#674062', '#96586A', '#D8785E', '#FFB474']),
    # damp sand: plum (0-2), mauve-brown (3-6), rose-tan (7-10)
    'wa_ruby_sand': pk.make_ramp(['#3A2650', '#573A62', '#7A5070', '#A06A78', '#C88C82', '#F0B898']),
    # drift logs: violet shade (0-2), silver (4-7), warm cream where the light lands (8-10)
    'wa_ruby_log': pk.make_ramp(['#2A2042', '#4C3E60', '#7A6A84', '#AC9CA8', '#DEC8BE', '#FFE8C4']),
    # salal and firs against the light: blue-black to mossy green
    'wa_ruby_fir': pk.make_ramp(['#0E1A2E', '#14303A', '#1F4A44', '#3E6A4A', '#7E8A52', '#E0A860']),
})


# ---- helpers, as the series' opener has them

def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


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


def dot(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[y, x] = im[y, x] * (1 - a) + arr(c) * a


YY, XX = np.mgrid[0:N, 0:N].astype(float)

# ---- the picture's plan, for the art version and the face
# sky: (row, step); mirror: (rows below the horizon, step); hor: the horizon's row; glow: the column of the brightest light
# stacks, back to front: left and right edges as (row, x) down the rock, its crest as (x, row), its foot row, its faces as
# (x, row, tone), which side takes the light, and how far its reflection is pressed
# wave: the lowest and highest reach of the water's edge at column 0; it lies SLANT rows higher for each column
SLANT = 0.16
PLAN = {
    False: dict(
        hor=37, glow=40, open=lambda x: (x > 47) & (x < 46),
        sky=[(0, 0.4), (9, 1.6), (18, 3.1), (25, 4.8), (31, 7.0), (36, 9.0)],
        mirror=[(0, 9.4), (5, 8.2), (10, 6.6), (17, 4.8), (27, 3.6)],
        clouds=[(3, 9, 9, 1.6, 0.4), (61, 4, 10, 1.8, 0.2), (12, 2, 8, 1.2, 0.0), (45, 1, 9, 1.0, 0)],
        stacks=[
            dict(left=[(32, 38), (38, 37)], right=[(32, 42), (35, 42), (36, 45), (38, 46)], crest=[(37, 34), (39, 33.4), (41, 34.4), (43, 36), (46, 36)], foot=38,
                 faces=[(40, 35, 4), (43, 36, 5)], lit=0, press=0.3),
            dict(left=[(28, 7), (33, 5), (37, 4), (41, 2)], right=[(28, 31), (33, 33), (37, 33), (41, 35)],
                 crest=[(2, 33), (6, 30), (9, 29), (14, 29), (20, 28), (26, 29), (30, 29), (33, 31), (36, 35)], foot=41,
                 faces=[(5, 36, 2), (8, 32, 3.4), (11, 38, 1.4), (15, 33, 2.6), (18, 39, 3.4), (22, 34, 1.6), (25, 38, 2.8),
                        (28, 32, 3.8), (31, 36, 5), (33, 40, 4), (2, 40, 1)],
                 lit=1, press=0.44, cap=3, seed=47),
            dict(left=[(10, 59), (14, 57.4), (18, 57), (19, 54.4), (26, 54), (27, 51), (34, 50), (35, 47), (40, 46.4), (44, 44)],
                 right=[(10, 65), (44, 65)], crest=[(44, 13), (57, 14), (59, 12.4), (60, 10.4), (63, 9), (64, 10)], foot=44,
                 faces=[(59, 13, 5.6), (63, 12, 3), (58, 18, 4), (62, 20, 1.4), (56, 23, 5.8), (59, 27, 3), (63, 30, 1), (53, 31, 5.6),
                        (57, 34, 3.4), (61, 38, 1.6), (49, 39, 5.4), (53, 41, 3.2), (58, 43, 1.6)],
                 ledges=[(54, 57, 19), (51, 54, 27), (47, 51, 35)], lit=-1, press=0.38, rough=0.8)],
        firs=[('mid', 13, 30), ('tall', 6, 31), ('low', 19, 29), ('low', 28, 30)],
        logs=dict(dx=1, dy=1), dry=75, wave=(51.0, 61.5),
        birds=[('near', 6, 60, 0, 4, 1), ('near', 29, 63, 5, 2, -1), ('far', 20, 55, 9, 5, 1)]),
    True: dict(
        hor=28, glow=37, open=lambda x: x > 60,
        sky=[(0, 0.2), (6, 1.4), (12, 3.0), (18, 5.0), (23, 7.2), (28, 9.2)],
        mirror=[(0, 9.6), (6, 8.4), (12, 6.8), (20, 5.0), (35, 3.4)],
        clouds=[(11, 3, 12, 1.8, 0.2), (31, 8, 8, 1.2, 1.0), (61, 5, 9, 1.8, 0.6), (27, 1, 9, 1.4, 0)],
        stacks=[
            dict(left=[(22, 34), (30, 34)], right=[(22, 37), (26, 38), (27, 40), (30, 41)], crest=[(33, 24), (35, 23.6), (37, 25), (39, 27), (41, 28)], foot=30,
                 faces=[(35, 26, 4), (38, 28, 5)], lit=0, press=0.3),
            dict(left=[(14, 5), (19, 4), (23, 2), (28, 2), (34, 0)], right=[(14, 28), (18, 30), (22, 30), (27, 32), (31, 32), (34, 34)],
                 crest=[(0, 22), (3, 17), (6, 15), (12, 15), (17, 13), (23, 14), (28, 15), (31, 18), (35, 25)], foot=34,
                 faces=[(3, 22, 2.4), (6, 18, 3.6), (9, 27, 1.2), (4, 32, 1), (13, 20, 2.4), (15, 29, 3.6), (19, 17, 1.6),
                        (20, 24, 3.2), (22, 32, 1.4), (25, 19, 3.8), (26, 27, 2.2), (30, 22, 5), (30, 30, 4), (33, 33, 4.6),
                        (11, 33, 2.4)],
                 lit=1, press=0.48, cap=5),
            dict(left=[(4, 52), (9, 50.6), (14, 50), (15, 46.4), (22, 45.4), (23, 42), (30, 41), (31, 37.6), (36, 37), (39, 34.6)],
                 right=[(4, 58), (14, 57.6), (15, 58.4), (27, 58), (28, 59.4), (36, 59.6), (39, 61.4)],
                 crest=[(38, 4), (50, 8.4), (52, 7), (53, 5), (56, 3), (58, 4), (60, 10)], foot=39,
                 faces=[(52, 9, 5.6), (56, 8, 3), (51, 14, 4), (56, 16, 1.4), (48, 19, 5.8), (52, 22, 3), (56, 26, 1), (44, 27, 5.6),
                        (49, 29, 3.6), (54, 33, 1.8), (40, 35, 5.4), (45, 36, 3.4), (50, 38, 2), (58, 37, 0.8)],
                 ledges=[(46, 50, 15), (42, 46, 23), (37, 42, 31)], lit=-1, press=0.43, rough=0.8)],
        firs=[('mid', 14, 16), ('tall', 7, 17), ('low', 20, 14), ('low', 28, 17)],
        logs=dict(dx=0, dy=0), dry=74, wave=(45.0, 59.5),
        birds=[('near', 6, 58, 0, 4, 1), ('near', 29, 62, 5, 2, -1), ('far', 20, 53, 9, 5, 1)]),
}


# ---- the sky

def sky(P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    s = s + 1.3 * np.exp(-((XX - P['glow']) / 15) ** 2 - ((YY - P['hor']) / 9.0) ** 2)
    im = colours('wa_ruby_sky', whole(s, 2))
    for i, (cx, cy, r, high, warm) in enumerate(P['clouds']):         # what is left of the rain: long level drifts
        ux, uy = (XX - cx) / r, (YY - cy) / high
        d = np.hypot(ux, uy) + 0.5 * (vn(XX, 2 * YY, 3.4, 11 + i) - 0.5)
        on = d < 1
        im[on] = colours('wa_ruby_cloud', whole(np.clip(2.6 + warm + 3.6 * uy, 0.5, 9)))[on]
    return im


# ---- the stacks

def stack(S, seed):
    """One sea stack: its picture and where it stands. Faces are hand-placed and leaning, each pixel taking the nearest,
    with a dark crack under some; the edge toward the light is coral."""
    at = lambda pts, v: np.interp(v, [p[0] for p in pts], [p[1] for p in pts])
    rough = S.get('rough', 1.5 if S['lit'] else 0.6) * (vn(YY, 0 * YY, 1.7, seed) - 0.5)
    crest = at(S['crest'], XX) + 1.4 * (vn(XX, 0 * XX, 1.9, seed + 1) - 0.5)
    on = (XX >= np.round(at(S['left'], YY) + rough)) & (XX <= np.round(at(S['right'], YY) - rough))
    on &= (YY >= np.round(crest)) & (YY <= S['foot'])
    wx, wy = XX + 1.5 * (vn(XX, YY, 2.6, seed + 2) - 0.5), YY + 2.0 * (vn(XX, YY, 2.3, seed + 3) - 0.5)
    best, second = np.full((N, N), 1e9), np.full((N, N), 1e9)
    tone, low = np.zeros((N, N)), np.zeros((N, N))
    for fx, fy, t in S['faces']:
        dx, dy = wx - fx, wy - fy
        d = np.hypot(1.25 * dx + 0.35 * dy, 0.72 * dy)
        take = d < best
        second = np.where(take, best, np.minimum(second, d))
        tone, low, best = np.where(take, t, tone), np.where(take, dy, low), np.where(take, d, best)
    s = tone + 0.9 * (vn(XX, YY, 1.6, seed + 4) - 0.5)
    s = np.where((second - best < 0.55) & (low > 0), s - 1.6, s)
    s = s - 0.9 * ease((YY - S['foot'] + 3) / 3)                      # wet and dark at the foot
    pad = np.pad(on, 1)
    if S['lit']:
        edge = on & ~pad[1:-1, 2:] if S['lit'] > 0 else on & ~pad[1:-1, :-2]
        s = np.where(edge, np.maximum(s, 7.4 + 1.6 * (vn(YY, 0 * YY, 2.2, seed + 6) - 0.4)), s)
    top = on & ~pad[:-2, 1:-1]
    s = np.where(top, np.maximum(s, 5.4), s)
    for x0, x1, row in S.get('ledges', ()):                           # flat shelves that catch the light
        shelf = on & (XX >= x0) & (XX <= x1) & (YY == row + (XX > x0 + 2))
        s = np.where(shelf, 7.6, s)
    im = colours('wa_ruby_rock', whole(np.clip(s, 0, 9.4)))
    if S.get('cap'):                                                  # salal and low wind-clipped trees over the top
        deep = S['cap'] * (0.45 + 0.9 * vn(XX, 0 * XX, 3.1, seed + 8))
        leaf = on & (YY < crest + deep)
        g = 1.6 + 1.8 * (vn(XX, 1.4 * YY, 1.9, seed + 9) - 0.4) + 2.0 * top
        im[leaf] = colours('wa_ruby_fir', whole(np.clip(g, 0, 4.4)))[leaf]
    return im, on


# firs bent by the sea wind: the trunk leans right, long boughs on the lee side, short ones to windward
FIRS = {
    'tall': ['......ab..', '.....bbb..', '.....bbbbc', '....bbb...', '...bbbbbc.', '....bbbbbc', '..bbbbb...', '..bbbbbbc.', '...bbbbbbc',
             '.bbbbb....', '..bbbbbc..', '..bbb.....', '..bb......'],
    'mid': ['....ab.', '...bbbc', '...bb..', '..bbbbc', '..bbb..', '.bbbbbc', '.bbb...', '.bb....'],
    'low': ['...bbc.', '.bbbbbc', 'bbbbbb.'],
}
FIR = {'a': 2.4, 'b': 0.8, 'c': 3.4}


def land(P):
    """Everything that stands: the stacks with their firs. Gives its picture, cover, and each stack alone for the mirror."""
    im, cover, alone = np.zeros((N, N, 3)), np.zeros((N, N), bool), []
    for i, S in enumerate(P['stacks']):
        one, on = stack(S, S.get('seed', 20 + 13 * i))
        if i == 0:                                                    # the far one is paler: more air in front of it
            one = one * 0.45 + arr('#C47C94') * 0.55
        if S.get('cap'):
            for kind, x, foot in P['firs']:
                rows = FIRS[kind]
                for j, row in enumerate(rows):
                    for k, ch in enumerate(row):
                        q = (foot - len(rows) + 1 + j, x + k - 3)
                        if ch in FIR and 0 <= q[0] < N and 0 <= q[1] < N:
                            one[q], on[q] = colours('wa_ruby_fir', np.array(FIR[ch])), True
        im[on], cover = one[on], cover | on
        alone.append((one, on, S['foot'], S['press']))
    return im, cover, alone


# ---- the wet sand

def edge_at(P, p):
    """How far up the sand the water's edge is at pose p (its row at column 0), and how much foam it carries."""
    low, high = P['wave']
    up, back = float(ease((p - 1) / 13.0)), float(ease((p - 16) / 14.0))
    return low + (high - low) * (up - back), float(ease(p / 3.0) * (1 - ease((p - 14) / 5.0)))


def reach(x=XX):
    """The wandering line of the edge: rows to add at each column."""
    return -SLANT * x + 2.2 * (vn(x, 0 * x, 11, 71) - 0.5) + 1.0 * (vn(x, 0 * x, 4.3, 72) - 0.5)


def beach(P, p, alone):
    """Sea, shining sand and reflections."""
    h = P['hor']
    down = YY - h
    s = np.interp(down, [r for r, _ in P['mirror']], [v for _, v in P['mirror']])
    s = s + 0.9 * np.exp(-((XX - P['glow']) / (6 + 0.35 * down)) ** 2) * (1 - 0.5 * ease(down / 30))
    line, foam = edge_at(P, p)
    edge = np.round(line + reach())
    film = YY < edge                                                  # under the thin sheet of water
    bars = vn(XX + 1.1 * YY, 3.9 * YY, 5.6, 53)                       # ridges of damp sand between the shining hollows
    ridge = (bars < 0.30) & (down > 8)
    s = np.where(ridge & ~film, s - 1.5, s)
    s = np.where(film, s + 0.8, s)
    sea = YY < np.round(P['wave'][0] - 5 + 0.8 * reach())
    s = np.where(sea, s - 2.6 * (vn(XX, 4 * YY, 5.0, 52) > 0.56) * (1 - 0.5 * ease(down / 12)), s)
    im = colours('wa_ruby_mirror', whole(s, 2))
    for one, on, foot, press in alone:                                # each stack on its head, rows in pairs a little apart
        top = int(np.nonzero(on.any(1))[0].min())
        for y in range(foot + 1, N):
            src = foot - int((y - foot - 1) / press)
            if src < top:
                break
            j = y - foot
            shift = int(round((0.4 + 0.05 * j) * math.sin(2 * math.pi * ((y // 2) * 0.29))))
            for x in range(N):
                q = x + shift
                if not 0 <= q < N or not on[src, q]:
                    continue
                wet = film[y, x]
                a = (0.92 if wet else 0.84) - (0.16 if ridge[y, x] and not wet else 0) - 0.010 * j
                t = min(1.0, float(one[src, q] @ np.array([0.3, 0.55, 0.15])) / 150)
                dark = arr('#38245C') * (1 - t) + arr('#A86088') * t
                im[y, x] = im[y, x] * (1 - a) + dark * a
    # breakers out beyond the stacks: broken level lines
    for r, (a, b) in enumerate([(2, 0.50), (5, 0.55), (9, 0.62)]):
        run = vn(XX, 0 * XX, 6.0, 80 + r)
        on = (YY == h + a) & (run > b) & sea & P['open'](XX)
        im[on] = colours('wa_ruby_mirror', np.array(9.8))
    # the edge: a line of foam while it runs up, a thin shine as it drains
    lip = (YY == edge) & (YY > h + 4)
    a = (0.30 + 0.70 * foam)
    im[lip] = im[lip] * (1 - a) + arr('#FFF4DC') * a
    lace = (YY == edge - 1) & (vn(XX, 0 * XX, 2.6, 73) > 0.55) & (YY > h + 4)
    im[lace] = im[lace] * (1 - 0.6 * foam) + arr('#FFF4DC') * 0.6 * foam
    return im, film


def shore(im, P):
    """The damp sand above the waves' reach, at the right, where the logs lie."""
    top = P['dry'] - 0.40 * XX + 2.0 * (vn(XX, 0 * XX, 7, 61) - 0.5)
    on = YY >= np.round(top)
    s = 3.4 + 2.2 * (vn(XX, 2.6 * YY, 4.0, 62) - 0.4) + 2.4 * (YY <= np.round(top))
    im[on] = colours('wa_ruby_sand', whole(s))[on]


# the pile, back to front: the near end and the far end as (x, row), the width at each, tone; then how far it bends up
LOGS = [((51, 47.4), (68, 52.0), 2.0, 3.8, -0.8, 0.3), ((47.5, 58), (67, 51.2), 5.2, 4.4, 0.3, 0.6),
        ((53, 62.6), (67, 59.4), 3.0, 4.6, -0.4, -0.4)]
BIG = 1
# the roots of the big one: where each ends, from its near end, and its width at the base
ROOTS = [(-4.6, 4.4, 2.2), (-2.2, -6.2, 3.0), (-6.6, -4.4, 2.6), (-8.0, -0.4, 2.6), (-1.0, 5.0, 1.8)]

def logs(im, P):
    dx, dy = P['logs']['dx'], P['logs']['dy']
    for n, ((x0, y0), (x1, y1), w0, w1, more, bend) in enumerate(LOGS):
        x0, x1, y0, y1 = x0 + dx, x1 + dx, y0 + dy, y1 + dy
        ln = math.hypot(x1 - x0, y1 - y0)
        ax, ay = (x1 - x0) / ln, (y1 - y0) / ln
        along = (XX - x0) * ax + (YY - y0) * ay
        t = np.clip(along / ln, 0, 1)
        off = -(XX - x0) * ay + (YY - y0) * ax + bend * 4 * t * (1 - t)                  # below the middle: positive
        half = (w0 + (w1 - w0) * t) / 2 + 0.6 * (vn(along, 0 * along, 3.6, 90 + n) - 0.5)
        if n == BIG:                                                    # the trunk flares into its roots
            half = half + 1.5 * ease(1 - along / 5)
        torn = 1.6 * (vn(off, 0 * off, 1.3, 98 + n) - 0.3)            # a broken end, not a sawn one
        on = (along >= torn) & (along <= ln) & (np.abs(off) <= half)
        under = (along >= 1) & (along <= ln) & (off > half) & (off <= half + (2.6 if n == 0 else 1.5))
        im[under] = colours('wa_ruby_sand', np.array(0.4))
        if n == BIG:
            for rx, ry, w in ROOTS:
                for side, st in ((0.8, 1.6), (0.0, 7.2))[ry < -3:]:   # its shade, then the lit wood
                    for q in np.arange(0, 1.001, 0.04):
                        bx = x0 + 1.5 + rx * q + side
                        by = y0 + ry * q - 0.9 * math.sin(math.pi * q) * math.copysign(1, ry) + side
                        r = w / 2 * (1 - 0.62 * q)
                        for Y in range(int(by - 2), int(by + 3)):
                            for X in range(int(bx - 2), int(bx + 3)):
                                if math.hypot(X - bx, Y - by) <= max(r, 0.55):
                                    dot(im, X, Y, colours('wa_ruby_log', np.array(st - (1.8 if ry > 0 else 0) - 1.2 * q * (st > 2))))
        u = off / half
        s = np.select([u < -0.45, u < 0.15, u < 0.6], [8.4, 6.0, 4.0], 2.4) + more
        s = s - 1.6 * ((vn(along, 5 * off, 3.2, 95 + n) > 0.64) & (np.abs(u) < 0.5))      # long checks in the grain
        im[on] = colours('wa_ruby_log', whole(np.clip(s, 0.6, 9.4)))[on]
    for i, j, st in ((0, 0, 1.2), (1, 0, 1.8), (0, 1, 1.8), (-1, 0, 2.4)):                # the hollow between the roots
        dot(im, int(LOGS[BIG][0][0]) + dx + i, int(LOGS[BIG][0][1]) + dy + j, colours('wa_ruby_log', np.array(st)))


# ---- mist at the stacks' feet

def mist(im, P, p):
    """Mist that stands thickest on the water round each foot and thins as it climbs the rock, spilling past its sides."""
    far = P['stacks'][0]                                              # the far one only has a bright line of water
    row = far['foot'] + 1
    on = (YY == row) & (XX >= far['left'][-1][1] + 1) & (XX <= far['right'][-1][1] - 2) & ~P['rock'][row]
    im[on] = arr('#FFE6BE')
    for i, S in enumerate(P['stacks'][1:]):
        lo, hi = S['left'][-1][1], S['right'][-1][1]
        tall = 2.2 + 5.0 * vn(XX, 0 * XX, 6.5, 33 + i)
        up = S['foot'] + 1 - YY
        a = np.where(up >= 0, ease(1 - up / tall), ease(1 + up / 2.0))
        a = a * ease((XX - lo + 6) / 7) * ease((hi + 6 - XX) / 7)
        a = np.round(0.72 * a * 6) / 6
        im[:] = im * (1 - a[..., None]) + arr('#F0A4B4') * a[..., None]
        on = (YY == S['foot'] + 2) & (XX >= lo - 1) & (XX <= hi + 1) & (vn(XX, 0 * XX, 2.8, 39 + i) > 0.62)
        im[on] = arr('#FFD8BC')


# ---- the oystercatchers

BIRD = {'k': '#1A1030', 'g': '#43345E', 'o': '#FF4318', 'e': '#FF8A3C', 'l': '#FFDCD0'}
# near: 11 px with the bill; the foot row is the last
NEAR = {
    'stand': ['.....kk....', '.....keoooo', '.gggkkk....', 'ggkkkkk....', '.kkkkk.....', '...l.l.....', '...l.l.....'],
    'step': ['.....kk....', '.....keoooo', '.gggkkk....', 'ggkkkkk....', '.kkkkk.....', '...ll......', '..l..l.....'],
    'pass': ['.....kk....', '.....keoooo', '.gggkkk....', 'ggkkkkk....', '.kkkkk.....', '....l......', '....ll.....'],
    'dip': ['...........', '.ggg.......', 'ggkkkkk....', '.kkkkkke...', '..kkk..oo..', '...l.l...o.', '...l.l....o'],
}
FAR = {
    'stand': ['....kk...', '....keooo', '.ggkk....', 'gkkkk....', '.kkk.....', '..l.l....'],
    'step': ['....kk...', '....keooo', '.ggkk....', 'gkkkk....', '.kkk.....', '.l..l....'],
    'pass': ['....kk...', '....keooo', '.ggkk....', 'gkkkk....', '.kkk.....', '..ll.....'],
    'dip': ['.........', '.gg......', 'gkkkk....', '.kkkke...', '..kk.oo..', '..l.l..o.'],
}


def birds(im, P, p):
    """Each bird probes, walks up the sand ahead of the water, waits, and walks down after it: (kind, x, foot row, lag,
    steps, which way it faces at rest)."""
    for kind, x, foot, lag, steps, faces in P['birds']:
        sheet = NEAR if kind == 'near' else FAR
        go, home = 4 + lag // 3, 18 + lag // 3 if faces > 0 else 27     # the last one waits for room
        out = min(max((p - go) // 1, 0), steps) - min(max(p - home, 0), steps)
        moving = go < p <= go + steps or home < p <= home + steps
        back = p > home                                               # walking home it faces the sea
        if moving:
            pose = ['step', 'pass'][(p - go) % 2]
        elif (p - lag) % BEATS in ((1, 2, 3, 13, 14, 15, 26, 27, 28) if kind == 'near' else (1, 2, 3, 12, 13)):
            pose = 'dip'
        else:
            pose = 'stand'
        out_now = go < p <= home
        left = faces < 0 and not out_now or back and p <= home + steps
        rows = sheet[pose]
        wide = len(rows[0])
        x0, f0 = x + out, foot + int(round(out / 3.0)) - 2
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != '.':
                    dot(im, x0 + (wide - 5 - i if left else i), f0 - len(rows) + 1 + j, BIRD[ch])
        for i, ch in enumerate(rows[-3]):                             # its faint reflection
            if ch == 'k':
                for j in (1, 2):
                    dot(im, x0 + (wide - 5 - i if left else i), f0 + j, '#5A3A72', 0.5 - 0.15 * j)


# ---- composing

_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        _STILL[art] = sky(P), land(P)
    return _STILL[art]


def frame_at(p, art, with_birds=True):
    P = PLAN[art]
    above, (rock, cover, alone) = still(art)
    im, _ = beach(P, p, alone)
    im = np.where((YY < P['hor'])[..., None], above, im)
    im[cover] = rock[cover]
    P['rock'] = cover
    mist(im, P, p)
    shore(im, P)
    logs(im, P)
    if with_birds:
        birds(im, P, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'tide')


if __name__ == '__main__':
    assert all(pk.contrast(rgb(t), rgb(hexc(c))) >= 4.5 for t in TEXT for c in sky(PLAN[False])[4:26, 10:54].reshape(-1, 3))
    skies = {'sunset': [(y, pk.shade('wa_ruby_sky', s)) for y, s in PLAN[False]['sky']]}
    keep = {hexc(c) for c in sky(PLAN[False])[0:28, 32]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
