"""hanging-lake: Hanging Lake, a design of the Colorado series.

The picture. Late winter in a shaded nook of a side canyon above the Colorado River: a small, vivid turquoise lake
held behind a long rim of cream travertine, under a cliff of warm limestone. Over the cliff's lip the falls have frozen:
pale blue and white ice hangs in two uneven masses
from lips at different heights, each breaking into tongues of unlike length and width, some joined, some bulging, some
tapering to a drip, one column in each standing on the travertine ledge on humps of frozen spray, with gaps of dark,
wet, mossy rock between them. Only one thin thread of water still runs, down a
gap between the ice, over the ledge and into the lake, with a little splash and open water at its foot. The lake is
mostly open, clear and turquoise, shallow and bright along the ledge and the shores, deeper in its middle, with a
fallen log lying on its floor seen through the water; thin ice skins its left and right edges, opaque with a dusting of
snow, cracked, its rim broken. Snow lies on the rock ledges, along the travertine and on the narrow spruce that
stand on both sides. The sky is a deep high-altitude blue strip above the canyon; the sun
touches only the canyon's upper rim, warm limestone lit pink-gold. A dipper, a small slate-grey bird with a short
cocked tail, stands on a dark rock at the edge of the open water. No people, signs or lettering.

Something alive. The open thread of falls runs, a slow sparkle travelling down it; ripples spread from its foot across
the lake. The dipper bobs on its rock three times, dives with a small ring and splash, passes under the water as a dim
shape, surfaces nearby, swims back and hops up onto its rock. The light on the rim warms from pink to gold and eases
back. A few flakes of snow drift down.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the dipper on its rock, the thread running. Bobs (poses
4-15, each bob down for two poses and up for two), the dive (16-17), the ring and the dim shape under the water
(17-21), the surfacing and swim (21-23), the hop back (24) and quiet. The rim warms and eases (GLOW). Then everything is
as in frame 0. The dipper is a set of fixed hand-drawn sprites (sitting, bobbed, leaning, hopping, swimming), mirrored
for direction and never rotated, with no eye pixel.

The Colorado series' look: the ramps co_sky, co_alpenglow, co_snow, co_rock, co_spruce, co_ice and the helpers
warm_snow() and sun_snow() are maroon_bells_snow.py's, copied as they are; the clock and date are the series' warm
white and alpenglow pink (TEXT). This picture adds co_hanging_stone (the canyon's warm limestone), co_hanging_trav (the
cream travertine), co_hanging_water (the turquoise lake), co_hanging_moss (the wet cliff's moss) and
co_hanging_dipper (the bird's slates).

The ice is two masses (`MASSES`), each a row of tongues behind and a row in front hanging from an uneven lip, with
short fat lumps along the lip, one column standing on the ledge, and humps of frozen spray built up on the ledge under
them (`MOUNDS`); its rows are measured from the highest lip (v 0) to the ledge (v 1), so the face's shorter cliff keeps
the same masses. Each version has its own lines (`GEO`).

The face. The clock and the date sit on the still, dark, smooth limestone of the shaded back wall, under a thin strip of
deep-blue sky and the canyon's pink-lit rim, which ends above the clock's rows; the side walls rise in the side columns.
Nothing changes at x 10-54 above row 28, so the rim's warming shows only at the sides there (calm_zone), and the ice
(from row 26), the thread's sparkle (from row 28) and the lake lie below.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep, noise  # noqa: E402

SLUG = 'hanging-lake'
FRAMES, SPEED = 48, 200
META = {"title": "Hanging Lake", "category": "nature",
        "description": "A small turquoise lake behind a rim of cream travertine, under a cliff of frozen waterfalls "
                       "in a snowy Colorado canyon, a dipper bobbing at the open water. #colorado #waterfall #pixelart"}
# the series' pair: a warm white clock and an alpenglow-pink date
TEXT = ('#FFFAF0', '#FFC4D6')

# ---- the Colorado series' light (as in maroon_bells_snow.py)

pk.register_ramps({
    'co_sky': pk.make_ramp(['#061A5A', '#0C2A80', '#1640A4', '#2458C0', '#4078D2', '#74A2E2', '#B4D2F2',
                            '#E2F0FC']),
    'co_alpenglow': pk.make_ramp(['#4A1838', '#8C2E58', '#CC5274', '#F08294', '#FFAAA8', '#FFCCB8', '#FFE6CC',
                                  '#FFF6E4']),
    'co_snow': pk.make_ramp(['#0E1E5E', '#1C3486', '#2E50AA', '#4C72C6', '#7C9ADC', '#AEC4EC', '#D8E4F6',
                             '#F6FAFF']),
    'co_rock': pk.make_ramp(['#1A0A1C', '#341024', '#561A2E', '#7A2834', '#A0383A', '#C4543E', '#E07A50',
                             '#F4A672']),
    'co_spruce': pk.make_ramp(['#030D14', '#071A20', '#0C2828', '#143830', '#1E4A3A', '#2E6046', '#467A56']),
    'co_ice': pk.make_ramp(['#0A2A64', '#14488C', '#2270AE', '#3E9CC8', '#7ECAE0', '#C4ECF2', '#EEFCFC']),
})

# ---- this picture's materials

pk.register_ramps({
    # the canyon's limestone in shade: near-black plum, plum-brown, warm brown, a warm tan
    'co_hanging_stone': pk.make_ramp(['#120A18', '#24142A', '#3C2434', '#58363C', '#765044', '#94684E',
                                      '#B0865E', '#C8A27A']),
    # travertine: shaded ochre, warm cream, a pale ivory
    'co_hanging_trav': pk.make_ramp(['#4A3A44', '#7A6662', '#A89282', '#CCB89E', '#E6D6B8', '#F6ECD4',
                                     '#FFFAEC']),
    # the lake: deep teal-blue, teal, vivid turquoise, pale aqua
    'co_hanging_water': pk.make_ramp(['#02243A', '#043E58', '#06606E', '#0A8282', '#12A49A', '#26C0B0',
                                      '#5CD8C4', '#A4EEDC', '#E2FCF2']),
    # moss on the wet cliff in winter: near-black green, deep olive, a dull moss green
    'co_hanging_moss': pk.make_ramp(['#0A140E', '#14241A', '#1E3420', '#2C4626', '#405A2E', '#5A703A']),
    # the dipper: charcoal slate, slate grey, a pale slate; its head a little browner
    'co_hanging_dipper': pk.make_ramp(['#16161E', '#262832', '#3A3C48', '#50545E', '#6A6E78', '#8A8E96']),
})


def ramp(name, step):
    return pk.shade(name, step)


def vnoise(x, y, scale=4.0, seed=0):
    return pk.vnoise(x, y, scale, seed)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def warm_snow(t):
    """Snow in the sun, t 0..1: a cool white, through alpenglow pink, to a peach-gold cream."""
    if t < 0.5:
        return mix(ramp('co_snow', 9.2), ramp('co_alpenglow', 6.6), t * 2)
    return mix(ramp('co_alpenglow', 6.6), ramp('co_alpenglow', 8.6), (t - 0.5) * 2)


def sun_snow(t):
    """Sunlit snow on the ground, t 0..1: from the blue at a shadow's edge, through lilac-pink, to a warm cream."""
    if t < 0.5:
        return mix(ramp('co_snow', 6.0), mix(ramp('co_snow', 8.4), ramp('co_alpenglow', 6.4), 0.4), t * 2)
    return mix(mix(ramp('co_snow', 8.4), ramp('co_alpenglow', 6.4), 0.4), ramp('co_alpenglow', 8.2), (t - 0.5) * 2)


def calm_zone(x, y):
    """On the face: 1 where nothing may change (x 10-54, rows 0-27), easing to 0 over 3 px around it."""
    dx = max(0.0, 10 - x, x - 54)
    dy = max(0.0, y - 27)
    return 1 - smoothstep(math.hypot(dx, dy) / 3.0)


CALM = np.array([[calm_zone(x, y) for x in range(N)] for y in range(N)])


def interp(pts, x):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[0][1] if x < pts[0][0] else pts[-1][1]


# ---- each version's lines

GEO = {
    True: dict(
        # the canyon's skyline: the side walls rise to the panel's top at both edges, the back rim between
        rim=[(-1, -2), (3, -0.5), (6, 1.6), (9, 3.2), (13, 4.0), (18, 4.6), (22, 3.9), (27, 4.8), (33, 4.3),
             (39, 5.0), (45, 4.2), (50, 3.8), (54, 2.6), (58, 1.0), (61, -0.5), (65, -2)],
        lit=2.0,                                  # how deep the sun's band reaches below the rim
        top=10.6,                                 # the ice's highest lip (v = 0)
        ledge=[(-1, 35.0), (4, 36.4), (10, 37.4), (16, 36.6), (22, 35.8), (28, 36.4), (33, 37.4), (38, 36.8),
               (44, 35.8), (50, 36.2), (56, 37.4), (61, 36.2), (65, 34.6)],
        thick=3.2,                                # the travertine's front face, in rows
        shore=[(-1, 50.0), (4, 52.4), (9, 55.6), (13, 57.0), (17, 56.0), (20, 53.6), (23, 55.4), (27, 58.4),
               (31, 60.0), (36, 60.4), (40, 59.0), (43, 57.2), (47, 57.6), (52, 55.6), (57, 52.6), (62, 50.0),
               (65, 48.6)],
        banks=(3.0, 60.5),                        # the lake's left and right shores at its back
        thread=32.0, rock=(49.0, 50.4), log=((12.5, 45.6), (29.5, 51.6)),
        spruce=((3.2, 16), (60.4, 19)), firs=[],
    ),
    False: dict(
        rim=[(-1, -2), (3, -0.4), (6, 1.0), (10, 1.8), (16, 2.2), (24, 1.9), (32, 2.4), (40, 2.0), (48, 2.2),
             (54, 1.6), (58, 0.6), (61, -0.5), (65, -2)],
        lit=1.8,
        top=25.4,
        ledge=[(-1, 40.0), (4, 41.0), (10, 41.6), (16, 41.0), (22, 40.4), (28, 40.8), (33, 41.6), (38, 41.2),
               (44, 40.4), (50, 40.7), (56, 41.6), (61, 40.6), (65, 39.4)],
        thick=2.4,
        shore=[(-1, 53.6), (4, 55.4), (9, 57.6), (13, 58.6), (17, 58.0), (20, 56.4), (23, 57.6), (27, 59.6),
               (31, 60.6), (36, 60.8), (40, 60.0), (43, 58.8), (47, 59.0), (52, 57.6), (57, 55.6), (62, 53.6),
               (65, 52.6)],
        banks=(3.0, 60.5),
        thread=32.0, rock=(49.0, 54.0), log=((13.0, 48.8), (29.0, 53.8)),
        spruce=((3.2, 8), (60.4, 10)), firs=[],
    ),
}


def rim(art, x):
    return interp(GEO[art]['rim'], x) + 0.8 * (vnoise(x, 0, 1.7, 11) - 0.5)


def vrow(art, v):
    """The row of the cliff's frame coordinate v: 0 at the ice's highest lip, 1 at the ledge's top."""
    return GEO[art]['top'] + v * (interp(GEO[art]['ledge'], 32) - GEO[art]['top'])


def ledge(art, x):
    """The travertine's top row: a long rim in rounded lobes of unlike length."""
    lobe = math.sin(x / 3.1 + 1.3 * math.sin(x / 7.3)) ** 2
    return interp(GEO[art]['ledge'], x) - 0.7 * lobe + 0.4 * (vnoise(x, 0, 3.0, 13) - 0.5)


def ledge_bottom(art, x):
    """The travertine's foot at the water: lobes bulging out over the lake, a different rhythm from the top."""
    lobe = math.sin(x / 2.6 + 0.8 + 0.9 * math.sin(x / 5.9)) ** 2
    return interp(GEO[art]['ledge'], x) + GEO[art]['thick'] - 0.5 + 1.4 * lobe


def shore(art, x):
    return interp(GEO[art]['shore'], x) + 0.7 * (vnoise(x, 0, 3.5, 14) - 0.5)


def lake_top(art, x):
    return ledge_bottom(art, x)


def in_lake(art, x, y):
    """How much of the pixel (x, y) is lake, 0..1: below the ledge, above the near shore, between the side banks,
    which curve in toward the viewer."""
    t0, t1 = lake_top(art, x + 0.5), shore(art, x + 0.5)
    if y + 1 <= t0 or y >= t1:
        return 0.0
    u = max(0.0, min(1.0, (y + 0.5 - t0) / max(1.0, t1 - t0)))
    bl, br = GEO[art]['banks']
    left = bl + 5.0 * u ** 1.3 + 2.4 * math.sin(u * 6.5 + 0.4) * u + 1.2 * (vnoise(y, 0, 2.5, 15) - 0.5)
    right = br - 3.0 * u ** 1.4 - 2.2 * math.sin(u * 5.2 + 1.3) * u + 1.2 * (vnoise(y, 0, 2.5, 16) - 0.5)
    a = min(1.0, y + 1 - t0, t1 - y)
    return a * smoothstep(x + 0.5 - left + 0.5) * smoothstep(right - x - 0.5 + 0.5)


# ---- the story, by pose (32 a loop)

GLOW_RISE, GLOW_FALL = (3, 12), (19, 29)       # the rim's light warms, holds, and eases back


def glow(p):
    """How warm the rim's light is at pose p, 0..1, in eighths."""
    return round(pk.hold(p, BEATS, GLOW_RISE, GLOW_FALL) * 8) / 8


# ---- sky and cliff

def sky_stops(art):
    """Top to bottom: deep high-altitude blue overhead, saturated cobalt at the rim."""
    return [(0, ramp('co_sky', 1.6)), (3, ramp('co_sky', 2.2)), (6, ramp('co_sky', 2.7)), (63, ramp('co_sky', 2.7))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


# snow on a few ledges of the cliff: short thick patches (first column, last column, row)
CLIFF_SNOW = {True: [(0, 6, 21.0), (1, 5, 30.0), (59, 64, 13.0), (58, 64, 27.0), (56, 61, 33.0), (0, 4, 12.0),
                     (37, 43, 9.6), (24, 29, 8.4), (8, 12, 8.0)],
              False: [(0, 6, 12.0), (1, 8, 22.0), (56, 63, 14.0), (57, 63, 26.0), (0, 4, 31.0), (55, 60, 34.0),
                      (37, 43, 26.4), (5, 9, 30.0)]}


def stone(art, x, y, w):
    """The canyon's limestone at a pixel: shaded warm plum-brown in tilted beds, moss in the wet hollows, and the
    upper rim lit pink (w 0) to gold (w 1). Returns a colour, or None above the rim. On the face the wall behind the
    clock is kept smooth and dark."""
    top = rim(art, x + 0.5)
    if y + 0.5 < top:
        return None
    d = y + 0.5 - top
    bed = vnoise(x * 0.3, y + 0.22 * x, 2.0, 21)
    crag = vnoise(x, y, 4.0, 22)
    quiet = 0.0 if art else smoothstep((1 - calm_zone(x, y + 1)))       # 0 behind the clock on the face
    amp = 0.35 + 0.65 * (1.0 if art else quiet)
    base = 3.1 + 1.5 * (1.0 if art else smoothstep((y - 24.0) / 5.0))     # the face's wall stays dark above
    tone = base + amp * (1.4 * (crag - 0.5) + 1.0 * (bed - 0.5)) - 0.5 * smoothstep((d - 6) / 10)
    c = mix(ramp('co_hanging_stone', tone), ramp('co_snow', 2.0 + 0.6 * (tone - 3.0)), 0.12)   # in blue skylight
    moss = smoothstep((vnoise(x, y, 3.0, 23) - 0.56) / 0.12) * smoothstep((d - 5) / 4) * amp
    c = mix(c, ramp('co_hanging_moss', 1.8 + 1.6 * crag), 0.8 * moss)
    lit_depth = GEO[art]['lit'] * (0.7 + 0.6 * vnoise(x, 0, 2.6, 24))
    sun = 1 - smoothstep((d - lit_depth) / 1.2)
    if not art and 14 <= x <= 48:
        sun *= 1 - smoothstep((y - 3.0) / 1.0)            # the face's sunlit rim ends above the clock's rows
    if sun > 0:
        pink = mix(ramp('co_rock', 4.6 + 1.2 * (crag - 0.5)), ramp('co_alpenglow', 4.0 + 1.4 * (bed - 0.3)), 0.6)
        gold = mix(ramp('co_rock', 6.2 + 1.0 * (crag - 0.5)), mix(ramp('co_alpenglow', 6.4), '#FFD27C', 0.5), 0.6)
        c = mix(c, mix(pink, gold, w), sun)
    return c


def cliff(im, art, w):
    for y in range(N):
        for x in range(N):
            c = stone(art, x, y, w)
            im[y, x] = arr(sky_colour(art, y) if c is None else c)
    # snow on a few ledges: short thick patches, their tops paler, a dark shadow under each
    for x0, x1, row in CLIFF_SNOW[art]:
        for x in range(x0, min(N, x1)):
            if not art and 10 <= x <= 54 and row < 28:
                continue
            u = (x - x0 + 0.5) / (x1 - x0)
            th = 1.6 * math.sin(math.pi * min(1.0, u)) ** 0.6 + 0.4 * (noise(x, int(row), 31) - 0.5)
            for y in range(int(row - th), int(row) + 1):
                if 0 <= y < N and stone(art, x, y, 0) is not None:
                    put(im, x, y, ramp('co_snow', 6.4 + 1.2 * (y == int(row - th))), min(1.0, th + 0.2))
            put(im, x, int(row) + 1, ramp('co_hanging_stone', 1.0), 0.7)


def rim_firs(im, art):
    """A few small snowy firs standing on the back rim against the sky."""
    for x, foot, h in GEO[art]['firs']:
        spire(im, x, foot + 0.4, h, 0.5 + 0.2 * h, int(x * 7), lit=0.6, snow=0.3, haze=0.1, art=art)


def spire(im, cx, foot, height, width, seed, lit=0.5, snow=0.5, haze=0.0, art=True):
    """A narrow spruce widening from its 1 px tip down, its boughs uneven, snow in a few clumps."""
    top = foot - height
    for y in range(int(math.floor(top)), int(foot) + 1):
        t = (y + 0.5 - top) / height
        if t < 0:
            continue
        w = width * (0.1 + 0.9 * t) * (0.75 + 0.5 * noise(y, seed, 51))
        for x in range(int(cx - w - 1), int(cx + w + 2)):
            a = max(0.0, min(1.0, w + 0.5 - abs(x + 0.5 - cx)))
            if y < top + 1:
                a *= (y + 1 - top)
            if a <= 0.05:
                continue
            s = 1.5 + 1.3 * lit * (x + 0.5 < cx) + 0.6 * (noise(x, y, seed) - 0.5) - 0.4 * t
            c = ramp('co_spruce', s)
            if noise(x, y, seed + 3) > 1 - snow and y % 2 == seed % 2:
                c = mix(c, ramp('co_snow', 7.0), 0.6)
            c = mix(c, sky_colour(art, 6), haze)
            put(im, x, y, c, a)


# ---- the frozen falls

# The ice is a list of tongues painted from the back to the front, each a tube that hangs from its own place on an
# uneven lip, bulges, and tapers to a drip or stands on a small frozen foot on the ledge. Each is lit from the open sky
# above and the left (a white edge, a pale blue middle, a turquoise-blue right side); a tongue behind another is a step
# darker, so the overlaps read as depth, and gaps of dark wet rock stay open between the groups.
# Two masses: the larger on the left under the highest lip, the smaller on the right under a lower one.
MASSES = [
    # (first column, last column, v of its lip, longest reach (v), seed, columns that stand on the ledge)
    (6.5, 29.0, 0.00, 1.0, 5, (17.4,)),
    (37.0, 56.5, 0.30, 1.0, 9, (47.6,)),
]
# frozen spray built up on the ledge under each mass, in humps of unlike height: (x, half-width, height in art rows)
MOUNDS = [(11.4, 3.6, 6.0), (17.4, 4.6, 10.0), (23.0, 3.2, 5.0), (26.6, 2.0, 2.6),
          (41.2, 3.2, 5.0), (47.6, 4.2, 8.5), (53.2, 2.6, 3.6)]
ICE_SS = 3


def lip_row(art, mass, x):
    """The row of a mass's lip at column x: uneven, stepped, highest toward the mass's middle."""
    x0, x1, v, reach, sd, _ = mass
    t = max(0.0, min(1.0, (x - x0) / (x1 - x0)))
    row = vrow(art, v) + 0.8 * (1 - math.sin(math.pi * t)) ** 1.5 + 1.6 * (vnoise(x, 0, 2.2, sd) - 0.5)
    return row if art else max(row, 26.4)                 # on the face, clear of the date


def tongues(art):
    """Every tongue of ice in one version, back to front: (x, top row, bottom row, half-width, lean, seed, depth,
    stands)."""
    out = []
    span = vrow(art, 1.0) - vrow(art, 0.0)
    for mass in MASSES:
        x0, x1, v, reach, sd, standing = mass
        rnd = random.Random(sd)
        for depth in (1, 0):                                  # the back row first, then the front
            x = x0 + rnd.uniform(0.0, 1.2) + (0.9 if depth == 0 else 0.0)
            while x < x1:
                t = (x - x0) / (x1 - x0)
                env = math.sin(math.pi * t) ** 0.8               # longer toward the mass's middle
                hw = rnd.uniform(0.7, 1.6) * (0.8 + 0.5 * env)
                ln = span * (1 - v) * reach * (0.14 + 0.78 * (0.5 + 0.5 * env) * rnd.uniform(0.15, 1.0) ** 1.3)
                if depth == 1:
                    ln *= 0.8
                top = lip_row(art, mass, x) + rnd.uniform(-0.2, 0.8)
                out.append((x, top, top + ln, hw, rnd.uniform(-0.5, 0.5), rnd.randint(0, 999), depth, False))
                x += hw * rnd.uniform(1.3, 2.2) + (0.6 if depth == 1 else 0.9)
        for sx in standing:                                   # the columns that stand on the ledge
            top = lip_row(art, mass, sx)
            out.append((sx, top - 0.3, ledge(art, sx) + 0.8, 2.1, 0.3, int(sx * 13), 0, True))
    # the lip's frozen spill: short fat lumps along each lip, in front
    for mass in MASSES:
        x0, x1, v, reach, sd, _ = mass
        rnd = random.Random(sd + 50)
        x = x0 + 0.8
        while x < x1 - 0.5:
            top = lip_row(art, mass, x) - 0.4
            hw = rnd.uniform(1.0, 1.9)
            out.append((x, top, top + rnd.uniform(1.6, 3.2), hw, 0.0, rnd.randint(0, 999), -1, False))
            x += hw * rnd.uniform(1.4, 2.0)
    return out


_ICE = {}


def ice(art):
    """The ice in one version: its colour and coverage at each pixel, and how near each pixel is to ice (for the
    wet rock round it)."""
    if art in _ICE:
        return _ICE[art]
    n = N * ICE_SS
    col = np.zeros((n, n, 3))
    cov = np.zeros((n, n))
    ys, xs = np.mgrid[0:n, 0:n]
    fx, fy = (xs + 0.5) / ICE_SS, (ys + 0.5) / ICE_SS
    keys = np.stack([np.array(rgb(c), float) for c in pk.paint_kit.RAMPS['co_ice']])
    white = np.array(rgb(ramp('co_snow', 9.8)), float)
    for x, top, bot, hw, lean, sd, depth, stands in tongues(art):
        ln = max(1.0, bot - top)
        t = np.clip((fy - top) / ln, 0, 1)
        cx = x + lean * t + 0.4 * np.sin(t * ln / 3.1 + sd)
        w = hw * (1 + 0.25 * np.sin(t * ln / 2.3 + sd * 0.7))                       # bulges
        if stands:
            w = w * (1 - 0.25 * np.sin(np.pi * t) + 0.35 * np.clip((t - 0.85) / 0.15, 0, 1))
        else:
            w = w * np.clip(1 - t ** 1.6, 0, 1) ** 0.6 + 0.35 * (t < 0.97)          # tapering to a drip
        u = (fx - cx) / np.maximum(w, 0.3)
        inside = (np.abs(u) <= 1) & (fy >= top) & (fy <= bot)
        if depth == -1:                                                               # the lip's lumps: rounded below
            inside &= ((fx - x) / hw) ** 2 + ((fy - top) / ln) ** 2 <= 1.0
        s = 7.0 - 2.4 * u - 1.6 * u * u - 1.0 * t + 0.9 * np.sin(u * 3.0 + sd)
        s -= 1.4 * depth
        s = np.clip(s, 2.0, 10.0)
        lo = np.floor(s).astype(int).clip(0, len(keys) - 2)
        fr = (s - lo)[..., None]
        c = keys[lo] * (1 - fr) + keys[lo + 1] * fr
        wt = np.clip((s - 8.4) / 1.6, 0, 0.85)[..., None]
        c = c * (1 - wt) + white * wt
        # a dark seam down the left of a front tongue where it overlaps one behind
        seam = inside & (u < -0.78) & (cov > 0) & (depth >= 0)
        c[seam] = keys[2]
        col[inside] = c[inside]
        cov[inside] = 1
    # the frozen spray on the ledge: humps lit from the left, streaked, joining the columns that reach them
    scale = (vrow(art, 1.0) - vrow(art, 0.0)) / (vrow(True, 1.0) - vrow(True, 0.0))
    foot = np.vectorize(lambda u: ledge(art, u))(fx[0]) + 0.6
    for mx, hw, h in MOUNDS:
        h *= scale
        dx = (fx - mx) / hw
        hh = h * np.clip(1 - np.abs(dx), 0, 1) ** 0.6 * (1 + 0.12 * np.sin(fx * 2.3 + mx))
        inside = (fy >= foot[None, :] - hh) & (fy <= foot[None, :]) & (np.abs(dx) < 1)
        depth = (fy - (foot[None, :] - hh)) / max(1.0, h)
        s = 8.2 - 1.8 * dx - 1.8 * depth + 1.2 * np.sin(fx * 3.1 + fy * 0.7 + mx)
        s = np.clip(s, 2.5, 10.0)
        lo = np.floor(s).astype(int).clip(0, len(keys) - 2)
        fr = (s - lo)[..., None]
        c = keys[lo] * (1 - fr) + keys[lo + 1] * fr
        wt = np.clip((s - 8.4) / 1.6, 0, 0.85)[..., None]
        c = c * (1 - wt) + white * wt
        col[inside] = c[inside]
        cov[inside] = 1
    colour = col.reshape(N, ICE_SS, N, ICE_SS, 3).sum(axis=(1, 3))
    k = cov.reshape(N, ICE_SS, N, ICE_SS).sum(axis=(1, 3))
    colour = colour / np.maximum(k, 1)[..., None]
    cover = np.clip(k / ICE_SS ** 2 * 1.4, 0, 1)
    near = np.zeros((N, N))
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            near = np.maximum(near, np.roll(np.roll(cover, dy, 0), dx, 1) * (1 - 0.25 * max(abs(dx), abs(dy))))
    _ICE[art] = (colour, cover, near)
    return _ICE[art]


def falls(im, art):
    """The frozen falls, the dark wet rock round them, and a line of snow-dusted rock along each lip."""
    colour, cov, near = ice(art)
    for y in range(N):
        for x in range(N):
            if stone(art, x, y, 0) is None:
                continue
            wet = near[y, x]
            if wet > 0:
                dark = mix(ramp('co_hanging_stone', 1.2 + 0.9 * vnoise(x, y, 2.5, 81)),
                           ramp('co_hanging_moss', 1.2 + 1.2 * vnoise(x, y, 2.0, 82)),
                           smoothstep((vnoise(x, y, 3.0, 83) - 0.45) / 0.2))
                put(im, x, y, dark, 0.8 * wet)
    for mass in MASSES:                                  # the lip: an uneven overhang of rock, snow in a few tufts
        x0, x1, v, reach, sd, _ = mass
        for x in range(int(x0), int(x1) + 1):
            y = int(math.floor(lip_row(art, mass, x + 0.5))) - 1
            put(im, x, y, ramp('co_hanging_stone', 1.4 + 0.8 * noise(x, y, 91)), 0.85)
            if vnoise(x, 0, 2.0, sd + 5) > 0.62 and (art or y > 25):
                put(im, x, y - 1, ramp('co_snow', 6.4 + 1.6 * noise(x, y, 92)), 0.8)
    for y in range(N):
        for x in range(N):
            if cov[y, x] > 0:
                put(im, x, y, colour[y, x], cov[y, x])


def thread_x(art, y):
    """The thread's column at row y: nearly straight, stepping a pixel aside where it runs over a ledge of rock."""
    v = (y - vrow(art, 0.0)) / (vrow(art, 1.0) - vrow(art, 0.0))
    return GEO[art]['thread'] + (0.9 if v > 0.28 else 0.0) - (1.1 if v > 0.62 else 0.0) + 0.2 * math.sin(y / 2.7)


THREAD_STEPS = (0.28, 0.62)


def thread_top(art):
    return int(math.floor(vrow(art, 0.04)))


def thread(im, art):
    """The one thread of water still running: a thin pale line from a notch in the lip, stepping aside over two
    ledges of rock with a little white water at each, down past the ice, over the travertine's front, into the lake;
    wet dark rock round it."""
    end = int(lake_top(art, GEO[art]['thread'])) + 1
    for y in range(thread_top(art), end):
        x = thread_x(art, y)
        xi = int(math.floor(x))
        f = x - xi
        put(im, xi - 1, y, ramp('co_hanging_stone', 0.8), 0.5)
        put(im, xi + 2, y, ramp('co_hanging_stone', 0.8), 0.4)
        put(im, xi, y, ramp('co_ice', 6.4), 1.0 - 0.3 * f)
        put(im, xi + 1, y, ramp('co_ice', 4.4), 0.35 + 0.6 * f)
    for v in THREAD_STEPS:                                   # white water where it steps over a ledge
        y = int(vrow(art, v))
        x = int(math.floor(thread_x(art, y + 1)))
        for dx, dy, a in ((0, 0, 0.9), (-1, 0, 0.6), (1, 0, 0.7), (0, 1, 0.5), (1, -1, 0.4)):
            put(im, x + dx, y + dy, ramp('co_snow', 9.0), a)


def thread_sparkle(im, art, p):
    """A slow sparkle running down the thread: bright beads 8 px apart, a pixel a pose; on the face only below
    row 28."""
    end = int(lake_top(art, GEO[art]['thread']))
    for y in range(max(thread_top(art) + 1, 0 if art else 28), end):
        x = int(math.floor(thread_x(art, y)))
        if (y - p) % 8 == 0:
            put(im, x, y, ramp('co_snow', 10.0), 0.8)
            put(im, x + 1, y, ramp('co_ice', 6.4), 0.5)
        elif (y - p) % 8 == 1:
            put(im, x, y, ramp('co_snow', 9.4), 0.4)


# ---- the travertine ledge

def travertine(im, art):
    """The long cream travertine rim across the back of the lake: a rounded top dusted with snow in lumps, a front
    face shading from cream to ochre, pitted, a few short drips of ice off its lip in uneven clusters, and its ends
    running into the banks."""
    th = GEO[art]['thick']
    tx = GEO[art]['thread']
    for x in range(N):
        top = ledge(art, x + 0.5)
        bot = lake_top(art, x + 0.5)
        for y in range(int(math.floor(top)), int(math.ceil(bot)) + 1):
            cov = min(1.0, y + 1 - top) * min(1.0, bot - y + 0.3)
            if cov <= 0:
                continue
            d = max(0.0, min(1.0, (y + 0.5 - top) / (bot - top)))
            s = 6.6 - 4.0 * d ** 1.2 + 0.8 * (vnoise(x, y, 2.0, 101) - 0.5)
            if y + 0.5 - top < 1.0:
                s += 1.2                                                         # its lit, rounded top
            c = ramp('co_hanging_trav', s)
            if d < 0.35 and vnoise(x, 0, 2.6, 102) > 0.5:
                c = mix(c, ramp('co_snow', 8.8), 0.55)                           # snow lumps on its top
            if noise(x, y, 103) > 0.88 and d > 0.35:
                c = mix(c, ramp('co_hanging_trav', 1.6), 0.55)                   # a pit
            if abs(x + 0.5 - tx) < 1.6:
                c = mix(c, ramp('co_hanging_trav', 2.4), 0.5)                    # wet where the thread runs
            put(im, x, y, c, cov)
    for x, ln in ((7, 2), (8, 1), (19, 1), (24, 2), (25, 1), (39, 1), (49, 2), (50, 1), (56, 1)):
        if not art:
            ln = 1
        b = int(lake_top(art, x + 0.5))
        for k in range(ln):
            put(im, x, b + k, ramp('co_ice', 5.4 - 1.4 * k), 0.9 - 0.25 * k)


# ---- the lake

_SHORE = {}


def shore_distance(art):
    """Each lake pixel's distance to the nearest shore or ledge, in pixels (8-neighbour steps, diagonals 1.4)."""
    if art in _SHORE:
        return _SHORE[art]
    inside = np.array([[in_lake(art, x, y) > 0.5 for x in range(N)] for y in range(N)])
    d = np.where(inside, 99.0, 0.0)
    for _ in range(12):
        for dy, dx, w in ((0, 1, 1), (0, -1, 1), (1, 0, 1), (-1, 0, 1), (1, 1, 1.4), (1, -1, 1.4), (-1, 1, 1.4),
                          (-1, -1, 1.4)):
            d = np.minimum(d, np.roll(np.roll(d, dy, 0), dx, 1) + w)
        d = np.where(inside, d, 0.0)
    _SHORE[art] = d
    return d


def lake_depth(art, x, y):
    """0 (shallow, bright) .. 1 (deep) at a lake pixel: shallow along every shore, deepening toward the middle and
    toward the pool under the falls' foot."""
    dist = shore_distance(art)[y, x]
    fx, fy = GEO[art]['thread'] + 0.5, lake_top(art, GEO[art]['thread'])
    pool = math.exp(-((x + 0.5 - fx) / 9.0) ** 2 - ((y + 0.5 - fy - 4.0) / 5.0) ** 2)
    d = smoothstep(dist / 7.0) * (0.75 + 0.25 * vnoise(x, y, 6.0, 121)) + 0.35 * pool * smoothstep(dist / 2.0)
    return min(1.0, d)


def skin(art, x, y):
    """How much thin ice skins the lake here, 0..1: hugging parts of the shore unevenly, wide in some stretches and
    missing in others, with a ragged edge; none in the open water by the falls' foot, some beside the dipper's rock."""
    dist = shore_distance(art)[y, x]
    if dist <= 0:
        return 0.0
    reach = 4.2 * smoothstep((vnoise(x * 0.7, y * 0.7, 6.0, 133) - 0.4) / 0.25)
    rx, ry = GEO[art]['rock']
    reach = max(reach, 3.5 * smoothstep((x - rx - 1.0) / 2.0) * smoothstep((y + 4 - ry) / 3.0))
    reach *= smoothstep((abs(x + 0.5 - GEO[art]['thread'] - 0.5) - 6.0) / 4.0) if y < ry - 3 else 1.0
    reach *= smoothstep((y + 0.5 - lake_top(art, x + 0.5) - 1.5) / 2.5)       # little along the ledge
    reach += 1.4 * (vnoise(x * 1.3, y * 1.3, 1.6, 131) - 0.5)
    return smoothstep((reach - dist) / 0.7 + 0.5)


def lake(im, art, store):
    """The lake: turquoise, bright and shallow along the ledge and the shores, deeper in the middle; a shadow and a
    pale line under the ledge; the fallen log on its floor seen through the water; thin snowy ice at its edges with
    crisp cracks and a broken rim. Stores the open water's mask for the ripples."""
    water = np.zeros((N, N))
    (lx0, ly0), (lx1, ly1) = GEO[art]['log']
    vx, vy = lx1 - lx0, ly1 - ly0
    ln = math.hypot(vx, vy)
    for x in range(N):
        t0 = lake_top(art, x + 0.5)
        for y in range(N):
            cov = in_lake(art, x, y)
            if cov <= 0:
                continue
            dep = lake_depth(art, x, y)
            c = ramp('co_hanging_water', 7.6 - 3.2 * dep + 0.25 * (vnoise(x, y * 2, 5.0, 141) - 0.5))
            r = y + 0.5 - t0
            if r < 1.0:
                c = mix(c, ramp('co_hanging_water', 2.6), 0.6)                  # the ledge's shadow on the water
            elif r < 2.0:
                c = mix(c, ramp('co_hanging_water', 7.6), 0.4)                  # the pale line below it
            al = ((x + 0.5 - lx0) * vx + (y + 0.5 - ly0) * vy) / ln
            ac = (-(x + 0.5 - lx0) * vy + (y + 0.5 - ly0) * vx) / ln
            if -0.5 <= al <= ln + 0.5:
                half = 1.15 - 0.35 * al / ln
                a = smoothstep((half - abs(ac)) / 0.6 + 0.5) * smoothstep((al + 0.5) / 1.5)
                if a > 0:
                    wood = mix('#5E4230', '#B49062', smoothstep(-ac / half + 0.3))
                    c = mix(c, mix(wood, ramp('co_hanging_water', 3.4), 0.42), 0.85 * a)
            bx, by = lx0 + 0.6 * vx, ly0 + 0.6 * vy                           # a stub of a branch off the log
            if abs((x + 0.5) - (bx + 0.6 * (by - (y + 0.5)))) < 0.6 and by - 3.0 < y + 0.5 < by - 0.5:
                c = mix(c, mix('#7A5A38', ramp('co_hanging_water', 3.4), 0.5), 0.7)
            sk = skin(art, x, y)
            if sk > 0:
                ice = mix(c, ramp('co_ice', 7.6 + 0.8 * (vnoise(x * 0.6, y * 2, 2.5, 151) - 0.5)), 0.62)
                streak = smoothstep((vnoise(x * 0.4, y * 2.2, 2.0, 152) - 0.48) / 0.1)
                ice = mix(ice, ramp('co_snow', 9.2), 0.85 * streak)              # opaque snow in streaks
                c = mix(c, ice, sk)
            put(im, x, y, c, cov)
            water[y, x] = cov * (1 - sk)
    # crisp 1 px cracks that wander across the wider skins
    rnd = random.Random(7)
    sk = np.array([[skin(art, x, y) for x in range(N)] for y in range(N)])
    seeds = [(x, y) for y in range(N) for x in range(N) if sk[y, x] > 0.95 and in_lake(art, x, y) > 0.9]
    for _ in range(5 if seeds else 0):
        x, y = rnd.choice(seeds)
        dx = rnd.choice((-1, 1))
        for k in range(rnd.randint(4, 7)):
            xi, yi = int(x), int(round(y))
            if not (0 <= xi < N and 0 <= yi < N) or sk[yi, xi] < 0.9:
                break
            put(im, xi, yi, ramp('co_ice', 2.4), 0.8)
            x += dx
            y += rnd.choice((-0.6, 0, 0, 0.5))
    # a pale broken edge where each skin gives way to open water
    for y in range(N):
        for x in range(N):
            if 0.15 < skin(art, x, y) < 0.85 and water[y, x] > 0 and noise(x, y, 161) > 0.35:
                put(im, x, y, ramp('co_ice', 5.8), 0.65)
    store['water'] = water


def foot_splash(im, art):
    """The open water and a little splash at the thread's foot."""
    fx = thread_x(art, lake_top(art, GEO[art]['thread']))
    fy = lake_top(art, GEO[art]['thread']) + 0.6
    for dx, dy, c, a in ((0, 0, ramp('co_snow', 9.6), 0.9), (1, 0, ramp('co_ice', 5.6), 0.7),
                         (-1, 0, ramp('co_ice', 5.2), 0.55), (0, 1, ramp('co_hanging_water', 7.4), 0.7),
                         (2, 1, ramp('co_hanging_water', 7.0), 0.4), (-2, 1, ramp('co_hanging_water', 7.0), 0.35)):
        put(im, int(fx) + dx, int(fy) + dy, c, a)


def ripples(im, art, p, store):
    """Rings spreading slowly from the thread's foot across the open water: flat ellipses, a new one every eight
    poses, each a little brighter than the water and fading as it widens."""
    water = store['water']
    fx = thread_x(art, lake_top(art, GEO[art]['thread'])) + 0.5
    fy = lake_top(art, GEO[art]['thread']) + 1.0
    for ring in range(2):
        r = ((p % 8) + 8 * ring) * 0.55 + 1.6
        fade = 1 - smoothstep((r - 2) / 7.5)
        if fade <= 0:
            continue
        for y in range(int(fy), min(N, int(fy + r * 0.45) + 2)):
            for x in range(int(fx - r * 3 - 2), int(fx + r * 3 + 3)):
                if not 0 <= x < N or water[y, x] < 0.5:
                    continue
                d = math.hypot((x + 0.5 - fx) / 3.0, (y + 0.5 - fy) / 0.45)
                a = smoothstep((0.7 - abs(d - r)) / 0.5) * fade * 0.55
                if a > 0.04:
                    put(im, x, y, ramp('co_hanging_water', 7.8), a)


# ---- the banks and the side spruce

def near_bank(im, art):
    """The banks round the lake: deep snow in rounded drifts, blue in the hollows, warmer on their tops, with a few
    dark rocks; and the dipper's dark rock at the edge of the open water."""
    for x in range(N):
        t0 = lake_top(art, x + 0.5)
        for y in range(int(t0), N):
            lk = in_lake(art, x, y)
            if lk >= 1:
                continue
            below = y + 0.5 > shore(art, x + 0.5)
            d = (y + 0.5 - shore(art, x + 0.5)) if below else 3.0
            c = ramp('co_snow', 5.9 + 1.0 * smoothstep(d / 2.5) + 0.7 * (vnoise(x, y, 4, 171) - 0.5))
            drift = math.sin(x / 5.0 + 0.5 * math.sin(x / 2.3)) * 0.5 + 0.5
            c = mix(c, ramp('co_snow', 5.0), 0.45 * smoothstep((vnoise(x * 0.4, y, 5.0, 172) - 0.5) / 0.35) *
                    smoothstep((d - 1.5) / 2))
            c = mix(c, sun_snow(0.55), 0.25 * drift * smoothstep((d - 2) / 3))
            if below and d < 1.0:
                c = mix(c, ramp('co_snow', 4.4), 0.5)                           # the bank's shaded lip
            put(im, x, y, c, 1 - lk)
    for rx, w, h, dy in ((9.0, 3.6, 3.8, 2.4), (20.4, 3.0, 3.2, 1.4), (40.0, 2.2, 2.4, 2.2), (57.0, 3.2, 3.4, 1.6)):
        boulder(im, rx, shore(art, rx) + dy, w, h)
    dipper_rock(im, art)


def boulder(im, cx, foot, w, h):
    """A rounded dark boulder in the snow, lit on its left, a cushion of snow on its top lying over to the right."""
    for y in range(int(foot - h) - 1, int(foot) + 2):
        for x in range(int(cx - w) - 1, int(cx + w) + 2):
            dx, dy = (x + 0.5 - cx) / w, (y + 0.5 - foot) / h
            r = dx * dx + dy * dy
            if r > 1.0 or dy > 0.1:
                continue
            c = ramp('co_hanging_stone', 2.6 - 1.4 * dx - 0.6 * (1 + dy))
            if dy < -0.72 + 0.2 * dx + 0.1 * math.sin(x * 1.7):
                c = ramp('co_snow', 7.6 - 1.4 * max(0.0, dx) + 0.5 * (dy < -0.8))
            put(im, x, y, c, min(1.0, (1.0 - r) * 4))
    for x in range(int(cx - w), int(cx + w) + 1):                      # its blue shadow on the snow to the right
        put(im, x + 2, int(foot) + 1, ramp('co_snow', 5.2), 0.45)


def dipper_rock(im, art):
    """A low, dark, rounded rock standing out of the water at the edge of the ice skin, a little snow on its back
    right."""
    cx, top = GEO[art]['rock']
    rows = ['..rRRss.',
            '.rRRRRss',
            'rRRRRRRr',
            '.wwwwww.']
    legend = {'s': ramp('co_snow', 7.4), 'R': ramp('co_hanging_stone', 1.6), 'r': ramp('co_hanging_stone', 0.9),
              'w': ramp('co_hanging_water', 3.6)}
    x0, y0 = int(cx) - 4, int(top)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in legend:
                c = legend[ch]
                if ch == 'R' and i < 4 and j == 1:
                    c = ramp('co_hanging_stone', 2.8)
                put(im, x0 + i, y0 + j, c, 0.55 if ch == 'w' else 1.0)


def near_spruce(im, cx, foot, top, seed, reach, sun=1.0, clip=None):
    """A narrow snow-laden spruce at the panel's edge, in the Maroon Bells way but in fewer, larger shapes: tiers
    well apart, each reaching far to one side and only a little to the other, sides alternating; a thick cushion of
    snow on each bough, its top row brighter, sagging toward its tip; two rows of dark needles under it; the dark
    trunk and the rock behind showing in the gaps between tiers."""
    rnd = random.Random(seed)
    height = foot - top

    def ok(x, y):
        return 0 <= x < N and 0 <= y < N and (clip is None or clip(x, y))
    for y in range(int(top), N):                                       # the trunk
        if ok(int(cx), y):
            put(im, int(cx), y, ramp('co_spruce', 0.7), 1.0)
    tiers = []
    side = -1 if seed % 2 else 1
    y = top + 1.5
    while y < N + 2:
        t = min(1.0, (y - top) / height)
        w = 1.2 + reach * min(1.0, 2.2 * t) ** 0.8
        main, other = w * rnd.uniform(0.85, 1.05), w * rnd.uniform(0.2, 0.35)
        tiers.append((y, main, other) if side < 0 else (y, other, main))
        side = -side
        y += rnd.uniform(5.2, 6.4)
    for i, (ty, wl, wr) in enumerate(tiers):
        for x in range(math.floor(cx - wl - 1), math.ceil(cx + wr) + 2):
            u = (x + 0.5 - cx) / (wl if x + 0.5 < cx else wr)
            if abs(u) >= 1.0:
                continue
            au = abs(u)
            low = ty + 1.6 * au ** 1.8                                   # the bough sags toward its tip
            depth = 1.3 * (1 - au ** 3) ** 0.5 + 0.5                      # the snow cushion's thickness
            stop = low - depth
            hang = 3.6 * (1 - au) ** 0.7 + 1.0 + 0.8 * (noise(x, i, seed + 7) > 0.6)
            for yy in range(round(low) + 1, round(low + hang) + 1):        # the boughs' needles hanging under it
                if ok(x, yy):
                    put(im, x, yy, ramp('co_spruce', 1.0 + 0.9 * (yy == round(low) + 1) + 0.5 * sun * (u < 0)))
            for yy in range(round(stop), round(low) + 1):
                if not ok(x, yy):
                    continue
                k = yy - round(stop)
                lit = sun * smoothstep((-u + 0.6) / 1.2)
                c = ramp('co_snow', (8.2 if k == 0 else 6.6 - 0.6 * min(k, 2)) - 0.6 * au)
                c = mix(c, ramp('co_snow', 9.0 if k == 0 else 7.6), 0.5 * lit)
                put(im, x, yy, c, 1.0)
    tx = int(round(cx))
    for dx, dy, a in ((0, -2, 0.8), (0, -1, 1.0), (1, -1, 0.5)):                  # a small bowed tip of snow
        if ok(tx + dx, int(top) + dy):
            put(im, tx + dx, int(top) + dy, ramp('co_snow', 7.8), a)


def side_clip(art):
    if art:
        return None
    return lambda x, y: y >= 28 or x <= 9 or x >= 55


def side_spruce(im, art):
    (lx, lt), (rx, rt) = GEO[art]['spruce']
    clip = side_clip(art)
    near_spruce(im, lx, 63, lt, 301, 5.0, sun=0.5, clip=clip)
    near_spruce(im, rx, 63, rt, 306, 4.6, sun=0.3, clip=clip)


# ---- the dipper

DIPPER = {
    # standing, facing right: head up-forward, back and the short cocked tail down-back
    'sit': ['....hh.',
            '...hhhb',
            'tSSSsh.',
            '.SSSss.',
            '..SSs..',
            '...l...'],
    # bobbed: knees bent, the whole bird a row lower
    'bob': ['.......',
            '....hh.',
            '...hhhb',
            'tSSSsh.',
            '.SSSss.',
            '..SSs..'],
    # leaning forward, about to dive
    'lean': ['........',
             'tS......',
             '.SSShh..',
             '..SSshhb',
             '...l....',
             '........'],
    # hopping up: wings a little open, legs tucked
    'hop': ['....hh.',
            '.s.hhhb',
            'tSSSsh.',
            '.SSSs..'],
    # swimming low in the water: head and back
    'swim': ['...hh.',
             'tSSshb'],
}
# steps of co_hanging_dipper: back, shoulder, head, bill, legs, tail
DIPPER_LEGEND = {'S': 3.0, 's': 4.4, 'h': 3.8, 'b': 5.4, 'l': 6.0, 't': 2.4}


def dipper_rows(name, facing):
    rows = DIPPER[name]
    return [r[::-1] for r in rows] if facing < 0 else rows


def dipper_state(art, p):
    """(sprite or None, facing, x, y of its top-left, under-water shape or None, ring (x, y, age) or None) at pose
    p: on its rock facing left (toward the falls), three bobs, a lean and the dive, under the water, surfacing
    nearby, swimming back and hopping up."""
    cx, top = GEO[art]['rock']
    rx, ry = int(cx) - 4, int(top) - 6            # the sitting sprite's top-left, feet on the rock
    dive = (rx - 6, int(top) + 1)                 # where it goes in
    up = (rx - 9, int(top) - 1)                   # where it comes up (the swimming sprite's top-left)
    sit = ('sit', -1, rx, ry)
    bob = ('bob', -1, rx, ry)
    seq = [sit] * 4 + [bob, bob, sit, sit] * 3 + [('lean', -1, rx - 1, ry)]
    out = [(s, None, None) for s in seq]
    out.append((None, None, (dive[0], dive[1], 0)))                              # 17: in, the splash
    out.append((None, (dive[0] - 2, dive[1] + 1), (dive[0], dive[1], 1)))       # 18-20: under the water
    out.append((None, (dive[0] - 4, dive[1] + 1), (dive[0], dive[1], 2)))
    out.append((None, (dive[0] - 5, dive[1]), (dive[0], dive[1], 3)))
    out.append((('swim', 1, up[0], up[1]), None, (up[0] + 3, up[1] + 2, 0)))     # 21: up, a small ring
    out.append((('swim', 1, up[0] + 2, up[1]), None, (up[0] + 3, up[1] + 2, 1)))
    out.append((('swim', 1, up[0] + 4, up[1]), None, (up[0] + 3, up[1] + 2, 2)))
    out.append((('hop', 1, rx - 2, ry - 1), None, None))                         # 24: the hop up
    out += [((('sit', 1, rx, ry)), None, None)] * 2
    out += [(sit, None, None)] * (BEATS - len(out))
    assert len(out) == BEATS, len(out)
    return out[p]


def dipper(im, art, p, store):
    sprite, under, ring = dipper_state(art, p)
    water = store['water']
    if ring is not None:
        x0, y0, age = ring
        r = 1.2 + 1.3 * age
        for y in range(y0 - 2, y0 + 3):
            for x in range(int(x0 - r * 2.6 - 2), int(x0 + r * 2.6 + 3)):
                if not (0 <= x < N and 0 <= y < N) or water[y, x] < 0.5:
                    continue
                d = math.hypot((x + 0.5 - x0) / 2.6, (y + 0.5 - y0) / 0.9)
                a = smoothstep((0.65 - abs(d - r)) / 0.45) * (1 - age / 4.5) * 0.8
                if a > 0.05:
                    put(im, x, y, ramp('co_hanging_water', 8.0), a)
        if age == 0 and sprite is None:                                       # the splash as it goes in
            for dx, dy, c, a in ((0, -1, ramp('co_snow', 9.4), 0.9), (1, -2, ramp('co_snow', 8.6), 0.7),
                                 (-1, -1, ramp('co_ice', 5.6), 0.7), (0, 0, ramp('co_hanging_water', 8.2), 0.8)):
                put(im, x0 + dx, y0 + dy, c, a)
    if under is not None:                                                     # a dim shape under the water
        ux, uy = under
        for dx, dy in ((0, 0), (1, 0), (2, 0), (3, 0), (1, -1), (2, -1)):
            put(im, ux + dx, uy + dy, ramp('co_hanging_water', 2.4), 0.45)
    if sprite is not None:
        name, facing, x0, y0 = sprite
        for j, row in enumerate(dipper_rows(name, facing)):
            for i, ch in enumerate(row):
                if ch in DIPPER_LEGEND:
                    c = ramp('co_hanging_dipper', DIPPER_LEGEND[ch])
                    if ch == 'h':
                        c = mix(c, '#6E5A50', 0.35)                          # a browner head
                    if ch == 'l':
                        c = '#B89A96'
                    put(im, x0 + i, y0 + j, c)
        if name == 'swim':                                                    # its wake line along the water
            for i in range(-1, 7):
                put(im, x0 + i, y0 + 2, ramp('co_hanging_water', 7.6), 0.5)


# ---- snowflakes

FLAKES = [(6.0, 0.0, 3), (18.0, 11.0, 7), (36.0, 21.0, 4), (50.0, 5.0, 9), (58.0, 15.0, 2), (27.0, 27.0, 6)]


def flakes(im, art, p):
    """A few flakes drifting down a pixel a pose, swaying a little: soft blobs blended up and down only, fading in
    at the top of their fall and out at its foot."""
    for fx, phase, sd in FLAKES:
        q = (p + phase) % BEATS
        y = (8.0 if art else 30.0) + q * (1.0 if art else 0.8)
        x = int(fx + (1 if (q // 8 + sd) % 2 else 0))
        a = smoothstep(q / 3) * (1 - smoothstep((q - 27) / 4)) * 0.55
        if a <= 0:
            continue
        y0 = int(math.floor(y))
        f = y - y0
        for yy, w in ((y0, 1 - f), (y0 + 1, 1.0), (y0 + 2, f)):
            if not 0 <= yy < N:
                continue
            k = a * w * (1 - CALM[yy, x] if not art else 1)
            if k > 0.05:
                put(im, x, yy, ramp('co_snow', 9.4), round(k * 8) / 8)


# ---- one pose

_BACK = {}


def backdrop(art):
    """The still picture in the first light and in the warm light, the front layer (bank, rock, spruce) and its
    mask, and the lake's store."""
    if art in _BACK:
        return _BACK[art]
    store = {}
    lights = []
    for w in (0.0, 1.0):
        im = np.zeros((N, N, 3))
        cliff(im, art, w)
        rim_firs(im, art)
        falls(im, art)
        thread(im, art)
        travertine(im, art)
        lake(im, art, store)
        foot_splash(im, art)
        lights.append(im)
    lo, hi = np.zeros((N, N, 3)), np.full((N, N, 3), 255.0)
    for im in (lo, hi):
        near_bank(im, art)
        side_spruce(im, art)
    mask = np.clip(1 - (hi - lo).mean(axis=2) / 255.0, 0, 1)
    front = lo / np.maximum(mask, 1e-6)[..., None]
    _BACK[art] = (lights, front, mask, store)
    return _BACK[art]


def frame_at(p, art):
    (first, warm), front, mask, store = backdrop(art)
    g = glow(p)
    amt = np.full((N, N), g) if art else g * (1 - CALM)
    im = first + (warm - first) * amt[..., None]
    thread_sparkle(im, art, p)
    ripples(im, art, p, store)
    im_dip = im
    dipper_under = dipper_state(art, p)[0] is None or dipper_state(art, p)[0][0] == 'swim'
    if dipper_under:
        dipper(im_dip, art, p, store)
    im = im + (front - im) * mask[..., None]
    if not dipper_under:
        dipper(im, art, p, store)
    flakes(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'lake')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 28, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'canyon blue': sky_stops(False)[:4]}, keep=keep)
    pk.finish(problems, code)
