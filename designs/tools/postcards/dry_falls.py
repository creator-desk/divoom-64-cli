"""dry-falls: Dry Falls, in the Washington series.

The picture. Dry Falls in late spring, seen from high over the opposite rim: a cliff of dark basalt more than three miles
wide, where the floods of the last Ice Age once poured over. It is one long scalloped wall: a great horseshoe bay left of
the middle, a blunt headland, and part of a smaller bay that runs off the right edge, so it looks like a giant waterfall
with no water. One crisp pale row marks the lip. Two lava flows show in the wall, in upright columns of unlike widths, with a
pale broken ledge between them, and paler streaks run down from the lip where the water once fell. Low sun from the
left reaches round the curve: violet on the side nearest the sun, then brown-violet, rose and rust, and tan on the headland.
Grey-brown fans of fallen rock, lit along their tops, lie at the foot. A level plateau of sagebrush and dry grass runs on top
to a blue horizon, and three level pools of unlike sizes lie on the floor, the largest under the great horseshoe.

The story, once a loop (48 frames at 200 ms), on the series' shared three-frame beat (`beat`), so there are 32 poses.
American white pelicans, three in the art version and two on the face, soar past in a loose line. They come in along the
wall, tilt together toward us and then away, and sail out on the right; then they come in again from the left. As they
turn, a silver gleam crosses each pool, and the shadow of a cloud slides over the cliff once, from left to right.

How it is drawn. The land is a small model in metres: a lip cut by the bays (`out`), and a stair of two flows with a ledge,
and hand-placed fans at its foot (`ground`, `fans`). `along` measures the way along the cliff, so columns, streaks and fans run
straight down. Each ray finds what it meets (`look`), and a pixel takes the one material most of its rays meet (`land`), as
a step of that material's ramp; the wall has one ramp from violet to pale gold. The cloud's shadow and the gleam are only
steps up or down a ramp, so nothing greys. The pools and reeds are laid by hand, row by row.
The pelicans are drawn by hand: long wings on one slanting line, white inside and slate at the ends, a darker slate over lit
ground and a paler one over shade.

The face has the same land from lower down, with the horizon under the date and the birds low over the bays.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'dry-falls'
FRAMES, SPEED = 48, 200
META = {"title": "Dry Falls", "category": "nature",
        "description": "White pelicans soar past Dry Falls, the huge dry cliff in Washington where an Ice Age flood once "
                       "poured over, with small blue lakes at its foot. #washington #dryfalls #pixelart"}
# the series' pair, for a pale sky, and the lowest relative luminance behind it
TEXT = ('#0A2440', '#520832')
TEXT_MIN_LUMA = 0.275

pk.register_ramps({
    # from the series' opener
    'wa_sky': pk.make_ramp(['#39508E', '#5580BE', '#82B0DC', '#B2D2EA', '#DCE8E6', '#FAEDC6', '#FFE39C']),
    'wa_cloud': pk.make_ramp(['#3A3868', '#5C5C94', '#8486BA', '#AEB0D8', '#D6D2E6', '#F8EADC', '#FFF8E8']),
    # basalt from shade to sun: violet, brown-violet, rose-brown, rust, tan, pale gold
    'wa_dry_wall': pk.make_ramp(['#221B42', '#41335C', '#644864', '#8E5C5C', '#B87A58', '#DCAA74', '#F8DEAC']),
    # fallen rock: warm grey-brown to pale sand
    'wa_dry_scree': pk.make_ramp(['#35283C', '#5A474E', '#837068', '#AC957F', '#D4BE9A', '#F4E4C0']),
    # the plateau and the floor in late spring: sagebrush green-grey to dry gold grass
    'wa_dry_sage': pk.make_ramp(['#1E2E48', '#375058', '#5C7A66', '#93A272', '#CCC288', '#F4E4A8']),
    # the plunge pools: deep blue, clear blue, teal, silver light
    'wa_dry_pool': pk.make_ramp(['#0C2C74', '#10509C', '#1482B8', '#2CB4C8', '#86DEDC', '#F0FAEC']),
    # reeds round them
    'wa_dry_reed': pk.make_ramp(['#12363E', '#1E6044', '#46924A', '#90C058', '#DCEA88']),
})


# ---- helpers shared with the series

def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop
YY, XX = np.mgrid[0:N, 0:N].astype(float)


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
    return np.round(np.asarray(step, float) * per) / per


def luminance(im):
    """Relative luminance of an array of colours."""
    a = np.asarray(im, float) / 255
    return np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4) @ np.array([0.2126, 0.7152, 0.0722])


# ---- the land, in metres: x to the right, z away from us, the lake floor at height 0

HIGH = 165.0                          # the plateau's height over the floor
FRONT = 430.0                         # how far off the headlands stand
# the horseshoe bays the flood cut back into the plateau: (middle x, middle z, half width, how far back they reach)
# one great horseshoe, and part of a smaller one that runs off the panel
BAYS = [(-62, 450, 148, 205), (292, 455, 112, 105)]
# the wall's stair: (metres out from the lip, share of the height): two lava flows with a ledge between
STAIR = [(-900, 1.0), (0, 1.0), (3, .74), (11, .71), (16, .10), (18, 0), (3000, 0)]
# dry streaks where the water once ran, round the great horseshoe: (turn from due right in degrees, half width in degrees,
# share of the height where each ends)
STREAKS = [(28, 3.0, .50), (52, 5.0, .30), (71, 2.4, .60), (93, 6.0, .28), (117, 3.0, .48), (139, 5.0, .36), (161, 2.6, .58)]
# the plunge pools, laid by hand, level and unlike: rows of (row, first column, last column); and the reeds on their far
# shores: (row, first column, last column)
POOLS = {True: [[(40, 18, 25), (41, 16, 29), (42, 15, 31), (43, 17, 31), (44, 19, 28)],
                [(57, 52, 56), (58, 49, 60), (59, 51, 61), (60, 53, 57)], [(59, 5, 9), (60, 4, 7)]],
         False: [[(49, 20, 26), (50, 18, 30), (51, 19, 31), (52, 21, 27)],
                 [(59, 46, 50), (60, 44, 53), (61, 47, 54)], [(59, 14, 17), (60, 13, 16)]]}
REEDS = {True: [(39, 18, 20), (39, 22, 22), (40, 16, 17), (40, 27, 28), (56, 53, 54), (57, 50, 51), (58, 6, 7)],
         False: [(48, 20, 21), (49, 18, 19), (49, 28, 29), (58, 47, 48), (59, 44, 45), (58, 15, 16)]}
# toward the sun: low on the left, a little behind us
SUN = np.array([-0.68, 0.46, -0.57])
# the eye: the panel's column and row of the vanishing point, its height, and how many pixels a metre is at 1 m
VIEW = {True: dict(vx=31.0, vy=7.0, eye=285.0, f=64.0), False: dict(vx=31.0, vy=26.0, eye=240.0, f=53.0)}


def out(x, z):
    """How many metres a place stands out from the cliff's lip (below 0: on the plateau). The bays meet in headlands."""
    d = FRONT + np.interp(x, [-260, -200, 90, 150], [0, 0, 0, 14]) - z
    bay = np.full(np.shape(d), -999.0)
    for cx, cz, r, deep in BAYS:
        bay = np.maximum(bay, r - np.hypot(x - cx, np.maximum(0, z - cz) * r / deep))
    d = np.where((d > 0) & (bay > 0), np.hypot(d, np.maximum(bay, 0)), np.maximum(d, bay))      # round a headland's corner
    return d + 12 * (vn(x, z, 38, 3) - 0.5) + 2.0 * (vn(x, z, 12, 4) - 0.5)


def along(x, z):
    """Metres along the foot of the cliff, so that columns, streaks and fans all run straight down: below 0 round the great
    horseshoe, above 0 on the headland and round the second bay. And the turn round the horseshoe in degrees (0 due right,
    90 at the back, 180 due left; -1 outside it)."""
    cx, cz, wide, deep = BAYS[0]
    inner = np.degrees(np.arctan2(np.maximum(0, z - cz) * wide / deep, x - cx))
    mine = np.abs(x - cx) < wide + 6
    bx, bz, bw, bd = BAYS[1]
    other = (np.pi - np.arctan2(np.maximum(0, z - bz) * bw / bd, x - bx)) * bw
    right, left = cx + wide + 6, cx - wide - 6
    way = np.where(x > bx - bw, bx - bw - right + other, x - right) + 70
    way = np.where(x < cx, x - left - 628, way)
    toward = np.maximum(0, FRONT - z)                                     # round the headlands' corners the streaks fan out
    corner = np.where(x > cx, 45 * np.arctan2(toward, np.maximum(1, right - x)), -45 * np.arctan2(toward, np.maximum(1, x - left)))
    return np.where(mine, -3.1 * inner + corner, way), np.where(mine, inner, -1.0)


# the fans of fallen rock, placed by hand: (metres along the cliff, share of its height where each begins)
FANS = [(-670, .30), (-600, .24), (-530, .33), (-455, .18), (-385, .37), (-318, .17), (-262, .27), (-205, .15), (-140, .33), (-62, .22), (36, .34), (112, .20),
        (175, .31), (250, .22), (325, .36)]


def fans(x, z, d):
    """The height of the fallen rock: unlike fans, each rising to a point against the wall."""
    way, _ = along(x, z)
    top = np.full(np.shape(x), 0.07)
    for at, share in FANS:
        top = np.maximum(top, share - 0.0031 * (np.hypot(way - at, 16) - 16))
    return np.where(d < 85, HIGH * top - 0.80 * np.maximum(0, d - 14), 0)


def ground(x, z):
    d = out(x, z)
    return np.maximum(HIGH * np.interp(d, *zip(*STAIR)), np.where(d > 10, fans(x, z, d), 0)), d


STRIDE = 1.0011                       # each step along a ray; a longer one leaves spikes along the lip
FINE = 5                              # rays a pixel side


def look(art):
    """Where each ray meets the land: its x, z (z = inf for the sky)."""
    V = VIEW[art]
    s = (np.arange(N * FINE) + 0.5) / FINE
    X, Y = np.meshgrid(s, s)
    dx, dy = (X - V['vx']) / V['f'], (V['vy'] - Y) / V['f']
    Z = np.full(X.shape, np.inf)
    open_ = dy < 0.02
    z = 285.0
    while z < 780:
        h, _ = ground(dx * z, z)
        hit = open_ & (h >= V['eye'] + dy * z)
        Z[hit] = z
        open_ &= ~hit
        z *= STRIDE
    far = open_ & (dy < -1e-4)                                            # the plateau runs level to the horizon
    Z[far] = (HIGH - V['eye']) / dy[far]
    return dx * np.where(np.isfinite(Z), Z, 0), Z, Y


def lit(x, z, h):
    """How much sun the land takes, 0-1. Wide slopes, so that a small flute never blots it out. The light wraps round the
    curve of a bay: only rock that faces right away from the sun, or lies close under the sunward wall, is in full shade."""
    e = 7.0
    gx = (ground(x + e, z)[0] - ground(x - e, z)[0]) / (2 * e)
    gz = (ground(x, z + e)[0] - ground(x, z - e)[0]) / (2 * e)
    lam = (-gx * SUN[0] + SUN[1] - gz * SUN[2]) / np.sqrt(1 + gx ** 2 + gz ** 2)
    blocked = np.zeros(x.shape)
    for rise in (0.75, 1.0, 1.3, 1.7):                                    # a soft edge to the cast shade
        dark = np.zeros(x.shape, bool)
        for q in np.arange(6, 170, 8.0):
            dark |= ground(x + SUN[0] * q, z + SUN[2] * q)[0] > h + rise * q + 2
        blocked += dark / 4
    return ease((lam + 0.35) / 1.2) * (1 - 0.62 * blocked)


RAMP = ['wa_sky', 'wa_dry_sage', 'wa_dry_wall', 'wa_dry_scree', 'wa_dry_pool', 'wa_dry_reed']
SKY, SAGE, ROCK, SCREE, POOL, REED = range(6)


def land(art):
    """The land as a ramp and a step for each pixel: one material a pixel, the one most of its rays meet."""
    x, Z, Y = look(art)
    seen = np.isfinite(Z)
    z = np.where(seen, Z, 5000.0)
    h, d = ground(x, z)
    near = seen & (z < 1200)
    sun = np.where(near, lit(x, np.where(near, z, 500), h), SUN[1])
    share = h / HIGH
    kind, step = np.full(x.shape, SKY), np.zeros(x.shape)
    # the plateau: sage over dry grass, darker just behind the lip's pale worn edge
    top = seen & (d <= 0.5)
    mile = np.clip((z - 560) / 1500, 0, 1)
    s = 6.0 + 2.2 * (vn(x * 0.4, z * 0.22, 26, 11) - 0.5) + 1.4 * mile
    s = np.where((vn(x, z * 0.45, 28, 12) > 0.72) & (z < 900), 3.4, s)
    s = np.where(d > -70, np.minimum(s, 5.0), s)
    kind, step = np.where(top, SAGE, kind), np.where(top, s, step)
    # the wall: upright columns in unlike groups (noise in plan, so each runs straight down), a pale broken ledge between
    # the two flows with a dark line under it, and the dry streaks
    heaped = fans(x, z, d) >= h - 0.5
    wall = seen & (d > 0.5) & ~(heaped & (d > 10))
    way, turn = along(x, z)
    flat = 0 * way
    group = vn(way, flat, 60, 27)
    col = (vn(way, flat, 24, 21) - 0.5) * (0.6 + 1.6 * group) + (vn(way, flat, 11, 22) - 0.5) * (1.5 - 1.0 * group)
    tier = share + 0.04 * (vn(x, z, 70, 25) - 0.5)
    whole_ = vn(x, z, 30, 28) > 0.24
    bed = np.interp(tier, [0, .52, .56, .62, .64, .655, .74, .76, .90, 1], [-.3, 0, -.9, -1.5, -1.5, 2.4, 2.4, .3, .1, -.5])
    bed = np.where((bed > 1) & ~whole_, 0.2, bed)
    dry = np.zeros(x.shape)
    for at, half, end in STREAKS:
        fall = np.clip((share - end) / (1.02 - end), 0, 1)
        dry = np.maximum(dry, np.exp(-((turn - at) / half) ** 2) * np.where(fall > 0, 0.35 + 0.65 * fall, 0))
    round_ = np.where(turn >= 0, ease((168 - turn) / 120), sun)            # the light goes round the curve of the great bay
    e = 9.0                                                               # elsewhere it goes by the way the wall faces
    nx, nz = out(x + e, z) - out(x - e, z), out(x, z + e) - out(x, z - e)
    face = (nx * SUN[0] + nz * SUN[2]) / np.maximum(np.hypot(nx, nz) * np.hypot(SUN[0], SUN[2]), 1e-6)
    sun = np.where(wall, np.where(turn >= 0, round_, ease((face + 0.45) / 1.2)), sun)
    # a pale ledge over a pale column would make a cross: it breaks off there, and is fainter in full sun
    shine = np.where((col > 0.40 - 0.30 * ease(sun / 0.5)) | (dry > 0.25), 0, 1.35 - 0.75 * ease((sun - 0.45) / 0.25))
    bed = np.where(bed > 1, bed * shine, np.where(bed < -1, bed * np.where((col < -0.12) | (dry > 0.25), 0.3, 0.75), bed))
    s = 1.0 + 5.3 * sun + 2.1 * col + bed + 2.4 * dry * (1.1 - 0.5 * sun)
    kind, step = np.where(wall, ROCK, kind), np.where(wall, s, step)
    # the fallen rock, lit along its top edge, in streaks that run down each fan
    edge_ = 3 + 15 * vn(way, 0.2 * d, 23, 37) * (d > 30)                 # grass climbs the foot of the fans unevenly
    heap = seen & heaped & (d > 10) & (h > edge_)
    crest = ease((h / np.maximum(fans(x, z, np.full(x.shape, 14.0)), 1) - 0.70) / 0.2)
    s = 2.6 + 3.6 * sun + 2.3 * (vn(way, 0.25 * d, 19, 31) - 0.5) + 1.6 * (vn(way, 0.2 * d, 9, 32) - 0.5) + 1.9 * crest
    kind, step = np.where(heap, SCREE, kind), np.where(heap, s, step)
    # the floor: spring grass and low rock, and the pools
    low = seen & (h <= edge_) & (d > 10)
    s = 7.0 + 2.4 * (vn(x * 0.8, z * 0.5, 26, 33) - 0.5) + 1.2 * (vn(x, z, 8, 34) - 0.5)
    kind, step = np.where(low, SAGE, kind), np.where(low, s - 2.0 * ease((0.45 - sun) / 0.3), step)
    # one material a pixel
    cell = lambda a: a.reshape(N, FINE, N, FINE).transpose(0, 2, 1, 3).reshape(N, N, -1)
    K, S, G, ZZ, XW = cell(kind), cell(step), cell(sun), cell(z), cell(x)
    votes = np.stack([(K == i).sum(-1) for i in range(len(RAMP))], -1)
    main = votes.argmax(-1)
    mine = K == main[..., None]
    mean = lambda a: (a * mine).sum(-1) / mine.sum(-1)
    col_ = (main == ROCK).argmax(0)                                       # the lip without single notches
    smooth = np.median(np.stack([np.roll(col_, i) for i in (-1, 0, 1)]), 0).astype(int)
    tones = mean(S)
    for X in range(1, N - 1):
        if smooth[X] > col_[X]:
            main[col_[X]:smooth[X], X], tones[col_[X]:smooth[X], X] = SAGE, 5.0
        elif smooth[X] < col_[X]:
            main[smooth[X]:col_[X], X], tones[smooth[X]:col_[X], X] = ROCK, tones[col_[X], X]
    beside = np.max(np.stack([np.roll(tones, m, (0, 1)) for m in ((0, 1), (0, -1), (1, 0), (-1, 0))]), 0)
    tones = np.where((main == ROCK) & (tones > beside + 0.4), beside, tones)                  # no lone bright crumb on the wall
    water, reed = np.zeros((N, N), bool), np.zeros((N, N), bool)
    for rows in POOLS[art]:
        for y, a, b in rows:
            water[y, a:b + 1] = True
    for y, a, b in REEDS[art]:
        reed[y, a:b + 1] = True
    reed &= ~water
    shore = ~(np.roll(water, 1, 0) & np.roll(water, -1, 0) & np.roll(water, 1, 1) & np.roll(water, -1, 1))
    main, tones = np.where(water, POOL, main), np.where(water, np.where(shore, 5.2, 3.2), tones)
    edge = np.zeros((N, N), bool)                                         # the lip: one crisp pale row that follows the curve
    for a, b in ((-1, 0), (0, 1), (0, -1)):
        edge |= np.roll(main == ROCK, (a, b), (0, 1))
    edge &= (main == SAGE) & (YY < VIEW[art]['vy'] + 24) & (np.cumsum(main == ROCK, 0) == 0)
    tone = np.where(reed, 5.4 + 2.5 * (vn(XX, YY, 1.7, 36) - 0.5), tones)
    tone = np.where(edge, 9.9, tone)
    main = np.where(reed, REED, main)
    return dict(kind=main, step=tone, z=mean(np.minimum(ZZ, 4000)), x=mean(np.where(ZZ < 4000, XW, 0)))


HAZE = ('#9DB9D0', '#C4D4DE')


def paint_land(L, lift=0.0):
    """The land's colours, with steps of light added along each material's own ramp, and haze with distance."""
    im = np.zeros((N, N, 3))
    for i, name in enumerate(RAMP):
        on = L['kind'] == i
        im[on] = colours(name, whole(np.clip(L['step'] + lift, 0.3, 9.7), 2))[on]
    a = whole(0.72 * ease((L['z'] - 640) / 2300), 10)[..., None]
    on = L['kind'] != SKY
    im[on] = (im * (1 - a) + arr(HAZE[0]) * a)[on]
    return im


# ---- the sky: pale and rinsed, with a low line of blue tableland and soft cloud

SKIES = {True: [(0, 2.6), (8, 6.4)], False: [(0, 2.6), (10, 3.6), (20, 5.0), (26, 6.8)]}
# the far tableland's crest: (column, rows above the horizon)
CREST = [(0, 1.4), (9, 1.6), (14, 0.6), (28, 0.6), (35, 1.5), (45, 1.6), (53, 0.7), (63, 1.0)]
# puffs of cloud: (x, y, half width, half height)
CLOUDS = {True: [(44, 3.4, 6, 2.4), (50, 2.4, 5, 3.2), (57, 3.4, 6, 2.2), (8, 1.2, 8, 1.6), (15, 1.6, 5, 1.2)],
          False: [(0, 16, 6, 3.4), (5, 17.4, 4, 2.0), (61, 3, 5, 3.2), (56.6, 4.4, 3, 1.6), (64, 5, 5, 2)]}


def sky(art):
    im = colours('wa_sky', whole(np.interp(YY, *zip(*SKIES[art])), 3))
    top, tone = np.zeros((N, N), bool), np.zeros((N, N))
    for cx, cy, a, b in CLOUDS[art]:                                      # level bases, pale rounded crowns, lit from the left
        v = YY - cy
        t = np.hypot((XX - cx) / a, np.where(v > 0, v / (0.45 * b), v / b))
        on = t < 1
        tone = np.where(on, np.maximum(tone * top, 7.6 - 1.5 * v / b - 0.8 * (XX - cx) / a), tone)
        top |= on
    im[top] = colours('wa_cloud', whole(np.clip(tone, 5.4, 9.6)))[top]
    row = VIEW[art]['vy'] - (np.round(np.interp(XX, *zip(*CREST))) if art else 1)   # one level row on the face, clear of the date
    on = (YY >= row) & (YY < VIEW[art]['vy'] + 1)
    im[on] = arr('#86A6C6')
    return im


# ---- the pelicans: each pose drawn by hand, heading right, the head drawn back and the bill low on the breast. The long
# wings lie on one slanting line, white inside and slate at the ends (k, its leading edge e)

BIRD = {'level': ['..........eek',
                  '........wwkk.',
                  '.....WWWww...',
                  '..twwwwHoo...',
                  '..wwwww..o...',
                  'ekww.........',
                  'kk...........'],
        'toward': ['.........ee.',
                   '........wkk.',
                   '.......WWw..',
                   '.....WWWw...',
                   '..twwwwHoo..',
                   '...wwww..o..',
                   '..www.......',
                   '.eww........',
                   'ekk.........',
                   'k...........'],
        'away': ['ee...........',
                 'kkwww........',
                 '...wwwww.....',
                 '..twwwwwHooo.',
                 '....wWWW.....',
                 '......WWWW...',
                 '.........WWke',
                 '...........kk'],
        # the farther birds
        'far level': ['.......ee.',
                      '.....wwk..',
                      '...wwww...',
                      '.twwwHoo..',
                      '.www......',
                      'ek........'],
        'far toward': ['.......e.',
                       '......wk.',
                       '....www..',
                       '.twwwHoo.',
                       '..www....',
                       '.ww......',
                       'ek.......'],
        'far away': ['ee........',
                     '.kwww.....',
                     '...www....',
                     '.twwwwHoo.',
                     '....WWW...',
                     '......WWk.',
                     '........ke']}
INK = {'W': '#DCE1F2', 'w': '#FFFCF0', 't': '#C9CDE6', 'H': '#FFEBB8', 'o': '#FF9A2A'}
ENDS = {False: {'k': '#39406A', 'e': '#5C6690'}, True: {'k': '#7480AC', 'e': '#B4BEDC'}}      # over lit ground, over shade
# the flock: (poses behind the first, rows below its path, poses late in turning, small)
FLOCK = {True: [(0, 0, 0, ''), (4.0, -5, 1, 'far '), (6.9, 6, 2, 'far ')], False: [(0, 0, 0, ''), (4.6, 4, 1, 'far ')]}
# the first bird's path, (pose, column, row) of its middle: in along the wall, up in a turn over the headland, and out
PATH = {True: [(-18, -44, 30), (-10, -8, 29), (-5, 15, 27), (0, 37, 24), (4, 50, 20), (8, 63, 16), (12, 78, 13), (40, 190, 10)],
        False: [(-18, -44, 39), (-10, -8, 38), (-5, 15, 37), (0, 37, 36), (4, 50, 36), (8, 63, 34), (12, 78, 32), (40, 190, 30)]}


def flock(art, p):
    """Where each bird is at pose p and how it holds its wings: (column, row, pose)."""
    out_ = []
    t, xs, ys = zip(*PATH[art])
    for late, up, lag, small in FLOCK[art]:
        q = p - late
        if q > 14:
            q -= BEATS
        x, y = np.interp(q, t, xs), np.interp(q, t, ys) + up * (1 if art else 0.65)
        a = (p - BEATS if p > 20 else p) - 0.2 * lag                        # they tilt together, a moment apart
        pose = 'level' if a < 0.5 else 'toward' if a < 4.5 else 'away' if a < 9 else 'level'
        out_.append((int(round(x)), int(round(y)), small + pose))
    return out_


def pelicans(im, art, p):
    for x, y, pose in reversed(flock(art, p)):
        rows = BIRD[pose]
        cells = [(x - len(rows[0]) // 2 + i, y - len(rows) // 2 + j, ch) for j, r in enumerate(rows) for i, ch in enumerate(r) if ch != '.']
        cells = [(a, b, ch) for a, b, ch in cells if 0 <= a < N and 0 <= b < N]
        ink = {}
        for half in (-1, 1):                                              # each wing's end in the slate that shows on the rock there
            under = [im[b, a] @ np.array([0.299, 0.587, 0.114]) for a, b, ch in cells if ch in 'ke' and (a - x) * half > 0]
            ink[half] = ENDS[bool(under) and float(np.mean(under)) < 92]
        for a, b, ch in cells:
            im[b, a] = arr(INK[ch] if ch in INK else ink[1 if a > x else -1][ch])


# ---- the film

def shadow(L, p, art):
    """A cloud's shadow on the land at pose p, in ramp steps: three soft rounds that cross from left to right once."""
    u = ((p + 2) % BEATS) / BEATS
    cx = -760 + 1560 * u
    a = np.zeros((N, N))
    for dx, dz, r, rz in ((0, 500, 170, 130), (-120, 430, 120, 100), (60, 640, 150, 160)):
        a = np.maximum(a, 1 - np.hypot((L['x'] - cx - dx) / r, (L['z'] - dz) / rz))
    deep = np.where(L['kind'] == ROCK, np.clip(0.45 * L['step'], 0.6, 2.6), 2.2)
    deep = np.where(L['kind'] == POOL, 1.2, deep)
    a = ease(a / 0.55) * (L['z'] < 1500)
    if not art:
        a = np.where((YY < 29) & (XX > 8) & (XX < 56), 0, a)
    return -whole(a * deep, 2)


def gleam(L, p, art):
    """The pools catch the light as the birds turn over them: a silver patch crosses each once, steps of its own ramp."""
    out_ = np.zeros((N, N))
    for i, rows in enumerate(POOLS[art]):
        u = (p - (2 + 3.5 * i)) / 15
        if 0 < u < 1:
            first, last = min(a for _, a, _ in rows), max(b for _, _, b in rows)
            half = (last - first + 1) / 2
            mid = first + 2 * half * u
            d = np.hypot((XX - mid) / (0.6 * half + 1), (YY - np.mean([y for y, _, _ in rows])) / (0.8 * len(rows)))
            here = np.abs(XX - first - half) < half + 2
            out_ = np.maximum(out_, 3.4 * np.sin(np.pi * u) * ease(1.2 - d) * here)
    return np.where(L['kind'] == POOL, whole(out_, 2), 0)


_STILL = {}


def frame_at(p, art):
    if art not in _STILL:
        L = land(art)
        _STILL[art] = L, sky(art)
    L, above = _STILL[art]
    im = paint_land(L, shadow(L, p, art) + gleam(L, p, art))
    on = L['kind'] == SKY
    im[on] = above[on]
    hill = (YY == VIEW[art]['vy']) & ~on
    im[hill] = (im[hill] + arr('#86A6C6')) / 2
    pelicans(im, art, p)
    return im


def paint(v):
    frames = []
    for k in range(FRAMES):
        im = np.clip(np.round(frame_at(beat(k), v.art)), 0, 255)
        if not v.art:
            behind = luminance(im[4:25, 10:55]).min()
            assert behind >= TEXT_MIN_LUMA, behind
        frames.append({(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)})
    pk.press(v, frames, 'pelicans')


if __name__ == '__main__':
    ground_ = {'the sky': [(r, pk.shade('wa_sky', s)) for r, s in SKIES[False]]}
    _, problems, code = pk.build(SLUG, paint, META, FRAMES, SPEED, text=TEXT, skies=ground_, keep=sorted(set(INK.values()) | {c for e in ENDS.values() for c in e.values()}))
    pk.finish(problems, code)
