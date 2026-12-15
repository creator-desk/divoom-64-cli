"""natural-bridges-stars: Canyon Stars, a design of the Utah series.

The picture. Late winter, moonless, some hours before dawn, on the rim of a sandstone canyon. A great old juniper, half
dead and half alive, twists up out of the ledge: a thick spiralling trunk of weathered wood, silver along the side that
faces the stars and blue-violet in its own shade, dense clumps of foliage on one side, bare crooked limbs on the other.
Behind it the Milky Way crosses the sky from the upper left and goes down beyond the trunk into the haze: one broad
band, teal and silver, with ragged edges, a few soft star clouds, a dark dust lane and a little broken rose low down. A
great horned owl sits on the longest bare limb, slate-plum against the stars. Below, the far rim breaks down in ledges
into a deep blue gulf with a thread of water at the bottom. The stars are the only light.

Something alive. The owl looks toward us for most of the loop, its two eyes dim amber; it turns out over the canyon,
lifts its wings a little to settle, turns its head aside, and looks toward us again. Later one slow meteor crosses an
empty part of the sky. A few of the brighter stars swell and fade, each at its own time, once a loop; a thin mist slides
along the gulf; a breath of air passes through the foliage.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the owl looking toward us, the air still.

Colour. ut_night for the sky, never black, so that it shows on the panel; ut_stars for the Milky Way, with ut_core for
its rose heart; ut_deadwood for the trunk and limbs; ut_nightleaf for the foliage; ut_gulf_night for the canyon.

The face. The clock and the date sit on still, dim, starless sky. The Milky Way crosses the left side and passes
below the date; the juniper holds the right side and the owl sits under the date. Nothing changes at x 10-54 above
row 28.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'natural-bridges-stars'
FRAMES, SPEED = 48, 200
META = {"title": "Canyon Stars", "category": "nature",
        "description": "The Milky Way pours down behind a great twisted juniper on a canyon rim, where a horned owl "
                       "looks out over the dark. #utah #milkyway #pixelart"}
TEXT = ('#FFFAF0', '#FFD884')                  # the series' pair

pk.register_ramps({
    # the night sky: deep clean blue overhead, teal-blue low down
    'ut_night': pk.make_ramp(['#0C1650', '#102468', '#163884', '#1F549E', '#3A7CB8', '#74ACD0']),
    # the Milky Way: from the sky's blue through teal to silver
    'ut_stars': pk.make_ramp(['#173A86', '#22589E', '#3480B4', '#5CAAC8', '#98CEDC', '#D0EAEE', '#FBFDF8']),
    # its core: violet, rose, pale rose, cream
    'ut_core': pk.make_ramp(['#2A3A8C', '#4C4CA4', '#8460B4', '#C080B8', '#ECA8BC', '#FCD4CC', '#FFF6E8']),
    # weathered juniper wood by starlight: violet shade to silver
    'ut_deadwood': pk.make_ramp(['#130F36', '#241E5A', '#3F3F86', '#6C78B4', '#A8BCDC', '#F0F8FC']),
    # juniper foliage by starlight
    'ut_nightleaf': pk.make_ramp(['#06122E', '#0B2646', '#144658', '#2A7270', '#62A890', '#B4E4C4']),
    # sandstone by starlight: violet gulf, blue ledges, pale lips
    'ut_gulf_night': pk.make_ramp(['#110F3C', '#1C1C5C', '#2C327C', '#44549C', '#6C86BC', '#A4BCDA']),
})

YY, XX = np.mgrid[0:N, 0:N].astype(float)


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def tones(name, step):
    """The colours of ramp `name` at an array of fractional steps."""
    t = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(step, 0, len(t) - 1.0001)
    i = np.floor(s).astype(int)
    f = (s - i)[..., None]
    return t[i] * (1 - f) + t[i + 1] * f


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1                   # 32 poses a loop


def _hash(ix, iy, seed):
    v = np.sin(ix * 127.1 + iy * 311.7 + seed * 74.7) * 43758.5453
    return v - np.floor(v)


def vn(x, y, scale=4.0, seed=0):
    """Smooth value noise in 0..1 on arrays, features about `scale` pixels across."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    a, b = _hash(x0, y0, seed), _hash(x0 + 1, y0, seed)
    c, d = _hash(x0, y0 + 1, seed), _hash(x0 + 1, y0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N:
        im[y, x] += (arr(c) - im[y, x]) * a


def spline(pts, n=14):
    """A smooth line through points of any dimension (Catmull-Rom)."""
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float)
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
                              + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-1]])


# ---- the sky

HORIZON = {True: 44, False: 47}


def sky_stops(art):
    s = ([(0, 1.6), (18, 2.8), (32, 4.8), (46, 7.2), (63, 7.2)] if art else
         [(0, 1.6), (14, 2.2), (26, 3.0), (36, 4.8), (48, 7.0), (63, 7.0)])
    return [(y, ramp('ut_night', v)) for y, v in s]


# the Milky Way's spine from the top edge down to the canyon: (column, row, half-width, how much it glows rose, how bright)
SPINE = {True: [(-14, -12, 8.0, 0, 1), (4, 5, 8.2, 0, 1), (18, 16, 8.4, .1, 1), (31, 27, 9.6, .5, 1), (44, 36, 11, .85, 1),
                (56, 45, 11, .3, 1), (72, 57, 11, 0, 1)],
         False: [(-18, 9, 5.5, 0, .66), (-4, 16.5, 6.0, 0, .72), (9, 24.5, 6.6, .1, .82), (23, 32, 7.4, .45, 1.0),
                 (38, 39.5, 8.6, .95, 1.15), (54, 47.5, 8, .7, 1.05), (70, 56, 6, .2, 1)]}


def along(art):
    """For every pixel: how far along the spine its nearest point is, its signed distance, the half-width,
    the rose and the strength."""
    way = spline(SPINE[art], 24)
    d = np.hypot(XX[..., None] - way[:, 0], YY[..., None] - way[:, 1])
    i = d.argmin(-1)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(way[:, :2], axis=0).T))])
    tan = np.gradient(way[:, :2], axis=0)
    side = np.sign((XX - way[i, 0]) * tan[i, 1] - (YY - way[i, 1]) * tan[i, 0])
    return run[i], d.min(-1) * side, way[i, 2], way[i, 3], way[i, 4]


def calm(art):
    """1 where the sky must stay dim and starless for the clock and the date, easing to 0 outside."""
    if art:
        return np.zeros((N, N))
    dx = np.maximum(0, np.maximum(15 - XX, XX - 52))
    dy = np.maximum(0, YY - 24)
    return np.clip(1 - np.hypot(dx, dy * 1.1) / 4.6, 0, 1)


# the art's star clouds, each (how far along the band, how far off its middle, length, breadth, strength): three large ones
# of unlike size, none behind the owl, and small ones that break away from its edges
CLOUDS = [(24, 3.0, 4.0, 3.2, .18), (40, -1.5, 6.0, 4.0, .26), (79, 0.5, 9.0, 5.0, .24),
          (38, 11.0, 3.4, 1.5, .20), (53, -11.5, 4.0, 1.5, .20), (66, 11.5, 4.0, 1.6, .20),
          (84, -11, 3.2, 1.5, .18)]


RAGGED = 57                                    # the shape of the band's torn edges


def river():
    """The art's Milky Way: one band of nearly even width across the whole sky. (how bright, how rose.)"""
    s, t, w, rose, _ = along(True)
    ragged = 5.0 * (vn(s, t, 5.0, RAGGED) - .5) + 3.4 * (vn(XX, YY, 2.4, 44) - .5)
    far = np.maximum(np.abs(t) + ragged, 0)
    body = np.exp(-(far / w) ** 2.4 * 1.35)
    core = np.exp(-(far / (w * .62)) ** 2)
    mottle = .5 * vn(s * .8, t * 1.2, 4.4, 45) + .5 * vn(XX, YY, 2.0, 46)
    v = body * (.20 + .20 * mottle) + core * (.04 + .34 * mottle)
    for at, off, ln, wide, much in CLOUDS:
        v = v + much * np.exp(-((s - at) / ln) ** 2 - ((t - off) / wide) ** 2) * (.2 + 1.5 * mottle)
    # the dust lane: wandering, of uneven width, with two spurs
    mid = .6 + 4.6 * (vn(s, 0, 13.0, 31) - .5) + 2.8 * (vn(s, 0, 4.0, 32) - .5)
    half = .9 + 1.3 * vn(s, 5, 5.0, 33)
    lane = np.clip(1.4 - np.abs(t - mid) / half, 0, 1)
    for at, lean in ((30, -.6), (66, .55)):
        on = s - at
        lane = np.maximum(lane, .7 * np.clip(1.3 - np.abs(t - mid - lean * on), 0, 1) * ((on > 0) & (on < 11)))
    v = v * (1 - .72 * lane * (.7 + .3 * vn(s, 9, 3.0, 48)))
    patches = np.clip((vn(s, t, 4.6, 47) - .30) * 2.4, 0, 1)
    return np.clip(v, 0, .80), np.clip(rose * patches, 0, 1)


def galaxy(art):
    """How bright the Milky Way is at every pixel, 0..1, and how rose: bright broken clouds of stars along a core that
    swells low down, and a dark rift that wanders along it and forks."""
    if art:
        return river()
    s, t, w, rose, gain = along(art)
    w = w * (0.82 + 0.40 * vn(s, np.sign(t) * 9, 7.0, 23))
    body = np.exp(-(np.abs(t) / w) ** 2.2 * 1.5)
    core = np.exp(-((t - 0.5) / (w * 0.52)) ** 2)
    clouds = 0.6 * vn(s * 0.8, t * 1.2, 5.0, 25) + 0.4 * vn(s, t, 2.6, 26)
    v = body * (0.26 + 0.26 * clouds) + core * (0.14 + 0.60 * clouds ** 1.2)
    mid = -0.6 + 3.6 * (vn(s, 0, 10.0, 31) - 0.5) + 2.0 * (vn(s, 0, 3.6, 32) - 0.5)
    half = 0.5 + 1.9 * vn(s, 5, 6.0, 33)
    lane = np.clip(1.5 - np.abs(t - mid) / half, 0, 1)
    fork = np.clip(1.2 - np.abs(t - mid + 0.40 * ((s - 4) % 24)) / 1.1, 0, 1) * (((s - 4) % 24) < 11)
    v = v * (1 - 0.42 * lane) * (1 - 0.4 * fork)
    return np.clip(v * gain, 0, 1) * (1 - 0.95 * calm(art)), np.clip(rose * np.exp(-(t / (w * 0.75)) ** 2) * 1.15, 0, 1)


# stars that swell and fade: (column, row, the middle of it in poses)
TWINKLE = {True: [(5, 25, 4), (24, 41, 24), (31, 5, 13), (8, 41, 15), (37, 13, 28), (16, 40, 9)],
           False: [(3, 33, 5), (12, 42, 25), (60, 5, 12), (5, 5, 20), (25, 45, 15), (57, 11, 28)]}
METEOR = {True: ((14, 28), (1, 37)), False: ((15, 37), (2, 45))}
FALL = (23, 32)                                # poses: while the owl sits still, looking toward us


STARS = {True: 19, False: 12}                   # where the still stars fall


def sky(art):
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = arr(pk.stops_colour(sky_stops(art), y))
    g, rose = galaxy(art)
    lv = np.floor(np.clip(g, 0, 0.999) * 12) / 12
    a = np.floor(np.clip((g - 0.06) / 0.16, 0, 1) * 4)[..., None] / 4
    pink = np.round(rose * 4)[..., None] / 4
    river = tones('ut_stars', 0.4 + 11.2 * lv) * (1 - pink) + tones('ut_core', 0.4 + 11.2 * lv) * pink
    im = im + (river - im) * a
    rnd = np.random.RandomState(STARS[art])
    quiet = calm(art)
    (mx0, my0), (mx1, my1) = METEOR[art]
    way = pk.line(mx0, my0, mx1, my1)
    last = [(x, y) for x, y, _ in TWINKLE[art]]
    for _ in range(1500):
        x, y = rnd.randint(0, N), rnd.randint(0, HORIZON[art])
        pick, hue, mag = rnd.rand(3)
        if quiet[y, x] > 0 or pick > 0.05 + 0.95 * g[y, x] ** 1.3:
            continue
        gap = 2.0 if g[y, x] > 0.25 else 4.4
        if any(math.hypot(x - p, y - q) < gap for p, q in last) or any(abs(x - p) + abs(y - q) < 2 for p, q in way):
            continue
        if abs(x - OWL_AT[art][0] - 4.5) < 6 and abs(y - OWL_AT[art][1] - 4) < 7:
            continue                           # none close round the owl
        last.append((x, y))
        c = '#F4FAFF' if hue < 0.5 else '#BFE4FF' if hue < 0.82 else '#FFE6DC'
        dense = g[y, x] > 0.3
        put(im, x, y, c, (0.62 if dense else 0.36) + (0.36 if dense else 0.55) * mag)
    return im


def lights(im, art, p):
    """The stars that swell, and the meteor."""
    for x, y, c in TWINKLE[art]:
        d = abs((p - c + BEATS / 2) % BEATS - BEATS / 2)
        a = smoothstep(1 - d / 5.5)
        put(im, x, y, '#F8FCFF', 0.38 + 0.62 * a)
        put(im, x + 1, y, '#9CCCF4', 0.45 * a)
    if FALL[0] <= p < FALL[1]:
        (x0, y0), (x1, y1) = METEOR[art]
        u = (p - FALL[0] + 1) / (FALL[1] - FALL[0] + 1)
        ln = math.hypot(x1 - x0, y1 - y0)
        head, path = u * (ln + 9), pk.line(x0, y0, x1, y1)
        for i, (x, y) in enumerate(path):
            back = head - i * ln / (len(path) - 1)
            if -1 <= back <= 9:
                tail = 0.35 + 0.65 * (back + 1) / 2.5 if back < 1.5 else 1 - (back - 1.5) / 7.5
                ends = min(1.0, i / 4 + 0.15, (len(path) - 1 - i) / 4 + 0.15)
                put(im, x, y, '#F4FAFF', 0.95 * max(0, tail) * ends)


# ---- the canyon: a small height model, seen from the rim

# the row of the horizon, the column ahead, the focal length in pixels, how deep the gulf is drawn
VIEW = {True: (43.4, 27.0, 52.0, 0.75), False: (46.8, 27.0, 50.0, 0.66)}
EYE = 2.2
VALLEY = [(-3, 6), (-4, 30), (-7.5, 39), (-4, 48), (-10, 60), (-4, 74), (-14, 90), (-10, 120)]
# the land's height by its nearness to the stream: cliff and slope by turns, no two alike
STAIR = [(0, -13), (0.8, -12.8), (2.0, -11.6), (2.1, -9.4), (3.7, -8.9), (5.0, -7.4), (5.1, -4.6), (7.4, -4.0),
         (8.8, -2.8), (8.95, -0.2), (14, 0.1), (300, 0.5)]
WANDER, FINE = 6, 0.4
SEED, GRID, SUB = 47, 0.125, 3


def land():
    gx, gz = np.arange(-70, 70, GRID), np.arange(5, 120, GRID)
    x, z = np.meshgrid(gx, gz)
    d = np.full(x.shape, 1e9)
    way = spline(VALLEY, 10)
    for (ax, az), (bx, bz) in zip(way, way[1:]):
        dx, dz = bx - ax, bz - az
        t = np.clip(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz + 1e-9), 0, 1)
        d = np.minimum(d, (x - ax - t * dx) ** 2 + (z - az - t * dz) ** 2)
    d = np.sqrt(d)
    o = d + np.clip(d / 5, 0, 1) * (WANDER * (vn(x, z, 12, SEED) - .5) + 4.0 * (vn(x, z, 5, SEED + 1) - .5)
                                    + FINE * (vn(x, z, 2, SEED + 2) - .5))
    o = np.where(d < .8, d, np.maximum(o, .82))
    h = np.interp(o, [a for a, _ in STAIR], [b for _, b in STAIR])
    hz, hx = np.gradient(h, GRID)
    oz, ox = np.gradient(o, GRID)
    return gx, gz, dict(h=h, steep=np.hypot(hx, hz), face=-ox / (np.hypot(ox, oz) + 1e-6), water=(d < .34) * 1.0,
                        lip=((o > 8.95) & (o < 10.1) | (o > 5.1) & (o < 5.9)) * 1.0)


_LAND = []


def look(art):
    if not _LAND:
        _LAND.append(land())
    gx, gz, fields = _LAND[0]
    row0, col0, f, deep = VIEW[art]
    c = (np.arange(N * SUB) + .5) / SUB
    cc, rr = np.meshgrid(c, c)
    g = {k: np.zeros(cc.shape) for k in (*fields, 'z')}
    hit, z = np.zeros(cc.shape, bool), 6.0
    while z < 118:
        x, y = (cc - col0) / f * z, EYE - (rr - row0) / f * z / deep
        i = min(int((z - gz[0]) / GRID), len(gz) - 1)
        j = np.clip(((x - gx[0]) / GRID).astype(int), 0, len(gx) - 1)
        new = ~hit & (fields['h'][i][j] >= y)
        for k, m in fields.items():
            g[k][new] = m[i][j][new]
        g['z'][new] = z
        hit |= new
        z += max(.05, z * .0025)
    g['hit'] = hit
    return g


def canyon(art):
    """(where the land is, its colours, how deep in the gulf each pixel lies, where the stream is). Level rock takes the
    light of the sky, walls stay dark; each pixel shows the one thing it sees most of."""
    g = look(art)
    h = g['h']
    kind = np.select([~g['hit'], g['water'] > .5, g['steep'] > 2.2, g['steep'] > .32, g['lip'] > .5], [0, 1, 2, 3, 5], 4)
    up = np.clip((h + 13) / 13, 0, 1)
    tone = np.choose(kind, [0 * h, 8 + 0 * h, 0.9 + 1.4 * up + 1.2 * g['face'], 1.9 + 1.8 * up + 1.7 * g['face'],
                            2.6 + 1.8 * up, 4.6 + 2.6 * up])
    cut = lambda a: a.reshape(N, SUB, N, SUB).transpose(0, 2, 1, 3).reshape(N, N, SUB * SUB)        # noqa: E731
    kind, tone, z, up = cut(kind), cut(tone), cut(g['z']), cut(up)
    count = np.stack([(kind == k).sum(-1) * {1: 3.2, 5: 2.0}.get(k, 1) for k in range(6)], -1)
    k = count.argmax(-1)
    same = kind == k[..., None]
    mean = lambda a: (a * same).sum(-1) / same.sum(-1)                                              # noqa: E731
    tone, z, up = mean(tone), mean(z), mean(up)
    im = tones('ut_gulf_night', np.round(tone * 2) / 2)
    im[k == 1] = arr('#6CA8D0')
    haze = arr(ramp('ut_night', 7.0))
    a = np.round(np.clip((z - 28) / 90, 0, .6) * 10)[..., None] / 10
    return k > 0, im * (1 - a) + haze * a, np.where(k > 0, 1 - up, 0), k == 1


def mist(im, art, p, c):
    """A thin blue mist that slides along the gulf, one soft wave a loop."""
    there, _, deep, water = c
    wave = 0.5 + 0.5 * np.cos(2 * np.pi * (XX / 38.0 - p / BEATS) + 1.1 * np.sin(YY / 3.0))
    soft = 0.35 + 0.65 * vn(XX, YY * 2.2, 8.0, 77)
    a = np.where(there & ~water, np.clip(deep * 1.8 - .7, 0, 1) * soft * (0.04 + 0.40 * wave), 0)
    im += (arr('#5C8CC4') - im) * a[..., None]


# ---- our ledge, and the juniper

LEDGE = {True: [(20, 66), (24, 63.4), (29, 62.6), (32, 60.4), (39, 59.6), (43, 58), (52, 57.6), (58, 58.6), (64, 58)],
         False: [(28, 66), (32, 63.4), (38, 62.6), (41, 61), (48, 60.4), (52, 59.2), (64, 59.4)]}


def ledge(im, art):
    tops = [int(round(float(np.interp(x, *zip(*LEDGE[art]))))) for x in range(N + 1)]
    for x in range(N):
        for y in range(tops[x], N):
            d = y - tops[x]
            st = 3.6 - 0.7 * d + 1.8 * (float(vn(x, 2.4 * y, 4.5, 90)) - .5)
            if d == 0:
                st = 6.6 + 1.2 * (float(vn(x, 1, 3.0, 91)) - .5)
            elif x and y < tops[x - 1]:
                st = 5.0
            im[y, x] = arr(ramp('ut_gulf_night', round(st)))


# the trunk and the limbs, back to front: (column, row, half-width) from the root outward
LIMBS = {True: [
    # living boughs on the right
    [(51, 31, 1.6), (55, 27, 1.3), (59, 22, 1.0), (62, 16, .6)],
    [(50, 44, 1.6), (55, 42, 1.2), (60, 38, .9), (62, 34, .6)],
    # bare limbs: the top one, forked, with its spurs
    [(50.6, 25, 1.7), (46, 20, 1.3), (44.4, 14, 1.0), (40, 9, .7), (38.6, 4, .5), (35, -1, .5)],
    [(44.2, 14, .7), (47, 10.6, .55), (47.4, 7, .5)],
    [(40.6, 10, .55), (36.6, 10.4, .5), (33.4, 13, .5)],
    # the owl's limb, long and crooked
    [(48, 40, 2.1), (42, 37, 1.5), (37, 37.4, 1.2), (31, 35.2, 1.0), (25, 35.4, .7), (20.6, 32, .55), (19.6, 28, .5)],
    [(26, 35.4, .55), (21, 38, .5), (17, 37.6, .5)],
    [(40, 37.4, .6), (37.4, 41, .5), (34, 42, .5)],
    # roots that grip the ledge
    [(48, 56, 2.2), (43.4, 59.4, 1.7), (38, 61.2, 1.1), (34, 62.4, .7)],
    [(52, 57, 2.0), (56.6, 59.2, 1.5), (61, 59.8, .9)],
    # the trunk
    [(49.6, 63, 5.4), (49.4, 57, 4.6), (47.4, 50, 4.0), (46.8, 44, 4.0), (49.4, 37, 3.6), (51.8, 31, 2.9), (51, 24, 2.1),
     (52.4, 18, 1.4), (54.4, 13, .8)],
], False: [
    [(57.6, 41, 1.2), (60.4, 37, 1.0), (63, 32, .7)],
    [(56, 38, 1.1), (53, 34, .8), (49.6, 32.4, .5), (48.6, 30, .5)],
    [(54, 45, 1.6), (49, 42.4, 1.2), (44, 42.6, 1.0), (38, 41, .8), (33, 41.6, .55), (29, 39, .5)],
    [(35, 41.2, .5), (31, 43.6, .5), (28, 43.4, .5)],
    [(54, 58, 1.7), (49.6, 60.6, 1.2), (45, 61.8, .7)],
    [(56, 59, 1.5), (60.6, 60.6, 1.0), (63, 60.8, .7)],
    [(54.8, 63, 4.2), (54.6, 58, 3.5), (53.2, 52, 3.1), (53.4, 46, 3.1), (56.2, 40, 2.6), (58.4, 34, 1.9), (58, 28, 1.2),
     (59.6, 23, .7)],
]}
# clumps of foliage, back to front: (column, row, half-width, half-height)
CLUMPS = {True: [(61, 3.6, 4.8, 3.2), (54, 8.8, 4.8, 2.9), (62, 11.6, 3.8, 3.0), (57, 16, 5.4, 3.0), (51.4, 20, 2.6, 1.7),
                 (62.4, 23, 4.4, 3.2), (58.4, 35, 3.8, 2.2), (63, 32.6, 3.2, 2.8)],
          False: [(60.8, 17, 3.4, 2.6), (63, 22.6, 3.4, 2.8), (58.2, 24.4, 3.2, 2.0), (63, 31.6, 3.4, 2.5)]}


def limb(im, pts, seed, big):
    """One limb of weathered wood: silver toward the stars (upper left), violet away from them, its grain in a spiral."""
    way = spline(pts, 12)
    run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(way[:, :2], axis=0).T))])
    tan = np.gradient(way[:, :2], axis=0)
    tan /= np.hypot(*tan.T)[:, None] + 1e-9
    d = np.hypot(XX[..., None] - way[:, 0], YY[..., None] - way[:, 1])
    i = (d - way[:, 2]).argmin(-1)
    dist, w = np.take_along_axis(d, i[..., None], -1)[..., 0], way[i, 2]
    t = ((XX - way[i, 0]) * -tan[i, 1] + (YY - way[i, 1]) * tan[i, 0]) / np.maximum(w, .5)
    nx, ny = -tan[i, 1], tan[i, 0]
    lit = t * (nx * -0.86 + ny * -0.5)                       # 1 on the side that faces the Milky Way
    st = 4.6 + 4.0 * lit
    if big:
        grain = np.sin(2 * np.pi * (run[i] / 10.5 - t * 0.55 + 0.25 * (vn(XX, YY, 5, seed) - .5)))
        st = st + 2.7 * grain * np.clip(1.2 - np.abs(t) * .5, 0, 1) - 0.2
    else:
        st = np.where(w < .8, 6.2 + 1.2 * (vn(XX, YY, 3, seed) - .5), st + 1.0)
    m = dist <= w
    if not big and len(pts):                                 # thin ends stay joined
        for (xa, ya, _), (xb, yb, _) in zip(way, way[1:]):
            for x, y in pk.line(xa, ya, xb, yb):
                if 0 <= x < N and 0 <= y < N:
                    m[y, x] = True
    im[m] = tones('ut_deadwood', np.round(np.clip(st, .6, 9.6)))[m]


def clump(im, n, c, stir):
    """One clump of foliage: a dark body, then overlapping tufts lit from the upper left."""
    cx, cy, rx, ry = c
    rnd = np.random.RandomState(300 + n)
    tufts = []
    for _ in range(int(rx * ry * 1.5)):
        a, q = rnd.rand() * 2 * math.pi, math.sqrt(rnd.rand())
        tufts.append((cy + ry * .95 * q * math.sin(a), cx + rx * .95 * q * math.cos(a), 1.0 + .75 * rnd.rand(), rnd.rand()))
    body = np.hypot((XX - cx) / (rx + .3), (YY - cy) / (ry + .3)) < 1
    for ty, tx, tr, _ in tufts:                # the shade between the tufts first
        body |= np.hypot(XX - tx - .4, YY - ty - .6) < tr + .4
    im[body] = arr(ramp('ut_nightleaf', 1.2))
    for ty, tx, tr, own in sorted(tufts):      # then the tufts, the lowest in front
        air = 1.2 * stir[int(np.clip(ty, 0, 63)), int(np.clip(tx, 0, 63))]
        base = 4.6 - 2.3 * (ty - cy) / ry - 1.4 * (tx - cx) / rx + 2.2 * (own - .5)
        m = np.hypot(XX - tx, (YY - ty) * 1.1) < tr
        st = base - 1.3 * ((YY - ty) + 0.7 * (XX - tx))
        im[m] = tones('ut_nightleaf', np.clip(np.round(st), .8, 8.8) + air)[m]
    for i in range(int(rx * 1.6)):             # loose sprigs round the top, so that its edge is never smooth
        a = math.pi * (1.02 + .96 * (i + rnd.rand() * .6) / (rx * 1.6))
        x, y = int(round(cx + (rx + .9) * math.cos(a))), int(round(cy + (ry + .9) * math.sin(a)))
        put(im, x, y, ramp('ut_nightleaf', 5.5 + 2 * rnd.rand()))


AIR = (3, 27)                                  # poses: a breath of air through the foliage


def stir_at(p):
    if not AIR[0] <= p < AIR[1]:
        return np.zeros((N, N))
    c = 22 + 70 * (p - AIR[0] + 1) / (AIR[1] - AIR[0] + 1)
    d = (XX + 0.4 * YY - c) / 14.0
    return np.where(np.abs(d) < 1, .5 + .5 * np.cos(math.pi * d), 0)


def tree(im, art, p):
    for n, pts in enumerate(LIMBS[art]):
        limb(im, pts, 60 + n, n == len(LIMBS[art]) - 1)
    stir = stir_at(p)
    for n, c in enumerate(CLUMPS[art]):
        clump(im, n, c, stir)


# ---- the owl

# b body, s its shaded underside, w the edges of the folded wings, r the starlit rim, d the disc of its face, o the disc's
# edge, e eye, k bill, t tail. The tenth row is the feet on the limb, the last two the tail below it.
OWL = {
    'toward': ['..b...b...',
               '..bbbbb...',
               '.bddbddb..',
               '.bedkdeb..',
               '.bddkddb..',
               '.brbobbb..',
               '.brwbbwb..',
               '.bbwbwbs..',
               '..bbbbs...',
               '...sss....',
               '....tt....',
               '....tt....'],
    'away': ['..b...b...',
             '..bbbbb...',
             '.brrbbbb..',
             '.brbbbbb..',
             '..bbbbb...',
             '.brbbbwb..',
             'brwbbbwbs.',
             'bbbwbwbbs.',
             '.bbbwbbs..',
             '..sssss...',
             '....tt....',
             '....tt....'],
    # the head in profile, its bill to the left, the back sloping to the tail
    'side': ['....b.b...',
             '...bbbb...',
             '..obrrbb..',
             '.kobbbbb..',
             '.k.obbb...',
             '..bbbrrb..',
             '..bbbbbwb.',
             '..bbwbbwb.',
             '..sbbwbwb.',
             '...ssssbb.',
             '....s..tt.',
             '.......tt.'],
    # the wings eased off the body, and settled again
    'lift': ['..b...b...',
             '..bbbbb...',
             '.brrbbbb..',
             '.brbbbbb..',
             '..bbbbb...',
             'bbrbbbwbb.',
             'brwbbbwbbs',
             'bbbwbwbbbs',
             'b.bbwbbs.s',
             '..sssss...',
             '....tt....',
             '....tt....'],
}
OWL_INK = {'b': '#2C2648', 's': '#1A1634', 'w': '#544C7C', 'r': '#62659E', 'd': '#423A66', 'o': '#7A70A4', 'e': '#E8A23C',
           'k': '#120E26', 't': '#1E1A3A'}
OWL_AT = {True: (26, 25), False: (35, 31)}


def owl_pose(p):
    """Toward us for most of the loop and at its join; then out over the canyon, a lift of the wings, aside, and back."""
    if p < 9 or p >= 22:
        return 'toward'
    return 'side' if p >= 18 else 'lift' if 12 <= p < 15 else 'away'


def owl(im, art, p):
    x0, y0 = OWL_AT[art]
    for j, row in enumerate(OWL[owl_pose(p)]):
        for i, ch in enumerate(row):
            if ch in OWL_INK:
                put(im, x0 + i, y0 + j, OWL_INK[ch])


# ---- one pose

_STILL = {}


def frame_at(p, art):
    if art not in _STILL:
        _STILL[art] = (sky(art), canyon(art))
    base, c = _STILL[art]
    im = base.copy()
    lights(im, art, p)
    im[c[0]] = c[1][c[0]]
    mist(im, art, p, c)
    ledge(im, art)
    tree(im, art, p)
    owl(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in film(v.art)], 'night')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'night': sky_stops(False)[:3]}, keep=keep)
    pk.finish(problems, code)
