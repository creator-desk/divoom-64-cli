"""dawson-ice-fog: Dawson City, a design of the Yukon series.

The picture. Midday in deep winter at forty below, in a gold-rush town of our own on the Yukon: a snowy street of
tall wooden false-front buildings seen down a slight angle, the low pink sun hanging just above the hills at the
street's end. Square-topped fronts in pale yellow, red, green and white, weathered and frosted on every edge, hide
the small gabled roofs behind them; each front has its own height, a few warm windows (never two side by side), dark
doors and frosted sills, over a plank boardwalk dusted with snow. Ice fog hangs over the street in layers, blurring
the far fronts into pale shapes, and two bright sun dogs flank the sun on a faint halo, soft and a little tall, with
a rainbow's edge: red towards the sun, blue outside. Stovepipe smoke rises straight up and spreads flat in the cold.
The street's packed snow is blue, with the sun's pink lying along it. No lettering, names or words anywhere: the
hanging sign is a blank board.

Something alive. A raven, small (eight pixels), black and glossy and puffed against the cold, sits on the blank sign
hung from an iron bracket. A tiny modern figure in a red parka comes out of a door and walks away along the
boardwalk into the fog, breath steaming.

The story, once a loop (48 frames at 200 ms) on the shared three-frame beat (`beat`): two frames that may change and
a third that holds, everything included. Frame 0: the frozen street, the raven on its sign, the sun dogs glowing. The
raven caws twice (its head lifts and its beak opens), shuffles, lifts off and flies across the street below the
sun, turns at the far side and flies back to its sign, where it turns round and settles. Meanwhile the walker steps
out of a door and walks away down the boardwalk, small puffs of breath rising, and fades into the fog. The fog
layers drift across the street's end, and the sun dogs brighten and fade a little as it thins and thickens; the
smoke columns rise. Then everything is as in frame 0.

How it is drawn. Both rows of fronts run to one vanishing point (VX, EYE), with the eye at head height, so a height
is written as m, its distance in rows from eye level at the panel's edge, and line_y() gives its row in any column;
every figure's head is on the eye row. Each pixel keeps its distance, and the ice fog is laid by distance (1 - e^-d)
and by its layers, so the far fronts melt into the fog. The raven and the walker are hand-drawn sprites at whole
pixels, mirrored for direction and never rotated.

The face. The clock and the date sit on the still deep-blue twilight sky. The sun, the sun dogs and the moving fog
lie below row 28 at x 10-54; the fronts there stay under row 26, with the tall near fronts in the side columns.

The yk_dawson_ ramps are this picture's share of the Yukon series' light (blue polar twilight, pink low sun on snow):
the twilight sky, the snow, the ice fog, the four paints of the fronts, weathered boards, dark glass and lamplight.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'dawson-ice-fog'
FRAMES, SPEED = 48, 200
META = {"title": "Dawson City", "category": "creative",
        "description": "Old false-front buildings of a gold-rush town in ice fog at forty below, two sun dogs beside "
                       "the low pink sun and a raven on a sign. #yukon #icefog #pixelart"}
TEXT = ('#F6F4FF', '#FFC8D6')

pk.register_ramps({
    # the polar twilight, overhead to the horizon: deep navy, blue, violet, rose
    'yk_dawson_twilight': pk.make_ramp(['#0C1446', '#14205C', '#22327A', '#3A4692', '#6A5CA2', '#B07AAE',
                                        '#E8A2B6', '#FAD0CC']),
    # packed street snow: deep blue in the ruts, blue, lilac, the sun's pink, a warm white
    'yk_dawson_snow': pk.make_ramp(['#141E58', '#26367E', '#4458A4', '#7484C8', '#A8AADC', '#D8C2E2',
                                    '#FBDCE2', '#FFF2EE']),
    # ice fog: lilac-grey in the shade to a pale pink-white near the sun
    'yk_dawson_fog': pk.make_ramp(['#4A4C84', '#7274A8', '#A2A0C8', '#C8C2DC', '#E6D8E6', '#FCECEE']),
    # the fronts' paints, weathered: shade (blue twilight) to the pink light
    'yk_dawson_yellow': pk.make_ramp(['#34304E', '#6A6070', '#A89A82', '#D8C48C', '#F2E2A8', '#FFF6D6']),
    'yk_dawson_red': pk.make_ramp(['#22142E', '#4A2036', '#783242', '#A2515A', '#C88480', '#ECBCB0']),
    'yk_dawson_green': pk.make_ramp(['#0E2232', '#1E3C48', '#36605E', '#5C8A7E', '#94B6A6', '#D0E2D4']),
    'yk_dawson_white': pk.make_ramp(['#30345E', '#5A5E8A', '#8C8EB4', '#BABAD4', '#E0DCEA', '#FAF6F6']),
    # weathered boards: the boardwalk, the doors, the sign
    'yk_dawson_wood': pk.make_ramp(['#120E20', '#2A2034', '#4A3A4A', '#6E5A62', '#988488', '#C8B8BC']),
    # dark glass holding the twilight's blue
    'yk_dawson_glass': pk.make_ramp(['#080C2C', '#101A46', '#1C2A62', '#2E3E80', '#4E5C9E']),
    # a lamp-lit window: dim rose through amber to a pale gold core
    'yk_dawson_window': pk.make_ramp(['#3A1430', '#7A2836', '#BC4E34', '#E8823A', '#FFB452', '#FFDC8C',
                                      '#FFF6D4']),
})


def ramp(name, step):
    return np.array(rgb(pk.shade(name, step)), float)


def col(h):
    return np.array(rgb(h), float)


def mixa(a, b, t):
    return a + (b - a) * t


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


STEPS = beat(FRAMES - 1) + 1    # 32 beat steps a loop

# ---- the street in perspective

VX, EYE = 38, 42                # the vanishing point
FOOT_M = 11                     # the fronts' foot (the boardwalk's back edge), in m
EDGE_M = 14                     # the boardwalk's front edge
RISER_M = 15.5                  # the foot of the boardwalk's front face


def share(x):
    """How near a column of either row of fronts is: 1 at the panel's edge, 0 at the vanishing point."""
    return (VX - x) / VX if x < VX else (x - VX) / (N - 1 - VX)


def line_y(x, m):
    """The row at column x of a line to the vanishing point, m rows from eye level at the panel's edge."""
    return EYE + m * share(x)


# ---- the sun, its halo and the sun dogs

SUN = (38.0, 33.6, 2.5)         # centre and radius
HALO = 12.0                     # the halo's radius; the sun dogs sit on it, level with the sun
DOGS = ((SUN[0] - HALO, SUN[1], -1), (SUN[0] + HALO, SUN[1], 1))

# ---- the fronts. side, first and last column, m of the top, paint, top shape, the ground floor's openings (a
#      string across: W window, w lit window, D door), the upper windows ('' none; L lit), whether a stovepipe
#      shows behind it (its column as a share across the front)

FRONTS = {
    False: [
        dict(side='L', x0=-1, x1=9, m=-29, paint='white', top='flat', ground='DwW', ups='D', pipe=0.35),
        dict(side='L', x0=10, x1=17, m=-14, paint='yellow', top='flat', ground='WD', ups=''),
        dict(side='L', x0=18, x1=23, m=-16, paint='red', top='flat', ground='DW', ups='D'),
        dict(side='L', x0=24, x1=28, m=-13, paint='green', top='flat', ground='WD', ups='L'),
        dict(side='L', x0=29, x1=32, m=-15, paint='white', top='flat', ground='DW', ups='D'),
        dict(side='L', x0=33, x1=35, m=-12, paint='yellow', top='flat', ground='W', ups=''),
        dict(side='R', x0=40, x1=42, m=-14, paint='red', top='flat', ground='W', ups=''),
        dict(side='R', x0=43, x1=46, m=-11, paint='white', top='flat', ground='WD', ups=''),
        dict(side='R', x0=47, x1=54, m=-8, paint='green', top='flat', ground='Dw', ups='', pipe=0.95),
        dict(side='R', x0=55, x1=64, m=-31, paint='yellow', top='flat', ground='WDW', ups='DL', pipe=0.45),
    ],
}
FRONTS[True] = [dict(f) for f in FRONTS[False]]
FRONTS[True][0].update(m=-33)
FRONTS[True][1].update(m=-15)
FRONTS[True][-1].update(m=-36)

PAINT_STEP = {'white': 4.0, 'yellow': 4.4, 'red': 4.4, 'green': 4.4}

# ---- the sky


SKY = [(0, '#0E1648'), (10, '#14205C'), (20, '#1E2E74'), (25, '#2A3A84'), (29, '#3E4494'), (33, '#62529E'),
       (36, '#A877AE'), (39, '#E6A8BC'), (41, '#F6C6C8'), (63, '#F6C6C8')]


def sky_image():
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = col(pk.stops_colour(SKY, y))
    yy, xx = np.mgrid[0:N, 0:N] + 0.5
    d = np.hypot(xx - SUN[0], (yy - SUN[1]) * 1.25)
    g = np.exp(-(d / 6.5) ** 2) * 0.6 + np.exp(-(d / 3.5) ** 2) * 0.35
    g *= (yy > 26)
    im += (col('#FFD2D0') - im) * np.clip(g, 0, 1)[..., None]
    return im


def hills(x):
    """The row of the hills' crest behind the town: low and rounded, barely there in the fog."""
    return 37.0 - 2.2 * math.exp(-((x - 44) / 10.0) ** 2) - 1.0 * math.exp(-((x - 24) / 7.0) ** 2) \
        + 0.6 * math.sin(x / 3.1)


# ---- the static picture: colour and distance per pixel


class Canvas:
    def __init__(self):
        self.im = np.zeros((N, N, 3))
        self.dist = np.full((N, N), np.inf)      # how far each pixel's surface is (the near fronts 1)
        self.kind = np.full((N, N), '', dtype=object)

    def put(self, x, y, c, dist, kind='solid'):
        x, y = int(x), int(y)
        if 0 <= x < N and 0 <= y < N:
            self.im[y, x] = c
            self.dist[y, x] = dist
            self.kind[y, x] = kind


def paint_front(cv, f, art):
    """One false front, column by column: weatherboards to the vanishing point, a frosted cornice, windows, doors."""
    side, x0, x1, m, paint = f['side'], f['x0'], f['x1'], f['m'], f['paint']
    rp = 'yk_dawson_' + paint
    base = PAINT_STEP[paint]
    wide = max(1, x1 - x0)
    cols = [x for x in range(max(0, x0), min(N - 1, x1) + 1)]
    for x in range(x0, x1 + 1):
        if not 0 <= x < N:
            continue
        s = share(x)
        dist = 1.0 / max(0.05, s)
        u = (x - x0) / wide if side == 'L' else (x1 - x) / wide      # 0 at the front's near edge
        crown = line_y(x, m)
        if f['top'] == 'step' and 0.25 < u < 0.75:
            crown -= 2.0 * s
        top = int(math.floor(crown + 0.5))
        foot = int(math.floor(line_y(x, FOOT_M) + 0.5))
        for y in range(top, foot + 1):
            v = (y - EYE) / max(0.05, s)                 # m of this pixel
            board = math.floor(v / 2.6)
            st = base + 0.5 * (pk.noise(board, x0 + 7, 3) - 0.5) - (0.7 if (v % 2.6) < 2.6 * s * 0.45 else 0) * \
                (s > 0.35)
            st += 0.25 * (pk.vnoise(x, y, 3.0, x0) - 0.5)       # weathering
            cv.put(x, y, ramp(rp, st), dist)
        # the corner boards: a pale frosted edge at the front's near side, a shaded one at the far side
        edge_near = (x == x0) if side == 'L' else (x == x1)
        edge_far = (x == x1) if side == 'L' else (x == x0)
        if wide >= 4 and (edge_near or edge_far):
            for y in range(top + 1, foot + 1):
                cv.put(x, y, ramp(rp, base + (1.1 if edge_near else -1.2)), dist)
        # the cornice: a frosted lip, its shadow, a moulding
        cv.put(x, top, col('#EEF0FF') if s > 0.3 else ramp('yk_dawson_white', 4.4), dist)
        if s > 0.25:
            cv.put(x, top + 1, ramp(rp, base - 1.6), dist)
        if s > 0.5:                                      # the near fronts' cornice: a moulding over brackets
            cv.put(x, top + 2, ramp(rp, base + 0.9), dist)
            cv.put(x, top + 3, ramp(rp, base - (1.4 if x % 2 else 0.2)), dist)
    # the ground floor's openings: a shop window (lit or dark) and a door, along the front
    g = f['ground']
    n = len(g)
    for i, kind in enumerate(g):
        a, b = (i + 0.18) / n, (i + 0.82) / n
        for x in range(x0, x1 + 1):
            if not 0 <= x < N:
                continue
            u = (x - x0) / wide if side == 'L' else (x1 - x) / wide
            if not a <= u <= b:
                continue
            s = share(x)
            dist = 1.0 / max(0.05, s)
            if kind == 'D':
                y0, y1 = line_y(x, -2.5), line_y(x, FOOT_M)
            else:
                y0, y1 = line_y(x, -1.5), line_y(x, 6.5)
            y0, y1 = int(round(y0)), int(round(y1))
            for y in range(y0, y1 + 1):
                if kind == 'D':
                    c = ramp('yk_dawson_wood', 1.4 + (0.8 if y == y0 else 0))
                elif kind == 'w':
                    c = ramp('yk_dawson_window', 5.4 - 1.6 * (y - y0) / max(1, y1 - y0) + 0.4 * (y == y0))
                else:
                    c = ramp('yk_dawson_glass', 2.0 + (1.4 if y == y0 else 0) - 0.6 * (y - y0) / max(1, y1 - y0))
                cv.put(x, y, c, dist)
            if kind in 'Ww' and s > 0.3:
                cv.put(x, y1 + 1, col('#E4E8FA'), dist)          # the frosted sill
            if kind == 'D' and s > 0.3:
                cv.put(x, y0 - 1, ramp(rp, base + 1.4), dist)    # the door's head
    # the upper windows
    ups = f['ups']
    for i, kind in enumerate(ups):
        nu = len(ups)
        a, b = (i + 0.3) / nu, (i + 0.7) / nu
        for x in range(x0, x1 + 1):
            if not 0 <= x < N:
                continue
            u = (x - x0) / wide if side == 'L' else (x1 - x) / wide
            if not a <= u <= b:
                continue
            s = share(x)
            dist = 1.0 / max(0.05, s)
            y0, y1 = int(round(line_y(x, -13.5))), int(round(line_y(x, -6.5)))
            for y in range(y0, y1 + 1):
                if kind == 'L':
                    c = ramp('yk_dawson_window', 5.0 - 1.4 * (y - y0) / max(1, y1 - y0))
                else:
                    c = ramp('yk_dawson_glass', 1.8 + (1.6 if y == y0 else 0))
                cv.put(x, y, c, dist)
            cv.put(x, y0 - 1, ramp(rp, base + 1.2), dist)        # the hood
            cv.put(x, y1 + 1, col('#E4E8FA'), dist)              # the frosted sill


def paint_ground(cv):
    """The boardwalks along both rows, and the street's packed snow between them."""
    for x in range(N):
        s = share(x)
        if s < 0.02:
            continue
        dist = 1.0 / max(0.05, s)
        a, b, c = line_y(x, FOOT_M), line_y(x, EDGE_M), line_y(x, RISER_M)
        ia, ib, ic = int(round(a)), int(round(b)), int(round(c))
        for y in range(ia + 1, ib + 1):          # the planks, dusted with snow, joints across them
            joint = (x * 2 + (1 if x > VX else 0)) % max(2, int(round(4 * s + 1))) == 0 and s > 0.3
            st = 3.6 - 0.9 * joint + 0.3 * pk.vnoise(x, y, 2.0, 5)
            cv.put(x, y, ramp('yk_dawson_wood', st), dist)
            if pk.vnoise(x * 1.3, y, 2.5, 9) > 0.55:
                cv.put(x, y, ramp('yk_dawson_snow', 4.6 + 0.6 * pk.vnoise(x, y, 2.0, 3)), dist)
        cv.put(x, ib, ramp('yk_dawson_snow', 5.6), dist)           # snow along the front edge
        for y in range(ib + 1, ic + 1):                             # the front face, in shade
            cv.put(x, y, ramp('yk_dawson_wood', 1.4), dist)
    # the street: from the eye row down, between the boardwalks' front faces
    for y in range(EYE, N):
        d = y - EYE + 0.5
        dist = 9.0 / d
        for x in range(N):
            if cv.kind[y, x]:
                continue
            run = (x + 0.5 - VX) / d                    # the same all along one line to the vanishing point
            st = 3.4 + 0.5 * (pk.vnoise(run * 8, 1, 1.5, 7) - 0.5) + 0.4 * (pk.vnoise(x, y, 4.0, 5) - 0.5)
            st += 0.5 * min(1.0, d / 20)
            for r in (-1.15, -0.55, 0.45, 1.05):        # ruts
                if abs(run - r) < 0.07 + 0.3 / d:
                    st -= 0.9
            pink = math.exp(-(run / 0.55) ** 2) * (0.6 + 0.4 * min(1.0, 4 / d))
            c = ramp('yk_dawson_snow', st + 1.6 * pink)
            c = mixa(c, col('#FFC8D0'), 0.22 * pink)
            cv.put(x, y, c, dist, 'street')


def paint_sky_and_hills(cv):
    sky = sky_image()
    for y in range(N):
        for x in range(N):
            if not cv.kind[y, x]:
                cv.im[y, x] = sky[y, x]
    # the halo: a faint ring through the sun dogs, over the sky only
    yy, xx = np.mgrid[0:N, 0:N] + 0.5
    r = np.hypot(xx - SUN[0], yy - SUN[1])
    ring = np.exp(-((r - HALO) / 0.75) ** 2) * (yy < SUN[1] + 2.5)
    ring *= np.clip((yy - 17) / 9, 0.3, 1)          # faintest at its top, under the date
    sky_px = cv.kind == ''
    cv.im[sky_px] = mixa(cv.im[sky_px], col('#F4E6F4'), (0.22 * ring[sky_px])[:, None])
    # the hills
    for x in range(N):
        crest = hills(x)
        for y in range(int(math.floor(crest)), EYE + 1):
            if cv.kind[y, x] and cv.kind[y, x] != 'hill':
                continue
            a = min(1.0, max(0.0, y + 1 - crest))
            c = mixa(cv.im[y, x], col('#A69ABE'), 0.55 * a)
            cv.put(x, y, c, 14.0, 'hill')
    # the sun
    sx, sy, sr = SUN
    for y in range(int(sy - sr - 2), int(sy + sr + 2)):
        for x in range(int(sx - sr - 2), int(sx + sr + 2)):
            d = math.hypot(x + 0.5 - sx, y + 0.5 - sy)
            a = min(1.0, max(0.0, sr + 0.5 - d))
            if a > 0 and cv.kind[y, x] in ('', 'hill'):
                c = mixa(col('#FFB8C0'), col('#FFF4EC'), max(0.0, 1 - d / sr) ** 0.6)
                cv.im[y, x] = mixa(cv.im[y, x], c, a)


def fog_colour(x, y):
    """Ice fog: lilac in the shade, pink-white near the sun."""
    d = math.hypot(x + 0.5 - SUN[0], (y + 0.5 - SUN[1]) * 1.3)
    g = math.exp(-(d / 11.0) ** 2)
    return mixa(ramp('yk_dawson_fog', 3.0 - 0.6 * max(0, (y - 44) / 20)), col('#F8D4DA'), 0.7 * g)


FOG_X = np.zeros((N, N, 3))
for _y in range(N):
    for _x in range(N):
        FOG_X[_y, _x] = fog_colour(_x, _y)


def still_fog(dist):
    """How much the still ice fog hides a surface at a distance."""
    return 1.0 - np.exp(-np.where(np.isinf(dist), 99, dist - 1.0) / 3.4)


_STATIC = {}


def static(art):
    if art in _STATIC:
        return _STATIC[art]
    cv = Canvas()
    fronts = sorted(FRONTS[art], key=lambda f: -1.0 / max(0.05, share((f['x0'] + f['x1']) / 2)))
    for f in fronts:
        paint_front(cv, f, art)
    paint_ground(cv)
    paint_sky_and_hills(cv)
    solid = cv.kind != ''
    a = np.clip(still_fog(cv.dist), 0, 0.92) * solid
    im = mixa(cv.im, FOG_X, (0.85 * a)[..., None])
    _STATIC[art] = (im, cv)
    return _STATIC[art]


# ---- moving fog layers, on the beat: two slow bands drifting across the street's end

def fog_layer(s, art):
    """The drifting layers' alpha at step s: each pixel thickens and thins once or twice a loop."""
    yy, xx = np.mgrid[0:N, 0:N] + 0.5
    u = s / STEPS
    band1 = np.exp(-((yy - 39.5) / 2.6) ** 2)
    band2 = np.exp(-((yy - 31.0) / 2.0) ** 2) * 0.7
    band3 = np.exp(-((yy - 45.5) / 2.2) ** 2) * np.clip(1.0 - np.abs(xx - VX) / 34.0, 0, 1)
    w1 = 0.5 + 0.5 * np.cos(2 * np.pi * (xx / 32.0 - u) + 0.6 * np.sin(yy / 3.0))
    w2 = 0.5 + 0.5 * np.cos(2 * np.pi * (xx / 64.0 + u) + 1.3)
    w3 = 0.5 + 0.5 * np.cos(2 * np.pi * (xx / 32.0 + u) + 2.1 + 0.5 * np.sin(yy / 2.0))
    a = 0.36 * band1 * (0.35 + 0.65 * w1) + 0.24 * band2 * (0.3 + 0.7 * w2) + 0.30 * band3 * (0.3 + 0.7 * w3)
    if not art:
        a = a * np.clip((yy - 28.0) / 3.0, 0, 1)
    return a


def dog_level(s, i):
    """A sun dog's brightness at step s: it brightens and fades a little as the fog thins and thickens."""
    return 0.82 + 0.18 * math.cos(2 * math.pi * (s / STEPS - (0.15 if i == 0 else 0.55)))


def lay_dogs(im, s, cv):
    yy, xx = np.mgrid[0:N, 0:N] + 0.5
    for i, (dx, dy, side) in enumerate(DOGS):
        lv = dog_level(s, i)
        # the core: a soft upright oval, bright white-gold
        d = np.hypot((xx - dx) / 0.7, (yy - dy) / 2.2)
        core = np.exp(-d ** 2) * lv
        # a red edge towards the sun, a blue edge outside, and a faint tail away from it
        red = np.exp(-(np.hypot((xx - (dx - side * 1.0)) / 0.6, (yy - dy) / 2.2)) ** 2) * lv
        blue = np.exp(-(np.hypot((xx - (dx + side * 1.4)) / 0.8, (yy - dy) / 2.6)) ** 2) * lv
        tail = np.exp(-(np.hypot((xx - (dx + side * 3.5)) / 2.6, (yy - dy) / 1.0)) ** 2) * lv
        glow = np.exp(-(np.hypot((xx - dx) / 2.4, (yy - dy) / 4.4)) ** 2) * lv
        im[:] = mixa(im, col('#FFE6EA'), (0.45 * glow)[..., None])
        im[:] = mixa(im, col('#C4D6FF'), (0.6 * blue)[..., None])
        im[:] = mixa(im, col('#FFE8F0'), (0.30 * tail)[..., None])
        im[:] = mixa(im, col('#FF8C96'), (0.7 * red)[..., None])
        im[:] = mixa(im, col('#FFFCF0'), np.clip(1.6 * core, 0, 1)[..., None])


# ---- smoke: columns that rise straight up and spread flat in the cold

def pipes(art):
    out = []
    for f in FRONTS[art]:
        if 'pipe' not in f:
            continue
        x = int(round(f['x0'] + (f['x1'] - f['x0']) * f['pipe']))
        s = share(x)
        top = line_y(x, f['m'])
        if f['top'] == 'step':
            top -= 2.0 * s
        h = max(2, int(round(3 * s)))
        out.append((x, int(round(top)) - h, int(round(top)), s))
    return out


# each near column's cold layer: the row it spreads along, which way it drifts, how far
CAPS = {False: {2: (3.5, -1, 9.0), 59: (8.5, 1, 6.0)}, True: {2: (1.5, -1, 10.0), 59: (4.0, 1, 6.0)}}


def lay_smoke(im, s, art):
    """Each column rises straight from its stovepipe, widening a little as it climbs, then meets the cold layer and
    spreads flat into a soft cap that drifts a little to one side: the left one high, the right one lower, so the
    two never frame the clock. Density waves climb each column and run out along its cap, twice a loop."""
    for (px, ptop, pfoot, sh) in pipes(art):
        for y in range(ptop, pfoot):               # the stovepipe itself, dark, behind the front's top
            if 0 <= y < N:
                im[y, px] = mixa(ramp('yk_dawson_wood', 1.0), im[y, px], 0.3 * (1 - sh))
        if px in CAPS[art]:
            flat, drift, reach = CAPS[art][px]
        elif art:
            flat, drift, reach = ptop - max(3, int(round(9 * sh))), 1, 3.0 + 6 * sh
        else:
            continue
        rise = max(1.0, ptop - flat)
        for y in range(max(0, int(flat - 4)), ptop):
            up = ptop - y
            wide = 0.6 + 0.16 * min(up, rise)
            for x in range(max(0, int(px - reach * 2.2)), min(N, int(px + reach * 2.2 + 1))):
                column = math.exp(-((x - px) / wide) ** 2) * (0.85 - 0.3 * min(1.0, up / rise))
                column *= smoothstep((y - flat + 1.0) / 2.0)        # the column melts into its cap
                cx = px + drift * reach * 0.55
                th = 1.3 + 0.5 * pk.vnoise(x, px, 4.0, 41)
                cap = 0.5 * math.exp(-((y - flat + 0.3 * drift * (x - px) / max(1.0, reach)) / th) ** 2) \
                    * math.exp(-((x - cx) / reach) ** 2)
                a = max(column, cap)
                along = up if y > flat + 1 else rise + abs(x - px)
                a *= 0.82 + 0.18 * math.cos(2 * math.pi * (along / 8.0 - 2 * s / STEPS))
                if not art and y < 28:
                    if 10 <= x <= 54:
                        continue
                    a *= min(1.0, max(0.0, (9.5 - x) / 2.0 if x < 10 else (x - 54.5) / 2.0))
                if a > 0.02:
                    im[y, x] = mixa(im[y, x], col('#DCD8EC'), min(1.0, a))


# ---- the sign and its bracket (still), on the near-left front: a frosted arm, the blank board hung under it

ARM_Y = 35                      # the bracket's arm, the raven's perch
SIGN = (9, 37, 17, 40)          # the board: x0, y0, x1, y1 inclusive
HOOKS = (10, 16)


def lay_sign(im):
    x0, y0, x1, y1 = SIGN
    for x in range(7, x1 + 2):                     # the arm, from the front out over the boardwalk, frost on top
        im[ARM_Y, x] = col('#2A2C44')
        im[ARM_Y - 1, x] = mixa(im[ARM_Y - 1, x], col('#E8ECFF'), 0.55 if x > 7 else 0.3)
    im[ARM_Y + 1, 7] = col('#2A2C44')              # its fixing on the front, below the arm only
    im[ARM_Y + 2, 7] = col('#2A2C44')
    for hx in HOOKS:
        im[ARM_Y + 1, hx] = col('#3A3C58')
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            st = 3.2 + 0.5 * pk.vnoise(x, y, 2.0, 21) - (0.9 if x == x1 else 0) - (0.6 if y == y1 else 0)
            im[y, x] = ramp('yk_dawson_wood', st)
    for x in range(x0, x1 + 1):                    # frost along its top edge
        im[y0, x] = col('#E6EAFA') if x not in (x0, x1) else col('#B8BCDA')


# ---- the raven: hand-drawn poses, facing right; mirrored to face left. K black, D sooty, G the gloss, B the beak

RAVEN = {
    'sit': ['.....KK.',
            '....KKBB',
            '...KKK..',
            '.GKKKK..',
            'KKKKK...',
            'K..D....'],
    'caw': ['......B.',
            '.....KKB',
            '....KKK.',
            '...KKK.B',
            '.GKKKK..',
            'KKKKK...',
            'K..D....'],
    'fluff': ['.....KK.',
              '...KKKBB',
              '..KKKKK.',
              '.GKKKKK.',
              'KKKKKK..',
              'K...D...'],
    'lift': ['KK.....K.',
             '.KK...KK.',
             '..KKKKKBB',
             '..KKKK...',
             '...D.....'],
    'up': ['K......K.',
           '.K....KK.',
           '.KK..KK..',
           '..KKKKKBB',
           '..KKK....'],
    'down': ['KK.....KK',
             '.KKK.KKK.',
             '..KKKKKBB',
             '..KK.....'],
}
RAVEN_COL = {'K': '#0A0A18', 'D': '#30324C', 'G': '#28345E', 'B': '#16161E'}
PERCH = (11, ARM_Y)             # the raven's left column and the row its feet stand on (the arm)


def raven_sprite(pose, face):
    rows = RAVEN[pose]
    w = max(len(r) for r in rows)
    rows = [r.ljust(w, '.') for r in rows]
    if face < 0:
        rows = [r[::-1] for r in rows]
    return rows


# the story, a beat step at a time: pose, facing, left column, row of the sprite's foot (its last row)
def raven_at(s):
    px, py = PERCH
    perch = (px, py - 1)
    table = {
        3: ('caw', 1, px, py - 1), 4: ('caw', 1, px, py - 1), 6: ('caw', 1, px, py - 1),
        8: ('fluff', 1, px - 1, py - 1), 9: ('sit', 1, px, py - 1),
        10: ('lift', 1, px + 1, py - 2),
    }
    if s in table:
        return table[s]
    # out across the street below the sun, then back
    out = [(14, 'up', 36), (18, 'down', 38), (22, 'up', 40), (26, 'down', 40), (30, 'up', 41), (34, 'down', 41),
           (38, 'up', 40)]
    back = [(36, 'down', 39), (32, 'up', 39), (28, 'down', 38), (24, 'up', 38), (20, 'down', 37), (16, 'up', 36)]
    if 11 <= s <= 17:
        x, pose, y = out[s - 11]
        return (pose, 1, x, y)
    if 18 <= s <= 23:
        x, pose, y = back[s - 18]
        return (pose, -1, x, y)
    if s == 24:
        return ('lift', -1, px + 1, py - 2)
    if s in (25, 26):
        return ('sit', -1, px, py - 1)
    if s == 27:
        return ('fluff', 1, px, py - 1)
    return ('sit', 1) + perch


def lay_raven(im, s):
    pose, face, x0, yfoot = raven_at(s)
    rows = raven_sprite(pose, face)
    y0 = yfoot - len(rows) + 1
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in RAVEN_COL:
                x, y = x0 + i, y0 + j
                if 0 <= x < N and 0 <= y < N:
                    im[y, x] = col(RAVEN_COL[ch])


# ---- the walker: out of the yellow front's door, away down the boardwalk into the fog

# from behind, in a red parka with a pale fur ruff round the hood and dark trousers: sizes 7, 6, 5, 4 rows; two
# poses each (legs together, apart)
WALKER = {
    7: (['RR', 'HH', 'PP', 'Pp', 'Pp', 'LL', 'L.'], ['RR', 'HH', 'PP', 'Pp', 'Pp', 'LL', '.L']),
    6: (['RR', 'HH', 'PP', 'Pp', 'LL', 'L.'], ['RR', 'HH', 'PP', 'Pp', 'LL', '.L']),
    5: (['RR', 'HP', 'Pp', 'LL', 'L.'], ['RR', 'HP', 'Pp', 'LL', '.L']),
    4: (['RR', 'Pp', 'Pp', 'LL'], ['RR', 'Pp', 'Pp', 'L.']),
}
WALKER_COL = {'R': '#DCD6E4', 'H': '#B02C34', 'P': '#E0383C', 'p': '#9C2234', 'L': '#1E2240'}
DOOR_X = 15                      # the door's column on the yellow front


def walker_at(s):
    """(left column, size, pose, alpha) at step s, or None."""
    if s < 2 or s > 24:
        return None
    z0, z1 = 1.0 / share(DOOR_X), 1.0 / share(31)
    t = (s - 3) / 20.0
    z = z0 + (z1 - z0) * max(0.0, t)
    sh = 1.0 / z
    x = int(round(VX - VX * sh))
    size = max(4, min(7, int(round(FOOT_M * sh))))
    a = 0.55 if s == 2 else 1.0
    a *= 1.0 - smoothstep((s - 18) / 6.0)
    return x, size, s % 2, a


def lay_walker(im, s):
    st = walker_at(s)
    if not st:
        return
    x0, size, pose, a = st
    rows = WALKER[size][pose]
    foot = int(round(line_y(x0, FOOT_M))) + 1
    y0 = foot - len(rows)
    fog = still_fog(np.array(1.0 / share(x0)))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in WALKER_COL:
                x, y = x0 + i, y0 + j
                c = mixa(col(WALKER_COL[ch]), FOG_X[y, x], 0.6 * float(fog))
                im[y, x] = mixa(im[y, x], c, a)
    # breath: a small puff beside the hood, rising and thinning, every second step
    if 3 <= s <= 20:
        ph = s % 2
        bx, by = x0 + 2, y0 + (0 if ph == 0 else -1)
        for (dx, dy, w) in ((0, 0, 0.55), (1, 0, 0.3)) if ph == 0 else ((0, 0, 0.3), (1, -1, 0.2), (1, 0, 0.25)):
            x, y = bx + dx, by + dy
            if 0 <= x < N and 0 <= y < N:
                im[y, x] = mixa(im[y, x], col('#F2F0FA'), w * a)


# ---- a frame

def frame_at(s, art):
    base, cv = static(art)
    im = base.copy()
    lay_smoke(im, s, art)
    a = fog_layer(s, art)
    im = mixa(im, FOG_X, a[..., None])
    lay_dogs(im, s, cv)
    lay_sign(im)
    lay_walker(im, s)
    lay_raven(im, s)
    if not art:                         # nothing changes beside the clock
        ref = _REF.get(art)
        if ref is not None:
            im[:28, 10:55] = ref[:28, 10:55]
    return np.clip(im, 0, 255)


_REF = {}
_FILM = {}


def film(art):
    if art in _FILM:
        return _FILM[art]
    _REF[art] = None
    _REF[art] = frame_at(0, art)
    steps = [frame_at(s, art) for s in range(STEPS)]
    out = np.stack([steps[beat(k)] for k in range(FRAMES)])
    _FILM[art] = out
    return out


def frame(k, art):
    return film(art)[k]


def paint(v):
    frames = film(v.art).round()
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in frames], 'street')


if __name__ == '__main__':
    keep = {pk.stops_colour(SKY, y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'twilight': SKY[:5]}, keep=keep)
    pk.finish(problems, code)
