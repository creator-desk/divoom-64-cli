"""montmorency-falls: Montmorency Falls, a design of the Québec series.

The picture. Dusk in deep winter at Montmorency Falls, outside Québec City. A tall, narrow fall drops the height of
the panel through a gap between dark, snow-streaked rock walls. Its outer curtain is frozen into blue-white columns of
ice, bulging and leaning, with ragged icicle fringes along both edges and an uneven lip; down its middle, a little to
the right, a narrow ribbon of still-moving water streams from the brink and disappears behind a bulge of ice low down,
where mist smokes up. At its foot stands the sugarloaf: a great cone of frozen spray, lit cream and pink on the left
by the sky and blue in its shade, mist rising round its top; in front, the frozen basin lies under snow. At the top a
slender suspension footbridge spans the brink from cliff to cliff, its cable sagging between two short towers and a
few warm lamps along its deck, against a sky that runs from deep blue overhead through violet and rose to gold. Snowy
firs stand on the cliff tops; a frozen seep hangs down the right-hand wall.

Something alive. Two ice climbers roped together, tiny, in red jackets and yellow helmets, on the left of the frozen
curtain; a third in a pink jacket and orange helmet on a frozen seep on the right wall; two walkers on the bridge.

The story, once a loop (48 frames at 200 ms), on the shared three-frame beat: of every three frames two may change and
the third holds, and a figure moves once a beat, through a half-way blend. Frame 0: the water pours down its ribbon,
mist rises from the cone, and the leading climber reaches up with her axe. She swings it into the ice and steps up,
swings and steps up again; the second follows her up, two steps. A billow of mist swells up off the cone and drifts
left over the climbers, and they pass behind it; it thins and the leader is reaching up again. All the while the water
streams down in slow bands (a band every 8 rows, a row a pose: each pixel brightens and dims every 2.4 s), the mist
round the cone's top breathes, the climber on the right swings her axe, two walkers pass each other on the bridge and
a few flakes drift down.

How it is drawn. The still picture is painted once for each version as colours over a float image: the sky in steps of
qc_dusk, the far hills, the rock walls (hand-placed faces in qc_montmo_rock, laid in strata that dip toward the gorge,
snow on the lips of some), the frozen seep and the curtain in qc_montmo_ice (columns stretched down the fall, leaning
outward, broken by slanting fractures, warmed toward cream and lilac near the lip), the cone with its rills and the
basin in qc_snow and qc_montmo_ice, the bridge and its lamps. Each pose then lays the ribbon (qc_montmo_water), the
mist, the figures (fixed hand-drawn sprites two pixels wide in every row, never rotated) and the flakes over it.

The face. The clock and the date sit on the still deep-blue sky in the series' cream and peach. The bridge's deck runs
at row 31 between towers in the side columns, the falls start under it and everything that moves stays below row 28;
the walls and firs rise higher only in the side columns. The art version lifts the bridge to row 14, so the falls drop
nearly twice as far, under a few faint stars.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import postcards_kit as pk  # noqa: E402
from postcards_kit import N, mix, rgb, hexc, vnoise, smoothstep, noise  # noqa: E402

SLUG = 'montmorency-falls'
FRAMES, SPEED = 48, 200
META = {"title": "Montmorency Falls", "category": "nature",
        "description": "A tall frozen waterfall pours into a great cone of ice at dusk, a footbridge across its top and "
                       "tiny ice climbers on the blue ice. #quebec #winter #pixelart"}
TEXT = ('#FFF4DE', '#FFC88C')

# ---- the Québec series' light (from dufferin_slide.py): blue-white snow, pink-gold dusk, warm window light

pk.register_ramps({
    'qc_dusk': pk.make_ramp(['#111A56', '#22277A', '#4A3A96', '#9A5CA8', '#E07E9E', '#FFAE88', '#FFD49C']),
    'qc_snow': pk.make_ramp(['#1E2A72', '#3E50A2', '#7480C8', '#B0A8DC', '#E2BCD8', '#FFDCD6', '#FFF6EC']),
    'qc_window': pk.make_ramp(['#4A1E44', '#93364A', '#D8603E', '#FFA048', '#FFD070', '#FFF2BC']),
    'qc_lamp': pk.make_ramp(['#7A3448', '#C8644A', '#F8A050', '#FFD27A', '#FFF4CC']),
    # this design's own: the blue ice of the frozen curtain, the seeps and the cone
    'qc_montmo_ice': pk.make_ramp(['#121C64', '#1C3690', '#2A5CB8', '#4C8CD6', '#86BCEC', '#C4E2F8', '#F2FAFF']),
    # the ribbon of running water: deeper and greener than the ice, white where it streams
    'qc_montmo_water': pk.make_ramp(['#0E2A58', '#16507E', '#2A80A8', '#64B4D0', '#B4E4F0', '#F4FFFF']),
    # the gorge's rock walls at dusk: navy to a dusty violet on the faces the sky lights
    'qc_montmo_rock': pk.make_ramp(['#0E0E38', '#1A1A50', '#2A2864', '#3E3878', '#584C8A', '#7C6A9C', '#A48EAE']),
    # the fir needles under their snow
    'qc_montmo_fir': pk.make_ramp(['#0A1A30', '#10283C', '#18384A', '#24505A', '#3A6E6C']),
})


def ramp(name, step):
    return pk.shade(name, step)


def arr(c):
    return np.array(rgb(c), float)


def put(im, x, y, c, a=1.0):
    if 0 <= x < N and 0 <= y < N and a > 0:
        im[y, x] += ((arr(c) if isinstance(c, str) else c) - im[y, x]) * min(1.0, a)


def pose_of(k):
    """The shared beat of three frames: two that may change and a third that holds."""
    return k // 3 * 2 + min(k % 3, 1)


POSES = pose_of(FRAMES - 1) + 1          # 32 poses a loop
BEATS = FRAMES // 3                      # 16 beats, a figure's moves


# ---- layout: the face keeps the clock's sky, the art version lifts the bridge

def layout(art):
    if art:
        return dict(deck=14, brink=15, x0=27.0, x1=37.5, foot_x0=24.5, foot_x1=40.0, apex=46, base=60, cx=32.0,
                    hw=21.0, horizon=15, lead=(28, 30), second=(27, 38), right=(47, 36), walk=(13, 25),
                    seepR=(46, 49, 27, 52))
    return dict(deck=31, brink=32, x0=27.5, x1=37.0, foot_x0=25.5, foot_x1=39.5, apex=50, base=61, cx=32.0,
                hw=16.0, horizon=31, lead=(28, 37), second=(27, 44), right=(45, 41), walk=(13, 23),
                seepR=(44, 47, 36, 56))


# ---- the sky

def sky_stops(art):
    d = [ramp('qc_dusk', s) for s in range(11)]
    if art:
        return [(0, d[0]), (3, d[1]), (6, d[2]), (9, d[4]), (11, d[6]), (13, d[8]), (15, d[10]), (63, d[10])]
    return [(0, d[0]), (10, d[1]), (18, d[2]), (25, d[3]), (27, d[5]), (29, d[7]), (31, d[9]), (33, d[10]),
            (63, d[10])]


def sky_colour(art, y):
    return pk.stops_colour(sky_stops(art), y)


def sky(im, art):
    for y in range(N):
        im[y, :] = arr(sky_colour(art, y))
    if art:
        for x, y in ((30, 3), (6, 2), (24, 9), (60, 9), (38, 5)):
            put(im, x, y, '#8C90D8', 0.6)


def far_hills(im, L):
    """Low snowy hills far beyond the brink, rose-lit, their tops a little above the horizon."""
    h = L['horizon']
    for x in range(N):
        top = h - 1.2 - 1.6 * vnoise(x, 0, 10.0, 3)
        for y in range(int(top), h + 3):
            a = min(1.0, y + 1 - top)
            put(im, x, y, mix(ramp('qc_snow', 4.6 + 0.4 * (y - top)), ramp('qc_dusk', 7.0), 0.35), a)


# ---- the gorge: two rock walls, their tops, snow ledges and frozen seeps

def edges(L, y):
    """The frozen curtain's left and right edges at row y (floats), and its depth t 0 (lip) .. 1 (cone)."""
    t = max(0.0, (y - L['brink']) / (L['apex'] - L['brink']))
    flare = 1.0 - smoothstep(t / 0.18)                         # the lip spills a little wider over the brink
    a = L['x0'] + (L['foot_x0'] - L['x0']) * t ** 1.3 - 1.6 * flare + 1.6 * (vnoise(0, y, 3.0, 91) - 0.5)
    b = L['x1'] + (L['foot_x1'] - L['x1']) * t ** 1.3 + 0.8 * flare + 1.0 * (vnoise(1, y, 2.2, 92) - 0.5)
    return a, b, t


def cliff_top(L, art, x):
    """The row where the walls' snowy tops begin at column x: near the brink beside the falls, rising toward the
    panel's edges (on the face, only in the side columns)."""
    base = L['brink'] + 0.5 + 1.0 * vnoise(x, 0, 5.0, 17)
    rise = 0.0
    if art:
        rise = 2.5 * smoothstep((14 - x) / 12) + 1.5 * smoothstep((x - 50) / 12)
    else:
        rise = 5.0 * smoothstep((10 - x) / 6) + 4.0 * smoothstep((x - 54) / 6)
    return base - rise


# The walls' rock faces, placed by hand: (x, row below the brink on the art version, tone). Each pixel belongs to the
# nearest, measured in tall leaning cells; a face is lit along its left side (the right wall's faces toward the
# gorge) and carries snow on its upper edge, so the walls are snow-streaked crags rather than a dark void.
FACES = [(4, 2, 4.4), (15, 3, 3.2), (23, 6, 4.0), (8, 9, 3.0), (19, 12, 4.6), (2, 16, 3.6), (13, 18, 3.0),
         (22, 21, 4.2), (6, 24, 4.4), (17, 27, 3.2), (1, 31, 3.0), (11, 33, 4.0), (21, 35, 3.4), (6, 39, 3.2),
         (42, 3, 3.6), (52, 2, 4.4), (61, 5, 3.0), (46, 10, 4.2), (57, 12, 3.0), (41, 17, 3.0), (51, 19, 4.4),
         (61, 21, 3.4), (45, 26, 4.0), (56, 28, 3.0), (41, 34, 3.4), (51, 35, 4.2), (61, 37, 3.6), (47, 42, 3.0)]
SNOWY = {0, 4, 5, 9, 11, 15, 17, 20, 23, 25}
SNOWY_FACE = {0, 5, 11, 15, 20, 25}
DIP = 0.32          # the strata dip toward the gorge, rows per column


def face_at(L, art, x, y):
    """The rock face that (x, y) belongs to: the nearest seed measured in long cells laid along the strata, which dip
    toward the gorge. Returns (index, distance, the next distance)."""
    sc = 1.0 if art else 0.62
    br = L['brink'] + (0 if art else 1)
    best, bi, second = 1e9, 0, 1e9
    for i, (fx, fy, _) in enumerate(FACES):
        fy = br + fy * sc
        dx, dy = x - fx, y - fy
        dip = DIP if fx < 32 else -DIP
        along = (dx + dip * dy) / math.sqrt(1 + dip * dip)
        across = (dy - dip * dx) / math.sqrt(1 + dip * dip)
        across += 0.9 * (vnoise(x, y * 0.5, 3.0, 20) - 0.5)
        d = (along / 3.6) ** 2 + (across / (1.0 if art else 0.75)) ** 2
        if d < best:
            best, bi, second = d, i, best
        elif d < second:
            second = d
    return bi, best, second


def walls(im, L, art):
    br = L['brink']
    cells = {}
    for y in range(N):
        for x in range(N):
            cells[(x, y)] = face_at(L, art, x, y)
    for y in range(N):
        a, b, t = edges(L, y)
        for x in range(N):
            top = cliff_top(L, art, x)
            if y + 0.5 < top or (a - 0.5 <= x <= b + 0.5 and y >= br):
                continue
            i, d1, d2 = cells[(x, y)]
            fx, fy, ft = FACES[i]
            left = x < 32
            # lit on the side facing the sky's glow, shading across the face
            across = (x - fx) * (1 if left else -1)
            tone = ft + 0.6 - 0.12 * across + 0.5 * (vnoise(x, y, 2.0, 22) - 0.5)
            up = cells.get((x, y - 1), (i,))[0]
            up2 = cells.get((x, y - 2), (i,))[0]
            if up != i or up2 != i:
                tone += 0.7                                        # each ledge's lip catches the sky
            if d2 - d1 < 0.5:                                      # the crack between two faces
                tone -= 0.9
            inner = min(abs(x - a), abs(x - b))
            tone -= 0.8 * smoothstep((4 - inner) / 4) * (1 if y > br else 0)
            c = ramp('qc_montmo_rock', tone)
            if y > top + 2 and i in (SNOWY if art else SNOWY_FACE) and up != i and vnoise(x, y, 3.0, 24) > (0.25 if art else 0.42):
                c = ramp('qc_snow', 6.0 + 1.6 * vnoise(x, y, 2.0, 25) - (0.8 if not left else 0))
            if y < top + 1.5:                                      # the snowy cliff top, cream on its lip
                c = ramp('qc_snow', 7.2 + 1.2 * (top + 1.5 - y) / 1.5 - 0.6 * vnoise(x, y, 3.0, 23))
            put(im, x, y, c, min(1.0, y + 1 - top))
    seep(im, L, L['seepR'], 37)
    talus(im, L)


def talus(im, L):
    """Snowy banks at the walls' feet, sloping down to the basin on each side of the cone."""
    for x in range(N):
        d = min(x, N - 1 - x)
        top = L['base'] - (L['base'] - L['apex'] - 5) * smoothstep((9 - d) / 9) + 1.2 * vnoise(x, 5, 4.0, 28)
        for y in range(int(top), N):
            n = vnoise(x * 0.7, y, 3.0, 29)
            s = 4.4 + 2.4 * n + (1.8 if y < top + 1 else 0) - (1.0 if x > 32 else 0)
            put(im, x, y, ramp('qc_snow', s), min(1.0, y + 1 - top))


def seep(im, L, box, seed):
    """A frozen seep down a wall, where the climbers climb: a flow of ice from a ledge down to the snow at the wall's
    foot, narrow at the top and bulging wider below, with wavy edges, lit on its left."""
    x0, x1, y0, y1 = box
    cx = (x0 + x1 + 1) / 2
    for y in range(y0, y1 + 6):
        t = (y - y0) / max(1, y1 - y0)
        w = 0.8 + (x1 - x0) / 2 * smoothstep(t / 0.8) + 1.1 * (vnoise(seed, y, 3.0, seed) - 0.5) * smoothstep(t / 0.2)
        c = cx + 1.4 * (vnoise(seed + 1, y, 5.0, seed) - 0.5) + 0.06 * (y - y0) * (1 if x0 < 32 else -1)
        for x in range(int(c - w) - 1, int(c + w) + 2):
            cov = max(0.0, min(1.0, x + 1 - (c - w))) * max(0.0, min(1.0, c + w - x))
            if cov <= 0:
                continue
            u = (x + 0.5 - (c - w)) / (2 * w)
            s = 4.4 + 2.2 * vnoise(x * 1.2, y * 0.2, 1.5, seed) + 1.6 * (0.5 - u) + (1.4 if y == y0 else 0) - 0.03 * (y - y0)
            put(im, x, y, ramp('qc_montmo_ice', s), cov)


# ---- the frozen curtain

def ice_colour(L, x, y, a, b, t):
    """The frozen curtain: leaning columns stretched down the fall, broken by slanting fractures, bright on their
    crests and deep blue between, warmed toward cream and lilac near the lip by the sky's light."""
    u = (x + 0.5 - a) / max(1.0, b - a)
    lean = (u - 0.5) * 0.25 * (y - L['brink'])
    xs = x + lean
    col = 0.6 * vnoise(xs * 1.1, y * 0.09, 1.0, 41) + 0.4 * vnoise(xs * 0.7, y * 0.2, 1.4, 42)
    s = 3.6 + 5.4 * col
    frac = vnoise(xs * 0.5 + y * 0.6, y * 0.25, 1.0, 43)
    if frac > 0.78:
        s -= 1.6
    s += 1.2 * math.cos(math.pi * (u - 0.35)) - 0.6
    edge = min(x + 0.5 - a, b - x - 0.5)
    if edge < 1.0:
        s -= 1.0
    s -= 1.2 * t
    c = ramp('qc_montmo_ice', s)
    warm = math.exp(-(y - L['brink']) / 5.0) * 0.55
    return mix(c, ramp('qc_snow', 8.4 + 0.8 * col), warm * smoothstep((s - 3.0) / 4))


def curtain(im, L):
    br = L['brink']
    for y in range(br, L['base'] + 1):
        a, b, t = edges(L, y)
        for x in range(int(a), int(b) + 2):
            cov = max(0.0, min(1.0, x + 1 - a)) * max(0.0, min(1.0, b + 1 - x))
            if cov <= 0:
                continue
            put(im, x, y, ice_colour(L, x, y, a, b, t), cov)
    # icicle fringes over the rock at both edges: tongues of unlike length from the lip and from a bulge
    a, b, _ = edges(L, br)
    for side, lens in ((-1, (7, 3, 5, 2)), (1, (4, 2))):
        edge = a if side < 0 else b
        for i, ln in enumerate(lens):
            x = int(round(edge + side * (0.6 + i)))
            for j in range(ln):
                put(im, x, br + 1 + j, ramp('qc_montmo_ice', 7.4 - 4.0 * j / ln), 1.0 if j < ln - 1 else 0.6)
    # the lip: a ragged snow cornice with a cream crest
    a, b, _ = edges(L, br)
    for x in range(int(a) - 1, int(b) + 2):
        d = 0.8 * vnoise(x, 0, 2.0, 44)
        put(im, x, br, ramp('qc_snow', 8.8 + d))
        if vnoise(x, 1, 1.6, 45) > 0.45:
            put(im, x, br + 1, ramp('qc_snow', 6.4 + d), 0.8)


# ---- the ribbon of running water

def ribbon_at(L, y):
    """The ribbon's left and right edges at row y, or None below where it slips behind the ice."""
    br = L['brink']
    end = br + 0.72 * (L['apex'] - br)
    if y <= br or y > end:
        return None
    a, b, t = edges(L, y)
    c = a + 0.6 * (b - a) + 0.7 * math.sin(y / 5.0) + 0.5 * (vnoise(2, y, 3.0, 51) - 0.5)
    w = 2.2 + 1.0 * vnoise(3, y, 4.0, 52) + 0.8 * t
    return c - w / 2, c + w / 2, (y - br) / (end - br)


def ribbon(im, L, p):
    for y in range(L['brink'] + 1, L['apex']):
        r = ribbon_at(L, y)
        if not r:
            continue
        l, rr, d = r
        for x in range(int(l) - 1, int(rr) + 2):
            cov = max(0.0, min(1.0, x + 1 - l)) * max(0.0, min(1.0, rr - x))
            if cov <= 0:
                continue
            strand = vnoise(x * 1.6, 0, 1.0, 53)
            band = 0.5 + 0.5 * math.cos(2 * math.pi * ((y - p) / 8.0 + 0.3 * vnoise(x, 0, 3.0, 54)))
            s = 6.8 + 2.0 * (strand - 0.5) + 2.2 * (band - 0.5) - (1.4 if x + 0.5 > rr - 0.7 else 0)
            if d > 0.85:                     # slipping behind the ice: the last rows fade into the curtain
                cov *= 1 - (d - 0.85) / 0.15 * 0.7
            put(im, x, y, ramp('qc_montmo_water', s), cov)
        # the shadowed gap on the ribbon's right, where it has cut into the ice
        put(im, int(rr) + 1, y, ramp('qc_montmo_ice', 2.0), 0.55 * (1 - d))


def bulge(im, L):
    """The ice bulge the ribbon slips behind: a rounded ledge of ice with a pale upper rim."""
    br = L['brink']
    end = br + 0.72 * (L['apex'] - br)
    y0 = int(end)
    a, b, t = edges(L, y0)
    cx = a + 0.6 * (b - a)
    for y in range(y0 - 1, y0 + 4):
        for x in range(int(cx - 5), int(cx + 6)):
            u = ((x + 0.5 - cx) / 4.6) ** 2 + ((y + 0.5 - y0 - 1.5) / 2.0) ** 2
            if u < 1:
                top = (y + 0.5 - (y0 - 1 + 1.6 * ((x + 0.5 - cx) / 4.6) ** 2)) < 1.2
                put(im, x, y, ramp('qc_montmo_ice', 8.6 if top else 5.6 - 1.2 * (x > cx)), min(1.0, (1 - u) * 3))


# ---- the sugarloaf and the basin

def cone_top(L, x):
    """The sugarloaf's upper edge at column x: a steep cone with a rounded crown, a little higher on the left
    shoulder, with lumps along its flanks."""
    d = (x + 0.5 - L['cx']) / L['hw']
    if abs(d) >= 1:
        return None
    ad = abs(d)
    prof = 0.4 * ad ** 1.2 + 0.6 * ad ** 2.3
    h = L['base'] + 1 - L['apex']
    return L['apex'] + h * prof - 1.0 * (d < 0) * (1 - ad) + 1.2 * (vnoise(x, 0, 2.5, 61) - 0.5)


def cone(im, L):
    for x in range(N):
        top = cone_top(L, x)
        if top is None:
            continue
        d = (x + 0.5 - L['cx']) / L['hw']
        for y in range(int(top), L['base'] + 3):
            a = min(1.0, y + 1 - top)
            rel = (y - top) / max(1.0, L['base'] + 2 - top)
            # rills of frozen spray running down from the crown, white where the sky lights them on the left, blue
            # ice in the hollows and over the shaded right flank
            ang = math.atan2(x + 0.5 - L['cx'], y + 4.0 - L['apex'])
            r = math.hypot(x + 0.5 - L['cx'], y + 4.0 - L['apex'])
            rill = vnoise(ang * 9.0, r * 0.1, 1.0, 62)
            ice_c = ramp('qc_montmo_ice', 5.0 + 3.2 * rill - 1.6 * rel - 0.8 * max(0.0, d))
            snow_c = ramp('qc_snow', 8.3 + 1.4 * rill - 1.2 * rel)
            w = smoothstep(0.85 - 1.0 * d + 0.7 * (rill - 0.5) * smoothstep(d + 0.6) - 0.2 * rel * max(0.0, d))
            if y < top + 1.2:
                w = max(w, 0.8 - 0.6 * max(0.0, d))
            put(im, x, y, mix(ice_c, snow_c, w), a)


def basin(im, L):
    """The frozen basin under snow in front of the cone: lilac and pink, blue in the cone's lee, a pale crest line."""
    for y in range(L['base'] - 1, N):
        for x in range(N):
            top = L['base'] - 0.5 + 1.2 * vnoise(x, 0, 6.0, 71)
            if y + 0.5 < top:
                continue
            n = vnoise(x * 0.6, y * 1.4, 4.0, 72)
            s = 5.0 + 2.6 * n + 0.5 * (y - L['base']) - 1.4 * smoothstep((x - 40) / 20)
            if y < top + 1:
                s += 1.6
            put(im, x, y, ramp('qc_snow', s), min(1.0, y + 1 - top))


# ---- firs on the cliff tops

def fir(im, cx, base, tiers):
    y = base
    put(im, cx, y, ramp('qc_montmo_fir', 0.5))
    y -= 1
    for i, w in enumerate(tiers):
        for x in range(cx - w, cx + w + 1):
            if not ((x * 5 + i) % 3 == 0 and abs(x - cx) == w):
                put(im, x, y, ramp('qc_montmo_fir', 1.6 if x >= cx else 2.6))
        for x in range(cx - w + 1, cx + w):
            put(im, x, y - 1, ramp('qc_snow', 7.4 if x <= cx else 5.2))
        y -= 2
    put(im, cx, y + 1, ramp('qc_snow', 7.8))


def firs(im, L, art):
    if art:
        trees = ((3, 18, (3, 3, 2, 2, 1)), (9, 18, (2, 2, 1, 1)), (55, 19, (3, 2, 2, 1)), (61, 18, (3, 3, 2, 1, 1)))
    else:
        trees = ((3, 27, (3, 3, 2, 2, 1)), (8, 28, (2, 2, 1)), (57, 28, (2, 2, 1, 1)), (61, 28, (3, 3, 2, 2, 1)))
    for cx, base, tiers in trees:
        fir(im, cx, base, tiers)


# ---- the footbridge

def bridge_span(L, art):
    return (11, 52) if art else (9, 54)


def cable_row(L, art, x):
    x0, x1 = bridge_span(L, art)
    d = L['deck']
    top = d - (5 if art else 5)
    u = (x - x0) / (x1 - x0)
    return top + (d - 1.6 - top) * (1 - (2 * u - 1) ** 2)


def bridge(im, L, art):
    """A slender suspension footbridge: a dark deck with a pale snowy rail, two short towers at the ends with a cap of
    snow, one cable sagging between them, and three warm lamps along the deck away from the falls' middle."""
    d = L['deck']
    x0, x1 = bridge_span(L, art)
    top = d - (5 if art else 5)
    for x in range(x0 - 2, x1 + 3):
        put(im, x, d, ramp('qc_montmo_rock', 1.0))
        put(im, x, d - 1, ramp('qc_snow', 6.0 + 1.6 * vnoise(x, 0, 3, 81)), 0.55)
    for tx in (x0, x1):
        for y in range(top, d):
            put(im, tx, y, ramp('qc_montmo_rock', 1.4))
            put(im, tx + 1, y, ramp('qc_montmo_rock', 0.6))
        put(im, tx, top - 1, ramp('qc_snow', 8.0))
        put(im, tx + 1, top - 1, ramp('qc_snow', 6.0))
    for x in range(x0 + 2, x1):
        yy = cable_row(L, art, x)
        y = int(math.floor(yy))
        f = yy - y
        put(im, x, y, ramp('qc_montmo_rock', 1.6), 0.8 * (1 - f) + 0.2)
        if f > 0.35:
            put(im, x, y + 1, ramp('qc_montmo_rock', 1.6), 0.6 * f)
    for lx in ((16, 23, 45) if art else (15, 22, 47)):
        put(im, lx, d - 1, '#FFE6A0')
        for dx, a in ((-1, 0.35), (1, 0.35)):
            put(im, lx + dx, d - 1, '#FFB860', a)
        put(im, lx, d + 1, ramp('qc_lamp', 7.0), 0.35)


# ---- figures

RED, YELLOW, PANTS, AXE = '#F0303C', '#FFD23C', '#1C1838', '#2C2C48'
PINK, ORANGE = '#FF4CA8', '#FF9A2A'
COAT, TOQUE = '#3A2040', '#FF4A5A'


def climber_px(x, h, pose, jacket, helmet):
    """A climber from behind, two pixels wide in every row: helmet at row h, jacket two rows, legs. 'reach': the right
    arm up with the axe above it; 'plant': the axe struck in just over the helmet."""
    px = {(x, h): helmet, (x + 1, h): helmet, (x, h + 1): jacket, (x + 1, h + 1): jacket,
          (x, h + 2): jacket, (x + 1, h + 2): jacket, (x, h + 3): PANTS, (x + 1, h + 3): PANTS}
    if pose == 'reach':
        px[(x + 1, h - 1)] = jacket
        px[(x + 1, h - 2)] = AXE
    else:
        px[(x + 1, h - 1)] = AXE
    return px


def walker_px(x, h):
    """A walker on the bridge, two pixels wide: a red toque, a dark coat, legs."""
    return {(x, h): TOQUE, (x + 1, h): TOQUE, (x, h + 1): COAT, (x + 1, h + 1): COAT,
            (x, h + 2): COAT, (x + 1, h + 2): COAT}


# The story in beats (16 a loop). The leader: (rows above her start, pose); the second: rows above his start.
LEADER = [(0, 'reach'), (0, 'reach'), (0, 'plant'), (0, 'plant'), (1, 'reach'), (1, 'plant'), (1, 'plant'),
          (2, 'reach'), (2, 'reach'), (2, 'plant'), (2, 'plant'), (2, 'plant'), (0, 'reach'), (0, 'reach'),
          (0, 'reach'), (0, 'reach')]
SECOND = [(0, 'plant'), (0, 'plant'), (0, 'plant'), (0, 'plant'), (0, 'plant'), (0, 'reach'), (0, 'plant'),
          (0, 'plant'), (1, 'reach'), (1, 'plant'), (2, 'reach'), (2, 'plant'), (0, 'plant'), (0, 'plant'),
          (0, 'plant'), (0, 'plant')]
RIGHT = ['plant', 'plant', 'plant', 'reach', 'reach', 'plant', 'plant', 'plant', 'plant', 'reach', 'plant', 'plant',
         'plant', 'plant', 'plant', 'plant']
assert len(LEADER) == len(SECOND) == len(RIGHT) == BEATS


def figures_at(L, j, art):
    """Every figure's pixels at beat j: {(x, y): colour}, in drawing order (rope first)."""
    lx, ly = L['lead']
    sx, sy = L['second']
    up, lp = LEADER[j % BEATS]
    up2, sp = SECOND[j % BEATS]
    out = {}
    # the rope from the leader's harness down to the second's, faint over the ice
    hx, hy = lx, ly - up + 3
    gx, gy = sx + 1, sy - up2
    for (x, y) in pk.line(hx, hy + 1, gx, gy - 1):
        out[(x, y)] = ('rope', None)
    out.update({q: (c, None) for q, c in climber_px(sx, sy - up2, sp, RED, YELLOW).items()})
    out.update({q: (c, None) for q, c in climber_px(lx, ly - up, lp, RED, YELLOW).items()})
    rx, ry = L['right']
    out.update({q: (c, None) for q, c in climber_px(rx, ry, RIGHT[j % BEATS], PINK, ORANGE).items()})
    # two walkers who pass each other on the bridge: each walks the other's way, so the loop closes on itself
    w0, w1 = L['walk']
    step = (w1 - w0) * (j % BEATS) / BEATS
    for x in (w0 + int(round(step)), w1 - int(round(step))):
        out.update({q: (c, None) for q, c in walker_px(x, L['deck'] - 3).items()})
    return {q: c for q, (c, _) in out.items()}


def lay_figures(im, L, p, art):
    """The figures at pose p: on the beat's first pose half-way between the last beat and this one, then whole."""
    j = p // 2
    now = figures_at(L, j, art)
    if p % 2 == 1:
        states = [(now, 1.0)]
    else:
        states = [(figures_at(L, j - 1, art), 0.5), (now, 0.5)]
    base = im.copy()
    acc = {}
    for st, w in states:
        for q, c in st.items():
            x, y = q
            if not (0 <= x < N and 0 <= y < N):
                continue
            col = mix(hexc(base[y, x]), '#B03060', 0.45) if c == 'rope' else c
            e = acc.setdefault(q, [np.zeros(3), 0.0])
            e[0] += arr(col) * w
            e[1] += w
    for (x, y), (c, w) in acc.items():
        im[y, x] = base[y, x] * (1 - w) + c


# ---- mist

def mist_field(L, p, art):
    """The mist at pose p: {(x, y): (alpha, height 0 top .. 1 foot)}. A breathing haze round the cone's crown where the
    ribbon strikes it, and one billow that swells up off the cone and drifts left over the climbers (poses 14-31)."""
    cx, ap = L['cx'] + 2.0, L['apex']
    field = {}
    cands = []
    breath = 0.5 + 0.5 * math.cos(2 * math.pi * (p / POSES))
    for i, (dx, dy, r) in enumerate(((-3.5, -1.0, 3.6), (2.0, -2.5, 3.2), (5.5, 0.0, 3.0), (-0.5, 1.0, 4.0))):
        ph = 2 * math.pi * (p / POSES * (1 if i % 2 else 2) + 0.27 * i)
        cands.append((cx + dx + 0.6 * math.sin(ph), ap + dy - 0.5 * (1 - math.cos(ph)), r * (1 + 0.1 * math.sin(ph)),
                      0.62 + 0.12 * breath))
    big = pk.hold(p, POSES, (12, 21), (25, 31))
    if big > 0:
        g = smoothstep((p - 12) / 14)
        lx, ly = L['lead']
        bx = cx + (lx + 1 - cx) * g - 1.0 * (p - 12) / 19
        by = ap - 3.0 + (ly + 6 - ap + 3.0) * g
        for dx, dy, r in ((0, 0, 4.6), (-1.0, -5.0, 4.2), (1.0, 4.5, 4.2), (3.5, -1.5, 3.6), (-3.0, 1.5, 3.4)):
            sz = 1.0 if art else 0.78
            cands.append((bx + dx * sz, by + dy * sz, sz * r * (0.6 + 0.4 * big), 0.86 * big))
    for (px, py, r, k) in cands:
        for y in range(int(py - r - 2), int(py + r + 3)):
            for x in range(int(px - r - 2), int(px + r + 3)):
                d = math.hypot(x + 0.5 - px, (y + 0.5 - py) * 1.15) + 1.0 * (vnoise(x, y, 1.8, 105) - 0.5)
                a = k * smoothstep((r - d) / 2.0)
                if a > field.get((x, y), (0.0, 0.0))[0]:
                    field[(x, y)] = (a, (y + 0.5 - py + r) / (2 * r))
    if not art:
        field = {q: (a * smoothstep((q[1] - 27.5) / 3.0), h) for q, (a, h) in field.items()}
    return field


def lay_mist(im, L, p, art):
    for (x, y), (a, h) in mist_field(L, p, art).items():
        if 0 <= x < N and 0 <= y < N and a > 0.03:
            c = mix(ramp('qc_snow', 9.2 - 3.0 * smoothstep(h)), '#E6F0FF', 0.35)
            put(im, x, y, c, round(min(0.9, a) * 8) / 8)


# ---- snowflakes

def flakes(depth):
    rnd = random.Random(40 + depth)
    period, count = ((32, 7), (64, 4))[depth]
    return [((i + .8 * rnd.random()) * N / count, rnd.random(), rnd.uniform(.8, 2.0), rnd.random(), period)
            for i in range(count)]


FLAKES = [flakes(0), flakes(1)]


def still_fade(x, y, art):
    if art:
        return 1.0
    side = max(0, 9 - x, x - 55)
    return min(1.0, max(side / 4, (y - 27) / 4 if y > 27 else 0))


def snow(im, p, depth, art):
    for x0, ph, sway, sp, period in FLAKES[depth]:
        y = (ph + p / POSES) * period - period
        while y < N + 2:
            x = x0 + sway * math.sin(2 * math.pi * (y / 40 + sp))
            rows = ['o'] if depth == 0 else (['oo', 'o.'] if int(x0) % 2 else ['o', 'o'])
            for q, (_, a) in pk.part_cover(rows, {'o': '#FFFFFF'}, x % N, y).items():
                put(im, *q, '#A8B0E8' if depth == 0 else '#E4E4FA', a * (.5 if depth == 0 else .8) * still_fade(*q, art))
            y += period


# ---- a frame

_STILL = {}


def still(art):
    if art not in _STILL:
        L = layout(art)
        im = np.zeros((N, N, 3))
        sky(im, art)
        far_hills(im, L)
        walls(im, L, art)
        firs(im, L, art)
        curtain(im, L)
        _STILL[art] = im
    return _STILL[art]


_FRONT = {}


def front(art):
    """The cone, the basin and the bridge, which stand in front of the ribbon, as colour and cover."""
    if art not in _FRONT:
        L = layout(art)
        out = []
        for ground in (0.0, 255.0):
            im = np.full((N, N, 3), ground)
            bulge(im, L)
            cone(im, L)
            basin(im, L)
            bridge(im, L, art)
            out.append(im)
        black, white = out
        cover = np.clip(1 - (white - black).mean(axis=2, keepdims=True) / 255.0, 0, 1)
        colour = np.where(cover > 1e-3, black / np.maximum(cover, 1e-3), 0)
        _FRONT[art] = (colour, cover)
    return _FRONT[art]


def frame_at(p, art):
    L = layout(art)
    im = still(art).copy()
    snow(im, p, 0, art)
    ribbon(im, L, p)
    colour, cover = front(art)
    im = im * (1 - cover) + colour * cover
    lay_figures(im, L, p, art)
    lay_mist(im, L, p, art)
    snow(im, p, 1, art)
    return im


def frame(k, art):
    return frame_at(pose_of(k), art)


_CACHE = {}


def film(art):
    if art not in _CACHE:
        poses = {p: np.clip(frame_at(p, art), 0, 255).round() for p in range(POSES)}
        _CACHE[art] = np.stack([poses[pose_of(k)] for k in range(FRAMES)])
    return _CACHE[art]


def paint(v):
    fr = film(v.art)
    pk.press(v, [{(x, y): hexc(im[y, x]) for y in range(N) for x in range(N)} for im in fr], 'falls')


if __name__ == '__main__':
    keep = {sky_colour(False, y) for y in range(0, 30, 2)}
    _, problems, code = pk.build(SLUG, paint, META, n=FRAMES, speed_ms=SPEED, text=TEXT,
                                 skies={'dusk': sky_stops(False)}, keep=keep)
    pk.finish(problems, code)
