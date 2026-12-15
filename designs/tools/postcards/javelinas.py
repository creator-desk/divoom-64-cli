"""javelinas: Javelinas, in the Arizona series.

The picture. Dusk near Tucson, just after the sun has left the valley floor. Behind the garden the Santa Catalinas
still hold the last light: one broad notched massif, its spurs fanning out from the summits, rose and peach on their
sunny left sides and violet in the canyons, under a sky of deep blue and indigo. Violet foothills lie at its foot. The
garden itself is in soft mauve shade: clumps of big prickly pear, blue-green oval pads of unlike size that overlap at
angles, each rimmed warm on its upper left edge, with yellow and magenta flowers on a few top edges and a pale spine
here and there. A tall clump stands close on the left, a run of pads along the panel's foot, others farther off.

Something alive. A band of javelinas, four grown and two young, trots in file through the gap, behind the near clumps
and before the far ones. They are stocky and grey-brown with a large wedge of a head, a pale collar and thin legs; the
young are reddish. They trot, rest and trot on; the last one stops to nose at a small clump and then hurries to
catch up. While they rest, a cactus wren flits from the far clump to the small one
and back. The pink on the mountains deepens and eases.

The story, once a loop (48 frames at 200 ms), on the series' three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the band in file across the gap. Each animal goes LAP
columns to the left and comes in again from the right, so all are back in their places as the loop ends. They are
fixed hand-drawn sprites moved by whole pixels, never turned.

The face. The clock and date sit on still blue and indigo sky; above row 28 only the side columns hold anything. The
art version raises the mountains to fill the sky and gives the garden larger pads.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'javelinas'
FRAMES, SPEED = 48, 200
META = {"title": "Javelinas", "category": "nature",
        "description": "A band of javelinas trots through a garden of prickly pear at dusk as the mountains behind "
                       "Tucson turn pink. #arizona #javelina #pixelart"}
TEXT = ('#FFFAF0', '#FFD092')             # the series' pair

pk.register_ramps({
    # the opener's: sage and leaves, far mountains
    'az_scrub': pk.make_ramp(['#122A34', '#1E423E', '#346046', '#588250', '#8AA660', '#BCC67C', '#E6E2A4']),
    'az_far': pk.make_ramp(['#33285E', '#4A3A7C', '#665298', '#866EAE', '#AA8CBE', '#D0ACC4', '#F0CCC4']),
    # this design's: the last sun on the mountains, from violet gullies through rose to a peach crest
    'az_pear_glow': pk.make_ramp(['#4A3480', '#74448E', '#A85496', '#DA6A94', '#F48A94', '#FFB09C', '#FFD6B4']),
    # prickly pear in the valley's violet shade: blue-green, with a warm rim from the afterglow
    'az_pear_pad': pk.make_ramp(['#142444', '#1C3E56', '#2C6068', '#468474', '#78AC86', '#C4CC90', '#FFE0A4']),
    # bare ground after the sun has left it: plum, mauve, a dusty rose
    'az_pear_ground': pk.make_ramp(['#3A2A54', '#5A3E6A', '#82567A', '#AA7284', '#CC948C', '#E6B69C', '#F8D8B8']),
})


def ramp(name, step):
    return np.array(rgb(pk.shade(name, step)), float)


def arr(c):
    return np.array(rgb(c), float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1, features about `scale` pixels across."""
    fx, fy = x / scale, y / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return float((a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty)


# ---- the sky

def sky_stops(art):
    """Deep blue overhead through indigo to a soft violet behind the mountains."""
    if art:
        return [(0, '#16225E'), (8, '#30307A'), (16, '#54408C'), (24, '#7C5298'), (63, '#8C5C9C')]
    return [(0, '#141F58'), (12, '#262A70'), (22, '#40367F'), (28, '#62468E'), (34, '#80569A'), (63, '#8C5C9C')]


# ---- the mountains: one broad massif, its crest notched and uneven, spurs and canyons falling from it

# the crest (x, row); spurs: (x at the crest, x at the foot, how far down it starts) of the ridges that fall from it
CREST = {
    True: [(-4, 21), (2, 18.5), (6, 19), (11, 15), (14, 15.8), (19, 10.5), (22, 9), (25, 10.6), (28, 10), (32, 13),
           (36, 12.4), (41, 15.6), (45, 14), (49, 17), (54, 16.4), (59, 19), (68, 20)],
    False: [(-4, 32.4), (4, 30.8), (8, 31.4), (13, 29), (17, 29.6), (22, 27.2), (26, 25.6), (29, 27.8), (33, 27),
            (38, 29.4), (42, 28.4), (46, 30.6), (50, 29.4), (55, 30.8), (60, 30.6), (68, 32.6)],
}
SPURS = {
    True: [(2, -12, 0), (6, 0, .3), (11, 4, 0), (19, 10, 0), (20, 17, .45), (24, 22, 0), (28, 32, 0), (30, 39, .4),
           (36, 46, 0), (41, 52, .35), (45, 58, 0), (54, 69, 0), (60, 76, .2)],
    False: [(4, -8, 0), (8, 1, .3), (13, 7, 0), (22, 14, 0), (23, 20, .4), (27, 26, 0), (33, 36, 0), (35, 43, .4),
            (42, 50, 0), (47, 56, .3), (50, 62, 0), (60, 72, 0)],
}
FOOT = {True: 31.0, False: 40.0}


def at(pts, x):
    return float(np.interp(x, [p[0] for p in pts], [p[1] for p in pts]))


def mountains(art):
    """(step, mask): the spurs fan out from the summits, and lesser ones start part of the way down. Each has a side
    to the sun on its left and a canyon in violet shade on its right."""
    step, mask = np.zeros((N, N)), np.zeros((N, N), bool)
    foot = FOOT[art]
    for x in range(N):
        top = at(CREST[art], x) + 0.9 * (vn(x, 3, 1.9, 41) - 0.5)
        for y in range(int(round(top)), int(foot) + 6):
            t = min(1.0, max(0.0, (y - top) / (foot - top)))
            lines = sorted((a + (b - a) * t ** 0.9 + 2.2 * (vn(y, 7 * i, 2.8, 51) - 0.5), t0)
                           for i, (a, b, t0) in enumerate(SPURS[art]) if t >= t0)
            i = sum(1 for q, _ in lines if q <= x)
            left, t0 = lines[i - 1] if i else (lines[0][0] - 9, 0)
            right = lines[i][0] if i < len(lines) else lines[-1][0] + 9
            u = (x - left) / max(1.0, right - left)       # 0 on a spur's crest, down its far side, up the next one
            deep = 1.0 if t0 == 0 else min(1.0, 0.35 + 2.5 * (t - t0))
            s = 4.9 - 2.3 * deep + 1.4 * u if u < 0.40 else 4.6 + 2.3 * u
            s += 1.5 * (vn(x + 0.6 * y, y * 0.8, 2.1, 44) - 0.5)
            s += 1.5 * (1 - t) ** 2 - 1.9 * smoothstep((t - 0.5) / 0.5)
            step[y, x], mask[y, x] = min(8.6, max(1.0, s)), True
    return step, mask


def glow(p):
    """The pink on the mountains: it deepens once a loop and eases again."""
    return smoothstep(0.5 - 0.5 * math.cos(2 * math.pi * p / BEATS))


# ---- the valley floor

HILLS = {True: [(-4, 27.5), (6, 26.5), (16, 29), (27, 30.5), (38, 28.5), (50, 27), (58, 28), (68, 26)],
         False: [(-4, 38), (7, 36.6), (17, 38.6), (28, 39.6), (39, 38.4), (51, 37), (59, 38), (68, 36)]}
FLOOR = {True: 34.0, False: 42.5}


def trail(art, x):
    """The row of the band's feet at column x: they come in a little farther off and pass nearer to us."""
    return (51.6 if art else 53.4) - 0.045 * x + 0.7 * math.sin(x / 9.0)


def land(im, art):
    for x in range(N):
        h = at(HILLS[art], x) + 0.9 * (vn(x, 9, 2.6, 43) - 0.5)
        f = FLOOR[art] + 1.2 * math.sin(x / 8.0 + 1) + 1.4 * (vn(x, 2, 2.4, 47) - 0.5)
        for y in range(int(round(h)), N):
            if y < f:
                im[y, x] = ramp('az_far', 1.6 + 0.16 * (y - h) + 1.3 * (vn(x + y, y * 1.5, 3.0, 44) - 0.5))
                continue
            near = (y - f) / (63 - f)
            s = (4.4 if art else 4.8) + 1.7 * (vn(x * 0.6, y * 1.5, 3.4, 22) - 0.5)
            s += 0.8 * math.sin(math.pi * min(1, near * 1.4))
            im[y, x] = ramp('az_pear_ground', s)
    # low desert scrub, in loose rounded clumps, thickest under the hills
    for x, y, w in SCRUB[art]:
        for i in range(w):
            h = round((1.2 + 0.25 * w) * math.sin(math.pi * (i + 0.7) / (w + 0.4)) + 0.6 * vn(x + i, y, 1.5, 61))
            for j in range(max(1, h)):
                if 0 <= x + i < N:
                    im[y - j, x + i] = ramp('az_scrub', 2.0 + 2.6 * (j == h - 1) * (i < w * 0.7) + 0.7 * j / max(1, h))
            if 0 <= x + i + 1 < N:
                im[y + 1, x + i + 1] = ramp('az_pear_ground', 2.3)


SCRUB = {True: [(0, 35, 6), (11, 35, 5), (19, 36, 7), (29, 35, 4), (36, 36, 6), (25, 40, 4), (59, 37, 6)],
         False: [(11, 43, 5), (18, 44, 7), (29, 43, 4), (40, 43, 5), (58, 44, 6)]}


def footing(im, pads):
    """The shade a clump lays on the ground, away from the light."""
    for x, y, w, *_ in pads:
        for i in range(-w // 2, w):
            for j, k in ((0, 0.5), (1, 0.35)):
                if y >= 41 and 0 <= x + i < N and y + j < N and (j == 0 or i > -w // 4):
                    im[y + j, x + i] += (ramp('az_pear_ground', 1.4) - im[y + j, x + i]) * k


# ---- prickly pear

YELLOW = ('#FFF2A0', '#FFD23C', '#E08A28')
MAGENTA = ('#FFA6C8', '#F0468E', '#A81E66')
BLOOMS = {'cup': ['.hm.', 'hmmd', '.dd.'], 'tilt': ['hm.', 'mmd', '.dd'],
          'bud': ['h.', 'md'], 'fruit': ['m', 'd']}


def pad(step, x0, y0, w, h, tilt, seed, lift=0.0, spines=True):
    """One pad: an oval a little broader above, tilted `tilt` degrees to the right, standing on (x0, y0). Warm light
    rims its upper left edge; its own shade falls on what is behind it. Returns the middle of its top edge."""
    a = math.radians(tilt)
    ux, uy = math.sin(a), -math.cos(a)                     # up along the pad
    cx, cy = x0 + ux * h / 2, y0 + uy * h / 2
    own = {}
    for y in range(N):
        for x in range(N):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            up, side = (dx * ux + dy * uy) / (h / 2), (dx * -uy + dy * ux) / (w / 2)
            side /= 1 + 0.16 * up
            if up * up + side * side <= 1:
                own[(x, y)] = (dx / (w / 2), dy / (h / 2))
    for x, y in own:                                       # its shade, down and to the right
        for q in ((x + 1, y), (x + 1, y + 1), (x, y + 1)):
            if q not in own and q[0] < N and q[1] < N and step[q[1], q[0]] >= 0:
                step[q[1], q[0]] = max(1.0, min(step[q[1], q[0]], 2.0 + lift))
    for (x, y), (nx, ny) in own.items():
        s = 4.1 + lift - 0.9 * nx - 1.0 * ny
        if (x - 1, y) not in own and ny < 0.55 or (x, y - 1) not in own and nx < 0.35:
            s = 8.6 + 0.5 * lift - (1.6 if ny > 0.1 else 0)
        elif (x + 1, y) not in own or (x, y + 1) not in own:
            s = 2.2 + lift
        step[y, x] = s
    if spines:                                             # a few pale spines, set unevenly
        rnd, got = np.random.RandomState(seed), []
        for x, y in [list(own)[i] for i in rnd.permutation(len(own))]:
            inner = all((x + i, y + j) in own for i in (-1, 0, 1, 2) for j in (-1, 0, 1))
            if inner and all(abs(x - a) + abs(y - b) > 2 for a, b in got) and len(got) < w * h / 42:
                got.append((x, y))
                step[y, x] += 2.3
    return x0 + ux * h, y0 + uy * h


def bloom(im, mask, name, kind, x, y):
    """A flower whose foot rests on (x, y), the pad's top edge."""
    h, m, d = kind
    rows = BLOOMS[name]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.' and 0 <= x + i < N and 0 <= y - len(rows) + 1 + j < N:
                im[y - len(rows) + 1 + j, x + i] = arr({'h': h, 'm': m, 'd': d}[ch])
                mask[y - len(rows) + 1 + j, x + i] = True


# pads: (foot x, foot row, width, height, tilt, lift), back to front; flowers: (shape, colour, x, row)
REAR = {
    True: ([(53, 46, 9, 12, 4, .2), (48, 46, 7, 10, -32, .2), (51, 36, 8, 10, -20, .4), (57, 36, 7, 10, 24, .2),
            (59, 45, 8, 11, 38, .0), (48, 28, 5, 7, 10, .5), (62, 29, 5, 7, -6, .3),
            (35, 45, 6, 8, 8, .2), (33, 44, 4, 6, -40, .3), (37, 39, 5, 6, 28, .3)],
           [('cup', YELLOW, 43, 37), ('bud', MAGENTA, 46, 27), ('cup', MAGENTA, 61, 22), ('bud', MAGENTA, 33, 37)]),
    False: ([(57, 47, 8, 11, 2, .2), (53, 47, 6, 8, -36, .2), (56, 38, 7, 8, -14, .4), (61, 38, 6, 8, 26, .2),
             (62, 46, 7, 9, 40, .0),
             (35, 48, 5, 7, 8, .2), (33, 47, 4, 5, -42, .3), (36, 42, 4, 5, 26, .3)],
            [('cup', YELLOW, 47, 39), ('cup', MAGENTA, 62, 31), ('bud', MAGENTA, 31, 41)]),
}
FRONT = {
    True: ([(3, 64, 14, 19, -12, .0), (11, 65, 11, 13, 34, .0), (1, 47, 12, 16, 8, .2), (6, 50, 8, 11, 44, .3),
            (2, 33, 8, 11, -16, .4), (7, 35, 7, 10, 34, .4),
            (30, 69, 10, 11, -20, -.2), (39, 70, 10, 13, 20, -.1), (34, 69, 10, 15, -4, -.1), (44, 59, 5, 6, 24, .3),
            (52, 69, 8, 10, -30, .1), (64, 66, 11, 14, 14, .0), (58, 69, 12, 15, -8, .0), (62, 57, 5, 6, 12, .3)],
           [('cup', MAGENTA, 1, 22), ('cup', YELLOW, 11, 27), ('bud', YELLOW, 14, 43), ('tilt', MAGENTA, 18, 55),
            ('cup', YELLOW, 32, 55), ('bud', MAGENTA, 46, 53), ('bud', YELLOW, 48, 60), ('tilt', MAGENTA, 54, 55)]),
    False: ([(2, 65, 12, 16, -10, .0), (9, 66, 10, 12, 36, .0), (1, 50, 10, 13, 8, .2), (6, 53, 7, 9, 42, .3),
             (2, 38, 7, 10, -10, .4), (6, 40, 5, 8, 30, .4),
             (28, 69, 9, 10, -22, -.2), (37, 70, 9, 12, 22, -.1), (32, 69, 9, 13, -4, -.1), (41, 61, 4, 5, 26, .3),
             (60, 59, 6, 8, 14, .1), (64, 67, 10, 12, 14, .0), (56, 70, 10, 12, -8, .0)],
            [('cup', MAGENTA, 1, 28), ('cup', YELLOW, 8, 33), ('bud', YELLOW, 12, 46), ('tilt', MAGENTA, 15, 58),
             ('cup', YELLOW, 30, 57), ('bud', MAGENTA, 43, 56), ('tilt', MAGENTA, 52, 59)]),
}


def garden(clumps, haze=0.0):
    """(picture, mask) of a set of pads and their flowers."""
    pads, flowers = clumps
    step, im = np.full((N, N), -1.0), np.zeros((N, N, 3))
    for n, (x, y, w, h, tilt, lift) in enumerate(pads):
        pad(step, x, y, w, h, tilt, n + 3, lift, spines=w >= 6)
    mask = step >= 0
    for y, x in zip(*np.nonzero(mask)):
        im[y, x] = ramp('az_pear_pad', step[y, x])
        im[y, x] += (arr('#6A5490') - im[y, x]) * haze
    for name, kind, x, y in flowers:
        bloom(im, mask, name, kind, x, y)
    return im, mask


# ---- the javelinas: hand-drawn, facing left, never turned

# h the back's warm rim, k the dark bristles, b the body, u its underside, c the pale collar, f the face, e the eye,
# g the jaw, n the snout's tip, d a leg, r an ear
PELT = {'h': '#C88A80', 'k': '#3A2E40', 'b': '#50424C', 'u': '#3E3242', 'c': '#D6B89C', 'f': '#68565C', 'e': '#150F1E',
        'n': '#B08C88', 'd': '#2E2436', 'r': '#2E2436', 'g': '#5C4A52'}
BODY = ['....r.hhhhh..', '..ffrckkkkkh.', '.ffefckkbkkkh', 'nffffbcbbbbbk', 'nffg.bcbbbbb.', '......buuubb.']
GROWN = {
    'stand': BODY + ['.....d.d..dd.', '.....d.d...d.'],
    'trot1': BODY + ['.....d.d..d.d', '....d...d.d.d'],
    'trot2': BODY + ['......dd.dd..', '......d...d..'],
    'nose': ['...r..hhhhh..', 'nfffrckkkkkh.', 'nfeffckkbkkkh', '.ffffbcbbbbbk', '..fg.bcbbbbb.', '......buuubb.',
             '.....d.d..dd.', '.....d.d...d.'],
}
REDS = {'h': '#D89680', 'b': '#7E4E48', 'c': '#E0C0A0', 'f': '#8E6058', 'n': '#C09088', 'd': '#3E2836', 'r': '#4E3038',
        'e': '#22141E'}
Y = ['..r.hh.', '.fecbbh', 'nffcbbb', '...bbb.']
YOUNG = {'stand': Y + ['...d.d.'], 'trot1': Y + ['..d...d'], 'trot2': Y + ['...dd..']}

# (sprites, left column at frame 0, rows off the trail, poses it starts after the leader)
BAND = [(GROWN, 14, 0, 0), (YOUNG, 28, 1, 0), (GROWN, 36, -1, 1), (YOUNG, 50, 0, 1), (GROWN, 58, 1, 1),
        (GROWN, 76, 0, 2)]
LAP = 104


def steps(n):
    """Pixels the nth animal has gone by each pose: two trots with a rest between, or, for the last one, a stop to
    nose at a pad and a hurry to catch up."""
    late, go = BAND[n][3], np.zeros(BEATS, int)
    if n < len(BAND) - 1:
        go[3 + late:12 + late] = [4, 5, 5, 4, 5, 5, 5, 5, 4]
        go[15 + late:28 + late] = [4, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 4, 4]
    else:
        go[4:12] = [5, 5, 5, 5, 5, 5, 5, 4]
        go[19:32] = 5
    assert go.sum() == LAP, (n, go.sum())
    return np.cumsum(go), go > 0


WALK = [steps(n) for n in range(len(BAND))]


def band(im, art, p):
    for n, (who, x0, dy, _) in enumerate(BAND):
        gone, moving = WALK[n]
        x = (x0 - int(gone[p]) + 14) % LAP - 14
        feet = int(round(trail(art, x + 5))) + dy
        pose = ('trot1' if (p + n) % 2 else 'trot2') if moving[p] else 'stand'
        if n == len(BAND) - 1 and 12 <= p < 18:
            pose = 'nose'
        rows, skin = who[pose], PELT if who is GROWN else REDS
        w = len(rows[0])
        for i in range(w // 3, w + 1):                     # a soft shade on the ground
            if 0 <= x + i < N:
                im[feet, x + i] += (ramp('az_pear_ground', 1.6) - im[feet, x + i]) * 0.55
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in skin and 0 <= x + i < N:
                    im[feet - len(rows) + 1 + j, x + i] = arr(skin[ch])


# ---- a cactus wren

WREN = {'sit': ['.CC.t', 'bwCCt', '.ssC.', '..l..'], 'look': ['.CC..', 'bwCC.', '.ssCt', '..l.t'],
        'fly': ['.CCC.', 'bwCCt', '.sC..']}
WREN_INK = {'C': '#6E4038', 'w': '#FFF0D8', 'b': '#33243A', 's': '#E0B898', 't': '#4A2E3C', 'l': '#33243A'}
# its two perches and the way between them: (column, row of its feet)
PERCH = {True: [(48, 20), (46, 22), (44, 26), (41, 30), (37, 33)],
         False: [(55, 29), (53, 31), (48, 31), (43, 35), (36, 38)]}


def wren(im, art, p):
    """It sits on the far clump, flits across to the small one, looks about and flies back."""
    way = PERCH[art]
    n = 0 if p < 12 or p >= 28 else 4 if 15 <= p < 25 else p - 11 if p < 15 else 28 - p
    x, y = way[n]
    pose = 'fly' if 0 < n < 4 else 'look' if p in (5, 6, 7, 8, 18, 19, 20) else 'sit'
    rows = WREN[pose]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in WREN_INK and x + i < N:
                im[y - len(rows) + 1 + j, x + i] = arr(WREN_INK[ch])


# ---- one pose

_STILL = {}


def still(art):
    if art not in _STILL:
        sky = np.zeros((N, N, 3))
        for y in range(N):
            sky[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        ground = np.full((N, N, 3), -1.0)
        land(ground, art)
        footing(ground, REAR[art][0])
        rear, m = garden(REAR[art], 0.12)
        ground[m] = rear[m]
        _STILL[art] = (sky, mountains(art), ground, garden(FRONT[art]))
    return _STILL[art]


def frame_at(p, art):
    sky, (step, mask), ground, (front, fm) = still(art)
    im = sky.copy()
    # the crest stands still where it comes near the date on the face
    g = glow(p) * (np.ones(N) if art else np.clip((np.arange(N) - 27) / 3, 0, 1))[:, None]
    table = np.array([rgb(pk.shade('az_pear_glow', i / 20)) for i in range(201)], float)
    c = table[np.clip((step + 0.5 - 1.1 * g) * 20, 0, 200).astype(int)]
    c = c + (arr('#F0386E') - c) * (0.16 * g * np.clip((step - 3) / 4, 0, 1))[..., None]
    im[mask] = c[mask]
    on = ground[..., 0] >= 0
    im[on] = ground[on]
    wren(im, art, p)
    band(im, art, p)
    im[fm] = front[fm]
    return im


def film(art):
    poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
    return np.stack([poses[beat(k)] for k in range(FRAMES)])


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'garden')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
