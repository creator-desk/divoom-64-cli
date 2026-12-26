"""carcross-dunes: Carcross Dunes, a design of the Yukon series.

The picture. Late winter at Carcross, where a small field of sand dunes lies by the north end of Bennett Lake. The low
pink sun stands just off the left edge behind the mountains, and its light rakes across the dunes. They roll toward the
viewer in three ridges, each with a long gentle windward slope and a short steep slip face, and the wind has scoured the
snow off their crests and windward sides, so warm golden sand shows through, rippled by the wind, while blue-white snow
lies in curving drifts in the hollows and on the lee sides. A few tall, slender lodgepole pines stand at both sides:
straight bare trunks lit pink on the sun's side and short tufted crowns near their tops, casting long blue shadows over
the dunes. A line of snowshoe-hare tracks, pairs of long hind prints ahead of small front prints, loops in from the
foreground, over the front dune and into the pines on the right. Beyond the dunes lies the long flat frozen lake under
its snow, a dark fringe of forest on its far shore, and snowy mountains whose tops catch the pink light, under a sky
that pales from the polar twilight's deep blue to rose and gold at the horizon.

Something alive. A snowshoe hare (white, a dark eye and black ear tips, a blue shadow behind it on the snow) hops out
from the pines head first, sits up with its ears raised, turns, and hops back, its new tracks drifting over and
fading. A gust lifts a fine veil of sand and snow off the middle dune's crest, carries it along and lets it settle;
the pines sway a little with it. The pink light on the crests and peaks warms and fades.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the dunes still, the old tracks leading into the pines.
The light warms (GLOW); the gust lifts its veil and the pines lean with it (GUST, SWAY); the hare hops out, sits, and
hops back into the pines (HARE_PATH); its new tracks fade as the drift covers them (FADE); the light fades. Then
everything returns to frame 0.

How it is drawn. Every material is a ramp. It uses the Yukon series' shared ramps (copied from aurora_tent.py:
yk_twilight, yk_snow, yk_aurora, yk_pink_sun, yk_spruce, yk_window, yk_ice, yk_rock, yk_wood, yk_smoke) and
warm_snow(), and adds its own: yk_carcross_sand (dune sand from plum shade to pale gold), yk_carcross_bark (lodgepole
bark) and yk_carcross_needles (the pines' needles in twilight). Each dune is a skyline with a long rounded windward
side and a steep slip face, and a crest line running from its peak toward the viewer: left of it the windward face
lit by the low sun, right of it the slip face in blue shade. Whether a pixel is sand or snow follows its depth below
the skyline and soft noise stretched along the dune, so the crests are bare and golden, snow lies in curving drifts
lower on each face and fills the hollows, and the slip faces hold snow. The mountains are peaks with a lit and a
shaded face parted by a wandering ridge, spurs and couloirs fanning across them (as in kluane_dall_sheep.py). The
still picture is made twice, in the quiet and in the warm light, and each pose blends the two. The hare is a set of
fixed hand-drawn sprites, mirrored for direction and never rotated, moved on the beat's two changing frames; each hop
of its tracks is a fixed mark, a short dash for the hind prints and a dot behind and below it for the front ones.

The face. The clock and the date sit on the still deep-blue sky in a cream and pale gold pair. The mountains stay below
row 27 between the side columns and rise higher at the sides; the pines rise in the side columns, and they sway only
there. Nothing at x 10-54 above row 28 changes. The art version raises the mountains across the middle.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep, noise  # noqa: E402

SLUG = 'carcross-dunes'
FRAMES, SPEED = 48, 200
META = {"title": "Carcross Dunes", "category": "nature",
        "description": "Small sand dunes half under snow at Carcross in the Yukon, golden in the low pink sun, with "
                       "tall lodgepole pines, a frozen lake and a snowshoe hare's tracks. #yukon #winter #pixelart"}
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
    # dune sand in the low pink sun: plum in deep shade, mauve-brown, tan, warm gold, pale gold at a lit crest
    'yk_carcross_sand': pk.make_ramp(['#3A2246', '#6C3E56', '#A0645E', '#CC8E62', '#E8B46E', '#F8D690',
                                      '#FFF0C4']),
    # lodgepole bark: blue-brown in shade, warm grey-brown, pink-lit on the sun's side
    'yk_carcross_bark': pk.make_ramp(['#120E20', '#2A1C30', '#4A3038', '#74483E', '#A8684C', '#DC946A']),
    # lodgepole needles in twilight: near-black teal to a dull olive where the low sun touches the tufts
    'yk_carcross_needles': pk.make_ramp(['#040A10', '#08161A', '#0E2422', '#18342C', '#2A4834', '#4A603C',
                                         '#7A7444']),
})


def ramp(name, step):
    return pk.shade(name, step)


def warm_snow(level):
    """Snow in the tent's light, from the lake's lilac through the low sun's rose to a pale amber: never olive."""
    if level < 0.5:
        return mix(ramp('yk_snow', 5.0), ramp('yk_pink_sun', 3.8), level * 2)
    return mix(ramp('yk_pink_sun', 3.8), ramp('yk_window', 5.6), (level - 0.5) * 2)


def arr(c):
    return np.array(rgb(c), float) if isinstance(c, str) else np.asarray(c, float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += (arr(c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def calm_zone(x, y):
    """On the face: 1 at the pixels where nothing may change (x 10-54, rows 0-27), easing to 0 over 4 px around them."""
    dx = max(0.0, 10 - x, x - 54)
    dy = max(0.0, y - 27)
    return 1 - smoothstep(math.hypot(dx, dy) / 4.0)


# ---- the story, by pose

GLOW = ((3, 11), (19, 28))            # the pink light warms over these poses, holds, and fades
GUST = 5                              # the first pose of the gust's veil; it rises, drifts and settles over ~9 poses
SWAY = ((6, 8), (11, 14))             # the pines lean with the gust and stand again
FADE = (25, 31)                       # the hare's new tracks drift over and are gone by the second pose here


def env(p, span):
    rise, fall = span
    return pk.hold(p, BEATS, rise, fall)


def warmth(p):
    return env(p, GLOW)


# ---- sky

def sky_stops(art):
    """The sky, top to bottom: the polar twilight's deep blue overhead, paling through blue and violet to rose and a
    pale gold at the horizon behind the mountains. The same on both versions."""
    return [(0, ramp('yk_twilight', 2.2)), (10, ramp('yk_twilight', 2.8)), (20, ramp('yk_twilight', 3.4)),
            (25, ramp('yk_twilight', 4.1)), (29, ramp('yk_twilight', 5.6)), (32, ramp('yk_twilight', 7.2)),
            (35, ramp('yk_twilight', 8.6)), (63, ramp('yk_twilight', 8.6))]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


SUN = (-3.0, 30.0)                    # the low sun, just off the left edge behind the mountains


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))
    # the sun's glow: a broad soft band low on the left, no disc
    for y in range(14, 36):
        for x in range(0, 40):
            d = math.hypot(x + 0.5 - SUN[0], (y + 0.5 - SUN[1]) * 2.2)
            g = max(0.0, 1 - d / 34.0) ** 1.7
            if g > 0.01:
                put(im, x, y, ramp('yk_pink_sun', 4.6) if y > 26 else ramp('yk_pink_sun', 3.6), 0.75 * g)
    # a few stars high in the blue
    for x, y, a in ((14, 2, .5), (27, 1, .4), (39, 3, .45), (50, 1, .5), (58, 4, .55), (3, 3, .45),
                    (46, 7, .3)):
        put(im, x, y, '#E8E6F4', a)




# ---- the mountains beyond the lake

RANGE = {
    # (apex x, apex row, left slope, right slope, how far down the low sun reaches)
    True: [(-2, 16, 0.9, 1.0, 9), (13, 10, 0.95, 0.85, 12), (30, 17, 0.9, 1.0, 8), (44, 9, 0.85, 1.0, 13),
           (60, 15, 0.9, 0.9, 9), (70, 10, 1.0, 1.0, 9)],
    False: [(-1, 13, 0.9, 1.4, 10), (21, 27.2, 0.22, 0.26, 3), (42, 27.0, 0.24, 0.22, 3), (63, 15, 1.4, 0.9, 10)],
}
MTN_FOOT = 34                          # the mountains meet the far shore's forest here


def range_layer(art):
    """The range as {(x, y): (colour in the quiet light, colour in the warm light, cover)}. Each peak has a lit face
    toward the low sun on the left and a shaded one, parted by a ridge that wanders down from the summit; spurs fan
    out across each face with couloirs between them where rock shows; the sun reaches only the upper faces, and the
    lower slopes lie in blue shadow under a forest that thickens toward the shore."""
    out = {}
    P, seed = RANGE[art], 11

    def top(q, x):
        sx, sy, sl, sr, _ = q
        s = sl if x < sx else sr
        rough = 1.4 if s > 0.5 else 0.4                     # the low far ridges on the face are smooth
        return sy + abs(x - sx) * s + rough * (vnoise(x, sx, 2.3, seed) - 0.4) * min(1.0, abs(x - sx) / 2.0)
    for x in range(N):
        own = min(P, key=lambda q: top(q, x))
        sx, sy, sl, sr, reach = own
        t0 = top(own, x)
        y0 = max(0, int(math.floor(t0)))
        for y in range(y0, MTN_FOOT + 1):
            cov = min(1.0, y + 1 - t0)
            down = max(0.0, y + 0.5 - sy)
            ridge_x = sx + (vnoise(down, sx, 3.0, seed + 3) - 0.45) * min(4.0, 0.5 * down)
            lit = x + 0.5 <= ridge_x
            half = max(1.0, down / (sl if lit else sr))
            u = min(1.0, abs(x + 0.5 - ridge_x) / half)
            f = u * 1.7 + 0.9 * vnoise(down * 0.35, u * 2 + (0 if lit else 9), 1.3, seed + 5)
            part = f - math.floor(f)
            spur = smoothstep(part / 0.4) * (1 - smoothstep((part - 0.7) / 0.3))
            mass = vnoise(x * 0.7 + (0.45 if lit else -0.45) * y, y * 0.5, 3.2, seed + 9)
            rock = lit and (1 - spur) > 0.55 and mass > 0.84 - 0.004 * down and 2.5 < down
            edge = vnoise(x, y, 2.0, seed + 13)
            pair = []
            for warm in (0.0, 1.0):
                r = reach + 2.5 * warm + 3.0 * (spur - 0.5) + 2.0 * (edge - 0.5)
                sun = max(0.0, 1 - down / max(1.0, r)) ** 0.8
                if lit:
                    c = mix(ramp('yk_snow', 3.2 + 1.4 * spur),
                            ramp('yk_pink_sun', 2.6 + 2.0 * sun + 0.5 * spur + 0.5 * warm * sun),
                            smoothstep(sun * 3.0))
                else:
                    c = ramp('yk_snow', 3.0 + 1.2 * spur + 0.6 * sun * (1 - u))
                if rock:
                    c = mix(ramp('yk_rock', 7.0 + 1.0 * spur if lit else 5.6 + 0.8 * spur),
                            ramp('yk_pink_sun', 2.2 + warm), (0.45 if lit else 0.1) * sun)
                if y == y0:
                    c = mix(c, ramp('yk_pink_sun', 3.2 + 1.2 * sun + warm * sun) if lit else ramp('yk_snow', 4.2), 0.4)
                foot = smoothstep((y - (MTN_FOOT - 9)) / 9.0)          # blue shadow in the valleys
                c = mix(c, ramp('yk_snow', 2.0), 0.6 * foot)
                pair.append(c)
            out[(x, y)] = (pair[0], pair[1], cov)
    return out


# ---- the far shore and the frozen lake

LAKE = (35, 41)                        # the lake's first row, and the last that may show under the far dunes


def far_shore(im):
    """A dark fringe of forest along the lake's far shore: rounded clumps of unlike size, never a flat top."""
    for x in range(N):
        top = MTN_FOOT + 0.4 - 1.4 * vnoise(x, 0, 2.2, 61) - 0.8 * smoothstep((vnoise(x, 5, 5.0, 63) - 0.5) * 3)
        for y in range(int(top), LAKE[0]):
            a = min(1.0, y + 1 - top)
            put(im, x, y, ramp('yk_spruce', 5.6 if y == int(top) else 4.4), a)


def lake(im, warm):
    """The long frozen lake under snow: a calm pale surface, lilac paling to pink toward the sun, with two long faint
    streaks of clear ice."""
    for y in range(LAKE[0], N):
        t = min(1.0, (y - LAKE[0]) / (LAKE[1] - LAKE[0]))
        for x in range(N):
            sun = max(0.0, 1 - x / 58.0) ** 1.3
            c = mix(ramp('yk_snow', 4.5 + 0.5 * t), warm_snow(0.36 + 0.14 * warm), 0.55 * sun)
            put(im, x, y, c)
    for y, x0, x1 in ((36, 18, 44), (38, 30, 61)):              # two long faint streaks, soft at their ends
        for x in range(x0, x1 + 1):
            u = (x + 0.5 - x0) / (x1 + 1 - x0)
            put(im, x, y, ramp('yk_ice', 3.8), 0.32 * math.sin(math.pi * u) ** 0.7)


# ---- the dunes

# Each dune, back to front: its peak (x, row); the run and drop of its long rounded windward back to the left and of
# its steeper concave slip face to the right; and its crest, a smooth curve from the peak down toward the viewer
# (a cubic from the peak to peak + end, bent by `bend`), which parts the sunlit back (left) from the slip face.
# (peak x, peak row, left run, left drop, right run, right drop, crest end (dx, dy), bend)
DUNES = [
    (13.0, 38.6, 20.0, 2.4, 14.0, 2.2, (3.0, 3.0), 0.3),
    (46.0, 39.0, 16.0, 2.2, 18.0, 2.6, (3.0, 3.0), 0.3),
    (26.0, 41.0, 24.0, 8.5, 13.0, 8.0, (6.0, 10.0), 0.9),
    (49.0, 45.0, 22.0, 9.5, 13.0, 8.0, (6.0, 12.0), 0.9),
    (14.0, 50.0, 26.0, 10.0, 22.0, 13.0, (9.0, 14.0), 1.0),
]
FAR = 2                                  # the first two are the low far dunes along the shore
PLAIN = 39.6                             # the snow between the dunes runs from the lake's near shore here


def dune_top(i, x):
    """The dune's skyline: a rounded crown on the windward side, a steeper concave fall beyond the brink."""
    px, py, lr, ld, rr, rd, _, _ = DUNES[i]
    u = x - px
    if u < 0:
        t = min(-u / lr, 1.6)
        return py + ld * (t * t / (0.45 + t)) * 1.45           # rounded at the top, straighter lower down
    t = min(u / rr, 1.6)
    return py + rd * (1 - (1 - min(t, 1.0)) ** 1.7) + rd * max(0.0, t - 1.0) * 0.3


_CREST = {}


def crest_x(i, y):
    """Where the crest of dune i is at row y: a smooth gentle S from the peak toward the viewer. None above the
    peak."""
    if i not in _CREST:
        px, py, *_, (ex, ey), bend = DUNES[i]
        pts = []
        for k in range(201):
            t = k / 200.0
            p0, p1 = (0.0, 0.0), (ex * 0.05, ey * 0.4)
            p2, p3 = (ex * (0.55 + 0.25 * bend), ey * 0.7), (ex, ey)
            bx = ((1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t * t * p2[0] + t ** 3 * p3[0])
            by = ((1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t * t * p2[1] + t ** 3 * p3[1])
            pts.append((py + by, px + bx))
        _CREST[i] = pts
    pts = _CREST[i]
    if y < pts[0][0]:
        return None
    for (ya, xa), (yb, xb) in zip(pts, pts[1:]):
        if y <= yb:
            return xa + (xb - xa) * (y - ya) / max(1e-6, yb - ya)
    (ya, xa), (yb, xb) = pts[-2], pts[-1]
    return xb + (xb - xa) / max(1e-6, yb - ya) * (y - yb)


def across(i, x, y):
    """Signed distance from dune i's crest at row y, negative on the sunlit back."""
    cx = crest_x(i, y)
    if cx is None:
        return (x - DUNES[i][0]) * 3.0
    return x - cx


_MAP = {}


def dune_map():
    """For each pixel a dune covers more than half: (dune, depth below its skyline, signed distance from its crest,
    its skyline row), the frontmost dune winning."""
    if _MAP:
        return _MAP
    for y in range(N):
        for x in range(N):
            for i in range(len(DUNES) - 1, -1, -1):
                top = dune_top(i, x + 0.5)
                if y + 0.5 >= top:
                    _MAP[(x, y)] = (i, y + 0.5 - top, across(i, x + 0.5, y + 0.5), top)
                    break
    return _MAP


def light_on(i, x, y, d, s):
    """How much of the low sun a point of dune i takes, 0..1, varying smoothly over its rounded form: the back
    facing the sun brightest, deepening toward the crest and over it into the slip face's shade, the change sharp
    only at the brink near the top and ever softer lower down, and darker again in the hollow at the dune's foot."""
    px, py, lr, ld, rr, rd, _, _ = DUNES[i]
    soft = 1.2 + 0.55 * d
    lit = 0.5 - 0.42 * math.tanh(s / soft)
    lit += 0.18 * smoothstep(-s / (lr * 0.5)) - 0.12 * smoothstep(-s / lr - 0.7)
    lit += 0.08 * (1 - smoothstep(d / 2.5))                 # the rounded crown catches a little more
    foot = d / max(3.0, 0.6 * ld + 0.3 * rd + 2.0)
    lit *= 1 - 0.3 * smoothstep((foot - 0.6) / 0.8)
    return max(0.0, min(1.0, lit))


def snow_on(i, x, y, d, s):
    """0 bare sand .. 1 snow. The wind scours the back and the crown; snow fills the lower slopes in drifts whose
    edges are scalloped curves, lies thicker on the shaded side, and gathers in the hollows."""
    px, py, lr, ld, rr, rd, _, _ = DUNES[i]
    if i < FAR:
        bare = (1.3 - d) - abs(x - px) / 9.0 if s < 0 else -1.0
        return 1 - smoothstep((bare + 0.2) / 0.4)
    depth = d / (5.0 + 0.4 * (y - 36))
    blob = vnoise(x * 0.26 + 0.25 * d, d * 0.5, 1.0, 30 + i)
    sweep = 0.3 * (vnoise(x * 0.09, i, 1.0, 60 + i) - 0.5)   # the drifts' edge rises and falls along the dune
    v = depth - 0.68 + sweep + 0.75 * (blob - 0.5) * smoothstep((depth - 0.4) * 3.0) + 0.55 * smoothstep((s - 1.0) / 5.0)
    v -= 0.25 * (1 - smoothstep(d / 1.5))                    # the crest itself stays bare
    return smoothstep((v + 0.07) / 0.14)


def sand_colour(lit, warm):
    """Warm gold where the sun strikes, deepening through amber to plum toward the shade."""
    return ramp('yk_carcross_sand', 1.4 + 5.9 * lit + 0.9 * warm * lit)


def snow_colour(lit, warm):
    """Blue in the shade, lilac between, pale pink-white where the low sun reaches."""
    c = ramp('yk_snow', 3.0 + 3.3 * lit)
    return mix(c, warm_snow(0.18 + 0.3 * warm), 0.45 * smoothstep((lit - 0.6) / 0.35))


def plain(x, y, warm):
    """The snow between the dunes: a soft gradient from the lake's shore toward the viewer, with gentle undulations
    shaded by the low sun on the left."""
    h0 = vnoise(x * 0.14, y * 0.5, 1.0, 71)
    hl, hr = vnoise((x - 1) * 0.14, y * 0.5, 1.0, 71), vnoise((x + 1) * 0.14, y * 0.5, 1.0, 71)
    lit = 0.40 + 1.6 * (hr - hl) + 0.1 * (h0 - 0.5) - 0.1 * smoothstep((y - 40) / 24.0)
    lit = max(0.2, min(0.6, lit))
    sun = max(0.0, 1 - x / 50.0) * (1 - smoothstep((y - 40) / 10.0))
    return mix(ramp('yk_snow', 3.2 + 2.0 * lit), warm_snow(0.2 + 0.3 * warm), 0.25 * sun), lit


def dune_colours(art):
    """The snow plain and the dunes over it, in the quiet and in the warm light: {(x, y): (quiet, warm, cover)}. Each
    dune's skyline is soft: its top pixel takes the dune by the share it covers."""
    out = {}
    for y in range(int(PLAIN) - 1, N):
        for x in range(N):
            pair = []
            for warm in (0.0, 1.0):
                c, _ = plain(x, y, warm)
                a = max(0.0, min(1.0, y + 1 - PLAIN))
                cur = None if a < 1 else c
                for i in range(len(DUNES)):
                    top = dune_top(i, x + 0.5)
                    cov = max(0.0, min(1.0, y + 1 - top))
                    if cov <= 0:
                        continue
                    yc = max(y + 0.5, top + 0.3)
                    d = yc - top
                    s = across(i, x + 0.5, yc)
                    lit = light_on(i, x, yc, d, s)
                    sn = snow_on(i, x, yc, d, s)
                    sand = sand_colour(lit, warm)
                    if i >= FAR + 1 and s < -2 and 1.5 < d and lit > 0.45:
                        r = (d * 0.8 + 1.2 * vnoise(x, 0, 14.0, 41 + i)) % 3.2
                        if r < 0.8 and vnoise(x, d, 6.0, 43) > 0.4:   # a faint wind ripple along the contour
                            sand = mix(sand, sand_colour(lit - 0.15, warm), 0.4)
                    snow = snow_colour(lit, warm)
                    edge = 4 * sn * (1 - sn)                 # where drift meets sand: a pink-lilac seam
                    dc = mix(mix(sand, snow, sn), mix(ramp('yk_pink_sun', 3.2), ramp('yk_snow', 5.0), 0.5),
                             0.35 * edge)
                    if cur is None:
                        cur, a = dc, cov
                    else:
                        cur = mix(cur, dc, cov)
                        a = max(a, cov)
                if cur is None:
                    cur = c
                pair.append(cur)
            if a > 0:
                out[(x, y)] = (pair[0], pair[1], a)
    # the far dunes above the plain's edge
    for y in range(30, int(PLAIN) - 1):
        for x in range(N):
            pair = []
            a = 0.0
            for warm in (0.0, 1.0):
                cur = None
                for i in range(FAR):
                    top = dune_top(i, x + 0.5)
                    cov = max(0.0, min(1.0, y + 1 - top))
                    if cov <= 0:
                        continue
                    yc = max(y + 0.5, top + 0.3)
                    d, s = yc - top, across(i, x + 0.5, yc)
                    lit = light_on(i, x, yc, d, s)
                    dc = mix(sand_colour(lit, warm), snow_colour(lit, warm), snow_on(i, x, yc, d, s))
                    cur = dc if cur is None else mix(cur, dc, cov)
                    a = max(a, cov)
                if cur is not None:
                    pair.append(cur)
            if pair:
                out[(x, y)] = (pair[0], pair[1], a)
    return out


# ---- the lodgepole pines

PINES = {
    # (trunk column, foot row, top row, crown rows, seed)
    False: [(2, 55, 1, 14, 3), (6, 52, 10, 11, 5), (57, 50, 5, 13, 7), (61, 54, 0, 15, 11)],
    True: [(2, 55, 1, 14, 3), (6, 52, 10, 11, 5), (57, 50, 5, 13, 7), (61, 54, 0, 15, 11), (54, 46, 20, 7, 13)],
}


def pine_shadows(im, art):
    """The pines' long blue shadows, laid across the dunes away from the low sun. A shadow lies on the ground, so it
    follows the rounded form it crosses: it climbs and falls with each dune's contour, a thin line for the trunk and
    a wider soft patch where the crown's shadow lies. It shows on the sunlit backs only and fades with length."""
    dm = dune_map()
    for (px, foot, top, crown, seed) in PINES[art]:
        if px > 32 or px < 4:
            continue                                         # the right-hand pines' shadows fall off the panel; the
                                                             # far-left one's lies under its neighbour's
        h = foot - top
        y = foot + 0.5
        for j in range(int(h * 1.6)):
            t = float(j)
            x = px + 0.5 + t
            if x >= N:
                break
            at = dm.get((int(x), int(y)))
            if at:
                i = at[0]
                y += 0.8 * (dune_top(i, x + 0.5) - dune_top(i, x - 0.5)) + 0.08
            in_crown = t / 1.6 > h - crown
            half = 0.45 + (1.0 * math.sin(math.pi * (t / 1.6 - (h - crown)) / crown) if in_crown else 0.0)
            a = 0.6 * max(0.0, 1 - t / (h * 1.9))
            for yy in range(int(y - 3), int(y + 4)):
                cov = max(0.0, min(1.0, half + 0.5 - abs(yy + 0.5 - y)))
                at2 = dm.get((int(x), yy))
                if cov > 0 and at2 and at2[2] < 0:
                    under = im[yy, int(x)]
                    blue = under[2] > under[0] * 0.9
                    tone = ramp('yk_snow', 3.0) if blue else mix(ramp('yk_carcross_sand', 2.0), ramp('yk_snow', 3.2), 0.68)
                    put(im, int(x), yy, tone, a * cov)


PINE_FIRST = 1


def lodgepole(im, px, top, foot, crown, seed, lean):
    """A tall straight lodgepole: a bare trunk lit pink on its left, and a short ragged crown of tufts near the top,
    in clumps two or three rows tall on alternating sides with gaps where the trunk shows. Never a cone: the crown
    is about as wide at its top as lower down."""
    xi = int(px)
    for y in range(max(0, top + 1), int(foot) + 1):
        put(im, xi, y, ramp('yk_carcross_bark', 4.4 + 1.2 * (noise(xi, y // 3, 26) > 0.6)))
    j = 0
    side = 1 if seed % 2 else -1
    while j < crown:
        y = top + j
        tall = 2 + (noise(j, seed, 21) > 0.55)
        span = 1 + int(noise(j, seed, 22) * 2.4)
        if j < 2:
            span = 1
        dx = lean * (1 - j / max(1, crown - 1))
        for yy in range(y, min(top + crown, y + tall)):
            for o in range(0, span + 1):
                xx = int(round(xi + side * o + dx))
                lit = side < 0 and o == span
                put(im, xx, yy, ramp('yk_carcross_needles', 5.6 if lit else 2.6 + 1.0 * noise(xx, yy, 23)))
            if noise(j, seed, 24) > 0.35 and yy > y:
                xx = int(round(xi - side + dx))
                put(im, xx, yy, ramp('yk_carcross_needles', 5.0 if side > 0 else 2.4))
        j += tall + (1 if noise(j, seed, 25) > 0.7 and j > 3 else 0)
        side = -side
    put(im, int(round(xi + lean)), top, ramp('yk_carcross_needles', 3.0))


def pines(im, art, p):
    sway = env(p, SWAY)
    for (px, foot, top, crown, seed) in PINES[art]:
        lean = sway if crown > 10 else 0.0
        lodgepole(im, px, top, foot, crown, seed, lean)


# ---- the hare's tracks

# the old line of tracks on the panel: in from the foreground across the snowy hollow, up the right dune's sunlit face,
# over its crest and into the pines
OLD_TRACK = [(33.0, 64.5), (36.5, 61.6), (40.0, 59.4), (43.5, 57.0), (46.5, 54.2), (49.0, 51.4), (51.5, 49.2),
             (54.0, 48.8), (56.5, 49.6)]


def along(path, s):
    """The point at arc length s along a polyline."""
    for (ax, ay), (bx, by) in zip(path, path[1:]):
        L = math.hypot(bx - ax, by - ay)
        if s <= L:
            t = s / L
            return ax + (bx - ax) * t, ay + (by - ay) * t
        s -= L
    return path[-1]


def scale_at(y):
    """How large things are at row y: the far shore small, the foreground full size."""
    return 0.45 + 0.55 * max(0.0, min(1.0, (y - 40) / 24.0))


def path_length(path):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(path, path[1:]))


def print_group(im, x, y, rightward, a, small=False):
    """One hop's prints, as the low view shows them: the two long hind prints ahead, merged into one short dash, and
    the small front prints behind it and a row lower. Each is pressed into what lies there: deep blue in snow,
    plum in sand. Never two equal dots side by side."""
    xi, yi = int(round(x)), int(round(y))
    marks = [(0, 0, 1.0), (1, 0, 0.9), (-2, 1, 0.75)] if not small else [(0, 0, 1.0), (-1, 1, 0.6)]
    for dx, dy, w in marks:
        xx, yy = xi + (dx if rightward else -dx), yi + dy
        if not (0 <= xx < N and 0 <= yy < N):
            continue
        under = im[yy, xx]
        snow = under[2] > under[0] * 0.9
        tone = ramp('yk_snow', 2.2 if w > 0.8 else 3.0) if snow else ramp('yk_carcross_sand', 1.4 if w > 0.8 else 2.4)
        put(im, xx, yy, tone, a * w)


def old_tracks(im):
    L = path_length(OLD_TRACK)
    s = 0.5
    while s < L - 1:
        x, y = along(OLD_TRACK, s)
        print_group(im, x, y, True, 0.85, small=y < 51)
        s += (3.2 + 4.0 * scale_at(y)) * (1 + 0.2 * (noise(int(s), 0, 77) - 0.5))


# ---- the hare

# The snowshoe hare, side view facing left. W lit white, w its lilac shade, v the deeper shade between its feet, e the
# dark ear tips and the eye. The head leads in every pose: a white muzzle pixel in front of the eye, both ears rising
# from the top of the head, and a short white tail behind a lilac line at the rear. Poses:
# 'crouch' where it lands, the ears up, the long hind feet set down ahead of the front paws, the back no higher than the
# crown of the head; 'leap' stretched out in the air, the ears slanting back clear of the back, the front paws reaching
# forward and the long hind legs trailing from the push; 'sit' sitting up. The ears are three rows long at most, far
# shorter than the body, with a gap between them and their tips at different heights.
HARE = {
    'crouch': ['..e......',
               '..W.e....',
               '..W.W....',
               '.WWWWWWW.',
               'WeWWWWWWw',
               '.wWWWWWwW',
               '.WWWvWWw.'],
    'leap':   ['....WWe...',
               '.WWW......',
               'WeWWWWWwW.',
               '.WWWWWWWw.',
               'WWw...wWWw',
               'w.......WW'],
    'sit':    ['..e.....',
               '..W.e...',
               '..W.W...',
               '.WWWw...',
               'WeWWW...',
               '.WWWWW..',
               '.wWWWWw.',
               '.wWWWWwW',
               '.ww.WWW.'],
}
HARE_COLOURS = {'W': '#FFFCF6', 'w': '#CEC8E4', 'v': '#8A86B8', 'e': '#3C3456'}

# where the hare lands, out from the pines on the right: (x of its middle, foot row)
HARE_OUT = [(55.0, 51.0), (51.0, 52.0), (47.0, 53.0), (43.0, 54.0)]
# the hare's pose at each pose of the loop: (index along HARE_OUT, sprite, facing left)
HARE_PATH = {12: (0, 'crouch', True), 13: (0, 'leap', True), 14: (1, 'crouch', True), 15: (1, 'leap', True),
             16: (2, 'crouch', True), 17: (2, 'leap', True), 18: (3, 'crouch', True), 19: (3, 'sit', True),
             20: (3, 'sit', True), 21: (3, 'sit', True), 22: (3, 'crouch', False), 23: (3, 'leap', False),
             24: (2, 'crouch', False), 25: (2, 'leap', False), 26: (1, 'crouch', False), 27: (1, 'leap', False)}


def hare_place(i, name, left):
    """The hare's foot point for a pose: at a landing, or half-way to the next one, two rows up, in a leap."""
    if name == 'leap':
        j = max(0, min(len(HARE_OUT) - 1, i + 1 if left else i - 1))
        (a, b), (c, d) = HARE_OUT[i], HARE_OUT[j]
        return (a + c) / 2, (b + d) / 2 - 2
    return HARE_OUT[i]


def hare_tracks(im, p):
    fade = 1 - smoothstep((p - FADE[0] + 1) / (FADE[1] - FADE[0] + 1))
    if fade <= 0:
        return
    for k, (i, name, left) in sorted(HARE_PATH.items()):
        if name == 'crouch' and left and k <= p:
            x, y = HARE_OUT[i]
            print_group(im, x + 2.0, y + 1.0, False, 0.8 * fade)


def hare(im, p):
    at = HARE_PATH.get(p)
    if not at:
        return
    i, name, left = at
    rows = HARE[name]
    if not left:
        rows = [r[::-1] for r in rows]
    fx, fy = hare_place(i, name, left)
    w = len(rows[0])
    x0 = int(round(fx - w / 2))
    foot = int(round(fy))
    y0 = foot - len(rows) + 1
    air = name == 'leap'
    for x in range(x0 - 1, x0 + w + 1):                     # its blue shadow on the snow
        u = (x + 0.5 - (x0 + w / 2)) / (w / 2 + 1)
        a = 0.7 * max(0.0, 1 - u * u) ** 0.5
        put(im, x, foot + (3 if air else 1), ramp('yk_snow', 2.6), a * (0.6 if air else 1.0))
    for j, row in enumerate(rows):                          # a blue rim behind its back, so white reads on white
        for i_, ch in enumerate(row):
            behind = i_ + 1 if left else i_ - 1
            if ch in 'Ww' and not (row[i_ + 1:] if left else row[:i_]).strip('.'):
                put(im, x0 + behind, y0 + j, ramp('yk_snow', 3.0), 0.6)
    for j, row in enumerate(rows):
        for i_, ch in enumerate(row):
            if ch in HARE_COLOURS:
                put(im, x0 + i_, y0 + j, HARE_COLOURS[ch])


# ---- the gust's veil of sand and snow

VEIL_DUNE = 2                            # the gust lifts the veil off this dune's crest


def veil_sources():
    px = DUNES[VEIL_DUNE][0]
    return [(x + 0.5, dune_top(VEIL_DUNE, x + 0.5)) for x in range(int(px - 12), int(px + 3))]


def veil_alpha(x, y):
    a = 0.0
    for sx, sy in veil_sources():
        dx = x + 0.5 - sx
        if not 0 <= dx < 14:
            continue
        dy = sy - (y + 0.5) - 0.4 - 0.16 * dx
        a = max(a, math.exp(-(dy / (0.7 + 0.12 * dx)) ** 2) * math.exp(-dx / 6.0)
                * smoothstep((sx - (px0 := DUNES[VEIL_DUNE][0] - 12)) / 6.0))
    return a


_VEIL = {}


def veil(im, p):
    """A fine veil lifted off the dune's crest by a gust: it thickens over the crest, streams right and a little up,
    and thins as it settles. Each pixel thickens once and thins once a loop."""
    if not _VEIL:
        for y in range(28, N):
            for x in range(N):
                a = veil_alpha(x, y)
                if a > 0.05:
                    _VEIL[(x, y)] = a
    for (x, y), a0 in _VEIL.items():
        ph = GUST / BEATS + (x / 64.0) * 5.0 / BEATS + 0.8 * (vnoise(x, y, 3.0, 55) - 0.5) / BEATS
        a = 0.8 * a0 * pk.bump(p / BEATS - ph, 7.0 / BEATS)
        if a > 0.03:
            put(im, x, y, mix(ramp('yk_carcross_sand', 7.6), warm_snow(0.5), 0.45), round(a * 10) / 10)


# ---- frames

_BASE = {}


def base(art):
    """The still picture in the quiet light and in the warm light, and how much of the warmth each pixel may take
    (on the face, none beside the clock)."""
    if art in _BASE:
        return _BASE[art]
    ims = []
    rng = range_layer(art)
    dc = dune_colours(art)
    for warm in (0.0, 1.0):
        im = np.zeros((N, N, 3))
        sky(im, art)
        for (x, y), (c0, c1, cov) in rng.items():
            put(im, x, y, c1 if warm else c0, cov)
        far_shore(im)
        lake(im, warm)
        for (x, y), (c0, c1, cov) in dc.items():
            put(im, x, y, c1 if warm else c0, cov)
        pine_shadows(im, art)
        old_tracks(im)
        ims.append(im)
    w = np.ones((N, N))
    if not art:
        for y in range(N):
            for x in range(N):
                w[y, x] = 1 - calm_zone(x, y)
    _BASE[art] = (ims[0], ims[1], w)
    return _BASE[art]


def frame_at(p, art):
    lo, hi, w = base(art)
    im = lo + (hi - lo) * (warmth(p) * w)[..., None]
    hare_tracks(im, p)
    veil(im, p)
    pines(im, art, p)
    hare(im, p)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(BEATS)}
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
    return _CACHE[art]


# ---- the approved picture's colours

# The colours the picture had when it was approved, each as whole.fraction (RRGGBB.rrggbb, the fraction in 256ths). The
# kit fits a palette at every build, so a figure in new colours would shift sky and light by a level; with these the
# scenery keeps the approved colours to the last pixel, and a figure drawn again takes the nearest of them.
KEEP = {sky_colour(False, y) for y in range(0, 30, 2)}
PALETTE = """
F5D18E.F5D4DB 0D2120.2A8143 6C7CC1.BE9FDC 7F4C59.4EB51E FFFCF6.000000 B98EBB.B407CE C98C62.AF091E 523539.000000
3C4B93.EDB6ED C1628E.5D16F2 EDC07B.DDF21A CEC8E4.000000 162660.5767DE 1F3B2F.000000 AD9DCD.C76B7F 4F63AF.F7DE83
A86D5E.D60DC2 856A8A.991CB1 917CB6.892DAF BDA58E.B05540 9197D1.EFF953 DCA569.F255B8 6C433D.000000 DAB59B.617435
3C3456.000000 A97D87.0394A4 D97999.59599A 975D5C.274B47 8486C4.458E67 C4B1B0.77C665 624476.5C57AB B97C60.A76B95
72789B.0041DA 9F96A2.B8B89A 9D598C.DF0023 101E52.6C6C45 6577B0.962191 F2C985.23E05F 273578.D3D30F 4257A6.3FC504
715981.289685 6B5C99.9D2460 BF8E79.983E93 E5B371.CA3106 CD6D94.3B7D0E 946A79.D13378 9F9BD0.0C9DC2 C19CA1.C700BE
B395C4.A7897D 855E78.62B744 9D90BB.B22F6D 937CA0.D1CC6D 3F3971.380E00 263961.B091B4 AF5789.BFE46E 544E93.8C5514
7E528D.77D378 6B3F54.4EC8AD D0A67F.E95CF0 18342C.000000 D49965.385698 1A2E48.FE5429 AD9586.D3552D 7F75B1.52E80F
73506F.476E66 D4AC91.508B1D A495C8.D079EF A785AE.368D9A CCA4AD.831432 EAC693.90FB8F E9B975.FBC3CF 9972AA.C43DB0
6476BD.CD4BCD 5D6FB7.3A47EA 8E81BB.1F3229 B08E9C.DC296E AB796B.12CF82 B0A7BB.64AEBA E2BA85.CE28DC 38487D.CDD4CC
495DAA.40F9C6 B2A1AB.2E9ECB 9B768B.3C5A97 8385A3.4F6A12 C28461.5EB130 7985C7.0CAD44 BE938A.00A5E4 B0745F.FB28D1
D2B9A5.6FE100 92629C.E8B78D A0679D.245271 745A8E.D2EABA B58573.254535 865867.9915D2 BEA9A1.B4092F A2899C.C01048
8991CD.417D8F 122158.BF533D 1D2D6C.7B6648 48539A.FA5E96 837EBD.31FC76 EFC47F.B08F43 918EC7.85FEA8 0B1C2B.84DB04
A4857A.8E3699 AA91B5.C2E9C0 2D3F6B.D52D9B CA9B77.BB724D A0655D.334A91 6F70AA.5BB1FD 8D565B.D0BF04 764A62.0CCD4A
B95D8C.E76DAE 6F4E8B.0EA3EC 85505A.09A12A 8575A0.F82B32 C298B6.15EB15 9882A8.2C0011 6470AA.F64B12 C3926F.7133EC
AF8FC0.83A418 C76791.549D68 8B667B.816B93 9F86B8.FE81CF B18B92.FAE041 A89FC3.0ED1B8 505FA7.17EA05 7375B1.B219F6
A69ACD.CDB463 B198BB.6A842C DFC29C.13A79D 4A5AA3.6AD647 B491A9.FDBA29 D0ABA1.85E702 6D467A.E5F383 7180C4.F4B06A
78577B.EC69F6 F4CE8B.479A4D E1AB6C.37C5F4 BD9E82.D92DFA 9477B1.00BA90 CFB499.6188E7 976D86.70C055 DCB079.CF0D7E
223555.D9396E D4A16E.F7B9A8 645294.63C113 2B2F69.F9EEF0 8B5E6F.8800FB 775B9A.BC110C AC9F9C.E4F22B 0B1D1E.9B899B
AF99C9.90F931 C8A092.C3A4FC 3A4083.7DB755 794858.93CAEA 796186.171398 8F7697.244787 3E519C.2947E6 B16191.10D97F
0F2523.B18521 DBB78F.5DD1AF 4E3B72.B6EF28 BF93AB.81D68E 856AA8.E47F2E 9F97CC.009EEA A78D81.5C3FC9 8A5185.61A9A8
D37396.0451DF 5766AD.D9F15C 5B5CA0.F85FB7 636FB5.50B850 C6AEA6.86A0DF 9286B5.99B626 B48987.9B65D3 BC90B4.0B787D
7C4F60.C8CFB3 38356F.8B9EA7 7D88C8.AE8278 8982BF.98CD69 B895A0.F86988 A16F82.0CE7A9 685FA3.165038 CF9363.7516E4
C7A98A.EFE986 BDABAD.A89E74 EAC388.B717B8 787CB9.DC7BBB B48CBC.37E201 897BB7.7A5BE5 93578D.F6CA4D 6F79B8.2F83F0
A37266.107C93 B39D8D.EF9A55 9E7DA1.391CBE 7A536C.830500 8D708C.8C99E3 AA93C4.A529A3 CAA49C.08587A 848299.7277D2
A89893.85E13D D89F67.802571 A29CA9.1C6439 A88495.172E9C C3A9B2.37F991 B594B0.E48FB0 B2A7B3.EC35CB B790BF.3EDE4B
7E82C2.155E4C B9A1C0.3DD7A4 A65E91.A9E498 A291B2.09E6DA D9AF88.20ED96 5568B3.B6EE7F 9899D1.85B51F AD8FAA.27E1DF
A179AE.5EDDE8 CBB090.ECBCD4 9F7D76.4724E4 E3BD97.15F217 875791.D8DD01 7A4D81.14007A 8F81AE.E8BEDD 4F4A82.4461B6
E8BD7E.9905E8
"""


def fitted(film):
    """The film in the approved colours, each pixel in the nearest one (KEEP stays exact)."""
    parts = [[bytes.fromhex(h) for h in c.split('.')] for c in PALETTE.split()]
    pal = np.array([[a + b / 256 for a, b in zip(*p)] for p in parts])
    cols, at = np.unique(film.round().astype(int).reshape(-1, 3), axis=0, return_inverse=True)
    near = pal[np.argmin(((cols[:, None] - pal[None]) ** 2).sum(-1), axis=1)].round()
    kept = [i for i, c in enumerate(cols) if hexc(c) in KEEP]
    near[kept] = cols[kept]
    return near[at.reshape(-1)].reshape(film.shape)


def paint_version(v):
    fr = fitted(film(v.art))
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'dunes')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'twilight': sky_stops(False)}, keep=KEEP)
    pk.finish(problems, code)
