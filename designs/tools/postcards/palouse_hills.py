"""palouse-hills: Palouse Hills, for the Washington series.

The picture. Evening in the Palouse, seen from a high butte: swell behind swell of smooth wheat hills, like a sea of green
velvet. The sun is low on the left, so each spur is gold-green on that side and cool blue-green on the other. Planting
lines curve round the near spurs, and two bare strips of rose-brown soil follow them. One lone red barn with a pale roof
stands on a swell a third of the way in and throws a long shadow down the slope. Far off a small yellow crop duster
works the fields. The last hills fade into lilac haze under a pale gold sky with a little evening cloud.

The story, once a loop (48 frames at 200 ms, 32 poses on the shared three-frame beat): the plane comes up from behind a
ridge on the right, lays a thin pale trail along the shaded slope, banks into a turn toward us, levels out and sinks
behind the next ridge; later it comes up again where it began. The trail settles, widens and fades. Meanwhile one soft
ripple of wind runs over the wheat and one cloud's shadow, wider than any one swell, slides across the hills.
Frame 0: the plane is half-way along its run; the hills are quiet while it is gone.

The face. The same hills, lower and a little flatter, with their crest below row 27. The sky behind the text is pale blue
to peach, far lighter than the series' dark pair needs, and cloud keeps to the corners. Nothing at x 10-54 above row 28
moves.

How it is made. `SWELLS` is the land: each swell has a crest line and spurs that run down toward us, and `LIGHT` gives the
tone from one spur across the hollow to the next. Tones stay in ramp steps, so wind (`wind`) and shade (`cloud_shade`,
`barn_shade`) move along the wheat's own ramp and never turn grey. The plane is three poses of one rigid shape (`PLANE`),
hidden by whatever swell stands in front of it.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'palouse-hills'
FRAMES, SPEED = 48, 200
META = {"title": "Palouse Hills", "category": "nature",
        "description": "Evening light rolls over the green wheat hills of the Palouse, past a lone red barn, while a crop "
                       "duster turns far off. #washington #palouse #pixelart"}
TEXT = ('#0A2440', '#520832')
TEXT_MIN_LUMA = 0.275                 # the lowest relative luminance allowed behind the text

pk.register_ramps({
    # pale evening sky, every step safe behind the text: soft blue (0-3), cream (5-6), peach gold (8-10)
    'wa_palouse_sky': pk.make_ramp(['#7FA3D2', '#A3BEDD', '#CBD3DC', '#EFDFC8', '#FCDDA4', '#FFCF84']),
    # wheat in evening light: blue-green shade (0-3), fresh green (4-6), gold-green (7-8), pale gold (9-10)
    'wa_palouse_wheat': pk.make_ramp(['#123350', '#17505C', '#24745A', '#4F9C4A', '#A0C648', '#EBE272', '#FFF3B0']),
    # bare soil: plum shade (0-3), rose-brown (4-6), warm tan (7-10)
    'wa_palouse_soil': pk.make_ramp(['#38264C', '#5C3C5C', '#8A5660', '#B97B68', '#E2AC82', '#FBDCAC']),
    # the series' barn red and rain cloud, as in skagit_tulips.py
    'wa_barn': pk.make_ramp(['#32102A', '#5E1A2C', '#8E2A30', '#B84238', '#DE7450', '#FFC094']),
    # sun-bleached roof: lilac shade to warm cream
    'wa_palouse_roof': pk.make_ramp(['#5A5A80', '#8C8CA6', '#C4BCBC', '#EEDFC6', '#FFF6DC']),
    'wa_cloud': pk.make_ramp(['#3A3868', '#5C5C94', '#8486BA', '#AEB0D8', '#D6D2E6', '#F8EADC', '#FFF8E8']),
})
WHEAT, SOIL = 'wa_palouse_wheat', 'wa_palouse_soil'


def ramp(name, step):
    return pk.shade(name, step)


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
    return np.round(np.asarray(step) * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)



def curve(pts, x):
    """A smooth line through (x, row) points."""
    xs, ys = np.array([q[0] for q in pts], float), np.array([q[1] for q in pts], float)
    x = np.clip(np.asarray(x, float), xs[0], xs[-1])
    i = np.clip(np.searchsorted(xs, x, side='right') - 1, 0, len(xs) - 2)
    h = xs[i + 1] - xs[i]
    t = (x - xs[i]) / h
    m = np.gradient(ys, xs)
    return ((2 * t ** 3 - 3 * t ** 2 + 1) * ys[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i]
            + (3 * t ** 2 - 2 * t ** 3) * ys[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1])


def cloud(im, puffs, seed=0):
    """Evening cloud: puffs (x, y, radius, brighter by), back to front, flattened rounds that overlap into one mass, lilac
    underneath and cream on the side of the sun."""
    for i, (cx, cy, r, more) in enumerate(puffs):
        ux, uy = (XX - cx) / r, (YY - cy) / (.5 * r)
        d = np.hypot(ux, uy) + .22 * (vn(XX, YY, 2.6, seed + i) - .5)
        toward = -.8 * ux - .6 * uy
        s = 5.4 + more + 1.8 * toward * d + 1.6 * ease((d - .7) / .2) * (toward > .4)
        on = d < 1
        im[on] = colours('wa_cloud', whole(np.clip(s, 4, 9)))[on]


# ---- the swells, far to near, on the art version's rows
# top: the crest; spurs: rounded ridges that run down from it toward us, each (how tall, [(column, row) ...]), left to
# right; tone: this field's own steps; rows: planting lines every so many rows (0: none); soil: (from, to, left, right),
# a bare strip between two planting lines; haze: how far it has faded into the evening air

SWELLS = [
    dict(top=[(0, 14), (12, 13), (24, 14.4), (38, 12.6), (50, 11.6), (64, 13.4)],
         spurs=[(.5, [(14, 12), (10, 20)]), (.5, [(48, 11), (42, 20)])],
         tone=0, rows=0, haze=.68),
    dict(top=[(0, 15.2), (9, 16.6), (22, 15.4), (34, 17), (47, 15.6), (64, 17)],
         spurs=[(.6, [(4, 15), (-2, 23)]), (.7, [(25, 15), (18, 23)]), (.6, [(51, 15), (45, 23)])],
         tone=.6, rows=0, haze=.46),
    dict(top=[(0, 19.4), (10, 18), (21, 19.4), (33, 20.6), (46, 18.6), (56, 17.8), (64, 18.8)],
         spurs=[(.9, [(12, 17), (3, 27)]), (.7, [(30, 19), (25, 28)]), (1, [(57, 17), (46, 28)])],
         tone=.2, rows=0, haze=.3),
    dict(top=[(0, 22), (8, 23.6), (20, 24), (32, 22), (41, 21.4), (52, 23.6), (64, 26)],
         spurs=[(.8, [(2, 21), (-8, 34)]), (1, [(41, 21), (33, 27), (21, 35)]), (.8, [(68, 25), (58, 36)])],
         tone=-.6, rows=0, haze=.17),
    dict(top=[(0, 25.4), (9, 26), (20, 29), (31, 32), (43, 32), (54, 29), (64, 27)],
         spurs=[(1, [(8, 25), (3, 33), (-8, 42)]), (1, [(60, 27), (52, 33), (36, 42)])],
         tone=0, rows=0, haze=.07, soil=(4.4, 7.0, 46, 64)),
    dict(top=[(0, 35), (9, 34.4), (20, 36), (32, 39.6), (44, 42.6), (64, 46)],
         spurs=[(1, [(33, 38), (25, 45), (7, 57)]), (.8, [(51, 42), (46, 48), (35, 58)]), (1, [(80, 48), (60, 60)])],
         tone=.5, rows=4.2, haze=0),
    dict(top=[(0, 60), (10, 57), (22, 51), (33, 45), (43, 41), (53, 39.4), (64, 40.6)],
         spurs=[(.8, [(8, 56), (-6, 70)]), (1, [(52, 39), (44, 47), (34, 55), (27, 66)]), (1, [(74, 42), (66, 54), (60, 66)])],
         tone=.3, rows=4.8, haze=0, soil=(8.4, 12.6, 0, 64)),
    dict(top=[(0, 51.4), (7, 52.6), (13, 56), (18, 61), (23, 68)], spurs=[(.9, [(9, 52), (7, 60), (2, 70)])],
         tone=.9, rows=4.8, haze=0),
]
PLAN = {
    True: dict(rows=(0, 1), sky=[(0, 2.2), (5, 4.4), (10, 6.8), (14, 8.2)],
          clouds=[(51, 4, 6, 0), (57, 3, 8, .4), (64, 5, 7, .8), (44, 5, 4, .2), (5, 2, 7, .4), (-2, 3, 6, .6)], barn=(9, 38)),
    False: dict(rows=(18.5, .8), sky=[(0, 2.2), (12, 4.2), (22, 6.2), (29, 8.2)],
          clouds=[(58, 1, 5, 0), (63, 3, 8, .3), (2, 1, 6, .3), (-2, 3, 7, .6)], barn=(12, 49)),
}
# the light across one hollow and up the next spur, 0 just past a spur's ridge, 1 at the next ridge
LIGHT = [(0, 6.2), (.07, 4.6), (.16, 2.9), (.30, 1.7), (.42, 1.9), (.53, 3.2), (.66, 5.2), (.80, 6.8), (.92, 7.6), (1, 6.2)]


def land(art):
    """The hills: for each pixel its swell (-1: sky), material, step and haze."""
    at0, per = PLAN[art]['rows']
    Y = (YY - at0) / per
    out = dict(rank=np.full((N, N), -1), soil=np.zeros((N, N), bool), step=np.zeros((N, N)), haze=np.zeros((N, N)))
    for i, w in enumerate(SWELLS):
        top = curve(w['top'], XX)
        on = np.round(YY) >= np.round(top * per + at0)
        down = np.maximum(0, Y - top)
        ridge = [np.interp(Y, [q[1] for q in pts], [q[0] for q in pts]) for _, pts in w['spurs']]
        # bend each ridge softly instead of in straight lengths
        ridge = [curve([(q[1], q[0]) for q in pts], Y) if len(pts) > 2 else r for (_, pts), r in zip(w['spurs'], ridge)]
        ridge = [ridge[0] - 44] + ridge + [ridge[-1] + 44]
        tall = [w['spurs'][0][0]] + [t for t, _ in w['spurs']] + [w['spurs'][-1][0]]
        step, bulge = np.full((N, N), 4.4), np.zeros((N, N))
        for a, b, ta, tb in zip(ridge, ridge[1:], tall, tall[1:]):
            here = (XX >= a) & (XX < b)
            u = np.clip((XX - a) / np.maximum(1, b - a), 0, 1)
            t = ta + (tb - ta) * u
            s = 4.4 + (np.interp(u, [q[0] for q in LIGHT], [q[1] for q in LIGHT]) - 4.4) * t
            step = np.where(here, s, step)
            bulge = np.where(here, (np.cos(2 * np.pi * u) - 1) * t, bulge)
        step = step + w['tone'] + .9 * np.exp(-down / 1.3) - 1.5 * ease((down - 5) / 14)
        line = down - .5 * bulge                      # the planting runs round each spur
        if w['rows']:
            band = np.floor(line / w['rows'])
            first = np.zeros((N, N), bool)
            first[1:] = band[1:] != band[:-1]          # one clean pixel where a new drill row begins
            steep = np.abs(np.gradient(line, axis=1)) > 2.2
            step = step - 1.2 * (first & (down > 2.5) & ~steep)
        soil = np.zeros((N, N), bool)
        if 'soil' in w:
            a, b, l_, r_ = w['soil']
            soil = (line >= a) & (line < b) & (XX >= l_) & (XX <= r_)
        for k, v in (('rank', i), ('soil', soil), ('step', step), ('haze', w['haze'])):
            out[k] = np.where(on, v, out[k])
    return out


_STILL = {}


def still(art):
    if art not in _STILL:
        _STILL[art] = land(art)
    return _STILL[art]


# ---- the barn: weathered red boards, a long pale roof that runs lower on the far side, one dark door

BARN = {
    True: ['....PPPPPPPPP..',
           '...lrPPPPPPPPP.',
           '..lrrrPPPPPPPPP',
           '.lrrrrrQQQQQQQQ',
           '.rrrrrrrvvvvvvv',
           '.rrDDrrrsssssss',
           '.rrDDrrrsssssss',
           '.rrDDrrrsssssss',
           '.rrDDrrrsssssss'],
    False: ['...PPPPPPPP.',
            '..lrPPPPPPPP',
            '.lrrrQQQQQQQ',
            '.rrrrrvvvvvv',
            '.rDDrrssssss',
            '.rDDrrssssss',
            '.rDDrrssssss'],
}
PAINT = {'P': ('wa_palouse_roof', 8.2), 'Q': ('wa_palouse_roof', 5.6), 'l': ('wa_palouse_roof', 6.6), 'r': ('wa_barn', 7.2),
         'v': ('wa_barn', 2.4),
         's': ('wa_barn', 4.2), 'D': ('wa_barn', 0.6)}


def barn(im, art):
    x0, foot = PLAN[art]['barn']
    rows = BARN[art]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in PAINT:
                name, step = PAINT[ch]
                im[foot - len(rows) + 1 + j, x0 + i] = colours(name, np.array(step - .7 * (ch in 'rs' and i % 3 == 2)))


def barn_shade(art):
    """The barn's long shadow, away from the sun and down the slope: the lightest step left in it, 10 elsewhere."""
    x0, foot = PLAN[art]['barn']
    w = len(BARN[art][0])
    long = 22 if art else 17
    out = np.full((N, N), 10.0)
    for x in range(x0 + w - 1, x0 + w + long):
        u = (x - x0 - w + 1) / long
        a = foot - 2 + (6.5 if art else 5) * u
        b = foot + (2.6 if art else 2) + (5 if art else 4) * u
        for y in range(N):
            if a <= y <= b:
                out[y, x] = 1.6 + 1.4 * u
    for x in range(x0 + 1, x0 + w):
        out[foot + 1, x] = 3
    return np.where(still(art)['rank'] == 5, out, 10)


# ---- the crop duster

# One rigid little aeroplane: a straight fuselage nine pixels long, an upright fin, one long wing. The poses were sampled
# from a small solid (wing, fuselage, tailplane, fin) turned a little toward us, then cleaned by hand.
PLANE = {
    'level': ['........y',
              '.yy.b...y',
              'gyyyyyyyy',
              '...wyyy..',
              '.....wyyy'],
    'bank25': ['.y.......',
               '.yy.....y',
               '..yyb...y',
               'gyyyyyyyy',
               '...wyyw..',
               '.....yy..',
               '......yy.'],
    'bank50': ['.y.......',
               '.yy......',
               '..y.....y',
               '..yyb...y',
               'gyyyyyyyy',
               '...wyw...',
               '....yy...',
               '.....y...',
               '.....yy..'],
}
COAT = {'y': '#FFD84E', 'w': '#CF9030', 'b': '#6C8CB8', 'g': '#8B8D9E'}
# its flight on the art version's rows: pose, (column, row) of its middle, drawing, the swell that can hide it
FLIGHT = [(0, 63, 35, 'level', 4), (3, 59, 27, 'level', 4), (6, 53.5, 23.6, 'level', 4), (14, 40.5, 22.4, 'bank25', 4),
          (16, 37, 22.8, 'bank50', 4), (18, 34.4, 25.6, 'bank25', 4), (19, 33, 28, 'level', 4), (20, 31.6, 30.6, 'level', 4),
          (21, 30, 40, 'level', 4), (31, 30, 40, 'level', 4)]
START = 12                            # poses into its flight at frame 0
SPRAY = (6, 14)                       # the poses between which it lays its trail


def flight(p):
    """Where the plane is at pose p of its flight: (column, row, drawing, the swell in front of it)."""
    i = max(j for j, f in enumerate(FLIGHT) if f[0] <= p)
    a = FLIGHT[i]
    b = FLIGHT[min(i + 1, len(FLIGHT) - 1)]
    u = (p - a[0]) / max(1, b[0] - a[0])
    return a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u, a[3], a[4]


def trail(art, p):
    """The spray: 0..1 per pixel. Each puff stays where it was let go, sinks, widens and fades."""
    at0, per = PLAN[art]['rows']
    out = np.zeros((N, N))
    for q4 in range(SPRAY[0] * 4, SPRAY[1] * 4 + 1):
        q = q4 / 4
        age = p - q
        if age < 0 or age > 17:
            continue
        x, y, _, _ = flight(q)
        y = y * per + at0 + .5 + .2 * age
        wide = .55 + .075 * age
        a = .8 * (1 - age / 17) ** 1.2
        d = np.abs(YY - y) / wide
        col = np.abs(XX - (x + 4)) < 1.1
        out = np.maximum(out, np.where(col, a * np.clip(1.5 - d, 0, 1), 0))
    return out * (still(art)['rank'] < 4)


def plane(im, art, p):
    x, y, name, hide = flight(p)
    at0, per = PLAN[art]['rows']
    rows = PLANE[name]
    x0, y0 = int(round(x)) - len(rows[0]) // 2, int(round(y * per + at0)) - len(rows) // 2
    rank = still(art)['rank']
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            px, py = x0 + i, y0 + j
            if ch in COAT and 0 <= px < N and 0 <= py < N and rank[py, px] < hide:
                im[py, px] = arr(COAT[ch])


# ---- wind and cloud shadow

def wind(p):
    """A soft ripple over the wheat, in ramp steps: one long band, bent by the land, once a loop."""
    lap = 112.0
    d = XX + .6 * YY + 13 * vn(XX, YY, 15, 12) - 34 - lap * p / BEATS
    d = (d + lap / 2) % lap - lap / 2
    return 1.1 * np.where(np.abs(d) < 17, .5 + .5 * np.cos(np.pi * d / 17), 0)


def cloud_shade(p, step):
    """A cloud's shadow sliding over the hills once a loop, in ramp steps: wider than any one swell, with a soft ragged
    edge. It takes two steps from sunlit wheat and less from shade, so the land's own light shows through."""
    lap = 132.0
    c = 96 + lap * p / BEATS
    ex = (XX - c + .9 * (YY - 28) + lap / 2) % lap - lap / 2
    d = np.hypot(ex / 33, (YY - 27) / 17) + .5 * (vn(ex, YY, 8, 21) - .5) + .24 * (vn(ex, YY, 3.4, 22) - .5)
    return -2.0 * ease((1.05 - d) / .6) * np.clip(step / 5.5, .12, 1)


def frame_at(p, art):
    P, G = PLAN[art], still(art)
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    im = colours('wa_palouse_sky', whole(s, 3))
    cloud(im, P['clouds'], 4)
    ground = G['rank'] >= 0
    green = ground & ~G['soil']
    step = np.minimum(whole(G['step']), barn_shade(art))
    step = step + cloud_shade(p, np.maximum(0, step)) + np.where(G['soil'], 0, wind(p))
    for name, on in ((WHEAT, green), (SOIL, ground & G['soil'])):
        im[on] = colours(name, whole(np.clip(step, 0, 10), 2))[on]
    haze = G['haze'] * ground
    im = im * (1 - haze[..., None]) + arr('#C3BFD0') * haze[..., None]
    barn(im, art)
    q = (p + START) % BEATS
    a = trail(art, q)
    a = np.round(np.where(a < .22, 0, a) * 10)[..., None] / 10
    im = im * (1 - a) + arr('#F6EFDC') * a
    plane(im, art, q)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'hills')


if __name__ == '__main__':
    behind = np.array([frame_at(p, False)[4:25, 17:46] for p in (0, BEATS // 2)]) / 255
    linear = np.where(behind <= .04045, behind / 12.92, ((behind + .055) / 1.055) ** 2.4)
    assert (linear @ np.array([.2126, .7152, .0722])).min() >= TEXT_MIN_LUMA
    skies = {'evening': [(y, ramp('wa_palouse_sky', v)) for y, v in PLAN[False]['sky']]}
    keep = {hexc(c) for c in frame_at(0, False)[0:28, 32]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
