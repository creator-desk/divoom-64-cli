"""atlanta-dogwoods: Atlanta in Bloom, the city of the Georgia series.

The picture. An April evening on a park lake in Atlanta. A white dogwood stands on the near bank at the left, its
slender dark limbs reaching out level over the water, one above another, each carrying a flat tier of white blossom.
Across the still lake a dark belt of trees closes the park, with three small dogwoods white on its bank, and over it
stand the towers of Midtown in hazy lilac-blue: flat, hipped, slanted, pointed, no two of one height. The sky is still
pale behind them, lilac above and peach at the foot. The lake holds it all again in soft, broken bars.

Canada geese swim on it: black neck, white chin, brown back, pale breast.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. A few windows are lit. More come on one after another, each through
a dusky rose to gold, and their light comes out on the water. The geese swim off a short way, turn, and come back
round along a row farther out. Three petals fall from the dogwood and lie on the lake a while. Then the late windows
go out again one by one. Frame 0: the geese together in clear view.

The face. The scene is drawn again, lower: the skyline stays below row 28 but for two towers in the right-hand side
column, the dogwood keeps to the left-hand column, the top edge and the rows below the date, and the clock and the
date sit on plain evening sky. The art version comes closer, the towers taller and the blossom arching over the lake.

A dogwood flower has four bracts, and one drawn alone makes a cross: so the blossom is drawn only as heads of many
flowers massed in level tiers, and no head is a small symmetrical shape.

The ga_ ramps, the text's colours and the first helpers are Savannah Square's, the opener of the series; the
ga_atlanta_ ramps are this design's own (evening sky, lake, towers, windows, blossom, trees at dusk).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'atlanta-dogwoods'
FRAMES, SPEED = 48, 200
META = {"title": "Atlanta in Bloom", "category": "nature",
        "description": "White dogwoods bloom around a park lake at dusk as Atlanta's skyline lights up behind and "
                       "Canada geese swim by. #georgia #atlanta #pixelart"}
# the series' pair: a deep indigo clock and a deep plum date, on open sky
TEXT = ('#17103C', '#4A0A38')
SKY_TEXT_MIN = 2.6                    # the lowest step of ga_atlanta_sky allowed behind the text for 4.5:1

# The ramps: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # fresh spring green: lawns, new leaves, crops
    'ga_leaf': pk.make_ramp(['#0C2A3A', '#14483E', '#2A7040', '#5CA044', '#A6CE56', '#E8F2A0']),
    # dark wood and bark: plum-black to a peach-lit edge
    'ga_wood': pk.make_ramp(['#1A1028', '#341F38', '#583842', '#885C54', '#C08E76', '#F2CCA6']),
    # the evening sky: violet-blue, lilac, rose, peach, pale gold
    'ga_atlanta_sky': pk.make_ramp(['#6672BE', '#8C8ED2', '#B4A4DA', '#DAB2D2', '#F6C0BC', '#FFD0A2', '#FFE4B4']),
    # the lake under it: slate blue, lilac, rose, peach
    'ga_atlanta_lake': pk.make_ramp(['#2A3C70', '#4A5C9A', '#7480BC', '#A096CA', '#CCA8C8', '#EEBCBA', '#FFDCBC']),
    # the towers in the evening haze
    'ga_atlanta_tower': pk.make_ramp(['#3E4484', '#5860A0', '#7680B8', '#9A9CCA', '#C2B4D4', '#E8CCD2']),
    # a window: dark, dusky rose, amber, gold, pale gold
    'ga_atlanta_window': pk.make_ramp(['#4C5094', '#7C5890', '#C06C7E', '#F29A58', '#FFC860', '#FFEBA4']),
    # dogwood blossom at dusk: violet-grey shade, lilac, warm white
    'ga_atlanta_bloom': pk.make_ramp(['#6E6898', '#9C90BC', '#C6B8D6', '#E8DCE4', '#FBF5EC', '#FFFFF4']),
    # the trees across the lake: blue-green dusk to a soft lit crown
    'ga_atlanta_tree': pk.make_ramp(['#14284A', '#1C4054', '#2E5E5A', '#4E8060', '#84A670', '#C8CC90']),
})


# ---- helpers the series shares

def ramp(name, step):
    return pk.shade(name, step)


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


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def curve(pts, x):
    return np.interp(x, [p[0] for p in pts], [p[1] for p in pts])


def dot(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[int(y), int(x)] += (arr(c) - im[int(y), int(x)]) * a


def spline(pts, n=24):
    """A smooth line through (x, y, width) points (Catmull-Rom), as n rows a span."""
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                              + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-1]])


# ---- the picture's plan, for the art version and the face

# A tower: left column, roof (how far below `top` each column starts: a minus sign is a short plain mast), top row,
# tone (higher is farther and paler), window style.
PLAN = {
    True: dict(
        sky=[(0, 1.0), (9, 2.6), (19, 4.8), (28, 7.4), (35, 9.0), (63, 9.0)],
        trees=[(0, 30), (14, 31), (26, 32), (38, 31), (50, 31.5), (64, 29)], water=38,
        towers=[
            (30, [0, 0, 0, 0, 0], 21, 5.6, ''), (41, [1, 0, 0, 0, 0, 1], 17, 5.8, ''),
            (54, [0, 0, 0, 0, 0], 23, 5.6, ''),
            (20, [1, 1, 0, 0, 0, 0, 1], 24, 3.6, 'band'),
            (26, [4, 2, 1, 0, 0, 1, 2, 4], 16, 3.0, 'pier'),
            (35, [3, 2, 2, 1, 1, 0, 0], 11, 3.6, 'glass'),
            (46, [6, 4, 2, -2, 1, 4, 6], 9, 2.7, 'pier'),
            (42, [0, 0, 0, 0, 2], 23, 2.4, 'band'),
            (52, [3, 0, 0, 0, 0, 3], 19, 3.4, 'glass'),
            (59, [0, 0, 1, 2, 4, 6], 14, 3.0, 'band')],
        white=[(34, 36, 0), (47, 37, 1), (60, 36, 2)],
        trunk=[[(1, 66, 3.6), (3, 55, 3), (3.4, 45, 3), (6, 34, 2.4), (6.6, 24, 2), (9.4, 14, 1.6), (9.4, 8, 1)],
               [(3.4, 45, 2), (1.4, 37, 1.6), (-2, 30, 1.2)]],
        limbs=[
            [(9, 14, 1.6), (14, 10.4, 1), (23, 8.6, 1), (32, 8.6, 1), (41, 10, 1)],
            [(7, 24, 1.6), (12, 20.4, 1), (19, 19.2, 1), (27, 20, 1)],
            [(6, 34, 1.6), (11, 30.6, 1), (16, 29.8, 1), (21, 30.6, 1)],
            [(3.6, 46, 1.6), (9, 42.6, 1), (14, 41.8, 1), (19, 43, 1)],
            [(7.4, 21, 1), (4, 17.4, 1), (-3, 16, 1)], [(3, 42, 1), (0, 35, 1), (-4, 33, 1)],
            [(9.4, 8, 1), (14, 3, 1), (22, 1, 1), (29, 1.6, 1)]],
        bank=[(0, 57), (6, 57), (11, 59), (17, 62), (21, 65)],
        geese=[('big', 20, 60, 2, 11, 2, 1), ('big', 36, 57, 3, 11, 1, 1), ('small', 49, 47, 6, 10, 1, -1)],
        petals=[(5, 21, 32, 49), (9, 17, 44, 54), (12, 26, 22, 46)]),
    False: dict(
        sky=[(0, 2.6), (10, 3.2), (20, 4.6), (30, 7.2), (40, 9.0), (63, 9.0)],
        trees=[(0, 38), (20, 38.4), (34, 39), (48, 38.6), (64, 36.6)], water=43,
        towers=[
            (33, [0, 0, 0, 0], 33, 5.6, ''), (44, [0, 0, 0, 0, 0], 32, 5.8, ''), (52, [0, 0, 0, 0, 0], 33, 5.6, ''),
            (22, [1, 1, 0, 0, 0, 0], 34, 3.6, 'band'),
            (27, [3, 2, 1, 0, 1, 2, 3], 30, 3.0, 'pier'),
            (36, [2, 1, 1, 0, 0, 0], 28, 3.6, 'glass'),
            (41, [0, 0, 0, 2], 34, 2.4, 'band'),
            (47, [1, 0, 0, 0, 0, 1], 29, 2.7, 'pier'),
            (60, [0, 0, 1, 2], 16, 3.4, 'band'),
            (55, [4, 2, 1, 2, 4], 21, 2.9, 'pier')],
        white=[(31, 41, 0), (45, 42, 2), (58, 41, 1)],
        trunk=[[(1, 66, 3.4), (2.6, 56, 3), (3, 47, 2.6), (5, 37, 2), (3, 27, 1.7), (5, 17, 1.5),
                (3.4, 8, 1.2), (4.4, -2, 1)]],
        limbs=[
            [(4.4, 10, 1.4), (8, 4, 1), (14, 2.6, 1), (24, 2.4, 1)],         # cut short: see 'cut'
            [(4.6, 18, 1), (6, 15, 1), (8, 14, 1)], [(3, 28, 1), (5, 25, 1), (8, 24, 1)],
            [(4.6, 36, 1.6), (9, 33, 1), (15, 32, 1), (23, 33, 1)],
            [(3, 48, 1.6), (8, 45.6, 1), (13, 45, 1), (18, 46, 1)],
            [(3.4, 23, 1), (1, 19, 1), (-3, 18, 1)], [(3.6, 10, 1), (1, 7, 1), (-3, 6, 1)],
            [(3.6, 42, 1), (1, 39, 1), (-3, 38, 1)], [(3, 31, 1), (1, 29, 1), (-3, 28, 1)]],
        bank=[(0, 58), (5, 58), (10, 60), (15, 63), (18, 65)],
        geese=[('big', 18, 61, 2, 11, 2, 1), ('big', 34, 59, 3, 11, 1, 1), ('small', 49, 50, 6, 10, 1, -1)],
        cut=(0, 12, 15),            # limb 0: no head starts past column 12 and its twig ends at 15, clear of the clock
        petals=[(5, 20, 35, 52), (9, 15, 47, 56), (12, 23, 35, 49)]),
}


# ---- the sky, the towers and their windows

def sky_stops(art):
    return [(y, ramp('ga_atlanta_sky', s)) for y, s in PLAN[art]['sky']]


# when each late window comes on and goes out again, in poses
ON, OFF = (2.0, 15.0), (20.0, 29.0)


def towers(im, P):
    """Paint the towers; return the windows as (x, y, late, rank, tower): late ones come on in the loop, by rank."""
    wins = []
    for i, (x0, roof, top, tone, style) in enumerate(P['towers']):
        w = len(roof)
        for c, d in enumerate(roof):
            x = x0 + c
            lit = c < w * 0.6
            for y in range(top + min(d, 0) if d < 0 else top + d, P['water']):
                if not (0 <= x < N and 0 <= y < N):
                    continue
                s = tone + (0.9 if lit else -0.7)
                if d < 0 and y < top + 1:
                    s = 2.4                                              # the mast
                elif y - top - d < 1:
                    s += 0.8                                             # the roof's edge catches the sky
                s += 1.3 * max(0.0, (y - top) / (P['water'] - top) - 0.45)      # haze toward the foot
                if style == 'pier' and c % 2 == 0 and y > top + max(roof):
                    s -= 0.6
                if style == 'band' and (y - top) % 3 == 2 and y > top + max(roof):
                    s -= 0.5
                im[y, x] = arr(ramp('ga_atlanta_tower', round(max(0, s) * 2) / 2))
        if not style:
            continue
        for n, y in enumerate(range(top + max(roof) + 2, P['water'] - 5, 3)):
            for c in range(1, w - 1, 2):
                r = float(_hash(x0 + c, y, 5.0))
                if r < 0.78:
                    late = float(_hash(x0 + c, y, 9.0)) > 0.42
                    wins.append((x0 + c + (n % 2 if style == 'glass' and w > 5 else 0), y, late,
                                 float(_hash(x0 + c, y, 14.0)), i))
    return wins


def level(win, p):
    """How bright a window is at pose p, 0..1."""
    _, _, late, rank, _ = win
    if not late:
        return 0.82 + 0.18 * rank
    up, down = ON[0] + rank * (ON[1] - ON[0]), OFF[0] + (1 - rank) * (OFF[1] - OFF[0])
    return float(ease((p - up) / 3.0) * (1 - ease((p - down) / 3.0))) * (0.82 + 0.18 * rank)


def windows(im, wins, p):
    for win in wins:
        g = level(win, p)
        if 0 <= win[0] < N:
            dot(im, win[0], win[1], ramp('ga_atlanta_window', round(g * 9 * 2) / 2), 0.35 + 0.65 * min(1, g * 2))


# ---- the far shore

def shore(im, P):
    """The belt of trees across the lake: rounded unlike crowns, paler behind and dark in front."""
    for lift, tone, seed, scale in ((0, 4.8, 3, 4.4), (2.6, 3.0, 8, 3.6)):
        top = curve(P['trees'], XX) + lift - 2.4 * np.abs(np.sin(XX / scale + 3 * vn(XX, 0 * XX, 9, seed))) \
            - 1.0 * vn(XX, 0 * XX, 2.2, seed + 1)
        top = np.round(top)
        on = (YY >= top) & (YY < P['water'])
        s = tone + 2.0 * (vn(XX, YY * 1.5, 2.8, seed + 2) - 0.5) - 0.25 * (YY - top) + 1.3 * (YY == top)
        im[on] = colours('ga_atlanta_tree', whole(np.clip(s, 1, 8)))[on]
    edge = (YY == P['water'] - 1)
    im[edge] = colours('ga_atlanta_tree', whole(3.4 + 2.6 * vn(XX, 0 * XX, 5, 33)))[edge]


# the far dogwoods: low rounded crowns in close tiers, W full white, w soft white, s lilac shade, g leaves, k the stem.
# Open tiers with sky or wood between them read as white birds in flight.
FAR = [['...WWw....',
        '.wWWWWWs..',
        'WWWwsWWWw.',
        'swWWWWwsWs',
        '.sgsWWWWs.',
        '..s.sksgs.',
        '.....k....'],
       ['..wWW...',
        '.WWWWWs.',
        'wWWswWWw',
        'sWWWWsws',
        '.sgswsg.',
        '...k....'],
       ['....wWWs..',
        '..WWWWWWw.',
        '.WWswWWWWs',
        'wWWWWwsWWw',
        's.sWWWWss.',
        '..gs.kgs..',
        '.....k....']]


def far_dogwoods(im, P):
    tones = {'W': ('ga_atlanta_bloom', 8), 'w': ('ga_atlanta_bloom', 6), 's': ('ga_atlanta_bloom', 3.4),
             'k': ('ga_wood', 2), 'g': ('ga_leaf', 4.6)}
    for x, foot, which in P['white']:
        rows = FAR[which]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in tones:
                    dot(im, x - 5 + i, foot - len(rows) + 1 + j, ramp(*tones[ch]))


# ---- the lake

def lake(im, P):
    """Still water: the far shore, the towers and the sky again, upside down and softened, in level bars that slip a
    pixel from pair to pair of rows, cooler and darker toward us."""
    top = P['water']
    src = im.copy()
    wet = YY >= top
    for y in range(top, N):
        j = y - top
        sy = top - 1 - j * 1.35
        a, b = max(0, int(np.floor(sy))), max(0, int(np.floor(sy)) - 1)
        row = (src[a] + src[b]) / 2
        row = (np.roll(row, 1, 0) + 2 * row + np.roll(row, -1, 0)) / 4
        row = np.roll(row, int(round(1.4 * (_hash(float(y // 2), 1.0, 3.0) - 0.5) * 2)), 0)
        down = j / (N - 1.0 - top)
        bar = 1.6 * (vn(XX[y] * .35, YY[y] * 1.0, 1.7, 21) - 0.5)
        calm = colours('ga_atlanta_lake', whole(6.2 - 3.3 * down + bar, 2))
        dark = np.clip((118 - row @ [.299, .587, .114]) / 30, 0, 1)[:, None]        # trees: their own teal, deeper
        blue = np.clip((row[:, 2] - row[:, 0] - 40) / 30, 0, 1)[:, None]            # the towers' slate blue
        k = (0.42 + 0.4 * np.maximum(dark, 0.6 * blue * (j < 20))) * (1 - 0.35 * down)
        im[y] = row * k + calm * (1 - k)
    return wet


def glints(P, wins):
    """Where the windows' light lies on the water: level dashes under each tower, on every second row, each lit by
    the windows of its tower: [(y, x0, x1, tower, share)]."""
    out = []
    for i, (x0, roof, top, _, style) in enumerate(P['towers']):
        if not style or not any(w[4] == i for w in wins):
            continue
        length = min(14, int((P['water'] - top) * 0.62))
        for n, j in enumerate(range(6, 6 + length, 2)):
            y, r = P['water'] + j, float(_hash(x0 * 1.0, j * 1.0, 41.0))
            if y >= N or r < 0.2:
                continue
            a = x0 - 1 + int(float(_hash(x0 * 3.0, j * 5.0, 44.0)) * len(roof))
            if any(q[0] == y and q[1] - 2 <= a + 2 and a - 2 <= q[2] for q in out) or \
                    any(q[0] == y - 2 and q[1] == a for q in out):
                continue                        # bars that meet, or that line up, read as letters
            out.append((y, a, a + (1 if r < 0.6 else 2), i, 1 - 0.5 * n / max(1, length / 2)))
    return out


def shine(im, P, wins, gl, p, wet):
    for y, a, b, i, share in gl:
        mine = [level(w, p) for w in wins if w[4] == i]
        g = share * (sum(mine) / len(mine))
        g = round(g * 8) / 8
        for x in range(a, b + 1):
            if 0 <= x < N and wet[y, x]:
                dot(im, x, y, ramp('ga_atlanta_window', 8.2), min(.92, 1.15 * g))


# ---- the near dogwood

# heads of blossom, each of a few flowers seen aslant: W lit, w soft, s shade, y a pale green heart, g leaves. None is
# symmetrical, and a heart always has shade or a leaf beneath it: white on all four sides of one would make a cross.
HEADS = [
    ['.WW.g.', 'WWyWWw', 'gWsWWs', '.s.gs.'],
    ['Ww.WW.', 'WWWyWw', 'sgWsWW', '.s..g.'],
    ['g..WW.', '.WWWyW', 'WWygsW', 'sWs.g.'],
    ['.WWw.W', 'WyWWWW', 'WsgWys', '..s.g.'],
    ['..WW..', 'WWyWgW', 'WWsWWW', '.g.sy.'],
    ['WW..g.', 'WyWWw.', 'WsWWyW', '.g.sgs'],
]
TONE = {'W': ('ga_atlanta_bloom', 9), 'w': ('ga_atlanta_bloom', 7), 's': ('ga_atlanta_bloom', 4.4),
        'y': ('ga_leaf', 8.6), 'g': ('ga_leaf', 6)}


def heads(limbs, cut=None):
    """The heads along each limb: (x, y, which, how far behind), back rank first. They sit on top of the limb, at
    uneven heights, with the limb showing between them."""
    out, n = [], 0
    for k, pts in enumerate(limbs):
        line = spline(pts, 30)
        d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(line[:, :2], axis=0).T))])
        for back in (True, False):
            t = 0.36 * d[-1] - (1.5 if back else 0)
            while t < d[-1] + 1:
                x, y = np.interp(t, d, line[:, 0]), np.interp(t, d, line[:, 1])
                h = float(_hash(float(n), float(k), 3.0))
                lift = (4.0 if n % 2 else 2.8) if back else (2.4 if n % 2 else 0.6)
                if not cut or k != cut[0] or int(round(x)) - 2 <= cut[1]:
                    out.append((int(round(x)) - 2, int(round(y - lift)), int(h * 97) % len(HEADS), back))
                t += 4.2 + 1.0 * h if back else 5.0 + 1.5 * h
                n += 1
    return sorted(out, key=lambda q: not q[3])


def dogwood(im, P):
    """Its blossom behind, in the shade, then the dark limbs, then the blossom in front."""
    cut = P.get('cut')
    hs = heads(P['limbs'], cut)

    def lay(back):
        for x, y, which, b in hs:
            if b == back:
                for j, row in enumerate(HEADS[which]):
                    for i, ch in enumerate(row):
                        if ch in TONE:
                            name, s = TONE[ch]
                            dot(im, x + i, y + j, ramp(name, s - (3.2 if back else 0)))
    lay(True)
    for k, pts in enumerate(P['limbs'] + P['trunk']):
        for x, y, w in spline(pts, 40):
            if cut and k == cut[0] and x > cut[2]:
                continue
            n = max(1, int(round(w)))
            for i in range(n):
                px, py = int(round(x - w / 2 + i)), int(round(y))
                s = 4.6 if i == n - 1 and n > 1 else 1.6 + 1.4 * float(vn(px, py * .6, 1.7, 51))
                dot(im, px, py, ramp('ga_wood', round(s)))
    lay(False)


def bank(im, P, wet):
    """The grass we stand on, at the dogwood's foot, with fallen petals."""
    top = np.round(curve(P['bank'], XX) + 1.2 * (vn(XX, 0 * XX, 2.0, 71) - 0.5))
    on = YY >= top
    s = 4.4 + 2.4 * (vn(XX, YY * 1.6, 2.6, 72) - 0.5) + 2.0 * (YY == top) - 0.15 * (YY - top)
    im[on] = colours('ga_leaf', whole(np.clip(s, 1.5, 8)))[on]
    drop = on & (_hash(XX // 2, YY, 79.0) > 0.88) & (YY > top)
    im[drop] = arr(ramp('ga_atlanta_bloom', 6))
    return wet & ~on


# ---- the geese: k black head, neck and bill, w white chin and rump, d dark tail, m brown back, n its darker
# feathers, b pale flank, c pale breast

GOOSE = {
    'big': dict(
        rest=['.......kkk.',
              '.......kwkk',
              '.......kw..',
              '.......kk..',
              'd.mmmm.kk..',
              'ddnmnmmkkc.',
              '.wmnmmmmccc',
              '..bbmbbbcc.'],
        swim=['........kk.',
              '.......kwkk',
              '.......kw..',
              '.......kk..',
              'd.mmmm.kk..',
              'ddnmnmmkkc.',
              '.wmnmmmmccc',
              '..bbmbbbcc.'],
        turn=['..kkk.',
              '..kwkk',
              '..kw..',
              '..kk..',
              '.mkk..',
              'dmkkcc',
              'wmmmcc',
              '.bbcc.']),
    'small': dict(
        rest=['.....kk.',
              '.....kwk',
              '.....k..',
              'd.mm.k..',
              'dnmmmkc.',
              '.wbmbcc.'],
        swim=['......kk',
              '.....kwk',
              '.....k..',
              'd.mm.k..',
              'dnmmmkc.',
              '.wbmbcc.'],
        turn=['..kk.',
              '..kwk',
              '..k..',
              '.mk..',
              'dmkcc',
              '.bbc.']),
}
COAT = {'k': '#16142C', 'w': '#FFFCF0', 'd': '#2E2438', 'm': '#8C6450', 'n': '#6A463E', 'b': '#C09A80', 'c': '#EAD8BE'}


def swim(p, go, out):
    """(steps out, share of the way round on the far row 0..1, going back, turning) at pose p."""
    a = p - go
    if a <= 0:
        return 0, 0, False, False
    if a <= out:
        return a, 0, False, False
    if a <= out + 2:
        return out, (a - out) / 2, a == out + 2, True
    if a <= 2 * out + 2:
        return 2 * out + 2 - a, 1, True, False
    if a <= 2 * out + 4:
        return 0, 1 - (a - 2 * out - 2) / 2, a == 2 * out + 3, True
    return 0, 0, False, False


def goose(im, wet, kind, x, y, go, out, rise, way, p):
    """One goose: out along its row, round, and back along a row `rise` higher up the lake."""
    n, far, back, turning = swim(p, go, out)
    moving = 0 < n and not turning
    rows = GOOSE[kind]['turn' if turning else 'swim' if moving else 'rest']
    wide = len(GOOSE[kind]['rest'][0])
    left = (way < 0) != back
    x0, foot = x + way * n, y - int(round(rise * far))
    tail, s = x0 + (wide - 2 if left else 1), -1 if left else 1
    for i in range(1, wide - 1):                                # its dark reflection, broken
        q = foot + 1
        if 0 <= x0 + i < N and q < N and wet[q, x0 + i] and not (turning and not 2 < i < wide - 3):
            dot(im, x0 + i, q, ramp('ga_atlanta_lake', 1.4), .75)
            if i % 4 != 1 and q + 1 < N and wet[q + 1, x0 + i]:
                dot(im, x0 + i, q + 1, ramp('ga_atlanta_lake', 2.4), .5)
    for i, j in ((-1, 0), (-2, 0)) + (((-3, 1), (-4, 1), (-5, 1), (-4, -1), (-5, -1)) if moving else ()):
        q, r = tail + s * i, foot + j
        if 0 <= q < N and r < N and wet[r, q]:
            dot(im, q, r, ramp('ga_atlanta_bloom', 8), .8 if i > -3 else .6)
    x1 = x0 + (wide - len(rows[0])) // 2
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if left else row):
            if ch in COAT:
                dot(im, x1 + i, foot - len(rows) + 1 + j, COAT[ch])


# ---- the petals

def petals(im, P, p, wet):
    """Three petals fall, one after another, lie on the lake a while and sink from sight."""
    for i, (p0, x, y, land) in enumerate(P['petals']):
        t = p - p0
        fall = (land - y) / 3.0
        if t < 0 or t > fall + 11:
            continue
        q = min(y + 3 * t, land)
        a = 1.0 if t <= fall + 8 else 1 - (t - fall - 8) / 4
        px = x + int(round(1.6 * np.sin(.8 * min(t, fall) + 2 * i))) + int(round(min(t, fall) * .4))
        dot(im, px, int(q), ramp('ga_atlanta_bloom', 9.6), a)
        if t > fall:
            dot(im, px + 1, int(q), ramp('ga_atlanta_bloom', 7), a)


_STILL = {}


def still(art):
    if art not in _STILL:
        P = PLAN[art]
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        wins = towers(im, P)
        shore(im, P)
        far_dogwoods(im, P)
        wet = lake(im, P)
        wet = bank(im, P, wet)
        near = np.full((N, N, 3), -1.0)
        dogwood(near, P)
        _STILL[art] = dict(ground=im, wet=wet, wins=[w for w in wins if 0 <= w[0] < N], near=near,
                           on=near[..., 0] >= 0)
        _STILL[art]['wins'] = [w for w in _STILL[art]['wins'] if w[1] < curve(P['trees'], w[0]) - 2]
        _STILL[art]['glints'] = glints(P, _STILL[art]['wins'])
    return _STILL[art]


def frame_at(p, art):
    P, L = PLAN[art], still(art)
    im = L['ground'].copy()
    windows(im, L['wins'], p)
    shine(im, P, L['wins'], L['glints'], p, L['wet'])
    for g in sorted(P['geese'], key=lambda g: g[2]):
        goose(im, L['wet'], *g, p)
    im[L['on']] = L['near'][L['on']]
    petals(im, P, p, L['wet'])
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


# Colours are fitted for both versions at once, so a change to one would shift the other's. These are the fitted ones,
# and each version is painted with the nearest of them.
PALETTE = """
#16142C #18344F #1C4054 #1D593F #254F57 #2A7040 #2E2438 #2E5E5A #341F38 #397E41 #3C576B #3E6F5D #415E6C #438842
#45646E #462C3D #465764 #49676E #4A6B72 #4B5292 #4D6E73 #4D9243 #4E8060 #51619D #517174 #535A9B #536B7A #56649E
#567677 #5960A0 #5CA044 #5D65A3 #5E6896 #5E7C7D #607684 #6169A7 #616A9F #637E80 #6471AF #665D9A #67677E #676D90
#676FAB #677D88 #688186 #6975B3 #699368 #6A463E #6B848A #6C77B5 #6D75AF #6E6AA5 #6F78B2 #704A4B #71848F #737BB5
#75829A #7678B2 #767EBC #7681A1 #787FB8 #79679F #797CAF #798998 #7A82BE #7B677F #7D80B8 #7D83CA #7D88A6 #7E7BB3
#7E84C0 #7F85BC #806194 #8087AC #81B74D #8283BB #828C9F #8386C2 #8387CC #8482B4 #8486BE #866799 #8684B9 #868BAD
#8789C4 #8888BE #8A80AE #8A8BC1 #8B8CCF #8B8EB0 #8C6450 #8C8CC3 #8D8ABD #8E8BB7 #8E91B4 #8F8EC3 #8F8EC8 #9089AC
#908B99 #918CBF #9293A9 #9293C6 #938FC3 #9390C8 #946790 #9491D1 #9691C2 #9695B2 #9792C8 #9A94C8 #9B9193 #9B929F
#9B94B5 #9C93C0 #9C96D4 #9E95C7 #9F96CB #A198B4 #A297C5 #A29AD6 #A397A2 #A39DB8 #A49A93 #A4A2CC #A599C3 #A59CD6
#A66A89 #A69CD6 #A799CA #A89DD7 #A8A3B9 #A99BC1 #AA9CA6 #AB9CCB #AB9DB8 #AB9FD7 #AC93B2 #AC9F9A #AD9CC7 #AD9FD7
#ADA4C2 #AEA0D8 #B19FC4 #B1A1A8 #B1A2D8 #B29E94 #B2A0B6 #B4A2D6 #B5A1C1 #B5A2CA #B7A5D7 #B7A7CC #B7AAC5 #B8A4AC
#B96D82 #BAA497 #BAA5B8 #BAADCD #BAD96C #BBA4C5 #BBA6D6 #BDA7A8 #BDAEC1 #BEA7D6 #C09A80 #C0A7C2 #C0A99B #C0B1D0
#C1A8D5 #C1B3C2 #C2B5CC #C3AAA5 #C3C3D6 #C4AAD6 #C5A9C3 #C5ABAC #C7AAD5 #C7AB89 #C7B9D5 #C8C7D9 #C9ACB7 #C9BACF
#CB7874 #CBACD5 #CBADC2 #CBAE9C #CCBAD4 #CDB08D #CDBFD8 #CDCADA #CEAED4 #D1AFD4 #D1B19D #D2B38F #D2C0D6 #D2CCDC
#D3B2A9 #D6B1D1 #D8C2D4 #D9836B #D9B3CE #DAB67E #DAD0DD #DAD1D0 #DBB78E #DBB79C #DDB6CA #DFBA81 #E1B8C7 #E1B8C8
#E1D5CB #E3DEE3 #E5BAC4 #E5D9E3 #E68E62 #E6BD8E #E6BE82 #E7E1E5 #E9BCC1 #EAD8BE #EDBEBE #EDC181 #EFC373 #F1E7DA
#F29A58 #F2E8E8 #F3C2B9 #F5A65A #F6C76E #F6E1BC #F8B15C #F9C6B3 #F9EBD4 #FBF5EC #FCBC5E #FCCEAF #FEFCF0 #FFC860
#FFD171 #FFDA82
""".split()
# colours that lie between two of these, and the one that was fitted
TIES = {'#48646C': '#49676E', '#496871': '#4A6B72', '#50706F': '#4D6E73', '#5B669E': '#5D65A3', '#648084': '#688186',
        '#6B768E': '#677D88', '#7275B0': '#7678B2', '#767DB6': '#737BB5', '#7B7DB6': '#7D80B8', '#8081B9': '#8283BB',
        '#8083BC': '#8283BB', '#8387C0': '#8486BE', '#8687BE': '#8888BE', '#8786BB': '#8888BE', '#878AC0': '#8A8BC1',
        '#878BA5': '#868BAD', '#8886BB': '#8888BE', '#8A909D': '#828C9F', '#8B8FA0': '#828C9F', '#8C8BC1': '#8C8CC3',
        '#8E8CC0': '#8C8CC3', '#8F8BBE': '#918CBF', '#908DC1': '#918CBF', '#918EC1': '#918CBF', '#918FC6': '#9390C8',
        '#9490C2': '#9691C2', '#9591C7': '#9792C8', '#9992C5': '#9A94C8', '#9C94C7': '#9E95C7', '#9C94C8': '#9E95C7',
        '#9E97C4': '#A297C5', '#9E9EB4': '#A198B4', '#9F96C4': '#A297C5', '#9F97C5': '#A297C5', '#9F97C6': '#A297C5',
        '#9F9AB9': '#A198B4', '#A399B8': '#A198B4', '#A49BD6': '#A69CD6', '#A89FB9': '#A8A3B9', '#A998A2': '#A397A2',
        '#AA9BC8': '#AD9CC7', '#AA9CC8': '#AD9CC7', '#AA9ED7': '#AD9FD7', '#AC9ED5': '#AD9FD7', '#ACA0D7': '#AD9FD7',
        '#B0A1D8': '#AD9FD7', '#B1A1D5': '#B4A2D6', '#BAABC2': '#BDAEC1', '#C3B5D3': '#C7B9D5', '#C9B7D2': '#C9BACF',
        '#C9BCD6': '#CCBAD4', '#CAAD8B': '#CDB08D', '#CBACD4': '#CEAED4', '#CBAD8A': '#CDB08D', '#CDC4DB': '#CDCADA',
        '#CFBDD5': '#D2C0D6', '#CFC2D7': '#D2C0D6', '#D0AED3': '#CEAED4', '#D0CBDA': '#CDCADA', '#D8CAD7': '#D8C2D4',
        '#D9B3CF': '#D6B1D1', '#EABDC0': '#EDBEBE'}


def snapped(colour):
    """The fitted colour for a painted one."""
    near = min(PALETTE, key=lambda c: sum((a - b) ** 2 for a, b in zip(rgb(c), rgb(colour))))
    return TIES.get(colour, near)


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'evening')
    fitted = {}
    moving = [f for _, frames, _ in v.anims for f in frames]
    for c in [p[1] for p in v.back.px.values()] + [c for f in moving for c in f.values()]:
        if c not in fitted:
            fitted[c] = snapped(c)
    v.back.px = {q: pk.C(fitted[p[1]]) for q, p in v.back.px.items()}
    for f in moving:
        for q in f:
            f[q] = fitted[f[q]]


if __name__ == '__main__':
    assert min(pk.contrast(rgb(t), rgb(ramp('ga_atlanta_sky', SKY_TEXT_MIN + i / 10))) for t in TEXT
               for i in range(74)) >= 4.5
    skies = {'evening': sky_stops(False)[:4]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
