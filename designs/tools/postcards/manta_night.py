"""manta-night: Manta Night, the Hawaii series' one night scene.

The picture. A split view at the waterline off Kona, at night. Above, a deep indigo sky with a few still stars and
the low dark line of the coast to the left, a handful of warm lights on it and their reflections on the sea. On a
narrow band of dark sea sits a small boat: a hull cut by the waterline, a soft dark reflection and slow ripples
round it, a small cabin with one warm window, a short mast with one warm light, and a lamp on an arm leaning out
over the water from the bow. Where the lamp's light meets the sea it makes a bright, rippling oval on the surface.
Below the surface, most of the panel: deep blue-teal water, darkening with depth, the boat's keel a dark shape under
the surface, and the lamp's light fanning down from that oval in a soft cone full of glittering plankton. At the foot
of the cone a dark sandy bottom with a few sunken boulders is faintly lit.

Something alive. Manta rays swim up through the light. They are seen from above and a little in front: broad wings
sweeping back to pointed, curving tips, two small cephalic lobes at the front, a thin whip tail behind, a dark
blue-grey back with two pale shoulder patches; the underside white with a dark wing margin. Each pose is a fixed
sprite (`POSES_NEAR`, `POSES_FAR`), drawn from a smooth outline once and tidied by hand, mirrored for direction,
never rotated. Lower-case letters are the pixels its edge half covers, mixed half with the water.

The loop, 48 frames at 200 ms (9.6 s), told in 32 poses on the shared three-frame beat (`pose`): of every three
frames two may change and the third holds. Frame 0: the near manta swims into the lower left of the cone, its back
dark. It swims up through the beam with slow wing strokes, then turns over in a slow barrel roll: it banks, its
white underside turns up into the light over three poses, and it banks back, swims on and banks out of the cone to
the right. A second, farther manta, smaller and hazed by the water, crosses the beam the other way. The near manta
comes back into the panel low on the left to where the loop began. All the while the plankton motes drift down a
pixel and glint once a loop, a few at a time; the ripples spread slowly; the boat dips a row in the swell twice a
loop, and the cone sways.

The face. The clock and the date sit on the still indigo sky in the light pair, with still stars. The coast, the
boat, its mast light and the sea band stay at row 28 and below; the surface lies lower on the face (row 37), the
water, the cone and the mantas below it.
"""
import math
import os
import random
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'manta-night'
POSES = 32
META = {"title": "Manta Night", "category": "nature",
        "description": "At night off Kona a small boat shines its lamp into the sea, and manta rays loop through "
                       "the light among glittering plankton. #hawaii #mantaray #pixelart"}

# the clock and the date in the light pair, on the deep indigo sky
TEXT = ('#F6F0FF', '#FFC2E4')

pk.register_ramps({
    # the night sea: navy in the dark, blue-teal under the surface, teal and cream where the lamp lights it
    'hi_manta_sea': pk.make_ramp(['#060C30', '#0A1A4A', '#0F2E62', '#164874', '#1E6680', '#348A8E', '#68B2A6',
                                  '#B2DCC4', '#F4F2D8'], 13),
    # the sandy bottom: blue-mauve in the dark, pale gold where the light lands
    'hi_manta_sand': pk.make_ramp(['#0A1238', '#22285A', '#4A4C6C', '#857C80', '#C4AE94', '#EEDCB4']),
    # bottom boulders: dark blue-grey
    'hi_manta_rock': pk.make_ramp(['#060B28', '#0E1638', '#1C2A4C', '#344866', '#5E7486']),
    # a manta's back: near-black navy to a slate blue where the light catches it
    'hi_manta_back': pk.make_ramp(['#070B24', '#121A3C', '#202C52', '#354A70', '#5C7698', '#90A8C0']),
    # a manta's underside: blue-grey in the dark, pale cream in the light
    'hi_manta_belly': pk.make_ramp(['#1C2448', '#4A5878', '#8C9CB4', '#C8D4DA', '#EEF0E6', '#FFFCF0']),
})

SKY_ART = [(0, '#0C1040'), (8, '#131A4E'), (16, '#1E275F')]
SKY_FACE = [(0, '#0C1040'), (12, '#131A4E'), (24, '#1C255E'), (34, '#222B66')]
LAMP = '#FFF8E0'
GLINT = '#FCF6DC'
# the sea band seen from just above: its far edge pale with the sky, darker towards us
SEA_FAR, SEA_NEAR = '#26326C', '#142A5C'

# ---- the layout of each version: the horizon (first row of sea band), the boat's waterline, the surface (the first
# row seen from below)
ART = dict(horizon=16, wl=19, surface=22, boat=26, sky=SKY_ART, half=0.42, bottom=57,
           coast=[(-1, 12.0), (5, 12.8), (10, 13.8), (15, 14.6), (20, 15.2), (24, 15.8)],
           lights=[(2, 14), (6, 15), (9, 14), (13, 15), (17, 15), (4, 13)],
           stars=[(5, 3), (13, 9), (21, 2), (27, 11), (38, 5), (46, 13), (52, 3), (59, 8), (62, 14),
                  (17, 11), (44, 1)],
           motes=34, depth=1.0)
FACE = dict(horizon=34, wl=36, surface=38, boat=26, sky=SKY_FACE, half=0.46, bottom=60,
            coast=[(-1, 30.2), (5, 31.0), (10, 31.8), (16, 32.6), (21, 33.4)],
            lights=[(2, 32), (6, 33), (10, 33), (14, 33)],
            stars=[(3, 4), (8, 13), (57, 3), (61, 11), (55, 19), (5, 23), (60, 26), (48, 29), (58, 32)],
            motes=22, depth=25 / 41)


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def interp(points, x):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / max(1e-9, x1 - x0)
    return None


def bump(u, width):
    u = u % 1.0
    return 0.0 if u >= width else 0.5 - 0.5 * math.cos(2 * math.pi * u / width)


# ---- the boat and its lamp

# A small boat, bow to the left, short and high. Its last row lies on the waterline, cut by it. y the mast light, g
# the mast and the lamp's arm, a the cabin's roof, b its side, w one warm window, o the lamp, r the lit rail, h the
# hull, s its foot at the waterline
BOAT = ["...........y....",
        "...........g....",
        "..........aaaa..",
        ".og.......bwwb..",
        "...gn.....bbbb..",
        "....nrrrrrrrrrrr",
        ".....hhhhhhhhhhh",
        "......jjjjjjjjj.",
        ".......sssssss.."]
BOAT_COL = {'y': '#FFD68A', 'g': '#7A7098', 'a': '#7A74A4', 'b': '#34325E', 'w': '#FFC870', 'o': LAMP,
            'n': '#C4B0C0', 'r': '#C4B0C0', 'h': '#4E4C7E', 'j': '#363460', 's': '#1A1838'}
LAMP_AT = 1                             # the lamp's column in BOAT


def bobbing(P):
    """1 while the boat dips a row in the swell, twice a loop, else 0."""
    return 1 if math.sin(2 * math.pi * (2 * P / POSES - 0.1)) > 0.45 else 0


def lamp_x(L):
    return L['boat'] + LAMP_AT + 0.5


def apex(L, P):
    """The cone fans from a point above the surface under the lamp, so it meets the water already a few px wide."""
    return lamp_x(L), L['surface'] - 4.0


def centre(P):
    """The cone's angle off straight down, swaying with the boat."""
    return -0.05 * math.sin(2 * math.pi * 2 * P / POSES + 0.6)


def boat(f, L, P):
    """The boat on the sea band: its rows above the waterline dip with the swell, its foot stays cut by the water."""
    x0, wl = L['boat'], L['wl']
    dy = bobbing(P)
    top = wl - len(BOAT) + 1
    for j, row in enumerate(BOAT):
        for i, ch in enumerate(row):
            if ch not in BOAT_COL:
                continue
            y = wl if ch == 's' else top + j + dy
            q = (x0 + i, y)
            if q in f and y <= wl:
                c = BOAT_COL[ch]
                if ch == 's':
                    c = mix(f[q], c, 0.6)                              # half under the water
                f[q] = c


# ---- the sea band, seen from just above

def sea_band(f, L, P):
    """The band of sea between the horizon and the surface: the sky's pale far edge, the coast lights' reflections,
    slow ripples spreading round the boat, the boat's soft dark reflection, and the bright rippling oval where the
    lamp's light meets the water."""
    H, wl, S = L['horizon'], L['wl'], L['surface']
    t = P / POSES
    x0 = L['boat']
    lx = lamp_x(L)
    hull = [i for i, ch in enumerate(BOAT[-2]) if ch != '.']
    for y in range(H, S):
        z = (y - H) / max(1, S - 1 - H)
        for x in range(N):
            c = mix(SEA_FAR, SEA_NEAR, z ** 0.7)
            near = math.exp(-abs(x + 0.5 - (x0 + 7)) / 7.0) * smoothstep((y - wl + 1.5) / 1.5)
            r = math.sin(2 * math.pi * (abs(x + 0.5 - (x0 + 7)) / 5.0 - t + 0.15 * y))
            c = mix(c, '#4A6AA0', 0.55 * near * smoothstep((r - 0.4) / 0.6))
            f[(x, y)] = c
    for (lxx, ly) in L['lights']:                                    # the coast lights on the water
        for j, a in enumerate((0.55, 0.3, 0.18)):
            if H + j < wl:
                f[(lxx, H + j)] = mix(f[(lxx, H + j)], '#E0A868', a)
    for y in range(wl + 1, S):                                       # the boat's reflection
        for i in hull:
            q = (x0 + i, y)
            r = math.sin(2 * math.pi * ((q[0] + 0.5) / 4.0 - t + y * 0.5))
            a = (0.5 if y == wl + 1 else 0.28) * (0.8 + 0.2 * r)
            f[q] = mix(f[q], '#0A0E2C', a)
    for y in range(wl, S):                                           # the lamp's light on the water: broken dashes
        for x in range(int(lx) - 6, int(lx) + 7):
            d = math.hypot((x + 0.5 - lx) / 4.4, (y + 0.5 - (wl + 1.0)) / 1.6)
            if d >= 1:
                continue
            r = math.sin(2 * math.pi * ((x + 0.5) / 4.5 + y * 0.31 - t))
            a = (1 - d) ** 0.7 * (0.55 + 0.45 * smoothstep((r + 0.3) / 1.0))
            f[(x, y)] = mix(f[(x, y)], mix('#8ACCCC', '#FFF2CC', a), min(1.0, 1.2 * a))


def air_beam(f, L, P):
    """The lamp's light in the air between the lamp and the water: a faint narrow fan."""
    wl = L['wl']
    ly = wl - len(BOAT) + 4 + bobbing(P)
    lx = lamp_x(L)
    for y in range(ly + 1, wl):
        u = (y - ly) / max(1, wl - ly)
        for x in range(int(lx) - 2, int(lx) + 3):
            a = 0.24 * smoothstep(1 - abs(x + 0.5 - lx) / (0.6 + 1.2 * u)) * (1 - 0.3 * u)
            if a > 0.03:
                f[(x, y)] = mix(f[(x, y)], '#FFF0C4', a)


# ---- the light under water

def light(L, x, y, P):
    """How strongly the lamp lights the water at (x, y), 0..about 1.2: a soft cone fanning down from the lit oval on
    the surface, its edges soft and widening with depth, a dim haze of scattered light round it, brightest just under
    the surface and fading with depth, broken into faint streaks."""
    ax, ay = apex(L, P)
    dx, dy = x + 0.5 - ax, (y + 0.5 - ay) / L['depth'] ** 0.5
    if dy <= 0.5:
        return 0.0
    d = math.hypot(dx, dy)
    off = math.atan2(dx, dy) - centre(P)
    half = L['half'] * (0.92 + 0.16 * vnoise(d * 0.18, 0, 1.0, 19))
    edge = (half - abs(off)) * d                                        # pixels inside the cone's edge
    soft = 2.6 + 0.12 * d
    w = smoothstep((edge + 0.4 * soft) / soft) * (0.55 + 0.45 * (1 - min(1.0, abs(off) / half)) ** 1.3)
    streak = 0.8 + 0.4 * vnoise(off * 30.0, d * 0.05, 1.0, 17)
    fall = 1.0 / (1.0 + d / (15.0 * L['depth'] ** 0.5))
    haze = 0.22 * math.exp(-max(0.0, -edge) / 7.0) * fall               # light scattered round the cone
    near = 0.8 * math.exp(-math.hypot(dx / 1.6, (y + 0.5 - L['surface']) * 1.1) / 2.4)
    return min(1.25, w * streak * fall * 1.5 + haze + near)


def sea_base(L, y):
    """The water's own step by depth: blue-teal just under the surface, deep blue below."""
    z = (y - L['surface']) / (N - 1 - L['surface'])
    return 4.5 - 2.4 * z ** 0.8


def bottom_top(L, x):
    return L['bottom'] + 1.4 * (vnoise(x, 0, 6.0, 21) - 0.5) + 0.9 * math.sin(x / 11.0 + 1.0)


ROCKS = [(20, 3.4, 2.0), (24, 1.6, 0.9), (41, 2.4, 1.3), (6, 5.0, 1.6), (58, 4.0, 1.2)]


def rock_top(L, x):
    best = None
    for cx, w, h in ROCKS:
        u = (x + 0.5 - cx) / w
        if abs(u) < 1:
            t = bottom_top(L, cx) - h * L['depth'] ** 0.4 * (1 - u * u) ** 0.9 \
                - 0.6 * (vnoise(x, cx, 1.6, 23) - 0.5)
            best = t if best is None else min(best, t)
    return best


# ---- the plankton

_MOTES = {}


def motes(L):
    """The glittering motes: places in and near the cone, at least 4 px apart, each with its own phase."""
    if id(L) in _MOTES:
        return _MOTES[id(L)]
    rnd = random.Random(7 if L is ART else 8)
    out = []
    tries = 0
    while len(out) < L['motes'] and tries < 5000:
        tries += 1
        ax, ay = apex(L, 0)
        d = rnd.uniform(6, (L['bottom'] - L['surface'] + 1))
        a = rnd.uniform(-L['half'] * 0.95, L['half'] * 0.95)
        x, y = ax + d * math.sin(a), ay + d * math.cos(a) * L['depth'] ** 0.5
        x, y = int(x), int(y)
        if y < L['surface'] + 2 or y >= bottom_top(L, x) - 2:
            continue
        if any(abs(x - u) + abs(y - v) < 4 for u, v, _, _ in out):
            continue
        out.append((x, y, rnd.random(), 0.6 + 0.4 * rnd.random()))
    _MOTES[id(L)] = out
    return out


def mote_light(L, P):
    """{(x, y): strength} of the glints at pose P: each mote comes up and dims once a loop over a quarter of it,
    drifting one pixel down half-way through."""
    out = {}
    t = P / POSES
    for x, y, ph, s in motes(L):
        u = (t - ph) % 1.0
        width = 0.28
        if u >= width:
            continue
        b = bump(u, width) * s
        q = (x, y + (1 if u > width / 2 else 0))
        out[q] = out.get(q, 0) + b
    return out


# ---- the mantas

# Seen from above and a little in front, swimming up and a little to the right. On the back: B the back, M its
# middle, L the lit leading edge, D the shaded trailing edge, S a pale shoulder patch, C a cephalic lobe, T the
# tail. On the underside: P white, Q its shade, E the dark wing margin, K a dark mark. Lower case: half covered.
POSES_NEAR = {
    'glide': ["........c.c.......",
              ".......lLlLl......",
              ".....lSSMMMSSl....",
              "...lBSBBMMMBSSB...",
              "..LBBBBBMMMBBBBBl.",
              ".lDddddbBBB.dddDB.",
              ".d.....bBBB......d",
              ".......dDDd.......",
              "........t.........",
              "........t.........",
              ".........t........",
              ".........t........"],
    'stroke': ["........c.c......",
               ".......lLLL......",
               ".....lSBMMBSl....",
               "....lSBBMMBSSl...",
               "...BBBBBMMBBBBl..",
               "..BBDddBBBbddBBl.",
               ".ld....BBB....dB.",
               ".d.....dDd.....d.",
               "........t........",
               "........t........",
               ".........t.......",
               ".........t......."],
    'bank': ["........c.c.......",
             "........LLL.......",
             ".....lSSBMMS......",
             "....BSSBBMBBB.....",
             "..lBBBBBMMBBBB....",
             ".lBddddbBBbddB....",
             ".d.....bBB....d...",
             ".......dDD........",
             "........t.........",
             "........t.........",
             ".........t........",
             ".........t........"],
    'turn': [".......c.c........",
             ".......qQQq.......",
             "......PPPPPPq.....",
             ".....PPPPPPPPPq...",
             "....qPPPPPPPKPPq..",
             "....EeepPPpeeeeEe.",
             "........PKp.....e.",
             "........EEe.......",
             ".........t........",
             ".........t........",
             "..........t.......",
             "..........t......."],
    'belly': ["........c.c.......",
              ".......qQqQq......",
              ".....qPPPPPPPq....",
              "....PPPPPPPPPPP...",
              "...QPPPPPPPPKPPQq.",
              "..EEeeepPPP.eeeEE.",
              ".e.....pPKP......e",
              ".......eEEe.......",
              "........t.........",
              "........t.........",
              ".........t........",
              ".........t........"],
}
# the far manta, smaller
POSES_FAR = {
    'glide': [".....LmL....",
              "...SSMMBSl..",
              ".lBBBMMBBBB.",
              ".dd..BB..ddl",
              ".....BB.....",
              ".....t......",
              "......t....."],
    'stroke': ["....lMM....",
               "...sBMMSl..",
               "..BBBMBBBl.",
               ".BbdbBB.dB.",
               "....bBb...d",
               ".....t.....",
               "......t...."],
    'bank': [".....Lml....",
             "...lSBMSl...",
             "..BBBBMBB...",
             ".dd..BB.dl..",
             ".....Bb.....",
             ".....t......",
             "......t....."],
}
# each pixel class: (ramp, its step in the dark, how many steps the lamp's full light adds)
MCOL = {'B': ('hi_manta_back', 4.0, 2.4), 'M': ('hi_manta_back', 4.8, 2.6), 'L': ('hi_manta_back', 6.4, 2.6),
        'D': ('hi_manta_back', 3.0, 1.6), 'C': ('hi_manta_back', 5.0, 2.4), 'T': ('hi_manta_back', 3.6, 2.0),
        'S': ('hi_manta_belly', 6.2, 2.0),
        'P': ('hi_manta_belly', 6.4, 3.4), 'Q': ('hi_manta_belly', 5.0, 3.0), 'E': ('hi_manta_back', 3.0, 1.6),
        'K': ('hi_manta_belly', 2.4, 1.4)}


def mirrored(rows):
    return [r[::-1] for r in rows]


# the near manta's story, pose by pose: (x, y) of its middle in the art version's water, and its pose; '<' mirrored
NEAR = {0: (18, 48, 'glide'), 1: (19, 47, 'glide'), 2: (20, 46, 'stroke'), 3: (21, 45, 'stroke'),
        4: (22, 44, 'glide'), 5: (23, 43, 'glide'), 6: (25, 41, 'glide'), 7: (26, 40, 'stroke'),
        8: (27, 38, 'glide'), 9: (28, 37, 'bank'), 10: (29, 36, 'turn'), 11: (30, 35, 'belly'),
        12: (31, 34, 'belly'), 13: (32, 33, 'belly'), 14: (33, 32, 'turn<'), 15: (34, 31, 'bank<'),
        16: (35, 31, 'glide'), 17: (37, 31, 'stroke'), 18: (40, 31, 'glide'), 19: (43, 32, 'bank<'),
        20: (47, 33, 'bank<'), 21: (51, 35, 'bank<'), 22: (56, 37, 'bank<'), 23: (61, 39, 'bank<'),
        24: (68, 42, 'bank<'), 28: (-3, 60, 'glide'), 29: (3, 56, 'stroke'), 30: (9, 53, 'glide'),
        31: (14, 50, 'glide')}
# the far manta crosses the beam the other way, lower down
FAR = {P: (int(round(68 - (P - 10) * 3.9)), int(round(47 - (P - 10) * 0.3)),
           'bank' if P % 6 in (0, 1) else 'stroke' if P % 6 == 3 else 'glide')
       for P in range(10, 32)}
# how far the underside has turned up into the light
BELLY_LIT = {'turn': 0.55, 'belly': 1.0}


def lay_manta(f, L, P, x, y, rows, lit, haze=0.0, water=None):
    """Lay a manta sprite with its middle at (x, y), each pixel lit by the lamp's light there. lit: how far the
    underside has turned up into the light (0..1); haze: how far the water hides it."""
    h, w = len(rows), len(rows[0])
    x0, y0 = x - w // 2, y - h // 2
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch.upper() not in MCOL or ch == '.':
                continue
            q = (x0 + i, y0 + j)
            if not (0 <= q[0] < N and L['surface'] < q[1] < N):
                continue
            ramp, base, gain = MCOL[ch.upper()]
            lt = light(L, q[0], q[1], P)
            g = gain * (lit if ch.upper() in 'PQ' else 1.0)
            c = shade(ramp, base + g * lt)
            if haze:
                c = mix(c, water(q), haze)
            f[q] = mix(f[q], c, 0.5) if ch.islower() else c


def place(L, x, y):
    """An art-version water place, mapped into this version's water."""
    if L is ART:
        return x, y
    return x, int(round(L['surface'] + 2 + (y - ART['surface'] - 1) * 0.64))


def near_manta(f, L, P):
    if P not in NEAR:
        return
    x, y, name = NEAR[P]
    flip = name.endswith('<')
    name = name.rstrip('<')
    rows = POSES_NEAR[name]
    rows = mirrored(rows) if flip else rows
    lit = BELLY_LIT.get(name, 0.3)
    if name == 'belly' and P == 11:
        lit = 0.8                                                     # the belly turns up into the light gently
    x, y = place(L, x, y)
    lay_manta(f, L, P, x, y, rows, lit)


def far_manta(f, L, P, water):
    if P not in FAR:
        return
    x, y, name = FAR[P]
    rows = mirrored(POSES_FAR[name])
    x, y = place(L, x, y)
    lay_manta(f, L, P, x, y, rows, 0.3, haze=0.45, water=water)


# ---- composing

_STILL = {}


def sky_colour(L, x, y):
    c = pk.stops_colour(L['sky'], y)
    H = L['horizon']
    town = math.exp(-((x + 0.5 - 6) / 14.0) ** 2) * math.exp(-max(0, H - 1 - y) / 3.0)
    return mix(c, '#5A3C6E', 0.45 * town)                              # the coast's warm haze, low on the left


def backdrop(L):
    """The sky, the stars and the coast: what never changes."""
    if id(L) in _STILL:
        return _STILL[id(L)]
    H = L['horizon']
    f = {(x, y): sky_colour(L, x, y) for y in range(H) for x in range(N)}
    for i, (x, y) in enumerate(L['stars']):
        b = 0.35 + 0.5 * noise(i, 3, 31)
        f[(x, y)] = mix(f[(x, y)], '#E8E6FF', b)
    for x in range(N):
        top = interp(L['coast'], x + 0.5)
        if top is None:
            continue
        top += 0.4 * (vnoise(x, 0, 2.5, 33) - 0.5)
        for y in range(int(math.ceil(top - 0.5)), H):
            f[(x, y)] = mix('#0A0C2E', '#141640', 0.4 * vnoise(x, y, 2.0, 34))
    for x, y in L['lights']:
        f[(x, y)] = '#FFC870' if (x + y) % 3 else '#FFE0A0'
    _STILL[id(L)] = f
    return f


def frame(k, art):
    L = ART if art else FACE
    P = pose(k)
    S = L['surface']
    f = dict(backdrop(L))
    sea_band(f, L, P)
    glints = mote_light(L, P)
    lx = lamp_x(L)
    for y in range(S, N):
        for x in range(N):
            lt = light(L, x, y, P)
            bt = bottom_top(L, x)
            rt = rock_top(L, x)
            if rt is not None and rt <= y < bt + 1.5:               # a boulder half sunk in the sand
                top = y < rt + 1
                s = 0.6 + 3.2 * lt + (1.2 if top else 0) * (0.3 + lt) - 0.15 * (y - rt)
                f[(x, y)] = shade('hi_manta_rock', s)
                continue
            if y >= bt:                                               # the sandy bottom
                s = 0.3 + 9.0 * lt ** 1.3 - 0.4 * (y - bt) / 4 + 0.7 * (vnoise(x, y, 2.0, 25) - 0.5)
                f[(x, y)] = shade('hi_manta_sand', round(s * 2) / 2)
                continue
            s = sea_base(L, y) + 6.4 * lt
            s += 0.35 * lt * (vnoise(x, y, 1.3, 27) - 0.5)            # faint still motes all through the beam
            c = shade('hi_manta_sea', round(s * 3) / 3)
            if y == S:                                                # the surface seen from below: a pale line
                near = math.exp(-abs(x + 0.5 - lx) / 6.0)
                c = mix(c, '#9CC4D4', 0.3 + 0.55 * near)
            g = glints.get((x, y), 0)
            if g > 0.03:
                c = mix(c, GLINT, min(1.0, g * (0.55 + 0.5 * min(1.0, lt))))
            f[(x, y)] = c
    x0 = L['boat']                                                    # the keel, dark under the surface
    for j, (a, b, s) in enumerate(((7, 14, 0.3), (9, 12, 0.18))):
        for i in range(a, b + 1):
            q = (x0 + i, S + 1 + j)
            f[q] = mix(f[q], '#080C2A', s)
    water = dict(f)
    far_manta(f, L, P, lambda q: water[q])
    near_manta(f, L, P)
    boat(f, L, P)
    air_beam(f, L, P)
    return {p: c for p, c in f.items() if 0 <= p[0] < N and 0 <= p[1] < N}


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'night_sea')


KEYS = [0, 9, 15, 18, 22, 28, 34, 43]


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


def poses_sheet(scale=2, name='poses.png'):
    """Every manta pose, near and far, each beside its mirror, on lit water at 2x (and 8x)."""
    items = [(POSES_NEAR, n) for n in POSES_NEAR] + [(POSES_FAR, n) for n in POSES_FAR]
    cell = 22
    im = Image.new('RGB', (len(items) * 2 * cell, cell), (0, 0, 0))
    for i, (book, n) in enumerate(items):
        for m in range(2):
            rows = book[n] if m == 0 else mirrored(book[n])
            f = {(x, y): shade('hi_manta_sea', 5.2) for y in range(cell) for x in range(cell)}
            lit = BELLY_LIT.get(n, 0.3)
            h, w = len(rows), len(rows[0])
            for j, row in enumerate(rows):
                for ii, ch in enumerate(row):
                    if ch.upper() in MCOL and ch != '.':
                        ramp, base, gain = MCOL[ch.upper()]
                        g = gain * (lit if ch.upper() in 'PQ' else 1.0)
                        q = (cell // 2 - w // 2 + ii, cell // 2 - h // 2 + j)
                        c = shade(ramp, base + g * 0.45)
                        f[q] = mix(f[q], c, 0.5) if ch.islower() else c
            for (x, y), c in f.items():
                im.putpixel(((2 * i + m) * cell + x, y), tuple(int(v) for v in pk.rgb(c)))
    folder = os.path.join(pk.DESIGNS, SLUG)
    os.makedirs(folder, exist_ok=True)
    im.resize((im.width * scale, im.height * scale), Image.NEAREST).save(os.path.join(folder, name))
    im.resize((im.width * 8, im.height * 8), Image.NEAREST).save(os.path.join(folder, 'poses-8x.png'))


KEEP = [pk.stops_colour(SKY_FACE, y) for y in range(30)] + [TEXT[0], TEXT[1]]

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'quick':
        os.makedirs(os.path.join(pk.DESIGNS, SLUG), exist_ok=True)
        ks = [int(a) for a in sys.argv[2:]] or KEYS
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
        poses_sheet()
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, text=TEXT, skies={'indigo night': SKY_FACE[:3]},
                                 background={'gradient': [SKY_FACE[0][1], '#164874']}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    poses_sheet()
    pk.finish(problems, code)
