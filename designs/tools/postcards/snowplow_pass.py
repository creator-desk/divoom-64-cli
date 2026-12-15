"""snowplow-pass: Over the Pass, a design of the Colorado series.

The picture. Dawn on a high Colorado pass, just after a night's storm. The sky clears to the deep blue of high altitude,
soft clouds drifting off it, lit cream and pink on their tops, lilac underneath. Above the pass rises one rugged mass
of snowy granite: a long notched skyline with a sharp main summit right of centre and a lower one on the left, the
faces toward the low sun on the left lit warm pink-cream, the faces turned away in clear blue, dark ribs of rock
running down the steep upper slopes, and below them broad high snowfields. A road switchbacks up the pass beneath them:
a lower leg climbing from the left edge to a hairpin on the right, hidden behind two big near spruce, and an upper
leg running back left under the snowfields to the col. A third big spruce stands near on the left, where the lower
leg comes in. Each leg is a shelf cut into
deep fresh snow: a blue cut bank above, a narrow road, a rounded berm along its outer edge. Tall thin snow stakes with
orange tips stand along the inner edge, spaced unevenly. The spruce are Engelmann spruce, deep green, narrow, ragged
and a little leaning, each loaded with snow in its own uneven way, in groups; a small group stands above the lower
leg, and the near ones carry heavy cushions of snow. Rounded drifts lie along the bottom, lit warm on their tops and blue in their hollows.

The plow. A big snowplow in the library's own colours, a deep orange-yellow, climbs the lower leg: a dump body heaped
with snow behind, a cab with one band of small lit windows, a short hood, an angled plow blade in front with a dark
cutting edge, and a long wing blade along its side. A small amber beacon on the cab's roof turns gently. No lettering,
numbers, logo or livery, and no driver to be seen. The blade throws a long curving arc of white spray up and out over
the berm, lit cream on top and blue underneath, which falls onto the slope below and settles. Behind the blade the
road is cleared to a packed blue-grey lane.

Something alive. The plow climbs the lower leg in clean steps, throwing its spray, and turns at the hairpin out of
view behind the near spruce on the right; its last spray settles, and the rumble shakes a clump of powder off a spruce bough, which
sifts down into the tree's blue shadow. A banner of spindrift streams off the main summit in the wind. The clouds drift
apart and the sun breaks through onto the high snowfield, which warms from cloud-shadow blue to pink-cream and fades
back as the clouds close again. Wind drifts fresh snow back over the cleared lane, a little at a time, and the plow
comes again from behind the near spruce on the left.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the plow partway up the lower leg, its spray arcing. Poses
0-14 it climbs (front_at(): STEP, three pixels a pose) and passes behind the spruce; poses 15-24 (QUIET) the road is
empty and quiet while the spray settles, the powder falls (POWDER), the spindrift streams (PLUME), the sun breaks
through (SUN) and the lane drifts over (REFILL); poses 25-31 the plow comes in again from behind the spruce on the
left, throwing its spray as it comes. The beacon turns once every four poses (1.2 s),
a soft rise and fall with no hard blink. Then everything is as in frame 0.

The face. The clock and the date sit on the still deep-blue sky in the series' warm white and pink pair, with no box.
On the face the massif is lower and flatter, its summit at row 25; every change eases to nothing at x 10-54 above row
28 (calm_zone), so there the light stays as in frame 0. The clouds keep still in the side columns, the spindrift streams off
the right shoulder into the right side column, and the sun breaks onto the snowfield below row 28. The art version
raises the peaks high, the spindrift off the main summit across the sky.

The Colorado series' ramps (co_sky, co_alpenglow, co_snow, co_rock, co_spruce, co_ice, warm_snow(), sun_snow()) are
the series' own, as in maroon_bells_snow.py. This picture adds co_pass_rock (snowy granite), co_pass_body (the
plow's deep orange-yellow), co_pass_iron (tyres, chassis, the blade's edge), co_pass_glass (lit windows), co_pass_beacon
(the amber beacon), co_pass_stake (the stakes' orange tips) and co_pass_cloud (clouds after a storm).
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep, noise  # noqa: E402

SLUG = 'snowplow-pass'
FRAMES, SPEED = 48, 200
META = {"title": "Over the Pass", "category": "nature",
        "description": "A big orange snowplow climbs the switchbacks of a high Colorado pass after a storm, throwing "
                       "an arc of snow, as the sun breaks onto the peaks. #colorado #snowplow #pixelart"}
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
    # snowy granite: deep blue-slate in shade, violet-grey, a warm grey-rose in the sun
    'co_pass_rock': pk.make_ramp(['#10122A', '#1E2040', '#30304E', '#46425E', '#62566E', '#86727E', '#AE9690',
                                  '#D8BEAE']),
    # the plow's body: a deep orange-yellow, burnt orange in its shade, pale gold where the sun catches it
    'co_pass_body': pk.make_ramp(['#3A1610', '#6E2A12', '#A84414', '#D8661A', '#F08C22', '#FFB238', '#FFD478',
                                  '#FFEDBA']),
    # tyres, chassis, the blade's cutting edge: blue-black to a steel grey
    'co_pass_iron': pk.make_ramp(['#0A0C18', '#161A2A', '#242A3E', '#363E56', '#525C74', '#7C8498', '#AEB4C2']),
    # small lit windows: warm amber glass
    'co_pass_glass': pk.make_ramp(['#3A2234', '#7A4446', '#C47848', '#F0AE5C', '#FFD88C', '#FFF0C8']),
    # the beacon: deep amber to a pale yellow
    'co_pass_beacon': pk.make_ramp(['#4A2010', '#8A3A10', '#C86414', '#F09424', '#FFC248', '#FFE69A']),
    # the snow stakes' tips: safety orange
    'co_pass_stake': pk.make_ramp(['#3A1414', '#7A2616', '#C2401C', '#EE6424', '#FF9050', '#FFC49A']),
    # clouds after a storm: lilac-blue underneath, soft grey-lilac, cream and pink on their sunlit tops
    'co_pass_cloud': pk.make_ramp(['#3C4280', '#5E64A0', '#8A8CBC', '#B4B0D2', '#D8CEDE', '#F2DEE0', '#FFEEE4',
                                   '#FFFAF2']),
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

SUN = ((8, 15), (21, 29))         # the clouds part and the sun lights the high snowfield, holds, and the clouds close
PLUME = ((5, 11), (16, 23))       # spindrift streams off the summit and fades
POWDER = 12                       # the first pose of the powder's fall (six poses)
QUIET = (15, 24)                  # the road is empty: the plow has gone behind the right spruce, not yet come again
REFILL = (16, 23)                 # the cleared lane drifts over, a pixel at a time, between these poses


def env(p, span):
    rise, fall = span
    return pk.hold(p, BEATS, rise, fall)


# ---- each version's layout

# the massif is drawn in art space and placed: version row = y0 + (art row - 4.6) * sy
MASS = {True: dict(y0=4.6, sy=1.0), False: dict(y0=25.4, sy=0.58)}
# the two legs of the road: the row of the road's middle (the plow's wheels) at column x
LOWER = {True: (44.0, 0.2), False: (50.5, 0.16)}           # row at the hairpin (x 56), rise a column leftward
UPPER = {True: (30.0, 0.2), False: (39.6, 0.13)}           # row at x 4, fall a column rightward
HAIRPIN = 60                                               # the legs meet behind the right group of spruce


def lower_row(art, x):
    y56, k = LOWER[art]
    return y56 + k * (56 - x)


def upper_row(art, x):
    y4, k = UPPER[art]
    return y4 + k * (x - 4)


def mass_row(art, ya):
    m = MASS[art]
    return m['y0'] + (ya - 4.6) * m['sy']


def art_row(art, y):
    m = MASS[art]
    return 4.6 + (y - m['y0']) / m['sy']


# ---- sky

def sky_stops(art):
    """Top to bottom: deep high-altitude blue overhead, saturated cobalt behind the text, paling to a clear blue low
    behind the peaks."""
    return [(0, ramp('co_sky', 1.2)), (10, ramp('co_sky', 1.9)), (20, ramp('co_sky', 2.6)),
            (26, ramp('co_sky', 3.0)), (32, ramp('co_sky', 3.8)), (38, ramp('co_sky', 4.8)),
            (44, ramp('co_sky', 5.6)), (63, ramp('co_sky', 5.6))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))


# ---- clouds: soft banks drifting apart and back

# each cloud: billows (dx, dy, r) about its anchor; the anchor (x, y) per version and its drift (pixels at full parting)
BILLOWS = {
    'west': [(0, 0, 3.6), (4.5, -1.2, 3.0), (8.5, 0.2, 3.3), (-4.5, 0.8, 2.8), (12.5, 1.0, 2.4), (-8.5, 1.4, 2.2),
             (2.0, 1.8, 2.6), (7.0, 2.0, 2.4)],
    'east': [(0, 0, 2.8), (3.8, -0.8, 2.4), (7.2, 0.3, 2.6), (-3.4, 0.9, 2.0), (10.4, 1.0, 1.8)],
    'side_w': [(0, 0, 2.6), (3.0, -0.6, 2.0), (-2.6, 0.6, 1.9), (5.4, 0.7, 1.5)],
    'side_e': [(0, 0, 2.4), (2.8, -0.5, 1.9), (-2.4, 0.5, 1.7), (-4.6, 1.0, 1.3)],
}
CLOUDS = {True: [('west', 10.0, 7.0, -7.0), ('east', 52.0, 15.0, 6.0)],
          False: [('side_w', 2.0, 9.0, 0.0), ('side_e', 62.0, 12.0, 0.0)]}


def cloud_layer(art, p):
    """The clouds at pose p: alpha and how lit (0 underneath .. 1 the sunlit top), each billow a soft disc broken a
    little by noise, its top and left lit by the low sun."""
    e = env(p, SUN)
    yy, xx = np.mgrid[0:N, 0:N] + 0.5
    clear = np.ones((N, N))
    light = np.zeros((N, N))
    wsum = np.zeros((N, N))
    for name, ax, ay, drift in CLOUDS[art]:
        cx0 = ax + drift * e
        for dx, dy, r in BILLOWS[name]:
            bx, by = cx0 + dx, ay + dy
            d = np.sqrt((xx - bx) ** 2 + ((yy - by) * 1.25) ** 2) + 0.9 * (CLOUD_NOISE - 0.5)
            g = np.clip((r - d) / 1.3 + 0.5, 0, 1)
            g = g * g * (3 - 2 * g)
            clear *= 1 - 0.85 * g
            local = np.clip(0.55 + ((by - yy) * 1.2 + 0.5 * (bx - xx)) / (1.6 * r), 0, 1)
            light += g * local
            wsum += g
    alpha = np.clip(1 - clear, 0, 0.92)
    return alpha, light / np.maximum(wsum, 1e-6)


CLOUD_NOISE = np.array([[vnoise(x, y, 2.0, 61) for x in range(N)] for y in range(N)])


def clouds(im, art, p):
    alpha, top = cloud_layer(art, p)
    t = np.clip(top, 0, 1)[..., None]
    lo = arr(ramp('co_pass_cloud', 2.6))
    md = arr(ramp('co_pass_cloud', 5.0))
    hi = arr(mix(ramp('co_pass_cloud', 7.4), ramp('co_alpenglow', 6.4), 0.3))
    col = np.where(t < 0.5, lo + (md - lo) * (t * 2), md + (hi - md) * (t * 2 - 1))
    a = np.round(alpha * 10) / 10
    im += (col - im) * a[..., None]


# ---- the massif, drawn in art space

# the skyline, left to right: a notched left ridge rising to the lower summit, a saddle, ribs stepping up to the main
# summit right of centre, and a right ridge falling in notches and shoulders
CREST = [(-1, 22.4), (2, 21.0), (4.5, 19.2), (6, 19.6), (8, 17.2), (10.5, 15.0), (12, 13.0), (13.5, 11.8),
         (15, 12.6), (16, 14.4), (17.5, 15.0), (19, 16.6), (20.5, 16.0), (22, 16.8), (24, 14.6), (25.5, 13.2),
         (27, 12.6), (28.5, 10.4), (30, 9.4), (31.5, 7.4), (33, 5.6), (34.4, 4.6), (35.6, 5.0), (36.6, 6.4),
         (38, 7.0), (39.5, 8.8), (40.5, 8.4), (42, 10.6), (43.5, 11.6), (45, 11.2), (46.5, 13.0), (48.5, 14.6),
         (50, 14.2), (52, 16.4), (54.5, 17.6), (56.5, 17.2), (58.5, 19.0), (61, 19.8), (65, 21.6)]
SUMMITS = (13.5, 34.4)
# spurs (aretes) running down from the summits and the ridge, and the gullies between: left of a spur the face turns
# toward the low sun on the left, right of it away, until the next gully. (kind, top x, top row, x at row 34)
EDGES = [('spur', 13.5, 11.8, 9.0), ('gully', 20.5, 16.0, 22.0), ('spur', 34.4, 4.6, 40.0),
         ('gully', 40.5, 8.4, 44.0), ('spur', 45.0, 11.2, 51.0), ('gully', 56.5, 17.2, 58.0)]
FIELD = 22.0       # art rows below which the slopes ease into the high snowfields


def crest(xa):
    for (x0, y0), (x1, y1) in zip(CREST, CREST[1:]):
        if x0 <= xa <= x1:
            top = y0 + (y1 - y0) * (xa - x0) / (x1 - x0)
            break
    else:
        top = CREST[0][1] if xa < CREST[0][0] else CREST[-1][1]
    rag = min(1.0, min(abs(xa - s) for s in SUMMITS) / 4.0)
    return top + rag * 0.7 * (vnoise(xa, 3, 1.3, 12) - 0.5)


def edge_x(i, ya):
    kind, tx, ty, bx = EDGES[i]
    t = (ya - ty) / (34.0 - ty)
    return tx + (bx - tx) * t + 1.0 * (vnoise(ya, i, 4.0, 21 + i) - 0.5) * min(1.0, (ya - ty) / 5)


def facing(xa, ya):
    """How lit the face at a point is, 0 (turned from the sun) .. 1 (toward it)."""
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
        return smoothstep((d - 0.2) / 1.6)
    return 1 - smoothstep((d + 0.3) / 1.0)


def mass_at(xa, ya):
    """The massif at an art-space point: None in the sky, else (rock 0..1, lit 0..1, tone, height 0..1 from the
    summits down). Fresh snow over granite: dark ribs of rock down the steep upper faces, leaning with the spurs, of
    unlike width and length, more on the faces turned away; the slopes ease into smooth high snowfields below."""
    top = crest(xa)
    if ya < top:
        return None
    lit = facing(xa, ya)
    lit = lit * (0.62 + 0.38 * vnoise(xa - 0.5 * ya, ya, (3.0, 5.0), 77))
    d = ya - top
    steep = 1 - smoothstep((ya - FIELD + 3.0 * (vnoise(xa, 0, 6.0, 78) - 0.5)) / 4.0)
    near = min(SUMMITS, key=lambda s: abs(xa - s))
    lean = 0.55 if xa > near else -0.55            # ribs lean down and away from the nearest summit
    u = xa - lean * (ya - top)
    rib = vnoise(u, ya, (1.5, 5.5), 33) + 0.25 * (vnoise(u, ya, (3.0, 3.0), 34) - 0.5)
    rock = smoothstep((rib - 0.62 + 0.1 * (1 - lit)) / 0.07) * steep
    rock *= smoothstep((d - 0.6) / 0.8) * (1 - 0.4 * smoothstep((ya - top - 12) / 4))
    # a few crags along the crest on the shaded side
    rock = max(rock, (1 - lit) * smoothstep((1.4 - d) / 0.5) * smoothstep((vnoise(xa, 0, 2.0, 35) - 0.45) / 0.1))
    tone = vnoise(xa, ya, 5.0, 81) - 0.5 + 0.4 * (vnoise(xa * 1.3, ya, 2.0, 82) - 0.5)
    h = smoothstep((ya - 5.0) / 26.0)
    return rock, lit, tone, h


def mass_colours(cell):
    """One massif pixel's colour in full sun and in a cloud's shadow. In sun the faces toward it are pink-cream snow
    (pinker high up) and warm grey-rose rock; the faces turned away are clear blue snow and blue-slate rock. In a
    cloud's shadow the sunward faces cool to a pale blue and the rock darkens."""
    rock, lit, tone, h = cell
    up = 1 - h
    snow_sun = mix(warm_snow(0.3 + 0.15 * tone), ramp('co_alpenglow', 6.2 + 0.4 * tone), 0.55 * up)
    snow_shade = ramp('co_snow', 5.0 + 0.5 * tone + 0.6 * h)
    rock_sun = ramp('co_pass_rock', 5.6 + 0.8 * tone + 0.6 * up)
    rock_shade = ramp('co_pass_rock', 2.2 + 0.5 * tone)
    snow_dim = ramp('co_snow', 5.2 + 0.5 * tone)
    rock_dim = ramp('co_pass_rock', 3.4 + 0.5 * tone)
    shade = mix(snow_shade, rock_shade, rock)
    sun = mix(mix(snow_sun, rock_sun, rock), shade, 1 - lit)
    dim = mix(mix(snow_dim, rock_dim, rock), shade, 1 - lit)
    return sun, dim


SS = 3


def mass_layer(art):
    """The massif in one version: its colours in sun and in cloud shadow, coverage, and each pixel's art-space point."""
    sun, dim = np.zeros((N, N, 3)), np.zeros((N, N, 3))
    cov, xa_img, ya_img = np.zeros((N, N)), np.zeros((N, N)), np.zeros((N, N))
    for y in range(N):
        for x in range(N):
            acc = [np.zeros(3), np.zeros(3)]
            hit = 0
            for j in range(SS):
                for i in range(SS):
                    fx, fy = x + (i + 0.5) / SS, y + (j + 0.5) / SS
                    xa, ya = fx, art_row(art, fy)
                    cell = mass_at(xa, ya)
                    if cell is None:
                        continue
                    hit += 1
                    for m, c in enumerate(mass_colours(cell)):
                        acc[m] += arr(c)
            if hit:
                sun[y, x], dim[y, x] = acc[0] / hit, acc[1] / hit
                cov[y, x] = hit / SS / SS
            xa_img[y, x], ya_img[y, x] = x + 0.5, art_row(art, y + 0.5)
    return sun, dim, cov, xa_img, ya_img


_MASS = {}


def mass(art):
    if art not in _MASS:
        _MASS[art] = mass_layer(art)
    return _MASS[art]


def sunlight(art, p):
    """How much sun reaches each massif pixel at pose p, 0..1, in eighths: the summits are in sun throughout; a cloud's
    shadow lies over the high snowfield in frame 0, slides away to the right as the clouds part, and comes back."""
    _, _, _, xa, ya = mass(art)
    e = round(env(p, SUN) * 8) / 8
    cx = 22.0 + 44.0 * e
    edge = np.vectorize(lambda v: vnoise(v, 0, 5.0, 91))(ya)
    across = (xa - cx) / 30.0
    down = (ya - 15.0 - 3.0 * (edge - 0.5)) / 3.0
    shadow = np.clip(1 - np.abs(across) ** 2.2, 0, 1) * np.clip(down + 0.5, 0, 1)
    shadow = shadow * shadow * (3 - 2 * shadow)
    return 1 - shadow


def paint_mass(im, art, p):
    sun, dim, cov, _, _ = mass(art)
    s = sunlight(art, p)[..., None]
    col = dim + (sun - dim) * s
    im += (col - im) * cov[..., None]


# ---- spindrift off the summit

def plume(im, art, p):
    """A banner of spindrift blowing off the ridge on the wind: a soft white veil from its source, thinning as it
    goes, its wisps travelling a pixel a pose. Art: off the main summit across the sky to the right. Face: off the
    right shoulder into the right side column."""
    e = env(p, PLUME)
    if e <= 0:
        return
    if art:
        sx, sy, ln, rise, half = 35.0, 5.2, 22.0, -0.12, 1.0
    else:
        sx, sy, ln, rise, half = 51.0, 30.6, 13.0, -0.22, 1.0
    for y in range(N):
        for x in range(N):
            u = (x + 0.5 - sx) / ln
            if not 0 <= u <= 1.2:
                continue
            mid = sy + rise * (x + 0.5 - sx) - 1.2 * u * u
            w = half * (0.5 + 1.4 * u)
            d = abs(y + 0.5 - mid) / w
            if d > 2.2:
                continue
            wisp = 0.65 + 0.35 * math.cos(2 * math.pi * ((x - p) / 9.0 + 0.3 * (y - mid) / 3.0))
            a = math.exp(-1.6 * d * d) * smoothstep(u / 0.04 + 0.3) * (1 - smoothstep((u - 0.45) / 0.75)) * wisp * e
            a *= smoothstep((1.3 * e - u) / 0.35) * 0.8
            if a > 0.03:
                put(im, x, y, mix(ramp('co_snow', 7.6), warm_snow(0.4), 0.5), round(a * 10) / 10)


# ---- the pass: snow slopes, two legs of road

def slope(im, art):
    """The snow below the massif: deep fresh snow in the cloud's blue shade, in broad soft swells whose upper left
    sides catch a little of the light."""
    top = int(mass_row(art, 28.0))
    for y in range(top, N):
        for x in range(N):
            h0 = vnoise(x, y, (12.0, 6.0), 401)
            h1 = vnoise(x - 1.5, y - 1.0, (12.0, 6.0), 401)
            lit = smoothstep((h1 - h0) * 7.0 + 0.35)
            c = mix(ramp('co_snow', 3.8 + 0.7 * vnoise(x, y, 9.0, 402) + 0.6 * smoothstep((40 - y) / 12)), sun_snow(0.3), 0.3 * lit)
            put(im, x, y, c)


def road(im, art, row_at, cut, berm, x0=0, x1=N - 1):
    """A shelf cut into the slope along row_at(x): a blue cut bank `cut` rows high (a row less here and there), the
    road (two rows of fresh snow until it is cleared) and a rounded berm along its outer edge, lit on its top."""
    for x in range(x0, x1 + 1):
        base = int(math.floor(row_at(x + 0.5)))
        c_h = cut - (1 if cut > 1 and vnoise(x, 0, 3.0, 413) > 0.7 else 0)
        for j in range(c_h):
            put(im, x, base - 2 - j, ramp('co_snow', 4.6 - 0.5 * j + 0.4 * vnoise(x, j, 3, 412)))
        put(im, x, base - 2 - c_h, ramp('co_snow', 5.4), 0.5)
        for j in (0, 1):
            put(im, x, base - 1 + j, fresh_colour(j))
        for j in range(berm):
            t = j / max(1, berm - 1)
            put(im, x, base + 1 + j, mix(sun_snow(0.56 - 0.2 * t + 0.1 * vnoise(x, 0, 4.0, 414)), ramp('co_snow', 5.2),
                                         0.5 * t))


def fresh_colour(j):
    """Fresh snow lying on the road: a clear pale blue."""
    return ramp('co_snow', 6.4 - 0.5 * j)


def road_cells(art, row_at, x0=0, x1=N - 1):
    """The road's own two rows, column by column: [(x, y, j)]."""
    out = []
    for x in range(x0, x1 + 1):
        base = int(math.floor(row_at(x + 0.5)))
        out += [(x, base - 1, 0), (x, base, 1)]
    return out


def cleared_colour(j):
    """The packed lane behind the blade: blue-grey snow with a little lilac."""
    return mix(ramp('co_snow', 4.4 + 0.5 * j), ramp('co_pass_rock', 4.4), 0.35)


# where each lower-leg road pixel's lane drifts over again: its own pose, between REFILL's ends
REFILL_AT = {}


def lane(im, art, p):
    """The lower leg's cleared lane: behind the blade, from the left edge; drifting over during the quiet."""
    u = lane_clock(p)
    blade = front_at(u)
    for (x, y, j) in road_cells(art, lambda v: lower_row(art, v), 0, HAIRPIN):
        if x > blade - 1:
            continue
        r = REFILL_AT.setdefault((art, x, y), REFILL[0] + (REFILL[1] - REFILL[0]) * noise(x, y, 431))
        if QUIET[0] <= p < QUIET[1] and p >= r:
            continue
        put(im, x, y, cleared_colour(j))


# ---- snow stakes

STAKES = {True: {'lower': [6, 15, 22, 31, 47], 'upper': [17, 28, 42]},
          False: {'lower': [6, 15, 22, 31, 46], 'upper': [17, 28, 43]}}


def stakes(im, art):
    """Tall thin snow stakes along the inner edge of each leg, unevenly spaced: a dark pole, an orange tip."""
    for leg, xs in STAKES[art].items():
        tall, tip = (7, 2) if leg == 'lower' else (4, 1)
        if not art:
            tall, tip = (6, 2) if leg == 'lower' else (3, 1)
        row_at = (lambda v: lower_row(art, v)) if leg == 'lower' else (lambda v: upper_row(art, v))
        for x in xs:
            base = int(math.floor(row_at(x + 0.5))) - 2
            for j in range(tall):
                c = ramp('co_pass_stake', 4.4 if j == tall - 1 else 3.4) if j >= tall - tip else \
                    ramp('co_pass_iron', 1.8)
                put(im, x, base - j, c)


# ---- spruce: narrow, ragged, a little leaning, in groups

# hand-set spruce: tiers from the tip down, each (left reach, right reach, snow on the left, snow on the right) with
# snow 0 (bare), 1 (a thin cushion) or 2 (a thick one). Long tufts alternate sides, the loads are uneven.
SPRUCES = {
    'tall': [(1, 0, 1, 0), (1, 1, 0, 1), (2, 1, 1, 0), (1, 2, 0, 1), (3, 1, 2, 0), (1, 2, 0, 0), (2, 3, 1, 1),
             (3, 1, 2, 0), (2, 4, 0, 1), (4, 2, 1, 1), (3, 4, 2, 0)],
    'mid': [(1, 0, 1, 0), (1, 1, 0, 1), (2, 1, 1, 0), (1, 2, 1, 1), (3, 1, 0, 0), (2, 3, 2, 1), (3, 2, 1, 0)],
    'lean': [(0, 1, 0, 1), (1, 1, 1, 0), (1, 2, 0, 1), (2, 1, 2, 0), (1, 3, 0, 1), (3, 2, 1, 0), (2, 3, 1, 1),
             (3, 2, 0, 0)],
    'small': [(1, 0, 1, 0), (1, 1, 0, 1), (2, 1, 1, 0), (1, 2, 1, 1)],
}


def spruce(im, cx, foot, kind, seed, lean=0.0, sun=0.8, mirror=False, record=None):
    """An Engelmann spruce from SPRUCES: a narrow ragged spire of deep green, leaning by `lean` columns a row. Each
    tier is a cushion of snow along its top (or bare needles where none lies), its dark needles under it, the longer
    tuft's tip drooping a row lower; the long tufts alternate sides, the loads are uneven. Needles are lit at their
    sunward tips; snow is lit warm on the left and blue on the right. mirror swaps the tufts' sides (the light stays
    on the left). Returns its top row. record: a dict that takes each tier's snow pixels."""
    tiers = SPRUCES[kind]
    if mirror:
        tiers = [(r, l, sr, sl) for (l, r, sl, sr) in tiers]
    rows = [2 + max(sl, sr) for (_, _, sl, sr) in tiers]
    height = 2 + sum(rows) - len(tiers)
    top = int(round(foot)) - height + 1
    stem = lambda yy: int(math.floor(cx + lean * (foot - yy)))
    px = {}

    def paint(x, y, c):
        px[(x, y)] = c
    paint(stem(top) + (1 if lean > 0.04 else -1 if lean < -0.04 else 0), top, ramp('co_spruce', 1.4))
    paint(stem(top + 1), top + 1, ramp('co_spruce', 1.8))
    y = top + 2
    for i, (l, r, sl, sr) in enumerate(tiers):
        th = 1 + max(sl, sr, 1)                           # rows in this tier
        for j in range(th):
            x0 = stem(y + j)
            f = 0.75 + 0.25 * j / (th - 1)                 # a little narrower at the tier's top
            el, er = int(round(l * f + 0.25)), int(round(r * f + 0.25))
            for k in range(-el, er + 1):
                x = x0 + k
                side = -1 if k < 0 else 1
                reach = el if k < 0 else er
                sn = sl if k < 0 else sr
                edge = abs(k) == reach and k != 0
                both = k == 0 and j == 0 and sl and sr
                if both or (sn > j and k != 0 and (j == 0 or abs(k) < reach)):
                    c = warm_snow(0.15 + 0.25 * (j == 0)) if side < 0 and sun > 0.4 else \
                        ramp('co_snow', 6.4 + 0.9 * sun - 0.7 * j)
                    paint(x, y + j, c)
                    if record is not None:
                        record.setdefault(i, []).append((x, y + j))
                    continue
                lit = 1.0 * sun if side < 0 and edge else 0.0
                paint(x, y + j, ramp('co_spruce', 1.4 + lit + 0.5 * (noise(x, y + j, seed) - 0.5)
                                     - (0.45 if k > 0 else 0.0) - 0.2 * j))
        for side, reach in ((-1, l), (1, r)):                  # the longer tufts' tips droop a row lower
            if reach >= 2:
                paint(stem(y + th) + side * reach, y + th, ramp('co_spruce', 0.9 + (0.8 * sun if side < 0 else 0)))
        y += th
    for (x, yy), c in px.items():
        put(im, x, yy, c)
    return top


def big_spruce(im, cx, foot, top, seed, reach, sun=1.0, record=None):
    """A near Engelmann spruce at the panel's edge, so loaded with snow that it is a narrow column of cushions: long
    lumpy banks of snow left and right by turns, each sagging at its tip over two or three ragged rows of dark needles,
    the stem dark between them, and a bowed tip; lit warm on the sunward left, blue on the right."""
    rnd = random.Random(seed)
    height = foot - top
    for y in range(int(top) - 1, N):
        for x in (int(cx), int(cx) - 1 if y > top + height * 0.5 else None):
            if x is not None:
                put(im, x, y, ramp('co_spruce', 0.6))
    tiers = []
    side = -1 if seed % 2 else 1
    y = top + 2.5
    while y < N + 2:
        t = min(1.0, (y - top) / height)
        w = 1.0 + reach * min(1.0, 2.5 * t) ** 0.7
        main, other = w * rnd.uniform(0.7, 1.1), w * rnd.uniform(0.15, 0.5)
        tiers.append((y, main, other) if side < 0 else (y, other, main))
        side = -side if rnd.random() < 0.85 else side
        y += rnd.uniform(3.0, 4.4) * (0.75 + 0.35 * t)
    for i, (ty, wl, wr) in enumerate(tiers):
        thick = 0.9 + 0.6 * min(1.0, (ty - top) / height)
        for x in range(math.floor(cx - wl - 1), math.ceil(cx + wr) + 2):
            u = (x + 0.5 - cx) / (wl if x + 0.5 < cx else wr)
            if abs(u) >= 1.05:
                continue
            au = min(1.0, abs(u))
            sag = 1.3 * au ** 1.7 + 0.7 * (noise(x // 2, i, seed + 1) - 0.5)
            low = ty + sag
            stop = low - thick * (1 - au ** 2.4) ** 0.5 - 0.4
            for yy in range(round(low) + 1, round(low + 2.6 + 1.6 * noise(x, i, seed + 7) - 0.9 * au) + 1):
                put(im, x, yy, ramp('co_spruce', 1.0 + 0.9 * noise(x, yy, seed) + 0.5 * sun * (u < 0)))
            for yy in range(round(stop), round(low) + 1):
                depth = smoothstep((yy - stop) / max(1.5, low - stop))
                lit = sun * smoothstep((-u + 0.5) / 1.0)
                cool = ramp('co_snow', 7.0 - 1.8 * depth - 0.8 * au)
                put(im, x, yy, mix(cool, warm_snow(0.55 - 0.3 * depth), 0.9 * lit), 1.0 if abs(u) < 1.0 else 0.5)
                if record is not None and 0 <= x < N and 0 <= yy < N:
                    record.setdefault(i, []).append((x, yy))
    tx = int(round(cx))
    for dx, dy, c in ((0, -3, 1.0), (1, -3, 0.7), (-1, -2, 1.0), (0, -2, 1.0), (1, -2, 1.0), (0, -1, 1.0),
                      (-1, -1, 0.6), (1, -1, 0.8)):
        put(im, tx + dx, int(top) + dy, warm_snow(0.5) if dx <= 0 and sun > 0.5 else ramp('co_snow', 6.6), c)
    for dx, dy in ((0, 0), (1, 0), (0, 1)):
        put(im, tx + dx, int(top) + dy, ramp('co_spruce', 1.1))


# (x, foot, height, seed, lean, width, snow, sun) per version: the right group hides the hairpin, the left stands
# where the upper leg goes over the col, small groups on the slope between the legs
GROUPS = {
    True: [
        ('big', 59.5, 64, 22, 12, 4.4, 0.7), ('big', 66.0, 64, 30, 14, 3.4, 0.5), ('big', 3.0, 64, 36, 17, 4.6, 0.9),
        ('tree', 53.0, 42.5, 'tall', 13, 0.04, 0.8, False), ('tree', 49.0, 42, 'small', 15, -0.04, 0.8, True),
        ('tree', 2.0, 37, 'tall', 21, -0.03, 0.9, True), ('tree', 6.5, 36.5, 'lean', 22, 0.08, 0.9, False),
        ('tree', 10.5, 37, 'small', 24, -0.05, 0.9, False),
        ('tree', 37.0, 42.5, 'small', 31, 0.05, 0.8, True), ('tree', 40.5, 43.5, 'mid', 32, -0.04, 0.8, False),
        ('tree', 44.0, 42.0, 'small', 33, 0.03, 0.8, True),
    ],
    False: [
        ('big', 59.5, 64, 34, 12, 3.8, 0.7), ('big', 66.0, 64, 38, 14, 3.0, 0.5), ('big', 3.0, 64, 42, 17, 4.4, 0.9),
        ('tree', 53.0, 48, 'mid', 13, 0.04, 0.8, False), ('tree', 49.0, 48, 'small', 15, -0.04, 0.8, True),
        ('tree', 2.0, 45, 'mid', 21, -0.03, 0.9, True), ('tree', 6.5, 44.5, 'small', 22, 0.06, 0.9, False),
        ('tree', 37.0, 48.5, 'small', 31, 0.05, 0.8, True), ('tree', 40.5, 49.5, 'mid', 32, -0.04, 0.8, False),
    ],
}
BOUGH = {}      # the snow pixels of the powder tree's tiers, filled in by groves()
POWDER_TREE = 0     # the index in GROUPS of the tree the powder drops from


def groves(im, art, which):
    """The spruce groups, back to front ('far': those standing above the lower leg; 'near': the right group's big
    trees in front of the road)."""
    for i, g in enumerate(GROUPS[art]):
        rec = BOUGH.setdefault(art, {}) if i == POWDER_TREE else None
        if g[0] == 'big':
            if which == 'near':
                _, x, foot, top, sd, reach, su = g
                big_spruce(im, x, foot, top, sd, reach, sun=su, record=rec)
            continue
        _, x, foot, kind, sd, lean, su, mirror = g
        if which == 'far':
            spruce(im, x, foot, kind, sd, lean, su, mirror, record=rec)


def drifts(im, art):
    """Rounded drifts along the bottom: lit warm on their tops, blue in their hollows."""
    base = 60.0 if art else 61.0
    for x in range(N):
        top = base + 1.0 * math.sin(x / 6.5 + 0.6) + 0.7 * math.sin(x / 2.9 + 1.7)
        for y in range(int(math.floor(top)), N):
            cov = min(1.0, y + 1 - top)
            d = y + 0.5 - top
            c = sun_snow(0.55 - 0.08 * d + 0.1 * (vnoise(x, y, 5, 451) - 0.5))
            if d < 0.9:
                c = mix(c, ramp('co_snow', 8.0), 0.3)
            c = mix(c, ramp('co_snow', 4.4 + 0.6 * vnoise(x, y, 6, 452)), 0.8 * smoothstep((d - 1.0) / 1.5))
            put(im, x, y, c, cov)


# ---- the plow

# drawn facing right, rows 0 (the beacon) .. 12 (the tyres' bottom, on the road's lower row); each column is stood on
# the road at its own column, so it climbs without turning
PLOW = ['.............aa..........',
        '.sss.......KYYYYYK.......',
        'sssSsSs....KqqqqoYK......',
        'ssssssss...KggggoYYK..BB.',
        'YYYYYYYYYKKKoooooYYYYLBbB',
        'yyyyyyyyyKKyyyyyyyyyyKbbB',
        'yyyyyyyyyKKyyyyyyyyyymbbB',
        'oooooooooKKoyyyyyyyyymbB.',
        'oooooooooKKooooooooooomBb',
        'KKkkKKkkKKbBKKKkkKKKKmbbB',
        '.khhkkhhkbbb...khhk...bbB',
        '.khhkkhhkee....khhk...cbB',
        '..kk..kk........kk...ccEE']
assert len({len(r) for r in PLOW}) == 1
PLOW_H = len(PLOW)
PLOW_LEN = len(PLOW[0])
STEP = 3                   # pixels a pose
FRONT0 = 28                # the front's column at pose 0


def plow_legend(ch):
    return {
        'Y': ramp('co_pass_body', 6.6), 'y': ramp('co_pass_body', 4.8), 'o': ramp('co_pass_body', 3.2),
        'B': ramp('co_pass_body', 5.6), 'b': ramp('co_pass_body', 3.8),
        'K': ramp('co_pass_iron', 0.8), 'k': ramp('co_pass_iron', 1.0), 'h': ramp('co_pass_iron', 3.0),
        'm': ramp('co_pass_iron', 2.2), 'e': ramp('co_pass_iron', 0.6), 'E': ramp('co_pass_iron', 0.6),
        'g': ramp('co_pass_glass', 7.4), 'q': mix(ramp('co_snow', 7.8), ramp('co_pass_glass', 8.0), 0.35),
        'L': ramp('co_pass_glass', 9.6),
        's': ramp('co_snow', 9.4), 'S': ramp('co_snow', 7.4), 'c': ramp('co_snow', 9.0),
    }.get(ch)


def lane_clock(p):
    """The plow's pass, -8 .. 23: 0 is frame 0. At -8 its blade is still behind the spruce at the left; from 15 on
    (QUIET) it has gone behind the spruce at the right."""
    return (p + BEATS - QUIET[1]) % BEATS - (BEATS - QUIET[1])


def front_at(u):
    """The front's column at pass time u (a whole or fractional pose)."""
    return FRONT0 + STEP * u


def beacon_colour(p):
    """The beacon turning, once every four poses: a soft rise and fall between a deep amber and a pale yellow, never
    dark and never a hard blink."""
    b = 0.5 + 0.5 * math.cos(2 * math.pi * p / 4)
    return ramp('co_pass_beacon', 4.6 + 3.6 * b), b


def plow_pixels(art, p):
    out = {}
    u = lane_clock(p)
    if u >= QUIET[0]:
        return out
    xf = int(front_at(u))
    x_rear = xf - PLOW_LEN + 1
    bc, _ = beacon_colour(p)
    for i in range(PLOW_LEN):
        x = x_rear + i
        if not 0 <= x < N:
            continue
        base = int(math.floor(lower_row(art, x + 0.5)))
        for j in range(PLOW_H):
            ch = PLOW[j][i]
            if ch == '.':
                continue
            c = bc if ch == 'a' else plow_legend(ch)
            out[(x, base - PLOW_H + 1 + j)] = c
    return out


def beacon_glow(im, art, p):
    """A faint amber halo round the beacon, swinging from one side to the other as it turns."""
    u = lane_clock(p)
    if u >= QUIET[0]:
        return
    xf = int(front_at(u))
    x = xf - PLOW_LEN + 1 + PLOW[0].index('a')
    if not -2 <= x < N + 2:
        return
    y = int(math.floor(lower_row(art, x + 0.5))) - PLOW_H + 1
    _, b = beacon_colour(p)
    side = math.sin(2 * math.pi * p / 4)
    for dx, dy, w in ((-1, 0, 0.5 - 0.3 * side), (2, 0, 0.5 + 0.3 * side), (0, -1, 0.4), (1, -1, 0.4)):
        put(im, x + dx, y + dy, ramp('co_pass_beacon', 6.0), 0.35 * w * (0.4 + 0.6 * b))


# ---- the spray

YY, XX = np.mgrid[0:N, 0:N] + 0.5
SPRAY_NOISE = np.array([[vnoise(x, y, 1.8, 501) for x in range(N)] for y in range(N)])


# the throws in each moment's spray: (speed forward, speed up, weight), pixels a pose; the highest makes the arc's
# crest, the lower ones fill the fan beneath it, so it never reads as a hollow arch
THROWS = [(5.2, -7.2, 1.0), (4.4, -5.2, 0.4)]
GRAVITY = 1.7


def spray_layer(art, p):
    """The spray at pose p: snow thrown up off the blade's top in a fan, its highest throws curving in a long arc
    forward and out over the berm, the lower ones filling the fan beneath it. Each moment's throw flies on its own
    path from where the blade was when it threw it, so the spray trails the plow, widens, thins and falls apart into
    powder as it goes, and settles after the plow has gone. Returns alpha and how lit."""
    u = lane_clock(p)
    clear = np.ones((N, N))
    light = np.zeros((N, N))
    wsum = np.zeros((N, N))
    for k in range(0, 38):
        a = k * 0.1                            # the throw's age in poses
        e = u - a
        if e < lane_clock(QUIET[1]) - 0.5 or e > QUIET[0] - 0.5:
            continue
        bx = front_at(e) - 1.5
        if bx < 3:                             # the blade is still far behind the spruce at the left
            continue
        by = lower_row(art, bx) - 9.0
        for vx, vy, wt in THROWS:
            x = bx + (STEP + vx) * a           # the plow's own speed and the throw's
            y = by + vy * a + GRAVITY * a * a
            r = 1.25 + 0.5 * a if wt == 1.0 else 1.0 + 0.4 * a
            s = wt * (1.0 if a < 2.2 else math.exp(-(a - 2.2) / 0.8)) * (0.75 + 0.5 * noise(int(e * 10), int(vy * 10), 503))
            if wt < 1 and a > 2.0:
                continue
            dist = np.sqrt((XX - x) ** 2 + ((YY - y) * 1.2) ** 2) + 1.1 * (SPRAY_NOISE - 0.5)
            g = np.clip((r - dist) / 1.6 + 0.5, 0, 1)
            g = g * g * (3 - 2 * g)
            clear *= 1 - 0.85 * s * g
            local = np.clip(0.6 + ((y - YY) + 0.3 * (x - XX)) / (1.3 * r), 0, 1) * (0.6 + 0.4 * (vy < -5.0))
            light += s * g * local
            wsum += s * g
    alpha = np.clip(1 - clear, 0, 0.8)
    alpha = np.round(alpha * 10) / 10
    return alpha, light / np.maximum(wsum, 1e-6)


def spray(im, art, p):
    alpha, top = spray_layer(art, p)
    t = np.clip(top, 0, 1)[..., None]
    lo = arr(ramp('co_snow', 5.6))
    md = arr(ramp('co_snow', 8.8))
    hi = arr(warm_snow(0.18))
    col = np.where(t < 0.35, lo + (md - lo) * (t / 0.35), md + (hi - md) * np.clip((t - 0.35) / 0.4, 0, 1))
    im += (col - im) * alpha[..., None]


# ---- the powder off a spruce

def powder_at(art):
    """The clump the powder drops from: the tip of a long bank of snow reaching left from the big spruce, low enough
    to fall through the tree's shade below it. Its pixels, the tip's first."""
    backdrop(art)
    lo, hi = (38, 52) if art else (45, 57)
    banks = {i: px for i, px in BOUGH[art].items() if lo <= sum(y for _, y in px) / len(px) <= hi}
    i = min(banks, key=lambda k: min(x for x, _ in banks[k]))
    return sorted(set(banks[i]), key=lambda q: (q[0], q[1]))[:5]


def powder(im, art, p):
    """The rumble of the plow going by shakes a clump off a bough: its snow drops away and a loose stream two pixels
    wide falls two and a half rows a pose into the tree's blue shadow, thinning as it goes; the bough's snow comes
    back a pixel at a time."""
    pix = powder_at(art)
    q = p - POWDER
    for j, (x, y) in enumerate(pix[:4]):
        back = POWDER + 9 + 1.5 * j
        if POWDER <= p < back:
            put(im, x, y, ramp('co_spruce', 2.4))
    if not 0 <= q < 6:
        return
    x0, y0 = pix[0]
    head = y0 + 2 + 2.5 * q
    for i in range(10):
        y = head - i * 0.8
        if y < y0 + 1:
            break
        x = x0 - 0.5 - 0.18 * (y - y0) + 0.5 * math.sin(y * 0.8)
        a = (1 - i / 10) * (1 - q / 7.0)
        put(im, int(x), int(y), ramp('co_snow', 9.0), 0.95 * a)
        put(im, int(x) + 1, int(y), ramp('co_snow', 8.0), 0.55 * a)


# ---- one pose

_BACK = {}


def backdrop(art):
    """What never moves: the sky, the slopes and roads (the massif, lane, plow and the rest go over it)."""
    if art in _BACK:
        return _BACK[art]
    behind = np.zeros((N, N, 3))
    sky(behind, art)
    # the ground in front of the massif, painted over black and over white: its coverage
    lo, hi = np.zeros((N, N, 3)), np.full((N, N, 3), 255.0)
    for im in (lo, hi):
        slope(im, art)
        road(im, art, lambda v: upper_row(art, v), 2 if art else 1, 1, 0, HAIRPIN)
        groves(im, art, 'far')
        road(im, art, lambda v: lower_row(art, v), 2, 2, 0, HAIRPIN)
        drifts(im, art)
    mask = np.clip(1 - (hi - lo).mean(axis=2) / 255.0, 0, 1)
    ground = lo / np.maximum(mask, 1e-6)[..., None]
    near = np.zeros((N, N, 3)), np.full((N, N, 3), 255.0)
    for im in near:
        groves(im, art, 'near')
    nmask = np.clip(1 - (near[1] - near[0]).mean(axis=2) / 255.0, 0, 1)
    nfront = near[0] / np.maximum(nmask, 1e-6)[..., None]
    _BACK[art] = (behind, ground, mask, nfront, nmask)
    return _BACK[art]


def frame_at(p, art):
    behind, ground, mask, nfront, nmask = backdrop(art)
    im = behind.copy()
    clouds(im, art, p)
    paint_mass(im, art, p)
    plume(im, art, p)
    im = im + (ground - im) * mask[..., None]
    lane(im, art, p)
    stakes(im, art)
    for (x, y), c in plow_pixels(art, p).items():
        put(im, x, y, c)
    beacon_glow(im, art, p)
    spray(im, art, p)
    im = im + (nfront - im) * nmask[..., None]
    powder(im, art, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        if not art:                     # the face keeps frame 0 at x 10-54 above row 28
            for p in range(1, BEATS):
                poses[p] = (poses[p] + (poses[0] - poses[p]) * CALM[..., None]).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint_version(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'pass')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'high blue': sky_stops(False)[:5]}, keep=keep)
    pk.finish(problems, code)
