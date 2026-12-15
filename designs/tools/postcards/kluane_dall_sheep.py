"""kluane-dall-sheep: Kluane Ridge, a design of the Yukon series.

The picture. Sunset in late winter high in Kluane. A sharp snow ridge runs diagonally up across the foreground from
the lower left to the right edge: its crest is a wind-carved knife edge whose rim catches the last warm light, with
a cornice's blue shadow under the lip in places; below it the near slope falls away in lilac and blue shadow with
soft wind ripples, crag masses break through the snow at both lower corners, and the ridge's foot between them lies
in deeper blue. A small band of Dall sheep, five white animals each about ten pixels long, picks along the crest one
behind another: white coats rimmed pink-cream by the low sun on their backs, blue-lilac bellies, a small golden curl
of horn at the back of each head, thin legs with a dark hoof line on the snow, and each sheep's blue shadow thrown
along the snow to the right. Beyond the ridge the ground drops to the icefield, a broad glacier deep in blue shadow,
and past it rise the St. Elias peaks in ranks: low shoulders already in shadow at the valley's side, then the great
peaks, sharp pyramids and glaciers between them, their sunward (left) faces glowing gold at the summits and rose
below while their shaded faces and the valleys fill with blue, and behind them a farther wall of summits fading into
the evening air. The sky is clear: deep blue overhead, violet and rose low behind the range, a pale gold lingering on
the left where the sun has gone down, and one bright planet high on the right. No signs, lettering or people.

Something alive. The sheep walk along the ridge; one stops, lifts its head and looks out over the valley; a breath of
wind lifts spindrift off the crest; the alpenglow deepens on the far peaks and eases back.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the band strung along the ridge, four sheep in sight,
the peaks glowing. The band walks a few steps up the ridge (WALK) and stops; the middle sheep lifts its head and
looks out (LOOK) while the alpenglow deepens and spreads down the faces (GLOW_RISE), and a gust runs along the crest
from the left, lifting a thin plume of spindrift that streams over the far side and settles (GUST); the glow eases
back (GLOW_FALL), the sheep lowers its head and the band walks on, then all is still again. The band is a file of
places along the crest (PLACES, a lap of 76 px): in one loop each sheep walks to the place of the one ahead, the
first leaving off the right edge as a new one comes in on the left, so the loop closes with every sheep where the
next began. The sheep are fixed hand-drawn sprites (BODY), never rotated: a walking head and a raised head, with
legs drawn down to the snow under each foot in a stand pose and four stride phases keyed to the column, so a sheep
on the sloping crest stands on it with every hoof. They step one pixel at a time, on the beat's two changing frames.
No eye is drawn.

How it is drawn. The far range is built rank by rank, back to front (RANKS): each peak has a lit face and a shaded one
parted by a ridge that wanders down from the summit, spurs fanning across each face with couloirs between them where
bare rock shows in masses and along the ridges' shaded flanks, and glaciers flowing from the saddles; the low sun
reaches down each lit face from its summit, gold-cream through rose to the blue shadow, and the change of the glow
is a blend between two finished pictures of the range (the quiet glow and the deep one), stepped in sixths on the
beat. The ridge and crags are polygons filled with their coverage (4x4 samples a pixel); the crags are hand-placed
faces in set tones. Every material is a ramp: the Yukon series' yk_ ramps and warm_snow() from aurora_tent.py, and
this design's yk_kluane_glow (alpenglow on the peaks), yk_kluane_dusk (the sky low over the range), yk_kluane_crag
(the ridge's rock), yk_kluane_fleece (the sheep's coats) and yk_kluane_horn (their horns).

The face. The clock and the date sit on the still deep-blue sky in the series' cream and pale gold pair. The great
peaks rise only in the side columns; across the middle the range stays below row 28, and there its glow changes only
below row 28, easing to nothing at the clock's space, so nothing at x 10-54 above row 28 changes. The art version
raises the great peaks across the middle of the panel.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep, noise  # noqa: E402

SLUG = 'kluane-dall-sheep'
FRAMES, SPEED = 48, 200
META = {"title": "Kluane Ridge", "category": "nature",
        "description": "A small band of white Dall sheep picks along a snowy ridge in Kluane, the icefield peaks "
                       "glowing pink beyond at sunset. #yukon #mountains #pixelart"}
TEXT = ('#FFF6E2', '#FFD596')

# ---- the Yukon series' light (aurora_tent.py): blue polar twilight, pink low sun on snow, the aurora's green

pk.register_ramps({
    'yk_twilight': pk.make_ramp(['#050A26', '#0A1540', '#14245E', '#26387E', '#4A4C96', '#86609E', '#D48AA4',
                                 '#FFC0A6']),
    'yk_snow': pk.make_ramp(['#0E1648', '#1E2C72', '#3A50A0', '#6E80C6', '#A8AADC', '#DCC6E4', '#FFE6E8',
                             '#FFF8F4']),
    'yk_aurora': pk.make_ramp(['#071C34', '#0A3448', '#0E5A5A', '#16886A', '#2EB878', '#7CE89A', '#D8FFD0']),
    'yk_pink_sun': pk.make_ramp(['#3E2058', '#7A3A78', '#C0608E', '#F090A4', '#FFC4BC', '#FFEEDC']),
    'yk_spruce': pk.make_ramp(['#03070F', '#06101C', '#0A1A28', '#102634', '#1A3644', '#2C4E5A']),
    'yk_window': pk.make_ramp(['#3A1430', '#7A2836', '#BC4E34', '#E8823A', '#FFB452', '#FFDC8C', '#FFF6D4']),
    'yk_ice': pk.make_ramp(['#08183C', '#0E2E5C', '#1A507E', '#3A82A4', '#7EBCC8', '#D4F2EE']),
    'yk_rock': pk.make_ramp(['#060A22', '#0C1434', '#162048', '#222E5C', '#344274', '#4C5A8C']),
    'yk_wood': pk.make_ramp(['#140C1C', '#2E1A26', '#52302E', '#7E4E3C', '#AC7654', '#DCA87C']),
    'yk_smoke': pk.make_ramp(['#262C5C', '#464E84', '#7278AA', '#A4A6CA', '#D4D2E6', '#F2EEF4']),
})

# ---- this picture's materials

pk.register_ramps({
    # alpenglow on the icefield peaks: shaded lilac through rose to a gold-cream at the lit summits
    'yk_kluane_glow': pk.make_ramp(['#3C3E8E', '#6C4C9E', '#A8579C', '#DE6A98', '#F98A98', '#FFAA9C', '#FFCBA4',
                                    '#FFE8C0']),
    # the sky low over the range: violet, rose, a pale gold at the horizon on the sun's side
    'yk_kluane_dusk': pk.make_ramp(['#3E4492', '#6A54A0', '#A2669E', '#D8839E', '#F6A8A0', '#FFCCA4',
                                    '#FFE4B2']),
    # crags on the near ridge: night-blue rock, its sunward faces touched with rose
    'yk_kluane_crag': pk.make_ramp(['#141838', '#22264A', '#33345E', '#474472', '#5E5482', '#7C668E',
                                    '#A07E98']),
    # the sheep's coat: blue-lilac shade to a pink-cream where the low sun rims it
    'yk_kluane_fleece': pk.make_ramp(['#4A5096', '#7078B4', '#9EA0D0', '#C8C4E4', '#ECE6F2', '#FFF6F2',
                                      '#FFE8D4']),
    # the sheep's curled horns: a warm tan, darker where they turn
    'yk_kluane_horn': pk.make_ramp(['#4A2E36', '#7A5048', '#A87458', '#D0A070', '#ECC890']),
})


def vnoise(x, y, scale=4.0, seed=0):
    """The kit's value noise, with a scale that may differ across and down: (sx, sy)."""
    if isinstance(scale, tuple):
        return pk.vnoise(x / scale[0], y / scale[1], 1.0, seed)
    return pk.vnoise(x, y, scale, seed)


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


def warm_snow(level):
    """Snow in warm light (aurora_tent.py), from lilac through the low sun's rose to a pale amber: never olive."""
    if level < 0.5:
        return mix(ramp('yk_snow', 5.0), ramp('yk_pink_sun', 3.8), level * 2)
    return mix(ramp('yk_pink_sun', 3.8), ramp('yk_window', 5.6), (level - 0.5) * 2)


def calm_zone(x, y):
    """On the face: 1 where nothing may change (x 10-54, rows 0-27), easing to 0 over 4 px around it."""
    dx = max(0.0, 10 - x, x - 54)
    dy = max(0.0, y - 27)
    return 1 - smoothstep(math.hypot(dx, dy) / 4.0)


# ---- the story, by pose

GLOW = (6, 26)                        # the alpenglow deepens over these poses and eases back
GLOW_RISE, GLOW_FALL = (6, 12), (19, 26)
WALK = list(range(3, 12)) + list(range(20, 29))     # poses on which the band may step
LOOK = (13, 19)                       # the middle sheep stops, lifts its head and looks out over the valley
GUST = (9, 25)                        # a breath of wind runs along the crest and lifts the spindrift


def env(p, rise, fall):
    return pk.hold(p, BEATS, rise, fall)


# ---- sky

def sky_stops(art):
    """Top to bottom: deep blue overhead, blue and violet, then rose and a pale gold low behind the range."""
    return [(0, ramp('yk_twilight', 2.2)), (10, ramp('yk_twilight', 3.1)), (20, ramp('yk_twilight', 3.9)),
            (25, ramp('yk_twilight', 4.4)), (28, ramp('yk_kluane_dusk', 1.0)), (31, ramp('yk_kluane_dusk', 3.0)),
            (34, ramp('yk_kluane_dusk', 5.2)), (38, ramp('yk_kluane_dusk', 7.4)), (63, ramp('yk_kluane_dusk', 8.4))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


PLANET = (57, 6)


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))
    # the sun is down off the left edge: its gold lingers low on that side, a broad soft band with no disc
    for y in range(24, 46):
        for x in range(N):
            g = math.exp(-((x + 6) / 30.0) ** 2 - ((y - 38) / 7.0) ** 2)
            if not art and y < 28 and 10 <= x <= 54:
                g *= 0.0
            put(im, x, y, ramp('yk_kluane_dusk', 9.6), 0.7 * g)
    # a single bright planet, high on the right
    px, py = PLANET
    put(im, px, py, '#FFF8E8', 1.0)


# ---- the far range: ranks of icefield peaks, lit rose and gold on their sunward (left) faces

# Each rank: its peaks (summit column, summit row, left slope, right slope, rows the low sun reaches down), the row
# where it ends, how much of the evening air lies over it, and a seed. Back to front: the far wall of the icefield,
# the great peaks, and low shoulders in blue shadow at the valley's side.
RANKS = {
    True: [
        dict(peaks=[(3, 19, 0.8, 0.9, 9), (26, 13, 0.9, 0.85, 10), (50, 11, 0.85, 0.95, 11), (63, 19, 0.8, 0.8, 8)],
             base=40, haze=0.38, seed=11),
        dict(peaks=[(15, 13, 1.0, 1.1, 15), (38, 6, 1.05, 0.95, 19), (59, 16, 1.0, 1.0, 14)],
             base=44, haze=0.1, seed=23),
        dict(peaks=[(2, 36, 0.4, 0.35, 2), (27, 37, 0.35, 0.3, 2), (52, 36, 0.3, 0.4, 2)],
             base=48, haze=0.0, seed=37, low=True),
    ],
    False: [
        dict(peaks=[(4, 18, 0.8, 1.6, 8), (22, 29, 0.6, 0.6, 5), (34, 28.6, 0.6, 0.7, 5), (47, 29, 0.6, 0.6, 5),
                    (62, 17, 1.5, 0.8, 8)],
             base=40, haze=0.38, seed=11),
        dict(peaks=[(2, 13, 1.0, 1.75, 15), (28, 30, 0.75, 0.7, 7), (42, 29.4, 0.7, 0.75, 7), (63, 14, 1.75, 1.0, 14)],
             base=44, haze=0.1, seed=23),
        dict(peaks=[(2, 37, 0.4, 0.35, 2), (27, 38, 0.35, 0.3, 2), (52, 37, 0.3, 0.4, 2)],
             base=48, haze=0.0, seed=37, low=True),
    ],
}


def rank_layer(rank, art):
    """One rank of peaks: {(x, y): (colour at the quiet glow, colour at the deep glow)}. Each peak has a lit face
    (left, toward the sun) and a shaded one, parted by a ridge that wanders down from the summit; spurs fan out
    across each face with couloirs between them where bare rock shows in masses; the low sun reaches only the upper
    faces, and below that everything is in blue shadow."""
    out = {}
    P, base, haze, seed, low = rank['peaks'], rank['base'], rank['haze'], rank['seed'], rank.get('low', False)

    def top(pk_, x):
        sx, sy, sl, sr, _ = pk_
        s = sl if x < sx else sr
        return sy + abs(x - sx) * s + 1.6 * (vnoise(x, sx, 2.3, seed) - 0.4) * min(1.0, abs(x - sx) / 2.0)
    # glaciers: from each saddle between neighbouring peaks, a tongue of smooth ice widening down to the rank's foot
    tongues = []
    order = sorted(P)
    for a, b in zip(order, order[1:]):
        xs = min(range(int(a[0]) + 1, int(b[0])), key=lambda x: -max(top(a, x), top(b, x)), default=None)
        if xs is not None and not low:
            tongues.append((xs + 0.5, max(top(a, xs), top(b, xs)) + 1.5))
    for x in range(N):
        own = min(P, key=lambda q: top(q, x))
        sx, sy, sl, sr, reach = own
        t0 = top(own, x)
        y0 = max(0, int(math.floor(t0)))
        for y in range(y0, base + 1):
            cov = min(1.0, y + 1 - t0)                       # the skyline's soft edge
            down = max(0.0, y + 0.5 - sy)
            ridge = sx + (vnoise(down, sx, 3.0, seed + 3) - 0.45) * min(4.0, 0.5 * down)
            lit = x + 0.5 <= ridge
            # across the face: 0 at the ridge, 1 at the skyline; spurs fan out, couloirs between them
            half = max(1.0, down / (sl if lit else sr))
            u = min(1.0, abs(x + 0.5 - ridge) / half)
            f = u * 1.7 + 0.9 * vnoise(down * 0.35, u * 2 + (0 if lit else 9), 1.3, seed + 5)
            part = f - math.floor(f)
            spur = smoothstep(part / 0.4) * (1 - smoothstep((part - 0.7) / 0.3))
            gully = 1 - spur
            mass = vnoise(x * 0.7 + (0.45 if lit else -0.45) * y, y * 0.5, 3.2, seed + 9)
            rock = (gully > 0.5 and mass > 0.8 - 0.006 * down and 3 < down) and not low
            if not lit and 2 < down < 12 and 0 < x + 0.5 - ridge < 1.6 and vnoise(down, sx, 2.0, seed + 17) > 0.35:
                rock = not low                                   # bare rock along the ridge's shaded flank
            ice = 0.0
            for gx, gy in tongues:
                if y + 0.5 > gy:
                    wid = 0.6 + 0.2 * (y + 0.5 - gy)
                    mid = gx + 1.2 * (vnoise(y, gx, 4.0, seed + 19) - 0.5)
                    ice = max(ice, 1 - smoothstep((abs(x + 0.5 - mid) - wid) / 0.8))
            edge = vnoise(x, y, 2.0, seed + 13)
            pair = []
            for deep in (0.0, 1.0):
                r = reach + 3.0 * deep + 3.0 * (spur - 0.5) + 2.0 * (edge - 0.5)
                sun = 0.0 if low else max(0.0, 1 - down / max(1.0, r)) ** 0.8
                if lit:
                    s = 2.4 + 5.8 * sun ** 0.6 + 0.7 * spur + deep * (0.9 - 0.5 * sun)
                    c = ramp('yk_kluane_glow', s)
                    c = mix(ramp('yk_snow', 3.2 + 1.4 * spur), c, smoothstep(sun * 3.0))
                    if deep:
                        c = mix(c, ramp('yk_pink_sun', 3.0), 0.3 * sun * (1 - 0.6 * sun))
                else:
                    s = 3.0 + 1.4 * spur + 0.8 * sun * (1 - u)
                    c = ramp('yk_snow', s)
                if ice and not rock:
                    c = mix(c, mix(ramp('yk_snow', 4.4), ramp('yk_kluane_glow', 5.0), 0.25 * sun), 0.8 * ice)
                if low:
                    c = ramp('yk_snow', 1.7 + 0.9 * spur + 0.8 * (y == y0) - 0.04 * down)
                if rock:
                    c = mix(ramp('yk_kluane_crag', 4.4 + 1.0 * spur if lit else 3.2 + 0.6 * spur),
                            ramp('yk_kluane_glow', 3.0 + 1.0 * deep), (0.5 if lit else 0.15) * sun)
                if y == y0 and not low:
                    c = mix(c, ramp('yk_kluane_glow', 4.0 + 1.5 * sun + deep * sun), 0.4)
                foot = smoothstep((y - (base - 13)) / 13.0)      # the valleys fill with blue shadow
                c = mix(c, ramp('yk_snow', 1.3), 0.65 * foot)
                c = mix(c, sky_colour(art, min(y, 40)), haze)
                pair.append(c)
            out[(x, y)] = (pair[0], pair[1], cov)
    return out


def glacier_floor(im, art):
    """The icefield's floor at the range's foot: a broad glacier in blue shadow, faint flow lines along it."""
    for y in range(40, N):
        for x in range(N):
            t = (y - 40) / 14.0
            flow = vnoise(x * 0.3 + 0.5 * y, y, (4.0, 1.2), 51)
            c = ramp('yk_snow', 1.2 + 0.6 * t + 0.4 * (flow - 0.5))
            im[y, x] = arr(c)


_RANGE = {}


def far_range(art):
    """The whole far range as two images (quiet glow, deep glow) and the weight of the change per pixel."""
    if art in _RANGE:
        return _RANGE[art]
    lo = np.zeros((N, N, 3))
    sky(lo, art)
    glacier_floor(lo, art)
    hi = lo.copy()
    for rank in RANKS[art]:
        for (x, y), (c0, c1, cov) in rank_layer(rank, art).items():
            lo[y, x] += (arr(c0) - lo[y, x]) * cov
            hi[y, x] += (arr(c1) - hi[y, x]) * cov
    w = np.ones((N, N))
    if not art:
        for y in range(N):
            for x in range(N):
                w[y, x] = 1 - calm_zone(x, y)
    _RANGE[art] = (lo, hi, w)
    return _RANGE[art]


# ---- the near ridge

CREST = [(-16, 59.0), (-6, 57.2), (0, 56.3), (7, 55.0), (14, 53.6), (21, 52.0), (28, 50.9), (35, 49.4),
         (42, 47.8), (49, 46.0), (56, 44.4), (63, 42.6), (70, 41.0), (80, 39.0)]


def crest(x):
    """The crest's top row at column x (a float): rising to the right, with a gentle knoll and notch."""
    for (x0, y0), (x1, y1) in zip(CREST, CREST[1:]):
        if x0 <= x <= x1:
            t = (x - x0) / (x1 - x0)
            return y0 + (y1 - y0) * t
    return CREST[-1][1] if x > CREST[-1][0] else CREST[0][1]


def crest_row(x):
    return int(math.floor(crest(x + 0.5)))


# crag masses breaking through the ridge's snow, hand-placed faces: (tone on yk_kluane_crag, polygon). The sunward
# faces lean left and catch a little rose; the shaded faces are deep blue. 'snow' patches lie on a few ledges.
CRAGS = [
    (5.2, [(-1, 64.5), (-1, 59.6), (2, 58.4), (3.4, 60.5), (2.5, 64.5)]),
    (2.6, [(2, 58.4), (5, 59.2), (6, 61), (5, 64.5), (2.5, 64.5), (3.4, 60.5)]),
    (4.8, [(5, 59.2), (8, 58), (9, 60.5), (8, 64.5), (5, 64.5), (6, 61)]),
    (2.2, [(8, 58), (11, 59.4), (14, 61.6), (17, 64.5), (8, 64.5), (9, 60.5)]),
    (5.4, [(42, 64.5), (45, 59), (47, 57.8), (48.5, 55.2), (49.2, 58), (47.5, 64.5)]),
    (2.6, [(48.5, 55.2), (50.5, 56.6), (51.5, 60), (50, 64.5), (47.5, 64.5), (49.2, 58)]),
    (5.0, [(50.5, 56.6), (52.5, 53.4), (53.2, 57), (52.6, 61), (51.5, 60)]),
    (3.0, [(52.5, 53.4), (54.5, 55), (55.5, 59), (54.5, 64.5), (50, 64.5), (51.5, 60), (52.6, 61), (53.2, 57)]),
    (5.6, [(54.5, 55), (56.5, 51.8), (57.2, 55.5), (56.4, 60), (55.5, 59)]),
    (2.4, [(56.5, 51.8), (58.5, 53.2), (59.5, 58), (58, 64.5), (54.5, 64.5), (55.5, 59), (56.4, 60), (57.2, 55.5)]),
    (5.2, [(58.5, 53.2), (60.5, 50.6), (61.2, 54.5), (60.5, 58.5), (59.5, 58)]),
    (2.8, [(60.5, 50.6), (62.5, 51.8), (64.5, 50), (64.5, 64.5), (58, 64.5), (59.5, 58), (60.5, 58.5),
           (61.2, 54.5)]),
    ('snow', [(5.6, 59.6), (8.0, 58.4), (8.6, 59.4), (6.4, 60.2)]),
    ('drift', [(46, 64.5), (49, 62.2), (52, 61.6), (55, 62.8), (57, 64.5)]),
]


def ridge(im, art):
    """The near ridge: a wind-carved snow crest whose rim catches the last warm light, a cornice's blue shadow under
    the lip in places, the slope below in blue shadow with wind ripples; crag masses break through."""
    for x in range(N):
        cy = crest(x + 0.5)
        y0 = int(math.floor(cy))
        for y in range(y0, N):
            cov = min(1.0, y + 1 - cy)
            d = y + 0.5 - cy
            ripple = vnoise(x * 0.5 + 1.4 * d, d * 1.1 + 0.25 * x, (4.0, 1.6), 61)
            big = vnoise(x, y, (9.0, 6.0), 62)
            warm = math.exp(-d / 4.0) * (0.55 + 0.45 * (1 - x / 63))
            c = ramp('yk_snow', 3.7 + 1.3 * big + 0.7 * (ripple - 0.5) - 0.02 * d)
            c = mix(c, warm_snow(0.3 + 0.45 * warm), 0.85 * warm)
            lip = vnoise(x, 0, 5.0, 63)
            if d < 1.0:
                c = mix(c, warm_snow(0.62), 0.6 * (0.5 + 0.5 * (1 - x / 63)))       # the rim in the last light
            if 1.0 < d < 2.6 and lip > 0.55:
                c = mix(c, ramp('yk_snow', 2.6), 0.6 * smoothstep((lip - 0.55) / 0.15))     # under the cornice
            im[y, x] += (arr(c) - im[y, x]) * cov


# ---- polygons with smooth edges (aurora_tent.py)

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


def crags(im):
    """Crag masses breaking through the ridge: hand-placed faces in set tones, a little chipped, snow on a few ledges
    and drifted into a hollow at a crag's foot."""
    for tone, poly in CRAGS:
        cov = cover(poly)
        ys, xs = np.nonzero(cov > 0.02)
        for y, x in zip(ys, xs):
            if tone == 'snow':
                c = warm_snow(0.5)
            elif tone == 'drift':
                c = ramp('yk_snow', 3.4 + 0.6 * vnoise(x, y, 3.0, 71))
            else:
                c = ramp('yk_kluane_crag', tone + 0.7 * (vnoise(x, y, 2.2, 72) - 0.5) - 0.06 * max(0, y - 56))
            im[y, x] += (arr(c) - im[y, x]) * cov[y, x]
    scree(im)


def scree(im):
    """The ridge's foot between the crags lies in deeper blue shadow, where the slope runs down out of the light."""
    for y in range(56, N):
        for x in range(14, 47):
            depth = smoothstep((y - 55.5) / 7.0) * (1 - smoothstep((abs(x - 30) - 10) / 6.0))
            put(im, x, y, ramp('yk_snow', 2.6), 0.4 * depth)


# ---- the Dall sheep: a small band, whole and seen from afar; white coats, golden curled horns, no eyes drawn

FLEECE = {'R': ('yk_kluane_fleece', 9.4), 'W': ('yk_kluane_fleece', 7.4), 'w': ('yk_kluane_fleece', 5.6),
          's': ('yk_kluane_fleece', 3.6), 'h': ('yk_kluane_horn', 3.6), 'H': ('yk_kluane_horn', 2.8)}
# the body and head, facing right; the last row is the belly. Legs are drawn down to the snow below it.
BODY = {
    'walk': [".......hW.",
             "......hHWw",
             "..RRRR.W..",
             ".WWWWWWW..",
             "Wwwwwwww..",
             ".wsss.ss.."],
    'look': [".......hW..",
             "......hHWw.",
             ".......W...",
             "..RRRRWW...",
             ".WWWWWWW...",
             "Wwwwwwww...",
             ".wsss.ss..."],
}
# legs: (column at the belly, column at the hoof, near or far) for each phase of the stride
LEGS = {
    'stand': [(1, 1, 0), (2, 2, 1), (5, 5, 0), (6, 6, 1)],
    0: [(1, 1, 0), (2, 2, 1), (5, 5, 0), (6, 6, 1)],
    1: [(1, 0, 1), (2, 2, 0), (5, 5, 1), (6, 7, 0)],
    2: [(1, 1, 1), (2, 2, 0), (5, 5, 1), (6, 6, 0)],
    3: [(1, 1, 0), (2, 3, 1), (5, 4, 0), (6, 6, 1)],
}
LEG_COL = {0: ('yk_kluane_fleece', 5.2), 1: ('yk_kluane_fleece', 3.4)}
HOOF = '#161838'


def ground(x):
    """The first row of snow under column x, where a hoof stands."""
    return int(round(crest(x + 0.5)))


def sheep_sprite(x0, head, legs):
    """One sheep with its left edge at column x0: {(x, y): colour}."""
    rows = BODY[head]
    out = {}
    lx = [x0 + a for a, b, _ in LEGS[legs]] + [x0 + b for a, b, _ in LEGS[legs]]
    belly = min(ground(x) for x in lx) - 3                     # two rows of leg and a hoof under the belly
    top = belly - len(rows) + 1
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                out[(x0 + i, top + j)] = ramp(*FLEECE[ch])
    for a, b, far in sorted(LEGS[legs], key=lambda q: -q[2]):
        g = ground(x0 + b)
        for y in range(belly + 1, g):
            t = (y - belly) / max(1, g - 1 - belly)
            x = x0 + (a if t < 0.5 else b)
            out[(x, y)] = HOOF if y == g - 1 else ramp(*LEG_COL[far])
    return out


def sheep_shadow(im, x0):
    """The sheep's blue shadow on the snow, thrown away from the low sun to the right."""
    for i in range(1, 12):
        x = x0 + i
        if not 0 <= x < N:
            continue
        g = ground(x)
        a = 0.55 * (1 - abs(i - 6) / 7.0)
        for dy, k in ((0, 1.0), (1, 0.45)):
            put(im, x, g + dy, ramp('yk_snow', 2.4), a * k)


# the band: where each place in the file starts the loop, and how far it walks to the next place (76 px a lap)
PLACES = [-10, 4, 20, 35, 50]
LAP = 76
LOOKER = 2                            # the place whose sheep stops and looks out


def walked(j, p):
    """How many steps the sheep in place j has taken by pose p, and whether it steps on this pose."""
    gap = (PLACES[(j + 1) % len(PLACES)] - PLACES[j]) % LAP
    n = len(WALK)
    moves = [i for i in range(n) if (i + 1) * gap // n > i * gap // n]
    steps = [WALK[i] for i in moves]
    return sum(1 for q in steps if q <= p), p in steps


def band(p):
    """Each sheep at pose p: (left column, head, legs)."""
    out = []
    for j, x in enumerate(PLACES):
        k, moving = walked(j, p)
        x0 = x + k
        head = 'look' if j == LOOKER and LOOK[0] <= p < LOOK[1] else 'walk'
        legs = x0 % 4 if moving else 'stand'
        for c in (x0 - LAP, x0, x0 + LAP):
            if -11 < c < N:
                out.append((c, head, legs))
    return out


def sheep(im, p):
    flock = band(p)
    for x0, _, _ in flock:
        sheep_shadow(im, x0)
    for x0, head, legs in flock:
        for (x, y), c in sheep_sprite(x0, head, legs).items():
            put(im, x, y, c)


# ---- spindrift

def spindrift(im, p):
    """A breath of wind runs along the crest from the left: snow lifts off the rim in a thin plume that streams up and
    to the right over the far side, pale in the last light, and settles again once the gust has passed."""
    q = p - GUST[0]
    span = GUST[1] - GUST[0]
    if not 0 <= q <= span:
        return
    xg = -26 + (N + 52) * q / span                       # the gust's middle, crossing the panel once
    for x in range(N):
        for h in range(0, 10):
            src = x - 1.5 * h                             # the plume leans downwind as it rises
            e = math.cos(math.pi * min(1.0, abs(src - xg) / 24.0)) * 0.5 + 0.5
            if e < 0.02:
                continue
            y = int(math.floor(crest(src + 0.5))) - h
            tex = 0.3 + 0.7 * vnoise(src * 0.45, h * 1.1, 1.5, 81)
            a = 0.9 * e * (1 - h / 10.0) ** 1.2 * tex
            a = round(a * 10) / 10
            if a > 0:
                put(im, x, y, mix(ramp('yk_snow', 5.4), warm_snow(0.7), 0.4), a)


def frame_at(p, art):
    lo, hi, w = far_range(art)
    g = env(p, GLOW_RISE, GLOW_FALL)
    g = round(g * 6) / 6
    im = lo + (hi - lo) * (g * w)[..., None]
    ridge(im, art)
    crags(im)
    spindrift(im, p)
    sheep(im, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'ridge')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)[:5]}, keep=keep)
    pk.finish(problems, code)
