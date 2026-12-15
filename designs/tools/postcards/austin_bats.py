"""austin-bats: Bats over Austin, for the Texas series.

The picture. A warm summer evening on the lake in Austin. A plain, long, low concrete road bridge on shallow arches goes
away from us to the left, dark violet against the sunset, its parapet catching the last light. From the shadow under
its near arch a ribbon of bats pours out: a tight band of small marks, all heading one way, that crosses the open gold
sky inside the arch, climbs past the deck and runs out over the bright band of the sunset. There it bends once, spreads,
and comes nearer, until the largest bats show their wings, each banked at its own slant. Between the dark bats are
others farther off, only a little darker than the sky behind them, so that the ribbon has depth without turning to
smoke. Three small kayaks rock on the lake, and their paddlers look up.

The story (48 frames at 200 ms). The stream flows on without a seam: a bat takes two loops from the arch to the edge of
the panel, with the bat of the next loop one loop behind it. Every bat keeps to one curve (`path`), each with its own
place across the ribbon, and moves once in three frames. A third of them move on each frame, so that the ribbon is
always flowing while no pixel is crossed by two bats within three frames. `flock` chooses the bats so that none of the
dark ones ever touches another, or they would run together into chains, and so that none crosses a pier or drops to the
shore: a loose cluster round a pier reads as a bush growing on it.

The face. The same scene, lower: the ribbon climbs across the sunset below the date, bends up and leaves through the
left side column, where the glow of the sunset reaches higher so that dark bats still show. Nothing at x 10-54 above row
28 moves; `flock` refuses a bat that would. The art version has the bridge larger, the ribbon's bend whole in the sky,
its largest bats, and three thin drifts of evening cloud.

The tx_ ramps and the first helpers are the opener's (bluebonnets_hill_country.py); tx_austin_bridge (dark concrete with
a lit edge) and tx_austin_shore (hazy trees) are this design's own.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'austin-bats'
FRAMES, SPEED = 48, 200
META = {"title": "Bats over Austin", "category": "nature",
        "description": "A ribbon of bats pours from under a bridge over the lake in Austin at sunset and bends away "
                       "up the warm sky, while kayakers watch from the water. #texas #austin #pixelart"}
# the series' pair: a warm white clock and a gold date, for deep blue-violet upper skies
TEXT = ('#FFF6E0', '#FFD080')

# The Texas series' ramps, as the opener (bluebonnets_hill_country.py) sets them: shadow .. full light, 11 steps (0-10).
pk.register_ramps({
    # evening sky: 0-2 deep blue-violet, 3-4 violet, 5-6 rose, 7-8 peach to gold, 9-10 pale gold
    'tx_sky': pk.make_ramp(['#1A1650', '#2C2880', '#4C3C9E', '#8A529E', '#D6748C', '#F9A070', '#FFD07E', '#FFEDBA']),
    # bluebonnet and other violet-blue flowers: indigo shade, clear violet-blue, pale tips
    'tx_bluebonnet': pk.make_ramp(['#1A1450', '#28268C', '#3A42C6', '#5570F0', '#8FA6FA', '#CDD2FC', '#FCF8F0']),
    # gold grass: plains, desert scrub, dust, ploughed edges
    'tx_grass': pk.make_ramp(['#33243C', '#684638', '#A4743A', '#DCA646', '#F8D274', '#FFF2B8']),
    # live oak, cedar, cypress, agave: blue-black to olive gold
    'tx_oak': pk.make_ramp(['#0C1632', '#132E38', '#20483A', '#3E6A38', '#7E8E3C', '#D8C466']),
    # limestone, adobe, concrete, white paint, steel: violet in shade, cream in the sun
    'tx_limestone': pk.make_ramp(['#33305E', '#625C88', '#9A8CA2', '#D2BCAA', '#F5E0BE', '#FFF9E4']),
    # red canyon rock, ploughed red earth, brick
    'tx_canyon': pk.make_ramp(['#2C133A', '#62203E', '#A23A3A', '#D8603E', '#F59A64', '#FFD6A6']),
    # river, spring and Gulf water: night blue, river blue, spring turquoise, pale shine
    'tx_water': pk.make_ramp(['#0C1A48', '#123E74', '#18729A', '#2EAEB4', '#86DCC8', '#F4F2D6']),
    # weathered wood, bark, dark animals: plum-black to bleached cedar
    'tx_wood': pk.make_ramp(['#1B142E', '#3A2C40', '#645056', '#947E78', '#C8B29C', '#F2E2C6']),
    # distance, smoke and dust: blue hills, mauve, rose, peach haze
    'tx_haze': pk.make_ramp(['#302E70', '#544E96', '#8A6CA8', '#C48EA4', '#ECB69C', '#FFDEB0']),
    # lamplight, embers, a lit window: plum, rust, orange, amber, cream
    'tx_lamp': pk.make_ramp(['#3A1440', '#862C40', '#D65A30', '#FD9836', '#FFD068', '#FFF6CE']),
    # this design's own: the concrete bridge, dark against the sunset, its edge lit
    'tx_austin_bridge': pk.make_ramp(['#1E1640', '#33244E', '#54365E', '#8C5666', '#D08C70', '#FFD498']),
    # the wooded far shore, hazy green going to mauve at the water
    'tx_austin_shore': pk.make_ramp(['#1C3048', '#2E4A56', '#4E6460', '#8C7C74', '#D8A484']),
})


# ---- helpers, as the opener has them

def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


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
    """A smooth line through (x, row) points (a cosine ease between them)."""
    xs, ys = np.array([p[0] for p in pts], float), np.array([p[1] for p in pts], float)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    t = np.clip((x - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    h = xs[i + 1] - xs[i]
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


# ---- the picture's plan, for the art version and the face

PLAN = {
    True: dict(
        seed=3, side=0.0, wide=([0, .3, .5, .65, 1], [1.6, 2.8, 3.4, 5.6, 9.5]),
        sky=[(0, 2.2), (7, 3.6), (13, 5.0), (19, 6.4), (26, 7.6), (34, 8.8), (43, 9.6)],
        glow=(8, 36), horizon=43, vanish=-10, rise=16.5, drop=6.0,
        trees=[(0, 37.4), (5, 36.8), (12, 38.6), (22, 41), (30, 43), (46, 43.2), (56, 43), (64, 42.6)],
        clouds=[(30, 58, 22, 2, 3), (40, 66, 17, 2, 5), (-4, 12, 12, 2, 8)],
        path=[(61, 30), (57, 34.4), (50, 37), (43, 35.8), (37, 32.6), (31, 28.4), (20, 24.4), (10, 19), (14, 11.6),
              (28, 9), (44, 9), (56, 4), (70, -6)],
        kayaks=[('r', 8, 56, 1), ('t', 33, 60, -1), ('y', 46, 54, 1)],
    ),
    False: dict(
        seed=3, side=1.5, wide=([0, .3, .5, .65, 1], [1.4, 2.3, 2.8, 4.4, 4]),
        sky=[(0, 0.5), (12, 1.8), (24, 3.4), (28, 5.0), (32, 6.6), (38, 8.2), (48, 9.5)],
        glow=(8, 44), horizon=50, vanish=-10, rise=13.5, drop=4.6,
        trees=[(0, 45.4), (5, 44.8), (12, 46.4), (22, 48), (30, 50), (46, 50.2), (56, 50), (64, 49.6)],
        clouds=[],
        path=[(61, 39), (57, 42.6), (50, 45), (43, 44), (37, 41), (30, 37.4), (21, 34), (10, 30.6), (4.6, 23),
              (4.6, 10), (6, -8)],
        kayaks=[('r', 6, 58, 1), ('t', 30, 62, -1), ('y', 48, 59, 1)],
    ),
}
SPANS = (0.0, 0.82, 1.7, 2.6, 3.5)                        # how far off each pier stands, past the nearest


def sky(P):
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    s = s + P['side'] * ease((15 - XX) / 15) * ease((34 - YY) / 10)     # on the face, light behind the bats at the side
    gx, gy = P['glow']
    return s + 1.1 * np.exp(-((XX - gx) / 26) ** 2 - ((YY - gy) / 7.0) ** 2) * ease((YY - gy + 9) / 4)


def cloud(step, x0, x1, row, deep, seed):
    """One long drift of evening cloud: a ragged level streak, lit underneath and violet above."""
    for x in range(max(0, x0), min(N - 1, x1) + 1):
        u = (x - x0) / (x1 - x0)
        h = deep * math.sin(math.pi * u) ** 0.6 * (0.6 + 0.8 * float(vn(x, 0, 5.0, seed)))
        top = row - int(round(h)) + 1
        for y in range(top, row + 1):
            if h > 0.5 and 0 <= y < N:
                step[y, x] += 1.2 if y == row else -0.9


def size_at(P, x):
    """How large the bridge stands at column x: 1 at the right edge, less as it goes away to the left."""
    return (x - P['vanish']) / (63.0 - P['vanish'])


def bridge(P):
    """The bridge as an array of steps of tx_austin_bridge, -1 where it is open: a deck, shallow arches and piers, going
    away from us to the left."""
    H, out = P['horizon'], np.full((N, N), -1.0)
    P['middle'], P['piers'] = np.full(N, 99.0), np.zeros((N, N), bool)
    piers = [P['vanish'] + (63.0 + 4 - P['vanish']) / (1 + z) for z in SPANS]
    before = False                                              # whether the column to the left was a pier
    for x in range(int(piers[-1]) - 2, N):
        z = size_at(P, x)
        top, foot = H - P['rise'] * z, H + P['drop'] * z
        deck = top + max(1.6, 3.6 * z * P['rise'] / 14.5)
        left = max([p for p in piers if p <= x + 0.5], default=piers[-1])
        right = min([p for p in piers if p > x + 0.5], default=90.0)
        half = max(0.5, 1.6 * z)                                # half a pier's width
        u = np.clip((x - left - half) / max(1.0, right - left - 2 * half), 0, 1)
        arch = deck + 0.62 * (H - deck) * (1 - math.sqrt(max(0.0, 1 - (2 * u - 1) ** 2)))
        pier = x - left < half or right - x <= half
        edge, before = pier and not before, pier
        P['middle'][x] = (top + deck) / 2
        if pier:
            P['piers'][int(round(deck)):int(round(foot)) + 1, x] = True
        for y in range(int(round(top)), int(round(foot)) + 1):
            if not (pier or y < arch - 0.5):
                continue
            s = 3.0 if y < deck else 3.5 if pier else 2.4
            if y == int(round(top)):
                s = 8.6 - 2.0 * (x / 63)                        # the parapet catches the last sun
            elif y == int(round(top)) + 1 and z > 0.5:
                s = 4.0
            elif edge and z > 0.4:
                s = 6.2                                         # each pier's edge toward the sun
            elif not pier and y >= arch - 1.5 and u > 0.5 and z > 0.45:
                s = 4.2                                         # gold off the water, under the arch
            out[y, x] = s
    return out


def still(art):
    P = PLAN[art]
    H = P['horizon']
    step = sky(P)
    for c in P['clouds']:
        cloud(step, *c)
    im = colours('tx_sky', whole(step, 4))
    line = np.minimum(H - 1, np.round(curve(P['trees'], XX) - 1.6 * vn(XX, 0 * XX, 2.3, 4)))
    on = (YY >= line) & (YY < H)
    shore = 3.0 + 1.4 * ease((YY - line) / 4) + 1.6 * (vn(XX, YY, 2.2, 9) - 0.5)
    shore = shore + 4.6 * ease((XX - 20) / 10)                  # far off in the haze beyond the near arch
    im[on] = colours('tx_austin_shore', whole(shore))[on]
    B = bridge(P)
    # the lake: the sky's colours mirrored, gold far off and violet near us, broken by level ripples
    d = np.clip((YY - H) / (63 - H), 0, 1)
    path = np.exp(-((XX - 15 - 10 * d) / (9 + 8 * d)) ** 2)       # the sunset's own path, on the left
    wave = vn(XX * 0.15 + 0.31 * YY, YY * 1.0, 1.0, 21) - 0.5
    water = np.interp(d, [0, 0.2, 0.5, 0.8, 1], [8.4, 7.4, 4.8, 3.6, 2.8]) + 1.8 * path
    water = water + 2.0 * ease((d - 0.12) / 0.5) * np.round(2 * wave)
    for _, x, foot, _ in P['kayaks']:                           # the dark of the ripples behind each paddler
        reach = 8.5 - 1.7 * np.abs(YY - foot + 1) + 4.0 * (_hash(0 * YY, YY, 31) - 0.5)
        near = (np.abs(XX - x - 4.5 - 4 * (_hash(0 * YY, YY, 37) - 0.5)) < reach) & (YY >= foot - 5) & (YY <= foot + 2)
        water = np.where(near, np.minimum(water, 3.4 + 0.6 * np.round(2 * wave)), water)
    lake = YY >= H
    im[lake] = colours('tx_sky', whole(np.clip(water, 1.2, 9.6), 2))[lake]
    # what the trees and the bridge lay on the water: broken level bars
    for y in range(H, N):
        for x in range(N):
            z = size_at(P, x)
            foot = H + P['drop'] * z
            if B[min(63, int(round(foot))), x] >= 0 or y > foot:
                j = y - foot
                up = int(round(foot - j * 1.15))
                sx = int(np.clip(x + (1 if y % 4 < 2 else 0), 0, 63))
                if j > 0 and up >= 0 and B[up, sx] >= 0 and y % 2 == 0:
                    im[y, x] = colours('tx_sky', np.array(max(1.0, water[y, x] - 2.4 + 0.12 * j)))
            if y == H and B[y, x] < 0:
                im[y, x] = colours('tx_sky', np.array(6.4))
    on = B >= 0
    im[on] = colours('tx_austin_bridge', whole(B, 2))[on]
    return im, B


# ---- the bats

# Hand-drawn poses, flying left and mirrored to fly right, never turned by the path. The largest are banked, each pose at
# a slant of its own: a level, front-on bat with ears would be an emblem.
# '#': body, 'w': the thin wing, a little lighter where the sun comes through.
BIG = [['w........',
        'ww.......',
        '.www.....',
        '.www##ww.',
        '..w####ww',
        '....#...w'],
       ['.......ww',
        '.....wwww',
        '.##wwwww.',
        '.####ww..',
        '.ww##....',
        'www......',
        'w........'],
       ['...##....',
        '.w####w..',
        'www##wwww',
        'w.....www',
        '.......ww',
        '........w'],
       ['.......w.',
        '......ww.',
        '.w...www.',
        '.ww.#www.',
        '..####w..',
        '.###.....']]
MID = [['w....w',
        '.w##ww',
        '..##w.'],
       ['...ww',
        'w###w',
        'ww#..',
        'w....'],
       ['.##..',
        'w##ww',
        'w..ww',
        '....w']]
SMALL = [['w.w', '.#.'], ['.ww', 'w#.'], ['##.', 'w.w']]
LEVEL, DOWN, UP = ['##'], ['.#', '#.'], ['#.', '.#']               # far marks, along the way they fly (leftward)
BAT = {'#': '#150C26', 'w': '#2E1838'}


def spline(pts):
    """A smooth path through the points, as places one pixel apart."""
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for i in range(len(pts) - 1):
        a, b, c, d = p[i:i + 4]
        t = np.linspace(0, 1, 40, endpoint=False)[:, None]
        out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    q = np.concatenate(out + [p[-1:]])
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
    g = np.arange(0, s[-1], 1.0)
    return np.stack([np.interp(g, s, q[:, 0]), np.interp(g, s, q[:, 1])], 1)


LAPS = 2                              # a bat takes two loops from the bridge to the edge of the panel
STEPS = 16                            # a bat's steps in a loop, three frames each
# the bats of one loop: how near each comes, and where it belongs. Some follow the whole ribbon; some join it where it
# climbs past the dark deck, and as many leave it there, so that it can be dense under the arch and still let every bat
# stand clear of the next.
NEAR_ARCH, FAR_END, WHOLE = 'near arch only', 'far end', 'whole'
FLOCK = [('big', WHOLE)] * 3 + [('mid', WHOLE), ('mid', FAR_END)] * 2 + [('small', WHOLE), ('small', FAR_END)] * 6 + \
    [('far', FAR_END), ('far', WHOLE)] * 24 + [('far', NEAR_ARCH)] * 45 + \
    [('speck', WHOLE), ('speck', FAR_END), ('speck', NEAR_ARCH)] * 45


def place(P, b, k):
    """Where one bat and its followers of the loops before are at frame k: [(letters, left, top)]. Each keeps to the
    ribbon's one curve and moves once in three frames, on its own frame of the three."""
    path = P['line']
    total = len(path) - 1.0
    n = (k + b['turn']) // 3
    out = []
    for lap in range(LAPS):
        u = (lap + b['at'] + n / STEPS) % LAPS
        f = u / LAPS
        s = total * (0.48 * f + 0.52 * f * f)                           # quicker as it comes nearer
        i = min(len(path) - 2, int(s))
        x, y = path[i] + (path[i + 1] - path[i]) * (s - i)
        tx, ty = path[min(len(path) - 1, i + 3)] - path[max(0, i - 3)]
        h = math.hypot(tx, ty) or 1.0
        past = f > 0.6 or f > 0.2 and y < P['middle'][int(min(63, max(0, x)))]              # the deck behind it
        if b['from'] == FAR_END and not past or b['from'] == NEAR_ARCH and past:
            continue
        wide = float(np.interp(f, *P['wide']))
        o = b['off'] * wide + 0.9 * (float(_hash(n % STEPS, b['seed'], 3)) - 0.5) * min(1, max(0, 5 * f - 2))
        x, y = x - ty / h * o, y + tx / h * o
        size = (0 if f < 0.42 or b['kind'] in ('far', 'speck') else 1 if f < 0.58 or b['kind'] == 'small' else
                2 if b['kind'] == 'mid' or f < 0.72 else 3)
        if size == 0:
            rows = ['#'] if f < 0.14 else LEVEL if abs(ty) < 0.45 * abs(tx) or f > 0.5 and b['seed'] % 3 else \
                DOWN if tx * ty < 0 else UP
        else:
            rows = BIG[(n + b['seed']) % 4] if size == 3 else (SMALL, MID)[size - 1][(0, 1, 2, 1)[(n + b['seed']) % 4]]
            if tx > 0:
                rows = [row[::-1] for row in rows]
        out.append((rows, int(round(x - len(rows[0]) / 2)), int(round(y - len(rows) / 2)), size, f))
    return out


def cells(rows, x0, y0):
    return {(x0 + i, y0 + j) for j, row in enumerate(rows) for i, ch in enumerate(row) if ch != '.'}


def flock(P, seed, art):
    """Choose the bats one by one, the large ones first, so that no bat touches another in any frame of the loop, none
    crosses a pier, and none flies lower than the far shore."""
    r = np.random.RandomState(seed)
    near_us, beyond, out = [set() for _ in range(FRAMES)], [set() for _ in range(FRAMES)], []
    barred = {(x, y) for y in range(N) for x in range(N)
              if P['piers'][y, x] or y >= P['horizon'] - 1 or not art and pk.near_calm(x, y)}
    for kind, where in FLOCK:
        if kind == 'big' and not art:
            kind = 'mid'                                                # the side column has no room for the largest
        taken = beyond if kind == 'speck' else near_us
        for _ in range(2500):
            b = dict({'from': where}, at=r.rand(), off=r.rand() + r.rand() - 1, kind=kind,
                     seed=len(out) if kind == 'big' else int(r.randint(1000)), turn=len(out) % 3)
            mine = []
            for k in range(FRAMES):
                own, near = set(), set()
                for rows, x0, y0, size, f in place(P, b, k):
                    c = cells(rows, x0, y0)
                    own |= c
                    near |= {(x + a, y + d) for x, y in c for a in (-1, 0, 1) for d in (-1, 0, 1)
                             if size > 0 or a * d == 0}
                if near & taken[k] or own & barred or (kind == 'speck' and not art and
                                                       any(y < 27 for x, y in near & near_us[k])):
                    break
                mine.append(own)
            else:
                for t, own in zip(taken, mine):
                    t |= own
                out.append(b)
                break
    return out


def bats(im, P, k):
    for b in sorted(P['flock'], key=lambda b: b['kind'] != 'speck'):             # the farthest first
        faint = b['kind'] == 'speck'
        for rows, x0, y0, _, _ in place(P, b, k):
            for j, row in enumerate(rows):
                for i, ch in enumerate(row):
                    x, y = x0 + i, y0 + j
                    if ch != '.' and 0 <= x < N and 0 <= y < N:
                        im[y, x] = P['beyond'][y, x] if faint else rgb(BAT[ch])


# ---- the kayaks

# Seen from behind and to one side: level, and with the bow lifted by a ripple and the stern down.
KAYAK = [['....hh....',
          '....hs....',
          '...jjj....',
          '...jjsk...',
          'cccccccktC',
          '.ddddddd..'],
         ['....hh....',
          '....hs....',
          '...jjj....',
          '...jjscccC',
          'cccccckddd',
          '.ddddd.t..']]
HULL = {'r': ('#FF5A3C', '#FFA060', '#8E2240'), 't': ('#2EC4BE', '#9CF0DA', '#155C7C'),
        'y': ('#FFD23C', '#FFF2A0', '#B06A28')}
VEST = {'r': '#4A8CE8', 't': '#FF7A50', 'y': '#1F9C8C'}


def kayak(im, kind, x, foot, facing, tilt):
    rows = KAYAK[tilt]
    c, C, d = HULL[kind]
    legend = {'c': c, 'C': C, 'd': d, 'h': '#3A1E2C', 's': '#FFC49A' if kind != 't' else '#B87050', 'j': VEST[kind],
              'k': '#3A2048', 't': '#FFF2CC'}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::facing]):
            px, py = x + i, foot - len(rows) + 1 + j
            if ch in legend and 0 <= px < N and 0 <= py < N:
                im[py, px] = rgb(legend[ch])


def beyond(im):
    """The colour of the farthest bats of the ribbon over each pixel: a little darker than what is behind them."""
    out, base = im.copy(), pk.lightness([im])[0]
    for a in np.arange(0.04, 0.8, 0.02):
        c = im * (1 - a) + np.array(rgb('#3A1C48'), float) * a
        on = base - pk.lightness([c])[0] <= 17.5
        out[on] = c[on]
    return out


_STILL = {}


def frame_at(k, art):
    P = PLAN[art]
    if art not in _STILL:
        P['line'] = spline(P['path'])
        _STILL[art] = still(art)
        P['beyond'] = beyond(_STILL[art][0])
        P['flock'] = flock(P, P['seed'], art)
    im = _STILL[art][0].copy()
    bats(im, P, k)
    for i, (kind, x, foot, facing) in enumerate(P['kayaks']):
        kayak(im, kind, x, foot, facing, (k + 7 * i) // 12 % 2)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([np.clip(frame_at(k, art), 0, 255).round() for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'ribbon')


if __name__ == '__main__':
    skies = {'evening': [(y, ramp('tx_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = {hexc(c) for c in colours('tx_sky', whole(sky(PLAN[False]), 4))[0:28, 40]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
