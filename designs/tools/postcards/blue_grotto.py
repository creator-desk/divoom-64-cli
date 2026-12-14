"""blue-grotto: Blue Grotto, the first design of Islands (gallery 2027-08-01).

The picture. We are inside a sea cave on Capri, looking back towards its only door: a low notch of daylight at the
waterline. The sun comes in under the water through that notch and lights the sea from below, so the whole floor of
the cave is water that glows: pale turquoise just inside the notch, a fan of light spreading under the surface,
electric sapphire across the middle, deep cobalt nearest us. Everything above it is near-black rock, rough and
knobbly, whose undersides catch a faint blue from the water: strongest low on the walls, fading up into the vault. A
dark boulder in the near right corner has a rim of the same light. Small wooden rowboats glide on the glow as dark
shapes, each with a rower in a white shirt and a dark cap and two visitors, one in coral, one in yellow. A chain is
fixed along the rock over the notch.

The loop, 48 frames at 200 ms (9.6 s), is told in 32 poses on one shared beat: of every three frames two may change and
the third holds (`pose`). Three boats share one circuit (`PATH`, 96 poses round): in through the notch, along the back
of the cave, round at the left, across the near water and out behind the boulder. The circuit's two ends are both out
of sight, so each loop every boat moves a third of the way round and the loop ends where it began. Frame 0: a boat
rows along before the bright notch while another crosses the near water. Then a new boat slides into the notch from
behind the rock, a dark shape against the daylight: its rower lies flat on his back and pulls it in hand over hand
along the chain while his two visitors bend double. It glides out onto the glowing water and takes its colours, he sits
up and takes the oars, and his visitors look round and up in wonder. Meanwhile the near boat rows on and glides out
the other way, behind the boulder.

The oars dip once a stroke of three beats, each boat at its own place in the stroke: at the catch a soft ring of
lighter blue spreads from the blade, at the lift a few drops of silver light rise and fall back. Broad soft waves
of brightness roll over the water towards us, and a net of reflected light drifts over the lower walls.

How it is drawn. The rock is a relief of soft noise (`height`) lit from below (`facet`); the light it catches is one
map (`catch`) times a slow moving net (`net`). The water is one map of glow (`glow`) on one ramp, with still bars of
light that the waves brighten in turn, rings that add to it and the boats' mirrored keels that take from it.

The face. The vault behind the clock and the date stays dark and still; the notch, the water and the boats lie
below row 30, and the moving net of light keeps to the lower walls and the side columns.
"""
import math
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, noise, shade, smoothstep, vnoise  # noqa: E402

SLUG = 'blue-grotto'
POSES = 32
ROUND = 96                                                   # poses for a boat to go once round the circuit
META = {"title": "Blue Grotto", "category": "nature",
        "description": "Little rowboats glide over glowing electric-blue water inside a sea cave on Capri, and a rower "
                       "lies flat to pull his boat in under the low entrance. #capri #seacave #pixelart"}
TEXT = ('#EEF6FF', '#94DCFF')

pk.register_ramps({
    # the cave's rock: near black, catching blue from the water on its undersides
    'is_grotto_rock': pk.make_ramp(['#020309', '#060A1E', '#0C163E', '#162C70', '#2552AC', '#4A8CE0']),
    # the glowing water: deep cobalt, electric sapphire, azure, turquoise, the pale light inside the door
    'is_grotto_water': pk.make_ramp(['#050A34', '#0A1E8C', '#0C3ED4', '#176EFF', '#28A6FF', '#4ADAFF', '#C4FCFF']),
})

CEILING = [(0, '#04060F'), (14, '#060A1C'), (27, '#0A1232')]


def pose(k):
    """Frame k's pose: each beat of three frames has two, the second held twice as long."""
    return k // 3 * 2 + min(k % 3, 1)


def put(f, x, y, c):
    if 0 <= x < N and 0 <= y < N:
        f[(x, y)] = c


# ---- the cave's shape

WL = 36                                                      # the first row of water at the back wall
DOOR = (38, 54)                                              # the notch's first and last column


def shore(x):
    """The first row of water in column x: the back wall at WL, the side walls coming nearer at both edges."""
    s = WL + 10 * smoothstep((17 - x) / 17) ** 0.8 + 5 * smoothstep((x - 55) / 8)
    s += 2.5 * math.exp(-((x - 7) / 3.0) ** 2) - 1.5 * math.exp(-((x - 12) / 2.0) ** 2)   # a spur, and a hollow
    s += 1.8 * (vnoise(x, 3, 2.5, 41) - 0.5) * smoothstep(abs(x - 36) / 4 - 4)
    return int(round(s))


def fore_top(x):
    """The first row of the near rock at the bottom right, which a boat passes behind on its way out."""
    d = 16.0 ** 2 - (x - 67) ** 2
    return 62 - math.sqrt(d) + 1.4 * (vnoise(x, 7, 2.5, 43) - 0.5) if d > 0 else 99


def is_fore(x, y):
    return y >= fore_top(x)


def door_top(x):
    """The first open row of the notch in column x, or None outside it: a low, flat arch with a ragged lip."""
    a, b = DOOR
    if not a <= x <= b:
        return None
    edge = min(x - a, b - x)
    return 30 + (edge < 4) + (edge < 2) + (edge < 1) + (x in (50, 51))


def is_open(x, y):
    t = door_top(x)
    return t is not None and t <= y < WL


OUTSIDE = {30: '#FAFEFF', 31: '#F4FCFF', 32: '#DAF4FF', 33: '#B0EAFF', 34: '#7CDCFC', 35: '#5ACCF8'}


# ---- rock

def cells(seed, size, jitter=0.8):
    pts = []
    for gy in range(-1, N // size + 2):
        for gx in range(-1, N // size + 2):
            pts.append(((gx + 0.5 + jitter * (noise(gx, gy, seed) - 0.5)) * size,
                        (gy + 0.5 + jitter * (noise(gx, gy, seed + 1) - 0.5)) * size, gx, gy))
    return pts


BIG, SMALL = cells(11, 8), cells(13, 5)


def height(x, y, seed=51):
    """The rock's relief: broad bulges, knobs on them and a grain."""
    return (vnoise(x, y * 1.2, 8.0, seed) + 0.6 * vnoise(x * 0.9, y * 1.4, 3.6, seed + 2)
            + 0.12 * vnoise(x, y, 1.6, seed + 4))


def facet(x, y, near=False):
    """(step, lit) of a rock pixel: its own tone, and how squarely it faces down to the water (lit from below)."""
    seed = 61 if near else 51
    h = height(x, y, seed)
    gy = height(x, y + 1, seed) - height(x, y - 1, seed)
    gx = height(x + 1, y, seed) - height(x - 1, y, seed)
    lit = max(0.0, min(1.0, 0.3 - 2.6 * gy + 0.5 * gx)) ** 1.2
    step = 0.9 + 0.8 * (h - 0.9)
    return step, min(1.2, lit)


def rock(art):
    """{(x, y): (step, lit)} for the walls and the vault, and the near rock's {(x, y): (step, lit)}."""
    walls, near = {}, {}
    for y in range(N):
        for x in range(N):
            if is_fore(x, y):
                s, lit = facet(x, y, True)
                down = y - fore_top(x)                          # rows under its top edge, lit by the water behind
                side = next(i for i in range(N) if not is_fore(x - i, y)) - 1   # columns in from its left side
                near[(x, y)] = (s - 0.2, 8.6 * math.exp(-down / 1.0) + 4.4 * math.exp(-side / 1.6)
                                + 3.4 * lit * math.exp(-down / 8.0))
            elif y < shore(x) and not is_open(x, y):
                walls[(x, y)] = facet(x, y)
    return walls, near


def catch(x, y, art):
    """How much light from the water reaches rock at (x, y): strong just above the water, fading up into the vault,
    and brightest round the notch."""
    up = shore(x) - y
    c = 1.15 * math.exp(-max(0, up) / (7.0 if art else 5.5))
    c += 1.0 * math.exp(-((x - 46) ** 2 / 110 + (y - 33) ** 2 / 16))
    if art:                                                   # the glow spread wide over the vault
        c += 0.25 * smoothstep((44 - y) / 36)
        c += 0.55 * math.exp(-((x - 38) / 20) ** 2 - ((y - 16) / 11) ** 2)      # a pool of the water's light on the vault
    else:
        c *= 1 - 0.9 * smoothstep((31 - y) / 6) * smoothstep(min(x - 7, 57 - x) / 5)
    return c


def moves(x, y, art):
    """How much of the moving net of light a rock pixel may show: none beside the clock, faded in over 4 px."""
    if art:
        return 1.0
    d = max(10 - x, x - 54, y - 27, 0)
    return min(1.0, max(0.0, (d - 1) / 4.0))


def net(x, y, t):
    """A slow net of reflected light, 0..1, drifting once a loop."""
    a = math.sin(0.62 * x + 0.30 * y + 2 * math.pi * t)
    b = math.sin(-0.45 * x + 0.55 * y + 2 * math.pi * t + 1.3)
    return ((a + b + 2) / 4) ** 2


# ---- water

def depth(y):
    """How far away a row of water is, for spacing the waves and the bars of light."""
    return 30.0 / max(1.0, y - 29)


def glow(x, y):
    """The water's resting step: pale just inside the notch, a fan of turquoise where the light spreads under the
    water, sapphire over the middle, deep cobalt at the near edge and along the walls."""
    j = y - WL
    g = 4.6
    g += 4.6 * math.exp(-((x - 46) / (5 + 0.5 * j)) ** 2 - (j / 7.5) ** 2)        # just inside the notch
    g += 2.2 * math.exp(-((x - 46 + 0.25 * j) / (4 + 1.1 * j)) ** 2) * math.exp(-j / 16)   # the fan under the water
    g += 0.9 * math.exp(-((x - 28) / 22) ** 2 - ((y - 45) / 9) ** 2)
    g -= 1.9 * smoothstep((y - 49) / 15)
    g -= 1.8 * math.exp(-(y - shore(x)) / 1.8) * (1 - math.exp(-((x - 46) / 9) ** 2))
    g -= 1.4 * smoothstep((abs(x - 34) - 20) / 14) * smoothstep((y - 42) / 14)
    g += 1.1 * (vnoise(x * 0.4, y * 1.4, 5.0, 23) - 0.5)
    return g


def bars(x, y):
    """Still bars of light on the surface: thin and close far off, longer near us."""
    z = depth(y)
    band = math.sin(z * 5.2 + 0.8 * noise(y, 2, 31))
    broken = vnoise(x / (1.5 + 0.12 * (y - WL)), y * 3.1, 1.0, 37)
    return max(0.0, band - 0.5) * 2.4 * smoothstep((broken - 0.42) / 0.2)


def waves(x, y, t):
    """Broad soft waves of brightness rolling towards us, twice a loop: -1..1."""
    return math.sin(2 * math.pi * (2 * t) - depth(y) * 2.4 - 0.25 * math.sin(x / 6.0 + y / 5.0))


# ---- the boats

HULL = '#0A0C22'
COL = {'H': HULL, 'h': '#1A2654', 'l': '#183070', 'c': '#10163A', 'k': '#231420', 's': '#EAB49A', 'S': '#B88070',
       'w': '#E8F2FF', 'W': '#A2B6E6', 'd': '#1E284E', 'r': '#E05A78', 'R': '#9C3456', 'y': '#F2C64A', 'Y': '#B08428'}
# against the daylight in the notch everything is a dark shape: the shirt a little lighter, so the body shows
SIL = {'H': HULL, 'h': HULL, 'l': '#101838', 'c': '#080A1C', 'k': '#0C0A18', 's': '#3A3254', 'S': '#3A3254',
       'w': '#5C6EAA', 'W': '#465890', 'd': '#10142E', 'r': '#3A2250', 'R': '#24183C', 'y': '#46405C', 'Y': '#2C2A44'}
OAR_ON_HULL, OAR_ON_WATER = '#8C9ACC', '#0C1440'
DROP = ['#EEFAFF', '#B8E8FF', '#7CC8FF']
RING = 2.8                                                   # ramp steps a ring of ripple adds at its brightest

HULL_ROWS = ["HHHHHHHHHHHHHH",
             ".HhhhhhhhhhhH.",
             "..HlllllllllH."]

# The figures, heading left: the rower sits at columns 3-5 facing the stern, the visitors at 7-8 and 10-11.
FIG = {
    'row':    ["...ccc........",
               "...ks...kk.kk.",
               "...wW...sk.sk.",
               "...Ww...rr.yy."],
    'look':   ["...ccc........",
               "...ks...kk.kk.",
               "...wW...ss.ks.",
               "...Ww...rr.yy."],
    'wonder': ["...ccc.s......",
               "...ks..rkk.kk.",
               "...wW..rss.ss.",
               "...Ww...rr.yy."],
    'turn':   ["...ccc........",
               "...ks...kk.kk.",
               "...wW...ks.ss.",
               "...Ww...rr.yy."],
    'rise':   ["..............",
               "...cc.........",
               "..cks...kk.kk.",
               "...wWw..rr.yy."],
    # lying flat, pulling on the chain overhead, one hand and then the other; the visitors bent double
    'lie1':   ["....s.........",
               "....w.s.......",
               "....w.w...k.k.",
               ".cswwwWd.rRyY."],
    'lie2':   ["......s.......",
               "....s.w.......",
               "....w.w...k.k.",
               ".cswwwWd.rRyY."],
}
# hands on the oar handle at each place in the stroke (column, row), and where the blade is (column, rows below the keel)
STROKE = [((6, 3), (0, 2)), ((4, 3), (8, 2)), ((5, 2), (3, 1))]

# The circuit: (pose, centre column, keel row, heading -1 left / 1 right), 96 poses round. 0-32 in through the notch
# to the front of it, 32-64 along the back and round at the left, 64-96 across the near water and out behind the
# near rock. Out of sight at both ends, so the boat that leaves and the one that comes in need not meet.
PATH = [(0, 65, 36, -1), (2, 63, 36, -1), (16, 47, 36, -1), (18, 45, 37, -1), (20, 43, 38, -1), (22, 42, 38.6, -1),
        (32, 34, 40, -1), (44, 21, 41.5, -1), (49, 15, 43, -1), (50, 14, 44, 1), (56, 17, 47, 1), (64, 28, 50, 1),
        (96, 70, 51, 1)]
PULL = (2, 16)                                               # hand over hand along the chain: the boat moves on the pulls


def place(P):
    P %= ROUND
    if PULL[0] <= P < PULL[1]:                                # a pull on each beat's first pose, a glide on its second
        P = PULL[0] + (P - PULL[0]) // 2 * 2 + 1.4 * ((P - PULL[0]) % 2)
    for (p0, x0, y0, h0), (p1, x1, y1, h1) in zip(PATH, PATH[1:]):
        if p0 <= P <= p1:
            u = (P - p0) / (p1 - p0)
            return x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, h0 if P < p1 else h1
    return PATH[-1][1:]


def doing(P):
    """What the boat's people are doing at pose P of the circuit."""
    P %= ROUND
    if P < PULL[1]:
        return 'lie2' if (P - PULL[0]) % 4 >= 2 else 'lie1'
    if P < 20:
        return 'lie1'
    if P < 22:
        return 'rise'
    if P < 26:
        return 'wonder'
    if P < 40:
        return ['look', 'wonder', 'turn', 'wonder', 'look', 'turn', 'look'][(P - 26) // 2]
    if 58 <= P < 62 or 80 <= P < 84:
        return 'turn'
    return 'row'


def rowing(P):
    P %= ROUND
    return 24 <= P


def stroke(P):
    """The place in the stroke: 0 the catch, 1 the pull, 2 the lift. Three beats a stroke."""
    return (P // 2) % 3


def boat_at(P):
    """(left column, top row, heading, figure, stroke or None) of a boat at pose P of the circuit."""
    x, foot, head = place(P)
    return int(round(x)) - 7, int(round(foot)) - 6, head, doing(P), stroke(P) if rowing(P) else None


def col(left, i, head):
    return left + (i if head < 0 else 13 - i)


def in_passage(P):
    return P % ROUND < 18


def shown(P, x, y):
    """Is a boat's pixel to be seen? In the notch's passage only through the opening and on the water below it;
    never behind the near rock."""
    if is_fore(x, y):
        return False
    if not in_passage(P):
        return True
    return is_open(x, y) or (y >= shore(x) and DOOR[0] <= x <= DOOR[1])


def blade(P):
    """Where the oar's blade is (column, row) at pose P, if rowing."""
    left, top, head, _, st = boat_at(P)
    if st is None:
        return None
    (bc, br) = STROKE[st][1]
    return col(left, bc, head), top + 6 + br


def backlit(P):
    """How much of a dark shape the boat is against the daylight: whole in the passage, lit as it comes away."""
    P %= ROUND
    return 1.0 if P < 18 else 0.65 if P < 20 else 0.3 if P < 22 else 0.0


def draw_boat(f, P):
    """Paint the boat at pose P of the circuit into f; returns the pixels it covers."""
    left, top, head, what, st = boat_at(P)
    dark = backlit(P)
    hull, mine = set(), set()
    for j, row in enumerate(FIG[what] + HULL_ROWS):
        for i, ch in enumerate(row):
            if ch in COL:
                x, y = col(left, i, head), top + j
                if j >= 4:
                    hull.add((x, y))
                if shown(P, x, y):
                    put(f, x, y, mix(COL[ch], SIL[ch], dark) if dark else COL[ch])
                    if j < 4:
                        mine.add((x, y))
    sx, sy = col(left, 0, head), top + 3
    if what not in ('rise',) and shown(P, sx, sy):
        put(f, sx, sy, HULL)                                  # the bow's stem
    sx = col(left, 13, head)
    if shown(P, sx, sy):
        put(f, sx, sy, HULL)
    if st is not None:                                        # the near oar, from the hands to the blade
        (hc, hr), (bc, br) = STROKE[st]
        hx, hy = col(left, hc, head), top + hr
        bx, by = col(left, bc, head), top + 6 + br
        for (x, y) in pk.line(hx, hy, bx, by) + ([(bx - head, by)] if br >= 2 else []):
            if shown(P, x, y):
                put(f, x, y, OAR_ON_HULL if (x, y) in hull else OAR_ON_WATER)
        if shown(P, hx, hy):
            put(f, hx, hy, COL['s'])
        mine |= set(pk.line(hx, hy, bx, by))
    return mine


def reflect(P, water):
    """{(x, y): steps}: the boat's dark shape mirrored faintly under its keel, as less light in the water."""
    left, top, head, _, _ = boat_at(P)
    out = {}
    for i in range(1, 13):
        for d, a in ((1, 2.4), (2, 1.1)):
            q = (col(left, i, head), top + 6 + d)
            if q in water and shown(P, *q):
                out[q] = a * (0.6 if i in (1, 12) else 1.0)
    return out


def ripples(P, water):
    """{(x, y): extra steps}: soft rings spreading from the catches of the last few strokes of the boat at P."""
    out = {}
    for age in range(0, 13):
        P0 = P - age
        if P0 % 2 or not rowing(P0) or stroke(P0) != 0:
            continue
        b = blade(P0)
        if b is None:
            continue
        bx, by = b[0] + 0.5, b[1] + 0.5
        rx = 1.5 + 0.75 * age
        ry = 0.36 * rx + 0.4
        fade = (1 - age / 13) ** 0.9
        for y in range(int(by - ry - 2), int(by + ry + 3)):
            for x in range(int(bx - rx - 2), int(bx + rx + 3)):
                if (x, y) not in water:
                    continue
                d = math.hypot((x + 0.5 - bx) / rx, (y + 0.5 - by) / ry)
                w = max(0.0, 1 - abs(d - 1) * rx / 2.0) * fade
                if w > 0.05:
                    out[(x, y)] = max(out.get((x, y), 0), w)
    return out


def drops(P, head_of):
    """[(x, y, shade)]: drops of light thrown up by the blade at the lift, falling back to the water."""
    out, seen = [], set()
    for age in range(0, 7):
        P0 = P - age
        if P0 % 2 or not rowing(P0) or stroke(P0) != 2:
            continue
        b = blade(P0)
        head = head_of(P0)
        for i, (vx, vy) in enumerate(((-1.3, -0.9), (-0.6, -1.3), (0.9, -0.8))):
            x = b[0] + 0.5 + vx * head * age
            y = b[1] + 0.5 + vy * age + 0.3 * age * age
            if y > b[1] + 2.0 or age == 0:
                continue
            q = (int(math.floor(x)), int(math.floor(y)))
            if q not in seen:
                seen.add(q)
                out.append((q[0], q[1], min(2, age // 2)))
    return out


# ---- a frame

STILL = {}


def setup(art):
    if art not in STILL:
        R, F = rock(art)
        C = {q: catch(*q, art) for q in R}
        M = {q: moves(*q, art) for q in R}
        water = {(x, y) for x in range(N) for y in range(N) if y >= shore(x) and not is_fore(x, y)}
        G = {q: glow(*q) for q in water}
        B = {q: bars(*q) for q in water}
        STILL[art] = (R, F, C, M, water, G, B)
    return STILL[art]


def q4(s):
    return round(s * 4) / 4


def chain():
    """The chain fixed along the rock just over the notch: dark links catching the daylight from below."""
    out = {}
    for x in range(DOOR[0] - 1, DOOR[1] + 2):
        y = (door_top(min(max(x, DOOR[0]), DOOR[1])) or 32) - 1
        out[(x, y)] = '#4A5A98' if x % 2 else '#222C60'
    return out


CHAIN = chain()


def frame(k, art):
    p = pose(k)
    t = p / POSES
    R, F, C, M, water, G, B = setup(art)
    f = {}
    for (x, y), (step, lit) in R.items():
        c = C[(x, y)]
        s = step + c * (1.2 + 6.5 * lit) * (0.8 + 0.5 * net(x, y, t) * M[(x, y)])
        if not art and y < 30 and 10 <= x <= 54:
            s = min(s, 2.6)
        f[(x, y)] = shade('is_grotto_rock', q4(s))
    for x in range(DOOR[0], DOOR[1] + 1):
        for y in range(door_top(x), WL):
            f[(x, y)] = OUTSIDE[y]
    boats = [(32 * j + p) % ROUND for j in range(3)]
    rings, dark = {}, {}
    for P in boats:
        for q, w in ripples(P, water).items():
            rings[q] = max(rings.get(q, 0), w)
        for q, w in reflect(P, water).items():
            dark[q] = max(dark.get(q, 0), w)
    for (x, y) in water:
        wv = waves(x, y, t)
        s = G[(x, y)] + 0.45 * wv + B[(x, y)] * (0.9 + 0.7 * wv) + RING * rings.get((x, y), 0) - dark.get((x, y), 0)
        f[(x, y)] = shade('is_grotto_water', q4(s))
    f.update(CHAIN)
    for P in sorted(boats, key=lambda P: place(P)[1]):
        mine = draw_boat(f, P)
        for x, y, a in drops(P, lambda P0: place(P0)[2]):
            if (x, y) in f and (x, y) not in mine and shown(P, x, y):
                put(f, x, y, DROP[a])
    for (x, y), (step, lit) in F.items():                     # the near rock, over the boat that goes out behind it
        s = step + lit * (1.0 + 0.6 * net(x, y, t))
        f[(x, y)] = shade('is_grotto_rock', q4(s))
    return f


def paint(v):
    pk.press(v, [frame(k, v.art) for k in range(v.n)], 'grotto')


KEYS = [0, 9, 15, 21, 27, 33, 39, 45]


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


KEEP = [pk.stops_colour(CEILING, y) for y in range(28)]

if __name__ == '__main__':
    _, problems, code = pk.build(SLUG, paint, META, text=TEXT, skies={'grotto vault': CEILING},
                                 background={'gradient': [CEILING[0][1], '#0A1E8C']}, keep=KEEP)
    pk.review(SLUG, KEYS[::2])
    moments()
    pk.finish(problems, code)
