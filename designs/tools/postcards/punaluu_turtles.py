"""punaluu-turtles: Black Sand Beach, a design of the Hawaii series.

The picture. Punaluʻu on the Big Island in late-afternoon gold, seen from the beach looking along the shore and out to
sea. A curve of jet-black sand sweeps from the near right away to a low point on the left, where a strip of coconut
grove stands on dark lava at the horizon. The black sand carries a faint sparkle; the sea beyond it runs from deep
Pacific blue at the horizon to turquoise near the shore, with a gold glitter under the glow low on the right. Dark lava
ledges lie in the shallows; lines of surf roll in over them and run up the black sand in white lace. Two tall coconut
palms lean over the beach from the sides, a third stands small on the far point. The sky is soft blue overhead, cream
and honey toward the horizon, with a few cream trade-wind clouds lit gold beneath. Three green sea turtles rest on the
sand like smooth stones, each a domed olive-brown shell with paler scutes, a small rounded head on the sand and front
flippers spread: one at the water's edge, one higher up the beach on the left, one in the foreground.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: a wave just breaking over the lava ledge, the turtles resting, the
wash drawn back. The wave's lip whitens over several poses into a line of foam that rolls in, runs up the black sand
in a lacy sheet, reaches the turtle at the water's edge and washes round it, then draws back, leaving the sand glossy
with the sky's gold and a few sparkles that slowly dull. The turtle by the water lifts its head and settles again; a
breath of trade wind sways the palms; the next wave comes up behind and is just breaking where the loop began.

How it is drawn. The shore is a curve, near at the right and far at the left; the sea between the horizon and that
curve has a depth coordinate (0 at the horizon, 1 at the shore), so swells, ledges and foam follow the beach. Every
crest is a copy of the one before, a loop behind, so the sea joins honestly. Foam has a lace texture fixed in place and
an envelope that moves, so each pixel whitens once and clears once. The turtles are fixed hand-drawn sprites; the
palms' crowns are drawn at four times the panel's size (fronds as arching stalks with leaflets on their lower side, in
clumps with gaps) and reduced.

The face. The clock and the date sit on the still sky. The far point, the sea and the beach lie below row 28; the palms
rise in the side columns, and their fronds beside the clock hold still.
"""
import math
import os
import random
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'punaluu-turtles'
POSES = 32
META = {"title": "Black Sand Beach", "category": "nature",
        "description": "Green sea turtles rest on the black sand of Punaluʻu as white surf rolls in under coconut "
                       "palms in the late-afternoon gold. #hawaii #bigisland #pixelart"}

pk.register_ramps({
    # the sea: deep Pacific blue at the horizon, cobalt, teal, turquoise over the shallows, a pale crest
    'hi_punaluu_sea': pk.make_ramp(['#0A1E4E', '#10306E', '#16468A', '#1C5C9C', '#2274A8', '#2A8CB0', '#38A2B4',
                                    '#56B8B6', '#84CEBC', '#B6E2CC', '#E2F4E2'], 13),
    # the glitter under the glow: blue, a pale grey-gold, gold, cream, never khaki
    'hi_punaluu_glitter': pk.make_ramp(['#3A6AA8', '#8AA4C0', '#D8C8A4', '#FFDC9C', '#FFEEC4', '#FFF8E8']),
    # surf and foam: blue-lilac in its shade, cream in the low sun
    'hi_punaluu_foam': pk.make_ramp(['#4C5C90', '#8494BC', '#C0C8DA', '#ECEAE4', '#FFF4E2', '#FFFCF4']),
    # jet-black sand: violet-black, with the low sun's warmth only on its brightest grains
    'hi_punaluu_sand': pk.make_ramp(['#060509', '#0C0A12', '#13101A', '#1B1722', '#24202C', '#302936', '#3E3442',
                                     '#52444E', '#6C5858', '#8E7464', '#BCA080'], 11),
    # lava ledges: black, a brown-violet, a warm edge where the low sun catches the wet rock
    'hi_punaluu_lava': pk.make_ramp(['#050408', '#0E0B12', '#18131A', '#241C22', '#32272A', '#46362E', '#604834',
                                     '#82603C', '#AA8048'], 11),
    # coconut trunks in the low gold light
    'hi_punaluu_trunk': pk.make_ramp(['#1A1420', '#2C2228', '#403030', '#58423A', '#725844', '#927050', '#B48C60',
                                      '#D8AE78', '#F4D29C'], 11),
    # the grove on the far point, hazed by distance
    'hi_punaluu_grove': pk.make_ramp(['#1C3040', '#24403E', '#2E523E', '#3E6440', '#587646', '#7C8C52', '#A6A464'], 11),
    # a turtle's shell: dark olive-brown in its shade, olive, a pale gold-olive on its lit dome
    'hi_punaluu_shell': pk.make_ramp(['#1A1812', '#28261A', '#383422', '#4A442A', '#5C5430', '#706638', '#867A42',
                                      '#9E9052', '#BAAA6C'], 11),
})

SKY = [(0, '#6A9AD6'), (7, '#84AEDC'), (13, '#A6C2DC'), (18, '#CACED0'), (22, '#E8D6B8'), (26, '#F8DAA6'),
       (30, '#FFD898'), (63, '#FFD898')]
GLOW = '#FFEDBE'

LEAF_DARK, LEAF_MID, LEAF_LIT, LEAF_RIM = '#14302E', '#22503A', '#3E7040', '#D8B460'
NUT, NUT_LIT = '#3A2A1C', '#7E5A30'

# ---- the layout of each version
ART = dict(
    H=24, glow=(66, 21, 30),
    shore=(41.0, 25.6, 3.0),               # the shore's row at the near left, at the far right, and its curve
    point=[(43, 24.6), (47, 22.8), (51, 21.4), (55, 20.5), (59, 20.0), (64, 19.8)],
    clouds=[(14.5, 2, 26, 2.6, 1), (9.5, 18, 36, 2.0, 2), (19.0, 24, 46, 2.2, 3)],
    turtles=[dict(x=22, below=4.5, face=-1, edge=True),
             dict(x=8, below=10.5, face=1),
             dict(x=40, below=8.5, face=-1)],
    run=7.0,
    ledges=[(10, 0.72, 4.5), (41, 0.7, 4.0), (55, 0.72, 2.5)],
    palms=[dict(base=(4, 66), ctrl=(1, 40), crown=(9, 15), w=(3.0, 2.0), seed=1,
                fronds=[(200, 9, 60), (170, 9, 60), (232, 8, 50), (270, 6, 40), (305, 8, 60), (338, 10, 75),
                        (20, 11, 75), (55, 8, 40), (110, 8, 30), (140, 9, 45)]),
           dict(base=(62, 66), ctrl=(64, 34), crown=(51, 7), w=(3.2, 2.0), seed=2,
                fronds=[(188, 13, 80), (160, 11, 70), (214, 11, 75), (250, 7, 55), (292, 7, 55), (330, 11, 75),
                        (8, 12, 75), (40, 9, 50), (122, 9, 35), (80, 8, 30)])],
    small_palm=dict(base=(57, 25), top=(58, 20)),
    leaf=2.6)
FACE = dict(
    H=29, glow=(66, 26, 28),
    shore=(46.0, 30.6, 3.0),
    point=[(45, 29.6), (49, 28.0), (53, 26.9), (57, 26.2), (64, 25.8)],
    clouds=[(26.5, -6, 9, 1.8, 1), (25.0, 56, 72, 2.0, 2)],
    turtles=[dict(x=22, below=4.3, face=-1, edge=True),
             dict(x=8, below=9.0, face=1),
             dict(x=40, below=7.5, face=-1)],
    run=6.0,
    ledges=[(31, 0.7, 3.5), (45, 0.72, 3.0), (55, 0.72, 2.0)],
    palms=[dict(base=(2, 66), ctrl=(0, 48), crown=(6, 33), w=(2.8, 2.0), seed=1,
                fronds=[(200, 8, 60), (170, 8, 60), (232, 7, 50), (270, 5, 40), (305, 7, 60), (338, 9, 75),
                        (20, 9, 75), (55, 7, 40), (110, 6, 30), (140, 7, 45)]),
           dict(base=(61, 66), ctrl=(64, 36), crown=(59, 7), w=(2.8, 1.8), seed=2,
                fronds=[(300, 5, 40), (335, 6, 60), (8, 7, 70), (40, 8, 50), (80, 9, 30), (115, 9, 35),
                        (150, 6, 50), (250, 4, 30)])],
    small_palm=None,
    leaf=2.3)


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def interp(points, x):
    if x <= points[0][0]:
        return points[0][1]
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
    return None


def shore(L, x):
    """The row where the black sand begins at column x: near and low at the left, curving away to the far point at
    the right."""
    a, b, p = L['shore']
    u = min(1.0, max(0.0, (x + 0.5) / N))
    return a - (a - b) * u ** p


def wind(P):
    """A breath of trade wind, 0..1: up over poses 4-10, held, and settled by 22."""
    return min(smoothstep((P - 4) / 6.0), 1.0 - smoothstep((P - 13) / 9.0))


# ---- the story's timing, in poses

def D(tau):
    """A swell's place between the horizon (0) and the shore (1) at age tau loops. Three lines are always in sight:
    one far out, one rolling in over the outer water (0.25 to 0.6 over a loop), and the one that breaks over the lava
    ledge (0.6) at tau 0 and reaches the sand at about tau 0.31."""
    if tau < -1:
        return 0.25 * math.exp(2.2 * (tau + 1))
    if tau < 0:
        return 0.25 + 0.35 * (tau + 1)
    return 0.6 + 1.3 * tau


def breaking(tau):
    """How white the breaking wave is, 0..1: the lip whitens from just before tau 0 over several poses."""
    return smoothstep((tau + 0.05) / 0.14)


def lip(tau):
    """The thin white crest of a line still rolling in: it whitens as the line comes nearer, under the break."""
    return 0.62 * smoothstep((D(tau) - 0.12) / 0.3) if tau < 0.05 else 0.0


def runup(P):
    """How far the wash runs up the sand (0..1), and how glossy the sand is where it ran."""
    up = min(smoothstep((P - 9.5) / 4.5), 1.0 - smoothstep((P - 15.0) / 5.0))
    wet = min(smoothstep((P - 14.5) / 4.0), 1.0 - smoothstep((P - 19.0) / 11.0))
    return up, wet


def head_up(P):
    """The turtle at the water's edge lifts its head as the wash draws back, and lays it down again."""
    return 18 <= P <= 24


# ---- sky, clouds and the far point

def sky_colour(L, x, y):
    c = pk.stops_colour(SKY, y)
    gx, gy, gr = L['glow']
    d = math.hypot(x + 0.5 - gx, (y + 0.5 - gy) * 1.7)
    if d < gr:
        c = mix(c, GLOW, 0.8 * (1 - d / gr) ** 1.6)
    return c


def clouds(f, L, art):
    """Low trade-wind clouds: a few rounded cream heads over a flat base, lit gold underneath."""
    gx, gy, gr = L['glow']
    for cy, x0, x1, thick, seed in L['clouds']:
        for x in range(max(0, x0), min(N, x1 + 1)):
            if not art and 10 <= x <= 54:
                continue
            u = (x - x0) / max(1, x1 - x0)
            env = math.sin(math.pi * min(1.0, max(0.0, u))) ** 0.6
            th = thick * env * (0.5 + 0.8 * vnoise(x, seed, 3.0, 30 + seed))
            if th < 0.7:
                continue
            for y in range(int(math.floor(cy - th)), int(math.floor(cy)) + 1):
                up = cy - (y + 0.5)
                if not (0 <= y < N) or up > th or up < -0.5:
                    continue
                near = max(0.0, 1 - math.hypot(x - gx, (y - gy) * 1.6) / (gr * 1.4))
                under = mix('#FFD49C', '#FFE2A8', near)
                body = mix('#F2E6D4', '#FFF2DC', near)
                shadow = '#D8CCC8'
                if up < 0.6:
                    c, a = under, 0.9
                elif up < 1.5:
                    c, a = mix(under, shadow, 0.5), 0.9
                else:
                    c, a = (body if up > th - 1.2 else shadow), 0.85
                f[(x, y)] = mix(f[(x, y)], c, a)


def back(L, x):
    """No grove behind the sand in this layout: the beach runs to the panel's foot."""
    return None


def far_point(f, L):
    """The low point at the far right end of the beach: a coconut grove hazed by distance on dark lava, down to the
    beach's far end."""
    H = L['H']
    pts = L['point']
    for x in range(int(pts[0][0]), N):
        top = interp(pts, x + 0.5)
        if top is None:
            continue
        top += 1.8 * (vnoise(x, 0, 1.4, 12) - 0.5) * smoothstep((x - pts[0][0]) / 4.0)   # ragged crowns
        bot = min(shore(L, x), H + 1.0)
        for y in range(max(0, int(math.floor(top))), int(math.ceil(bot))):
            if y + 0.5 < top:
                continue
            down = y + 0.5 - top
            if y >= H and top < H - 1:                        # the lava at the point's foot, hazed
                c = mix(shade('hi_punaluu_lava', 3.0), '#4A5070', 0.35)
            else:
                s = 4.4 - 1.6 * smoothstep(down / 4.0) + 1.6 * (vnoise(x, y, 1.6, 13) - 0.5)
                s += 1.2 * smoothstep((vnoise(x * 1.3, y * 0.8, 2.2, 14) - 0.55) / 0.2)
                if down < 0.9:
                    s += 1.6
                c = mix(shade('hi_punaluu_grove', max(0.0, s)), '#B8B6C6', 0.22 * (1 - smoothstep(down / 5.0)))
            if down < 0.5:
                c = mix(sky_colour(L, x, y), c, 0.55)
            f[(x, y)] = c


def small_palm(f, L):
    """A small coconut palm on the far point: a thin leaning trunk and a tuft of drooping fronds."""
    sp = L['small_palm']
    if not sp:
        return
    (bx, by), (tx, ty) = sp['base'], sp['top']
    for (x, y) in pk.line(bx, by, tx, ty):
        f[(x, y)] = '#3C3A42'
    dark, lit = '#2C4A44', '#5C7A52'
    for (x, y), c in (((tx - 2, ty + 1), dark), ((tx - 1, ty), dark), ((tx, ty - 1), lit), ((tx + 1, ty), lit),
                      ((tx + 2, ty + 1), dark), ((tx - 3, ty + 2), dark), ((tx + 3, ty + 2), dark),
                      ((tx - 1, ty - 1), dark), ((tx + 1, ty - 1), lit)):
        if 0 <= x < N and 0 <= y < N:
            f[(x, y)] = c


# ---- the sea: swells, ledges, the breaking wave and its foam

def depth(L, x, y):
    H = L['H']
    return (y + 0.5 - H) / max(1.0, shore(L, x) - H)


def lace(x, y, seed=0):
    """Foam's lacy texture, fixed in place: 0.35..1."""
    return 0.35 + 0.65 * smoothstep((vnoise(x * 0.9, y * 1.6, 1.7, 80 + seed) - 0.25) / 0.5)


def ledge(L, x, y):
    """How much of a lava ledge lies at a water pixel, 0..1, and whether it is the ledge's lit top: a few low, long
    shelves of dark lava just inside the break, laid out by hand in the depth coordinate, their edges ragged."""
    best, top = 0.0, 0.0
    for cx, cd, hl in L['ledges']:
        def inside(yy):
            d = depth(L, x, yy)
            w = hl * (1.0 - ((d - cd) / 0.1) ** 2) + 2.4 * (vnoise(x / 1.3, yy, 1.0, 21) - 0.5)
            return abs(x + 0.5 - cx) < w
        if inside(y):
            best = 1.0
            top = 0.0 if inside(y - 1) else 1.0
    return best, top


_GLIT = {}


def glitter_map(L):
    """The gold shimmer under the glow: short dashes on one row in two, dense near the horizon on the right."""
    if id(L) in _GLIT:
        return _GLIT[id(L)]
    H = L['H']
    out = {}
    for y in range(H + 1, N):
        if (y - H) % 2 == 0:
            continue
        x = 34 + int(noise(y, 1, 62) * 4)
        i = 0
        while x < N:
            i += 1
            ln = 1 + int(noise(i, y, 66) * 2.4)
            if y >= shore(L, x) - 2:
                x += ln + 1
                continue
            z = (y - H) / 14.0
            w = smoothstep((x - 38 - 8 * z) / 18.0)
            if noise(i, y, 63) < 0.7 * w ** 0.8 * (1.0 - 0.5 * z):
                b = w ** 0.5 * (1.0 - 0.45 * min(1.0, z)) * (0.75 + 0.25 * noise(i, y, 67))
                for xx in range(x, min(N, x + ln)):
                    if y < shore(L, xx) - 2:
                        out[(xx, y)] = (b, x / 60.0 + 0.25 * noise(i, y, 65))
            x += ln + 1 + int(noise(i, y, 64) * 3)
    _GLIT[id(L)] = out
    return out


def sea(f, L, P):
    H = L['H']
    t = P / POSES
    for x in range(N):
        S = shore(L, x)
        span = S - H
        for y in range(H, int(math.ceil(S))):
            d = depth(L, x, y)
            if d >= 1 or y < H or (x, y) in L.get('_land', ()):
                continue
            s = 4.2 + 6.0 * d ** 1.3                         # deep blue far, turquoise over the shallows
            gx, gy, gr = L['glow']
            s += 1.2 * max(0.0, 1 - math.hypot(x - gx, (y - H) * 3.0) / gr) ** 1.4
            foam = 0.0
            for k in (0, -1, -2):
                tau = t + k
                dk = D(tau)
                delta = (d - dk) * span                         # rows shoreward of this crest
                A = 0.3 + 1.6 * d
                if dk > 1.05:
                    continue
                if 0 <= delta < 2.4:
                    s -= A * 0.9 * math.sin(math.pi * delta / 2.4)            # the trough in front
                elif -3.0 < delta < 0:
                    s += A * 0.6 * math.sin(math.pi * -delta / 3.0)           # the lit face behind
                b = breaking(tau)
                lp = lip(tau)
                if b > 0 or lp > 0:
                    lx = lace(x, y, 0)
                    head = smoothstep((1.0 - abs(delta + 0.2)) / 0.8)          # the white line at the crest
                    trail = smoothstep((delta + 1.0 + 5.0 * b) / 2.0) * (delta < -0.4) * 0.8
                    fade = 1.0 - smoothstep((dk - 0.9) / 0.15)
                    foam = max(foam, fade * max(max(b, lp) * head * (0.75 + 0.25 * lx), b * trail * lx))
            # the lace that always edges the shore
            edge = S - (y + 0.5)
            if edge < 1.0:
                foam = max(foam, 0.45 * (1 - edge) * lace(x, y, 3))
            c = shade('hi_punaluu_sea', max(0.0, min(12.0, round(s * 4) / 4)))
            gm = glitter_map(L).get((x, y))
            if gm:
                b, ph = gm
                g = b * (0.5 + 0.5 * math.cos(2 * math.pi * (t - ph)))
                if g > 0.08:
                    c = mix(c, shade('hi_punaluu_glitter', 2.0 + 7.0 * g), min(1.0, 0.35 + 0.8 * g))
            la, top = ledge(L, x, y)
            if la > 0.05:
                rock = shade('hi_punaluu_lava', 2.0 + 1.5 * vnoise(x, y, 1.2, 24) + 4.5 * top * (0.6 + 0.4 * vnoise(x, 0, 1.5, 23)))
                c = mix(c, rock, min(1.0, la * 1.1))
            elif ledge(L, x, y + 1)[0] > 0.3 or ledge(L, x - 1, y)[0] > 0.3 or ledge(L, x + 1, y)[0] > 0.3:
                foam = max(foam, 0.6 * lace(x, y, 7))                # water breaking white round a ledge
            if foam > 0.04:
                c = mix(c, shade('hi_punaluu_foam', 2.5 + 7.0 * foam), min(1.0, 0.15 + 0.85 * foam))
            f[(x, y)] = c


# ---- the black sand

_SPARK = {}


def sparkles(L):
    """Grains that catch the light: {(x, y): (strength, phase, wet)}. Dry ones lie anywhere on the beach and each
    glints once a loop; wet ones lie where the wash runs and glint while the sand is glossy."""
    if id(L) in _SPARK:
        return _SPARK[id(L)]
    rnd = random.Random(17)
    out = {}
    taken = set()
    for _ in range(4000):
        x, y = rnd.randrange(N), rnd.randrange(L['H'] + 2, N)
        S = shore(L, x)
        below = y + 0.5 - S
        if below < 0.5 or any((x + i, y + j) in taken for i in (-2, -1, 0, 1, 2) for j in (-1, 0, 1)):
            continue
        wet = below < L['run'] * reach_scale(L, x) * 0.95
        if wet and len([1 for v in out.values() if v[2]]) < 26:
            out[(x, y)] = (0.75 + 0.25 * rnd.random(), 16.5 + 9.0 * rnd.random(), True)
        elif not wet and len([1 for v in out.values() if not v[2]]) < 16 and rnd.random() < 0.25:
            out[(x, y)] = (0.3 + 0.25 * rnd.random(), rnd.random() * POSES, False)
        else:
            continue
        taken.add((x, y))
    _SPARK[id(L)] = out
    return out


def reach_scale(L, x):
    """How many rows of sand a full run-up covers at column x, as a share: more toward us."""
    H = L['H']
    a, b, _ = L['shore']
    return 0.4 + 0.6 * (shore(L, x) - b) / (a - b)


def mirror(L, x, below, k=2.4):
    """What wet black sand mirrors at `below` rows from the waterline: the cream sky low down, bluer higher up."""
    return mix(sky_colour(L, x, max(0.0, L['H'] - 1 - k * below)), '#8494C0', 0.2)


def sand(f, L, P):
    up, wet = runup(P)
    H = L['H']
    sp = sparkles(L)
    for x in range(N):
        S = shore(L, x)
        R = L['run'] * reach_scale(L, x) * (0.75 + 0.45 * vnoise(x * 0.7, 0, 3.0, 93))
        for y in range(H + 1, N):
            if y + 0.5 < S or (x, y) in L.get('_land', ()):
                continue
            below = y + 0.5 - S
            near = (y - H) / (N - H)
            # soft swells of sand: their faces toward the gold light take a warm grey-violet sheen, hollows near black
            u = vnoise(x * 0.3, below * 1.4, 4.0, 91)
            lit = smoothstep((u - 0.3) / 0.45)
            s = 2.6 + 0.4 * near + 2.0 * lit + 0.6 * (vnoise(x, y, 1.8, 95) - 0.5)
            if below < 2.0 * R:
                s += 1.1 * (1 - below / (2.0 * R))                           # firm damp sand toward the water
            # fine dark lines the wash leaves, along the shore
            for r in (0.35, 0.6, 0.85):
                wob = 0.8 * (vnoise(x * 0.9, r * 10, 3.0, 96) - 0.5)
                if abs(below - r * R - wob) < 0.5 and vnoise(x * 0.5, r * 7, 2.0, 97) > 0.3:
                    s -= 1.1
            if noise(x, y, 92) > 0.96:
                s += 1.0                                                      # a still grain catching light
            c = shade('hi_punaluu_sand', max(0.0, s))
            c = mix(c, '#7C6672', 0.18 * lit)
            far = 1.0 - smoothstep((y - H) / 14.0)
            c = mix(c, '#6A6078', 0.5 * far ** 1.3)                           # the far end hazed by distance
            wb = 1.0 + 2.0 * reach_scale(L, x)
            if below < wb:                                                    # the glossy wet band at the waterline
                c = mix(c, mirror(L, x, below), 0.62 * (1 - below / wb) ** 0.6)
            if wet > 0 and below < R:                                         # glossy where the wash ran back
                g = wet * (1 - 0.55 * below / R)
                c = mix(c, mirror(L, x, below, 1.6), 0.55 * g)
            reach = up * R
            if up > 0.03 and below < reach + 0.6:                             # the wash running up, a lace at its edge
                edge = reach - below
                if edge >= -0.6:
                    lead = smoothstep((edge + 0.6) / 2.0)
                    a = up * lead * (1.0 if edge < 1.3 else 0.55 * lace(x, y, 5))
                    c = mix(c, shade('hi_punaluu_foam', 3.0 + 6.5 * a), min(1.0, 0.05 + 0.95 * a))
            g = sp.get((x, y))
            if g:
                b, ph, is_wet = g
                if is_wet:
                    glint = b * pk.bump((P - ph) / 7.0) * smoothstep((wet - 0.15) / 0.3)
                else:
                    glint = b * pk.bump(((P - ph) % POSES) / 10.0)
                if glint > 0.05:
                    c = mix(c, '#F4E2B8', 0.85 * glint)
            f[(x, y)] = c


# ---- the turtles: fixed sprites, seen from the side and a little above, facing left

TURTLE = {
    'L': '#A07848', 'S': '#7A5634', 'P': '#B8925E', 'M': '#553A24', 'D': '#2C1E16',
    'o': '#3E4428', 'O': '#5E6438', 'j': '#B8AC7C', 'n': '#353A22', 'f': '#3C4026', 'F': '#646A3E', 'u': '#05040A',
}
# twelve long, facing left, seen from the side and a little above: a warm brown dome, longer than tall, with four
# big pale mottled scutes parted by darker seams, lit from the right, a dark rim at its foot; a darker olive head on
# a short neck poking forward onto the sand, with a pale jaw line and no eye; the near front flipper spread out on
# the sand as a paddle, a small rear flipper, and the shadow under the shell
TURTLE_POSES = {
    'rest': [".....MSSSL..",
             "...MPPSMPPL.",
             "..MSPPSSPPSL",
             "OOnSSSPPSSSL",
             "jo.DDDDDDDDD",
             "..FFFf...fF.",
             ".FFf..uuuu.."],
    'up':   [".....MSSSL..",
             "...MPPSMPPL.",
             "OOMSPPSSPPSL",
             "jonSSSPPSSSL",
             "...DDDDDDDDD",
             "..FFFf...fF.",
             ".FFf..uuuu.."],
}
SIZE = 12


def placed(L, t):
    """A turtle with its row: given, or set on the sand relative to the shore at its middle."""
    if 'below' in t:
        return dict(t, y=int(round(shore(L, t['x'] + SIZE / 2) + t['below'])) - 6)
    return t


def turtle(f, t, P, art):
    t = placed(ART if art else FACE, t)
    rows = TURTLE_POSES['up' if t.get('edge') and head_up(P) else 'rest']
    if t['face'] > 0:
        rows = [r[::-1] for r in rows]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            q = (t['x'] + i, t['y'] + j)
            if ch not in TURTLE or not (0 <= q[0] < N and 0 <= q[1] < N):
                continue
            if ch == 'u':
                f[q] = mix(f[q], TURTLE['u'], 0.45)
            else:
                f[q] = TURTLE[ch]


# ---- palms

SS = 4


def bezier(p0, p1, p2, s):
    return tuple((1 - s) ** 2 * a + 2 * (1 - s) * s * b + s * s * c for a, b, c in zip(p0, p1, p2))


def trunk(f, palm):
    p0, p1, p2 = palm['base'], palm['ctrl'], palm['crown']
    w0, w1 = palm['w']
    pts = [bezier(p0, p1, p2, i / 400.0) + (i / 400.0,) for i in range(401)]
    rows = {}
    for x, y, s in pts:
        rows.setdefault(int(math.floor(y)), []).append((x, s))
    for y, lst in rows.items():
        if not 0 <= y < N:
            continue
        cx = sum(a for a, _ in lst) / len(lst)
        s = sum(b for _, b in lst) / len(lst)
        w = w0 + (w1 - w0) * s
        xa, xb = cx - w / 2, cx + w / 2
        for x in range(int(math.floor(xa)), int(math.ceil(xb))):
            cov = min(x + 1, xb) - max(x, xa)
            if cov < 0.35 or not 0 <= x < N:
                continue
            u = min(1.0, max(0.0, (x + 0.5 - xa) / w))      # 0 at the left edge, 1 at the sunlit right
            st = 2.0 + 5.0 * u ** 1.4
            if (y + palm['seed']) % 3 == 0:                 # the rings
                st -= 0.9
            st -= 1.0 * (1 - s) * smoothstep((0.8 - u) / 0.8)
            f[(x, y)] = shade('hi_punaluu_trunk', max(0.0, st))


def frond_mask(L, palm, P):
    """One palm's crown at pose P, drawn at SS times the panel's size and reduced: {(x, y): colour}. Each frond is an
    arching stalk with a fringe of leaflets hanging from its lower side, swept toward its tip, in clumps with gaps;
    neighbouring fronds take turns in two greens so that each reads on its own."""
    cx, cy = palm['crown']
    W = L['leaf']
    gust = wind(P)
    size = N * SS
    nf = len(palm['fronds'])
    cov = np.zeros((nf, size, size))
    rach = np.zeros((nf, size, size))

    def dot(arr, x, y):
        i, j = int(x * SS), int(y * SS)
        if 0 <= i < size and 0 <= j < size:
            arr[j, i] = 1.0

    for n, (ang, ln, bend) in enumerate(palm['fronds']):
        th0 = math.radians(ang)
        left = math.cos(th0) < 0
        sign = -1 if left else 1
        # the trade wind blows from the right: fronds swing left and down a little
        sway = gust * math.radians(6 + 3 * (n % 3)) * (1 if math.sin(th0) < 0 else 0.6)
        diff = (math.pi - th0 + math.pi) % (2 * math.pi) - math.pi
        th0 += sway * math.copysign(min(1.0, abs(diff) / 0.6), diff)
        x, y = cx + 0.5, cy + 0.5
        steps = int(ln * SS * 2)
        for i in range(steps):
            s = i / steps
            th = th0 + sign * math.radians(bend) * s ** 1.6
            dx, dy = math.cos(th), math.sin(th)
            x += dx * ln / steps
            y += dy * ln / steps
            dot(rach[n], x, y)
            dot(cov[n], x, y)
            if s < 0.15:
                continue
            clump = vnoise(s * ln * 1.3, n, 1.0, 70 + palm['seed'])
            if clump < 0.3:
                continue
            lf = W * math.sin(math.pi * min(1.0, (s - 0.1) / 0.95)) ** 0.7 * (0.75 + 0.4 * clump)
            nx, ny = -dy * sign, dx * sign                              # the stalk's lower side
            if ny < 0:
                nx, ny = -nx, -ny
            ang2 = math.atan2(ny, nx)
            ang2 += (math.pi / 2 - ang2) * 0.3                          # leaflets hang under their weight
            for q in range(1, int(lf * SS)):
                dot(cov[n], x + math.cos(ang2) * q / SS + dx * q / SS * 0.6,
                    y + math.sin(ang2) * q / SS + dy * q / SS * 0.6)
    blk = cov.reshape(nf, N, SS, N, SS).mean(axis=(2, 4))
    rb = rach.reshape(nf, N, SS, N, SS).max(axis=(2, 4))
    out = {}
    for y in range(N):
        for x in range(N):
            tot = blk[:, y, x].sum()
            if tot < 0.2 and not rb[:, y, x].any():
                continue
            n = int(np.argmax(blk[:, y, x] + 0.5 * rb[:, y, x]))
            front = palm['fronds'][n][0] % 360 < 150 or n % 2 == 1
            c = LEAF_LIT if rb[n, y, x] else (LEAF_MID if front else LEAF_DARK)
            out[(x, y)] = c
    # the low sun on the right-hand edges
    for (x, y), c in list(out.items()):
        if (x + 1, y) not in out and (x, y - 1) not in out:
            out[(x, y)] = mix(c, LEAF_RIM, 0.55)
        elif (x + 1, y) not in out:
            out[(x, y)] = mix(c, LEAF_RIM, 0.3)
    kx, ky = int(cx), int(cy)
    for q in ((kx, ky), (kx + 1, ky), (kx, ky + 1)):
        out[q] = LEAF_DARK
    for q, c in (((kx - 1, ky + 2), NUT), ((kx, ky + 2), NUT_LIT), ((kx + 1, ky + 1), NUT), ((kx + 1, ky + 2), NUT)):
        out[q] = c
    return out


_CROWNS = {}


def clear_of_clock(q):
    """On the face, x 12-52 and rows 4-24 hold only sky."""
    return not (11 <= q[0] <= 53 and 3 <= q[1] <= 25)


def palms(f, L, P, art):
    for palm in L['palms']:
        trunk(f, palm)
    for i, palm in enumerate(L['palms']):
        key = (art, i, round(wind(P), 3))
        if key not in _CROWNS:
            _CROWNS[key] = frond_mask(L, palm, P)
        rest = (art, i, 0.0)
        if rest not in _CROWNS:
            _CROWNS[rest] = frond_mask(L, palm, 0)
        for q, c in _CROWNS[key].items():
            if 0 <= q[0] < N and 0 <= q[1] < N and (art or (not pk.near_calm(*q))):
                f[q] = c
        if not art:                                            # beside the clock the fronds hold still
            for q, c in _CROWNS[rest].items():
                if pk.near_calm(*q) and clear_of_clock(q):
                    f[q] = c


# ---- composing

_STILL = {}


def backdrop(art):
    if art not in _STILL:
        L = ART if art else FACE
        f = {(x, y): sky_colour(L, x, y) for y in range(N) for x in range(N)}
        clouds(f, L, art)
        far_point(f, L)
        small_palm(f, L)
        L['_land'] = {q for q, c in f.items() if q[1] >= L['H'] and c != sky_colour(L, *q)}
        _STILL[art] = f
    return _STILL[art]


def frame(k, art):
    L = ART if art else FACE
    P = pose(k)
    f = dict(backdrop(art))
    sea(f, L, P)
    sand(f, L, P)
    for t in L['turtles']:
        turtle(f, t, P, art)
    palms(f, L, P, art)
    return {p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N}


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'shore')


KEYS = [0, 5, 11, 17, 21, 26, 32, 41]


def moments():
    """Eight moments of each version, at 8x, and at 1x and 2x together."""
    folder = os.path.join(pk.DESIGNS, SLUG)
    for version in ('face', 'art'):
        fr = pk._frames(SLUG, version)
        big = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        small = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(KEYS):
            im = Image.fromarray(fr[k].astype('uint8'))
            big.paste(im.resize((512, 512), Image.NEAREST), (i % 4 * 516, i // 4 * 516))
            small.paste(im, (8 + i * 136 + 32, 8))
            small.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 80))
        big.save(os.path.join(folder, f'zoom-moments-{version}.png'))
        small.save(os.path.join(folder, f'panel-moments-{version}.png'))
        cols = 8
        side = 2 * N + 4
        sheet = Image.new('RGB', (cols * side, math.ceil(len(fr) / cols) * side), (36, 36, 36))
        for k, im in enumerate(fr):
            sheet.paste(Image.fromarray(im.astype('uint8')).resize((2 * N, 2 * N), Image.NEAREST),
                        (k % cols * side, k // cols * side))
        sheet.save(os.path.join(folder, f'sheet2x-{version}.png'))


def turtles_view():
    """The turtles of the art version at 8x, resting and with the head up, and the wash round the one at the edge."""
    folder = os.path.join(pk.DESIGNS, SLUG)
    fr = pk._frames(SLUG, 'art')
    picks = [0, 17, 21, 26, 32]
    crops = []
    for t in ART['turtles']:
        t = placed(ART, t)
        box = (t['x'] - 3, t['y'] - 3, t['x'] + SIZE + 3, t['y'] + 9)
        crops.append(box)
    w = sum((b[2] - b[0]) * 8 + 8 for b in crops)
    sheet = Image.new('RGB', (w, len(picks) * (12 * 8 + 8)), (30, 30, 30))
    for r, k in enumerate(picks):
        im = Image.fromarray(fr[k].astype('uint8'))
        x = 0
        for b in crops:
            c = im.crop(b)
            sheet.paste(c.resize((c.width * 8, c.height * 8), Image.NEAREST), (x, r * (12 * 8 + 8)))
            x += c.width * 8 + 8
    sheet.save(os.path.join(folder, 'zoom-turtles.png'))


KEEP = [pk.stops_colour(SKY, y) for y in range(30)]

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'quick':
        os.makedirs(os.path.join(pk.DESIGNS, SLUG), exist_ok=True)
        ks = [int(a) for a in sys.argv[2:]] or KEYS[:4]
        sheet = Image.new('RGB', (len(ks) * 520, 520 * 2 + 220), (30, 30, 30))
        for col, k in enumerate(ks):
            for row, art in enumerate((True, False)):
                im = Image.new('RGB', (N, N))
                for p, c in frame(k, art).items():
                    im.putpixel(p, tuple(int(v) for v in pk.rgb(c)))
                im.save(os.path.join(pk.DESIGNS, SLUG, f'q-{"art" if art else "face"}-{k}.png'))
                sheet.paste(im.resize((512, 512), Image.NEAREST), (col * 520, row * 520))
                sheet.paste(im, (col * 520 + row * 200, 1050))
                sheet.paste(im.resize((128, 128), Image.NEAREST), (col * 520 + row * 200 + 66, 1050))
        sheet.save(os.path.join(pk.DESIGNS, SLUG, 'quick.png'))
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, skies={'gold': SKY}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    turtles_view()
    pk.finish(problems, code)
