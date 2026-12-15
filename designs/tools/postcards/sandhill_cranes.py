"""sandhill-cranes: Cranes in the Valley, a design of the Colorado series.

The picture. Dusk at the end of winter in the San Luis Valley, a wide flat valley under a huge sky. We look north
across it: the west lies to the left and the east to the right. The sky is deep high-altitude blue overhead, and low
in the west a wide band of glow runs from rose through coral and orange to a pale gold at the horizon, fading to a
soft pink toward the east. On the left the far western hills are a low, soft violet line against the glow. On the
right the long snowy Sangre de Cristo range rises out of the valley as one rugged mass, three summits along a
notched ridge, its west faces catching the last pink light above the blue shadow of the earth climbing its foot, its
east faces violet-blue. The valley floor is shallow flooded fields and patches of stubble and old snow: the water
mirrors the glow and the pink peaks near the horizon and the deep blue sky nearer us; the stubble is a dusky
rose-brown; the snow lilac. Many sandhill cranes stand in the shallows in loose groups at every depth: tiny dark
specks along the bright far water, small grey birds in the middle distance, and nearer, tall grey birds with long
legs and necks, a rusty tinge on their grey bodies, a muted red crown, their west sides lit by the glow and their
reflections faint in the water. A long loose skein of cranes glides high in the sky. No people, no signs, no
lettering.

Something alive. The skein glides down out of the sky in stages, the far birds settling into the far fields among
their kind, three nearer birds coming in with wings raised and long legs dangling, landing with their wings up, then
folding them and walking off to the right to join the flock beyond. Two cranes in the near group dance: a bow, a hop
with their wings half open, and back. The reflections in the water mirror the landing birds. The glow deepens and
reddens, and the earth's shadow climbs the range until only its summits hold the pink, then the light eases back.
Over the quiet poses a fresh skein glides in from the west edge to the first skein's place.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the cranes standing, the skein high, the first glow. The
glow deepens and eases back (DEEPEN); the skein descends (`skein_states`); the landers land, fold and walk out
(LANDERS); the pair dances (DANCE); a new skein glides in (`skein_states`). Then everything is as in frame 0. Every
crane is a fixed hand-drawn sprite (CRANES), mirrored for direction and never rotated; the flying ones are drawn in
side or three-quarter views with angled wings so that none makes a cross, and no crane has an eye pixel.

The ramps added to the series' (co_sky, co_alpenglow, co_snow, co_rock, co_spruce, co_ice, warm_snow(), sun_snow(),
copied from maroon_bells_snow.py):

    co_cranes_glow     the dusk glow low in the west: violet, rose, coral, orange, a pale gold
    co_cranes_water    the flooded fields' own tint: deep blue, blue-violet, lilac, a dusky rose
    co_cranes_stubble  harvested fields at dusk: near-black plum, rose-brown, a warm tan where the glow touches
    co_cranes_grey     the cranes' plumage: slate, grey, a pale warm grey
    co_cranes_rust     the rusty tinge on their backs and wings

The range is drawn once in a frame of its own (art-space, `range_at`) and sampled through each version's placement
(PLACE), so the face's lower range keeps the same ridges. Each still pixel has two colours, in the first glow and in
the deepened glow; a pose mixes them by how far the glow has deepened, in eighths, on the beat.

The face. The clock and the date sit on the still deep-blue sky in the series' warm white and pink pair. The range
lies low, its summits under row 30; the light never changes above row 28 and eases in below it across the whole
width (calm_zone), so no box shows. The skein
glides in the left side column and comes down there, then across the valley below the range's summits.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, hexc, smoothstep  # noqa: E402

SLUG = 'sandhill-cranes'
FRAMES, SPEED = 48, 200
META = {"title": "Cranes in the Valley", "category": "nature",
        "description": "Sandhill cranes glide down at dusk into the flooded fields of the San Luis Valley, the "
                       "water glowing with the sunset and the snowy Sangre de Cristo range pink behind. "
                       "#colorado #cranes #pixelart"}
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
    # the dusk glow low in the west: violet, rose, coral, orange, a pale gold
    'co_cranes_glow': pk.make_ramp(['#2A2068', '#55307E', '#8E3C80', '#C8507C', '#EE6E72', '#FF9466', '#FFB866',
                                    '#FFD68A', '#FFEEBE']),
    # the flooded fields' own tint: deep blue, blue-violet, lilac, a dusky rose
    'co_cranes_water': pk.make_ramp(['#0A1240', '#16205E', '#26327E', '#3E4496', '#62569E', '#8C649C',
                                     '#B87490', '#E08C84']),
    # harvested fields at dusk: near-black plum, rose-brown, a warm tan where the glow touches
    'co_cranes_stubble': pk.make_ramp(['#1A1226', '#2C1C32', '#42283C', '#5C3644', '#78464C', '#965A54',
                                       '#B47460', '#D29470']),
    # the cranes' plumage: slate, grey, a pale warm grey
    'co_cranes_grey': pk.make_ramp(['#1A1724', '#2C2836', '#433E4C', '#5C5664', '#78717C', '#958D96',
                                    '#B2AAB0', '#D0C8CA', '#ECE6E4']),
    # the rusty tinge on their backs and wings
    'co_cranes_rust': pk.make_ramp(['#2E1C22', '#4E2C2C', '#704036', '#905844', '#AE7656', '#C8966E']),
})

_RAMPS = {}


def R(name, step):
    """A ramp's colour at a fractional step, as a float RGB array."""
    if name not in _RAMPS:
        _RAMPS[name] = np.array([pk.rgb(c) for c in pk.paint_kit.RAMPS[name]], float)
    r = _RAMPS[name]
    s = max(0.0, min(len(r) - 1.0, step))
    i = min(len(r) - 2, int(s))
    return r[i] + (r[i + 1] - r[i]) * (s - i)


def lerp(a, b, t):
    return a + (b - a) * t


def arr(c):
    return np.array(pk.rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def vn(x, y, scale=4.0, seed=0):
    return pk.vnoise(x, y, scale, seed)


def luma(c):
    return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def warm_snow(t):
    """Snow in the sun, t 0..1: a cool white, through alpenglow pink, to a peach-gold cream. Mixed along the series'
    own ramps, so it never passes through olive or grey."""
    if t < 0.5:
        return lerp(R('co_snow', 9.2), R('co_alpenglow', 6.6), t * 2)
    return lerp(R('co_alpenglow', 6.6), R('co_alpenglow', 8.6), (t - 0.5) * 2)


def sun_snow(t):
    """Sunlit snow on the ground, t 0..1: from the blue at a shadow's edge, through lilac-pink, to a warm cream."""
    mid = lerp(R('co_snow', 8.4), R('co_alpenglow', 6.4), 0.4)
    if t < 0.5:
        return lerp(R('co_snow', 6.0), mid, t * 2)
    return lerp(mid, R('co_alpenglow', 8.2), (t - 0.5) * 2)


def calm_zone(x, y):
    """On the face, where the light may not change: the whole sky down to row 27, easing to nothing by row 33, so
    the light never changes beside the clock and no edge of a box shows in the side columns."""
    return 1 - smoothstep((y - 27.5) / 5.5)


CALM = np.array([[calm_zone(x, y) for x in range(N)] for y in range(N)])

# ---- the story, by pose (32 a loop)

DEEPEN = ((7, 15), (21, 29))       # the glow deepens, holds, and eases back
DANCE = 15                         # the first pose of the pair's dance (seven poses)


def env(p, span):
    return pk.hold(p, BEATS, *span)


def deep_at(p):
    """How far the glow has deepened at pose p, in eighths."""
    return round(env(p, DEEPEN) * 8) / 8


# ---- the valley's horizon and depth

HORIZON = {True: 38, False: 43}     # the first row of the valley floor


def depth_row(art, t):
    """The row of a point on the valley floor at depth t: 0 at the horizon, 1 at the panel's bottom edge."""
    h = HORIZON[art]
    return h + t * (63.6 - h)


# ---- sky: deep blue overhead, the glow low in the west

def sky_rgb(art, x, y, deep):
    """The sky at a pixel, by its height above the horizon (r rows): deep blue overhead, paling a little toward the
    horizon; the glow a wide band low down, strongest in the west (left), a soft pink toward the east. Deepened, the
    band is a little lower and redder and the blue above it a little darker."""
    r = HORIZON[art] - y - 0.5
    east = smoothstep((x - 30.0) / 30.0)
    blue = R('co_sky', 3.9 - 1.8 * smoothstep(r / 36.0) - 1.1 * east * (1 - smoothstep(r / 24.0)) - 0.35 * deep)
    west = 0.42 + 0.58 * smoothstep((44.0 - x) / 44.0)
    reach = 12.5 - 1.0 * deep
    v = math.exp(-max(0.0, r / reach) ** 1.5)
    g = v * west
    step = 1.0 + 7.6 * g ** 1.25 - 1.4 * deep * g * (1 - 0.5 * v)
    a = smoothstep(min(1.0, g * (1.9 + 0.5 * deep)))
    return lerp(blue, R('co_cranes_glow', step), a)


def sky_stops(art):
    """The face's ground behind the clock (column 32), for the text's contrast check."""
    return [(y, hexc(sky_rgb(art, 32, y, 0.0))) for y in range(0, 30, 4)]


# ---- the far western hills: a low soft line against the glow

def west_hills(x):
    """The height in rows of the far hills above the horizon at column x, 0 where they end."""
    h = (1.4 + 1.3 * math.exp(-((x - 7) / 6.0) ** 2) + 0.8 * math.exp(-((x - 17) / 4.5) ** 2)
         + 0.5 * (vn(x, 0, 3.0, 11) - 0.5))
    return h * (1 - smoothstep((x - 20.0) / 8.0))


# ---- the Sangre de Cristo range, in art-space (horizon at BASE_A) and placed in each version

BASE_A = 38.0
# (scale across, scale up, art-space column at the panel's middle, the horizon row on the panel)
PLACE = {True: dict(sx=1.0, sy=1.0, cx=32.0, base=38.0), False: dict(sx=1.0, sy=0.8, cx=32.0, base=43.0)}

# the skyline, left to right: a long stepped slope out of the valley, a first summit, a notched ridge, the highest
# summit, a third, and a ridge falling in steps off the right edge
CREST = [(3.0, 38.6), (6.0, 37.4), (8.0, 36.8), (11.0, 35.2), (13.0, 35.6), (15.5, 33.6), (17.0, 33.9),
         (19.0, 32.2), (21.0, 31.0), (22.5, 31.4), (24.0, 29.6), (26.0, 28.2), (27.2, 28.6), (28.6, 26.8),
         (30.0, 25.6), (31.2, 26.2), (32.4, 27.6), (33.4, 27.1), (34.8, 28.4), (36.0, 27.6), (37.4, 26.0),
         (38.6, 24.6), (39.6, 23.2), (40.6, 22.6), (41.6, 23.0), (42.6, 24.4), (43.6, 24.0), (44.8, 25.6),
         (46.0, 26.4), (47.2, 25.2), (48.4, 24.2), (49.4, 24.0), (50.4, 24.8), (51.6, 26.4), (53.0, 27.2),
         (54.2, 26.6), (55.6, 27.8), (57.0, 28.8), (58.4, 28.2), (60.0, 29.6), (62.0, 30.4), (65.0, 31.0)]
SUMMITS = (30.0, 40.6, 49.4)
# the faces' edges below the summits and lesser tops: spurs coming toward us; left of a spur the face turns to the
# west and the glow, right of it into shade, until a gully, past which the next west face begins
EDGES = [('spur', 30.0, 25.6, 33.0), ('gully', 34.8, 28.4, 36.0), ('spur', 40.6, 22.6, 45.0),
         ('gully', 46.0, 26.4, 46.5), ('spur', 49.4, 24.0, 54.0), ('gully', 57.0, 28.8, 57.5)]


def crest(xa):
    for (x0, y0), (x1, y1) in zip(CREST, CREST[1:]):
        if x0 <= xa <= x1:
            top = y0 + (y1 - y0) * (xa - x0) / (x1 - x0)
            break
    else:
        top = CREST[0][1] if xa < CREST[0][0] else CREST[-1][1]
    rag = min(1.0, min(abs(xa - s) for s in SUMMITS) / 3.0)
    return top + rag * 0.9 * (vn(xa, 3, 1.1, 12) - 0.5)


def edge_x(i, ya):
    kind, tx, ty, bx = EDGES[i]
    t = (ya - ty) / (BASE_A - ty)
    return tx + (bx - tx) * t + 0.8 * (vn(ya, i, 3.5, 21 + i) - 0.5) * min(1.0, (ya - ty) / 4)


def facing(xa, ya):
    """How much a face looks west toward the glow, 0 (away) .. 1 (toward)."""
    best = None
    for i, (kind, tx, ty, bx) in enumerate(EDGES):
        if ya < ty:
            continue
        ex = edge_x(i, ya)
        if ex <= xa and (best is None or ex > best[0]):
            best = (ex, kind)
    if best is None:
        return 1.0
    d = xa - best[0]
    if best[1] == 'gully':
        return smoothstep((d - 0.2) / 1.4)
    return 1 - smoothstep((d + 0.3) / 1.0)


def shadow_line(deep):
    """The art-space row the earth's shadow has climbed to on the range: below it the range is in blue dusk."""
    return 30.5 - 4.5 * deep


def range_at(xa, ya, deep):
    """The range at an art-space point: None in the sky, else its colour. Snow lies deep over it, broken by thin
    rock ribs running down the fall line from below the crest; the west faces are pink above the earth's shadow and
    lilac-blue below it, the east faces violet-blue; the lower slopes are a dark blue band of foothills, all a
    little hazed by distance."""
    top = crest(xa)
    if ya < top:
        return None
    lit = (0.3 + 0.7 * facing(xa, ya)) * (0.7 + 0.3 * smoothstep((vn(xa * 1.4, ya, 2.2, 77) - 0.25) / 0.5))
    below = ya - top
    # rock ribs: thin broken streaks down the fall line, leaning out from the summits, starting below the crest
    lean = 0.55 * math.tanh((xa - 40.0) / 8.0)
    u = xa - lean * (ya - 22.0)
    rib = vn(u * 1.3, ya * 0.18, 1.0, 31) + 0.3 * (vn(u * 2.0, ya * 0.5, 1.0, 32) - 0.5)
    rock = smoothstep((rib - 0.66 + 0.006 * below) / 0.06) * smoothstep((below - 2.0) / 2.0)
    foot = smoothstep((ya - 34.6 - 1.6 * (vn(xa, 0, 5.0, 33) - 0.5)) / 2.2)   # the dark foothills
    sun = lit * (1 - smoothstep((ya - shadow_line(deep) - 1.5 * (vn(xa, 1, 4.0, 34) - 0.5)) / 2.0))
    hi = 1 - smoothstep((ya - 22.0) / 9.0)
    snow_sun = lerp(R('co_alpenglow', 3.9 + 1.4 * hi), R('co_alpenglow', 3.2 + 1.0 * hi), 0.6 * deep)
    snow_dusk = lerp(R('co_snow', 5.0 + 0.6 * lit), R('co_alpenglow', 3.4), 0.22 * lit)
    snow_shade = lerp(R('co_snow', 3.9), R('co_cranes_glow', 1.6), 0.3)
    rib_sun = lerp(R('co_alpenglow', 2.4), R('co_cranes_glow', 2.0), 0.4)
    rib_shade = lerp(R('co_snow', 2.4), R('co_cranes_glow', 1.0), 0.4)
    snow = lerp(lerp(snow_shade, snow_dusk, lit), snow_sun, sun)
    rk = lerp(rib_shade, rib_sun, sun)
    c = lerp(snow, rk, rock * 0.7)
    c = lerp(c, lerp(R('co_snow', 1.9), R('co_cranes_glow', 0.8), 0.4), foot * 0.85)
    return c


# ---- the still picture: sky, hills, range and the valley floor, in the first and the deepened glow

def to_art(art, x, y):
    pl = PLACE[art]
    return pl['cx'] + (x - pl['cx']) / pl['sx'], BASE_A - (pl['base'] - y) / pl['sy']


SS = 3


def above_layer(art, deep):
    """Everything above the horizon: the sky, the western hills and the range, supersampled."""
    h = HORIZON[art]
    im = np.zeros((N, N, 3))
    for y in range(N):
        for x in range(N):
            if y >= h:
                continue
            acc = np.zeros(3)
            for j in range(SS):
                for i in range(SS):
                    fx, fy = x + (i + 0.5) / SS, y + (j + 0.5) / SS
                    xa, ya = to_art(art, fx, fy)
                    c = range_at(xa, ya, deep)
                    if c is None:
                        if h - fy < west_hills(fx):
                            c = lerp(lerp(R('co_cranes_glow', 1.0), R('co_snow', 1.2), 0.5),
                                     sky_rgb(art, fx, fy, deep), 0.25)
                        else:
                            c = sky_rgb(art, fx, fy, deep)
                    acc += c
            im[y, x] = acc / SS / SS
    return im


# the dry ground among the flooded fields: long low strips of stubble and old snow lying across the valley, (depth of
# their middle, depth across, first and last column, kind, seed); their ends and edges are ragged
STRIPS = [(0.13, 0.07, 30.0, 70.0, 'stubble', 1), (0.22, 0.07, -6.0, 13.0, 'snow', 2),
          (0.27, 0.06, 44.0, 70.0, 'snow', 3),
          (0.49, 0.09, -6.0, 8.0, 'stubble', 5)]


def ground_kind(art, x, y):
    """What the valley floor is at a pixel, 'water', 'stubble' or 'snow', and how far it is (0 at the horizon .. 1
    at the bottom edge)."""
    h = HORIZON[art]
    t = (y + 0.5 - h) / (64.0 - h)
    for tc, th, x0, x1, kind, sd in STRIPS:
        w = 1.6 * th * (0.7 + 0.6 * vn(x, sd, 5.0, 60 + sd))
        edge = tc + 0.6 * th * (vn(x, sd, 6.0, 70 + sd) - 0.5)
        if abs(t - edge) > w / 2:
            continue
        ends = 3.0 * (vn(t * 40, sd, 2.0, 80 + sd) - 0.5)
        if x0 + ends <= x <= x1 + ends:
            return kind, t
    return 'water', t


def ground_layer(art, deep, above):
    """The valley floor below the horizon: the flooded fields mirror what stands above the horizon (one mirror for
    all of them, about the range's foot), mixed into the water's own tint, darker and bluer toward us; the stubble a
    dusky rose-brown in rows that catch the glow; old snow lilac; a darker 1 px bank where water meets dry ground."""
    h = HORIZON[art]
    im = np.zeros((N, N, 3))
    kinds = {}
    for y in range(h, N):
        for x in range(N):
            kind, t = ground_kind(art, x, y)
            kinds[(x, y)] = kind
            if kind == 'water':
                my = 2 * h - 1 - y
                src = above[my, x] if my >= 0 else above[0, x]
                tint = R('co_cranes_water', 3.0 + 2.0 * (1 - t) + 0.6 * (luma(src) / 255.0))
                c = lerp(src, tint, 0.25 + 0.35 * t)
            elif kind == 'stubble':
                west = smoothstep((40.0 - x) / 40.0)
                row = vn(x * 0.5, y * 2.0, 1.5, 51)
                step = 4.6 + 1.6 * west + 1.0 * (row - 0.5) - 0.6 * deep
                c = R('co_cranes_stubble', step)
            else:
                lit = 0.5 + 0.5 * smoothstep((44.0 - x) / 44.0)
                c = lerp(lerp(R('co_snow', 4.2 + 1.2 * lit), R('co_alpenglow', 4.4), 0.25 + 0.15 * lit),
                         R('co_cranes_water', 3.0), 0.25 * t)
            # the near water to the east lies in the dusk: it mirrors the deep blue overhead and darkens toward the
            # lower right
            dusk = smoothstep((x - 20.0) / 40.0) * smoothstep((t - 0.3) / 0.6)
            im[y, x] = lerp(c, R('co_cranes_water', 0.6), 0.75 * dusk)
    # the banks: dry ground lying just above (beyond) water darkens to a 1 px edge; water just beyond dry ground
    # has a thin pale line at its far edge
    out = im.copy()
    for y in range(h + 1, N):
        for x in range(N):
            if kinds[(x, y)] == 'water' and kinds[(x, y - 1)] != 'water':
                out[y - 1, x] = lerp(im[y - 1, x], R('co_cranes_stubble', 2.0), 0.35)
    return out, kinds


_STILL = {}


def still(art, deep):
    key = (art, deep)
    if key not in _STILL:
        above = above_layer(art, deep)
        ground, kinds = ground_layer(art, deep, above)
        h = HORIZON[art]
        im = above.copy()
        im[h:] = ground[h:]
        _STILL[key] = (im, kinds)
    return _STILL[key]


# ---- the cranes: fixed hand-drawn sprites, facing right, mirrored for left, never rotated

CRANES = {
    # near cranes, 13 rows: a small head with a pointed bill and the crown, a long thin S-curved neck rising from the
    # front of a slim tilted body, the rusty back, and long thin legs with a gap between them
    'stand': ['....hc..',
              '....hbb.',
              '....n...',
              '...n....',
              '...n....',
              '....n...',
              '.rrGn...',
              'dGGGGg..',
              '.dggg...',
              '..k.k...',
              '..k.k...',
              '..k.k...',
              '.k..k...'],
    'alert': ['...hc...',
              '...hbb..',
              '...n....',
              '...n....',
              '....n...',
              '....n...',
              '.rrGn...',
              'dGGGgg..',
              '.dggg...',
              '..k.k...',
              '..k.k...',
              '..k..k..',
              '..k..k..'],
    # feeding: the neck angled forward and down, the bill to the water
    'feed': ['.........',
             '.........',
             '.........',
             '.........',
             '.........',
             '.rrG.....',
             'dGGGGn...',
             '.dggg.n..',
             '..k.k..n.',
             '..k.k...h',
             '..k.k...b',
             '..k.k....',
             '.k..k....'],
    # the dance: a bow with the wings lifting, the wings half open, a hop with the legs hanging
    'bow': ['.........',
            '.........',
            '.........',
            '.........',
            'WW.......',
            'WWWG.....',
            '.WGGGn...',
            'drggg.n..',
            '.dgg...n.',
            '..k.k...h',
            '..k.k...b',
            '..k.k....',
            '.k..k....'],
    'spread': ['.....hc.',
               '.....hbb',
               'WW...n..',
               'WWW.n...',
               '.WWWn...',
               '..WWn...',
               '.rWGn...',
               'dGGGGg..',
               '.dggg...',
               '..k.k...',
               '..k.k...',
               '..k.k...',
               '.k..k...'],
    'hop': ['.....hc.',
            '.....hbb',
            'WW...n..',
            'WWW.n...',
            '.WWWn...',
            '..WWn...',
            '.rWGn...',
            'dGGGGg..',
            '.dggg...',
            '..k.k...',
            '..k..k..',
            '...k..k.',
            '........'],
    # landing: both wings swept up and back, braking, the body tilted up, the long legs reaching forward
    'land': ['W........',
             'WW.......',
             '.WW......',
             '.WWW...hc',
             '..WWW.nhb',
             '...WWLn..',
             '..dGGGg..',
             '...dgg...',
             '....k.k..',
             '....k..k.',
             '.....k..k',
             '.........',
             '.........'],
    'fold': ['.....hc.',
             '.....hbb',
             '.....n..',
             '.W..n...',
             '.WW.n...',
             '..WWn...',
             '.rWGn...',
             'dGGGGg..',
             '.dggg...',
             '..k.k...',
             '..k.k...',
             '..k.k...',
             '.k..k...'],
    'walk': ['....hc..',
             '....hbb.',
             '....n...',
             '...n....',
             '...n....',
             '....n...',
             '.rrGn...',
             'dGGGGg..',
             '.dggg...',
             '..k.k...',
             '..k..k..',
             '.k...k..',
             '.k....k.'],
    # gliding in, nearer: the neck stretched forward, the legs trailing, the wings raised back in a V seen from the
    # side, or swept down
    'glide': ['..W.......',
              '...WW.....',
              '....WW....',
              'kkdGGGgnhb'],
    'glide2': ['kkdGGGgnhb',
               '....WW....',
               '...WW.....'],
    # cranes in the middle distance, 7 rows, upright
    'm_stand': ['..hb',
                '..n.',
                '..n.',
                '.Gn.',
                'dgg.',
                '.k.k',
                '.k.k'],
    'm_alert': ['.hb',
                '.n.',
                '.n.',
                'Gn.',
                'gg.',
                'k.k',
                'k.k'],
    # far cranes: a 2 px upright tick with the head a pixel to one side
    'f_tick': ['.y',
               'x.',
               'x.'],
    'f_low': ['y.',
              'x.',
              'x.'],
    # the skein: gliding cranes 6-7 px long, the wings bowed or angled, a short neck forward (right) and the legs
    # trailing behind (left)
    's_bow': ['..xxx..',
              '.x...xx',
              'y......'],
    's_angle': ['...x...',
                '.xx.xxx',
                'y......'],
    's_bow6': ['..xx..',
               '.x..xx',
               'y.....'],
    's_angle6': ['..x...',
                 '.x.xxx',
                 'y.....'],
}

# each sprite's foot row (how far its feet sit below its top row) and the column of its feet
FOOT = {k: len(v) for k, v in CRANES.items()}


def crane_colours(kind, bg_luma):
    """The legend's colours. Near and mid cranes: grey with a rusty tinge, the west side lit warm by the glow, a
    muted red crown, a dark slate bill and legs. Far specks and the skein: one tone, dark against the bright glow
    and water, a pale lilac-grey against the deep blue sky."""
    if kind in ('far', 'sky'):
        if bg_luma > 105:
            c = R('co_cranes_grey', 1.4)
        if bg_luma <= 105:
            c = R('co_cranes_grey', 0.6) if bg_luma > 70 else lerp(R('co_cranes_grey', 5.6), R('co_alpenglow', 4.0), 0.2)
        return {'x': c, 'y': c}
    if kind == 'mid':
        return {
            'h': R('co_cranes_grey', 5.4), 'n': R('co_cranes_grey', 4.2), 'b': R('co_cranes_grey', 1.4),
            'G': R('co_cranes_grey', 4.0), 'g': R('co_cranes_grey', 3.0), 'd': R('co_cranes_grey', 1.8),
            'k': R('co_cranes_grey', 1.2), 'W': R('co_cranes_grey', 3.6), 'L': R('co_cranes_grey', 4.8),
            'c': R('co_cranes_grey', 4.4), 'r': R('co_cranes_rust', 1.6)}
    mid = False
    return {
        'h': R('co_cranes_grey', 6.6 if not mid else 5.8),
        'c': lerp(R('co_alpenglow', 1.6), R('co_cranes_rust', 2.0), 0.35),
        'b': R('co_cranes_grey', 1.6),
        'n': R('co_cranes_grey', 5.2 if not mid else 4.6),
        'L': lerp(R('co_cranes_grey', 6.4), R('co_alpenglow', 4.6), 0.25),
        'G': R('co_cranes_grey', 4.8 if not mid else 4.2),
        'g': R('co_cranes_grey', 3.8 if not mid else 3.4),
        'r': lerp(R('co_cranes_rust', 3.0), R('co_cranes_grey', 3.6), 0.35),
        'd': R('co_cranes_grey', 2.4),
        'k': R('co_cranes_grey', 1.4),
        'W': lerp(R('co_cranes_grey', 5.4), R('co_cranes_rust', 3.4), 0.25),
        'x': R('co_cranes_grey', 2.0),
    }


def sprite_rows(name, facing):
    rows = CRANES[name]
    return rows if facing > 0 else [r[::-1] for r in rows]


def sprite_kind(name):
    if name.startswith('f_'):
        return 'far'
    if name.startswith('s_'):
        return 'sky'
    if name.startswith('m_'):
        return 'mid'
    return 'near'


def draw_crane(im, art, name, facing, x, foot, kinds, refl=True, water_foot=None, shade=1.0):
    """A crane with its feet at row `foot` (its top row foot - len + 1) and its left edge at x; its reflection laid
    faintly in the water below the row it stands at (water_foot), mirrored about that row."""
    rows = sprite_rows(name, facing)
    top = foot - len(rows) + 1
    kind = sprite_kind(name)
    wf = foot if water_foot is None else water_foot
    pix = []
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            pix.append((x + i, top + j, ch))
    if not pix:
        return
    bgl = np.mean([luma(im[min(N - 1, max(0, py)), min(N - 1, max(0, px))]) for px, py, _ in pix])
    cols = crane_colours(kind, bgl)
    if refl and kind != 'sky':
        for px, py, ch in pix:
            ry = 2 * wf + 1 - py
            if 0 <= px < N and 0 <= ry < N and kinds.get((px, ry)) == 'water' and (ry - wf) % 3 != 0:
                a = 0.26 * max(0.0, 1 - (ry - wf) / 10.0)
                put(im, px, ry, lerp(cols[ch], R('co_cranes_water', 1.0), 0.45), a)
    for px, py, ch in pix:
        put(im, px, py, cols[ch] * shade, 0.55 if ch == 'y' else 1.0)


# ---- the standing cranes: (column, depth 0..1, sprite, facing), in loose groups at every depth

def _flock():
    """The cranes standing in the water, in a few loose groups at different depths with open water between them."""
    out = []
    rnd = random.Random(7)
    # far: two small groups of upright ticks
    for x, t in ((6, 0.05), (9, 0.11), (14, 0.07), (17, 0.14), (22, 0.06),
                 (46, 0.1), (50, 0.06), (57, 0.13)):
        out.append((x, t, rnd.choice(['f_tick', 'f_tick', 'f_low']), rnd.choice((1, -1))))
    # the middle distance: one loose group
    for x, t, s_, f in ((26, 0.34, 'm_stand', 1), (33, 0.39, 'm_alert', 1), (36, 0.3, 'm_stand', -1),
                        (43, 0.36, 'm_stand', 1)):
        out.append((x, t, s_, f))
    # near, in the left group with the dancing pair
    for x, t, s_, f in ((0, 0.68, 'stand', 1), (26, 0.78, 'feed', -1)):
        out.append((x, t, s_, f))
    return out


FLOCK = _flock()
# the dancing pair, in the near left group: (column, depth, facing)
DANCERS = [(9, 0.96, 1), (16, 0.92, -1)]
DANCE_SEQ = [('bow', 'stand'), ('spread', 'bow'), ('hop', 'spread'), ('spread', 'hop'), ('hop', 'spread'),
             ('spread', 'bow'), ('stand', 'stand')]
DANCE_LIFT = {'hop': 2}


def standing(im, art, p, kinds):
    for x, t, s, f in sorted(FLOCK, key=lambda c: c[1]):
        foot = int(round(depth_row(art, t)))
        draw_crane(im, art, s, f, x, foot, kinds)
    q = p - DANCE
    for i, (x, t, f) in enumerate(DANCERS):
        s = DANCE_SEQ[q][i] if 0 <= q < len(DANCE_SEQ) else 'stand'
        foot = int(round(depth_row(art, t)))
        draw_crane(im, art, s, f, x, foot - DANCE_LIFT.get(s, 0), kinds, water_foot=foot)


# ---- the skein: cranes gliding high, descending in stages, landing; and a fresh skein gliding in

# frame 0's skein, each bird's (left column, row of its lowest pixel): art, a long loose line high in the sky with two
# stragglers below it; face, a few at uneven heights in the two side columns beside the clock, the rest still above
# the panel's top edge, gliding into view in turn
SKY_A = {True: [(2, 12), (9, 8), (16, 13), (21, 5), (28, 9), (34, 4), (40, 8), (46, 3), (51, 7), (10, 17),
                (31, 15)],
         False: [(0, 4), (3, 11), (1, 17), (3, 24), (2, -6), (1, -12), (56, 7), (57, 15), (55, 22), (56, -5),
                 (57, -12)]}
# each bird's length in the sky (7 or 6), and when it sets off (pose) and how long it glides (poses)
SKY_SIZE = [7, 7, 6, 7, 6, 7, 7, 6, 7, 6, 7]
DEPART = {True: [6, 5, 7, 3, 6, 4, 5, 3, 4, 8, 7], False: [9, 7, 5, 3, 11, 13, 4, 6, 8, 10, 12]}
GLIDE = [11, 11, 10, 10, 11, 11, 10, 11, 10, 9, 10]
# the three that come in near and land: bird -> (landing column, depth)
LANDERS = {3: (44, 0.50), 6: (52, 0.84), 8: (57, 0.62)}
# the far ones settle among the far specks: bird -> the column they aim for
FAR_AIM = {0: 6, 1: 9, 2: 22, 4: 17, 5: 46, 7: 57, 9: 14, 10: 50}
FAR_AIM_FACE = {0: 6, 1: 9, 2: 14, 4: 22, 5: 46, 7: 50, 9: 17, 10: 57}
REENTER = 20                      # the first pose a fresh skein may glide in from the edge


def far_specks():
    return [c for c in FLOCK if c[2].startswith('f_')]


def far_spot(art, b):
    """The far speck a far bird settles on: (column, foot row, sprite, facing)."""
    aim = (FAR_AIM if art else FAR_AIM_FACE)[b]
    x, t, sp, f = min(far_specks(), key=lambda c: abs(c[0] - aim) + 40 * c[1])
    return x, int(round(depth_row(art, t))), sp, f


def landing(art, b):
    if b in LANDERS:
        x, t = LANDERS[b]
        return x, int(round(depth_row(art, t)))
    x, foot, _, _ = far_spot(art, b)
    return x, foot


def glide_point(art, b, u):
    """Where bird b is (left column, lowest row) at progress u 0..1 of its descent. Art: straight across, the height
    falling in stages (a long drop, a level glide, a last drop). Face: down its side column to below row 30, then
    across to its landing place."""
    (ax, ay), (bx, by) = SKY_A[art][b], landing(art, b)
    if art:
        y = ay + (by - ay) * (0.55 * smoothstep(u / 0.45) + 0.45 * smoothstep((u - 0.6) / 0.4))
        return ax + (bx - ax) * u, y
    cy = 29.5 + (b * 5) % 8
    u1 = 0.4
    if u < u1:
        return ax, ay + (cy - ay) * smoothstep(u / u1)
    v = (u - u1) / (1 - u1)
    return ax + (bx - ax) * v, cy + (by - cy) * v


def sky_sprite(b, p, art=True):
    """A gliding crane's shape at pose p: the wings bowed, now and then angled, each bird on its own phase."""
    big = SKY_SIZE[b] == 7
    if (p + 2 * b) % 5 == 0:
        return 's_angle' if big else 's_angle6'
    return 's_bow' if big else 's_bow6'


def skein_states(art, b, p):
    """Bird b at pose p: a list of (sprite, facing, left column, lowest row, the row it mirrors about or None). It
    holds frame 0's place, glides down, and then is not seen (settled into a far speck) or, a lander, lands, folds
    its wings and walks off the panel; from REENTER its place in the fresh skein glides in, the whole skein moving
    as one, to frame 0's place."""
    d, g = DEPART[art][b], GLIDE[b]
    a = d + g
    ax, ay = SKY_A[art][b]
    face = 1
    out = []
    if p >= REENTER:
        u = (p - REENTER + 1) / (BEATS - REENTER + 1)
        ex, ey = (ax - 50, ay + 8) if art else (ax, ay - 30)
        out.append((sky_sprite(b, p, art), face, round(ex + (ax - ex) * u), round(ey + (ay - ey) * u), None))
    if p <= d:
        return [(sky_sprite(b, p, art), face, ax, ay, None)]
    if p < a:
        u = (p - d) / g
        x, y = glide_point(art, b, u)
        x, y = round(x), round(y)
        if b in LANDERS:
            foot = landing(art, b)[1]
            if u < 0.5:
                out.append((sky_sprite(b, p, art), face, x, y, None))
            else:
                out.append((('glide' if p % 2 else 'glide2'), face, x, y, (foot if foot - y < 9 else None)))
        else:
            # coming in over the far flock, a level line: a V over a standing bird would make an X
            out.append((sky_sprite(b, p, art), face, x, y, None))
        return out
    if b not in LANDERS:
        return out
    lx, foot = landing(art, b)
    q = p - a
    if q < 2:
        out.append(('land', face, lx, foot - 1 + q, foot))
    elif q < 4:
        out.append(('fold', face, lx, foot, foot))
    elif q < 5:
        out.append(('stand', face, lx, foot, foot))
    else:
        x = lx + 2 * (q - 4)
        if x < N:
            out.append((('walk' if q % 2 else 'stand'), face, x, foot, foot))
    return out


def box(name, x, y):
    rows = CRANES[name]
    return x, y - len(rows) + 1, x + len(rows[0]) - 1, y


def apart(states):
    """Push flying birds that would touch apart: a later one drops two rows at a time until a clear pixel lies
    between them, so that no two tiny shapes join into a letter or a face."""
    out = []
    for name, f, x, y, wf in sorted(states, key=lambda st: (st[3], st[2])):
        if wf is None:
            for _ in range(4):
                x0, y0, x1, y1 = box(name, x, y)
                if not any(x0 <= bx1 + 1 and bx0 <= x1 + 1 and y0 <= by1 + 1 and by0 <= y1 + 1
                           for (bx0, by0, bx1, by1) in (box(n, a, b) for n, _, a, b, w in out if w is None)):
                    break
                y += 2
        out.append((name, f, x, y, wf))
    return out


def skein(im, art, p, kinds):
    states = apart([st for b in range(len(SKY_A[art])) for st in skein_states(art, b, p)])
    for name, f, x, y, wf in sorted(states, key=lambda st: st[3]):
        draw_crane(im, art, name, f, x, y, kinds, refl=wf is not None, water_foot=wf)


# ---- one pose

def base_at(art, p):
    d = deep_at(p)
    a, kinds = still(art, 0.0)
    b, _ = still(art, 1.0)
    im = a + (b - a) * d
    if not art:
        im = im + (a - im) * CALM[..., None]
    return im, kinds


def frame_at(p, art):
    im, kinds = base_at(art, p)
    im = im.copy()
    standing(im, art, p, kinds)
    skein(im, art, p, kinds)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'cranes')


if __name__ == '__main__':
    keep = {hexc(sky_rgb(False, 32, y, 0.0)) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk blue': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
