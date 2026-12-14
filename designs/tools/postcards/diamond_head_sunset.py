"""diamond-head-sunset: Diamond Head, a design of the Hawaii series.

The picture. Waikīkī at sunset, looking east-southeast along the beach. Diamond Head lies across the left and middle
of the picture: its long crater rim rises gently from the left, runs almost level with a small hump and a sag, climbs
to its high point near the sea and drops steeply into the water on the right. Its flanks are fluted with ribs that
splay out downhill, of unlike widths, lit warm rose on their seaward sides by the last light and violet in their
shade, hazed toward lilac at the foot, where a few low dark trees stand along the shore. The sky glows coral and gold
low on the right, where the sun has just gone, through rose to lilac overhead, with long soft clouds lit pink
underneath. The beach curves away from the bottom right towards the crater's foot. On the bay, lines of small surf
roll in, a gold-and-rose shimmer lies on the water under the glow, and an outrigger canoe, a slim dark hull with its
float alongside, five paddlers in silhouette, rides a small wave. Two tall coconut palms lean out over the water from
the right.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the canoe just catching the wave, the glow on the crater, the
palms still. The paddlers stroke twice in rhythm, then glide with their paddles out as the canoe surges forward and
down the wave's face, bow down, a little white at its bow and a wake behind it. The wave runs on ahead, steepens and
breaks into a soft white line that grows over several poses, reaches the beach and runs up the sand in a lace of foam,
then draws back, leaving a wet sheen that fades. The canoe falls back off the wave as the next swell comes up behind
it, its crew stroking steadily, and the swell lifts it where the loop began. A breath of trade wind sways the palms
once, the shimmer's light travels slowly across the water, and the crater's glow deepens and eases.

How it is drawn. The sea is one ramp from deep blue through lilac to gold, the shimmer another; swells are crests in a
depth coordinate that runs from the horizon to the curving shore, so their lines follow the beach. Every crest is a
copy of the one before, a loop behind, so the sea joins honestly. The crater is a profile filled down to the shore,
its ribs a noise along rays from a point above it, lit by the slope across them. The palms are drawn at four times
the panel's size, fronds as curved stalks with leaflets hanging from them, then reduced.

The face. The clock and the date sit on the still lilac sky. Diamond Head stays below row 28; one palm rises in the
right-hand column and the other's crown sits below row 28.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'diamond-head-sunset'
POSES = 32
META = {"title": "Diamond Head", "category": "nature",
        "description": "An outrigger canoe rides a small wave in at Waikīkī at sunset, Diamond Head glowing rose "
                       "behind and coconut palms leaning over the bay. #hawaii #oahu #pixelart"}

pk.register_ramps({
    # the bay at sunset: deep Pacific blue through lilac and rose to the glow's gold
    'hi_diamond_sea': pk.make_ramp(['#101848', '#182664', '#22387E', '#2E4C96', '#4460A8', '#6670B4', '#8E7EBA',
                                    '#B68CBA', '#D89CB6', '#F2B0AA', '#FFC8A4', '#FFDCAE', '#FFF0D0'], 13),
    # the shimmer under the glow: blue, lilac, rose, gold, never khaki
    'hi_diamond_glitter': pk.make_ramp(['#4460A8', '#8678B8', '#D49CB4', '#FFC4A4', '#FFE0B0', '#FFF6E0']),
    # Diamond Head's tuff: deep violet shade, rose-violet, coral and gold where the last light falls
    'hi_diamond_crater': pk.make_ramp(['#2A2050', '#3C2A62', '#54346E', '#6C3E78', '#86497C', '#A0567E',
                                       '#BA6480', '#D27480', '#E88A84', '#F8A88A', '#FFCA98'], 11),
    # foam: lilac in its shade, pink, cream
    'hi_diamond_foam': pk.make_ramp(['#7C78B0', '#A890C0', '#D4A8C4', '#F2C8CC', '#FFE6DC', '#FFF8F0']),
    # the beach at dusk: mauve in shade, rose-peach in the glow
    'hi_diamond_sand': pk.make_ramp(['#3E2A4C', '#6A4260', '#985A6E', '#C27878', '#E09A84', '#F6BC94',
                                     '#FFD8AC'], 11),
    # coconut trunks against the glow
    'hi_diamond_trunk': pk.make_ramp(['#1E1428', '#33203A', '#4C2E44', '#6C424C', '#946058', '#C4866A',
                                      '#F0B884'], 11),
})

SKY = [(0, '#8A86D0'), (8, '#9C8ED2'), (15, '#B898CE'), (21, '#DCA0C2'), (26, '#F6A8B2'), (31, '#FFB09C'),
       (35, '#FFBE8E'), (40, '#FFD094'), (63, '#FFD094')]
GLOW = '#FFE2A8'

LEAF_DARK, LEAF_MID, LEAF_LIT, LEAF_RIM = '#182838', '#243E44', '#3E5A4C', '#C8A46C'
NUT, NUT_LIT = '#3A2230', '#7A4A3C'

# ---- the layout of each version
ART = dict(
    H=38, glow=(62, 40, 52),
    shore=(39.5, 58.5, 10.0),                          # the shore's row far at the left, near, and how fast it comes
    crater=[(-3, 37.0), (0, 34.5), (3, 31.4), (6, 28.4), (9, 26.0), (12, 24.6), (15, 24.0), (18, 24.3),
            (21, 24.5), (24, 23.8), (27, 23.0), (30, 22.4), (33, 21.6), (35, 20.6), (37, 19.8), (38.5, 19.5),
            (40, 20.3), (41.5, 22.5), (43, 25.6), (45, 29.0), (47, 32.4), (49, 35.4), (51, 37.6), (52.5, 38.8)],
    apex=(26, 2), ribs=38.0, trees=(0, 44),
    clouds=[(9.0, -6, 36, 3.2, 1), (16.0, 20, 72, 3.0, 2), (4.5, 40, 72, 2.2, 3), (31.0, 50, 72, 2.4, 4)],
    canoe=dict(x=26, g=47, seats=[4, 7, 10, 13, 16], L=19, dx=5, dy=2),
    palms=[dict(base=(58, 66), ctrl=(60, 32), crown=(45, 10), w=(3.2, 2.0), seed=1,
                fronds=[(185, 15, 80), (158, 12, 70), (212, 12, 75), (248, 8, 60), (292, 8, 60), (330, 13, 80),
                        (12, 13, 75), (118, 9, 30), (72, 8, 30)]),
           dict(base=(64, 66), ctrl=(64, 46), crown=(57, 27), w=(3.0, 2.0), seed=2,
                fronds=[(188, 12, 80), (160, 10, 65), (215, 10, 70), (252, 6, 55), (295, 7, 60), (335, 11, 75),
                        (15, 10, 70), (120, 8, 30), (75, 7, 30)])],
    leaf=2.7)
FACE = dict(
    H=42, glow=(63, 44, 48),
    shore=(43.0, 59.5, 9.0),
    crater=[(-3, 41.4), (0, 39.4), (3, 37.2), (6, 35.0), (9, 33.0), (12, 32.0), (15, 31.6), (18, 31.8),
            (21, 31.8), (24, 31.2), (27, 30.6), (30, 30.0), (32, 29.4), (34, 28.8), (35.5, 28.6), (37, 29.2),
            (38.5, 31.0), (40, 33.4), (42, 36.4), (44, 39.4), (45.5, 41.4), (46.5, 42.6)],
    apex=(22, 12), ribs=32.0, trees=(0, 40),
    clouds=[(26.2, -4, 46, 2.2, 5), (3.5, -6, 9, 1.8, 1), (13.0, 55, 72, 2.0, 2)],
    canoe=dict(x=23, g=50, seats=[3, 6, 9, 12], L=15, dx=4, dy=2),
    palms=[dict(base=(62, 66), ctrl=(64, 34), crown=(59, 8), w=(2.8, 2.0), seed=1,
                fronds=[(190, 6, 70), (160, 7, 70), (240, 5, 60), (292, 6, 60), (330, 10, 80), (10, 10, 75),
                        (125, 10, 30), (98, 10, 20)]),
           dict(base=(57, 66), ctrl=(57, 50), crown=(50, 34), w=(2.6, 1.8), seed=2,
                fronds=[(186, 11, 80), (158, 9, 65), (215, 8, 70), (295, 6, 55), (332, 9, 75), (12, 9, 70),
                        (120, 7, 30), (78, 6, 30)])],
    leaf=2.3)


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def interp(points, x):
    if x <= points[0][0]:
        return None
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
    return None


def shore(L, x):
    """The row where the beach begins at column x: far up at the crater's foot on the left, near on the right."""
    a, b, k = L['shore']
    return b - (b - a) * math.exp(-(x + 2) / k)


def glow_light(P):
    """The crater's glow, 0..1: it deepens from pose 4 to 14 and eases back by 30."""
    return min(smoothstep((P - 4) / 10.0), 1.0 - smoothstep((P - 18) / 12.0))


def wind(P):
    """A breath of trade wind, 0..1: up over poses 5-12, held, and settled by 26."""
    return min(smoothstep((P - 5) / 7.0), 1.0 - smoothstep((P - 15) / 11.0))


# ---- sky and clouds

def sky_colour(L, x, y):
    c = pk.stops_colour(SKY, y)
    gx, gy, gr = L['glow']
    d = math.hypot(x + 0.5 - gx, (y + 0.5 - gy) * 1.6)
    if d < gr:
        c = mix(c, GLOW, 0.85 * (1 - d / gr) ** 1.5)
    return c


def clouds(f, L, art):
    """Long soft strata: a mauve body with a soft, lumpy top, lit pink beneath (gold near the glow), thinning out at
    their ends."""
    gx, gy, gr = L['glow']
    for cy, x0, x1, thick, seed in L['clouds']:
        for x in range(max(0, x0), min(N, x1 + 1)):
            if not art and 10 <= x <= 54 and cy < 25:
                continue
            u = (x - x0) / max(1, x1 - x0)
            env = math.sin(math.pi * min(1.0, max(0.0, u))) ** 0.7
            th = thick * env * (0.45 + 0.9 * vnoise(x, seed, 3.5, 30 + seed))
            foot = cy + 0.9 * (vnoise(x, seed, 7.0, 40 + seed) - 0.5)
            if th < 0.6:
                continue
            for y in range(int(math.floor(foot - th)), int(math.floor(foot)) + 1):
                up = foot - (y + 0.5)                           # 0 at the underside
                if not (0 <= y < N) or up > th or up < -0.5:
                    continue
                near = max(0.0, 1 - math.hypot(x - gx, (y - gy) * 1.6) / (gr * 1.2))
                under = mix('#FFA0B0', '#FFCA9C', near)
                body = mix('#9A78B0', '#C890AE', near)
                if up < 0.6:
                    c, a = under, 0.95 * min(1.0, th / 1.2)
                elif up < 1.6:
                    c, a = mix(under, body, 0.45), 0.85
                else:
                    c, a = body, 0.8 * min(1.0, (th - up) / 1.0 + 0.35)
                f[(x, y)] = mix(f[(x, y)], c, max(0.0, min(1.0, a)))


# ---- Diamond Head

_RIB = {}


def rib(L, x, y):
    """The flanks' ribs: noise along rays splaying down from a point above the crater, widths unlike, merging in
    pairs toward the foot."""
    key = (id(L), round(x * 4), y)
    if key not in _RIB:
        ax, ay = L['apex']
        a = math.atan2(x - ax, max(1.0, y - ay))
        depth = y - ay
        v = 0.75 * vnoise(a * L['ribs'], depth * 0.12, 1.0, 51) + 0.25 * vnoise(a * L['ribs'] * 1.9, depth * 0.25, 1.0, 52)
        _RIB[key] = v
    return _RIB[key]


def crater(f, L, P, art):
    g = glow_light(P)
    H = L['H']
    for x in range(N):
        top = interp(L['crater'], x + 0.5)
        if top is None:
            continue
        top += 0.35 * (vnoise(x, 0, 2.0, 41) - 0.5)
        y0 = int(math.ceil(top - 0.5))
        slope = (interp(L['crater'], x + 1.5) or top + 1.5) - (interp(L['crater'], x - 0.5) or top - 1.5)
        for y in range(y0, H):
            if not art and 10 <= x <= 54 and y < 28:
                continue
            depth = (y - top) / max(1.0, H - top)
            r0, r1 = rib(L, x - 0.5, y), rib(L, x + 1.5, y)
            lit = (r0 - r1) * 6.0                               # a rib's side that falls to the right faces the glow
            seaward = smoothstep((slope - 0.3) / 1.2)           # the steep face toward the sea and the glow
            near_rim = 1.0 - 0.75 * smoothstep((y - top) / 9.0)        # the flutes' contrast is strongest up high
            s = 4.2 + 1.5 * lit * near_rim * (0.6 + 0.4 * seaward) + 2.2 * seaward - 0.8 * smoothstep((-slope - 0.2) / 1.0)
            s += 0.8 * (rib(L, x + 0.5, y) - 0.5) * near_rim
            s += g * (0.6 + 0.6 * seaward) * (0.4 + 0.6 * max(0.0, lit + 0.4))
            if y - top < 1.0:                                   # the rim catches the light
                s += 2.0 + 1.6 * g
            s = max(0.0, min(10.0, s))
            c = shade('hi_diamond_crater', round(s * 2) / 2)
            c = mix(c, '#E0606C', 0.22 * g * smoothstep((s - 5) / 3))          # the glow deepening to rose-red
            c = mix(c, '#B096C8', 0.45 * smoothstep((depth - 0.45) / 0.55))    # haze toward the foot
            f[(x, y)] = c
    # a few low trees along the shore under the crater, in the haze
    t0, t1 = L['trees']
    for x in range(t0, t1):
        h = 0.6 + 2.0 * vnoise(x, 0, 2.2, 44) * (1 - smoothstep((x - t1 + 8) / 8.0))
        for y in range(int(math.floor(H - h)), H):
            up = H - 0.5 - y
            c = '#4A3A60' if up < h - 0.8 else '#6A5078'
            f[(x, y)] = mix(f.get((x, y), c), c, 0.85)


# ---- the sea, its swells and the surf

def D(tau):
    """A swell's place between the horizon (0) and the shore (1) at age tau loops: crawling in from far out, it
    reaches the canoe (0.5) at tau 0 and the shore at tau 0.57."""
    return 0.5 * math.exp(1.76 * tau) if tau < 0 else 0.5 + 0.88 * tau


def depth(L, x, y):
    H = L['H']
    return (y + 0.5 - H) / max(1.0, shore(L, x) - H)


def runup(P):
    """How far the foam runs up the sand (0..1), and how wet the sand is behind it."""
    up = min(smoothstep((P - 17.5) / 4.0), 1.0 - smoothstep((P - 23) / 5.0))
    wet = min(smoothstep((P - 19) / 3.0), 1.0 - smoothstep((P - 24) / 7.0))
    return up, wet


_GLIT = {}


def glitter_map(L):
    """The shimmer under the glow: short dashes on one row in two, dense near the horizon on the right, sparser
    nearer and to the left. {(x, y): (strength, phase)}."""
    if id(L) in _GLIT:
        return _GLIT[id(L)]
    H = L['H']
    out = {}
    for y in range(H + 1, N):
        if (y - H) % 2 == 0:
            continue
        x = 30 + int(noise(y, 1, 62) * 4)
        i = 0
        while x < N:
            i += 1
            ln = 1 + int(noise(i, y, 66) * 3.2)
            if y >= shore(L, x) - 1:
                break
            z = (y - H) / 16.0
            w = smoothstep((x - 34 - 10 * z) / 16.0)
            if noise(i, y, 63) < 0.95 * w ** 0.6 * (1.0 - 0.35 * z):
                b = w ** 0.5 * (1.0 - 0.35 * min(1.0, z)) * (0.75 + 0.25 * noise(i, y, 67))
                for xx in range(x, min(N, x + ln)):
                    if y < shore(L, xx) - 1:
                        out[(xx, y)] = (b, x / 56.0 + 0.25 * noise(i, y, 65))
            x += ln + 1 + int(noise(i, y, 64) * 3)
    _GLIT[id(L)] = out
    return out


def sea(f, L, P):
    """The bay: its colour, the swells, the breaking wave, the shimmer. Returns {(x, y): foam alpha} of the surf
    for the canoe's water."""
    H = L['H']
    t = P / POSES
    d0 = D(t)
    brk = smoothstep((d0 - 0.64) / 0.14) if d0 < 1.02 else 0.0
    for x in range(N):
        S = shore(L, x)
        span = S - H
        for y in range(H, int(math.ceil(S))):
            if y < H or (x, y) not in f:
                continue
            d = depth(L, x, y)
            if d >= 1:
                continue
            s = 6.4 - 3.4 * d ** 0.6
            gx, gy, gr = L['glow']
            s += 2.4 * max(0.0, 1 - math.hypot(x - gx, (y - H) * 3.0) / (gr * 0.9)) ** 1.4
            foam = 0.0
            for k in (0, -1, -2, -3):
                dk = D(t + k)
                delta = (d - dk) * span                       # rows shoreward of the crest
                A = 0.25 + 1.4 * d
                if 0 <= delta < 2.2:
                    s -= A * 0.8 * math.sin(math.pi * delta / 2.2)
                elif -3.0 < delta < 0:
                    s += A * 0.45 * math.sin(math.pi * -delta / 3.0)
                if -0.7 < delta < 0.5 and d > 0.25:
                    s += A * 0.6 * (1 - abs(delta + 0.1) / 0.6)
                if k == 0 and brk > 0:                        # the breaking wave's white line, and its trail
                    bx = brk * smoothstep((d0 - 0.62 - 0.1 * vnoise(x, 0, 5.0, 85)) / 0.1)
                    line = bx * smoothstep((0.8 - abs(delta - 0.1)) / 0.7) * (0.75 + 0.25 * vnoise(x, 1, 2.0, 86))
                    trail = bx * smoothstep((delta + 1.0 + 2.0 * bx) / 1.4) * (delta < 0) \
                        * (0.35 + 0.65 * vnoise(x * 0.7, y, 2.0, 81)) * 0.7
                    foam = max(foam, line, trail)
            # the wash that always laces the shore
            edge = (S - (y + 0.5))
            if edge < 1.2:
                foam = max(foam, 0.35 * (1 - edge / 1.2) * (0.6 + 0.4 * vnoise(x, 0, 2.5, 83)))
            c = shade('hi_diamond_sea', max(0.0, min(12.0, round(s * 4) / 4)))
            gm = glitter_map(L).get((x, y))
            if gm:
                b, ph = gm
                g = b * (0.5 + 0.5 * math.cos(2 * math.pi * (t - ph)))
                if g > 0.08:
                    c = mix(c, shade('hi_diamond_glitter', 2.5 + 7.0 * g), min(1.0, 0.4 + 0.8 * g))
            if foam > 0.05:
                c = mix(c, shade('hi_diamond_foam', 3.0 + 5.5 * foam), min(1.0, 0.2 + 0.7 * foam))
            f[(x, y)] = c


def sand(f, L, P):
    """The beach, from the shore down: wet and dark at the water's edge, rose-peach under the glow, mauve toward us;
    the wave's foam runs up it and draws back, leaving a sheen."""
    up, wet = runup(P)
    for x in range(N):
        S = shore(L, x)
        for y in range(int(math.ceil(S)) - 1, N):
            if y + 0.5 < S:
                continue
            below = y + 0.5 - S
            far = 1 - smoothstep((S - L['H']) / 14.0)
            s = 5.6 - 0.18 * max(0.0, below - 2) + 0.6 * (vnoise(x, y, 3.0, 91) - 0.5) + 0.8 * smoothstep((x - 30) / 34)
            s -= 1.2 * far
            c = shade('hi_diamond_sand', max(0.0, s))
            if below < 1.0:                                     # the wet line
                c = mix(c, shade('hi_diamond_sand', 3.0), 0.5)
            reach = 0.6 + 2.6 * up * (0.7 + 0.5 * vnoise(x * 0.8, 0, 3.0, 93))
            sheen = 0.6 + 3.2 * (0.7 + 0.5 * vnoise(x * 0.8, 0, 3.0, 93))
            if below < sheen and wet > 0:                       # the sheen the foam leaves
                c = mix(c, '#E8A4B4', 0.45 * wet * (1 - below / sheen))
            if below < reach and up > 0.05:                     # the foam running up, a lace at its edge
                edge = reach - below
                a = up * (0.95 if edge < 1.0 else 0.55 * (0.5 + 0.5 * vnoise(x, y, 1.6, 95)))
                c = mix(c, shade('hi_diamond_foam', 5.0 + 4.0 * a), min(1.0, 0.3 + 0.7 * a))
            f[(x, y)] = c


# ---- the outrigger canoe

HULL = {'k': '#22183A', 'r': '#7C4C6A', 'a': '#2A1E40', 'i': '#3A2A4C'}
CREW = {'p': '#22163A', 'h': '#4E3254', 's': '#7A4C66'}

# a paddler's poses, bottom row at the gunwale's row - 1, the seat at column 2; the bow is to the left. A head and a
# body in one dark, and the paddle's shaft from the shoulders to the water: leaning forward to plant it ahead,
# upright as it pulls, sitting up as it comes out behind.
STROKE = {
    'reach': [".h...",
              ".sp..",
              "s.p..",
              "..p.."],
    'pull': ["..h..",
             "..p..",
             ".sp..",
             ".sp.."],
    'exit': ["..h..",
             "..p..",
             "..ps.",
             "..p.s"],
}
STEER = ["..h..",
         "..p..",
         "..ps.",
         "..p.s"]
# the strokes pose by pose: two hard strokes to catch the wave, a glide with paddles out, then steady strokes
SEQ = ['reach', 'pull', 'exit'] * 2 + ['exit'] * 6 + ['reach', 'pull', 'exit'] * 6 + ['exit', 'exit']


def canoe_place(C, P):
    """The canoe's hull corner and whether its bow is down: it surges forward and down the wave over poses 0-12,
    then falls back as the next swell comes up behind it."""
    if P <= 12:
        o = smoothstep(P / 12.0)
    elif P < 14:
        o = 1.0
    else:
        o = 1.0 - smoothstep((P - 14) / 17.0)
    x = C['x'] - int(round(C['dx'] * o))
    y = C['g'] + int(round(C['dy'] * o))
    bow = 1 <= P <= 9
    return x, y, bow, o


def canoe(f, L, P):
    C = L['canoe']
    x0, g, bow, o = canoe_place(C, P)
    Lh = C['L']
    surge = 1 <= P <= 11
    water = {q: f[q] for q in list(f) if isinstance(q, tuple) and len(q) == 2}

    def put(x, y, c, a=1.0):
        if (x, y) in water:
            f[(x, y)] = mix(f[(x, y)], c, a)
    # the wake behind and the white at the bow while it surges
    if surge:
        s = min(1.0, (P - 0.5) / 3.0) * (1 - smoothstep((P - 8) / 4.0))
        for i in range(1, 6):
            put(x0 + Lh - 1 + i, g + 2 - (1 if i > 3 else 0), '#F4D6D8', 0.65 * s * (1 - i / 7))
        put(x0 - 1, g + 2, '#FFF0EC', 0.8 * s)
        put(x0 - 2, g + 2, '#F4D6D8', 0.45 * s)
        put(x0, g + 3, '#F4D6D8', 0.4 * s)
    # the float (ama) on the near side, below the hull, and its two booms
    a0, a1 = x0 + 4, x0 + Lh - 6
    for x in range(a0, a1 + 1):
        put(x, g + 3, HULL['a'] if a0 < x < a1 else mix(HULL['a'], water.get((x, g + 3), HULL['a']), 0.4))
        put(x, g + 4, '#E8C8D0', 0.25)
    for bx in (x0 + 6, x0 + Lh - 8):
        put(bx, g + 2, HULL['i'])
    # the hull: two halves, the bow a row lower while it runs down the wave
    for x in range(x0, x0 + Lh):
        i = x - x0
        dip = 1 if bow and i < Lh // 2 - 1 else 0
        if i == 0 or i == Lh - 1:
            put(x, g - 1 + dip, HULL['k'])                    # the raised bow and stern
            put(x, g + dip, HULL['k'])
            continue
        put(x, g + dip, HULL['r'])
        if 1 < i < Lh - 2:
            put(x, g + 1 + dip, HULL['k'])
        else:
            put(x, g + 1 + dip, mix(HULL['k'], water.get((x, g + 1), HULL['k']), 0.5))
        put(x, g + 2 + dip, '#E6C4CC', 0.3)
    # the crew
    st = SEQ[P]
    for n, s in enumerate(C['seats']):
        rows = STEER if n == len(C['seats']) - 1 else STROKE[st]
        sx = x0 + s
        dip = 1 if bow and s < Lh // 2 - 1 else 0
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in CREW:
                    f[(sx - 2 + i, g - len(rows) + j + dip)] = CREW[ch]


# ---- palms

SS = 4


def bezier(p0, p1, p2, s):
    return tuple((1 - s) ** 2 * a + 2 * (1 - s) * s * b + s * s * c for a, b, c in zip(p0, p1, p2))


def trunk(f, L, palm, art):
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
            u = min(1.0, max(0.0, (x + 0.5 - xa) / w))   # 0 at the left edge, 1 at the right
            st = 2.0 + 3.6 * u ** 1.5
            if (y + palm['seed']) % 3 == 0:              # the rings
                st -= 0.8
            st -= 1.2 * (1 - s) * smoothstep((0.8 - u) / 0.8)  # darker toward the sand
            f[(x, y)] = shade('hi_diamond_trunk', max(0.0, st))


def frond_mask(L, palm, P, art):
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
        diff = (math.pi - th0 + math.pi) % (2 * math.pi) - math.pi      # toward pointing left, downwind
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
            if rb[n, y, x]:
                c = LEAF_LIT
            else:
                c = LEAF_MID if front else LEAF_DARK
            out[(x, y)] = c
    # a rim of the glow on the right-hand edges
    for (x, y), c in list(out.items()):
        if (x + 1, y) not in out and (x, y - 1) not in out:
            out[(x, y)] = mix(c, LEAF_RIM, 0.55)
        elif (x + 1, y) not in out:
            out[(x, y)] = mix(c, LEAF_RIM, 0.3)
    # the crown's knot and the nuts under it
    kx, ky = int(cx), int(cy)
    for q in ((kx, ky), (kx + 1, ky), (kx, ky + 1)):
        out[q] = LEAF_DARK
    for q, c in (((kx - 1, ky + 2), NUT), ((kx, ky + 2), NUT_LIT), ((kx + 1, ky + 1), NUT), ((kx + 1, ky + 2), NUT)):
        out[q] = c
    return out


_CROWNS = {}


def palms(f, L, P, art):
    for palm in L['palms']:
        trunk(f, L, palm, art)
    for i, palm in enumerate(L['palms']):
        key = (art, i, round(wind(P), 3))
        if key not in _CROWNS:
            _CROWNS[key] = frond_mask(L, palm, P, art)
        rest = (art, i, 0.0)
        if rest not in _CROWNS:
            _CROWNS[rest] = frond_mask(L, palm, 0, art)
        for q, c in _CROWNS[key].items():
            if 0 <= q[0] < N and 0 <= q[1] < N and (art or not pk.near_calm(*q)):
                f[q] = c
        if not art:                                            # beside the clock the fronds hold still
            for q, c in _CROWNS[rest].items():
                if pk.near_calm(*q):
                    f[q] = c


# ---- composing

_STILL = {}


def backdrop(art):
    if art not in _STILL:
        L = ART if art else FACE
        f = {(x, y): sky_colour(L, x, y) for y in range(N) for x in range(N)}
        clouds(f, L, art)
        _STILL[art] = f
    return _STILL[art]


def frame(k, art):
    L = ART if art else FACE
    P = pose(k)
    f = dict(backdrop(art))
    sea(f, L, P)
    sand(f, L, P)
    crater(f, L, P, art)
    canoe(f, L, P)
    palms(f, L, P, art)
    return {p: c for p, c in f.items() if isinstance(p, tuple) and len(p) == 2 and 0 <= p[0] < N and 0 <= p[1] < N}


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'bay')


KEYS = [0, 7, 13, 19, 25, 31, 36, 43]


def moments():
    """Eight moments of each version, at 8x, and at 1x and 2x together."""
    for version in ('face', 'art'):
        fr = pk._frames(SLUG, version)
        big = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        small = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(KEYS):
            im = Image.fromarray(fr[k].astype('uint8'))
            big.paste(im.resize((512, 512), Image.NEAREST), (i % 4 * 516, i // 4 * 516))
            small.paste(im, (8 + i * 136 + 32, 8))
            small.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 80))
        folder = os.path.join(pk.DESIGNS, SLUG)
        big.save(os.path.join(folder, f'zoom-moments-{version}.png'))
        small.save(os.path.join(folder, f'panel-moments-{version}.png'))


def poses_sheet():
    """Every pose at 2x on the whole panel (the three strokes, the glide with the bow down, the palms at the gust's
    height, the wave breaking and running up), with the canoe of each at 8x beneath: zoom-poses.png."""
    folder = os.path.join(pk.DESIGNS, SLUG)
    picks = [(0, 'reach'), (1, 'pull'), (2, 'exit'), (7, 'glide, bow down'), (13, 'gust, breaking'),
             (21, 'run-up'), (28, 'falling back')]
    fr = pk._frames(SLUG, 'art')
    cols = len(picks)
    sheet = Image.new('RGB', (cols * 136 + 8, 128 + 24 + 13 * 6 + 16), (30, 30, 30))
    for i, (P, name) in enumerate(picks):
        k = [k for k in range(48) if pose(k) == P][0]
        im = Image.fromarray(fr[k].astype('uint8'))
        sheet.paste(im.resize((128, 128), Image.NEAREST), (8 + i * 136, 16))
        pk._label(sheet, f'{k}: {name}', 8 + i * 136, 2)
        x0, g, _, _ = canoe_place(ART['canoe'], P)
        crop = im.crop((x0 - 2, g - 6, x0 + 19, g + 6))
        sheet.paste(crop.resize((crop.width * 6, crop.height * 6), Image.NEAREST), (8 + i * 136, 152))
    sheet.save(os.path.join(folder, 'zoom-poses.png'))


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
                sheet.paste(im.resize((512, 512), Image.NEAREST), (col * 520, row * 520))
                sheet.paste(im, (col * 520 + row * 200, 1050))
                sheet.paste(im.resize((128, 128), Image.NEAREST), (col * 520 + row * 200 + 66, 1050))
        sheet.save(os.path.join(pk.DESIGNS, SLUG, 'quick.png'))
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, skies={'sunset': SKY}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    poses_sheet()
    pk.finish(problems, code)
