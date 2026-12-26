"""wood-bison: Wood Bison, a design of the Yukon series.

The picture. Dusk at thirty below in late winter, on the snowy verge of the Alaska Highway. A small herd of wood
bison, five grown animals and a calf, stands and grazes in a wide snowy meadow between the plowed road and a frozen
river, spread in depth and unevenly: one large near the viewer, one in the middle ground on the left, a cow with her
calf close by in the middle, and two small ones far off by the river, one standing apart on the right. Each bison is
whole and seen side on: a high hump right over the front legs, peaking well above the big dark bearded head that hangs
low and forward; a tawny shaggy cape over the hump and shoulders, against near-black slim hindquarters and rump; thin
dark legs in two pairs with a gap under the belly; a thin tufted tail held against the leg; one pale pixel of horn and
one dark one of eye; and frost only along the top of the hump, rimmed pink where the low sun catches it. Where they
have swept the snow aside with their heads to graze, small cleared patches of frosted grass show, grey-green to straw,
and each animal throws a long blue shadow across the snow away from the sun. Beyond them the river lies frozen, blue
ice streaked with blown snow and crossed by a crack, its banks broken by drifts. On the far bank stands a dark fringe
of spruce, and behind it low rolling hills with forest on their flanks, lit pink on their sunward sides. The sun has
just gone down behind the hills on the left; its rose and gold linger low on that side, and the sky rises through
violet to the blue of the polar twilight. At both edges stands a narrow, irregular black spruce, different left and
right: a ragged tip, short drooping boughs of unlike length with snow lying on them. In the foreground the plowed road
runs along the bottom behind a low snowbank. No signs, lettering or people.

Something alive. One bison swings its head side to side, sweeping snow aside in little spurts, and lowers it again to
graze; its cleared patch grows as it sweeps and fine snow sifts back into it later. Its breath and its neighbours'
rise in turn as small clouds of frost in the pink light and fade. A calf grazing a little apart lifts its head, trots
to its mother's muzzle, stands there, then turns and walks back. Fine ice crystals in the air catch the light one by
one. The pink light deepens on the snow and the hills and eases back.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat (`beat`): of every three frames two may
change and the third holds, so there are 32 poses. Frame 0: the herd grazing quietly, the last of a breath fading. The
sweeper lifts its head and sweeps (SWEEP), the calf trots to its mother (TROT), breaths puff in turn (PUFFS), the
light deepens and eases (GLOW_RISE, GLOW_FALL), the calf turns and walks back (WANDER) and the snow sifts back into
the sweeper's patch (REFILL). Then everything is as in frame 0. The mother stands with her head toward the calf, so
that they meet muzzle to muzzle. The animals are fixed hand-drawn sprites in three sizes for depth (BISON) and a calf
(CALF), mirrored for direction and never rotated; each moves only on the beat's two changing frames and holds every
sweep pose for two poses.

How it is drawn. Every material is a ramp: the Yukon series' shared ramps and warm_snow() (copied from
aurora_tent.py), and this design's yk_bison_hide (the coat, near-black brown to tawny) and yk_bison_dusk (the low sky
behind the hills, violet through rose to gold). The still picture is made twice, in the quiet and in the deep pink
light, and each pose blends the two in sixths. The sprites take their light by rule: any pixel open to the sky above
or to the sun on the left gets a rim, frost on the hump and beard, so a mirrored animal is lit from the same side. A
shadow is each sprite pixel laid along the snow away from the sun.

The face. The clock and the date sit on the still deep-blue sky in the series' cream and pale gold pair. The hills and
the far spruce stay below row 28 between the side columns; the tall spruces rise only in the side columns. The light's
change eases to nothing at the clock's space, so nothing at x 10-54 above row 28 changes. The art version raises the
hills across the middle, with the evening star high over the glow.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, smoothstep, noise  # noqa: E402

SLUG = 'wood-bison'
FRAMES, SPEED = 48, 200
META = {"title": "Wood Bison", "category": "nature",
        "description": "A small herd of wood bison grazes a snowy meadow by a frozen river along the Alaska Highway "
                       "at pink dusk, breath steaming in the cold. #yukon #bison #pixelart"}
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
    # the bison's coat: near-black brown hindquarters through the shaggy front to a tawny lit edge
    'yk_bison_hide': pk.make_ramp(['#120A10', '#24141A', '#3A2220', '#583428', '#7A4C34', '#9C6A46', '#C4925E']),
    # the low sky behind the hills: violet, rose, gold where the sun has just gone down
    'yk_bison_dusk': pk.make_ramp(['#4A4C96', '#7A5AA2', '#B468A0', '#E47E9E', '#FCA49E', '#FFC8A2',
                                   '#FFE2B0']),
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


# ---- the story, by pose (32 a loop)

GLOW_RISE, GLOW_FALL = (6, 14), (20, 28)      # the pink light deepens, holds, and eases back
SWEEP = {4: 'up', 5: 'up', 6: 'left', 7: 'left', 8: 'back', 9: 'back', 10: 'left', 11: 'left', 12: 'back',
         13: 'back', 14: 'left', 15: 'left'}  # the sweeper's head; 'graze' on every other pose
SPURTS = (6, 8, 10, 12, 14)                   # snow thrown aside as the head swings
TROT = (8, 15)                                # the calf trots to its mother, one pixel a pose
WANDER = (22, 31)                             # turns, walks back a pixel a pose, turns again and grazes
REFILL = (20, 31)                             # fine snow sifts back into the sweeper's patch
# breaths: (which bison, the pose it starts); each rises and fades over PUFF_LIFE poses
PUFFS = [(1, 26), (3, 4), (2, 9), (0, 14), (1, 19)]
PUFF_LIFE = 8


def env(p, rise, fall):
    return pk.hold(p, BEATS, rise, fall)


# ---- sky

def sky_stops():
    """Top to bottom: deep blue overhead, blue and violet, then rose and gold low behind the hills."""
    return [(0, ramp('yk_twilight', 4.0)), (10, ramp('yk_twilight', 4.6)), (20, ramp('yk_twilight', 5.2)),
            (25, ramp('yk_twilight', 5.6)), (28, ramp('yk_bison_dusk', 1.4)), (31, ramp('yk_bison_dusk', 3.0)),
            (34, ramp('yk_bison_dusk', 4.4)), (38, ramp('yk_bison_dusk', 5.4)), (63, ramp('yk_bison_dusk', 6.0))]


def sky_colour(y):
    return pk.stops_colour(sky_stops(), y)


def sky(im, art, g):
    for y in range(N):
        im[y, :] = arr(sky_colour(y))
    # the sun has just set behind the hills off the left edge: a broad soft glow, no disc
    for y in range(14, 44):
        for x in range(N):
            d = math.exp(-((x + 2) / (30.0 + 6 * g)) ** 2 - ((y - 32) / (7.0 + 1.5 * g)) ** 2)
            put(im, x, y, ramp('yk_bison_dusk', 6.0 + 0.4 * g), (0.9 + 0.1 * g) * d)
            if y >= 22:
                put(im, x, y, ramp('yk_bison_dusk', 3.6), 0.3 * g * smoothstep((y - 22) / 8.0))
    if art:
        put(im, 15, 8, '#FFF6E6', 0.9)              # the evening star, high over the glow
        for x, y in ((14, 8), (16, 8), (15, 7), (15, 9)):
            put(im, x, y, '#FFF6E6', 0.12)


# ---- the hills behind the river

def hump(x, cx, top, half, lean):
    """A rolling hill: its top row at cx, its long sunward (left) flank and its shorter far one falling away over
    `half` px times `lean` on the left."""
    u = (x - cx) / (half * (lean if x < cx else 1.0))
    return top + 6.0 * abs(u) ** 1.35


HILLS = {
    True: [(-6, 22, 12, 1.0), (14, 25.5, 9, 1.3), (36, 21.0, 14, 1.5), (58, 23.5, 10, 1.3), (74, 26, 8, 1.0)],
    False: [(-2, 21, 8, 1.0), (21, 28.8, 10, 1.4), (38, 28.4, 10, 1.4), (64, 21.5, 9, 1.4)],
}


def hill_top(x, art):
    t = min(hump(x, *h) for h in HILLS[art])
    return min(t, 31.0) + 1.1 * (vnoise(x, 3, 4.0, 101) - 0.5) + 0.4 * (vnoise(x, 5, 1.7, 102) - 0.5)


def near_hill_top(x, art):
    """A nearer, lower ridge of forested hills."""
    return 31.2 - 1.6 * math.sin(x / 9.0 + 0.6) - 0.9 * math.sin(x / 4.3) + 0.5 * vnoise(x, 7, 2.0, 103)


def hills(im, art, g):
    """Two ridges of rounded hills: their sunward (left) slopes lit pink, the others in blue shadow, spruce forest in
    soft dark patches on their flanks, hazed by the cold air."""
    for layer, (top_at, haze, base) in enumerate(((lambda x: hill_top(x, art), 0.3, 3.0),
                                                   (lambda x: near_hill_top(x, art), 0.12, 2.2))):
        for x in range(N):
            t0 = top_at(x + 0.5)
            slope = top_at(x + 1.2) - top_at(x - 0.2)
            lit = smoothstep((-slope + 0.15) / 0.9)                  # rising to the right: a face toward the sun
            for y in range(max(0, int(math.floor(t0))), 40):
                cov = min(1.0, y + 1 - t0)
                d = y + 0.5 - t0
                c = ramp('yk_snow', base + 1.4 + 0.9 * lit - 0.06 * d + 0.5 * (vnoise(x, y, 3.0, 110 + layer) - 0.5))
                sun = lit * math.exp(-d / 6.0) * (0.6 + 0.4 * smoothstep((44 - x) / 44.0))
                c = mix(c, ramp('yk_pink_sun', 3.2 + 0.8 * lit + 0.4 * g), (0.6 + 0.3 * g) * sun)
                forest = vnoise(x * 0.8, y * 1.4, 5.0, 120 + layer)
                f = smoothstep((forest - 0.62 + 0.025 * d) / 0.12) * smoothstep((d - 1.5) / 2.0)
                c = mix(c, ramp('yk_spruce', 3.0 + 1.2 * lit), 0.75 * f)
                c = mix(c, sky_colour(min(y, 36)), haze)
                put(im, x, y, c, cov)


# ---- spruce

def spire(im, cx, foot, height, width, seed, tone=0.0, snow=0.5, haze=0.0):
    """A far spruce: a narrow spire widening from its 1 px tip down, uneven boughs, a few touches of snow on the
    sunward side."""
    top = foot - height
    for y in range(int(math.floor(top)), int(foot) + 1):
        t = (y + 0.5 - top) / height
        if t < 0:
            continue
        w = width * (0.08 + 0.92 * t) * (0.8 + 0.4 * noise(y, seed, 51))
        for x in range(int(cx - w - 1), int(cx + w + 2)):
            a = max(0.0, min(1.0, w + 0.5 - abs(x + 0.5 - cx)))
            if y < top + 1:
                a *= (y + 1 - top)
            if a <= 0.05:
                continue
            s = 1.8 + tone + 0.7 * (noise(x, y, seed) - 0.5) - 0.5 * t
            c = ramp('yk_spruce', s)
            if x + 0.5 < cx - w * 0.1 and noise(x, y, seed + 3) > 1 - snow and y % 2 == seed % 2:
                c = mix(c, ramp('yk_snow', 3.8), 0.55)
            c = mix(c, sky_colour(min(y, 34)), haze)
            put(im, x, y, c, a)


RIVER_TOP = 37.6


def river_top(x):
    return RIVER_TOP + 0.7 * math.sin(x / 13.0 + 0.4)


def river_foot(x):
    return 41.6 + 0.9 * math.sin(x / 10.0 + 1.3) + 0.35 * x / 64


def far_bank(im, art):
    """The far bank's spruce fringe: narrow trees of uneven height, taller toward the sides, their feet one dark band
    along the river."""
    rnd = random.Random(205)
    x = -1.0
    trees = []
    while x < 65:
        side = max(smoothstep((12 - x) / 12.0), smoothstep((x - 52) / 12.0))
        clump = vnoise(x, 0, 5, 206)
        h = 2.2 + 4.2 * clump + 2.5 * side + rnd.uniform(0, 1.6)
        foot = river_top(x) - 0.4 + rnd.uniform(-0.3, 0.3)
        trees.append((x, foot, h, rnd.randint(0, 999)))
        x += rnd.uniform(1.0, 2.2)
    for x, f, h, sd in sorted(trees, key=lambda t: -t[2]):
        top = f - h
        if not art and 9 <= x <= 55:
            top = max(top, 28.4)
        spire(im, x, f, f - top, 0.8 + 0.2 * (f - top), sd, tone=rnd.uniform(-0.3, 0.3), snow=0.35,
              haze=0.22)
    for x in range(N):
        y0 = int(math.floor(river_top(x + 0.5)))
        for y in range(y0 - 2, y0 + 1):
            put(im, x, y, mix(ramp('yk_spruce', 1.4 + 0.6 * noise(x, y, 207)), sky_colour(34), 0.15), 0.85)


def tall_spruce(im, cx, foot, height, seed, reach=3.2, lean=0.0):
    """A near boreal black spruce at the panel's edge: narrow and irregular, a 1 px trunk with short boughs of unlike
    length on each side that start at their own rows and droop at their tips, snow lying in clumps on the boughs'
    tops (pink where the low sun reaches the left side), and a ragged tip with a small club of cones near the top."""
    rnd = random.Random(seed)
    top = foot - height
    for y in range(int(top), int(foot) + 1):                        # the trunk
        put(im, int(round(cx + lean * (foot - y) / height)), y, ramp('yk_spruce', 1.2), 1.0)
    boughs = []
    y = top + 2.5
    while y < foot - 1:
        t = (y - top) / height
        for side in (-1, 1):
            length = (0.6 + reach * t ** 0.8) * rnd.uniform(0.45, 1.15)
            if rnd.random() < 0.18:
                length *= 0.4                                        # a broken or short bough
            boughs.append((y + rnd.uniform(-0.6, 0.6), side, length))
        y += rnd.uniform(1.1, 2.1)
    for by, side, length in boughs:
        x0 = cx + lean * (foot - by) / height
        steps = max(1, int(round(length)))
        for i in range(1, steps + 1):
            x = int(round(x0 + side * i))
            yy = int(round(by + 0.35 * i * i / max(1.0, length)))     # the tip droops
            put(im, x, yy, ramp('yk_spruce', 1.4 + 0.8 * rnd.random()), 1.0)
            put(im, x, yy + 1, ramp('yk_spruce', 1.0 + 0.6 * rnd.random()), 0.7 if i < steps else 0.0)
            if rnd.random() < 0.62:                                  # snow lying on the bough
                lit = 1.0 if side < 0 else 0.25
                c = mix(ramp('yk_snow', 3.4 + 1.2 * rnd.random()), warm_snow(0.35 + 0.25 * lit), 0.75 * lit)
                put(im, x, yy - 1, c, 0.9)
    tx = int(round(cx + lean))                                       # the ragged tip and its little club
    for dy, dx in ((0, 0), (1, 0), (2, 0), (2, -1 if seed % 2 else 1), (3, 0), (4, 1 if seed % 2 else -1)):
        put(im, tx + dx, int(top) - 2 + dy, ramp('yk_spruce', 1.6), 1.0)


def side_trees(im, art):
    tall_spruce(im, 3.0, 42.5, 37 if art else 36, 301, reach=4.6, lean=-0.6)
    tall_spruce(im, 60.5, 43.0, 34 if art else 33, 306, reach=3.8, lean=0.5)


# ---- the frozen river

def river(im, art, g):
    """Pale blue-lilac ice streaked with blown snow, a crisp wandering crack, a little clear dark ice, the sky's rose
    on its smoother parts, and banks broken by drifts."""
    for x in range(N):
        t0, t1 = river_top(x + 0.5), river_foot(x + 0.5)
        for y in range(int(math.floor(t0)), int(math.ceil(t1)) + 1):
            if not t0 <= y + 0.5 <= t1 + 0.6:
                continue
            u = (y + 0.5 - t0) / (t1 - t0)
            streak = vnoise(x * 0.25 + 3 * u, u * 6, (3.0, 1.0), 401)
            clear = vnoise(x, y, (9.0, 2.0), 402)
            c = mix(ramp('yk_ice', 3.4 + 0.8 * u), ramp('yk_snow', 4.0 + 0.6 * u), 0.35)
            c = mix(c, ramp('yk_ice', 2.6), 0.6 * smoothstep((clear - 0.68) / 0.1))
            c = mix(c, ramp('yk_snow', 5.4 + 0.6 * streak), 0.8 * smoothstep((streak - 0.58) / 0.12))
            rose = math.exp(-((x + 2) / 34.0) ** 2) * (1 - u)
            c = mix(c, ramp('yk_bison_dusk', 4.6 + 0.6 * g), (0.35 + 0.15 * g) * rose)
            put(im, x, y, c)
    # the crack: a crisp line wandering along the ice
    y = 39.6
    for x in range(14, 47):
        y += 0.35 * (noise(x, 0, 409) - 0.5)
        yy = int(round(y + 0.25 * math.sin(x / 3.0)))
        put(im, x, yy, ramp('yk_ice', 1.6), 0.7)
    # the far bank's snow edge and the near bank: a darker line under the upper bank, drifts breaking the rim
    for x in range(N):
        t0 = river_top(x + 0.5)
        put(im, x, int(math.floor(t0)), ramp('yk_snow', 3.0), 0.5)
        t1 = river_foot(x + 0.5)
        drift = vnoise(x, 0, 4.0, 411)
        yb = int(math.floor(t1 - 1.6 * smoothstep((drift - 0.55) / 0.2)))
        put(im, x, yb, ramp('yk_snow', 2.8), 0.55)


# ---- the meadow, the snowbank and the road

ROAD = 60.8


def road_top(x):
    return ROAD + 0.03 * (x - 32)


def meadow(im, art, g):
    """Deep snow, warm where the low light reaches the gentle rises, blue in the hollows and away from the sun, a
    little bluer with distance; dry sedge pokes through in a few clumps."""
    for x in range(N):
        y0 = int(math.floor(river_foot(x + 0.5))) + 1
        for y in range(y0, N):
            near = (y - 42) / 20.0
            rise = vnoise(x, y * 1.4, 9.0, 501)
            fine = vnoise(x, y * 1.3, 5.0, 502)
            sun = smoothstep((rise - 0.42) / 0.3) * (0.55 + 0.45 * smoothstep((44 - x) / 40.0))
            c = ramp('yk_snow', 4.6 + 0.7 * near + 0.5 * (fine - 0.5))
            c = mix(c, warm_snow(0.35 + 0.2 * near + 0.25 * g), (0.6 + 0.25 * g) * sun)
            put(im, x, y, c)


def snowbank(im, art, g):
    """The plow's low bank along the road: a rounded top lit pink, a blue face toward the road."""
    for x in range(N):
        top = road_top(x) - 2.4 + 0.6 * vnoise(x, 0, 5.0, 601)
        for y in range(int(math.floor(top)), N):
            d = y + 0.5 - top
            cov = min(1.0, y + 1 - top)
            if d < 1.2:
                c = mix(ramp('yk_snow', 5.6), warm_snow(0.55 + 0.2 * g), 0.7 * (0.5 + 0.5 * smoothstep((48 - x) / 40)))
            elif y + 0.5 < road_top(x) + 0.6:
                c = ramp('yk_snow', 3.4 + 0.4 * vnoise(x, y, 3.0, 602))
            else:
                break
            put(im, x, y, c, cov)


def road(im, art, g):
    """The plowed highway: packed snow, lilac-grey, two faint darker wheel tracks and the sky's rose on it."""
    for x in range(N):
        t = road_top(x) + 0.6
        for y in range(int(math.floor(t)), N):
            v = (y - t) / (N - t)
            c = ramp('yk_snow', 3.6 + 0.5 * v + 0.3 * (vnoise(x, y, (8.0, 1.0), 701) - 0.5))
            if abs(y - (t + 1.6)) < 0.6 or abs(y - (t + 3.9)) < 0.6:
                c = mix(c, ramp('yk_snow', 2.9), 0.5)
            c = mix(c, ramp('yk_bison_dusk', 4.4 + 0.4 * g), (0.18 + 0.08 * g) * math.exp(-((x + 4) / 40.0) ** 2))
            put(im, x, y, c)


# ---- the bison: small, whole, side on; facing left here, mirrored for the others

# K head (dark brown, lighter than the hindquarters, so that its eye E shows), S the tawny shaggy cape over hump and
# shoulders, s its shade, D the slim dark hindquarters, B the hanging beard, h the pale horn over the brow, L near
# leg, l far leg, t the thin tail and T its tuft, held against the hind leg. Three sizes for depth: 'near' (15
# columns, 10 rows), 'mid' (13 x 8) and 'far' (9 x 6), hooves on the last row. The hump peaks right over the front
# legs, well above the head in every pose; the legs stand in two pairs with a gap under the belly. Frost is laid by
# rule along the hump's top only.
BISON = {
    'near': {
        'graze':  [".....SSS.......",
                   "....SSSSSS.....",
                   "...SSSSSSSDD...",
                   "...hSSSSSSDDDD.",
                   "..KKSSSSSSDDDDD",
                   ".KKKKSSSsDDDDD.",
                   ".KEKKsSss..Llt.",
                   ".KKKBss.s..LlT.",
                   ".KKBB.Ll...Ll..",
                   ".KK.B.Ll...Ll.."],
        'up':     [".....SSS.......",
                   "....SSSSSS.....",
                   "...hSSSSSSDD...",
                   ".KKKSSSSSSDDDD.",
                   "KKEKSSSSSSDDDDD",
                   "KKKKKSSSsDDDDD.",
                   ".KKBBsSss..Llt.",
                   "..BB.ss.s..LlT.",
                   "...B..Ll...Ll..",
                   "......Ll...Ll.."],
        'left':   [".....SSS.......",
                   "....SSSSSS.....",
                   "...SSSSSSSDD...",
                   "...hSSSSSSDDDD.",
                   "..KKSSSSSSDDDDD",
                   "..KKKSSSsDDDDD.",
                   ".KEKKsSss..Llt.",
                   "KKKKBss.s..LlT.",
                   "KKKB..Ll...Ll..",
                   "KK.B..Ll...Ll.."],
        'back':   [".....SSS.......",
                   "....SSSSSS.....",
                   "...SSSSSSSDD...",
                   "...SSSSSSSDDDD.",
                   "...hSSSSSSDDDDD",
                   "...KKSSSsDDDDD.",
                   "...KEKss...Llt.",
                   "...KKKs.s..LlT.",
                   "...KKBLl...Ll..",
                   "....KBLl...Ll.."],
    },
    'mid': {
        'graze':  ["....SSS......",
                   "...SSSSSS....",
                   "...hSSSSSDDD.",
                   "..KKSSSSDDDDD",
                   ".KEKKsSsDDDD.",
                   ".KKKBss..Llt.",
                   ".KKB.Ll..LlT.",
                   ".K.B.Ll..Ll.."],
    },
    'far': {
        'graze':  ["..SS.....",
                   ".SSSSD...",
                   ".hSSSDDD.",
                   "KKSSsDDD.",
                   "KE.Ll.Llt",
                   "KB.Ll.LlT"],
        'up':     ["..SS.....",
                   ".hSSSD...",
                   "KESSSDDD.",
                   "KKSSsDDD.",
                   ".B.Ll.Llt",
                   "...Ll.LlT"],
    },
}
# the calf: smaller, a low hump, a lighter tawny coat; graze, stand, and 'turn', shortened as it turns round;
# E is its eye
CALF = {
    'graze': ["...CC...",
              "..CCCcc.",
              ".kCCCccc",
              "kECCcccc",
              "k..Ll.Ll",
              "k..Ll.Ll"],
    'stand': ["...CC...",
              "kECCCcc.",
              "kkCCCccc",
              ".kCCcccc",
              "...Ll.Ll",
              "...Ll.Ll"],
    'turn':  ["...CC...",
              ".kECCc..",
              ".kkCCcc.",
              "..kCccc.",
              "..Ll.Ll.",
              "..Ll.Ll."],
}
# the calf stepping, a pixel a pose: a wide pose, then a passing one, for each diagonal pair of legs in turn. L is a
# near leg, l a far one. A hoof set down in front stands there for the next two poses while the body passes over it, and
# every leg is two pixels long in every pose. Drawn facing left, and
# mirrored on the way back.
CALF_BODY = ["...CC....",
             "kECCCcc..",
             "kkCCCccc.",
             ".kCCcccc."]
CALF_STEPS = [["...Ll.lL.",
               "..L.l.l.L"],
              ["...Ll.Ll.",
               "...Ll.Ll."],
              ["...lL.Ll.",
               "..l.L.L.l"],
              ["...lL.lL.",
               "...lL.lL."]]
CALF.update({f'step{i}': CALF_BODY + legs for i, legs in enumerate(CALF_STEPS)})
HIDE = {'E': 0.0, 'K': 4.4, 'S': 7.7, 's': 6.0, 'D': 1.6, 'B': 1.0, 'L': 0.4, 'l': 1.2, 't': 4.4, 'T': 0.4,
        'C': 8.2, 'c': 6.6, 'k': 4.4}
HORN = '#E3D5DD'


def sprite_pixels(rows, x0, foot, flip, g):
    """A sprite's pixels {(x, y): colour}, its bottom row on row `foot`, left column at x0, mirrored when flip. Light by
    rule: frost (F) and any coat pixel open to the sky above take a pink-cream rim; pixels open to the sun on the left
    take a warm lighter edge."""
    h, w = len(rows), len(rows[0])
    cells = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != '.':
                cells[(w - 1 - i if flip else i, j)] = ch
    out = {}
    frost = mix(ramp('yk_snow', 6.4), ramp('yk_pink_sun', 4.2), 0.35 + 0.2 * g)
    frost_dim = mix(ramp('yk_snow', 4.6), warm_snow(0.4 + 0.2 * g), 0.4)
    for (i, j), ch in cells.items():
        x, y = x0 + i, foot - (h - 1 - j)
        if ch == 'F':
            top = (i, j - 1) not in cells
            c = mix(ramp('yk_bison_hide', 5.6 if top else 4.4), frost, 0.75 if top else 0.45)
        elif ch == 'h':
            c = HORN
        else:
            s = HIDE[ch]
            open_up = (i, j - 1) not in cells
            open_left = (i - 1, j) not in cells
            if ch in 'SC' and open_up:
                c = mix(ramp('yk_bison_hide', s), frost, 0.8)                  # frost along the hump's top
            elif ch in 'SsCc' and open_left:
                c = ramp('yk_bison_hide', min(10.0, s + 0.9 + 0.3 * g))         # the low sun's edge
            else:
                c = ramp('yk_bison_hide', s)
        out[(x, y)] = c
    return out


# the herd: (left column, the row its hooves stand on, mirrored to face right)
# A herd in depth: two small ones far off by the river (one apart on the right), one in the middle ground on the
# left, the mother in the middle with her calf, and the sweeper near and largest. (left column, hoof row, faces right,
# size, its head when not sweeping)
HERD = [(47, 44, False, 'far', 'graze'), (25, 42, True, 'far', 'up'), (5, 48, True, 'mid', 'graze'),
        (16, 57, False, 'near', 'graze'), (33, 51, True, 'mid', 'graze')]
SWEEPER, MOTHER = 3, 4
CALF_START = (54, 52)                          # the calf's left column and hoof row at frame 0, grazing apart
CALF_END_X = 46                                # close beside its mother


def calf_state(p):
    """(left column, pose, facing right) of the calf at pose p."""
    x0, _ = CALF_START
    a, b = TROT
    if p < a - 1:
        return x0, 'graze', False
    if p == a - 1:
        return x0, 'stand', False
    if p <= b:
        k = min(p - a + 1, x0 - CALF_END_X)
        return x0 - k, f'step{(k - 1) % 4}' if k < x0 - CALF_END_X else 'stand', False
    c, _ = WANDER
    if p < c:
        return CALF_END_X, 'stand', False
    k = p - c
    if k in (0, x0 - CALF_END_X):
        return CALF_END_X + k, 'turn', k == 0         # turning away from its mother, and round again at the end
    if k < x0 - CALF_END_X:
        return CALF_END_X + k - 1, f'step{(k - 1) % 4}', True     # the step sprites are a column wider at the rear
    return x0, 'graze', False


def head_pose(j, p):
    if j == SWEEPER:
        return SWEEP.get(p, 'graze')
    return HERD[j][4]


def rows_of(j, p):
    return BISON[HERD[j][3]][head_pose(j, p)]


def bison_pixels(j, p, g):
    x0, foot, flip = HERD[j][:3]
    return sprite_pixels(rows_of(j, p), x0, foot, flip, g)


def nose(j, p):
    """Where bison j's muzzle is at pose p: (x, y)."""
    x0, foot, flip = HERD[j][:3]
    rows = rows_of(j, p)
    best = None
    for jj, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == 'K' and (best is None or (i, -jj) < (best[0], -best[1])):
                best = (i, jj)
    i, jj = best
    w = len(rows[0])
    x = x0 + (w - 1 - i if flip else i)
    return x + (1 if flip else -1), foot - (len(rows) - 1 - jj)


def shadow(im, pix, g):
    """The animal's long blue shadow: each pixel laid along the snow away from the low sun on the left."""
    if not pix:
        return
    foot = max(y for _, y in pix)
    for (x, y) in pix:
        h = foot - y
        for t in (0.0, 0.5):
            sx = x + 1.9 * (h + t) + 1
            sy = foot + 0.18 * (h + t) + 0.2
            put(im, int(round(sx)), int(round(sy)), ramp('yk_snow', 2.9 - 0.3 * g), 0.32)


# frosted dry grass, grey-green to straw: exact colours, which fitted() keeps
GRASS = ('#5C6A5A', '#7F8A6C', '#A8AC84')
CRATER = ["..ooo...",
          ".xxxxo..",
          "xxxxxxx.",
          ".xxxxx.."]


def patch(im, cx, cy, amount, seed):
    """A cleared feeding patch at the muzzle (cx, cy): a low hollow of dry grass where the snow is swept aside, its
    back edge darkest, the thrown snow heaped pale behind it (CRATER). `amount` 0..1 of its full size: each pixel
    clears at its own place in order outward from the muzzle, so the patch grows and fills back without blinking."""
    for j, row in enumerate(CRATER):
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            x, y = int(round(cx)) + i - 3, int(round(cy)) + j - 2
            rank = (abs(i - 3) / 4.0 + abs(j - 2) / 3.0) * 0.8 + 0.2 * noise(x, y, seed)
            if rank >= amount:
                continue
            if ch == 'x':
                put(im, x, y, GRASS[min(2, int(1.7 * noise(x, y, seed + 1) + 0.5 * j))])
            else:
                put(im, x, y, warm_snow(0.6), 0.5)


def sweeper_patch(p):
    """How far the sweeper's patch is cleared at pose p: it grows with each swing of the head, then fine snow sifts
    back into it a step at a time, and by the loop's end it is as small as at frame 0."""
    small, full = 0.6, 1.4
    if p < REFILL[0]:
        return min(full, small + 0.16 * sum(1 for q in SPURTS if q <= p))
    left = (REFILL[1] - p) / (REFILL[1] - REFILL[0] + 1)
    return small + (full - small) * round(left * 5) / 5


def spurt(im, p, g):
    """Snow thrown aside as the sweeper's head swings: a little spray in front of the muzzle, on the pose of the swing
    and fading on the next."""
    for q in SPURTS:
        age = p - q
        if age not in (0, 1):
            continue
        nx, ny = nose(SWEEPER, q)
        # a small uneven fan of snow, thrown forward when the head swings out and up over the chest when it swings in
        pts = [(nx, ny - 1, 1.0), (nx - 1, ny - 1, 0.9), (nx - 2, ny - 2, 0.6), (nx - 1, ny - 3, 0.35)] \
            if SWEEP[q] == 'left' else [(nx, ny - 1, 1.0), (nx, ny - 2, 0.8), (nx - 1, ny - 3, 0.5)]
        a = 0.85 if age == 0 else 0.4
        for x, y, k in pts:
            put(im, x, y - age, warm_snow(0.6 + 0.2 * g), a * k)


def breath(im, p, g):
    """Small clouds of frost from the muzzles in turn: a soft puff that swells, rises a little and fades, pale and
    warm on top, a lilac shade on its underside so that it shows on the snow."""
    top = mix('#FFF2F0', ramp('yk_pink_sun', 3.6), 0.4 + 0.15 * g)
    under = mix(ramp('yk_snow', 3.0), ramp('yk_pink_sun', 2.4), 0.35)
    for j, start in PUFFS:
        age = (p - start) % BEATS
        if age >= PUFF_LIFE:
            continue
        nx, ny = nose(j, start % BEATS)
        flip = HERD[j][2]
        dirx = 1 if flip else -1
        cx = nx + dirx * (0.4 + 0.3 * age)
        cy = ny - 0.8 - 0.75 * age
        r = 1.6 + 0.4 * age
        strength = min(1.0, (age + 1) / 3.0) * (1 - smoothstep((age - 2.5) / (PUFF_LIFE - 2.5)))
        for y in range(int(cy - r) - 1, int(cy + r) + 2):
            for x in range(int(cx - r) - 2, int(cx + r) + 3):
                lean = (cy + r - (y + 0.5)) * 0.35 * dirx                  # the plume leans as it rises
                d = math.hypot((x + 0.5 - cx - lean) / (r * 0.95), (y + 0.5 - cy) / (r * 1.2))
                if d >= 1.0:
                    continue
                wisp = vnoise(x * 1.0 - dirx * 0.5 * age, y + 0.8 * age, 1.6, 811 + j)
                a = (1.9 * (1 - d * d) - 0.9 * (wisp - 0.35)) * strength
                a = max(0.0, min(1.0, a))
                a = round(a * 8) / 8
                c = mix(top, under, 0.8 * smoothstep(((y + 0.5 - cy) / r - 0.1) / 0.8))
                put(im, x, y, c, 0.95 * a)


# ---- diamond dust: fine ice crystals catching the light one at a time

_BUSY = set()


def busy():
    """Every pixel an animal, a breath or a spray covers at any pose, and its neighbours: no crystal shines there, so
    no bright point ever sits on a dark coat like an eye."""
    if not _BUSY:
        for p in range(BEATS):
            pix = set()
            for j in range(len(HERD)):
                pix |= set(bison_pixels(j, p, 0.0))
            cx, cpose, cflip = calf_state(p)
            pix |= set(sprite_pixels(CALF[cpose], cx, CALF_START[1], cflip, 0.0))
            im = np.zeros((N, N, 3))
            breath(im, p, 0.0)
            spurt(im, p, 0.0)
            pix |= {(int(x), int(y)) for y, x in zip(*np.nonzero(im.sum(axis=2)))}
            _BUSY.update((x + dx, y + dy) for x, y in pix for dx in (-1, 0, 1) for dy in (-1, 0, 1))
    return _BUSY


def crystals(art):
    rnd = random.Random(901)
    out = []
    while len(out) < 10:
        x, y = rnd.randint(1, 62), rnd.randint(28, 50)
        if (x, y) in busy() or any(abs(x - a) + abs(y - b) < 6 for a, b, _ in out):
            continue
        out.append((x, y, rnd.randint(0, BEATS - 1)))
    return out


def sparkle(im, p, art):
    for x, y, start in crystals(art):
        age = (p - start) % BEATS
        level = (0.35, 0.8, 1.0, 0.6, 0.25)[age] if age < 5 else 0.0
        if level:
            put(im, x, y, '#FFF4EC', 0.75 * level)


# ---- one pose

_BACK = {}


def backdrop(art):
    """The still scene twice, in the quiet light and the deep pink one, and the weight of the change per pixel."""
    if art in _BACK:
        return _BACK[art]
    pair = []
    for g in (0.0, 1.0):
        im = np.zeros((N, N, 3))
        sky(im, art, g)
        hills(im, art, g)
        far_bank(im, art)
        river(im, art, g)
        meadow(im, art, g)
        snowbank(im, art, g)
        road(im, art, g)
        side_trees(im, art)
        for j, sd in ((0, 951), (2, 952), (4, 953)):     # old feeding craters at the grazers' muzzles
            nx, ny = nose(j, 0)
            patch(im, nx, ny, 1.0 if HERD[j][3] == 'mid' else 0.7, sd)
        pair.append(im)
    w = np.ones((N, N))
    if not art:
        for y in range(N):
            for x in range(N):
                w[y, x] = 1 - calm_zone(x, y)
    _BACK[art] = (pair[0], pair[1], w)
    return _BACK[art]


def glow_at(p):
    return round(env(p, GLOW_RISE, GLOW_FALL) * 6) / 6


def frame_at(p, art):
    lo, hi, w = backdrop(art)
    g = glow_at(p)
    im = lo + (hi - lo) * (g * w)[..., None]
    nx, ny = nose(SWEEPER, 0)
    patch(im, nx, ny, sweeper_patch(p), 954)
    animals = []
    for j in range(len(HERD)):
        animals.append(bison_pixels(j, p, g))
    cx, cpose, cflip = calf_state(p)
    animals.append(sprite_pixels(CALF[cpose], cx, CALF_START[1], cflip, g))
    for pix in animals:
        shadow(im, pix, g)
    order = sorted(range(len(animals)), key=lambda i: max(y for _, y in animals[i]))
    for i in order:
        for (x, y), c in animals[i].items():
            put(im, x, y, c)
    spurt(im, p, g)
    breath(im, p, g)
    sparkle(im, p, art)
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
KEEP = {sky_colour(y) for y in range(0, 30, 2)}
PALETTE = """
160C12.000000 B88EA8.5DEDBA 374087.2494F3 8E5E3F.FDFE0F 6A70B5.E7B597 4D2D25.000000 8A94D0.B14208 261F2F.98467D
1C3A69.16CD90 5D4550.4FFA95 794C34.000000 C5787C.478E72 9379B3.9A303B 5E5391.75C9B2 3D5F94.D30507 E3D5DD.207030
D7AEC2.A42050 A06589.47F572 AB8EBB.C9CCF3 B4779F.EF0A32 5463AD.18C7AA 37304B.AFF726 443F65.B4226B 7D5D9F.5E3B18
241419.000000 4B4B8F.F0579D 996745.ECF95C 6C422F.000000 7B87C8.56760A 755C70.BB00EC 040E19.FF4E47 323A69.A23280
25367B.A65250 4053A1.3BF108 A882A2.87EBF3 C3868B.0A10CE 4A4979.709C3E 938BC2.CEA37A 4D3C4E.990CAE 6B6796.F2C973
B9819D.0C7A52 234879.8F9ECD 5D6CB5.2BDD4E A276AC.E2D19E 325588.9509BC 534869.5E6861 99679F.03B64F BBBBD6.9A0033
856CA2.8CBAE9 312436.196CBE CE99B4.496CC9 19263E.18CC9A 828CCB.C7F158 9C82B0.936DD1 8077B6.C4179B 5F517E.586E5B
6467AC.E70B87 506295.4DD19E 746CAD.B3D8E3 979CCE.21EFF2 40458C.68F182 B394B2.3D903C A6754C.E800E8 2B4383.91F654
BAA7C9.6E006E 292B45.C3278D 8B83BE.1B0F65 7382B4.552332 73618C.BBBDAE 6A494C.06E122 B8778D.49A38E 413654.EF9758
A294C6.5EF76E 0D1322.50D86E 3D589A.259FE5 9782BB.30390B 505CA5.072B2C 544F90.4C3ECD 845539.6464C8 5D3F47.1FCD4A
BFB8BA.1A669A B083AE.3E9D3C 99959A.5DBA2F 8C629E.9AC7EC A37572.0080C0 C1715B.008000 757578.72AB00 6E5B94.451A3B
6C5680.04A0D3 98798D.8A4FD9 5C63A6.E116B2 394C98.21645B 4F4258.576D36 AC7094.7B6351 9499CB.81DB5A 385B91.C4A264
8E8DC7.22ACE1 816579.3EA89F 6B79BD.DEB945 555383.B900F8 20305F.C90012 D0C8D9.17E9D1 8270AC.0EC8C3 B76866.800080
495492.0579A1 322A41.F60DC6 3F4D7E.BCD2AC 5E66AE.02B4A6 8B7AA5.923513 926A98.F6F97F 946863.008080 1F1117.C1C55F
C37E9E.2209AF 6A6AAF.13310F 476295.2924D9 A8769C.E8C999 675165.C4BF9B BE8996.71BE35 534C77.BB02ED B17BA6.1EAE06
2D3B81.A04FF7 796095.39F414 BB6E86.7DEC4B 946FA7.E4E4AA 535895.355EBA A17EB5.5F8D88 67609F.FEEB27 5F5786.4D7DAE
153563.880000 A696C1.2AB27B 37242B.3535B5 9187C0.DB1404 7775B7.67AA88 AC719F.396096 8F6E81.004050 3B438A.F2327F
9D7AA9.AC6D33 B0817F.009ACD B988A2.6BD79E 57404D.A51601 636595.61A84A E0C2D1.008000 846596.07AD03 998CBA.94714A
76689E.A7B614 485080.BD8AD9 24263D.0054D8 987CB4.637ED0 858FCD.B5CA5C BC8191.012C5A CDAAC5.1284E6 8B74AD.9A06F0
B1AAB6.ABAB00 AE7899.1EF674 2B4071.BBBB9E 6E67A9.06EDF1 5C5C9A.ECE7AE 48549B.84C430 4C4266.8F6DB0 6370B6.94CDB7
443B5F.484DFB BF7C84.86789B A384AA.23CFBD 443447.4E6427 3B4D91.D8DC08 324377.5EBD75 A578A4.3AAD8E 7C6EA9.7E8D2B
D4A2BA.EFC444 3E509B.757314 7A72B2.65E428 865A51.000000 5868B1.431EA5 4558A4.864B30 63454B.35843E 213664.90F718
7E5038.78044E 4B5EA9.6A1A08 2A2237.56B0AD 45488E.A7742E 644951.73390A B27694.2CF824 3B3D65.812C5A 424472.E8B573
392D41.20053A 665992.073B4F 314D8D.B6C0B6 303861.98D76A BA7A9C.3F0A81 878AC6.7A639A 9297D0.9DF1D7 1B203A.C4F098
3C6499.85FB7B 8D7293.C64680 D2C9CE.805500 A26E9E.26039F 8777B4.AFDFF7 513A48.58080D 9192CA.B52117 9585B6.DD9A6F
C07581.D507B4 C29EBE.32C000 70629C.C9BCE3 4A5FA0.F60185 586294.7C73D8 7171B3.262C60 AD95B8.647FB4 A89ECA.6666B3
2B1C25.0CD1C6 917CB7.1CE5A4 9F8AB2.D3B547 BF93B0.5D2141 9776AE.D1AD25 D07B6D.000000 5D4D70.A3F083 B29EC4.E400E4
AE849D.409EB8 6A6FB0.73C2E9 A1715E.000000 535B9F.DB1E53 B3718F.26A72B AE5E73.808080 9892C3.DF64B2 6466A4.DFE3CF
C4B6CF.80E0E0
"""


def fitted(film):
    """The film in the approved colours, each pixel in the nearest one (KEEP stays exact)."""
    parts = [[bytes.fromhex(h) for h in c.split('.')] for c in PALETTE.split()]
    pal = np.array([[a + b / 256 for a, b in zip(*p)] for p in parts])
    cols, at = np.unique(film.round().astype(int).reshape(-1, 3), axis=0, return_inverse=True)
    near = pal[np.argmin(((cols[:, None] - pal[None]) ** 2).sum(-1), axis=1)].round()
    kept = [i for i, c in enumerate(cols) if hexc(c) in KEEP or hexc(c) in GRASS]
    near[kept] = cols[kept]
    return near[at.reshape(-1)].reshape(film.shape)


def paint_version(v):
    fr = fitted(film(v.art))
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'herd')


if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint_version, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops()[:5]}, keep=KEEP)
    pk.finish(problems, code)
