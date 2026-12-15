"""vidalia-fields: Onion Country, one of the Georgia series.

The picture. A field of sweet onions in pale sandy soil near Vidalia, seen from low down, with the sun just off the left
side. A few plants stand large by us: each a pale golden bulb sitting half out of the sand, and above it a fan of
hollow blue-green leaves, some folded over. Behind them the beds run away as green stripes, three rows to a bed, to one
point left of the middle, and each row's shadow lies long and violet to its right. A line of dark pines closes the
field, with one plain tin-roofed packing shed under it. A sprinkler on a low post throws one long low arc of water to
the left: a short gold thread at the nozzle, then beads with gaps that widen along the way, and out of the second half
of the throw a soft veil of drops that falls to the ground.

Something alive. A killdeer, a small plover with a brown back, a white belly and two black bands across its breast,
stands a little way up the open furrow.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`), in 32 poses. The bird stands and
the beads run along the arc. The sprinkler turns a little toward us, and the falling water comes down the furrow behind
the bird, with a dark wet patch on the sand and a glint on the leaves under it; the bird runs a few steps, stops
upright, runs again and stops. The water waits a moment and swings back, and the bird trots back to its place and turns
round. Frame 0: the arc at its longest over the rows, the bird standing.

The water is a real throw seen in the field's own perspective (`arc`): the nozzle turns about its post, and the top of
the arc keeps to one row, so it is always wider than it is tall.

The face. The same field from a lower horizon: the water, the onions and the bird lie below row 28, the taller pines
stand in the right side column, and the clock and the date sit on open sky. Its nearer rows are whole stripes on open
sand, so that they read as rows at this size. The art version's field fills more of the panel.

Text: the series' pair on ga_sky 3.4 and lighter. The ga_* ramps are the opener's; ga_vidalia_sand, ga_vidalia_leaf and
ga_vidalia_bulb are this design's own.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'vidalia-fields'
FRAMES, SPEED = 48, 200
META = {"title": "Onion Country", "category": "nature",
        "description": "A sprinkler swings its long arc over rows of sweet onions near Vidalia in low sun, and a "
                       "killdeer runs ahead of the falling water. #georgia #vidalia #pixelart"}
# the series' pair: a deep indigo clock and a deep plum date
TEXT = ('#17103C', '#4A0A38')

pk.register_ramps({
    # the series' ramps, as the opener (savannah_azaleas.py) sets them
    'ga_sky': pk.make_ramp(['#38489A', '#5C7CC6', '#8CB2E4', '#C2C6E4', '#F4C2BE', '#FFD0A6', '#FFEBC6']),
    'ga_oak': pk.make_ramp(['#0E1C32', '#15323E', '#225040', '#42723E', '#869C48', '#DCCC7C']),
    'ga_stone': pk.make_ramp(['#3C3862', '#6A6892', '#A09EB6', '#D4CAC8', '#F6E8D8', '#FFFCF2']),
    'ga_wood': pk.make_ramp(['#1A1028', '#341F38', '#583842', '#885C54', '#C08E76', '#F2CCA6']),
    'ga_haze': pk.make_ramp(['#586898', '#7A8AB0', '#A2AAC4', '#CCBECC', '#EFCEC4', '#FFE4CC']),
    # this design's own: pale sandy soil, violet in shade; an onion's hollow blue-green leaves; its bulb
    'ga_vidalia_sand': pk.make_ramp(['#4E3E66', '#7C6484', '#B08C94', '#DCB698', '#F4D8B0', '#FFF0D0']),
    'ga_vidalia_leaf': pk.make_ramp(['#0C2440', '#12465A', '#22706C', '#4C9C7C', '#98CC90', '#EAF2B4']),
    'ga_vidalia_bulb': pk.make_ramp(['#5E3E60', '#A87A70', '#E0B478', '#F8DEA0', '#FFF6D4', '#FFFFF4']),
})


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
    x, y = int(math.floor(x + 0.5)), int(math.floor(y + 0.5))
    if 0 <= x < N and 0 <= y < N:
        im[y, x] += (arr(c) - im[y, x]) * a


# ---- the field, seen from low down. A place in it is (across, depth, height): depth 1 is at our feet, and at depth 1
# one unit is `scale` pixels, the eye EYE units above the ground.

EYE = 37.0
PLAN = {
    True: dict(vx=13, horizon=25, scale=1.0, shift=0, stand=(104.5, 2.55), reach=113, turn=(8, 30), peak=16.6,
               bird=(22, 56), first=1.0, big=1.04, far=2.5, row=7.0,
               pines=[(0, 19), (10, 17.6), (24, 17), (38, 15), (50, 12.6), (64, 11)], shed=(53, 25)),
    False: dict(vx=15, horizon=38, scale=0.703, shift=-12, stand=(148, 2.6), reach=172, turn=(5, 20), peak=30.6,
                bird=(13, 60), first=1.06, big=1.16, far=1.36, row=6.2,
                pines=[(0, 33), (12, 31.6), (28, 31), (46, 30), (54, 28), (59, 22), (64, 19)], shed=(53, 38)),
}
ROWS = [92 * k + r for k in range(-12, 20) for r in (44, 66, 88)]      # beds of three rows, a furrow between them
STEP = 0.36                           # from plant to plant along a row


def seen(P, across, depth, high=0.0):
    """Where a place in the field shows on the panel."""
    return P['vx'] + P['scale'] * across / depth, P['horizon'] + P['scale'] * (EYE - high) / depth


def sky_stops(art):
    if art:
        return [(0, ramp('ga_sky', 2.6)), (8, ramp('ga_sky', 4.0)), (14, ramp('ga_sky', 6.0)), (19, ramp('ga_sky', 7.6)),
                (24, ramp('ga_sky', 9.2)), (63, ramp('ga_sky', 9.2))]
    return [(0, ramp('ga_sky', 3.4)), (10, ramp('ga_sky', 4.6)), (20, ramp('ga_sky', 6.2)), (30, ramp('ga_sky', 8.2)),
            (37, ramp('ga_sky', 9.4)), (63, ramp('ga_sky', 9.4))]


def sunrise(im, P, art):
    """The low sun is just off the left side: its gold lies along the horizon there."""
    d = np.hypot((XX + 2) / 42, (YY - P['horizon'] + 4) / (15 if art else 11))
    a = (1.0 * ease(1 - d))[..., None]
    im += (arr('#FFF0C0') - im) * a


def pines(im, P):
    """A far line of pines: flat-topped ragged crowns of unlike heights, the sun on their left sides."""
    h = P['horizon']
    line = np.interp(XX[0], [q[0] for q in P['pines']], [q[1] for q in P['pines']])
    rnd = np.random.RandomState(8)
    under = line + 3.5 + 1.5 * vn(XX[0], 0 * XX[0], 3, 5)
    on = (YY >= np.round(under)) & (YY <= h)
    im[on] = colours('ga_oak', whole(1.6 + 1.2 * vn(XX, YY * 1.4, 2.4, 12)))[on]
    x = -1.0
    while x < N + 2:
        top = float(np.interp(x, range(N), line)) + 3.0 * (rnd.rand() - .5)
        for j, w in ((0, 1.2), (1, 2.2), (2.4, 2.8), (4, 2.2)):
            cx, w = x + 1.2 * (rnd.rand() - .5), w * (.8 + .4 * rnd.rand())
            m = (np.abs(XX - cx) <= w) & (np.abs(YY - top - j) <= .8) & (YY <= h)
            s = 2.6 + 1.7 * (XX < cx - w * .2) - .9 * (XX > cx + w * .5) + .5 * (YY < top + j)
            im[m] = colours('ga_oak', whole(s))[m]
        x += 3.2 + 2.2 * rnd.rand()
    line = np.round(line) + 2
    for y, x in np.argwhere((YY >= line) & (YY <= h) & (im.sum(2) > 380)):      # no specks of sky among the crowns
        im[y, x] = arr(ramp('ga_oak', 2))
    on = (YY >= line - 5) & (YY <= h) & (im.sum(2) < 380)
    im[on] += (arr(ramp('ga_haze', 1)) - im[on]) * .12


def rows_at(P, x, y):
    """How far across the field (x, y) lies from the nearest row, and its depth."""
    depth = P['scale'] * EYE / np.maximum(0.3, y - P['horizon'])
    across = (x - P['vx']) * depth / P['scale'] - P['shift']
    u = (across - 44 + 8) % 92 - 8                      # 0 on a bed's first row
    return np.where(u < 12, u, np.where(u < 34, u - 22, u - 44)), depth, across


def ground(im, P):
    """Pale sand, with each row's long shadow lying to its right; the far rows are plain stripes, lit on the left."""
    h = P['horizon']
    on = YY > h
    u, depth, across = rows_at(P, XX, YY)
    s = 7.0 + 1.6 * (vn(across * .5, 42 / depth, 5.0, 31) - 0.5)
    ragged = vn(0 * u, 34 / depth, 1.3, 33)
    edge = np.where(across < 44, 19 + 12 * (ragged - .5), 14)
    s = np.where((u > -2) & (u < edge), 4.2, s)
    im[on] = colours('ga_vidalia_sand', whole(s))[on]
    tone, open_, gap, n = np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N)), 0
    for dy in np.arange(.05, 1, .1):                    # the far rows: each lit on the left, the soil between them in
        for dx in (-.4, -.2, 0, .2, .4):                # shade, averaged over the pixel
            v, d, a = rows_at(P, XX + dx, YY - .5 + dy)
            furrow = v > 9.5
            open_ += furrow & (v < 33)
            gap += np.abs(v) > P['row']
            tone += np.where(furrow, 0, np.where(np.abs(v) > P['row'], 1.6, np.where(v < 1, 7.4, 4.2)))
            n += 1
    tone = np.where(open_ > .7 * n, 2.6, tone / np.maximum(1, n - open_))
    path = (across > 0) & (across < 38)                 # the furrow by us stays open to the trees
    far = on & (depth > P['far'] - .25) & ~path
    soil = (gap > .56 * n) & (open_ < .4 * n) & (depth < 4.2) & ~path & on
    around = sum(np.roll(np.roll(soil, i, 0), j, 1).astype(int) for i in (-1, 0, 1) for j in (-1, 0, 1))
    soil = soil & (around > 3)                          # no lone specks of it
    col = np.where(soil[..., None], colours('ga_vidalia_sand', whole((5.8 if P['scale'] < 1 else 4.6) + 0 * s)), colours('ga_vidalia_leaf', whole(tone)))
    if P['scale'] < 1:                                  # the face's nearer rows: whole stripes on open sand
        v, d, _ = rows_at(P, XX, YY)
        plain = (np.abs(v) > 6.6) & (v < 15.4)
        near = np.where(plain[..., None], colours('ga_vidalia_sand', whole(np.where(v > 0, 4.6, 6.6))),
                        colours('ga_vidalia_leaf', whole(np.where(v > 15, 2.8, np.where(v < 1.5, 6.2, 3.8)))))
        col = np.where((d < 2.9)[..., None], near, col)
    im[far] = col[far]
    if P['scale'] < 1:                                       # on the face the furrow melts into the green as it narrows
        for j, a in ((2, .75), (3, .45), (4, .2)):
            m = path & (YY == h + j)
            im[m] += (arr(ramp('ga_vidalia_leaf', 5)) - im[m]) * a
    im[on & (YY <= h + 1)] = arr(ramp('ga_vidalia_leaf', 4))
    for r in ROWS if P['scale'] == 1 else []:           # the nearer stripes: a speck of bulb at the foot of each plant
        d = P['far'] + .14
        while d < 2.9:
            x, y = seen(P, r + P['shift'], d)
            dot(im, x, y, ramp('ga_vidalia_bulb', 6.6 if d < 2 else 5.4))
            d *= 1.13


# each leaf of an onion: where its tip is (across, up), how far it bows, whether it is folded, its tone
LEAVES = [(-8.5, 9, -3, 0, 2.8), (9, 10, 3, 0, 2.4), (4.6, 15.5, 1.5, 0, 3.0), (-5.6, 14.5, -2, 0, 4.6),
          (10, 2.5, 5, 9.5, 4.0), (-10, 2.5, -5, 8.5, 5.4), (-0.6, 18, 0.6, 0, 6.0), (7.4, 12.5, 2, 0, 5.0)]


def onion(im, x, y, s, seed):
    """One onion: a pale bulb half out of the sand under a fan of hollow leaves, some folded over."""
    rnd = np.random.RandomState(seed)
    if s < 0.36:                                       # far off: a tuft over a speck of bulb
        tall = int(round(13 * s + 0.4 * rnd.rand()))
        half = 3.6 * s
        a, b = int(round(x - half)), int(round(x + half))
        for j in range(tall + 1):
            for i in range(a + (j == tall and b > a + 1), b + 1):
                dot(im, i, y - j, ramp('ga_vidalia_leaf', 6.4 if i == a else 3.4 + (j == tall)))
        if s > 0.18:
            dot(im, a + (b - a) // 2, y, ramp('ga_vidalia_bulb', 6.4))
        return
    wide, up = 4.8 * s, 6.6 * s
    neck = y - up
    flip = -1 if rnd.rand() < 0.4 else 1
    for k, (tx, ty, bow, fold, tone) in enumerate(LEAVES):
        if s < 0.6 and k in (0, 2, 7):
            continue
        tx, bow = flip * tx * (0.85 + 0.3 * rnd.rand()), flip * bow
        ty = ty * (0.88 + 0.24 * rnd.rand())
        pts = []
        for i in range(33):
            t = i / 32
            if fold:                                   # up to the fold, then down
                kx, ky = tx * 0.6, fold
                if t < 0.55:
                    q = t / 0.55
                    px, py = kx * q ** 1.3, ky * q
                else:
                    q = (t - 0.55) / 0.45
                    px, py = kx + (tx * 1.2 - kx) * q, ky + (ty - ky) * q ** 1.3
            else:
                px, py = tx * t + bow * math.sin(math.pi * t) * -0.5, ty * t
            pts.append((x + px * s, neck + 1 - py * s, t))
        for px, py, t in pts:
            w = (2.6 - 1.4 * t) * s
            for dx in np.arange(-w / 2, w / 2 + 0.01, 0.5):
                lit = 1.5 if dx < -w / 4 else -0.9 if dx > w / 4 and s > .5 else 0
                dot(im, px + dx, py, ramp('ga_vidalia_leaf', float(whole(min(9, tone + lit + 1.2 * t)))))
    # the bulb
    for j in range(int(round(up)) + 1):
        v = j / max(1, up)                             # 0 at the sand, 1 at the neck
        w = wide * (math.sqrt(max(0.0, 1 - (max(0, v - .3) / .78) ** 2)) if v > .3 else 1 - .12 * (.3 - v))
        if v > 0.8:
            w = max(w * .6, 1.0 * s)
        for i in range(int(math.ceil(x - w - .3)), int(math.floor(x + w + .3)) + 1):
            u = (i - x) / wide
            st = 7.6 - 3.4 * max(0, u + .1) + 1.0 * (u < -.1) - (1.6 if j == 0 else 0)
            dot(im, i, y - j, ramp('ga_vidalia_bulb', float(whole(min(9.6, max(2, st))))))


def field(im, P):
    """The onions, far to near."""
    todo = []
    for r in ROWS:
        for i in range(40):
            d = P['first'] + STEP * i + 0.12 * float(_hash(r, 1, 5)) * (i > 0)
            x, y = seen(P, r + P['shift'], d)
            if -14 < x < N + 14 and d < P['far']:
                todo.append((d, x, y, r, i))
    for d, x, y, r, i in sorted(todo, reverse=True):
        onion(im, x, y, P['scale'] * P['big'] / d ** 1.6, int(abs(r) * 7 + i * 13 + (r < 0)))


def shed(im, P):
    """One plain packing shed far off: a long tin roof over a low wall, one wide open bay."""
    x, foot = P['shed']
    for i in range(11):
        for j, (a, b, name, st) in enumerate(((2, 9, 'ga_stone', 8.4), (1, 10, 'ga_stone', 6.6), (1, 9, 'ga_wood', 5.2),
                                              (1, 9, 'ga_wood', 6.6), (1, 9, 'ga_wood', 6.0))):
            if a <= i <= b:
                if j > 1:
                    st = st + (1.4 if i == 1 else 0)
                    if j > 2 and 5 <= i <= 8:
                        st = .8
                dot(im, x + i, foot - 4 + j, ramp(name, st))


# ---- the sprinkler

HEAD = 21.0                           # the nozzle's height


def arc(P, swing):
    """Where the water is, from the nozzle (0) to the ground (1) in T steps, with the sprinkler turned by swing (0..1).
    However it is turned, its top stays at the row P['peak']: a long low throw."""
    X, Z = P['stand']
    a = math.radians(P['turn'][0] + (P['turn'][1] - P['turn'][0]) * swing)
    u = T ** 0.72
    across, depth = X - P['reach'] * math.cos(a) * u, Z - P['reach'] * math.sin(a) * u / 60
    lo, hi = 5.0, 90.0
    for _ in range(24):
        high = (lo + hi) / 2
        x, y = seen(P, across, depth, HEAD * (1 - T) + 4 * high * T * (1 - T))
        lo, hi = (high, hi) if y.min() > P['peak'] else (lo, high)
    return x, y


T = np.linspace(0, 1, 401)


def water(im, P, p, swing, leaf, sand):
    """The sprinkler's throw: a short gold thread that breaks into beads, the gaps between them widening along the way,
    and out of its second half a soft veil of drops that falls to the ground. Under it the sand is wet and dark and the
    leaves shine. leaf, sand: where the ground shows each."""
    S = P['scale'] ** .5
    x, y = arc(P, swing)
    x1, y1 = x[-1], y[-1]
    # what it does to the ground
    wet = ease(1.5 - 1.5 * np.hypot((XX - x1 - 1.5) / (8.0 * S), (YY - y1 - .5) / (3.4 * S)))
    for where, colour, much in ((sand, '#5C4260', .72), (leaf, '#E4F2B0', .42)):
        im += (arr(colour) - im) * (much * wet * where)[..., None]
    # the veil: it thickens along the second half of the throw, and reaches the ground over the last few columns
    top = np.interp(XX, x[::-1], y[::-1], left=y1 - 5 * S)
    t = np.interp(XX, x[::-1], T[::-1], left=1.0)
    grow = np.clip((t - .42) / .58, 0, 1)
    deep = np.maximum(1, (y1 + 1.5 - top) * grow ** .8)
    fall = (YY - top) / deep
    edge = np.clip(1 - (x1 - XX) / (4.0 * S), 0, 1)
    mist = ease(grow * 2.0) * ease(edge) * np.clip((YY - top + 1) / 2, 0, 1) * np.clip((1.12 - fall) / .5, 0, 1)
    streak = .55 + .45 * vn(XX + .3 * YY, YY * .12, 1.5, 71)
    im += (arr('#F6F1E6') - im) * (.60 * mist * streak)[..., None]
    col = np.floor(XX + .25 * (YY - top))              # single drops falling through it
    drop = ((YY - 2 * p + np.floor(16 * _hash(col, 3.0, 5))) % 16 < 2) & (_hash(col, 9.0, 6) < .75)
    im += (arr('#FFFBEA') - im) * (.8 * drop * (mist > .22))[..., None]
    # the thread, then the beads
    for i in range(0, 401):
        if T[i] <= .14:
            dot(im, x[i], y[i], '#FFD884' if T[i] < .09 else '#FFE6A8')
    for k in range(BEADS + 1):
        u = (k + (p * 8 / BEATS) % 1) / BEADS
        b = .14 + .86 * u ** 1.2
        if u > 1 or b > .985:
            continue
        i = int(b * 400)
        px, py = x[i], y[i]
        dot(im, px, py, '#FFFDF0' if b > .4 else '#FFF0C0')
        if b < .3 or k % 2:                            # nearer the nozzle the beads are still short dashes
            q = min(400, i + 6)
            while q < 400 and round(x[q]) == round(px) and round(y[q]) == round(py):
                q += 1
            dot(im, x[q], y[q], '#FFE6A8', .8 if b < .42 else .5)


BEADS = 11                            # on their way at once


NOZZLE = ['nn....',
          '.nNR..',
          '..NRR.',
          '...Rr.',
          '...Rr.',
          '...Rr.',
          '...Rr.',
          '...Rr.',
          '...Rr.']
IRON = {'n': '#F4C878', 'N': '#A8744C', 'R': '#C8C2CC', 'r': '#4A3E62'}


def stand(im, P):
    X, Z = P['stand']
    x, y = seen(P, X, Z)
    hx, hy = seen(P, X, Z, HEAD)
    rows = NOZZLE[:max(4, int(round(y - hy)) + 1)]
    put(im, rows, int(round(hx)), int(round(hy)) + len(rows) - 1, False, IRON)


def swing_at(p):
    return float(ease((p - 4) / 10.0) - ease((p - 18) / 10.0))


BIRD = {
    'stand': ['......BBB..',
              '......BkwKK',
              '....BBwww..',
              '..BBBBKKK..',
              'BBBBBBwww..',
              'bbBBBBKKK..',
              '...vwwww...',
              '....l.l....',
              '....l.l....',
              '....l..l...'],
    'reach': ['.......BBB..',
              '.......BkwKK',
              '....BBBwww..',
              '.BBBBBBKKK..',
              'BBBBBBBwww..',
              'bb.wwwwKKK..',
              '....l.l.....',
              '...l...l....',
              '..l.....l...'],
    'gather': ['.......BBB..',
               '.......BkwKK',
               '....BBBwww..',
               '.BBBBBBKKK..',
               'BBBBBBBwww..',
               'bb.wwwwKKK..',
               '.....l.l....',
               '.....ll.....',
               '....l.l.....'],
}
COAT = {'B': '#8A5A40', 'b': '#543446', 'w': '#FFFAEC', 'v': '#B8A4B8', 'K': '#150E20', 'k': '#150E20', 'l': '#94604E'}


def put(im, rows, x0, foot, flip=False, legend=None):
    """Lay a drawing with its lowest row at `foot`."""
    legend = legend or COAT
    for j, row in enumerate(rows):
        for i, ch in enumerate(row[::-1] if flip else row):
            if ch in legend:
                dot(im, x0 + i, foot - len(rows) + 1 + j, legend[ch])


# from pose 6 on: (drawing, columns from its place, facing left)
RUN = {6: ('gather', 2, 0), 7: ('reach', 5, 0), 8: ('gather', 8, 0), 9: ('stand', 8, 0), 12: ('reach', 11, 0),
       13: ('gather', 14, 0), 14: ('stand', 14, 0), 22: ('stand', 14, 1), 23: ('gather', 12, 1), 24: ('reach', 9, 1),
       25: ('gather', 6, 1), 26: ('reach', 3, 1), 27: ('gather', 0, 1), 28: ('stand', 0, 1), 30: ('stand', 0, 0)}


def killdeer(im, P, p):
    name, dx, left = RUN[max(q for q in RUN if q <= p)] if p >= 6 else ('stand', 0, 0)
    x, foot = P['bird'][0] + dx * 5 // 14, P['bird'][1]
    for i in range(5, 13):                              # its long shadow on the sand, away from the sun
        dot(im, x + i, foot, ramp('ga_vidalia_sand', 3.4), 1.0 if i < 10 else .6)
    put(im, BIRD[name], x, foot, bool(left))


_STILL = {}


def still(art):
    """What never changes, and where its leaves and its sand lie."""
    if art not in _STILL:
        P = PLAN[art]
        im = np.zeros((N, N, 3))
        for y in range(N):
            im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
        sunrise(im, P, art)
        ground(im, P)
        pines(im, P)
        shed(im, P)
        field(im, P)
        stand(im, P)
        low = YY > P['horizon'] + 1
        leaf = low & (im[..., 1] > im[..., 0] + 8)
        _STILL[art] = im, leaf, low & ~leaf & (im[..., 2] < 200) & (im[..., 0] < 250)
    return _STILL[art]


def frame_at(p, art):
    P = PLAN[art]
    im, leaf, sand = still(art)
    im = im.copy()
    water(im, P, p, swing_at(p), leaf, sand)
    killdeer(im, P, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'field')


if __name__ == '__main__':
    skies = {'low sun': sky_stops(False)[:4]}
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
