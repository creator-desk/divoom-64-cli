"""napali-coast: Nā Pali Coast, a design of the Hawaii series.

The picture. Late afternoon off the north-west shore of Kauaʻi, seen from the sea a little off the coast. Four great
green ridges stand one behind the other and plunge into a deep blue Pacific: a hazy far spur at the left, a tall
middle ridge, the head wall of a deep valley between it and the nearest ridge, and the nearest ridge itself, which
towers out of the top of the panel at the right. Every ridge is pleated into narrow vertical flutes that fan out
from its crest, of uneven widths, merging in pairs partway down. The low gold sun, behind us and to the left,
rakes across them: the faces turned to it go warm yellow-green and gold-olive, the grooves deep blue-green, and on
about one flute in three the knife edge catches apricot. The contrast is strongest near the crests and softens lower
down, where the forest takes over, and the farther ridges darken and blue with distance, so the cliffs look like
folded velvet. Red earth shows in a few places. A thin white thread of waterfall falls down the valley's head wall,
and a small golden beach lies in the cove at the valley's mouth. Warm white surf breaks at the foot of every ridge.
The sky deepens from warm pale gold at the horizon through a faint rose to soft blue above, and a few trade-wind
clouds, cream with gold undersides and lilac-grey shade, catch on the crests. The sea is deep Pacific blue, with a
broad path of gold glitter off to the left.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the cliffs in full light, the waterfall threading down and a
white sailing catamaran in the middle of the water, sailing left along the coast with its sail full and four small
people on deck. The boat holds its place while the sea moves past it: its wake spreads behind it in a widening V,
bands of swell slide by, and surf rolls white along the foot of the cliffs and draws back twice a loop. A cloud
slides over the ridge tops and its shadow crosses the flutes. The waterfall's thread shimmers slowly down. At pose
6 a spinner dolphin's fin cuts the water to the right of the boat; it leaps, rolls over once on its long axis at the
top and dives, throwing drops up and out, and rings spread. Only then do the people on deck turn to look, two and two
(poses 16-25), a moment too late; and while they look right, a second, smaller dolphin leaps on the other side of the
boat, behind their backs. They turn ahead again, the rings fade, and the sea is quiet for the last poses and the
first ones, so the loop joins.

How it is drawn. Each ridge is a silhouette with a peak; its flutes are lines that fan down from a point above the
peak (`across`), each flute (`flute`) cut, from left to right, into a lit face, one bright edge column, a shaded face and a dark
groove, and the flutes gather into great folds (`fold`) that are lit by turns. The land is painted once as ramp steps (`land`); the cloud's shadow takes steps off it as it passes. The sea
is one ramp: slow bands, still glints that swell and fade, the wake's dashes and the dolphins' rings add to it;
the sun's path is still level dashes of gold, each brightening and fading once a loop.

The face. The sky behind the clock and the date is still. The middle ridges stay below row 28 there; the nearest
ridge rises in the right-hand column and the far spur in the left-hand one, and the clouds move only in those columns
and below row 28.
"""
import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'napali-coast'
FRAMES = pk.FRAMES
POSES = 32
META = {"title": "Nā Pali Coast", "category": "nature",
        "description": "Green fluted sea cliffs on Kauaʻi plunge into a deep blue sea while a white catamaran sails "
                       "past and a spinner dolphin leaps beside it. #kauai #hawaii #pixelart"}

pk.register_ramps({
    # the cliffs' green in the evening sun: deep blue-green grooves, moss, warm yellow-green and gold-olive faces,
    # apricot where the low sun catches a knife edge
    'hi_napali_green': pk.make_ramp(['#071A30', '#0C2E46', '#11494C', '#24663E', '#4E8634', '#8AA032', '#C8B048',
                                     '#F0C27A', '#FFD8A8'], 13),
    # red earth on the lower crests
    'hi_napali_earth': pk.make_ramp(['#1E1028', '#4A1E2C', '#84342E', '#B85A36', '#E08C52', '#F8C482', '#FFE8B8'], 13),
    # the deep Pacific: navy, cobalt, a lit blue, foam
    'hi_napali_sea': pk.make_ramp(['#04143E', '#0A2C72', '#1448A0', '#2A6CC4', '#5C9ADC', '#A8D2F2', '#F4FCFF'], 13),
})

# soft blue above, through a faint rose, to warm pale gold at the horizon
SKY = [(0, '#70A2DA'), (10, '#8CB2DC'), (20, '#B8C2D6'), (28, '#DCCAC4'), (36, '#F2D2B0'), (46, '#FADAA2'),
       (63, '#FCE0AA')]
HAZE = '#5A78AE'                                                   # distance darkens and blues the farther ridges
GOLD = '#FFD27A'
FOAM = '#FFF4E2'


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def interp(points, x):
    xs = [p[0] for p in points]
    if x <= xs[0]:
        return points[0][1] + (x - xs[0]) * (points[1][1] - points[0][1]) / (xs[1] - xs[0])
    if x >= xs[-1]:
        return points[-1][1] + (x - xs[-1]) * (points[-1][1] - points[-2][1]) / (xs[-1] - xs[-2])
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
    return points[-1][1]


# ---- the layout of each version: ridges back to front, as (column, row) corners of their crest lines, their peak,
# the point their flutes fan from (rows above the peak), the row where they meet the water, their haze and how bright
# their sunlit side is; then the valley's floor, the beach, the waterfall, the boat and the dolphins

ART = dict(
    ridges=[dict(name='wall', crest=[(18, 30), (24, 24), (30, 21), (36, 22), (42, 20), (48, 23), (56, 26)], peak=36,
                 apex=14, foot=47, haze=0.46, sun=0.4, seed=11, spacing=0.16),
            dict(name='far', crest=[(-8, 22), (-2, 20), (3, 19), (8, 24), (14, 33), (20, 42), (24, 47)], peak=2,
                 apex=14, foot=46, haze=0.36, sun=0.8, seed=12, spacing=0.17),
            dict(name='middle', crest=[(-2, 30), (4, 20), (9, 12), (12, 10), (14, 7), (17, 4), (19, 5), (21, 8), (24, 11), (27, 18), (29, 28),
                                       (30, 38), (31, 47)], peak=18, apex=16, foot=48, haze=0.12, sun=0.9, seed=13,
                 spacing=0.15),
            dict(name='near', crest=[(37, 52), (40, 42), (44, 30), (47, 18), (51, 8), (55, 0), (60, -8), (70, -14)],
                 peak=62, apex=18, foot=52, haze=0.0, sun=1.0, seed=14, spacing=0.105)],
    floor=(28, 40, 44), beach=[(29, 47), (33, 47), (37, 47), (40, 47)], fall=dict(x=33, top=24, bottom=43),
    cloud=dict(rows=(3, 10)), boat=(14, 45), dolphins=[(61, 63, 15, 6), (13, 63, 11, 17)], sea=46)

FACE = dict(
    ridges=[dict(name='wall', crest=[(20, 40), (25, 35), (30, 33), (36, 34), (42, 32), (48, 35), (54, 38)], peak=36,
                 apex=12, foot=48, haze=0.46, sun=0.4, seed=11, spacing=0.18),
            dict(name='far', crest=[(-8, 14), (-2, 12), (2, 11), (6, 14), (9, 22), (11, 30), (16, 38), (22, 48)],
                 peak=2, apex=12, foot=47, haze=0.36, sun=0.8, seed=12, spacing=0.17),
            dict(name='middle', crest=[(4, 40), (10, 34), (15, 30), (19, 29), (23, 31), (27, 35), (31, 41), (34, 46),
                                       (36, 50)], peak=19, apex=12, foot=49, haze=0.12, sun=0.9, seed=13,
                 spacing=0.17),
            dict(name='near', crest=[(37, 52), (40, 46), (45, 38), (50, 31), (53, 28), (55, 18), (57, 8), (60, -2),
                                     (66, -10)], peak=63, apex=18, foot=52, haze=0.0, sun=1.0, seed=14, spacing=0.105)],
    floor=(28, 40, 46), beach=[(31, 48), (34, 49), (38, 49), (41, 48)], fall=dict(x=33, top=35, bottom=45),
    cloud=dict(rows=(29, 35)), boat=(14, 46), dolphins=[(61, 63, 15, 6), (13, 63, 11, 17)], sea=47)


# ---- the ridges

def crest_at(R, x):
    return interp(R['crest'], x)


def across(R, x, y):
    """How far across the ridge (x, y) lies, counted in flutes: lines that fan down from a point above the peak, and
    meander a little on the way."""
    ay = crest_at(R, R['peak']) - R['apex']
    u = (x - R['peak']) / max(4.0, y - ay) / R['spacing'] * 1.25
    return u + 0.35 * (vnoise(x * 0.25, y * 0.1, 3.0, R['seed']) - 0.5)


def flute(R, u, scale=1.0, seed=0):
    """Which flute u lies in and where across it, 0..1 from groove to groove: flutes of uneven widths, each boundary
    moved by its own amount. scale 2: the broader flutes the narrow ones merge into lower down."""
    sd = R['seed'] + seed
    u = u / scale

    def edge(j):
        return j + 0.6 * (noise(j, 1, sd) - 0.5)
    j = math.floor(u)
    while u < edge(j):
        j -= 1
    while u >= edge(j + 1):
        j += 1
    return j, (u - edge(j)) / max(1e-6, edge(j + 1) - edge(j))


def fold(R, j):
    """How far a flute stands out: the flutes gather into great folds of two or three, so the face ripples like
    velvet, lit folds and deep ones by turns."""
    return 0.5 + 0.5 * math.sin(2 * math.pi * j / 2.7 + R['seed']) * (0.6 + 0.4 * noise(j, 3, R['seed']))


def which(R, x, y, depth):
    """The flute at (x, y): a narrow one near the crest, or, below the depth where each pair of them merges (its own
    depth for each pair), the broader one they run into. Returns (id, 0..1 across it)."""
    u = across(R, x, y)
    J, F = flute(R, u, 2.0, 50)
    if depth > 0.22 + 0.6 * noise(J, 5, R['seed']):
        return 1000 + J, F
    return flute(R, u)


def ridge(land, R, art):
    """Paint one ridge into land {(x, y): (ramp, step, haze, name)}: its fluted face from the serrated crest down to
    its foot. Across each flute, left to right with the sun low and behind us to the left: the face turned to the sun,
    on one flute in three a bright knife edge, the shaded face, the dark groove. The contrast is strongest near the
    crest and softens lower down, where the forest takes over."""
    for x in range(N):
        top = crest_at(R, x)
        if top >= R['foot']:
            continue
        j, f = flute(R, across(R, x + 0.5, max(top, -30)))
        top = top + 2.8 * (1 - min(1, 2 * min(f, 1 - f) / 0.9)) ** 1.2 * (1.0 - 0.5 * fold(R, j))
        for y in range(max(0, int(math.ceil(top))), min(N, R['foot'] + 1)):
            depth = (y - top) / max(1.0, R['foot'] - top)
            j, f = which(R, x + 0.5, y + 0.5, depth)
            left = x < R['peak']
            sun = R['sun'] * (1.0 if left else 0.55)
            c = (0.6 if left else 0.45) + 0.12 * (noise(j, 9, R['seed']) - 0.5)   # where the edge lies across it
            fo = fold(R, j)
            if f < c:
                s = 5.2 + 1.8 * sun + 0.9 * f / c + 1.0 * fo
                if f > c - 0.22 and noise(j, 7, R['seed']) < 0.36:
                    s += 1.3 + 0.6 * sun                           # the knife edge catches the sun
            else:
                g = (f - c) / (1 - c)
                s = 2.9 - 1.6 * g + 0.6 * sun + 0.7 * fo
                if j >= 1000:
                    s += 0.9 * g                               # a broad lower groove is filled with forest
            soft = 1 - 0.35 * smoothstep((depth - 0.25) / 0.6)      # lower down, forest blurs the folds
            s = 4.8 + (s - 4.8) * soft
            s += 0.8 * (1 - depth) - 1.0 * smoothstep((depth - 0.78) / 0.22)   # the evening sun on the heights
            s += (0.5 + 0.5 * depth) * (vnoise(x, y, 1.6, R['seed'] + 5) - 0.5)
            ramp = 'hi_napali_green'
            red = vnoise(x * 1.1, y * 0.22, 2.5, R['seed'] + 7)
            if 0.3 < depth < 0.85 and red > 0.84 and f < c and y - top > 4:
                ramp = 'hi_napali_earth'
                s -= 0.3
            land[(x, y)] = (ramp, s, R['haze'], R['name'])


def valley_floor(land, L):
    """The valley's floor of dark forest, from the wall's foot to the beach."""
    x0, x1, y0 = L['floor']
    wall = L['ridges'][0]
    for x in range(x0 - 6, x1 + 8):
        for y in range(y0, wall['foot'] + 2):
            if 0 <= x < N and (x, y) not in land or (0 <= x < N and land[(x, y)][3] == 'wall' and y >= y0):
                s = 4.6 + 1.6 * vnoise(x, y, 1.6, 31) - 0.25 * (y - y0)
                land[(x, y)] = ('hi_napali_green', s, 0.22, 'floor')


def beach(land, L):
    pts = L['beach']
    for x in range(pts[0][0], pts[-1][0] + 1):
        y1 = int(round(interp(pts, x)))
        u = (x - pts[0][0]) / max(1, pts[-1][0] - pts[0][0])
        th = int(round(1 + 1.6 * math.sin(math.pi * u)))           # a crescent, deepest in the middle of the cove
        for y in range(y1 - th + 1, y1 + 1):
            land[(x, y)] = ('sp_sand', 7.6 - 0.9 * (y1 - y) + 0.6 * (vnoise(x, y, 2, 33) - 0.5), 0.05, 'beach')


def build_land(art):
    L = ART if art else FACE
    land = {}
    R = L['ridges']
    ridge(land, R[0], art)
    valley_floor(land, L)
    for r in R[1:]:
        ridge(land, r, art)
    beach(land, L)
    if not art:                                                    # nothing but sky behind the clock
        land = {p: v for p, v in land.items() if not (10 <= p[0] <= 54 and p[1] <= 27)}
    return land


# ---- light on the land

def land_colour(v, shadow=0.0):
    ramp, s, haze, _ = v
    s = s - 1.6 * shadow
    s = round(s * 2) / 2
    c = shade(ramp, s)
    if shadow > 0:
        c = mix(c, '#1A3C78', 0.18 * shadow)
    return mix(c, HAZE, haze)


BILLOWS = [(-8, 2.4), (-4.5, 3.6), (0, 4.6), (4.5, 3.4), (8, 2.2)]


def cloud_body(x, y, r0, r1, t):
    """A trade-wind cloud's cover at (x, y): a row of round billows on a flat foot, one cloud each 36 px, drifting
    right 36 px a loop."""
    c = (x - 36 * t - 18) % 36 - 18                                # across the nearest cloud
    scale = (r1 - r0 + 1) / 5.5
    high = 0.0
    for bx, r in BILLOWS:
        d = (c - bx) / r
        r *= scale
        if abs(d) < 1:
            high = max(high, r * math.sqrt(1 - d * d) * 0.9)
    up = r1 + 0.5 - y                                              # how far above the cloud's flat foot
    if up < -0.5 or high <= 0:
        return 0.0
    return smoothstep((high - up + 0.5) / 1.2) * smoothstep((up + 0.9) / 1.2)


def cloud_alpha(L, art, x, y, t):
    r0, r1 = L['cloud']['rows']
    if not (r0 - 1 <= y <= r1 + 1):
        return 0.0
    if not art and 9 <= x <= 55 and y < 28:
        return 0.0
    return cloud_body(x, y, r0, r1, t)


def shadow_alpha(L, art, x, y, t):
    """The cloud's shadow on the flutes: the cloud's own heaped shape, moved down and right, stretched down the slope
    and softened over its neighbours, so it is a cloud's shadow and not a box."""
    dx, dy = (5, 12) if art else (4, 9)
    r0, r1 = L['cloud']['rows']
    acc = 0.0
    for ox in (-1, 0, 1):
        for oy in (-1, 0, 1):
            yy = r1 - (r1 - (y + oy - dy)) / 1.6
            acc += cloud_body(x + ox - dx, yy, r0, r1, t)
    return 0.75 * acc / 9


# ---- the sea

def sea_rows(L, land):
    out = {}
    for x in range(N):
        for y in range(L['sea'], N):
            if (x, y) not in land:
                out[(x, y)] = True
    return out


def sea_step(x, y, t, L):
    """The sea's ramp step: deep blue, paler far off, with slow swell bands sliding right past the boat."""
    h = L['sea']
    z = (y - h) / (N - h)
    s = 3.8 - 0.9 * z
    a = math.sin(2 * math.pi * (y * 0.36 + 0.05 * x - 2 * t) + 1.8 * vnoise(x * 0.25, y, 4.0, 21))
    b = math.sin(2 * math.pi * (0.07 * x - y * 0.18 - 3 * t) + 1.2 * vnoise(x * 0.3, y * 0.7, 3.0, 22))
    s += (0.55 * a + 0.3 * b) * (0.4 + 0.6 * z)
    s += 1.5 * (1 - z) ** 3                                       # the far water catches the sky
    return s


def glint_step(x, y, t):
    """Still bars of light on the swell that swell and fade, each once a loop at its own time."""
    if noise(x // 3, y, 51) < 0.78 or (x % 3 == 2):
        return 0.0
    ph = noise(x // 3, y, 52)
    return 2.2 * pk.bump(t - ph, 0.35)


def glitter(x, y, t, L):
    """The low sun's broad path of gold on the water, off to the left: still dashes, each brightening and fading once
    a loop at its own time, thickest along the path's middle."""
    d = y - L['sea']
    if d < 0:
        return 0.0
    xc, half = 6 + 0.35 * d, 7 + 0.7 * d
    w = smoothstep(1 - abs(x - xc) / half)
    if w <= 0:
        return 0.0
    if d % 2:
        return 0.0                                                 # level dashes on every other row
    sh = int(4 * noise(y, 1, 55))
    cell = (x + sh) // 4
    if noise(cell, y, 53) > 0.35 + 0.5 * w or (x + sh) % 4 == 3:
        return 0.0
    return w * pk.bump(t - noise(cell, y, 54), 0.45)


def wake(L, t):
    """The boat's wake: two lines spreading back from the sterns, dashes running back along them."""
    bx, by = L['boat']
    sx, sy = bx + 14, by + 14                                     # the sterns at the waterline
    out = {}
    for d in range(0, 34):
        fade = 1 - d / 34
        for side, slope in ((0, 0.10), (1, 0.34)):
            x = sx + d
            y = sy + (d * slope if side else -d * 0.10) + (0.5 if side else 0)
            dash = 0.5 + 0.5 * math.cos(2 * math.pi * (d / 8.0 - 4 * t))
            a = fade * (0.35 + 0.65 * dash) * (1.4 if d < 6 else 1.0)
            p = (int(x), int(round(y)))
            if 0 <= p[0] < N and 0 <= p[1] < N:
                out[p] = max(out.get(p, 0), a)
        if d < 14:                                                 # the churned water between them
            for y in range(int(sy), int(sy + d * 0.30) + 1):
                p = (sx + d, y)
                out[p] = max(out.get(p, 0), 0.35 * fade * (0.6 + 0.4 * math.cos(2 * math.pi * (d / 6.0 - 4 * t + y * 0.3))))
    return out


def surf(L, land, t):
    """White water at the foot of each ridge and on the beach: it climbs and slides back twice a loop."""
    out = {}
    for x in range(N):
        foot = None
        for y in range(L['sea'] - 6, N):
            if (x, y) in land and (x, y + 1) not in land and y + 1 >= L['sea']:
                foot = y + 1
                kind = land[(x, y)][3]
        if foot is None:
            continue
        wave = 0.5 + 0.5 * math.sin(2 * math.pi * (2 * t - x / 30.0))
        reach = 0.8 + 1.8 * wave * (0.6 + 0.8 * vnoise(x, 1, 2.6, 61))
        far = 0.55 if kind in ('wall', 'floor', 'far') else 1.0
        for j in range(0, 4):
            a = smoothstep(reach - j) * far
            if kind == 'beach':
                a *= 0.9
            if a > 0.06 and (x, foot + j) not in land:
                out[(x, foot + j)] = max(out.get((x, foot + j), 0), a)
        up = wave * 0.8
        if up > 0.35 and kind != 'beach':                         # spray on the rock itself
            out[(x, foot - 1)] = max(out.get((x, foot - 1), 0), 0.5 * (up - 0.35) * far * 2)
    return out


# ---- the catamaran

BOAT = ["......m.........",
        "......mW........",
        "......mWW.......",
        "......mWWW......",
        "......mWWWw.....",
        "......mWWWWw....",
        "......mWWWWWw...",
        "......mWWWWWWw..",
        "......mWWWWWWWw.",
        "......mWWWWWWWWw",
        "......mbbbbbbbbb",
        "......m.........",
        "......m.........",
        "...FFFFFFFFFFFFF",
        "...ddddddddddddd",
        ".HHHHHHHHHHHHHH.",
        "..hhhhhhhhhhhhh."]
BOAT_COL = {'m': '#3A3450', 'W': '#FFFCF2', 'w': '#C8C2E0', 'b': '#5A5470', 'F': '#D6D2EA', 'd': '#283048',
            'H': '#FFFFFF', 'h': '#9C98C4'}
# the people: column on deck, shirt, hair; facing left (ahead) or right (to the dolphin)
PEOPLE = [(3, '#F2604A', '#3A2418'), (8, '#FFC83A', '#2A1A14'), (11, '#30B0A0', '#5A3420'), (14, '#F08CB0', '#2A1A14')]
SKIN = '#E8A878'


def boat(f, L, looking):
    bx, by = L['boat']
    pk.sprite(f, bx, by, BOAT, BOAT_COL)
    for i, (cx, shirt, hair) in enumerate(PEOPLE):
        turned = looking[i]
        x, y = bx + cx, by + 11
        if turned:
            f[(x, y)], f[(x + 1, y)] = hair, SKIN
        else:
            f[(x, y)], f[(x + 1, y)] = SKIN, hair
        f[(x, y + 1)] = shirt
        f[(x + 1, y + 1)] = shirt


# ---- the dolphins

DCOL = {'D': '#2C3A60', 'G': '#7C90B2', 'W': '#EEF2F8'}
AIR = 7                                                            # poses in the air
SPLASH = 6                                                         # poses the rings spread
HIGH = 6.0                                                         # how high a leap goes, in rows


def arc(u, x0, y0, span):
    """A point of a leap's arc, u 0..1 from take-off to entry, and the direction of travel there."""
    x, y = x0 - span * u, y0 - HIGH * 4 * u * (1 - u)
    vx, vy = -span, -HIGH * 4 * (1 - 2 * u)
    n = math.hypot(vx, vy)
    return x, y, vx / n, vy / n


def body(f, u, x0, y0, span, length, roll, below):
    """A dolphin along its arc, its middle at u: a slender body bent along the arc, thickest just ahead of the middle,
    a beak at the front, a fin leaning back and a forked tail. Its back is dark and its belly pale; `roll` 0..1 turns
    it over on its long axis (1: belly up). Only pixels above row `below` show."""
    cover = {}
    for i in range(-20, 21):
        sl = i / 40 * length                                       # along the body, + to the nose
        uu = u + sl / math.hypot(span, 2 * HIGH) * 0.9
        x, y, dx, dy = arc(uu, x0, y0, span)
        nx, ny = dy, -dx                                           # the side towards the sky
        if ny > 0:
            nx, ny = -nx, -ny
        z = sl / (length / 2)                                      # -1 tail .. 1 nose
        half = 1.25 * math.sqrt(max(0.0, 1 - ((z - 0.2) / 1.0) ** 2)) if z > -0.85 else 0.35
        if z > 0.85:
            half = 0.45                                            # the beak
        for k in range(-6, 7):
            o = k / 6 * (half + 0.01)
            side = o / max(half, 0.2)                              # -1 belly .. 1 back
            side = side * (1 - 2 * roll)
            ch = 'D' if side > 0.25 else 'G' if side > -0.35 else 'W'
            q = (int(math.floor(x + nx * o)), int(math.floor(y + ny * o)))
            cover.setdefault(q, []).append(ch)
        if abs(z + 0.95) < 0.05:                                   # the flukes, across the tail
            for o in (-1.0, 1.0):
                q = (int(math.floor(x + nx * o - dx * 0.6)), int(math.floor(y + ny * o - dy * 0.6)))
                cover.setdefault(q, []).append('D')
        if abs(z + 0.05) < 0.05:                                   # the fin, on whichever side is the back
            sgn = 1 if roll < 0.5 else -1
            for o, back in ((half + 0.6, 0.6), (half + 1.3, 1.6)):
                q = (int(math.floor(x + sgn * nx * o - dx * back)), int(math.floor(y + sgn * ny * o - dy * back)))
                cover.setdefault(q, []).append('D')
    for q, chs in cover.items():
        if q[1] < below:
            f[q] = DCOL[max(chs, key=chs.count)]                  # ties go to the first in list order, so every run agrees


def dolphins(f, L, P, rings):
    """The leaps, the spins and the splashes: the rings go into `rings` {(x, y): strength} for the sea."""
    for n, (x0, y0, span, start) in enumerate(L['dolphins']):
        a = P - start
        if a == 0:                                                 # a fin cuts the water first
            for q in ((x0 + 1, y0 - 1), (x0 + 2, y0 - 1), (x0 + 2, y0 - 2)):
                f[q] = DCOL['D']
        elif 1 <= a <= AIR:
            roll = {3: 0.35, 4: 0.65, 5: 0.35}.get(a, 0.0) if n == 0 else 0.0
            body(f, (a - 0.5) / AIR, x0, y0, span, 11.0 if n == 0 else 9.0, roll, y0 + 1)
        age = P - (start + AIR + 1)
        if 0 <= age < SPLASH:
            cx, cy = x0 - span, y0
            if age < 4:                                            # drops thrown up and out to both sides
                for vx, vy in ((-1.6, -2.4), (1.4, -2.8), (-0.3, -3.2), (2.4, -1.8), (-2.6, -1.6), (0.6, -2.0)):
                    tt = age + 0.7
                    x, y = cx + vx * tt, cy + vy * tt + 0.62 * tt * tt
                    if y <= cy + 0.4:
                        f[(int(round(x)), int(round(y)))] = '#FFFFFF' if age < 2 else '#D8E8F8'
            r = 1.2 + 1.4 * age
            for ang in range(0, 360, 4):
                q = (int(round(cx + r * math.cos(math.radians(ang)))),
                     int(round(cy + 0.32 * r * math.sin(math.radians(ang)))))
                rings[q] = max(rings.get(q, 0), 2.2 * (1 - age / SPLASH))


def looking(P):
    """Who on deck has turned to the dolphins: all of them, a moment after the first splash, one after another."""
    return [16 + i // 2 * 2 <= P < 24 + i // 2 * 2 for i in range(4)]


# ---- the waterfall

def waterfall(f, L, t):
    W = L['fall']
    for y in range(W['top'], W['bottom'] + 1):
        x = W['x'] + (1 if y > (W['top'] + W['bottom']) // 2 else 0)
        sh = 0.5 + 0.5 * math.cos(2 * math.pi * (y / 6.0 - 4 * t))
        c = mix('#D6D8E0', '#FFF8EE', 0.4 + 0.6 * sh)
        f[(x, y)] = c
        if y == W['bottom']:
            f[(x - 1, y)] = mix(f.get((x - 1, y), c), '#E8F4F8', 0.6)
            f[(x + 1, y)] = mix(f.get((x + 1, y), c), '#E8F4F8', 0.6)


# ---- composing

_CACHE = {}


def setup(art):
    if art not in _CACHE:
        L = ART if art else FACE
        land = build_land(art)
        _CACHE[art] = (L, land, sea_rows(L, land))
    return _CACHE[art]


def frame(k, art):
    P = pose(k)
    t = P / POSES
    L, land, water = setup(art)
    f = {}
    for y in range(N):
        for x in range(N):
            f[(x, y)] = pk.stops_colour(SKY, y)
    for p, v in land.items():
        sh = shadow_alpha(L, art, p[0], p[1], t)
        if not art and 9 <= p[0] <= 55 and p[1] <= 28:
            sh = 0.0
        sh = round(sh * 4) / 4
        f[p] = land_colour(v, sh)
    waterfall(f, L, t)
    rings = {}
    sprites = {}
    dolphins(sprites, L, P, rings)
    wk, sf = wake(L, t), surf(L, land, t)
    for p in water:
        s = sea_step(p[0], p[1], t, L) + glint_step(p[0], p[1], t) + rings.get(p, 0)
        s += 1.2 * wk.get(p, 0)
        c = shade('hi_napali_sea', round(s * 2) / 2)
        g = glitter(p[0], p[1], t, L)
        if g > 0.05:
            c = mix(c, GOLD, 0.9 * round(min(1, 1.4 * g) * 4) / 4)
        a = max(sf.get(p, 0), 0.62 * min(1.0, wk.get(p, 0)) ** 1.3)
        if a > 0:
            c = mix(c, FOAM, round(min(1, a) * 4) / 4)
        f[p] = c
    for p, a in sf.items():
        if p in land:
            f[p] = mix(f[p], FOAM, round(min(1, a) * 4) / 4)
    for y in range(N):
        for x in range(N):
            a = cloud_alpha(L, art, x, y, t)
            if a > 0.05:
                up = L['cloud']['rows'][1] + 0.5 - y
                lit = (mix('#F2C27A', '#C4AEC0', smoothstep(up - 0.6)) if up < 1.8
                       else mix('#C4AEC0', '#FFF2D8', smoothstep((up - 1.8) / 2.0)))
                f[(x, y)] = mix(f[(x, y)], lit, round(min(1, a) * 4) / 4)
    boat(f, L, looking(P))
    for p, c in sprites.items():
        if p in water or p in f:
            f[p] = c
    return {p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N}


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'coast')


KEYS = [0, 9, 13, 18, 22, 27, 31, 37]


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


KEEP = [pk.stops_colour(SKY, y) for y in range(30)]

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'quick':
        os.makedirs(os.path.join(pk.DESIGNS, SLUG), exist_ok=True)
        ks = [int(a) for a in sys.argv[2:]] or KEYS
        sheet = Image.new('RGB', (len(ks) * 2 * 520, 520 * 2), (30, 30, 30))
        for col, k in enumerate(ks):
            for row, art in enumerate((True, False)):
                im = Image.new('RGB', (N, N))
                for p, c in frame(k, art).items():
                    im.putpixel(p, tuple(int(v) for v in pk.rgb(c)))
                sheet.paste(im.resize((512, 512), Image.NEAREST), (col * 520, row * 520))
                sheet.paste(im, (len(ks) * 520 + col * 140, row * 520))
                sheet.paste(im.resize((128, 128), Image.NEAREST), (len(ks) * 520 + col * 140, row * 520 + 80))
        sheet.save(os.path.join(pk.DESIGNS, SLUG, 'quick.png'))
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, skies={'clear afternoon': SKY}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    pk.finish(problems, code)
