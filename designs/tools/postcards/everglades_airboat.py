"""everglades-airboat: Everglades, the third design of the Florida series.

The picture. The river of grass at sunset, seen from a little above the sawgrass. Under a sky that runs from deep blue
overhead through violet and rose to coral and gold low down, a low sun sits just above a flat horizon. The sawgrass
prairie stretches away to it, golden green where the low light shines through the blades and olive in their shade,
hazed to coral far off, with dark tree islands (hammocks) on the horizon: rounded clumps and a cypress dome,
silhouettes with a warm rim. A winding channel of open water comes from under the sun, mirroring the gold, joins a
long reach of open water that runs across the prairie, and a near arm of the channel curves toward us, mirroring the
pink and rose of the sky. Each bank is a 1 px line of grass shade, with the far bank's reflection under it, and dense
thin blades of sawgrass fill the foreground.

An airboat skims along the reach: a flat white hull with a teal stripe along its side, a raised driver's seat with a
tiny driver, an engine and the big round caged fan at its stern, its rudders behind. It is drawn in the library's own
colours, with no name, mark, lettering or number. A white wake and a fan of spray trail it. Ahead of it three great
egrets stand at the reach's far bank; as it comes they lift, rise and glide off, and later glide back and settle in
the same places. In the near arm an alligator watches: two small bumps of its eyes on the water and the faint line of
its snout, with a tiny V of ripple.

Something alive. The airboat crosses the panel from right to left along the reach and leaves; after a quiet while it
comes in again from the right. Its fan's cage shows the blur of the blades in two poses that take turns on the beat,
never faster than twice a second. Its wake spreads to the banks and fades behind it, and the sawgrass by the reach
takes the fan's wind as it passes, brightening and bending in a band that follows the boat. The egrets lift as it
nears and later glide back; the alligator's eyes sink as the boat's wake reaches it and rise again when the reach is
quiet; the sun's reflection shimmers on the water in still, thin, broken bars whose light moves.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. The story is built in its own order (story poses: the boat enters
at the right at story pose 0) and the finished poses are turned round by START, so that frame 0 shows the boat in the
middle of the reach, two egrets lifting and the third still standing, and the alligator's eyes up. The boat, the
egrets and the alligator are fixed hand-drawn sprites, never rotated, placed by whole pixels. Apart from the
alligator's eyes, nothing in the picture is a dark dot that could read as an eye.

The face. The clock and the date sit on the still blue-to-rose sky, no box; the sky behind them (rows 4-25) stays at
or below step 3.2 of fl_sunset so the series' pair reads at 4.5:1 or better. The sun sits in the right-hand side
column, the hammocks stay below row 26, and everything that moves lies below row 28 (the egrets rise only that far
between the side columns). The art version has a bigger sky with thin lit streaks of cloud, the horizon about
two-fifths up, and the sun right of centre.

The Florida series' ramps (fl_sky, fl_aqua, fl_sand, fl_cypress, fl_palm, fl_sunset, fl_bark, fl_eelgrass) and the
spring's water(d) are copied from manatee_spring.py. This picture adds:

    fl_glades_grass    sawgrass at sunset: a deep olive shade, olive, ochre, a gold lit through the blades
    fl_glades_water    open water mirroring a sunset: deep blue, violet, rose, coral, a pale gold
    fl_glades_hammock  tree islands against the sunset: near-black green to a warm rim
    fl_glades_egret    a white egret at sunset: a lilac-grey shade to a peach-white lit side
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc  # noqa: E402

SLUG = 'everglades-airboat'
FRAMES, SPEED = 48, 200
META = {"title": "Everglades", "category": "nature",
        "description": "An airboat skims a channel through the golden sawgrass of the Everglades at sunset, egrets "
                       "lifting ahead of it and an alligator's eyes watching from the water. #florida #everglades "
                       "#pixelart"}
# the series' pair: a warm white clock and a coral-pink date
TEXT = ('#FFFAF0', '#FFC6B8')

# ---- the Florida series' light: bright aqua water, white sand, clear morning blue and pink sunsets

pk.register_ramps({
    # the clear morning sky: deep azure overhead, a strong clear blue, paling to a soft aqua-white low down
    'fl_sky': pk.make_ramp(['#0A2C7C', '#1240A0', '#1A58BA', '#2E78CE', '#5A9EDE', '#96C6EC', '#D2EAF6']),
    # spring and sea water: sapphire in the deeps, blue, turquoise, pale aqua over sand
    'fl_aqua': pk.make_ramp(['#061E5C', '#0A3888', '#0C5CA8', '#0E86B8', '#14ACC0', '#3ECAC6', '#86E2D4',
                             '#CCF6EA']),
    # sand and shell: warm buff in shade, cream, white in the sun
    'fl_sand': pk.make_ramp(['#5C5246', '#887A64', '#B4A284', '#D4C4A2', '#E8DCBE', '#F6EED8', '#FFFBF0']),
    # bald cypress and other broadleaf greens: deep blue-green shade, fresh green, a sunlit yellow-green
    'fl_cypress': pk.make_ramp(['#071A18', '#0E2C22', '#17402A', '#225A32', '#33743A', '#4E9044', '#78AE52',
                                '#A8CC6E']),
    # cabbage palm and saw palmetto: a dark shaded green to a silvery lit green
    'fl_palm': pk.make_ramp(['#0A1A14', '#132E20', '#1E462C', '#2E623A', '#467E48', '#66A05C', '#98C47E']),
    # dusk: deep violet, magenta-rose, pink, coral, gold, a pale warm cream
    'fl_sunset': pk.make_ramp(['#2A1048', '#561A62', '#8E2A70', '#C84474', '#EE6E78', '#FF9C84', '#FFC890',
                               '#FFE8BC']),
    # cypress bark and driftwood: dark wet brown, grey-brown, a silvered pale grey
    'fl_bark': pk.make_ramp(['#1E1612', '#3A2C24', '#5C4A3C', '#7E6A58', '#A08C78', '#C2B2A0', '#E0D6C8']),
    # underwater grasses seen through clear water: deep sea-green to a bright yellow-green
    'fl_eelgrass': pk.make_ramp(['#062A2A', '#0C4236', '#145C40', '#21784A', '#349450', '#52AE5A', '#80C86C']),
})

# ---- this picture's materials

pk.register_ramps({
    # sawgrass at sunset: a deep olive shade, olive, ochre, a gold lit through the blades
    'fl_glades_grass': pk.make_ramp(['#1A2012', '#2C3416', '#444E1C', '#626A24', '#86822C', '#AC9A38', '#D0B04A',
                                     '#EED078']),
    # open water mirroring a sunset: deep blue, violet, rose, coral, a pale gold
    'fl_glades_water': pk.make_ramp(['#10183E', '#22265E', '#3E3478', '#68448A', '#985898', '#C8709A', '#EC8E98',
                                     '#FFB496', '#FFD8A4', '#FFF2D0']),
    # tree islands against the sunset: near-black green to a warm rim
    'fl_glades_hammock': pk.make_ramp(['#0A0E12', '#121A1C', '#1A2622', '#243226', '#38402C', '#6A5A3A',
                                       '#B08450']),
    # a white egret at sunset: a lilac-grey shade to a peach-white lit side
    'fl_glades_egret': pk.make_ramp(['#4A4660', '#6C6680', '#948CA4', '#BCB2C4', '#DCD0D8', '#F6E6E0',
                                     '#FFF6EE']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def water(d):
    """The colour clear spring water lends to what lies d deep (0 at the surface, about 0.3 the run's sand, 1 the
    boil), and how strongly, 0..1: pale aqua and faint in the shallows, turquoise, sapphire in the deeps."""
    d = min(1.0, max(0.0, d))
    return ramp('fl_aqua', 7.4 - 6.4 * d ** 0.75), 1 - math.exp(-3.4 * d)


# ---- noise and arrays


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


YY, XX = np.mgrid[0:N, 0:N].astype(float)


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


def luma(c):
    c = arr(c)
    return 0.299 * c[..., 0] + 0.587 * c[..., 1] + 0.114 * c[..., 2]


# ---- the layout of each version

# H: the horizon's row; A, F: the ground's perspective (a ground point at distance Z lies A / Z rows below the
# horizon, and X across it F * X / Z columns from the middle); sun: its centre and radius; reach: the row of the
# reach's waterline; gator: where the alligator's eyes sit; egrets: where each stands (x of its body, row of its feet)
LAY = {
    True: dict(H=38, A=26.0, F=40.0, sun=(46.0, 33.6, 3.1), reach=47, gator=(37, 57),
               egrets=[(8, 45), (16, 44), (27, 45)]),
    False: dict(H=35, A=29.0, F=40.0, sun=(57.0, 30.4, 2.6), reach=45, gator=(37, 57),
                egrets=[(8, 43), (16, 42), (27, 43)]),
}


def ground(art, x, y):
    """The ground point (X, Z) a screen point shows, Z inf at the horizon."""
    L = LAY[art]
    dy = np.maximum(np.asarray(y, float) - L['H'], 1e-3)
    Z = L['A'] / dy
    return (np.asarray(x, float) - 32.0) * Z / L['F'], Z


# ---- the sky


def sky_stops(art):
    """Top to bottom: deep blue overhead, violet, rose behind the date, coral and gold low down to the horizon. On
    the face, rows 4-25 stay at or below step 3.2 of fl_sunset."""
    if art:
        return [(0, ramp('fl_sky', 1.0)), (8, ramp('fl_sky', 2.0)), (15, mix(ramp('fl_sky', 2.2),
                                                                             ramp('fl_sunset', 1.6), 0.6)),
                (22, ramp('fl_sunset', 2.6)), (28, ramp('fl_sunset', 3.8)), (33, ramp('fl_sunset', 5.2)),
                (37, ramp('fl_sunset', 6.4)), (63, ramp('fl_sunset', 6.4))]
    return [(0, ramp('fl_sky', 0.9)), (8, ramp('fl_sky', 1.8)), (15, mix(ramp('fl_sky', 2.0),
                                                                         ramp('fl_sunset', 1.4), 0.6)),
            (25, ramp('fl_sunset', 2.7)), (29, ramp('fl_sunset', 4.2)), (32, ramp('fl_sunset', 5.4)),
            (34, ramp('fl_sunset', 6.3)), (63, ramp('fl_sunset', 6.3))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


# thin streaks of cloud in the art version: (centre x, row, half length, thickness)
CLOUDS = [(14.0, 8.5, 13.0, 0.9), (47.0, 12.0, 17.0, 1.1), (24.0, 19.5, 15.0, 0.9), (56.0, 23.0, 10.0, 0.8),
          (34.0, 28.5, 19.0, 0.8), (8.0, 31.0, 9.0, 0.6)]
FACE_CLOUDS = [(40.0, 29.5, 15.0, 0.7), (4.0, 31.5, 7.0, 0.6)]


def sky_image(art, disc=True):
    """The sky with the sun's glow, the thin cloud streaks lit from below, and (disc) the sun itself."""
    L = LAY[art]
    H = L['H']
    im = np.zeros((N, N, 3))
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))
    sx, sy, sr = L['sun']
    # the glow: wide and low round the sun
    d = np.hypot((XX + 0.5 - sx) / 1.7, (YY + 0.5 - sy) / 1.0)
    g = np.exp(-np.maximum(d - sr, 0) / (6.0 if art else 3.6))
    if not art:                  # fading out long before the date
        g *= sstep((XX - 40) / 10.0) * sstep((YY - 17) / 9.0) * 0.75 + 0.25 * sstep((YY - 25) / 4.0)
    im = lerp(im, arr(ramp('fl_sunset', 7.6)), 0.75 * g)
    # the clouds: a body a little darker than the sky above them, the underside lit by the low sun
    for cx, cy, hl, th in (CLOUDS if art else FACE_CLOUDS):
        u = (XX + 0.5 - cx) / hl
        prof = np.clip(1 - u * u, 0, 1) ** 0.7
        wob = 0.5 * (vn(XX, cy, 5.0, int(cx)) - 0.5)
        t = (YY + 0.5 - cy - wob) / th
        body = np.exp(-t * t) * prof
        under = np.exp(-((t - 0.9) / 0.6) ** 2) * prof
        near = math.exp(-abs(cy - sy) / 14.0)
        sky_step = 2.2 + 4.6 * (cy / H) ** 1.6
        body_c = ramp('fl_sunset', max(0.6, sky_step - 0.4))
        lit_c = ramp('fl_sunset', min(8.6, sky_step + 1.6 + 1.2 * near))
        im = lerp(im, arr(body_c), 0.75 * np.clip(body, 0, 1))
        im = lerp(im, arr(lit_c), 0.85 * np.clip(under * (0.7 + 0.3 * sstep((XX - cx + hl) / hl)), 0, 1))
    # the sun: a pale cream disc, warmer at its rim
    if not disc:
        return im
    for y in range(int(sy - sr) - 1, int(sy + sr) + 2):
        for x in range(int(sx - sr) - 1, int(sx + sr) + 2):
            r = math.hypot(x + 0.5 - sx, y + 0.5 - sy)
            a = min(1.0, max(0.0, sr + 0.5 - r))
            if a > 0 and y < H:
                c = mix('#FFF6DC', '#FFD890', min(1.0, r / sr) ** 2)
                put(im, x, y, c, a)
    return im


# ---- the hammocks on the horizon


def clump(im, art, cx, base, w, h, seed, n=7, dome=False):
    """A tree island in silhouette: a low clump flat at its foot on the horizon, its top a row of rounded crowns
    of unlike size (a cypress dome rises to its middle), near-black green with a warm rim on the sun's side."""
    rnd = np.random.RandomState(seed)
    sx = LAY[art]['sun'][0]
    crowns = []
    for k in range(n):
        u = -0.85 + 1.7 * (k + rnd.uniform(0.2, 0.8)) / n
        hh = h * ((1 - u * u) ** 0.8 if dome else (1 - 0.75 * u * u) * (1.0 if k % 2 else rnd.uniform(0.4, 0.7)))
        crowns.append((cx + u * w, hh, rnd.uniform(1.6, 2.8)))
    for x in range(int(cx - w) - 2, int(cx + w) + 3):
        top = 0.0
        for bx, bh, br in crowns:
            dx = (x + 0.5 - bx) / br
            if abs(dx) < 1:
                top = max(top, bh - br * (1 - math.sqrt(1 - dx * dx)))
        if top < 0.5:
            continue
        ytop = base - top
        for y in range(int(math.floor(ytop)), base + 1):
            a = min(1.0, y + 1 - ytop)
            put(im, x, y, ramp('fl_glades_hammock', 1.3 + 0.8 * float(vn(x, y, 1.6, seed + 3))), a)
        toward = 1.0 if (x + 0.5 - cx) * (sx - cx) > 0 else 0.3
        yt = int(math.floor(ytop))
        put(im, x, yt, ramp('fl_glades_hammock', 4.0 + 2.6 * toward), 0.5 * min(1.0, yt + 1 - ytop + 0.3))


def horizon_trees(im, art):
    """Hammocks and a cypress dome, spaced unevenly along the horizon, none of them across the sun."""
    b = LAY[art]['H'] - 1
    if art:
        clump(im, art, 5.0, b, 6.5, 3.4, 11, 6)
        clump(im, art, 22.0, b, 6.5, 5.0, 12, 7, dome=True)
        clump(im, art, 33.0, b, 2.6, 1.8, 13, 3)
        clump(im, art, 59.0, b, 5.5, 3.0, 14, 5)
    else:
        clump(im, art, 4.0, b, 6.0, 3.2, 11, 6)
        clump(im, art, 21.0, b, 6.0, 4.4, 12, 7, dome=True)
        clump(im, art, 32.0, b, 2.6, 1.8, 13, 3)
        clump(im, art, 45.0, b, 4.0, 2.4, 14, 4)


# ---- the water: where it lies, and what it mirrors


def catmull(points, n=40):
    """A smooth curve through points (each (X, Z, half width)), sampled n times a span."""
    P = [points[0]] + list(points) + [points[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = (np.array(P[j], float) for j in (i - 1, i, i + 1, i + 2))
        for k in range(n):
            t = k / n
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(np.array(points[-1], float))
    return np.array(out)


def channels(art):
    """The channel's curves in ground coordinates, each point (X, Z, half width), placed by where they fall on the
    screen: the reach running across the prairie at its row, the arm winding to it from under the sun, and the near
    arm curving toward us."""
    L = LAY[art]
    H, r, sx = L['H'], L['reach'] + 0.3, L['sun'][0]

    def g(x, y, w):
        X, Z = ground(art, x, y)
        return (float(X), float(Z), w)
    reach = [g(-30, r + 0.6, 0.5), g(-4, r + 0.2, 0.5), g(14, r - 0.2, 0.5), g(34, r + 0.2, 0.5), g(52, r - 0.1, 0.5),
             g(68, r + 0.3, 0.5), g(96, r + 0.5, 0.5)]
    far = [g(sx - 7, r, 0.42), g(sx - 1, H + 0.62 * (r - H), 0.42), g(sx - 6, H + 0.40 * (r - H), 0.45),
           g(sx + 2, H + 0.26 * (r - H), 0.5), g(sx - 2, H + 0.15 * (r - H), 0.6), g(sx, H + 0.05 * (r - H), 0.7)]
    near = [g(29, r, 0.30), g(25, r + 3, 0.30), g(29, r + 6.5, 0.28), g(37, r + 10, 0.27), g(40, r + 13.5, 0.26),
            g(36, 70, 0.26)]
    return [catmull(c) for c in (reach, far, near)]


_WATER = {}


def water_cover(art):
    """How much of each pixel is open water, 0..1, from 4x4 samples, and the nearest curve's index."""
    if art in _WATER:
        return _WATER[art]
    H = LAY[art]['H']
    cov = np.zeros((N, N))
    curves = channels(art)
    for sy in range(4):
        for sx in range(4):
            px = XX + (sx + 0.5) / 4
            py = YY + (sy + 0.5) / 4
            X, Z = ground(art, px, py)
            inside = np.zeros((N, N), bool)
            for c in curves:
                d = np.full((N, N), 1e9)
                for X0, Z0, w in c:
                    # distance across the ground, the depth measured a little shorter so that the far reaches
                    # do not thin out to nothing
                    dd = np.hypot(X - X0, (Z - Z0) * 0.8) - w
                    d = np.minimum(d, dd)
                inside |= d < 0
            cov += inside * (py > H + 0.6)
    cov /= 16.0
    # the little pools and slivers of open water far out in the grass
    for x0, y0, ln in ((4, 1, 5), (12, 2, 7), (27, 1, 4), (30, 4, 6), (56, 3, 6), (9, 6, 8), (52, 6, 4)):
        for x in range(x0, x0 + ln):
            if 0 <= x < N:
                e = 0.6 if x in (x0, x0 + ln - 1) else 1.0
                cov[H + y0, x] = max(cov[H + y0, x], e)
    _WATER[art] = cov
    return cov


def water_image(art, sky, far):
    """The open water's colour: the sky mirrored about the horizon (a little compressed, so the near water shows the
    rose and violet above the sun's gold), mapped into fl_glades_water by its brightness so that gold never meets
    blue as khaki, with soft ripples. far: the sky alone, for the far pools. The sun itself is left to the glitter:
    a mirrored disc between two straight banks reads as a lit doorway."""
    H = LAY[art]['H']
    sq = 0.52 if art else 0.34
    out = np.zeros((N, N, 3))
    ripple = vn(XX * 0.4, YY * 2.0, 2.0, 31) - 0.5
    for y in range(H, N):
        k = y - H
        src = H - 0.5 - sq * k
        for x in range(N):
            fy = min(H - 1.0, max(0.0, src + 0.9 * ripple[y, x]))
            i = int(fy)
            t = fy - i
            img = far if k < 7 else sky                     # far pools mirror only the sky
            c = img[i, x] * (1 - t) + img[min(i + 1, N - 1), x] * t
            out[y, x] = c
    lum = luma(out)
    rampc = ramp_img('fl_glades_water', np.clip(lum / 255.0 * 11.5 - 0.6, 0, 9))
    out = lerp(out * 0.92, rampc, 0.55)
    return out


# ---- the sawgrass


def grass_image(art):
    """The sawgrass: broad patches of taller and shorter grass across the ground, fine streaks of blades that grow
    coarser toward us, lit gold through the blades toward the sun and olive away from it, hazed to coral far off."""
    L = LAY[art]
    H = L['H']
    X, Z = ground(art, XX + 0.5, YY + 0.5)
    near = np.clip(1.0 / Z, 0, 1.2)                        # 0 at the horizon .. 1 at the bottom
    patch = vn(X * 2.2, Z * 1.6, 1.0, 21)
    patch2 = vn(X * 6.0, Z * 5.0, 1.0, 22)
    streak = vn(XX * 1.0, YY * (0.25 + 0.15 * near), 1.0, 23)
    toward = np.exp(-np.abs(XX + 0.5 - L['sun'][0]) / 18.0)
    s = (4.3 if art else 4.8) + 1.5 * (patch - 0.5) + 0.7 * (patch2 - 0.5) + (0.6 + 1.2 * near) * (streak - 0.5)
    s += 1.5 * toward * (1 - 0.6 * near)
    s -= 1.6 * sstep((YY - 55) / 8.0)                       # shade low down, behind the near fans
    im = ramp_img('fl_glades_grass', s)
    # haze toward the horizon's colour
    haze = np.exp(-(YY + 0.5 - H) / 2.6) * (YY >= H)
    im = lerp(im, arr(lerp(arr(ramp('fl_sunset', 5.2)), arr(ramp('fl_glades_grass', 6.0)), 0.4)), 0.65 * haze)
    return im


# ---- the near sawgrass: dense thin blades


def blades(art):
    """The foreground sawgrass as dense thin blades, (base x, base row, lean, length, tone, lit), rooted on the
    grass in four rows from the far side of the foreground to below the bottom edge, so that the nearer ones
    overlap the farther and no blade stands alone (lone 1 px blades read as handwriting), never in the water or
    over the alligator."""
    rnd = np.random.RandomState(77 if art else 78)
    cov = water_cover(art)
    gx, gy = LAY[art]['gator']
    sx = LAY[art]['sun'][0]
    out = []
    for base, l0, l1 in ((54, 3.5, 5.5), (58, 5.0, 8.0), (63, 6.5, 10.0), (69, 8.5, 13.0)):
        for x in np.arange(-3.0, 67.0, 1.25):
            xb = x + rnd.uniform(-0.6, 0.6)
            xi = min(N - 1, max(0, int(round(xb))))
            if cov[min(N - 1, base), xi] > 0.2:
                continue
            ln = rnd.uniform(l0, l1)
            lean = rnd.uniform(-0.32, 0.32)
            if gx - 11 <= xb + lean * ln <= gx + 5 and gy - 4 <= base - ln <= gy + 3:
                continue
            lit = 1.0 if (lean > 0) == (sx > xb) else 0.45
            out.append((xb, base, lean, ln, rnd.uniform(0, 1), lit))
    return out


def draw_fans(im, art, wind):
    """Each blade a thin line from its base, leaning and arching a little, deep olive at the foot, lit gold toward
    its tip on the sun's side. wind(x): how far the airboat's fan bends the tip of a blade at x, in pixels."""
    cov = water_cover(art)
    for xb, yb, lean, ln, tone, lit in blades(art):
        w = wind(xb) * ln / 8.0
        for k in range(int(ln) + 1):
            u = k / ln
            x = xb + 0.5 + lean * k + 0.05 * lean * k * k + w * u * u
            s = 1.6 + 1.6 * tone + (3.0 * lit + 1.0) * u ** 1.2
            xi, y = int(math.floor(x)), yb - k
            if 0 <= xi < N and 0 <= y < N and cov[y, xi] > 0.6:    # no dotted tips out over the water
                break
            put(im, xi, y, ramp('fl_glades_grass', s), 0.92 if k < ln - 1 else 0.6)


# ---- the banks


def banks(im, cov, art):
    """Each bank a 1 px line: at the water's far edge a line of shaded grass with its dark reflection just under
    it, at the near edge the grass's lit tips over the water. The far pools and slivers keep their light."""
    H = LAY[art]['H']
    out = im.copy()
    for y in range(H + 7, N - 1):
        for x in range(N):
            c, up, dn = cov[y, x], cov[y - 1, x], cov[y + 1, x]
            if c > 0.5 and up < 0.5:                       # under the far bank: its reflection, dark
                out[y, x] = out[y, x] * 0.7 + arr(ramp('fl_glades_grass', 1.0)) * 0.3
            if c < 0.5 and dn > 0.5:                       # the far bank's edge: grass in shade
                out[y, x] = lerp(out[y, x], arr(ramp('fl_glades_grass', 1.6)), 0.55)
            if c > 0.5 and dn < 0.5:                       # the near bank: the grass tips lit over the water
                out[y, x] = lerp(out[y, x], arr(ramp('fl_glades_grass', 5.6)), 0.45)
    return out


# ---- the airboat: a fixed hand-drawn sprite, drawn facing right and mirrored, placed by whole pixels

# rows top to bottom, its waterline under the last row: the big caged fan at the stern, seen a little from the
# side (c the cage's ring; inside it the blades' see-through blur, f, with a lighter side g that takes turns
# between the two poses), the rudders behind it (r), the engine (e), the raised seat (s) with the tiny driver on
# it (h head, d body, 2 px wide), the white hull (W, w its shaded stern) with its teal stripe (T), the bow raked up.
BOAT = {
    'a': ['..ccc............',
          '.cgffc...........',
          '.cgffc....hh.....',
          'rcgffcee..dd.....',
          'rcgffcee..dd.....',
          'rcgffcee.ssss....',
          '..ccc.ee..s.....W',
          '..wWWWWWWWWWWWWWW',
          '..TTTTTTTTTTTTTT.'],
    'b': ['..ccc............',
          '.cffgc...........',
          '.cffgc....hh.....',
          'rcffgcee..dd.....',
          'rcffgcee..dd.....',
          'rcffgcee.ssss....',
          '..ccc.ee..s.....W',
          '..wWWWWWWWWWWWWWW',
          '..TTTTTTTTTTTTTT.'],
}
# colour, and how much of what is behind shows through
BOAT_LEGEND = {'c': ('#A8A2AC', 0.0), 'f': ('#E0D0CC', 0.62), 'g': ('#F4E6DC', 0.3), 'r': ('#3A3644', 0.0),
               'e': ('#34303C', 0.0), 's': ('#5A5662', 0.0), 'h': ('#5A3E3A', 0.0), 'd': ('#2A3048', 0.0),
               'W': ('#F2E6E4', 0.0), 'w': ('#CABEC8', 0.0), 'T': ('#1E8C8C', 0.0)}
BOAT_LEN = 17
BOAT_FACING = -1               # it travels to the left


def draw_boat(im, bx, row, pose):
    """The airboat with its leftmost column at bx and its waterline under row `row`."""
    rows = BOAT[pose]
    top = row - len(rows) + 1
    for j, r in enumerate(rows):
        if BOAT_FACING < 0:
            r = r[::-1]
        for i, ch in enumerate(r):
            if ch in BOAT_LEGEND:
                c, through = BOAT_LEGEND[ch]
                put(im, bx + i, top + j, c, 1 - through)


# ---- the egrets: fixed hand-drawn sprites, drawn facing right, mirrored for direction, never rotated

# standing: a yellow bill (y), the white head and slim S-neck (W, with grass between the neck and the back), the
# body (W lit, S its lilac shade) and long dark legs (l). Flying: the neck tucked so the head sits up at the front,
# the bill forward, the legs trailing, the broad near wing raised (the far one a lilac glimpse ahead of it), level,
# or drooping down and back. Flying sprites keep the body in the fifth row, so a wingbeat never bobs it.
EGRET = {
    'stand': ['....Wyy',
              '....W..',
              '...W...',
              '....W..',
              'SWWWW..',
              '.SWWS..',
              '...l...',
              '...l...',
              '...l...'],
    'up':    ['...WW......',
              '...WWW.S...',
              '....WWWS...',
              '....WWWW.Wy',
              'lllSWWWWW..',
              '....SSS....',
              '...........',
              '...........'],
    'mid':   ['...........',
              '...........',
              '...........',
              '..WWWWW..Wy',
              'lllSWWWWW..',
              '.....SS....',
              '...........',
              '...........'],
    'down':  ['...........',
              '...........',
              '...........',
              '.........Wy',
              'lllSWWWWW..',
              '...WWWWS...',
              '..SWWS.....',
              '..SS.......'],
}
EGRET_LEGEND = {'W': ('fl_glades_egret', 7.2), 'S': ('fl_glades_egret', 3.8), 'y': '#E8B84A', 'l': '#2A2430'}


def draw_egret(im, x, y, pose, facing):
    """An egret with its sprite's left column at x: standing, its feet in row y; flying, its body in row y - 1."""
    rows = EGRET[pose]
    w = max(len(r) for r in rows)
    top = y - len(rows) + 1 if pose == 'stand' else y - 5
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch in EGRET_LEGEND:
                ii = (w - 1 - i) if facing < 0 else i
                c = EGRET_LEGEND[ch]
                put(im, x + ii, top + j, c if isinstance(c, str) else ramp(*c))


# ---- the alligator: two small bumps and a faint snout line, never a face

# facing left along the near arm, seen from a little above: the far eye a row up and the near eye (E), well apart,
# each a low bump with a warm wet glint (e), the faint ridge of the snout running level to the nostrils' bump at its
# tip (n), and the back of the head (b)
GATOR = {
    'up': ['......Ee....',
           'n.ssssss.Eebb'],
    'half': ['......E.....',
             '.........E...'],
}
GATOR_LEGEND = {'E': ('#26281E', 1.0), 'e': ('#A08860', 0.85), 'n': ('#3A3628', 0.8), 's': ('#3A3628', 0.35),
                'b': ('#3A3628', 0.45)}


def draw_gator(im, art, state):
    """state: 'up' (eyes, snout and a tiny V of ripple), 'half' (only the eyes, low), or a ring of ripple's size."""
    gx, gy = LAY[art]['gator']
    if state in GATOR:
        for j, r in enumerate(GATOR[state]):
            for i, ch in enumerate(r):
                if ch in GATOR_LEGEND:
                    c, a = GATOR_LEGEND[ch]
                    put(im, gx + i - 8, gy + j - 1, c, a)
        if state == 'up':           # the V of ripple from the snout's tip, opening behind it
            for k in range(1, 6):
                a = 0.36 * (1 - k / 6.5)
                put(im, gx - 8 + k + 1, gy - 1 - (k + 1) // 3, '#FFE0C8', a)
                put(im, gx - 8 + k + 1, gy + 1 + k // 3, '#FFE0C8', a)
    elif isinstance(state, (int, float)) and state > 0:
        r = 2.5 * state                 # whole rows apart, so that the flat ring closes above and below
        fade = max(0.0, 1 - state / 4.0)
        for y in range(gy - 5, gy + 6):
            for x in range(gx - 11, gx + 12):
                d = math.hypot(x - gx, (y - gy) / 0.4)
                crest = max(0.0, 1 - abs(d - r) / 1.3)
                if crest > 0.2:
                    put(im, x, y, '#FFE0C8', 0.55 * crest * fade)


# ---- the story, by story pose (32 a loop); the finished poses start at START

SPEED_PX = 4                  # the boat's pixels a pose
START = 7                     # the story pose shown in frame 0
FLUSH = 6                     # the first egret lifts; the others a pose and two later
RETURN = 21                   # they glide back in from the left, landing by 30
SINK, RISE = 12, 22           # the alligator's eyes go under as the wake reaches it, and come up again


def boat_x(s):
    """The bow's column (the boat's leftmost) at story pose s: it enters at the right at pose 0."""
    return 62 - SPEED_PX * s


OUT = [(0, 2, 'up'), (-3, 5, 'mid'), (-6, 7, 'down'), (-8, 8, 'up'), (-12, 9, 'mid'), (-16, 10, 'down'),
       (-20, 11, 'up'), (-24, 12, 'mid'), (-28, 12, 'down'), (-32, 13, 'up'), (-36, 13, 'mid')]
BACK = [(-34, 12, 'mid'), (-29, 11, 'mid'), (-24, 10, 'mid'), (-19, 9, 'up'), (-15, 8, 'mid'), (-11, 7, 'mid'),
        (-8, 5, 'down'), (-5, 4, 'up'), (-2, 2, 'down')]


def egret_state(art, i, s):
    """(x, y, pose, facing) of egret i at story pose s, or None when it is off the panel: standing at its place,
    lifting as the boat nears and flying off to the left, rising; later gliding back in and settling."""
    ex, ey = LAY[art]['egrets'][i]
    lag = i                                # one after another, so they never overlap
    q = s - FLUSH - lag
    cap = 99 if art else ey - 34           # on the face they stay below row 28
    facing = -1 if i == 0 else 1          # never two face to face: their bills join in an arch
    if q < 0:
        return ex - 3, ey, 'stand', facing
    if q < len(OUT):
        dx, rise, pose = OUT[q]
        x = ex - 5 + dx
        return (x, ey - min(rise, cap), pose, -1) if x > -8 else None       # never only its legs at the edge
    b = s - RETURN - (2 - i)
    if b < 0:
        return None
    if b < len(BACK):
        dx, rise, pose = BACK[b]
        x = ex - 5 + dx
        return (x, ey - min(rise, cap), pose, 1) if x > -12 else None
    return ex - 3, ey, 'stand', facing


def gator_state(s):
    if s < SINK or s >= RISE + 3:
        return 'up'
    if s == SINK:
        return 'half'
    if s < RISE:
        return min(5, s - SINK)                       # a ring spreads and fades where the eyes went under
    return 'half'


# ---- one pose

_STILL = {}


def still(art):
    """What never moves: the sky, the horizon's trees, the grass, the water's mirror and the banks."""
    if art in _STILL:
        return _STILL[art]
    H = LAY[art]['H']
    sky = sky_image(art)
    horizon_trees(sky, art)
    bare = sky_image(art, disc=False)
    trees = bare.copy()
    horizon_trees(trees, art)
    cov = water_cover(art)
    wat = water_image(art, 0.45 * trees + 0.55 * bare, bare)
    grass = grass_image(art)
    im = sky.copy()
    im[H:] = grass[H:]
    im = lerp(im, wat, cov)
    im = banks(im, cov, art)
    _STILL[art] = dict(im=im, sky=sky, cov=cov, wat=wat, grass=grass)
    return _STILL[art]


def glitter(art, p):
    """The sun's reflection: thin still bars under the sun on the water, broken, wider toward us; a slow wave of
    light moves through them, so each bar brightens and dims about twice a loop."""
    L = LAY[art]
    sx, H = L['sun'][0], L['H']
    cov = water_cover(art)
    out = np.zeros((N, N))
    for y in range(H + 1, N):
        k = y - H
        half = 1.0 + 0.16 * k
        for x in range(N):
            if cov[y, x] < 0.6:
                continue
            d = abs(x + 0.5 - sx) + 1.4 * (float(vn(x * 0.6, y, 1.3, 61)) - 0.5) * half
            if d > half:
                continue
            bar = float(vn(x * 0.5, y * 3.0, 1.0, 62))
            if bar < 0.36:
                continue
            ph = float(vn(x, y, 3.0, 63))
            b = 0.5 + 0.5 * math.cos(2 * math.pi * (2 * p / BEATS + ph * 1.7))
            near_sun = math.exp(-k / 6.0)
            out[y, x] = (0.5 + 0.5 * near_sun) * (0.35 + 0.65 * round(b * 3) / 3) * (1 - d / (half + 0.5))
    return out


def ripples(art, p):
    """Short level bars of light and shade on the near arm, 1 px deep, so that it reads as water and not as a
    path: they stay where they are and their light comes and goes slowly. Returns (light, shade), 0..1 each."""
    L = LAY[art]
    cov = water_cover(art)
    gx, gy = L['gator']
    light, shade = np.zeros((N, N)), np.zeros((N, N))
    rnd = np.random.RandomState(55)
    for y in range(L['reach'] + 4, N, 2):
        for _ in range(3):
            x0, ln = rnd.randint(16, 52), rnd.randint(3, 8)
            ph, dark = rnd.uniform(0, 1), rnd.rand() < 0.4
            if abs(y - gy) <= 3 and x0 < gx + 7 and x0 + ln > gx - 10:
                continue
            b = 0.55 + 0.45 * math.cos(2 * math.pi * (p / BEATS + ph))
            for x in range(x0, min(N, x0 + ln)):
                if cov[y, x] > 0.9:
                    e = 0.5 if x in (x0, x0 + ln - 1) else 1.0
                    (shade if dark else light)[y, x] = e * b
    return light, shade


def frame_at(sp, art):
    """The picture at story pose sp."""
    S = still(art)
    L = LAY[art]
    H, row = L['H'], L['reach']
    im = S['im'].copy()
    cov = S['cov']
    bx = boat_x(sp)
    stern = bx + BOAT_LEN          # the column just behind the stern
    # the fan's wind on the grass by the reach: the blades turn their lit sides up, in a band behind the boat
    c = stern + 6
    for y in range(row - 7, row + 6):
        if y <= H:
            continue
        for x in range(N):
            w = max(0.0, math.cos(min(math.pi / 2, abs(x + 0.5 - c) / 13.0 * math.pi / 2)))
            w *= 1 - abs(y - row) / 7.0
            if w > 0.05 and cov[y, x] < 0.5 and float(vn(x, y * 3, 1.0, 92)) > 0.35:
                lift = arr(ramp('fl_glades_grass', 5.6 + 1.2 * float(vn(x, y * 2, 1.2, 91))))
                im[y, x] = lerp(im[y, x], lift, 0.42 * w)
    # the sun's glitter
    im = lerp(im, arr('#FFE8AC'), 0.95 * glitter(art, sp))
    light, shade = ripples(art, sp)
    im = lerp(im, arr(ramp('fl_glades_water', 7.6)), 0.6 * light)
    im = lerp(im, arr(ramp('fl_glades_water', 2.4)), 0.4 * shade)
    # the wake: a white trail along the waterline behind the stern, spreading to the banks and fading
    for x in range(N):
        d = x - stern + 1
        if d <= 0 or d > 44:
            continue
        for y in range(row - 3, row + 4):
            if cov[y, x] < 0.5:
                continue
            spread = min(3.0, 0.5 + d / 7.0)
            off = abs(y - row - 0.5)
            if off > spread + 0.5:
                continue
            edge = math.exp(-((off - spread) / 0.8) ** 2)
            core = math.exp(-(off / 0.7) ** 2) * math.exp(-d / 9.0)
            a = max(core * 0.9, edge * 0.7 * math.exp(-d / 16.0))
            put(im, x, y, '#FBEFEA', a * cov[y, x])
    # the alligator and the egrets
    draw_gator(im, art, gator_state(sp))
    for i in range(3):
        st = egret_state(art, i, sp)
        if st:
            draw_egret(im, *st)
    # the spray: a filled fan of pale mist thrown back from the stern, low over the water
    for x in range(stern - 2, stern + 10):
        d = x - stern + 2
        for y in range(row - 4, row + 1):
            h = 0.6 + d * 0.32
            v = (row - y) / h
            if v > 1 or v < -0.2:
                continue
            put(im, x, y, '#FFE8E0', 0.55 * (1 - d / 11.0) * (1 - max(0.0, v) ** 1.5))
    # the boat's reflection under its waterline, then the boat
    for i in range(BOAT_LEN):
        x = bx + i
        if 0 <= x < N and cov[row + 1, x] > 0.5:
            put(im, x, row + 1, '#D8C8CC', 0.35)
    draw_boat(im, bx, row, 'a' if (sp // 2) % 2 == 0 else 'b')
    # the foreground sawgrass, bent away from the fan as the boat passes
    draw_fans(im, art, lambda x: round(1.6 * max(0.0, math.cos(min(math.pi / 2, abs(x - c) / 16.0 * math.pi / 2)))))
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at((p + START) % BEATS, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'airboat')


if __name__ == '__main__':
    keep = {sky_colour(art, y) for art in (False, True) for y in range(0, 37, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'sunset': sky_stops(False)[:5]}, keep=keep)
    pk.finish(problems, code)
