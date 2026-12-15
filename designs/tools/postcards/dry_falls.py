"""dry-falls: Dry Falls, in the Washington series.

The picture. Dry Falls in late spring, seen from high over the opposite rim: a cliff of dark basalt more than three miles
wide, where the floods of the last Ice Age once poured over. Its lip swings back in two great horseshoe bays with a blunt
headland between them, so it looks like a giant waterfall with no water. Two lava flows show in the wall, each in upright
columns, with a ledge between them; below, fallen rock runs down in long fans. Low sun from the left lights the
headland and the inner walls on the right in umber, rust and pale gold, and leaves the rest of each bay in violet shade.
A level plateau of sagebrush and dry grass runs on top to a blue horizon. Three small plunge pools, deep blue with a
teal edge and green reeds, lie on the floor at the foot.

The story, once a loop (48 frames at 200 ms), on the series' shared three-frame beat (`beat`), so there are 32 poses.
Three American white pelicans soar past in a loose line. They come in along the shaded wall, tilt together over the second
bay with their white backs toward us, rise over the rim and sail out on the right; then they come in again from the left.
As they turn, a silver gleam crosses each pool, and the shadow of a cloud slides over the cliff once, from left to right.

How it is drawn. The land is a small model in metres: a lip cut by the bays (`out`), and a stair of two flows, a ledge
and fallen rock at its foot (`ground`). Each ray finds what it meets (`look`), `lit` gives the sun and the cast shade, and a
pixel takes the one material most of its rays meet (`land`), in whole steps of that material's ramp. So the cloud's
shadow and the gleam are only steps up or down a ramp, and nothing greys.
The pelicans are drawn by hand. The black of their wings lies in rows of its own at the wings' ends, so a bird that passes
lights each pixel once.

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
    # basalt in warm low sun: plum-black, umber, brown, tan, pale gold
    'wa_dry_sun': pk.make_ramp(['#1E1634', '#3C2A3C', '#624444', '#946A50', '#C89C6C', '#F8DCA8']),
    # rust: the iron-stained beds between the flows
    'wa_dry_rust': pk.make_ramp(['#2C1636', '#542838', '#82423A', '#B46A46', '#DEA06C', '#FADAA8']),
    # every kind of rock in the bays' cool shade
    'wa_dry_shade': pk.make_ramp(['#1C183C', '#312B56', '#4C4672', '#6E688E', '#958EAC', '#BEB6CC']),
    # fallen rock, sunlit: mauve-brown to pale sand
    'wa_dry_scree': pk.make_ramp(['#3A2A48', '#60485A', '#8C6E6C', '#B89A84', '#DCC4A0', '#F8E8C4']),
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
BAYS = [(-340, 430, 90, 90), (-66, 455, 136, 200), (186, 478, 84, 176), (330, 420, 46, 60)]
# the wall's stair: (metres out from the lip, share of the height). Two lava flows with a bench between, then fallen rock
STAIR = [(-900, 1.0), (0, 1.0), (3, .72), (10, .69), (15, .36), (20, .33), (44, .15), (74, .03), (105, 0), (3000, 0)]
# the plunge pools: (middle x, middle z, half width, half depth, turned by)
POOLS = {True: [(-70, 480, 52, 32, 0.12), (-122, 350, 34, 13, -0.14), (112, 343, 40, 15, 0.2)],
         False: [(-70, 480, 52, 32, 0.12), (-112, 366, 30, 11, 0.10), (104, 372, 40, 14, 0.16)]}
# toward the sun: low on the left, a little behind us
SUN = np.array([-0.68, 0.46, -0.57])
# the eye: the panel's column and row of the vanishing point, its height, and how many pixels a metre is at 1 m
VIEW = {True: dict(vx=31.0, vy=7.0, eye=285.0, f=64.0), False: dict(vx=31.0, vy=26.0, eye=240.0, f=53.0)}


def out(x, z):
    """How many metres a place stands out from the cliff's lip (below 0: on the plateau). The bays meet in headlands."""
    d = FRONT + np.interp(x, [-230, -190, 70, 120, 280, 330], [10, -6, 0, 24, 50, 10]) - z
    for cx, cz, r, deep in BAYS:
        d = np.maximum(d, r - np.hypot(x - cx, np.maximum(0, z - cz) * r / deep))
    return d + 12 * (vn(x, z, 38, 3) - 0.5) + 2.0 * (vn(x, z, 12, 4) - 0.5)


def ground(x, z):
    d = out(x, z)
    fan = 0.62 + 0.8 * vn(x, z, 40, 6)                                    # fallen rock reaches further in fans
    return HIGH * np.interp(np.where(d > 27, 27 + (d - 27) / fan, d), *zip(*STAIR)), d


def pool(x, z, art):
    """How deep inside a pool a place lies, as a share of its size: 0 at the shore, 1 in the middle, below 0 outside;
    and which pool."""
    best, which = np.full(np.shape(x), -9.0), np.full(np.shape(x), -1)
    for i, (cx, cz, a, b, turn) in enumerate(POOLS[art]):
        u, v = (x - cx), (z - cz) - turn * (x - cx)
        t = 1 - np.hypot(u / a, v / b) + 0.55 * (vn(x, z * 1.6, 24, 40 + i) - 0.5)
        which, best = np.where(t > best, i, which), np.maximum(best, t)
    return best, which


STRIDE = 1.0011                       # each step along a ray; a longer one leaves spikes along the lip
# low scabs of rock on the floor: (middle x, middle z, half width, half depth, how light the crown is)
SCABS = [(-20, 366, 25, 19, 6.8), (-64, 392, 14, 10, 5.8)]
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
    """How squarely the sun strikes the land, 0 where it is turned away or in a wall's shadow."""
    e = 7.0                                                               # wide, so that a small flute never blots out the sun
    gx = (ground(x + e, z)[0] - ground(x - e, z)[0]) / (2 * e)
    gz = (ground(x, z + e)[0] - ground(x, z - e)[0]) / (2 * e)
    lam = (-gx * SUN[0] + SUN[1] - gz * SUN[2]) / np.sqrt(1 + gx ** 2 + gz ** 2)
    dark = np.zeros(x.shape, bool)
    for q in np.arange(5, 300, 5.0):
        dark |= ground(x + SUN[0] * q, z + SUN[2] * q)[0] > h + SUN[1] * q + 2
    return np.where(dark, 0, np.clip(lam, 0, 1))


RAMP = ['wa_sky', 'wa_dry_sage', 'wa_dry_sun', 'wa_dry_rust', 'wa_dry_shade', 'wa_dry_scree', 'wa_dry_pool', 'wa_dry_reed']
SKY, SAGE, ROCK, RUST, SHADE, SCREE, POOL, REED = range(8)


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
    shady = sun < 0.30
    # the plateau: sage over dry grass, a pale worn edge along the lip
    top = seen & (d <= 0.5)
    mile = np.clip((z - 560) / 1500, 0, 1)
    s = 6.4 + 2.2 * (vn(x * 0.4, z * 0.22, 26, 11) - 0.5) + 1.2 * mile
    s = np.where((vn(x, z * 0.45, 24, 12) > 0.66) & (z < 760), 3.6, s)
    s = np.where(d > -6, 9.2, s)
    kind, step = np.where(top, SAGE, kind), np.where(top, s, step)
    # the wall: upright columns (noise in plan, so each runs straight down), beds with ledges, rust between the flows
    wall = seen & (d > 0.5) & (share > 0.325)
    col = vn(x, z, 17, 21) + 0.6 * vn(x, z, 7, 22) - 0.8
    tier = share + 0.05 * (vn(x, z, 70, 25) - 0.5)                         # the ledges wander a little
    bed = np.interp(tier, [0.32, .42, .44, .48, .50, .64, .65, .70, .71, .77, .78, .88, .89, 1],
                    [-.4, -.4, .7, .7, -.1, -.1, -2.0, -2.0, 1.9, 1.9, .1, .1, .7, .7])
    rusty = (tier > 0.78) & (vn(x, z, 40, 23) > 0.60) | (tier > 0.44) & (tier < 0.63) & (vn(x, z, 36, 26) > 0.66)
    s = 1.9 + 5.2 * sun + 2.6 * col * (0.5 + sun) + bed * (0.35 + 0.8 * sun)
    kind = np.where(wall, np.where(shady, SHADE, np.where(rusty, RUST, ROCK)), kind)
    step = np.where(wall, np.where(shady, 2.6 + 3.2 * col + 0.9 * bed, s), step)
    # the fallen rock at its foot, in streaks that run down each fan
    heap = seen & (share <= 0.325) & (share > 0.035)
    s = 1.8 + 4.6 * sun + 2.4 * (vn(x, z * 0.5, 13, 31) - 0.5) + 1.2 * (vn(x, z, 5, 32) - 0.5)
    kind = np.where(heap, np.where(shady, SHADE, SCREE), kind)
    step = np.where(heap, np.where(shady, 4.9 + 1.8 * (vn(x, z, 12, 31) - 0.5), s), step)
    # the floor: spring grass and low rock, the pools and their reeds
    low = seen & (share <= 0.035)
    inside, which = pool(x, z, art)
    s = 7.2 + 2.4 * (vn(x * 0.8, z * 0.5, 26, 33) - 0.5) + 1.2 * (vn(x, z, 8, 34) - 0.5)
    kind, step = np.where(low, SAGE, kind), np.where(low, np.where(sun < 0.12, s - 3.4, s), step)
    for cx, cz, a, b, high in SCABS:                                      # low scabs of bare basalt: a lit crown, a dark front
        u, v = (x - cx) / a, (z - cz) / b
        t = np.hypot(u, v) + 0.2 * (vn(x, z, 16, int(cx) % 50) - 0.5)
        on = low & (t < 1) & (inside < -0.3)
        kind = np.where(on, np.where(shady, SHADE, SCREE), kind)
        step = np.where(on, np.where(v < -0.15 + 0.3 * u, 1.6, high) - 0.6 * (u > 0.4), step)
    deepw = 3.2 + 2.8 * ease((0.34 - inside) / 0.34)
    wet = seen & (inside > 0) & (share < 0.2)
    kind, step = np.where(wet, POOL, kind), np.where(wet, deepw, step)
    reed = seen & ~wet & (inside > -0.24) & (share < 0.12)
    kind, step = np.where(reed, REED, kind), np.where(reed, 5.6 + 3 * (vn(x, z, 9, 35) - 0.5) - 1.6 * shady, step)
    # one material a pixel
    cell = lambda a: a.reshape(N, FINE, N, FINE).transpose(0, 2, 1, 3).reshape(N, N, -1)
    K, S, G, ZZ, XW = cell(kind), cell(step), cell(sun), cell(z), cell(x)
    votes = np.stack([(K == i).sum(-1) for i in range(len(RAMP))], -1)
    main = votes.argmax(-1)
    for _ in range(2):                                                    # a crumb of lit ledge alone in the shade goes
        pad = np.pad(main == SHADE, 1, mode='edge')
        near_ = sum(np.roll(pad, (a, b), (0, 1)).astype(int) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b)[1:-1, 1:-1]
        main = np.where(((main == ROCK) | (main == RUST) | (main == SCREE)) & (near_ >= 5) & (votes[..., SHADE] > 0), SHADE, main)
    mine = K == main[..., None]
    mean = lambda a: (a * mine).sum(-1) / mine.sum(-1)
    return dict(kind=main, step=mean(S), sun=mean(G), z=mean(np.minimum(ZZ, 4000)), x=mean(np.where(ZZ < 4000, XW, 0)))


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


# ---- the pelicans: each pose drawn by hand, heading right. Black shows only on the wings' ends, in rows of its own, so
# that a bird passing over a pixel lights it once

BIRD = {'soar': ['.......kkk.',
                 '......kk...',
                 '....WWW....',
                 '...WWW.....',
                 '.twwwwwHooo',
                 '..wwwwsoo..',
                 '.wwws......',
                 '.www.......',
                 'kkk........',
                 'k..........'],
        'low': ['........kk.',
                '.....kkkk..',
                '....WWWW...',
                '...WWWw....',
                '.twwwwwHooo',
                '..wwwwsoo..',
                'wwwws......',
                'kkk........'],
        'rise': ['.kk........',
                 '.kkk.......',
                 '..WWW......',
                 '...WWW...oo',
                 '...WwwwHoo.',
                 '.ttwwwwwo..',
                 '..swwww....',
                 '..wwws.....',
                 '.kkk.......',
                 '.k.........'],
        'bank': ['.kkk.......',
                 '..kkk......',
                 '..wwww.....',
                 '...wwww..oo',
                 '...wwwwHoo.',
                 '..twwwwwo..',
                 '.tt.wwwww..',
                 '.....wwww..',
                 '......kkkk.',
                 '........kk.'],
        # the two farther birds
        'far soar': ['.....kk..',
                     '....kk...',
                     '...WWW...',
                     '.twwwHoo.',
                     '..wwwso..',
                     '.www.....',
                     'kkk......'],
        'far low': ['......kk.',
                    '....kkk..',
                    '...WWW...',
                    '.twwwHoo.',
                    '.wwwwso..',
                    'www......',
                    'kk.......'],
        'far rise': ['.kk......',
                     '.kWW.....',
                     '..WWw..o.',
                     '..wwwHoo.',
                     '.twwws...',
                     '..www....',
                     '.kkk.....'],
        'far bank': ['.kkk.....',
                     '..www....',
                     '..wwww.o.',
                     '..wwwHoo.',
                     '.twwwww..',
                     '....www..',
                     '.....kkk.']}
INK = {'k': '#1C1A3C', 'K': '#1C1A3C', 'W': '#DCE2F4', 'w': '#FFFCF0', 's': '#B0B2D6', 't': '#D0D2E8', 'H': '#FFEFC4', 'o': '#FF9A2A'}
# the flock: (poses behind the first, rows above its path, poses late in turning, small)
FLOCK = [(0, 0, 0, ''), (3.7, -7, 1, 'far '), (6.6, 4, 2, 'far ')]
# the first bird's path, (pose, column, row) of its middle: in along the wall, up in a turn over the second bay, and out
PATH = {True: [(-18, -44, 42), (-10, -6, 41), (-5, 15, 38), (0, 35, 35), (4, 48, 33), (8, 60, 28), (12, 74, 23), (16, 90, 20), (40, 190, 10)],
        False: [(-18, -44, 49), (-10, -6, 48), (-5, 15, 46), (0, 35, 43), (4, 48, 41), (8, 60, 38), (12, 74, 35), (16, 90, 33), (40, 190, 30)]}


def flock(art, p):
    """Where each bird is at pose p and how it holds its wings: (column, row, pose)."""
    out_ = []
    t, xs, ys = zip(*PATH[art])
    for late, up, lag, small in FLOCK:
        q = p - late
        if q > 14:
            q -= BEATS
        x, y = np.interp(q, t, xs), np.interp(q, t, ys) + up * (1 if art else 0.65)
        a = (p - BEATS if p > 20 else p) - 0.6 * lag                        # they tilt together, a moment apart
        pose = 'low' if a < -6 else 'soar' if a < 1 else 'rise' if a < 3 else 'bank' if a < 7 else 'rise' if a < 9 else 'soar'
        out_.append((int(round(x)), int(round(y)), small + pose))
    return out_


def pelicans(im, art, p):
    for x, y, pose in reversed(flock(art, p)):
        rows = BIRD[pose]
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                X, Y = x - 5 + i, y - 4 + j
                if ch != '.' and 0 <= X < N and 0 <= Y < N:
                    im[Y, X] = arr(INK[ch])


# ---- the film

def shadow(L, p, art):
    """A cloud's shadow on the land at pose p, in ramp steps: three soft rounds that cross from left to right once."""
    u = ((p + 2) % BEATS) / BEATS
    cx = -760 + 1560 * u
    a = np.zeros((N, N))
    for dx, dz, r, rz in ((0, 500, 170, 130), (-120, 430, 120, 100), (60, 640, 150, 160)):
        a = np.maximum(a, 1 - np.hypot((L['x'] - cx - dx) / r, (L['z'] - dz) / rz))
    deep = np.where(L['kind'] == SHADE, 1.0, 2.6)
    deep = np.where(L['kind'] == POOL, 1.2, deep)
    a = ease(a / 0.55) * (L['z'] < 1500)
    if not art:
        a = np.where((YY < 29) & (XX > 8) & (XX < 56), 0, a)
    return -whole(a * deep, 2)


def gleam(L, p, art):
    """The pools catch the light as the birds turn over them: a silver patch crosses each once, steps of its own ramp."""
    out_ = np.zeros((N, N))
    for i, (cx, cz, a, b, _) in enumerate(POOLS[art]):
        u = (p - (2 + 3.5 * i)) / 15
        if 0 < u < 1:
            mid = cx - a + 2 * a * u
            d = np.hypot((L['x'] - mid) / (0.55 * a), (L['z'] - cz) / (0.8 * b))
            out_ = np.maximum(out_, 3.4 * np.sin(np.pi * u) * ease(1.2 - d))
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
    _, problems, code = pk.build(SLUG, paint, META, FRAMES, SPEED, text=TEXT, skies=ground_, keep=sorted(set(INK.values())))
    pk.finish(problems, code)
