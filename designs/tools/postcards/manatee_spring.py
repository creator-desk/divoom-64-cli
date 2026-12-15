"""manatee-spring: Manatee Spring, the first design of the Florida series.

The picture. A clear March morning at a Florida spring, seen from a little above the water so that we look down into
it. Under a clear morning-blue sky a low far bank of bald cypress and cabbage palms closes the spring, its rounded
crowns lit from the left, a pale line of sand at its foot and its greens mirrored softly in the far water. The water
is crystal clear: pale aqua over white sand in the shallows, turquoise in the run, deepening to sapphire in the boil,
the round blue hollow where the spring wells up out of a limestone lip. Over the sand floor the sun's light ripples
in a soft bright net (caustics). Four grey-brown manatees rest and drift at different depths, seen side-on from a
little above: a broad rounded back, a small low head with a blunt muzzle, a flipper hanging under the chest (the
far one hidden by the body: two hanging nubs read as legs) and a flat round paddle tail held level. Each casts a
soft shadow on the sand below it, farther from it the higher it floats: one by the boil, deep and blue; one resting
in the run; a mother and her calf in the near shallows.
Banks of eelgrass stream along the run's edges. On the left a bank of cypress and saw palmetto overhangs the water,
its shade dappled with sun, and a fallen cypress log reaches from it out into the spring. A great blue heron stands
on the log. No people, no signs, no lettering.

Something alive. The manatee in the run rises slowly to breathe: it loses the water's blue and sharpens as it comes
up, its shadow falling away behind it on the sand, until it lifts its head and its muzzle breaks the surface in one
flat ring of ripple; then it sinks back to where it rested. The caustic net shimmers and drifts slowly over the sand,
the eelgrass sways, the manatee by the boil, the mother and her calf drift a pixel and back, a little group of
mullet darts across the shallows and back, and the heron stretches its neck up and settles again.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the manatees at rest, the heron settled. The mullet dart
out (MULLET_OUT) and the manatee rises (RISE), breathes (BREATH, its ring spreading) and sinks (SINK); the mullet come
back (MULLET_BACK) and the heron stretches (HERON). Then everything is as in frame 0. The manatees, the mullet and the
heron are fixed hand-drawn shapes, never rotated, and nothing in them is a dark dot that could read as an eye.

The Florida series' shared look, for the designs that follow. Light: bright aqua water, white sand and pink sunsets,
a clear morning-blue or a pink-and-coral dusk sky; never grey storms. Clock and date: a warm white clock and a
coral-pink date (TEXT) on the still sky, no box. They read at 4.5:1 or better wherever the sky behind them (rows
4-25) stays at or below step 3.2 of fl_sky in the morning or of fl_sunset at dusk (this face: 7.0:1 and 4.8:1 on
its morning sky; 8.1:1 and 5.6:1 on SKY_DUSK, the dusk sky the series' later designs can start from). Frame-0 luma
about 95-115. The ramps (11 steps each, shadow .. full light, make_ramp()):

    fl_sky      the clear morning sky: deep azure overhead, a strong clear blue, paling to a soft aqua-white low down
    fl_aqua     spring and sea water: sapphire in the deeps, blue, turquoise, pale aqua over sand
    fl_sand     sand and shell: warm buff in shade, cream, white in the sun
    fl_cypress  bald cypress and other broadleaf greens: deep blue-green shade, fresh green, a sunlit yellow-green
    fl_palm     cabbage palm and saw palmetto: a dark shaded green to a silvery lit green
    fl_sunset   dusk: deep violet, magenta-rose, pink, coral, gold, a pale warm cream
    fl_bark     cypress bark and driftwood: dark wet brown, grey-brown, a silvered pale grey
    fl_eelgrass underwater grasses seen through clear water: deep sea-green to a bright yellow-green
    water(d)    the colour clear spring water lends what lies d deep (0 surface .. 1 the boil), and how much

This picture adds fl_manatee (their grey-browns) and fl_heron (the heron's blue-greys).

The face. The clock and the date sit on the still morning-blue sky; the far bank's crowns stay below row 26 between
the side columns, and everything that moves lies in the water below row 29 or on the left bank. The art version
raises the far bank, so the spring fills most of the panel.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep  # noqa: E402

SLUG = 'manatee-spring'
FRAMES, SPEED = 48, 200
META = {"title": "Manatee Spring", "category": "nature",
        "description": "Manatees rest in a clear blue Florida spring over white sand rippling with light, one rising "
                       "to breathe, while a great blue heron stands on a fallen log. #florida #manatee #pixelart"}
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
    # the manatees: a warm grey-brown hide, from the shaded flank to the wet lit back
    'fl_manatee': pk.make_ramp(['#2C2C30', '#46423F', '#5E5852', '#78706A', '#948A80', '#B0A89C', '#CEC8BC']),
    # the great blue heron: slate-blue wings, blue-grey back, pale grey neck, white face
    'fl_heron': pk.make_ramp(['#1C2236', '#2E3A56', '#4A5874', '#6E7C94', '#98A4B6', '#C8D0DA', '#F6F6F2']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


# ---- the series' skies and its water


def sky_stops(art):
    """Top to bottom: deep azure overhead, a strong clear blue behind the clock and date, paling low behind the far
    bank. The art version, with less sky, pales sooner."""
    if art:
        return [(0, ramp('fl_sky', 2.2)), (5, ramp('fl_sky', 3.2)), (10, ramp('fl_sky', 4.6)),
                (16, ramp('fl_sky', 6.4)), (63, ramp('fl_sky', 6.4))]
    return [(0, ramp('fl_sky', 1.6)), (8, ramp('fl_sky', 2.0)), (16, ramp('fl_sky', 2.5)), (25, ramp('fl_sky', 2.9)),
            (28, ramp('fl_sky', 4.6)), (31, ramp('fl_sky', 6.4)), (63, ramp('fl_sky', 6.4))]


# a pink dusk sky for the series' later designs, behind the text: its rows 4-25 are what the pair must read on
SKY_DUSK = [(0, ramp('fl_sunset', 0.8)), (12, ramp('fl_sunset', 1.6)), (25, ramp('fl_sunset', 2.6)),
            (40, ramp('fl_sunset', 5.5)), (63, ramp('fl_sunset', 6.5))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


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


# ---- the layout of each version

# wl: the far waterline's row; bank: the left bank's edge (x at the waterline, x at the bottom); boil: centre and
# half-sizes; log: the fallen log from the bank (x, row) out to its tip in the water
LAY = {
    True: dict(wl=17, bank=(14.0, 56.0), boil=(45.0, 26.5, 9.0, 4.0), log=((4.0, 37.0), (25.0, 45.0))),
    False: dict(wl=29, bank=(12.0, 60.0), boil=(45.0, 35.5, 8.0, 3.0), log=((3.0, 45.0), (22.0, 52.0))),
}


def vdepth(art, y):
    L = LAY[art]
    return np.clip((np.asarray(y, float) - L['wl']) / (63 - L['wl']), 0, 1)


def bank_x(art, y):
    """The left bank's edge at row y: it recedes from the near left corner toward the far bank."""
    L = LAY[art]
    x0, end = L['bank']
    u = min(1.2, max(0.0, (y - L['wl']) / (end - L['wl'])))
    return x0 * (1 - u ** 1.4) + 0.8 * (float(vn(0, y, 3.0, 7)) - 0.5)


def boil_r(art):
    bx, by, rx, ry = LAY[art]['boil']
    return np.hypot((XX + 0.5 - bx) / rx, (YY + 0.5 - by) / ry)


def depth_map(art):
    """How deep the floor lies under each pixel of water, 0..1: a sandy run about 0.3 deep, shallower toward the
    near shallows and the banks, the boil's hollow welling down to 1."""
    v = vdepth(art, YY)
    edge = np.array([[bank_x(art, y)] * N for y in range(N)])
    d = 0.42 - 0.14 * v
    d -= 0.16 * (1 - sstep((XX - edge) / 9.0))                   # the left bank's shelf
    d -= 0.10 * sstep((XX - 50) / 12.0)                          # the right edge's eelgrass shallows
    r = boil_r(art)
    d += 0.70 * (1 - sstep((r - 0.25) / 0.8))
    d += 0.06 * (vn(XX, YY * 2, 7.0, 3) - 0.5)
    return np.clip(d, 0.08, 1.0)


# ---- caustics: the sun's net of light on the sand, drifting

# (direction, which way it travels round the loop, phase, wavelength)
WAVES = [((0.83, 0.31), 1, 0.0, 5.2), ((-0.42, 0.81), -1, 1.7, 6.4), ((0.21, -0.88), 1, 3.1, 7.6)]


def caustic(art, p):
    """The caustic net at pose p, 0..1: bright where three slow interfering ripples cancel, so the light gathers in
    thin wandering lines round soft cells. Each ripple travels one wavelength a loop, so the net drifts and closes."""
    v = vdepth(art, YY)
    sq = 0.75 + 0.6 * v                       # nearer, the net's cells look larger
    X = XX / sq
    Y = (YY - LAY[art]['wl']) / sq * 1.6
    wx = 3.2 * (vn(X, Y, 5.0, 11) - 0.5)
    wy = 3.2 * (vn(X, Y, 5.0, 12) - 0.5)
    total = 0.0
    for (ux, uy), dirn, ph, wave in WAVES:
        k = 2 * math.pi / wave
        total = total + np.sin(k * (ux * (X + wx) + uy * (Y + wy)) + ph + dirn * 2 * math.pi * p / BEATS)
    lines = np.exp(-(total / 0.6) ** 2)
    return np.round(lines * 4) / 4


# ---- the manatees: fixed hand-drawn shapes, mirrored for direction, never rotated, placed by whole pixels

# seen side-on from a little above, facing right: the broad rounded back (L, with the light along its top H), the
# shaded flank and belly (O, o at the edge), a flat round paddle tail held level (T, t at its edge) on a short stock
# (s), a small low head with a blunt muzzle (m), and a flipper hanging under the chest (f). No eye.
MANATEE_SPRITES = {
    'adult': ['......oOOo...',
              '...ooOLHHLOo.',
              '.oOOLLLLLLLOo',
              'TTsOLLLLLLLOLm',
              'tTToOOOLLOOOLm',
              '....ooOOOfOo..',
              '.........f....'],
    # the same manatee with its head lifted, its muzzle at the surface to breathe
    'breathe': ['......oOOo..o.',
                '...ooOLHHLOoLm',
                '.oOOLLLLLLLOLm',
                'TTsOLLLLLLLOo.',
                'tTToOOOLLOOO..',
                '....ooOOOfo...',
                '.........f....'],
    'small': ['......oOOOo..',
              '...oOLHHHLOo.',
              'TTsOLLLLLLLOm',
              'tTtoOOLLLOOLm',
              '....ooOOOfo..',
              '.........f...'],
    'calf': ['...oOOo...',
             '.oOLHHLOo.',
             'TsOLLLLLOm',
             'tt.oOOfOm.',
             '......f...'],
}
# each letter: (how lit, 0 shaded flank .. 1 the light on the back; coverage)
MANATEE_LEGEND = {'t': (0.30, 0.9), 'T': (0.42, 1.0), 's': (0.38, 1.0), 'o': (0.18, 0.6), 'O': (0.28, 1.0),
                  'L': (0.55, 1.0), 'H': (0.78, 1.0), 'm': (0.48, 1.0), 'f': (0.22, 0.9)}


def manatee_grid(m, sprite=None):
    """A manatee's sprite as (coverage, lit) arrays, mirrored when it faces left."""
    rows = MANATEE_SPRITES[sprite or m[1]]
    w = max(len(r) for r in rows)
    a = np.zeros((len(rows), w))
    sh = np.zeros((len(rows), w))
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in MANATEE_LEGEND:
                sh[j, i], a[j, i] = MANATEE_LEGEND[ch]
    if m[2] < 0:
        a, sh = a[:, ::-1], sh[:, ::-1]
    return a, sh


# (name, sprite, facing, rest centre (x, y) by version, depth at rest, the hide's tone)
MANATEES = [
    ('boil', 'small', -1, {True: (43, 31), False: (42, 38)}, 0.58, 0.0),
    ('riser', 'adult', 1, {True: (32, 40), False: (31, 45)}, 0.36, 0.3),
    ('mother', 'adult', -1, {True: (47, 51), False: (48, 53)}, 0.24, 0.6),
    ('calf', 'calf', -1, {True: (37, 55), False: (37, 58)}, 0.20, 1.0),
]
_SHAPES = {}


def shape(m, sprite=None):
    key = (m[0], sprite or m[1])
    if key not in _SHAPES:
        _SHAPES[key] = manatee_grid(m, sprite)
    return _SHAPES[key]


def manatee_colour(lit, tone, d):
    """A manatee pixel's colour at depth d: the grey-brown hide, lit on the back, bluer and dimmer the deeper."""
    c = ramp('fl_manatee', 1.4 + 3.8 * lit + 0.4 * tone)
    wc, _ = water(d)
    return mix(c, wc, min(0.62, 0.06 + 0.85 * d))


# ---- the story, by pose (32 a loop)

RISE, BREATH, SINK = (6, 12), (12, 17), (17, 23)    # the riser comes up, breathes, and sinks back
MULLET_OUT, MULLET_BACK = (2, 6), (20, 24)
HERON = (25, 29)                                    # the heron stretches its neck and settles


def manatee_state(m, art, p):
    """(x, y, depth, sprite) of a manatee at pose p: x, y the centre of its sprite."""
    name = m[0]
    x, y = m[3][art]
    d = m[4]
    sprite = m[1]
    if name == 'riser':
        t = 0.0
        if RISE[0] <= p < RISE[1]:
            t = (p - RISE[0] + 1) / (RISE[1] - RISE[0])
        elif BREATH[0] <= p < BREATH[1]:
            t = 1.0
        elif SINK[0] <= p < SINK[1]:
            t = 1 - (p - SINK[0] + 1) / (SINK[1] - SINK[0])
        t = smoothstep(t)
        d = d + (0.02 - d) * t
        x, y = x + round(2 * t), y - round(1 * t)
        if BREATH[0] <= p < BREATH[1]:
            sprite = 'breathe'

    elif name == 'boil' and 8 <= p < 26:
        x -= 1
    elif name == 'mother' and 12 <= p < 28:
        x -= 1
    elif name == 'calf' and 14 <= p < 30:
        x -= 1
    return x, y, d, sprite


# ---- the far bank


def billows(im, cx, cy, r, ramp_name, base, seed, clip=None):
    """A soft round clump of foliage: a dark body, its billows lit up and to the left."""
    rnd = np.random.RandomState(seed)
    pts = [(cx + rnd.uniform(-r, r) * 0.8, cy + rnd.uniform(-r, r) * 0.6, rnd.uniform(0.5, 0.9) * r)
           for _ in range(9)]
    for y in range(int(cy - r - 2), int(cy + r + 3)):
        for x in range(int(cx - r - 2), int(cx + r + 3)):
            if not (0 <= x < N and 0 <= y < N) or (clip and not clip(x, y)):
                continue
            best = None
            for bx, by, br in pts:
                dd = math.hypot(x + 0.5 - bx, (y + 0.5 - by) * 1.15) / br
                if dd < 1 and (best is None or by > best[1]):
                    best = (bx, by, br, dd)
            if best is None:
                continue
            bx, by, br, dd = best
            lit = max(0.0, ((bx - x - 0.5) * 0.6 + (by - y - 0.5)) / br)        # lit up and to the left
            s = base + 2.6 * lit - 1.2 * dd ** 3 + 0.5 * (float(vn(x, y, 1.6, seed)) - 0.5)
            put(im, x, y, ramp(ramp_name, s), min(1.0, (1 - dd) * 3))


def cabbage_palm(im, x, top, foot, seed, clip=None, lit=1.0):
    """A cabbage palm: a slim pale-grey trunk leaning a little, under a round head of stiff fronds drooping on
    each side, leaflets on their lower side, lit on the left."""
    for y in range(int(top) + 2, int(foot) + 1):
        xx = int(round(x + 0.04 * (foot - y)))
        if not clip or clip(xx, y):
            put(im, xx, y, ramp('fl_bark', 3.4 + 0.8 * lit))
    cx, cy = x + 0.04 * (foot - top), top + 1.0
    rnd = np.random.RandomState(seed)
    for k in range(9):
        ang = math.pi * (1.05 + 0.9 * k / 8) + rnd.uniform(-0.1, 0.1)     # from left round over the top to right
        ln = rnd.uniform(2.6, 3.6)
        for st in range(1, int(ln * 2) + 1):
            u = st / 2.0
            fx = cx + math.cos(ang) * u
            fy = cy + math.sin(ang) * u + 0.18 * u * u                      # drooping toward the tip
            for dy in (0, 1):
                xx, yy = int(round(fx)), int(round(fy)) + dy
                if clip and not clip(xx, yy):
                    continue
                s = (4.2 + 1.6 * lit * (math.cos(ang) < 0)) if dy == 0 else 2.4
                put(im, xx, yy, ramp('fl_palm', s), 0.9 if dy == 0 else 0.5)
    put(im, int(round(cx)), int(round(cy)), ramp('fl_palm', 3.0))


def far_bank(im, art):
    """The far bank: a low wall of rounded cypress and oak crowns lit from the left, a few cabbage palm heads above
    them, shade at their foot, and a pale line of sand at the water. On the face the crowns stay below row 26
    between the side columns."""
    wl = LAY[art]['wl']
    base = wl - 1
    clip = None if art else (lambda x, y: y >= 26 or x <= 10 or x >= 54)
    # a dark mass first, then the crowns' billows
    for x in range(N):
        if art:
            top = 9.0 + 2.2 * float(vn(x, 0, 6.0, 41))
        else:
            top = 27.0 if 11 <= x <= 53 else 24.0
        for y in range(int(top), base + 1):
            put(im, x, y, ramp('fl_cypress', 2.0 + 1.0 * float(vn(x, y, 2.0, 42))))
    rnd = np.random.RandomState(43)
    x = -2.0
    while x < 66:
        if art:
            cy, r = 9.0 + rnd.uniform(-1.0, 1.5), rnd.uniform(3.0, 4.6)
        else:
            side = x <= 10 or x >= 54
            cy, r = (24.0 + rnd.uniform(-1, 1), rnd.uniform(2.8, 4.0)) if side else (28.6, rnd.uniform(2.4, 2.9))
        name = 'fl_palm' if rnd.rand() < 0.3 else 'fl_cypress'
        billows(im, x, cy, r, name, 4.2, int(rnd.randint(0, 999)), clip)
        x += rnd.uniform(3.0, 5.0)
    for y in range(base - 1, base + 1):
        for x in range(N):
            put(im, x, y, ramp('fl_cypress', 0.9 + 0.5 * float(vn(x, y, 2.0, 45))), 0.7 if y < base else 1.0)
    for x in range(N):
        put(im, x, wl, ramp('fl_sand', 5.4 + 1.0 * float(vn(x, 0, 3.0, 44))))
    if not art:                 # between the side columns, a low line of rounded crowns in rows 26-28
        rnd = np.random.RandomState(46)
        x = 10
        while x < 55:
            w = rnd.randint(3, 7)
            for i in range(w):
                xx = x + i
                if not 11 <= xx <= 53:
                    continue
                edge = i in (0, w - 1)
                for y in range(27 if edge else 26, base + 1):
                    top = y == (27 if edge else 26)
                    put(im, xx, y, ramp('fl_cypress', (5.6 - 1.2 * (i / w)) if top else 3.0 + 0.8 * (i < w / 2)))
            x += w + rnd.randint(0, 2)
    if art:
        cabbage_palm(im, 57.0, 2.0, 11.0, 47)
        cabbage_palm(im, 31.0, 4.0, 10.0, 48)
    else:
        cabbage_palm(im, 58.0, 13.0, 25.0, 47)


# ---- the floor


def sand_floor(art):
    """The sand floor as the sun lights it, before the water: white-cream with soft ripples across, and a limestone
    lip round the boil's far side."""
    v = vdepth(art, YY)
    ripple = 0.5 + 0.5 * np.sin((YY * (1.4 - 0.5 * v) + 2.5 * vn(XX, YY, 6.0, 51)) * 1.2)
    s = 8.0 + 0.9 * (ripple - 0.5) + 0.8 * (vn(XX, YY, 5.0, 52) - 0.5)
    floor = ramp_img('fl_sand', s)
    bx, by, rx, ry = LAY[art]['boil']
    r = boil_r(art)
    lip = np.exp(-((r - 1.05) / 0.25) ** 2) * sstep((by + 1 - YY) / 2.0)
    floor = lerp(floor, ramp_img('fl_sand', 3.0 + 2.5 * vn(XX, YY, 2.0, 53)), 0.85 * lip)
    return floor


def bed_cover(art):
    """Where the eelgrass grows: a bed along the left bank's shelf, one along the right edge, broken by sand."""
    edge = np.array([[bank_x(art, y)] * N for y in range(N)])
    v = vdepth(art, YY)
    left = (1 - sstep((XX - np.maximum(edge, 0) - 1.0 - 5.0 * vn(XX, YY, 5.0, 65)) / 1.2)) * sstep((v - 0.62) / 0.05)
    right = sstep((XX - 58.0 + 7.0 * (vn(XX * 0.6, YY, 6.0, 66) - 0.3) + 3 * v) / 1.2)
    right *= sstep((vn(XX, YY * 0.7, 5.0, 67) - 0.3) / 0.08) * sstep((v - 0.18) / 0.1)
    left *= sstep((vn(XX, YY, 6.0, 68) - 0.2) / 0.1)
    c = np.maximum(left, right) * sstep((v - 0.04) / 0.1)
    return (c > 0.5).astype(float)


_RIBBONS = {}


def ribbons(art):
    """The eelgrass ribbons: (root x, root row, length, lean, sway phase, tone), rooted through the beds a pixel or
    two apart, longer toward us."""
    if art not in _RIBBONS:
        cov = bed_cover(art)
        rnd = np.random.RandomState(63 if art else 64)
        out = []
        for y0 in range(N):
            for x0 in range(N):
                if cov[y0, x0] > 0.5 and rnd.rand() < 0.30:
                    v = float(vdepth(art, y0))
                    out.append((x0, y0, rnd.uniform(3.0, 6.5) * (0.7 + 0.6 * v), rnd.uniform(-0.35, 0.1),
                                rnd.uniform(0, 1), rnd.uniform(3.2, 5.4)))
        _RIBBONS[art] = out
    return _RIBBONS[art]


def eelgrass(art, p):
    """The eelgrass: a dark bed, and over it ribbons streaming toward us with the current, each lit toward its tip,
    their lower halves swaying a pixel left and right, slowly, on the beat. Returns (colour, coverage)."""
    cov = bed_cover(art)
    col = ramp_img('fl_eelgrass', 1.2 + 1.4 * vn(XX, YY / 3.0, 1.5, 69))
    cov = cov * 0.9
    for x0, y0, ln, lean, ph, tone in ribbons(art):
        sway = math.cos(2 * math.pi * (p / 16.0 + ph))
        for k in range(int(ln) + 1):
            u = k / ln
            x = int(round(x0 + lean * k + 1.2 * sway * u * u))
            y = y0 + k
            if 0 <= x < N and 0 <= y < N:
                col[y, x] = arr(ramp('fl_eelgrass', tone + 1.6 * u))
                cov[y, x] = 1.0
    return col, cov


# ---- the left bank


def left_bank(im, art):
    """The left bank: a low green bank of saw palmetto with a dark wet lip at the water, a cypress trunk at the
    panel's edge, grey-brown and furrowed, its flared foot among knobbly knees at the water, and two bright clumps
    of palmetto in front."""
    wl = LAY[art]['wl']
    end = LAY[art]['bank'][1]
    for y in range(wl - 3, N):
        e = bank_x(art, max(y, wl))
        for x in range(0, int(e) + 2):
            cov = min(1.0, e + 0.5 - x)
            if cov <= 0:
                continue
            if e - x < 1.1:
                c = ramp('fl_bark', 1.2 + 0.8 * float(vn(x, y, 2.0, 71)))          # the wet lip
            else:
                c = ramp('fl_palm', 1.6 + 2.2 * float(vn(x, y, 2.2, 75)) + 0.8 * float(vn(x, y, 6.0, 76)))
            put(im, x, y, c, cov)
    # the cypress trunk, flaring at its foot, lit on the left, furrowed
    foot = int(wl + 0.42 * (end - wl))
    for y in range(0, foot + 1):
        flare = 3.0 + 3.6 * max(0.0, (y - foot + 8) / 8.0) ** 2
        for x in range(0, int(flare) + 2):
            cov = min(1.0, flare + 0.5 - x)
            if cov <= 0:
                continue
            u = x / flare
            furrow = float(vn(x * 3.0, y * 0.25, 1.0, 72))
            s = 5.6 - 2.8 * u - 1.6 * (furrow < 0.3) + 0.4 * (float(vn(x, y, 3, 73)) - 0.5)
            put(im, x, y, ramp('fl_bark', s), cov)
    # cypress knees: small rounded stumps at the water's edge
    for f in (0.30, 0.62):
        ky = int(wl + f * (end - wl))
        kx = int(bank_x(art, ky)) + 1
        for dx, dy, s in ((0, 0, 3.0), (0, -1, 4.4), (1, 0, 2.2)):
            put(im, kx + dx, ky + dy, ramp('fl_bark', s))
    # saw palmetto clumps on the bank
    for f, r, sd in ((0.12, 5.4, 73), (0.50, 5.0, 77), (0.86, 6.0, 74)):
        cy = wl + f * (end - wl)
        palmetto(im, bank_x(art, cy) - 2.5, cy + 1.5, r, sd)


def palmetto(im, cx, cy, r, seed):
    """A clump of saw palmetto: stiff fan leaves spreading up and out from one base, each a wedge of pleats (light
    and dark rays) with a ragged tip, gaps between them, lit up and to the left."""
    rnd = np.random.RandomState(seed)
    leaves = []
    for k in range(6):
        a0 = -math.pi + 0.35 + (math.pi - 0.7) * k / 5 + rnd.uniform(-0.12, 0.12)
        leaves.append((a0, r * rnd.uniform(0.7, 1.0)))
    for y in range(int(cy - r) - 1, int(cy) + 2):
        for x in range(int(cx - r) - 1, int(cx + r) + 2):
            dx, dy = x + 0.5 - cx, (y + 0.5 - cy) / 0.8
            d = math.hypot(dx, dy)
            if d < 0.6:
                continue
            a = math.atan2(dy, dx)
            for a0, ln in leaves:
                da = a - a0
                if abs(da) > 0.24 or d > ln * (0.85 + 0.2 * abs(math.sin(da * 25))):
                    continue
                pleat = 0.5 + 0.5 * math.cos(da * 26)
                lit = 0.5 - 0.5 * math.cos(a0)                      # the leaves leaning left face the sun
                s = 2.2 + 2.6 * pleat * (0.4 + 0.6 * d / ln) + 2.0 * lit
                put(im, x, y, ramp('fl_palm', s), 1.0)
                break


def canopy(im, art):
    """The cypress's canopy overhanging from the left: feathery billows lit on the top-left, a few sunlit flecks.
    On the face it keeps to the left column."""
    if art:
        clip = None
        for cx, cy, r, sd in ((2, 2, 6.0, 81), (10, 1, 5.0, 82), (17, 3, 4.4, 83), (6, 9, 5.0, 84), (12, 7, 3.6, 85),
                              (22, 1, 3.4, 86), (1, 15, 4.0, 87)):
            billows(im, cx, cy, r, 'fl_cypress', 3.8, sd, clip)
    else:
        clip = (lambda x, y: x <= 10)
        for cx, cy, r, sd in ((3, 3, 5.0, 81), (7, 9, 4.4, 82), (2, 14, 5.0, 83), (8, 18, 4.0, 84), (3, 23, 4.0, 85)):
            billows(im, cx, cy, r, 'fl_cypress', 3.8, sd, clip)


# ---- the log and the heron

HERON_SPRITES = {
    # standing on the log, facing right over the water: a dark plume behind a white face, a long yellow bill
    # forward, a slim S-neck with water between it and the back, the slate body with the wing's dark edge drooping
    # back, two long legs. No eye pixel.
    'stand': ['..KWW...',
              '...WWyY.',
              '...n....',
              '..n.....',
              '..nB....',
              '.BBBB...',
              'GGGB....',
              '..l.l...',
              '..l.l...'],
    # the neck stretched up and forward, the head a pixel higher and further out
    'stretch': ['...KWW..',
                '....WWyY',
                '....n...',
                '...n....',
                '...n....',
                '..nB....',
                '.BBBB...',
                'GGGB....',
                '..l.l...',
                '..l.l...'],
}
HERON_LEGEND = {'K': ('fl_heron', 0.6), 'W': ('fl_heron', 10.0), 'n': ('fl_heron', 5.0), 'B': ('fl_heron', 3.6),
                'G': ('fl_heron', 1.6), 'l': ('fl_heron', 1.0), 'Y': '#F0CC6A', 'y': '#D0A450'}


def log_line(art):
    (x0, y0), (x1, y1) = LAY[art]['log']
    return x0, y0, x1, y1


def draw_log(im, art):
    """The fallen cypress log: grey-brown bark lit along its top, reaching from the bank out into the spring, a
    stub of a branch, its far end going under."""
    x0, y0, x1, y1 = log_line(art)
    ln = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / ln, (y1 - y0) / ln
    for y in range(N):
        for x in range(N):
            px, py = x + 0.5 - x0, y + 0.5 - y0
            s = px * ux + py * uy
            t = -px * uy + py * ux
            if not -0.5 <= s <= ln + 0.5:
                continue
            w = 1.5 - 0.5 * s / ln
            if abs(t) > w + 0.5:
                continue
            a = min(1.0, w + 0.5 - abs(t))
            c = ramp('fl_bark', 5.4 - 3.4 * (t + w) / (2 * w) + 0.8 * (float(vn(s, 0, 2.0, 81)) - 0.5))
            sub = smoothstep((s / ln - 0.8) / 0.2)                    # the far end goes under
            wc, wa = water(0.25 * sub)
            put(im, x, y, mix(c, wc, wa), a)


def log_shadow(art):
    """The log's shadow on the sand, below and to the right of it."""
    x0, y0, x1, y1 = log_line(art)
    ln = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / ln, (y1 - y0) / ln
    px, py = XX + 0.5 - x0 - 2.0, YY + 0.5 - y0 - 3.0
    s = px * ux + py * uy
    t = -px * uy + py * ux
    return (1 - sstep((np.abs(t) - 1.0) / 1.2)) * sstep((s + 0.5) / 1.0) * (1 - sstep((s - ln) / 1.0))


def heron_pose(p):
    return 'stretch' if HERON[0] <= p < HERON[1] else 'stand'


def heron_at(art):
    """Where the heron stands on the log: (x of its sprite's left, row of its feet)."""
    x0, y0, x1, y1 = log_line(art)
    fx = x0 + 0.56 * (x1 - x0)
    fy = y0 + 0.56 * (y1 - y0) - 1.0
    return int(round(fx)) - 3, int(round(fy))


def draw_heron(im, art, p):
    rows = HERON_SPRITES[heron_pose(p)]
    hx, fy = heron_at(art)
    top = fy - len(rows) + 1
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in HERON_LEGEND:
                c = HERON_LEGEND[ch]
                put(im, hx + i, top + j, c if isinstance(c, str) else ramp(*c))


# ---- the mullet

MULLET = [(0, 0), (3, -2), (5, 1), (8, -1)]       # a loose group: each fish's place from the group's lead
MULLET_PATH = [0, 4, 8, 11]                       # the lead's darts, in pixels to the right


def mullet_spot(art, p):
    """The group's lead at pose p: resting in the near shallows, darting right in three bursts, and back."""
    hx, hy = (10, 60) if art else (10, 61)
    a, b = MULLET_OUT
    c, d = MULLET_BACK
    k = 0
    if a <= p < c:
        k = min(3, p - a + 1)
    elif c <= p < d:
        k = max(0, 3 - (p - c + 1))
    return hx + MULLET_PATH[k], hy - k // 2


def draw_mullet(im, art, p):
    """Small mullet seen from above: slim dark grey slivers, a little paler toward the tail, each with a faint
    shadow on the sand."""
    mx, my = mullet_spot(art, p)
    for dx, dy in MULLET:
        for k in range(3):
            put(im, mx + dx + k + 1, my + dy + 2, ramp('fl_aqua', 3.0), 0.22)
        for k, c in enumerate(('#8A98A4', '#5E6E80', '#46566A')):
            put(im, mx + dx + k, my + dy, c, 0.9)


# ---- one pose

_STILL = {}


def still(art):
    """What never moves: the sky and the far bank behind the water, the depth map, the sand, the far water's
    reflection and its strength, and the left bank, the log and the canopy as a front layer."""
    if art in _STILL:
        return _STILL[art]
    wl = LAY[art]['wl']
    back = np.zeros((N, N, 3))
    for y in range(N):
        back[y, :] = arr(sky_colour(art, y))
    far_bank(back, art)
    depth = depth_map(art)
    floor = sand_floor(art)
    # the far water mirrors the far bank, shortened to a third and softened, fading out toward us
    refl = np.zeros((N, N, 3))
    amt = np.zeros((N, N))
    for y in range(wl + 1, N):
        k = y - wl
        src = max(0, wl - 1 - int(k * 3))
        for x in range(N):
            refl[y, x] = back[max(0, src - 1):src + 2, max(0, x - 1):x + 2].reshape(-1, 3).mean(axis=0)
        amt[y] = 0.6 * (1 - smoothstep((k - 1) / 5.0))
    refl = lerp(refl, arr(ramp('fl_aqua', 3.0)), 0.3)
    amt[wl + 1] = 0.25          # a pale line at the waterline
    refl[wl + 1] = arr(ramp('fl_aqua', 8.4))
    lo, hi = np.zeros((N, N, 3)), np.full((N, N, 3), 255.0)
    for im in (lo, hi):
        left_bank(im, art)
        draw_log(im, art)
        canopy(im, art)
    mask = np.clip(1 - (hi - lo).mean(axis=2) / 255.0, 0, 1)
    front = lo / np.maximum(mask, 1e-6)[..., None]
    # the canopy's shade on the water by the left bank, dappled with sun
    shade = np.zeros((N, N))
    for y in range(wl + 1, N):
        e = bank_x(art, y)
        shade[y] = (1 - sstep((XX[y] - max(e, 0) - 1) / 5.0)) * (0.4 + 0.6 * (vn(XX[y], y, 2.5, 91) < 0.62))
    _STILL[art] = dict(back=back, depth=depth, floor=floor, refl=refl, amt=amt, front=front, mask=mask,
                       shade=shade, logsh=log_shadow(art))
    return _STILL[art]


def frame_at(p, art):
    S = still(art)
    wl = LAY[art]['wl']
    depth = S['depth']
    # the floor: sand, eelgrass, then the shadows of what floats above it
    floor = S['floor'].copy()
    gc, gv = eelgrass(art, p)
    shadow = np.zeros((N, N))
    states = [(m, manatee_state(m, art, p)) for m in MANATEES]
    for m, (x, y, d, spr) in states:
        a, _ = shape(m, spr)
        gap = 8.0 * max(0.0, 0.40 - d) + 2.0
        ox, oy = int(round(x + 0.5 * gap)), int(round(y + 0.9 * gap))
        h, w = a.shape
        a = np.pad(a, 1)
        blur = a.copy()
        blur[1:-1, 1:-1] = (a[:-2, 1:-1] + a[2:, 1:-1] + a[1:-1, :-2] + a[1:-1, 2:] + 2 * a[1:-1, 1:-1]) / 6
        h, w = h + 2, w + 2
        y0, x0 = oy - h // 2, ox - w // 2
        ys, xs = slice(max(0, y0), min(N, y0 + h)), slice(max(0, x0), min(N, x0 + w))
        part = blur[ys.start - y0:ys.stop - y0, xs.start - x0:xs.stop - x0]
        shadow[ys, xs] = np.maximum(shadow[ys, xs], part * (0.36 - 0.10 * min(1.0, (gap - 2) / 3.0)))
    floor = floor * (1 - shadow - 0.3 * S['logsh'])[..., None]
    floor = floor * (1 - 0.35 * S['shade'])[..., None]
    # the water over the floor, and the sun's caustic net on the sand through it
    im = S['back'].copy()
    for y in range(wl + 1, N):
        for x in range(N):
            wc, wa = water(depth[y, x])
            im[y, x] = floor[y, x] + (arr(wc) - floor[y, x]) * wa
            if gv[y, x] > 0:                     # the eelgrass reaches up toward the light: less water over it
                g = gc[y, x] * (1 - 0.3 * S['shade'][y, x])
                im[y, x] += (g + (arr(wc) - g) * 0.45 * wa - im[y, x]) * gv[y, x]
    light = caustic(art, p) * np.exp(-2.4 * depth) * (1 - 0.85 * S['shade']) * (1 - 2.0 * shadow).clip(0, 1)
    light *= (1 - 0.6 * gv)
    im[wl + 1:] = lerp(im, arr('#F4FFF6'), 0.5 * light)[wl + 1:]
    draw_mullet(im, art, p)
    # the manatees, deepest first
    for m, (x, y, d, spr) in sorted(states, key=lambda t: -t[1][2]):
        a, sh = shape(m, spr)
        h, w = a.shape
        for j in range(h):
            for i in range(w):
                if a[j, i] > 0:
                    put(im, x - w // 2 + i, y - h // 2 + j, manatee_colour(sh[j, i], m[5], d), a[j, i])
        if m[0] == 'riser' and BREATH[0] <= p < BREATH[1]:
            ring(im, x, y, m, spr, p - BREATH[0])
    # the far water's reflection, then the front: the left bank, the log, the canopy, and the heron
    im = lerp(im, S['refl'], S['amt'])
    im = im + (S['front'] - im) * S['mask'][..., None]
    draw_heron(im, art, p)
    return im


def ring(im, x, y, m, spr, q):
    """The breath: the muzzle breaks the surface, wet and pale, and one wide flat ring of ripple spreads from it, a
    little over a pixel a pose, fading. A single pale crest, no dark trough: two small rings or a dark middle read
    as glasses or an eye."""
    a, _ = shape(m, spr)
    h, w = a.shape
    x0, y0 = x - w // 2, y - h // 2
    nx = x0 + (w - 1 if m[2] > 0 else 0) + 0.5
    ny = y0 + 1.0

    def body(xx, yy):
        return a[yy - y0, xx - x0] if 0 <= yy - y0 < h and 0 <= xx - x0 < w else 0.0
    put(im, int(nx), int(ny), ramp('fl_manatee', 8.4), 1.0)
    put(im, int(nx) - m[2], int(ny), ramp('fl_manatee', 7.0), 0.9)
    if q == 0:                       # the first breath: only a soft pale swell round the muzzle
        for dx, dy, a in ((-1, 0, 0.35), (1, 0, 0.5), (0, -1, 0.3), (0, 1, 0.3), (2, 0, 0.25)):
            put(im, int(nx) + dx * m[2], int(ny) + dy, '#F6FFFD', a)
        return
    r = 3.2 + 1.3 * q
    fade = 1 - (q - 1) / 4.5
    for yy in range(int(ny - r) - 2, int(ny + r) + 3):
        for xx in range(int(nx - r) - 2, int(nx + r) + 3):
            d = math.hypot((xx + 0.5 - nx), (yy + 0.5 - ny) / 0.42)
            crest = max(0.0, 1 - abs(d - r) / 1.1)
            if crest > 0.25:                 # faint over the manatee's back, so it reads as one ring
                put(im, xx, yy, '#F6FFFD', min(1.0, 1.1 * crest) * fade * (1 - 0.8 * body(xx, yy)))


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'spring')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'morning': sky_stops(False)[:5], 'dusk': SKY_DUSK}, keep=keep)
    pk.finish(problems, code)
