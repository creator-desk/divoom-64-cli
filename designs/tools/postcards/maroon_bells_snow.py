"""maroon-bells-snow: Maroon Bells, the first design of the Colorado series.

The picture. A clear late-winter morning high in the Colorado Rockies. At the head of a valley rise the twin Maroon
Bells: two adjacent pyramids of deep maroon mudstone, the left one (Maroon Peak) a little higher and broader with a
notched left shoulder, the right one (North Maroon) steeper on its near side, with a long stepped ridge falling away
on the right. Their faces are striped by the rock's gently tilted sedimentary layers: snow lies thick on a few long,
broken ledges, fills the couloirs that run down from the saddle and the shoulders, and spreads into a white apron at
their feet, while the steep maroon bands between show bare. The first sun catches their tops in pink alpenglow; the
lower faces are still in the cool blue of the morning shade. The sky is the deep saturated blue of high altitude,
paling only low behind the valley's sides. Forested slopes of snow-laden spruce close the valley on both sides, and a
dark fringe of spruce stands along the far shore of Maroon Lake, which lies frozen and flat under snow, sunlit white
with long blue shadows of spruce off to the left reaching across it, the right valley side's shade over its far end,
and a faint wind sheen where the polished ice shows through. A
skier's track, two parallel lines curving softly, runs from the near shore across the lake to the far trees. Tall
narrow spruce stand at both edges in the foreground, their drooping boughs heavy with snow, and on a long bough
reaching out from the left one sits a gray jay: grey back, white face and front, a dark cap at the back of its head.
No people but the track, no signs, no lettering.

Something alive. The alpenglow spreads down the Bells' faces and warms from pink to a peach gold, then eases back to
the first pink. A light plume of spindrift lifts off the summit ridge and streams away on the wind. The gray jay hops
along its bough, flutters down to the skier's track, hops along it, and flies back up to its bough. A clump of powder
drops from a bough of the right-hand spruce and sifts down into the tree's blue shadow.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the Bells in early pink light, the jay on its bough. The
light spreads and warms (GLOW_RISE), holds and eases back (GLOW_FALL); spindrift lifts and fades (PLUME); the jay hops,
flutters down, hops on the track and flies back (JAY); powder drops (POWDER). Then everything is as in frame 0. The
jay is a set of fixed hand-drawn sprites (perched, hopping, wings up, wings level), mirrored for direction and never
rotated, and has no eye pixel.

The Colorado series' shared look, for the designs that follow. Light: a clear high-altitude morning or late
afternoon, a deep saturated blue sky, pink alpenglow on snow, warm maroon and red rock, crisp blue shadows; never grey
overcast and never the Yukon's lilac twilight. Clock and date: a warm white and an alpenglow pink (TEXT) on the still
deep-blue sky, no box. Frame-0 luma about 85-125. The ramps (11 steps each, shadow .. full light, make_ramp()):

    co_sky        the high-altitude sky: deep navy-blue overhead, saturated cobalt, a clear pale blue at the horizon
    co_alpenglow  first and last light on snow and rock: deep rose, pink, coral-peach, pale gold
    co_snow       snow out of the sun: deep blue shadow, clear blue, ice blue, a cool white
    co_rock       maroon and red rock (mudstone, sandstone): near-black plum, maroon, brick, warm red-orange
    co_spruce     Engelmann spruce: near-black blue-green, deep green, a cool lit green
    co_ice        lake and waterfall ice: deep blue, turquoise-blue, pale aqua
    warm_snow(t)  snow in sun, t 0..1: cool white, through pink, to a peach-gold cream (never olive or grey)
    sun_snow(t)   sunlit snow on the ground, t 0..1 from its blue edge to its warmest cream

This picture adds co_bells_jay (the gray jay's greys). The Bells are drawn once in a frame of their own (art-space,
`bells_at`) and sampled through each version's placement, so the face's smaller pair keeps the same bands and couloirs.
Each Bells pixel has three colours, in the morning shade, in pink alpenglow and in warm gold light; a pose mixes them by
how far the light has spread down (a ragged line, 4 px soft) and how warm it has grown, both on the beat.

The face. The clock and the date sit on the still deep-blue sky in the series' warm white and pink pair. On the face
the Bells' summits stand still at rows 25 and 28, and every change eases to nothing at x 10-54 above row 28 (calm_zone):
the light there is the first pink of frame 0, and the spindrift lifts off North Maroon's lower right ridge and streams
out into the right side column. The art version raises the Bells high and central, the plume off Maroon Peak's summit.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep, noise  # noqa: E402

SLUG = 'maroon-bells-snow'
FRAMES, SPEED = 48, 200
META = {"title": "Maroon Bells", "category": "nature",
        "description": "The twin Maroon Bells glow pink above a frozen, snowy Maroon Lake in a spruce valley, a "
                       "skier's track across the ice and a gray jay on a bough. #colorado #mountains #pixelart"}
# the series' pair: a warm white clock and an alpenglow-pink date
TEXT = ('#FFFAF0', '#FFC4D6')

# ---- the Colorado series' light: deep high-altitude blue, pink alpenglow on snow, warm maroon and red rock

pk.register_ramps({
    # the high-altitude sky: deep navy-blue overhead, saturated cobalt, a clear pale blue at the horizon
    'co_sky': pk.make_ramp(['#061A5A', '#0C2A80', '#1640A4', '#2458C0', '#4078D2', '#74A2E2', '#B4D2F2',
                            '#E2F0FC']),
    # first and last light on snow and rock: deep rose, pink, coral-peach, pale gold
    'co_alpenglow': pk.make_ramp(['#4A1838', '#8C2E58', '#CC5274', '#F08294', '#FFAAA8', '#FFCCB8', '#FFE6CC',
                                  '#FFF6E4']),
    # snow out of the sun: deep blue shadow, clear blue, ice blue, a cool white
    'co_snow': pk.make_ramp(['#0E1E5E', '#1C3486', '#2E50AA', '#4C72C6', '#7C9ADC', '#AEC4EC', '#D8E4F6',
                             '#F6FAFF']),
    # maroon and red rock: near-black plum, maroon, brick, warm red-orange
    'co_rock': pk.make_ramp(['#1A0A1C', '#341024', '#561A2E', '#7A2834', '#A0383A', '#C4543E', '#E07A50',
                             '#F4A672']),
    # Engelmann spruce: near-black blue-green, deep green, a cool lit green
    'co_spruce': pk.make_ramp(['#030D14', '#071A20', '#0C2828', '#143830', '#1E4A3A', '#2E6046', '#467A56']),
    # lake and waterfall ice: deep blue, turquoise-blue, pale aqua
    'co_ice': pk.make_ramp(['#0A2A64', '#14488C', '#2270AE', '#3E9CC8', '#7ECAE0', '#C4ECF2', '#EEFCFC']),
})

# ---- this picture's materials

pk.register_ramps({
    # the gray jay: charcoal cap, slate-grey back and wings, pale grey belly, white face
    'co_bells_jay': pk.make_ramp(['#1E2030', '#3A3E50', '#5E6474', '#868C9A', '#B0B4BE', '#DADCE0', '#FAF8F4']),
})


def ramp(name, step):
    return pk.shade(name, step)


def vnoise(x, y, scale=4.0, seed=0):
    """The kit's value noise, with a scale that may differ across and down: (sx, sy)."""
    if isinstance(scale, tuple):
        return pk.vnoise(x / scale[0], y / scale[1], 1.0, seed)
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
    """Snow in the sun, t 0..1: a cool white, through alpenglow pink, to a peach-gold cream. Mixed along the series'
    own ramps, so it never passes through olive or grey."""
    if t < 0.5:
        return mix(ramp('co_snow', 9.2), ramp('co_alpenglow', 6.6), t * 2)
    return mix(ramp('co_alpenglow', 6.6), ramp('co_alpenglow', 8.6), (t - 0.5) * 2)


def sun_snow(t):
    """Sunlit snow on the ground, t 0..1: from the blue at a shadow's edge, through lilac-pink, to a warm cream."""
    if t < 0.5:
        return mix(ramp('co_snow', 6.0), mix(ramp('co_snow', 8.4), ramp('co_alpenglow', 6.4), 0.4), t * 2)
    return mix(mix(ramp('co_snow', 8.4), ramp('co_alpenglow', 6.4), 0.4), ramp('co_alpenglow', 8.2), (t - 0.5) * 2)


def calm_zone(x, y):
    """On the face: 1 where nothing may change (x 10-54, rows 0-27), easing to 0 over 4 px around it."""
    dx = max(0.0, 10 - x, x - 54)
    dy = max(0.0, y - 27)
    return 1 - smoothstep(math.hypot(dx, dy) / 4.0)


CALM = np.array([[calm_zone(x, y) for x in range(N)] for y in range(N)])

# ---- the story, by pose (32 a loop)

GLOW_RISE, GLOW_FALL = (3, 13), (19, 29)       # the light spreads down and warms, holds, and eases back
PLUME = ((8, 13), (17, 24))                    # spindrift lifts off the ridge and fades
POWDER = 16                                    # the first pose of the powder's fall (six poses)


def env(p, span):
    rise, fall = span
    return pk.hold(p, BEATS, rise, fall)


# ---- sky

def sky_stops(art):
    """Top to bottom: deep high-altitude blue overhead, saturated cobalt behind the text, paling to a clear blue low
    behind the valley's sides."""
    return [(0, ramp('co_sky', 1.2)), (10, ramp('co_sky', 1.9)), (20, ramp('co_sky', 2.6)),
            (26, ramp('co_sky', 3.0)), (32, ramp('co_sky', 3.8)), (38, ramp('co_sky', 4.8)),
            (44, ramp('co_sky', 5.6)), (63, ramp('co_sky', 5.6))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))


# ---- the Maroon Bells, drawn in a frame of their own (art-space) and placed in each version

# Maroon Peak (left, higher, broader) and North Maroon (right, steeper near side): (x, y, left slope, right slope)
PEAKS = ((22.0, 5.0, 1.12, 0.92), (42.0, 8.5, 1.08, 0.95))
SADDLE = 34.4
BASE_A = 40.0
# each version's placement: art-space (xa, ya) = (CX + (x - CX) / sx, BASE_A - (base - y) / sy)
PLACE = {True: dict(cx=32.0, sx=1.0, sy=1.0, base=40.0), False: dict(cx=32.5, sx=0.68, sy=0.72, base=50.2)}


def crest(xa):
    """The Bells' skyline in art-space: two pyramids with a saddle between, a notched shoulder on Maroon Peak's long
    left ridge, a stepped shoulder on North Maroon's right one, and a ragged edge that is smooth near the summits."""
    (x1, y1, l1, r1), (x2, y2, l2, r2) = PEAKS
    a = y1 + (l1 * (x1 - xa) if xa < x1 else r1 * (xa - x1))
    if xa < x1 - 8:                                   # the notched left shoulder: a step, then a gentler ridge
        a -= 2.2 * smoothstep((x1 - 8 - xa) / 1.5) + 0.35 * max(0.0, x1 - 10 - xa)
    if xa < x2:
        b = y2 + l2 * (x2 - xa)
    else:
        d = xa - x2
        b = y2 + r2 * d - 0.6 * r2 * max(0.0, min(d, 14) - 7)    # flattens to a shoulder 7-14 px out
    top = min(a, b)
    rag = min(1.0, min(abs(xa - x1), abs(xa - x2)) / 4.0)
    return top + rag * (0.9 * (vnoise(xa, 0, 2.3, 11) - 0.5) + 0.5 * (vnoise(xa, 3, 1.1, 12) - 0.5))


def arete(i, ya):
    """Where the near ridge (the arete) of peak i runs at row ya: down and a little left from Maroon Peak's summit,
    down and a little right from North Maroon's, wandering."""
    x, y = PEAKS[i][:2]
    d = max(0.0, ya - y)
    lean = -0.30 if i == 0 else 0.18
    return x + lean * d + 1.4 * (vnoise(d, i * 7, 4.0, 21) - 0.5) * min(1.0, d / 6)


COULOIRS = [  # snow chutes: (top x, top y, bottom x, half-width at top, at bottom, seed)
    (34.4, 16.0, 33.0, 0.8, 2.2, 31),           # the long couloir from the saddle, straight down between the peaks
    (16.5, 15.5, 19.5, 0.5, 1.2, 32),           # from Maroon Peak's notched shoulder
    (47.5, 16.0, 50.0, 0.4, 1.1, 33),           # down North Maroon's right face
]
BAND = 4.6          # the strata's spacing in rows
DIP = -0.17         # the strata rise gently to the left across both peaks


def bells_at(xa, ya):
    """The Bells at an art-space point: None in the sky, else (snow 0..1, face 0 lit .. 1 shaded, tone noise, crest
    distance). Snow lies deep on every ledge of the gently tilted strata, which run on across both peaks, and the
    steep maroon steps between show as broken bands of unlike width that branch and merge, thicker up high and
    thinning out down the snowy apron. The couloirs are clean snow."""
    top = crest(xa)
    if ya < top:
        return None
    i = 0 if xa < SADDLE else 1
    ar = arete(i, ya)
    face = smoothstep((xa - ar) / 1.2 + 0.5)
    d = ya - top
    s = ya + DIP * (xa - 32) + 1.2 * (vnoise(xa, ya, 8.0, 40) - 0.5)       # the bands wander a little
    k = math.floor(s / BAND)
    f = s / BAND - k
    # how much of each band is rock: most of it on the steep upper faces (thin snow ledges between big maroon
    # steps), little low down (thin maroon steps in deep snow); each band's own width varies along it
    high = 1 - smoothstep((ya - 7.0) / 27.0)
    frac = (0.16 + 0.5 * high) * (0.45 + 1.1 * vnoise(xa, k, 5.0, 41 + k % 7))
    brk = vnoise(xa, k * 3.1, 8.0, 51 + k % 5)
    frac *= smoothstep((brk - 0.26 + 0.2 * high) / 0.1)        # long breaks in the lower bands
    rock = smoothstep((frac / 2 - abs(f - 0.45)) / (0.35 / BAND) + 0.5) if frac > 0.02 else 0.0
    for (tx, ty, bx, w0, w1, sd) in COULOIRS:
        if ya < ty:
            continue
        t = min(1.0, (ya - ty) / (BASE_A - ty))
        cx = tx + (bx - tx) * t + 0.7 * (vnoise(ya, sd, 3.0, sd) - 0.5)
        w = (w0 + (w1 - w0) * t) * smoothstep((ya - ty) / 2.0)
        rock *= 1 - smoothstep((w - abs(xa - cx)) / 0.5 + 0.5)
    rock *= 1 - smoothstep((ya - 35.0) / 3.0)
    # a thin cornice of snow along the ridges, none on the summit tips
    tips = min(abs(xa - PEAKS[0][0]), abs(xa - PEAKS[1][0]))
    rock *= 1 - smoothstep((0.8 - d) / 0.5) * 0.7 * smoothstep((tips - 2.0) / 2.0)
    tone = vnoise(xa, ya, 5.0, 81) - 0.5 + 0.4 * (vnoise(xa * 1.3, ya, 2.0, 82) - 0.5)
    return 1 - rock, face, tone, d


def bells_colours(cell):
    """One Bells pixel's colour in the morning shade, in pink alpenglow and in warm gold light. The face away from the
    sun (right of each arete) is darker in every light."""
    snow, face, tone, d = cell
    rock_shade = mix(ramp('co_rock', 2.8 + 0.8 * tone - 1.2 * face), ramp('co_snow', 1.4), 0.25)
    rock_pink = mix(ramp('co_rock', 4.3 + 0.9 * tone - 1.8 * face), ramp('co_alpenglow', 2.2), 0.15)
    rock_gold = ramp('co_rock', 5.6 + 0.9 * tone - 1.8 * face)
    snow_shade = ramp('co_snow', 5.8 + 0.5 * tone - 1.8 * face)
    snow_pink = ramp('co_alpenglow', 6.6 + 0.4 * tone - 2.4 * face)
    snow_gold = mix(ramp('co_alpenglow', 7.6 + 0.4 * tone - 2.2 * face), '#FFD890', 0.3)
    return (mix(rock_shade, snow_shade, snow), mix(rock_pink, snow_pink, snow), mix(rock_gold, snow_gold, snow))


SS = 3


def bells_layer(art):
    """The Bells in one version: three colour images (shade, pink, gold), coverage, each pixel's art-space row and
    column and how much of it lies on a face away from the sun (for the light's line)."""
    pl = PLACE[art]
    shade, pink, gold = (np.zeros((N, N, 3)) for _ in range(3))
    cov, ya_img, xa_img, face = (np.zeros((N, N)) for _ in range(4))
    for y in range(N):
        for x in range(N):
            acc = [np.zeros(3), np.zeros(3), np.zeros(3)]
            hit, fc = 0, 0.0
            for j in range(SS):
                for i in range(SS):
                    fx, fy = x + (i + 0.5) / SS, y + (j + 0.5) / SS
                    xa = pl['cx'] + (fx - pl['cx']) / pl['sx']
                    ya = BASE_A - (pl['base'] - fy) / pl['sy']
                    cell = (1.0, 0.0, 0.0, 30.0) if ya > BASE_A + 4 else bells_at(xa, ya)
                    if cell is None:
                        continue
                    hit += 1
                    fc += cell[1]
                    for m, c in enumerate(bells_colours(cell)):
                        acc[m] += arr(c)
            if hit:
                shade[y, x], pink[y, x], gold[y, x] = (a / hit for a in acc)
                cov[y, x] = hit / SS / SS
                face[y, x] = fc / hit
            ya_img[y, x] = BASE_A - (pl['base'] - (y + 0.5)) / pl['sy']
            xa_img[y, x] = pl['cx'] + (x + 0.5 - pl['cx']) / pl['sx']
    return shade, pink, gold, cov, ya_img, xa_img, face


_BELLS = {}


def bells(art):
    if art not in _BELLS:
        _BELLS[art] = bells_layer(art)
    return _BELLS[art]


def light_line(p):
    """How far down the Bells the warm gold light has spread (art-space row) and how strong it is, 0..1, at pose p,
    in eighths. At 0 the Bells hold only the first pink."""
    g = round(env(p, (GLOW_RISE, GLOW_FALL)) * 8) / 8
    return 3.0 + 29.0 * g, g


def gold_amount(art, line):
    """How far the gold has come at each Bells pixel when it has spread down to row `line`: a ragged edge, 4 px
    soft, lower on the left where the low sun comes from, a few rows higher on the faces away from the sun, which
    take it at two thirds."""
    _, _, _, _, ya, xa, face = bells(art)
    edge = line - 4.0 * face + 0.22 * (32 - xa) + 2.4 * (np.vectorize(lambda u: vnoise(u, 0, 4.0, 91))(xa) - 0.5)
    lit = 1 - np.clip(((ya - edge) / 4.0) + 0.5, 0, 1)
    return lit * lit * (3 - 2 * lit) * (1 - 0.35 * face)


def first_light(art):
    """The first pink, over the whole of the Bells but fading into the blue morning shade low on their aprons."""
    _, _, _, _, ya, xa, face = bells(art)
    edge = 30.0 + 0.2 * (32 - xa) + 3.0 * (np.vectorize(lambda u: vnoise(u, 0, 5.0, 92))(xa) - 0.5)
    lit = 1 - np.clip((ya - edge) / 8.0 + 0.5, 0, 1)
    return 0.3 + 0.7 * lit * lit * (3 - 2 * lit)


def paint_bells(im, art, p):
    """The Bells at pose p: the first pink, and the gold spreading down over it and drawing back."""
    shade, pink, gold, cov, ya, xa, face = bells(art)
    base = shade + (pink - shade) * first_light(art)[..., None]
    line, g = light_line(p)
    col = base + (gold - base) * (gold_amount(art, line) * min(1.0, 0.4 + g))[..., None]
    if not art:                                        # the face keeps frame 0's light above row 28 at x 10-54
        col = col + (base - col) * CALM[..., None]
    im += (col - im) * cov[..., None]


# ---- the valley's forested sides

def wall_top(art, x, side):
    """The top of the valley's side at column x: a slope rising steeply to the panel's edge and flattening toward the
    valley floor, its edge serrated a little by the trees."""
    floor = SHORE[art] + 1.0
    if art:
        width, rise = (24.0, 25.0) if side < 0 else (22.0, 27.0)
    else:
        width, rise = (22.0, 31.0) if side < 0 else (21.0, 32.0)
    u = (x if side < 0 else 63.0 - x) / width
    if u >= 1:
        return floor + 1
    return floor - rise * (1 - u) ** 1.3 + 0.8 * (vnoise(x, side, 1.6, 101 + side) - 0.5)


def walls(im, art):
    """The valley's sides: steep slopes of deep snow under a forest of narrow spruce, smaller and hazier up the slope,
    thinning in a few clearings. The left slope
    faces the low sun and its snow is lit warm; the right one is in blue shade."""
    floor = SHORE[art] + 1
    for side in (-1, 1):
        sun = 1.0 if side < 0 else 0.0
        for x in range(N):
            t0 = wall_top(art, x + 0.5, side)
            if t0 > floor:
                continue
            for y in range(max(0, int(math.floor(t0))), int(floor) + 1):
                cov = min(1.0, y + 1 - t0)
                d = y + 0.5 - t0
                c = ramp('co_snow', 5.4 + 0.6 * (vnoise(x, y, 3.0, 110 + side) - 0.5) + 0.4 * smoothstep(d / 8))
                c = mix(c, sun_snow(0.4 + 0.3 * vnoise(x, y, 4, 115)), 0.85 * sun)
                put(im, x, y, c, cov)
        rnd = random.Random(150 + side)
        trees = []
        y = floor
        while y > 0:
            far = 1 - (y - 10) / (floor - 10)             # 0 at the valley floor, 1 high up
            x = rnd.uniform(0, 2)
            while x < N:
                t0 = wall_top(art, x, side)
                clear = vnoise(x, y, 7.0, 160 + side)
                if y > t0 + 0.8 and clear > 0.22:
                    h = (4.6 - 2.2 * far) * rnd.uniform(0.75, 1.15)
                    trees.append((x, y, h, rnd.randint(0, 999), far))
                x += rnd.uniform(1.5, 2.4) * (1.1 - 0.25 * far)
            y -= rnd.uniform(1.6, 2.2) * (1.05 - 0.3 * far)
        for x, y, h, sd, far in sorted(trees, key=lambda t: t[1]):
            if not art and 10 <= x <= 54 and y - h < 28.5:
                continue
            spire(im, x, y, h, 0.75 + 0.2 * h, sd, lit=0.9 * sun + 0.15, snow=0.3, haze=0.1 + 0.2 * far, art=art)


# ---- the far shore's spruce

SHORE = {True: 42.0, False: 47.0}


def spire(im, cx, foot, height, width, seed, lit=0.5, snow=0.5, haze=0.0, art=True):
    """A far Engelmann spruce: a narrow spire widening from its 1 px tip down, its boughs uneven, snow lying on the
    sunward side in a few clumps."""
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
                c = mix(c, sun_snow(0.5) if x + 0.5 < cx else ramp('co_snow', 5.0), 0.6)
            c = mix(c, sky_colour(art, 40), haze)
            put(im, x, y, c, a)


def far_shore(im, art):
    """A fringe of spruce along the lake's far shore, narrow trees of uneven height, a dark band of their feet."""
    rnd = random.Random(205)
    shore = SHORE[art]
    trees = []
    x = -1.0
    while x < 65:
        clump = vnoise(x, 0, 5, 206)
        h = 2.5 + 4.0 * clump + rnd.uniform(0, 1.8)
        foot = shore - 0.6 + rnd.uniform(-0.3, 0.3)
        trees.append((x, foot, h, rnd.randint(0, 999)))
        x += rnd.uniform(1.2, 2.4)
    for x, f, h, sd in sorted(trees, key=lambda t: -t[2]):
        spire(im, x, f, h, 0.8 + 0.22 * h, sd, lit=0.8, snow=0.12, haze=0.1, art=art)
    for x in range(N):
        for y in (int(shore) - 1, int(shore)):
            put(im, x, y, ramp('co_spruce', 1.1 + 0.6 * noise(x, y, 207)), 0.9)


# ---- the frozen lake

NEAR = {True: 57.5, False: 58.5}
# the skier's track, from the near snowbank across the lake to the far trees: points along its middle
TRACK = {True: [(13.0, 64.0), (17.0, 59.5), (23.0, 55.8), (30.0, 52.6), (37.0, 49.6), (42.5, 46.6), (45.8, 43.6),
                (47.0, 42.4)],
         False: [(13.0, 64.0), (17.0, 60.8), (23.0, 58.0), (30.0, 55.4), (36.5, 52.8), (41.5, 50.4), (44.6, 48.2),
                 (45.6, 47.4)]}


def track_point(art, s):
    """The track's middle at s in 0..1 from the bottom edge to the far shore: a soft curve (Catmull-Rom) through
    TRACK."""
    pts = TRACK[art]
    seg = s * (len(pts) - 1)
    i = min(len(pts) - 2, int(seg))
    u = seg - i
    (ax, ay), (bx, by) = pts[i], pts[i + 1]
    p0 = pts[max(0, i - 1)]
    p3 = pts[min(len(pts) - 1, i + 2)]
    out = []
    for a0, a1, a2, a3 in ((p0[0], ax, bx, p3[0]), (p0[1], ay, by, p3[1])):
        out.append(0.5 * ((2 * a1) + (-a0 + a2) * u + (2 * a0 - 5 * a1 + 4 * a2 - a3) * u * u
                          + (-a0 + 3 * a1 - 3 * a2 + a3) * u ** 3))
    return out[0], out[1]


# long shadows of spruce standing off the panel's left edge, cast by the low sun across the lake to the right:
# (foot, tip, half-width at the foot, seed), in lake rows counted from the far shore
SHADOWS = [((-5.0, 6.8), (30.0, 3.8), 3.0, 711), ((-4.0, 13.8), (44.0, 8.8), 3.4, 712)]


def shade_amount(art, x, y):
    """How deep the shade is on the lake, 0..1: the long tapering shadows of spruce off the left edge, ragged where
    their boughs are; the right valley side's shadow over the lake's right end; and a band under the far trees."""
    a = 0.0
    sh = SHORE[art]
    for (fx, fy), (tx, ty), half, sd in SHADOWS:
        fy, ty = sh + fy, sh + ty
        vx, vy = tx - fx, ty - fy
        ln = math.hypot(vx, vy)
        ux, uy = vx / ln, vy / ln
        px, py = x + 0.5 - fx, y + 0.5 - fy
        along = px * ux + py * uy
        across = -px * uy + py * ux
        if 0 <= along <= ln:
            t = along / ln
            w = half * (1 - t) ** 0.7 * (0.7 + 0.6 * vnoise(along, 0, 2.0, sd))
            a = max(a, smoothstep((w - abs(across)) / 1.4 + 0.5))
    # the right valley side's shadow: a broad soft tongue over the lake's right end
    edge = 46.0 - 1.0 * (y - sh) + 2.0 * (vnoise(y, 0, 3.0, 715) - 0.5)
    a = max(a, smoothstep((x + 0.5 - edge) / 2.0))
    # under the far trees
    a = max(a, smoothstep((sh + 2.2 - (y + 0.5) + 1.4 * (vnoise(x, 0, 4, 721) - 0.5)) / 1.2))
    return min(1.0, a)


# long soft streaks of wind-polished ice showing through the snow: (row, first column, last column)
SHEEN = {True: [(45, 8, 30), (47, 26, 52), (50, 4, 20)], False: [(49, 10, 30), (51, 28, 50), (53, 6, 18)]}


def lake(im, art):
    """The lake, flat under snow: sunlit white with a little warmth, bluer far off, the shadows, a faint wind sheen
    where polished ice shows through in a few long soft streaks, and the skier's track."""
    shore, near = SHORE[art], NEAR[art]
    for y in range(int(shore) + 1, N):
        for x in range(N):
            u = min(1.0, (y - shore) / (near - shore))
            c = sun_snow(0.3 + 0.3 * u + 0.08 * (vnoise(x, y * 3, 9.0, 731) - 0.5))
            for (sy, x0, x1) in SHEEN[art]:
                if y == sy and x0 <= x <= x1:
                    t = (x - x0) / (x1 - x0)
                    c = mix(c, ramp('co_ice', 5.4), 0.4 * math.sin(math.pi * t) ** 0.7)
            sh = shade_amount(art, x, y)
            c = mix(c, ramp('co_snow', 5.6 + 0.8 * u), 0.85 * sh)
            put(im, x, y, c)
    grooves(im, art, shore + 1)


def grooves(im, art, below):
    """The skier's track below row `below`: two parallel grooves, a little bluer than the snow round them, closer
    together into the distance until they run as one. Each groove is drawn by its distance from each pixel, so it
    runs as one soft unbroken line."""
    best = {}
    n = 500
    for i in range(n + 1):
        s = i / n
        x, y = track_point(art, s)
        x2, y2 = track_point(art, min(1.0, s + 0.003))
        dx, dy = x2 - x, y2 - y
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        sep = 1.5 - 1.0 * smoothstep((s - 0.25) / 0.6)
        for side in (-1, 1):
            gx, gy = x + side * nx * sep, y + side * ny * sep
            for qy in range(int(gy) - 1, int(gy) + 2):
                for qx in range(int(gx) - 1, int(gx) + 2):
                    d = math.hypot(qx + 0.5 - gx, qy + 0.5 - gy)
                    if d < best.get((qx, qy), (9, 0))[0]:
                        best[(qx, qy)] = (d, s)
    for (x, y), (d, s) in best.items():
        if 0 <= x < N and below <= y < N:
            a = smoothstep((0.85 - d) / 0.5) * (0.6 - 0.25 * s)
            put(im, x, y, ramp('co_snow', 4.4), a)


# ---- the foreground: a snowbank and the near spruce

def snowbank(im, art):
    """The near shore: a bank of deep snow, rounded drifts lit warm on their tops, blue in the hollows."""
    near = NEAR[art]
    for x in range(N):
        top = near + 0.9 * math.sin(x / 7.0 + 0.8) + 0.6 * math.sin(x / 3.1) - 0.3
        for y in range(int(math.floor(top)), N):
            cov = min(1.0, y + 1 - top)
            d = y + 0.5 - top
            c = sun_snow(0.66 - 0.04 * d + 0.1 * (vnoise(x, y, 5, 751) - 0.5))
            c = mix(c, ramp('co_snow', 5.2 + 0.3 * d / 4), 0.7 * smoothstep((d - 1.6) / 1.5))   # in the trees' shade
            hollow = smoothstep((vnoise(x * 0.35, y, 6.0, 752) - 0.5) / 0.4)
            c = mix(c, ramp('co_snow', 6.8), 0.35 * hollow * smoothstep((d - 1.0) / 3))
            if d < 1.0:
                c = mix(c, ramp('co_snow', 5.6), 0.4)          # the bank's shaded lip against the lake
            put(im, x, y, c, cov)
    grooves(im, art, near)


def near_spruce(im, cx, foot, top, seed, reach, sun=1.0, clip=None, extra=(), record=None):
    """A near Engelmann spruce at the panel's edge, so loaded with snow that it is a narrow column of cushions: long,
    lumpy banks of snow left and right by turns (each tier reaches far to one side and only a little to the other),
    each sagging at its tip over two or three ragged rows of dark needles, the trunk dark between them, and a bowed
    tip. The snow is lit warm on the sunward (left) side and blue on the other. clip(x, y): where it may paint.
    extra: more tiers (row, left reach, right reach, snow depth); record: a dict that takes the top row of their
    needles at each column."""
    rnd = random.Random(seed)
    height = foot - top

    def ok(x, y):
        return 0 <= x < N and 0 <= y < N and (clip is None or clip(x, y))
    for y in range(int(top) - 1, N):                                 # the trunk
        for x in (int(cx), int(cx) - 1 if y > top + height * 0.5 else None):
            if x is not None and ok(x, y):
                put(im, x, y, ramp('co_spruce', 0.6), 1.0)
    tiers = []
    side = -1 if seed % 2 else 1
    y = top + 2.5
    while y < N + 2:
        t = min(1.0, (y - top) / height)
        w = 1.0 + reach * min(1.0, 2.5 * t) ** 0.7                 # columnar: full width a third of the way down
        main, other = w * rnd.uniform(0.7, 1.1), w * rnd.uniform(0.15, 0.5)
        tiers.append((y, main, other, None) if side < 0 else (y, other, main, None))
        side = -side if rnd.random() < 0.85 else side
        y += rnd.uniform(3.0, 4.4) * (0.75 + 0.35 * t)
    first_extra = len(tiers)
    tiers += list(extra)
    for i, (ty, wl, wr, thick) in enumerate(tiers):
        if thick is None:
            thick = 0.9 + 0.6 * min(1.0, (ty - top) / height)
        for x in range(math.floor(cx - wl - 1), math.ceil(cx + wr) + 2):
            u = (x + 0.5 - cx) / (wl if x + 0.5 < cx else wr)
            if abs(u) >= 1.05:
                continue
            au = min(1.0, abs(u))
            sag = 1.3 * au ** 1.7 + 0.7 * (noise(x // 2, i, seed + 1) - 0.5)
            low = ty + sag
            stop = low - thick * (1 - au ** 2.4) ** 0.5 - 0.4
            if record is not None and i >= first_extra and abs(u) < 1.0:
                record[x] = min(record.get(x, N), round(low))
            for yy in range(round(low) + 1, round(low + 2.6 + 1.6 * noise(x, i, seed + 7) - 0.9 * au) + 1):
                if ok(x, yy):                                        # the needles, dark and ragged
                    put(im, x, yy, ramp('co_spruce', 1.0 + 0.9 * noise(x, yy, seed) + 0.5 * sun * (u < 0)))
            for yy in range(round(stop), round(low) + 1):
                if not ok(x, yy):
                    continue
                depth = smoothstep((yy - stop) / max(1.5, low - stop))
                lit = sun * smoothstep((-u + 0.5) / 1.0)
                cool = ramp('co_snow', 7.0 - 1.8 * depth - 0.8 * au)
                c = mix(cool, warm_snow(0.55 - 0.3 * depth), 0.9 * lit)
                put(im, x, yy, c, 1.0 if abs(u) < 1.0 else 0.5)
    tx = int(round(cx))                                              # the bowed tip: a cap of snow leaning over
    for dx, dy, c in ((0, -3, 1.0), (1, -3, 0.7), (-1, -2, 1.0), (0, -2, 1.0), (1, -2, 1.0), (0, -1, 1.0),
                      (-1, -1, 0.6), (1, -1, 0.8)):
        if ok(tx + dx, int(top) + dy):
            put(im, tx + dx, int(top) + dy, warm_snow(0.5) if dx <= 0 and sun > 0.5 else ramp('co_snow', 6.6), c)
    for dx, dy in ((0, 0), (1, 0), (0, 1)):
        if ok(tx + dx, int(top) + dy):
            put(im, tx + dx, int(top) + dy, ramp('co_spruce', 1.1), 1.0)


def side_clip(art):
    if art:
        return None
    return lambda x, y: y >= 27 or x <= 9 or x >= 55


# the gray jay's bough, reaching from the left spruce: (row at the trunk, length)
JAY_BOUGH = {True: (52.0, 16.0), False: (55.0, 15.0)}
BOUGH_TOP = {}        # the top row of the jay's bough under its snow, by column, filled in by foreground()
# the spruce's bough the powder falls from: (x, row) of its snow clump
POWDER_ROW = {True: 47.0, False: 49.0}
POWDER_TOP = {}       # the top row of the snow on that bough, by column, filled in by foreground()


def foreground(im, art):
    clip = side_clip(art)
    by, ln = JAY_BOUGH[art]
    # the left spruce, with the jay's bough: a long one reaching out over the lake, snow along it
    near_spruce(im, 3.0, 63, 21 if art else 15, 301, 4.6, sun=1.0, clip=clip, extra=[(by, 2.0, ln, 0.7)],
                record=BOUGH_TOP.setdefault(art, {}))
    # the right spruce, with the bough the powder drops from, reaching left over the lake's blue shade
    near_spruce(im, 60.0, 63, 24 if art else 18, 306, 4.0, sun=0.45, clip=clip,
                extra=[(POWDER_ROW[art], 5.6, 1.0, 1.2)], record=POWDER_TOP.setdefault(art, {}))


def powder_at(art):
    """Where the clump of snow sits on the powder's bough: near its tip, on top of its snow."""
    backdrop(art)
    tops = POWDER_TOP[art]
    x = min(tops) + 1
    return x, tops[x] - 2


def powder_clump(im, art, p):
    """The clump of snow on the right spruce's bough: there until the powder drops, then built up again, a pixel at
    a time, by the fine snow sifting down."""
    px, py = powder_at(art)
    for j, (x, y, a) in enumerate(((px - 1, py + 1, 0.8), (px, py, 1.0), (px + 1, py, 1.0), (px + 2, py, 1.0),
                                   (px + 3, py + 1, 0.9), (px, py - 1, 0.6), (px + 1, py - 1, 0.9),
                                   (px + 2, py - 1, 0.7))):
        back = POWDER + 8 + 1.2 * j                    # each pixel comes back at its own pose
        if POWDER <= p < back:
            continue
        put(im, x, y, warm_snow(0.3) if x < px + 2 else ramp('co_snow', 7.8), a)


def powder(im, art, p):
    """Powder dropping off the bough's tip into the blue shade below: a loose stream two pixels wide that falls two
    and a half rows a pose, drifting a little to the left and thinning as it goes; each pixel lit once."""
    q = p - POWDER
    if not 0 <= q < 6:
        return
    px, py = powder_at(art)
    head = py + 2 + 2.5 * q
    for i in range(12):
        y = head - i * 0.8
        if y < py + 1:
            break
        x = px - 1.2 - 0.22 * (y - py) + 0.5 * math.sin(y * 0.8)
        a = (1 - i / 12) * (1 - q / 7.0)
        put(im, int(x), int(y), ramp('co_snow', 9.2), 0.95 * a)
        put(im, int(x) + 1, int(y), ramp('co_snow', 8.2), 0.6 * a)


# ---- the gray jay

JAY = {
    # perched, facing right: head up-forward, back and tail down-back; the dark cap only at the back of the head
    'sit': ['...DwW.',
            '..DDwWb',
            '.gGGww.',
            'ggGgwl.',
            'gg.ll..'],
    'hop': ['...DwW.',
            '..DDwWb',
            '.gGGww.',
            'gggGwl.',
            '...l.l.'],
    'peck': ['.......',
             '..DDw..',
             '.gGDwWb',
             'ggGgwl.',
             'g..ll..'],
    'up': ['gg......',
           '.gGG....',
           'ggGGGDwb',
           '...lwwl.'],
    'level': ['........',
              'ggGGGDwb',
              '.gGGwwl.',
              '..gg....'],
}
# steps of co_bells_jay: cap, back, shoulder and wing, belly, face, bill
JAY_LEGEND = {'D': 0.6, 'g': 3.8, 'G': 2.7, 'l': 7.0, 'w': 9.4, 'W': 10.0, 'b': 0.9}


def jay_sprite(name, facing):
    rows = JAY[name]
    if facing < 0:
        rows = [r[::-1] for r in rows]
    return rows


def jay_state(art, p):
    """(sprite, facing, x, y of its top-left) at pose p: on the bough, two hops out along it, a flutter down to the
    track, a hop along the track and a peck, a turn, and the flight back up to its place on the bough."""
    backdrop(art)

    def perch(x):                                 # on the bough, its feet in the snow
        return min(BOUGH_TOP[art].get(c, N) for c in range(x + 1, x + 5)) - 4
    bx = 9                                        # its place on the bough
    tx, ty = track_point(art, 0.30)
    tx, ty = int(round(tx)) - 3, int(round(ty)) - 4
    home = ('sit', 1, bx, perch(bx))
    seq = [home] * 6 + [
        ('hop', 1, bx + 1, perch(bx + 1) - 1), ('sit', 1, bx + 2, perch(bx + 2)), ('sit', 1, bx + 2, perch(bx + 2)),
        ('hop', 1, bx + 3, perch(bx + 3) - 1), ('sit', 1, bx + 4, perch(bx + 4)), ('sit', 1, bx + 4, perch(bx + 4)),
        ('up', 1, bx + 6, perch(bx + 4) - 2), ('level', 1, (bx + 6 + tx) // 2 + 1, (perch(bx + 4) + ty) // 2 + 1),
        ('up', 1, tx - 1, ty - 2),
        ('sit', 1, tx, ty), ('sit', 1, tx, ty), ('sit', 1, tx, ty),
        ('hop', 1, tx + 1, ty - 2), ('sit', 1, tx + 2, ty - 1),
        ('peck', 1, tx + 2, ty - 1), ('peck', 1, tx + 2, ty - 1),
        ('sit', 1, tx + 2, ty - 1), ('sit', -1, tx + 2, ty - 1),
        ('up', -1, tx, ty - 4), ('level', -1, (tx + bx) // 2 + 1, (ty + perch(bx)) // 2 - 2),
        ('up', -1, bx + 1, perch(bx) - 3),
        ('sit', -1, bx, perch(bx)), ('sit', -1, bx, perch(bx)), home, home, home]
    assert len(seq) == BEATS, len(seq)
    return seq[p]


def jay_pixels(art, p):
    name, facing, x0, y0 = jay_state(art, p)
    out = {}
    for j, row in enumerate(jay_sprite(name, facing)):
        for i, ch in enumerate(row):
            if ch in JAY_LEGEND:
                out[(x0 + i, y0 + j)] = ramp('co_bells_jay', JAY_LEGEND[ch])
    return out


def jay(im, art, p):
    pix = jay_pixels(art, p)
    for (x, y), c in pix.items():
        put(im, x, y, c)


# ---- spindrift

def plume(im, art, p):
    """A light plume of spindrift blowing off the ridge: a soft white veil from its source along the wind, thinning
    as it goes, its wisps travelling one pixel a pose. Art: off Maroon Peak's summit ridge, out over the sky to the
    right. Face: off North Maroon's lower right ridge, out into the right side column."""
    e = env(p, PLUME)
    if e <= 0:
        return
    if art:
        sx, sy, ln, rise, half = 23.0, 5.4, 17.0, -0.1, 1.1
    else:
        sx, sy, ln, rise, half = 46.0, 32.8, 11.0, -0.12, 1.5
    for y in range(N):
        for x in range(N):
            u = (x + 0.5 - sx) / ln
            if not 0 <= u <= 1.2:
                continue
            mid = sy + rise * (x + 0.5 - sx) - 1.5 * u * u
            w = half * (0.5 + 1.3 * u)
            d = abs(y + 0.5 - mid) / w
            if d > 2.2:
                continue
            wisp = 0.65 + 0.35 * math.cos(2 * math.pi * ((x - p) / 9.0 + 0.3 * (y - mid) / 3.0))
            a = math.exp(-1.6 * d * d) * smoothstep(u / 0.04 + 0.3) * (1 - smoothstep((u - 0.45) / 0.75)) * wisp * e
            a *= smoothstep((1.3 * e - u) / 0.35)                  # it lifts and streams out, and falls back
            a *= 0.75
            if not art:
                a *= 1 - CALM[y, x]
            if a > 0.03:
                put(im, x, y, mix(ramp('co_snow', 7.6), warm_snow(0.4), 0.5), round(a * 10) / 10)


# ---- one pose

_BACK = {}


def backdrop(art):
    """What never moves behind the Bells, and what stands in front of them."""
    if art in _BACK:
        return _BACK[art]
    behind = np.zeros((N, N, 3))
    sky(behind, art)
    # the front layers painted over black and over white: their coverage is what the ground changes
    lo, hi = np.zeros((N, N, 3)), np.full((N, N, 3), 255.0)
    for im in (lo, hi):
        walls(im, art)
        far_shore(im, art)
        lake(im, art)
        snowbank(im, art)
        foreground(im, art)
    mask = np.clip(1 - (hi - lo).mean(axis=2) / 255.0, 0, 1)
    front = lo / np.maximum(mask, 1e-6)[..., None]
    _BACK[art] = (behind, front, mask)
    return _BACK[art]


def frame_at(p, art):
    behind, front, mask = backdrop(art)
    im = behind.copy()
    paint_bells(im, art, p)
    plume(im, art, p)                                  # over the sky, behind the valley's sides and the spruce
    im = im + (front - im) * mask[..., None]
    powder_clump(im, art, p)
    powder(im, art, p)
    jay(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'bells')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'high blue': sky_stops(False)[:5]}, keep=keep)
    pk.finish(problems, code)
