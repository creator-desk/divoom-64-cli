"""golden-isles-marsh: Golden Isles, in the Georgia series.

The picture. The salt marsh behind Georgia's sea islands an hour before sunset, seen from a little above. One tidal creek
is the subject: it comes in off the bottom edge beside us, broad and lilac, sweeps left round a low point of grass, runs
back across the marsh to a tighter bend at the right, goes out of sight behind a stand of taller grass, and reaches the
sound as a thread of pale gold. Dark mud shows along its far banks, and on the near side the blades stand up in front of
the water. The cordgrass is fresh green, gold where the low sun rakes it and blue-green in the hollows. Low hazy islands
lie along the horizon, and between them a small shrimp boat works far out, its outriggers raised in a V.

Something alive. A wood stork, white with a black edge to its wing, a bare dark head and thick neck and a long heavy bill,
drooping only at its tip, stands on long dark legs in the shallows. It takes one slow step, waits, lowers its head and sweeps the bill
forward and back in the water, lifts it and steps back. While it feeds a ripple of wind crosses the grass from the left,
the bars of light on the creek creep a little, and the boat moves two pixels along and comes back.

The story, once a loop (48 frames at 200 ms), on the series' three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the stork standing, head up.

The face. The marsh is drawn again below row 31 under a wide plain sky, with a smaller boat that stays under row 28, so
nothing changes beside the clock. The art version raises the horizon to row 21 and lets the creek fill the panel.

How it is drawn: `ground` lays the creek as a flattened brush along a curve, sets its banks, and plants the grass in ranks
that grow taller toward us, with the sun's sweeps (`sun`) and a plainer patch behind the stork (`calm`) placed by hand.
The sky's ramp, `ga_golden_sky`, is the series' sky an hour before sunset, and the creek mirrors it.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'golden-isles-marsh'
FRAMES, SPEED = 48, 200
META = {"title": "Golden Isles", "category": "nature",
        "description": "A tidal creek curls through the green marsh of Georgia's Golden Isles at golden hour, a wood "
                       "stork stalking in the shallows and a shrimp boat far out. #georgia #marsh #pixelart"}
# the series' pair: a deep indigo clock and a deep plum date, on the pale evening sky
TEXT = ('#17103C', '#4A0A38')

pk.register_ramps({
    # the series' own (savannah_azaleas.py): distance
    'ga_haze': pk.make_ramp(['#586898', '#7A8AB0', '#A2AAC4', '#CCBECC', '#EFCEC4', '#FFE4CC']),
    # the series' sky an hour before sunset: periwinkle, lilac, rose, peach, pale gold; the creek mirrors it
    'ga_golden_sky': pk.make_ramp(['#4E62B4', '#7C92D6', '#AAA8DC', '#D8B4D0', '#F6BEB4', '#FFCE9E', '#FFEBC2']),
    # cordgrass at golden hour: blue-green shade, fresh green, gold tips
    'ga_golden_grass': pk.make_ramp(['#0E3446', '#145250', '#26764C', '#58A046', '#A8C850', '#F8E084']),
    # the creek's mud banks: plum-black, wet brown, a peach gleam
    'ga_golden_mud': pk.make_ramp(['#22182E', '#3E2A3A', '#62444A', '#94705F', '#D0A084']),
})


# ---- small helpers (the series')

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


# ---- the plan, for the art version and the face

PLAN = {
    True: dict(
        horizon=21, sound=24,
        # the creek's middle line: column, row, width; from off the panel near us to the sound
        creek=[(62, 77, 46), (44, 65, 34), (20, 57, 21), (8, 49.5, 15), (14, 43, 11.5), (34, 39.2, 10.5), (52, 36.4, 10),
               (55, 32.4, 7.6), (41, 30, 5.6), (27, 28.8, 4.6), (18, 27, 3.6), (22, 25.2, 3), (28, 24, 3)],
        hide=[(42, 30.6, 5.6, 2.6)], calm=[(32, 46.5, 12, 5, 5.7)], sun=[(6, 31, 16, 3, 1.6), (44, 33, 10, 2, 1.2), (56, 50, 13, 3.4, 2.4), (6, 60, 12, 5, 1.6)],
        rills=[[(55, 36.4, 4), (58, 39.6, 3), (62, 41.6, 3), (68, 42.6, 3)]],
        island=[(40, 23), (44, 19.6), (49, 18), (56, 17.4), (64, 16.6)],
        far=[(0, 19.4), (8, 19), (15, 20), (20, 21.4), (24, 22)],
        boat=(25, 22), stork=(24, 60), clouds=[(4, 8, 25, 3), (38, 5, 23, 2), (30, 13, 17, 1.6)]),
    False: dict(
        horizon=31, sound=33,
        creek=[(62, 77, 40), (44, 66, 32), (20, 59, 18), (8, 52.6, 12.5), (14, 46.8, 9), (34, 43.2, 8), (52, 41.4, 7.6),
               (55, 38.6, 6), (41, 37.2, 4.6), (27, 36.6, 3.8), (18, 35.5, 3), (22, 34.4, 2.6), (28, 33.4, 2.6)],
        hide=[(42, 37.8, 5.2, 1.9)], calm=[(32, 49, 12, 4.6, 5.7)], sun=[(6, 38, 17, 3, 3.0), (44, 39, 10, 1.6, 2.0), (56, 53.5, 14, 3.4, 3.2), (6, 61, 12, 4, 1.6)],
        rills=[[(55, 41.4, 4), (58, 44, 2.8), (62, 45.8, 2.8), (68, 46.6, 2.8)]],
        island=[(40, 33), (44, 31), (49, 30), (56, 29.6), (64, 29.4)],
        far=[(0, 30), (8, 29.6), (15, 30.4), (20, 31.4), (24, 32)],
        boat=(25, 32), stork=(24, 62), clouds=[]),
}


def sky_stops(art):
    if art:
        return [(0, ramp('ga_golden_sky', 2.2)), (6, ramp('ga_golden_sky', 4.0)), (12, ramp('ga_golden_sky', 6.2)), (17, ramp('ga_golden_sky', 7.8)),
                (21, ramp('ga_golden_sky', 9.2)), (63, ramp('ga_golden_sky', 9.2))]
    return [(0, ramp('ga_golden_sky', 2.3)), (10, ramp('ga_golden_sky', 3.6)), (20, ramp('ga_golden_sky', 5.7)), (27, ramp('ga_golden_sky', 7.8)),
            (31, ramp('ga_golden_sky', 9.2)), (63, ramp('ga_golden_sky', 9.2))]


def brush(pts, squash=0.5):
    """The ground a creek covers: an ellipse, flattened as seen from a little above, along its middle line."""
    on = np.zeros((N + 12, N), bool)
    Y, X = np.mgrid[0:N + 12, 0:N].astype(float)
    for x, y, w in spline(pts, 40):
        on |= np.hypot((X - x) / (w / 2), (Y - y) / max(0.8, w / 2 * squash)) <= 1
    return on


def near(P, y):
    """0 at the horizon, 1 at the panel's foot."""
    return np.clip((y - P['horizon']) / (63.0 - P['horizon']), 0, 1.15)


def ground(art):
    """The marsh once: what each pixel shows (0 sky, 1 grass, 2 mud, 3 water, 4 the sound), its tone, and how much the
    wind lifts it. The grass stands in ranks, each dark at its foot and gold at its tips, taller toward us; along the
    near side of the water the blades rise in front of it."""
    P = PLAN[art]
    H = N + 12
    wet = brush(P['creek'])
    for r in P['rills']:
        wet |= brush(r)
    Y, X = np.mgrid[0:H, 0:N].astype(float)
    for cx, cy, rx, ry in P['hide']:                                       # a stand of taller grass before the water
        wet &= np.hypot((X - cx) / rx, (Y - cy) / ry) > 1 - 0.3 * _hash(X, 3.0, 6)
    wet[:P['sound'] + 1] = False
    t = near(P, Y)
    tall = 1.5 + 5.0 * t ** 1.1                                            # how high a rank of grass stands, in rows
    depth = np.cumsum(1 / tall, axis=0)
    v = depth + 0.75 * vn(X, Y * 0.6, 6.5, 12) + 0.5 * _hash(X, np.floor(depth), 3)
    u = 1 - (v - np.floor(v))                                              # 0 at a rank's foot, 1 at its tips
    patch = vn(X + 1.2 * Y, Y * (3.6 - 1.9 * t), 15, 21) - 0.5             # broad sweeps of light and shade
    patch = patch * 0.75
    for cx, cy, rx, ry, more in P['sun']:                                  # where the low sun rakes the marsh
        q = np.hypot((X - cx) / rx, (Y - cy + 0.12 * (X - cx)) / ry)
        patch = patch + 0.17 * more * ease(1.6 - q)
    blade = 0.5 * _hash(X, np.floor(v), 8) + 0.5 * vn(X, 9 * np.floor(v), 1.7, 8) - 0.5                                 # each blade's own light
    tone = 3.8 + 6.4 * patch + (0.8 + 2.4 * t) * (u - 0.5) + (0.2 + 1.5 * t) * blade + 0.9 * (1 - t)
    tone = np.where((u > 0.7) & (blade > 0.1) & (patch > 0.02) & (t > 0.2), tone + 1.6, tone)
    for cx, cy, rx, ry, dark in P['calm']:                                 # plainer grass behind the stork
        w = ease(1.5 - np.hypot((X - cx) / rx, (Y - cy) / ry))
        tone = tone + (dark + 0.8 * (u - 0.5) + 0.5 * blade - tone) * w
    gain = 0.55 + 0.45 * u
    what = np.ones((H, N), int)
    what[:P['horizon']] = 0
    what[P['horizon']:P['sound'] + 1] = 4
    for y in range(P['sound'] + 1, H):
        tt = float(t[y, 0])
        for x in range(N):
            if wet[y, x]:
                what[y, x] = 3
                continue
            mud = 1 if tt < 0.42 else 2 if tt < 0.72 else 3
            low = next((j for j in range(1, mud + 1) if wet[min(H - 1, y + j), x]), 0)
            if low and not (mud > 1 and low == mud and blade[y, x] > 0.1):          # the cut bank; a few blades hang over
                what[y, x] = 2
                tone[y, x] = (4.6 if tt < 0.42 else 2.3 + 2.0 * (low == mud)) + 2.2 * (float(vn(x, y, 3.4, 4)) - 0.4)
    for y in range(P['sound'] + 2, H):                                     # blades on the near side stand before the water
        for x in range(N):
            if what[y, x] == 1 and wet[y - 1, x]:
                h = int(round(float(tall[y, x] - 1.6) * (0.15 + 0.75 * _hash(x, 5.0, 17))))
                for j in range(1, h + 1):
                    if wet[y - j, x]:
                        what[y - j, x], gain[y - j, x] = 1, 1.0
                        tone[y - j, x] = 3.8 + 3.0 * j / h + 1.6 * blade[y, x]
    return what[:N], tone[:N], gain[:N], wet[:N]


_G = {}


def land(art):
    if art not in _G:
        _G[art] = ground(art)
    return _G[art]


def wind(p, x, y):
    """One ripple of wind, left to right, once a loop."""
    u = (x + 0.5 * (63 - y) - 6.2 * (p - 9) + 26) / 26.0
    return np.where(np.abs(u) < 1, 0.5 + 0.5 * np.cos(np.pi * u), 0.0)


def far_shore(im, line, foot, step, seed):
    """A low hazy row of live oaks and palmettos: rounded unlike heads, lit from the right."""
    top = np.interp(XX, [q[0] for q in line], [q[1] for q in line])
    top = top - 1.5 * np.abs(np.sin(XX / 4.1 + 2 * vn(XX, 0 * XX, 9, seed))) ** 0.7
    on = (YY >= np.round(top)) & (YY <= foot) & (XX >= line[0][0]) & (XX <= line[-1][0])
    s = step + 1.8 * (YY <= np.round(top)) - 1.0 * vn(XX, YY * 1.5, 2.4, seed + 2)
    im[on] = colours('ga_haze', whole(s, 2))[on]


def clouds(im, P):
    """Long evening clouds: rose and lilac above, pale gold along the side the low sun lights from beneath."""
    for x0, y, w, d in P['clouds']:
        for x in range(x0, x0 + w):
            e = math.sin(math.pi * (x - x0 + 0.5) / w) ** 0.6
            top = y - int(round(e * d * (0.5 + 0.9 * float(vn(x, y, 6.5, 60)))))
            foot = y + (1 if 0.25 < (x - x0) / w < 0.7 else 0)
            for yy in range(top, foot + 1):
                dot(im, x, yy, ramp('ga_golden_sky', 9.4 if yy == foot else 8.2 if yy > top else 6.6), 0.85)


BOAT = ['o.....o...',
        '.o....o...',
        '.o...o....',
        '..o..o.ccc',
        '..o.o.cCkk',
        'b..oo.cCCC',
        'bbbbbbbbbb',
        '.dddddddd.']
# on the face it is smaller and farther, so that it can move without touching the clock's space
BOAT_FAR = ['o....o...',
            '.o..o.cc.',
            '..oo.cCk.',
            'bbbbbbbbb',
            '.ddddddd.']
PAINT = {'o': '#6E5C7C', 'c': '#FFF8E8', 'C': '#D8C8D4', 'k': '#5A5478', 'b': '#3C7288', 'd': '#2C2848'}


def put(im, rows, x0, foot, legend):
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                dot(im, x0 + i, foot - len(rows) + 1 + j, legend[ch])


def water(im, art, p):
    P = PLAN[art]
    what, tone, gain, wet = land(art)
    t = near(P, YY)
    s = 9.0 - 6.2 * ease((t - 0.02) / 0.92)                                # pale gold far off, rose, then evening blue
    creep = 1.3 * math.sin(2 * math.pi * p / BEATS)
    bars = vn(XX * 0.42 + creep, YY * 2.3, 2.6, 31)
    s = s + np.where((YY % 2 == 0) & (bars > 0.52), 1.5, 0) - np.where((YY % 2 == 1) & (bars < 0.46), 0.9 + 1.4 * (t < 0.5), 0)
    up = np.zeros((N, N))                                                # the far bank's dark mirror, under the mud
    for j in range(1, 4):
        sh = np.zeros((N, N), bool)
        sh[j:] = (what[:-j] == 2)
        up = np.maximum(up, np.where(sh, 1.0 - 0.28 * (j - 1), 0) * (j <= 1 + 1.6 * t) * (t > 0.2))
    col = colours('ga_golden_sky', whole(np.clip(s, 1.5, 10), 2))
    mirror = np.where((t < 0.5)[..., None], colours('ga_golden_sky', 0 * s + 2.2), colours('ga_golden_grass', 0 * s + 2.6))
    col = col + (mirror - col) * (0.55 * up)[..., None]
    on = what == 3
    im[on] = col[on]
    snd = what == 4
    im[snd] = colours('ga_golden_sky', whole(3.6 + 4.2 * ((YY % 2 == 0) & (vn(XX, YY * 9, 5, 5) > .5)), 2))[snd]


STORK = {
    'stand': ['........hhhh........',
              '.......hhkhhH.......',
              '......BhhhhhH.......',
              '....BBBBhhhhH.......',
              '..BBBBb..hhhhH......',
              '.BBBb.....nhhww.....',
              'BBbb......nwwwww....',
              'Bb.......nwwwwwwww..',
              '.........wwwwwwwwww.',
              '.........vwwwwwwwwKK',
              '..........vwwwwwKKKK',
              '...........vvvKKKK..',
              '.............l..l...',
              '.............l..l...',
              '............l...l...',
              '............l....l..',
              '............l....l..',
              '............l....l..'],
    'lift': ['........hhhh........',
             '.......hhkhhH.......',
             '......BhhhhhH.......',
             '....BBBBhhhhH.......',
             '..BBBBb..hhhhH......',
             '.BBBb.....nhhww.....',
             'BBbb......nwwwww....',
             'Bb.......nwwwwwwww..',
             '.........wwwwwwwwww.',
             '.........vwwwwwwwwKK',
             '..........vwwwwwKKKK',
             '...........vvvKKKK..',
             '...........ll...l...',
             '..........l.....l...',
             '..........l.....l...',
             '...........l.....l..',
             '.................l..',
             '.................l..'],
    'stride': ['....................',
               '........hhhh........',
               '.......hhkhhH.......',
               '......BhhhhhH.......',
               '....BBBBhhhhH.......',
               '..BBBBb..hhhhww.....',
               '.BBBb.....nwwwww....',
               'BBbb.....nwwwwwwww..',
               'Bb.......wwwwwwwwww.',
               '.........vwwwwwwwwKK',
               '..........vwwwwwKKKK',
               '...........vvvKKKK..',
               '.............l..l...',
               '............l....l..',
               '............l....l..',
               '...........l......l.',
               '...........l......l.',
               '...........l.......l'],
    'half': ['....................',
             '....................',
             '....................',
             '....................',
             '.......hhhh.........',
             '.....BhhkhhH.www....',
             '...BBBBhhhhhnwwww...',
             '..BBBb..hhhhwwwwwww.',
             '.BBb.......hwwwwwwww',
             'BB.......vwwwwwwwwKK',
             'B.........vwwwwwKKKK',
             '...........vvvKKKK..',
             '.............l..l...',
             '.............l..l...',
             '............l...l...',
             '............l....l..',
             '............l....l..',
             '............l....l..'],
    'low': ['....................',
            '....................',
            '....................',
            '....................',
            '...............www..',
            '............wwwwwww.',
            '..........nwwwwwwwww',
            '........HHnwwwwwwwKK',
            '.......HhhwwwwwwwKKK',
            '......Hhhh.vwwwKKKK.',
            '.....Hhhh...vvKKK...',
            '.....hkhH....l..l...',
            '.....BBB.....l..l...',
            '.....BBb.....l..l...',
            '.....BB.....l...l...',
            '.....Bb.....l....l..',
            '.....B......l....l..',
            '............l....l..'],
}
SWEEP = {'fore': ['....hkhH', '....BBB.', '...BBb..', '...BB...', '..BB....', '..B.....'],
         'back': ['.....hkhH', '......BBB', '......BBb', '.......BB', '.......Bb', '.......B.']}
for _name, _rows in SWEEP.items():                                         # the bill swept forward and back in the water
    STORK[_name] = (STORK['low'][:11] + [h + b[len(h):].translate(str.maketrans('BhkH', '....'))
                                         for h, b in zip(_rows, STORK['low'][11:17])] + STORK['low'][17:])
# pose of the loop: (drawing, columns from its place)
STALK = {4: ('lift', 0), 5: ('stride', -2), 6: ('stand', -3), 9: ('half', -3), 10: ('low', -3), 11: ('fore', -3),
         13: ('low', -3), 14: ('back', -3), 16: ('low', -3), 17: ('fore', -3), 19: ('low', -3), 20: ('half', -3),
         21: ('stand', -3), 24: ('stride', -2), 25: ('lift', 0), 26: ('stand', 0)}
BIRD = {'w': '#FFFDF2', 'v': '#C4BCD4', 'K': '#1C1630', 'h': '#3E3848', 'H': '#6A6070', 'k': '#14101C', 'n': '#8C8088',
        'B': '#8E7A70', 'b': '#66565A', 'l': '#33263A'}


def frame_at(p, art):
    P = PLAN[art]
    what, tone, gain, wet = land(art)
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
    clouds(im, P)
    water(im, art, p)
    far_shore(im, P['far'], P['horizon'], 5.0, 3)
    put(im, BOAT if art else BOAT_FAR, P['boat'][0] + sum(q <= p for q in (8, 14)) - sum(q <= p for q in (23, 29)), P['boat'][1], PAINT)
    far_shore(im, P['island'], P['sound'], 2.4, 8)
    g = what == 1
    im[g] = colours('ga_golden_grass', whole(np.clip(tone + 1.5 * gain * wind(p, XX, YY), 0.6, 9.6), 1))[g]
    m = what == 2
    im[m] = colours('ga_golden_mud', whole(tone))[m]
    stork(im, art, p, P['stork'])
    return im


def stork(im, art, p, at):
    """It stalks: a slow step, a pause, the bill swept through the water, and a step back."""
    name, dx = STALK[max(q for q in STALK if q <= p)] if p >= 4 else ('stand', 0)
    rows, x0, foot = STORK[name], at[0] + dx, at[1]
    if not art:
        rows = rows[:13] + rows[14:]                                       # a row less of leg, clear of the water behind
    last = rows[-1]
    for i, ch in enumerate(last):                                          # the water parts round each leg
        if ch == 'l':
            for d, c in ((-1, 9.4), (1, 9.4), (-2, 8)):
                dot(im, x0 + i + d, foot, ramp('ga_golden_sky', c), 0.8)
            dot(im, x0 + i, foot + 1, ramp('ga_golden_sky', 1.6), 0.6)
    put(im, rows, x0, foot, BIRD)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'creek')


if __name__ == '__main__':
    skies = {'evening': sky_stops(False)[:4]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
