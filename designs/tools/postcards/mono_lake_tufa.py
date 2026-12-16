"""mono-lake-tufa: tufa towers in Mono Lake at sunset, for the California series.

The picture. The last sun of a still evening in May at Mono Lake, under the east side of the Sierra. A cluster of tufa, the pale
limestone that springs once built under the water, stands out of the lake: crooked columns of stacked knobs, wider in places
higher up, cream and rose where the low sun on the left still reaches them, violet and slate in the shade. A smaller group stands
further out. The lake is flat as glass and holds all of it upside down, a little darker and bluer: the towers, two thin lit clouds
and the thin line of purple mountains with a last trace of snow. Only a few long level ripples cross it.

Something alive. California gulls, white with grey wings. One sits on a nest of twigs on a ledge, one stands on top of a spire.

The story, once a loop (48 frames at 200 ms, on the shared three-frame beat). Frame 0: a gull comes in low over the water with its
reflection beneath it. The tip of its wing touches the water; it rises and lands on the ledge beside the sitting bird, which
shuffles and opens its bill. One ring spreads from the place it touched and breaks the mirror in slow whole steps, then the glass
closes. The shade creeps a little way up the towers and eases back. The gull lifts off, goes out to the right, and one comes in
low again, as at the start.

The face. The tallest towers, three unlike broken spires on one mass, stand in the left side column; the rest of the cluster steps down below the date, and the clock and
the date sit on plain evening sky. Nothing at x 10-54 above row 28 changes.

Text: the series' day and sunset pair. Ramps: ca_mono_sky is safe behind it from step 2.0.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'mono-lake-tufa'
FRAMES, SPEED = 48, 200
META = {"title": "Mono Lake", "category": "nature",
        "description": "Pale tufa towers stand mirrored in still Mono Lake at sunset, with gulls on their ledges and a thin line of "
                       "purple mountains beyond. #monolake #sunset #pixelart"}
TEXT = ('#2C1660', '#581E08')         # the series' day and sunset pair

pk.register_ramps({
    # the evening sky: violet-blue (0-3), lilac (4-5), rose (6-7), apricot (8-10)
    'ca_mono_sky': pk.make_ramp(['#5664B4', '#8E9ADC', '#B6AEE2', '#E4AECB', '#FFB59C', '#FFDCA4']),
    # the same sky in the water, step for step: deeper and bluer
    'ca_mono_water': pk.make_ramp(['#1C2664', '#34448E', '#5C5CA8', '#966CA8', '#C67C94', '#E6AA8A']),
    # tufa: slate and violet shade (0-4), rose (5-6), cream in the last sun (8-10)
    'ca_mono_tufa': pk.make_ramp(['#2C2A58', '#514F86', '#8577A6', '#CB94A4', '#F6D2B0', '#FFF6DC']),
    # tufa in the water, step for step: darker and bluer
    'ca_mono_mirror': pk.make_ramp(['#1C2250', '#303A76', '#525494', '#84689C', '#B88EA8', '#D8B8BE']),
    # the far mountains: purple, with cool lilac snow at the top of the ramp
    'ca_mono_range': pk.make_ramp(['#3E3474', '#56458A', '#7358A0', '#9478BC', '#BCAEE0', '#ECE4F6']),
    'ca_mono_range_mirror': pk.make_ramp(['#2A2C68', '#3A3A7C', '#50488E', '#665AA0', '#8078B4', '#A89CC8']),
})
MIRROR = {'ca_mono_sky': 'ca_mono_water', 'ca_mono_tufa': 'ca_mono_mirror', 'ca_mono_range': 'ca_mono_range_mirror'}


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


# ---- tufa: columns of stacked knobs

def tufa(columns):
    """A cluster of tufa as (mask, step of ca_mono_tufa). columns, far ones first: dict(line=[(row, left edge, right edge)] from the
    tip to the foot, laid by hand; step: its own light; seed; knob: the mean radius of its knobs; cut:
    keep to the edges as laid, where round knobs would make a cap). Each column is a pile of round
    knobs on one crooked shaft. A pixel belongs to the knob that stands out furthest there; its tone is the column's own light (cream toward
    the sun on the left, rose, then slate away from it), then the knob's, with a dark pit under some of the knobs."""
    on, step = np.zeros((N, N), bool), np.zeros((N, N))
    for col in columns:
        rows, left, right = (np.array(v, float) for v in zip(*col['line']))
        rnd = np.random.RandomState(col['seed'])
        size = col.get('knob', 2.1)
        knobs = []
        y = rows[0] + 0.7
        while y < rows[-1] + 0.5:
            a, b = np.interp(y, rows, left), np.interp(y, rows, right)
            n = max(1, int(round((b - a) / (1.5 * size))))
            for i in range(n):
                r = size * rnd.uniform(0.75, 1.2)
                x = (a + b) / 2 if n == 1 else a + 0.62 * r + (b - a - 1.24 * r) * (i + rnd.uniform(-0.15, 0.15)) / (n - 1)
                u = np.clip((2 * x - a - b) / max(1, b - a), -1, 1)
                knobs.append((x, y + rnd.uniform(-0.8, 0.8), r, 2.0 * math.sqrt(1 - u * u) + rnd.uniform(-0.5, 0.5), rnd.uniform() < 0.42))
            y += 1.25 * size
        best, tone = np.full((N, N), -9.0), np.full((N, N), -1.6)
        a, b = np.interp(YY, rows, left), np.interp(YY, rows, right)
        body = np.clip((2 * XX - a - b) / np.maximum(b - a, 1), -1.1, 1.1)
        for kx, ky, r, z, pit in knobs:
            dx, dy = (XX - kx) / r, (YY - ky) / (0.9 * r)
            d2 = dx * dx + dy * dy
            top = np.where(d2 < 1.05, z + r * np.sqrt(np.clip(1.05 - d2, 0, 1)), -9)
            s = -1.2 * dx - 1.4 * dy - 2.4 * (pit & (dy > 0.2) & (np.abs(dx - 0.15) < 0.75 - 0.3 * dy))
            tone = np.where(top > best, s, tone)
            best = np.maximum(best, top)
        shaft = (XX >= a + 0.4) & (XX <= b - 0.4) & (YY >= rows[0] + 1)
        mine = ((best > -9) | shaft) & (YY <= rows[-1]) & (YY >= rows[0] - 1)
        if col.get('cut'):                               # keep to the hand-laid edges, so that a broken tip stays sharp
            mine = (XX >= np.round(a)) & (XX <= np.round(b)) & (YY >= rows[0]) & (YY <= rows[-1])
        edge = body + 0.10 + 0.5 * (vn(XX, YY, 3.0, col['seed']) - 0.5)
        side = np.interp(edge, [-0.5, -0.28, 0.0, 0.34, 0.6, 1.1], [3.4, 2.6, 0.4, -2.0, -3.2, -3.8])
        s = col['step'] + side + tone
        on |= mine
        step = np.where(mine, np.clip(s, 0.6, 9.6), step)
    return on, step


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        sky=[(0, 0.4), (7, 2.0), (16, 4.2), (24, 6.8), (30, 8.8), (34, 9.8)],
        clouds=[[(6, 47, 52, 5.0), (7, 41, 57, 6.4), (8, 36, 46, 7.4), (8, 51, 54, 7.0)], [(14, -2, 4, 6.2), (15, -2, 9, 7.6), (16, 0, 5, 8.4)]],
        shore=34, range=[(-1, 30), (5, 31.6), (12, 32), (24, 31), (33, 32.4), (38, 31), (44, 29), (47, 30.4), (51, 28.4), (56, 30.6), (60, 31.6), (65, 31)],
        far=dict(foot=36, columns=[
            dict(line=[(31.4, 60, 62), (33, 59.4, 63), (36, 58, 65)], step=5.4, seed=3, knob=1.5),
            dict(line=[(27.2, 56, 57.4), (28.4, 54.2, 58.2), (30, 54.8, 59), (31.4, 54.4, 58), (33, 53.4, 58.4), (36, 52, 60)], step=5.8, seed=5, knob=1.7),
            dict(line=[(33.6, 49.6, 52), (36, 48.4, 54)], step=5.8, seed=6, knob=1.4)]),
        near=dict(foot=39, columns=[
            dict(line=[(16.4, 26.4, 29.4), (18, 25, 30), (20, 25.4, 31.4), (22, 26.6, 30.4), (25, 24.6, 29.6), (29, 25, 31.4), (33, 24, 32), (39, 22, 34)], step=4.6, seed=11),
            dict(line=[(21, 10.8, 12), (22.6, 10, 13.2), (25, 9.4, 12.6), (28, 9, 13)], step=5.2, seed=19, knob=1.5),
            dict(line=[(17.4, 5.4, 6.6), (19, 5, 8.4), (21, 5.6, 9.8), (23.4, 4.6, 10.4), (26, 5.6, 11.4), (29, 4.4, 12.6), (32, 5.6, 13.4), (36, 4, 15), (39, 3, 17)], step=6.0, seed=12, knob=1.9),
            dict(line=[(9.4, 17, 18.4), (11, 16.4, 20.4), (12.6, 16, 23), (15, 16.6, 23.4), (17, 17.8, 23), (19, 17.6, 25), (22, 16.4, 25.4), (25, 16.6, 23.6), (28, 15, 24), (31, 15.4, 26), (35, 13.6, 26), (39, 12, 28)], step=6.0, seed=13, knob=2.2),
            dict(line=[(30, 1, 3.6), (32, -0.4, 5.4), (35, 0.6, 6), (39, -2, 8)], step=5.8, seed=14, knob=2.0),
            dict(line=[(30.6, 30.4, 40.4), (33, 30, 41), (36, 31, 41), (39, 28, 44)], step=5.0, seed=15),
            dict(line=[(35.6, 15, 19), (37, 10, 23), (39, 7, 31)], step=5.6, seed=16, knob=1.8)]),
        ripples=[(43, 46, 63), (51, 0, 9), (57, 25, 36)],
        nest=(32, 30), stand=(25, 15, True), land=(38, 30), touch=(43, 53), climb=1,
    ),
    False: dict(
        sky=[(0, 2.3), (10, 2.6), (20, 3.7), (27, 6.2), (32, 8.2), (36, 9.8)],
        clouds=[[(27, 22, 29, 6.8), (28, 18, 40, 7.8), (29, 27, 34, 9.0)]],
        shore=36, range=[(-1, 33), (12, 34), (22, 33.4), (30, 34.4), (36, 32.6), (40, 31), (43, 32.4), (47, 30.4), (51, 32.6), (56, 33.6), (60, 33), (65, 34)],
        far=dict(foot=38, columns=[
            dict(line=[(34, 61, 63), (35.6, 60, 64), (38, 59, 66)], step=5.6, seed=3, knob=1.5),
            dict(line=[(29.6, 56.4, 58), (31, 54.8, 59), (33, 55.4, 58.6), (35, 54, 59), (38, 52.6, 60.6)], step=5.8, seed=5, knob=1.6)]),
        near=dict(foot=41, columns=[
            dict(line=[(30, 16.4, 19), (31.4, 15.4, 20), (33, 16, 21), (34, 16.6, 20.6), (37, 15, 21), (41, 13, 23)], step=4.6, seed=11),
            dict(line=[(21, 0, 1), (22, 0, 2), (23, -1, 3), (25, -1, 3), (26, -1, 2), (27, -1, 3), (29, -1, 4), (31, -2, 7), (41, -3, 9)], step=6.0, seed=17, knob=1.7, cut=True),
            dict(line=[(18, 12, 12), (19, 11, 13), (20, 11, 13), (22, 10, 14), (23, 10, 13), (24, 10, 13), (25, 9, 14), (27, 9, 14), (28, 9, 13), (31, 8, 14), (34, 8, 15), (41, 7, 18)], step=5.2, seed=13, knob=1.6, cut=True),
            dict(line=[(14, 7, 8), (15, 7, 9), (16, 6, 9), (18, 6, 9), (19, 7, 10), (21, 7, 10), (22, 6, 10), (24, 6, 9), (25, 7, 9), (26, 6, 10), (28, 5, 10), (30, 5, 11), (33, 3, 11), (41, 0, 13)], step=5.9, seed=13, knob=1.8, cut=True),
            dict(line=[(33.6, 23, 33.4), (36, 22.4, 33.4), (38, 23, 34), (41, 20, 36)], step=5.0, seed=15),
            dict(line=[(37.6, 6, 10), (39, 2, 14), (41, -2, 21)], step=5.6, seed=16, knob=1.8)]),
        ripples=[(45, 38, 63), (56, 15, 29)],
        nest=(25, 33), stand=(15, 29, True), land=(30, 33), touch=(43, 54), climb=0,
    ),
}

# ---- gulls, drawn by hand, facing left: w white, s its shade, g grey wing, k dark wing tip, y bill and legs, n the nest's twigs

GULL = dict(
    up=['......kk....',
        '.....kgg..kk',
        '.....ggl.kgg',
        '....lgg.ggl.',
        '.ww.ggggg...',
        'ywwwwwwwwww.',
        '...wwwwss...'],
    glide=['.....kg.....',
           '.ww..lgg....',
           'ywwwwgggww..',
           '.swwgggggw..',
           '....lggggg..',
           '......lgggg.',
           '........ggkk'],
    flare=['...k.....kk',
           '...gl...gg.',
           '....gl.gg..',
           '.ww.gggg...',
           'ywww.gg....',
           '..wwwww....',
           '...swwww...',
           '....y.yww..'],
    settle=['......kk.',
            '.ww..lgg.',
            'ywww.gg..',
            '.wwwggg..',
            '..wwwww..',
            '...y.....'],
    stand=['.ww...',
           'ywwg..',
           '.wwggg',
           '..wwgk',
           '...y..'],
    sit=['.ww....',
         'ywwggg.',
         '.wwwggk',
         '.nnnnn.'],
    call=['y.ww...',
          '.ywwgg.',
          'y.wwggk',
          '..nnnnn'],
)
INK = dict(w='#FFFAF0', s='#C6BEDC', l='#E2E2F2', g='#A9AFD4', k='#2A2654', y='#F09A34', n='#7A4A50')
PERCHED = dict(INK, g='#7F86B4')        # against the sky a closed wing is darker
INK_WATER = dict(w='#B4A6CC', s='#8E86BC', l='#8E86BC', g='#7C7CB4', k='#4A4A8C', y='#A088B4', n='#5A4266')


def figure(im, rows, x, foot, ink, flip=False, upside=False, where=None):
    """Lay a hand-drawn sprite on an image, its last row on row `foot` (its first, when upside down)."""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            q = x + i, (foot + len(rows) - 1 - j) if upside else (foot - len(rows) + 1 + j)
            if ch in ink and 0 <= q[0] < N and 0 <= q[1] < N and (where is None or where[q[1], q[0]]):
                im[q[1], q[0]] = rgb(ink[ch])


_STILL = {}


def still(art):
    if art in _STILL:
        return _STILL[art]
    P = PLAN[art]
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    s = s + 0.5 * np.clip((20 - XX) / 40, -0.6, 0.5) * (YY > 14)
    for cloud in P['clouds']:
        for r, x0, x1, tone in cloud:                    # level runs by hand, lit from below, their ends half melted
            lies = (YY == r) & (XX >= x0) & (XX <= x1)
            s = np.where(lies, np.where((XX == x0) | (XX == x1), (s + tone) / 2, tone), s)
    sky = whole(np.clip(s, 0, 10), 4)
    top = np.round(np.interp(XX, *zip(*P['range'])))
    d = YY - top
    on = (d >= 0) & (YY <= P['shore'])
    fold = vn(XX - 0.9 * d, YY * 0.5, 3.4, 9) - 0.5
    ran = 4.2 + 3.0 * fold - 0.3 * d
    snow = on & (d <= 1) & (d >= 0) & ~((d == 1) & (fold < 0)) & (top <= min(r for _, r in P['range']) + 2.2)
    ran = np.where(snow, np.where(XX % 5 < 3, 9.0, 7.4), np.clip(ran, 2, 6))
    _STILL[art] = dict(sky=sky, range=(on, whole(ran, 2)), far=tufa(P['far']['columns']), near=tufa(P['near']['columns']))
    return _STILL[art]


def ring(P, p):
    """The ring at pose p: (how far the mirror slips at each pixel in whole columns, how bright its crest is). The crest is two
    unlike arcs of one flattened circle, a single pixel to a column, so that they curve and never close into a hoop."""
    crest, t = np.zeros((N, N)), (p - STORY['touch']) / 15
    if not 0 < t < 1:
        return np.zeros((N, N)), crest
    cx, cy = P['touch']
    r = 2 + 22 * (1 - (1 - t) ** 1.5)
    for x in range(N):
        u = (x - cx) / r
        for side, a, b in ((1, -0.94, 0.88), (-1, -0.60, 0.93)):
            y = int(round(cy + side * 0.36 * r * math.sqrt(max(0, 1 - u * u))))
            if a < u < b and y < N and (side > 0 or r > 5) and (t < 0.45 or _hash(x // 3, side, 5) > 1.3 * (t - 0.45)):
                crest[y, x] = 0.15 + 0.45 * round(3 * (1 - t)) / 3
    d = np.hypot(XX - cx, (YY - cy) / 0.36)
    inside = (d < r) & (d > r - 14)
    return inside * np.round(1.8 * (1 - t) ** 0.7 * np.where((YY // 2) % 2 == 0, 1, -1)), crest


# the story, in poses
STORY = dict(touch=3, call=(11, 15))


def flight(P, p):
    """The moving gull at pose p: (drawing, its left column, its foot row, the row of its mirror, flipped) or None."""
    lx, ly = P['land']
    tx, ty = P['touch']
    low = ty - 1
    up = P['climb']                                      # rows it gains a pose; on the face it keeps below the date
    path = {0: ('glide', tx + 1, low), 1: ('glide', tx - 3, low), 2: ('up', tx - 6, low - 1), 3: ('glide', tx - 9, ty), 4: ('up', lx + 2, low - 4),
            5: ('up', lx, ly + 4), 6: ('flare' if up else 'up', lx + (-1 if up else 3), ly + (1 if up else 2)), 7: ('settle', lx, ly)}
    for q in range(8, 20):
        path[q] = ('stand', lx, ly)
    path.update({19: ('settle', lx, ly), 20: ('up', lx + 2, ly + 1 - up), 21: ('glide', lx + 7, ly + 2 - 3 * up), 22: ('up', lx + 12, ly + 1 - 4 * up),
                 23: ('up', lx + 17, ly + 1 - 5 * up), 24: ('glide', lx + 22, ly + 2 - 7 * up), 25: ('up', lx + 27, ly + 1 - 8 * up)})
    path.update({28: ('glide', tx + 18, low), 29: ('up', tx + 14, low), 30: ('up', tx + 10, low), 31: ('glide', tx + 5, low)})
    return path.get(p)


def frame_at(p, art):
    P, S = PLAN[art], still(art)
    H = P['shore']
    dusk = ease(min((p - 7) / 8, (30 - p) / 8))          # the shade climbs from the water, and eases back
    parts = []
    parts.append((H, S['range'][0], S['range'][1], 'ca_mono_range'))
    for g in ('far', 'near'):
        on, s = S[g]
        foot = P[g]['foot']
        up = ease((YY - (foot - 11)) / 9)
        parts.append((foot, on, whole(np.clip(s - 1.6 * dusk * up - 2.2 * (YY == foot), 0.6, 9.8)), 'ca_mono_tufa'))
    im = colours('ca_mono_sky', S['sky'])
    salt = (YY == H) & (vn(XX, 0 * XX, 5, 3) > 0.3)          # the pale salt shore at the mountains' foot, broken
    for foot, on, s, ramp in parts:
        on = on & (YY <= foot)
        im[on] = colours(ramp, s)[on]
        if ramp == 'ca_mono_range':
            im[salt] = colours(ramp, np.full((N, N), 7.6))[salt]
    # the water: each thing turned over about its own foot
    slip, crest = ring(P, p)
    pair = np.floor((YY - H) / 2)
    near = np.clip((YY - H - 9) / 14, 0, 1)
    shift = np.round((_hash(pair, 1, 21) - 0.5) * 3.2 * near) + slip
    sx = np.clip(XX + shift, 0, N - 1).astype(int)
    water = YY > H
    tilt = np.clip(2 * H + 1 - YY, 0, N - 1).astype(int)
    s = S['sky'][tilt, sx]
    w = colours('ca_mono_water', whole(s, 4))
    for foot, on, s, ramp in parts:
        src = np.clip(2 * foot + 1 - YY, 0, N - 1).astype(int)
        hit = on[src, sx] & (YY > foot) & (src <= foot)
        c = colours(MIRROR[ramp], np.clip(s[src, sx] - 0.6, 0, 10))
        melt = (0.10 + 0.22 * near)[..., None]           # the deeper, the more water
        w[hit] = (c * (1 - melt) + w * melt)[hit]
        if foot == P['near']['foot']:                       # a thin broken line of light where the stone meets the water
            shade = np.roll(s, 2, 0) < 5                 # only under the shaded stone: across a lit spire it makes a cross
            lip = hit & (YY == foot + 1) & shade & (_hash(np.floor(XX / 4), foot, 2) > 0.3)
            w[lip] = colours('ca_mono_sky', np.full((N, N), 5.6))[lip]
    for r, x0, x1 in P['ripples']:
        lies = (YY == r) & (XX >= x0) & (XX <= x1)
        w[lies] = (w * 0.72 + np.array(rgb('#F0BCB4')) * 0.28)[lies]
    w = w * (1 - crest[..., None]) + np.array(rgb('#FFD8C4')) * crest[..., None]
    for foot, on, s, ramp in parts[1:]:
        water &= ~(on & (YY <= foot))
    im[water] = w[water]
    # gulls
    stand = P['stand']
    figure(im, GULL['stand'], stand[0], stand[1], PERCHED, flip=stand[2])
    nx, ny = P['nest']
    calling = STORY['call'][0] <= p < STORY['call'][1]
    figure(im, GULL['call' if calling else 'sit'], nx - calling - (1 if 8 <= p < 20 else 0), ny, PERCHED)
    g = flight(P, p)
    if g:
        rows, x, foot = GULL[g[0]], g[1], g[2]
        if p < 8 or p >= 27:
            base = P['touch'][1] + 1
            figure(im, rows, x, base + (base - foot), INK_WATER, upside=True, where=water)
        figure(im, rows, x, foot, PERCHED if g[0] == 'stand' else INK, flip=19 <= p < 27)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'lake')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('ca_mono_sky', s)) for y, s in PLAN[False]['sky'][:4]]}
    keep = {c for ink in (INK, INK_WATER) for c in ink.values()}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
