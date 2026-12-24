"""asteroid-miners: Asteroid Miners, a spare design of Film III: Out There (undated).

The picture. A huge craggy rock hangs in space before a soft nebula of teal, rose and amber. An unseen
sun lights its left side hard; the right falls away into deep violet. Veins of amethyst and gold
crystal glow in its cracks. A small patched tug of our own, worn teal with a rust-orange stripe, a big
warm window, a crane arm and two stubby engines, floats beside it on two slack lines. Two miners in
round helmets with gold visors work on top: one in yellow with a drill, one in white with red patches
and a net.

Face and art. Both hold the same scene. On the face the rock sits 17 rows lower, so that the sky
behind the clock is empty and dark, and the tug floats at the right, below the date.

The loop, 48 frames at 200 ms. Quiet. The yellow miner drills; soft gold sparks curl away and a glow
runs down a crack through the rock. A great amethyst comes free and drifts up, bigger than its finder.
The white miner leaps after it with the net, catches it and is carried off by it, legs kicking. The
yellow one takes the safety line and hauls both in, hand over hand. The tug's window brightens, the
crane reaches out and takes the crystal in, and the two bump fists. The crack dims to a dark vein.

How it is kept calm. Every figure holds each pose for two frames and moves in whole pixels. The drill's
light is one swell. No spark lights a pixel that another has lit. The veins breathe once a loop.
"""
import functools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outthere_kit as ok  # noqa: E402
from outthere_kit import N, ease, glaze, held, mix, noise, ot, shine, swell  # noqa: E402

SLUG = 'asteroid-miners'
FRAMES, SPEED = 48, 200
META = {"title": "Asteroid Miners", "category": "creative",
        "description": "Two astronauts drill a great amethyst out of an asteroid, net it before it floats away, "
                       "and load it into their little patched tug. #space #astronaut #pixelart"}

ok.register_ramps({name: ok.make_ramp(keys) for name, keys in {
    'ot_miner_rock':  ['#0A0722', '#1A1140', '#2E1E50', '#4E305C', '#84506A', '#CC8872', '#FFD8A4'],
    'ot_miner_gem':   ['#1C0C4C', '#4A1EA0', '#8C3CEC', '#C884FF', '#FBE8FF'],
    'ot_miner_gold':  ['#3A1430', '#8C4420', '#E09028', '#FFD058', '#FFF8CC'],
    'ot_miner_hull':  ['#0C2438', '#17506A', '#2E8C94', '#6CC8BC', '#D4F6E0'],
}.items()})


# The 236 colours the picture was first fitted to, three numbers each: red, green and blue, two digits each and two more for the part below one, which settles near ties. Held here, so that a change in one place cannot shift a shade anywhere else.
HELD = np.array([int(v, 16) for v in '0881 0999 26A8 0CC2 11E8 361A 129A 0DAA 3195 12DC 2C48 51C3 156E 4556 5D04 1932 110A 3CEF 19AC 5232 69C1 1B94 307E 5950 1CC7 2066 391E 1D08 14D1 43F1 1FEC 18F9 2FA7 21CF 6AB9 7CAF 2366 5229 7405 242E 188F 48A2 2454 1516 4D12 2624 313F 68F8 2A57 1B66 4DC6 2B63 1D1B 3C31 2B70 5E7E 6FBD 2CDF 3E62 5AAF 2D4D 1922 59D4 2E37 743F 834C 2EE1 2D8D 4132 3145 507D 8335 3243 345D 775C 3260 20AF 515D 3262 1E88 5D14 332A 233B 303C 36C8 241D 4810 36CF 1D2B 6778 38C2 96AC 9AB4 38D5 6EDC 8E40 3ACB 8324 8C36 3B17 26F5 39AC 3B1E 23E8 5E82 3B78 2581 5582 3C64 35AC 6107 3C9B 1897 3089 3D40 241A 4F6C 3E5B 3958 48C7 3EF9 20A0 734F 4121 2670 6432 4309 A1EF A169 434C 8E4F A32B 4374 69F6 990B 446F 2D4C 446A 448C 2AB4 5837 45AD 28DA 6E2F 4680 2D80 2E80 4851 22DC 827B 4944 1DE2 9B31 4A4A 3EDE 676D 4ABE 4C0B 5B88 4AE5 312D 3791 4B51 AAB1 A732 4BE4 5087 707C 4DF6 2ED1 6649 4EAD 30AA 5CA0 4EBC 6B0F 8E63 4F48 3520 4BA6 4F68 2C25 7B58 51C7 338E 5538 5367 3792 405F 53C1 2D7E 87BB 5417 2323 AA0C 5488 808A 9C72 550A B548 AD27 5530 3117 734B 5937 64DA 9DAD 5A04 5859 65A9 5C0B 3CE6 36AA 5DE8 3CDE 4D97 5E45 3A73 6020 5E82 3485 844F 5E8A 591F 80B6 5ECF 31C0 9465 5EE1 75E0 983D 603E BCE6 B458 60B5 289A BA12 6163 649C 892A 62AB 3B10 6C82 6580 8B80 A880 66ED 3B34 77C0 676D 36CC A09E 6A3E 44CD 4CD3 6AC8 3B3A 87A5 6B7D 2D82 C67B 6CA0 45E9 341A 6E3E 438D 6420 700A 6C7A 7923 704B CC0A BE8F 707B 615C 652A 70CE 7880 990D 70F7 4304 6FBF 72A6 30DA CDF5 7301 3CA9 B027 73E5 4351 7BA6 7531 49CF 5862 7714 42D1 86CB 7739 3F97 9D5D 788E 3396 D664 7A9F 4EC0 477D 7AD7 3AC6 20A1 7CC6 4649 929E 7E3B 85E6 A76C 7F86 368B DD71 7FD4 4C87 85E8 7FF6 4EE8 67F3 8116 4DAF 73EC 8262 6EBB 9AC5 83C8 4833 A136 8680 3980 E480 86E2 557A 45B2 87A3 54F8 5BAE 8A04 70B4 5FB4 8AC1 4B69 B637 8C87 88B6 A7E3 8C91 5A87 348E 8E7D 885D 8D83 8FB8 5053 9B71 9009 40A2 EDA7 9014 544E 8CA4 9072 7BCD 76BC 90BE C7C5 CCA6 91B8 56A2 81BA 91D6 D9A6 C9B1 9269 58C5 77BD 92D0 5BD6 6C08 9785 4F7E 23A6 9891 4A81 F080 98BB 92B9 96E4 9C18 6225 5023 9CA8 949F BCA5 9D75 59A4 A30A 9DA9 8794 B356 9E8D 5234 F269 A0FB 601A 9187 A378 64A6 8381 A461 5E0F B8D1 A492 EBA9 D3CC A49D 5977 F470 A651 687B 787B A7D8 B072 CBB6 A84C 443C 288A A87B D082 D87E A880 5DD5 23D5 A8A9 A486 C53D A8C8 6CE1 6E15 AA1E 54CF 5A53 AA87 607C F67D AC55 A5EA 7995 AC59 A0F4 A697 AE5C 562A 48D5 B004 4B8E 894A B1BE 69E5 F8B1 B24B 6D68 90C0 B480 6480 C080 B5C7 577A 3067 B5F6 6EA4 A6DB B70D 7278 85A4 B743 4C32 7A09 B833 FD33 DEE6 B880 3480 4080 B880 D880 E080 B8A1 78F9 5C86 B8A6 A364 CBB9 BA8D 78A3 7A8B BAF7 6EF7 250E BC7F 767C FB69 BE8D 7D88 7064 C0FE 697B 9A55 C292 7E6E FC83 C309 8086 913E C51C 7AA7 1EE7 C7A6 8768 FD71 C879 C472 DC80 C880 3880 3880 C880 9880 6880 CADE 86D5 6765 CBB1 8D4E A031 CBBB C220 BB93 CCA3 900F FE7A CCA5 D129 F3A2 CF99 824C 260E CFB1 91EB 7B75 CFD3 B4D7 A356 D217 9685 9765 D2AF 986D FF70 D322 B9ED E75B D480 7780 6380 D776 CE13 C2FB D9BC 9FA8 8E1C DA80 7C80 5180 DA9E 8BA8 671A DBF4 AB4F FF80 DCA0 E680 F088 DCD1 668E 496A DED3 BA27 C671 DEEA 9018 2A1E DF6E 9C24 74DD E055 8A2B 3C8D E080 3880 3880 E08C A889 8668 E3DA 6BB9 6EA1 E547 BBCC FF55 E60B 6AA7 3011 E6B6 979F 492E E712 E588 F129 E880 8680 2C80 EA98 A0D2 3342 EC79 BB9E 9267 EFBA CFE4 FEAA F05A B238 4173 F1ED CFD3 D93A F3A3 D528 C9A5 F570 74E5 34ED F792 EE5E DF2B F880 DC93 C038 F8FC EA16 FD04 F903 C350 4F4D FA75 A16D 6CFB FC99 CE99 5E0D FCF5 E108 A967 FEED FE6A E741 FF04 FEE8 FEB7 FF12 D5EF 6D6B FF21 B23C 719F FF34 E19E 87EE FF63 803D 3ACC FF6D E8B1 C09B FF76 B47D 5C8D FF79 E996 A101 FF80 C061 6087 FF80 C6B5 2CB0 FF80 F37A 9CCB FF80 FF80 B420'.split()]).reshape(-1, 3)


@functools.lru_cache(maxsize=None)
def hold(colour):
    """The nearest of the held colours."""
    near = ((np.array(ok.rgb(colour)) - HELD // 256 - (HELD % 256 - 127.5) / 256) ** 2).sum(-1).argmin()
    return ok.hexc(HELD[near] // 256)


def smooth(x, y, seed):
    """Soft noise, 0 to 1, whose lumps are one unit wide."""
    i, j = math.floor(x), math.floor(y)
    a, b = ease(x - i), ease(y - j)
    return ((noise(i, j, seed) * (1 - a) + noise(i + 1, j, seed) * a) * (1 - b)
            + (noise(i, j + 1, seed) * (1 - a) + noise(i + 1, j + 1, seed) * a) * b)


# ---- where things are. The rock, the crew and their floor are in the art's rows; the face adds DROP.

DROP = {True: 0, False: 17}
TUG = {True: (42, 4), False: (42, 29)}          # the tug's top left corner
OUTLINE = [(-1, 46), (-1, 22), (1, 20), (1.4, 16), (3, 13), (4.6, 14), (5.4, 18), (7, 19), (8, 23), (7.6, 26), (9.6, 29), (10.6, 34), (19, 34), (22, 35), (27, 35), (28, 34),
           (36, 34), (37, 33.4), (41, 34), (43, 36), (47, 37), (50, 41), (54, 44), (55, 50), (52, 55), (47, 57), (44, 61), (37, 62), (31, 64), (22, 62), (14, 63),
           (8, 59), (5, 54), (1, 51)]

# the crack the drill opens, from the floor down through the rock
CRACK = [(26, 34), (26, 37), (29, 40), (28, 44), (32, 47), (36, 49), (37, 53), (41, 55), (42, 59)]
# the veins that always glow: (ramp, points, the frame the breath starts at)
VEINS = [('ot_miner_gem', [(8, 33), (11, 38), (10, 42), (14, 46), (13, 51), (17, 56)], 6),
         ('ot_miner_gem', [(49, 48), (46, 47), (44, 44), (40, 45), (37, 42)], 30),
         ('ot_miner_gold', [(28, 61), (26, 56), (22, 54), (22, 50), (19, 47)], 18)]
# the crag's cut faces, over the chipped ones: corners and step
FACES = [([(-1, 22), (1, 20), (3, 24), (2, 30), (-1, 34)], 7.4),
         ([(1, 20), (1.4, 16), (3, 13), (4, 18), (5.4, 25), (3, 24)], 9.2),
         ([(3, 13), (4.6, 14), (5.4, 18), (7, 19), (8, 23), (7.6, 26), (5.4, 25), (4, 18)], 3.6),
         ([(5.4, 25), (7.6, 26), (9.6, 29), (11, 35), (8, 36), (5, 31)], 4.6),
         ([(-1, 34), (2, 30), (3, 24), (5.4, 25), (5, 31), (8, 36), (4, 41), (1, 38)], 8.2),
         ([(4, 41), (8, 36), (11, 35), (13, 40), (9, 46), (6, 47)], 6.2),
         ([(1, 38), (4, 41), (6, 47), (2, 49), (-1, 46)], 7.2),
         ([(2, 49), (6, 47), (9, 46), (11, 52), (7, 57), (1, 51)], 5.4),
         ([(11, 35), (19, 34), (17, 38), (13, 40)], 7.4),
         ([(9, 46), (13, 40), (16, 44), (15, 51), (11, 52)], 7.0),
         ([(5, 54), (11, 52), (15, 51), (18, 56), (14, 63), (8, 60)], 4.2),
         ([(13, 40), (17, 38), (22, 43), (20, 49), (16, 44)], 4.6),
         ([(17, 38), (19, 34), (26, 35), (25, 40), (22, 43)], 5.8),
         ([(15, 51), (16, 44), (20, 49), (24, 53), (18, 56)], 5.8),
         ([(20, 49), (22, 43), (25, 40), (29, 44), (27, 50), (24, 53)], 3.6)]
# crystals that stand in the rock: (ramp, foot x, foot y, lean, length, half width, breath's start)
GEMS = [('ot_miner_gem', 9, 32, 12, 6, 1.5, 6), ('ot_miner_gem', 49, 40, 22, 7, 1.6, 30), ('ot_miner_gem', 51, 42, 50, 5, 1.2, 30),
        ('ot_miner_gold', 42, 35, -8, 4, 1.1, 18), ('ot_miner_gold', 4, 24, -30, 5, 1.2, 18),
        ('ot_miner_gem', 14, 48, 30, 5, 1.4, 6), ('ot_miner_gem', 11, 45, -35, 4, 1.1, 6), ('ot_miner_gold', 24, 55, 28, 5, 1.3, 18),
        ('ot_miner_gold', 20, 53, -32, 4, 1.1, 18), ('ot_miner_gem', 43, 45, 20, 4, 1.1, 30)]
CRATERS = [(19, 40, 3.0, 1.7), (22, 45, 1.7, 1.2)]


# ---- the story

def drilling(k):
    return swell(k, 4, 10, 14, 20)


def window_light(k):
    return swell(k, 33, 41, 43, 48)


def breath(k, start):
    return 0.5 - 0.5 * math.cos(2 * math.pi * (k - start) / FRAMES)


FREE, CAUGHT, LANDED, TAKEN = 20, 26, 38, 40      # the crystal's great moments
# the great amethyst: (from frame, x, y, lean). Rows as in OUTLINE for the rise, then each version's own.
RISE = [(14, 26, 39, 8), (16, 26, 36, 8), (18, 26, 32, 8)]
FLIGHT = {
    True:  [(20, 27, 27, 14), (22, 29, 22, 14), (24, 32, 17, 24), (26, 32, 14, 24), (28, 32, 13, 34), (30, 32, 12, 34), (32, 32, 15, 34),
            (34, 33, 18, 34), (36, 34, 21, 34), (38, 36, 23, 34)],
    False: [(20, 27, 44, 14), (22, 29, 41, 14), (24, 35, 37, 24), (26, 34, 36, 34), (28, 35, 35, 48), (30, 36, 35, 48), (32, 35, 36, 48),
            (34, 35, 37, 34), (36, 35, 39, 34), (38, 36, 40, 34)],
}
# then the crane has it, under the tug and up into the hold: places from the tug's corner
HOIST = {True: [(40, -5, 14, 34), (41, -2, 16, 20), (42, 2, 19, 10), (43, 6, 16, 0), (44, 6, 12, 0), (45, 6, 8, 0), (46, None, 0, 0)],
         False: [(40, -6, 12, 34), (41, -3, 15, 20), (42, 2, 19, 10), (43, 6, 16, 0), (44, 6, 12, 0), (45, 6, 8, 0), (46, None, 0, 0)]}


def bob(k):
    """The tug rides its lines, a pixel up and down."""
    return held(k, [(0, 0), (8, 1), (16, 0), (24, 1), (34, 0)])


def gem_at(k, art):
    """Where the great amethyst is: (x, y, lean), or None."""
    if k < RISE[0][0]:
        return None
    if k < FREE:
        x, y, lean = held(k, [(p[0], p[1:]) for p in RISE])
        return x, y + DROP[art], lean
    if k < TAKEN:
        return held(k, [(p[0], p[1:]) for p in FLIGHT[art]])
    x, y, lean = held(k, [(p[0], p[1:]) for p in HOIST[art]])
    return None if x is None else (TUG[art][0] + x, TUG[art][1] + bob(k) + y, lean)


# ---- what stands still: space, the nebula, the rock

NEBULA = [(0.0, '#080926'), (0.12, '#0C1034'), (0.24, '#122A50'), (0.36, '#185068'), (0.45, '#2C7482'), (0.53, '#4C6C8E'), (0.61, '#7C4C86'),
          (0.71, '#B44A7A'), (0.81, '#E2686E'), (0.91, '#FA9E6A'), (1.0, '#FFD694')]


def nebula(x, y, art):
    """How thick the cloud is at a pixel, 0 to 1: a bright heart low at the right, with arms up and to the left."""
    hx, hy = (59, 35) if art else (64, 50)
    wx = x + 7 * (smooth(x / 11, y / 11, 21) - 0.5)
    wy = y + 7 * (smooth(x / 11, y / 11, 22) - 0.5)
    if art:
        heart = math.exp(-(((wx - hx) / 17) ** 2 + ((wy - hy) / 15) ** 2))
    else:                       # a slanting bank, or its heart would look like a round sun
        along, across = (wx - hx) * 0.8 + (wy - hy) * 0.6, (wy - hy) * 0.8 - (wx - hx) * 0.6
        heart = 0.97 * math.exp(-((along / 24) ** 2 + (across / 11) ** 2))
    if art:
        up = 0.74 * math.exp(-(((wx - 60 + 0.1 * wy) / 15) ** 2)) * ease((50 - wy) / 20)
        left = 0.5 * math.exp(-(((wy - 26 + 0.2 * (60 - wx)) / 10) ** 2)) * ease((wx + 14) / 46)
    else:
        up = 0.0
        left = 0.44 * math.exp(-(((wy - 41) / 8) ** 2)) * ease((wx + 12) / 40)
    v = max(heart, 0) + (1 - heart) * max(up, left)
    v *= 0.72 + 0.5 * (0.65 * smooth(x / 8, y / 6.5, 5) + 0.35 * smooth(x / 4, y / 3.4, 6))
    if not art:
        v *= ease((y - 26) / 9)
    return max(0.0, min(1.0, v))


@functools.lru_cache(maxsize=None)
def space(art):
    f = {}
    for y in range(N):
        for x in range(N):
            f[(x, y)] = ok.stops_colour(NEBULA, round(nebula(x, y, art) * 40) / 40)
    tx, ty = TUG[art]
    ok.stars(f, 22 if art else 13, seed=12, apart=6, colours=('#FFF4E4', '#D0DCFF', '#FFDCC0'),
             avoid=lambda x, y: (tx - 8 < x and ty - 3 < y < ty + 22) or nebula(x, y, art) > 0.5 or (8 < x < 44 and TUG[art][1] + 8 < y) or (not art and 8 <= x <= 56 and y < 30))
    return f


@functools.lru_cache(maxsize=None)
def rock_shape():
    return frozenset(inside(OUTLINE))


def inside(pts):
    """The pixels of a polygon, also below the panel."""
    out = []
    for y in range(N + 2):
        for x in range(N):
            hit = False
            for (xa, ya), (xb, yb) in zip(pts, pts[1:] + pts[:1]):
                if (ya > y) != (yb > y) and x < (xb - xa) * (y - ya) / (yb - ya) + xa:
                    hit = not hit
            if hit:
                out.append((x, y))
    return out


@functools.lru_cache(maxsize=None)
def facets():
    """The rock as chipped faces: {(x, y): (normal x, y, z, which face, its step if set)}."""
    seeds = []
    for i in range(400):
        x, y = noise(i, 1, 31) * 60 - 2, 15 + noise(i, 2, 31) * 50
        if all(math.hypot(x - a, (y - b) * 1.25) > 5.4 for a, b, *_ in seeds):
            seeds.append((x, y, noise(i, 3, 31) - 0.5, noise(i, 4, 31) - 0.5))
    out = {}
    for x, y in rock_shape():
        near = sorted((math.hypot((x - a) + 0.5 * (y - b), (y - b) * 1.2 - 0.2 * (x - a)), n) for n, (a, b, _, _) in enumerate(seeds))
        a, b, p, q = seeds[near[0][1]]
        # the whole rock is round: its faces lean with their place on it
        gx, gy = (a - 27) / 29, (b - 47) / 19
        nx, ny = gx * 0.95 + p * 1.25, gy * 0.8 + q * 1.1
        out[(x, y)] = (nx, ny, 0.75, near[0][1], None)
    for n, (pts, step) in enumerate(FACES):
        for q in inside([(max(-1, a), b) for a, b in pts]):
            if q in out:
                out[q] = (-0.8, -0.2, 0.75, 1000 + n, step)
    return out


def on_line(points):
    """The pixels of a polyline in order, each once."""
    out = []
    for (a, b), (c, d) in zip(points, points[1:]):
        for q in ok.line(a, b, c, d):
            if q not in out:
                out.append(q)
    return out


CRACK_PX, VEIN_PX = on_line(CRACK), [on_line(v[1]) for v in VEINS]


@functools.lru_cache(maxsize=None)
def rock_tones(turn):
    """The bare rock's steps on its ramp. turn: how far the sun has moved round it, in degrees."""
    a = math.radians(turn)
    sx, sy, sz = -0.80 * math.cos(a) + 0.42 * math.sin(a), -0.50, 0.42 * math.cos(a) + 0.80 * math.sin(a)
    shape, out = rock_shape(), {}
    cut = facets()
    for (x, y), (nx, ny, nz, face, step) in cut.items():
        size = math.sqrt(nx * nx + ny * ny + nz * nz)
        lit = (nx * sx + ny * sy + nz * sz) / size
        s = 1.6 + 5.6 * ease((lit - 0.05) / 0.95)
        if step is not None:
            s = step + 0.5 * (turn == 6) * (face % 2)
        if step is None and (cut.get((x + 1, y), (0, 0, 0, face))[3] != face or cut.get((x, y + 1), (0, 0, 0, face))[3] != face):
            s -= 1.1                                # a crevice between two faces
        elif cut.get((x - 1, y), (0, 0, 0, face))[3] != face:
            s += 0.7
        if (x, y - 1) not in shape or (x - 1, y) not in shape and y < 48 and x < 20:       # the rim the sun strikes
            s = max(s + 1.6, 9.2 - 0.1 * max(0, x - 12))
            if 4 < x < 11:                          # but not the crag's far slope
                s = 5.0
        elif (x, y - 2) not in shape:
            s += 0.5
        elif (x, y + 1) not in shape or (x, y + 2) not in shape:
            s = 2.6 if x < 30 else 4.4 if (x, y + 1) not in shape else 3.2     # the cloud lights its far edge
        elif (x + 1, y) not in shape and y > 40:
            s = 4.8
        for cx, cy, rx, ry in CRATERS:
            e = math.hypot((x - cx) / rx, (y - cy) / ry)
            if e < 1:
                s = 3.2 if (x - cx) / rx + (y - cy) / ry < 0.25 else 5.4     # its near wall is in shadow
            elif e < 1.55 and (x - cx) / rx + (y - cy) / ry > 0.7:
                s += 1.3
        out[(x, y)] = max(0.8, min(9.4, round(s * 2) / 2))
    return out


def near_line(q, line, reach):
    return min((math.hypot(q[0] - a, q[1] - b) for a, b in line if abs(q[0] - a) <= reach and abs(q[1] - b) <= reach), default=99)


@functools.lru_cache(maxsize=None)
def reach_of():
    """How far each rock pixel is from each vein, and from the crack with the place along it."""
    veins = [{q: near_line(q, px, 5) for q in rock_shape()} for px in VEIN_PX]
    crack = {}
    for q in rock_shape():
        d, i = min((math.hypot(q[0] - a, q[1] - b), i) for i, (a, b) in enumerate(CRACK_PX))
        if d < 6:
            crack[q] = (d, i)
    return [{q: d for q, d in v.items() if d < 5} for v in veins], crack


def crack_glow(k, i):
    """The light in the crack, which runs down it as the drill bites and dims at the end."""
    start = 8 + 9 * i / len(CRACK_PX)
    return swell(k, start, start + 5, 24, 45)


def gem(f, ramp, cx, cy, lean, half, wide, v, where=None, halo=0.0):
    """A cut crystal round (cx, cy): `half` long each way, pointed at its ends, with a lit, a middle and a dark face."""
    def skin(u, w):
        edge = min(wide, (half - abs(u)) * 1.15)
        if abs(w) > edge or abs(u) > half:
            return None
        side = w / max(0.1, edge)
        s = 6.6 if side < -0.28 else 4.6 if side < 0.42 else 3.0
        if abs(u) > half - wide / 1.15:
            s += 1.2 if u > 0 else -0.4
        if wide > 2 and -0.5 < side < -0.2:
            s += 1.8
        return ot(ramp, round(min(10, s + 1.8 * v) * 4) / 4)
    if halo:
        r = half + 4
        for y in range(math.floor(cy - r), math.ceil(cy + r) + 1):
            for x in range(math.floor(cx - r), math.ceil(cx + r) + 1):
                d = math.hypot(x - cx, y - cy)
                if d < r and (where is None or where(x, y)):
                    glaze(f, (x, y), '#8848E0', halo * (1 - d / r) ** 1.1)
    px = ok.turned(cx, cy, 90 - lean, skin, math.ceil(half) + 1)
    ok.lay(f, {q: c for q, c in px.items() if where is None or where(*q)})
    return px


def rock(f, k, art):
    dy = DROP[art]
    turn = held(k, [(0, 0), (12, 3), (24, 6), (36, 3)])
    tones, (veins, crack) = rock_tones(turn), reach_of()
    blow = drilling(k)
    for q, s in tones.items():
        c = ot('ot_miner_rock', s)
        for (ramp, _, start), far in zip(VEINS, veins):
            if q in far:
                d, v = far[q], 0.45 + 0.55 * round(breath(k, start) * 8) / 8
                if d < 0.5:
                    c = ot(ramp, round((4.6 + 4.0 * v) * 2) / 2)
                else:
                    c = mix(c, ot(ramp, 5.0), round(0.62 * v * (1 - d / 5) ** 1.5 * 12) / 12)
        if q in crack:
            d, i = crack[q]
            v = round(crack_glow(k, i) * 8) / 8
            if d < 0.5:
                c = mix(ot('ot_miner_rock', 1.0), ot('ot_miner_gem', 9.4), v)
            elif v:
                c = mix(c, ot('ot_miner_gem', 5.6), round(0.72 * v * (1 - d / 6) ** 1.4 * 12) / 12)
        if blow:
            d = math.hypot(q[0] - 24, q[1] - 33)
            if d < 13:
                c = mix(c, '#FFB850', round(0.5 * blow * (1 - d / 13) ** 1.3 * 12) / 12)
        ok.lay(f, {(q[0], q[1] + dy): c})


def rim_gems(f, k, art):
    for ramp, x, y, lean, long, wide, start in GEMS:
        a = math.radians(lean)
        v = round(breath(k, start) * 8) / 8
        gem(f, ramp, x + math.sin(a) * long * 0.4, y - math.cos(a) * long * 0.4 + DROP[art], lean, long * 0.62, wide, v - 0.2)


# ---- the crew. Sprites face right, 8 wide; the last row is the boots.

HEAD = {
    'level': ['..hhhh..', '.hwwwww.', '.wkgGGGk', '.wkggGGk', '.wkggggk', '..swwww.'],
    'up':    ['..hhhkk.', '.hwkgGGk', '.wwkggGk', '.wwkgggk', '.wwwkkk.', '..swwww.'],
}
BODY = ['ppwwww..', 'ppwRww..', 'ppswws..']
LEGS = {
    'stand':  ['..ww.ww.', '..bb.bbb'],
    'brace':  ['.sw...ww', '.bbb..bb'],
    'bent':   ['.wwwwww.', '.bb..bbb'],
    'kick1':  ['.sww.ww.', 'bsw...wb', 'bb....bb'],
    'kick2':  ['.swwww..', '.sw.ww..', '.bb.bbb.'],
}
SUITS = {
    'yellow': {'h': '#FFF29C', 'w': '#FFC62C', 's': '#C47A1C', 'R': '#F8F0E0', 'p': '#8C5A34', 'b': '#7A3A20', 'k': '#3C1830', 'g': '#E8862C', 'G': '#FFE9A0', 'glove': '#7A3A20'},
    'white':  {'h': '#FFFFFF', 'w': '#E6E4F0', 's': '#9C94BC', 'R': '#E03838', 'p': '#B83440', 'b': '#C83838', 'k': '#3C2050', 'g': '#F0A030', 'G': '#FFE9A0', 'glove': '#E03838'},
}


BONE = 2.95                                      # half an arm, shoulder to elbow and elbow to glove, the same in every pose


def elbow(a, b):
    """The elbow of somebody who faces right: below an arm held forward, above one swung back. The build
    stops when the hand is out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = math.hypot(dx, dy)
    assert far <= 2 * BONE, ('out of reach', a, b, round(far, 1))
    out = math.sqrt(BONE ** 2 - far ** 2 / 4) / far
    return (a[0] + b[0]) / 2 - dy * out, (a[1] + b[1]) / 2 + dx * out


def astronaut(f, suit, x, y, head, legs, lean=0, left=False, arms=(), gleam=0.0):
    """One miner: (x, y) is the left column and the boots' row, lean moves the body over the legs, arms
    are the hands' places from the same corner, and gleam is the crystal's light in the visor."""
    tones = dict(SUITS[suit])
    tones['g'] = mix(tones['g'], '#A050F0', 0.75 * round(gleam * 8) / 8)
    tones['G'] = mix(tones['G'], '#E8C0FF', 0.6 * round(gleam * 8) / 8)
    px, leg = {}, LEGS[legs]
    top = HEAD[head] + BODY
    for j, row in enumerate(top + leg):
        for i, c in enumerate(row):
            if c != '.':
                px[(i + (lean if j < len(top) else 0), j - len(top) - len(leg) + 1)] = tones[c]
    for hx, hy in arms:
        sx, sy = 4 + lean, -len(leg) - 1
        ex, ey = (math.floor(v + 0.5) for v in elbow((sx, sy), (hx, hy)))
        way = ok.line(sx, sy, ex, ey) + ok.line(ex, ey, hx, hy)[1:]
        for n, (a, b) in enumerate(way):
            c = tones['glove'] if n >= len(way) - 1 else tones['h'] if n < 2 else tones['w']
            px[(a, b)] = c
            if n < len(way) - 1:
                px[(a, b + 1)] = tones['s']
            else:               # the glove's thumb, and its under side where no suit is behind it
                px[(a, b - 1)] = c
                px.setdefault((a, b + 1), c)
    ok.lay(f, {(x + (7 - i if left else i), y + j): c for (i, j), c in px.items()})


def drill(f, art):
    """The drill stands in the floor at a slant, a round orange motor on a steel bit."""
    rows = ['.aa.....', 'aOOO....', 'OOOSS...', '.oSSSs..', '..sSsS..', '....sSs.', '.....sS.', '......sS']
    ok.lay(f, ok.sprite(rows, {'a': '#FFB070', 'O': '#EC6A2C', 'o': '#A03C28', 's': '#707898', 'S': '#DCE6F0'}, 18, 27 + DROP[art]))


def thread(f, pts, colour):
    for q in {(math.floor(x + 0.5), math.floor(y + 0.5)) for x, y in ok.curve(pts, 24)}:
        ok.lay(f, {q: colour})


# the white miner: (from frame, x, boots' row). Poses follow below.
WHITE = {
    True:  [(0, 34, 33), (22, 34, 33), (24, 24, 29), (26, 23, 26), (28, 23, 24), (30, 23, 23), (32, 23, 26), (34, 24, 29), (36, 25, 32), (38, 27, 33), (40, 25, 32), (42, 24, 31), (46, 28, 31)],
    False: [(0, 34, 50), (22, 34, 50), (24, 25, 47), (26, 25, 46), (28, 25, 46), (30, 26, 46), (32, 25, 47), (34, 25, 48), (36, 26, 49), (38, 27, 50), (40, 25, 49), (42, 24, 48), (46, 28, 48)],
}


def net(f, hand, top, way=1):
    """A pole from the hand, with a hoop on its top and an empty bag that trails to the side `way`."""
    rows = ['.....cc.', '..nmnc.c', 'nmnmnc.c', '.mnmnc.c', '...mnc.c', '.....cc.']
    if way > 0:
        rows = [row[::-1] for row in rows]
    ok.lay(f, {q: '#C89868' for q in ok.line(*hand, *top)},
           ok.sprite(rows, {'c': '#FFE8C0', 'n': '#A8D0D8', 'm': '#54809C'}, top[0] - (6 if way < 0 else 1), top[1] - 5))


def white(f, k, art):
    x, y = held(k, [(p[0], p[1:]) for p in WHITE[art]])
    near = max(swell(k, 16, 22, 40, 46), 0.35 * swell(k, 8, 14, 47, 48))
    if k < 22:              # waiting, the net over the shoulder
        net(f, (x, y - 4), (x - 1, y - 14), -1)
        astronaut(f, 'white', x, y, 'up' if k >= 18 else 'level', 'stand', left=True, arms=[(7, -4)], gleam=near)
    elif k < 24:            # down, with the net swung back
        net(f, (x + 7, y - 4), (x + 9, y - 6))
        astronaut(f, 'white', x, y, 'up', 'bent', left=True, arms=[(0, -4)], gleam=near)
    elif k < 26:
        net(f, (x + 7, y - 6), (x + 7, y - 12))
        astronaut(f, 'white', x, y, 'up', 'kick1', arms=[(7, -6)], gleam=near)
    elif k < LANDED:
        astronaut(f, 'white', x, y, 'up', 'kick2' if k // 2 % 2 else 'kick1', arms=[(8, -6)], gleam=near)
    elif k < 42:
        if k >= TAKEN:
            net(f, (x + 7, y - 5), (x + 8, y - 12))
        astronaut(f, 'white', x, y, 'up', 'stand', arms=[(7, -5)], gleam=near)
    elif k < 46:            # the fist bump, over the drill
        net(f, (x + 7, y - 4), (x + 8, y - 12))
        astronaut(f, 'white', x, y, 'level', 'stand', 1, left=True, arms=[(0, -4), (10, -6)], gleam=near)
    else:
        net(f, (x, y - 4), (x - 1, y - 14), -1)
        astronaut(f, 'white', x, y, 'level', 'bent', left=True, arms=[(7, -4)], gleam=near)


def yellow(f, k, art):
    x, y = 10, held(k, [(0, 33), (40, 32), (42, 31), (46, 32)]) + DROP[art]      # both hop to reach over the drill
    near = 0.8 * swell(k, 14, 20, 38, 46)
    if k < 22:
        work = 4 <= k < 20
        astronaut(f, 'yellow', x, y, 'level', 'brace' if work else 'stand', 1 if work else 0, arms=[(10 if work else 9, -4)], gleam=near)
    elif k < 28:
        astronaut(f, 'yellow', x, y, 'up', 'stand', arms=[(9, -4)] if k < 26 else [(8, -6)], gleam=near)
    elif k < LANDED:        # hand over hand
        pull = k // 2 % 2
        astronaut(f, 'yellow', x, y, 'up', 'brace', -1, arms=[(8, -6), (6, -5)] if pull else [(8, -6), (5, -5)], gleam=near)
    elif k < 42:
        astronaut(f, 'yellow', x, y, 'up', 'stand', arms=[(7, -5)], gleam=near)
    elif k < 46:
        astronaut(f, 'yellow', x, y, 'level', 'stand', 1, arms=[(10, -6)], gleam=near)
    else:
        astronaut(f, 'yellow', x, y, 'level', 'stand', arms=[(9, -4)], gleam=near)


def safety_line(f, k, art):
    """From the yellow miner's belt to the white one's: slack on the floor, taut in the air."""
    wx, wy = held(k, [(p[0], p[1:]) for p in WHITE[art]])
    yx, yy = 10, 33 + DROP[art]
    if 24 <= k < LANDED:
        sag = 1.5 if k < 28 else 0
        a, b = (yx + 8, yy - 6), (wx + 2, wy - 3)
        if k >= 28:             # its end runs through both hands
            thread(f, [(yx + 5, yy - 5), a], '#FFE0A8')
        thread(f, [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag), b], '#FFE0A8')


# ---- the great amethyst, the crane, the tug

def great_gem(f, k, art):
    at = gem_at(k, art)
    if at is None:
        return
    x, y, lean = at
    rows = {q: None for q in rock_shape()} if k < FREE else {}
    tx, ty = TUG[art]
    belly = ty + bob(k) + 13

    def seen(a, b):
        if k < FREE:
            return (a, b - DROP[art]) not in rows and b <= 34 + DROP[art]
        if k >= 43:
            return b >= belly
        return art or b >= 28 or a < 10 or a > 54
    v = 0.4 + 0.6 * swell(k, 18, 24, 36, 44)
    px = gem(f, 'ot_miner_gem', x, y, lean, 7.2, 3.7, v, seen, 0.5)
    if CAUGHT <= k < TAKEN:         # the net holds its lower half
        a = math.radians(90 - lean)
        for (i, j), _ in sorted(px.items()):
            u = (i - x) * math.cos(a) - (j - y) * math.sin(a)
            if -0.6 <= u < 0.6 and seen(i, j):
                ok.lay(f, {(i, j): '#FFE8C0'})
            elif u < -0.6 and (i + j) % 3 == 0 and seen(i, j):
                ok.lay(f, {(i, j): '#B8D8E0'})


def net_pole(f, k, art):
    if CAUGHT <= k < TAKEN:
        wx, wy = held(k, [(p[0], p[1:]) for p in WHITE[art]])
        gx, gy, _ = gem_at(k, art)
        hand = (wx + 8, wy - 6) if k < LANDED else (wx + 7, wy - 5)
        ok.lay(f, {q: '#C8A078' for q in ok.line(*hand, gx - 3, gy + 3)})


HULL = ['.....hhhhhhh........',
        '....hTTTTTTTt.......',
        '....TkkkkkkTt.oo....',
        '....TkWWWWkTt.oo....',
        '....TkWWWVkTthTt....',
        '.hhhTkWVVVkTtTTtLLok',
        'hTTTTkkkkkkTTPPtEEoO',
        'TTTTTTTTTTTTTPPteeok',
        'OOOOOOOOOOOOOOOok...',
        'TTTqqTTTTTTTTTTtLLok',
        '.tTqqTTTTTtTTTttEEoO',
        '..tttttttttttt.keeok',
        '...dddddddddd.......']


def tug(f, k, art):
    x, y = TUG[art]
    y += bob(k)
    v = round(window_light(k) * 8) / 8
    h = functools.partial(ot, 'ot_miner_hull')
    tones = {'h': h(8.4), 'T': h(5.4), 't': h(3.6), 'd': h(1.8), 'k': '#1C2038', 'W': mix('#FFC060', '#FFF4C8', v), 'V': mix('#E08A3C', '#FFDC88', v),
             'O': '#E46A30', 'o': '#A84428', 'P': '#B8785C', 'q': h(7.0), 'e': '#5C5880', 'E': '#A8A4C4', 'L': '#ECE8F4'}
    ok.lay(f, ok.sprite(HULL, tones, x, y))
    if v:
        for a in range(x - 6, x + 18):
            for b in range(y - 4, y + 13):
                d = math.hypot(a - x - 8, b - y - 4)
                if d < 11 and (art or b >= 28 or a > 54):
                    shine(f, (a, b), '#FFC878', 0.5 * v * (1 - d / 11), 0.3)


def crane(f, k, art):
    """Two links from under the bow: folded, reaching for the crystal, and back with it."""
    x, y = TUG[art]
    y += bob(k)
    sx, sy = x + 1, y + 7
    at = gem_at(k, art)
    rest = (x - 4, y + 11)
    if 34 <= k < TAKEN and at:
        goal = (at[0] + 3, at[1] - 4)
        u = held(k, [(34, 0.35), (36, 0.7), (38, 1.0)])
        hx, hy = rest[0] + (goal[0] - rest[0]) * u, rest[1] + (goal[1] - rest[1]) * u
    elif 43 <= k < 46:
        hx, hy = x, y + 13
    elif TAKEN <= k < 43:
        lean = math.radians(at[2])
        hx, hy = at[0] + math.sin(lean) * 5 - 1, at[1] - math.cos(lean) * 5 + 1
    else:
        hx, hy = rest
    reach = 6.0
    d = max(1.0, min(2 * reach - 0.1, math.hypot(hx - sx, hy - sy)))
    a, bend = math.atan2(hy - sy, hx - sx), math.acos(d / (2 * reach))
    ex, ey = min(((sx + reach * math.cos(a + t), sy + reach * math.sin(a + t)) for t in (bend, -bend)), key=lambda e: e[0] + e[1])
    p = [tuple(math.floor(v + 0.5) for v in q) for q in ((sx, sy), (ex, ey), (hx, hy))]
    for (a0, b0), (a1, b1) in zip(p, p[1:]):
        for i, j in ok.line(a0, b0, a1, b1):
            ok.lay(f, {(i, j): '#FFB45C', (i + 1, j): '#B45830'})
    i, j = p[2]
    ok.lay(f, {(i - 1, j): '#E4ECF4', (i, j): '#E4ECF4', (i + 1, j): '#E4ECF4', (i - 1, j + 1): '#A8B0C8', (i + 1, j + 1): '#A8B0C8'})


def tethers(f, k, art):
    """Two slack lines from the tug's belly to rings in the rock."""
    x, y = TUG[art]
    y += bob(k)
    dy = DROP[art]
    for (a, b), (c, d), (sx, sy) in (((x + 10, y + 13), (46, 37 + dy), (2, 2)), ((x + 15, y + 12), (54, 46 + dy), (3, 2))):
        thread(f, [(a, b), ((a + c) / 2 + sx, (b + d) / 2 + sy), (c, d)], '#F8DCC0')
        ok.lay(f, {(c, d): '#C8C4DC', (c + 1, d): '#8C88A8', (c, d + 1): '#8C88A8', (c + 1, d + 1): '#3C3460'})


# ---- the sparks: (first frame, way out, how high). Each curls up and over on pixels of its own.

SPARKS = [(6, 1.3, 1.6), (8, -0.5, 2.1), (10, 1.9, 1.0), (12, 0.6, 2.0), (14, 2.3, 1.5), (16, -1.0, 1.6), (9, 2.6, 2.1), (13, -1.5, 2.2)]


@functools.lru_cache(maxsize=None)
def spark_map():
    """{frame: [(x, y, strength)]}; no pixel is used twice."""
    used, out = set(), {}
    for start, vx, vy in SPARKS:
        for i in range(7):
            q = (math.floor(24.5 + vx * (i + 1) + 0.5), math.floor(32 - vy * (i + 1) + 0.17 * (i + 1) ** 2 + 0.5))
            if q not in used and q[1] < 34:
                used |= {(q[0] + a, q[1]) for a in (-1, 0, 1)}
                out.setdefault(start + i, []).append((*q, 1 - i / 8))
    return out


def sparks(f, k, art):
    v = drilling(k)
    if v:
        cx, cy = 24.5, 32 + DROP[art]
        for y in range(math.floor(cy) - 9, math.floor(cy) + 4):
            for x in range(14, 36):
                d = math.hypot(x - cx, y - cy)
                if d < 9 and (x, y - DROP[art]) not in rock_shape():
                    shine(f, (x, y), '#FFB048', 0.75 * v * (1 - d / 9) ** 1.4, 0.7)
        ok.soft_disc(f, cx, cy + 0.5, 1.2, '#FFF4C0', v, 1.4)
    for x, y, s in spark_map().get(k, []):
        glaze(f, (x, y + DROP[art]), '#FFE890', s)


def frame(k, art):
    f = dict(space(art))
    if RISE[0][0] <= k < FREE:
        great_gem(f, k, art)
    rock(f, k, art)
    rim_gems(f, k, art)
    tethers(f, k, art)
    if TAKEN <= k:
        great_gem(f, k, art)
    crane(f, k, art)
    tug(f, k, art)
    safety_line(f, k, art)
    drill(f, art)
    if FREE <= k < TAKEN:
        great_gem(f, k, art)
        net_pole(f, k, art)
    if 34 <= k < TAKEN:
        crane(f, k, art)
    white(f, k, art)
    yellow(f, k, art)
    v = swell(k, 41, 43, 44, 47)
    if v:                       # a little warmth where the fists meet
        ok.soft_disc(f, 20.5, 24.5 + DROP[art], 1.5, '#FFE8A8', 0.6 * v, 4.0)
    sparks(f, k, art)
    return {q: hold(c) for q, c in f.items()}


KEYS = (0, 12, 18, 24, 29, 35, 41, 44)

if __name__ == '__main__':
    problems, code = ok.build(SLUG, frame, META, ground='dark', n=FRAMES, speed_ms=SPEED)
    for version in ('face', 'art'):
        ok.key_frames(SLUG, KEYS, version)
        ok.every_frame(SLUG, version)
    ok.panel_view(SLUG, KEYS)
    ok.finish(problems, code)
