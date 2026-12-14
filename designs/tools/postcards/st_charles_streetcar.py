"""st-charles-streetcar: Streetcar under the Oaks, a design of the Louisiana series.

The picture. A late afternoon on a grand avenue of our own in New Orleans, seen from the side of it. Two enormous
live oaks stand at the panel's edges, their massive dark trunks flaring at the foot; their great limbs climb into two
leafy crowns that arch toward each other over the avenue, and their low, twisting limbs sprawl out over it from both
sides, so the avenue runs through a tunnel of oaks with the late sky glowing pale gold where the crowns part. Spanish
moss hangs here and there from the limbs, and strings of carnival beads, purple, green and gold, are still caught and
dangling in the branches. Beyond, across the avenue, the far oaks stand in a warm gold haze, and among them the
softened front of a grand old city house shows its white columns. In the middle runs the grassy neutral ground with
its rails, and under the oaks a worn path. A single vintage streetcar in our own colours glides along the rails: a
deep plum body with a cream window band and gold trim, rounded ends, a row of tall windows with a warm glow inside, a
trolley pole up to the wire, a headlamp. Light falls through the oaks in soft shafts and dapples. No names, numbers,
operator's colours, signs or lettering.

Something alive. The streetcar glides across and leaves, the dapples sliding over its roof and windows, its pole's
contact steady on the wire; the beads sway slowly and glint in turn; a grey squirrel runs out along the left oak's low
limb, sits, flicks its tail and runs back; a jogger passes along the path; the dapples drift in the breeze.

The story, once a loop (48 frames at 200 ms), in 32 poses on the shared three-frame beat (`beat`): of every three
frames two may change and the third holds. Frame 0: the avenue quiet, the streetcar's front just out from behind the
left oak, coming right, the squirrel sitting on the low limb. The squirrel runs back to the trunk as the car comes on;
the car glides 4 px a pose and has gone behind the right oak by pose 18; the jogger runs from right to left along the
path; then the avenue lies quiet, the squirrel runs out along the limb again and sits, the beads sway, until the car's
nose comes out again at the join.

How it is drawn. Each version's still picture is painted once: the sky and the haze, the far oaks and the house, the
wire, the ground and the rails (`layers`), and the near oaks over them on a layer of their own (`near_layer`: trunks,
limbs, the crowns, the moss). The car is one sprite in columns (`CAR_PX`), laid at a whole pixel each pose; inside it
a pixel sees only the same band go by, its window posts within 20 L* of the glass beside them, so only its ends change
much and the moving car stays under the 5% flash share. The dapples are a field of large smooth noise fixed to the
ground that drifts a quarter of a pixel a pose, lifting what lies under it toward gold, so they slide over the car as
it passes. The beads are fixed strands that sway a pixel at their foot on the beat, each with one glint a loop. The
squirrel and the jogger are hand-drawn sprites moved on two frames of the beat and held on the third, and the oaks'
trunks are drawn over the car and the jogger, so both come and go behind them.

The face. The clock and the date, in the series' ink navy and deep plum, sit on the still pale gold sky where the
crowns part, framed by the leaves (`GAP`); the far oaks' crowns stay below row 24 there. Between x 10 and 54 nothing
changes above row 28: the wire, the squirrel's limb and everything that moves lie below it. On the art version the
crowns meet in a band of leaves across the top, with more beads hanging from it.

Ramps: the series' la_ ramps (from french_quarter_rain.py) and this design's la_oaks_ ramps.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep  # noqa: E402

SLUG = 'st-charles-streetcar'
FRAMES, SPEED = 48, 200
META = {"title": "Streetcar under the Oaks", "category": "creative",
        "description": "An old streetcar glides along a grassy avenue under a tunnel of huge live oaks, carnival beads "
                       "still caught in the branches and gold light falling through. #neworleans #streetcar #pixelart"}
# the series' ink navy clock and deep plum date, on the sky between the crowns
TEXT = pk.TEXT

# ---- the Louisiana series' light (shared, from french_quarter_rain.py)

pk.register_ramps({
    'la_gold': pk.make_ramp(['#5A2E3A', '#9C5440', '#DC8E48', '#F8C060', '#FFE49A', '#FFF8DC']),
    'la_dusk': pk.make_ramp(['#160F36', '#2E1C5A', '#58307A', '#8E4A88', '#C86C88', '#F09A80', '#FFC88C']),
    'la_carnival_purple': pk.make_ramp(['#1E0C34', '#3C1460', '#62228E', '#8A44B4', '#B880D8', '#E4C4F0']),
    'la_carnival_green': pk.make_ramp(['#082418', '#0E4426', '#1A6A34', '#3A9444', '#7CC064', '#C8E8A0']),
    'la_carnival_gold': pk.make_ramp(['#3C2010', '#7A4818', '#BC7E1E', '#E8B430', '#FFDC6A', '#FFF4C0']),
    'la_iron': pk.make_ramp(['#08080E', '#10141C', '#1A2028', '#283038', '#3E4648', '#5C6260']),
    'la_window': pk.make_ramp(['#4A1E3E', '#93364A', '#D8683E', '#FFA848', '#FFD478', '#FFF4C4']),
    'la_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
})

# ---- this design's

pk.register_ramps({
    # live-oak leaves: the canopy's dark underside to leaves lit gold-green by the sun behind them
    'la_oaks_leaf': pk.make_ramp(['#0A1418', '#12241F', '#1D3626', '#30502C', '#557034', '#94A048', '#DCD07C']),
    # live-oak bark: plum-black in the shade, warm grey-brown where the low sun catches it
    'la_oaks_bark': pk.make_ramp(['#110B15', '#221822', '#3A2A2E', '#58443E', '#84684E', '#BC9C70']),
    # Spanish moss: grey-green, pale silver where it is lit
    'la_oaks_moss': pk.make_ramp(['#28322E', '#4A564E', '#76807A', '#A2AA98', '#CACCB4', '#F0ECD4']),
    # the neutral ground's grass, in the oaks' shade and in the sun
    'la_oaks_grass': pk.make_ramp(['#10201A', '#1A3822', '#2C5229', '#48702F', '#78943A', '#B6BA5A', '#ECE096']),
    # the worn path under the oaks
    'la_oaks_path': pk.make_ramp(['#2A1E28', '#4C3836', '#7A5E48', '#A88660', '#D4B282', '#F4DEAC']),
    # the streetcar in our own colours: a deep plum body, a cream window band, a dark roof
    'la_oaks_plum': pk.make_ramp(['#1A0A1E', '#341230', '#561C46', '#7C2C5C', '#A44E78', '#D48AA0']),
    'la_oaks_cream': pk.make_ramp(['#3A2C40', '#6E5C68', '#A89488', '#D8C4A8', '#F4E4C4', '#FFF8E8']),
    'la_oaks_roof': pk.make_ramp(['#14101C', '#241C2A', '#3A2E38', '#564448', '#7E6658', '#B09478']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += ((arr(c) if isinstance(c, str) else c) - im[y, x]) * min(1.0, a)


def beat(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


BEATS = beat(FRAMES - 1) + 1          # 32 poses a loop


def zone(x, y, art):
    """True where nothing may change on the face: x 10-54 above row 28."""
    return (not art) and 10 <= x <= 54 and y <= 27


# ---- rows

WIRE = 29             # the trolley wire
ROOF = 35             # the car's clerestory, its first row
RAIL = 50             # the rail; the car's wheels sit on the row above
PATH = 58             # the path's middle row, where the jogger runs
FAR = 46              # the far side of the avenue: its kerb


# ---- the far side of the avenue: gold haze, far oaks, the old house

def haze(y):
    """The late sky and the warm haze across the avenue: pale cream-gold overhead, deeper gold toward the far trees,
    a little rosy low down."""
    if y < 24:
        return mix(ramp('la_gold', 8.7), ramp('la_gold', 7.9), y / 24.0)
    t = min(1.0, max(0.0, (y - 24) / 22.0))
    low = mix(ramp('la_gold', 7.2), ramp('la_dusk', 6.3), 0.3)
    return mix(ramp('la_gold', 7.9), low, t)


def hazed(c, y, k=0.55):
    return mix(c, haze(y), k)


def far_side(im, art):
    for y in range(N):
        for x in range(N):
            im[y, x] = arr(haze(y))
    # soft shafts of light falling from the upper left through the haze
    for y in range(N):
        for x in range(N):
            u = x - 0.6 * y
            s = max(0.0, math.cos(2 * math.pi * (u - 2) / 30.0)) ** 8
            put(im, x, y, ramp('la_gold', 9.6), 0.35 * s * smoothstep((y - 22) / 6))
    # the far oaks' crowns across the avenue: soft rounded clumps, olive in the haze, against the sky
    for x in range(N):
        foot = 31.5 + 2.4 * (vnoise(x, 0, 4.5, 3) - 0.5) + 1.0 * math.sin(x / 3.4)
        crown = 25.8 + 2.4 * (vnoise(x, 1, 3.4, 9) - 0.5) - 1.4 * math.cos(x / 5.0) ** 2
        for y in range(max(0, int(crown)), int(foot) + 1):
            clump = vnoise(x * 0.9, y * 1.2, 3.4, 4)
            emb = clump - vnoise(x * 0.9 + 1.4, y * 1.2 + 1.4, 3.4, 4)
            st = 3.4 + 1.0 * clump + 2.4 * emb + 1.2 * smoothstep((y - foot + 3) / 3)
            a = min(1.0, foot - y + 0.5, y + 1 - crown)
            put(im, x, y, hazed(ramp('la_oaks_leaf', st), y, 0.45 + 0.3 * smoothstep((crown + 2.5 - y) / 2.5)), a)
    # the far oaks' trunks, hazy, rising into their canopy
    for cx, w in ((23.5, 2.4), (57.5, 2.8)):
        for y in range(31, 46):
            ww = w + 1.6 * smoothstep((y - 39) / 7)
            for x in range(int(cx - ww - 1), int(cx + ww + 2)):
                d = abs(x + 0.5 - cx) / ww
                if d < 1:
                    st = 2.2 + 1.6 * smoothstep((cx - x - 0.5) / ww + 0.3)
                    a = min(1.0, (1 - d) * 3) * smoothstep((y - 30) / 3)       # rising out of their crowns
                    put(im, x, y, hazed(ramp('la_oaks_bark', st), y, 0.5), a)
    # the old house: a cream front with a deep porch and four tall columns under a plain entablature, a hipped roof
    x0, x1, top = 34, 51, 34
    for y in range(top - 3, FAR):
        for x in range(x0 - 1, x1 + 2):
            if y < top:
                j = top - y                                   # the roof, stepping in
                if x0 + 2 * j - 2 <= x <= x1 - 2 * j + 2:
                    put(im, x, y, hazed(ramp('la_oaks_roof', 2.6 + 0.5 * j), y, 0.42))
                continue
            if y == top:
                c = ramp('la_oaks_cream', 8.0)                # the cornice's lit lip
            elif y == top + 1:
                c = ramp('la_oaks_cream', 5.4)                # the entablature's shade
            elif y >= FAR - 2:
                c = ramp('la_oaks_cream', 7.0 if y == FAR - 2 else 5.0)    # the porch floor and its step
            else:
                if (x - x0) % 5 == 1:
                    c = ramp('la_oaks_cream', 8.6 - 0.1 * (y - top))      # a column
                else:
                    c = ramp('la_oaks_cream', 3.4 + 0.5 * ((x - x0) % 5 == 2))     # the porch's shade
                    if x0 + 8 <= x <= x0 + 9 and y >= top + 4:
                        c = ramp('la_oaks_roof', 2.6)                        # the open door
            put(im, x, y, hazed(c, y, 0.3))
    # a low hedge along the far kerb, broken before the house's steps
    for x in range(N):
        if x0 + 6 <= x <= x0 + 11:
            continue
        h = 2 + int(2.2 * vnoise(x, 1, 2.5, 7))
        for j in range(h):
            y = FAR - 1 - j
            put(im, x, y, hazed(ramp('la_oaks_leaf', 3.0 + 0.8 * j + 0.6 * vnoise(x, y, 2.0, 8)), y, 0.38))
    # the far kerb and the grass of the neutral ground running toward us
    for x in range(N):
        put(im, x, FAR, hazed(ramp('la_oaks_path', 5.4), FAR, 0.3))
        for y in range(FAR + 1, RAIL):
            st = 4.4 + 0.6 * vnoise(x, y * 2, 4.0, 6)
            put(im, x, y, hazed(ramp('la_oaks_grass', st), y, 0.32 - 0.06 * (y - FAR)))


def wire(im, art):
    for x in range(N):
        put(im, x, WIRE, ramp('la_oaks_roof', 1.6), 0.7)


# ---- the ground: the neutral ground's grass, the rails, the path under the oaks

def ground(im, art):
    for y in range(RAIL, N):
        for x in range(N):
            t = (y - RAIL) / (N - RAIL)
            st = 4.8 - 1.6 * t + 0.8 * (vnoise(x * 0.7, y * 2.2, 4.0, 11) - 0.5)
            put(im, x, y, ramp('la_oaks_grass', st))
            if abs(y - PATH) <= 1:
                pst = 4.2 - 0.7 * (y - PATH) + 0.4 * (vnoise(x, y * 3, 5.0, 12) - 0.5)
                a = 1.0 if y == PATH else 0.35 + 0.5 * vnoise(x, y * 5, 6.0, 13)
                put(im, x, y, ramp('la_oaks_path', pst), a)
    for x in range(N):
        put(im, x, RAIL - 1, ramp('la_iron', 3.2), 0.6)              # the far rail, half hidden in the grass
        put(im, x, RAIL, ramp('la_carnival_gold', 6.4), 0.6)         # the near rail's sunlit head
        put(im, x, RAIL + 1, ramp('la_iron', 2.0), 0.7)              # its web in shadow


# ---- the near oaks: trunks, limbs, the canopy, moss

def bez(pts, t):
    (ax, ay), (bx, by), (cx, cy) = pts
    return ((1 - t) ** 2 * ax + 2 * (1 - t) * t * bx + t * t * cx,
            (1 - t) ** 2 * ay + 2 * (1 - t) * t * by + t * t * cy)


def limb_width(w0, w1, t, seed):
    return (w0 + (w1 - w0) * t) * (1 + 0.16 * math.sin(t * 9 + seed))


def limb(im, pts, w0, w1, seed, mask=None):
    """A twisting limb along a quadratic curve through pts (start, control, end), w0 wide at the start tapering to
    w1: dark bark, its upper side catching the gold light, its underside in shade, with ridges along it. mask, if
    given, records the limb's pixels."""
    (ax, ay), _, (cx, cy) = pts
    n = int(5 * math.hypot(cx - ax, cy - ay)) + 8
    for i in range(n + 1):
        t = i / n
        x, y = bez(pts, t)
        x2, y2 = bez(pts, min(1.0, t + 0.01))
        x1, y1 = bez(pts, max(0.0, t - 0.01))
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln                      # the limb's normal
        if ny > 0:
            nx, ny = -nx, -ny                           # pointing up
        w = limb_width(w0, w1, t, seed)
        for s in np.linspace(-w / 2, w / 2, max(2, int(w * 3))):
            px, py = x + nx * s, y + ny * s
            u = s / (w / 2) if w > 0 else 0               # -1 underside .. 1 upper side
            ridge = vnoise(t * 30, u * 2, 1.6, seed)
            st = 0.8 + 1.4 * smoothstep((u + 0.3) / 1.1) + 0.7 * (ridge - 0.5)
            if u > 0.5:
                st += 1.7                                 # the upper side the sun catches
            q = (int(math.floor(px)), int(math.floor(py)))
            put(im, q[0], q[1], ramp('la_oaks_bark', st))
            if mask is not None and 0 <= q[0] < N and 0 <= q[1] < N:
                mask[q[1], q[0]] = True


TRUNKS = {
    # (centre at the foot, half width at the foot, half width up high, lit side: 1 its right, -1 its left, seed)
    'left': (2.5, 6.5, 4.2, 1, 21),
    'right': (61.0, 7.0, 4.4, -1, 22),
}


def trunk(im, cx, hw0, hw1, side, seed):
    """A massive trunk from the canopy to the ground, flaring at its foot: deep furrowed bark in upright ridges, its
    sunlit edge toward the avenue, two low roots spreading on the grass."""
    for y in range(12, N):
        flare = smoothstep((y - 46) / 17.0)
        hw = hw1 + (hw0 - hw1) * flare + 0.5 * math.sin(y / 3.3 + seed)
        c = cx + 1.0 * math.sin(y / 8.0 + seed) - side * 1.6 * smoothstep((30 - y) / 14)
        for x in range(int(c - hw - 2), int(c + hw + 3)):
            d = (x + 0.5 - c) / hw
            if abs(d) > 1:
                continue
            ridge = vnoise(x * 2.2 + 3 * math.sin(y / 5.0), y * 0.25, 1.4, seed)
            lit = smoothstep(side * d * 1.1 + 0.3)
            st = 0.6 + 1.7 * lit + 1.6 * (ridge - 0.5)
            if side * d > 0.7:
                st += 2.0                                # the rim the low sun catches
            put(im, x, y, ramp('la_oaks_bark', st), min(1.0, (1 - abs(d)) * hw * 1.4 + 0.3))
    for k in range(2):
        rx = cx + side * (hw0 + 1.5 + 4 * k)
        for x in range(int(rx - 3), int(rx + 4)):
            h = 1.8 - 0.6 * k - 0.4 * abs(x - rx)
            for j in range(int(max(0, h)) + 1):
                if h - j > 0.2:
                    put(im, x, N - 1 - j - k, ramp('la_oaks_bark', 1.6 + 1.2 * j + 0.15 * side * (x - rx)))


# the limbs: (start, control, end) in panel pixels, width at start and end, seed. The great limbs climb the sides into
# the crowns (on the art version arching in over the avenue); the low limbs sprawl out over it, the same on both.
LOW = [((4, 42), (12, 32), (22, 35), 3.8, 1.2, 32),      # the left oak's low limb
       ((60, 41), (53, 32), (46, 35), 3.6, 1.2, 34)]     # the right oak's low limb
LIMBS = {
    True: [((4, 31), (8, 12), (25, 3), 4.6, 1.5, 31), ((5, 24), (0, 14), (-3, 6), 3.2, 1.6, 35),
           ((59, 30), (55, 12), (38, 3), 4.8, 1.6, 33), ((59, 22), (63, 12), (67, 6), 3.2, 1.6, 36)] + LOW,
    False: [((4, 31), (7, 12), (18, 2), 4.6, 1.6, 31), ((5, 24), (0, 14), (-3, 6), 3.2, 1.6, 35),
            ((59, 30), (57, 12), (46, 2), 4.8, 1.6, 33), ((59, 22), (63, 12), (67, 6), 3.2, 1.6, 36)] + LOW,
}
SQ_LIMB = LOW[0]      # the squirrel runs along the left oak's low limb


def under_limb(i, t, art):
    """The pixel just under limb i at t along it: where beads and moss hang from."""
    a, c, e, w0, w1, seed = LIMBS[art][i]
    x, y = bez((a, c, e), t)
    return int(round(x)), int(math.floor(y + limb_width(w0, w1, t, seed) / 2)) + 1


def canopy_edge(x, art):
    """The canopy's lower edge at column x: low beside the trunks, highest over the middle of the avenue."""
    u = (x - 32) / 32.0
    base = 22.5 + 10.0 * u ** 4 + (0 if art else 3.5)
    return base + 2.4 * (vnoise(x, 0, 3.0, 41) - 0.5) + 1.2 * math.sin(x / 2.3)


# the opening in the vault where the two oaks' crowns part and the late sky shows: a rounded shape (centre x, centre
# row, half width, half height, power) with a lacy edge. On the face it runs off the top, so the clock and the date
# sit on the sky between the crowns; on the art version the crowns meet in a thin band of leaves across the top.
GAP = {True: (32, 17.5, 21, 14.5, 3.0), False: (32, 17, 23, 15, 3.0)}


def gap(x, y, art):
    cx, cy, rx, ry, pw = GAP[art]
    d = (abs(x + 0.5 - cx) / rx) ** pw + (abs(y + 0.5 - cy) / ry) ** pw
    d = d ** (1 / pw) + 0.26 * (vnoise(x * 1.2, y * 1.2, 2.4, 59) - 0.5) + 0.3 * (vnoise(x, y, 5.0, 60) - 0.5)
    g = smoothstep((1.0 - d) / 0.1)
    if not art and 17 <= x <= 45 and 4 <= y <= 24:
        g = 1.0                                          # nothing but sky behind the clock and the date
    return g


def canopy(im, art, limbs):
    """The vault of leaves: the two crowns in rounded clumps lit along their upper edges, glowing gold-green where
    the sun comes through them toward the opening, the great limbs showing low between the clumps, a ragged edge."""
    open_ = np.array([[gap(x, y, art) for x in range(N)] for y in range(N)])
    near = open_.copy()
    for _ in range(3):
        p = np.pad(near, 1, mode='edge')
        near = np.maximum(near, 0.62 * np.maximum.reduce([p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]]))
    for y in range(N):
        for x in range(N):
            edge = canopy_edge(x, art)
            g = open_[y, x]
            if y > edge + 0.5 or g >= 0.999:
                continue
            clump = vnoise(x * 0.9, y * 1.1, 3.6, 53)
            if limbs[y, x] and y > edge - 7 + 6 * clump:
                continue                                 # the limb shows low in the vault
            emb = clump - vnoise(x * 0.9 + 1.5, y * 1.1 + 1.5, 3.6, 53)
            st = 2.2 + 1.0 * clump + 3.0 * max(0.0, emb) + 1.5 * smoothstep((y - edge + 4) / 4)
            leaf = vnoise(x * 1.1, y * 1.3, 2.6, 58)
            st += near[y, x] * (1.4 + 2.6 * smoothstep((leaf - 0.3) / 0.4))   # leaves lit through toward the sky
            c = ramp('la_oaks_leaf', st)
            put(im, x, y, c, (0.7 if y > edge - 0.5 else 1.0) * (1 - g))


def limb_leaves(im, art):
    """Small clumps of leaves along the low limbs' outer halves, lit on top, so they read as limbs of a live oak."""
    for i, seed in ((4, 61), (5, 62)):
        a, c, e, w0, w1, _ = LIMBS[art][i]
        rnd = random.Random(seed)
        for t in (0.80, 0.94, 1.0):
            x, y = bez((a, c, e), t)
            x += rnd.uniform(-1, 1)
            r = 1.3 + rnd.uniform(0, 0.6)
            for yy in range(int(y - r - 2), int(y + r + 1)):
                for xx in range(int(x - r - 2), int(x + r + 3)):
                    d = math.hypot((xx + 0.5 - x) / (r * 1.3), (yy + 0.5 - y + 0.8) / r)
                    d += 0.35 * (vnoise(xx, yy, 1.5, seed) - 0.5)
                    if d < 1:
                        top = (y - 0.8 - r * 0.4) - (yy + 0.5)
                        put(im, xx, yy, ramp('la_oaks_leaf', 3.0 + 2.4 * smoothstep(top / 1.5 + 0.5)))


def crown_leaves(im, art):
    """Clumps of leaves along the great limbs' upper parts, so each climbs into a leafy crown: dark within, lit
    gold-green along the edges toward the sky. On the face none comes near the clock and the date."""
    for i, seed in ((0, 63), (2, 64)):
        a, c, e, w0, w1, _ = LIMBS[art][i]
        rnd = random.Random(seed)
        for t in (0.42, 0.55, 0.68, 0.8, 0.92, 1.0):
            x, y = bez((a, c, e), t)
            x += rnd.uniform(-1.2, 1.2)
            y += rnd.uniform(-0.8, 0.8)
            r = 2.6 + rnd.uniform(0, 1.2)
            for yy in range(int(y - r - 2), int(y + r + 2)):
                for xx in range(int(x - r * 1.3 - 2), int(x + r * 1.3 + 3)):
                    if not art and 17 <= xx <= 45 and 4 <= yy <= 24:
                        continue
                    d = math.hypot((xx + 0.5 - x) / (r * 1.3), (yy + 0.5 - y) / r)
                    d += 0.4 * (vnoise(xx * 1.3, yy * 1.3, 1.6, seed) - 0.5)
                    if d < 1:
                        # the clump's edge toward the opening is lit through by the sky
                        ux, uy = xx + 0.5 - x, yy + 0.5 - y
                        gx, gy = 32 - x, 10 - y
                        toward = max(0.0, (ux * gx + uy * gy) / (math.hypot(ux, uy) * math.hypot(gx, gy) + 1e-6))
                        rim = smoothstep((d - 0.45) / 0.45) * toward
                        lift = 0.5 + 0.5 * vnoise(xx, yy, 1.4, seed + 7)
                        st = 2.0 + 0.8 * vnoise(xx, yy, 2.0, seed + 3) + 3.0 * rim * lift
                        put(im, xx, yy, ramp('la_oaks_leaf', st))


# Spanish moss hanging from the limbs: (limb, t along it, length); on the art version a few more from the canopy
MOSS = [(4, 0.30, 6), (4, 0.55, 4), (4, 0.82, 5), (5, 0.35, 5), (5, 0.70, 6), (0, 0.25, 4), (2, 0.22, 5)]


def moss(im, art):
    """Soft grey-green wisps: two pixels wide at the top, thinning and fading as they hang, a slight lean."""
    for (i, t, ln) in MOSS:
        x0, y0 = under_limb(i, t, art)
        for j in range(ln):
            fade = 0.9 - 0.45 * j / ln
            x = x0 + (1 if j > ln * 0.6 else 0)
            st = 3.8 - 0.5 * j / ln
            put(im, x, y0 + j, ramp('la_oaks_moss', st), fade)
            if j < ln * 0.5:
                put(im, x - 1, y0 + j, ramp('la_oaks_moss', st - 0.8), fade * 0.6)


def oaks(im, art):
    for name in ('left', 'right'):
        trunk(im, *TRUNKS[name])
    limbs = np.zeros((N, N), bool)
    for (a, b, c, w0, w1, seed) in LIMBS[art]:
        limb(im, (a, b, c), w0, w1, seed, limbs)
    canopy(im, art, limbs)
    crown_leaves(im, art)
    limb_leaves(im, art)
    moss(im, art)


# ---- beads: strands caught on the limbs

# a strand hanging from a limb: (limb, t along it), length in rows, colour ramp, the lean of its foot, sway and glint
# phases; and a swag caught at two places on a limb: (limb, t, t), sag in rows, ramp, glint phase
STRANDS = [((4, 0.70), 7, 'la_carnival_purple', -1, 0.0, 0.10), ((4, 0.72), 5, 'la_carnival_gold', 1, 0.15, 0.40),
           ((4, 0.75), 6, 'la_carnival_green', 2, 0.3, 0.70),
           ((5, 0.62), 6, 'la_carnival_gold', 1, 0.6, 0.25), ((5, 0.72), 8, 'la_carnival_purple', -1, 0.45, 0.55),
           ((5, 0.12), 4, 'la_carnival_green', -1, 0.2, 0.85),
           ((0, 0.18), 5, 'la_carnival_gold', 1, 0.5, 0.60), ((2, 0.16), 6, 'la_carnival_purple', -1, 0.8, 0.90)]
SWAGS = [((4, 0.28, 0.56), 3, 'la_carnival_purple', 0.25), ((4, 0.32, 0.52), 2, 'la_carnival_gold', 0.95),
         ((5, 0.24, 0.50), 3, 'la_carnival_green', 0.70)]
# in the band of leaves across the top of the art version, hanging into the sky: swags ((x0, x1), sag, ramp, glint
# phase) and strands (x, length, ramp, lean, sway and glint phases), caught at the band's lower edge
HIGH = [((20, 30), 3, 'la_carnival_gold', 0.85), ((38, 46), 2, 'la_carnival_green', 0.35)]
HIGH_STRANDS = [(34, 7, 'la_carnival_purple', 1, 0.55, 0.50), (15, 4, 'la_carnival_green', -1, 0.1, 0.15)]


def band_edge(x):
    """The first row of sky under the art version's band of leaves at column x."""
    for y in range(N):
        if gap(x, y, True) > 0.5:
            return y
    return N


def sway_of(b, ph):
    """A strand's foot: -1, 0 or 1 px, held at least three poses at each, round a 16-pose swing."""
    v = math.sin(2 * math.pi * (b / 16.0 + ph))
    return -1 if v < -0.5 else 1 if v > 0.5 else 0


def glint_of(b, ph):
    """A glint once a loop: up over two poses, held, down over two."""
    d = int((b / BEATS - ph) % 1.0 * BEATS + 1e-6)
    return {0: 0.45, 1: 1.0, 2: 1.0, 3: 0.45}.get(d, 0.0)


def bead(rp, i, g):
    """A bead's colour: alternate beads a step apart, so the strand reads as beads; a glint lifts it toward pale
    gold."""
    c = ramp(rp, 5.0 + (1.3 if i % 2 == 0 else 0.0))
    return mix(c, ramp('la_carnival_gold', 9.8), 0.85 * g) if g else c


def swag_pixels(l, r, sag):
    n = max(1, (r[0] - l[0]) * 4)
    out = []
    for i in range(n + 1):
        t = i / n
        q = (int(round(l[0] + (r[0] - l[0]) * t)), int(round(l[1] + (r[1] - l[1]) * t + sag * 4 * t * (1 - t))))
        if q not in out:
            out.append(q)
    return out


def lay_swag(im, pts, rp, g):
    low = max(range(len(pts)), key=lambda i: (pts[i][1], -abs(i - len(pts) / 2)))
    for i, (x, y) in enumerate(pts):
        put(im, x, y, bead(rp, i, g if i == low else 0.0))


def strand(im, ax, ay, ln, rp, lean, sw, g):
    """A strand hanging ln rows from (ax, ay), its foot leaning and swaying sw px, a glint g on its third bead from
    the foot, a darker bead at the end."""
    for j in range(ln + 1):
        x = ax + int(round(lean * j * j / (ln * ln) * 1.6))
        if j >= ln * 0.5:
            x += sw
        put(im, x, ay + j, bead(rp, j, g if j == ln - 2 else 0.0) if j < ln else ramp(rp, 3.4))


def beads(im, b, art):
    for (li, t), ln, rp, lean, sph, gph in STRANDS:
        ax, ay = under_limb(li, t, art)
        still = any(zone(x, y, art) for x in range(ax - 2, ax + 3) for y in range(ay, ay + ln + 2))
        strand(im, ax, ay, ln, rp, lean, 0 if still else sway_of(b, sph), 0.0 if still else glint_of(b, gph))
    for (li, t0, t1), sag, rp, gph in SWAGS:
        pts = swag_pixels(under_limb(li, t0, art), under_limb(li, t1, art), sag)
        if pts[0][0] > pts[-1][0]:
            pts = pts[::-1]
        still = any(zone(x, y, art) for x, y in pts)
        lay_swag(im, pts, rp, 0.0 if still else glint_of(b, gph))
    if art:
        for (x0, x1), sag, rp, gph in HIGH:
            lay_swag(im, swag_pixels((x0, band_edge(x0)), (x1, band_edge(x1)), sag), rp, glint_of(b, gph))
        for ax, ln, rp, lean, sph, gph in HIGH_STRANDS:
            strand(im, ax, band_edge(ax), ln, rp, lean, sway_of(b, sph), glint_of(b, gph))


# ---- the streetcar: one sprite in columns, front to the right

CAR = 34              # its length in columns


def car_px():
    """The car, {(dx, dy): colour}, dx 0 (rear) .. CAR - 1 (front), dy 0 (the clerestory) .. 14 (the trucks):
    a dark roof with a lit top, a cream letterboard, a band of tall windows lit warm inside (thin cream posts close
    in tone to the glass), a gold belt rail, the plum lower body, a dark underframe with the trucks in it, rounded
    ends, the headlamp on the front's dash."""
    px = {}
    inset = {0: 6, 1: 3, 2: 1, 12: 1, 13: 3, 14: 3}
    for dy in range(15):
        a = inset.get(dy, 0)
        for dx in range(a, CAR - a):
            end = min(dx, CAR - 1 - dx)                  # columns from the nearer end
            curve = 0.9 if end == 0 else 0.4 if end == 1 else 0.0     # the rounded end turns from the light
            if dy == 0:
                c = ramp('la_oaks_roof', 5.4 if 0 < end else 4.4)      # the clerestory's sunlit top
            elif dy == 1:
                c = ramp('la_oaks_roof', 2.4 if 6 <= dx <= CAR - 7 else 4.6 - curve)   # its shaded side, the lower roof
            elif dy == 2:
                c = ramp('la_oaks_roof', 4.0 - curve)                  # the lower roof's lit edge
            elif dy == 3:
                c = ramp('la_oaks_cream', 7.0 - 1.2 * curve)            # the letterboard, plain
            elif 4 <= dy <= 8:
                if end <= 1:
                    if end == 0:
                        c = ramp('la_oaks_cream', 6.0 - 1.4 * curve)    # the rounded end's frame
                    else:
                        c = ramp('la_window', 5.6 - 0.3 * (dy - 4))     # the end window, seen at a slant
                elif end == 2:
                    c = ramp('la_oaks_cream', 6.0)                     # the end's corner post
                else:
                    k = (dx - 3) % 4
                    if k == 3:
                        c = ramp('la_oaks_cream', 6.0)                 # a window post
                    else:
                        st = 7.0 if dy == 4 else 7.8 - 0.25 * (dy - 5)  # the upper sash a little deeper
                        c = ramp('la_window', st + (0.3 if k == 1 else 0))
            elif dy == 9:
                c = ramp('la_carnival_gold', 5.4 - 1.2 * curve)         # the gold belt rail
            elif dy in (10, 11):
                c = ramp('la_oaks_plum', 3.8 - 0.5 * (dy - 10) - 1.2 * curve)
            elif dy == 12:
                c = ramp('la_oaks_plum', 2.2 - curve)
            else:
                # the underframe and trucks: the wheels within a few luma of the frame
                wheel = dy == 14 and (end in range(3, 9))
                c = ramp('la_iron', 2.0 + (0.5 if wheel else 0) - 0.3 * (dy == 13))
            px[(dx, dy)] = c
    # the headlamp, on the front's dash under the belt rail, and its warm glow
    px[(CAR - 1, 10)] = ramp('la_lamp', 9.6)
    px[(CAR - 2, 10)] = ramp('la_lamp', 7.0)
    # a small steady trolley base on the roof, near the rear
    px[(9, -1)] = ramp('la_iron', 2.4)
    px[(10, -1)] = ramp('la_iron', 2.4)
    return px


CAR_PX = car_px()
POLE_BASE = 10        # the pole's foot on the roof, in columns from the rear
CAR_STEP = 4          # columns a pose
CAR_FRONT0 = 20       # the column past the front at pose 0


def front_at(b):
    """The column just past the front at pose b: at pose 0 the front is out from behind the left oak; it has gone
    behind the right oak by pose 22, and comes round again from x 20 - 4 * 32 so the join is one more step."""
    return CAR_FRONT0 + CAR_STEP * b if b < 24 else CAR_FRONT0 + CAR_STEP * (b - BEATS)


def car(im, b, art):
    x0 = front_at(b) - CAR
    for (dx, dy), c in CAR_PX.items():
        put(im, x0 + dx, ROOF + dy, c)
    # the trolley pole, trailing back to the wire, and its shoe steady on the wire
    bx, by = x0 + POLE_BASE, ROOF - 2
    tx, ty = bx - 10, WIRE + 1
    for (x, y) in pk.line(bx, by, tx, ty):
        put(im, x, y, ramp('la_iron', 2.2))
    put(im, tx - 1, WIRE, ramp('la_iron', 3.0))
    put(im, tx, WIRE, ramp('la_iron', 3.0))


def car_shadow(im, b):
    """The car's shadow on the grass in front of the rails: soft ends, a little to the right."""
    x0 = front_at(b) - CAR + 2
    for x in range(x0 - 2, x0 + CAR + 2):
        a = smoothstep((x - x0 + 2.5) / 3.0) * smoothstep((x0 + CAR - x + 1.5) / 3.0)
        for y, s in ((RAIL + 1, 0.55), (RAIL + 2, 0.45), (RAIL + 3, 0.25)):
            if 0 <= x < N:
                im[y, x] = im[y, x] * (1 - 0.42 * a * s / 0.55)


# ---- dapples: sunlight through the leaves, drifting slowly

def dapple(x, y, b):
    v = vnoise(x * 0.8 - 0.25 * b, y * 1.7, 4.4, 71)
    return smoothstep((v - 0.58) / 0.12)


def gold_of(c):
    return np.clip(c * np.array([1.22, 1.08, 0.80]) + np.array([34, 22, 0]), 0, 255)


def dapples(im, b, art, kind):
    """Lift what lies under the dapples toward gold: kind 'ground' (grass, rails, path) or a mask of the car."""
    for y in range(ROOF - 2, N):
        for x in range(N):
            if kind is not None and not kind[y, x]:
                continue
            d = dapple(x, y if kind is None else y + 9, b)
            if d <= 0.01:
                continue
            s = (0.75 if y >= RAIL else 0.35) if kind is None else 0.5
            im[y, x] = im[y, x] + (gold_of(im[y, x]) - im[y, x]) * d * s


# ---- the squirrel: runs out along the low limb, stops, flicks its tail, runs back

# a grey squirrel facing right, its bushy tail fringed pale
SQUIRREL = {
    'run': ['RR.......',
            'RTR....h.',
            '.RTRbbheh',
            '...bbbb..',
            '...b...b.'],
    'bunch': ['.RR......',
              'RTR....h.',
              'RTTbbbheh',
              '..bbbb...',
              '....bb...'],
    'sit': ['.RRR....',
            'RTTTR...',
            'RTTT..h.',
            'RTT..heh',
            'RTT.bbh.',
            '.RTbbbp.',
            '...b.bb.'],
    'flick': ['RRR.....',
              'RTTR....',
              'RTT...h.',
              'RTT..heh',
              'RTT.bbh.',
              '.RTbbbp.',
              '...b.bb.'],
}
SQ_COL = {'R': '#B0A090', 'T': '#6E5E54', 'b': '#4E3E38', 'h': '#5C4A40', 'p': '#BEAA92', 'e': '#160E14'}
# its place along the limb (0..1) and pose, by pose of the loop: out from the trunk, a stop, a flick, back
SQ_STORY = {}
for _b in range(BEATS):
    if 22 <= _b <= 26:
        SQ_STORY[_b] = (0.08 + 0.09 * (_b - 22), 'run' if _b % 2 == 0 else 'bunch', 1)
    elif 27 <= _b <= 31 or 0 <= _b <= 3:
        _f = 'flick' if _b in (29, 30) else 'sit'
        SQ_STORY[_b] = (0.48, _f, 1)
    elif 4 <= _b <= 8:
        SQ_STORY[_b] = (0.48 - 0.09 * (_b - 3), 'run' if _b % 2 == 0 else 'bunch', -1)


def on_limb(t):
    """The top of the squirrel's limb at t along it: (x, the row its feet stand on)."""
    a, c, e, w0, w1, seed = SQ_LIMB
    x, y = bez((a, c, e), t)
    return x, int(math.floor(y - limb_width(w0, w1, t, seed) / 2))


def squirrel(im, b, art):
    if b not in SQ_STORY:
        return
    t, pose, d = SQ_STORY[b]
    x, foot = on_limb(t)
    rows = SQUIRREL[pose]
    top = foot - len(rows) + 1
    left = int(round(x)) - 4
    for j, row in enumerate(rows):
        for i, ch in enumerate(row if d > 0 else row[::-1]):
            if ch in SQ_COL:
                put(im, left + i, top + j, SQ_COL[ch])


# ---- the jogger: a small modern figure running right to left along the path

JOGGER = {
    0: ['.hh.',
        '.hf.',
        '.ss.',
        '.sS.',
        '.kk.',
        'l..l',
        'l...'],
    1: ['.hh.',
        '.hf.',
        '.ss.',
        '.Ss.',
        '.kk.',
        '.ll.',
        '.l..'],
}
JOG_COL = {'h': '#2A1A1C', 'f': '#A06C4C', 's': '#3C8C8A', 'S': '#2A6A6E', 'k': '#262A44', 'l': '#8A5A40'}
JOG_START, JOG_STEP = 6, 3


def jogger(im, b):
    x = 64 - JOG_STEP * (b - JOG_START)
    if b < JOG_START or x < -5:
        return
    rows = JOGGER[b % 2]
    foot = PATH + 1
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in JOG_COL:
                put(im, x + i, foot - len(rows) + 1 + j, JOG_COL[ch])
    for i in range(1, 3):                                   # a soft shadow at the feet
        if 0 <= x + i < N:
            im[foot + 1, x + i] *= 0.8


# ---- a frame

_BACK = {}


def layers(art):
    """The still layer behind the car: the far side of the avenue, the wire and the ground."""
    if art not in _BACK:
        far = np.zeros((N, N, 3))
        far_side(far, art)
        wire(far, art)
        ground(far, art)
        _BACK[art] = (far,)
    return _BACK[art]


def near_layer(art):
    """The near oaks drawn on a transparent ground: returns (image, alpha)."""
    key = ('near', art)
    if key not in _BACK:
        im = np.zeros((N, N, 3))
        oaks(im, art)
        white = np.full((N, N, 3), 255.0)
        oaks(white, art)
        # where the oaks painted, black and white grounds agree on the colour; the alpha comes from their difference
        a = 1.0 - (white - im) / 255.0
        a = np.clip(a.mean(axis=2), 0, 1)
        col = np.where(a[..., None] > 1e-3, im / np.maximum(a[..., None], 1e-3), 0)
        _BACK[key] = (np.clip(col, 0, 255), a)
    return _BACK[key]


def frame_at(b, art):
    im = layers(art)[0].copy()
    car_shadow(im, b)
    dapples(im, b, art, None)
    jogger(im, b)
    before = im.copy()
    car(im, b, art)
    mask = np.any(np.abs(im - before) > 0.5, axis=2)
    dapples(im, b, art, mask)
    col, a = near_layer(art)
    im = im * (1 - a[..., None]) + col * a[..., None]
    beads(im, b, art)
    squirrel(im, b, art)
    return im


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {}
        for k in range(FRAMES):
            b = beat(k)
            if b not in poses:
                poses[b] = np.clip(frame_at(b, art), 0, 255).round()
        _CACHE[art] = np.stack([poses[beat(k)] for k in range(FRAMES)])
        if not art:
            moved = np.any(_CACHE[art] != _CACHE[art][0], axis=(0, 3))[:28, 10:55]
            if moved.any():
                ys, xs = np.nonzero(moved)
                print('WARNING: the face changes beside the clock at', list(zip(xs[:8] + 10, ys[:8])))
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'avenue')


def look(keys=(0, 4, 8, 12, 16, 20, 26, 30)):
    """A quick review without building: the listed frames of both versions at 8x, and at 1x and 2x."""
    from PIL import Image
    d = os.path.join(pk.DESIGNS, SLUG)
    os.makedirs(d, exist_ok=True)
    for art in (False, True):
        fr = film(art)
        name = 'art' if art else 'face'
        im = Image.new('RGB', (4 * 516 - 4, 2 * 516 - 4), (36, 36, 36))
        for i, k in enumerate(keys):
            im.paste(Image.fromarray(fr[k].astype('uint8')).resize((512, 512), 0), (i % 4 * 516, i // 4 * 516))
        im.save(os.path.join(d, f'look-{name}.png'))
        im = Image.new('RGB', (8 * 136 + 8, 64 + 128 + 24), (24, 24, 24))
        for i, k in enumerate(keys):
            f = Image.fromarray(fr[k].astype('uint8'))
            im.paste(f, (8 + i * 136, 8))
            im.paste(f.resize((128, 128), 0), (8 + i * 136, 80))
        im.save(os.path.join(d, f'look-panel-{name}.png'))


def face_stops():
    im = film(False)[0]
    return [(y, hexc(im[y, 31])) for y in range(0, 28, 3)]


if __name__ == '__main__':
    if '--look' in sys.argv:
        look()
        sys.exit(0)
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'sky': face_stops()})
    pk.finish(problems, code)
