"""lava-ocean-entry: Lava Meets the Sea, a design of the Hawaii series.

The picture. Dusk off the Big Island's south coast, seen from the sea. A low cliff of new black lava runs along the
shore, its face glossy and ropy, its top a black shelf that rises gently inland to a long low slope with no cone or
crater on it. Across the shelf a crusted channel of lava glows in broken lengths and splits at the cliff's edge into
three falls of unlike width that pour down the face into the surf: yellow-white at their hearts, orange, and dark
red at their edges. Where they meet the water a boiling white and orange churn rises, and from it a great plume of
steam billows up and leans with the wind toward the upper left, its base glowing orange-pink in the lava's light,
its billows lit from below and fading through rose to lilac-grey at the top. The sky goes from amber at the horizon
through rose to violet above, brightest behind the slope at the right where the sun has just gone down. The sea in
front is deep Pacific blue with long swells whose crests catch the orange glow, a broken path of lava light on the
water under the entry, and lines of surf along the foot of the shelf. Two white-tailed tropicbirds, white with black
wing bars and long white streamers, circle slowly in the rising air beside the plume.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the lava pouring, the plume billowing, a tropicbird circling.
All the while the falls pour (bright bands sliding down them, two band-lengths a loop), the plume's billows climb and
drift with the wind (three billows a loop), the birds circle, and the band of glow on the swell travels toward us.
The story: a swell rolls in from the front, breaks white along the shelf's foot where the lava enters, and a burst
of steam and a few slow sparks of spatter swell up from the entry; the plume's lower billows fill out and its glow
brightens with them, then it all eases back to frame 0.

How it is drawn. Everything is painted in numpy as ramp steps (`ramp`): the still picture once (`still`), the
moving parts on top for each pose (`scene`). The plume is a chain of round billows strung up a leaning, widening
axis (`billows`): they move up it by one billow every 10.7 poses, so the chain comes back to itself after the loop,
and each pixel takes the billow that stands nearest in front, shaded 70% by where that billow is (its height, the
glow under it) and 30% by where the pixel sits on it (lit from below, shaded above), with a soft noisy edge. Each
frame is the scene at its pose blended evenly with the scene a third and two thirds of a pose before, so that a moving
edge steps through in-between colours (as in north_shore_surf.py); the sparks and the birds go on top, crisp. The
tropicbirds are waimea_canyon.py's hand-drawn sprites (level, banking, raised), mirrored and never rotated.

The face. The clock and the date sit on the still violet sky in the light pair. The shelf is lower, the entry at the
left, and the plume rises up the left-hand column and leans off the panel; nothing changes at x 10-54 above row 28,
and what moves there fades out over the four rows below it. The birds circle below row 28.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, rgb  # noqa: E402

SLUG = 'lava-ocean-entry'
POSES = 32
META = {"title": "Lava Meets the Sea", "category": "nature",
        "description": "At dusk on the Big Island, glowing lava pours off a black sea cliff into the surf and a great "
                       "plume of steam, lit orange from below, billows up as tropicbirds circle. #hawaii #lava #pixelart"}

pk.register_ramps({
    # new lava rock: near-black violet in shade to a glossy violet-grey sheen
    'hi_lava_rock': pk.make_ramp(['#07060E', '#110E1E', '#1C162E', '#2A2240', '#3E3256', '#5E4C74'], 11),
    # molten lava: crusted maroon, red, orange, yellow, white-hot
    'hi_lava_flow': pk.make_ramp(['#2A0818', '#5C0E1E', '#9A1C1C', '#D63A14', '#F66A12', '#FFA222', '#FFD458',
                                  '#FFF4B4'], 13),
    # steam in the dusk: lilac-grey in shade to white
    'hi_lava_steam': pk.make_ramp(['#3A2E5E', '#5E4C7E', '#8A789E', '#B6A6BE', '#DCD0DA', '#F6F0F0', '#FFFFFF'], 11),
    # steam lit from beneath by the lava: rose, coral, orange, peach, cream
    'hi_lava_glow': pk.make_ramp(['#6A2850', '#A83A58', '#E05A54', '#FF8A5A', '#FFB474', '#FFDAA0', '#FFF2D8'], 11),
    # the sea at dusk: deep navy to Pacific blue
    'hi_lava_sea': pk.make_ramp(['#040A24', '#08143A', '#0C2050', '#122E68', '#1A4282', '#2A5C9E', '#4A7CB8'], 11),
    # lava light on the water: from the sea's blue through violet and rose to orange and gold (never khaki)
    'hi_lava_shine': pk.make_ramp(['#1E2A6E', '#4A3A86', '#8E4A84', '#D2606C', '#FF8E5C', '#FFC27A', '#FFE8B0'], 11),
})

RAMPS = {k: np.array([rgb(c) for c in v], float) for k, v in pk.paint_kit.RAMPS.items() if k.startswith('hi_lava')}

# The light pair, for a violet dusk sky.
TEXT = ('#FFF8E0', '#FFDC7C')
FOAM = np.array(rgb('#F4ECF0'), float)


def sky_stops(hz):
    """The dusk sky over a horizon at row hz: violet above, rose, amber at the horizon."""
    return [(0, '#1A1846'), (hz - 34, '#221C54'), (hz - 27, '#2E2262'), (hz - 21, '#3E2768'), (hz - 15, '#542D6E'),
            (hz - 11, '#723570'), (hz - 7, '#9C446E'), (hz - 4, '#C8586A'), (hz - 2, '#EA7A60'), (hz, '#F8A45C'),
            (63, '#F8A45C')]


ART = dict(
    art=True, hz=37, glow=(60, 37, 26),
    land=[(8.5, 46.5), (11, 42.0), (14, 38.6), (18, 36.9), (28, 35.6), (40, 34.6), (52, 33.6), (64, 33.0)],
    edge=[(9, 46.0), (11, 42.4), (14, 40.8), (19, 41.4), (22, 42.3), (24, 41.6), (28, 40.3), (31, 40.8),
          (34, 41.7), (37, 40.5), (40, 39.5), (43, 39.2), (46, 40.0), (52, 40.4), (64, 39.9)],
    foot=[(8, 47.0), (14, 47.6), (30, 48.0), (50, 47.6), (64, 47.4)], start=8.5,
    falls=[dict(x=23.5, tw=1.4, mw=1.8, ph=1.6, drop=0.6, bend=0.7, split=None, seed=1),
           dict(x=31.0, tw=3.0, mw=3.8, ph=0.0, drop=0.0, bend=-0.9, split=None, seed=2),
           dict(x=40.5, tw=4.6, mw=5.6, ph=3.1, drop=0.2, bend=-1.4, split=(0.72, 1.15, 1.7), seed=3)],
    feed=[(3.0, 5), (2.0, 3), (4.0, 6)],
    entry=(33.0, 11.0),
    plume=dict(bx=21.5, by=47.5, w0=6.0, grow=0.3, lean=0.4, curve=0.003, top=58.0, count=10),
    birds=[dict(cx=24.0, cy=11.0, rx=4.5, ry=1.3, phase=0.0, turn=1),
           dict(cx=31.0, cy=21.0, rx=3.5, ry=1.0, phase=0.5, turn=-1)],
)
FACE = dict(
    art=False, hz=41, glow=(61, 41, 22),
    land=[(6, 41.6), (16, 41.0), (28, 40.2), (40, 39.4), (52, 38.6), (64, 38.0)],
    edge=[(-1, 45.4), (4, 45.9), (7, 45.2), (10, 44.5), (13, 45.0), (16, 45.8), (19, 44.9), (22, 44.0),
          (26, 44.2), (30, 45.0), (40, 45.2), (52, 44.7), (64, 44.9)],
    foot=[(-1, 51.0), (20, 51.2), (40, 50.8), (64, 50.6)], start=-2,
    falls=[dict(x=6.5, tw=1.2, mw=1.6, ph=1.7, drop=0.5, bend=0.5, split=None, seed=4),
           dict(x=12.0, tw=2.6, mw=3.2, ph=0.0, drop=0.0, bend=0.6, split=None, seed=5),
           dict(x=21.5, tw=3.4, mw=4.4, ph=2.9, drop=1.6, bend=1.0, split=(0.72, 1.15, 1.4), seed=6)],
    feed=[(2.0, 3), (2.0, 2), (3.0, 4)],
    entry=(15.0, 9.0),
    plume=dict(bx=7.0, by=51.0, w0=4.5, grow=0.12, lean=0.22, curve=0.004, top=62.0, count=12),
    birds=[dict(cx=13.0, cy=34.0, rx=3.5, ry=1.0, phase=0.0, turn=1)],
)


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def interp(points, x):
    xs = np.array([p[0] for p in points], float)
    ys = np.array([p[1] for p in points], float)
    return np.interp(x, xs, ys)


def ss(t):
    t = np.clip(t, 0.0, 1.0)
    return t * t * (3 - 2 * t)


def ramp(name, s):
    """The colour of a ramp at (fractional) step s, an array of any shape: shape + (3,)."""
    R = RAMPS[name]
    s = np.clip(np.asarray(s, float), 0, len(R) - 1)
    i = np.minimum(len(R) - 2, np.floor(s).astype(int))
    t = (s - i)[..., None]
    return R[i] * (1 - t) + R[i + 1] * t


def q4(s):
    """Steps rounded to quarters, so the panel's colours stay few."""
    return np.round(np.asarray(s) * 4) / 4


def hsh(ix, iy, seed):
    h = (ix.astype(np.int64) * 73856093 + iy.astype(np.int64) * 19349663 + seed * 83492791) & 0xFFFFFFF
    h = ((h ^ (h >> 13)) * 1274127) & 0xFFFFFFF
    h = h ^ (h >> 11)
    return (h & 0xFFFF) / 65535.0


def vn(x, y, scale, seed, period=None):
    """Smooth value noise at arrays x, y, features about `scale` px; `period` wraps the lattice along x (in cells)."""
    fx, fy = np.asarray(x, float) / scale, np.asarray(y, float) / scale
    x0, y0 = np.floor(fx), np.floor(fy)
    tx, ty = fx - x0, fy - y0
    tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
    ix0, iy0 = x0.astype(np.int64), y0.astype(np.int64)
    ix1 = ix0 + 1
    if period:
        ix0, ix1 = ix0 % period, ix1 % period
    a, b = hsh(ix0, iy0, seed), hsh(ix1, iy0, seed)
    c, d = hsh(ix0, iy0 + 1, seed), hsh(ix1, iy0 + 1, seed)
    return (a + (b - a) * tx) * (1 - ty) + (c + (d - c) * tx) * ty


YY, XX = np.mgrid[0:N, 0:N].astype(float)
XC, YC = XX + 0.5, YY + 0.5


def mixa(base, col, a):
    a = np.asarray(a, float)
    if a.ndim == 2:
        a = a[..., None]
    return base * (1 - a) + col * a


def stops_np(stops):
    return np.array([rgb(pk.stops_colour(stops, y)) for y in range(N)], float)


# ---- geometry shared by the still picture and the moving parts

_GEO = {}


def geo(L):
    """Rows of each column: the land's top, the cliff's edge and its foot; and which pixels are land, cliff face,
    shelf, sea."""
    key = id(L)
    if key in _GEO:
        return _GEO[key]
    x = np.arange(N) + 0.5
    land = interp(L['land'], x) + 0.8 * (vn(x, np.zeros(N), 3.0, 11) - 0.5)
    edge = interp(L['edge'], x) + 0.6 * (vn(x, np.zeros(N), 2.0, 12) - 0.5)
    foot = interp(L['foot'], x) + 0.5 * (vn(x, np.ones(N), 2.5, 13) - 0.5)
    has = x > L['start']
    G = dict(land=land, edge=edge, foot=foot, has=has)
    hz = L['hz']
    G['sky'] = (YC < land[None, :]) & (YY <= hz) | ((YY <= hz) & ~has[None, :])
    G['rock'] = has[None, :] & (YC >= land[None, :]) & (YC < foot[None, :] + 0.5)
    G['shelf'] = G['rock'] & (YC < edge[None, :])
    G['face'] = G['rock'] & ~G['shelf']
    G['sea'] = ~G['sky'] & ~G['rock']
    _GEO[key] = G
    return G


def fall_span(F, G):
    """A fall's first and last row: from its place on the lip (a little below it for a fall from a notch) to the
    water."""
    xi = int(F['x'])
    return G['edge'][xi] - 0.4 + F['drop'], G['foot'][xi] + 0.8


def stream(F, G, y):
    """A fall at row y: its centre column and width. Narrow where it leaves the lip, it swells and wavers as it
    drops, bends a little, and fans out where it meets the water."""
    top, bot = fall_span(F, G)
    u = min(1.0, max(0.0, (y - top) / (bot - top)))
    sd = F['seed']
    w = F['tw'] + (F['mw'] - F['tw']) * float(ss(u / 0.5)) + 1.0 * float(ss((u - 0.82) / 0.18))
    w *= 1.0 + 0.22 * (float(vn(np.array(y * 1.0), np.array(sd * 7.0), 1.6, 91)) - 0.5)
    cx = F['x'] + F['bend'] * u ** 1.4 + 1.3 * (float(vn(np.array(y * 1.0), np.array(sd * 5.0), 2.0, 92)) - 0.5)
    return u, cx, w


def fall_cover(L, G):
    """How much of each pixel the falls cover (0..1), how near its heart (0 edge .. 1 heart), where in the fall it
    is (0 top .. 1 foot) and which fall it is (-1 none)."""
    cover = np.zeros((N, N))
    core = np.zeros((N, N))
    along = np.zeros((N, N))
    which = np.full((N, N), -1)
    for i, F in enumerate(L['falls']):
        top, bot = fall_span(F, G)
        for y in range(int(math.floor(top)), min(N, int(math.ceil(bot)) + 1)):
            u, cx, w = stream(F, G, y + 0.5)
            edge_t = min(1.0, max(0.0, y + 1 - top))                   # the first row only partly lava
            for x in range(max(0, int(cx - w)), min(N, int(cx + w) + 2)):
                d = abs(x + 0.5 - cx) / (w / 2)
                c = min(1.0, max(0.0, (1.0 - d) * w / 2 + 0.5)) * edge_t
                if F['split'] and F['split'][0] < u < F['split'][1]:
                    gap = abs(x + 0.5 - cx - F['split'][2])           # it parts round a rib of rock that widens down
                    rib = 0.2 + 0.5 * (u - F['split'][0]) / (1.0 - F['split'][0])
                    c *= min(1.0, max(0.0, gap - rib + 0.3) / 0.6)
                if c > cover[y, x]:
                    cover[y, x], core[y, x], along[y, x], which[y, x] = c, max(0.0, 1 - d), u, i
    return cover, core, along, which


def fall_glow(L, G):
    """The light the falls and the churn throw on the rock round them, 0..1, falling off unevenly from each
    stream's own line."""
    g = np.zeros((N, N))
    for F in L['falls']:
        top, bot = fall_span(F, G)
        rows = np.arange(N) + 0.5
        cxs = np.array([stream(F, G, y)[1] for y in rows])[:, None]
        ws = np.array([stream(F, G, y)[2] for y in rows])[:, None]
        d = np.clip(np.abs(XC - cxs) - ws / 2, 0, None)
        dy = np.clip(YC - bot, 0, None) + np.clip(top + 0.5 - YC, 0, None) * 12.0
        reach = 1.0 + 0.3 * F['mw'] + 1.2 * vn(XX, YY, 2.0, 93 + F['seed'])
        g = np.maximum(g, np.exp(-d / reach) * np.exp(-dy / 3.0) * (0.55 + 0.45 * min(1.0, F['mw'] / 4.0)))
    ex, ew = L['entry']
    fy = np.array([G['foot'][min(N - 1, max(0, int(v)))] for v in XC[0]])[None, :]
    g = np.maximum(g, 0.7 * np.exp(-np.clip(np.abs(XC - ex) - ew * 0.5, 0, None) / 3.5)
                   * np.exp(-np.clip(fy - YC, 0, None) / 2.2))
    return g


# ---- the still picture

_STILL = {}


def still(L):
    """The sky, the far sea, the slope, the shelf and the cliff, the channel and the still sea: frame 0 without
    anything that moves."""
    key = id(L)
    if key in _STILL:
        return _STILL[key]
    G = geo(L)
    hz = L['hz']
    img = np.repeat(stops_np(sky_stops(hz))[:, None, :], N, axis=1)
    gx, gy, gr = L['glow']
    d = np.hypot(XC - gx, (YC - gy) * 1.6)
    img = mixa(img, np.array(rgb('#FFC478')), 0.75 * ss(1 - d / gr) ** 1.4)
    sky = img.copy()

    # the sea: paler and rose near the horizon, deep blue toward us, long swells lit along their tops
    z = np.clip((YY - hz) / (N - 1 - hz), 0, 1)
    s = 5.6 - 4.0 * z ** 0.6
    band = 9.0 * np.log(1 + 3.0 * z) + 0.5 * np.sin(XX / 9.0) * z
    s = s + 0.25 * np.sin(2 * np.pi * band + 1.5 * vn(XX, band, 6.0, 21))
    frac = band % 1.0
    crest = (frac > 0.82) & (z > 0.06)
    s = s + np.where(crest, 1.1, 0) - np.where((frac < 0.22) & (z > 0.06), 0.6, 0)
    sea = ramp('hi_lava_sea', q4(s))
    near = np.exp(-((YY - hz - 1) / 2.2) ** 2)
    sea = mixa(sea, sky[np.clip(2 * hz - YY.astype(int), 0, N - 1), XX.astype(int)], 0.55 * near)
    img = np.where(G['sea'][..., None], sea, img)
    _STILL[('crest', key)] = crest & G['sea']

    # the slope inland: a long low silhouette hazed toward the dusk, with a faint rim of sky light
    rock = np.zeros((N, N))
    lnd = G['land'][None, :]
    edge = G['edge'][None, :]
    foot = G['foot'][None, :]
    depth = np.clip((YC - lnd) / np.maximum(1.0, edge - lnd), 0, 1)     # 0 far .. 1 at the cliff's edge
    rs = 2.0 + 1.0 * (1 - depth) + 0.9 * (vn(XX, YY * 2.2, 3.0, 31) - 0.5)
    ripple = np.sin((YY * 1.7 + 1.4 * np.sin(XX * 0.38 + YY * 0.5)) * 2.1)
    rs = rs + np.where(ripple > 0.75, 1.4 * depth, 0)                  # glossy ropes on the shelf
    rs = np.where(YC - lnd < 1.0, rs + 1.2, rs)                        # the slope's rim
    # the cliff face: ropy, glossy folds catching the sky, darker to its foot
    v = np.clip((YC - edge) / np.maximum(1.0, foot - edge), 0, 1)
    rope = np.sin((XX * 0.9 + 2.2 * np.sin(YY * 0.8 + XX * 0.21)) * 1.25)
    fs = 1.6 - 0.8 * v + np.where(rope > 0.7, 1.5, 0) + 0.8 * (vn(XX * 0.6, YY * 1.4, 2.0, 32) - 0.5)
    lipn = vn(XX, np.zeros_like(XX), 2.4, 33)
    lip = (np.abs(YC - edge) < 0.9) & (lipn > 0.42)
    fs = np.where(lip, 3.2 + 1.6 * lipn, fs)                           # the glossy lip, broken where it crumbles
    rock = np.where(G['face'], fs, rs)
    rc = ramp('hi_lava_rock', q4(rock))
    haze = 0.5 * (1 - depth) ** 1.5 * ~G['face']
    rc = mixa(rc, np.array(rgb('#4A3260')), haze)
    sheen = np.where(G['shelf'] & (ripple > 0.75), 0.25 * depth, 0) + np.where(lip, 0.3, 0)
    warm = np.exp(-np.abs(XC - L['entry'][0]) / 18.0)               # rose near the lava, the sky's lilac far off
    gloss = mixa(np.array(rgb('#9A6496')) * np.ones((N, N, 1)), np.array(rgb('#E0785A')),
                 np.where(lip, 0.15 * warm, 0.35 + 0.65 * warm))         # the lip stays rose, so no orange line forms
    rc = mixa(rc, gloss, np.clip(np.where(lip, sheen * 0.8, sheen * 1.4), 0, 0.6))
    glow = fall_glow(L, G)
    _STILL[('glow', key)] = glow
    tex = np.clip((rock - 0.5) / 3.5, 0, 1)                           # the rock's own folds show through the glow
    lit = np.clip(glow * (0.12 + 0.6 * ss((tex - 0.4) / 0.3)), 0, 0.6)   # mostly on the folds that face it
    lit = np.where(np.abs(YC - edge) < 1.2, 0.25 * lit, lit)
    rc = mixa(rc, ramp('hi_lava_flow', 2.4 + 3.2 * glow * (0.6 + 0.5 * tex)), lit)
    img = np.where(G['rock'][..., None], rc, img)

    # where each fall begins, a short ragged tongue of lava on the shelf behind the lip, off to one side of it
    for F in L['falls']:
        top, _ = fall_span(F, G)
        y = int(math.floor(top)) - 1
        side = 1 if F['seed'] % 2 else -1
        x0 = F['x'] + side * 0.4
        for x in range(int(x0 - F['tw'] * 0.35), int(x0 + F['tw'] * 0.35) + 1):
            if 0 <= x < N and 0 <= y < N and G['shelf'][y, x]:
                st = 7.0 - 1.4 * abs(x + 0.5 - x0) / max(0.8, F['tw'] * 0.35)
                img[y, x] = mixa(img[y, x], ramp('hi_lava_flow', round(st * 4) / 4), 0.9)
    _STILL[key] = img
    return img


# ---- the plume

def axis(Pl, h):
    """The plume's centre column and half-width at height h above its base."""
    return Pl['bx'] - Pl['lean'] * h - Pl['curve'] * h * h, Pl['w0'] + Pl['grow'] * h


# each billow's place across the plume (share of the half-width) and size, by its number mod 3; each slot has a
# main billow and a smaller one bulging from its side
BILL = [((-0.28, 0.86), (0.58, 0.46)), ((0.30, 0.80), (-0.64, 0.42)), ((0.02, 0.84), (0.52, 0.38))]


def billows(L, P):
    """The billows at pose P: (column, row, radius, height above the base, kind). They run up a chain that moves by
    three slots a loop, so the chain at the loop's end is the chain at its start."""
    Pl = L['plume']
    M = Pl['count']
    out = []
    burst = burst_at(P)
    for i in range(-1, M + 1):
        u = ((i + 3.0 * P / POSES) / M) % 1.0
        for j, (off, size) in enumerate(BILL[i % 3]):
            uu = u + 0.35 / M * j
            h = Pl['top'] * uu ** 1.2 - 1.5
            cx, w = axis(Pl, h)
            r = w * size * (0.5 + 0.5 * ss(uu / 0.1))
            r *= 1.0 + 0.5 * burst * math.exp(-max(0.0, h) / 10.0)      # the lower billows fill out in a burst
            out.append((cx + off * w, Pl['by'] - h, r, h, j))
    return out


def burst_at(P):
    """The story's envelope: the steam and the glow swell after the wave breaks, then ease back."""
    return pk.hold(P % POSES, POSES, (10.5, 15.5), (18.0, 28.0))


def plume(L, P):
    """The plume at pose P as (colour, alpha) arrays. Each pixel takes the fullest billow over it; it is lit from the
    lava below and shaded on top, darker in the crease where that billow overlaps another, and warmer the lower its
    billow sits."""
    Pl = L['plume']
    best = np.full((N, N), -9.0)
    cin = np.zeros((N, N))
    lit = np.zeros((N, N))
    hgt = np.zeros((N, N))
    count = np.zeros((N, N))
    edge_n = vn(XX, YY, 1.8, 51) - 0.5
    for bx, by, r, h, j in billows(L, P):
        if r <= 0.4:
            continue
        dx, dy = (XC - bx) / r, (YC - by) / r
        d = np.hypot(dx, dy) + 0.55 * edge_n / max(1.0, r / 2.5)
        c = 1.0 - d                                                    # > 0 inside this billow
        count += c > 0.08
        score = c * r - 0.4 * j                                        # the fuller billow stands in front
        take = (c > -0.2) & (score > best)
        best = np.where(take, score, best)
        cin = np.where(take, c, cin)
        lit = np.where(take, np.clip(0.5 + 0.55 * dy + 0.2 * dx, 0, 1), lit)
        hgt = np.where(take, h, hgt)
    alpha = ss((best + 0.4) / 1.0)
    crease = (count >= 2) * (1 - ss(cin / 0.3))
    # thin at the very base over the hot water, thinning again high up as it spreads into the dusk
    hp = np.clip(Pl['by'] - YC, 0, None)
    alpha = alpha * (0.2 + 0.8 * ss((hp + 0.5) / 9.0)) * (1 - 0.5 * ss((hp - 24) / 34.0))
    hh = np.clip(hgt, 0, None)
    glow = np.exp(-hh / 20.0) * (0.85 + 0.4 * burst_at(P))
    high = ss(hh / 50.0)
    steam = ramp('hi_lava_steam', q4(3.0 + 6.4 * lit - 1.4 * crease - 2.8 * high))
    warm = ramp('hi_lava_glow', q4(1.4 + 5.4 * lit - 1.0 * crease + 2.4 * glow))
    col = mixa(steam, warm, np.clip(glow * (0.5 + 0.7 * lit), 0, 1))
    # soften the seams between billows a little (1-2-1 each way), weighted by how solid the steam is
    w = alpha[..., None] + 1e-3
    acc, wt = col * w * 4, w * 4
    for dx, dy, k in ((1, 0, 2), (-1, 0, 2), (0, 1, 2), (0, -1, 2), (1, 1, 1), (1, -1, 1), (-1, 1, 1), (-1, -1, 1)):
        acc = acc + np.roll(col * w, (dy, dx), axis=(0, 1)) * k
        wt = wt + np.roll(w, (dy, dx), axis=(0, 1)) * k
    col = mixa(col, acc / wt, 0.6)
    return col, np.clip(alpha, 0, 1)


# ---- the moving parts below the plume

# dark crust riding down each fall: (fall, share across from the heart, phase along it)
CRUST = [(1, 0.3, 0.1), (2, -0.25, 0.35), (2, 0.35, 0.8), (0, 0.0, 0.55)]


def lava(L, P, img):
    """The falls: bright bands sliding down, two band-lengths a loop, each fall at its own phase, and a few flecks of
    dark crust carried down twice a loop."""
    G = geo(L)
    if ('falls', id(L)) not in _STILL:
        _STILL[('falls', id(L))] = fall_cover(L, G)
    cover, core, along, which = _STILL[('falls', id(L))]
    ph = np.zeros((N, N))
    for i, F in enumerate(L['falls']):
        ph = np.where(which == i, F['ph'], ph)
    band = 0.5 + 0.5 * np.cos(2 * np.pi * (YY / 4.0 - 2.0 * P / POSES + ph / 4.0))
    st = 3.8 + 8.4 * core ** 0.5 + 0.7 * (band - 0.5) * core - 0.6 * along
    for i, off, p0 in CRUST:
        if i >= len(L['falls']):
            continue
        F = L['falls'][i]
        top, bot = fall_span(F, G)
        t = (p0 + 2.0 * P / POSES) % 1.0
        y = top + 0.5 + t * (bot - top - 1.5)
        _, cx, w = stream(F, G, y)
        x = cx + off * w / 2
        env = math.sin(math.pi * t) ** 0.7
        dk = np.exp(-((XC - x) / 0.6) ** 2 - ((YC - y) / 0.7) ** 2) * env * (which == i)
        st = st - 3.0 * dk
    col = ramp('hi_lava_flow', q4(st))
    return mixa(img, col, cover)


def wave_row(L, P):
    """The incoming swell's crest row at pose P, or None: it rolls in from the front and reaches the foot at 10."""
    if not 1.0 <= P <= 10.5:
        return None
    t = (P - 1.0) / 9.5
    fy = np.mean(L['foot'] and [p[1] for p in L['foot']])
    return 63.5 - (63.5 - fy) * (1 - (1 - t) ** 1.6)


def sea_moving(L, P, img):
    """The lava's light on the water under the entry (a band of it travels toward us), the swells' crests catching
    it, the incoming swell, the churn at the entry and the surf along the shelf's foot."""
    G = geo(L)
    hz = L['hz']
    ex, ew = L['entry']
    sea = G['sea'] & (YY > hz)
    footrow = G['foot'][None, :]
    below = YC - footrow
    burst = burst_at(P)
    # the path of lava light: thin broken level dashes under the entry, narrowing and dimming toward us; a band of
    # brighter light travels down it once a loop
    z = np.clip(below / 14.0, 0, 1)
    half = ew * (0.5 + 0.25 * z)
    dash = vn(XX * 0.42 + YY * 1.7, YY, 1.0, 61)
    travel = 0.7 + 0.3 * np.cos(2 * np.pi * (below / 12.0 - P / POSES))
    core = ss((half - np.abs(XC - ex)) / 3.0) * np.exp(-below / 13.0)
    a = core * ss((dash - 0.46) / 0.12) * travel * (0.85 + 0.3 * burst)
    crest = _STILL[('crest', id(L))]
    a = np.where(crest, np.maximum(a, 0.55 * np.exp(-np.abs(XC - ex) / (5.0 + 0.7 * np.clip(below, 0, 30))) * travel), a)
    halo = 0.5 * np.exp(-np.hypot((XC - ex) / (ew * 0.9), below / 3.0) ** 1.5) * (0.8 + 0.3 * burst)
    sea_ok = sea & (below > 0.5)
    img = mixa(img, ramp('hi_lava_shine', 2.5 + 2.0 * halo), np.where(sea_ok, halo, 0))
    a = np.where(sea_ok, np.clip(a, 0, 1), 0)
    img = mixa(img, ramp('hi_lava_shine', q4(4.0 + 2.8 * a)), q4(np.clip(1.5 * a, 0, 0.9)))
    # the incoming swell: a lit line with its shadow in front
    wr = wave_row(L, P)
    if wr is not None:
        y = wr + 0.6 * np.sin(XX / 7.0)
        t = (P - 1.0) / 9.5
        lineA = np.exp(-((YC - y) / 0.55) ** 2) * (0.35 + 0.45 * t)
        shad = np.exp(-((YC - y - 1.4) / 0.9) ** 2) * 0.45
        m = sea & (YC > footrow + 0.5)
        lit = mixa(np.array(rgb('#7A9CCC')), ramp('hi_lava_shine', 5.0), np.exp(-np.abs(XC - ex) / 9.0))
        img = np.where(m[..., None], mixa(mixa(img, ramp('hi_lava_sea', 0.5), shad * m), lit, lineA * m), img)
    # surf along the foot: thin, broken lines that shimmer slowly, and the break when the swell arrives
    brk = pk.hold(min(max(P, 0), POSES), POSES, (10.0, 12.5), (13.0, 19.0)) if 10.0 <= P <= 19.0 else 0.0
    sh = vn(XX - 6.0 * P / POSES * 4, YY * 3, 2.0, 71, period=None)
    surf = (np.abs(below - 0.6) < 0.8) * (0.25 + 0.45 * ss((sh - 0.45) / 0.3))
    surf = surf + (np.abs(below - 2.6) < 0.6) * 0.3 * ss((vn(XX + 2.0 * P / POSES * 4, YY, 2.6, 72) - 0.55) / 0.3)
    up = -below                                                         # rows above the foot
    span = ss((ew + 9.0 - np.abs(XC - ex - 3.0)) / 6.0)                # the break runs along the shelf by the entry
    reach = 0.5 + 3.2 * brk * span * (0.45 + 0.8 * vn(XX, np.zeros_like(XX), 1.6, 73))
    splash = brk * span * ss((reach - up) / 1.0) * ss((up + 2.0) / 1.2)
    lace = ss((vn(XX * 1.2, YY * 1.4, 1.4, 74) - 0.3) / 0.3)
    surf = np.clip(np.maximum(surf, splash * (0.35 + 0.6 * lace)), 0, 1)
    surf = surf * G['has'][None, :] * ((G['sea'] | G['face']) & (YC > G['edge'][None, :] + 0.5))
    near = np.exp(-np.abs(XC - ex) / 7.0)
    fc = mixa(FOAM[None, None, :] * np.ones((N, N, 1)), ramp('hi_lava_glow', 5.5), 0.6 * near)
    img = mixa(img, fc, q4(surf))
    # the churn where the lava meets the sea: boiling white and orange, the bubbling drifting slowly
    n1 = vn(XX - 8.0 * P / POSES, YY * 1.5, 2.0, 81, period=4)
    n2 = vn(XX + 8.0 * P / POSES, YY * 1.5, 2.0, 82, period=4)
    boil = 0.5 * (n1 + n2)
    hw = ew * (0.75 + 0.15 * burst)
    zone = ss((hw - np.abs(XC - ex)) / 3.0) * ss((below + 2.6 + 1.2 * burst) / 1.6) * ss((2.2 - below) / 1.6)
    ca = np.clip(zone * (0.55 + 0.6 * boil), 0, 1)
    cc = mixa(ramp('hi_lava_steam', 5.2 + 1.5 * boil), ramp('hi_lava_glow', q4(3.5 + 3.0 * boil)),
              np.clip(0.75 - 0.25 * boil + 0.2 * (below > 0), 0, 1))
    img = mixa(img, cc, q4(ca))
    return img


def calm_fade(L):
    """1 where a moving thing may show; on the face nothing changes at x 10-54 above row 28, faded over 4 px."""
    if L['art']:
        return np.ones((N, N))
    fy = ss((YY - 27.5) / 4.0)
    fx = np.maximum(ss((9.2 - XX) / 2.5), ss((XX - 54.8) / 2.5))
    return 1 - (1 - fy) * (1 - fx)


def scene(L, P):
    """Everything but the sparks and the birds at pose P (fractional poses lie between two)."""
    base = still(L)
    img = lava(L, P, base.copy())
    img = sea_moving(L, P, img)
    col, a = plume(L, P)
    img = mixa(img, col, a)
    m = calm_fade(L)
    return mixa(base, img, m)


# ---- spatter and birds, crisp on top

# a few slow sparks of spatter thrown up in the burst, out over the dark cliff where they show: (pose thrown, column
# offset from the entry, sideways and upward speed)
SPARKS = [(11.5, 6.0, 0.45, 1.5), (12.5, 8.0, 0.7, 1.25), (14.0, 5.0, 0.3, 1.7), (15.5, 9.0, 0.55, 1.35)]


def sparks(L, P, f):
    ex, ew = L['entry']
    G = geo(L)
    s = 1.0 if L['art'] else 0.8
    for p0, dx, vx, vy in SPARKS:
        t = P - p0
        if not 0 <= t <= 7:
            continue
        x = ex + dx * s + vx * t
        y = G['foot'][int(min(N - 1, max(0, ex)))] - 2.0 - s * (vy * t - 0.2 * t * t)
        life = 1 - t / 7.0
        col = pk.mix('#B8241E', '#FFE07A', life)
        for q, (c, a) in pk.part_cover(['o'], {'o': col}, x, y).items():
            if q in f:
                f[q] = pk.mix(f[q], c, a * (0.4 + 0.6 * life))


# A distant tropicbird, after waimea_canyon.py's: wings level in a shallow M, tilted in a bank, raised in a soft V;
# flying right, mirrored for flying left, never rotated. 'W' the lit side in the dusk's warm off-white, 'L' the shaded
# side lilac-grey, 'K' the black wing bars, 'Y' the bill. Seven pixels of wing in the art version, five on the face.
SPRITES = {True: {'level': [".KW.LK.",
                            "K..W..K",
                            "...WWY."],
                  'bank': [".KW....",
                           "K..W.L.",
                           "...WWYK"],
                  'raised': ["K.....K",
                             ".W...L.",
                             "..WWY.."]},
           False: {'level': ["KW.LK",
                             "..WY."],
                   'bank': ["KW...",
                            "..WYL",
                            "....K"],
                   'raised': ["K...K",
                              ".W.L.",
                              "..WY."]}}
BIRD_COL = {'W': '#F6E4D2', 'L': '#B8A8C8', 'K': '#2A2240', 'Y': '#F0A040', 'S': '#E4D4D4'}


def bird(B, P, art):
    """A tropicbird circling slowly at pose P: {(x, y): colour}. Seen from the side its circle is a flat ellipse:
    level glide along it, a bank at each end, now and then its wings raised. Its streamer trails nearly level behind
    it, 3-4 px, parting at its end."""
    ph = 2 * math.pi * (B['phase'] + B['turn'] * P / POSES)
    x = int(round(B['cx'] + B['rx'] * math.sin(ph)))
    y = int(round(B['cy'] + B['ry'] * math.cos(ph)))
    vx = B['turn'] * math.cos(ph)
    right = vx > 0
    turning = abs(vx) < 0.38
    raised = int(round(P + 8 * B['phase'])) % 11 in (3, 4)
    kind = 'bank' if turning else 'raised' if raised else 'level'
    rows = SPRITES[art][kind]
    if not right:
        rows = [r[::-1] for r in rows]
    by, bx = next((r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == 'Y')
    ax, ay = x - bx, y - by
    out = {}
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch != '.':
                out[(ax + c, ay + r)] = BIRD_COL[ch]
    back = -1 if right else 1
    length = 4 if art else 3
    for d in range(length):
        q = (x + back * (2 + d), y + (1 if d >= length - 2 else 0))
        if q not in out:
            out[q] = BIRD_COL['S']
    if art:
        q = (x + back * (1 + length), y)
        if q not in out:
            out[q] = BIRD_COL['S']
    return out


# ---- composing

def hexf(img):
    v = np.clip(np.round(img), 0, 255).astype(int)
    return {(x, y): '#%02X%02X%02X' % tuple(v[y, x]) for y in range(N) for x in range(N)}


def frame(k, art):
    """Frame k: the scene at its pose blended evenly with the scene a third and two thirds of a pose before, then the
    sparks and the birds, crisp, on top."""
    L = ART if art else FACE
    P = pose(k)
    img = (scene(L, P) + scene(L, P - 1 / 3) + scene(L, P - 2 / 3)) / 3
    f = hexf(img)
    sparks(L, P, f)
    for B in L['birds']:
        for q, c in bird(B, P, art).items():
            if q in f:
                f[q] = c
    return f


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'entry')


KEYS = [0, 9, 15, 18, 21, 24, 30, 39]


def moments():
    """Eight moments of each version, at 8x, and at 1x and 2x together; every frame at 2x."""
    folder = os.path.join(pk.DESIGNS, SLUG)
    for version in ('face', 'art'):
        fr = pk._frames(SLUG, version)
        big = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        small = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(KEYS):
            im = Image.fromarray(fr[k].astype('uint8'))
            big.paste(im.resize((512, 512), Image.NEAREST), (i % 4 * 516, i // 4 * 516))
            small.paste(im, (8 + i * 136 + 32, 8))
            small.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 80))
        big.save(os.path.join(folder, f'zoom-moments-{version}.png'))
        small.save(os.path.join(folder, f'panel-moments-{version}.png'))
        sheet = Image.new('RGB', (8 * 132, 6 * 132), (36, 36, 36))
        for k, f in enumerate(fr):
            sheet.paste(Image.fromarray(f.astype('uint8')).resize((128, 128), Image.NEAREST),
                        (k % 8 * 132, k // 8 * 132))
        sheet.save(os.path.join(folder, f'sheet2x-{version}.png'))


FACE_SKY = sky_stops(FACE['hz'])
KEEP = [pk.stops_colour(FACE_SKY, y) for y in range(30)] + list(TEXT)

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'quick':
        os.makedirs(os.path.join(pk.DESIGNS, SLUG), exist_ok=True)
        ks = [int(a) for a in sys.argv[2:]] or KEYS[:4]
        sheet = Image.new('RGB', (len(ks) * 520 + len(ks) * 140, 520 * 2), (30, 30, 30))
        for col, k in enumerate(ks):
            for row, art in enumerate((True, False)):
                im = Image.new('RGB', (N, N))
                for p, c in frame(k, art).items():
                    im.putpixel(p, tuple(int(v) for v in rgb(c)))
                sheet.paste(im.resize((512, 512), Image.NEAREST), (col * 520, row * 520))
                sheet.paste(im, (len(ks) * 520 + col * 140, row * 520))
                sheet.paste(im.resize((128, 128), Image.NEAREST), (len(ks) * 520 + col * 140, row * 520 + 80))
        sheet.save(os.path.join(pk.DESIGNS, SLUG, 'quick.png'))
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, text=TEXT, skies={'violet dusk': FACE_SKY[:6]}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    pk.finish(problems, code)
