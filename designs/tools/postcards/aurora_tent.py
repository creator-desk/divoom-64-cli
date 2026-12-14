"""aurora-tent: Aurora Camp, the first design of the Yukon series.

The picture. A late-winter night on a wide frozen lake in the Yukon. A single canvas wall tent stands on the snow in the
middle distance, glowing warm amber from the wood stove inside: straight low walls, a peaked roof with snow along its
ridge, a guy rope to a stake in the snow, and a tin stovepipe through a roof jack near the back of the ridge, sending up
one straight column of wood smoke. Its door flap is tied half open and the light inside spills out in a warm fan over
the snow. Beside it stand a woodpile under snow, an axe in a chopping stump and a pair of snowshoes stuck upright and
parallel in the snow. A line of snowshoe tracks, oval prints in a winding trough, leads away from the door across the
lake. The lake lies flat under its
snow, blue in the shadows and lit faintly green where the aurora's light falls, with a few wind-scoured patches of clear
blue-green ice. Dark spruce ring the far shore, and low mountains stand behind them with a last rose afterglow of the
twilight under the deep blue night sky. Across that sky hang great green curtains of aurora: a bright hem that folds
and ripples, rays rising from it and fading through teal to a faint rose at their tops, and stars everywhere.

Something alive. The aurora ripples in slow curtains; the smoke rises and leans with a breath of wind; someone inside
moves to the stove and back, seen only as a soft shadow on the canvas; the door's light breathes softly; a shooting star
crosses once.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the tent glowing, the aurora in a gentle arc, smoke rising.
The curtains brighten and sway, a fold rippling along their hem (SWELL), then dim back. A breath of wind leans the smoke
column (LEAN) and lets it stand again. The shadow inside goes to the stove, kneels to feed it, and comes back (TEND); the
stove's light rises a little as it is fed. A shooting star crosses once (STAR). Then everything returns to frame 0.

How it is drawn. Shapes are polygons filled with their coverage (4x4 samples a pixel), as in laurentian_cabin.py. Every
material is a ramp. The Yukon series' shared ramps, for the designs that follow: yk_twilight (the polar night and
twilight sky, deep navy through blue and violet to rose), yk_snow (snow from deep blue shadow through lilac to a pink
cream), yk_aurora (the aurora's green, dark teal to a pale green-white), yk_pink_sun (the low sun's pink on snow and
peaks), yk_spruce (dark blue-green needles), yk_window (lamp and stove light through glass or canvas, ember to pale gold),
yk_ice (clear lake and river ice, deep blue to pale aqua), yk_rock (dark mountain rock in the blue night), yk_wood (cut
and weathered wood) and yk_smoke (wood smoke, lilac-grey to pale). This picture adds yk_camp_canvas (the tent's
weathered canvas seen from outside). The aurora's slow change is a swell (hold()) times a fold that travels along the hem
once a loop and rays that sway a few pixels and back, so each pixel brightens and dims once or twice a loop. The smoke is
the library's single unbroken column; on the face it rises a little and spreads level under the cold air, as smoke does
at forty below, so that it stays out of the clock's space.

The face. The clock and the date sit on the still deep-blue sky in a cream and pale gold pair. On the face the aurora's
hem dips low behind the mountains in the middle and rises in the side columns; nothing at x 10-54 above row 28 changes,
and the rays that reach above it there are still and faint. The art version raises the curtains across the whole sky.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep, noise  # noqa: E402

SLUG = 'aurora-tent'
FRAMES, SPEED = 48, 200
META = {"title": "Aurora Camp", "category": "nature",
        "description": "A canvas wall tent glows warm on a frozen Yukon lake under rippling green northern lights, "
                       "wood smoke rising and snowshoe tracks leading away. #yukon #aurora #pixelart"}
TEXT = ('#FFF6E2', '#FFD596')

# ---- the Yukon series' light: blue polar twilight, pink low sun on snow, the aurora's green

pk.register_ramps({
    # the polar night and twilight sky: deep navy overhead, blue, violet, a rose afterglow at the horizon
    'yk_twilight': pk.make_ramp(['#050A26', '#0A1540', '#14245E', '#26387E', '#4A4C96', '#86609E', '#D48AA4',
                                 '#FFC0A6']),
    # snow: deep blue shadow, blue, lilac, pink cream where the low sun or a lamp reaches
    'yk_snow': pk.make_ramp(['#0E1648', '#1E2C72', '#3A50A0', '#6E80C6', '#A8AADC', '#DCC6E4', '#FFE6E8',
                             '#FFF8F4']),
    # the aurora's green: dark teal at its faint edge to pale green-white at the hem
    'yk_aurora': pk.make_ramp(['#071C34', '#0A3448', '#0E5A5A', '#16886A', '#2EB878', '#7CE89A', '#D8FFD0']),
    # the low sun's pink on snow and peaks
    'yk_pink_sun': pk.make_ramp(['#3E2058', '#7A3A78', '#C0608E', '#F090A4', '#FFC4BC', '#FFEEDC']),
    # spruce needles at night: near-black blue-green
    'yk_spruce': pk.make_ramp(['#03070F', '#06101C', '#0A1A28', '#102634', '#1A3644', '#2C4E5A']),
    # lamp and stove light through glass or canvas: ember, amber, gold, pale gold
    'yk_window': pk.make_ramp(['#3A1430', '#7A2836', '#BC4E34', '#E8823A', '#FFB452', '#FFDC8C', '#FFF6D4']),
    # clear lake and river ice: deep blue to pale aqua
    'yk_ice': pk.make_ramp(['#08183C', '#0E2E5C', '#1A507E', '#3A82A4', '#7EBCC8', '#D4F2EE']),
    # mountain rock in the blue night
    'yk_rock': pk.make_ramp(['#060A22', '#0C1434', '#162048', '#222E5C', '#344274', '#4C5A8C']),
    # cut and weathered wood: stumps, log ends, snowshoe frames, axe handles
    'yk_wood': pk.make_ramp(['#140C1C', '#2E1A26', '#52302E', '#7E4E3C', '#AC7654', '#DCA87C']),
    # wood smoke: lilac-grey to pale
    'yk_smoke': pk.make_ramp(['#262C5C', '#464E84', '#7278AA', '#A4A6CA', '#D4D2E6', '#F2EEF4']),
})

# ---- this picture's materials

pk.register_ramps({
    # the tent's weathered canvas seen from outside in the night, where no light shines through it
    'yk_camp_canvas': pk.make_ramp(['#1A1430', '#2E2444', '#4A3A58', '#6A5468', '#8E7476', '#B89A8A']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop

# ---- polygons with smooth edges

SS = 4
_G = (np.arange(N * SS) + 0.5) / SS


def cover(pts):
    """How much of each pixel the polygon pts [(x, y)] covers, as an N x N array."""
    px, py = np.meshgrid(_G, _G)
    inside = np.zeros(px.shape, bool)
    n = len(pts)
    for i in range(n):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % n]
        if y0 == y1:
            continue
        cross = ((y0 <= py) & (py < y1)) | ((y1 <= py) & (py < y0))
        xi = x0 + (py - y0) * (x1 - x0) / (y1 - y0)
        inside ^= cross & (px < xi)
    return inside.reshape(N, SS, N, SS).mean(axis=(1, 3))


def paint(im, cov, colour):
    ys, xs = np.nonzero(cov > 0.02)
    for y, x in zip(ys, xs):
        put(im, x, y, colour(x, y) if callable(colour) else colour, cov[y, x])


def curve(f, x0, x1, step=0.5):
    out = []
    x = x0
    while x < x1:
        out.append((x, f(x)))
        x += step
    out.append((x1, f(x1)))
    return out


def calm_zone(x, y):
    """On the face: 1 at the pixels where nothing may change (x 10-54, rows 0-27), easing to 0 over 4 px around them."""
    dx = max(0.0, 10 - x, x - 54)
    dy = max(0.0, y - 27)
    return 1 - smoothstep(math.hypot(dx, dy) / 4.0)


# ---- the story, by pose

SWELL = ((3, 13), (19, 30))           # the aurora brightens over these poses, holds, and dims back
LEAN = ((6, 12), (18, 26))            # a breath of wind leans the smoke, then lets it stand
TEND = ((5, 10), (20, 25))            # the shadow inside goes to the stove, kneels, and comes back
FEED = ((11, 14), (17, 23))           # the stove's light rises as it is fed
STAR = 15                             # the shooting star's first pose (art: four poses; face: three)


def env(p, span):
    rise, fall = span
    return pk.hold(p, BEATS, rise, fall)


# ---- sky

def sky_stops(art):
    """The sky, top to bottom: the polar night's deep blue overhead, paling through blue and violet to the twilight's
    last rose over the mountains. The same on both versions."""
    return [(0, ramp('yk_twilight', 1.6)), (12, ramp('yk_twilight', 2.4)), (22, ramp('yk_twilight', 3.1)),
            (28, ramp('yk_twilight', 4.0)), (32, ramp('yk_twilight', 5.0)), (35, ramp('yk_twilight', 6.0)),
            (37, ramp('yk_twilight', 7.0)), (63, ramp('yk_twilight', 7.0))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


STARS = {
    True: [(3, 3, .8), (11, 1, .5), (17, 6, .6), (24, 2, .9), (30, 9, .4), (36, 4, .6), (43, 1, .7), (47, 8, .5),
           (55, 3, .8), (61, 10, .5), (7, 13, .5), (50, 15, .4), (21, 12, .35), (40, 13, .35), (59, 18, .4),
           (2, 20, .4), (33, 16, .3)],
    False: [(2, 2, .7), (7, 9, .5), (58, 4, .7), (62, 12, .5), (13, 2, .5), (25, 1, .45), (37, 3, .4), (49, 1, .5),
            (4, 16, .4), (60, 20, .35)],
}


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))
    # the last rose afterglow, low over the mountains to the left: a broad soft band, no disc
    for y in range(24, 37):
        for x in range(N):
            g = math.exp(-((x - 12) / 26.0) ** 2) * smoothstep((y - 25) / 10.0)
            put(im, x, y, ramp('yk_pink_sun', 2.6 + 1.2 * smoothstep((y - 28) / 8)), 0.55 * g)
    for x, y, a in STARS[art]:
        put(im, x, y, '#F2F4FF', a)


# ---- the aurora

def hem_base(x, art):
    """The curtains' lower edge at frame 0: in the art version a long drape that sags left of middle, folds up and
    falls away to the right; on the face low behind the mountains in the middle, rising in the side columns."""
    if art:
        pts = [(-6, 10), (4, 15), (14, 21), (24, 23), (32, 19), (40, 13), (50, 11), (60, 13), (70, 16)]
    else:
        pts = [(-6, -2), (2, 5), (8, 20), (14, 29.5), (24, 32.5), (36, 33), (46, 32), (54, 27), (60, 18), (70, 10)]
    for a, b in zip(pts, pts[1:]):
        if x <= b[0]:
            u = (x - a[0]) / (b[0] - a[0])
            return a[1] + (b[1] - a[1]) * (0.5 - 0.5 * math.cos(math.pi * u))
    return pts[-1][1]


def ray_noise(x, seed=401):
    """Rays: brighter and darker streaks one to three pixels wide along the curtain."""
    return 0.6 * vnoise(x, 0, 1.7, seed) + 0.4 * vnoise(x, 3, 4.5, seed + 1)


def hem_second(x):
    """The second, nearer curtain in the art version: lower, on the right, its hem crossing in front of the first."""
    return 27.0 - 6.0 * math.sin(math.pi * max(0.0, min(1.0, (x - 30) / 40.0))) + 2.0 * smoothstep((40 - x) / 10)


def curtain(x, y, p, hem0, tall0, seed, phase=0.0, ripple=1.3):
    """One curtain at (x, y) in pose p over its frame-0 hem hem0: (alpha, colour), or None."""
    t = 2 * math.pi * p / BEATS
    sw = env(p, SWELL)
    hem = hem0 + ripple * math.sin(2 * math.pi * x / 31.0 - t + phase) - 0.8 * sw * math.sin(math.pi * x / 64)
    up = hem - (y + 0.5)
    tall = tall0 + 4.0 * sw
    if up < -2.0 or up > tall:
        return None
    sway = 1.5 * math.sin(t + 0.6 + phase) + 0.05 * up * math.sin(t + phase)   # rays lean as the curtain sways
    rays = ray_noise(x + sway, seed)
    fold = 0.5 + 0.5 * math.cos(2 * math.pi * (x / 27.0 - p / BEATS) + phase)  # a bright fold along the hem
    if up < 0:
        a = (1 + up / 2.0) ** 1.8 * 0.6
        level = 0.8
    else:
        a = (1 - up / tall) ** 1.2 * (0.3 + 0.7 * rays ** 1.2)
        a *= 0.75 + 0.45 * fold * math.exp(-up / 7.0)
        a = max(a, 0.95 * math.exp(-up / 1.4))                          # the bright hem
        level = 0.45 + 0.55 * math.exp(-up / 2.5)
    a *= 0.7 + 0.3 * sw
    c = ramp('yk_aurora', 3.0 + 4.0 * level * (0.78 + 0.22 * fold) * (0.82 + 0.18 * sw))
    top = smoothstep((up / tall - 0.5) / 0.5)
    c = mix(c, ramp('yk_twilight', 5.4), 0.6 * top)                   # a faint rose at the rays' tops
    return max(0.0, min(1.0, a)), c


def aurora_at(x, y, p, art):
    """The aurora at (x, y) in pose p: (alpha 0..1, colour), or None. The art version has a second curtain."""
    r = curtain(x, y, p, hem_base(x, art), 26.0 if art else 15.0, 401)
    if not art:
        return r
    r2 = curtain(x, y, p, hem_second(x), 12.0, 405, phase=2.1, ripple=1.0)
    if r2 and x > 30:
        k = smoothstep((x - 30) / 8.0)
        r2 = (r2[0] * k * 0.85, r2[1])
    if not r or (r2 and r2[0] > 0 and not r[0]):
        return r2
    if not r2 or r2[0] <= 0:
        return r
    a = 1 - (1 - r[0]) * (1 - r2[0])
    return a, mix(r[1], r2[1], r2[0] / (r[0] + r2[0]))


def aurora(im, p, art):
    for x in range(N):
        for y in range(0, 40):
            r = aurora_at(x, y, p, art)
            if r:
                a, c = r
                a = round(a * 20) / 20
                put(im, x, y, c, a)


def aurora_face(im, p):
    """On the face: the moving aurora where it may move, and the still pose-0 aurora (faded out above row 26)
    where it may not, eased between them so that no hard line shows."""
    for x in range(N):
        for y in range(0, 40):
            z = calm_zone(x, y)
            r0 = aurora_at(x, y, 0, False) if z > 0 else None
            r = aurora_at(x, y, p, False) if z < 1 else None
            a0, c0 = r0 if r0 else (0.0, None)
            a1, c1 = r if r else (0.0, None)
            if 10 <= x <= 54 and y <= 27:
                a0 *= smoothstep((y - 21) / 6.0)                        # nothing behind the clock and date
            a = z * a0 + (1 - z) * a1
            if a <= 0.01:
                continue
            c = c0 if c1 is None else c1 if c0 is None else mix(c1, c0, z)
            put(im, x, y, c, round(a * 20) / 20)


def lake_glow(im, p, art):
    """The aurora's green on the lake's snow: a faint sheen under the curtains that rises with them."""
    sw = env(p, SWELL)
    for y in range(LAKE, N):
        for x in range(N):
            d = (y - LAKE) / (N - LAKE)
            band = math.exp(-((x - 30) / 30.0) ** 2) * (1 - 0.6 * d)
            a = (0.12 + 0.10 * sw) * band
            put(im, x, y, ramp('yk_aurora', 5.0), round(a * 40) / 40)


# ---- the mountains, the far shore and the lake

LAKE = 41                                # the lake's far shore


def peak(x, cx, half, h, skew=0.0):
    u = (x - cx) / half
    u = u * (1 + skew) if u < 0 else u * (1 - skew)
    return h * max(0.0, 1 - abs(u)) ** 1.25


def ridge_top(x, art):
    """The mountains' skyline: low peaks with straight-ish flanks; on the face, below row 28 between the side columns."""
    k = 1.0 if art else 0.62
    h = max(peak(x, 6, 16, 10, 0.2), peak(x, 22, 12, 6, -0.2), peak(x, 36, 10, 4.5), peak(x, 52, 15, 11, -0.15),
            peak(x, 66, 9, 7), 2.0 + 0.8 * vnoise(x, 0, 3, 410))
    top = (37.5 if art else 38.4) - k * h + 0.5 * (vnoise(x, 1, 2, 411) - 0.5)
    return top


def mountains(im, art):
    pts = curve(lambda x: ridge_top(x, art), 0, 64) + [(64, LAKE), (0, LAKE)]

    def col(x, y):
        top = ridge_top(x + 0.5, art)
        d = y + 0.5 - top
        # snow on the upper slopes, rock in the gullies: the gullies run down from the summits
        gully = vnoise(x * 1.6 + 0.4 * y, y * 0.35, 2.2, 412)
        snowy = smoothstep((0.62 - gully) / 0.2) * (1 - smoothstep((d - 7) / 4))
        lit = 0.5 + 0.5 * math.sin((x - y * 0.7) * 0.35)
        s_rock = 2.0 + 1.2 * lit - 0.15 * d
        c = mix(ramp('yk_rock', s_rock), ramp('yk_snow', 2.6 + 1.0 * lit - 0.1 * d), snowy)
        return mix(c, ramp('yk_twilight', 3.0), 0.25)                     # hazed by the night air
    paint(im, cover(pts), col)
    for x in range(N):                                                  # the aurora's faint light on the crests
        y = ridge_top(x + 0.5, art)
        put(im, x, int(y + 0.5), ramp('yk_snow', 4.0), 0.4)


def far_spruce(im, cx, foot, height, width, seed, tone=0.0):
    for y in range(int(foot - height), int(foot) + 1):
        t = (y - (foot - height)) / height
        w = width * (0.1 + 0.9 * t) * (0.85 + 0.3 * noise(y, seed, 51))
        for x in range(int(cx - w - 1), int(cx + w + 2)):
            a = max(0.0, min(1.0, w + 0.5 - abs(x + 0.5 - cx)))
            if a <= 0:
                continue
            s = 2.0 + tone + 0.8 * (noise(x, y, seed) - 0.5) - 0.6 * t
            put(im, x, y, ramp('yk_spruce', s), a)
            if x + 0.5 > cx + w * 0.2 and noise(x, y, seed + 3) > 0.55 and y % 2 == seed % 2:
                put(im, x, y, ramp('yk_snow', 3.6), 0.6 * a)


def shoreline(im, art):
    """The far shore's spruce: rounded stands of narrow trees, taller toward the sides, their feet one dark band."""
    rnd = random.Random(420)
    x = -1.0
    trees = []
    while x < 65:
        side = max(smoothstep((14 - x) / 14.0), smoothstep((x - 50) / 14.0))
        clump = vnoise(x, 0, 6, 421)
        h = 2.0 + 5.0 * clump + 4.0 * side + rnd.uniform(0, 1.8)
        foot = LAKE + 0.4 + rnd.uniform(-0.4, 0.4)
        trees.append((x, foot, h, rnd.randint(0, 999)))
        x += rnd.uniform(0.9, 2.0)
    for x, f, h, sd in sorted(trees, key=lambda t: -t[2]):
        top = f - h
        if not art and 10 <= x <= 54:
            top = max(top, 28.6)
        far_spruce(im, x, f, f - top, 0.9 + 0.18 * h, sd, tone=rnd.uniform(-0.3, 0.3))
    for x in range(N):
        for y in range(LAKE - 2, LAKE + 1):
            put(im, x, y, ramp('yk_spruce', 1.0 + 0.6 * noise(x, y, 423)), 0.85)


def tall_spruce(im, cx, foot, height, width, seed):
    """A near black spruce at the panel's edge: a narrow, spindly spire whose boughs hang in uneven clumps, a little
    club at the top, a faint teal rim where the aurora lights it and a few small lumps of snow on bough tops."""
    top = foot - height
    widths = {}
    for y in range(int(top), int(foot) + 1):
        t = (y - top) / height
        clump = vnoise(0, y, 2.3, seed) * 0.7 + 0.3 * noise(y, seed, 62)
        club = 0.9 * math.exp(-((y - top - 2.5) / 1.6) ** 2)
        base = width * (0.08 + 0.92 * t ** 0.9)
        wl = base * (0.45 + 0.8 * clump) + club
        wr = base * (0.45 + 0.8 * vnoise(1, y, 2.1, seed + 9)) + club
        widths[y] = (wl, wr)
    for y, (wl, wr) in widths.items():
        for x in range(int(cx - wl - 1), int(cx + wr + 2)):
            dx = x + 0.5 - cx
            w = wl if dx < 0 else wr
            a = max(0.0, min(1.0, w + 0.5 - abs(dx)))
            if a <= 0:
                continue
            s = 1.8 + 0.8 * (noise(x, y, seed) - 0.5) - 0.6 * (y - top) / height
            put(im, x, y, ramp('yk_spruce', s), a)
            if abs(dx) > w - 1.0 and dx < 0 == (cx < 32):
                put(im, x, y, ramp('yk_aurora', 2.4), 0.35 * a)
        above = widths.get(y - 1, (0, 0))
        for x in range(int(cx - wl), int(cx + wr) + 1):                      # snow where a bough juts out
            dx = x + 0.5 - cx
            if abs(dx) > (above[0] if dx < 0 else above[1]) + 0.6 and abs(dx) < (wl if dx < 0 else wr) - 0.2:
                if noise(x, y, seed + 5) > 0.45:
                    put(im, x, y, ramp('yk_snow', 3.6 + 1.0 * (dx < 0)), 0.75)


def lake(im, art):
    """The frozen lake under snow: long low drifts, blue in their lee, lilac on their tops, and a few wind-scoured
    patches of clear blue-green ice."""
    for y in range(LAKE, N):
        d = (y - LAKE) / (N - LAKE)
        for x in range(N):
            drift = math.sin(x * 0.09 + y * 0.55 + 2.4 * vnoise(x, y, 9, 430))
            s = 5.2 + 0.9 * drift + 0.8 * d + 0.4 * (vnoise(x, y, 4, 431) - 0.5)
            s -= 0.8 * (1 - smoothstep((y - LAKE) / 3.0))                   # the far shore's shadow
            put(im, x, y, ramp('yk_snow', s))
    # wind-scoured ice: two long patches with ragged edges and a pale crack or two, lying along the lake
    for cx, cy, rx, ry, seed in ((6.0, 62.0, 8.0, 1.8, 432), (47.5, 43.6, 6.5, 0.8, 433)):
        for y in range(int(cy - ry - 2), int(cy + ry + 3)):
            for x in range(int(cx - rx - 3), int(cx + rx + 4)):
                u = ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2
                u += 0.7 * (vnoise(x, y * 2, 3.0, seed) - 0.5)
                if u < 1:
                    a = smoothstep((1 - u) / 0.3)
                    s = 2.0 + 1.4 * vnoise(x * 0.6, y, 2.5, seed + 1) + 0.6 * (y + 0.5 < cy)
                    put(im, x, y, ramp('yk_ice', s), 0.85 * a)
        for i, (x, y) in enumerate(pk.line(cx - 0.6 * rx, cy - 0.1 * ry, cx + 0.5 * rx, cy + 0.3 * ry)):
            if ry > 1 and noise(i, 0, seed + 2) > 0.3:
                put(im, x, y + (i // 4) % 2, ramp('yk_ice', 4.6), 0.55)


# ---- the tent

FRONT = {'x0': 15.6, 'x1': 29.4, 'eave': 46.0, 'foot': 55.0, 'peak': (22.5, 38.4)}
BACK = (13.0, -3.6)                       # from the front gable to the back gable, along the ridge
PIPE = (36, 31, 40)                       # the stovepipe's column, its top row and its foot on the roof
DOOR = {'x0': 20.2, 'x1': 25.2, 'top': 42.4}


def tent_parts():
    f, (bx, by) = FRONT, BACK
    x0, x1, eave, foot, (px, py) = f['x0'], f['x1'], f['eave'], f['foot'], f['peak']
    gable = [(x0, foot), (x0, eave), (px, py), (x1, eave), (x1, foot)]
    roof = [(px - 0.4, py - 0.6), (px + bx - 0.4, py + by - 0.6), (x1 + bx + 0.9, eave + by + 0.2),
            (x1 + 0.9, eave + 0.2)]
    wall = [(x1, eave), (x1 + bx, eave + by), (x1 + bx, foot + by), (x1, foot)]
    return gable, roof, wall


def glow_amount(p):
    """The stove's light inside: a slow warm breathing, twice a loop, raised while it is fed."""
    return 0.5 + 0.5 * math.cos(2 * math.pi * 2 * p / BEATS), env(p, FEED)


def tent(im, p):
    gable, roof, wall = tent_parts()
    f = FRONT
    x0, x1, eave, foot, (px, py) = f['x0'], f['x1'], f['eave'], f['foot'], f['peak']
    breath, fed = glow_amount(p)
    lift = 0.35 * breath + 0.6 * fed
    stove_x = PIPE[0] - 0.5

    # ---- the side wall, glowing from within, brightest by the stove
    def wall_col(x, y):
        u = (x + 0.5 - x1) / BACK[0]
        top = eave + BACK[1] * u
        bottom = foot + BACK[1] * u
        v = (y + 0.5 - top) / (bottom - top)
        s = 6.4 + 0.9 * math.exp(-((x + 0.5 - stove_x) / 4.0) ** 2) + 0.4 * lift
        s -= 1.4 * smoothstep((v - 0.6) / 0.4) + 0.6 * smoothstep((0.12 - v) / 0.12)
        return ramp('yk_window', s)
    paint(im, cover(wall), wall_col)

    # ---- the front gable: warm canvas, the door's light at its middle
    def gable_col(x, y):
        dx = (x + 0.5 - (DOOR['x0'] + DOOR['x1']) / 2) / 7.0
        s = 5.6 + 0.6 * lift - 1.0 * dx * dx - 0.9 * smoothstep((y + 0.5 - (foot - 1.6)) / 1.6)
        return ramp('yk_window', s)
    paint(im, cover(gable), gable_col)

    # ---- the roof: the fly's canvas in the night, a little warm light through it, snow along the ridge
    def roof_col(x, y):
        u = max(0.0, min(1.0, (x + 0.5 - px) / BACK[0]))
        ridge = py + BACK[1] * u
        eave_y = eave + BACK[1] * u
        v = max(0.0, min(1.0, (y + 0.5 - ridge) / (eave_y - ridge)))
        c = ramp('yk_camp_canvas', 3.0 + 1.8 * v)
        c = mix(c, ramp('yk_window', 4.8 + 0.4 * lift), 0.32 + 0.25 * v)
        snow = smoothstep((0.32 - v) / 0.2) * (0.6 + 0.4 * vnoise(x, y, 2, 440))
        return mix(c, ramp('yk_snow', 5.6 - 1.4 * v), snow)
    paint(im, cover(roof), roof_col)
    for i in range(int(BACK[0] * 2) + 1):                               # the ridge's snowy crest
        u = i / (BACK[0] * 2)
        put(im, int(px + BACK[0] * u), int(py + BACK[1] * u - 0.3), ramp('yk_snow', 6.6), 0.7)
    # the eave's dark edge over the wall, and the front edge of the roof over the gable
    for i in range(int(BACK[0] * 2) + 3):
        u = i / (BACK[0] * 2)
        put(im, int(x1 + 0.9 + BACK[0] * u), int(eave + 0.5 + BACK[1] * u), ramp('yk_camp_canvas', 1.4), 0.75)
    for xx, yy in pk.line(x0 - 0.4, eave - 0.2, px, py - 0.4):
        put(im, xx, yy, ramp('yk_camp_canvas', 3.4), 0.9)
    for xx, yy in pk.line(px, py - 0.4, x1 + 0.6, eave - 0.2):
        put(im, xx, yy, ramp('yk_camp_canvas', 2.4), 0.6)

    # ---- the door: the left flap closed, the right one tied back; the bright inside between
    d0, d1, dt = DOOR['x0'], DOOR['x1'], DOOR['top']
    for y in range(int(dt), int(foot) + 1):
        v = max(0.0, min(1.0, (y + 0.5 - dt) / (foot - dt)))
        right = d1 - 1.6 * (1 - v) ** 1.5
        for x in range(int(d0 + 1), int(right) + 1):
            if x + 0.5 < (d0 + 0.8) + 0.6 * (1 - v):
                continue
            s = 9.0 + 0.6 * lift - 1.0 * v - 0.5 * (x + 0.5 - d0) / (d1 - d0)
            put(im, x, y, ramp('yk_window', s))
    for y in range(int(dt) + 1, int(foot) + 1):                          # the tied-back flap: a fold of canvas
        v = max(0.0, min(1.0, (y + 0.5 - dt) / (foot - dt)))
        put(im, int(d1 - 0.2 + 0.4 * v), y, ramp('yk_window', 3.6 + 0.6 * v), 0.9)
    for y in range(int(dt) + 1, int(foot) + 1):                          # the closed flap's edge
        put(im, int(d0 + 0.5), y, ramp('yk_window', 4.2), 0.7)
    for x in range(int(x0), int(x1) + 1):                                 # the canvas's foot, banked with snow
        put(im, x, int(foot), ramp('yk_snow', 5.2), 0.6 if DOOR['x0'] < x < DOOR['x1'] else 0.85)
    for i in range(int(BACK[0]) + 1):
        put(im, int(x1 + i), int(foot + BACK[1] * i / BACK[0]), ramp('yk_snow', 4.6), 0.85)

    # ---- the stovepipe through its roof jack, with a small cap
    cx, top, base = PIPE
    for y in range(top, base + 1):
        put(im, cx, y, ramp('yk_smoke', 3.6 + 0.4 * (y > base - 2)))
        put(im, cx + 1, y, ramp('yk_smoke', 1.6))
    put(im, cx - 1, base, ramp('yk_camp_canvas', 2.0), 0.8)               # the jack's collar
    put(im, cx + 2, base, ramp('yk_camp_canvas', 1.4), 0.8)
    put(im, cx, top - 1, ramp('yk_smoke', 2.4))                            # the cap
    put(im, cx + 1, top - 1, ramp('yk_smoke', 1.2))
    put(im, cx - 1, top - 1, ramp('yk_smoke', 1.8), 0.7)


# The shadow inside, cast on the side wall by the stove's light: H and B full, h and b soft edges. Sitting upright, and
# leaning toward the stove to feed it. The head is round and the shoulders slope, so no pose makes a plus.
SHADOW = {
    'sit':   ['..hh..',
              '.hHHh.',
              '.hHHh.',
              '..bb..',
              '.bBBb.',
              'bBBBBb',
              'BBBBBB',
              'BBBBBB'],
    'kneel': ['...hh.',
              '..hHHh',
              '..hHHh',
              '..bbb.',
              '.bBBBb',
              'bBBBBB',
              'BBBBBB'],
}
SHADOW_ALPHA = {'H': 1.0, 'B': 1.0, 'h': 0.5, 'b': 0.6}


def shadow(im, p):
    """Someone inside, seen only as a soft shadow on the glowing side wall: sitting near the door, going to the stove,
    leaning down to feed it, and coming back. Moved at sub-pixel places, so its edges dim and brighten softly."""
    go = env(p, TEND)
    kneel = env(p, ((9, 11), (17, 19))) > 0.5
    rows = SHADOW['kneel' if kneel else 'sit']
    x1, foot = FRONT['x1'], FRONT['foot']
    gable, roof, wall = tent_parts()
    inwall = cover(wall)
    left = 31.0 + 4.4 * go
    mid = left + 3.0
    base = foot + BACK[1] * (mid - x1) / BACK[0] + 0.4       # the wall's foot under the figure
    top = base - len(rows)
    acc = {}
    fx, fy = math.floor(left), math.floor(top)
    tx, ty = round((left - fx) * 4) / 4, round((top - fy) * 4) / 4
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            w0 = SHADOW_ALPHA.get(ch, 0.0)
            if not w0:
                continue
            for dx, dy, w in ((0, 0, (1 - tx) * (1 - ty)), (1, 0, tx * (1 - ty)), (0, 1, (1 - tx) * ty),
                              (1, 1, tx * ty)):
                q = (fx + i + dx, fy + j + dy)
                acc[q] = acc.get(q, 0.0) + w0 * w
    for (x, y), a in acc.items():
        if 0 <= x < N and 0 <= y < N and inwall[y, x] > 0.5:
            put(im, x, y, ramp('yk_window', 2.8), round(0.55 * min(1.0, a) * 8) / 8)


def warm_snow(level):
    """Snow in the tent's light, from the lake's lilac through the low sun's rose to a pale amber: never olive."""
    if level < 0.5:
        return mix(ramp('yk_snow', 5.0), ramp('yk_pink_sun', 3.8), level * 2)
    return mix(ramp('yk_pink_sun', 3.8), ramp('yk_window', 5.6), (level - 0.5) * 2)


def spill(im, p):
    """The door's warm light on the snow: a fan widening toward the viewer, and a faint warm halo round the tent."""
    breath, fed = glow_amount(p)
    k = 0.85 + 0.1 * breath + 0.12 * fed
    d0, d1, foot = DOOR['x0'], DOOR['x1'], FRONT['foot']
    mid = (d0 + d1) / 2 + 0.6
    for y in range(int(foot), min(N, int(foot) + 9)):
        t = (y + 0.5 - foot) / 9.0
        half = 2.2 + 5.5 * t
        c = mid + 3.0 * t
        for x in range(int(c - half - 2), int(c + half + 3)):
            u = abs(x + 0.5 - c) / half
            a = (1 - smoothstep((u - 0.55) / 0.45)) * (1 - t) ** 1.2 * 0.75 * k
            if a > 0.02:
                put(im, x, y, warm_snow(1.0 - 0.6 * t), round(a * 12) / 12)
    for y in range(40, 58):                                                # the halo round the tent's foot
        for x in range(8, 52):
            g = 1 - ((x + 0.5 - 30) / 22.0) ** 2 - ((y + 0.5 - 53.5) / 4.0) ** 2
            if g > 0 and y > 50:
                put(im, x, y, warm_snow(0.55), round(0.35 * g * k * 12) / 12)


# ---- the camp: guy ropes, woodpile, stump and axe, snowshoes, tracks

def ropes(im):
    """A guy rope from the back eave corner out to a stake in the snow, faint, as the night shows it. None crosses the
    glowing canvas."""
    x1, eave = FRONT['x1'], FRONT['eave']
    for (ax, ay), (bx, by) in (((x1 + BACK[0] + 0.9, eave + BACK[1] + 0.2), (48.5, 49.5)),):
        for xx, yy in pk.line(ax, ay, bx, by)[1:]:
            put(im, xx, yy, ramp('yk_wood', 1.4), 0.5)
        put(im, int(bx), int(by), ramp('yk_wood', 3.2), 0.9)               # the stake's head


def woodpile(im):
    """Split wood in a low pile by the tent's back corner, under a rounded cap of snow: four log ends showing, unevenly
    placed, warm where the tent's light reaches them."""
    x0, x1, y0, y1 = 43.6, 49.6, 47.0, 50.4
    mid = (x0 + x1) / 2
    pile = curve(lambda x: y0 + 1.6 * ((x - mid) / ((x1 - x0) / 2)) ** 2, x0, x1)
    paint(im, cover(pile + [(x1, y1), (x0, y1)]), lambda x, y: ramp('yk_wood', 1.0 + 0.3 * noise(x, y, 452)))
    for x, y, s in ((44, 49, 5.0), (45, 48, 4.4), (46, 49, 4.0), (48, 49, 3.2), (47, 48, 3.4)):
        put(im, x, y, ramp('yk_wood', s))
    cap = curve(lambda x: y0 - 0.8 + 1.2 * ((x - mid) / 4.0) ** 2 + 0.3 * (noise(int(x), 0, 451) - 0.5), x0 - 0.6,
                x1 + 0.4)
    paint(im, cover(cap + [(x1 + 0.4, y0 + 1.5), (x0 - 0.6, y0 + 1.5)]),
          lambda x, y: ramp('yk_snow', 5.4 - 1.2 * smoothstep((x - mid) / 4.0) if y < y0 else 4.0))
    for x in range(int(x0) - 1, int(x1) + 2):                              # drifted snow at its foot
        put(im, x, int(y1), ramp('yk_snow', 4.4), 0.8)


def stump(im):
    """A chopping stump in the snow before the snowshoes, with an axe in its top: a dark head bitten into the wood and
    a short pale handle leaning up and to the left."""
    x0, x1, y0, y1 = 5, 10, 57, 60
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            put(im, x, y, ramp('yk_wood', 2.6 + 1.6 * (x >= x1 - 1) + 1.2 * (x == x1) - 0.3 * (y - y0)))
    for x in range(x0, x1 + 1):
        put(im, x, y0, ramp('yk_wood', 7.0 + 0.8 * (x > x0 + 2)))            # its cut top, pale
        put(im, x, y0, ramp('yk_snow', 5.6), 0.35 if x < x0 + 3 else 0.0)
    for x in range(x0 - 2, x1):
        put(im, x, y1 + 1, ramp('yk_snow', 2.8), 0.5)                      # its shadow, away from the tent
    put(im, x0 + 2, y0 - 1, ramp('yk_rock', 4.8))                          # the axe head, bitten into the top
    put(im, x0 + 3, y0 - 1, ramp('yk_rock', 3.0))
    for xx, yy in ((x0 + 1, y0 - 2), (x0, y0 - 3), (x0 - 1, y0 - 4)):        # the handle
        put(im, xx, yy, ramp('yk_wood', 8.4 - 0.8 * (xx < x0 + 1)))


SHOE = ['.LR.',
        'LwwR',
        'LwwR',
        'LwwR',
        'LwwR',
        'LwwR',
        '.LR.',
        '.LR.',
        '..R.',
        '..R.']


def snowshoes(im):
    """A pair of snowshoes stuck upright in the snow between the near spruce and the tent, tails down: pale ash frames,
    cream on the side toward the tent, and amber rawhide webbing. The far one stands a pixel apart to the left and a
    little higher, both upright and parallel: never crossed, never apart like ears."""
    for x0, y0, lit, shade_, web in ((7, 43, 7.4, 5.0, 3.0), (11, 44, 9.4, 6.6, 4.2)):
        for j, row in enumerate(SHOE):
            for i, ch in enumerate(row):
                if ch == '.':
                    continue
                c = {'R': ramp('yk_wood', lit - 0.1 * j), 'L': ramp('yk_wood', shade_),
                     'w': ramp('yk_wood', web + 0.6 * (i == 2) - 0.1 * j)}[ch]
                put(im, x0 + i, y0 + j, c)
    for x in range(6, 16):                                                 # snow heaped over their tails
        put(im, x, 53, ramp('yk_snow', 5.4 - 0.4 * (x < 9)), 0.85)
        if 8 <= x <= 14:
            put(im, x, 52, ramp('yk_snow', 5.8), 0.55)


TRACK = [(24.0, 56.4), (27.4, 58.4), (32.6, 59.4), (38.6, 58.8), (44.6, 56.8), (49.8, 54.0), (54.2, 50.8),
         (57.8, 48.0), (61.0, 45.6), (64.6, 43.4)]


def track_point(s):
    """The tracks' middle at s in 0..1 from the door to the far shore, along TRACK."""
    seg = s * (len(TRACK) - 1)
    i = min(len(TRACK) - 2, int(seg))
    u = seg - i
    (ax, ay), (bx, by) = TRACK[i], TRACK[i + 1]
    return ax + (bx - ax) * u, ay + (by - ay) * u


def tracks(im):
    """Snowshoe tracks leading away from the door across the lake: a shallow trough in blue shadow, and in it oval
    prints in two staggered lines, each with a lit lip on its far side, smaller as they go."""
    n = 500
    trough = {}
    for i in range(n):
        s = i / n
        x, y = track_point(s)
        half = 1.5 - 1.0 * s
        for yy in range(int(y - 2), int(y + 3)):
            for xx in range(int(x - 3), int(x + 4)):
                d = math.hypot(xx + 0.5 - x, (yy + 0.5 - y) * 1.6) / half
                trough[(xx, yy)] = max(trough.get((xx, yy), 0.0), smoothstep((1.0 - d) / 0.6))
    for (xx, yy), a in trough.items():
        put(im, xx, yy, ramp('yk_snow', 3.2), 0.5 * a)
    s = 0.015
    side = 1
    while s < 0.97:
        x, y = track_point(s)
        x2, y2 = track_point(min(1.0, s + 0.01))
        dx, dy = x2 - x, y2 - y
        ln = math.hypot(dx, dy) or 1
        dx, dy = dx / ln, dy / ln
        nx, ny = -dy, dx
        size = 1.0 - 0.7 * s
        px, py = x + side * nx * 0.75 * size, y + side * ny * 0.75 * size
        rl, rw = 0.7 + 0.9 * size, 0.5 + 0.35 * size
        for yy in range(int(py - 3), int(py + 4)):
            for xx in range(int(px - 3), int(px + 4)):
                ex, ey = xx + 0.5 - px, yy + 0.5 - py
                d = ((ex * dx + ey * dy) / rl) ** 2 + ((ex * nx + ey * ny) / rw) ** 2
                if d < 1.3:
                    a = smoothstep((1.3 - d) / 0.6) * (0.5 + 0.5 * size)
                    put(im, xx, yy, ramp('yk_snow', 2.0 + 1.0 * (ey < 0)), 0.55 * a)
        s += 0.022 + 0.03 * size
        side = -side


# ---- smoke

def smoke(im, p, art):
    """Wood smoke from the stovepipe: one soft unbroken column, dense at the cap, widening as it climbs, its curls rising
    half a row a pose (16 rows a loop, so the pattern repeats each loop). A breath of wind leans it to the right and lets
    it stand again. On the face it rises a few rows and spreads level to the right under the cold air, into the side
    column; in the art version it climbs high."""
    cx, top = PIPE[0] + 0.5, PIPE[1] - 1
    rise = 0.5 * p
    lean_k = env(p, LEAN)
    swell = 0.88 + 0.12 * math.cos(2 * math.pi * (p / BEATS + 0.15))
    H = 30 if art else 6
    for y in range(max(0, int(top - H)), int(top)):
        up = top - y
        w = 0.9 + 0.1 * up
        lean = (0.006 + 0.018 * lean_k) * up * up if art else 0.0
        drift = 0.5 * math.sin(2 * math.pi * ((y + rise) / 16.0 + 0.3))
        mid = cx + lean + drift * smoothstep(up / 8)
        curl = 0.78 + 0.22 * math.cos(2 * math.pi * ((y + rise) / 8.0 + 0.2))
        fade = smoothstep((up + 0.6) / 1.6) * (1 - smoothstep((up - 0.4 * H) / (0.6 * H)))
        for x in range(int(mid - w - 2), int(mid + w + 3)):
            d = abs(x + 0.5 - mid) / (w + 0.35)
            a = math.exp(-2.0 * d * d) * curl * fade * swell * 0.95
            if a < 0.04:
                continue
            if not art and y <= 27 and 10 <= x <= 54:
                continue
            lit = smoothstep((mid - (x + 0.5)) / w * 0.8 + 0.4)
            c = mix(ramp('yk_smoke', 4.2 - 1.6 * smoothstep(up / 16)), ramp('yk_aurora', 4.4), 0.25 * lit)
            put(im, x, y, c, round(a * 12) / 12)
    if art:
        return
    # the face: a level layer at rows 28-31, spreading to the right from above the pipe into the side column
    for y in range(27, 33):
        for x in range(int(cx) - 2, N):
            u = (x + 0.5 - cx) / 26.0
            if u < -0.1:
                continue
            mid_y = 30.2 - 1.0 * smoothstep(u * 2) + 0.4 * math.sin(2 * math.pi * (x / 14.0 - p / BEATS))
            th = 0.9 + 0.8 * min(1.0, u * 1.5)
            d = abs(y + 0.5 - mid_y) / th
            a = math.exp(-2.0 * d * d) * smoothstep((u + 0.1) / 0.25) * (1 - 0.6 * smoothstep(u - 0.3))
            wisp = 0.7 + 0.3 * math.cos(2 * math.pi * ((x - 1.0 * p) / 11.0))
            a *= 0.8 * wisp * swell * (1 + 0.2 * lean_k)
            if y <= 27 and 10 <= x <= 54:
                continue
            if a > 0.04:
                put(im, x, y, ramp('yk_smoke', 3.8 - 0.8 * u), round(a * 12) / 12)


# ---- the shooting star

def shooting_star(im, p, art):
    """One shooting star, once a loop: a short bright head and a fading tail, crossing in three or four poses. On the
    face it falls in the right side column."""
    q = p - STAR
    if art:
        path, n = ((4.0, 5.0), (22.0, 11.0)), 4
    else:
        path, n = ((57.0, 3.0), (63.5, 13.0)), 3
    if not 0 <= q < n:
        return
    (ax, ay), (bx, by) = path
    head = (q + 1) / n
    for i in range(14):
        s = head - i * 0.045
        if s < 0:
            break
        x, y = ax + (bx - ax) * s, ay + (by - ay) * s
        a = (1 - i / 14) ** 1.5 * (0.95 if q < n - 1 else 0.5)
        put(im, int(x), int(y), '#F4F8FF', a)


# ---- frames

_STILL = {}


def still(art):
    if art not in _STILL:
        im = np.zeros((N, N, 3))
        sky(im, art)
        _STILL[art] = im
    return _STILL[art]


def frame_at(p, art):
    im = still(art).copy()
    if art:
        aurora(im, p, True)
    else:
        aurora_face(im, p)
    shooting_star(im, p, art)
    mountains(im, art)
    shoreline(im, art)
    lake(im, art)
    lake_glow(im, p, art)
    tall_spruce(im, 1.0, 50, 26 if art else 24, 4.6, 7)
    tall_spruce(im, 62.5, 48, 22 if art else 20, 4.2, 3)
    tracks(im)
    spill(im, p)
    woodpile(im)
    tent(im, p)
    shadow(im, p)
    ropes(im)
    stump(im)
    snowshoes(im)
    smoke(im, p, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'camp')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'night': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
