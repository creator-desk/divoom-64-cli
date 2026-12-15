"""seven-mile-bridge: Seven Mile Bridge, from the Florida series.

The picture. Bright midday in the Keys, seen from a little above the water. The long, low concrete bridge starts large
at the lower left corner, leaves its near piers standing in the turquoise, and sweeps in one long gentle curve to a
thread on the horizon. Each pier stands a fixed share nearer the horizon than the last (PIERS), so the spans shrink
and bunch with distance instead of reading as a fence. The sun is high on the left: the parapets catch it, the side
that faces us is in blue-grey shade, and a soft shadow lies on the water to the right. The deck is plain, pale
concrete with no lane lines. Beyond it the older bridge runs alongside, lower, narrow and rust-stained, with one span
gone. The water is pale aqua over sand flats, turquoise, and sapphire in a channel that winds under the bridge, with
seagrass showing through. On the horizon are a small green key with two palms, a white sail, and low trade-wind
cumulus under a deep clear sky. Frigatebirds hang overhead: long narrow wings bent at the wrist, and a long tail that
forks at its end. No people, no signs, no lettering.

Something alive. A red car and a blue one creep away along the bridge and dwindle into the thread while a gold van
comes the other way. Cloud shadows cross the sand flats, then the bridge. The birds hover, tilt one way, then the
other, each in its own time. The sail goes out along the horizon, comes about and returns. The sun's net of light
drifts slowly over the shallows.

The loop. 48 frames at 200 ms, on the series' shared beat of three frames: two may change and the third holds, so
there are 32 poses. Frame 0 has the red car on the near bridge and the van far out. They pass each other and leave,
and the bridge lies empty while the cloud shadows reach it. Then the cars enter again, and the last pose runs into
frame 0: each vehicle's way is one unbroken run that crosses the loop's join. The bridges are polygons in true
perspective, drawn once; vehicles, birds and sail are hand-drawn sprites at whole pixels, never rotated.

The face. The horizon is lower, at row 30, so the clock and the date stand on still blue sky. The birds keep to the
side columns, and the clouds and the palms are still. Ramps: the series' fl_ ramps (listed in manatee_spring.py), and
this picture's fl_keys_ ramps: concrete, rust, cloud, grass and frigate.
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'seven-mile-bridge'
FRAMES, SPEED = 48, 200
META = {"title": "Seven Mile Bridge", "category": "nature",
        "description": "The Overseas Highway's long bridge curves across turquoise shallows to the horizon, the old "
                       "broken bridge beside it and frigatebirds hanging on the wind. #florida #bridge #pixelart"}
# the series' pair: a warm white clock and a coral-pink date
TEXT = ('#FFFAF0', '#FFC6B8')

# ---- the Florida series' ramps this picture uses, as in manatee_spring.py

pk.register_ramps({
    'fl_sky': pk.make_ramp(['#0A2C7C', '#1240A0', '#1A58BA', '#2E78CE', '#5A9EDE', '#96C6EC', '#D2EAF6']),
    'fl_aqua': pk.make_ramp(['#061E5C', '#0A3888', '#0C5CA8', '#0E86B8', '#14ACC0', '#3ECAC6', '#86E2D4',
                             '#CCF6EA']),
    'fl_sand': pk.make_ramp(['#5C5246', '#887A64', '#B4A284', '#D4C4A2', '#E8DCBE', '#F6EED8', '#FFFBF0']),
    'fl_palm': pk.make_ramp(['#0A1A14', '#132E20', '#1E462C', '#2E623A', '#467E48', '#66A05C', '#98C47E']),
    'fl_bark': pk.make_ramp(['#1E1612', '#3A2C24', '#5C4A3C', '#7E6A58', '#A08C78', '#C2B2A0', '#E0D6C8']),
})

# ---- this picture's materials

pk.register_ramps({
    # the new bridge: sun-bleached concrete, blue-grey in shade, warm cream in the sun
    'fl_keys_concrete': pk.make_ramp(['#26385C', '#48587A', '#76829A', '#A8AEB4', '#D6D2C6', '#F2EAD8', '#FFFAEC']),
    # the old bridge: weathered and rust-stained
    'fl_keys_rust': pk.make_ramp(['#2A2A3C', '#4A4450', '#70605E', '#96806E', '#B8A48C', '#D8C8AC']),
    # trade-wind cumulus: a soft blue underside to a warm white crown
    'fl_keys_cloud': pk.make_ramp(['#5E9AD8', '#86B6E6', '#B2D2F0', '#DCEAF6', '#F8F8F4', '#FFFEF6']),
    # seagrass seen through a fathom of clear water
    'fl_keys_grass': pk.make_ramp(['#084058', '#0C5666', '#147070', '#2A8C80', '#4CA892']),
    # the frigatebirds: near-black, a dusky blue where an edge meets the sky
    'fl_keys_frigate': pk.make_ramp(['#0A0C1C', '#141A34', '#24305A', '#3A5290']),
})


def ramp(name, step):
    return pk.shade(name, step)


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


def sstep(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * np.asarray(t)[..., None]


def ramp_img(name, steps):
    """A ramp sampled at an array of fractional steps."""
    r = np.array([rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    s = np.clip(steps, 0, len(r) - 1.0001)
    i = np.floor(s).astype(int)
    return lerp(r[i], r[i + 1], s - i)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


# ---- the layout: the horizon's row (the first row of water) in each version

HORIZON = {True: 21, False: 30}


def sky_stops(art):
    """Deep clear blue overhead, behind the clock and the date, paling softly low down behind the clouds."""
    if art:
        return [(0, ramp('fl_sky', 1.9)), (8, ramp('fl_sky', 3.0)), (14, ramp('fl_sky', 4.2)),
                (20, ramp('fl_sky', 6.4)), (63, ramp('fl_sky', 6.4))]
    return [(0, ramp('fl_sky', 1.8)), (8, ramp('fl_sky', 2.2)), (16, ramp('fl_sky', 2.6)), (23, ramp('fl_sky', 3.1)),
            (29, ramp('fl_sky', 6.2)), (63, ramp('fl_sky', 6.2))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


# ---- the clouds: low trade-wind cumulus, flat-bottomed, round-topped, lit from the upper left

# none stands behind the key: white between the palms reads as letters. Each cloud: (base row above the horizon, its puffs (x, height above the base, radius))
CLOUDS = {
    True: [(2, [(38, 1.0, 2.0), (42, 2.6, 2.8), (47, 4.6, 4.0), (53, 3.6, 3.6), (58, 2.0, 2.8), (62, 1.0, 2.0)])],
    False: [(2, [(43, 0.4, 1.6), (46, 1.0, 2.4), (49.5, 1.2, 2.6), (53, 1.6, 2.8), (57, 4.2, 3.8), (62, 5.6, 4.2)])],
}


def clouds(im, art):
    hy = HORIZON[art]
    for base, puffs in CLOUDS[art]:
        by = hy - base
        for y in range(N):
            for x in range(N):
                best = None
                for px, ph, r in puffs:
                    d = math.hypot(x + 0.5 - px, (y + 0.5 - (by - ph)) * 1.1) / r
                    if d < 1 and (best is None or d < best[0]):
                        best = (d, px, by - ph, r)
                if best is None or y >= by:
                    continue
                d, px, py, r = best
                lit = ((px - x - 0.5) * 0.5 + (py - y - 0.5)) / r
                low = (by - y) / 7.0
                s = 5.6 + 2.6 * lit + 2.4 * min(1.0, low)
                put(im, x, y, ramp('fl_keys_cloud', min(9.4, max(2.0, s))), min(1.0, (1 - d) * 5.0))


# ---- the sea


def sea_depth(art):
    """How deep the water is at each pixel, 0 (a sand bar) .. 1 (a channel), and where the seagrass grows. Shapes are
    laid out in places across and away from us, so they flatten toward the horizon."""
    hy = HORIZON[art]
    span = 64.0 - hy
    v = np.clip((YY + 0.5 - hy) / span, 0.004, 1)              # 0 the horizon, 1 the panel's foot
    w = np.log(v + 0.10) * 9.0                                 # away from us, evenly spaced to the eye
    u = (XX - 32) / (0.30 + 0.9 * v)                           # across
    wob = 5.0 * (vn(u, w * 1.6, 11.0, 5) - 0.5)
    d = 0.40 + 0.34 * (vn(u, w * 2.2, 15.0, 8) - 0.5)
    d += 0.62 * (1 - sstep(v / 0.16))                          # the open sea at the horizon: sapphire
    # the channel: a sapphire ribbon that winds from the right edge under the bridge
    cv = 0.285 + 0.0042 * (XX - 32) + 0.016 * np.sin(XX / 6.5)
    d += 0.50 * np.exp(-((v - cv - 0.004 * wob) / (0.055 + 0.03 * vn(XX, 0, 9.0, 4))) ** 2)
    # the sand flats: pale bars
    for bx, bv, rx, rv, amp in ((50, 0.60, 17, 0.085, 0.42), (31, 0.83, 13, 0.07, 0.30), (25, 0.20, 10, 0.02, 0.35),
                                (60, 0.93, 12, 0.08, 0.34), (6, 0.47, 9, 0.05, 0.26)):
        q = np.hypot((XX - bx + wob) / rx, (v - bv + 0.004 * wob + 0.0022 * (XX - bx)) / rv)
        d -= amp * (1 - sstep((q - 0.35) / 0.9))
    g = np.zeros((N, N))
    for gx, gv, rx, rv in ((44, 0.76, 9, 0.045), (57, 0.745, 5, 0.03), (33, 0.60, 6, 0.028), (50, 0.93, 6, 0.04)):
        q = np.hypot((XX - gx + 1.3 * wob) / rx, (v - gv + 0.008 * wob) / rv) + 0.9 * (vn(XX, YY * 1.7, 3.2, 21) - 0.5)
        g = np.maximum(g, 1 - sstep((q - 0.62) / 0.5))
    return np.clip(d, 0.04, 1.0), g, v


WAVES = [((0.83, 0.31), 1, 0.0, 5.6), ((-0.42, 0.81), -1, 1.7, 7.0), ((0.21, -0.88), 1, 3.1, 8.4)]


def shimmer(v, p):
    """The sun's slow net of light at pose p, 0..1: three ripples, each travelling one wavelength a loop."""
    sq = 0.55 + 0.75 * v
    X, Y = (XX - 32) / sq * 0.62, np.log(v + 0.12) * 21.0
    wx, wy = 3.2 * (vn(X, Y, 5.0, 11) - 0.5), 3.2 * (vn(X, Y, 5.0, 12) - 0.5)
    total = 0.0
    for (ux, uy), dirn, ph, wave in WAVES:
        k = 2 * math.pi / wave
        total = total + np.sin(k * (ux * (X + wx) + uy * (Y + wy)) + ph + dirn * 2 * math.pi * p / BEATS)
    return np.round(np.exp(-(total / 0.6) ** 2) * 4) / 4


def sea(art):
    """The sea before its light: sand, turquoise and sapphire by depth, seagrass showing through."""
    d, g, v = sea_depth(art)
    im = ramp_img('fl_aqua', 8.35 - 7.0 * d ** 0.8)
    im = lerp(im, ramp_img('fl_sand', np.full((N, N), 8.4)), 0.55 * sstep((0.24 - d) / 0.2))
    im = lerp(im, ramp_img('fl_keys_grass', 4.0 + 4.0 * vn(XX, YY * 1.6, 2.4, 22)), 0.8 * g)
    return im, d, g, v


# ---- the bridges, in perspective. A place on a bridge is given by q, how far below the horizon its deck's middle
# shows on the panel, as a share of the water's height: 1 at the panel's foot, 0 at the horizon.

F = 60.0             # the eye's distance from the panel, in pixels


def road(art, q):
    """The new bridge's plan: (screen x, rows below the horizon) of its deck's middle at q."""
    span = 64.0 - HORIZON[art]
    return 52.5 - 58.0 * q ** 0.52, q * span


class Bridge:
    """A bridge of constant width and height along a plan, drawn as polygons. Lengths are in units of the eye's
    height above its deck; a point s across (right +) and h above the deck projects to the panel."""

    def __init__(self, art, plan, width, high, deck):
        self.hy, self.plan, self.width, self.high, self.deck, self.art = HORIZON[art], plan, width, high, deck, art

    def world(self, q):
        sx, d = self.plan(self.art, q)
        z = F / max(d, 1e-3)
        return (sx - 32.0) * z / F, z

    def at(self, q, s=0.0, h=0.0, along=0.0, east=0.0):
        """The panel place of the point at q, s across the deck, h above it, `along` further on, `east` to the right."""
        x, z = self.world(q)
        x2, z2 = self.world(q * 0.985)
        ln = math.hypot(x2 - x, z2 - z)
        tx, tz = (x2 - x) / ln, (z2 - z) / ln
        x, z = x + s * tz + along * tx + east, z - s * tx + along * tz
        z = max(z, 0.4)
        return 32.0 + F * x / z, self.hy + F * (1.0 - h) / z


# (half the deck's width, its height above the water, its depth)
NEW, OLD = (0.15, 0.46, 0.075), (0.08, 0.26, 0.075)

SS = 8


class Layer:
    """Polygons painted at 8 times the panel's size, then brought down with crisp edges."""

    def __init__(self):
        self.im = Image.new('RGBA', (N * SS, N * SS), (0, 0, 0, 0))
        self.dr = ImageDraw.Draw(self.im)

    def poly(self, pts, colour):
        self.dr.polygon([(x * SS, y * SS) for x, y in pts], fill=tuple(int(round(c)) for c in arr(colour)) + (255,))

    def done(self, lo=0.22, hi=0.72):
        a = np.asarray(self.im, float)
        al = a[..., 3:] / 255.0
        col = (a[..., :3] * al).reshape(N, SS, N, SS, 3).sum(axis=(1, 3))
        cov = al.reshape(N, SS, N, SS, 1).sum(axis=(1, 3))
        return col / np.maximum(cov, 1e-6), np.clip((cov[..., 0] / SS / SS - lo) / (hi - lo), 0, 1)


def hull(pts):
    """The convex outline of some points."""
    pts = sorted(set(pts))
    out = []
    for seq in (pts, pts[::-1]):
        part = []
        for p in seq:
            while len(part) > 1 and ((part[-1][0] - part[-2][0]) * (p[1] - part[-2][1])
                                     - (part[-1][1] - part[-2][1]) * (p[0] - part[-2][0])) <= 0:
                part.pop()
            part.append(p)
        out += part[:-1]
    return out


def hazed(art, c, q):
    """Far things take a little of the horizon's blue."""
    return mix(c, ramp('fl_sky', 6.0), 0.45 * (1 - smoothstep(q / 0.16)))


def qs(a, b, ratio=0.965):
    """Places from b (near) down to a (far), closer together as they go."""
    out = [b]
    while out[-1] * ratio > a:
        out.append(out[-1] * ratio)
    return out + [a]


# the new bridge's piers: each a fixed share nearer the horizon than the last, so the spans shrink and bunch
PIERS = [0.93 * 0.765 ** i for i in range(13)]


def piers(layer, br, places, ramp_name, across, along, lit, dark):
    for q in sorted(places):
        foot = [br.at(q, s, -br.high, a) for s in (-across, across) for a in (-along, along)]
        head = [br.at(q, s, -0.02, a) for s in (-across, across) for a in (-along, along)]
        layer.poly(hull(foot + head), hazed(br.art, ramp(ramp_name, dark), q))
        # the end that faces us, a little lighter
        layer.poly(hull([br.at(q, s, h, -along) for s in (-across, across) for h in (-br.high, -0.02)]),
                   hazed(br.art, ramp(ramp_name, lit), q))


def new_bridge(art):
    br = Bridge(art, road, *NEW)
    la = Layer()
    piers(la, br, PIERS, 'fl_keys_concrete', 0.07, 0.07, 5.4, 3.2)
    steps = qs(0.006, 1.5)
    w = br.width
    for a, b in reversed(list(zip(steps, steps[1:]))):           # far to near
        m = (a + b) / 2

        def strip(s0, h0, s1, h1, step):
            la.poly([br.at(a, s0, h0), br.at(b, s0, h0), br.at(b, s1, h1), br.at(a, s1, h1)],
                    hazed(art, ramp('fl_keys_concrete', step), m))
        strip(w, 0.02, w, -br.deck, 4.4)                         # the side that faces us, in shade
        strip(w - 0.03, 0.02, w + 0.004, 0.015, 9.6)             # the near parapet, catching the sun
        strip(-w, 0, w - 0.03, 0, 5.9)                           # the roadway
        strip(-w, 0.0, -w + 0.035, 0.0, 9.0)                     # the far parapet
    # far out the bridge is a thread: keep it a whole pixel
    for a, b in zip(steps, steps[1:]):
        if a < 0.10:
            (x0, y0), (x1, y1) = br.at(a), br.at(b)
            la.poly([(x0, y0 - 0.45), (x1, y1 - 0.45), (x1, y1 + 0.5), (x0, y0 + 0.5)],
                    hazed(art, ramp('fl_keys_concrete', 8.6), (a + b) / 2))
    return la.done()


def old_road(art, q):
    """The old bridge's plan: alongside the new one, beyond it."""
    x, d = road(art, q)
    return x - 24.0 * q - 1.5, d


GAP = (0.235, 0.315)             # where the old bridge's span is gone


def old_bridge(art):
    br = Bridge(art, old_road, *OLD)
    la = Layer()
    places = [p for p in (0.66 * 0.80 ** i for i in range(10)) if not GAP[0] < p < GAP[1]] + [GAP[0] * 0.97,
                                                                                         GAP[1] * 1.03]
    piers(la, br, places, 'fl_keys_rust', 0.06, 0.10, 4.6, 2.6)
    for lo_, hi_ in ((GAP[1], 1.1), (0.02, GAP[0])):
        steps = qs(lo_, hi_)
        for a, b in reversed(list(zip(steps, steps[1:]))):
            w = br.width
            la.poly([br.at(a, w, 0.0), br.at(b, w, 0.0), br.at(b, w, -br.deck), br.at(a, w, -br.deck)],
                    hazed(art, ramp('fl_keys_rust', 3.4), (a + b) / 2))
            la.poly([br.at(a, -w), br.at(b, -w), br.at(b, w), br.at(a, w)],
                    hazed(art, ramp('fl_keys_rust', 7.4), (a + b) / 2))
    return la.done()


def bridge_shadow(art, which):
    """The soft shadow a bridge lays on the water, to its right: 0..1."""
    br = Bridge(art, road, *NEW) if which == 'new' else Bridge(art, old_road, *OLD)
    la = Layer()
    east = 0.16 if which == 'new' else 0.10
    spans = [(0.02, 1.5)] if which == 'new' else [(0.02, GAP[0]), (GAP[1], 1.1)]
    for lo_, hi_ in spans:
        steps = qs(lo_, hi_)
        for a, b in zip(steps, steps[1:]):
            w = br.width * 0.95
            la.poly([br.at(a, -w, -br.high, east=east), br.at(b, -w, -br.high, east=east),
                     br.at(b, w, -br.high, east=east), br.at(a, w, -br.high, east=east)], '#000000')
    _, cov = la.done(0.0, 1.0)
    pad = np.pad(cov, 1, mode='edge')
    soft = (pad[:-2, 1:-1] + pad[2:, 1:-1] + pad[1:-1, :-2] + pad[1:-1, 2:] + 2 * cov) / 6
    return soft


# ---- the key on the horizon

KEY = ['.....pp.........',
       '...pPPPp........',
       '..p..t..p..pp...',
       '.....t...pPPPp..',
       '.pp..t..p..t..p.',
       'pPPpGtGG...tGG..',
       '.tGGGGGGGGGGGGG.',
       'GGGggGGGggGGGggG',
       '.ssssssssssssss.']
KEY_LEGEND = {'p': ('fl_palm', 5.6), 'P': ('fl_palm', 4.0), 't': ('fl_bark', 4.6), 'G': ('fl_palm', 4.6),
              'g': ('fl_palm', 2.8), 's': ('fl_sand', 8.4)}
KEY_X = {True: 3, False: 2}


def key(im, art):
    top = HORIZON[art] - len(KEY) + 1
    for j, row in enumerate(KEY):
        for i, ch in enumerate(row):
            if ch in KEY_LEGEND:
                put(im, KEY_X[art] + i, top + j, mix(ramp(*KEY_LEGEND[ch]), ramp('fl_sky', 6.0), 0.14))


# ---- the sailboat: out along the horizon, about, and back

BOAT = {'right': ['..w.', '..wv', '.wwv', 'wwwv', 'hhhh'],
        'turn': ['.w..', '.w..', '.wv.', '.wv.', '.hh.'],
        'left': ['.w..', 'vw..', 'vww.', 'vwww', 'hhhh']}
BOAT_LEGEND = {'w': '#FFFBF0', 'v': '#C4DCEC', 'h': '#34507C'}
BOAT_X = {True: 25, False: 26}


def boat(im, art, p):
    if p < 14:
        dx, pose = p // 2, 'right'
    elif p < 17:
        dx, pose = 7, 'turn'
    elif p < 30:
        dx, pose = 7 - (p - 17) // 2, 'left'
    else:
        dx, pose = 0, 'turn'
    rows = BOAT[pose]
    top = HORIZON[art] + (2 if art else 3) - len(rows)          # on the face, clear of the clock's rows
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in BOAT_LEGEND:
                put(im, BOAT_X[art] + dx + i, top + j, BOAT_LEGEND[ch])


# ---- the vehicles

# seen a little from above, leaning with the road, largest first: (least rows below the horizon, sprite). R the paint,
# L its sunlit top, W glass, K the shade beneath
CARS = [(34, ['..LLL', '.WWWW', '.RRRR', 'RRRR.', 'KKKK.']),
        (25, ['.LLL', '.WWW', 'RRR.', 'KKK.']),
        (17, ['.LL', 'RRR', 'KK.']),
        (10, ['LL', 'RR']),
        (5, ['R'])]
VANS = [(34, ['.LLLL', '.LLLL', '.RRRR', 'WWWW.', 'RRRR.', 'KKKK.']),
        (25, ['.LLL', '.LLL', 'WWW.', 'RRR.', 'KKK.']),
        (17, ['.LL', 'WW.', 'RR.']),
        (10, ['LL', 'WW']),
        (5, ['R'])]
PAINT = {'red': ('#C83C40', '#F07860'), 'gold': ('#D89020', '#FFD060'), 'blue': ('#1C6C8C', '#58B4C0')}

# (paint, sprites, lane across the deck, how many poses' travel from the near end it is at pose 0, +1 going away /
#  -1 coming)
TRAFFIC = [('red', CARS, 0.07, 6, 1), ('blue', CARS, 0.07, 1, 1), ('gold', VANS, -0.08, 14, -1)]


def vehicle_place(start, way, p):
    """Where a vehicle is at pose p: q, its place along the bridge, or None when it is off the panel or too far to
    see. It creeps the bridge's length in 26 poses, in even shares of its distance, so it dwindles steadily."""
    t = ((p + start) % BEATS) if way > 0 else ((start - p) % BEATS)
    if t > 25:
        return None
    return 1.12 * 0.885 ** t


def vehicles(im, art, p):
    br = Bridge(art, road, *NEW)
    for paint, sprites, lane, start, way in TRAFFIC:
        q = vehicle_place(start, way, p)
        if q is None:
            continue
        x, y = br.at(q, lane)
        d = y - HORIZON[art]
        rows = next((s for least, s in sprites if d >= least), None)
        if rows is None:
            continue
        dark, light = PAINT[paint]
        legend = {'R': dark, 'L': light, 'W': '#34507C', 'K': '#6E7890'}
        x0, y0 = int(round(x - len(rows[0]) / 2)), int(round(y)) - len(rows) + 1
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in legend:
                    put(im, x0 + i, y0 + j, legend[ch], 1.0 if d >= 10 else 0.7)


# ---- the frigatebirds: hand-drawn poses, never rotated

# K black, k a softer edge. Long narrow wings bent sharply at the wrist, a slim body, a deeply forked tail
BIRDS = {
    'big': {
        'level': ['...KK...........',
                  '..KKKK......KK..',
                  '.KK..KKK..KKKKK.',
                  'KK.....KKKKK..KK',
                  'k......KKKK....k',
                  '.....KKK........',
                  '...KKK..........',
                  '.kK.K...........',
                  '...k............'],
        'down': ['..KK............',
                 '.KKKKK..........',
                 'KK..KKK.........',
                 'k.....KKKKK.....',
                 '......KKKKKKK...',
                 '....KKK...KKKK..',
                 '..KKK........KK.',
                 '.k.K..........k.',
                 '..k.............'],
        'up': ['............KK..',
               '..........KKKKK.',
               '...KK...KKKK..KK',
               '.KKKKKKKKKK....k',
               'KK....KKKK......',
               'k....KKK........',
               '...KKK..........',
               '.kK.K...........',
               '...k............'],
    },
    'small': {
        'level': ['...KK.....',
                  '.KKKKK.KK.',
                  'KK..KKKKKK',
                  'k...KKK..k',
                  '...KK.....',
                  '.KK.......',
                  'k.k.......'],
        'down': ['.KK.......',
                 'KKKKK.....',
                 'k..KKKK...',
                 '....KKKKK.',
                 '...KK..KKK',
                 '.KK......k',
                 'k.k.......'],
        'up': ['.......KK.',
               '.KK..KKKKK',
               'KKKKKKK..k',
               'k..KKK....',
               '...KK.....',
               '.KK.......',
               'k.k.......'],
    },
}


def cloud_shadow(art, p):
    """The shade of passing cumulus on the water and the bridge, 0..1: two or three soft rounds, moving left."""
    hy = HORIZON[art]
    if not 3 <= p <= 29:
        return np.zeros((N, N))
    v = (YY + 0.5 - hy) / (64.0 - hy)
    cx = 84.0 - 4.0 * (p - 3)
    s = np.zeros((N, N))
    for dx, cv, rx, rv in ((0, 0.62, 11, 0.12), (9, 0.55, 9, 0.10), (-9, 0.57, 8, 0.08)):
        q = np.hypot((XX - cx - dx) / rx, (v - cv) / rv) + 0.25 * (vn(XX - cx, YY, 4.0, 31) - 0.5)
        s = np.maximum(s, 1 - sstep((q - 0.35) / 0.85))
    return s * (YY >= hy)


_STILL = {}


def still(art):
    if art not in _STILL:
        hy = HORIZON[art]
        back = np.zeros((N, N, 3))
        for y in range(N):
            back[y, :] = arr(sky_colour(art, y))
        clouds(back, art)
        water, d, g, v = sea(art)
        back[hy:] = water[hy:]
        back[hy] = 0.55 * back[hy] + 0.45 * arr(ramp('fl_aqua', 3.4))
        _STILL[art] = dict(back=back, d=d, g=g, v=v, new=new_bridge(art), old=old_bridge(art),
                           snew=bridge_shadow(art, 'new'), sold=bridge_shadow(art, 'old'))
    return _STILL[art]


def frame_at(p, art):
    S = still(art)
    hy = HORIZON[art]
    im = S['back'].copy()
    light = shimmer(S['v'], p) * (0.08 + 0.22 * sstep(S['v'] / 0.5)) * (1 - 0.55 * S['d']) * (1 - 0.5 * S['g'])
    sh = np.maximum(S['snew'], 0.8 * S['sold'])
    light = light * (1 - 0.8 * sh)
    im[hy + 1:] = lerp(im, arr('#F2FFF4'), light)[hy + 1:]
    im[hy:] = lerp(im, im * 0.42 + arr(ramp('fl_aqua', 1.6)) * 0.36, 0.55 * sh)[hy:]
    key(im, art)
    boat(im, art, p)
    for name in ('old', 'new'):
        col, cov = S[name]
        im = lerp(im, col, cov)
    vehicles(im, art, p)
    cs = cloud_shadow(art, p)
    im = lerp(im, im * np.array([0.50, 0.72, 0.84]), 0.8 * cs)
    birds(im, art, p)
    return im


# each bird: (size, x, y, phase of its hover); on the face they keep to the side columns
FLOCK = {True: [('big', 6, 2, 0), ('small', 31, 6, 13), ('small', 50, 3, 22)],
         False: [('small', 0, 9, 0), ('small', 55, 4, 13)]}
# the hover, by pose: (pose, dx, dy). A long hang, a tilt one way with a small drift, back, and a tilt the other way
HOVER = [(0, 'level', 0, 0), (9, 'up', 0, -1), (14, 'level', 0, -1), (20, 'down', 0, 0), (25, 'level', 0, 0)]


def birds(im, art, p):
    for size, x, y, ph in FLOCK[art]:
        pose, dx, dy = [h[1:] for h in HOVER if h[0] <= (p + ph) % BEATS][-1]
        for j, row in enumerate(BIRDS[size][pose]):
            for i, ch in enumerate(row):
                if ch == 'K':
                    put(im, x + dx + i, y + dy + j, ramp('fl_keys_frigate', 1.5))
                elif ch == 'k':
                    put(im, x + dx + i, y + dy + j, ramp('fl_keys_frigate', 6), 0.8)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'passing')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'noon': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
