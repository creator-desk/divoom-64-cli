"""vermilion-cliffs: The Wave, a design of the Arizona series.

The picture. Late afternoon in the Vermilion Cliffs. A smooth trough of sandstone sweeps through the whole panel like
a frozen wave: a near wall on the left in soft violet shade, a near wall on the right in full sun, the floor between
them, and a paler far wall across the end, under the series' clean deep blue sky. Bands of cream, peach, coral, rose
and deep red follow every curve, bunching together on the steep places and opening out on the flat ones. A few fine
cracks cut across the beds, and a small ragged pool of rain, rimmed with sand, holds the sky in the trough's floor.

How the rock is made. `height` is one smooth surface over a ground plan, and `bed` says which bed of the stone a place
lies in: its height, with a dip and slow folds. `look` marches a ray through each pixel to the surface, so the bands
are what level beds look like where a hollow is cut through them, and cannot cross or break. Where the beds are
thinner than a pixel, `beds_seen` takes their mean, so far stripes soften instead of shimmering. Beds dip to one side:
with no dip they close into rings on the floor, which read as eyes. Three tones of one stone (violet shade, a rose
half-shade, sun) and warm light thrown back into the foot of the shaded wall make the trough read as a hollow.

Something alive. A desert bighorn ram, grey-brown with a white rump and muzzle and heavy horns curled in a C, walks
along a band of the far wall. A cloud's soft shadow slides over the stripes, a wisp of sand streams off the sunlit
crest across the dip in the skyline, and the light on the stone warms and eases.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the ram standing whole on the far wall. It takes a few
steps, stops, turns its head to look out at us, and goes on behind the sunlit wall; the wisp and the shadow pass; then
it comes out from behind the shaded wall and walks to its first place. It walks LAP columns a loop, in fixed
hand-drawn sprites moved by whole pixels. The cloud's shadow follows where the ram is not, so the ram always stands on
bright stone.

The face. The clock and the date sit on still blue sky. The skyline is a long curve at row 28 or lower at x 10-54, the
near walls climb only in the side columns, and nothing changes at x 10-54 above row 28. The art version raises the
rock and looks down into the trough from a little higher.

Its own ramps, beside the series' az_sky: az_wave_shade, az_wave_mid, az_wave_lit and az_wave_warm (the bands, from the
palest to the deepest red, in each light) and az_wave_sand.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb, hexc  # noqa: E402

SLUG = 'vermilion-cliffs'
FRAMES, SPEED = 48, 200
META = {"title": "The Wave", "category": "nature",
        "description": "Bands of cream, coral and deep red sandstone sweep through a trough of rock in the Vermilion "
                       "Cliffs, while a desert bighorn ram walks along a stripe. #arizona #bighorn #pixelart"}
# the series' pair: a warm white clock and a soft apricot-gold date
TEXT = ('#FFFAF0', '#FFD092')

pk.register_ramps({
    # the series' clear desert sky: deep blue overhead, periwinkle, a breath of rose, a warm pale horizon
    'az_sky': pk.make_ramp(['#0A2060', '#103480', '#1846A0', '#2A60BC', '#5A90D8', '#9CB8E4', '#DCCCDC', '#FADCC0',
                            '#FFECC4']),
    # The Wave's sandstone, band by band from the palest to the deepest red: in soft violet shade, in the afternoon
    # sun, and as the sun warms it
    'az_wave_shade': pk.make_ramp(['#B48CB0', '#A0709E', '#88588E', '#70427A', '#5A3066', '#462250'], 6),
    'az_wave_mid': pk.make_ramp(['#E4AC9C', '#D08C88', '#BA6C7A', '#A05068', '#823A5A', '#662A4E'], 6),
    'az_wave_lit': pk.make_ramp(['#FFE0B4', '#F8BC88', '#EA9064', '#D46A4E', '#B24844', '#8C343E'], 6),
    'az_wave_warm': pk.make_ramp(['#FFE2A8', '#FFBE78', '#F89450', '#E66A40', '#C84838', '#A0323A'], 6),
    # sand blown into the hollows
    'az_wave_sand': pk.make_ramp(['#7A5078', '#A87488', '#D8A488', '#F4CC9C', '#FFE8BC'], 6),
})


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def tone(ramp, step):
    return arr(pk.shade(ramp, step))


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def sky_stops(art):
    """Top to bottom: deep blue overhead and behind the clock and date, paling a little toward the rock."""
    S = [(0, 0.8), (8, 1.8), (14, 3.2), (20, 4.6), (63, 5.6)] if art else \
        [(0, 1.0), (10, 1.5), (19, 2.1), (25, 2.8), (29, 3.8), (34, 5.0), (63, 6.0)]
    return [(y, pk.shade('az_sky', s)) for y, s in S]


YY, XX = np.mgrid[0:N, 0:N].astype(float)


def ease(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def bowl(v, steep):
    """A hollow wall: flat at the floor, ever steeper up to `steep` from it, then easing over to a crest."""
    v = np.maximum(v, 0)
    return v * v / (1 + (v / steep) ** 2)


# ---- the rock: one smooth surface, and the level beds it cuts through

VIEW = {True: dict(eye=4.3, row=22.0, lens=50.0), False: dict(eye=3.7, row=35.8, lens=50.0)}


def axis(y):
    """Where the trough's floor runs, left to right, at distance y."""
    return 0.9 * np.sin(y * 0.34 - 1.2) - 0.1


def height(x, y):
    """The rock's height over the ground plan: two near walls, the floor between them, and the far wall across."""
    u = x - axis(y)
    left = 0.62 * bowl(-u, 4.0) * (0.06 + 0.94 * (1 - ease((y - 5.5) / 6.5)))
    right = 0.95 * bowl(u, 4.4) * (0.04 + 0.96 * (1 - ease((y - 6.5) / 4.5)))
    yy = y - 1.2 * np.sin(x * 0.25 + 0.4)
    far = (4.6 + 0.7 * np.sin(x * 0.42 + 2.2) + 0.35 * np.sin(x * 0.9)) * ease((yy - 11.5) / 6)
    return left + right + 0.05 * y + far - 0.4 * np.maximum(y - 19.5, 0)


def bed(x, y, z):
    """Which bed of the stone a place lies in: the height, with a dip to one side and slow folds. Being one smooth
    function of the place, it can never let two bands cross or break."""
    return (z + 0.25 * np.minimum(y, 14) + 0.26 * x + 0.25 * np.sin(0.5 * x + 0.25 * y + 0.8)
            + 0.25 * np.sin(0.9 * z - 0.25 * x))


# the beds in order: (colour, 0 the palest to 5 the deepest red; thickness)
BEDS = [(0, 2), (1, 2), (2, 2), (1, 1), (3, 2), (2, 2), (4, 2), (3, 3), (2, 2), (0, 3), (1, 1), (3, 2), (4, 2), (5, 2),
        (4, 1), (2, 3), (1, 2), (3, 2), (0, 1), (2, 2)]
PERIOD = 2.7
SUN = np.array([-.75, -.35, .55]) / math.sqrt(.75 ** 2 + .35 ** 2 + .55 ** 2)
OVER = 4                                  # samples a pixel, each way


def look(art):
    """March a ray from the eye through each pixel to the rock. Returns, a pixel each: the bed's colour step, the
    sun on it (0 shade .. 1 full), its distance, and whether it is sky."""
    P, m = VIEW[art], N * OVER
    px = (np.arange(m) + 0.5) / OVER
    X, Y = np.meshgrid(px, px)
    dx, dz = (X - 32) / P['lens'], (P['row'] - Y) / P['lens']
    at = np.full((m, m), np.nan)
    d, gap, last = 1.2, None, 1.2
    while d < 30:
        g = P['eye'] + dz * d - height(dx * d, d)
        if gap is None:
            gap = g
        new = np.isnan(at) & (g < 0)
        at[new] = (last + gap / (gap - g + 1e-9) * (d - last))[new]
        gap, last = g, d
        d += 0.03 * (1 + d * 0.12)
    sky = np.isnan(at)
    y = np.nan_to_num(at, nan=20.0)
    x = dx * y
    z = height(x, y)
    e = 0.02
    nx = -(height(x + e, y) - height(x - e, y)) / (2 * e)
    ny = -(height(x, y + e) - height(x, y - e)) / (2 * e)
    light = np.clip((nx * SUN[0] + ny * SUN[1] + SUN[2]) / np.sqrt(nx * nx + ny * ny + 1), 0, 1)
    t = bed(x, y, z)

    def pool(a):
        return a.reshape(N, OVER, N, OVER).mean((1, 3))
    t1, sky1 = pool(t), pool(sky.astype(float)) > 0.5
    # how much of the stack of beds one pixel takes in, so that thin far beds melt together instead of shimmering
    gy, gx = np.gradient(t)
    span = np.median(np.minimum(np.hypot(gx, gy), 0.5).reshape(N, OVER, N, OVER).transpose(0, 2, 1, 3)
                     .reshape(N, N, -1), axis=2) * OVER * 1.35
    return dict(v=beds_seen(t1, span), light=pool(light), far=pool(y), sky=sky1, bed=t1, x=pool(x), z=pool(z))


_FINE = 1080
_EDGES = np.cumsum([w for _, w in BEDS]) / sum(w for _, w in BEDS)
_STACK = np.array([c for c, _ in BEDS], float)[np.searchsorted(_EDGES, (np.arange(_FINE) + 0.5) / _FINE)]


def beds_seen(t, span):
    """The mean colour step of the beds between t - span / 2 and t + span / 2."""
    total = np.concatenate([[0], np.cumsum(np.tile(_STACK, 5))])
    half = np.clip(span * 0.5 / PERIOD, 0.002, 0.9) * _FINE
    mid = ((t / PERIOD) % 1 + 2) * _FINE
    lo, hi = np.round(mid - half).astype(int), np.round(mid + half).astype(int)
    return (total[hi] - total[lo]) / np.maximum(hi - lo, 1)


# the row of the ram's feet along its stripe: (column, row)
PATH = {True: [(0, 31), (20, 31), (44, 35), (63, 37)], False: [(0, 44), (24, 44), (44, 47), (63, 49)]}


def feet(art, x):
    return float(np.interp(x, [p[0] for p in PATH[art]], [p[1] for p in PATH[art]]))


class Rock:
    """The still rock, a pixel each: its bed's colour step, the sun on it (0 violet shade, 0.5 the warm half-shade, 1
    full sun), and which pixels belong to the near walls."""

    def __init__(self, art):
        self.__dict__.update(look(art))
        self.near = self.far < 11.5
        back = ~self.near & ~self.sky
        # far beds paler and closer in colour; the art version, with more rock, a step deeper all over
        v = np.where(back, (0.35 if art else 0.15) + 0.46 * self.v, self.v + (0.85 if art else 0.15))
        light = ease((self.light - 0.10) / 0.60)
        light = np.where(back, 0.62 + 0.34 * light, light)     # and a little hazy
        # sunlit stone opposite throws warm light back into the foot of the shaded wall: it reads as a hollow
        floor = 0.05 * self.far
        bounce = 0.42 * ease(1 - (self.z - floor) / 1.9)
        light = np.where(back, light, np.maximum(light, bounce))
        self.cracks(v)
        self.step = np.round(v * 2) / 2
        self.lit = np.round(light * 24) / 24
        self.puddle(art)

    def cracks(self, v):
        """A few fine cracks that run up the walls across the beds, wandering, each broken in places."""
        u = self.x - axis(self.far)
        for side, at, lo, hi, seed in CRACKS:
            g = self.far - at - 0.35 * np.sin(2.1 * self.z + seed) - 0.12 * np.sin(6.0 * self.z + 2 * seed)
            cut = np.zeros((N, N), bool)
            cut[:, :-1] = np.sign(g[:, :-1]) != np.sign(g[:, 1:])
            cut &= self.near & (u * side > 0) & (self.z > lo) & (self.z < hi) & (np.sin(5 * self.z + 3 * seed) > -0.75)
            v[cut] = np.minimum(5.0, v[cut] + 1.6)

    def puddle(self, art):
        """Rain left in the trough's floor: a small ragged pool that holds the sky, with a rim of blown sand."""
        self.water = np.zeros((N, N), bool)
        for y, x0, x1 in POOL[art]:
            self.water[y, x0:x1 + 1] = True
        w = np.pad(self.water, 1)
        self.sand = (w[2:, 1:-1] | w[:-2, 1:-1] | w[1:-1, 2:] | w[1:-1, :-2]) & ~self.water
        # it mirrors the sky, deeper toward us, and the sunlit wall along its far shore
        self.sky_in = 5.2 - 0.35 * (YY - POOL[art][0][0]) - 0.10 * (44 - XX)
        self.mirror = self.water & ~np.roll(self.water, 1, 0)


# (side: -1 left or 1 right; distance; lowest and highest place on the wall; its own wander)
CRACKS = [(1, 4.2, 1.7, 3.4, 1.0), (1, 6.0, 1.9, 4.6, 2.6), (-1, 5.2, 0.8, 3.2, 4.1), (-1, 8.0, 1.2, 3.6, 5.3)]
# the pool, row by row: (row, first column, last column)
POOL = {True: [(56, 40, 43), (57, 36, 44), (58, 32, 43), (59, 30, 42), (60, 31, 38), (61, 33, 35)],
        False: [(57, 39, 42), (58, 35, 43), (59, 32, 42), (60, 33, 38)]}


_T = {n: np.array([rgb(c) for c in pk.paint_kit.RAMPS['az_wave_' + n]], float) for n in ('shade', 'mid', 'lit', 'warm')}


def pick(name, s):
    s = np.clip(s, 0, 4.9999)
    i = np.floor(s).astype(int)
    return _T[name][i] + (_T[name][i + 1] - _T[name][i]) * (s - i)[..., None]


_STILL = {}


def still(art):
    if art not in _STILL:
        _STILL[art] = Rock(art)
    return _STILL[art]


# ---- the ram

RAM = {
    'walk1': ['........oooo...',
              '.......oHHHob..',
              '.......HHoobbb.',
              '.lllllbHobbebbW',
              'WbbbbbbHHoHobWW',
              'WbbbbbbbHHHob..',
              'WbbbbbbbbbBD...',
              '.BbbbwwbbbB....',
              '.BB.....bB.....',
              '.Bd.....Bd.....',
              '.d.d....d.d....',
              '.d.d....d.d....'],
    'look': ['.......oo...oo.',
             '......oHHbbHHHo',
             '......HHbbbb.HH',
             '.llllbHobebbeHH',
             'WbbbbbHHobbboHo',
             'WbbbbbbHobWWoH.',
             'WbbbbbbbbbWW...',
             '.BbbbwwbbbB....',
             '.BB.....bB.....',
             '.Bd.....Bd.....',
             '.d.d....d.d....',
             '.d.d....d.d....'],
}
RAM['walk2'] = RAM['walk1'][:9] + ['..Bd....Bd.....', '..dd....dd.....', '..dd....dd.....']
RAM['stand'] = RAM['walk1']
FUR = {'l': '#A88870', 'b': '#76564A', 'B': '#664A44', 'D': '#5E4240', 'd': '#624642', 'W': '#FFF0D8', 'w': '#D8B89C',
       'H': '#F2D6A4', 'o': '#5A3A38', 'e': '#1E141E'}
LAP, STRIDE = 60, 3
START = 24
REST = {0: 'stand', 1: 'stand', 5: 'stand', 6: 'look', 7: 'look', 8: 'look', 9: 'look', 10: 'look', 11: 'stand',
        29: 'stand', 30: 'stand', 31: 'stand'}


def walked(p):
    """The ram's left column and its pose at pose p: a few steps, a long look out at us, and on behind the rock."""
    n = sum(1 for q in range(1, p + 1) if q not in REST)
    x = (START + STRIDE * n + 8) % LAP - 8
    return x, REST.get(p) or ('walk2' if n % 2 else 'walk1')


def ram(im, art, p, rock):
    x, pose = walked(p)
    rows = RAM[pose]
    top = int(round(feet(art, min(63, max(0, x + 5))))) - len(rows) + 1
    for i in range(1, 13):                                     # its shadow on the stone
        q, y = x + i, top + len(rows)
        if 0 <= q < N and not rock.near[y, q]:
            im[y, q] += (tone('az_wave_mid', 2.5) - im[y, q]) * 0.5
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q, y = x + i, top + j
            if ch in FUR and 0 <= q < N and 0 <= y < N and not rock.near[y, q]:
                im[y, q] = arr(FUR[ch])


# ---- the light and the air

def warmth(p):
    """How far the low sun has warmed the lit stone: one slow rise and fall a loop."""
    return 0.15 + 0.75 * (0.5 - 0.5 * math.cos(2 * math.pi * (p / BEATS - 0.12)))


PUFFS = [(0, 0, 13, 8), (-13, 3, 10, 6), (11, -3, 9, 6)]


def cloud(art, p):
    """The soft shadow of a cloud we never see, sliding over the stripes once a loop: 0 no shadow .. 1."""
    if not 5 <= p <= 29:
        return np.zeros((N, N))
    cx, cy = round(-26 + 4.75 * (p - 5)), (47 if not art else 40)
    d = np.zeros((N, N))
    for dx, dy, rx, ry in PUFFS:
        y0 = cy + dy + 0.12 * (XX - 32)
        d = np.maximum(d, 1 - np.hypot((XX - cx - dx) / (rx * 1.35), (YY - y0) / (ry * 1.7)))
    return ease(d / 0.55)


# strands of blown sand: (column, row, how many poses after the first, how thick), from the crest
STRANDS = [(0, 0, 0.0, 1.0), (-1, 1, 1.0, 0.75), (1, 2, 0.5, 0.9), (-2, 3, 2.0, 0.6)]
CREST = {True: (56, 14), False: (53, 28)}


def blown(im, art, p, rock):
    """A wisp of sand that a breath of wind lifts off the sunlit wall's crest: thin strands that stream out level
    across the dip in the skyline, sink a little and fade."""
    t = p - 14
    if not 0 <= t < 11:
        return
    x0, y0 = CREST[art]
    for dx, dy, late, much in STRANDS:
        head = 3.6 * (t - late)
        for i in range(0, 24):
            back = head - i                                    # how long since the strand's head went by
            a = ease(back / 4.0) * ease((16 - back) / 11.0) * ease((24 - i) / 15.0) * 0.8 * much
            x, y = x0 + dx - i, int(round(y0 + dy + 0.07 * i + 0.7 * math.sin(i / 4.5 + 1.9 * dy)))
            if a > 0.02 and 0 <= x < N and (art or y >= 28) and not rock.near[y, x]:
                im[y, x] += (arr('#FFE4C4') - im[y, x]) * a


def frame_at(p, art):
    R = still(art)
    s = cloud(art, p)
    lit = np.where(R.lit > 0.3, R.lit + (0.36 - R.lit) * 0.75 * s, R.lit)[..., None]
    w = warmth(p)
    sun = pick('lit', R.step) * (1 - w) + pick('warm', R.step) * w
    half = pick('mid', R.step)
    im = np.where(lit < 0.5, pick('shade', R.step) * (1 - 2 * lit) + half * 2 * lit,
                  half * (2 - 2 * lit) + sun * (2 * lit - 1))
    here = lit[R.sand]
    im[R.sand] = (im[R.sand] + 2 * (tone('az_wave_sand', 1.0) * (1 - here) + tone('az_wave_sand', 3.6) * here)) / 3
    for y in range(N):
        for x in np.nonzero(R.water[y])[0]:
            im[y, x] = tone('az_sky', R.sky_in[y, x])
            if R.mirror[y, x]:
                im[y, x] = im[y, x] * 0.45 + tone('az_wave_mid', 1.0) * 0.55
    for y in range(N):
        im[y, R.sky[y]] = arr(pk.stops_colour(sky_stops(art), y))
    ram(im, art, p, R)
    blown(im, art, p, R)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'wave')


if __name__ == '__main__':
    keep = {pk.stops_colour(sky_stops(False), y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'day': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
