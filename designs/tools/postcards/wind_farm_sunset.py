"""wind-farm-sunset: Wind Country, from the Texas series.

The picture. The sun goes down behind a long West Texas mesa. A row of tall, slim white turbines stands along its top:
one near us, large, its three blades catching the last light; the others smaller and hazier as the row runs away to the
left, and a few more far off on the right. Below the mesa's red rim lie ploughed red fields. A small tractor works its
way along them toward the sun, pulling a harrow, and the dust behind it hangs gold in the low light.

The turbines. Each rotor is three tapering blades 120 degrees apart, drawn by coverage at a fraction of a pixel, so that
it turns smoothly and its edges stay soft. It is seen a little from the side: the rotor's circle is narrowed and its near
side drops, and the hub stands in front of the tower by the length of the nacelle, so the blades never line up with the
tower as an upright cross, and no two turbines share an angle.

The story, once a loop (48 frames at 200 ms). The near rotor makes a third of a turn and the others two thirds, at an
even speed, so each ends in the pose it began in. The sunset deepens to ember and eases back once; the red lamps on the
nacelles swell and fade twice. The tractor moves a pixel a frame; as it leaves on the left, the next comes in on the
right, TRACK pixels behind it, and takes its place. Rotors and tractor move on every frame, because a pause in each three
would make the turning limp; the light changes on the series' three-frame beat.

The face. The same scene, lower and smaller: all the turbines stand below row 28, and nothing above it at x 10-54 moves.
The art version comes closer, with two drifts of evening cloud.

The ramps `tx_*` and the small helpers are the opener's (bluebonnets_hill_country.py).
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'wind-farm-sunset'
FRAMES, SPEED = 48, 200
META = {"title": "Wind Country", "category": "nature",
        "description": "Tall white wind turbines turn slowly on a West Texas mesa as the sun goes down, and a tractor "
                       "raises gold dust in the red ploughed fields below. #texas #sunset #pixelart"}
TEXT = ('#FFF6E0', '#FFD080')

pk.register_ramps({
    'tx_sky': pk.make_ramp(['#1A1650', '#2C2880', '#4C3C9E', '#8A529E', '#D6748C', '#F9A070', '#FFD07E', '#FFEDBA']),
    'tx_grass': pk.make_ramp(['#33243C', '#684638', '#A4743A', '#DCA646', '#F8D274', '#FFF2B8']),
    'tx_canyon': pk.make_ramp(['#2C133A', '#62203E', '#A23A3A', '#D8603E', '#F59A64', '#FFD6A6']),
    # this design's own: white steel at sundown, violet in shade to warm white
    'tx_wind_steel': pk.make_ramp(['#3E3670', '#6E5E9A', '#A68CB4', '#DCBCC4', '#FBE6DA', '#FFFAF0']),
})


# ---- helpers (the opener's)

def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1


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
    return np.round(step * per) / per


YY, XX = np.mgrid[0:N, 0:N].astype(float)


# ---- the plan, for the art version and the face

TRACK = 48          # from one tractor to the next: a pixel a frame closes the loop
PLAN = {
    True: dict(
        sky=[(0, 0.5), (9, 1.6), (17, 3.0), (24, 4.6), (30, 6.6), (37, 9.0)],
        horizon=37, vanish=-4, sun=(33, 35.5, 4.6),
        near=(45, 42, 25.0, 15.4),                       # foot x and row, height, rotor's radius
        row=[(0.50, 35), (0.27, 78), (0.15, 14)], far=[(55.5, 0.25, 52), (61.5, 0.17, 96)], turn=-32,
        rim=43.4, foot=51.5, tractor=(17, 56), track=58, furrow=4.4, dust=1.1,
        clouds=[(3, 15, 7), (8, 20, 8), (12, 17, 9), (1, 8, 13), (5, 13, 14)],
    ),
    False: dict(
        sky=[(0, 0.5), (12, 1.6), (24, 3.0), (32, 4.2), (39, 5.8), (44, 7.4), (48, 9.0)],
        horizon=48, vanish=-4, sun=(33, 46.8, 3.8),
        near=(46, 52, 14.4, 9.4),
        row=[(0.54, 35), (0.31, 78), (0.18, 14)], far=[(58.5, 0.36, 52)], turn=-32,
        rim=53, foot=58, tractor=(17, 59), track=60, furrow=3.1, dust=0.85,
        clouds=[(1, 9, 33), (4, 13, 34)],
    ),
}


# ---- sky and sun

def glow(p):
    """How far the sunset has deepened at pose p: up once and back, still at the loop's ends."""
    return pk.hold(p, BEATS, (3, 15), (17, 29))


def sky(P, g):
    h = P['horizon']
    s = np.interp(YY, [r for r, _ in P['sky']], [v for _, v in P['sky']])
    sx, sy, r = P['sun']
    d = np.hypot((XX - sx) / 1.9, YY - sy)
    low = ease((YY - (h - 20 if h > 40 else h - 30)) / 14)                 # the face's upper sky never changes
    s = s + 1.3 * np.exp(-(d / 9) ** 2)
    s = s - 1.0 * g * low * (1 - 0.5 * np.exp(-(d / 7) ** 2))
    im = colours('tx_sky', whole(s, 4))
    for x0, x1, row in P['clouds']:                                        # thin drifts, lit from below
        im[row, x0:x1 + 1] = colours('tx_sky', whole(s[row, x0:x1 + 1] + 1.1, 2))
    return im


def sun(im, P, g):
    sx, sy, r = P['sun']
    cover = np.clip(r + 0.5 - np.hypot(XX - sx, YY - sy), 0, 1)[..., None]
    c = arr('#FFF3C4') * (1 - 0.55 * g) + arr('#FFC978') * 0.55 * g
    im[:] = im * (1 - cover) + c * cover


# ---- the land

def land(im, P, g):
    h, vx = P['horizon'], P['vanish']
    s = np.maximum(0.02, (XX - vx) / (P['near'][0] - vx))                # how near the mesa is, 1 at the near turbine
    along = 30.0 * np.log(s)                                             # place along the mesa, closing up with distance
    spur = vn(along, 0 * XX, 7.0, 7)
    rim = np.round(h + (P['rim'] - h) * s + 0.9 * s * (vn(along, 0 * XX, 9.0, 2) - 0.5))
    tall = P['foot'] - P['rim']
    base = np.round(np.maximum(rim + 1, rim + tall * (0.38 + 0.62 * s) * (0.82 + 0.42 * spur)))
    warm = np.exp(-((XX - P['sun'][0]) / 22) ** 2)
    dim = 0.6 * g
    top = (YY >= h) & (YY < rim)
    im[top] = colours('tx_grass', whole(6.0 + 1.5 * warm - 0.35 * (YY - h) - dim, 2))[top]
    # the escarpment, its face turned from the sun: a lit edge, a sheer dark wall with joints, and red slopes of
    # fallen rock that fan out below it
    cliff = (YY >= rim) & (YY < base)
    down = (YY - rim) / np.maximum(1, base - rim)
    side = np.roll(spur, -1, 1) - np.roll(spur, 1, 1)
    wall = down < 0.5
    tone = np.where(wall, 1.9 + 1.0 * (vn(along, 0 * XX, 4.0, 4) > 0.5),
                    3.2 + np.clip(8 * side, -0.8, 1.0))
    tone = tone + 0.7 * (1 - np.clip(s, 0, 1))
    tone = np.where(YY == rim, 6.0 + 1.0 * warm, tone)
    im[cliff] = colours('tx_canyon', whole(tone - dim, 2))[cliff]
    # the far field, ploughed level across; a pale farm track; and the near field, its furrows running to the sun
    field = YY >= base
    t = np.clip((YY - h) / (63 - h), 0, 1)
    level = 5.0 + 1.0 * (np.mod(YY, 2) < 1) * np.clip((t - 0.15) * 4, 0, 1) - 1.0 * t + 1.0 * warm * (1 - t)
    im[field] = colours('tx_canyon', whole(level + 0.7 * (vn(XX, YY * 3, 9, 8) - 0.5) - dim, 2))[field]
    tr = P['track'] + 0.6 * (vn(XX, 0 * XX, 12, 3) - 0.5)
    fan = (XX - P['sun'][0]) / np.maximum(YY - h + 1.0, 1)
    f = np.mod(fan * P['furrow'] + 0.2, 1.0)
    ridge = np.select([f < 0.25, f < 0.5, f < 0.75], [5.8, 4.2, 2.2], 3.0)
    close = YY > tr + 0.5
    im[close] = colours('tx_canyon', whole(ridge + 0.5 * warm - dim, 2))[close]
    on = np.abs(YY - np.round(tr)) < 0.5
    im[on] = colours('tx_grass', whole(5.2 + 1.2 * warm + 0.8 * (vn(XX, 0 * XX, 3, 5) - 0.5) - dim, 2))[on]


# ---- the turbines

SUB = (np.arange(6) + 0.5) / 6 - 0.5
# the three-quarter view: the rotor's width, and how far its right side rises. The far rotors are turned further from us,
# so that their lower blades hang steeply and never lie level beside an upright one.
NEAR_VIEW, FAR_VIEW = (0.86, 0.17), (0.70, 0.06)


def rotor_cover(hx, hy, r, deg, narrow, drop):
    """How much of each pixel the three blades cover, and how much of that is the blades' lit half."""
    cover, lit = np.zeros((N, N)), np.zeros((N, N))
    fat = max(0.5, 0.068 * r)                                           # half the blade's greatest width
    for oy in SUB:
        for ox in SUB:
            u = (XX + ox - hx) / narrow
            v = (hy - YY - oy) - drop * u
            hit, bright = np.zeros((N, N), bool), np.zeros((N, N), bool)
            for b in range(3):
                a = math.radians(deg + 120 * b)
                along = (u * math.sin(a) + v * math.cos(a)) / r
                across = u * math.cos(a) - v * math.sin(a)
                wide = fat * np.interp(along, [0, 0.07, 0.24, 1.0], [0.62, 0.72, 1.0, 0.5 if r > 6 else 0.8])
                on = (along >= 0) & (along <= 1) & (np.abs(across) <= wide)
                hit |= on
                bright |= on & (across > -0.1 * wide)
            cover += hit
            lit += bright
    n = len(SUB) ** 2
    return cover / n, lit / np.maximum(cover, 1)


def turbine(im, x, foot, high, r, deg, size, lamp, g):
    """One turbine: a smooth tapering tower lit on its left, the nacelle running back from the hub, a slow red lamp on
    top of it, and the rotor in front. size: 1 near us, less with distance, when it takes on the haze's lilac."""
    hub = foot - high
    if size <= 0.7:                                                      # a far tower is one crisp column
        x, hub, foot = round(x), round(hub), round(foot)
    far = np.clip(1.15 - size, 0, 1)
    tone = 7.8 - 2.3 * far                                               # lilac against the gold when far away
    half = np.interp(YY, [hub, foot], [max(0.42, 0.85 * size), max(0.5, 1.55 * size)])
    cover = np.clip(half + 0.5 - np.abs(XX - x), 0, 1) * (YY >= hub) * (YY <= foot)
    steel = np.where(XX < x - 0.25 * half, tone, np.where(XX > x + 0.45 * half, tone - 3.2, tone - 1.4))
    steel = steel - 0.5 * g
    if size <= 0.7:
        cover = 1.0 * ((XX == x) & (YY >= hub) & (YY <= foot))
        steel = 0 * XX + tone - 1.9
    c = cover[..., None]
    im[:] = im * (1 - c) + colours('tx_wind_steel', steel) * c
    hx = x - (1.6 if size > 0.7 else 1)                                                  # the hub stands out in front of the tower
    if size > 0.7:
        long, deep = (3, 2) if high > 20 else (2, 1)
        for j in range(deep):
            for i in range(-1, long):
                im[int(round(hub)) - j, int(round(x)) + i] = colours('tx_wind_steel', np.array(6.6 if j else 4.2))
    cov, lit = rotor_cover(hx, hub, r, deg, *(NEAR_VIEW if size > 0.7 else FAR_VIEW))
    cov = np.clip(cov * (1.25 if size > 0.7 else 1.5), 0, 1)[..., None]
    blade = colours('tx_wind_steel', tone + 0.6 - 2.0 * (1 - lit) * (size > 0.4) - 0.5 * g)
    im[:] = im * (1 - cov) + blade * cov
    if size > 0.7:
        for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)) if high > 20 else ((0, 0),):
            im[int(round(hub)) - dy, int(round(hx)) + dx - (high > 20)] = colours(
                'tx_wind_steel', np.array(9.0 - 1.6 * dx - 0.8 * (1 - dy)))
    if size > 0.45:
        lx, ly = int(round(x + (2 if high > 20 else 1))), int(round(hub)) - (2 if high > 20 else 1)
        if 0 <= ly:
            near = np.exp(-(np.hypot(XX - lx, YY - ly) / 1.3) ** 2)[..., None] * 0.35 * lamp
            im[:] = im * (1 - near) + arr('#FF5A4C') * near
            im[ly, lx] = arr('#7A2444') * (1 - lamp) + arr('#FF6250') * lamp


def turbines(im, P, k, g):
    fx, foot, high, r = P['near']
    h, vx = P['horizon'], P['vanish']
    lamp = 0.5 - 0.5 * math.cos(4 * math.pi * beat(k) / BEATS)
    slow, quick = 120.0 * k / FRAMES, 240.0 * k / FRAMES
    for x, s, deg in P['far']:
        turbine(im, x, h + 0.4, high * s, r * s, deg + quick, s, lamp, g)
    for s, deg in reversed(P['row']):
        turbine(im, vx + (fx - vx) * s, h + (foot - h) * s, high * s, r * s, deg + quick, s, lamp, g)
    turbine(im, fx, foot, high, r, P['turn'] + slow, 1.0, lamp, g)


# ---- the tractor and its dust

TRACTOR = ['....cccc...',
           '.a..gggc...',
           'bbbbgggb...',
           'bbbbbkkkk..',
           'bkkbkkmmkk.',
           'kkkkkkmmkkh',
           '.kk.kkkkk..']
PAINT = {'c': '#F3DCC4', 'g': '#5C7CA8', 'b': '#2E9298', 'k': '#24182E', 'm': '#B88A66', 'a': '#2E2440', 'h': '#3A2238'}
PUFF, HANG = 3, 27                     # pixels from one puff of dust to the next, and how long one hangs, in frames


def dust(im, P, k):
    """Gold dust: a puff every PUFF pixels where the harrow passes, which stays over its place, grows, rises a little
    and thins away, each lit on its crown by the low sun. A newer puff hides the older ones behind it."""
    x0, foot = P['tractor']
    for m in range(60, -41, -1):                                         # the oldest first
        x = x0 + 10 + PUFF * m
        for lap in range(-1, 3):
            age = x - (x0 + 10 - k + lap * TRACK)
            if not 0 <= age < HANG:
                continue
            u = age / HANG
            own = float(_hash(m % (TRACK // PUFF), 0, 5))
            r = (1.6 + (0.9 + 1.9 * own) * ease(u * 1.6)) * P['dust']
            y = foot - 0.4 - (1.0 + 5.0 * own) * u * P['dust']
            d = np.hypot((XX - x) / 1.2, YY - y) / r
            a = 0.8 * ease((age + 1) / 5) * (1 - ease((u - 0.15) / 0.85)) * ease((1.25 - d) / 0.6) * (YY <= foot)
            tone = np.clip(6.7 - 1.7 * (YY - y) / r + 0.5 * (x - XX) / r - 0.8 * u, 4.8, 8.6)
            im[:] = im * (1 - a[..., None]) + colours('tx_grass', tone) * a[..., None]


def tractor(im, P, k):
    x0, foot = P['tractor']
    for lap in range(-1, 3):
        x = x0 - k + lap * TRACK
        for j, row in enumerate(TRACTOR):
            for i, ch in enumerate(row):
                px, py = x + i, foot - len(TRACTOR) + 1 + j
                if ch in PAINT and 0 <= px < N and 0 <= py < N:
                    im[py, px] = arr(PAINT[ch])


def frame_at(k, art):
    P = PLAN[art]
    g = float(whole(np.array(glow(beat(k))), 16))
    im = sky(P, g)
    sun(im, P, g)
    land(im, P, g)
    turbines(im, P, k, g)
    dust(im, P, k)
    tractor(im, P, k)
    return np.clip(im, 0, 255).round()


_CACHE = {}


def film(art):
    if art not in _CACHE:
        _CACHE[art] = np.stack([frame_at(k, art) for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'evening')


if __name__ == '__main__':
    skies = {'evening': [(y, pk.shade('tx_sky', s)) for y, s in PLAN[False]['sky'][:3]]}
    keep = {hexc(c) for c in film(False)[0][0:28, 40]}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT, skies=skies, keep=keep)
    pk.finish(problems, code)
